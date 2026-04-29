from __future__ import annotations

import json
import re
from dataclasses import dataclass
from datetime import datetime

from sqlalchemy.orm import Session

from app.models import (
    ApprovedIOC,
    AuditEvent,
    IOCType,
    Institution,
    PIIFlag,
    PreSanitizationRecord,
    ReviewDecision,
    Submission,
    TargetedDisclosure,
    User,
)


EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b")
PHONE_RE = re.compile(r"\b(?:\+?1[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)\d{3}[-.\s]?\d{4}\b")
STUDENT_ID_RE = re.compile(r"\b\d{8}\b")  # simple placeholder

# Rough "First Last" heuristic (high false positives, but acceptable for MVP flagging)
NAME_RE = re.compile(r"\b[A-Z][a-z]{2,}\s+[A-Z][a-z]{2,}\b")

HOSTNAME_RE = re.compile(r"\b[a-zA-Z0-9][a-zA-Z0-9\-]{1,62}\.[a-zA-Z0-9\-]{1,62}\b")


def today_prefix() -> str:
    return datetime.utcnow().strftime("%Y%m%d")


def next_submission_id(db: Session) -> str:
    prefix = f"NONI-{today_prefix()}-"
    last = (
        db.query(Submission)
        .filter(Submission.submission_id.like(f"{prefix}%"))
        .order_by(Submission.submission_id.desc())
        .first()
    )
    if not last:
        n = 1
    else:
        try:
            n = int(last.submission_id.split("-")[-1]) + 1
        except Exception:
            n = 1
    return f"{prefix}{n:04d}"


def next_approved_ioc_id(submission_id: str) -> str:
    return f"APPROVED-{submission_id}"


def next_disclosure_id(submission_id: str) -> str:
    return f"DISCLOSE-{submission_id}"


def detect_hash_type(ioc_value: str) -> IOCType | None:
    v = ioc_value.strip().lower()
    if re.fullmatch(r"[a-f0-9]{32}", v):
        return IOCType.hash_md5
    if re.fullmatch(r"[a-f0-9]{40}", v):
        return IOCType.hash_sha1
    if re.fullmatch(r"[a-f0-9]{64}", v):
        return IOCType.hash_sha256
    return None


@dataclass(frozen=True)
class FlagHit:
    field: str
    value: str
    rule: str


def _flag_text(field: str, text: str) -> list[FlagHit]:
    hits: list[FlagHit] = []
    for m in EMAIL_RE.finditer(text or ""):
        hits.append(FlagHit(field=field, value=m.group(0), rule="email_pattern"))
    for m in PHONE_RE.finditer(text or ""):
        hits.append(FlagHit(field=field, value=m.group(0), rule="phone_pattern"))
    for m in STUDENT_ID_RE.finditer(text or ""):
        hits.append(FlagHit(field=field, value=m.group(0), rule="student_id_pattern"))
    for m in NAME_RE.finditer(text or ""):
        hits.append(FlagHit(field=field, value=m.group(0), rule="name_heuristic"))
    for m in HOSTNAME_RE.finditer(text or ""):
        # Hostnames are not always PII, but often institutionally identifying.
        hits.append(FlagHit(field=field, value=m.group(0), rule="hostname_pattern"))
    return hits


def generate_pii_flags(db: Session, submission: Submission) -> list[PIIFlag]:
    hits: list[FlagHit] = []
    hits += _flag_text("ioc_value", submission.ioc_value)
    hits += _flag_text("observed_behavior", submission.observed_behavior)
    hits += _flag_text("internal_reference_id", submission.internal_reference_id)
    hits += _flag_text("asset_identifier", submission.asset_identifier)
    hits += _flag_text("attribution", submission.attribution)
    hits += _flag_text("recommended_action", submission.recommended_action)

    flags: list[PIIFlag] = []
    for h in hits:
        f = PIIFlag(
            submission_id=submission.id,
            field_name=h.field,
            flagged_value=h.value,
            detection_rule=h.rule,
            status="Open",
        )
        db.add(f)
        flags.append(f)
    return flags


def audit(db: Session, event_type: str, summary: str = "", submission: Submission | None = None, actor: User | None = None):
    db.add(
        AuditEvent(
            submission_id=submission.id if submission else None,
            event_type=event_type,
            actor_user_id=actor.id if actor else None,
            summary=summary,
        )
    )


