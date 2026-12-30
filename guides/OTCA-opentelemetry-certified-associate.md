---
exam_code: OTCA
vendor_id: linux-foundation
official_blueprint: https://training.linuxfoundation.org/certification/opentelemetry-certified-associate-otca/
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# OTCA OpenTelemetry Certified Associate Study Guide

> **Independent AI-assisted resource — REVIEW REQUIRED; HUMAN REVIEW PENDING.** This limited first guide is based on the public objective map captured 2026-12-23. Explanatory depth, full objective-to-source validation and product labs still need work. The [official Linux Foundation exam page](https://training.linuxfoundation.org/certification/opentelemetry-certified-associate-otca/) is authoritative.

**Official objective baseline:** 2026-12-23; 4 weighted domains, total 100%<br>
**Official delivery snapshot:** This exam is an online, proctored, multiple-choice exam.; Certification Valid for 2 Years; Duration of Exam 90 minutes<br>
**VERIFY CURRENT:** Recheck the live version, eligibility, format, date, price, availability and blueprint before scheduling.

## How to use this limited guide

> **About related items:** A `Related item:` callout explains prerequisite, operational or adjacent concepts that help make an objective easier to understand. It is supporting context, not a claim that the topic is an exam objective.

Use the published domain map to plan study. For each competency, write a plain-language explanation, locate current authoritative documentation, and record observable evidence. Add a lab only when the official objectives and current documentation support a safe, reversible exercise. This guide remains **review-required** because it does not yet explain every competency in depth or establish that every claim and exercise has been verified.

## Published objective map

| Official domain | Weight | Guide section |
|---|---:|---|
| Fundamentals of Observability | 18% | [Domain 1](#domain-1) |
| The OpenTelemetry API and SDK | 46% | [Domain 2](#domain-2) |
| The OpenTelemetry Collector | 26% | [Domain 3](#domain-3) |
| Maintaining and Debugging Observability Pipelines | 10% | [Domain 4](#domain-4) |

## Domain study prompts

### Domain 1

**Fundamentals of Observability — 18%**

**Published competencies:**
- Telemetry Data
- Semantic Conventions
- Instrumentation
- Analysis and Outcomes

**Study task:** Use an original scenario involving Telemetry Data; Semantic Conventions; Instrumentation. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Fundamentals of Observability*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 2

**The OpenTelemetry API and SDK — 46%**

**Published competencies:**
- Data Model
- Composability and Extension
- Configuration
- Signals (Tracing, Metric, Log)
- SDK Pipelines
- Context Propagation
- Agents

**Study task:** Use an original scenario involving Data Model; Composability and Extension; Configuration. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *The OpenTelemetry API and SDK*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 3

**The OpenTelemetry Collector — 26%**

**Published competencies:**
- Configuration
- Deployment
- Scaling
- Pipelines
- Transforming Data

**Study task:** Use an original scenario involving Configuration; Deployment; Scaling. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *The OpenTelemetry Collector*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 4

**Maintaining and Debugging Observability Pipelines — 10%**

**Published competencies:**
- Context Propagation
- Debugging Pipelines
- Error Handling
- Schema Management

**Study task:** Use an original scenario involving Context Propagation; Debugging Pipelines; Error Handling. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Maintaining and Debugging Observability Pipelines*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

## Known gaps and next work

This first pass preserves the issuer objective map and points to official references. It does not yet provide complete technical explanations, objective-specific comparisons, comprehensive failure/recovery examples, detailed lab instructions or guide-wide claim validation. Learning links are starting points only. Keep the **review-required** status until those gaps and the source gate are addressed.

## Readiness checklist

- [ ] I can explain each published domain and competency in my own words.
- [ ] I can support material technical claims with current authoritative sources.
- [ ] I practiced safely where the objective requires hands-on work; I used no dumps or recalled questions.
- [ ] I checked every **VERIFY CURRENT** item against current official sources.
- [ ] I reviewed the live exam contract before scheduling.

## Applied observability and pipeline decisions

Use [OpenTelemetry components](https://opentelemetry.io/docs/concepts/components/) and [semantic conventions](https://opentelemetry.io/docs/concepts/semantic-conventions/) to design an instrumented checkout service calling an inventory service.

| Need | Decision | Verification evidence |
|---|---|---|
| Follow a single request across services | Instrument spans and propagate trace context across service boundaries | same trace ID, causal parent/child spans and useful timing |
| Measure error trends and duration | Collect aggregate metrics with bounded dimensions | count/rate and latency distribution; avoid request IDs as metric labels |
| Record event context | Correlate structured logs with trace/span context where available | timestamps, resource and trace identifiers |
| Standardize service attributes | Use current semantic conventions with a consistent service identity | resource attributes and schema/version agreement |
| Export telemetry through Collector | Receiver accepts input; processors transform or batch; exporter sends to destination | pipeline references, receiver/exporter health and backend arrival |

### Tabletop: missing half a trace

Draw checkout → inventory, SDK → Collector → backend. Assume checkout emits one successful span but inventory emits another trace ID. Predict where to inspect context injection, extraction, propagation and instrumentation; do not fix exporter configuration first when both records reach the backend. Next assume all inventory telemetry stops arriving: distinguish instrumentation/SDK export failure from receiver configuration, processing drop/sampling and destination failure. Define a controlled test request and expected trace shape. Add a high-cardinality customer ID to a proposed metric, then replace it with a bounded operation label; retain only appropriate data in traces with privacy controls.

**VERIFY CURRENT:** SDK languages, semantic convention names and Collector component availability differ. Check version-specific setup before using a disposable environment. Tabletop not executed.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice prompts added December 30, 2026. They are not recalled exam questions.

1. Two spans for one request have unrelated trace IDs. Which capability should be inspected first?
2. What is the distinction between an OpenTelemetry API and SDK?
3. Why avoid request identifiers as metric dimensions?
4. Which Collector components receive telemetry, modify it and send it onward, respectively?
5. A configured receiver is absent from the active pipeline. Does configuration alone establish export?
6. One trace disappears under sampling. Does this prove no application request occurred?
7. Why apply consistent semantic conventions across independently developed services?
8. Collector accepts records but backend count drops. What evidence helps isolate the fault?

### Answer checkpoints

1. Context propagation at the caller/callee boundary; check injected/extracted context and instrumentation. Arrival at backend suggests export alone is not the first suspect.
2. API defines interfaces instrumentation uses; SDK supplies configurable implementation including processing, sampling and export.
3. Unbounded values create many series, increasing resource use and impairing aggregation. Choose stable bounded labels and respect privacy.
4. Receivers ingest, processors transform/filter/batch, exporters deliver. The service pipeline connects them.
5. No. Ensure components are referenced in active pipelines and verify telemetry arrives at the destination.
6. No. Sampling selects observations, not whether transactions occur. Compare independently collected request metrics or logs to distinguish.
7. Consistency improves correlation and interpretation across tools, languages and teams; check convention version and intended attributes.
8. Inspect Collector pipeline configuration, processor drops, queue/backpressure and exporter errors and backend admission. Compare a known test record end-to-end.

### Distinctions to retain

- Span represents a unit of work; trace relates spans; metric aggregates measurements; log records events.
- Propagation is distinct from export and sampling.
- Collector acceptance is not delivery assurance; validate destination arrival.

Readiness evidence: trace a known request through all four domains, identify one missing-context fault and one missing-data fault, and describe a controlled verification.

## Key terms and phrases

| Term or phrase | Objective section |
|---|---|
| Telemetry Data | [Domain 1](#domain-1) |
| Semantic Conventions | [Domain 1](#domain-1) |
| Instrumentation | [Domain 1](#domain-1) |
| Analysis and Outcomes | [Domain 1](#domain-1) |
| Data Model | [Domain 2](#domain-2) |
| Composability and Extension | [Domain 2](#domain-2) |
| Configuration | [Domain 2](#domain-2) |
| Signals (Tracing, Metric, Log) | [Domain 2](#domain-2) |
| SDK Pipelines | [Domain 2](#domain-2) |
| Context Propagation | [Domain 2](#domain-2) |
| Agents | [Domain 2](#domain-2) |
| Configuration | [Domain 3](#domain-3) |
| Deployment | [Domain 3](#domain-3) |
| Scaling | [Domain 3](#domain-3) |
| Pipelines | [Domain 3](#domain-3) |
| Transforming Data | [Domain 3](#domain-3) |
| Context Propagation | [Domain 4](#domain-4) |
| Debugging Pipelines | [Domain 4](#domain-4) |
| Error Handling | [Domain 4](#domain-4) |
| Schema Management | [Domain 4](#domain-4) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. Choose references that fit your gaps; reading, note-taking, lab setup and review add time beyond the estimates below.

| Resource | Access | Estimated time | Best use and caveat |
|---|---|---:|---|
| [OpenTelemetry components](https://opentelemetry.io/docs/concepts/components/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [OpenTelemetry semantic conventions](https://opentelemetry.io/docs/concepts/semantic-conventions/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [Getting Started with OpenTelemetry (LFS148)](https://training.linuxfoundation.org/training/getting-started-with-opentelemetry-lfs148/) | Free/public | About 8–10 hours (publisher estimate) | Free course with labs. Useful for instrumentation and Collector basics; not stated as complete OTCA preparation. |
| [Official exam objectives](https://training.linuxfoundation.org/certification/opentelemetry-certified-associate-otca/) | Public | About 1–2 hours to map (library estimate) | Defines the exam scope baseline; it is not a complete course. |
| [CNCF public curriculum index](https://github.com/cncf/curriculum/blob/main/README.md) | Public | About 1–2 hours to locate and map (library estimate) | Objective aid, not a tutorial; use the current Linux Foundation exam page if details differ. |

Use the central [learning resources catalog](../docs/LEARNING-RESOURCES.md) for shared routes. This page has no **Sources + objectives checked** or community-review status.
