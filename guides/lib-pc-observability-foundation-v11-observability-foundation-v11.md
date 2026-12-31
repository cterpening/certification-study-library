---
exam_code: LIB-PC-OBSERVABILITY-FOUNDATION-V11
vendor_id: peoplecert
official_blueprint: https://www.peoplecert.org/-/media/folders-reorganized/pdfs/devops-blueprints/Observability-Foundation-Blueprint.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# Observability Foundation v1.1 Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The public PeopleCert listing and blueprint support this limited topic outline. A complete weighted objective map and an issuer exam code were not publicly readable; this identifier is local, not an issuer code. The vendor source is authoritative.

**Scope limit:** no hidden objectives or weights are inferred. Verify current exam logistics, prerequisites and edition details with PeopleCert.

## How to use this guide

For each heading, explain the model, a decision it informs, what evidence would support the decision and one way it could fail. The public outline does not justify predictions about exam importance.

## Objective map

| Public topic | Study task |
|---|---|
| [observability principles](#topic-1) | Observability asks what a system output can reveal about internal behavior and where evidence is missing. |
| [telemetry](#topic-2) | Telemetry includes emitted measurements and records used to understand a system. |
| [resilience](#topic-3) | Resilience concerns how a service behaves and recovers when components or dependencies fail. |
| [metrics, logs and traces](#topic-4) | Metrics summarize measurements, logs record events and traces connect work across request paths. |
| [OpenTelemetry](#topic-5) | OpenTelemetry provides vendor-neutral APIs, SDKs and collector components for telemetry. |
| [full-stack observability](#topic-6) | Full-stack investigation follows symptoms across application and infrastructure boundaries. |
| [network and container observability](#topic-7) | Network and container observability depend on platform permissions, collection methods and workload design. |
| [AI-curated observability](#topic-8) | AI-curated grouping or summaries should be treated as hypotheses. |
| [4Ts](#topic-9) | Time, topology, traces and telemetry (4Ts) is the blueprint’s organizing phrase. |

No unpublished objectives or weighting are inferred.

## Topic 1: observability principles

Observability asks what a system output can reveal about internal behavior and where evidence is missing. Instrumentation is useful only when signals can answer a real diagnostic question.

## Topic 2: telemetry

Telemetry includes emitted measurements and records used to understand a system. Choose attributes and collection scope carefully: high-cardinality fields, sensitive values and excessive volume have operational costs.

## Topic 3: resilience

Resilience concerns how a service behaves and recovers when components or dependencies fail. Use stated recovery goals and observed dependency behavior instead of relying on a general claim of robustness.

## Topic 4: metrics, logs and traces

Metrics summarize measurements, logs record events and traces connect work across request paths. They complement one another but have different aggregation, context and sampling limitations.

## Topic 5: OpenTelemetry

OpenTelemetry provides vendor-neutral APIs, SDKs and collector components for telemetry. Its documentation includes multiple signals and profiles; the PeopleCert blueprint’s simplified metrics/logs/traces framing is course scope, not a universal taxonomy.

## Topic 6: full-stack observability

Full-stack investigation follows symptoms across application and infrastructure boundaries. Preserve trace or correlation context where available, and test which layers are actually instrumented.

## Topic 7: network and container observability

Network and container observability depend on platform permissions, collection methods and workload design. Confirm the available signals and overhead in the target environment rather than assuming a feature is universal.

## Topic 8: AI-curated observability

AI-curated grouping or summaries should be treated as hypotheses. Retain links to underlying evidence, measure missed and noisy results, and require human review for consequential actions.

## Topic 9: 4Ts

Time, topology, traces and telemetry (4Ts) is the blueprint’s organizing phrase. Use it to connect when an issue occurred, which components relate and what signals exist; do not present it as an industry-standard set of pillars.

## Applied learning and worked examples

### Decide what each signal can answer
Metrics summarize values and counts across time, logs record discrete events and context, traces represent relationships and timing across operations. A slow request can be traced from web edge through API, database and downstream call; spans with a shared trace context help correlate operations. A histogram preserves a distribution view from which latency percentiles can be estimated; average latency may hide severe tails. A counter of requests is not a percentage unless the denominator and window are defined. High-cardinality attributes (such as unbounded request IDs) can make metrics expensive; keep IDs in appropriate logs/traces and select bounded dimension sets. Sampling may reduce cost but can omit rare failures.

### Worked investigation
Synthetic data: 950 out of 1,000 eligible requests finish within 300 ms and 980 complete successfully. Latency attainment=95%, success=98%; these are different SLIs. Averages alone cannot establish either. An alert signals p95 latency rose after a release. Scope the impacted service, workload and time; compare pre/post patterns for the same operation, trace slow paths, correlate version and dependency metrics, then examine errors and resource use. A long database span may indicate slow query, pool wait or dependency behavior; validate the hypothesis rather than blaming the database indiscriminately.

### OpenTelemetry and the four contexts
Instrument using APIs/SDKs or supported automatic instrumentation; configure propagation between services and export signals through supported collectors or endpoints. The collector can receive, process and export signals; a telemetry backend stores/queries them. OpenTelemetry is not itself the monitoring backend. Review attribute schema, export failure, sampling, sensitive-data handling, access and retention. Time, topology, traces and telemetry together identify what was connected when, whether a request reached it, and what signals were measured. Container IDs and node placement may change; correlate stable service identity and deployment version. eBPF may provide kernel-level visibility subject to platform capability and permissions; it does not replace every application signal. AI summaries are hypotheses backed by evidence, not guaranteed root cause.

## Applied practice

Use synthetic or fictional data. State a goal and constraints, describe a baseline, propose one bounded change, define an outcome measure, and name a review or rollback condition.

> **Related item:** [OpenTelemetry documentation](https://opentelemetry.io/docs/) adds context for selected topics. It does not define PeopleCert exam scope.

> **About related items:** A related item supplies useful context and does not expand the public objective map.

## Readiness check

**Scenario:** After a deployment, latency rises for one request path. Which signals could help connect the symptom to a component?

Write down the system boundary, assumptions, owner, evidence needed and a safe next action. Then compare with this original reasoning checkpoint.

**Answer checkpoint:** Use a latency metric to establish scope and time, a trace to follow the request path, and logs for contextual events. Check sampling, timestamps and instrumentation gaps before inferring a cause; signals complement rather than replace one another. The public outline does not establish hidden objective details or weighting beyond explicitly printed syllabus percentages. Do not infer them.

## Scenario checks and exam distinctions

Original scenarios, not actual exam items. Numerical illustrations are synthetic.

### Knowledge checks

1. What does a trace show that a service-level gauge usually does not?
2. 950 of 1,000 requests meet a latency threshold; what is attainment?
3. 980 of 1,000 complete successfully but 950 are fast. Are the SLIs the same?
4. What is the danger of relying only on average latency?
5. What does an OpenTelemetry collector do?
6. Why avoid request IDs as high-cardinality metric labels?
7. What is a limitation of sampling traces?
8. A slow database span appears after release. What next?

### Answer checkpoints

1. Relationships and timing of individual request operations across components.
2. 95%, with the stated eligible population and window.
3. No; success is 98%, threshold latency attainment 95%.
4. Tail latency and subsets can be hidden; use distributions and appropriate cohort measures.
5. Receives, processes and exports configured signals; backend handles storage/querying.
6. Unbounded labels increase time series and cost; use appropriate trace/log correlation.
7. Rare and important requests may be omitted; validate coverage and sampling policy.
8. Correlate trace, workload, version, dependency metrics/logs and alternative causes before acting.

## Key terms and phrases

| Term | Context |
|---|---|
| Span | Timed operation within a trace. |
| Trace context | Identifiers propagated between related operations. |
| Histogram | Distribution summary for measured values. |
| Cardinality | Number of distinct label combinations. |
| Collector | Receives, processes and exports telemetry. |
| Sampling | Select subset of records, with coverage trade-offs. |
| SLI | Defined measurement of service behavior. |
| eBPF | Platform-dependent kernel instrumentation technology. |
| observability principles | Observability asks what a system output can reveal about internal behavior and where evidence is missing. |
| telemetry | Telemetry includes emitted measurements and records used to understand a system. |
| resilience | Resilience concerns how a service behaves and recovers when components or dependencies fail. |
| metrics, logs and traces | Metrics summarize measurements, logs record events and traces connect work across request paths. |
| OpenTelemetry | OpenTelemetry provides vendor-neutral APIs, SDKs and collector components for telemetry. |
| full-stack observability | Full-stack investigation follows symptoms across application and infrastructure boundaries. |
| network and container observability | Network and container observability depend on platform permissions, collection methods and workload design. |
| AI-curated observability | AI-curated grouping or summaries should be treated as hypotheses. |
| 4Ts | Time, topology, traces and telemetry (4Ts) is the blueprint’s organizing phrase. |
| scope boundary | The stated limits of the system, workflow or role being analyzed. |
| baseline | A measured starting point used to compare later observations. |
| evidence | An observable result or record that supports or challenges a claim. |
| assumption | A condition treated as true for analysis that still may need validation. |
| trade-off | A choice that improves one concern while accepting a cost or risk elsewhere. |
| feedback loop | A path that returns results to the people or process able to act on them. |
| failure mode | A condition that causes a component, test or decision to behave incorrectly. |
| measurement | A defined observation with units, population and time context. |
| review cadence | The planned interval or trigger for checking a decision or outcome. |
| rollback | A controlled way to reverse or contain a change when criteria are not met. |
| risk | An uncertain event or condition with a possible effect on an objective. |
| stakeholder | A person or group that makes, performs or is affected by a decision. |
| workflow | The ordered work and handoffs that move an input toward an outcome. |
| service | A capability delivered to a user or dependent system with an expected behavior. |
| decision | A choice made against stated goals, constraints and available evidence. |
| validation | A check that an assumption, implementation or result meets stated criteria. |
| data quality | How well data is fit for its purpose, including completeness and correctness. |
| operational context | The environment, workload, dependencies and responsibilities surrounding work. |
| uncertainty | A limit on what is known about a claim, condition or future result. |
| version | A named edition or release whose behavior or scope may differ from others. |
| outcome | An observed effect relevant to a stated goal. |
| constraint | A limit on available choices, such as time, access, risk or capacity. |
| signal | An observation that may indicate a condition and needs contextual interpretation. |
| control | A measure intended to reduce risk or provide evidence that a requirement is met. |
| exception | An approved deviation from a normal rule, with owner and review conditions. |
| ownership | Accountability for decisions, operation and follow-up. |
| reliability | The degree to which a service behaves as required over a stated context. |
| security | Protection of systems and information against stated threats and misuse. |
| automation | A repeatable action performed by software under defined conditions and controls. |
| governance | The responsibilities and processes used to direct and oversee decisions. |
| continuous improvement | Repeatedly using evidence to test and refine how work is performed. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every item.

- [PeopleCert credential page](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/observability-foundation-v11-4127) — official identity and current public information. **About 20–40 minutes** to review page and outline.
- [PeopleCert public blueprint](https://www.peoplecert.org/-/media/folders-reorganized/pdfs/devops-blueprints/Observability-Foundation-Blueprint.pdf) — scope reference. **About 20–40 minutes** to read and annotate.
- [OpenTelemetry zero-code instrumentation](https://opentelemetry.io/docs/concepts/instrumentation/zero-code/) — free project documentation for automatic instrumentation and its limits; language and implementation support varies. It is not a complete observability course. **About 30–45 minutes** for the selected topic (library estimate).
- [Prometheus Getting Started](https://prometheus.io/docs/prometheus/latest/getting_started/) — free official project documentation for metrics scraping, queries and rules. It covers one metrics system, not the full signals or vendor-neutral exam scope; software versions move. **About 30–60 minutes** for the selected sections (library estimate).

Paid Learning Resource Kit access and accredited course availability and pricing vary by region; no universal study duration is asserted.
