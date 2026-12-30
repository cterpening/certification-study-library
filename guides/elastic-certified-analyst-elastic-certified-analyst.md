---
exam_code: ELASTIC-CERTIFIED-ANALYST
vendor_id: elastic
official_blueprint: https://www.elastic.co/training/elastic-certified-analyst-exam
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# Elastic Certified Analyst Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The official source linked below is authoritative. This local identifier `ELASTIC-CERTIFIED-ANALYST` is not an issuer exam code. 

**Scope limit:** The official page publishes task groups and tasks. The current FAQ lists stack version 8.8; later product UI may differ.

## Objective map

| Public topic or task group | Study prompt |
|---|---|
| [Searching Data](#topic-1) | Define a data view with or without a time field; set a time range; use KQL; create and pin filters; apply criteria to visualizations and dashboards. |
| [Visualizing Data](#topic-2) | Build pipeline aggregations or formulas; format Lens; create maps and tables; build dashboards, spaces, permalinks, controls and drilldowns; save Discover searches; use layers, chart types, reference lines and annotations. |
| [Analyzing Data](#topic-3) | Answer dataset questions with search and visualization; use ML anomaly jobs; define single/multi-metric, population or categorization jobs; use runtime fields, alerts, outlier analytics and transforms for entity-centric indices. |

Do not infer undisclosed tasks or weighting. Verify current product interfaces and exam contract with the issuer.

## Topic 1: Searching Data

Define a data view with or without a time field; set a time range; use KQL; create and pin filters; apply criteria to visualizations and dashboards. State which index and time population your result covers.

Use a fictional or sample-data example to identify the relevant boundary, decision, evidence and failure mode. Keep account-specific settings and current UI details marked **VERIFY CURRENT**.

## Topic 2: Visualizing Data

Build pipeline aggregations or formulas; format Lens; create maps and tables; build dashboards, spaces, permalinks, controls and drilldowns; save Discover searches; use layers, chart types, reference lines and annotations. Explain what a visual encoding makes easy or hides.

Use a fictional or sample-data example to identify the relevant boundary, decision, evidence and failure mode. Keep account-specific settings and current UI details marked **VERIFY CURRENT**.

## Topic 3: Analyzing Data

Answer dataset questions with search and visualization; use ML anomaly jobs; define single/multi-metric, population or categorization jobs; use runtime fields, alerts, outlier analytics and transforms for entity-centric indices. Validate field semantics before interpreting results.

Use a fictional or sample-data example to identify the relevant boundary, decision, evidence and failure mode. Keep account-specific settings and current UI details marked **VERIFY CURRENT**.

## Applied practice

Use synthetic, fictional or vendor sample data only. Record a baseline, one bounded change, an outcome measure, permissions required and a review or rollback condition. Do not alter production settings or use student/customer information.

> **Related item:** [Kibana Discover documentation](https://www.elastic.co/guide/en/kibana/current/discover.html) is supplementary technical or learning context and does not expand the published scope.

> **About related items:** A related item supplies useful context and does not expand the public objective map.

## Readiness check

**Scenario:** A dashboard shows a sudden drop after a filter and time-range change. How do you determine whether the data changed?

**Answer checkpoint:** Inspect the data view, time field, selected interval, pinned filters and query. Reproduce the search in Discover and verify the same population before treating the visualization as an operational change.

## Applied study: search, visualize and explain the same population

Elastic's direct exam page returned navigation during the December 30 check, while indexed issuer text confirmed Kibana analysis, dashboards and anomaly tasks. Retain the prior scope; **VERIFY CURRENT** target exam stack. The [Discover](https://www.elastic.co/guide/en/kibana/current/discover.html) and [Lens](https://www.elastic.co/guide/en/kibana/current/lens.html) docs explain product concepts; UI names can differ from the exam release.

Eight synthetic service events occur in the same timezone; status is numeric, service an exact-value field.

| Event | Time | Service | Status | Latency (ms) |
|---|---|---|---:|---:|
| A | 09:00 | cart | 200 | 40 |
| B | 09:01 | cart | 500 | 900 |
| C | 09:02 | catalog | 200 | 70 |
| D | 09:03 | cart | 200 | 80 |
| E | 09:04 | catalog | 503 | 500 |
| F | 09:05 | cart | 200 | 60 |
| G | 09:06 | catalog | 200 | 75 |
| H | 09:07 | cart | 200 | 45 |

### Make the denominator visible

For all eight events, failure status ≥500 occurred twice (25%). Globally filtering to status ≥500 leaves just the two events; a calculation using the filtered population now shows 100%, not overall failure rate. A Lens filter ratio such as `count(kql='http.response.status_code >= 500') / count()` expresses the conditional count over all records in the selected population. Confirm actual field name/type/view and percent formatting in a compatible release. Cart has one error out of five (20%) and catalog one out of three (33.3%); averaging these percentages equally does not yield the overall rate.

| Question | Evidence |
|---|---|
| Are errors increasing or has the time selection changed? | Fix a common interval and compare document counts in Discover before charting |
| Which service contributes most errors? | Show counts and denominator-adjusted rates |
| Does one slow event dominate the mean? | Inspect distribution and document-level latency |
| Need rows from a dashboard? | Save a relevant search or compatible drilldown; verify filter/time context |
| Are individual hosts unusual? | Consider an entity or population baseline; an anomaly score alone is not a cause |

### Original tabletop

Make a data view with the expected timestamp field (or one without a time field for static data). Apply and remove KQL/pinned filters. Reproduce the overall and service-level rates and preserve query/time/filter evidence. Deliberately select an empty interval: no observed events are not proof of zero failures. Design a transform producing an entity-centric analysis index and note its grouping and freshness. Compare an anomaly to the baseline and the underlying events. No cluster or ML job was run.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. The sample dataset contains two status ≥500 events out of eight. What is the overall failure rate?
2. Cart has one failure in five events; catalog has one in three. Can their percentages be averaged to calculate the overall rate?
3. Discover shows documents but a dashboard with an event-time filter is empty. What do you check?
4. A Lens chart displays count, but the requirement compares failure percentage. Which comparison is needed?
5. A saved visualization has accurate values but a drilldown opens different rows. What should be validated?
6. A transformed entity-centric index summarises yesterday. Is it the authoritative raw event record?
7. A high anomaly score appears during a deployment. Can you label the deployment as root cause?
8. A time-filtered chart has no records. Should it report service availability as 100%?

### Answer checkpoints

1. 2/8 = 25%. Preserve the time range and all-request denominator; applying a global failure-only filter changes the population.
2. No, the populations are different sizes. The overall rate uses 2 failures / 8 attempts = 25%.
3. Check the view/index, timestamp field and mapping, time range/timezone, and local, dashboard and pinned filters. Confirm a matching document in the same population.
4. Use conditional failure count divided by the correct total count in the same grouping and format as a percent; inspect zero-denominator and missing-value behavior.
5. Time/filter/query context, target view, relevant identifiers and user access. The summary and underlying row selection should represent the same intended population.
6. No. Check grouping, source population and checkpoint/freshness; retain original events for document-level evidence.
7. Not from the score alone. Compare actual events, relevant baseline, deployment time and affected populations; record and test the hypothesis.
8. No. Missing data means availability cannot be inferred from this population. Check ingestion, permissions and time range.

## Key terms and phrases

| Term | Contextual meaning |
|---|---|
| scope boundary | The limits of the system, workflow or role being studied. |
| baseline | A measured starting point for comparing later observations. |
| evidence | An observable record or result that supports or challenges a claim. |
| assumption | A condition accepted for analysis that still needs validation. |
| trade-off | A choice that improves one concern while accepting a cost elsewhere. |
| feedback loop | A path that returns outcomes to people who can respond. |
| failure mode | A condition that makes a system, test or decision behave incorrectly. |
| measurement | An observation defined by unit, population and time context. |
| review cadence | A planned interval or trigger for reassessing a decision. |
| rollback | A controlled way to reverse or contain a change. |
| risk | An uncertain event or condition that could affect an objective. |
| stakeholder | A person or group that makes or is affected by a decision. |
| workflow | Ordered tasks and handoffs that move an input toward an outcome. |
| service | A capability offered to a user or dependent system. |
| decision | A choice made against goals, constraints and evidence. |
| validation | A check that an assumption or result meets stated criteria. |
| data quality | How well data fits its purpose, including completeness and correctness. |
| operational context | The environment, dependencies and responsibilities around work. |
| uncertainty | A limit on what is known about a claim or future result. |
| version | A named edition whose scope or behavior may differ from others. |
| outcome | An observed effect relevant to a stated goal. |
| constraint | A limit on available choices such as time, access or capacity. |
| signal | An observation that may indicate a condition and needs interpretation. |
| control | A measure intended to reduce risk or provide evidence. |
| exception | An approved deviation with owner and review conditions. |
| ownership | Accountability for decisions, operation and follow-up. |
| reliability | The degree to which a service behaves as required in context. |
| security | Protection against stated threats, exposure and misuse. |
| automation | A repeatable software action under defined conditions and controls. |
| governance | Responsibilities and processes used to oversee decisions. |
| continuous improvement | Repeated use of evidence to test and refine work. |
| Searching Data | Define a data view with or without a time field; set a time range; use KQL; create and pin filters; apply criteria to visualizations and dashboards. |
| Visualizing Data | Build pipeline aggregations or formulas; format Lens; create maps and tables; build dashboards, spaces, permalinks, controls and drilldowns; save Discover searches; use layers, chart types, reference lines and annotations. |
| Analyzing Data | Answer dataset questions with search and visualization; use ML anomaly jobs; define single/multi-metric, population or categorization jobs; use runtime fields, alerts, outlier analytics and transforms for entity-centric indices. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every item.

- [Official credential/objective page](https://www.elastic.co/training/elastic-certified-analyst-exam) — authoritative scope and current details. **About 20–40 minutes** to review with the outline.
- [Data Analysis with Kibana](https://www.elastic.co/training/data-analysis-with-kibana) — Elastic's recommended course for this exam, covering search, visualization, dashboards, maps, alerts, anomaly detection and data management. Elastic lists 24 hours for the instructor-led course; account plus purchase/subscription and schedule access apply. The page also links self-paced training, whose total time is not published. Course contents were not inspected.
- [Kibana Discover documentation](https://www.elastic.co/guide/en/kibana/current/discover.html) — supplemental public documentation or learning. **About 1–2 hours** for relevant sections; estimate depends on prior experience.

Current product versions, account/plan access and assessment terms can change. Follow the linked source and verify before practice.
