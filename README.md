# TIGHTWAVE MVP (NONI-UCTISS)

This is a **working model** of the system described in `demo.md`: intake of IOC submissions, automated PII/hostname flagging, NONI analyst review + sanitization, targeted disclosure routing, publication to a private “feed”, and an append-only audit log.

## What’s implemented

- **Submitter portal**: create submissions and view status
- **Automated intake**: generates `NONI-YYYYMMDD-NNNN` IDs and PII/hostname flags
- **Analyst dashboard**: review queue, apply sanitization edits, approve/reject/return
- **Targeted disclosure**: restricted notification for owning institution only
- **Publication**: approved sanitized records appear in a “feed” view (OTX is mocked)
- **Audit log**: append-only lifecycle events

## Quickstart

1) Create a virtualenv and install deps:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2) Run the app:

```bash
uvicorn app.main:app --reload
```

3) Open:

- Submitter UI: `http://127.0.0.1:8000/submit`
- Analyst UI: `http://127.0.0.1:8000/analyst/queue`
- Feed (sanitized): `http://127.0.0.1:8000/feed`
- Targeted disclosures (institution-restricted): `http://127.0.0.1:8000/disclosures`
- API docs: `http://127.0.0.1:8000/docs`

## Logging in for the clickable UI (single-person demo)

Go to `http://127.0.0.1:8000/login` and select a demo user. This stores the API key in a cookie so you can click through the UI without a header extension.

## Demo accounts

This MVP uses **header-based API keys** (no SSO/MFA here; it’s a prototype).

Send an `X-API-Key` header:

- Submitter (UN Millard): `submitter-millard-key`
- Submitter (UN Columbus): `submitter-columbus-key`
- Analyst (NONI): `analyst-noni-key`
- Admin: `admin-noni-key`

Example:

```bash
curl -H "X-API-Key: analyst-noni-key" http://127.0.0.1:8000/api/analyst/queue
```

## Data

SQLite DB is created automatically at `./tightwave.db`.

