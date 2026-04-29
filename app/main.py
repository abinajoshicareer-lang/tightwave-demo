from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Optional

from fastapi import Depends, FastAPI, Form, Header, HTTPException, Request, Response, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.db import Base, get_engine, get_session_factory, session_dependency
from app.models import IOCType, Institution, PIIFlag, ReviewDecision, Role, Submission, User
from app.services import (
    audit,
    detect_hash_type,
    finalize_review,
    generate_pii_flags,
    next_submission_id,
    route_disclosure_institution,
    sanitize_text,
)


APP_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(APP_DIR / "templates"))

AUTH_COOKIE_NAME = "tightwave_api_key"


def create_app() -> FastAPI:
    app = FastAPI(title="TIGHTWAVE MVP (NONI-UCTISS)")

    db_url = "sqlite:///./tightwave.db"
    engine = get_engine(db_url)
    Base.metadata.create_all(bind=engine)
    SessionFactory = get_session_factory(engine)

    def get_db():
        yield from session_dependency(SessionFactory)

    class AuthContext:
        def __init__(self, user: User):
            self.user = user

    def get_api_key(
        request: Request,
        x_api_key: Optional[str] = Header(default=None, alias="X-API-Key"),
    ) -> str:
        # Prefer explicit header, but allow cookie-based login for demo UX.
        api_key = x_api_key or request.cookies.get(AUTH_COOKIE_NAME)
        if not api_key:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing API key (header or cookie)")
        return api_key

    def authenticate(db: Session, api_key: str) -> User:
        user = db.query(User).filter(User.api_key == api_key).one_or_none()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API key")
        return user

    def require_user(db: Session = Depends(get_db), api_key: str = Depends(get_api_key)) -> AuthContext:
        return AuthContext(user=authenticate(db, api_key))

    def require_role(*roles: Role):
        def _dep(ctx: AuthContext = Depends(require_user)) -> AuthContext:
            if ctx.user.role not in roles:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")
            return ctx

        return _dep

    seed_if_needed(SessionFactory())

    @app.get("/", response_class=HTMLResponse)
    def home(request: Request, db: Session = Depends(get_db)):
        # Best-effort user lookup for UI display (no hard auth requirement here).
        user = None
        api_key = request.cookies.get(AUTH_COOKIE_NAME)
        if api_key:
            user = db.query(User).filter(User.api_key == api_key).one_or_none()
        return templates.TemplateResponse(
            "home.html",
            {
                "request": request,
                "user": user,
            },
        )

    @app.get("/login", response_class=HTMLResponse)
    def login_get(request: Request, db: Session = Depends(get_db), next: Optional[str] = None):
        users = db.query(User).order_by(User.role.asc(), User.username.asc()).all()
        return templates.TemplateResponse(
            "login.html",
            {"request": request, "users": users, "next": next or "/"},
        )

    @app.post("/login")
    def login_post(
        request: Request,
        response: Response,
        db: Session = Depends(get_db),
        api_key: str = Form(...),
        next: str = Form("/"),
    ):
        user = db.query(User).filter(User.api_key == api_key).one_or_none()
        if not user:
            raise HTTPException(status_code=400, detail="Invalid API key")
        redirect = RedirectResponse(url=next or "/", status_code=303)
        # Demo cookie (not production auth)
        redirect.set_cookie(AUTH_COOKIE_NAME, api_key, httponly=True, samesite="lax")
        return redirect

    @app.post("/logout")
    def logout_post():
        redirect = RedirectResponse(url="/", status_code=303)
        redirect.delete_cookie(AUTH_COOKIE_NAME)
        return redirect

    @app.get("/whoami")
    def whoami(ctx=Depends(require_user)):
        return {"username": ctx.user.username, "role": ctx.user.role.value, "institution_id": ctx.user.institution_id}

    # -----------------------
    # Submitter UI
    # -----------------------
    @app.get("/submit", response_class=HTMLResponse)
    def submit_form(
        request: Request,
        ctx=Depends(require_role(Role.submitter)),
    ):
        return templates.TemplateResponse(
            "submit.html",
            {
                "request": request,
                "user": ctx.user,
                "ioc_types": list(IOCType),
            },
        )

    @app.post("/submit")
    def submit_create(
        request: Request,
        ctx=Depends(require_role(Role.submitter)),
        db: Session = Depends(get_db),
        ioc_type: str = Form(...),
        ioc_value: str = Form(...),
        observed_behavior: str = Form(""),
        internal_reference_id: str = Form(""),
        confidence: str = Form(""),
        attribution: str = Form(""),
        recommended_action: str = Form(""),
        targeted_disclosure_flag: str = Form("off"),
        targeted_disclosure_institution: str = Form(""),
        asset_identifier: str = Form(""),
    ):
        # Hash auto-detection (as described in demo.md usability findings)
        parsed_ioc_type = IOCType(ioc_type)
        if parsed_ioc_type in (IOCType.hash_md5, IOCType.hash_sha1, IOCType.hash_sha256):
            auto = detect_hash_type(ioc_value)
            if auto:
                parsed_ioc_type = auto

        tdf = targeted_disclosure_flag == "on"
        inst = None
        if tdf and targeted_disclosure_institution:
            inst = db.query(Institution).filter(Institution.short_code == targeted_disclosure_institution).one_or_none()

        submission = Submission(
            submission_id=next_submission_id(db),
            submitter_id=ctx.user.id,
            submitter_institution_id=ctx.user.institution_id or 0,
            ioc_type=parsed_ioc_type,
            ioc_value=ioc_value.strip(),
            observed_behavior=(observed_behavior or "").strip(),
            internal_reference_id=(internal_reference_id or "").strip(),
            confidence=int(confidence) if str(confidence).strip().isdigit() else None,
            attribution=(attribution or "").strip(),
            recommended_action=(recommended_action or "").strip(),
            targeted_disclosure_flag=tdf,
            targeted_disclosure_institution_id=inst.id if inst else None,
            asset_identifier=(asset_identifier or "").strip(),
            status="Queued",
        )
        if submission.submitter_institution_id == 0:
            raise HTTPException(status_code=400, detail="Submitter is missing an institution assignment (seed issue).")

        db.add(submission)
        db.commit()
        db.refresh(submission)

        generate_pii_flags(db, submission)
        audit(db, "Submission Received", submission=submission, actor=ctx.user)
        db.commit()

        return RedirectResponse(url=f"/submit/status?sid={submission.submission_id}", status_code=303)

    @app.get("/submit/status", response_class=HTMLResponse)
    def submit_status(
        request: Request,
        sid: str,
        ctx=Depends(require_user),
        db: Session = Depends(get_db),
    ):
        sub = db.query(Submission).filter(Submission.submission_id == sid).one_or_none()
        if not sub:
            raise HTTPException(status_code=404, detail="Not found")
        flags = db.query(PIIFlag).filter(PIIFlag.submission_id == sub.id).all()
        return templates.TemplateResponse(
            "submit_status.html",
            {"request": request, "user": ctx.user, "sub": sub, "flags": flags},
        )

    # -----------------------
    # Analyst UI
    # -----------------------
    @app.get("/analyst/queue", response_class=HTMLResponse)
    def analyst_queue(
        request: Request,
        ctx=Depends(require_role(Role.analyst, Role.admin)),
        db: Session = Depends(get_db),
    ):
        queued = (
            db.query(Submission)
            .filter(Submission.status == "Queued")
            .order_by(Submission.created_at.asc())
            .all()
        )
        returned = (
            db.query(Submission)
            .filter(Submission.status == "Returned")
            .order_by(Submission.created_at.desc())
            .limit(10)
            .all()
        )
        return templates.TemplateResponse(
            "analyst_queue.html",
            {"request": request, "user": ctx.user, "queued": queued, "returned": returned},
        )

    @app.get("/analyst/review/{sid}", response_class=HTMLResponse)
    def analyst_review(
        request: Request,
        sid: str,
        ctx=Depends(require_role(Role.analyst, Role.admin)),
        db: Session = Depends(get_db),
    ):
        sub = db.query(Submission).filter(Submission.submission_id == sid).one_or_none()
        if not sub:
            raise HTTPException(status_code=404, detail="Not found")
        flags = db.query(PIIFlag).filter(PIIFlag.submission_id == sub.id).all()
        institutions = db.query(Institution).order_by(Institution.name.asc()).all()
        suggested_owner = route_disclosure_institution(db, sub.asset_identifier) if sub.targeted_disclosure_flag else None
        return templates.TemplateResponse(
            "analyst_review.html",
            {
                "request": request,
                "sub": sub,
                "flags": flags,
                "institutions": institutions,
                "suggested_owner": suggested_owner,
                "decisions": list(ReviewDecision),
            },
        )

    @app.post("/analyst/review/{sid}")
    def analyst_review_submit(
        sid: str,
        ctx=Depends(require_role(Role.analyst, Role.admin)),
        db: Session = Depends(get_db),
        decision: str = Form(...),
        rationale: str = Form(""),
        sanitized_ioc_value: str = Form(""),
        sanitized_observed_behavior: str = Form(""),
        sanitized_recommended_action: str = Form(""),
        sanitization_actions: str = Form(""),
        disclosure_institution: str = Form(""),
        replacements_json: str = Form(""),
    ):
        sub = db.query(Submission).filter(Submission.submission_id == sid).one_or_none()
        if not sub:
            raise HTTPException(status_code=404, detail="Not found")
        if sub.status != "Queued":
            raise HTTPException(status_code=400, detail="Submission is not queued")

        # Convenience: allow analyst to provide a simple replacement mapping as JSON.
        # If provided, we apply it to observed behavior / recommended action / ioc value.
        replacements = {}
        if replacements_json.strip():
            try:
                replacements = json.loads(replacements_json)
                if not isinstance(replacements, dict):
                    raise ValueError("replacements_json must be an object")
                replacements = {str(k): str(v) for k, v in replacements.items()}
            except Exception as e:
                raise HTTPException(status_code=400, detail=f"Invalid replacements_json: {e}")

        if not sanitized_ioc_value.strip():
            sanitized_ioc_value = sanitize_text(sub.ioc_value, replacements).strip()
        if not sanitized_observed_behavior.strip():
            sanitized_observed_behavior = sanitize_text(sub.observed_behavior, replacements).strip()
        if not sanitized_recommended_action.strip():
            sanitized_recommended_action = sanitize_text(sub.recommended_action, replacements).strip()

        owner = None
        if disclosure_institution.strip():
            owner = (
                db.query(Institution).filter(Institution.short_code == disclosure_institution.strip()).one_or_none()
            )

        finalize_review(
            db=db,
            submission=sub,
            analyst=ctx.user,
            decision=ReviewDecision(decision),
            sanitized_ioc_value=sanitized_ioc_value,
            sanitized_observed_behavior=sanitized_observed_behavior,
            sanitized_recommended_action=sanitized_recommended_action,
            sanitization_actions=sanitization_actions,
            rationale=rationale,
            targeted_disclosure_institution=owner,
        )
        db.commit()
        return RedirectResponse(url="/analyst/queue", status_code=303)

    # -----------------------
    # Feed + disclosures (sanitized / restricted)
    # -----------------------
    @app.get("/feed", response_class=HTMLResponse)
    def feed(
        request: Request,
        ctx=Depends(require_role(Role.submitter, Role.analyst, Role.admin)),
        db: Session = Depends(get_db),
    ):
        feed_items = db.query(Submission).filter(Submission.status == "Published").order_by(Submission.created_at.desc()).all()
        return templates.TemplateResponse(
            "feed.html",
            {"request": request, "user": ctx.user, "items": feed_items},
        )

    @app.get("/disclosures", response_class=HTMLResponse)
    def disclosures(
        request: Request,
        ctx=Depends(require_role(Role.submitter, Role.analyst, Role.admin)),
        db: Session = Depends(get_db),
    ):
        # Submitters can only see disclosures for their institution.
        q = db.query(Submission).filter(Submission.status == "Published", Submission.targeted_disclosure_flag.is_(True))
        subs = q.order_by(Submission.created_at.desc()).all()
        filtered = []
        for s in subs:
            if not s.disclosure:
                continue
            if ctx.user.role in (Role.analyst, Role.admin):
                filtered.append(s)
            else:
                if ctx.user.institution_id and s.disclosure.owning_institution_id == ctx.user.institution_id:
                    filtered.append(s)
        return templates.TemplateResponse(
            "disclosures.html",
            {"request": request, "user": ctx.user, "items": filtered},
        )

    @app.post("/disclosures/{sid}/ack")
    def acknowledge_disclosure(
        sid: str,
        ctx=Depends(require_role(Role.submitter, Role.analyst, Role.admin)),
        db: Session = Depends(get_db),
    ):
        sub = db.query(Submission).filter(Submission.submission_id == sid).one_or_none()
        if not sub or not sub.disclosure:
            raise HTTPException(status_code=404, detail="Not found")
        if ctx.user.role == Role.submitter and sub.disclosure.owning_institution_id != ctx.user.institution_id:
            raise HTTPException(status_code=403, detail="Forbidden")
        sub.disclosure.acknowledged = True
        sub.disclosure.acknowledged_at = datetime.utcnow()
        audit(db, "Targeted Disclosure Acknowledged", submission=sub, actor=ctx.user)
        db.commit()
        return RedirectResponse(url="/disclosures", status_code=303)

    # -----------------------
    # JSON API (minimal)
    # -----------------------
    @app.get("/api/analyst/queue")
    def api_analyst_queue(
        ctx=Depends(require_role(Role.analyst, Role.admin)),
        db: Session = Depends(get_db),
    ):
        queued = (
            db.query(Submission)
            .filter(Submission.status == "Queued")
            .order_by(Submission.created_at.asc())
            .all()
        )
        return [{"submission_id": s.submission_id, "ioc_type": s.ioc_type.value, "created_at": s.created_at.isoformat()} for s in queued]

    return app


