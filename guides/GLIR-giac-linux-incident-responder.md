---
exam_code: GLIR
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/linux-incident-responder-glir
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GIAC Linux Incident Responder Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC page](https://www.giac.org/certifications/linux-incident-responder-glir) is authoritative for public scope. Candidate-specific details are controlled by GIAC. Checked 2026-12-23. All practice scenarios are original and are not recalled exam material.

Public clusters are mapped below without guessed weights. Verify format and current objectives for your GIAC attempt. Training is preparation; course completion does not grant the certification.

> **About related items:** Technical context helps apply the public objective and does not add issuer objectives.

## Objective map

| Public cluster | Practice focus |
|---|---|
| [Triage and system context](#triage-and-system-context) | Explain evidence, decision and limit in an original scenario. |
| [Evidence collection and filesystems](#evidence-collection-and-filesystems) | Explain evidence, decision and limit in an original scenario. |
| [Logs and timelines](#logs-and-timelines) | Explain evidence, decision and limit in an original scenario. |
| [Memory, devices and anti-forensics](#memory-devices-and-anti-forensics) | Explain evidence, decision and limit in an original scenario. |
| [Threat hunting and response](#threat-hunting-and-response) | Explain evidence, decision and limit in an original scenario. |

## Triage and system context {#triage-and-system-context}

[Official objective source](https://www.giac.org/certifications/linux-incident-responder-glir)

Linux evidence depends on distribution, kernel, init system, packages and configuration. Record build, boot state, timezone and collection method before comparing artifacts.

**Try it** — Create a triage worksheet for a synthetic Linux host and identify three facts required before interpreting a log.

**Failure check** — State what the evidence cannot show. Keep activity authorized, and do not turn course examples into issuer requirements.

## Evidence collection and filesystems {#evidence-collection-and-filesystems}

[Official objective source](https://www.giac.org/certifications/linux-incident-responder-glir)

Mount options and filesystem state can affect visibility and modification. Preserve source media and document read-only handling where appropriate; do not assume a copied path represents the full disk state.

**Try it** — Explain how you would compare a synthetic directory listing and mounted image while preserving provenance.

**Failure check** — State what the evidence cannot show. Keep activity authorized, and do not turn course examples into issuer requirements.

## Logs and timelines {#logs-and-timelines}

[Official objective source](https://www.giac.org/certifications/linux-incident-responder-glir)

Journal, audit, authentication and application logs have different producers, retention and time semantics. Normalize cautiously and retain original timestamps.

**Try it** — Merge synthetic auth and service logs, mark clock uncertainty and identify one source likely to have rotated.

**Failure check** — State what the evidence cannot show. Keep activity authorized, and do not turn course examples into issuer requirements.

## Memory, devices and anti-forensics {#memory-devices-and-anti-forensics}

[Official objective source](https://www.giac.org/certifications/linux-incident-responder-glir)

Memory and device artifacts vary by kernel, driver and collection tool. A missing artifact may reflect collection limits; signs of deletion do not alone establish intent.

**Try it** — Assess a hypothetical missing log and USB event, naming alternate explanations and the next safe check.

**Failure check** — State what the evidence cannot show. Keep activity authorized, and do not turn course examples into issuer requirements.

## Threat hunting and response {#threat-hunting-and-response}

[Official objective source](https://www.giac.org/certifications/linux-incident-responder-glir)

A hunt starts with a falsifiable behavior question and known telemetry. Isolate only within authority and preserve evidence needed for later review.

**Try it** — Write a Linux hunt hypothesis with expected process, network and auth observations plus a stop condition.

**Failure check** — State what the evidence cannot show. Keep activity authorized, and do not turn course examples into issuer requirements.

## Hands-on lab

Use only an isolated synthetic lab or a system you are explicitly authorized to assess. Define scope, versions and stop conditions; preserve evidence; separate observations from inference; and identify one alternative explanation. No live exam, customer environment, candidate account or paid lab was accessed for this guide.

## Knowledge checks

1. What observation most directly supports the claim?
2. What alternative explanation also fits?
3. What system, version or time range was not observed?
4. Which safe, authorized check could distinguish the explanations?
5. How would you state confidence and limitations?

## Answers and reasoning

1. Name the contextualized source, time and method.
2. Identify a plausible competing cause and what evidence would distinguish it.
3. State a concrete coverage gap.
4. Choose a low-risk check within explicit authority.
5. Separate observations, inference, confidence and unresolved issues.

## Readiness checklist
- [ ] I can explain **Triage and system context** using an original scenario, boundary and safe next step.
- [ ] I can explain **Evidence collection and filesystems** using an original scenario, boundary and safe next step.
- [ ] I can explain **Logs and timelines** using an original scenario, boundary and safe next step.
- [ ] I can explain **Memory, devices and anti-forensics** using an original scenario, boundary and safe next step.
- [ ] I can explain **Threat hunting and response** using an original scenario, boundary and safe next step.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Triage and system context](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [Evidence collection and filesystems](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [Logs and timelines](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [Memory, devices and anti-forensics](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [Threat hunting and response](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [Evidence provenance](#objective-map) | Where an observation came from and how it was collected. |
| [Confidence](#objective-map) | How strongly evidence supports a statement, distinct from source reliability. |
| [Collection gap](#objective-map) | A source, population, time period or version not observed. |
| [Baseline](#objective-map) | A defined comparison environment or period. |
| [Validation](#objective-map) | A safe check distinguishing competing explanations. |
| [Authorization](#objective-map) | Explicit permission and scope for testing or investigation. |
| [Version context](#objective-map) | The date and release of platform, tool or document used. |
| [Reproducibility](#objective-map) | Enough method and context for another authorized learner to repeat reasoning. |
| [False positive](#objective-map) | A result that does not represent the condition it claims. |
| [Retention](#objective-map) | How long a source keeps records. |
| [Time normalization](#objective-map) | Converting timestamps while preserving originals and timezone. |
| [Chain of custody](#objective-map) | Record of evidence handling and transfer. |
| [Integrity check](#objective-map) | Whether data changed after a reference point; not proof of completeness. |
| [Alternative hypothesis](#objective-map) | Another plausible explanation for current evidence. |
| [Telemetry coverage](#objective-map) | Systems, fields, events and periods actually collected. |
| [Observation](#objective-map) | A recorded event or artifact, separate from interpretation. |
| [Inference](#objective-map) | An explanation drawn from observations. |
| [Source independence](#objective-map) | Whether accounts rely on separate evidence. |
| [Artifact](#objective-map) | A trace that can answer a question subject to context and limits. |
| [Triage](#objective-map) | A bounded rapid assessment used to choose next steps. |
| [Preservation](#objective-map) | Protecting evidence and recording method and context. |
| [Indicator](#objective-map) | A time-sensitive observable, not proof of actor identity. |
| [Attribution](#objective-map) | An assessment of responsibility with alternatives and confidence. |
| [Pivot](#objective-map) | A move from one evidence point to related data for a testable question. |
| [Scope boundary](#objective-map) | The systems, data and actions included in authorized work. |
| [Threat model](#objective-map) | A structured view of assets, trust boundaries and plausible threats. |
| [Mitigation](#objective-map) | A control that reduces a stated risk under specified conditions. |
| [Attack surface](#objective-map) | The reachable components and interfaces that may be exposed. |
| [Lab isolation](#objective-map) | A boundary preventing test activity or data from affecting other systems. |
| [Rollback](#objective-map) | A planned return to known state after a test. |
| [Reporting audience](#objective-map) | The decision maker and context for a finding. |
| [Method record](#objective-map) | Steps and settings used to produce evidence. |
| [Confidence level](#objective-map) | A calibrated expression of uncertainty. |
| [Coverage limit](#objective-map) | The population, time or source not observed. |

## Places to learn

This curated starting point is not a complete list. Check current course access, price and version with the provider. SANS training is optional preparation and does not establish GIAC exam eligibility.

| Resource | Access | Estimated time |
|---|---|---|
| [GIAC GLIR credential page](https://www.giac.org/certifications/linux-incident-responder-glir) | Public issuer page; exact attempt terms may require account access. | about 20–40 minutes to record scope and current attempt questions (library estimate). |
| [FOR577: Linux Incident Response and Threat Hunting](https://www.sans.org/cyber-security-courses/linux-threat-hunting-incident-response) | Paid preparation; not proof of full exam coverage. | about 1–2 hours to review public course scope; confirm delivery duration/access on current page. |
| [Linux kernel documentation](https://docs.kernel.org/) | Public technical/standards reference, supplemental to exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [Linux man-pages](https://man7.org/linux/man-pages/) | Public technical/standards reference, supplemental to exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [NIST SP 800-86](https://csrc.nist.gov/pubs/sp/800/86/final) | Public technical/standards reference, supplemental to exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [GIAC Certification Attempts guidance](https://exams.giac.org/pages/attempts) | Public guidance; verify exact attempt in account. | about 10–20 minutes (library estimate). |

## Review limitations

Tool behavior, platform artifacts, standards and course details can change. Follow current first-party documentation and record versions. No product or lab execution is claimed. This guide remains review-required pending detailed objective and claim review.
