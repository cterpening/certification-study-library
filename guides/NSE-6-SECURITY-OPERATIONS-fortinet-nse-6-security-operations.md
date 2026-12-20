---
exam_code: NSE-6-SECURITY-OPERATIONS
vendor_id: fortinet
official_blueprint: https://training.fortinet.com/local/staticpage/view.php?page=nse_6_security_operations
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: source-validated
last_verified: 2026-10-28
upcoming_change_status: none-announced
upcoming_change_checked: 2026-10-28
---

# Fortinet NSE 6 in Security Operations Study Guide

> **Independent AI-assisted resource — SOURCES + PUBLIC REQUIREMENTS CHECKED; HUMAN REVIEW PENDING.** The pathway, current detailed option pages, announced placeholders, official documentation, and policy sources were checked October 28, 2026.

**Current baseline:** This is a certification pathway. Hold active **NSE 4 FortiOS** and pass **one** proctored Security Operations exam within two years: FortiSIEM Analyst, FortiNDR Cloud Analyst, FortiSOAR Analyst, FortiRecon 26 Analyst, or FortiDeceptor 6.2 Administrator. The certification is active for two years from the date the most recent certification requirement is completed.<br>
**Exam contract:** FortiSIEM 7.4 lists 70 minutes and 35–40 questions; FortiNDR Cloud 26 lists 65 minutes and 30–40 questions; FortiSOAR 7.6 lists 75 minutes and 35–45 questions. Verify the chosen page before booking.<br>
**Current route update:** The exam pages and track list FortiRecon 26 Analyst and FortiDeceptor 6.2 Administrator as **Available**. Each page lists 60 minutes, 30–40 questions, and English. FortiRecon covers onboarding, ASM, Brand Protection, Adversary Centric Intelligence, reports, orchestration, and APIs; FortiDeceptor covers system/deception configuration, lures/decoys, incident analysis, strategies, integrations, and troubleshooting. Consult each live page for its detailed tasks.<br>
**Integrity:** Use public documentation, authorized labs, and original questions. Reject dumps, recalled questions, and “guaranteed match” products.

> **September 17, 2026 contract check:** Current official exam and track pages were inspected; the exam times and prerequisite statements above reflect that check. Historical objective snapshots and full technical-review dates remain unchanged. See the [exam validation report](../docs/research/2026-09-17-exam-validation.md).

## How to use this guide

Choose one option, then build an evidence-driven workflow. FortiSIEM focuses on queries, enrichment, rules, incidents, ML/UEBA and ZTNA; FortiNDR Cloud focuses on network metadata, IQL, detections, investigation and hunting; FortiSOAR focuses on data models, playbooks, incidents, APIs/connectors, and troubleshooting. Do not combine their objectives into imaginary certification weights.

For every detection or automation, document purpose, required data, schema/time, scope, logic, expected true/false cases, action, owner, error behavior, evidence, and lifecycle.

> **About related items:** A `Related item:` callout adds architecture, security, governance, or lifecycle context. It does not claim the phrase is on the official exam page.

## Certification and option map

| Requirement or option | Current published emphasis | Baseline |
|---|---|---|
| NSE 4 FortiOS | Required active foundation | FortiOS credential |
| FortiSIEM Analyst | Analytics; rules/subpatterns; incidents/notifications/remediation; ML/UEBA/ZTNA | FortiSIEM 7.4 |
| FortiNDR Cloud Analyst | Architecture/settings 15–25%; events/queries 25–35%; detection 15–25%; investigations/integrations 20–30% | FortiNDR Cloud 26 |
| FortiSOAR Analyst | Architecture/data models 20–30%; playbooks 25–35%; incident handling 5–15%; APIs/connectors 15–25%; troubleshooting 15–25% | FortiSOAR 7.6 |
| FortiRecon 26 Analyst | Available; 60 minutes, 30–40 questions, English | FortiRecon 26; use the current exam-page task list |
| FortiDeceptor 6.2 Administrator | Available; 60 minutes, 30–40 questions, English | FortiDeceptor 6.2; use the current exam-page task list |

