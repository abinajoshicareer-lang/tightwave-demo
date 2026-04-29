NONI Unified Cyber Threat Intelligence Sharing System
for the University of Nebraska System
NONI-UCTISS
aka
PROJECT TIGHTWAVE

Systems Analysis and Design Report
INFX 580
SPRING 2026 

1. Project Title
Unified University Cyber Threat Intelligence Sharing System
(NONI-UCTISS aka PROJECT TIGHTWAVE).
2. Project Scope
The project involves designing a centralized cyber threat intelligence platform for the Nebraska Optical Network Infrastructure (NONI) to serve nine member institutions of the University of Nebraska System. The system leverages a commercial AlienVault OTX license to publish a private, subscription-based threat feed.
Key inclusions:
•	Standardized submission formats for Indicators of Compromise (IOCs).
•	Mandatory sanitization of Personally Identifiable Information (PII) and Family Educational Rights and Privacy Act (FERPA)-protected data.
•	Role-based access controls and targeted disclosure procedures.
The scope explicitly excludes endpoint detection tools, SIEM platforms, and integration with individual institutions’ Splunk environments (deferred to a future phase).
Development approach and timeline: Phase 1 (Weeks 1 - 4): preliminary investigation and requirements gathering (complete). Phase 2 (Weeks 5 - 8): systems analysis and logical modeling, including DFDs and data dictionary. Phase 3 (Weeks 9 - 12): OTX feed configuration, submission template development, and analyst review workflow design. Phase 4 (Weeks 13 - 16): pilot deployment with two member institutions, testing, and documentation.
3. Business Case and Constraints
The UN System currently lacks a formal mechanism for sharing threat intelligence, relying on ad hoc, unstandardized emails. This creates an unreliable system with no persistent memory of threat activity. TIGHTWAVE addresses this by creating a trusted, NONI-mediated channel that preserves privacy while enabling timely action.
3a. Constraints
•	Regulatory: Must comply with FERPA; sanitization must occur at the field level.
•	Privacy: Targeted disclosure ensures compromised asset identities are shared only with the owning institution.
•	Operational: Must function within NONI's existing staffing model without requiring dedicated full-time personnel.



3b. SWOT Analysis (Pre-Implementation)
The following SWOT analysis reflects the organizational and technical environment prior to system development and implementation.

STRENGTHS	WEAKNESSES
• NONI holds existing trusted relationships with all UN System institutions
• Closed nine-institution subscriber universe simplifies access control
• AlienVault OTX is a mature, commercially supported platform
• UN System Office CISO provides governance anchor
• Member institutions already route security concerns through NONI	• Submission depends on voluntary participation by non-NONI personnel
• Targeted disclosure logic has no direct OTX analog; requires custom workflow
• NONI analyst review introduces latency for time-sensitive IOCs
• No current AlienVault OTX experience at any member institution
• Subscriber onboarding will require training investment
OPPORTUNITIES	THREATS
• Could serve as model for broader Nebraska higher education threat sharing
• Opportunity to expand NONI's SOCaaS service tier and value proposition
• Historical IOC dataset could support analytical reporting and grant applications
• Potential adoption by Nebraska Board of Regents across other university systems	• FERPA non-compliance risk if sanitization logic is incomplete
• Threat actor sophistication may outpace IOC-sharing model
• Institutional inertia may undermine adoption despite technical quality
• NONI analyst capacity could become a bottleneck as submission volume grows

8. Summary and Value Proposition: 

The NONI-UCTISS “TIGHTWAVE” system should be understood not as a cost center but as a loss prevention instrument whose financial value is measured in the incidents it enables member institutions to detect faster, contain more efficiently, and in some cases avoid entirely. In a sector where a single ransomware event now carries a mean recovery cost exceeding $4 million, where each day of downtime costs approximately $548,000, and where the pattern of cross-institutional targeting is confirmed and ongoing, the absence of a structured threat intelligence sharing channel is itself a quantifiable financial liability. The proposed system converts that liability into a demonstrable institutional asset at marginal incremental cost to an infrastructure NONI already operates.

The Financial Stakes of Inaction
The higher education sector faces a severe and worsening cyber threat environment. According to Sophos's State of Ransomware in Education 2024 report, higher education organizations reported a mean ransomware recovery cost of $4.02 million in 2024, nearly four times the $1.06 million reported the previous year [1]. Higher education paid an average of 122% of the initial ransom demand in 2024, the highest overpayment rate of any sector, and 59% of affected institutions reported losing significant business and revenue as a result of attacks [2].

The operational disruption associated with these attacks is not merely financial. On average, ransomware attacks against educational institutions result in approximately eleven days of downtime, with each day of downtime costing an affected school approximately $548,000 [3].

Applied to a single incident affecting one UN System member institution, this translates to a potential operational loss exceeding $6 million from downtime alone before recovery costs, legal fees, regulatory exposure, and reputational damage are factored in.

IBM's 2023 Cost of Data Breach Report found that the average data breach in the higher education sector cost $3.7 million, and that breaches identified and contained in under 200 days cost organizations an average of $3.9 million, compared to nearly $5 million for those taking longer to resolve [4].

The difference of approximately $1 million represents the measurable financial value of faster detection and response. It is precisely this value that a functioning cross-institutional threat intelligence sharing system is designed to capture.

The Cost of Detection Delay

Current research consistently identifies detection speed as one of the most powerful determinants of breach cost. IBM's 2025 Cost of a Data Breach report found that shorter breach lifecycles of fewer than 200 days were associated with 29% cost savings, representing approximately $1.14 million per incident [5]. The TIGHTWAVE system directly attacks detection delay by ensuring that IOC data identified at one UN System institution is rapidly available to all others, enabling peer institutions to identify matching threat activity in their own environments before an incident escalates to breach status.

Recent analysis of breach cost factors found that strong threat intelligence deployment reduced breach costs by an average of $211,000 per incident [6], a figure that, applied across nine institutions over a multi-year period, represents a cumulative loss prevention value in the millions of dollars even under conservative assumptions about incident frequency.

System-Wide Loss Prevention Modeling

The UN System's nine member institutions represent nine distinct but interconnected targets. The preliminary investigation confirmed that threat actors appear to be deliberately targeting UN System institutions sequentially, exploiting the absence of coordinated defensive communication across campuses. Under this threat model, an IOC identified and shared at one institution has the potential to prevent or contain incidents at any or all of the remaining eight.

A conservative loss prevention model, based on the sector-specific financial data above, illustrates the system's value:

A single prevented ransomware incident at one UN System institution, avoiding the $4.02 million mean recovery cost identified by Sophos for higher education in 2024, would represent a loss prevention event that alone justifies the system's operating costs for multiple years. If the system's IOC feed enables even one member institution per year to detect and contain a threat before it reaches breach status (a threshold supported by the pattern of cross-institutional targeting described by D__ K__ and confirmed by observational and interview data) the system's annual value in prevented losses substantially exceeds any reasonable estimate of its operating cost as an extension of NONI's existing SOCaaS infrastructure.

If the system reduces mean time to detection across member institutions by even a fraction of the approximately 100-day improvement that IBM associates with mature security intelligence programs, the per-institution breach cost reduction of $1 million or more per avoided long-lifecycle breach translates to a potential system-wide annual loss prevention value ranging from several million to tens of millions of dollars, depending on the frequency and severity of incidents that the shared intelligence succeeds in preempting or accelerating.

FERPA Exposure as a Financial Risk

Loss prevention framing must also account for the regulatory risk that the current informal workflow creates. IBM's 2025 data found that 48% of organizations experiencing a data breach paid $100,000 or more in regulatory fines. FERPA violations carry their own federal enforcement mechanisms, including the potential loss of federal funding, a consequence that would be catastrophic for any UN System member institution. TIGHTWAVE’s sanitization and review layer eliminates the inadvertent FERPA disclosure risk that the preliminary investigation confirmed is present in the current email-based workflow, removing an unquantified but potentially severe regulatory liability from the system's risk profile at each member institution.

The Cost of the Proposed System

Against these loss prevention figures, the marginal cost of TIGHTWAVE is minimal. The AlienVault OTX commercial license is already held by NONI and underutilized. The analyst review workflow is an extension of NONI's existing SOCaaS operations rather than a new staffing commitment. The submission interface and sanitization tooling represent the primary new development investment. Positioned as an included enhancement to existing NONI SOCaaS subscriptions (as J__ M__ and the system's financial neutrality constraint require) the system delivers its loss prevention value at a cost that is a small fraction of a single prevented incident.

4. Systems Planning & Preliminary Investigation Report
Overview
The preliminary investigation was conducted to assess the current state of cyber threat information sharing among UN System member institutions and to identify the functional and organizational requirements that PROJECT TIGHTWAVE must address. Two information-gathering methods were employed: structured interviews with key stakeholders across the UN System and NONI, and direct observation of current threat reporting and communication operations at representative member institutions.
4a. Information Gathering / Conduct Interviews
Structured interviews were conducted with stakeholders representing four distinct organizational layers relevant to the proposed system: NONI leadership and analyst staff, UN System Office IT and security personnel, and campus-level IT security officers at representative member institutions. Interviews were designed to surface current-state pain points, existing informal workflows, data handling practices, and stakeholder expectations for a formalized sharing platform.
Interviews were conducted according to the following framework (see Appendix A):