def sanitize_text(text: str, replacements: dict[str, str]) -> str:
    out = text or ""
    for old, new in replacements.items():
        out = out.replace(old, new)
    return out


def institution_domain_map(inst: Institution) -> list[str]:
    return [d.strip().lower() for d in (inst.email_domains_csv or "").split(",") if d.strip()]


def route_disclosure_institution(db: Session, asset_identifier: str) -> Institution | None:
    """Best-effort route based on email domain or hostname suffix heuristics."""
    v = (asset_identifier or "").strip().lower()
    if "@" in v:
        domain = v.split("@")[-1]
        for inst in db.query(Institution).all():
            if domain in institution_domain_map(inst):
                return inst
    # Hostname heuristic: suffix match
    for inst in db.query(Institution).all():
        for pat in [p.strip().lower() for p in (inst.hostname_patterns_csv or "").split(",") if p.strip()]:
            if v.endswith(pat):
                return inst
    return None


def finalize_review(
    db: Session,
    submission: Submission,
    analyst: User,
    decision: ReviewDecision,
    sanitized_ioc_value: str,
    sanitized_observed_behavior: str,
    sanitized_recommended_action: str,
    sanitization_actions: str,
    rationale: str,
    targeted_disclosure_institution: Institution | None,
) -> None:
    # DS2 record
    flags = db.query(PIIFlag).filter(PIIFlag.submission_id == submission.id).all()
    flags_json = json.dumps(
        [
            {
                "field": f.field_name,
                "value": f.flagged_value,
                "rule": f.detection_rule,
                "status": f.status,
            }
            for f in flags
        ]
    )
    ds2 = PreSanitizationRecord(
        submission_id=submission.id,
        pre_ioc_value=submission.ioc_value,
        pre_observed_behavior=submission.observed_behavior,
        pii_flags_json=flags_json,
        analyst_id=analyst.id,
        sanitization_actions=sanitization_actions or "",
        decision=decision,
        rationale=rationale or "",
        asset_identifier=submission.asset_identifier if submission.targeted_disclosure_flag else "",
        targeted_disclosure_institution_id=targeted_disclosure_institution.id if targeted_disclosure_institution else None,
    )
    db.add(ds2)

    audit(db, "Review Initiated", submission=submission, actor=analyst)

    if sanitization_actions:
        audit(db, "Sanitization Applied", summary=sanitization_actions[:5000], submission=submission, actor=analyst)

    if decision == ReviewDecision.approved:
        # DS3 record
        approved = ApprovedIOC(
            approved_ioc_id=next_approved_ioc_id(submission.submission_id),
            submission_id=submission.id,
            ioc_type=submission.ioc_type,
            sanitized_ioc_value=sanitized_ioc_value,
            sanitized_observed_behavior=sanitized_observed_behavior,
            confidence=submission.confidence,
            attribution=submission.attribution,
            sanitized_recommended_action=sanitized_recommended_action,
            otx_pulse_id="MOCK-OTX-PULSE",
        )
        db.add(approved)
        submission.status = "Published"
        audit(db, "Submission Approved", submission=submission, actor=analyst)
        audit(db, "IOC Published", summary=approved.otx_pulse_id, submission=submission, actor=analyst)

        if submission.targeted_disclosure_flag:
            owning = targeted_disclosure_institution or route_disclosure_institution(db, submission.asset_identifier)
            if owning:
                disclosure = TargetedDisclosure(
                    disclosure_id=next_disclosure_id(submission.submission_id),
                    submission_id=submission.id,
                    owning_institution_id=owning.id,
                    asset_identifier=submission.asset_identifier,
                    sanitized_ioc_value=sanitized_ioc_value,
                    sanitized_observed_behavior=sanitized_observed_behavior,
                )
                db.add(disclosure)
                audit(
                    db,
                    "Targeted Disclosure Sent",
                    summary=f"Owning institution={owning.short_code}",
                    submission=submission,
                    actor=analyst,
                )
            else:
                audit(
                    db,
                    "Targeted Disclosure Routing Failed",
                    summary="No owning institution matched",
                    submission=submission,
                    actor=analyst,
                )
    elif decision == ReviewDecision.rejected:
        submission.status = "Rejected"
        audit(db, "Submission Rejected", summary=rationale[:5000], submission=submission, actor=analyst)
    else:
        submission.status = "Returned"
        audit(db, "Submission Returned", summary=rationale[:5000], submission=submission, actor=analyst)

