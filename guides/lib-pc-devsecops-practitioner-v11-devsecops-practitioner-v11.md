---
exam_code: LIB-PC-DEVSECOPS-PRACTITIONER-V11
vendor_id: peoplecert
official_blueprint: https://www.peoplecert.jp/doc/DOI_DSO_PRT_Syllabus_EN_v1_1.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# DevSecOps Practitioner v1.1 Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The public PeopleCert listing and blueprint support this limited topic outline. A complete weighted objective map and an issuer exam code were not publicly readable; this identifier is local, not an issuer code. The vendor source is authoritative.

**Scope limit:** no hidden objectives or weights are inferred. Verify current exam logistics, prerequisites and edition details with PeopleCert.

## How to use this guide

For each heading, explain the model, a decision it informs, what evidence would support the decision and one way it could fail. The public outline does not justify predictions about exam importance.

## Objective map

| Public topic | Study task |
|---|---|
| [basics (10%)](#topic-1) | The syllabus assigns basics 10 percent. |
| [metrics (12.5%)](#topic-2) | Metrics carry 12.5 percent. |
| [architecture and planning (12.5%)](#topic-3) | Architecture and planning carry 12.5 percent. |
| [infrastructure (12.5%)](#topic-4) | Infrastructure carries 12.5 percent. |
| [pipeline (12.5%)](#topic-5) | Pipeline carries 12.5 percent. |
| [observing outcomes (15%)](#topic-6) | Observing outcomes carries 15 percent. |
| [Third-Way applications (15%)](#topic-7) | Practical Third-Way applications carry 15 percent. |
| [future (10%)](#topic-8) | Future topics carry 10 percent. |

No unpublished objectives or weighting are inferred.

## Topic 1: basics (10%)

The syllabus assigns basics 10 percent. Use the section to connect DevSecOps concepts to a delivery lifecycle, security responsibility and the organization of feedback.

## Topic 2: metrics (12.5%)

Metrics carry 12.5 percent. Define numerator, denominator, time window and the decision a security or delivery measure informs; avoid optimizing a proxy while risk moves elsewhere.

## Topic 3: architecture and planning (12.5%)

Architecture and planning carry 12.5 percent. Trace trust boundaries, dependencies, data flows and ownership from the planned change through operation, then identify assumptions requiring validation.

## Topic 4: infrastructure (12.5%)

Infrastructure carries 12.5 percent. Review an infrastructure change for access scope, repeatability, drift and evidence of intended state; the suitable control depends on the platform and threat model.

## Topic 5: pipeline (12.5%)

Pipeline carries 12.5 percent. Follow a code change through build, artifact, approval and deployment. At each boundary ask which control runs, what evidence persists and who can handle an exception.

## Topic 6: observing outcomes (15%)

Observing outcomes carries 15 percent. Review post-change reliability and security signals together with coverage gaps, privacy constraints and the owner of any response.

## Topic 7: Third-Way applications (15%)

Practical Third-Way applications carry 15 percent. Use shared feedback and learning to improve security flow while preserving safe controls; do not normalize bypasses as a substitute for fixing slow checks.

## Topic 8: future (10%)

Future topics carry 10 percent. Separate current supported practice from emerging or speculative ideas, and state the evidence needed before a concept can guide production decisions. NIST SSDF is a high-level reference, not the complete syllabus.

## Applied learning and worked examples

### Architect controls through the delivery system
The accessible v1.1 syllabus's weighted areas remain the existing map; it distinguishes practical application from recollection. Start with the threat and compliance requirements, system boundaries, data classification, environment separation and authority. Use short-lived/scoped identities for CI and deployment, controlled artifact registries, review and policy gates. Build once and promote an immutable artifact when feasible, verifying integrity and relevant environment policy. Design trust boundaries between build workers, repositories, artifact storage and deployment targets. Avoid equating an enterprise product purchase with a functioning control.

### Instrument risk and delivery evidence
Compare security coverage, validated findings, remediation time, change failure and quality, without incentivizing suppression of alerts. A fictional scan inspects 300 candidate artifacts; 30 have verified blocking findings and 24 of those are repaired/reverified within the agreed 7-day window: 80% timely remediation for that cohort. That does not mean the remaining 270 artifacts are secure; coverage and limitations matter. Track artifact versions, pipeline runs, tests, evidence and exception owners. Distinguish SBOM from vulnerability analysis, signed provenance from policy compliance, and configuration checks from effective runtime behavior. Use authorized change approval and expiry for exceptions.

### Secure infrastructure and continuous learning
IaC plans and policy checks surface intended changes before apply; compare actual deployment and runtime signals to intended controls. Secrets belong in controlled stores, not logs/artifact metadata; revoke and rotate exposed credentials via authorized incident process. Review permissions, network paths, dependency pinning, patch decisions and controls on shared build resources. A release gate flags a policy finding: verify baseline and artifact, scope affected environment, determine risk decision/approval or repair, test both positive and negative authorized cases, and record deployment acceptance. Investigate post-release failures with telemetry and evidence; learn through small bounded experiments, improve reusable controls, and record follow-ups and safeguards. AI assistance can propose a change but cannot replace verification, scope and approval. No actual credentials, attack exercises or production modifications.

## Applied practice

Use synthetic or fictional data. State a goal and constraints, describe a baseline, propose one bounded change, define an outcome measure, and name a review or rollback condition.

> **Related item:** [NIST SP 800-218 Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final) adds context for selected topics. It does not define PeopleCert exam scope.

> **About related items:** A related item supplies useful context and does not expand the public objective map.

## Readiness check

**Scenario:** A dependency finding appears late in a release pipeline. Trace the decision across architecture, infrastructure, pipeline and outcome observation.

Write down the system boundary, assumptions, owner, evidence needed and a safe next action. Then compare with this original reasoning checkpoint.

**Answer checkpoint:** Identify affected artifact and exposure, map owners and evidence at each boundary, use risk-based containment and a recorded exception if needed, and verify the deployed outcome. The public v1.1 syllabus weights outcomes at 15%; it does not specify a universal tool or response. The public outline does not establish hidden objective details or weighting beyond explicitly printed syllabus percentages. Do not infer them.

## Scenario checks and exam distinctions

Original scenarios, not actual exam items; calculations are fictional.

### Knowledge checks

1. Why separate build and deploy identities?
2. What makes an immutable promoted artifact helpful?
3. 24 of 30 blocking artifacts remediated in window: rate?
4. Can 270 artifacts without blocking findings be considered secure?
5. What distinguishes IaC pre-apply checks and runtime compliance?
6. Where should secrets appear?
7. A policy check blocks a release. What is a valid response?
8. An AI assistant suggests disabling a gate. What is the correct decision?

### Answer checkpoints

1. Limit privileges and separate responsibilities/trust boundaries; verify exact needed scope.
2. Consistent identity from validated build to deployment; verify integrity and environment policy.
3. 80% of the specified verified-finding cohort.
4. No; tests have coverage and false-negative limitations.
5. Desired configuration/plan versus actual deployed state and effective controls.
6. In approved controlled storage and authorized runtime access, not public logs or build artifacts.
7. Investigate evidence and impact; remediate or use authorized scoped expiring exception, then verify acceptance.
8. Assess risk and evidence, keep authorization with accountable owner; do not silently bypass policy.

## Key terms and phrases

| Term | Context |
|---|---|
| Trust boundary | Boundary where identity, privileges or control assumptions change. |
| Immutable artifact | Versioned artifact unchanged during promotion. |
| Attestation | Verifiable statement about provenance or evidence. |
| Short-lived identity | Access credential with bounded lifetime/scope. |
| Policy gate | Enforced rule at defined decision point. |
| Runtime evidence | Observed effective system behavior. |
| Remediation cohort | Defined population/time period for fixing findings. |
| Continuous compliance | Ongoing control validation and evidence, not one pass. |
| basics (10%) | The syllabus assigns basics 10 percent. |
| metrics (12.5%) | Metrics carry 12.5 percent. |
| architecture and planning (12.5%) | Architecture and planning carry 12.5 percent. |
| infrastructure (12.5%) | Infrastructure carries 12.5 percent. |
| pipeline (12.5%) | Pipeline carries 12.5 percent. |
| observing outcomes (15%) | Observing outcomes carries 15 percent. |
| Third-Way applications (15%) | Practical Third-Way applications carry 15 percent. |
| future (10%) | Future topics carry 10 percent. |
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

- [PeopleCert credential page](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/devsecops-practitioner-v11-4090) — official identity and current public information. **About 20–40 minutes** to review page and outline.
- [PeopleCert public blueprint](https://www.peoplecert.jp/doc/DOI_DSO_PRT_Syllabus_EN_v1_1.pdf) — scope reference. **About 20–40 minutes** to read and annotate.
- [Supplementary reference](https://csrc.nist.gov/pubs/sp/800/218/final) — free, supplemental context. **About 1–2 hours** for relevant sections, depending on prior knowledge.
- [PeopleCert DevSecOps Practitioner course description](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/-/media/a880103c327848609fa3befcb7f84a64.ashx) — official course outline covering foundations, metrics, architecture, infrastructure, pipelines, observability and experimentation. The public page does not state runtime or confirm full mapping to the v1.1 blueprint. **About 30–45 minutes** to review the outline (library estimate; not course runtime).
- [Global Knowledge DevSecOps Practitioner](https://authoring.globalknowledge.com/en-gb/courses/devops/devops_tools/devsop/p) — named instructor-led course with an exam route; foundational DevSecOps background is recommended. Schedule, access and current edition depend on provider enrollment. **About 30–45 minutes** to review the public outline (library estimate; excludes course and exam).

Paid Learning Resource Kit access and accredited course availability and pricing vary by region; no universal study duration is asserted.