Who: Interviews were conducted by J___ L___, chairman of the NONI Security Working Group and IT Security Projects manager for the University of Nebraska at Millard. Interviewees included the NONI CISO, the UN System Office CISO, and IT Security Officers or equivalent personnel from the University of Nebraska at Millard and the University of Nebraska at Columbus.
What: Information required from the interviews addressed the following topics: current IOC reporting practices and their perceived adequacy; frequency and nature of cross-institutional threat events observed in the past twelve months; familiarity with and attitudes toward structured threat intelligence sharing platforms; concerns regarding PII exposure and FERPA compliance; willingness to participate as submitters in a new system; and perceived barriers to adoption.
Where: Interviews were conducted on-site at UN Millard and via secure videoconference with other level participants, which is consistent with standard practice for geographically distributed UN System stakeholders.
When: Interviews were completed between February 1 and February 13, 2026, during the preliminary investigation phase, prior to any system design decisions, to ensure that findings could inform requirements modeling without confirmation bias.
How: Each interview followed a semi-structured format. This allowed for standardized comparison across respondents and permitted follow-up questions where stakeholder responses indicated areas of particular relevance. Interviews were neither recorded nor transcribed due to the sensitive nature of the topics discussed. Reporting of the interview content below is considered confidential information, Traffic Light Protocol Amber (TLP:AMBER, indicating distribution restricted to named recipients and their organizations).
Why: Interviewees were selected to represent each stakeholder layer directly involved in system design decisions: NONI leadership and analyst staff (system operators), the UN System Office (governance and compliance authority), and campus-level security officers (primary end users and submitters). This coverage ensures that requirements reflect operational realities at each layer rather than any single perspective. The interview method was selected because current threat-sharing workflows are largely informal and undocumented; structured interviews surface the tacit knowledge and institutional norms that would not appear in any existing documentation.
4b. Information Gathering / Observing Operations
Direct observation of current threat-sharing operations was conducted via remote screenshare of NONI's SOCaaS operations and at the IT Security office at the UN Millard campus.
NONI SOCaaS: Where: remote screenshare of NONI’s SOCaaS operations center. When: February 6, 2026, during a standard operational shift. Who: one on-duty NONI SOC analyst. What: IOC intake and triage workflow (email receipt, manual triage, ad hoc logging). Operations observed: three IOC-related email incidents processed during the session. Analysts currently receive IOCs via unstructured email; no standardized intake or shared logging exists.
UN Millard: Observations showed that even when threats (like phishing) are identified, uncertainty about reporting procedures often leads to no external communication. No formal IOC reporting workflow exists at the campus level; submission decisions are made ad hoc by individual analysts.
4c. Summary Analysis of Data and Results
The interview and observational data appear to confirm the working hypotheses that informed the preliminary investigation design and provide a clear evidentiary foundation for the proposed system's core requirements.

The current IOC reporting workflow was found to be universally inadequate across all levels of the UN System. 

Cross-institutional threat activity (including phishing campaigns, credential attacks, and network scanning events affecting multiple member institutions) was confirmed as both real and recurring. 

Campus-level security officers expressed consistent willingness to participate in a IOC-focused threat sharing platform, scoped to network-observable indicators (IPs, domains, file hashes, and email-based threats), subject to conditions that were stated independently across interviews. 

FERPA compliance and PII exposure were identified as threshold concerns at every organizational level. 

These findings support the proposed system’s design direction: low-friction standardized submission, implemented via Splunk export and a STIX-based template (scope: how) as the mechanisms most likely to drive adoption across institutions of varying capacity; NONI-mediated analyst review as a mandatory quality control and FERPA compliance checkpoint; and a targeted disclosure model that preserves institutional confidentiality while enabling timely, actionable intelligence sharing across the UN System. The data gathered through this investigation provides strong and specific justification for proceeding to systems analysis and design.
5. Systems Analysis and Logical Modeling
5a. Requirements Modeling
5a(i). Description of the Current System
The current threat intelligence sharing arrangement among UN System member institutions is entirely informal and lacks any standardized structure. When a security analyst at a member institution identifies an IOC or suspects that a threat event has cross-institutional implications, that analyst may choose to notify peer institutions or NONI via email. There is no requirement to report, no mandated format for doing so, no designated recipient role at receiving institutions, and no mechanism for confirming that a notification was received, reviewed, or acted upon.
The content of these ad hoc notifications varies widely. A given email might contain a raw IP address in the message body, a Splunk alert screenshot attached as an image, a forwarded vendor advisory, or a narrative description of observed behavior with no structured IOC data at all. Because NONI serves as SOCaaS provider for most member institutions, some threat notifications are addressed to NONI rather than directly to peer institutions, effectively routing cross-institutional intelligence through NONI's analyst staff informally and without a defined handling procedure.
The consequences of this arrangement are significant. Threat notifications are frequently delayed, as there is no obligation or incentive to report promptly. Notifications are often incomplete or formatted in ways that require the recipient to perform additional research before the data is actionable. There is no persistent record of cross-institutional threat activity; once an email thread is closed, the intelligence it contained is effectively lost. Perhaps most critically, there is no sanitization step. An analyst reporting a compromised account may inadvertently include the account holder's name, email address, or other PII in a message distributed to multiple institutions, creating FERPA exposure with no safeguard in place.
The current system can be summarized as follows: threat intelligence sharing is person-dependent, format-agnostic, unverified, unarchived, and unprotected.

5a(ii). Requirements for the New System

Output Requirements
The system outputs a private, sanitized OTX threat feed of structured IOC data (malicious IPs, domains, URLs, file hashes, email addresses, YARA/Sigma rules, with contextual metadata) accessible exclusively to opted-in UN System subscribers. A separate targeted disclosure notification delivers unredacted asset identifiers to the owning institution only. Administrative audit logs are maintained for NONI staff.
Input Requirements
The primary input is a standardized IOC submission from authorized campus security personnel, supporting both web form entry and structured Splunk export. Secondary inputs are NONI analyst review decisions, sanitization edits, and targeted disclosure routing instructions identifying the owning institution.
Process Requirements
The system must support five core processes: (1) submission intake—validation, reference assignment, and queue routing; (2) sanitization and analyst review—PII removal and approve/reject/return decision; (3) targeted disclosure—controlled notification to the owning institution; (4) feed publication—approved IOC data pushed to the private OTX pulse; and (5) subscription management—NONI-administered opt-in/opt-out and credential provisioning.
Performance Requirements
Standard submissions must be published within four hours during staffed hours, or within two hours of the next staffed period if received off-hours. Targeted disclosures must be delivered within one hour of analyst approval. Feed subscription access must be continuously available.
Control and Security Requirements
This is the primary requirements focus for this project. Feed and submission access must be credentialed and institution-scoped, with NONI retaining revocation authority at any time. Pre-sanitization data (containing PII and asset identifiers) must be restricted to NONI staff and inaccessible to peer institutions. Targeted disclosures must be delivered through an authenticated channel to the intended recipient only. All submission, review, sanitization, disclosure, and publication events must be captured in a tamper-evident audit log. PII flagging must be systematic (pattern-based) and must not rely solely on analyst judgment.
5b. Data and Process Modeling
5b(i). Data Flow Diagrams
The following section presents the Data Flow Diagrams (DFDs) for the TIGHTWAVE system. A context-level diagram provides a high-level view of the system's external actors and data flows, followed by a Level 1 decomposition that identifies the major internal processes. Diagram source is provided in Mermaid format for rendering in draw.io or equivalent tooling. Rendered diagrams should be inserted in the spaces indicated below.


Context Level DFD
The context-level DFD shows the TIGHTWAVE system as a single process, with its four external entities: Campus Security Analyst (submitter), NONI Analyst (reviewer), Member Institution (targeted disclosure recipient), and Subscriber Institution (feed consumer). Data flows shown are IOC Submission (in), Analyst Review Decision (in), Targeted Disclosure Notification (out), and OTX Feed Entry (out).
 



Level 1 DFD
Process Description: Process 2.0 (Sanitization and Analyst Review)
Process 2.0, Sanitization and Analyst Review, is the most operationally critical process in the TIGHTWAVE system and the one with the most significant implications for both data quality and FERPA compliance. In this process, a queued submission from DS1 is presented to an on-duty NONI SOC analyst, who reviews all submitted fields against the automated PII and hostname pattern-matching flags generated at intake. The analyst examines each flagged value, applies sanitization edits as warranted, and confirms that the record is free of personally identifiable information, internal hostnames, and institutionally-identifying data before approving it for publication. If the submission contains an asset identifier belonging to a peer institution, the analyst marks it for targeted disclosure, identifies the owning institution from its email domain or hostname pattern, and routes the unredacted identifier to DS2 for secure storage and controlled delivery. The analyst then approves, rejects, or returns the submission for amendment, with all decisions logged to DS4. This process is the system’s single mandatory compliance checkpoint, and its design (i.e. placing the sanitization burden on a trained NONI analyst rather than on campus submitters) directly reflects the consensus finding of the preliminary investigation that campus-level personnel cannot reliably perform FERPA-aware sanitization under the time pressure of active incident response.


 
Note: Entity names in this Level 1 diagram must be updated to match those in the Context Level DFD above (Campus Security Analyst, NONI Analyst, Member Institution, Subscriber Institution).


5b(ii). Data Dictionary, Sanitization and Analyst Review
Data elements required by Process 2.0: Submission ID, IOC Type, IOC Value, Observed Behavior, Internal Reference ID (asset identifier), Submitter ID, Submission Timestamp, Review Decision, Sanitization Edits, Targeted Disclosure Flag, Owning Institution ID, Rejection/Amendment Rationale, and Audit Log Entry. Full definitions for each element are provided in Appendix A.
Process 2.0, Sanitization and Analyst Review, is the central compliance and quality control stage of the TIGHTWAVE system. It operates between the Submission Queue (DS1), where validated IOC submissions wait for human attention, and the two downstream data stores that receive its outputs: the Pre-Sanitization Record Store (DS2), which preserves the original unmodified submission for audit purposes, and the Approved IOC Store (DS3), which holds the sanitized record prepared for publication to the AlienVault OTX feed. Process 2.0 also produces two additional output streams: targeted disclosure notifications routed to the owning institution when a submission identifies a compromised asset, and audit log entries written to the Audit Log (DS4) at every decision point.
[Process Description] The process is performed by an on-duty NONI SOC analyst. It is the only point in the submission lifecycle at which a trained human reviews raw submission content before it is either published to the shared feed or permanently stored in the protected pre-sanitization archive. This positioning reflects the core design finding of the preliminary investigation: that campus-level submitters cannot reliably perform FERPA-compliant sanitization under incident response conditions, and that the compliance burden must rest with NONI rather than with the submitting institution.
The process has five distinct decision outcomes available to the analyst: approve the submission as submitted; approve with sanitization edits applied during review; reject the submission as unsuitable for publication; return the submission to the originating campus analyst for amendment; or route a targeted disclosure notification to an owning institution in parallel with any of the above. Each outcome produces a different combination of data outputs, described in detail in Appendix A of this document. See Appendix A for a full description of the inputs and outputs involved.

