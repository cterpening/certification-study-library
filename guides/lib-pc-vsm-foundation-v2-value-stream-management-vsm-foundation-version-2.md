---
exam_code: LIB-PC-VSM-FOUNDATION-V2
vendor_id: peoplecert
official_blueprint: https://www.peoplecert.org/-/media/folders-reorganized/PDFs/DevOps-blueprints/Value-Stream-Management-Foundation-Certification-Blueprint-Version-2.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# Value Stream Management (VSM) Foundation Version 2 Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The public PeopleCert listing and blueprint support this limited topic outline. A complete weighted objective map and an issuer exam code were not publicly readable; this identifier is local, not an issuer code. The vendor source is authoritative.

**Scope limit:** no hidden objectives or weights are inferred. Verify current exam logistics, prerequisites and edition details with PeopleCert. The public credential listing describes 40 multiple-choice questions in 60 minutes, open book, with a 65% pass mark; confirm permitted materials before sitting.

## How to use this guide

For each heading, explain the model, a decision it informs, what evidence would support the decision and one way it could fail. The public outline does not justify predictions about exam importance.

## Objective map

| Public topic | Study task |
|---|---|
| [assess current state](#topic-1) | Assess the current state by mapping a work item from demand to customer outcome. |
| [Lean, DORA and SPACE flow](#topic-2) | Lean, DORA and SPACE frame different aspects of flow and work. |
| [value streams, chains and networks](#topic-3) | A value stream follows value delivery; chains and networks describe connected streams and dependencies. |
| [team topologies and roles](#topic-4) | Team topologies and role descriptions help reason about ownership and interaction. |
| [flow mapping and engineering](#topic-5) | Flow mapping captures work states, handoffs, queues and elapsed time. |
| [connect data and toolchains](#topic-6) | Joining toolchain data requires stable identifiers, clear semantics, lineage and access rules. |
| [inspect empirically](#topic-7) | Inspect empirically by comparing observations with a baseline and a stated hypothesis. |
| [capability matrices and simulations](#topic-8) | Capability matrices and simulations can structure discussion and explore assumptions. |

No unpublished objectives or weighting are inferred.

## Topic 1: assess current state

Assess the current state by mapping a work item from demand to customer outcome. Mark queues, wait, rework and handoffs, then check the map with people who perform the work.

## Topic 2: Lean, DORA and SPACE flow

Lean, DORA and SPACE frame different aspects of flow and work. Keep each metric’s purpose and population explicit; DORA delivery measures do not validate every SPACE or VSM claim.

## Topic 3: value streams, chains and networks

A value stream follows value delivery; chains and networks describe connected streams and dependencies. Choose a boundary that answers the improvement question instead of drawing every system at once.

## Topic 4: team topologies and roles

Team topologies and role descriptions help reason about ownership and interaction. Compare possible arrangements against dependencies and feedback needs; a model does not guarantee better flow.

## Topic 5: flow mapping and engineering

Flow mapping captures work states, handoffs, queues and elapsed time. Flow engineering then explores possible changes; validate both the current map and proposed mechanism with the people doing the work.

## Topic 6: connect data and toolchains

Joining toolchain data requires stable identifiers, clear semantics, lineage and access rules. Missing events or mismatched identities can bias a flow measure and misrepresent where work waits.

## Topic 7: inspect empirically

Inspect empirically by comparing observations with a baseline and a stated hypothesis. Note sampling gaps and alternative explanations before attributing a change to an intervention.

## Topic 8: capability matrices and simulations

Capability matrices and simulations can structure discussion and explore assumptions. Treat outputs as decision aids, not precise predictions of a real organization’s future.

## Applied practice

Use synthetic or fictional data. State a goal and constraints, describe a baseline, propose one bounded change, define an outcome measure, and name a review or rollback condition.

> **Related item:** [DORA software delivery metrics](https://dora.dev/guides/dora-metrics/) adds context for selected topics. It does not define PeopleCert exam scope.

> **About related items:** A related item supplies useful context and does not expand the public objective map.

## Readiness check

**Scenario:** A value stream map shows little hands-on work but a long idea-to-customer lead time. What is a useful next step?

Write down the system boundary, assumptions, owner, evidence needed and a safe next action. Then compare with this original reasoning checkpoint.

**Answer checkpoint:** Validate the states and wait intervals with people doing the work, inspect handoffs and missing data, and test one bottleneck hypothesis against a baseline. A simulation can structure assumptions but does not predict the exact result. The public outline does not establish hidden objective details or weighting beyond explicitly printed syllabus percentages. Do not infer them.

## Applied learning and worked examples

### Map flow and customer outcomes

Choose a customer outcome and a start/end boundary. For a fictional access-request service, work enters as an approved demand and ends when the employee can successfully use the service. Map discovery, approval, implementation, review and confirmation; capture work time, queues, rework and accountable teams. An application team alone cannot remove waits imposed by a shared security dependency. A development stream changes a product; an operational stream enables its use; enabling teams and suppliers contribute across streams. A map is a hypothesis about reality, not proof that the workflow always follows its documented route.

### Worked flow and value example

A single comparable request takes 20 hours elapsed: 2 hours active analysis, 3 implementation, 1 validation, and 14 waiting. If these states partition the same elapsed window, active-time ratio is 6/20 = 30%. Reducing approval wait by 5 hours, holding everything else constant, produces 15 hours elapsed and 6/15 = 40%. This is a fictional improvement hypothesis, not observed savings. Measure repeated comparable requests and check success rate, errors and customer experience. Local utilization may increase queues elsewhere: completing more items in a stage is not the same as more successful customer outcomes.

### From map to management and evidence

Join work item, commit, build, deployment and service outcome events with stable identifiers and timestamp semantics; record gaps, privacy/access rules, duplicate events and lineage. DORA delivery measures and SPACE dimensions answer different questions; use several signals alongside customer outcomes instead of using them as individual performance targets. A hypothesis backlog names a suspected constraint, owner, intervention, baseline, outcome and guardrails. A value-stream platform can surface evidence but cannot fix a missing approval or misaligned incentives by itself. Capability assessment, simulation and digital twins should expose their assumptions and be checked against observations; AI-generated explanations need review and cannot substitute for trustworthy event data. Decide with the people who own the end-to-end flow, inspect and adapt.

## Scenario checks and exam distinctions

Original study scenarios, not actual exam items. Any numerical examples are fictional.

### Knowledge checks

1. Where should a value stream begin and end?
2. 20 hours elapsed, 6 active. What is the active ratio?
3. Remove five waiting hours, with all else unchanged. New elapsed time and ratio?
4. A team completes more tasks while customer waiting increases. Has flow improved?
5. Why join issue, build and deploy events carefully?
6. What makes a useful flow hypothesis?
7. Can a faster delivery metric alone establish better customer value?
8. A simulation predicts faster work. What next?

### Answer checkpoints

1. At explicit demand and customer outcome boundaries, with the people doing the work verifying the map.
2. 6/20 = 30%; only for consistent nonoverlapping states in the defined interval.
3. 15 hours and 6/15 = 40%; predicted, not observed.
4. Not necessarily; inspect end-to-end queues and outcome measures rather than local throughput alone.
5. Stable identifiers and time semantics allow meaningful flow histories; missing or duplicate data can bias measures.
6. A named constraint, proposed test, baseline, expected result, guardrails, owner and review point.
7. No. Pair delivery measures with quality, reliability, user outcome and relevant team signals.
8. Check assumptions against real observations and run a bounded improvement experiment; do not treat prediction as proof.

## Key terms and phrases

| Term | Context |
|---|---|
| Flow time | Elapsed duration across a defined workflow. |
| Active time | Time when work advances rather than waits. |
| Queue | Work waiting for a constrained resource. |
| Value realization | Customer outcome achieved, not merely work completed. |
| Value stream map | Representation of work, handoffs and delays. |
| Hypothesis backlog | Prioritized improvement experiments. |
| Event lineage | Origin and derivation of recorded workflow events. |
| Digital twin | Model used to explore assumptions about a system. |
| assess current state | Assess the current state by mapping a work item from demand to customer outcome. |
| Lean, DORA and SPACE flow | Lean, DORA and SPACE frame different aspects of flow and work. |
| value streams, chains and networks | A value stream follows value delivery; chains and networks describe connected streams and dependencies. |
| team topologies and roles | Team topologies and role descriptions help reason about ownership and interaction. |
| flow mapping and engineering | Flow mapping captures work states, handoffs, queues and elapsed time. |
| connect data and toolchains | Joining toolchain data requires stable identifiers, clear semantics, lineage and access rules. |
| inspect empirically | Inspect empirically by comparing observations with a baseline and a stated hypothesis. |
| capability matrices and simulations | Capability matrices and simulations can structure discussion and explore assumptions. |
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

- [PeopleCert credential page](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/value-stream-management-vsm-foundation-version-2-4232) — official identity and current public information. **About 20–40 minutes** to review page and outline.
- [PeopleCert public blueprint](https://www.peoplecert.org/-/media/folders-reorganized/PDFs/DevOps-blueprints/Value-Stream-Management-Foundation-Certification-Blueprint-Version-2.pdf) — scope reference. **About 20–40 minutes** to read and annotate.
- [Supplementary reference](https://dora.dev/guides/dora-metrics/) — free, supplemental context. **About 1–2 hours** for relevant sections, depending on prior knowledge.

Paid Learning Resource Kit access and accredited course availability and pricing vary by region; no universal study duration is asserted.
