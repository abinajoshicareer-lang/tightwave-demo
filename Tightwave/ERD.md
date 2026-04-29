Here is a draw.io-friendly ERD list with entities, PKs, FKs, and relationships based on the report. You can directly use this to draw your Crow’s Foot ERD.

1. INSTITUTION

PK

Institution_ID

Attributes

Institution_Name
Institution_Type
Email_Domain
Hostname_Convention
Subscription_Status
2. SUBMITTER

PK

Submitter_ID

FK

Institution_ID → INSTITUTION.Institution_ID

Attributes

Submitter_Name
Submitter_Email
Submitter_Role
3. ANALYST

PK

Analyst_ID

Attributes

Analyst_Name
Analyst_Email
Analyst_Role
4. SUBMISSION

PK

Submission_ID

FK

Submitter_ID → SUBMITTER.Submitter_ID
Analyst_ID → ANALYST.Analyst_ID

Attributes

Submission_Timestamp
IOC_Type
IOC_Value
Observed_Behavior_Description
Internal_Reference_Identifier
Confidence_Rating
Threat_Actor_Campaign_Attribution
Recommended_Defensive_Action
Targeted_Disclosure_Flag
STIX_Bundle_Reference
5. PII_FLAG

PK

Flag_ID

FK

Submission_ID → SUBMISSION.Submission_ID

Attributes

Field_Name
Flagged_Value
Detection_Rule
Flag_Status
6. SANITIZATION_ACTION

PK

Sanitization_Action_ID

FK

Submission_ID → SUBMISSION.Submission_ID
Analyst_ID → ANALYST.Analyst_ID

Attributes

Field_Modified
Original_Value
Sanitized_Value
Reason_For_Action
Action_Timestamp
7. REVIEW_DECISION

PK

Review_ID

FK

Submission_ID → SUBMISSION.Submission_ID
Analyst_ID → ANALYST.Analyst_ID

Attributes

Review_Timestamp
Review_Decision
Rejection_Amendment_Rationale
8. APPROVED_IOC

PK

Approved_IOC_ID

FK

Submission_ID → SUBMISSION.Submission_ID

Attributes

Publication_Timestamp
IOC_Type
Sanitized_IOC_Value
Sanitized_Observed_Behavior_Description
Confidence_Rating
Threat_Actor_Campaign_Attribution
Sanitized_Recommended_Defensive_Action
OTX_Pulse_ID
9. TARGETED_DISCLOSURE

PK

Disclosure_ID

FK

Submission_ID → SUBMISSION.Submission_ID
Institution_ID → INSTITUTION.Institution_ID

Attributes

Asset_Identifier
Disclosure_Timestamp
Acknowledgment_Status
Acknowledgment_Timestamp
10. AUDIT_LOG

PK

Audit_Log_ID

FK

Submission_ID → SUBMISSION.Submission_ID
Analyst_ID → ANALYST.Analyst_ID

Attributes

Event_Type
Event_Timestamp
Event_Summary
11. SUBSCRIBER_REGISTRY

PK

Subscriber_ID

FK

Institution_ID → INSTITUTION.Institution_ID

Attributes

Subscription_Start_Date
Subscription_End_Date
Credential_Status
Relationships to draw
INSTITUTION to SUBMITTER
One INSTITUTION can have many SUBMITTERS
One SUBMITTER belongs to one INSTITUTION

Crow’s Foot:
INSTITUTION 1 —— M SUBMITTER

INSTITUTION to TARGETED_DISCLOSURE
One INSTITUTION can receive many TARGETED_DISCLOSURE records
Each TARGETED_DISCLOSURE belongs to one INSTITUTION

Crow’s Foot:
INSTITUTION 1 —— M TARGETED_DISCLOSURE

INSTITUTION to SUBSCRIBER_REGISTRY
One INSTITUTION can have one or many subscription records
Each SUBSCRIBER_REGISTRY record belongs to one INSTITUTION

Crow’s Foot:
INSTITUTION 1 —— M SUBSCRIBER_REGISTRY

SUBMITTER to SUBMISSION
One SUBMITTER can create many SUBMISSIONS
Each SUBMISSION is created by one SUBMITTER