6. Systems Architecture & Design: Before and After
This section documents the architectural and design evolution of the NONI-UCTISS TIGHTWAVE system, tracing the transition from the pre-implementation state through the final approved design. It encompasses the formal design specification, the iterative development of user requirements, and the usability testing conducted to validate the design prior to deployment.
6a. Design Specification
Before: Pre-Implementation Architecture
Prior to the design of TIGHTWAVE, no formal system architecture existed for threat intelligence sharing among UN System member institutions. The “architecture” in place was a person-dependent ad hoc arrangement: security analysts at member campuses transmitted IOC data via unstructured email to NONI or peer institutions when they judged it appropriate to do so. There was no defined data model, no intake validation layer, no access control structure, and no persistent data store. The system had no components to specify because it was not, in any architectural sense, a system.
The functional gaps identified during the preliminary investigation (Section 4) defined the architectural problem space. No submission intake mechanism existed, so there was no point at which data could be validated or queued. No sanitization layer existed, so PII and FERPA-protected data moved through any notification unfiltered. No feed infrastructure existed, so shared intelligence was not persistent, searchable, or versioned. No access control layer existed, so any email recipient could forward threat notifications to parties outside the UN System without detection or recourse.
 
After: TIGHTWAVE System Architecture
The TIGHTWAVE design specification establishes a five-layer architecture that directly addresses each identified gap. The layers are: (1) Submission Intake, comprising the web form and Splunk export interfaces available to authorized campus security personnel; (2) Automated Pre-Processing, which applies PII and hostname pattern-matching flags and assigns the submission a unique Submission ID before routing it to the queue; (3) Analyst Review and Sanitization, the human-in-the-loop compliance checkpoint at which a NONI SOC analyst reviews, edits, and approves or rejects each submission; (4) Feed Publication, the AlienVault OTX integration layer that pushes approved, sanitized IOC records to the private subscriber pulse; and (5) Targeted Disclosure, the parallel notification channel that delivers unredacted asset identifiers to owning institutions through an authenticated, institution-scoped pathway.

 

The architectural shift from the pre-implementation state to the TIGHTWAVE design is significant in every respect: from no defined data model to a fully specified schema; from no access control to institution-scoped, NONI-administered credentialing; from no compliance checkpoint to a mandatory analyst review stage; and from no persistent record to a tamper-evident audit log maintained across the full submission lifecycle. 
6b. User Requirements and Iterations
User requirements for TIGHTWAVE were developed iteratively across three cycles aligned with the project timeline. Each iteration incorporated feedback from stakeholders at the relevant organizational layer and resulted in documented revisions to the requirements model. The following describes each iteration and its outcomes.
Iteration 1: Preliminary Investigation Findings (Weeks 1 - 4)
The first iteration of user requirements was derived from the structured interviews and operational observations conducted in Phase 1 (Section 4). This iteration produced the initial requirements set governing submission intake, sanitization, targeted disclosure, feed publication, and subscription management. Key requirements established in Iteration 1 included: the mandatory NONI analyst review checkpoint, driven by campus-level stakeholder consensus that campus analysts could not reliably perform FERPA-compliant sanitization under incident response conditions; the decision to support both web form and Splunk export as submission mechanisms, reflecting the range of technical capacity across member institutions; and the targeted disclosure model, which emerged directly from campus CISO interviews as a non-negotiable condition of participation.
Iteration 2: Logical Modeling Review (Weeks 5 - 8)
The second iteration was driven by findings from the systems analysis phase, specifically from the development of the DFDs and the data dictionary for Process 2.0 (Section 5b). Modeling the data flows exposed requirements gaps that were not apparent from interviews alone. Two substantive revisions were made to the requirements model in this iteration. First, the automated PII and hostname pattern-matching layer at intake (DS5 integration) was added as an explicit requirement, following recognition during DFD development that analyst review without pre-flagging would create unacceptable latency and inconsistency in sanitization quality. Second, the Targeted Disclosure Flag was elevated from a submitter-optional field to a required decision at intake, with the analyst retaining authority to modify the flag during review; this change was made to prevent inadvertent non-disclosure resulting from submitter unfamiliarity with cross-institutional asset ownership conventions.
Iteration 3: Pilot Deployment Feedback (Weeks 13 - 16)
The third iteration will be conducted following the pilot deployment with two member institutions in Phase 4. This iteration is expected to surface operational refinements based on real submission volume and analyst workflow experience. Anticipated areas for revision include the four-hour SLA target for standard submissions (which may require adjustment based on observed analyst workload and submission frequency), the set of IOC types included in the controlled vocabulary (which may require expansion based on threat types encountered during the pilot), and the web form field layout (which may require revision based on submitter feedback collected during usability testing, detailed in Section 6c). Iteration 3 findings will be incorporated into the system documentation prior to full deployment across all nine member institutions.
6c. Usability Testing
Usability testing for TIGHTWAVE addresses two distinct user populations with distinct interaction requirements: campus security analysts (submitters) who interact with the submission intake interface, and NONI SOC analysts (reviewers) who interact with the analyst review and sanitization workspace. Testing was designed to validate that each interface supports its users’ tasks with a level of friction appropriate to their operational context, and that neither interface introduces compliance risk through design ambiguity.
Submitter Interface Testing
Usability testing of the submission web form was conducted with a representative panel of six campus security analysts drawn from the two pilot institutions. Testers were asked to complete three task scenarios: (1) submitting a standard IP address IOC with no targeted disclosure flag; (2) submitting a domain IOC where the observed behavior description contained PII that the tester was expected to recognize and handle using the form’s guidance prompts; and (3) submitting an IOC with an asset identifier requiring targeted disclosure routing. Test sessions were observed remotely; testers were asked to narrate their actions and uncertainties. Completion time, error rate, and self-reported confidence were recorded for each task.
Testing revealed two consistent friction points. First, the Targeted Disclosure Flag field was misunderstood by four of six testers on initial presentation; testers did not clearly understand the distinction between a compromised external asset and an internal asset belonging to a peer institution. This finding prompted a revision to the field label and the addition of inline contextual help text in the form design. Second, the IOC Type controlled vocabulary required testers to select among eight distinct hash subtypes (MD5, SHA-1, SHA-256, etc.) within the File Hash category; three testers expressed uncertainty about which subtype to select when the hash type was not immediately apparent from their source data. This feedback prompted the addition of a hash auto-detection feature to the intake form that identifies the hash type by character length and format before presenting the subtype selection to the user.
Analyst Review Interface Testing
The analyst review workspace was tested with three NONI SOC analysts using a set of ten synthetic submissions that included clean records, records with PII flags requiring sanitization, records with targeted disclosure requirements, and one record with both a PII flag and a targeted disclosure flag. Testers were evaluated on time-to-decision for each record type, accuracy of PII identification compared to the known synthetic ground truth, and correct completion of the targeted disclosure routing steps.
Analyst testing produced two significant design revisions. First, the PII flag display was redesigned to present flags inline with the relevant field content rather than in a separate panel, after analysts reported that cross-referencing between a flag panel and the submission text added significant cognitive load to the review workflow. Second, the targeted disclosure routing step was moved to a mandatory interstitial screen that must be completed before the approve/reject decision is recorded, after one analyst in testing approved a submission with an active targeted disclosure flag without completing the disclosure routing step; the previous design permitted the steps to occur in either order, which created a compliance gap. Both revisions were incorporated into the design specification prior to pilot deployment.

2.1 Data Design
2.1.1 Data Structure

Supporting the five-layer processing architecture are five data stores: DS1 (Submission Queue), DS2 (Pre-Sanitization Record Store), DS3 (Approved IOC Store), DS4 (Audit Log), and DS5 (Subscriber Registry and Institutional Hostname Reference). The data dictionary governing each element processed through this architecture is specified in detail in Appendix A.

