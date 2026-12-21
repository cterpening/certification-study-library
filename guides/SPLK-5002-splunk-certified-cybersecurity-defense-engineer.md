---
exam_code: SPLK-5002
vendor_id: splunk
official_blueprint: https://www.splunk.com/content/dam/splunk2/en_us/pdfs/training/splunk-test-blueprint-cybersecurity-defense-engineer.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: source-validated
last_verified: 2026-10-28
upcoming_change_status: none-announced
upcoming_change_checked: 2026-10-28
---

# SPLK-5002 Splunk Certified Cybersecurity Defense Engineer Study Guide

> **Independent AI-assisted resource — SOURCES + OBJECTIVES CHECKED; HUMAN REVIEW PENDING.** The source-validation baseline is October 28, 2026; the live certification page and complete two-page public blueprint were manually rechecked September 30. Selected Enterprise Security and SOAR documentation was reviewed for the version boundaries below. All twelve proposed product labs remain unexecuted; a worked worksheet is a paper prediction. This contains original defensive learning material, not exam items. Recheck the [certification page](https://www.splunk.com/en_us/training/certification-track/splunk-certified-cybersecurity-defense-engineer.html) and [official blueprint](https://www.splunk.com/content/dam/splunk2/en_us/pdfs/training/splunk-test-blueprint-cybersecurity-defense-engineer.pdf) before scheduling.

**Current baseline:** Data Engineering 10%; Detection Engineering 40%; Security Processes/Programs 20%; Automation/Efficiency 20%; Audit/Reporting 10%.<br>
**Exam contract:** professional; 60 questions; 75 total minutes including three minutes for the exam agreement.<br>
**Prerequisites:** no prerequisite exams. Splunk recommends Power User-level Enterprise knowledge and familiarity with Splunk Cloud or Enterprise administrator tasks.<br>
**Lifecycle/product boundary:** active on the checked certification page; no retirement/replacement statement was found on that page or blueprint. Enterprise Security and SOAR evolve independently across Cloud/on-premises releases. The blueprint uses both “notable events” and “findings”; learn the version-specific output contract exposed by your supported ES release.<br>

## How to use this guide

Build a synthetic security lab. For every detection preserve hypothesis, data contract, normalization, SPL, threat/risk mapping, context, schedule/window, thresholds, test corpus, expected matches/nonmatches, performance, finding/risk output, owner, triage SOP, automation, metrics, version, and rollback.

> **About related items:** `Related item:` adds defensive engineering, governance, privacy, safety, or current-product context; it is not claimed as verbatim blueprint wording.

## Blueprint map

| Capability | Weight | Evidence |
|---|---:|---|
| Data engineering | 10% | Fitness/coverage report and CIM-normalized performant dataset |
| Detection engineering | 40% | Versioned tested detections, risk/findings, lifecycle evidence |
| Security program | 20% | Governed intelligence/prioritization and actionable SOPs |
| Automation/cases/APIs | 20% | Safe idempotent playbook and measurable case workflow |
| Metrics/reporting | 10% | Decision-linked metrics with definitions and data-quality limits |

The [two-page blueprint](https://www.splunk.com/content/dam/splunk2/en_us/pdfs/training/splunk-test-blueprint-cybersecurity-defense-engineer.pdf) lists **19 detailed objectives**: 1.1–1.3, 2.1–2.5, 3.1–3.3, 4.1–4.5, and 5.1–5.3. Sections 1–5 below follow those groups in order. The percentages describe exam scope, not guaranteed item counts or a recommended allocation of lab time.

## 1. Data engineering — 10%

Review a source for security value and fitness: owner, collection path, expected entities/events, fields/types, timestamps/zones, freshness/latency, completeness, uniqueness, volume/cardinality, parsing errors, nulls, permissions, retention, sensitivity, and known blind spots. Measure coverage over representative time and failure cases; a few attractive sample events do not prove reliable telemetry.

Index design follows retention, access, workload, data type, and ownership. Keep searches index/time bounded, preserve usable event boundaries/timestamps, select accurate sourcetypes, avoid uncontrolled high-cardinality acceleration, monitor latency/volume, and account for correlation-search concurrency. Index-time changes are costly/irreversible; prefer supported search-time normalization where it meets performance.

The Splunk Common Information Model (CIM) normalizes heterogeneous sources through field names, tags/event types, aliases/evals/lookups, and data models. Map only semantically equivalent values, preserve vendor-native evidence, validate required/recommended fields and tags, check field types/units, and measure data-model acceleration health/freshness. A source can be searchable yet unfit for a CIM-dependent detection.

> **Related item:** A security data contract includes privacy/legal basis, minimization, retention, access, quality SLO, schema-change owner, and incident escalation—not only a parser.

## 2. Detection engineering — 40%

Start with an attacker/abuse hypothesis and observable behavior, not an IOC list or copied query. Document threat technique/use case, assumptions, required telemetry and CIM model, entity/time grain, exclusions, false-positive/negative risks, severity/risk, triage evidence, response, and coverage gaps. Build SPL with bounded time/index/data model, correct aggregation/entity keys, explicit thresholds, and resilience to nulls/duplicates/delay.

A correlation search/detection has SPL, schedule, lookback, throttling/suppression, severity/security-domain metadata, annotations, adaptive/risk actions, drilldowns, and finding/notable output depending on version. Lookback must cover ingestion latency without uncontrolled duplicate findings; deduplicate on a meaningful entity/event/window key. Tune against labeled normal/attack-like data across users/assets/time while preserving the hypothesis.

Context includes asset/identity criticality, vulnerability/exposure, ownership, network/location, threat intelligence, peer baseline, prior activity, and investigation links. Enrichment must be timely, attributable, authorized, bounded, and failure-tolerant. Unknown context is not automatically low risk.

Risk-based alerting uses [risk modifiers](https://help.splunk.com/en/splunk-enterprise-security-8/administer/8.0/risk-based-alerting/modifying-risk-using-risk-modifiers-in-splunk-enterprise-security) associated with an entity and entity type. In ES 8, event-based detections can create intermediate findings, while finding-based detections can group contributing findings and intermediate findings when configured conditions are met. Choose stable normalized entities, justified scores, technique/source metadata, an explicit window and contributing-event drilldown. Prevent replay and double counting; a score is a prioritization input, not a probability that an incident occurred.

Effective findings/notables have a specific title, affected entities, time, observed behavior/value, severity/confidence, contributing evidence, detection/threat mapping, drilldowns, owner/queue, next action, and suppression/deduplication behavior. Avoid embedding secrets or unnecessary sensitive data. In [ES 8 terminology](https://help.splunk.com/en/splunk-enterprise-security-8/administer/8.4/findings/monitor-your-security-operations-center-with-findings-in-splunk-enterprise-security), a finding replaces a notable event and an intermediate finding replaces a risk event. Intermediate findings contribute to aggregation but are not individually triaged in the analyst queue. The ES 8.5 [detection overview](https://help.splunk.com/en/splunk-enterprise-security-8/administer/8.5/detections/use-detections-to-search-for-threats-in-splunk-enterprise-security) and [creation instructions](https://help.splunk.com/en/splunk-enterprise-security-8/administer/8.5/detections/create-event-based-detections-in-splunk-enterprise-security) disagree about whether a single detection can emit both output types. Treat this as a release-specific validation task; do not infer the behavior from the generic blueprint.

### Worked detection worksheet (synthetic, paper prediction)

Assume a finding-based rule groups events by a canonical **tenant, entity type, and entity ID** within a chosen 30-minute window, de-duplicates by source event ID and detection ID, and uses an illustrative threshold of **50**. These numbers are teaching choices, not Splunk defaults. The normalized inputs are:

| Event | Tenant / entity | Detection | Source ID | Score | Treatment |
|---|---|---|---|---:|---|
| A | east / user / alex | unusual sign-in | 101 | 20 | Count |
| B | east / user / alex | suspicious download | 102 | 35 | Count |
| B replay | east / user / alex | suspicious download | 102 | 35 | Duplicate; exclude |
| C | west / user / alex | suspicious download | 103 | 35 | Different tenant; separate |

The predicted east score is **55**, and the west score is **35**. Counting the replay gives a false east score of 90; grouping only by display name incorrectly combines tenants. If B arrives after the window closes, the expected result changes and the schedule/lookback policy must explain it. In a real ES lab, record the raw and normalized entities, configured trigger, emitted intermediate findings, risk index entries, finding group, contributing IDs, time fields, and analyst queue state. This worksheet does not verify Splunk scoring, normalization, deduplication or UI behavior.

Lifecycle stages: propose/prioritize → specify → acquire/validate data → implement → unit/adversarial/performance test → peer review → deploy/canary → monitor/tune → measure coverage/quality → version/change → retire with dependency/history preservation. Test true positives, near misses, benign lookalikes, missing/delayed/duplicate data, boundary times, high volume, permissions, and output action failures.

> **Related item:** Use a detection-as-code workflow where supported: stable IDs, source control, test fixtures, review, signed/approved packages, release notes, rollback, and mapped ownership. Never put production secrets or sensitive events in the repository.

## 3. Security processes and programs — 20%

Threat intelligence varies by strategic/operational/tactical/technical level. Evaluate source provenance, confidence, recency, relevance, sharing restrictions, observability, false-positive risk, and expiration. Normalize and deduplicate indicators, retain source/context, set TTL, and measure matches/outcomes. Intelligence should modify a hypothesis, priority, enrichment, hunt, or response—not simply enlarge an IOC table.

Prioritize detections using business impact, threat likelihood/prevalence, asset/identity criticality, exposure, control gap, data availability/quality, expected fidelity, response readiness, regulatory need, and engineering/analyst cost. Framework mappings such as MITRE ATT&CK communicate coverage but do not prove effective detection. Track uncovered behaviors and test evidence.

An SOP states purpose/scope, prerequisites/access, trigger, severity, roles/RACI, step-by-step triage, evidence preservation, decision points, escalation, containment approvals, communication, exceptions, recovery/closure, metrics, and review/version. Make steps executable and safe under pressure; distinguish analyst guidance from authorized containment.

## 4. Automation, cases, REST APIs, and SOAR — 20%

Automate deterministic, frequent, well-understood steps with reliable inputs and bounded consequences. Prefer enrichment/triage before containment. Define trigger, schema, authentication/secrets, action permissions, idempotency/deduplication, timeout/retry/backoff, concurrency/rate limits, partial failure, rollback/compensation, human approval, audit, tests, and kill switch.

Case management should preserve entity/evidence timeline, severity/priority, assignment, status/SLA, tasks, notes, related findings, disposition, approvals, communications, and closure reason. Templates and automation reduce toil only if data quality and ownership are sound. Measure queue age, reassignment, reopen, disposition, evidence completeness, and outcome—not just closure count.

For REST APIs, understand endpoint/resource, method, version, authentication/authorization, parameters/body, status/error handling, pagination, filtering, encoding, TLS, rate limits, retry semantics, idempotency, and audit. Use least-privileged service identities, secret storage/rotation, schema validation, timeouts, and nonproduction tests. Never retry every non-2xx response blindly.

SOAR playbooks connect app actions, decisions, filters, code/custom functions, sub-playbooks, prompts/approvals, and outputs. Validate apps/assets and permissions, test sample data plus empty/error branches, pin/document dependencies, version/export, monitor runs, and preserve partial-action consequences. The [SOAR Cloud playbook guidance](https://help.splunk.com/en/splunk-soar/soar-cloud/develop-apps/build-playbooks/introduction-to-splunk-soar-playbooks/use-playbooks-to-automate-analyst-workflows-in-splunk-soar-cloud) states that a restart cancels a running playbook **without rolling back changes already made**. Its Python compatibility note is release-specific. A dry run or read-only setting cannot by itself prove that a production action can be undone.

Compare native ES automation and SOAR by action complexity, integration reach, case context, human interaction, scale, audit, licensing/deployment, network access, secrets, failure handling, and ownership. Validate end-to-end data mapping between ES findings/cases and SOAR containers/investigations; do not assume fields or status synchronize automatically. Pairing support changes by release and topology: [ES 8.0 limits](https://help.splunk.com/en/splunk-enterprise-security-8/release-notes-and-resources/8.0/splunk-enterprise-security-release-notes/limitations) restrict native pairing to cloud/cloud, while the [ES 8.5+ compatibility matrix](https://help.splunk.com/en/splunk-enterprise-security-8/release-notes-and-resources/8.6/splunk-enterprise-security-release-notes/compatibility-and-regional-availability) lists additional cloud/on-premises and on-premises/on-premises combinations with version, certificate, region and topology conditions. Check the matrix for the exact deployed releases before proposing a path.

> **Related item:** Automated containment can disrupt users, destroy volatile evidence, or create legal/safety impact. Require explicit authorization tiers and human approval for high-impact actions.

## 5. Audit, metrics, reports, and dashboards — 10%

Start with a decision and audience, then define numerator/denominator, population/scope, source, owner, cadence, target, segmentation, exclusions, data-quality limits, and action. Useful engineering/program measures include telemetry coverage/freshness, ATT&CK/use-case coverage with test evidence, detection precision/recall proxy, false-positive and duplicate rate, time to detect/triage/contain, case age/SLA, automation success/override, stale content, and risk/finding disposition.

Avoid vanity metrics and Goodhart effects: more detections/findings or lower closure time can mean noise or superficial closure. Pair throughput with quality/outcome and stratify by severity/source/team. Reports capture a reproducible period and narrative; dashboards support ongoing monitoring/drilldown. Both need access control, definitions, freshness timestamp, filters/defaults, empty/error states, and export/privacy review.

For example, if a reviewed synthetic sample has 8 confirmed target cases among 20 candidates and a detection raises 6 findings, of which 4 correspond to those cases, then **sample precision = 4/6** and **sample recall = 4/8**. Neither ratio measures production prevalence or proves coverage of unseen attacks. State how cases were selected, who labeled them, the time window, and how duplicates, unknown dispositions and missing telemetry were handled. Recalculate after a tuning change rather than reporting only a reduced alert count.

## Integrated scenarios

### Scenario 1: Identity detection lifecycle

Validate and CIM-normalize synthetic authentication data; build behavior-based SPL; enrich identity/asset context; emit risk modifiers; aggregate into a risk detection/finding; attach an SOP and safe enrichment playbook; measure fidelity/latency/outcomes through version and retirement.

### Scenario 2: Delayed duplicate telemetry

Inject schema drift, late events, duplicate forwarding, and enrichment outage. Prove coverage/latency monitoring, tune lookback/deduplication without hiding real repeats, test finding context, and report residual blind spots.

### Scenario 3: High-impact response proposal

Compare ES-native automation with a SOAR playbook for account disablement. Define authorization, dry-run, approval, idempotency, evidence preservation, API failures, rollback/compensation, audit, and kill switch before enabling any action.

## Current product context — separate from exam objectives

> **Related item:** Splunk Enterprise Security 8.7.2 was published as generally available October 23, 2026; 8.8.0 was in Controlled Availability on October 21. Availability and features vary by Essentials/Premier edition, Cloud/on-prem deployment, platform compatibility and enablement. ES 8.x upgrades are one-way; back up investigations before an approved upgrade. Treat 8.8 capabilities as controlled availability, not a universal baseline. [ES 8.7 release notes](https://help.splunk.com/en/splunk-enterprise-security-8/release-notes-and-resources/8.7/splunk-enterprise-security-release-notes/release-notes-for-splunk-enterprise-security) · [ES 8.8 release notes](https://help.splunk.com/en/splunk-enterprise-security-8/release-notes-and-resources/8.8/splunk-enterprise-security-release-notes/release-notes-for-splunk-enterprise-security)

## Hands-on labs

**Execution status (September 30, 2026):** All twelve are proposed. No Splunk Enterprise, ES, SOAR, CIM validator, search job, case, playbook, dashboard or response action was run for this review. For each lab, keep the product versions and topology, synthetic input, exact search/configuration, expected and observed results, negative case, permissions, and rollback or cleanup evidence. Do not mark a paper prediction as platform output.

1. Security-source fitness, coverage, privacy, and schema-change report.
2. CIM-map two synthetic sources and validate required fields/tags/types/acceleration.
3. Build/test/tune a correlation search across true/near/benign/delayed/duplicate cases.
4. Add contextual enrichment and prove behavior when enrichment is stale/missing.
5. Generate risk events and a risk-based detection without double counting.
6. Run a detection through documented proposal-to-retirement lifecycle.
7. Score an intelligence source and implement TTL/provenance-aware enrichment.
8. Write and tabletop a triage/containment SOP with RACI and evidence controls.
9. Build an idempotent SOAR enrichment playbook with empty/error/rate-limit branches.
10. Exercise a paginated REST client against a safe mock with auth/error/retry tests.
11. Optimize a case template and measure queue/outcome quality.
12. Build a program dashboard whose metrics each map to a decision/action.

## Original readiness checks

1. What makes a data source detection-ready? 2. Why separate index by more than source name? 3. What does CIM normalize? 4. Why preserve native fields? 5. What does acceleration freshness affect? 6. What begins a detection design? 7. What must lookback account for? 8. What is a meaningful deduplication key? 9. Name four useful context types. 10. Why is unknown context not low risk? 11. What is a risk object? 12. How can risk double counting occur? 13. What makes a finding actionable? 14. Name the lifecycle stages. 15. Which negative tests belong in a detection fixture? 16. Why use stable detection IDs? 17. What intelligence attributes control trust/use? 18. Why expire indicators? 19. Why does ATT&CK mapping not prove coverage? 20. Which factors prioritize engineering? 21. What belongs in an SOP decision point? 22. Which actions should remain human-approved? 23. What makes automation idempotent? 24. How should partial failure be handled? 25. What evidence belongs in a case? 26. Why is closure count inadequate? 27. Which HTTP failures are normally retryable only with care? 28. What must API pagination preserve? 29. What should a SOAR playbook error branch do? 30. Why pin/document integration dependencies? 31. How do ES and SOAR automation differ? 32. Why validate cross-product field mappings? 33. What begins metric design? 34. Why pair speed and quality metrics? 35. How can a detection-count target backfire? 36. What should a dashboard display about data freshness? 37. What is the largest blueprint domain? 38. Are prerequisite exams required? 39. What experience is recommended? 40. What must be rechecked before scheduling?

## Answer key

1. Measured completeness/freshness/schema/fields/time/volume/security and known gaps. 2. Retention, access, workload, data type and ownership drive boundaries. 3. Heterogeneous security semantics into shared fields/tags/models. 4. Audit, troubleshooting, fidelity and vendor evidence. 5. CIM-dependent search correctness/performance/freshness. 6. Threat/abuse hypothesis and observable behavior. 7. Ingest latency and schedule boundaries. 8. Stable entity/event/window identifier matching intended repeat semantics. 9. Asset, identity, vulnerability, intelligence, peer/history; any four. 10. Missing enrichment is uncertainty, not evidence of safety. 11. Entity receiving risk events. 12. Same behavior can emit multiple modifiers/detections without dedup/logic. 13. Specific entity/time/behavior/evidence/severity/context/drilldown/owner/action. 14. Propose, specify, data, implement, test/review, deploy, monitor/tune/measure, change, retire. 15. Near misses, benign lookalikes, null/missing/delayed/duplicate/high-volume/boundary/output failure. 16. Traceability across versions/findings/tests/metrics. 17. Provenance, confidence, recency, relevance, restrictions, observability. 18. Stale indicators cause noise/misleading context. 19. Labels do not show telemetry, tests, fidelity, response or gaps. 20. Impact/threat/exposure/criticality/gap/data/fidelity/response/cost. 21. Evidence threshold, alternatives, authority, escalation/action. 22. High-impact/destructive containment. 23. Repeating the same input does not produce unintended additional effects. 24. Detect, record state, stop safely, compensate/rollback or escalate. 25. Entities, findings, timeline, tasks/decisions, evidence, approvals, communications, disposition. 26. It ignores quality, severity, reopen and outcome. 27. Transient timeout/429/5xx under idempotent bounded policy—not all failures. 28. Stable filters/order/cursor and deduplication/completeness. 29. Preserve context, classify/retry boundedly, alert owner, avoid unsafe continuation. 30. Updates can change schemas/actions/runtime. 31. Complexity/integrations/context/deployment/failure/ownership differ. 32. Schemas/statuses do not automatically align. 33. Audience decision/action. 34. Fast can mean superficial or noisy without correctness/outcome. 35. Incentivizes redundant/noisy content. 36. Last successful update and coverage/error state. 37. Detection Engineering, 40%. 38. No. 39. Power User knowledge and Cloud/Enterprise admin familiarity. 40. Page/blueprint, ES/SOAR release docs, delivery/price/retake/renewal.

## Final readiness checklist

- [ ] I can validate, normalize, govern, and performance-test security data.
- [ ] I can build, tune, contextualize, risk-enable, measure, and retire detections.
- [ ] I can evaluate intelligence, prioritize coverage, and produce executable SOPs.
- [ ] I can build safe API/SOAR automation and effective case workflows.
- [ ] I can report program outcomes with defined, decision-linked metrics.
- [ ] I completed all twelve labs using synthetic defensive data and safe mock actions.
- [ ] I rechecked current ES/SOAR terminology, versions, exam, and policy details.

## Key terms and phrases

**Data engineering**

| Term or phrase | Meaning |
|---|---|
| [Normalization](#1-data-engineering-10) | Mapping source-specific events into common fields and meanings so detections can be reused across sources. |
| [Data retention](#1-data-engineering-10) | How long evidence is kept and made available under the applicable business or regulatory purpose. Investigation needs and collection costs inform the policy. |
| [Index](#1-data-engineering-10) | A named store for event or metric data, with access and retention settings governing who can search it and for how long. |
| [Index-time processing](#1-data-engineering-10) | Processing applied before data is stored, such as timestamp recognition. A mistake here can affect every later search. |
| [Event](#1-data-engineering-10) | One occurrence represented in the data, with a timestamp and associated metadata. A multiline log entry can be a single event. |
| [Event tag](#1-data-engineering-10) | A label attached to a field-value pair that can group equivalent events across different formats or source names. |
| [Common Information Model (CIM)](#1-data-engineering-10) | A shared set of fields, tags and datasets that makes comparable activity searchable across different vendors' data. |
| [Correlation search](#1-data-engineering-10) | Detection logic that evaluates related activity to produce findings or risk observations under defined conditions. |
| [Data minimization](#1-data-engineering-10) | Limiting collected, retained or shared security data to what is needed for an approved purpose. |
| [Data model](#1-data-engineering-10) | A hierarchy of datasets with defined constraints and fields. Pivot and acceleration can use this agreed structure. |
| [Event type](#1-data-engineering-10) | A named set of events defined by matching search criteria that users can reference in other searches. |
| [Sourcetype](#1-data-engineering-10) | A classification of the data's format that influences parsing and field extraction. Two sources can produce the same sourcetype. |

**Detection engineering**

| Term or phrase | Meaning |
|---|---|
| [Detection engineering](#2-detection-engineering-40) | Designing, testing, deploying and maintaining logic that identifies a defined security behavior in telemetry. |
| [False positive](#2-detection-engineering-40) | A detection firing on activity that does not meet its intended threat condition. Investigating the cause can improve the rule. |
| [Risk object](#2-detection-engineering-40) | An entity, such as a system or user, to which risk observations are assigned for correlation. |
| [Incident severity](#2-detection-engineering-40) | A rating of impact and urgency that guides escalation and response decisions under agreed criteria. |
| [Throttle](#2-detection-engineering-40) | Suppressing repeated alerts for a defined interval or key so one continuing condition does not flood responders. |
| [Detection hypothesis](#2-detection-engineering-40) | A testable proposition about an observable behavior and the evidence that would support or weaken it. |
| [Drilldown](#2-detection-engineering-40) | An action that uses a selected value in a visualization to open or update more detailed results. |
| [Technique](#2-detection-engineering-40) | A described way of achieving an adversary objective. Defenders map relevant telemetry and controls to the behavior. |
| [Search Processing Language (SPL)](#2-detection-engineering-40) | The language Splunk uses to retrieve events and pass results through commands that filter, enrich, group or display them. |
| [Risk-based alerting (RBA)](#2-detection-engineering-40) | Combining risk observations associated with an entity over time to identify a pattern worth investigating. |
| [Threat intelligence](#2-detection-engineering-40) | Information about threats assessed for relevance to a decision or environment. Origin, confidence and age affect how it should be used. |
| [Source](#2-detection-engineering-40) | The file, stream or other input from which data came. Different sources can share a sourcetype when their records use the same format. |
| [Confidence](#2-detection-engineering-40) | An assessment of how strongly available evidence supports an intelligence judgment. Confidence and business impact answer different questions. |
| [Enrichment](#2-detection-engineering-40) | Adding context such as asset criticality, identity or indicator history to an observation before deciding what it means. |
| [Triage](#2-detection-engineering-40) | Reviewing a finding's evidence, impact and urgency to decide whether it should be escalated, enriched or closed. |
| [Indicator of compromise (IOC)](#2-detection-engineering-40) | An observable item, such as a hash or domain, that can support an investigation when assessed in context. |

**Security processes and programs**

| Term or phrase | Meaning |
|---|---|
| [Runbook](#3-security-processes-and-programs-20) | A documented response procedure specifying responsibilities, decisions and expected evidence. |
| [Containment](#3-security-processes-and-programs-20) | Limiting an incident's reach while preserving evidence and keeping the recovery path available. |
| [Business impact analysis (BIA)](#3-security-processes-and-programs-20) | Identifies important business functions, their dependencies and the consequences of disruption, helping set recovery and investment priorities. |
| [Operational intelligence](#3-security-processes-and-programs-20) | Intelligence about campaigns or patterns of activity that can guide defensive priorities and preparations. |
| [Evidence provenance](#3-security-processes-and-programs-20) | Documentation of the origin and handling of evidence so another reviewer can trace how a conclusion was reached. |

**Automation, cases, REST APIs, and SOAR**

| Term or phrase | Meaning |
|---|---|
| [Playbook](#4-automation-cases-rest-apis-and-soar-20) | An orchestration workflow that links case data, actions and decisions. An approval step can reserve consequential actions for a person. |
| [Idempotency](#4-automation-cases-rest-apis-and-soar-20) | The ability to retry the same requested action without creating a second effect, such as opening a duplicate case. |
| [SOAR](#4-automation-cases-rest-apis-and-soar-20) | Security orchestration, automation and response. It connects cases, tools and workflows while retaining controls over who can act. |
| [Automation approval](#4-automation-cases-rest-apis-and-soar-20) | Explicit authorization to take an action within defined scope, for example disabling an account during containment. |
| [Disposition](#4-automation-cases-rest-apis-and-soar-20) | The recorded outcome of a finding or investigation, together with the evidence that supports it. |
| [Schema](#4-automation-cases-rest-apis-and-soar-20) | The expected fields and types of an event or dataset. Changing a field name can silently break a dependent detection. |
| [Case management](#4-automation-cases-rest-apis-and-soar-20) | Maintaining the evidence, decisions, tasks and ownership of an investigation across analysts and handoffs. |

**Audit, metrics, reports, and dashboards**

| Term or phrase | Meaning |
|---|---|
| [Detection coverage](#5-audit-metrics-reports-and-dashboards-10) | The set of intended behaviors and environments for which a detection has usable data and tested logic. Counting deployed rules alone can overstate it. |
| [Report](#5-audit-metrics-reports-and-dashboards-10) | A saved search or pivot that others can rerun according to its permissions, possibly on a schedule. |
| [Time range](#5-audit-metrics-reports-and-dashboards-10) | The interval a search covers. Use bounds that match event time and known ingestion delay before treating an empty result as evidence. |
| [Detection tuning](#5-audit-metrics-reports-and-dashboards-10) | Adjusting a detection using observed outcomes, tested exclusions and representative data to improve its signal without concealing real cases. |

## Places to learn

This is not a complete list, and it is not meant to be consumed end to end. Choose resources for measured gaps. Times are planning estimates; access, price, product releases, and availability change.

| Resource | Access | Estimated time | Best use |
|---|---|---:|---|
| [Official certification page](https://www.splunk.com/en_us/training/certification-track/splunk-certified-cybersecurity-defense-engineer.html), [blueprint](https://www.splunk.com/content/dam/splunk2/en_us/pdfs/training/splunk-test-blueprint-cybersecurity-defense-engineer.pdf), and [2026 course track](https://www.splunk.com/en_us/pdfs/training/splunk-certified-cybersecurity-defense-engineer-track.pdf) | Free | 45–75 min for exam materials; course runtime varies | Blueprint defines scope; the track is optional preparation, not an exam prerequisite |
| [Splunk Enterprise Security docs](https://help.splunk.com/en/splunk-enterprise-security-8) | Free | 20–40 hr targeted | Deployed release and findings/notables terminology |
| [Splunk SOAR docs](https://help.splunk.com/en/splunk-soar) | Free | 12–25 hr targeted | Cloud/on-prem release and paired-ES behavior |
| [ES 8.5 detection guidance](https://help.splunk.com/en/splunk-enterprise-security-8/administer/8.5/detections/create-event-based-detections-in-splunk-enterprise-security) and [ES/SOAR compatibility](https://help.splunk.com/en/splunk-enterprise-security-8/release-notes-and-resources/8.6/splunk-enterprise-security-release-notes/compatibility-and-regional-availability) | Free | 2–4 hr selected | Output-type contradiction and version/topology checks; compare with your release |
| [Seven recommended course titles in the 2026 track](https://www.splunk.com/en_us/pdfs/training/splunk-certified-cybersecurity-defense-engineer-track.pdf) | Course access and cost vary; some free self-paced, others paid | Total runtime not publicly stated | Optional preparation; check current course catalog, format and lab availability |
| [Splunk Threat Research Team](https://research.splunk.com/) | Free | 8–20 hr selected | Adapt, test and govern detections; never copy blindly |
| [Boss of the SOC](https://bots.splunk.com/) | Public availability varies | 12–30 hr selected | Defensive investigation practice, not exam content |
| [MITRE ATT&CK](https://attack.mitre.org/) | Free | 8–20 hr targeted | Knowledge/coverage framework; not proof a detection works |
| Synthetic ES/SOAR detection portfolio | Product lab/trial/partner access may be required | 35–70 hr | Applied evidence with destructive actions mocked |
