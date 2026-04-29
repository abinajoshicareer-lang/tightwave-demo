from __future__ import annotations

import enum
from datetime import datetime
from typing import Optional

from sqlalchemy import Boolean, DateTime, Enum, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base


class Role(str, enum.Enum):
    submitter = "submitter"
    analyst = "analyst"
    admin = "admin"


class ReviewDecision(str, enum.Enum):
    approved = "Approved"
    rejected = "Rejected"
    returned = "Returned for Amendment"


class IOCType(str, enum.Enum):
    ip = "IP Address"
    domain = "Domain"
    url = "URL"
    hash_md5 = "File Hash (MD5)"
    hash_sha1 = "File Hash (SHA-1)"
    hash_sha256 = "File Hash (SHA-256)"
    email = "Email Address"
    yara = "YARA Rule"
    sigma = "Sigma Rule"


class Institution(Base):
    __tablename__ = "institutions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(200), unique=True, index=True)
    short_code: Mapped[str] = mapped_column(String(50), unique=True, index=True)

    # Domain / hostname conventions used for routing (DS5)
    email_domains_csv: Mapped[str] = mapped_column(Text, default="")
    hostname_patterns_csv: Mapped[str] = mapped_column(Text, default="")

    submitters: Mapped[list["User"]] = relationship(back_populates="institution")


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    role: Mapped[Role] = mapped_column(Enum(Role), index=True)
    api_key: Mapped[str] = mapped_column(String(200), unique=True, index=True)

    institution_id: Mapped[Optional[int]] = mapped_column(ForeignKey("institutions.id"), nullable=True)
    institution: Mapped[Optional[Institution]] = relationship(back_populates="submitters")


class Submission(Base):
    """
    DS1 + core submission entity.
    We store raw (pre-sanitization) fields in the submission record, and the analyst-reviewed audit record in DS2.
    """

    __tablename__ = "submissions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    submission_id: Mapped[str] = mapped_column(String(40), unique=True, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)

    submitter_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    submitter: Mapped[User] = relationship()
    submitter_institution_id: Mapped[int] = mapped_column(ForeignKey("institutions.id"), index=True)
    submitter_institution: Mapped[Institution] = relationship(foreign_keys=[submitter_institution_id])

    ioc_type: Mapped[IOCType] = mapped_column(Enum(IOCType), index=True)
    ioc_value: Mapped[str] = mapped_column(Text)
    observed_behavior: Mapped[str] = mapped_column(Text, default="")
    internal_reference_id: Mapped[str] = mapped_column(String(256), default="")

    confidence: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    attribution: Mapped[str] = mapped_column(String(512), default="")
    recommended_action: Mapped[str] = mapped_column(Text, default="")

    targeted_disclosure_flag: Mapped[bool] = mapped_column(Boolean, default=False, index=True)
    targeted_disclosure_institution_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("institutions.id"), nullable=True
    )
    targeted_disclosure_institution: Mapped[Optional[Institution]] = relationship(
        foreign_keys=[targeted_disclosure_institution_id]
    )
    asset_identifier: Mapped[str] = mapped_column(String(512), default="")

    stix_bundle_reference: Mapped[str] = mapped_column(String(256), default="")

    status: Mapped[str] = mapped_column(String(40), default="Queued", index=True)

    review_record: Mapped["Optional[PreSanitizationRecord]"] = relationship(
        back_populates="submission", uselist=False
    )
    approved_ioc: Mapped["Optional[ApprovedIOC]"] = relationship(back_populates="submission", uselist=False)
    disclosure: Mapped["Optional[TargetedDisclosure]"] = relationship(back_populates="submission", uselist=False)


class PIIFlag(Base):
    __tablename__ = "pii_flags"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    submission_id: Mapped[int] = mapped_column(ForeignKey("submissions.id"), index=True)
    field_name: Mapped[str] = mapped_column(String(80), index=True)
    flagged_value: Mapped[str] = mapped_column(Text)
    detection_rule: Mapped[str] = mapped_column(String(200))
    status: Mapped[str] = mapped_column(String(40), default="Open", index=True)  # Open/Confirmed/False Positive
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class PreSanitizationRecord(Base):
    """DS2"""

    __tablename__ = "pre_sanitization_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    submission_id: Mapped[int] = mapped_column(ForeignKey("submissions.id"), unique=True, index=True)
    submission: Mapped[Submission] = relationship(back_populates="review_record")

    pre_ioc_value: Mapped[str] = mapped_column(Text)
    pre_observed_behavior: Mapped[str] = mapped_column(Text)
    pii_flags_json: Mapped[str] = mapped_column(Text, default="[]")

    analyst_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    analyst: Mapped[User] = relationship()
    reviewed_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)

    sanitization_actions: Mapped[str] = mapped_column(Text, default="")
    decision: Mapped[ReviewDecision] = mapped_column(Enum(ReviewDecision), index=True)
    rationale: Mapped[str] = mapped_column(Text, default="")

    asset_identifier: Mapped[str] = mapped_column(String(512), default="")
    targeted_disclosure_institution_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("institutions.id"), nullable=True
    )


class ApprovedIOC(Base):
    """DS3 (sanitized publication-ready)"""

    __tablename__ = "approved_iocs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    approved_ioc_id: Mapped[str] = mapped_column(String(60), unique=True, index=True)

    submission_id: Mapped[int] = mapped_column(ForeignKey("submissions.id"), unique=True, index=True)
    submission: Mapped[Submission] = relationship(back_populates="approved_ioc")

    published_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    ioc_type: Mapped[IOCType] = mapped_column(Enum(IOCType), index=True)
    sanitized_ioc_value: Mapped[str] = mapped_column(Text)
    sanitized_observed_behavior: Mapped[str] = mapped_column(Text, default="")
    confidence: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    attribution: Mapped[str] = mapped_column(String(512), default="")
    sanitized_recommended_action: Mapped[str] = mapped_column(Text, default="")

    otx_pulse_id: Mapped[str] = mapped_column(String(120), default="MOCK-PULSE")


class TargetedDisclosure(Base):
    """Targeted disclosure record (restricted)"""

    __tablename__ = "targeted_disclosures"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    disclosure_id: Mapped[str] = mapped_column(String(60), unique=True, index=True)

    submission_id: Mapped[int] = mapped_column(ForeignKey("submissions.id"), unique=True, index=True)
    submission: Mapped[Submission] = relationship(back_populates="disclosure")

    owning_institution_id: Mapped[int] = mapped_column(ForeignKey("institutions.id"), index=True)
    owning_institution: Mapped[Institution] = relationship()

    asset_identifier: Mapped[str] = mapped_column(String(512))
    sent_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)
    acknowledged: Mapped[bool] = mapped_column(Boolean, default=False, index=True)
    acknowledged_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

    # Include sanitized context for recipient
    sanitized_ioc_value: Mapped[str] = mapped_column(Text)
    sanitized_observed_behavior: Mapped[str] = mapped_column(Text, default="")


class AuditEvent(Base):
    """DS4 (append-only)"""

    __tablename__ = "audit_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, index=True)

    submission_id: Mapped[Optional[int]] = mapped_column(ForeignKey("submissions.id"), nullable=True, index=True)
    event_type: Mapped[str] = mapped_column(String(80), index=True)
    actor_user_id: Mapped[Optional[int]] = mapped_column(ForeignKey("users.id"), nullable=True, index=True)
    summary: Mapped[str] = mapped_column(Text, default="")


Index("ix_submission_queue", Submission.status, Submission.created_at)