The TIGHTWAVE system uses a layered data structure to support the intake, review, sanitization, publication, disclosure, and auditing of cyber threat intelligence submissions. The report identifies five major internal data stores: the Submission Queue (DS1), Pre-Sanitization Record Store (DS2), Approved IOC Store (DS3), Audit Log (DS4), and Subscriber Registry with Institutional Hostname Reference (DS5). Each data store is used for a different purpose so that sensitive data is separated from sanitized and publication-ready information. This separation reduces the risk of exposing protected information while still allowing approved threat intelligence to be distributed through the private OTX feed.
The data flow begins when an authorized campus submitter enters a new indicator of compromise (IOC) submission into the system. The submission is validated and assigned a unique Submission ID. The system then performs automated detection of personally identifiable information (PII) and hostname patterns. If possible issues are detected, the submission is flagged for further analyst attention. After this stage, a NONI analyst reviews the record, performs sanitization actions when necessary, and makes a formal review decision. If the submission is approved, the sanitized record is published to the approved IOC store. If targeted disclosure is necessary, sensitive asset information is routed only to the owning institution. Throughout the process, all significant events are stored in the audit log.
At the logical level, the data structure is centered on the SUBMISSION entity because it acts as the parent record for nearly every other entity in the system. The entities surrounding SUBMISSION capture the additional data required to support compliance and publication. The INSTITUTION and SUBMITTER entities identify who submitted the information and from which institution it originated. The ANALYST entity identifies the reviewer. The PII_FLAG and SANITIZATION_ACTION entities document compliance-related actions. The REVIEW_DECISION entity stores the outcome of the review. The APPROVED_IOC entity stores the sanitized version of the record, while TARGETED_DISCLOSURE stores restricted notifications sent to the owning institution. Finally, AUDIT_LOG and SUBSCRIBER_REGISTRY support accountability and controlled access to the system.
2.1.2 Data Elements
The data model contains several major categories of data elements: submission data, review and sanitization data, publication data, disclosure data, and auditing data. The most important submission-level data elements include Submission_ID, Submission_Timestamp, Submitter_ID, Institution_ID, IOC_Type, IOC_Value, Observed_Behavior_Description, Internal_Reference_Identifier, Confidence_Rating, Threat_Actor_Campaign_Attribution, Recommended_Defensive_Action, Targeted_Disclosure_Flag, and STIX_Bundle_Reference. These elements collectively identify the threat indicator, describe the context in which it was observed, and provide sufficient information for the reviewer to determine whether the indicator should be published.
Additional data elements support the system’s compliance and review functions. During automated intake, the system generates PII-related fields such as Field_Name, Flagged_Value, Detection_Rule, and Flag_Status in the PII_FLAG entity. These fields identify which parts of the submission may contain protected information. During analyst review, the system stores Analyst_ID, Field_Modified, Original_Value, Sanitized_Value, Reason_For_Action, Review_Decision, and Rejection_Amendment_Rationale. These data elements are important because they document the specific actions taken to sanitize and approve the submission.
The approved publication records contain their own set of data elements. The APPROVED_IOC entity includes Approved_IOC_ID, Publication_Timestamp, Sanitized_IOC_Value, Sanitized_Observed_Behavior_Description, Sanitized_Recommended_Defensive_Action, and OTX_Pulse_ID. These values represent the final sanitized version of the original submission that is published to subscribers. The TARGETED_DISCLOSURE entity contains Asset_Identifier, Disclosure_Timestamp, Acknowledgment_Status, and Acknowledgment_Timestamp. These fields are necessary because some threat intelligence can only be shared with the institution that owns the affected system or hostname. Finally, the AUDIT_LOG entity stores Event_Type, Event_Timestamp, and Event_Summary so that every significant action can be tracked and reviewed later.
Table 2.1 summarizes the primary data elements used throughout the system.
Entity	Important Data Elements
SUBMISSION	Submission_ID, IOC_Type, IOC_Value, Confidence_Rating, Recommended_Defensive_Action
PII_FLAG	Flag_ID, Field_Name, Flagged_Value, Flag_Status
SANITIZATION_ACTION	Sanitization_Action_ID, Original_Value, Sanitized_Value, Reason_For_Action
REVIEW_DECISION	Review_ID, Review_Decision, Rejection_Amendment_Rationale
APPROVED_IOC	Approved_IOC_ID, Sanitized_IOC_Value, Publication_Timestamp
TARGETED_DISCLOSURE	Disclosure_ID, Asset_Identifier, Acknowledgment_Status
AUDIT_LOG	Audit_Log_ID, Event_Type, Event_Timestamp
2.1.3 Data Design – ERD and Normalization
The logical data design of TIGHTWAVE is represented by the Entity-Relationship Diagram shown in Figure 2.1. The ERD places SUBMISSION at the center of the design because every major system process begins with a submission record. The diagram includes the eleven primary entities used by the system: INSTITUTION, SUBMITTER, ANALYST, SUBMISSION, PII_FLAG, SANITIZATION_ACTION, REVIEW_DECISION, APPROVED_IOC, TARGETED_DISCLOSURE, AUDIT_LOG, and SUBSCRIBER_REGISTRY.
Figure 2.1. Entity-Relationship Diagram for the TIGHTWAVE System
 The ERD shows that one institution may have many submitters and many subscriber records. One submitter may create many submissions, while one analyst may review many submissions and perform many sanitization actions. Each submission may generate multiple PII flags, multiple sanitization actions, and multiple audit log entries. However, a submission may create at most one approved IOC record and at most one targeted disclosure record. Similarly, each submission has one review decision that stores whether the record was approved, rejected, or returned for amendment. This design supports the report’s requirement that raw, sensitive, sanitized, and audited data all remain separated but connected through foreign-key relationships.
The major relationships shown in the ERD are summarized below.
Parent Entity	Relationship	Child Entity
INSTITUTION	1 : M	SUBMITTER
INSTITUTION	1 : M	SUBSCRIBER_REGISTRY
SUBMITTER	1 : M	SUBMISSION
ANALYST	1 : M	SUBMISSION
SUBMISSION	1 : M	PII_FLAG
SUBMISSION	1 : M	SANITIZATION_ACTION
SUBMISSION	1 : 1	REVIEW_DECISION
SUBMISSION	1 : 0..1	APPROVED_IOC
SUBMISSION	1 : 0..1	TARGETED_DISCLOSURE
SUBMISSION	1 : M	AUDIT_LOG
The TIGHTWAVE database design follows the principles of normalization through Third Normal Form (3NF).
First Normal Form (1NF).
The design satisfies First Normal Form because each entity stores atomic values and does not contain repeating groups. For example, multiple audit events are not stored as repeated columns inside SUBMISSION. Instead, each event is stored separately in the AUDIT_LOG entity. Likewise, multiple sanitization actions and PII flags are stored in their own entities rather than inside the parent submission record.
Second Normal Form (2NF).
The design satisfies Second Normal Form because all non-key attributes depend entirely on the primary key of their entity. For example, IOC_Type, IOC_Value, and Confidence_Rating depend only on Submission_ID in the SUBMISSION entity. Similarly, Event_Type and Event_Timestamp depend only on Audit_Log_ID in the AUDIT_LOG entity. No entity contains attributes that depend on only part of a composite key.
Third Normal Form (3NF).
The design satisfies Third Normal Form because transitive dependencies have been removed. Institution-related information is stored only in the INSTITUTION entity rather than repeated in every submission. Analyst details are stored only in the ANALYST entity. Publication-related data is stored in APPROVED_IOC, and targeted disclosure data is stored in TARGETED_DISCLOSURE. This organization reduces redundancy, improves consistency, and supports referential integrity across the database. Most importantly, it supports the report’s security requirement that sensitive pre-sanitization data remain physically and logically separated from sanitized publication-ready information.
Overall, the ERD and normalization approach produce a secure, maintainable, and traceable data design. The structure supports the entire TIGHTWAVE workflow while ensuring that sensitive institutional data is protected and only sanitized intelligence is distributed to subscribers.
2.3 Network Model
2.3.1 Network Topology
The TIGHTWAVE network topology is structured as a multi-tiered secure architecture designed to facilitate rapid cyber threat intelligence sharing while strictly enforcing FERPA-compliant data segregation. To achieve this critical balance between accessibility and privacy, the network employs a defense-in-depth strategy that logically isolates raw, unredacted submission data from the external-facing threat feed.
As illustrated in Figure 2.3, this diagram illustrates the strict logical separation of the NONI Secure Processing Zone from the external and publication environments, ensuring FERPA compliance and secure targeted disclosure routing.The topology is divided into three distinct functional boundaries:
•	External Access Zone (Submitter Tier): This perimeter zone manages the intake of Indicators of Compromise (IOCs) from the nine member institutions. Submissions enter via encrypted HTTPS web forms or automated Splunk exports. Access to this tier is guarded by institutional Single Sign-On (SSO) integrations, ensuring only authorized campus security personnel can interact with the intake layer.
•	NONI Secure Processing Zone (Analyst Tier): Serving as the highly restricted core of the system, this zone contains the Analyst Review Workspace. It is strictly protected by Multi-Factor Authentication (MFA) and houses the Submission Queue (DS1) and the Pre-Sanitization Store (DS2). By isolating this zone, the network ensures that sensitive Personally Identifiable Information (PII) and unredacted asset identifiers never cross into the publication tier without explicit, human-in-the-loop approval.
•	Publication and Storage Zone: This outbound zone manages the sanitized data approved for distribution. It houses the Approved IOC Store (DS3), the Audit Log (DS4), and the Subscriber Registry (DS5). This tier orchestrates the outbound TLS 1.2 encrypted API connection to the private AlienVault OTX Cloud, as well as the parallel, authenticated Targeted Disclosure Module used to securely alert owning institutions of compromised assets.
 
Figure 2.3: TIGHTWAVE Network Topology Architecture. 
2.3.2 Network Model
The TIGHTWAVE network model dictates the protocols, traffic flows, and operational rules required to securely move Indicators of Compromise (IOCs) through their lifecycle. The model is specifically engineered to support the system’s primary compliance requirement: preventing the unauthorized exposure of FERPA-protected information while maintaining rapid intelligence sharing.
The network model operates on the following core principles:
1. End-to-End Encryption and Data Protection To ensure data confidentiality across all network boundaries, the model mandates strict encryption standards. All data in transit—including campus web form submissions, automated Splunk exports, Analyst Workspace sessions, and outbound API communications to the AlienVault OTX Cloud—is secured using TLS 1.2 or higher. Additionally, to mitigate internal exposure risks, the system requires encryption at rest for the highly sensitive data stores located within the Secure Processing Zone, specifically the Submission Queue (DS1) and the Pre-Sanitization Store (DS2).
2. Asynchronous Decoupling for SLA Compliance Continuous availability is a critical network requirement, as member institution security tools may poll or push data automatically. The network model achieves this by asynchronously decoupling the external intake layer from the internal review and publication modules. By utilizing the Submission Queue (DS1) as a persistent network buffer, the system can continuously ingest incoming threat data regardless of analyst staffing shifts, volume spikes, or temporary downstream outages at the OTX platform. This asynchronous traffic flow is what enables the system to reliably meet its four-hour publication Service Level Agreement (SLA).
3. Parallel Routing for Targeted Disclosure Unlike standard network traffic that flows sequentially from intake to general publication, the network model provisions a parallel, highly restricted communication pathway for Targeted Disclosures (Process 3.0). When a submission contains an internal asset identifier (such as a compromised student account), the network model routes this unredacted data exclusively through an authenticated, point-to-point channel directly to the owning institution’s SOC. This routing explicitly bypasses the Approved IOC Store (DS3) and the OTX API, ensuring zero-inference data segregation.
4. Identity-Driven Traffic Control Network access is heavily restricted based on identity and role. The model utilizes institutional Single Sign-On (SSO) protocols at the network perimeter to validate campus analysts before traffic is allowed into the Intake Layer. Conversely, internal traffic attempting to access the NONI Secure Processing Zone is subjected to mandatory Multi-Factor Authentication (MFA).
5. Immutable Auditing Flow To maintain system integrity and provide forensic evidence of FERPA compliance, the network model dictates that all system state changes generate concurrent traffic to the Audit Log (DS4). This connection is append-only; the network rules explicitly deny any modify or delete requests targeting DS4, ensuring a tamper-evident chain of custody for every piece of intelligence published to the UN System.

3. Management System Implementation Plan
3.1 Overview
 The implementation of the TIGHTWAVE management system will follow a phased approach in order to reduce risk, maintain security, and ensure that the system is fully operational before campus-wide deployment. The implementation plan is divided into five sequential phases: requirements confirmation and environment preparation, application development, testing, user training and pilot deployment, and full system changeover.

