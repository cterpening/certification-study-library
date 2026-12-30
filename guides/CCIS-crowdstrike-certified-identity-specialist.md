---
exam_code: CCIS
vendor_id: crowdstrike
official_blueprint: https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/Guide-_-CSU-Exam-Guide-CrowdStrike-Certified-Cloud-Specialist-CCIS_new.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# CrowdStrike Certified Identity Specialist Study Guide

> **Independent AI-assisted resource.** CrowdStrike’s individual exam guide is authoritative. This limited guide records the dated issuer guide’s current objective headings and ranges below. It does not provide full technical depth for every objective or guarantee tenant access; no objective weights are published.

**Scope and version.** The program listing and PDF body identify CCIS as Identity Specialist. The linked filename says Cloud Specialist, a filename/credential mismatch. The March 2026 issuer guide’s twelve headings and objective-number ranges are recorded below. **VERIFY CURRENT** the linked guide version, Pearson delivery, voucher, age/experience terms and three-year validity before booking. The program FAQ says training is not a mandatory prerequisite; role-specific experience advice can vary.

## Exam essentials

The [current program page](https://www.crowdstrike.com/en-us/crowdstrike-university/crowdstrike-falcon-certification-program/) and [CrowdStrike University FAQ](https://www.crowdstrike.com/en-us/crowdstrike-university/faq/) describe the 60-question, 90-minute proctored exam format, Pearson OnVUE or test-center scheduling, and three-year credential validity. Verify the individual guide for code-specific experience advice and the current appointment terms. **VERIFY CURRENT** these details before purchase.

> **About related items:** These broader security and platform concepts explain role context; they do not add exam objectives.

## Objective map — March 2026 issuer guide

| Published objective | Coverage in this limited guide |
|---|---|
| Zero Trust Architecture (1.1–1.7) | NIST model, rationale, Falcon implementation, principles, use cases and ZTA score concepts. |
| Identity Protection Tenets (2.1–2.7) | Architecture, domain traffic inspection, EDR relationship and identity-threat context. |
| Falcon Identity Protection Fundamentals (3.1–3.7) | Monitor/enforce/explore/configure concepts, subscription distinctions and role boundaries. |
| Domain Security Assessment (4.1–4.11) | Risk scores/trends/matrix, prioritization, goals and scope. |
| Risk Assessment (5.1–5.10) | Entity risk, dashboards, filters, insights, reports and scheduled exports. |
| User Assessment (6.1–6.13) | Entity/account types, user attributes, baselines, risky accounts, privileged users and honeytokens. |
| Threat Hunting and Investigation (7.1–7.16) | Identity detections/incidents, pivots, incident evolution, exclusions and risk distinctions. |
| Risk Management with Policy Rules (8.1–8.7) | Rule/group purpose, construction, conditions, lifecycle and roles. |
| Configuration and Connectors (9.1–9.13) | DC visibility, subnets, risk settings, MFA/IDaaS connectors, ATI and business privileges. |
| MFA and IDaaS Configuration Basics (10.1–10.5) | Connector settings and how third-party MFA is used alongside Falcon Identity Protection. |
| Falcon Fusion SOAR for Identity Protection (11.1–11.7) | Triggers, conditions, workflow types, branching/loops and goal-based workflows. |
| GraphQL API (12.1–12.5) | Documentation, API keys/permissions, pivots and a privileged-user risk query concept. |

These are the current issuer headings and numbered ranges from the March 2026 PDF. CrowdStrike publishes no domain weights in that guide. The current PDF filename says “Cloud Specialist” even though its body and the program page identify CCIS as Identity Specialist; preserve that source defect. Detailed identity behavior and UI remain subject to current tenant documentation and entitlements.

## Study decisions

### Zero Trust and identity signals

**Topic model.** Zero Trust is an access-decision model, not a single product switch. Distinguish identity, device, network and application context; verify which signals the tenant actually collects. A risk score is an observation used for prioritization, not proof that a user or domain is compromised.

**Evidence:** The [issuer guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/Guide-_-CSU-Exam-Guide-CrowdStrike-Certified-Cloud-Specialist-CCIS_new.pdf) identifies the CCIS role in the document body. Its filename says “Cloud Specialist”; the current [program page](https://www.crowdstrike.com/en-us/crowdstrike-university/crowdstrike-falcon-certification-program/) and PDF body identify Identity Specialist. Do not infer scope from the filename.


### Risk assessment and investigation

**Topic model.** Assess identity risk using a timeline of sign-in, permission, device and account events. Consider service accounts, expected admin activity, legacy authentication and provider-specific signals as possible benign explanations. Keep claims tied to evidence and mark missing identity-provider data as a limitation.

**Evidence:** The [February 2024 identity datasheet](https://www.crowdstrike.com/wp-content/uploads/2024/02/crowdstrike-falcon-identity-threat-protection-data-sheet.pdf) is dated product-family context only. **VERIFY CURRENT** signals and permissions in authenticated tenant documentation.


### Policies, connectors and MFA/IDaaS

**Topic model.** Policy, connector and MFA changes can affect real users. Before a real authorized change, identify the identity provider, scope, test group, owner, fallback access, monitoring and rollback. The 2024 public datasheet is historical product-family context, not current UI or entitlement documentation.

**Unconfirmed — validation needed:** current policy controls, integrations and entitlements require current tenant documentation; no tenant was available. Study only with fictional identities.


### Fusion and API integration

**Topic model.** Fusion and GraphQL/API integrations need explicit identity, permission, secret and audit boundaries. Confirm current supported operations and least-privilege scopes from tenant documentation. Do not infer that a named API or workflow can modify an identity in every tenant; use fictional users and payloads in study examples.

**Evidence:** The [issuer guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/Guide-_-CSU-Exam-Guide-CrowdStrike-Certified-Cloud-Specialist-CCIS_new.pdf) is the source for these role-topic families. The linked 2024 datasheet is not current API or configuration documentation.

## Worked synthetic scenario

A fictional user-risk signal appears during a planned administration task. Compare sign-in, device and change records; distinguish the score from source evidence; consider expected admin work and missing IdP data. Ask the identity owner to verify before proposing a policy action. **Failure mode:** disabling an account from one risk signal without checking impact or recovery.

## Independent practice

Use fictional records only. No live tenant, customer data, endpoint action or cloud resource is needed.

1. Review fictional sign-in and identity-risk events; list observed facts, alternative causes and the next verification step.
2. Draft an access-policy change plan for a synthetic test group, including owner approval, rollback and impact monitoring.
3. Sketch a connector/API data flow and mark the identity, permissions, secrets boundary and audit events.
4. Draft a handoff note that separates observed evidence, inference, uncertainty, owner and next authorized check.

## Applied identity investigation and governance decisions

Use the public [Falcon Identity Threat Protection datasheet](https://www.crowdstrike.com/wp-content/uploads/2024/02/crowdstrike-falcon-identity-threat-protection-data-sheet.pdf) for general product-family context, not current UI or entitlement instructions. A fictional company integrates identity signals for privileged and ordinary accounts.

| Exposure | Decision | Evidence |
|---|---|---|
| Privileged account has uncommon sign-in | evaluate identity, asset and historical behavior in context | current permissions, sign-in records and approved change |
| Domain risk trend worsens | distinguish individual account findings from aggregate assessment | affected population and time interval; quantify contributing risks |
| New authentication connector | validate authorized integration scope and data freshness | expected identity events, missing data and failure alerts |
| Risk-based access change | introduce in authorized test cohort with recovery path | permitted ordinary user, correct challenge/denial and impact |
| API reporting service has broad access | separate service ownership, minimum scope and safe credentials handling | denied unrelated queries and approved audit |
| Identity workflow may disrupt access | authority and safeguards before automation | trigger condition, authorized result and verified recovery |

### Tabletop: identity alert and policy proposal

Fictional account admin-A appears in two risk observations shortly after scheduled maintenance. account-B is least privileged and has no new observations; its connector is stale. Do not equate lack of signals with safety. Check account ownership, actual privileged membership, relevant changes, sign-in context, data freshness and available independent evidence. Next draft a risk-based access control change for a synthetic pilot group, with success criteria, emergency access handled through approved policy, authorized rollback and impact checks. A notification-only workflow can inform the owner without altering access; confirm receipt. Any identity-changing workflow requires explicit scope, authorization and testing.

**VERIFY CURRENT:** identity connectors, enforcement capabilities, risk scoring and API scopes vary by plan and current documentation. No accounts, policies or systems were accessed.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. Why isn't an account's historical trust sufficient for every new request?
2. A risk dashboard increases after an inventory expansion. Does that alone establish deterioration?
3. No signal appears for an account whose connector stopped reporting. What must be recorded?
4. Why review privileged account entitlement and sign-in behavior separately?
5. How should a risk-based policy pilot evaluate normal and restricted cases?
6. An MFA challenge is successful. Does it alone prove all entitlements are appropriate?
7. What access-control checks apply to an API reporting identity?
8. Why verify an automated notification or identity action independently?

### Answer checkpoints

1. Risk and context can change. Zero Trust decisions should rely on current identity, resource, device and policy evidence appropriate to risk.
2. No. Population/visibility shifts can affect aggregates; compare comparable scope, contributors and observation dates.
3. Data freshness and missing coverage. An absence of observed risk is not absence of risk.
4. Entitlement describes allowed access; activity shows observed use. Least privilege and detection are separate questions.
5. Show intended permitted work and appropriate restricted/challenged cases, review business effects and approved recovery procedures before broadening.
6. No. Authentication verifies an identity under configured controls, but authorization scope still needs validation.
7. Dedicated owner, minimal authorized data and operations, safe secret storage and reviewable permitted/denied tests.
8. Trigger or execution status does not prove destination receipt or intended access outcome; check resulting authorized state.

### Distinctions to retain

- Identity risk observation versus confirmed compromise; aggregate risk trend versus specific entitlement.
- Authentication challenge versus authorization; monitor versus enforce.
- Connector health versus confidence in observed identity behavior.

Readiness evidence: identify each trust boundary using the synthetic scenario and document safe approval, monitoring and rollback checkpoints.

## Key terms and phrases

| Term | Meaning | See the study section |
|---|---|---|
| Telemetry | Events and measurements produced by sensors or integrated data sources. | [Zero Trust and identity signals](#zero-trust-and-identity-signals) |
| Event | A recorded observation with fields such as time, source and entity. | [Zero Trust and identity signals](#zero-trust-and-identity-signals) |
| Detection | A product-generated signal that needs analysis; not proof of intent. | [Zero Trust and identity signals](#zero-trust-and-identity-signals) |
| Alert | A notification or queue item surfaced for analyst attention. | [Zero Trust and identity signals](#zero-trust-and-identity-signals) |
| Host | A computing system represented in a security workflow. | [Zero Trust and identity signals](#zero-trust-and-identity-signals) |
| Endpoint | A device or workload that may produce security telemetry. | [Zero Trust and identity signals](#zero-trust-and-identity-signals) |
| Sensor | A component that collects or reports endpoint data. | [Zero Trust and identity signals](#zero-trust-and-identity-signals) |
| Process | A running program instance with attributes and relationships. | [Zero Trust and identity signals](#zero-trust-and-identity-signals) |
| Process lineage | Parent/child process relationships used to understand execution. | [Zero Trust and identity signals](#zero-trust-and-identity-signals) |
| Identity | A human or workload principal and its associated attributes. | [Risk assessment and investigation](#risk-assessment-and-investigation) |
| Indicator | A value or behavior used to recognize or investigate activity. | [Risk assessment and investigation](#risk-assessment-and-investigation) |
| IOC | Indicator of compromise; requires context and validation. | [Risk assessment and investigation](#risk-assessment-and-investigation) |
| Hypothesis | A testable explanation that guides evidence collection. | [Risk assessment and investigation](#risk-assessment-and-investigation) |
| Evidence | Observed records supporting or weakening a conclusion. | [Risk assessment and investigation](#risk-assessment-and-investigation) |
| Timestamp | A time value whose zone and source must be known. | [Risk assessment and investigation](#risk-assessment-and-investigation) |
| Scope | The entities, data and period included in a review. | [Risk assessment and investigation](#risk-assessment-and-investigation) |
| Triage | Initial prioritization and evidence review. | [Risk assessment and investigation](#risk-assessment-and-investigation) |
| Investigation | A structured process for testing explanations against records. | [Risk assessment and investigation](#risk-assessment-and-investigation) |
| False positive | Benign activity incorrectly treated as suspicious or malicious. | [Policies, connectors and MFA/IDaaS](#policies-connectors-and-mfaidaas) |
| False negative | Relevant activity not surfaced by a detection or search. | [Policies, connectors and MFA/IDaaS](#policies-connectors-and-mfaidaas) |
| Confidence | How strongly the available evidence supports a finding. | [Policies, connectors and MFA/IDaaS](#policies-connectors-and-mfaidaas) |
| ATT&CK tactic | A behavioral objective category in MITRE ATT&CK. | [Policies, connectors and MFA/IDaaS](#policies-connectors-and-mfaidaas) |
| ATT&CK technique | A behavior description in MITRE ATT&CK; not actor attribution. | [Policies, connectors and MFA/IDaaS](#policies-connectors-and-mfaidaas) |
| Escalation | Routing a case to an authorized owner for further action. | [Policies, connectors and MFA/IDaaS](#policies-connectors-and-mfaidaas) |
| Audit trail | Recorded evidence of review, ownership and actions. | [Policies, connectors and MFA/IDaaS](#policies-connectors-and-mfaidaas) |
| Zero Trust | Access model that evaluates context instead of trusting network location. | [Policies, connectors and MFA/IDaaS](#policies-connectors-and-mfaidaas) |
| IdP | Identity provider that manages or authenticates identities. | [Policies, connectors and MFA/IDaaS](#policies-connectors-and-mfaidaas) |
| MFA | Multi-factor authentication. | [Fusion and API integration](#fusion-and-api-integration) |
| IDaaS | Identity as a service. | [Fusion and API integration](#fusion-and-api-integration) |
| Connector | Integration carrying identity signals or actions. | [Fusion and API integration](#fusion-and-api-integration) |
| Domain risk | Risk context associated with a domain or identity environment. | [Fusion and API integration](#fusion-and-api-integration) |
| User risk | Risk context associated with a user account. | [Fusion and API integration](#fusion-and-api-integration) |
| Policy | Rule set governing access or security behavior. | [Fusion and API integration](#fusion-and-api-integration) |
| Fusion | CrowdStrike named workflow/automation capability; tenant features vary. | [Fusion and API integration](#fusion-and-api-integration) |
| GraphQL | API query language; supported operations and permissions vary. | [Fusion and API integration](#fusion-and-api-integration) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. The exam guide is the scope source; the supplements do not fill an unavailable objective map.

| Resource | Access | Estimated time |
|---|---|---|
| [Official CCIS exam guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/Guide-_-CSU-Exam-Guide-CrowdStrike-Certified-Cloud-Specialist-CCIS_new.pdf) — CrowdStrike issuer PDF (March 2026) | Public. Current objective headings/ranges are recorded above; no weights are published. | About 30–60 minutes for a first pass (planning estimate; no publisher duration exposed). |
| [Falcon Certification Program](https://www.crowdstrike.com/en-us/crowdstrike-university/crowdstrike-falcon-certification-program/) and [FAQ](https://www.crowdstrike.com/en-us/crowdstrike-university/faq/) — CrowdStrike pages checked December 22, 2026 | Public. Credential status, registration and training terms; no technical how-to. | About 10–15 minutes (planning estimate). |
| [Falcon Identity Threat Protection datasheet (February 2024)](https://www.crowdstrike.com/wp-content/uploads/2024/02/crowdstrike-falcon-identity-threat-protection-data-sheet.pdf) | public but dated product-family context; not current UI or entitlement instructions. | About 15–30 minutes for selected sections (estimate; no publisher duration exposed). |

| [IDP 270 — Identity Protection](https://www.crowdstrike.com/en-us/resources/data-sheets/crowdstrike-university-idp-270-course-syllabus/) | CrowdStrike University access; instructor-led enrollment requires eligible training credits or subscription. | 1 day / 8 hours (publisher estimate) | Domain posture, policy controls, integrations, workflows, hunting and reporting. A strong supplement, not complete CCIS coverage. |
| [IDP 170 — Falcon Identity Protection Fundamentals](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) | Self-paced eLearning; included with CrowdStrike University access. | 1 hour (publisher estimate) | Optional foundation on behavior analytics, identity threats, Zero Trust and multifactor authentication; not complete exam preparation. |

The September 2026 [CrowdStrike University Training Catalog](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) lists these course hours. **VERIFY CURRENT** account entitlement, training-credit terms and schedule; course access does not establish complete exam coverage.
## Review state

This guide is **review-required**. It does not include exam questions or claim complete technical coverage. The March 2026 PDF headings and objective-number ranges were extracted, but each objective has not received full technical treatment and claim-by-claim validation. The PDF filename mismatch remains documented. No Falcon tenant or lab was accessed. CrowdStrike and Pearson remain authoritative for credential terms; current tenant documentation is authoritative for product behavior.