## 1. Credential and shared SecOps foundation

The specialist exam badge is not the certification by itself. Track active NSE 4, option exam date/version, credential issuance/expiry, and renewal eligibility. A failed proctored exam has a 15-day waiting period under the current summary; a passed exam cannot be retaken and an already counted exam cannot be reused for the same renewal.

Create a telemetry contract for every source: owner, purpose, identity, collection method, schema/version, units, time zone/clock, expected volume, retention, sensitivity, encryption, access, parser/normalization, freshness, silence/lag/duplicate alerts, and offboarding. Detection confidence collapses when source health is unknown.

Separate event, alert/detection, incident, case, and response action. Define severity and priority using evidence, asset/user criticality, exposure, privilege, confidence, scope, business impact, and time—not vendor severity alone.

**Related item: detection lifecycle.** Treat analytics like code: source-controlled logic, peer review, tests, staged release, version, metrics, exception, tuning evidence, rollback, owner, and retirement.

## 2. FortiSIEM Analyst lane

### Queries, enrichment, and analytics

Build searches from known fields, time, population, filters, grouping, aggregation, and output. Explain null/missing values, cardinality, deduplication, late arrival, and time buckets. CMDB and lookup enrichment can add ownership or classification, but stale or nonunique keys can misattribute events.

Nested lookups and group-by logic must preserve intended denominators. Validate queries using small known true/false datasets before broad hunts. Record query/version/time/source scope and raw drill-down.

### Rules, subpatterns, and incidents

Break a rule into required event types, field mappings, filters, sequence/window, aggregation, thresholds, grouping keys, suppressions, and output. A subpattern can reduce duplication but also propagate an error across rules. Test missing, reordered, delayed, duplicate, and noisy events.

Tune incidents by correcting data/parser/logic first, then narrowing stable criteria. Configure notification destination, severity threshold, rate, escalation, acknowledgement, fallback, and audit. Remediation needs approval, least privilege, idempotency, error handling, rollback, and verification.

### ML, UEBA, and ZTNA

Machine learning and UEBA depend on population, seasonality, training/learning windows, feature quality, identity resolution, drift, and feedback. An anomaly is a lead, not guilt. ZTNA integration requires current user/device/tag mapping, FortiGate/EMS telemetry, rule context, and access evidence.

**Related item: identity resolution.** Shared accounts, NAT, service accounts, address reuse, and stale directory/CMDB data can bind activity to the wrong entity. Preserve uncertainty.

## 3. FortiNDR Cloud Analyst lane

### Architecture, sensors, and event fields

Map portal/service, sensors, packet/flow visibility, metadata extraction, enrichment, detector matching, storage, identity, integrations, and network coverage. Know sensor types and what each observes. Validate registration, capture point, direction, encapsulation, timestamp, packet loss, metadata freshness, and encrypted-traffic limits.

Understand published event families such as flow, DNS, HTTP, SSL/TLS, SMB, DCE/RPC, and SMTP. For each, know high-value fields, semantics, missing-data causes, privacy implications, and likely security questions. A field name is not useful until its units, normalization, cardinality, and source are clear.

### IQL, detections, and investigation

Build IQL from an investigation question. Control entity/search scope, operators, `IN`/`LIKE`, regex cost and escaping, time, nulls, case, aggregation, output, and geographic interpretation. Validate against known events and inspect raw records; a syntactically valid query can express the wrong hypothesis.

Evaluate detector, severity, confidence, behavior observation, entities, timeline, tactic/technique, prevalence, and available context. Tune from reproduced true/false cases with scope and expiry. Resolution labels should record disposition and evidence, not hide recurring detector quality.

Investigate using internal event context, packet evidence when authorized, OSINT such as VirusTotal under data-sharing rules, hashes, timeline, adjacent entities, APIs/connectors, endpoint isolation, and resolution. Threat hunting should be hypothesis-driven and produce a reusable analytic, collection improvement, or documented negative result with coverage limits.

**Related item: sensor privacy.** Network metadata and packet capture can expose credentials, content, personal data, and regulated information. Limit capture, access, transfer, retention, and exports.