Phase 4 constitutes the controlled pilot deployment, in which the system will be made available to a limited number of participating institutions and NONI analysts before full rollout. During Phase 4, the development team will validate the submission process, PII detection logic, sanitization workflow, targeted disclosure process, and OTX publication integration. Successful completion of the pilot is the prerequisite for Phase 5. Once the pilot environment demonstrates stable operation, Phase 5 will proceed with full deployment across all nine member institutions.
The overall implementation schedule is expected to require approximately 12–14 weeks.
Phase	Major Activities	Estimated Duration
Phase 1	Finalize requirements, prepare infrastructure, create database	2 weeks
Phase 2	Develop application modules and user interfaces	4 weeks
Phase 3	Perform testing and defect correction	3 weeks
Phase 4	Conduct user training and pilot deployment	2 weeks
Phase 5	Full system changeover and production rollout	1–3 weeks

3.2 Application Development Tasks
The TIGHTWAVE application will be developed in modular form so that each major business function can be implemented, tested, and revised independently. Development tasks are organized around the processes described in the project report.
3.2.1 Database and Data Store Development
The first task is the implementation of the database structure based on the ERD. The development team will create all database tables, primary keys, foreign keys, and referential integrity constraints for the following entities:
•	Institution
•	Submitter
•	Analyst
•	Submission
•	PII_Flag
•	Sanitization_Action
•	Review_Decision
•	Approved_IOC
•	Targeted_Disclosure
•	Audit_Log
•	Subscriber_Registry
Additional work in this phase includes:
•	Creating indexes for Submission_ID, Analyst_ID, Institution_ID, and IOC_Type
•	Implementing audit logging triggers
•	Creating backup and recovery procedures
•	Populating initial institutional hostname reference data
3.2.2 User Interface Development
The following user interfaces will be developed:
1.	Submitter Portal
a.	Secure login
b.	New IOC submission form
c.	View status of submitted records
d.	View amendment requests or rejection messages
2.	Analyst Dashboard
a.	Queue of pending submissions
b.	Detailed review screen
c.	PII and hostname flag display
d.	Sanitization tools
e.	Review decision and approval screen
3.	Administrator Interface
a.	Manage institutions and subscribers
b.	Manage user accounts and permissions
c.	View audit logs and system statistics
3.2.3 Functional Module Development
The development team will create the following major modules:
Module	Description
Submission Module	Accepts new IOC submissions and validates required fields
Authentication Module	Verifies users and controls access based on role
PII Detection Module	Detects protected information using predefined rules and hostname patterns
Sanitization Module	Allows analysts to modify or redact sensitive content
Review Decision Module	Records analyst approval, rejection, or amendment requests
OTX Publication Module	Publishes approved IOC records to the private OTX feed
Targeted Disclosure Module	Sends restricted information only to the owning institution
Audit Logging Module	Records all major actions performed in the system
3.2.4 Integration Tasks
The system must also be integrated with several external or supporting services. Key integration activities include:
•	Integration with institutional login or authentication services
•	Integration with the private OTX feed API
•	Integration with email notification services
•	Integration with backup and database monitoring tools
Notification functions should include:
•	Confirmation email when a submission is received
•	Alert email when an analyst requests amendments
•	Notification when a submission is approved or rejected
•	Notification to institutions when targeted disclosure is generated

3.3 Testing Plan
The TIGHTWAVE system will undergo multiple levels of testing to ensure that it functions correctly, securely, and reliably before implementation.
3.3.1 Unit Testing
Each module will first be tested individually by the development team.
Module	Example Unit Test
Submission Module	Verify that required fields cannot be left blank
PII Detection Module	Verify that known student ID numbers or hostname patterns are flagged
Sanitization Module	Verify that sensitive text is correctly replaced or removed
Review Decision Module	Verify that only valid decision values are accepted
OTX Publication Module	Verify that only approved submissions can be published
3.3.2 Integration Testing
After unit testing, the modules will be tested together to ensure that data flows properly between them.
Examples of integration tests include:
•	A new submission is entered and correctly appears in the analyst review queue.
•	A flagged submission correctly triggers the sanitization screen.
•	An approved submission creates a corresponding Approved_IOC record.
•	A targeted disclosure record is automatically generated when the disclosure flag is selected.
•	Audit log records are created for every review and publication action.
3.3.3 System Testing
System testing will evaluate the complete system under realistic operating conditions.
Key system tests include:
Test Category	Purpose
Functional Testing	Verify that all system requirements are met
Security Testing	Verify that unauthorized users cannot access restricted records
Performance Testing	Verify that the system can process multiple simultaneous submissions
Usability Testing	Verify that the interfaces are easy for submitters and analysts to use
Recovery Testing	Verify that the system can recover after failure or database interruption
3.3.4 User Acceptance Testing (UAT)
Before final deployment, selected campus submitters and NONI analysts will participate in User Acceptance Testing.
During UAT, users will perform realistic tasks such as:
•	Creating and submitting a new IOC report
•	Reviewing a flagged submission
•	Performing sanitization actions
•	Approving or rejecting a submission
•	Generating a targeted disclosure
•	Viewing published IOC records
The system will be considered ready for production when:
•	All critical defects are resolved
•	At least 95% of test cases pass
•	Users confirm that the system supports their work processes

3.4 Training Plan
The success of the TIGHTWAVE system depends on effective user training. Training will be provided separately for submitters, analysts, and administrators because each group performs different functions.
3.4.1 Submitter Training
Campus submitters will receive training on:
•	Logging into the system
•	Creating and submitting IOC records
•	Understanding required submission fields
•	Responding to amendment requests
•	Reviewing submission status
Training methods for submitters will include:
•	One-hour virtual training session
•	User guide and quick-reference sheet
•	Recorded demonstration video
3.4.2 Analyst Training
NONI analysts will receive more advanced training on:
•	Reviewing and prioritizing submissions
•	Interpreting PII and hostname flags
•	Performing sanitization actions
•	Recording review decisions
•	Generating targeted disclosures
•	Publishing approved IOC records
•	Reviewing audit logs
Analyst training should include hands-on practice using realistic sample submissions in a test environment.
3.4.3 Administrator Training
System administrators will receive training on:
•	Managing user accounts and permissions
•	Maintaining institution and subscriber records
•	Monitoring audit logs
•	Creating backups and performing recovery procedures
•	Responding to system failures or security incidents
3.4.4 Training Schedule
Training Group	Training Method	Duration
Submitters	Virtual session + documentation	1 day
Analysts	Classroom and hands-on lab	2 days
Administrators	Technical workshop	1 day
Training materials will include:
•	User manuals
•	Step-by-step process documents
•	Video tutorials
•	Frequently Asked Questions (FAQ)
•	Sample submission exercises

3.5 System Changeover Plan
 The system changeover described in this section occurs during Phase 5 of the implementation plan. A parallel changeover approach will be used for the TIGHTWAVE system. A direct cutover approach would create too much risk because the system handles sensitive cybersecurity information and institutional data. Therefore, the organization will first operate the new system in parallel with the current manual process.
3.5.1 Parallel Operation Phase
For approximately two weeks, the new system and the existing process will operate simultaneously.
During this phase:
•	Submitters will enter new IOC records into TIGHTWAVE.
•	Analysts will continue to verify the same information using the existing manual process.
•	Results from both methods will be compared.
•	Any inconsistencies, missing information, or processing errors will be corrected.
The purpose of this phase is to ensure that:
•	All submissions are routed correctly
•	PII detection works accurately
•	Approved IOC records are generated correctly
•	Targeted disclosure notifications reach the correct institution
•	No data is lost during the transition
3.5.2 Full Conversion
After successful completion of the parallel phase, the organization will perform full conversion to the TIGHTWAVE system.
The following steps will occur:
1.	Freeze the old manual process.
2.	Migrate any remaining pending submissions into the new system.
3.	Verify user accounts and institution records.
4.	Activate production access for all users.
5.	Begin using TIGHTWAVE as the official system of record.
3.5.3 Post-Implementation Support
For the first 30 days after implementation, a support period will be provided.
Support activities will include:
•	Daily monitoring of system activity
•	Rapid correction of defects or missing functions
•	Additional user assistance and refresher training
•	Weekly review meetings with submitters and analysts
A rollback plan will also be maintained. If a major system failure occurs during the first week after implementation, the organization may temporarily return to the previous manual process while the issue is corrected.
 The parallel changeover strategy minimizes operational risk, protects sensitive information, and allows users to gradually adapt to the new TIGHTWAVE management system. 

