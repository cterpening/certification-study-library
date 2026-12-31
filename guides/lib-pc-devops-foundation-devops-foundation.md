---
exam_code: LIB-PC-DEVOPS-FOUNDATION
vendor_id: peoplecert
official_blueprint: https://www.peoplecert.org/-/media/aca28f7694e5488094737a3042a09772.ashx
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# DevOps Foundation Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The public PeopleCert listing and blueprint support this limited topic outline. A complete weighted objective map and an issuer exam code were not publicly readable; this identifier is local, not an issuer code. The vendor source is authoritative.

**Scope limit:** no hidden objectives or weights are inferred. Verify current exam logistics, prerequisites and edition details with PeopleCert.

## How to use this guide

For each heading, explain the model, a decision it informs, what evidence would support the decision and one way it could fail. The public outline does not justify predictions about exam importance.

## Objective map

| Public topic | Study task |
|---|---|
| [Three Ways](#topic-1) | The Three Ways are lenses for improving flow: understand the whole system, shorten feedback cycles and create continual learning. |
| [organization](#topic-2) | Organization design affects how quickly teams can coordinate and learn. |
| [related frameworks](#topic-3) | Lean, Agile, ITSM, SRE and VSM overlap with DevOps in some concerns but serve different purposes. |
| [CALMS values](#topic-4) | CALMS groups cultural, automation, lean, measurement and sharing concerns. |
| [principles and practices](#topic-5) | Translate principles into a small experiment with an observable outcome. |

No unpublished objectives or weighting are inferred.

## Topic 1: Three Ways

The Three Ways are lenses for improving flow: understand the whole system, shorten feedback cycles and create continual learning. Trace work through queues and handoffs to see where local optimization harms overall delivery.

## Topic 2: organization

Organization design affects how quickly teams can coordinate and learn. Make decision rights and service ownership visible; no single team structure is correct for every dependency and workload.

## Topic 3: related frameworks

Lean, Agile, ITSM, SRE and VSM overlap with DevOps in some concerns but serve different purposes. Compare their goals and operating assumptions before combining practices.

## Topic 4: CALMS values

CALMS groups cultural, automation, lean, measurement and sharing concerns. Treat them as connected prompts: automating a slow handoff can merely move a bottleneck if the flow is not examined.

## Topic 5: principles and practices

Translate principles into a small experiment with an observable outcome. DORA delivery measures can help discuss delivery performance, but they do not rank individual productivity or explain causality on their own.

## Applied learning and worked examples

### Flow, feedback and continual learning in practice
The Three Ways are complementary: improve flow across the end-to-end system, provide rapid feedback to people who can act, and continually test how work is done. For a fictional change, coding takes 1 day, tests 0.5 day, review queue 3 days, release 0.5 day. Total elapsed time is 5 days while active work is 2 days (40% flow efficiency under these simplified assumptions). Halving build time improves only a small part of elapsed time; reducing the review queue responsibly may matter more. Identify what risk a review addresses, automate evidence rather than blindly removing controls, and measure quality and cycle time.

### CI, delivery and deployment
Continuous integration means regularly integrating changes with meaningful automated validation. Continuous delivery keeps a validated change in a releasable state; release to users can remain a business decision. Continuous deployment automatically deploys changes that pass the agreed controls. Infrastructure as code makes desired infrastructure reviewable and repeatable, but plan and actual runtime state can differ. Small batches, peer review, test feedback, observability and recovery paths reduce uncertainty without eliminating risk. A build succeeding does not prove the user outcome.

### CALMS and shared accountability
Culture, automation, lean, measurement and sharing help evaluate a proposed improvement. Team ownership should include operation and outcomes, with security and governance partners involved early. Lean emphasizes eliminating waste and improving flow; Agile emphasizes iterative learning and adaptation; ITSM helps organize service relationships and management practices; SRE focuses engineering effort on reliability. These overlap and are not mutually exclusive. Measure throughput/elapsed time alongside stability and user outcome; avoid treating team rankings or counts of deployments as value. Hold a blameless review, create one hypothesis for an improvement and assign owner, outcome measure and review date. No production experiment was performed.

## Applied practice

Use synthetic or fictional data. State a goal and constraints, describe a baseline, propose one bounded change, define an outcome measure, and name a review or rollback condition.

> **Related item:** [DORA software delivery metrics](https://dora.dev/guides/dora-metrics/) adds context for selected topics. It does not define PeopleCert exam scope.

> **About related items:** A related item supplies useful context and does not expand the public objective map.

## Readiness check

**Scenario:** Deployment automation increased, but changes still wait in an approval queue. Which DevOps lenses would you use to investigate?

Write down the system boundary, assumptions, owner, evidence needed and a safe next action. Then compare with this original reasoning checkpoint.

**Answer checkpoint:** Map end-to-end flow and queue time, ask what risk the approval controls, shorten feedback and learn from a bounded change. Automation alone may have moved the bottleneck; discuss the evidence and avoid optimizing an isolated team. The public outline does not establish hidden objective details or weighting beyond explicitly printed syllabus percentages. Do not infer them.

## Scenario checks and exam distinctions

Original scenarios, not actual exam items; calculations are fictional.

### Knowledge checks

1. Coding 1d, tests .5d, queue 3d, release .5d: elapsed time and active-work fraction?
2. Which of the Three Ways addresses an approval queue?
3. How do continuous delivery and continuous deployment differ?
4. A pipeline passes but a customer cannot use the feature. What is missing?
5. How does infrastructure as code help?
6. What does measurement in CALMS seek?
7. Does DevOps require abandoning ITSM?
8. A team automates more deployments but rework rises. What next?

### Answer checkpoints

1. 5 days, 2 days of active work, 40% under the stated assumptions.
2. Flow across the system, supported by fast feedback and experiments that preserve control.
3. Delivery keeps validated changes ready for release; deployment automatically deploys qualifying changes under local policy.
4. End-to-end outcome/acceptance evidence, not just CI success.
5. Versioned, reviewable and repeatable intent; validate plans, actual state and safe access.
6. Evidence for continuous improvement and shared outcomes, not ranking individuals.
7. No; adapt service and risk controls to enable flow and feedback.
8. Investigate causes and measure stability, quality and value before claiming improvement.

## Key terms and phrases

| Term | Context |
|---|---|
| Flow efficiency | Active work divided by elapsed time under defined boundary. |
| CI | Frequent integration with automated feedback. |
| Continuous delivery | Maintain a validated releasable state. |
| Continuous deployment | Automate qualifying deployment. |
| CALMS | Culture, automation, lean, measurement, sharing. |
| Value stream | Activities from demand to delivered outcome. |
| Batch size | Amount of work moved together. |
| Recovery path | Planned return to acceptable service. |
| Three Ways | The Three Ways are lenses for improving flow: understand the whole system, shorten feedback cycles and create continual learning. |
| organization | Organization design affects how quickly teams can coordinate and learn. |
| related frameworks | Lean, Agile, ITSM, SRE and VSM overlap with DevOps in some concerns but serve different purposes. |
| CALMS values | CALMS groups cultural, automation, lean, measurement and sharing concerns. |
| principles and practices | Translate principles into a small experiment with an observable outcome. |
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

- [PeopleCert credential page](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/devops-foundation-2457) — official identity and current public information. **About 20–40 minutes** to review page and outline.
- [PeopleCert public blueprint](https://www.peoplecert.org/-/media/aca28f7694e5488094737a3042a09772.ashx) — scope reference. **About 20–40 minutes** to read and annotate.
- [PeopleCert DevOps Foundation course description, version 3.6.1 (July 2026)](https://www.peoplecert.org/en/browse-certifications/devops/DevOps-13/-/media/b001c4b9a1f6445595f1d7ffb5f87715.ashx) — current official course outline for core vocabulary, principles, CI/CD, testing, security, and the Three Ways. The public course description does not establish a course runtime or learner access. **About 30–45 minutes** to review the outline (library estimate; not course runtime).
- [ILX Group DevOps Foundation](https://www.ilxgroup.com/usa/training/devops-essentials/devops-foundation) — named PeopleCert-accredited course; the provider lists a two-day duration. Public summary is broad and does not map every current objective. **2 days** (provider listing; confirm schedule, access and edition at enrollment).
- [Supplementary reference](https://dora.dev/guides/dora-metrics/) — free, supplemental context. **About 1–2 hours** for relevant sections, depending on prior knowledge.

Paid Learning Resource Kit access and accredited course availability and pricing vary by region; no universal study duration is asserted.