## 4. FortiSOAR Analyst lane

### Architecture, data models, and access

Map deployment model, application/services, agents and tenant nodes, Content Hub/solution packs, modules, records, fields, picklists, relationships, visual correlation, users/roles/teams, storage, queues, APIs, connectors, and backups. Know which customization survives an upgrade and how content dependencies are tracked.

Apply access control through least-privilege roles, teams, hierarchy, record ownership/assignment, secrets, and tenant boundaries. Test allowed and denied API/UI actions. Dashboards/widgets/templates should state audience, decision, data/time scope, freshness, nulls, owner, and raw drill-down.

### Playbooks and data manipulation

Design playbook triggers, preprocessing, conditions, if/elif/else, loops, variables, step inputs/outputs, dynamic values, Jinja transformations, JSON/JSON queries, and YAQL. Validate data type, escaping, nulls, arrays, unexpected schema, maximum iterations, timeouts, and secret redaction.

Automation must be idempotent and resumable. Define duplicate-trigger behavior, rate limits, retries/backoff, partial success, human approval, error branches, compensating action, audit, and rollback. Test in a nonproduction tenant with synthetic records.

### Incident handling, APIs, connectors, and troubleshooting

Map incident phases, queues, shifts, assignment, SLA/escalation, war room, linked records, MITRE context, evidence, and closure/reopen criteria. A war room is coordination context, not an authorization boundary.

For REST, JSON-RPC, FortiSOAR APIs, FortiManager APIs, custom triggers, and connectors, understand authentication, HTTP methods/CRUD, payload/schema, pagination, rate limit, timeout, retries, errors, versioning, and secure secrets. Diagnose using executed-playbook logs, evaluated arguments, input/output, Jinja editor, connector logs, service state, and key system logs while redacting secrets.

**Related item: automation blast radius.** One faulty loop or connector credential can touch thousands of records or endpoints. Bound targets and iteration, use canaries, approval, rate limits, and a kill switch.

## 5. FortiRecon 26 Analyst and FortiDeceptor 6.2 Administrator

Both options are **Available** on the live track and exam pages. Each contract lists 60 minutes, 30–40 questions, and English. Use the exam page for the current task wording; these weighted groups are the published study map, not a substitute for product documentation.

### FortiRecon 26 Analyst

- **Deployment (25–35%)** — explain attack-surface monitoring, threat context, licensing, provisioning and seed data; plan MSSP/customer onboarding with clear tenant ownership and data boundaries.
- **Core module analysis (25–30%)** — triage ASM exposures and exposed services; prioritize issues; interpret credentials and web-application findings; distinguish Brand Protection from Adversary Centric Intelligence (ACI) data.
- **Intelligence reports (15–25%)** — select a report for a SOC question, interpret its objective and evidence, and state what the report does not establish.
- **Security orchestration and APIs (15–25%)** — map a supported playbook or integration to a bounded response, authenticate API access safely, and verify action outcomes without treating an intelligence finding as confirmed compromise.

### FortiDeceptor 6.2 Administrator

- **Deployment and system configuration (35–45%)** — plan modules, deployment, network/system settings, central or air-gapped management, and Fortinet or third-party integrations; verify control-plane reachability before enabling decoys.
- **Deception (55–65%)** — deploy decoys and lures with scoped wizard/token workflows; analyze incidents, campaigns, and attack maps; apply MITRE ICS mapping where relevant; choose a deception strategy and document operational best practices.

For either lane, keep the exercise isolated and authorized. Use synthetic or approved targets, define owner, scope, retention, alert routing, rollback and cleanup before onboarding assets or placing lures. A deception alert is a high-value signal to investigate, not proof that every related host is compromised. Confirm product-specific behavior in documentation for the deployed release; the blueprint defines exam scope, not configuration semantics.