7. Managing System Support/Security
This section addresses the ongoing operational security posture of the TIGHTWAVE system following deployment. It provides a security overview of the system’s threat surface and control architecture, and a structured security management plan governing monitoring, incident response, access review, and audit practices.
7a. Security Overview
The TIGHTWAVE system presents a security profile that is distinct from typical enterprise applications in two respects. First, the system’s data is inherently sensitive: pre-sanitization submissions may contain FERPA-protected PII, unredacted asset identifiers belonging to member institutions, and internal incident reference data that could assist a threat actor in correlating institutional vulnerabilities with targeted attacks. Second, the system’s function as an intelligence sharing platform makes it a high-value target for adversarial interference; a threat actor who could manipulate the OTX feed, inject false IOCs, or intercept targeted disclosure notifications would have both intelligence value and potential operational leverage over UN System security operations.
Threat Surface
The system’s primary threat surface has four components. The submission intake interface is exposed to authorized campus personnel across nine institutions, creating a broad credential attack surface and potential for insider misuse or compromised submitter accounts. The analyst review workspace is accessible to NONI SOC staff and is the system’s highest-privilege access point; compromise of an analyst account would provide access to the pre-sanitization record store, including all unredacted asset identifiers and PII-bearing submission content. The AlienVault OTX integration layer is an externally-hosted commercial platform; the TIGHTWAVE system’s security posture is partially dependent on OTX’s own platform security, API access controls, and incident response capabilities. The targeted disclosure notification channel transmits the system’s most sensitive content (unredacted asset identifiers) to institutional recipients; the integrity of this channel against interception or spoofing is a critical control requirement.
Control Architecture
The system’s security controls operate across four domains. Access control is institution-scoped and credential-based, with NONI retaining provisioning and revocation authority for all submitter and analyst accounts. Authentication requirements enforce multi-factor authentication for analyst-tier access and strong single-factor authentication with institutional SSO integration for submitter-tier access. Data segregation ensures that pre-sanitization content (DS1, DS2) is inaccessible to subscriber institutions and that targeted disclosure content (DS2 Asset Identifier) is inaccessible to all institutions except the named owning institution. Integrity controls include the append-only, tamper-evident audit log (DS4), which ensures that all submission lifecycle events are permanently recorded and cannot be modified or deleted by any system user.
The system’s regulatory compliance controls are centered on FERPA. The mandatory analyst review checkpoint, the automated PII flagging layer, the targeted disclosure protocol, and the pre-sanitization record store (DS2) together constitute the system’s FERPA compliance architecture. Each control element addresses a distinct FERPA risk: automated flagging reduces the probability that PII reaches the feed undetected; analyst review provides a human compliance checkpoint with individual accountability; targeted disclosure ensures that asset identifiers are shared only with the owning institution; and DS2 provides the evidentiary record necessary to demonstrate compliance in the event of a regulatory inquiry.
7b. Security Management Plan
The TIGHTWAVE security management plan governs the ongoing operational security of the system across five functional areas: access management, monitoring and detection, incident response, audit and compliance review, and third-party dependency management. The plan is designed to operate within NONI’s existing staffing model without requiring dedicated full-time security personnel, consistent with the project’s operational constraint (Section 3a).
a) Access Management
NONI administrators will conduct a quarterly review of all active submitter and analyst credentials in the Subscriber Registry (DS5). Reviews will verify that each active account corresponds to a currently employed security analyst in an authorized role at the associated institution, and that no credentials are assigned to former personnel or to roles that no longer carry submission or review authority. Credential revocation will be executed within one business day of NONI receiving notification of a personnel change from an institutional administrator. Annual penetration testing of the submission intake interface and analyst review workspace will be conducted by a qualified third party, with findings reported to the UN System Office CISO and remediated prior to the next review cycle.
b) Monitoring and Detection
NONI SOC analysts will monitor DS4 (Audit Log) for anomalous submission and review activity patterns as part of normal SOCaaS operations. Alert thresholds will be configured for the following conditions: submission volume spikes from a single institution exceeding three standard deviations above that institution’s rolling thirty-day baseline (potential indicator of compromised submitter account or coordinated feed poisoning attempt); analyst review decisions deviating significantly from historical approval rate baselines (potential indicator of analyst account compromise or unauthorized access to the review workspace); and targeted disclosure notifications that fail to generate an acknowledgment from the receiving institution within the expected delivery window (potential indicator of notification channel disruption or interception). All alert conditions will generate an incident ticket in NONI’s existing SOCaaS ticketing system for analyst investigation.
c) Incident Response
In the event of a confirmed or suspected security incident involving the TIGHTWAVE system, NONI’s incident commander will execute the following response sequence. Feed suspension: NONI administrators will suspend the OTX pulse and halt new feed publications until the scope of the incident is determined. Credential suspension: all active submitter and analyst credentials will be suspended pending investigation if the incident involves suspected account compromise. Forensic preservation: DS4 (Audit Log) and DS2 (Pre-Sanitization Record Store) will be preserved in their current state and made available to the incident investigation team; neither store will be modified or purged during the investigation period. Notification: the UN System Office CISO will be notified within four hours of incident confirmation. If the incident involves potential FERPA exposure (i.e., if PII may have been disclosed to unauthorized parties), the UN System Office General Counsel will also be notified within four hours and will determine whether regulatory reporting obligations have been triggered. Affected institutions will be notified in accordance with the UN System’s existing data breach notification protocols.
d) Audit and Compliance Review
NONI will conduct a semi-annual compliance review of the TIGHTWAVE system. Each review will examine a sample of completed submission records drawn from DS2 and DS4, verifying that the Sanitization Actions Applied field accurately reflects the changes made to each reviewed submission, that targeted disclosure routing was correctly completed for all submissions with a True Targeted Disclosure Flag, and that SLA targets for publication and targeted disclosure delivery were met within acceptable tolerances. Review findings will be reported to the UN System Office CISO and will inform updates to the system’s operating procedures and training materials. Any finding of systematic sanitization failure or disclosure protocol deviation will trigger an expedited full-population audit of the affected period’s submission records.
e)Third-Party Dependency Management
The TIGHTWAVE system’s dependency on AlienVault OTX as the feed publication platform represents the system’s principal third-party security dependency. NONI will maintain a current review of OTX’s published security posture, incident history, and API access control documentation on an annual basis, timed to coincide with the TIGHTWAVE license renewal decision. In the event of a significant OTX platform security incident, NONI’s incident commander will assess whether feed suspension is warranted pending the resolution of the OTX incident. The system design ensures that a suspension of OTX access does not result in loss of submission data: submissions received during a suspension period will remain in DS1 and DS2, with publication deferred until OTX access is restored. A contingency plan for migration to an alternative feed platform will be maintained and reviewed annually, ensuring that the system’s operational continuity is not permanently dependent on a single commercial provider.




































9. Conclusions

PROJECT TIGHTWAVE addressed a well-documented and operationally confirmed gap: the University of Nebraska System had no formal mechanism for sharing cyber threat intelligence across its nine member institutions. The preliminary investigation established that the existing arrangement — ad hoc, unstructured email with no sanitization, no validation, and no persistent record — was universally inadequate and represented an active regulatory and operational liability. The system designed and documented in this report directly resolves each identified gap through a five-layer architecture, a mandatory FERPA compliance checkpoint, a targeted disclosure protocol, and a tamper-evident audit infrastructure.

The design process produced two significant findings beyond the original requirements set. First, usability testing revealed that the targeted disclosure workflow required a mandatory interstitial screen to prevent analysts from approving disclosures without completing required routing steps — a compliance gap that would not have been identified without structured human testing. Second, iterative requirements modeling surfaced the need for automated PII pre-flagging at intake, a requirement that was not present in the initial design but proved essential for maintaining both SLA compliance and sanitization consistency under realistic analyst workload conditions. Both findings were incorporated into the final design specification prior to pilot deployment.

The following SWOT analysis reflects the organizational and technical environment following system design and pilot deployment, and should be read in contrast to the pre-implementation SWOT presented in Section 3b.

9a. SWOT Analysis (Post-Implementation)

The following SWOT analysis reflects the state of the TIGHTWAVE system and its organizational environment following the completion of system design, usability testing, and Phase 4 pilot deployment.

STRENGTHS	WEAKNESSES
• Formal five-layer architecture replaces the ad hoc email workflow entirely
• FERPA compliance is structurally enforced — mandatory analyst review and automated PII flagging create a two-layer sanitization checkpoint
• Tamper-evident audit log (DS4) provides full lifecycle accountability and regulatory evidentiary record
• Targeted disclosure protocol protects institutional confidentiality while enabling timely remediation
• Submission ID system creates persistent, searchable, versioned record of all cross-institutional threat activity
• Usability testing validated and refined both interfaces — hash auto-detection and inline PII flag display reduce submission errors and analyst cognitive load	• Submission participation remains voluntary — the system cannot compel reporting from campus analysts
• Four-hour SLA may prove difficult to maintain as submission volume grows beyond pilot scale
• NONI analyst review creates a single staffing-dependent chokepoint; no redundant review tier exists
• Splunk export integration depends on campus-level configurations that vary across institutions
• No automated IOC correlation engine — analysts must manually assess overlap between submissions

OPPORTUNITIES	THREATS
• Pilot dataset now provides real-world validation baseline for full rollout to all nine institutions
• Historical IOC store (DS3) is actively accumulating — analytical reporting and grant application value is now achievable
• System positions NONI as a regional threat intelligence hub; adoption by Nebraska Board of Regents or broader Nebraska higher education consortium is a credible near-term opportunity
• Existing architecture provides a natural foundation for Phase 2 Splunk/SIEM integration, currently deferred
• STIX 2.x and TAXII layer could enable machine-to-machine feed consumption, expanding the subscriber value proposition significantly	• NONI analyst capacity bottleneck risk is now real and measurable — SLA pressure will increase directly with adoption success
• AlienVault OTX platform security incident or service disruption could suspend the feed; contingency migration plan must be actively maintained
• Institutional inertia at the seven non-pilot institutions may slow full rollout if pilot outcomes are not communicated effectively to campus CISOs
• Threat actor techniques continue to evolve; IOC-type coverage may require expansion faster than the controlled vocabulary revision cycle anticipates


10. Recommendations

The following recommendations define the scope and priority of the next project phase, informed by the design findings, pilot deployment outcomes, and the post-implementation SWOT analysis above.

10.1 Proceed to Full Institutional Rollout (Phase 5 — Immediate Priority)

The pilot deployment with two member institutions validated the core submission, review, sanitization, and disclosure workflows. The priority action for the next project phase is executing Phase 5 changeover across the remaining seven institutions using the parallel changeover approach documented in Section 3.5. Pilot outcomes — specifically submission volume, SLA compliance rates, and analyst workload data — should be reviewed before finalizing the four-hour SLA target for the full deployment. If observed submission rates indicate that the SLA is at risk under full nine-institution volume, a staffing augmentation plan or tiered SLA model (based on IOC severity or type) should be developed before rollout proceeds.

10.2 Implement Splunk / SIEM Integration (Phase 2 — High Priority)

The project scope explicitly deferred integration with member institutions' Splunk environments to a future phase. This deferral was appropriate during initial design but should now be addressed. Splunk integration would automate IOC export from campus SIEM environments, reduce the manual submission burden on campus analysts, and significantly increase submission volume and timeliness. The Splunk export pathway is already architecturally supported in Layer 1 of the current design; the next phase should focus on developing and validating institution-specific export templates for the most common Splunk alert types encountered during the pilot.

10.3 Develop an IOC Correlation and Analytics Module

The audit log (DS4) and approved IOC store (DS3) are now accumulating a structured dataset of cross-institutional threat activity. The next project phase should develop a read-only analytics interface for NONI administrators and the UN System Office CISO that surfaces IOC overlap patterns, submission trends by institution, SLA compliance metrics, and threat campaign clustering. This module would directly support the grant application and analytical reporting opportunities identified in the post-implementation SWOT and would provide the evidentiary foundation for expanding the system to the broader Nebraska higher education community.

10.4 Expand the Targeted Disclosure Protocol to Support Mutual Aid Notifications

The current targeted disclosure design routes asset identifiers only to the owning institution. The next phase should evaluate a mutual aid notification model in which NONI can optionally alert a subset of institutions — those whose network ranges overlap with an active threat campaign — beyond the single owning institution, while preserving the sanitization and access control requirements that govern the general OTX feed. This would increase the operational value of high-confidence, multi-institution threat events without creating uncontrolled disclosure risk.

