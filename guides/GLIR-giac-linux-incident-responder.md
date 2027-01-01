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

**Public scope recheck (December 31, 2026; VERIFY CURRENT):** [Official GIAC credential](https://www.giac.org/certifications/linux-incident-responder-glir) — The re-opened current public page shows a Practitioner credential with a CyberLive label, 82 questions, three hours and a 66% minimum for versions on or after May 17, 2025. Detailed outcome statements and a registration link are visible; an actual candidate attempt was not accessed. Candidate-specific terms, booking, and exact unseen tasks remain issuer-controlled. No exam weightings inferred.

## Objective map

The current issuer outcome list covers foundational Linux structure and filesystems, triage and evidence collection, storage artifacts and memory/device profiling, operating-system/application event logs, timestamp and deletion analysis, timeline interpretation, threat hunting and incident-response workflows. The five study clusters below combine related themes; they are not a full step-by-step lab manual or a separate official weighting scheme.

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

## Evidence collection and filesystems {#evidence-collection-and-filesystems}

[Official objective source](https://www.giac.org/certifications/linux-incident-responder-glir)

Mount options and filesystem state can affect visibility and modification. Preserve source media and document read-only handling where appropriate; do not assume a copied path represents the full disk state.

**Try it** — Explain how you would compare a synthetic directory listing and mounted image while preserving provenance.

## Logs and timelines {#logs-and-timelines}

[Official objective source](https://www.giac.org/certifications/linux-incident-responder-glir)

Journal, audit, authentication and application logs have different producers, retention and time semantics. Normalize cautiously and retain original timestamps.

**Try it** — Merge synthetic auth and service logs, mark clock uncertainty and identify one source likely to have rotated.

## Memory, devices and anti-forensics {#memory-devices-and-anti-forensics}

[Official objective source](https://www.giac.org/certifications/linux-incident-responder-glir)

Memory and device artifacts vary by kernel, driver and collection tool. A missing artifact may reflect collection limits; signs of deletion do not alone establish intent.

**Try it** — Assess a hypothetical missing log and USB event, naming alternate explanations and the next safe check.

## Threat hunting and response {#threat-hunting-and-response}

[Official objective source](https://www.giac.org/certifications/linux-incident-responder-glir)

A hunt starts with a falsifiable behavior question and known telemetry. Isolate only within authority and preserve evidence needed for later review.

**Try it** — Write a Linux hunt hypothesis with expected process, network and auth observations plus a stop condition.

## Hands-on lab

Use only an isolated synthetic lab or a system you are explicitly authorized to assess. Define scope, versions and stop conditions; preserve evidence; separate observations from inference; and identify one alternative explanation. No live exam, customer environment, candidate account or paid lab was accessed for this guide.

## Applied learning — original tabletop

A fictional company runs a Linux application host in two environments. A service manager log reports a restart at 13:00 UTC, an application audit file reports configuration reload at 13:02, and an identity record associates a service-account session with an approved deployment. Local logs cover only the last 24 hours, and the central collector has an unexplained two-minute gap. Separate facts (service changed state, account context, observed event window) from an intrusive-action hypothesis. Compare approved deployment records and independent logs, record host distribution/build, configured logging and clock origin, then choose a risk-based incident action with the service owner. The exercise uses a provided fictional timeline, never live commands or account testing.

These are original, synthetic learning exercises. No actual exam material, paid courseware or live environment accessed.

## Scenario checks and exam distinctions

1. A service restart occurs during a deployment window. Does that establish either malicious compromise or benign operation?

    **Answer:** Neither. Correlate owner-approved deployment records, application/host telemetry, account role and timestamps before drawing a conclusion.

2. The local log retained only a day but incident reporting began a week later. How should a responder describe a negative finding?

    **Answer:** Limit it to the available period and known collection policy. Ask whether central retention can fill the gap; do not claim there was no earlier event.

3. A responder sees different timestamps for a file and a service event. What context changes their interpretation?

    **Answer:** Source meaning, time zone, clock synchronization, filesystem behavior and collection time; preserve originals and normalize intentionally instead of assuming both indicate execution.

4. A centrally collected event is available, but the host's local log is not. Are the two sources interchangeable?

    **Answer:** No. The central record may have distinct filters, processing or retention. Note source lineage, missing fields and the precise coverage.

5. A Linux distribution upgrade changes service and log behavior. What does the analyst need to record?

    **Answer:** Current OS/build, configuration, package and relevant parser/software versions, and how the collection method was validated on that environment.

6. A memory report lacks expected results. Is lack of results sufficient proof that a process never existed?

    **Answer:** No. Collection timing, parsing support, OS/build compatibility and memory coverage can affect visibility; corroborate with other permitted evidence.

7. A log gap leads to suspicion that records were intentionally removed. Which alternative explanations matter?

    **Answer:** Rotation, retention, service interruption, configuration changes or collector failure can all create gaps; distinguish them through authorized records before assigning malicious intent.

8. When should a Linux incident finding move from investigation to recovery?

    **Answer:** Through incident-owner decisions supported by evidence, containment and remediation status, approved validation of restored functionality/integrity, and documented residual risk and monitoring.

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
