---
exam_code: GAWN
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/assessing-auditing-wireless-networks-gawn
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GIAC Assessing and Auditing Wireless Networks Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC page](https://www.giac.org/certifications/assessing-auditing-wireless-networks-gawn) is authoritative for public scope. Candidate-specific details are controlled by GIAC. Checked 2026-12-23. All practice scenarios are original and are not recalled exam material.

Public clusters are mapped below without guessed weights. Verify format and current objectives for your GIAC attempt. Training is preparation; course completion does not grant the certification.

> **About related items:** Technical context helps apply the public objective and does not add issuer objectives.

**Public scope recheck (December 31, 2026; VERIFY CURRENT):** [Official GIAC credential](https://www.giac.org/certifications/assessing-auditing-wireless-networks-gawn) — 75 questions, two hours, 70% minimum (issuer marks exam versions on or after August 14, 2013). Candidate-specific terms, booking, and exact unseen tasks remain issuer-controlled. No exam weightings inferred.

## Objective map

| Public cluster | Practice focus |
|---|---|
| [Wireless scope and RF safety](#wireless-scope-and-rf-safety) | Explain evidence, decision and limit in an original scenario. |
| [802.11 security and collection](#802-11-security-and-collection) | Explain evidence, decision and limit in an original scenario. |
| [Bluetooth and personal-area systems](#bluetooth-and-personal-area-systems) | Explain evidence, decision and limit in an original scenario. |
| [RFID/NFC and SDR](#rfid-nfc-and-sdr) | Explain evidence, decision and limit in an original scenario. |
| [Rogue infrastructure and client risk](#rogue-infrastructure-and-client-risk) | Explain evidence, decision and limit in an original scenario. |
| [Audit findings and remediation](#audit-findings-and-remediation) | Explain evidence, decision and limit in an original scenario. |

## Wireless scope and RF safety {#wireless-scope-and-rf-safety}

[Official objective source](https://www.giac.org/certifications/assessing-auditing-wireless-networks-gawn)

Wireless assessments can affect nearby users and safety-critical systems. Obtain written authority, define frequency/area limits and stop conditions; local law and RF rules apply.

**Try it** — Write a fictional controlled test plan with a shielded/isolated test setting and explicit exclusions.

## 802.11 security and collection {#802-11-security-and-collection}

[Official objective source](https://www.giac.org/certifications/assessing-auditing-wireless-networks-gawn)

Wi-Fi security depends on protocol generation, client behavior, configuration and capture position. A capture does not establish that a key is weak or a client is vulnerable.

**Try it** — Compare synthetic network settings and identify which current standards documentation would settle each question.

## Bluetooth and personal-area systems {#bluetooth-and-personal-area-systems}

[Official objective source](https://www.giac.org/certifications/assessing-auditing-wireless-networks-gawn)

Bluetooth profiles, pairing and device behavior vary by version and implementation. Test only owned lab devices; avoid collecting third-party identifiers.

**Try it** — Create a paper threat model for a fictional paired accessory, focusing on trust, data and update boundaries.

## RFID/NFC and SDR {#rfid-nfc-and-sdr}

[Official objective source](https://www.giac.org/certifications/assessing-auditing-wireless-networks-gawn)

RFID/NFC and software-defined radio cover different protocols and regulatory constraints. Hardware support and regional bands vary; course examples are not universally applicable.

**Try it** — Inventory fictional lab hardware, frequency/legal limits and safe test boundaries without transmitting.

## Rogue infrastructure and client risk {#rogue-infrastructure-and-client-risk}

[Official objective source](https://www.giac.org/certifications/assessing-auditing-wireless-networks-gawn)

Rogue access-point and client attack concepts belong in a controlled RF environment. A visible SSID or captured handshake alone does not prove compromise.

**Try it** — Design a detection tabletop using synthetic wireless logs and identify evidence needed before declaring an incident.

## Audit findings and remediation {#audit-findings-and-remediation}

[Official objective source](https://www.giac.org/certifications/assessing-auditing-wireless-networks-gawn)

Report configuration, collection vantage, client impact, evidence and retest criteria. Keep device identifiers and personal data minimized.

**Try it** — Write a fictional wireless audit finding with a safe retest and privacy-preserving evidence plan.

## Hands-on lab

Use only an isolated synthetic lab or a system you are explicitly authorized to assess. Define scope, versions and stop conditions; preserve evidence; separate observations from inference; and identify one alternative explanation. No live exam, customer environment, candidate account or paid lab was accessed for this guide.

## Applied learning — original tabletop

A fictional library discovers an unregistered access-point identity in its wireless monitoring report. The approved inventory lists two corporate APs and one guest AP. The alert resembles the guest's network name; device identity, switch topology, collection location and owner are not yet confirmed. A monitoring observation proves only what was observed, not an unauthorized device or successful client compromise. Compare the report with the managed inventory and permitted switch/management records, avoid capturing unrelated personal data, and ask the network owner to reconcile the asset. A controlled audit report should describe observed identity, time, collection boundary, missing evidence, potential consequence, owner and approved remediation/retest criteria. Do not transmit or interfere with radio traffic.

These are original, synthetic learning exercises. No actual exam material, paid courseware or live environment accessed.

## Scenario checks and exam distinctions

1. A similar network name appears beside the library's legitimate guest wireless network. Can the name alone establish impersonation?

    **Answer:** No. The name is a label that different APs may share. Review authorized inventory and owner-confirmed device identity with scoped monitoring records before making an incident finding.

2. An audit is approved for a particular room; the radio report includes devices outside it. What is the appropriate next action?

    **Answer:** Limit collection to approved boundaries, minimize or discard unrelated identifiers according to policy, and confirm scope with the owner before continuing.

3. A legacy wireless encryption mode appears in configuration export. Why is the finding useful even without demonstrating access?

    **Answer:** Weak or deprecated protection is a configuration risk. Document the exact mode and affected approved asset, compare it with the organization's current baseline and vendor guidance, and recommend a supported replacement and safe retest.

4. A portable accessory is paired to a shared workstation. Which controls should its owner review?

    **Answer:** The device pairing policy, permitted accessory roles, authorization to access data, software updates, and procedures for removing unexpected or retired pairings.

5. A project uses access badges and nearby mobile contactless payments. Why not treat them as one identical technology?

    **Answer:** RFID, NFC, operating frequency, application protocols, security mechanisms and regional restrictions differ. Inventory actual devices and approved documentation before determining risk.

6. Indoor radio coverage drops during a busy period. What prevents over-attributing the cause to a security attack?

    **Answer:** Capacity, interference, physical obstruction, client roaming and equipment faults are plausible alternatives. Compare owner-authorized telemetry, time and location; escalate without interference or unauthorized testing.

7. An external guest asks if they can test a hotspot using the organization's name. Does resemblance grant permission?

    **Answer:** No. The actual infrastructure and network owner must authorize assessment; avoid interacting with an unverified or out-of-scope system.

8. What makes an audit retest meaningful after a wireless policy update?

    **Answer:** A documented expected configuration, the exact authorized asset and firmware context, a bounded non-disruptive observation method, and evidence that the defined risk has been reduced.

## Readiness checklist
- [ ] I can explain **Wireless scope and RF safety** using an original scenario, boundary and safe next step.
- [ ] I can explain **802.11 security and collection** using an original scenario, boundary and safe next step.
- [ ] I can explain **Bluetooth and personal-area systems** using an original scenario, boundary and safe next step.
- [ ] I can explain **RFID/NFC and SDR** using an original scenario, boundary and safe next step.
- [ ] I can explain **Rogue infrastructure and client risk** using an original scenario, boundary and safe next step.
- [ ] I can explain **Audit findings and remediation** using an original scenario, boundary and safe next step.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Wireless scope and RF safety](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [802.11 security and collection](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [Bluetooth and personal-area systems](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [RFID/NFC and SDR](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [Rogue infrastructure and client risk](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
| [Audit findings and remediation](#objective-map) | A public scope cluster; the GIAC page remains authoritative. |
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
| [GIAC GAWN credential page](https://www.giac.org/certifications/assessing-auditing-wireless-networks-gawn) | Public issuer page; exact attempt terms may require account access. | about 20–40 minutes to record scope and current attempt questions (library estimate). |
| [SEC617: Wireless Penetration Testing and Ethical Hacking](https://www.sans.org/cyber-security-courses/wireless-penetration-testing-ethical-hacking) | Paid preparation; not proof of full exam coverage. | about 1–2 hours to review public course scope; confirm delivery duration/access on current page. |
| [Wi-Fi Alliance Security](https://www.wi-fi.org/discover-wi-fi/security) | Public technical/standards reference, supplemental to exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [IEEE 802.11 Working Group](https://www.ieee802.org/11/) | Public technical/standards reference, supplemental to exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [Bluetooth specifications](https://www.bluetooth.com/specifications/specs/) | Public technical/standards reference, supplemental to exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [NIST SP 800-153](https://csrc.nist.gov/pubs/sp/800/153/final) | Public technical/standards reference, supplemental to exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [GIAC Certification Attempts guidance](https://exams.giac.org/pages/attempts) | Public guidance; verify exact attempt in account. | about 10–20 minutes (library estimate). |

## Review limitations

Tool behavior, platform artifacts, standards and course details can change. Follow current first-party documentation and record versions. No product or lab execution is claimed. This guide remains review-required pending detailed objective and claim review.