**Readiness drills:** For FortiRecon, take a fictional exposed-service finding from asset ownership through prioritization, report selection, and a reversible API/playbook action; record the evidence and what remains unconfirmed. For FortiDeceptor, sketch an isolated decoy deployment, show required network/control-plane paths, create a token/lure workflow, and trace an alert through campaign and attack-map analysis to containment and cleanup. In both drills, name the weighted objective group each task practices and identify any product behavior that needs a current-version check.

## Integrated scenarios

### Scenario 1: Suspicious privileged activity

In FortiSIEM, validate source health and identity, build query and enrichment, explain rule window/grouping, create incident/notification, gather evidence, and run an approved reversible response. Test delayed and duplicate events plus a stale CMDB owner.

### Scenario 2: Ransomware-like network behavior

In FortiNDR Cloud, verify sensor coverage, inspect flow/DNS/SMB metadata, write IQL, correlate detector/observation/timeline, enrich safely, pivot to adjacent entities, coordinate endpoint response, and preserve packet/privacy boundaries.

### Scenario 3: Phishing-response automation

In FortiSOAR, ingest a synthetic record, normalize, deduplicate, enrich, ask approval, contain a disposable indicator, notify, handle one failed connector, compensate, and close with evidence. Replay the trigger to prove idempotency.

## Hands-on labs

Use only synthetic events and owned or explicitly authorized nonproduction systems.

1. **Credential plan:** map NSE 4, one option, dates, renewal, and live-page rechecks.
2. **Telemetry contract:** onboard or simulate two sources; test known events, silence, delay, duplicate, schema change, access, and offboarding.
3. **SIEM query:** build known true/false datasets, group/aggregate, enrich through lookup/CMDB, and expose stale-key risk.
4. **SIEM rule:** implement a safe rule with sequence/window/threshold; test noise, late/duplicate events, notification, tuning, and rollback.
5. **NDR coverage:** draw sensor placement and validate representative flow/DNS/TLS/SMB fields, direction, time, loss, and privacy.
6. **NDR hunt:** write an IQL hypothesis, validate raw events, pivot through timeline/entities, use safe OSINT, and state collection limits.
7. **SOAR data model:** create synthetic modules/records/relations, role/team boundaries, a dashboard, and positive/negative access tests.
8. **SOAR playbook:** build normalize/enrich/approve/respond steps with loops, Jinja/JSON, duplicates, timeouts, failure, compensating action, and audit.
9. **Connector lab:** use a disposable API, secret, pagination, rate limit, invalid schema, revocation, and log redaction.
10. **Integrated incident:** correlate SIEM/NDR evidence and orchestrate a reversible response; capture timing, owner, decision, outcome, recovery, and improvement.

## Original readiness checks

1. Is this a single composite exam?
2. Which prerequisite must remain active?
3. What contract do the currently available FortiRecon 26 and FortiDeceptor 6.2 exams publish?
4. Which weighted objective groups should a FortiRecon 26 study plan cover?
5. What belongs in a telemetry contract?
6. Why does source health affect detection confidence?
7. How do event, alert, and incident differ?
8. What belongs in a detection lifecycle?
9. Which query assumptions require testing?
10. How can CMDB enrichment mislead?
11. What makes an aggregation denominator valid?
12. What components define a correlation rule?
13. How should late and duplicate events be tested?
14. What makes automated remediation safe?
15. Why is an ML anomaly not guilt?
16. What makes identity resolution uncertain?
17. What must NDR sensor validation prove?
18. Why understand each protocol field's semantics?
19. What makes an IQL query defensible?
20. How should a detector be tuned?
21. What belongs in an NDR investigation?
22. Why constrain OSINT submissions?
23. What is a useful outcome of a threat hunt?
24. What defines a FortiSOAR data model?
25. How should access control be proved?
26. What makes a dashboard decision-ready?
27. Which edge cases affect playbook expressions and loops?
28. What makes automation idempotent?
29. What must an API/connector implementation handle?
30. Which evidence diagnoses a failed playbook?
31. How should the option be selected?
32. Which content sources must be rejected?

## Answers and reasoning