Crow’s Foot:
SUBMITTER 1 —— M SUBMISSION

ANALYST to SUBMISSION
One ANALYST can review many SUBMISSIONS
Each SUBMISSION is reviewed by one ANALYST

Crow’s Foot:
ANALYST 1 —— M SUBMISSION

You can make this relationship optional on the SUBMISSION side if a submission is not yet reviewed.

SUBMISSION to PII_FLAG
One SUBMISSION can have many PII_FLAGS
Each PII_FLAG belongs to one SUBMISSION

Crow’s Foot:
SUBMISSION 1 —— M PII_FLAG

SUBMISSION to SANITIZATION_ACTION
One SUBMISSION can have many SANITIZATION_ACTIONS
Each SANITIZATION_ACTION belongs to one SUBMISSION

Crow’s Foot:
SUBMISSION 1 —— M SANITIZATION_ACTION

ANALYST to SANITIZATION_ACTION
One ANALYST can perform many SANITIZATION_ACTIONS
Each SANITIZATION_ACTION is performed by one ANALYST

Crow’s Foot:
ANALYST 1 —— M SANITIZATION_ACTION

SUBMISSION to REVIEW_DECISION
One SUBMISSION has one REVIEW_DECISION
One REVIEW_DECISION belongs to one SUBMISSION

Crow’s Foot:
SUBMISSION 1 —— 1 REVIEW_DECISION

If you want to allow “not reviewed yet,” you can show it as:
SUBMISSION 1 —— 0..1 REVIEW_DECISION

ANALYST to REVIEW_DECISION
One ANALYST can make many REVIEW_DECISIONS
Each REVIEW_DECISION is made by one ANALYST

Crow’s Foot:
ANALYST 1 —— M REVIEW_DECISION

SUBMISSION to APPROVED_IOC
One SUBMISSION may create zero or one APPROVED_IOC
One APPROVED_IOC comes from one SUBMISSION

Crow’s Foot:
SUBMISSION 1 —— 0..1 APPROVED_IOC

SUBMISSION to TARGETED_DISCLOSURE
One SUBMISSION may create zero or one TARGETED_DISCLOSURE
One TARGETED_DISCLOSURE comes from one SUBMISSION

Crow’s Foot:
SUBMISSION 1 —— 0..1 TARGETED_DISCLOSURE

SUBMISSION to AUDIT_LOG
One SUBMISSION can have many AUDIT_LOG entries
Each AUDIT_LOG entry belongs to one SUBMISSION

Crow’s Foot:
SUBMISSION 1 —— M AUDIT_LOG

ANALYST to AUDIT_LOG
One ANALYST can be associated with many AUDIT_LOG entries
Each AUDIT_LOG entry may be linked to one ANALYST

Crow’s Foot:
ANALYST 1 —— M AUDIT_LOG

Best version to draw for class

If you want a cleaner ERD, use these core entities only:

INSTITUTION
SUBMITTER
ANALYST
SUBMISSION
APPROVED_IOC
TARGETED_DISCLOSURE
AUDIT_LOG

Optional detailed entities:

PII_FLAG
SANITIZATION_ACTION
REVIEW_DECISION
SUBSCRIBER_REGISTRY

That way your diagram looks complete but not overcrowded.

Recommended placement in draw.io

Use this layout:

Put SUBMISSION in the center
Put SUBMITTER on the left of SUBMISSION
Put INSTITUTION above SUBMITTER
Put ANALYST on the right of SUBMISSION
Put APPROVED_IOC below SUBMISSION
Put TARGETED_DISCLOSURE below-right
Put AUDIT_LOG below-left
Put PII_FLAG, SANITIZATION_ACTION, and REVIEW_DECISION around SUBMISSION if you want more detail
Small correction for academic clarity

Because this report is process-heavy, some things like PII_FLAG, SANITIZATION_ACTION, and REVIEW_DECISION can also be treated as process records instead of strong entities. So if your instructor wants a more traditional ERD, the safest version is the simplified one.

Here is the simplest final ERD set I would recommend for submission:

INSTITUTION
SUBMITTER
ANALYST
SUBMISSION
APPROVED_IOC
TARGETED_DISCLOSURE
AUDIT_LOG