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
