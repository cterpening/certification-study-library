---
exam_code: CCSA
vendor_id: crowdstrike
official_blueprint: https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/crowdstrike-university-ccsa-certification-exam-guide.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# CrowdStrike Certified SIEM Analyst Study Guide

> **Independent AI-assisted resource.** CrowdStrike’s individual exam guide is authoritative. This limited guide records the dated issuer guide’s current objective headings and ranges below. It does not provide full technical depth for every objective or guarantee tenant access; no objective weights are published.

**Scope and version.** The packet reports CQL, Next-Gen SIEM query/dashboard use, detection logic, correlation, investigations/case management, reporting and ATT&CK. Keep this as a bounded topic map until the current issuer PDF headings and wording are transcribed. **VERIFY CURRENT** the linked guide version, Pearson delivery, voucher, age/experience terms and three-year validity before booking. The program FAQ says training is not a mandatory prerequisite; role-specific experience advice can vary.

## Exam essentials

The [current program page](https://www.crowdstrike.com/en-us/crowdstrike-university/crowdstrike-falcon-certification-program/) and [CrowdStrike University FAQ](https://www.crowdstrike.com/en-us/crowdstrike-university/faq/) describe the 60-question, 90-minute proctored exam format, Pearson OnVUE or test-center scheduling, and three-year credential validity. Verify the individual guide for code-specific experience advice and the current appointment terms. **VERIFY CURRENT** these details before purchase.

> **About related items:** These broader security and platform concepts explain role context; they do not add exam objectives.

## Objective map — January 2026 issuer guide

| Published objective | Coverage in this limited guide |
|---|---|
| Querying and Analytics (1.1–1.5) | CQL filters/operators/time, dashboards/scripts, result interpretation, cross-source pivots and CPS-based normalization. |
| Detection Logic and Alert Analysis (2.1–2.5) | Correlation-rule purpose, first-/third-party detection types, ATT&CK context, false positives and alert metadata. |
| Incident Investigation (3.1–3.9) | Correlate source logs, assess behaviors and scope, pivot on observables, recommend response, use existing Fusion workflows, and account for data-source retention. |
| Reporting and Communication (4.1–4.2) | Summarize a case and use aggregations/visuals to communicate trends. |

These are the current issuer headings and numbered ranges from the January 2026 PDF. CrowdStrike publishes no domain weights in that guide. Query syntax, retention and available data sources vary by tenant and configuration.

## Study decisions

### Queries and dashboards

**Topic model.** An analyst query should answer a defined investigation question. Confirm which source produced the events, what the fields mean, and whether the time zone and interval match the question. Verify current CQL syntax and feature access in the tenant; an example from a public overview is not a universal query contract.

**Evidence:** The [issuer guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/crowdstrike-university-ccsa-certification-exam-guide.pdf) defines exam scope. The public [Next-Gen SIEM overview](https://developer.crowdstrike.com/ngsiem/overview/) provides broader technical context, not a full query reference.


### Detection logic and correlation

**Topic model.** Detection logic and correlation combine signals under explicit rules. Explain the join condition, time window, threshold and expected benign pattern. A correlated alert may indicate related events without proving common cause. Test both positive and benign synthetic cases before proposing rule changes.

**Evidence:** The [issuer guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/crowdstrike-university-ccsa-certification-exam-guide.pdf) is the scope authority; the [SIEM overview](https://developer.crowdstrike.com/ngsiem/overview/) is a technical supplement. **VERIFY CURRENT** rule behavior and feature availability.


### Investigation and case management

**Topic model.** Investigation and case management keep evidence, ownership and decision state visible. Separate direct observations from interpretation, note source coverage and retention limits, assign the next check and preserve a clear audit trail. Case closure should say what was resolved and what remains uncertain.

**Evidence:** The first-party [investigation workflow](https://developer.crowdstrike.com/accomplish/investigate-threats/) supports general workflow concepts; current case UI and tenant permissions still require verification.


### Reporting and ATT&CK context

**Topic model.** Reports and dashboards summarize a selected dataset, not the whole environment. State filters, time range, source coverage and denominator. Map behavior to ATT&CK only when the evidence supports it; do not use a technique label as actor attribution. Data ingestion, retention, parsers and AI features can depend on plan and tenant configuration.

**VERIFY CURRENT** retention, parser coverage, query limits and AI feature access in the target tenant. The [Falcon Next-Gen SIEM FAQ](https://www.crowdstrike.com/en-us/blog/falcon-next-gen-siem-top-faqs/) is a public product FAQ, not a configuration manual.

## Worked synthetic scenario

A synthetic rule relates a failed sign-in to a later success for the same demo account. Check the account key, time zone, source coverage and correlation window. Test a positive example and a benign pair from a shared workstation. A close timestamp alone does not prove common cause; document the limitation before recommending rule changes.

## Independent practice

Use fictional records only. No live tenant, customer data, endpoint action or cloud resource is needed.

1. Use a small synthetic event table to draft a query goal, filters, expected evidence and false-positive check.
2. Review a mock correlated alert and explain which events are directly linked and which are only temporally close.
3. Write a case summary that gives observed facts, ATT&CK context, open questions and a safe owner-approved next step.
4. Draft a handoff note that separates observed evidence, inference, uncertainty, owner and next authorized check.

## Applied SIEM analyst decisions

Use the [Falcon Next-Gen SIEM developer overview](https://developer.crowdstrike.com/ngsiem/overview/) and [Falcon Next-Gen SIEM FAQ](https://www.crowdstrike.com/en-us/blog/falcon-next-gen-siem-top-faqs/) as public context for querying and investigating data. Field names below are fictional labels, not promised CQL schema.

| UTC | Source | Actor | Observation |
|---|---|---|---|
| 10:00 | IdP | user-A | failed sign-in |
| 10:01 | IdP | user-A | failed sign-in |
| 10:02 | IdP | user-A | successful sign-in |
| 10:03 | Endpoint | host-7 | security observation |
| 10:04 | IdP | user-B | successful sign-in |

### Tabletop: from correlation to a case

In the fictional fixture, a rule counts repeated sign-in failures then success. Group by intended identity and time, validate failed/success semantics and compare expected count with result. Do not link host-7 to user-A solely by timing. Request a documented relationship, endpoint context and asset ownership. If the related source's retention only includes the last hour, specify that investigation limit in the case. Review whether user-A's ordinary behavior or a planned test could explain the pattern. A dashboard should show distinct actors as well as raw event count, since one repeated event can skew aggregate trends.

Create a case summary with known events, possible relationships, evidence gaps and safe next checks. Select a preapproved notification workflow only when appropriate; confirm the assignment reached its destination. No actual CQL query, live tenant or response was used.

**VERIFY CURRENT:** field names, query syntax, detection source, retention and case features depend on current configuration.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. Why normalize equivalent actor identifiers across sources before correlation?
2. In the fixture, is the host-7 observation proved to be related to user-A?
3. How can duplicate events affect a correlation rule?
4. Why compare a detection with a benign operational baseline?
5. A query returns zero events over a month but source retention is only one hour. What can you conclude?
6. Why include distinct affected actors alongside event counts?
7. When is an ATT&CK label supported in a case?
8. A workflow indicates successful trigger evaluation. Has the destination necessarily received the notification?

### Answer checkpoints

1. Comparable identities aid correct matching; validate mappings to avoid combining distinct people or accounts.
2. No. Similar time is only a possible lead; confirm identity/host mapping and relevant event evidence.
3. Repeated identical source records may inflate counts or trigger thresholds. Inspect unique identifiers and deduplication behavior.
4. Normal change/test patterns can resemble alerts; compare context, owner and evidence before assigning incident status.
5. Only that no matching records were found in accessible data. Unavailable historical records cannot establish no activity.
6. Distinct actor counts describe affected population; raw counts describe volume. One noisy source or actor can dominate event volume.
7. When observed behavior matches the defined technique, documented with relevant evidence and confidence. Avoid attributing actors without proof.
8. No. Verify execution, destination receipt and failure/duplicate handling.

### Distinctions to retain

- Search result versus supported finding; temporal proximity versus direct relationship.
- No matching data versus no activity; event count versus impacted population.
- Detection, investigation and notification success are separate states.

Readiness evidence: reproduce the fixture's expected query result, explain the missing relationship, and write a bounded evidence-based case note.

## Key terms and phrases

| Term | Meaning | See the study section |
|---|---|---|
| Telemetry | Events and measurements produced by sensors or integrated data sources. | [Queries and dashboards](#queries-and-dashboards) |
| Event | A recorded observation with fields such as time, source and entity. | [Queries and dashboards](#queries-and-dashboards) |
| Detection | A product-generated signal that needs analysis; not proof of intent. | [Queries and dashboards](#queries-and-dashboards) |
| Alert | A notification or queue item surfaced for analyst attention. | [Queries and dashboards](#queries-and-dashboards) |
| Host | A computing system represented in a security workflow. | [Queries and dashboards](#queries-and-dashboards) |
| Endpoint | A device or workload that may produce security telemetry. | [Queries and dashboards](#queries-and-dashboards) |
| Sensor | A component that collects or reports endpoint data. | [Queries and dashboards](#queries-and-dashboards) |
| Process | A running program instance with attributes and relationships. | [Queries and dashboards](#queries-and-dashboards) |
| Process lineage | Parent/child process relationships used to understand execution. | [Queries and dashboards](#queries-and-dashboards) |
| Identity | A human or workload principal and its associated attributes. | [Detection logic and correlation](#detection-logic-and-correlation) |
| Indicator | A value or behavior used to recognize or investigate activity. | [Detection logic and correlation](#detection-logic-and-correlation) |
| IOC | Indicator of compromise; requires context and validation. | [Detection logic and correlation](#detection-logic-and-correlation) |
| Hypothesis | A testable explanation that guides evidence collection. | [Detection logic and correlation](#detection-logic-and-correlation) |
| Evidence | Observed records supporting or weakening a conclusion. | [Detection logic and correlation](#detection-logic-and-correlation) |
| Timestamp | A time value whose zone and source must be known. | [Detection logic and correlation](#detection-logic-and-correlation) |
| Scope | The entities, data and period included in a review. | [Detection logic and correlation](#detection-logic-and-correlation) |
| Triage | Initial prioritization and evidence review. | [Detection logic and correlation](#detection-logic-and-correlation) |
| Investigation | A structured process for testing explanations against records. | [Detection logic and correlation](#detection-logic-and-correlation) |
| False positive | Benign activity incorrectly treated as suspicious or malicious. | [Investigation and case management](#investigation-and-case-management) |
| False negative | Relevant activity not surfaced by a detection or search. | [Investigation and case management](#investigation-and-case-management) |
| Confidence | How strongly the available evidence supports a finding. | [Investigation and case management](#investigation-and-case-management) |
| ATT&CK tactic | A behavioral objective category in MITRE ATT&CK. | [Investigation and case management](#investigation-and-case-management) |
| ATT&CK technique | A behavior description in MITRE ATT&CK; not actor attribution. | [Investigation and case management](#investigation-and-case-management) |
| Escalation | Routing a case to an authorized owner for further action. | [Investigation and case management](#investigation-and-case-management) |
| Audit trail | Recorded evidence of review, ownership and actions. | [Investigation and case management](#investigation-and-case-management) |
| SIEM | Security information and event management capability. | [Investigation and case management](#investigation-and-case-management) |
| Data source | Origin of events included in an investigation. | [Investigation and case management](#investigation-and-case-management) |
| Parser | Component that interprets source data into searchable fields. | [Reporting and ATT&CK context](#reporting-and-attck-context) |
| Normalization | Mapping different source fields into a consistent model. | [Reporting and ATT&CK context](#reporting-and-attck-context) |
| Correlation | Relating events using explicit fields or rules. | [Reporting and ATT&CK context](#reporting-and-attck-context) |
| Dashboard | Selected visual summary of data and filters. | [Reporting and ATT&CK context](#reporting-and-attck-context) |
| Case | Tracked investigation with ownership and status. | [Reporting and ATT&CK context](#reporting-and-attck-context) |
| Retention | How long data remains queryable under a plan. | [Reporting and ATT&CK context](#reporting-and-attck-context) |
| Query result | Records selected by a query; bounded by source and filters. | [Reporting and ATT&CK context](#reporting-and-attck-context) |
| Detection rule | Logic that surfaces activity for analyst review. | [Reporting and ATT&CK context](#reporting-and-attck-context) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. The exam guide is the scope source; the supplements do not fill an unavailable objective map.

| Resource | Access | Estimated time |
|---|---|---|
| [Official CCSA exam guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/crowdstrike-university-ccsa-certification-exam-guide.pdf) — CrowdStrike issuer PDF (January 2026) | Public. Current objective headings/ranges are recorded above; no weights are published. | About 30–60 minutes for a first pass (planning estimate; no publisher duration exposed). |
| [Falcon Certification Program](https://www.crowdstrike.com/en-us/crowdstrike-university/crowdstrike-falcon-certification-program/) and [FAQ](https://www.crowdstrike.com/en-us/crowdstrike-university/faq/) — CrowdStrike pages checked December 22, 2026 | Public. Credential status, registration and training terms; no technical how-to. | About 10–15 minutes (planning estimate). |
| [Falcon Next-Gen SIEM developer overview](https://developer.crowdstrike.com/ngsiem/overview/) | public technical concepts; not full exam/course coverage. | About 15–30 minutes for selected sections (estimate; no publisher duration exposed). |
| [Falcon Next-Gen SIEM FAQ](https://www.crowdstrike.com/en-us/blog/falcon-next-gen-siem-top-faqs/) | public product FAQ; not a configuration manual. | About 15–30 minutes for selected sections (estimate; no publisher duration exposed). |

| [CQL 101 — CrowdStrike Query Language Fundamentals 1](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) | CrowdStrike University access; confirm current availability. | 20 minutes (publisher estimate) | Optional short introduction to query-language vocabulary. |
| [CQL 102 — CrowdStrike Query Language Fundamentals 2](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) | CrowdStrike University access; confirm current availability. | 1 hour (publisher estimate) | Short query foundation; pair with current product documentation and the exam guide. |
| [SIEM 211 — Incident Response and Investigation in Falcon Next-Gen SIEM](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) | CrowdStrike University access; instructor-led enrollment requires eligible training credits or subscription. | 1 day / 8 hours (publisher estimate) | Incident investigation and response. Useful supplementary training for CCSA; does not cover all objectives alone. |
| [SIEM 220 — Building Detection Rules and Dashboards in Falcon Next-Gen SIEM](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) | CrowdStrike University access; instructor-led enrollment requires eligible training credits or subscription. | 1 day / 8 hours (publisher estimate) | Detection content, dashboards and reporting workflows. |
| [CQL 201 — Designing and Optimizing CQL Queries](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) | CrowdStrike University access; check current prerequisites and availability. | 1 day / 8 hours (publisher estimate) | Optional advanced query depth; not required for every CCSA candidate. |

The September 2026 [CrowdStrike University Training Catalog](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) lists these course hours. **VERIFY CURRENT** account entitlement, training-credit terms and schedule; these courses supplement the exam guide and technical documentation.
## Review state

This guide is **review-required**. It does not include exam questions or claim complete technical coverage. The January 2026 PDF headings and objective-number ranges were extracted, but each objective has not received full technical treatment and claim-by-claim validation. No Falcon tenant or lab was accessed. CrowdStrike and Pearson remain authoritative for credential terms; current tenant documentation is authoritative for product behavior.