10.5 Evaluate Migration Path from AlienVault OTX to a NONI-Operated Feed

The system's current dependency on AlienVault OTX as the publication platform represents a third-party risk that the security management plan (Section 7b) identifies as requiring annual review. As the historical IOC dataset grows and subscriber institutional capacity increases, the next project phase should evaluate the feasibility of migrating from OTX to a NONI-hosted TAXII/STIX 2.x feed server. A NONI-operated feed would eliminate the OTX dependency, enable machine-to-machine consumption by subscriber SIEM environments, and provide NONI with direct control over feed availability, versioning, and access revocation. This evaluation should be completed before the next OTX license renewal decision.


REFERENCES


[1]	P. Docherty, "The State of Ransomware in Education 2024," Sophos News, Jul. 11, 2024. [Online]. Available: https://news.sophos.com/en-us/2024/07/11/the-state-of-ransomware-in-education-2024/. [Accessed: Feb. 23, 2026].
[2]	Varonis, "31 Must-Know Education Cybersecurity Statistics," Varonis Blog, Oct. 3, 2024. [Online]. Available: https://www.varonis.com/blog/education-cybersecurity-statistics. [Accessed: Feb. 23, 2026].
[3]	P. Bischoff, "Ransomware Attacks on US Schools and Colleges Cost $9.45bn," Comparitech, Aug. 27, 2024. [Online]. Available: https://www.comparitech.com/blog/information-security/school-ransomware-attacks/. [Accessed: Feb. 23, 2026].
[4]	J. Whitford, "Data Breaches Cost Higher Education and Training Organizations $3.7M on Average in 2023," Higher Ed Dive, Aug. 1, 2023. [Online]. Available: https://www.highereddive.com/news/data-breaches-cost-higher-education-colleges/689499/. [Accessed: Feb. 23, 2026].
[5]	E. Bonnie, "110+ of the Latest Data Breach Statistics to Know for 2026 & Beyond," Secureframe Blog, Sep. 24, 2025. [Online]. Available: https://secureframe.com/blog/data-breach-statistics. [Accessed: Feb. 23, 2026].
[6]	Deepstrike, "Cybersecurity Statistics 2025: Key Trends & Breach Costs," Deepstrike Blog, Nov. 26, 2025. [Online]. Available: https://deepstrike.io/blog/cybersecurity-statistics-2025-threats-trends-challenges. [Accessed: Feb. 23, 2026].



























APPENDIX A: DFD PROCESS AND DATA DICTIONARY FOR PROCESS 2.0


Process 2.0 receives data from three sources: the Submission Queue (DS1), which supplies the validated raw submission record; the automated intake processing layer, which supplies pattern-matching flag results generated when the submission was first received; and the analyst herself, who provides review decisions, sanitization edits, and disclosure routing instructions during the review session.
Inputs from the Submission Queue (DS1)
When a submission is dequeued for review, Process 2.0 receives the complete submission record as it existed at the time of intake validation. The following data elements are transferred from DS1 to the analyst review workspace and, upon completion, to DS2.
Submission ID. The system-generated unique identifier for the submission, in the format NONI-YYYYMMDD-NNNN. The Submission ID serves as the primary key linking the pre-sanitization record in DS2, the approved record in DS3 (if the submission is approved), and all associated entries in the Audit Log (DS4) throughout the submission lifecycle.
Submission Timestamp. The date and time at which the submission was received by the system, recorded in ISO 8601 format. The analyst uses this to assess the operational currency of the IOC and to calculate whether the submission is within the four-hour SLA target for publication during staffed hours.
Submitter ID and Submitter Institution. The credential identifier of the campus security analyst who submitted the IOC, and the name of the member institution they represent. These fields are used by the analyst to establish submission provenance during review. Neither field is published to the OTX feed; both are preserved in DS2 for audit and, if applicable, for amendment notification routing.
IOC Type. The category of the submitted indicator, drawn from the controlled vocabulary of valid IOC types: IP Address, Domain, URL, File Hash (MD5, SHA-1, or SHA-256), Email Address, YARA Rule, or Sigma Rule. The analyst uses the IOC Type to apply type-specific validation logic and to confirm that the IOC Value conforms to the expected syntax for that category.
IOC Value. The raw indicator value corresponding to the submitted IOC Type, up to 2,048 characters. This is the primary content the analyst reviews for accuracy, format conformance, and the potential presence of PII or internal identifiers embedded in the indicator string itself. In edge cases, an IOC Value may directly encode PII (for example, a malicious email address that is also a student or employee account) and must be handled according to the targeted disclosure protocol rather than published to the general feed without further action.
Observed Behavior Description. A free-text narrative of up to 4,000 characters provided by the submitting analyst describing the threat behavior associated with the IOC. This field is the most likely location for inadvertent PII disclosure and the primary target of both automated pattern-matching at intake and manual analyst review. The analyst must confirm that the description contains no account names, email addresses, student record references, internal hostnames, or other institutionally-identifying data before the submission can be approved for publication.
Internal Reference Identifier. A submitter-assigned case or ticket number, up to 256 characters, used to correlate the submission with the submitting institution's internal incident records. This field is used by the analyst as a reference during targeted disclosure routing. It identifies which internal incident the Asset Identifier belongs to but is never published to the OTX feed and is not included in the sanitized output to DS3.
Confidence Rating. An integer between 1 and 100 representing the submitting analyst's assessed confidence in the accuracy and operational relevance of the IOC. This field is optional at submission. If absent, the reviewing analyst may assign a value based on the submission content and corroborating context. The value assigned at review, whether original or analyst-assigned, is passed through to DS3 and published to the OTX feed.
Threat Actor / Campaign Attribution. Optional free-text attribution, up to 512 characters, identifying a suspected threat actor, campaign name, or malware family associated with the IOC. The analyst reviews this field for accuracy and for the possible presence of internal identifiers. If present and approved, it is published to the OTX feed. If the attribution contains operationally sensitive internal context that should not be shared with peer institutions, the analyst may redact or edit it before approval.
Recommended Defensive Action. Optional free-text mitigation or response guidance, up to 2,000 characters, provided by the submitting analyst for the benefit of peer institutions. The analyst reviews this field for clarity, accuracy, and the possible presence of internal procedural references or configuration details that should not be shared externally. If present and approved, the sanitized version is published to the OTX feed.
Targeted Disclosure Flag. A Boolean value (True or False) set by the submitting analyst to indicate that the submission contains an Asset Identifier belonging to a peer UN System institution. When this flag is True, Process 2.0 must include targeted disclosure routing as a mandatory step before or concurrent with feed publication. The analyst may modify this flag during review if the submitted value appears incorrect.
Targeted Disclosure Institution. The name of the UN System member institution to which a targeted disclosure notification should be sent, drawn from the Subscriber Registry. This field is conditionally required when the Targeted Disclosure Flag is True. The analyst confirms the institution assignment by matching the Asset Identifier against the email domains and hostname naming conventions stored in DS5 for each member institution.
Asset Identifier. The unredacted account name, email address, or hostname of the compromised asset belonging to the institution named in the Targeted Disclosure Institution field, up to 512 characters. This is the most sensitive data element in the submission. It is conditionally required when the Targeted Disclosure Flag is True, restricted to NONI analyst access throughout the review process, and never published to the OTX feed under any circumstances. It is preserved in DS2 for audit and routed through the targeted disclosure channel to the owning institution.
STIX Bundle Reference. An optional reference identifier, up to 256 characters, for a STIX 2.x formatted submission package. When present, the STIX bundle was parsed at intake to populate the structured submission fields; the reference allows the analyst to retrieve and review the original STIX bundle if field-level review raises questions about the source data.

Inputs from Automated Intake Processing
At the point of submission intake, before a record enters the Submission Queue, the system applies automated pattern-matching rules to the submission content. The results of this processing are passed to Process 2.0 as structured flag data rather than raw submission content. These flags do not replace analyst judgment; they direct the analyst's attention to specific fields and values that require priority scrutiny.
PII Flag Indicators. A structured record, up to 2,000 characters, identifying each field or substring in the submission that triggered a PII or hostname detection rule at intake. Each flag entry specifies the field name in which the flagged value appears, the flagged value itself, and the detection rule that was triggered (for example, an email address pattern match, a name in First Last format, or a string matching a known institutional hostname convention from DS5). The analyst must explicitly confirm or dismiss each flag before the submission can be approved. If a flagged value is confirmed as PII, the analyst applies a sanitization edit; if the flag is determined to be a false positive, the analyst records that determination in the Sanitization Actions Applied field before proceeding.

Inputs Provided by the NONI Analyst During Review
The following data elements are not present in the submitted record and are created by the analyst during the review session. They constitute the human judgment layer of Process 2.0 and form the primary content of the pre-sanitization audit record written to DS2.
Analyst ID. The unique credential identifier of the NONI SOC analyst performing the review, assigned at NONI staff provisioning. The Analyst ID is recorded automatically when the analyst opens the submission for review and is written to DS2 and DS4. It establishes accountability for the sanitization decision and is essential for audit trail integrity.
Sanitization Actions Applied. A structured log, up to 2,000 characters, recording every edit the analyst makes to the submission content during review. Each entry identifies the field modified, describes what was removed or replaced, and states the reason for the action (for example, "Observed Behavior Description: removed account name [redacted] matched student record pattern"). This log is preserved verbatim in DS2 and is the primary evidentiary record supporting FERPA compliance in the event of a regulatory inquiry. False-positive dismissals are also recorded here.
Review Decision. The analyst's disposition of the submission upon completion of review. Valid values are Approved, Rejected, and Returned for Amendment. An Approved decision triggers output to DS3 and, if the Targeted Disclosure Flag is True, initiates the targeted disclosure output stream. A Rejected decision terminates the submission lifecycle for this record. A Returned for Amendment decision routes a notification back to the submitting analyst with the amendment rationale, and the record re-enters the submission queue upon resubmission.
Rejection / Amendment Rationale. A free-text explanation, up to 2,000 characters, that is conditionally required when the Review Decision is Rejected or Returned for Amendment. This text is transmitted to the submitting analyst to enable remediation or to communicate why the submission cannot be published. It is also preserved in DS2 to document the reason for the disposition decision.

