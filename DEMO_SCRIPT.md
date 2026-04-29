# Demo Script (My Point of View) — TIGHTWAVE (NONI‑UCTISS) Working Model

## What I’m demoing
I built a working model of **PROJECT TIGHTWAVE** (NONI‑UCTISS), a centralized cyber threat intelligence sharing system for the **University of Nebraska System** member institutions, mediated by **NONI**.

In class, I’m going to show the end-to-end workflow:

- **Submission** of structured IOC data
- **Automated PII/hostname flagging**
- **NONI analyst review + sanitization**
- **Targeted disclosure** (restricted to owning institution)
- **Publication** to a sanitized “feed” (OTX is mocked in this MVP)
- **Auditability** of key lifecycle actions

---

## The problem (why this exists)
Today, cyber threat indicators (IOCs) often get shared via ad hoc emails, screenshots, and unstructured messages. That creates:

- **No consistent format**
- **No persistent record / institutional memory**
- **FERPA/PII risk** from accidental disclosure
- **Delays and inconsistent actionability**

TIGHTWAVE fixes this by creating a structured, NONI‑mediated process that shares **sanitized intelligence** broadly while routing **sensitive asset identifiers only to the owning institution**.

---

## What this working model includes (MVP scope)
This demo implements the core system processes described in our design document:

- **Standardized IOC submission**
  - Submitter enters structured fields (IOC type/value + context).
- **Automated pre-flagging (PII + hostnames)**
  - The system flags likely sensitive strings (emails, names, student-ID-like patterns, hostnames).
- **NONI analyst review + sanitization**
  - Analyst sees the flags, edits/redacts, and makes a decision: approve / reject / return.
- **Targeted disclosure**
  - When a submission includes a compromised internal asset, the **asset identifier is never published** to the general feed.
  - It is routed only to the **owning institution** through the targeted disclosure view.
- **Feed publication (mocked OTX)**
  - Approved sanitized records appear in a “feed” view (represents a private OTX pulse in the real system).
- **Audit trail**
  - Key lifecycle events are recorded (intake, review, sanitization, approval, publication, disclosure, acknowledgment).

### Not included in this MVP (by design)
- Real institutional **SSO/MFA** (this demo uses a simple demo login)
- **Splunk export** integration (future phase)
- Real AlienVault **OTX API** publishing (mocked for demo)
- Endpoint detection tools, SIEM integrations, Splunk environment integration

---

## Roles (who does what)
This is a **single-person demo**, but the system still enforces role separation.

- **Campus Submitter (Institution Analyst)**
  - Submits IOCs + context
  - Views their submission status
  - Can only see targeted disclosures for their institution (when applicable)
- **NONI Analyst**
  - Reviews queued submissions
  - Performs sanitization edits
  - Approves / rejects / returns for amendment
  - Routes targeted disclosure when needed
- **Subscribers**
  - Consume the sanitized feed (in production: private OTX feed subscription)

---

## Key security + compliance points I will emphasize
- **FERPA/PII protection**
  - Sensitive content is flagged automatically and reviewed by NONI analysts before publication.
- **Data separation**
  - The **general feed** contains only **sanitized** intelligence.
  - **Asset identifiers** are restricted and shared only via targeted disclosure.
- **Role-based access control**
  - Submitters can’t access analyst pages.
  - Analysts can review and publish.
- **Auditability**
  - The system maintains a record of key lifecycle actions.

---

## What data the system handles (plain language)
A submission includes:

- **Submission ID** (auto-generated like `NONI-YYYYMMDD-0001`)
- **IOC type** (IP, domain, URL, hash, email, YARA/Sigma rules)
- **IOC value**
- **Observed behavior description** (most likely to contain PII by accident)
- Optional: **confidence**, **attribution**, **recommended action**
- Optional (if targeted disclosure is needed):
  - **Asset identifier** (email/hostname/account) — **never published to feed**
  - Owning institution (can be selected or auto-suggested)

---

## Demo setup (how I run it)
From the `Demo` folder:

```bash
source .venv/bin/activate
uvicorn app.main:app --reload --port 8000
```

Open in browser:

- Home: `http://127.0.0.1:8000/`
- Login: `http://127.0.0.1:8000/login`

If I see “address already in use”, it means the server is already running on port 8000 (so I don’t start a second instance).

---

## Live demo walkthrough (what I do step-by-step)

### Step A — Submit a new IOC (as a campus submitter)
1) Go to `/login` and choose **`submitter_millard`**.
2) Go to `/submit` and enter a sample IOC:

- **IOC Type**: IP Address
- **IOC Value**: `203.0.113.77`
- **Observed Behavior**: include something that triggers flags, for example:
  - `User John Doe reported phishing from john.doe@unc.edu on host1.unc.edu`
- **Targeted Disclosure Flag**: checked
- **Asset Identifier**: `student123@unc.edu`
- (Optional) **Confidence**: 80

3) Submit the form.
4) On the status page, show:
   - **Submission ID**
   - Status = **Queued**
   - **Automated flags** (emails/names/hostnames)

What I say: “This is standardized intake plus automated pre-flagging to reduce FERPA risk and focus analyst attention.”

---

### Step B — Review + sanitize (as NONI analyst)
1) Go to `/login` again and switch to **`analyst_noni`**.
2) Open `/analyst/queue`.
3) Click **Review** on the queued submission.
4) Apply sanitization:
   - In **Replacement map JSON**, paste something like:

```json
{"john.doe@unc.edu":"[redacted]","John Doe":"[redacted]","host1.unc.edu":"[redacted-host]"}
```

   - In **Sanitization actions applied**, document what changed (audit trail), for example:
     - `Observed Behavior: redacted email/name/hostname`
5) Set the disclosure owner (example): `UNC` (or leave it blank to let it auto-route).
6) Decision: **Approved**
7) Click **Save decision**.

What I say: “This is the mandatory compliance checkpoint before anything is published system-wide.”

---

### Step C — Show publication to feed + targeted disclosure
1) Open `/feed`:
   - Show the approved record is visible
   - Emphasize: **no asset identifiers appear here**
2) Open `/disclosures`:
   - Show the restricted asset identifier + owning institution
   - Click **Acknowledge** (simulates the owning institution confirming receipt)

What I say: “Everyone gets the threat intel; only the owning institution gets the sensitive internal identifier.”

---

## What “success” looks like in this demo
By the end, I have shown:

- A campus analyst can submit a standardized IOC record
- The system flags likely PII automatically
- A NONI analyst sanitizes and approves
- The **sanitized** record appears in the feed
- If applicable, targeted disclosure delivers the **unredacted asset identifier** only to the owning institution
- The workflow is controlled, role-scoped, and auditable

---

## Limitations (what I say if asked)
This is a working model to demonstrate the workflow and controls. A production deployment would add:

- Institutional **SSO/MFA**
- Real **OTX API** publishing to a private pulse
- Optional **Splunk/STIX/TAXII** ingestion/consumption
- Analytics and IOC correlation across the historical dataset

---

## Closing message
“This demo shows how TIGHTWAVE replaces ad hoc email-based threat sharing with a secure, structured workflow: rapid sharing of actionable IOCs, FERPA-safe sanitization, targeted disclosure to protect institutional confidentiality, and a persistent record of cross-institutional threat activity.”

