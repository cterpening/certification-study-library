---
exam_code: GDSA
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/defensible-security-architecture-gdsa
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GDSA GIAC Defensible Security Architect Certification Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC credential page](https://www.giac.org/certifications/defensible-security-architecture-gdsa) defines the published scope. GIAC is authoritative for the candidate-specific attempt. Scope and public information were checked December 23, 2026. Scenarios are original practice, not recalled exam items.

The public page lists 75 questions, 2 hours; 63% for versions released on/after 2019-08-03. **VERIFY CURRENT:** GIAC says the candidate account controls the exact attempt version, format and passing threshold. Check it before scheduling. No formal prerequisite was stated in the public page reviewed; training is preparation, not the GIAC exam.

> **About related items:** Supporting concepts are useful learning context. They do not add objectives beyond the public GIAC outline.

## Objective map

Weights were not present in the public objective information reviewed; no percentages are inferred. GIAC notes that the candidate account is authoritative for the exact attempt version and exam details.

| Public objective cluster | Evidence to learn |
|---|---|
| [Architecture foundations and threat model](#architecture-foundations-and-threat-model) | Write assets, trust boundaries, actors, dependencies and business constraints before selecting controls. … |
| [Network, IPv6 and encrypted traffic](#network-ipv6-and-encrypted-traffic) | Trace permitted paths and inspection limits. Account for dual-stack behavior, encrypted protocols and vis… |
| [Cloud and identity architecture](#cloud-and-identity-architecture) | Treat cloud control planes, workloads and identity providers as related but separate trust surfaces. Use … |
| [Data discovery and data-centric defense](#data-discovery-and-data-centric-defense) | Locate sensitive data, movement and custodians. Choose controls based on data use, exposure and recovery … |
| [Visibility and layered controls](#visibility-and-layered-controls) | Combine preventive controls, monitoring and recovery evidence. No single product, reference architecture … |

## Architecture foundations and threat model {#architecture-foundations-and-threat-model}

[Official objective source](https://www.giac.org/certifications/defensible-security-architecture-gdsa)

Write assets, trust boundaries, actors, dependencies and business constraints before selecting controls. Identify what the design is intended to prevent, detect and recover from.

**Try it** — Use the scenario evidence to explain one decision in this area, name an alternative explanation, and say what additional evidence would change your conclusion.

**Failure check** — State a limit of the evidence and avoid turning a course exercise or tool example into an issuer requirement.

## Network, IPv6 and encrypted traffic {#network-ipv6-and-encrypted-traffic}

[Official objective source](https://www.giac.org/certifications/defensible-security-architecture-gdsa)

Trace permitted paths and inspection limits. Account for dual-stack behavior, encrypted protocols and visibility choices without assuming that decryption is always appropriate.

**Try it** — Use the scenario evidence to explain one decision in this area, name an alternative explanation, and say what additional evidence would change your conclusion.

**Failure check** — State a limit of the evidence and avoid turning a course exercise or tool example into an issuer requirement.

## Cloud and identity architecture {#cloud-and-identity-architecture}

[Official objective source](https://www.giac.org/certifications/defensible-security-architecture-gdsa)

Treat cloud control planes, workloads and identity providers as related but separate trust surfaces. Use least privilege, strong ownership and evidence across transitions.

**Try it** — Use the scenario evidence to explain one decision in this area, name an alternative explanation, and say what additional evidence would change your conclusion.

**Failure check** — State a limit of the evidence and avoid turning a course exercise or tool example into an issuer requirement.

## Data discovery and data-centric defense {#data-discovery-and-data-centric-defense}

[Official objective source](https://www.giac.org/certifications/defensible-security-architecture-gdsa)

Locate sensitive data, movement and custodians. Choose controls based on data use, exposure and recovery needs, and document false-positive and business-continuity costs.

**Try it** — Use the scenario evidence to explain one decision in this area, name an alternative explanation, and say what additional evidence would change your conclusion.

**Failure check** — State a limit of the evidence and avoid turning a course exercise or tool example into an issuer requirement.

## Visibility and layered controls {#visibility-and-layered-controls}

[Official objective source](https://www.giac.org/certifications/defensible-security-architecture-gdsa)

Combine preventive controls, monitoring and recovery evidence. No single product, reference architecture or Zero Trust label guarantees an effective defense.

**Try it** — Use the scenario evidence to explain one decision in this area, name an alternative explanation, and say what additional evidence would change your conclusion.

**Failure check** — State a limit of the evidence and avoid turning a course exercise or tool example into an issuer requirement.

## Hands-on lab

Design a fictional hybrid analytics service that handles regulated records. Draw trust boundaries, identify data movement and propose prevention, detection and recovery evidence. Include one tradeoff and a validation owner.

**Practice boundary:** This is an original tabletop or authorized lab exercise. No GIAC exam, account, customer environment or live security operation was accessed. Use synthetic or explicitly authorized data.

## Knowledge checks

1. What evidence would you need to support a conclusion about architecture foundations and threat model?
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

- [ ] I can explain **Architecture foundations and threat model** using an original scenario, evidence limit and safe next step.
- [ ] I can explain **Network, IPv6 and encrypted traffic** using an original scenario, evidence limit and safe next step.
- [ ] I can explain **Cloud and identity architecture** using an original scenario, evidence limit and safe next step.
- [ ] I can explain **Data discovery and data-centric defense** using an original scenario, evidence limit and safe next step.
- [ ] I can explain **Visibility and layered controls** using an original scenario, evidence limit and safe next step.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| [Architecture foundations and threat model](#architecture-foundations-and-threat-model) | A public objective cluster; use the issuer page for exact scope. |
| [Network, IPv6 and encrypted traffic](#network-ipv6-and-encrypted-traffic) | A public objective cluster; use the issuer page for exact scope. |
| [Cloud and identity architecture](#cloud-and-identity-architecture) | A public objective cluster; use the issuer page for exact scope. |
| [Data discovery and data-centric defense](#data-discovery-and-data-centric-defense) | A public objective cluster; use the issuer page for exact scope. |
| [Visibility and layered controls](#visibility-and-layered-controls) | A public objective cluster; use the issuer page for exact scope. |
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
| [GIAC GDSA official page](https://www.giac.org/certifications/defensible-security-architecture-gdsa) | Public issuer page; attempt-specific details may require a GIAC account. | about 20–40 minutes to mark objectives and current attempt details (library estimate). |
| [SEC530: Defensible Security Architecture and Engineering](https://www.sans.org/cyber-security-courses/defensible-security-architecture-and-engineering) | SANS paid course; preparation resource. Published delivery estimate: 36 self-paced hours or six instructor-led days; 24 labs. Course completion does not award the GIAC credential. | 36 self-paced hours or six instructor-led days; 24 labs. |
| [GIAC exam attempt guidance](https://exams.giac.org/pages/attempts) | Public guidance; use the account for your exact exam version and contract. | about 15–25 minutes to review the current attempt information (library estimate). |

No paid course, exam, candidate account, customer data, product or lab was accessed for this guide.
