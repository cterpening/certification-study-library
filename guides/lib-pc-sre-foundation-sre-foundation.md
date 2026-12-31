---
exam_code: LIB-PC-SRE-FOUNDATION
vendor_id: peoplecert
official_blueprint: https://www.peoplecert.org/-/media/folders-reorganized/pdfs/devops-blueprints/sre-foundation-blueprint.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# SRE Foundation Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The public PeopleCert listing and blueprint support this limited topic outline. A complete weighted objective map and an issuer exam code were not publicly readable; this identifier is local, not an issuer code. The vendor source is authoritative.

**Scope limit:** no hidden objectives or weights are inferred. Verify current exam logistics, prerequisites and edition details with PeopleCert.

## How to use this guide

For each heading, explain the model, a decision it informs, what evidence would support the decision and one way it could fail. The public outline does not justify predictions about exam importance.

## Objective map

| Public topic heading | Study task |
|---|---|
| [SRE Principles and Practices](#topic-1) | SRE combines engineering methods, operational working practices and organizational alignment to improve service reliability. |
| [Service Level Objectives and Error Budgets](#topic-2) | An SLI measures service behavior for a defined event population; an SLO sets a target and time window for that indicator. |
| [Reducing Toil](#topic-3) | Toil is repetitive operational work with limited enduring value. |
| [Monitoring and Service Level Indicators](#topic-4) | Monitoring collects signals to detect symptoms and support diagnosis. |
| [SRE Tools and Automation](#topic-5) | SRE tools and automation can reduce repetitive work and improve repeatability. |
| [Anti-Fragility and Learning from Failure](#topic-6) | Learning from failure means testing a bounded hypothesis and adapting the system after an incident or experiment. |
| [Organizational Impact of SRE](#topic-7) | SRE adoption changes responsibilities, incident practices and collaboration across an organization. |
| [SRE, Other Frameworks, The Future](#topic-8) | Compare SRE with DevOps, Agile, ITSM, VSM and platform engineering by purpose and assumptions. |

**Scope limit:** these are the public PeopleCert skill/blueprint headings. No undisclosed objectives or weights are inferred.

## Topic 1: SRE Principles and Practices

[PeopleCert public topic scope](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/sre-foundation-3782) provides the heading; the explanation below is independent study guidance. SRE combines engineering methods, operational working practices and organizational alignment to improve service reliability. Google’s examples are useful supplementary cases, not universal policies.

## Topic 2: Service Level Objectives and Error Budgets

[PeopleCert public topic scope](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/sre-foundation-3782) provides the heading; the explanation below is independent study guidance. An SLI measures service behavior for a defined event population; an SLO sets a target and time window for that indicator. An error budget expresses tolerated unreliability under that selected objective and supports a local policy decision.

## Topic 3: Reducing Toil

[PeopleCert public topic scope](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/sre-foundation-3782) provides the heading; the explanation below is independent study guidance. Toil is repetitive operational work with limited enduring value. Identify its sources and cost, then compare automation with the risk and maintenance it introduces.

## Topic 4: Monitoring and Service Level Indicators

[PeopleCert public topic scope](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/sre-foundation-3782) provides the heading; the explanation below is independent study guidance. Monitoring collects signals to detect symptoms and support diagnosis. Define each SLI, its event population and exclusions; an alert should have an owner and an actionable response path.

## Topic 5: SRE Tools and Automation

[PeopleCert public topic scope](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/sre-foundation-3782) provides the heading; the explanation below is independent study guidance. SRE tools and automation can reduce repetitive work and improve repeatability. Pick automation for a stated workflow, inspect failure handling and security boundaries, and keep the result observable.

## Topic 6: Anti-Fragility and Learning from Failure

[PeopleCert public topic scope](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/sre-foundation-3782) provides the heading; the explanation below is independent study guidance. Learning from failure means testing a bounded hypothesis and adapting the system after an incident or experiment. Chaos work requires authorization, a small blast radius, steady-state measures and stop conditions.

## Topic 7: Organizational Impact of SRE

[PeopleCert public topic scope](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/sre-foundation-3782) provides the heading; the explanation below is independent study guidance. SRE adoption changes responsibilities, incident practices and collaboration across an organization. Assess service risk, team capability and local constraints before choosing an adoption path.

## Topic 8: SRE, Other Frameworks, The Future

[PeopleCert public topic scope](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/sre-foundation-3782) provides the heading; the explanation below is independent study guidance. Compare SRE with DevOps, Agile, ITSM, VSM and platform engineering by purpose and assumptions. Treat future spinoffs as neighboring concepts, not synonyms or guaranteed exam extensions.

## Applied learning and worked examples

### Worked SLI, SLO and error budget
Choose a user-facing service with well-defined valid requests, good outcomes, time window and measurement. A fictional 30-day request SLO is 99.9% successful out of 2,000,000 eligible requests. Allowed bad events are 2,000. If 1,500 are bad, SLI=99.925%, 75% of the allowed failures consumed and 500 remain. A 99.9% time-based availability target over exactly 30 days instead allows 43.2 minutes; that is a different denominator, not directly convertible to the request budget. Define exclusions and why. A service-level agreement can have contractual consequences; an internal SLO is a reliability target; SLI is its measured input. Local change policy, not an arbitrary universal freeze, determines decisions when budget is low.

### Toil and measured improvement
Repetitive work that is manual, automatable, tactical and grows with service activity may be toil. An operator spends 15 minutes on each of 12 repetitive tasks weekly: 3 hours/week. A safe automation requires 20 hours to build and 0.5 hours weekly to maintain; ideal modeled net capacity 2.5 hours/week, simple payback eight weeks. That is time released, not guaranteed cash. Compare recurrent workload, approvals, monitoring and failure handling, and prefer removing underlying causes where possible. Use small changes with tests, audit, least privilege, rollback and an accountable owner.

### Reliability and incident learning
Define user-facing latency, error, throughput and saturation signals with scope and thresholds. Prefer actionable alerts, owned runbooks and escalation for urgent user impact rather than paging for every component warning. A canary exposes a bounded share of traffic; compare relevant signals with a stable cohort and stop/rollback if criteria fail. Post-incident analysis records timeline, contributing conditions, detection, response and owned actions without blaming individuals; validate improvement afterwards. Resilience experiments need explicit authorization, scope, monitoring and abort criteria, preferably nonproduction initially. Engineering reliability is complementary to delivery flow, platform reuse and ITSM governance. No live system accessed.

## Applied practice

Use a fictional, non-sensitive scenario. State a baseline and assumptions, choose a bounded action, define success evidence and identify a safe review or rollback condition. Do not modify production systems as part of this exercise.

> **Related item:** [Supplementary reference](https://sre.google/workbook/table-of-contents/) adds context but does not define PeopleCert exam scope.

> **About related items:** A related item supplies useful context and does not expand the public objective map.

## Readiness check

**Scenario:** A service is within its SLO, but most of the error budget has been consumed. Verify the SLI population and window, interpret the remaining budget, and apply the organization’s stated change policy. The metric informs a decision but does not impose a universal release rule.

**Answer checkpoint:** A strong answer defines an SLI/SLO boundary, explains toil or failure learning, and names a local owner and evidence source. Google SRE examples are supplementary; the issuer’s public headings are the guide’s limited scope.

## Scenario checks and exam distinctions

Original scenarios, not actual exam items. Numerical illustrations are synthetic.

### Knowledge checks

1. How many bad requests are allowed for 99.9% of 2,000,000?
2. 1,500 bad requests out of 2,000,000, remaining error budget?
3. How many minutes does 99.9% time availability allow in exactly 30 days?
4. What distinguishes SLI, SLO and SLA?
5. Twelve 15-minute tasks weekly, automation needs 0.5h/week maintenance. Net capacity?
6. Why does a canary need explicit stop criteria?
7. What makes an alert actionable?
8. What should a postmortem produce?

### Answer checkpoints

1. 2,000, assuming exactly that population and success criterion.
2. 500; 75% consumed; success SLI 99.925%.
3. 30×24×60×0.001=43.2 minutes; not the same as request-based SLO.
4. Measured indicator, target for it, and agreement with specified consequences/conditions.
5. 3−0.5=2.5 hours/week; 20h up-front effort has illustrative 8-week payback.
6. To limit exposure and restore known good behavior if service indicators deteriorate.
7. Clear actionable symptom, severity, owner, scope, evidence and defined response path.
8. Evidence-oriented causal/contributing factors and prioritized owned follow-ups with review, not blame.

## Key terms and phrases

| Term | Context |
|---|---|
| SLI | Measurement of defined service behavior. |
| SLO | Target for an SLI over a window. |
| SLA | Service agreement with defined obligations. |
| Error budget | Tolerated unreliability within an SLO. |
| Toil | Repetitive operational work with limited enduring value. |
| Canary | Bounded exposure of a candidate release. |
| Saturation | Degree of resource pressure. |
| Postmortem | Evidence-led incident learning. |
| scope boundary | The stated limits of the system, workflow or role being analyzed. |
| baseline | A measured starting point used to compare later observations. |
| evidence | An observable result or record that supports or challenges a claim. |
| assumption | A condition accepted for analysis that may still need validation. |
| trade-off | A choice that improves one concern while accepting a cost or risk elsewhere. |
| feedback loop | A path that returns results to people able to act on them. |
| failure mode | A condition that causes a component, test or decision to behave incorrectly. |
| measurement | A defined observation with units, population and time context. |
| review cadence | A planned interval or trigger for checking a decision or outcome. |
| rollback | A controlled way to reverse or contain a change when criteria are not met. |
| risk | An uncertain event or condition with possible effect on an objective. |
| stakeholder | A person or group that makes, performs or is affected by a decision. |
| workflow | Ordered work and handoffs that move an input toward an outcome. |
| service | A capability delivered to a user or dependent system with expected behavior. |
| decision | A choice made against stated goals, constraints and available evidence. |
| validation | A check that an assumption, implementation or result meets stated criteria. |
| data quality | How well data is fit for its purpose, including completeness and correctness. |
| operational context | The environment, workload, dependencies and responsibilities surrounding work. |
| uncertainty | A limit on what is known about a claim, condition or future result. |
| version | A named edition or release whose behavior or scope may differ. |
| outcome | An observed effect relevant to a stated goal. |
| constraint | A limit on available choices such as time, access, risk or capacity. |
| signal | An observation that may indicate a condition and needs context. |
| control | A measure intended to reduce risk or show a requirement is met. |
| exception | An approved deviation with an owner and review conditions. |
| ownership | Accountability for decisions, operation and follow-up. |
| reliability | The degree to which a service behaves as required in a stated context. |
| security | Protection of systems and information against stated threats and misuse. |
| automation | A repeatable software action under defined conditions and controls. |
| governance | Responsibilities and processes used to direct and oversee decisions. |
| continuous improvement | Repeated use of evidence to test and refine how work is done. |
| SRE Principles and Practices | SRE combines engineering methods, operational working practices and organizational alignment to improve service reliability. |
| Service Level Objectives and Error Budgets | An SLI measures service behavior for a defined event population; an SLO sets a target and time window for that indicator. |
| Reducing Toil | Toil is repetitive operational work with limited enduring value. |
| Monitoring and Service Level Indicators | Monitoring collects signals to detect symptoms and support diagnosis. |
| SRE Tools and Automation | SRE tools and automation can reduce repetitive work and improve repeatability. |
| Anti-Fragility and Learning from Failure | Learning from failure means testing a bounded hypothesis and adapting the system after an incident or experiment. |
| Organizational Impact of SRE | SRE adoption changes responsibilities, incident practices and collaboration across an organization. |
| SRE, Other Frameworks, The Future | Compare SRE with DevOps, Agile, ITSM, VSM and platform engineering by purpose and assumptions. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every item.

- [PeopleCert credential page](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/sre-foundation-3782) — official identity and current public information. **About 20–40 minutes** to review page and outline.
- [PeopleCert public blueprint](https://www.peoplecert.org/-/media/folders-reorganized/pdfs/devops-blueprints/sre-foundation-blueprint.pdf) — scope reference. **About 20–40 minutes** to read and annotate.
- [Supplementary reference](https://sre.google/workbook/table-of-contents/) — free, supplemental context. **About 1–2 hours** for relevant sections, depending on prior knowledge.
- [Prometheus First Steps](https://prometheus.io/docs/introduction/first_steps/) and [alerting tutorial](https://prometheus.io/docs/tutorials/alerting_based_on_metrics/) — free project documentation for metrics, queries and alert rules. These are tool-specific examples, not a complete SRE method or SLO curriculum; commands and release behavior can change. **About 30–60 minutes** for the selected sections (library estimate).

Paid Learning Resource Kit access and accredited course availability and pricing vary by region; no universal study duration is asserted.
