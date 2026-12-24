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