def seed_if_needed(db: Session) -> None:
    if db.query(Institution).count() > 0:
        return

    millard = Institution(
        name="University of Nebraska at Millard",
        short_code="UNM",
        email_domains_csv="millard.edu,unm.edu",
        hostname_patterns_csv=".millard.edu,.unm.edu",
    )
    columbus = Institution(
        name="University of Nebraska at Columbus",
        short_code="UNC",
        email_domains_csv="columbus.edu,unc.edu",
        hostname_patterns_csv=".columbus.edu,.unc.edu",
    )
    noni = Institution(
        name="NONI (Operations)",
        short_code="NONI",
        email_domains_csv="noni.org",
        hostname_patterns_csv=".noni.org",
    )
    db.add_all([millard, columbus, noni])
    db.flush()

    db.add_all(
        [
            User(
                username="submitter_millard",
                role=Role.submitter,
                api_key="submitter-millard-key",
                institution_id=millard.id,
            ),
            User(
                username="submitter_columbus",
                role=Role.submitter,
                api_key="submitter-columbus-key",
                institution_id=columbus.id,
            ),
            User(username="analyst_noni", role=Role.analyst, api_key="analyst-noni-key", institution_id=noni.id),
            User(username="admin_noni", role=Role.admin, api_key="admin-noni-key", institution_id=noni.id),
        ]
    )
    db.commit()


app = create_app()