1. No; active NSE 4 plus one qualifying specialist exam form the pathway.
2. NSE 4 FortiOS.
3. Both are Available; each lists 60 minutes, 30–40 questions, and English. Verify the live exam page before booking.
4. Deployment (25–35%), core module analysis (25–30%), intelligence reports (15–25%), and security orchestration/APIs (15–25%).
5. Owner/purpose, identity, method, schema/version/units/time, expected volume, retention/sensitivity, access, parsing, health, and offboarding.
6. Missing, delayed, duplicated, misparsed, or stale data can create false negatives/positives regardless of rule quality.
7. Raw occurrence, analytic conclusion, and managed response/decision container respectively.
8. Versioned logic, owner, data dependencies, tests, review, release, metrics, tuning, exceptions, rollback, and retirement.
9. Fields/schema, time, population, nulls, case, cardinality, duplicates, late data, aggregation, and known true/false events.
10. Stale, duplicate, or wrong keys can assign the wrong asset, user, owner, or criticality.
11. Explicit population, distinct key, time window, null handling, deduplication, and reproducible raw records.
12. Required data, mappings, filters, ordering/window, thresholds, grouping, suppressions, output, and version.
13. Reorder, delay, replay, and duplicate known events; verify one intended detection and stable count.
14. Approval, least privilege, exact targets, idempotency, errors/retries, audit, validation, rollback, and kill switch.
15. Models can reflect normal novelty, bad identity, sparse data, seasonality, or drift; corroboration is required.
16. Shared/service accounts, NAT, address reuse, stale mappings, and inconsistent directories can point to the wrong entity.
17. Correct capture point/direction, registration, packet/metadata coverage, time, loss, freshness, encrypted limits, and known event.
18. Correct security interpretation depends on origin, unit, normalization, missing values, and protocol context—not just the name.
19. Falsifiable hypothesis, controlled scope/time/operators, known-event validation, raw inspection, cost awareness, and recorded version.
20. Reproduce true/false cases, correct data/logic, narrow stable scope, measure effect, assign owner/expiry, and regression-test.
21. Detection/observation, entities/timeline, protocol evidence, internal context, neighboring scope, authorized packet/OSINT enrichment, action, and disposition.
22. External services may retain queried hashes, domains, URLs, or files and reveal sensitive investigative context.
23. A validated analytic/detection, expanded collection, incident finding, or documented negative result with stated coverage limitations.
24. Modules, records, fields, picklists, relationships, ownership, templates, and lifecycle.
25. Test representative allowed and denied UI/API actions, record scope, team hierarchy, secrets, and tenant separation.
26. Audience/decision, source/schema, scope/time, metric/units/denominator, freshness/nulls, owner, and raw drill-down.
27. Null/type/schema changes, escaping, arrays, empty results, maximum iteration, timeout, secret values, and malformed input.
28. Replaying the same trigger produces no unintended duplicate effect and can safely resume after partial failure.
29. Authentication/authorization, method/payload, schema/version, pagination, rate, timeout, retries, errors, audit, secrets, and revoke.
30. Trigger/record, step sequence, evaluated arguments, inputs/outputs, expression result, connector response, retries/errors, system logs, and service state.
31. Match real responsibilities, data/product access, current baseline, lab feasibility, experience, and downstream track.
32. Dumps, leaked/recalled/“real” questions, guaranteed matches, and unauthorized collections.

## Key terms and phrases
These terms span several electives. Use the linked sections to find the ones that apply to your chosen exam.

**Credential and shared SecOps foundation**

