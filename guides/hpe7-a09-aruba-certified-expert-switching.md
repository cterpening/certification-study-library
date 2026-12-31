---
exam_code: HPE7-A09
vendor_id: aruba
official_blueprint: https://certification-learning.hpe.com/tr/datasheet/exam/HPE7-A09?version=3
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# Aruba Certified Expert, Switching Study Guide

> **Independent AI-assisted resource — review required.** HPE’s current Expert Switching pathway uses both written HPE7-A09 and practical HPE4-A53. This guide keeps the two assessments distinct and does not reproduce exam scenarios.

> **About related items:** A `Related item:` callout adds useful product context beyond the issuer objective wording; it is not an additional exam claim.

**Provider-path mapping:** Provider label ACX-S maps to HPE credential name ACX-Switch. Current certification requires the written and practical assessments. The old ACSX pathway’s lifecycle notice does not apply to this newer credential.

**Assessment boundary:** HPE’s written page describes design, multi-site deployment, documentation interpretation, operational planning, tier-4 support, optimization and security. HPE’s practical page describes four one-hour scenarios in a five-hour session and requires a written pass before registering. Logistics and pass criteria are **VERIFY CURRENT**.

## Objective map

| Assessment | Weight / status | Published scope summary |
|---|---:|---|
| Written HPE7-A09 | Domain weights not exposed | Complex wired design, multi-site deployment, interpreting design documentation, operations, tier-4 support, optimization and security. |
| Practical HPE4-A53 | Four one-hour scenarios within a five-hour session | Performance-style practical assessment; exact tasks are confidential and are not recreated here. |

## Study guide

### Written scope: design and deployment {#domain-1}

Complex networks require consistent design records, supported platform choices, documented failure boundaries and migration plans. Validate the requirements before choosing a protocol or feature.

**Original scenario:** A multi-site campus is consolidating switching while preserving separate access zones. Compare design requirements, platform compatibility, dependencies and acceptance evidence.

**Related item:** Keep architecture diagrams and as-built records synchronized so support can distinguish design intent from current state.

### Written scope: operational planning and tier-4 support {#domain-2}

Advanced troubleshooting starts with impact and scope, then compares the control plane, data plane, device health, policy and recent changes. Separate evidence from inference.

**Original scenario:** A fault spans two sites and only one traffic class is affected. Build a timeline and evidence tree that compares routes, ACLs, telemetry, platform state and recent changes without prescribing an unverified command.

**Related item:** A support plan should identify the escalation owner, stop conditions and customer communications.

### Practical assessment preparation {#domain-3}

Use a disposable authorized environment to practice reading topology, isolating a symptom and explaining a decision. This is a preparation method, not an assertion about actual exam scenario content.

**Original scenario:** Given a written change request and a synthetic topology, state what evidence you would collect, what hypothesis it supports and how you would confirm success or stop safely.

**Related item:** The objective is to demonstrate reasoning and evidence discipline without copying confidential exam prompts.

## Readiness check

- Explain the separate written and practical assessment requirements.
- Build a multi-site failure-domain diagram and an evidence-first troubleshooting plan.
- Practice concise escalation and customer-impact communication in a disposable lab.
- Confirm current exam registration sequence, duration and practical environment requirements with HPE.
- Do not infer current scope from the predecessor ACSX credential.

## Applied study decisions

