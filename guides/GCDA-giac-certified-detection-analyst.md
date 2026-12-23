---
exam_code: GCDA
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/certified-detection-analyst-gcda
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GCDA GIAC Certified Detection Analyst Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC credential page](https://www.giac.org/certifications/certified-detection-analyst-gcda) defines the published scope. GIAC is authoritative for the candidate-specific attempt. Scope and public information were checked December 23, 2026. Scenarios are original practice, not recalled exam items.

The public page lists 75 questions, 2 hours; 76% for versions released on/after 2026-04-27. **VERIFY CURRENT:** GIAC says the candidate account controls the exact attempt version, format and passing threshold. Check it before scheduling. No formal prerequisite was stated in the public page reviewed; training is preparation, not the GIAC exam.

> **About related items:** Supporting concepts are useful learning context. They do not add objectives beyond the public GIAC outline.

## Objective map

Weights were not present in the public objective information reviewed; no percentages are inferred. GIAC notes that the candidate account is authoritative for the exact attempt version and exam details.

| Public objective cluster | Evidence to learn |
|---|---|
| [SIEM foundations and collection](#siem-foundations-and-collection) | Trace an event from producer through transport, parsing, normalization and storage. Check freshness, dupl… |
| [Enrichment and network/endpoint analytics](#enrichment-and-network-endpoint-analytics) | Add context only when provenance and time alignment are clear. Compare endpoint and network observations … |
| [User and application baselines](#user-and-application-baselines) | Build a baseline for a defined population and period. Separate normal variation, a new application patter… |
| [Cloud logging and detection analytics](#cloud-logging-and-detection-analytics) | Map Azure/AWS sources to the behaviors they can observe; do not assume one service or log tier provides c… |
| [Postmortem and improvement](#postmortem-and-improvement) | Review the detection lifecycle after an incident: evidence, analytic logic, alert handling, missed signal… |

## SIEM foundations and collection {#siem-foundations-and-collection}

[Official objective source](https://www.giac.org/certifications/certified-detection-analyst-gcda)

Trace an event from producer through transport, parsing, normalization and storage. Check freshness, duplicates, field loss and retention before trusting an analytic.

**Try it** — Use the scenario evidence to explain one decision in this area, name an alternative explanation, and say what additional evidence would change your conclusion.

**Failure check** — State a limit of the evidence and avoid turning a course exercise or tool example into an issuer requirement.

## Enrichment and network/endpoint analytics {#enrichment-and-network-endpoint-analytics}

[Official objective source](https://www.giac.org/certifications/certified-detection-analyst-gcda)

Add context only when provenance and time alignment are clear. Compare endpoint and network observations and identify what each sensor could not see.

**Try it** — Use the scenario evidence to explain one decision in this area, name an alternative explanation, and say what additional evidence would change your conclusion.

**Failure check** — State a limit of the evidence and avoid turning a course exercise or tool example into an issuer requirement.

## User and application baselines {#user-and-application-baselines}

[Official objective source](https://www.giac.org/certifications/certified-detection-analyst-gcda)

Build a baseline for a defined population and period. Separate normal variation, a new application pattern and a meaningful risk signal before promoting an alert.

**Try it** — Use the scenario evidence to explain one decision in this area, name an alternative explanation, and say what additional evidence would change your conclusion.

**Failure check** — State a limit of the evidence and avoid turning a course exercise or tool example into an issuer requirement.

## Cloud logging and detection analytics {#cloud-logging-and-detection-analytics}

[Official objective source](https://www.giac.org/certifications/certified-detection-analyst-gcda)

Map Azure/AWS sources to the behaviors they can observe; do not assume one service or log tier provides complete coverage. Query syntax and licensing are product-specific.

**Try it** — Use the scenario evidence to explain one decision in this area, name an alternative explanation, and say what additional evidence would change your conclusion.

**Failure check** — State a limit of the evidence and avoid turning a course exercise or tool example into an issuer requirement.

## Postmortem and improvement {#postmortem-and-improvement}

[Official objective source](https://www.giac.org/certifications/certified-detection-analyst-gcda)

Review the detection lifecycle after an incident: evidence, analytic logic, alert handling, missed signals and control changes. Document a measurable follow-up.

**Try it** — Use the scenario evidence to explain one decision in this area, name an alternative explanation, and say what additional evidence would change your conclusion.

**Failure check** — State a limit of the evidence and avoid turning a course exercise or tool example into an issuer requirement.

## Hands-on lab

A fictional cloud account emits an unusual API event followed by an endpoint alert. Build a detection timeline, identify the data-source gaps, propose one testable analytic and define the post-incident measure.

**Practice boundary:** This is an original tabletop or authorized lab exercise. No GIAC exam, account, customer environment or live security operation was accessed. Use synthetic or explicitly authorized data.

## Knowledge checks

1. What evidence would you need to support a conclusion about siem foundations and collection?
2. Which plausible alternative explanation should you test before changing a control?
3. What scope, version or collection limit must be recorded?
4. Which action would be unsafe or unsupported without authorization?
5. How would you make the result reproducible for another analyst?

## Answers and reasoning

1. Record source, time, context and collection limits; separate observation from inference.
2. Choose an alternative that fits the same evidence and identify a discriminating observation.
3. Preserve date, environment, tool or data version, population and gaps.
4. Do not access restricted systems, data, credentials or services without explicit authorization.
5. Keep the original evidence, method, version, assumptions and decision trail so another authorized learner can repeat the reasoning.

## Readiness checklist

- [ ] I can explain **SIEM foundations and collection** using an original scenario, evidence limit and safe next step.
- [ ] I can explain **Enrichment and network/endpoint analytics** using an original scenario, evidence limit and safe next step.
- [ ] I can explain **User and application baselines** using an original scenario, evidence limit and safe next step.
- [ ] I can explain **Cloud logging and detection analytics** using an original scenario, evidence limit and safe next step.
- [ ] I can explain **Postmortem and improvement** using an original scenario, evidence limit and safe next step.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| [SIEM foundations and collection](#siem-foundations-and-collection) | A public objective cluster; use the issuer page for exact scope. |
| [Enrichment and network/endpoint analytics](#enrichment-and-network-endpoint-analytics) | A public objective cluster; use the issuer page for exact scope. |
| [User and application baselines](#user-and-application-baselines) | A public objective cluster; use the issuer page for exact scope. |
| [Cloud logging and detection analytics](#cloud-logging-and-detection-analytics) | A public objective cluster; use the issuer page for exact scope. |
| [Postmortem and improvement](#postmortem-and-improvement) | A public objective cluster; use the issuer page for exact scope. |
| [Evidence provenance](#hands-on-lab) | Record where an observation came from and how it was collected. |
| [Confidence](#answers-and-reasoning) | How strongly evidence supports a statement; do not confuse it with certainty. |
| [Collection gap](#objective-map) | A source, population or period that the available evidence does not cover. |
| [Baseline](#knowledge-checks) | A defined comparison population or period used to interpret change. |
| [Validation](#answers-and-reasoning) | A safe check that distinguishes competing explanations. |
| [Authorization](#hands-on-lab) | Explicit permission and scope for a security or intelligence activity. |
| [Version context](#places-to-learn) | The dated exam, tool, platform or document information used for a claim. |
| [Operational security](#objective-map) | Steps that reduce exposure of identity, sources, systems and collection activity. |
| [False positive](#knowledge-checks) | An alert or match that does not represent the condition it claims to signal. |
| [Reproducibility](#answers-and-reasoning) | Enough method and context for another authorized analyst to repeat a check. |

## Places to learn

This curated starting point is not a complete list. The SANS course is optional preparation and is not the certification exam; verify its current edition, price and access.

| Resource | Access | Estimated time |
|---|---|---|
| [GIAC GCDA official page](https://www.giac.org/certifications/certified-detection-analyst-gcda) | Public issuer page; attempt-specific details may require a GIAC account. | about 20–40 minutes to mark objectives and current attempt details (library estimate). |
| [SEC555: Detection Engineering and SIEM Analytics](https://www.sans.org/cyber-security-courses/detection-engineering-siem-analytics) | SANS paid course; preparation resource. Published delivery estimate: 30 self-paced hours or five instructor-led days; 18 labs. Course completion does not award the GIAC credential. | 30 self-paced hours or five instructor-led days; 18 labs. |
| [GIAC exam attempt guidance](https://exams.giac.org/pages/attempts) | Public guidance; use the account for your exact exam version and contract. | about 15–25 minutes to review the current attempt information (library estimate). |

No paid course, exam, candidate account, customer data, product or lab was accessed for this guide.
