---
exam_code: GMOB
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/mobile-device-security-analyst-gmob
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GIAC Mobile Device Security Analyst Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC page](https://www.giac.org/certifications/mobile-device-security-analyst-gmob) is authoritative for public scope. Candidate-specific details are controlled by GIAC. Checked 2026-12-23. All practice scenarios are original and are not recalled exam material.

Public clusters are mapped below without guessed weights. Verify format and current objectives for your GIAC attempt. Training is preparation; course completion does not grant the certification.

> **About related items:** Technical context helps apply the public objective and does not add issuer objectives.

**Public scope recheck (December 31, 2026; VERIFY CURRENT):** [Official GIAC credential](https://www.giac.org/certifications/mobile-device-security-analyst-gmob) — 75 questions, two hours, 71% minimum (issuer marks versions on or after December 24, 2016). Candidate-specific terms, booking, and exact unseen tasks remain issuer-controlled. No exam weightings inferred.

## Objective map

| Public cluster | Practice focus |
|---|---|
| [Device and platform security](#device-and-platform-security) | Explain evidence, decision and limit in an original scenario. |
| [Application permissions and storage](#application-permissions-and-storage) | Explain evidence, decision and limit in an original scenario. |
| [App behavior and malware](#app-behavior-and-malware) | Explain evidence, decision and limit in an original scenario. |
| [Reverse engineering and resilience](#reverse-engineering-and-resilience) | Explain evidence, decision and limit in an original scenario. |
| [Network and transport testing](#network-and-transport-testing) | Explain evidence, decision and limit in an original scenario. |

## Device and platform security {#device-and-platform-security}

[Official objective source](https://www.giac.org/certifications/mobile-device-security-analyst-gmob)

Mobile controls vary by device, OS release, boot state, MDM and vendor support. Distinguish platform security claims from app-level observations.

**Try it** — Compare synthetic iOS/Android device facts and list which tests depend on OS or management state.

## Application permissions and storage {#application-permissions-and-storage}

[Official objective source](https://www.giac.org/certifications/mobile-device-security-analyst-gmob)

Permissions, local storage, backups and key handling depend on platform APIs and app design. Use current platform docs; never inspect another person’s device or data without authority.

**Try it** — Review a fictional permission/storage inventory and identify least-privilege concerns.

## App behavior and malware {#app-behavior-and-malware}

[Official objective source](https://www.giac.org/certifications/mobile-device-security-analyst-gmob)

Observe app behavior in an isolated emulator or authorized test device. A package name or detection result does not prove intent; preserve build, source and test conditions.

**Try it** — Write a safe test plan for a toy app with synthetic data and no production credentials.

## Reverse engineering and resilience {#reverse-engineering-and-resilience}

[Official objective source](https://www.giac.org/certifications/mobile-device-security-analyst-gmob)

Static and dynamic observations can reveal control flow and protections, but obfuscation and platform updates affect results. State tool/device versions and avoid claims of universal bypass.

**Try it** — Compare two synthetic app manifests and describe what additional evidence would be needed for a security conclusion.

## Network and transport testing {#network-and-transport-testing}

[Official objective source](https://www.giac.org/certifications/mobile-device-security-analyst-gmob)

Traffic inspection depends on test proxy configuration, certificate trust and app protections. Do not intercept third-party traffic or claim that a lab trust certificate defeats production TLS guarantees.

**Try it** — Design a local app test using test credentials and a controlled proxy; include privacy and reset steps.

## Hands-on lab

Use only an isolated synthetic lab or a system you are explicitly authorized to assess. Define scope, versions and stop conditions; preserve evidence; separate observations from inference; and identify one alternative explanation. No live exam, customer environment, candidate account or paid lab was accessed for this guide.

## Applied learning — original tabletop

A fictional clinic receives a report that an enrolled and managed mobile device was lost. The device inventory marks it encrypted and requires a screen-lock policy, but the last compliance check was seven days ago. The security team should verify assignment, last-management contact, platform policy and owner-approved response steps, preserve relevant device-management and identity records, and distinguish enabled controls from demonstrated protection at loss. The same clinic's fictional app inventory flags unnecessary contact access for a scheduling app; assess against clearly defined data needs and permission boundaries. Do not attempt access, interception, unlocking, or wiping a real device.

These are original, synthetic learning exercises. No actual exam material, paid courseware or live environment accessed.

## Scenario checks and exam distinctions

1. An application requests contacts although its stated function is appointment scheduling with fictional IDs. What is the review concern?

    **Answer:** Permission scope may exceed business need. Review the data-flow/design and owner-approved application requirements and recommend least-privilege permissions.

2. An enrolled phone was lost; its compliance report is one week old. Can encryption and lock policy be assumed effective at loss?

    **Answer:** They are recorded expected controls, not a current observation. Check permitted recent compliance/management evidence and follow the established lost-device decision process.

3. An Android app and an iOS app advertise the same function. Are their storage and permission models identical?

    **Answer:** No. Platform versions, entitlements/permissions, sandbox and application configuration vary; review actual platform documentation and application needs.

4. A scan flags a suspicious application name. What should determine whether it becomes a malware incident?

    **Answer:** Verified package and source identity, management/protection telemetry, expected behavior and authorized analysis records, rather than name similarity alone.

5. A fictional app claims encrypted network traffic. What should an assurance reviewer assess conceptually?

    **Answer:** Whether its actual design authenticates peers, uses supported transport protection and handles sensitive data according to approved standards; verify through authorized assurance evidence, not traffic interception.

6. A modified test device lacks a normal platform security feature. Why must it be described separately from production devices?

    **Answer:** Its security assumptions differ. Findings from modified or lab environments do not automatically generalize to normally managed supported devices.

7. What is the value of using MASVS during mobile app assessment?

    **Answer:** It provides a structured set of mobile security verification areas. Tie evidence to a specific control and current standard, record applicability and limitations.

8. A failed device compliance check and an unrelated app warning occur the same day. Does timing alone prove a common cause?

    **Answer:** No. Compare actual affected assets/accounts, timestamps and trustworthy sources; maintain separate investigation hypotheses if evidence does not connect them.

## Readiness checklist
- [ ] I can explain **Device and platform security** using an original scenario, boundary and safe next step.
- [ ] I can explain **Application permissions and storage** using an original scenario, boundary and safe next step.
- [ ] I can explain **App behavior and malware** using an original scenario, boundary and safe next step.
- [ ] I can explain **Reverse engineering and resilience** using an original scenario, boundary and safe next step.
- [ ] I can explain **Network and transport testing** using an original scenario, boundary and safe next step.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Device and platform security](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [Application permissions and storage](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [App behavior and malware](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [Reverse engineering and resilience](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [Network and transport testing](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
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
| [GIAC GMOB credential page](https://www.giac.org/certifications/mobile-device-security-analyst-gmob) | Public issuer page; exact attempt terms may require account access. | about 20–40 minutes to record scope and current attempt questions (library estimate). |
| [SEC575: iOS and Android Application Security Analysis and Penetration Testing](https://www.sans.org/cyber-security-courses/ios-android-application-security-analysis-penetration-testing) | Paid preparation; not proof of full exam coverage. | about 1–2 hours to review public course scope; confirm delivery duration/access on current page. |
| [Android Security](https://source.android.com/docs/security) | Public technical/standards reference, supplemental to exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [Android app security](https://developer.android.com/privacy-and-security/security-best-practices) | Public technical/standards reference, supplemental to exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [Apple Platform Security](https://support.apple.com/guide/security/welcome/web) | Public technical/standards reference, supplemental to exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [OWASP MASVS](https://mas.owasp.org/MASVS/) | Public technical/standards reference, supplemental to exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [OWASP MASTG](https://mas.owasp.org/MASTG/) | Public technical/standards reference, supplemental to exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [GIAC Certification Attempts guidance](https://exams.giac.org/pages/attempts) | Public guidance; verify exact attempt in account. | about 10–20 minutes (library estimate). |

## Review limitations

Tool behavior, platform artifacts, standards and course details can change. Follow current first-party documentation and record versions. No product or lab execution is claimed. This guide remains review-required pending detailed objective and claim review.
