---
exam_code: CCFH
vendor_id: crowdstrike
official_blueprint: https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfh-certification-exam-guide.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# CrowdStrike Certified Falcon Hunter Study Guide

> **Independent AI-assisted resource.** CrowdStrike’s individual exam guide is authoritative. This limited guide records the dated issuer guide’s current objective headings and ranges below. It does not provide full technical depth for every objective or guarantee tenant access; no objective weights are published.

**Scope and version.** The July 2026 issuer guide’s seven headings and objective-number ranges are recorded below. Do not reuse older SPL-focused material as a substitute for the current CQL scope. **VERIFY CURRENT** the linked guide version, Pearson delivery, voucher, age/experience terms and three-year validity before booking. The program FAQ says training is not a mandatory prerequisite; role-specific experience advice can vary.

## Exam essentials

The [current program page](https://www.crowdstrike.com/en-us/crowdstrike-university/crowdstrike-falcon-certification-program/) and [CrowdStrike University FAQ](https://www.crowdstrike.com/en-us/crowdstrike-university/faq/) describe the 60-question, 90-minute proctored exam format, Pearson OnVUE or test-center scheduling, and three-year credential validity. Verify the individual guide for code-specific experience advice and the current appointment terms. **VERIFY CURRENT** these details before purchase.

> **About related items:** These broader security and platform concepts explain role context; they do not add exam objectives.

## Objective map — July 2026 issuer guide

| Published objective | Coverage in this limited guide |
|---|---|
| MITRE ATT&CK Frameworks (1.1–1.3) | Explain kill-chain stages, use ATT&CK to model behavior, and communicate supported findings without attributing an actor. |
| Detection Analysis (2.1–2.3) | Compare host/process timelines and identify when to pivot to another investigation tool. |
| Search and Investigation Tools (3.1–3.4) | Interpret file/process metadata, select user/host/hash/IP/domain pivots and read dashboard results. |
| Event Search (4.1–4.8) | CQL syntax and searches, event types/relationships, filtering, formatting, time conversion and dashboards. Exact syntax varies by current product version. |
| Reports and References (5.1–5.3) | Use Hunt/Visibility reports and the event data dictionary to refine interpretation. |
| Hunting Analytics (6.1–6.8) | Assess behavior, target context, evidence quality, false positives, shell activity, infection patterns and initial-vector vulnerabilities. |
| Hunting Methodology (7.1–7.5) | Hypothesis-led hunts, outlier analysis, EAM queries and process-tree investigation. |

These are the current issuer headings and numbered ranges from the July 2026 PDF. CrowdStrike publishes no domain weights in that guide. CQL fields, event availability and console behavior remain tenant/version-dependent.

## Study decisions

### Hunting hypothesis and ATT&CK

**Topic model.** A hunt starts with a falsifiable hypothesis: behavior, entity, time window, data source and expected evidence. ATT&CK helps describe the behavior family, but an ATT&CK label is not attribution. State what result would support the hypothesis, what would weaken it and which telemetry gap might make a negative result inconclusive.

**Evidence:** The [issuer exam guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfh-certification-exam-guide.pdf) is the scope source. ATT&CK classification is contextual and does not establish actor identity.


### CQL searches and detection pivots

**Topic model.** Use CQL as the reported current query language and verify exact syntax, field names and time filters in current tenant documentation. Build a query from one question and a small synthetic event set; avoid copying stale SPL examples. Search results depend on source coverage, access, indexing, retention and time settings.

**Evidence:** The [issuer guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfh-certification-exam-guide.pdf) is the source for the reported CQL topic. **Unconfirmed — validation needed:** exact current syntax/fields require authenticated tenant documentation; no query syntax is reproduced here.


### Event structure and relationships

**Topic model.** Events carry fields and relationships. Compare process, host, user, network and timestamp values; record which relationship is explicit and which is an inference. A pivot from one entity to another is useful when the join key and time boundary are justified. Similar names or nearby timestamps alone do not establish a shared cause.

**Evidence:** The [issuer guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfh-certification-exam-guide.pdf) supports the role topic. The first-party [investigation workflow](https://developer.crowdstrike.com/accomplish/investigate-threats/) is a public supplement, not a current field reference.


### Investigation and findings

**Topic model.** An investigation note should let another analyst reproduce the hunt. Include hypothesis, query purpose, filters and time zone, data source, returned evidence, benign alternative, limitations and next step. A zero-result query can mean absent activity, missing telemetry, a wrong field or an overly narrow time window; test those possibilities before closing.

**VERIFY CURRENT** source coverage, indexing, retention and query permissions in the applicable tenant before drawing conclusions.

## Worked synthetic scenario

A hunt asks whether a script launched an unusual child process on a test endpoint. State a benign alternative, expected source fields and time interval without assuming query syntax. Compare synthetic parent/child events and note source coverage. A zero-result search remains inconclusive until missing telemetry and incorrect filters are ruled out.

## Independent practice

Use fictional records only. No live tenant, customer data, endpoint action or cloud resource is needed.

1. Write a hunt hypothesis for a fictional process chain; list the evidence fields and a benign explanation to test.
2. Review synthetic event rows and identify which relationships are observed versus inferred.
3. Draft a reproducible hunt note with query intent, time bounds, data source, result, limitations and escalation threshold.
4. Draft a handoff note that separates observed evidence, inference, uncertainty, owner and next authorized check.

## Applied hunt design and evidence quality

Use [CrowdStrike investigation workflow](https://developer.crowdstrike.com/accomplish/investigate-threats/) for public concepts and the July 2026 issuer scope for search, investigation and analytical responsibilities. A fictional hunt examines deviations from approved software maintenance, without conducting any offensive actions.

| Hunt step | Decision | Evidence |
|---|---|---|
| Form hypothesis | identify expected and unexpected activity and affected population | clear testable statement, asset class, time bounds |
| Select sources | choose records relevant to the hypothesis and compare available coverage | source dictionary, freshness, retention and missing fields |
| Filter and pivot | narrow on observed relevant identities/hosts/artifact references | reproducible query intent, result rows and relationship evidence |
| Examine outliers | compare comparable asset cohorts and normal operational patterns | baseline distribution, sample size and plausible benign explanation |
| Map behavior | annotate ATT&CK context supported by records | evidence of technique, uncertainty and no unsupported attribution |
| Conclude | distinguish confirmed finding, disproved hypothesis and inconclusive evidence | documented scope, limitations, review/escalation owner |

### Tabletop: compare three fictional hosts

Host-A and Host-B belong to a scheduled maintenance cohort; Host-C belongs to a different owner. Invent one identical observation on each during the maintenance window, but only Host-A and Host-B have matching authorized change records. Test the hypothesis that unusual observations outside authorized maintenance merit investigation. Begin with all three as leads, then check documented asset classification, timestamps and maintenance records. Host-C remains unverified, not conclusively malicious. Explain what additional records would distinguish an overlooked change from a security concern. Preserve query intent, time boundaries, result counts and coverage caveats. A missing record from an expired retention window cannot rule out behavior.

**VERIFY CURRENT:** supported event types, query syntax and field semantics vary; use current documented event references before performing a tenant-authorized search. This synthetic exercise was not run.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. What makes a hunt hypothesis testable?
2. Why compare equivalent asset cohorts instead of all devices indiscriminately?
3. A record lacks a parent relationship field. Can the relationship be inferred as certain from timing?
4. Why preserve event timestamps and the selected investigation interval?
5. A search finds no occurrences but relevant telemetry is absent for half the population. What is justified?
6. How does an outlier differ from a malicious finding?
7. What does an ATT&CK mapping contribute to a hunt note?
8. What should another analyst receive to reproduce a hunt?

### Answer checkpoints

1. A clearly defined expected or unexpected behavior, population, observation window and evidence that could support or refute it.
2. Different asset types and maintenance schedules produce different normal patterns. A valid baseline compares similar contexts.
3. No. Missing relationship evidence leaves uncertainty; inspect supported process data and alternative sources.
4. A time-bound record allows correlation and reproducibility; normalize time representation without confusing event and ingestion time.
5. No matching observations were found in available telemetry. The uncovered population remains an evidence gap.
6. Outlier means different from a defined baseline, not automatically harmful; investigate context and corroboration.
7. Shared behavioral terminology and defensible scope for communicating observations; it does not identify an attacker by itself.
8. Hypothesis, data sources, time bounds, query intent/filters, observed results, thresholds, caveats and next authorized check.

### Distinctions to retain

- Proactive hypothesis versus alert-led investigation; outlier versus proved malicious event.
- Data dictionary meaning versus assumed schema; event time versus ingestion time.
- Inconclusive evidence is not a clean security verdict.

Readiness evidence: explain the fixture, reproduce the cohort comparison and document why a lead stayed unverified.

## Key terms and phrases

| Term | Meaning | See the study section |
|---|---|---|
| Telemetry | Events and measurements produced by sensors or integrated data sources. | [Hunting hypothesis and ATT&CK](#hunting-hypothesis-and-attck) |
| Event | A recorded observation with fields such as time, source and entity. | [Hunting hypothesis and ATT&CK](#hunting-hypothesis-and-attck) |
| Detection | A product-generated signal that needs analysis; not proof of intent. | [Hunting hypothesis and ATT&CK](#hunting-hypothesis-and-attck) |
| Alert | A notification or queue item surfaced for analyst attention. | [Hunting hypothesis and ATT&CK](#hunting-hypothesis-and-attck) |
| Host | A computing system represented in a security workflow. | [Hunting hypothesis and ATT&CK](#hunting-hypothesis-and-attck) |
| Endpoint | A device or workload that may produce security telemetry. | [Hunting hypothesis and ATT&CK](#hunting-hypothesis-and-attck) |
| Sensor | A component that collects or reports endpoint data. | [Hunting hypothesis and ATT&CK](#hunting-hypothesis-and-attck) |
| Process | A running program instance with attributes and relationships. | [Hunting hypothesis and ATT&CK](#hunting-hypothesis-and-attck) |
| Process lineage | Parent/child process relationships used to understand execution. | [Hunting hypothesis and ATT&CK](#hunting-hypothesis-and-attck) |
| Identity | A human or workload principal and its associated attributes. | [CQL searches and detection pivots](#cql-searches-and-detection-pivots) |
| Indicator | A value or behavior used to recognize or investigate activity. | [CQL searches and detection pivots](#cql-searches-and-detection-pivots) |
| IOC | Indicator of compromise; requires context and validation. | [CQL searches and detection pivots](#cql-searches-and-detection-pivots) |
| Hypothesis | A testable explanation that guides evidence collection. | [CQL searches and detection pivots](#cql-searches-and-detection-pivots) |
| Evidence | Observed records supporting or weakening a conclusion. | [CQL searches and detection pivots](#cql-searches-and-detection-pivots) |
| Timestamp | A time value whose zone and source must be known. | [CQL searches and detection pivots](#cql-searches-and-detection-pivots) |
| Scope | The entities, data and period included in a review. | [CQL searches and detection pivots](#cql-searches-and-detection-pivots) |
| Triage | Initial prioritization and evidence review. | [CQL searches and detection pivots](#cql-searches-and-detection-pivots) |
| Investigation | A structured process for testing explanations against records. | [CQL searches and detection pivots](#cql-searches-and-detection-pivots) |
| False positive | Benign activity incorrectly treated as suspicious or malicious. | [Event structure and relationships](#event-structure-and-relationships) |
| False negative | Relevant activity not surfaced by a detection or search. | [Event structure and relationships](#event-structure-and-relationships) |
| Confidence | How strongly the available evidence supports a finding. | [Event structure and relationships](#event-structure-and-relationships) |
| ATT&CK tactic | A behavioral objective category in MITRE ATT&CK. | [Event structure and relationships](#event-structure-and-relationships) |
| ATT&CK technique | A behavior description in MITRE ATT&CK; not actor attribution. | [Event structure and relationships](#event-structure-and-relationships) |
| Escalation | Routing a case to an authorized owner for further action. | [Event structure and relationships](#event-structure-and-relationships) |
| Audit trail | Recorded evidence of review, ownership and actions. | [Event structure and relationships](#event-structure-and-relationships) |
| CQL | CrowdStrike Query Language; verify current syntax and fields. | [Event structure and relationships](#event-structure-and-relationships) |
| Pivot | Search transition from one event/entity to a related item. | [Event structure and relationships](#event-structure-and-relationships) |
| Search field | Attribute used to select or filter event records. | [Investigation and findings](#investigation-and-findings) |
| Query | Expression that selects or aggregates matching records. | [Investigation and findings](#investigation-and-findings) |
| Metadata | Fields that describe an event, source or entity. | [Investigation and findings](#investigation-and-findings) |
| Time window | Period searched; use correct zone and boundary. | [Investigation and findings](#investigation-and-findings) |
| Hunt | Proactive search for behavior or evidence. | [Investigation and findings](#investigation-and-findings) |
| Baseline | Expected benign pattern used for comparison. | [Investigation and findings](#investigation-and-findings) |
| ATT&CK mapping | Behavior classification grounded in observed evidence. | [Investigation and findings](#investigation-and-findings) |
| Reproducibility | Ability for another analyst to repeat the same scoped search. | [Investigation and findings](#investigation-and-findings) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. The exam guide is the scope source; the supplements do not fill an unavailable objective map.

| Resource | Access | Estimated time |
|---|---|---|
| [Official CCFH exam guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfh-certification-exam-guide.pdf) — CrowdStrike issuer PDF (July 2026) | Public. Current objective headings/ranges are recorded above; no weights are published. | About 30–60 minutes for a first pass (planning estimate; no publisher duration exposed). |
| [Falcon Certification Program](https://www.crowdstrike.com/en-us/crowdstrike-university/crowdstrike-falcon-certification-program/) and [FAQ](https://www.crowdstrike.com/en-us/crowdstrike-university/faq/) — CrowdStrike pages checked December 22, 2026 | Public. Credential status, registration and training terms; no technical how-to. | About 10–15 minutes (planning estimate). |
| [CrowdStrike investigation workflow](https://developer.crowdstrike.com/accomplish/investigate-threats/) | public first-party investigation concepts; does not establish current CQL syntax or tenant fields. | About 15–30 minutes for selected sections (estimate; no publisher duration exposed). |
| [FALCON 202 — Investigating and Querying Event Data with Falcon EDR](https://www.crowdstrike.com/en-us/resources/data-sheets/crowdstrike-university-falcon-202-course-syllabus/) | CrowdStrike University access; instructor-led enrollment requires eligible training credits or subscription. | 1 day / 8 hours (publisher estimate) | Hands-on investigation, CQL, event correlation, reports and hunting hypotheses. Prior Falcon familiarity and investigation experience are expected; FALCON 201 or equivalent is a prerequisite. |
| [FALCON 302 — Advanced Threat Hunting with Falcon](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) | CrowdStrike University access; 6 training credits or eligible Flex for Services subscription. The public catalog names the audience but does not state formal prerequisites; confirm enrollment requirements and schedule. | 3 days / 24 hours (publisher estimate) | Optional advanced hunting depth; not required for every candidate and not a substitute for the current exam guide. |

The September 2026 [CrowdStrike University Training Catalog](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) lists these course hours. **VERIFY CURRENT** account entitlement, prerequisites, training-credit terms and schedule; the courses are supplementary and do not establish complete exam coverage.
## Review state

This guide is **review-required**. It does not include exam questions or claim complete technical coverage. The July 2026 PDF headings and objective-number ranges were extracted, but each objective has not received full technical treatment and claim-by-claim validation. No Falcon tenant or lab was accessed. CrowdStrike and Pearson remain authoritative for credential terms; current tenant documentation is authoritative for product behavior.