Data Outputs
Process 2.0 produces outputs to four destinations: the Pre-Sanitization Record Store (DS2), which receives the full audit record of the review regardless of outcome; the Approved IOC Store (DS3), which receives the sanitized publication record when the decision is Approved; the targeted disclosure channel, which delivers the unredacted Asset Identifier to the owning institution when the Targeted Disclosure Flag is True; and the Audit Log (DS4), which receives event records at each decision point. Submitter notification is a fifth output, applicable when the Review Decision is Returned for Amendment.
Output to the Pre-Sanitization Record Store (DS2)
A pre-sanitization record is written to DS2 at the conclusion of every review, regardless of the Review Decision. This record is the system's authoritative preservation of the original, unmodified submission content alongside the complete audit trail of what was reviewed and what was changed. Access to DS2 is restricted exclusively to NONI analyst and administrative staff. The following elements constitute the DS2 record written by Process 2.0.
Submission ID. The foreign key linking the DS2 record to the originating submission in DS1. This is the primary mechanism by which the pre-sanitization audit record is associated with the downstream publication record in DS3 and with all related entries in the Audit Log.
Pre-Sanitization IOC Value. The original, unmodified IOC Value as submitted, preserved verbatim before any analyst edit is applied. This field is retained for audit purposes only and is never used to populate the published feed record in DS3, which receives only the sanitized value.
Pre-Sanitization Observed Behavior Description. The original, unmodified Observed Behavior Description as submitted, preserved verbatim before any analyst edit. This field is the most operationally significant pre-sanitization record because it is the field most likely to have contained PII at the time of submission. Its verbatim preservation enables retrospective verification of what was present before sanitization occurred.
PII Flag Indicators. The automated flag data received from intake processing, written to DS2 as-is to document what pattern-matching identified in the original submission. This field is part of the audit chain demonstrating that the system's automated detection layer was applied to the submission before analyst review.
Analyst ID. The identifier of the reviewing analyst, establishing individual accountability for the sanitization and review decisions recorded in this DS2 entry.
Review Timestamp. The date and time at which the analyst completed the review, recorded in ISO 8601 format. This field is used for SLA compliance reporting and to establish the chronological sequence of events in the audit record.
Sanitization Actions Applied. The complete log of edits made by the analyst during review, as described in Section 2.3. This is the primary evidentiary record of sanitization in DS2 and the field most likely to be consulted in a FERPA compliance inquiry.
Review Decision. The analyst's disposition of the submission (Approved, Rejected, or Returned for Amendment) recorded in DS2 as part of the complete audit record. This field, combined with the Review Timestamp and Analyst ID, establishes a complete and accountable record of the disposition decision.
Rejection / Amendment Rationale. Written to DS2 when the Review Decision is Rejected or Returned for Amendment, preserving the analyst's stated reason for the disposition alongside the submission content that prompted it.
Asset Identifier. A copy of the unredacted Asset Identifier from the submission, written to DS2 as the authoritative audit record of which asset was identified as compromised in this submission. This copy persists in DS2 after the targeted disclosure notification has been transmitted and provides the evidentiary basis for confirming that the correct institution was notified.
Output to the Approved IOC Store (DS3)
A record is written to DS3 only when the Review Decision is Approved. The DS3 record contains exclusively the sanitized, publication-ready version of the submission data. It contains no PII, no pre-sanitization content, no internal identifiers, and no Asset Identifiers. The DS3 record is the direct source for feed publication to the AlienVault OTX pulse. The following elements are written to DS3 by Process 2.0.
Approved IOC ID. A system-generated identifier for the DS3 record, linked to the originating Submission ID from DS1. This identifier is used to cross-reference the published OTX feed entry with the internal record store.
Publication Timestamp. The date and time at which the approved record is written to DS3, which marks the start of the feed publication process. This timestamp is distinct from the Submission Timestamp in DS1 and the Review Timestamp in DS2; together these three timestamps constitute the complete lifecycle timeline for the submission.
IOC Type. The indicator category, confirmed and validated during analyst review, written to DS3 for use in structuring the OTX pulse entry.
Sanitized IOC Value. The IOC Value as it exists after analyst review, either unchanged from the submitted value (if no edits were required) or as modified during sanitization. This is the value that is published to the OTX feed. The sanitized version is the only version of the IOC Value that leaves the NONI-controlled environment and reaches subscriber institutions.
Sanitized Observed Behavior Description. The Observed Behavior Description as it exists after analyst review and sanitization. This is the version confirmed free of PII and internal identifiers by the analyst's review and the most consequential sanitization output, as it is the contextual narrative that peer institutions will use to assess the operational relevance of the IOC to their own environments.
Confidence Rating. The confidence rating as submitted or as assigned by the analyst during review, written to DS3 and published to the OTX feed to help subscriber analysts calibrate their response to the IOC.
Threat Actor / Campaign Attribution. The attribution field as reviewed and approved for publication, if present. Written to DS3 and published to the OTX feed when present.
Sanitized Recommended Defensive Action. The recommended defensive action as reviewed and approved for publication, if present. Written to DS3 and published to the OTX feed to assist subscriber institutions with response and mitigation.
OTX Pulse ID. The AlienVault OTX identifier assigned to the pulse entry created when the DS3 record is published to the feed. This identifier is written back to DS3 after publication to establish the cross-reference between the internal record and the external OTX platform, enabling NONI administrators to locate and, if necessary, retract a published record.

Output via the Targeted Disclosure Channel
When the Targeted Disclosure Flag in the submission is True, Process 2.0 produces a targeted disclosure notification as a parallel output stream, independent of the general OTX feed. This notification is transmitted to the owning institution through a controlled, authenticated channel before or concurrent with the publication of the sanitized record to DS3. The targeted disclosure channel is the only pathway through which the Asset Identifier is transmitted outside the NONI-controlled environment, and it transmits that data only to the one institution that owns the identified asset.
Asset Identifier. The unredacted account name, email address, or hostname of the compromised asset, transmitted in full to the owning institution. This is the only field in the targeted disclosure notification that contains data withheld from the general OTX feed. Its purpose is to enable the owning institution to take immediate internal remediation action (credential revocation, host isolation, account suspension, etc) without that information being visible to any other subscriber.
Sanitized IOC Value and Observed Behavior Description. The post-sanitization versions of these fields are also included in the targeted disclosure notification to provide the owning institution with full operational context for the Asset Identifier. These are the same field values written to DS3 for general feed publication; their inclusion in the targeted disclosure notification does not create any additional disclosure risk.
Submission ID. The Submission ID is included in the targeted disclosure notification to enable the receiving institution to reference the NONI-UCTISS record if follow-up coordination is needed. Acknowledgment of the targeted disclosure by the receiving institution, keyed to the Submission ID, is logged to DS4 as a Targeted Disclosure Acknowledged event.
Output to the Audit Log (DS4)
Process 2.0 writes event records to DS4 at each significant decision point during the review lifecycle. DS4 is an append-only, tamper-evident store; records cannot be modified after creation. The following event types are generated by Process 2.0.
Review Initiated. Written when an analyst opens a queued submission for review. Records the Submission ID, the Analyst ID, and the timestamp of the event. Establishes the start of the review session for SLA and accountability purposes.
Sanitization Applied. Written each time the analyst records a sanitization action during review. Records the Submission ID, Analyst ID, timestamp, and a summary of the action taken. Multiple Sanitization Applied events may be written for a single submission if multiple fields require editing.
Targeted Disclosure Sent. Written when a targeted disclosure notification is transmitted to the owning institution. Records the Submission ID, the Targeted Disclosure Institution, and the timestamp of transmission. A subsequent Targeted Disclosure Acknowledged event is written when the receiving institution confirms receipt.
Submission Approved. Written when the analyst's Review Decision is Approved. Records the Submission ID, Analyst ID, and timestamp. Triggers the initiation of the DS3 write and OTX publication process, which produces the subsequent IOC Published event.
Submission Rejected. Written when the Review Decision is Rejected. Records the Submission ID, Analyst ID, timestamp, and the rejection rationale. The submission lifecycle terminates at this event; no DS3 record is created and no feed publication occurs.
Submission Returned. Written when the Review Decision is Returned for Amendment. Records the Submission ID, Analyst ID, timestamp, and the amendment rationale. The submitter notification is generated at this event. The submission may re-enter the queue upon resubmission, which will generate a new Submission Received event linked to the original Submission ID.

Output to the Submitting Analyst (Amendment Notifications)
When the Review Decision is Returned for Amendment, Process 2.0 generates a notification to the submitting analyst. This notification is routed to the contact information associated with the Submitter ID in DS5. It contains the Submission ID to enable the analyst to locate and update the original submission, and the Rejection / Amendment Rationale text explaining what changes are required before resubmission. The notification does not contain the original submission content, which remains in DS1 and DS2; it contains only the reference and the instruction. A corresponding amendment notification is also generated when the Review Decision is Rejected, informing the submitting analyst that the submission has been closed without publication and providing the rejection rationale.

Data Flow Summary
The following narrative summarizes the complete data movement of Process 2.0 from the perspective of each data element, tracing each field from its source through its disposition.
The Submission ID originates in the intake process and flows through every component of Process 2.0: it is the key field in the DS2 audit record, the link field in the DS3 approved record, the reference in the targeted disclosure notification, and the event identifier in every DS4 audit log entry. It is the thread that connects all records across the system for a given submission.
The Asset Identifier is the most tightly controlled data element in the process. It enters Process 2.0 from DS1, is preserved verbatim in DS2, is transmitted once through the targeted disclosure channel to the owning institution, and appears nowhere else. It is never included in the DS3 record, never published to the OTX feed, and never visible to any subscriber institution other than the one that owns the identified asset.
The Observed Behavior Description undergoes the most significant transformation in Process 2.0. It enters from DS1 as the submitter composed it, potentially containing PII or internal identifiers. It is preserved in its original form in DS2. It exits to DS3 in its sanitized form, confirmed free of restricted content by analyst review. The gap between the DS2 version and the DS3 version is documented in the Sanitization Actions Applied field, which constitutes the primary FERPA compliance record for the submission.
Analyst-generated data, including the Analyst ID, Sanitization Actions Applied, Review Decision, and the Rejection / Amendment Rationale, originates entirely within Process 2.0 and flows outward only. It is written to DS2 and DS4 and does not return to DS1 or flow to DS3. It is the accountability layer of the process: the record of human judgment applied to machine-generated and submitter-provided content.


