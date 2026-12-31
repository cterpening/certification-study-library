---
exam_code: LIB-PC-SRE-PRACTITIONER
vendor_id: peoplecert
official_blueprint: https://www.peoplecert.org/-/media/EE3086F231C44222A64E00237FFF9690.ashx
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# SRE Practitioner Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The public PeopleCert listing and blueprint support this limited topic outline. A complete weighted objective map and an issuer exam code were not publicly readable; this identifier is local, not an issuer code. The vendor source is authoritative.

**Scope limit:** no hidden objectives or weights are inferred. Verify current exam logistics, prerequisites and edition details with PeopleCert.

## How to use this guide

For each heading, explain the model, a decision it informs, what evidence would support the decision and one way it could fail. The public outline does not justify predictions about exam importance.

## Objective map

| Public topic | Study task |
|---|---|
| [distributed systems](#topic-1) | Distributed systems can fail partially: a dependency may be slow, unavailable or inconsistent while other components continue. |
| [SLI, SLO and error budgets](#topic-2) | Connect SLI event definitions to SLO targets and an error-budget policy. |
| [secure and resilient design](#topic-3) | Secure and resilient design considers trust boundaries, dependency failures, recovery paths and access controls together. |
| [observability-driven development](#topic-4) | Observability-driven development uses telemetry and test feedback to inform design and operation. |
| [platform engineering and VSM](#topic-5) | A platform can provide reusable interfaces and paved paths, while service teams retain responsibility for their service outcomes. |
| [GenAI automation](#topic-6) | Generative AI automation can produce incorrect or unsafe recommendations. |
| [AIOps and DataOps](#topic-7) | AIOps and DataOps depend on data lineage, quality and ownership. |
| [proactive incidents](#topic-8) | Proactive incident signals are prompts for investigation, not guarantees of prediction. |

No unpublished objectives or weighting are inferred.

## Topic 1: distributed systems

Distributed systems can fail partially: a dependency may be slow, unavailable or inconsistent while other components continue. Trace end-to-end behavior and identify retry, timeout and capacity assumptions.

## Topic 2: SLI, SLO and error budgets

Connect SLI event definitions to SLO targets and an error-budget policy. Make windows, denominators and decisions explicit; otherwise two teams may interpret the same service result differently.

## Topic 3: secure and resilient design

Secure and resilient design considers trust boundaries, dependency failures, recovery paths and access controls together. Validate the design against current system evidence and a threat model.

## Topic 4: observability-driven development

Observability-driven development uses telemetry and test feedback to inform design and operation. Control sensitive data and overhead, and ensure an emitted signal has an owner and diagnostic purpose.

## Topic 5: platform engineering and VSM

A platform can provide reusable interfaces and paved paths, while service teams retain responsibility for their service outcomes. Map platform boundaries to the value stream and team interactions.

## Topic 6: GenAI automation

Generative AI automation can produce incorrect or unsafe recommendations. Limit permissions, evaluate outputs, keep source context and require human approval for consequential incident actions.

## Topic 7: AIOps and DataOps

AIOps and DataOps depend on data lineage, quality and ownership. Monitor drift and downstream effects; data integration does not make a model reliable by itself.

## Topic 8: proactive incidents

Proactive incident signals are prompts for investigation, not guarantees of prediction. Define what the signal means, how it is verified and who escalates when it appears.

## Applied learning and worked examples

### Distributed service failure modes
A request may traverse multiple services with partial failure, uneven latency, timeout, retries, backpressure and degraded dependencies. A retry is not always safe: operations that create effects need idempotency and bounded retry, and retries during overload can worsen it. Timeouts bound waiting; circuit breaking and load shedding may protect a service if scoped and validated. Compare request budgets with dependency policies, fallback semantics and security constraints. Availability of two required independent dependencies each at 99.9% is 0.999×0.999≈99.8001% under the simplified serial model; correlated failures, redundant paths and user-level behavior change that result. Do not assume independence or treat a calculator as actual service SLI.

### Worked change decision with burn rate
A fictional service targets 99.95% good eligible requests in 30 days; 4,000,000 requests allow 2,000 bad. In a recent measurement window 100,000 eligible requests include 200 bad, observed bad rate 0.2%. Relative to 0.05% allowed bad rate, burn rate is 4×. This comparison is a rate, not four times total budget already used; review multiple windows, traffic volumes, current budget and local policy. A release candidate must compare against a stable cohort with error, latency and critical feature measures; roll back or pause under the authorized criteria. One green dashboard is not enough.

### Agentic automation and platform ownership
A platform team offers standard telemetry, deployment, access and recovery interfaces; service owners still define correct service objectives and verify results. Use versioned runbooks, typed validated tool inputs, scoped identity, read-only evidence first, approval for consequential actions, idempotent operations, observable action logs and rollback or stop. An AI agent's summary can be misleading if telemetry is incomplete or stale; link recommendations to source traces and known current topology. Treat predictive alerts as investigation candidates, not guaranteed incidents; evaluate false negatives and operator corrections through shadow/pilot rollout. Maintain data lineage and ownership for AIOps. A fictional dependency timeout coincides with a suggested restart: verify queue/saturation and impacted scope, consider a bounded authorized response, insist on evidence and approval before disruptive action. No actual remediation was performed.

## Applied practice

Use synthetic or fictional data. State a goal and constraints, describe a baseline, propose one bounded change, define an outcome measure, and name a review or rollback condition.

> **Related item:** [Google SRE Workbook](https://sre.google/workbook/table-of-contents/) adds context for selected topics. It does not define PeopleCert exam scope.

> **About related items:** A related item supplies useful context and does not expand the public objective map.

## Readiness check

**Scenario:** A dependency timeout coincides with an AI-generated remediation suggestion. How should an SRE practitioner proceed?

Write down the system boundary, assumptions, owner, evidence needed and a safe next action. Then compare with this original reasoning checkpoint.

**Answer checkpoint:** Check the trace and dependency signals, validate the suggested action against service and security constraints, and keep authorization with an accountable responder. Record the hypothesis and outcome; do not assume generated advice is reliable. The public outline does not establish hidden objective details or weighting beyond explicitly printed syllabus percentages. Do not infer them.

## Scenario checks and exam distinctions

Original scenarios, not actual exam items. Numerical illustrations are synthetic.

### Knowledge checks

1. Why can retries amplify a dependency incident?
2. Two required independent dependencies at 99.9% each: modeled serial availability?
3. A 99.95% request SLO over 4M requests allows how many bad?
4. Recent bad rate 0.2%, permitted 0.05%. What is burn rate?
5. Why doesn't a platform team alone own every service SLO?
6. An AI agent recommends restarting a service. What precedes execution?
7. How can one evaluate a predictive alert?
8. What makes a controlled canary meaningful?

### Answer checkpoints

1. They consume extra capacity under overload and can repeat side effects; bound attempts and use safe idempotent behavior.
2. 0.999×0.999=0.998001, or 99.8001%, provided assumptions hold.
3. 2,000 bad eligible requests.
4. 4×; compare time windows and overall budget before deciding.
5. Service owners know user outcomes, valid population and risk; platform supplies shared capabilities.
6. Verify source evidence, scope/dependencies and safe runbook, permissions, authorized approval, rollback/stop.
7. Compare held-out or shadow evidence with independently confirmed events; evaluate misses, false alarms and operational outcome.
8. Comparable stable/candidate cohorts, explicit metrics and duration, bounded exposure and stop/rollback criteria.

## Key terms and phrases

| Term | Context |
|---|---|
| Idempotency | Repeating an operation has the intended effect without duplicate side effects. |
| Backpressure | Mechanism that slows input when downstream cannot keep up. |
| Burn rate | Observed bad-event rate relative to allowed rate. |
| Circuit breaker | Bound repeated calls to a failing dependency. |
| Load shedding | Reject selected work to protect system health. |
| Paved path | Supported reusable infrastructure/workflow. |
| Scoped identity | Only required system permissions. |
| Shadow mode | Evaluate recommendations without changing production. |
| distributed systems | Distributed systems can fail partially: a dependency may be slow, unavailable or inconsistent while other components continue. |
| SLI, SLO and error budgets | Connect SLI event definitions to SLO targets and an error-budget policy. |
| secure and resilient design | Secure and resilient design considers trust boundaries, dependency failures, recovery paths and access controls together. |
| observability-driven development | Observability-driven development uses telemetry and test feedback to inform design and operation. |
| platform engineering and VSM | A platform can provide reusable interfaces and paved paths, while service teams retain responsibility for their service outcomes. |
| GenAI automation | Generative AI automation can produce incorrect or unsafe recommendations. |
| AIOps and DataOps | AIOps and DataOps depend on data lineage, quality and ownership. |
| proactive incidents | Proactive incident signals are prompts for investigation, not guarantees of prediction. |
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

- [PeopleCert credential page](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/sre-practitioner-3784) — official identity and current public information. **About 20–40 minutes** to review page and outline.
- [PeopleCert public blueprint](https://www.peoplecert.org/-/media/EE3086F231C44222A64E00237FFF9690.ashx) — scope reference. **About 20–40 minutes** to read and annotate.
- [Supplementary reference](https://sre.google/workbook/table-of-contents/) — free, supplemental context. **About 1–2 hours** for relevant sections, depending on prior knowledge.
- [OpenTelemetry instrumentation concepts](https://opentelemetry.io/docs/concepts/instrumentation/) and [Prometheus practices](https://prometheus.io/docs/practices/the_zen/) — free first-party project guidance on instrumentation and metric/alert design. These are selected operational topics, not full Practitioner syllabus coverage; verify implementation details against the target versions. **About 30–45 minutes** for the selected pages (library estimate).

Paid Learning Resource Kit access and accredited course availability and pricing vary by region; no universal study duration is asserted.