**Public scope recheck, December 31, 2026:** Official written role covers complex wired designs, operation and security; the separate HPE4-A53 practical issuer page says written pass required before registration. Do not treat paper practice as practical readiness. [Issuer source](https://certification-learning.hpe.com/tr/datacard/exam/HPE7-A09). The following synthetic exercises are original learning aids, not actual exam questions.

**Expert design and incident exercise.** For a fictional multi-building campus, define required failure behavior, scale, segmented access, addressing, routing and management ownership. Create a matrix of expected traffic and redundant paths, then simulate a path loss and an incorrect route advertisement on paper. Explain likely evidence at each layer and state an explicit stop condition for unsafe changes. For the separately delivered practical assessment, rehearsing implementation and validation in an authorized disposable lab is important; paper cases do not certify hands-on readiness. Verify current lab and written requirements before scheduling.

## Scenario checks and exam distinctions

### Knowledge checks

1. A backup link exists but the selected route never moves after failure. What must be proven?
2. Two teams propose different topology designs with similar throughput. What distinguishes them?
3. A route leak affects multiple sites. What is a safe first diagnostic step?
4. Security policy is consistently designed but one switch applies a different result. Which evidence matters?
5. Why must expert practice include negative test cases?
6. Does passing the written exam itself establish completion of the practical pathway?

### Answer checkpoints

1. Actual control-plane convergence and forwarding behavior for the affected prefix, not just physical redundancy.
2. Failure-domain containment, security, operations, interoperability, lifecycle and growth requirements.
3. Identify affected prefixes and neighbors, compare expected routing policy and recent approved changes before remediation.
4. Compare intended and actual configuration, mapped roles and device enforcement with flow tests.
5. They demonstrate intended isolation/failure response rather than just successful nominal traffic.
6. No. Confirm the issuer's separate written and practical requirements and availability.

### Readiness checklist

- Explain the role and required behavior before choosing a feature.
- Identify the relevant layer, failure domain and authorized test scope.
- Validate current platform documentation and supported combinations before hands-on work.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [ACX-Switch](#domain-1) | Current HPE credential name associated with the provider-path label ACX-S. |
| [HPE7-A09](#domain-1) | Written expert switching assessment. |
| [HPE4-A53](#domain-3) | Separate practical assessment required for the current expert pathway. |
| [ACSX](#domain-1) | Older predecessor path; its retirement language is not applied to ACX-Switch. |
| [Multi-site design](#domain-1) | Architecture spanning separate locations and their network dependencies. |
| [Failure domain](#domain-1) | Components likely to fail together due to shared exposure. |
| [Topology](#domain-1) | Arrangement of devices, links and network boundaries. |
| [As-built record](#domain-1) | Description of the configuration actually deployed. |
| [Change plan](#domain-1) | Proposed sequence, owner, evidence gates and rollback conditions for a change. |
| [Tier-4 support](#domain-2) | Advanced escalation role for difficult platform or network issues. |
| [Control plane](#domain-2) | Processes that establish or exchange network state. |
| [Data plane](#domain-2) | Mechanisms that forward user traffic. |
| [Management plane](#domain-2) | Interfaces used to configure and monitor network devices. |
| [Evidence tree](#domain-2) | Structured observations that distinguish competing fault hypotheses. |
| [Impact scope](#domain-2) | Users, services, sites and paths affected by an incident. |
| [Telemetry](#domain-2) | Collected measurements and events used to observe behavior. |
| [Baseline](#domain-2) | Known reference state used to compare incident observations. |
| [Route](#domain-2) | Forwarding information toward a network destination. |
| [ACL](#domain-2) | Access control list matching traffic against policy rules. |
| [VLAN](#domain-1) | Virtual LAN that separates layer-2 traffic. |
| [VRF](#domain-1) | Virtual routing and forwarding that separates routing tables. |
| [VSX](#domain-1) | HPE Aruba multi-switch architecture with release and model constraints. |
| [VSF](#domain-1) | HPE Aruba stacking architecture with series-specific limits. |
| [MSTP](#domain-1) | Multiple Spanning Tree Protocol for loop prevention. |
| [OSPF](#domain-1) | Link-state routing protocol used within an autonomous system. |
| [BGP](#domain-1) | Path-vector protocol for exchanging routes under policy. |
| [QoS](#domain-1) | Quality-of-service mechanisms for traffic treatment. |
| [Change window](#domain-1) | Approved time period for planned maintenance. |
| [Stop condition](#domain-2) | State that requires pausing a change or escalating an issue. |
| [Rollback](#domain-1) | Safe return to a prior known state after failure. |
| [Acceptance check](#domain-3) | Evidence that the intended result was achieved. |
| [Practical assessment](#domain-3) | Hands-on evaluation separate from the written exam. |
| [Confidential scenario](#domain-3) | Protected assessment material that must not be remembered or republished. |
| [Escalation](#domain-2) | Transfer of an issue with impact and diagnostic evidence to an authorized team. |
| [Regional availability](#domain-3) | Whether a specific exam delivery route is offered in a location and account. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource. HPE practical-exam setup and availability can vary; confirm the current official requirements.

- [HPE7-A09 written exam](https://certification-learning.hpe.com/tr/datasheet/exam/HPE7-A09?version=3) — **about 45–75 minutes** to review current scope and assessment details (library estimate).
- [HPE4-A53 practical exam](https://certification-learning.hpe.com/tr/datasheet/exam/HPE4-A53?version=7) — **about 30–45 minutes** to check prerequisites and current assessment setup (library estimate); do not reproduce scenario prompts.
- [ACX-Switch credential page](https://certification-learning.hpe.com/tr/datasheet/certification/ACX-Switch) — **about 15–25 minutes** to confirm the current pathway mapping (library estimate).
- [Advanced AOS-CX Switching Rev. 25.11 course](https://certification-learning.hpe.com/tr/datasheet/course/0001208241?version=1) — five-day ILT/VILT course with labs; **about 60–90 minutes** to compare its outline to written and practical preparation needs (library estimate).
- [AOS-CX 10.16 documentation](https://arubanetworking.hpe.com/techdocs/AOS-CX/10.16/) — **about 45–90 minutes** for current release-specific references (library estimate); not an exam target-version claim.

**Study state:** Review required. No practical kit, product or lab was accessed.