| Term or phrase | Meaning |
|---|---|
| [Encryption](#1-credential-and-shared-secops-foundation) | A reversible transformation that protects readable data using a key. Someone with the appropriate key can recover the original. |
| [Normalization](#1-credential-and-shared-secops-foundation) | Converting fields from different sources to a common representation so that the records can be compared. |
| [Offboarding](#1-credential-and-shared-secops-foundation) | Ending a customer’s service by revoking access, resolving data retention or transfer and confirming that collection and automation have stopped. |
| [Telemetry](#1-credential-and-shared-secops-foundation) | Logs, events and measurements supplied by managed systems. Customer attribution and collection health determine whether the records are usable. |

**FortiSIEM Analyst lane**

| Term or phrase | Meaning |
|---|---|
| [Event enrichment](#queries-enrichment-and-analytics) | Adding context such as asset owner, identity or criticality to an observed event to make it easier to interpret. |
| [Aggregation](#queries-enrichment-and-analytics) | Combining events by a key such as account or host to compute a count or other measure for a time window. |
| [Deduplication](#queries-enrichment-and-analytics) | Recognizing and handling repeated copies of the same observation or request so duplication does not inflate counts or repeat an action. |
| [FortiSIEM](#queries-enrichment-and-analytics) | A platform that collects and correlates events across infrastructure and security products to help identify and investigate incidents. |
| [Correlation rule](#rules-subpatterns-and-incidents) | Logic that groups matching observations within conditions such as a time window to identify activity worth investigating. |
| [Escalation](#rules-subpatterns-and-incidents) | Passing a case to the person or team with authority or expertise to make the next decision when defined conditions are met. |
| [Incident](#rules-subpatterns-and-incidents) | A case representing a security event or set of related events requiring coordinated investigation and response. |
| [Least privilege](#rules-subpatterns-and-incidents) | Giving an identity only the permissions needed for its task, for as long as it needs them. |
| [Threshold](#rules-subpatterns-and-incidents) | The value or condition that triggers a rule or changes an operational decision, such as five matching events in a ten-minute interval. |
| [User and entity behavior analytics (UEBA)](#ml-ueba-and-ztna) | Analysis that compares activity by users or devices with a behavioral baseline to highlight unusual patterns. |
| [Endpoint Management Server (EMS)](#ml-ueba-and-ztna) | The FortiClient management service that enrolls endpoints, assigns configuration and collects endpoint status. |
| [FortiGate](#ml-ueba-and-ztna) | The Fortinet firewall platform that applies routing, access policy and security inspection to traffic traversing its interfaces. |
| [Zero trust network access (ZTNA)](#ml-ueba-and-ztna) | Access to a named application based on identity and other policy checks such as device posture. |

**FortiNDR Cloud Analyst lane**

| Term or phrase | Meaning |
|---|---|
| [Network sensor](#architecture-sensors-and-event-fields) | A component that observes traffic at a particular point. Its placement determines which communications it can report. |
| [Packet](#architecture-sensors-and-event-fields) | A network-layer unit carrying a source and destination IP address. Routers use the destination and their forwarding tables to send it onward. |
| [Packet loss](#architecture-sensors-and-event-fields) | The fraction of packets that fail to reach the measurement endpoint. It is a different quality signal from delay. |
| [Timestamp](#architecture-sensors-and-event-fields) | A recorded time associated with an event. Distinguish source event time from collection or indexing time when building a timeline. |
| [FortiNDR](#architecture-sensors-and-event-fields) | Fortinet network detection and response technology that uses network observations to identify activity for analyst investigation. |
| [Investigation query](#iql-detections-and-investigation) | A targeted search over collected records that tests a question about entities, activity or timing. |
| [Case disposition](#iql-detections-and-investigation) | The recorded conclusion of an investigation and the evidence supporting it, such as verified benign activity or confirmed unauthorized access. |
| [Raw event](#iql-detections-and-investigation) | The original source observation before a parser or normalization rule transforms its fields. It provides a reference for checking a derived result. |
| [Threat hunting](#iql-detections-and-investigation) | A proactive investigation that tests a specific hypothesis against available telemetry and records evidence, including important coverage gaps. |

**FortiSOAR Analyst lane**

| Term or phrase | Meaning |
|---|---|
| [Dashboard](#architecture-data-models-and-access) | A set of visual summaries for a defined operational question. Filters, coverage and collection delays determine what the displayed totals represent. |
| [Data model](#architecture-data-models-and-access) | A defined set of entities, fields and relationships used to organize information consistently across integrations or cases. |
| [Tenant](#architecture-data-models-and-access) | An administrative or customer boundary in a shared service. Data, identities, configurations and actions must stay within the intended tenant. |
| [FortiSOAR](#architecture-data-models-and-access) | A platform for handling cases and orchestrating investigation and response workflows across connected security tools. |
| [Playbook](#playbooks-and-data-manipulation) | A sequence of automated and manual tasks that transforms case data, requests decisions and records response actions. |
| [Approval gate](#playbooks-and-data-manipulation) | A point where an authorized person must review available evidence before a workflow performs a sensitive or high-impact action. |
| [Rate limiting](#playbooks-and-data-manipulation) | Restricting the number or rate of operations in a defined interval to protect capacity. A limit applied per identity behaves differently from one applied per IP address. |
| [Workflow trigger](#playbooks-and-data-manipulation) | The event or condition that starts a workflow, such as creation of an incident matching specified criteria. |
| [Authentication](#incident-handling-apis-connectors-and-troubleshooting) | The check that establishes who a user or device is. Authorization determines what that identity may do next. |
| [Authorization](#incident-handling-apis-connectors-and-troubleshooting) | Determining whether a given identity may perform a specific action on the particular resource requested. |
| [FortiManager](#incident-handling-apis-connectors-and-troubleshooting) | A platform for centrally managing Fortinet device configurations and policy. A change staged in its database must reach the intended devices to affect traffic. |

**FortiRecon 26 Analyst and FortiDeceptor 6.2 Administrator**

| Term or phrase | Meaning |
|---|---|
| [Attack surface management (ASM)](#fortirecon-26-analyst) | Discovery and tracking of externally visible assets and exposures so their owners can assess and address them. |
| [FortiRecon](#fortirecon-26-analyst) | A platform that helps analysts identify external exposure and contextual intelligence, such as internet-facing assets requiring ownership verification. |
| [Attack surface](#fortirecon-26-analyst) | The set of reachable services, interfaces, identities and other points that expose a system to interaction or harm. |
| [Security operations center (SOC)](#fortirecon-26-analyst) | The people, processes and technology responsible for monitoring, investigating and coordinating response to security events. |
| [Triage](#fortirecon-26-analyst) | The first assessment of urgency, reliability, affected scope and next action for an alert or case. |
| [Decoy](#fortideceptor-62-administrator) | An intentionally instrumented asset that resembles a real resource and generates evidence when someone interacts with it. |
| [Alert](#fortideceptor-62-administrator) | A notification that an observed condition met a detection criterion. An analyst needs context before treating it as an incident. |
| [Control plane](#fortideceptor-62-administrator) | The part of a network system that determines how traffic should be forwarded. The data plane applies those decisions to packets. |
| [FortiDeceptor](#fortideceptor-62-administrator) | A platform for managing decoys and lures and reporting interactions with those deception resources. |
| [Lure](#fortideceptor-62-administrator) | A planted reference or artifact that draws attention toward an instrumented decoy and helps reveal unexpected activity. |

**Worked examples and practice**

| Term or phrase | Meaning |
|---|---|
| [Ransomware](#scenario-2-ransomware-like-network-behavior) | Malware used to extort a victim, often by making files unusable. A tested backup helps recover the data. |
| [Phishing](#scenario-3-phishing-response-automation) | An impersonation attempt that tries to induce an unsafe action or disclosure. Message appearance alone cannot establish the sender’s identity. |

## Places to learn

This is a selective starting set, not a complete list and not a prescription to consume everything. Pick the chosen lane's official pages, documentation, and labs. Durations are estimates unless publisher-listed.

| Resource | Access | Estimated time | Best use |
|---|---|---:|---|
| [NSE 6 in Security Operations](https://training.fortinet.com/local/staticpage/view.php?page=nse_6_security_operations) | Public | 20–30 min | Canonical requirements, options, inconsistent availability notes, renewal and policies |
| [FortiSIEM Analyst exam](https://training.fortinet.com/local/staticpage/view.php?page=fortisiem_analyst_exam) | Public | 30–60 min | Current FortiSIEM 7.4 contract and objectives |
| [FortiSIEM Analyst 7.4 course outline](https://training.fortinet.com/local/staticpage/view.php?page=library_fortisiem-analyst) and [documentation](https://docs.fortinet.com/product/fortisiem/7.4) | Fortinet account; course/lab entitlement may vary | 9 hr lecture + 9 hr estimated labs | Queries, nested lookups, rules, incidents/remediation, hunting, ML/UEBA and ZTNA; outline reviewed, lessons not completed |
| [FortiNDR Cloud Analyst exam](https://training.fortinet.com/local/staticpage/view.php?page=fortindr_cloud_analyst_exam) | Public | 45–75 min | Current weighted FortiNDR Cloud 26 blueprint |
| [FortiNDR Cloud Analyst 26 course outline](https://training.fortinet.com/local/staticpage/view.php?page=library_fortindr-cloud-analyst) and [documentation index](https://docs.fortinet.com/product/fortindr-cloud/26.3) | Fortinet account; course/lab entitlement may vary | 7 hr lecture + 5 hr estimated labs | Sensors, events, IQL, detections, investigations, integrations and hunting; guide names 26.3 while public docs expose 26.2.x, so verify build alignment |
| [FortiSOAR Analyst exam](https://training.fortinet.com/local/staticpage/view.php?page=fortisoar_analyst_exam) | Public | 45–75 min | Current weighted FortiSOAR 7.6 blueprint |
| [FortiSOAR Analyst 7.6 course outline](https://training.fortinet.com/local/staticpage/view.php?page=library_fortisoar-analyst) and [7.6 documentation](https://docs.fortinet.com/product/fortisoar/7.6) | Fortinet account; course/lab entitlement may vary | 8 hr lecture + 8 hr estimated labs | Data models, playbooks, Jinja/JSON/YAQL, connectors/APIs and troubleshooting; verify the solution-pack boundary for incident handling |
| [NSE 6 Security Operations course library](https://training.fortinet.com/local/library/?category=Certification:NSE_6_Security_Operations) | Free account; labs/ILT may cost | 15–35 hr per lane | Locate the current official option course and verify duration/version after sign-in |
| [FortiRecon 26 Analyst exam](https://training.fortinet.com/local/staticpage/view.php?page=fortirecon_analyst_exam) and [FortiDeceptor 6.2 Administrator exam](https://training.fortinet.com/local/staticpage/view.php?page=fortideceptor_administrator_exam) | Public | 30–60 min each | Newly available exam contracts and objective tasks; both list 60 minutes and 30–40 questions |
| [Fortinet exam policy](https://helpdesk.training.fortinet.com/en/support/solutions/articles/73000672593-exam-policy-recertification) | Public | 20–40 min | Retake, renewal, reuse and timing rules |
| [MITRE ATT&CK](https://attack.mitre.org/) and [Sigma rule specification](https://sigmahq.io/docs/basics/rules.html) | Public | 8–16 hr selected | Threat-model and portable detection context; not product behavior authority |
| [Fortinet YouTube](https://www.youtube.com/@Fortinet) | Free/YouTube | 4–10 hr selected | Official demos and architecture; verify version in current docs |
| O'Reilly, Pluralsight, Udemy and other SIEM, network detection, threat hunting, SOAR, Python/Jinja, JSON/API courses | Subscription/purchase may apply | 12–35 hr selected | Concept reinforcement; no exact current pathway-aligned third-party course was verified |
| Authorized FortiSIEM, FortiNDR Cloud, or FortiSOAR lab | Entitlement/partner/training access may be required | 40–80 hr | Highest-value telemetry, analytics, investigation, automation, failure and recovery practice |

## Final preparation

- Recheck the pathway and chosen exam for availability, version, objectives, duration, count, language, price, and current policies.
- Confirm active NSE 4 and the two-year relationship of qualifying achievements.
- Build and troubleshoot the chosen lane from raw telemetry through detection, incident, action, verification, and closure.
- Verify the available FortiRecon and FortiDeceptor exam contracts and objective wording against their live pages; use current product documentation for configuration details.
- Reject unauthorized question collections and practice only with original or explicitly authorized material.
