---
exam_code: GSEC
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/security-essentials-gsec
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# GSEC GIAC Security Essentials Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

This map follows the 26 outcome headings and focuses on defensive controls, governance and incident review. Practical exam tasks are outside these paper exercises. [Access and preparation notes](../docs/references/giac.md)

**Preparation** — Check attempt approval and activation in your GIAC account.

**VERIFY CURRENT.** One proctored exam, 106 questions, four hours, 72% passing score on the listing. Includes CyberLive. GIAC says to confirm the format and passing mark for your individual attempt. The listed completion window runs 120 days from activation. [Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. For published weights see the [Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Access Control & Password Management](#domain-1) | — | 1 |
| [Container and MacOS Security](#domain-2) | — | 1 |
| [Cryptography](#domain-3) | — | 1 |
| [Cryptography Application](#domain-4) | — | 1 |
| [Data Loss Prevention and Mobile Device Security](#domain-5) | — | 1 |
| [Defense in Depth](#domain-6) | — | 1 |
| [Defensible Network Architecture](#domain-7) | — | 1 |
| [Endpoint Security](#domain-8) | — | 1 |
| [Enforcing Windows Security Policy](#domain-9) | — | 1 |
| [Incident Handling & Response](#domain-10) | — | 1 |
| [Linux Fundamentals](#domain-11) | — | 1 |
| [Linux Security and Hardening](#domain-12) | — | 1 |
| [Log Management & SIEM](#domain-13) | — | 1 |
| [Malicious Code & Exploit Mitigation](#domain-14) | — | 1 |
| [Network Security Devices](#domain-15) | — | 1 |
| [Networking & Protocols](#domain-16) | — | 1 |
| [Security Frameworks and CIS Controls](#domain-17) | — | 1 |
| [Virtualization, Cloud Security, and AI Essentials](#domain-18) | — | 1 |
| [Vulnerability Scanning and Penetration Testing](#domain-19) | — | 1 |
| [Web Communication Security](#domain-20) | — | 1 |
| [Windows Access Controls](#domain-21) | — | 1 |
| [Windows as a Service](#domain-22) | — | 1 |
| [Windows Automation, Auditing, and Forensics](#domain-23) | — | 1 |
| [Windows Security Infrastructure](#domain-24) | — | 1 |
| [Windows Services and Microsoft Cloud](#domain-25) | — | 1 |
| [Wireless Network Security](#domain-26) | — | 1 |

## Access Control & Password Management {#domain-1}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 1 · Account assurance {#practice-1}

Authentication checks an identity claim. Authorization limits what an accepted identity may do. Review account ownership and scope separately from the strength of a sign-in method. [NIST SP 800-63B-4 — Authenticator and Verifier Requirements](https://pages.nist.gov/800-63-4/sp800-63b/authenticators/)

**Try it** — Build a paper checklist for account status, active access grants and recovery contacts.

## Container and MacOS Security {#domain-2}

The Kubernetes guidance covers container workloads only. **Unconfirmed — validation needed.** Confirm the macOS baseline separately with the approved device management profile for the target release.

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 2 · Container and host controls {#practice-2}

A workload policy constrains a container. A managed Mac also needs its own host security baseline. Track host updates, disk protection and workload permissions as separate checks. [Kubernetes 1.35 pss documentation source](https://raw.githubusercontent.com/kubernetes/website/release-1.35/content/en/docs/concepts/security/pod-security-standards.md)

**Try it** — Create two columns for a fictional Mac and a container workload. Put each evidence item in the correct column.

## Cryptography {#domain-3}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 3 · Protection goals {#practice-3}

Confidentiality protects content from disclosure. Integrity addresses unauthorized change. Origin assurance helps establish who supplied the data. Specify the required outcomes before selecting an approved managed protection service. [cryptography Fernet](https://cryptography.io/en/latest/fernet/)

**Try it** — Write separate acceptance criteria for privacy, origin and integrity of a fictional report.

## Cryptography Application {#domain-4}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 4 · Recovery responsibility {#practice-4}

Protection at rest depends on continued authorized access to the required keys and recovery material. Assign an owner and a documented recovery process before broad rollout. [Windows Device Encryption](https://support.microsoft.com/en-us/windows/security/encryption/device-encryption-in-windows)

**Try it** — Diagram who owns the media, who authorizes recovery and where recoverability is verified.

## Data Loss Prevention and Mobile Device Security {#domain-5}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 5 · Managed mobile data {#practice-5}

Application policies can constrain how organizational information moves between applications on a device. Decide which destinations are approved and verify scope for each platform and account type. [Microsoft Intune app protection policies](https://learn.microsoft.com/en-us/intune/intune-service/apps/app-protection-policy)

**Try it** — Classify fictional destinations as corporate, personal or unverified and state the intended handling rule.

## Defense in Depth {#domain-6}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 6 · Independent safeguards {#practice-6}

Preventive, detective and recovery controls cover different stages of a failure. Identify common dependencies when two controls appear to provide independent protection. [The 18 CIS Critical Security Controls](https://www.cisecurity.org/controls/cis-controls-list)

**Try it** — Draw both data paths and choose a separate source of health evidence.

## Defensible Network Architecture {#domain-7}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 7 · Trust boundaries {#practice-7}

A boundary separates resources with different access requirements. Network location alone need not confer trust. List each permitted interaction and its authorization condition before accepting a network design. [NIST Zero Trust Architecture](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf)

**Try it** — Draw a matrix of user roles, approved services and required checks for a mock department.

## Endpoint Security {#domain-8}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 8 · Endpoint coverage {#practice-8}

A device inventory defines the denominator for endpoint protection coverage. Use recent reporting status and policy compliance alongside installation counts. [The 18 CIS Critical Security Controls](https://www.cisecurity.org/controls/cis-controls-list)

**Try it** — Calculate enrollment and confirmed health against the same inventory.

## Enforcing Windows Security Policy {#domain-9}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 9 · Windows policy application {#practice-9}

Group Policy settings depend on the objects in scope and the resulting combination of applicable policies. Check the effective setting on the intended user or computer before declaring success. [Group Policy overview for Windows Server](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview)

**Try it** — Compare the intended organizational unit, assignment conditions and effective policy report for two mock computers.

## Incident Handling & Response {#domain-10}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 10 · Incident decisions {#practice-10}

Incident response coordinates impact assessment, containment, recovery and improvement with business owners. Preserve time-stamped observations and identify who can approve disruptive actions. [NIST SP800-61r3 full publication](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf)

**Try it** — Build a five-event timeline and label confirmed facts separately from inferences.

## Linux Fundamentals {#domain-11}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 11 · Linux file access {#practice-11}

File permissions distinguish owner, group and other users. Access to a path also depends on its parent directories. Check the effective identity and path permissions before changing access. [Managing file system permissions in Red Hat Enterprise Linux 9](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/configuring_basic_system_settings/managing-file-system-permissions_configuring-basic-system-settings)

**Try it** — Sketch a directory and file. Mark the permissions needed to traverse the directory and read the file.

## Linux Security and Hardening {#domain-12}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 12 · Linux configuration baselines {#practice-12}

A hardened system keeps necessary services available while reducing unneeded software, broad permissions and stale configurations. Track deviations with a business reason, owner and expiration. [The 18 CIS Critical Security Controls](https://www.cisecurity.org/controls/cis-controls-list)

**Try it** — Review a sample list of services against documented roles and label each required, obsolete or uncertain.

## Log Management & SIEM {#domain-13}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 13 · Log quality {#practice-13}

A security information and event management system combines records from different sources. Correlation depends on timestamps and reliable identifiers. Measure arrival delay independently from event time. [What is Microsoft Sentinel?](https://learn.microsoft.com/en-us/azure/sentinel/overview)

**Try it** — Compute the delay and place both times in an incident worksheet.

## Malicious Code & Exploit Mitigation {#domain-14}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 14 · Preventive maintenance {#practice-14}

Software maintenance, application controls and endpoint monitoring provide complementary protection against malicious code. Prioritize supported software, timely fixes and verified policy coverage. [The 18 CIS Critical Security Controls](https://www.cisecurity.org/controls/cis-controls-list)

**Try it** — Compare the intended settings with a fictional inventory of device versions and last check-in dates.

## Network Security Devices {#domain-15}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 15 · Policy enforcement points {#practice-15}

A network rule has a defined direction, scope and action. Several enforcement points may govern a single service request. Document the intended path and identify the owner of each decision. [Security Policy Rules](https://docs.paloaltonetworks.com/network-security/security-policy/administration/security-rules)

**Try it** — Draw a client, network control and service. Mark each independent authorization decision.

## Networking & Protocols {#domain-16}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 16 · Network dependencies {#practice-16}

Name resolution, transport connectivity and application responses are distinct stages of a network interaction. Use evidence from the earliest failed stage before drawing conclusions about later ones. [SANS SEC401 Security Essentials](https://www.sans.org/cyber-security-courses/security-essentials)

**Try it** — Label a synthetic timeline with name lookup, connection and application response times.

## Security Frameworks and CIS Controls {#domain-17}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 17 · Control accountability {#practice-17}

A risk framework describes intended outcomes. A control catalog gives more concrete safeguards for achieving them. Map an outcome to an owner, an implementation and measurable evidence. [The 18 CIS Critical Security Controls](https://www.cisecurity.org/controls/cis-controls-list)

**Try it** — Choose an inventory goal and record its population, reporting cycle and exception owner.

## Virtualization, Cloud Security, and AI Essentials {#domain-18}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 18 · Cloud and AI ownership {#practice-18}

A service provider and customer share operational duties. The boundary changes with the service model. Assign responsibility for guest updates, account access, AI input classification and output review separately. [Shared responsibility in the cloud](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility)

**Try it** — Draw an ownership table for infrastructure, customer data, user permissions and review of generated content.

## Vulnerability Scanning and Penetration Testing {#domain-19}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 19 · Assessment governance {#practice-19}

An assessment report is evidence for a defined scope and date. A completed assessment does not itself close a risk. Require written authorization, review boundaries, ownership and a method for confirming remediation. [The 18 CIS Critical Security Controls](https://www.cisecurity.org/controls/cis-controls-list)

**Try it** — Create a scope and exception register for a fictional assessment with no system access.

## Web Communication Security {#domain-20}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 20 · Web transport assurance {#practice-20}

Transport Layer Security protects traffic between endpoints. It cannot determine whether the business content in a response is accurate. Check service identity and certificate lifecycle separately from application authorization. [MDN Transport Layer Security](https://developer.mozilla.org/en-US/docs/Web/Security/Transport_Layer_Security)

**Try it** — Separate the connection checks from the application checks in a mock service report.

## Windows Access Controls {#domain-21}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 21 · Windows authorization {#practice-21}

Windows compares the requesting identity and relevant group memberships with the permissions on a protected object. Review inherited permissions and group assignments together when explaining access. [Windows access management and control](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/access-control)

**Try it** — Build a diagram showing a folder, an inherited grant and a group-based grant.

## Windows as a Service {#domain-22}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 22 · Update rollout {#practice-22}

Windows hotpatching is one implementation example. Confirm eligibility for the operating system and edition. A staged update allows a small group to provide evidence about compatibility before wider deployment. Document support dates, readiness criteria and a stop condition for each deployment group. [Windows hotpatch updates](https://learn.microsoft.com/en-us/windows/deployment/windows-autopatch/manage/windows-autopatch-hotpatch-updates)

**Try it** — Divide a mock fleet by hardware and business application and compare each group with the pilot.

## Windows Automation, Auditing, and Forensics {#domain-23}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 23 · Audit evidence handling {#practice-23}

Automated collection should preserve original context, including source, timestamps and the method used to produce a report. Separate original evidence from derived summaries and document any transformations. [NIST IR8387 digital evidence preservation](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8387.pdf)

**Try it** — Label a fictional evidence log with source host, time standard, collector and custody record.

## Windows Security Infrastructure {#domain-24}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 24 · Identity infrastructure {#practice-24}

A sign-in establishes an identity context. Individual resources apply permissions to that context. Trace which identity provider, group and resource each access decision depends on. [Windows access management and control](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/access-control)

**Try it** — Trace a fictional request from account authentication to the folder permission decision.

## Windows Services and Microsoft Cloud {#domain-25}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 25 · Service identities {#practice-25}

An application identity lets software request access independently of the person who installed it. Give a service an accountable owner, narrowly scoped permissions and a renewal plan. [Apps & service principals in Microsoft Entra ID - Microsoft identity platform / Microsoft Learn](https://learn.microsoft.com/en-us/entra/identity-platform/app-objects-and-service-principals)

**Try it** — Inventory the business owner, runtime identity, granted resources and renewal responsibility for the integration.

## Wireless Network Security {#domain-26}

[Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec)

### 26 · Wireless governance {#practice-26}

A wireless network extends access to devices within radio range. Guest and managed devices often have different permitted destinations. Define allowed services and verify the policy assigned to each device class. [NIST SP 800-153 Wireless LAN Security](https://csrc.nist.gov/pubs/sp/800/153/final)

**Try it** — Create a paper matrix of guest and managed-device access to public and internal resources.

## Hands-on lab

An inventory lists 200 laptops. The reporting dashboard shows 190 records, including five duplicate rows and two devices outside the inventory.

Calculate unique in-scope observations and identify what the numbers establish about protection. Prepare a short evidence request for the service owner.

**Expected reasoning** — There are 183 unique in-scope observations if the exclusions are disjoint. Reconcile the missing 17 with last-seen dates and assignment records. Matching an inventory entry alone does not prove the device is compliant.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — A departing worker loses a password but retains group membership. Is access retirement complete?
2. [Practice 2](#practice-2) — A container passes its policy check. What remains unknown about its host?
3. [Practice 3](#practice-3) — A file is encrypted. What else must the recipient verify before relying on its instructions?
4. [Practice 4](#practice-4) — A protected disk has a current backup. Why could a restore still fail?
5. [Practice 5](#practice-5) — An employee can view a report. Does this grant permission to share it with a personal app?
6. [Practice 6](#practice-6) — Two monitoring products rely on the same event feed. What happens if the feed stops?
7. [Practice 7](#practice-7) — A reporting app moves onto a private segment. Should every internal user now reach it?
8. [Practice 8](#practice-8) — Of 120 in-scope devices, 114 are enrolled and 108 of those have recent healthy reports. What is confirmed coverage?
9. [Practice 9](#practice-9) — A setting exists in a policy object but the expected computer does not show it. Where should review begin?
10. [Practice 10](#practice-10) — A service returns to normal. Is there enough evidence to close the incident?
11. [Practice 11](#practice-11) — A user has read permission on a file but cannot reach it. What related condition matters?
12. [Practice 12](#practice-12) — A temporary exception remains after a migration. Should it become part of the baseline?
13. [Practice 13](#practice-13) — A record arrives at 10:20 for activity at 10:02. Which time belongs in the activity timeline?
14. [Practice 14](#practice-14) — A fleet has a prevention policy but no current compliance report. What can be claimed?
15. [Practice 15](#practice-15) — One firewall allows a transaction. Does this prove the application will accept it?
16. [Practice 16](#practice-16) — A name resolves but a user receives no application response. Which stages are still unverified?
17. [Practice 17](#practice-17) — A spreadsheet names a safeguard but its evidence date is blank. Is it verified?
18. [Practice 18](#practice-18) — An organization switches from virtual machines to a managed AI service. Which duties remain local?
19. [Practice 19](#practice-19) — A report shows zero findings but excludes two critical services. How should it be reported?
20. [Practice 20](#practice-20) — A trusted web connection returns another department’s invoice. Which control requires review?
21. [Practice 21](#practice-21) — A direct grant was removed but a user retains access. What could explain that?
22. [Practice 22](#practice-22) — The pilot succeeds on laptops but includes no shared workstations. Can it support a fleet-wide conclusion?
23. [Practice 23](#practice-23) — A report displays local times but omits the source time zone. What is uncertain?
24. [Practice 24](#practice-24) — A user signs in successfully but cannot open a shared folder. Is sign-in broken?
25. [Practice 25](#practice-25) — A departing engineer owns a cloud integration. What must be checked before the account is closed?
26. [Practice 26](#practice-26) — A guest can join the network. Does that prove guest isolation works?

## Answers and reasoning

1. No. Verify removal through the approved lifecycle process and record outstanding grants.
2. The result does not establish host patch status or device protection. Obtain separate device-management evidence.
3. Require evidence of authentic origin and integrity. A confidentiality statement alone does not answer those questions.
4. A readable backup may still need managed recovery material. Check authorized recovery readiness without exposing the material.
5. Viewing and sharing are separate permissions. Check the applicable app policy and record any unsupported destination.
6. Both may lose visibility together. Monitor feed freshness independently and preserve a separate recovery path.
7. No. Restrict access by the intended identity, device requirements and resource policy.
8. Enrollment is 95%. Confirmed health is 90%. Investigate the six enrolled devices without confirmed recent health separately from the six unenrolled devices.
9. Verify membership, applicable links and filtering first. A configured object alone cannot demonstrate enforcement.
10. Confirm affected scope, recovery criteria and remaining risk. Assign follow-up work before formal closure.
11. Directory search permission and applicable access controls can still prevent access. Review the path before granting more rights.
12. Reassess the need with its owner. Retire obsolete exceptions through controlled change and verify dependent services.
13. Use 10:02 for activity after checking clock accuracy. The 18-minute lag matters when judging alert timeliness.
14. Only the intended policy is known. Obtain current compliance and protection status before claiming effective coverage.
15. No. Other network controls and the service itself can still deny the transaction. Compare their recorded decisions.
16. Name resolution succeeded. Transport, service availability and application processing still require evidence.
17. No. Record an observation date, scope and result before declaring the safeguard effective.
18. Confirm the contract. Customer decisions about permitted data, access grants and use of generated results still need accountable owners.
19. Limit the conclusion to the assessed assets and period. Assign the gaps for approved follow-up before making a wider assurance claim.
20. Escalate the application authorization and data exposure issue. A protected connection can carry an incorrect response.
21. The inherited or group-based path may remain. Verify effective permissions against the intended role.
22. The missing configurations remain untested. Include representatives or explicitly document the residual risk.
23. Cross-host ordering may be unreliable. Recover the time basis from preserved records before combining the timelines.
24. Authentication may have succeeded. Check group membership and effective resource permissions before treating it as a sign-in failure.
25. Confirm the integration uses its intended service identity and transfer operational ownership. Resolve personal account dependencies through an approved change.
26. Association confirms connectivity only. Isolation requires evidence that the assigned access policy limits internal reachability as intended.

## Readiness checklist

- [ ] [Access Control & Password Management](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Container and MacOS Security](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Cryptography](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Cryptography Application](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Data Loss Prevention and Mobile Device Security](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Defense in Depth](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Defensible Network Architecture](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Endpoint Security](#domain-8) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Enforcing Windows Security Policy](#domain-9) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Incident Handling & Response](#domain-10) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Linux Fundamentals](#domain-11) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Linux Security and Hardening](#domain-12) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Log Management & SIEM](#domain-13) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Malicious Code & Exploit Mitigation](#domain-14) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Network Security Devices](#domain-15) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Networking & Protocols](#domain-16) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Security Frameworks and CIS Controls](#domain-17) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Virtualization, Cloud Security, and AI Essentials](#domain-18) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Vulnerability Scanning and Penetration Testing](#domain-19) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Web Communication Security](#domain-20) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Windows Access Controls](#domain-21) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Windows as a Service](#domain-22) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Windows Automation, Auditing, and Forensics](#domain-23) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Windows Security Infrastructure](#domain-24) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Windows Services and Microsoft Cloud](#domain-25) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Wireless Network Security](#domain-26) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning in context |
|---|---|
| [Account assurance](#practice-1) | Authentication checks an identity claim. |
| [Container and host controls](#practice-2) | A workload policy constrains a container. |
| [Protection goals](#practice-3) | Confidentiality protects content from disclosure. |
| [Recovery responsibility](#practice-4) | Protection at rest depends on continued authorized access to the required keys and recovery material. |
| [Managed mobile data](#practice-5) | Application policies can constrain how organizational information moves between applications on a device. |
| [Independent safeguards](#practice-6) | Preventive, detective and recovery controls cover different stages of a failure. |
| [Trust boundaries](#practice-7) | A boundary separates resources with different access requirements. |
| [Endpoint coverage](#practice-8) | A device inventory defines the denominator for endpoint protection coverage. |
| [Windows policy application](#practice-9) | Group Policy settings depend on the objects in scope and the resulting combination of applicable policies. |
| [Incident decisions](#practice-10) | Incident response coordinates impact assessment, containment, recovery and improvement with business owners. |
| [Linux file access](#practice-11) | File permissions distinguish owner, group and other users. |
| [Linux configuration baselines](#practice-12) | A hardened system keeps necessary services available while reducing unneeded software, broad permissions and stale configurations. |
| [Log quality](#practice-13) | A security information and event management system combines records from different sources. |
| [Preventive maintenance](#practice-14) | Software maintenance, application controls and endpoint monitoring provide complementary protection against malicious code. |
| [Policy enforcement points](#practice-15) | A network rule has a defined direction, scope and action. |
| [Network dependencies](#practice-16) | Name resolution, transport connectivity and application responses are distinct stages of a network interaction. |
| [Control accountability](#practice-17) | A risk framework describes intended outcomes. |
| [Cloud and AI ownership](#practice-18) | A service provider and customer share operational duties. |
| [Assessment governance](#practice-19) | An assessment report is evidence for a defined scope and date. |
| [Web transport assurance](#practice-20) | Transport Layer Security protects traffic between endpoints. |
| [Windows authorization](#practice-21) | Windows compares the requesting identity and relevant group memberships with the permissions on a protected object. |
| [Update rollout](#practice-22) | A staged update allows a small group to provide evidence about compatibility before wider deployment. |
| [Audit evidence handling](#practice-23) | Automated collection should preserve original context, including source, timestamps and the method used to produce a report. |
| [Identity infrastructure](#practice-24) | A sign-in establishes an identity context. |
| [Service identities](#practice-25) | An application identity lets software request access independently of the person who installed it. |
| [Wireless governance](#practice-26) | A wireless network extends access to devices within radio range. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official GSEC scope](https://www.giac.org/certifications/security-essentials-gsec) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [SANS SEC401 Security Essentials](https://www.sans.org/cyber-security-courses/security-essentials) | Public outline. Paid training. Select an endpoint control and explain which defensive layer it supports. Specify what an administrator would check to confirm it is active. The full course goes beyond this defensive exercise. Confirm current delivery options before enrolling. | 6 instructor-led days or 46 self-paced hours (provider) |
| [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework) | Public NIST resources. Map a risk management outcome to an accountable role, an administrative control and a record that demonstrates its operation. Framework outcomes provide context. They do not establish a product configuration or exam weighting. | About 60–120 minutes for selected reading and a paper exercise (library estimate) |
