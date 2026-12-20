---
exam_code: NSE-6-SECURE-NETWORKING
vendor_id: fortinet
official_blueprint: https://training.fortinet.com/local/staticpage/view.php?page=nse_6_secure_networking
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: source-validated
last_verified: 2026-10-28
upcoming_change_status: scheduled
upcoming_change_checked: 2026-10-28
---

# Fortinet NSE 6 in Secure Networking Study Guide

> **Independent AI-assisted resource — SOURCES + PUBLIC REQUIREMENTS CHECKED; HUMAN REVIEW PENDING.** The certification page, current detailed exam pages, announced-exam placeholders, documentation, and policy links were rechecked October 28, 2026.

**Current baseline:** This is a certification pathway, not one composite exam. Hold an active **NSE 4 FortiOS** certification and pass **one** current proctored Secure Networking exam within two years: FortiManager Administrator, FortiNAC Administrator or FortiAnalyzer Administrator. The certification is active for two years from the date the most recent certification requirement is completed.<br>
**Exam contract:** Each option has its own version, duration, question count, language, and blueprint. FortiManager currently lists 70 minutes, 30–40 questions, FortiManager 7.6.1/FortiOS 7.6; FortiNAC-F lists 60 minutes, 30–35 questions, FortiNAC-F 7.6/FortiOS 7.6. FortiAnalyzer Administrator lists 35–40 questions in 65 minutes, in English, on FortiAnalyzer 7.6 and FortiOS 7.6. Verify the selected version before booking.<br>
**December 20, 2026 — VERIFY CURRENT.** FortiAnalyzer 7.6 is available. The [FortiManager exam page](https://training.fortinet.com/local/staticpage/view.php?page=fortimanager_administrator_exam) lists 8.0 as Coming Soon alongside the available 7.6.1 form. Check your booked version. The Q4 FortiVoice forecast has no visible exam card on its linked page.<br>
**Integrity:** Use official sample questions only as a format/scope illustration. Reject recalled, leaked, “real,” or guaranteed-match questions.

> **September 17, 2026 contract check:** Current official exam and track pages were inspected; the exam times and prerequisite statements above reflect that check. Historical objective snapshots and full technical-review dates remain unchanged. See the [exam validation report](../docs/research/2026-09-17-exam-validation.md).

## How to use this guide

First confirm the credential path, then choose exactly one specialist lane. NSE 4 is not a decorative prerequisite: centralized management, access control, voice, and analytics all depend on sound FortiOS policy, routing, identity, logging, HA, and troubleshooting. Build a product-specific lab and produce configuration, runtime, failure, and rollback evidence.

This guide teaches the shared decision model and current option lanes. It does not merge four independent blueprints into fictional certification-level percentages.

> **About related items:** A `Related item:` callout adds architecture, security, operations, governance, or lifecycle context that helps in practice. It does not claim the added phrase appears on an official exam page.

## Certification and option map

| Requirement or option | Current state | Published scope |
|---|---|---|
| NSE 4 FortiOS | Required and must be active | FortiOS administration foundation |
| FortiManager Administrator | Detailed exam available | Administration 15–25%; Device manager 20–30%; Policy and objects 25–35%; Advanced configuration 10–20%; Troubleshooting 20–30% |
| FortiNAC Administrator | Detailed exam available | Concepts/initial configuration 10–20%; Deployment/provisioning 30–40%; Integration 15–25%; Visibility/monitoring 25–35% |
| FortiVoice Administrator | Announced, delivery unconfirmed | No visible exam contract or objectives on December 20 |
| FortiAnalyzer 7.6 Administrator | Available | Initial configuration 25–35%, device management 10–20%, logs and reports management 15–25%, administration 30–40% |

## 1. Understand the credential contract

The qualifying NSE 6 exam and NSE 4 must fall within the two-year window. Passing a specialist exam earns an exam badge, but the certification badge appears only when all pathway requirements are satisfied. Renewal also requires active NSE 4. A current-track NSE 6 exam, eligible online recertification assessment, Secure Networking NSE 7 achievement/renewal, or an NSE 8 practical exam under the stated conditions can extend an active credential; an expired credential requires the initial requirements again.

Fortinet states that failed proctored exams have a 15-day wait, passed exams cannot be retaken, and an exam already counted toward a certification cannot simply be reused to renew the same certification. Recheck live policy before acting.

**Related item: sequencing risk.** Track each exam date, credential expiry, version, badge, and renewal eligibility. Passing the specialist exam while NSE 4 is inactive can delay issuance, and a missed two-year window can invalidate an otherwise sound technical plan.

## 2. Shared secure-networking foundation

### Model control, management, and data planes

For every option, draw the management path, administrative identity, device trust, data path, telemetry path, update/licensing path, and failure boundaries. Central status is not proof of enforcement: validate the managed device, endpoint, switch, call path, or collector directly.

Use least-privilege administration, MFA/federation where supported, encrypted management, trusted time/DNS, protected backups, version-compatible integrations, and tested recovery. Define authoritative configuration and prevent two controllers or manual changes from silently fighting each other.

### Make change observable and reversible

Record requested intent, object/device scope, generated delta, validation result, install or enforcement status, runtime evidence, owner, window, and rollback. Test one known allow, deny, broken dependency, and recovery case. Do not treat a successful job submission as successful downstream application.

**Related item: configuration drift.** Compare desired, controller database, device running configuration, and runtime state. Those are separate truth surfaces and can diverge.

## 3. FortiManager Administrator lane

### Administration and ADOMs

Know FortiManager roles, administrative domains (ADOMs), device and normal operation modes, administrator profiles, external authentication, workspace modes, locking, revisions, backups, restore, migration, and ADOM upgrades. Choose ADOM boundaries for tenancy, version, administration, and blast radius—not merely because grouping looks convenient.

Explain API authentication, request method, response code, authorization scope, idempotency, pagination, error handling, and safe secret lifecycle. A 200 response can still return an empty or partial dataset; validate semantic outcome.

### Device manager and provisioning

Trace FortiGate registration over FGFM, authorization into the correct ADOM, import of device configuration, database comparison, template/model-device use, script execution, revision retrieval, and installation. For HA devices, identify cluster versus member identity and the effect of failover on management.

Before running a script across devices, constrain targets, account for model/version/context, lint commands, use a canary, capture output, stop on defined errors, and provide rollback. Scheduled execution shifts risk in time; it does not remove it.

### Policies, objects, and installations

Distinguish policy packages, installation targets, per-device mappings, dynamic objects, normalized interfaces, metadata variables, and global database assignments. Use policy checks and object-usage analysis, but investigate business ownership before deleting apparently unused objects.

Understand import versus install direction and the consequences of per-policy, device, or ADOM locking. Review the install preview, validation messages, scope, target version, and device response. Reconcile controller and device databases after failure.

### Advanced services and troubleshooting

Design FortiManager HA with quorum/failover, synchronization, management reachability, backups, and recovery tests. When it supplies FortiGuard services or caching, validate contracts, packages, update age, server override, reachability, and downstream distribution. Global policies need narrow assignment and ordering evidence. The [FortiManager 7.6 change log](https://docs.fortinet.com/document/fortimanager/7.6.0/new-features/4/change-log) records version-specific install-on behavior for IPsec templates and managed-device failover improvements; verify the target build and topology before using these as examples.

Troubleshoot from transport and FGFM through registration, ADOM/device database, import/install task, device response, revision, resources, filesystem/database integrity, and keepalive/recovery state. Preserve failed task and debug evidence before retrying.

**Related item: multi-tenant governance.** ADOM separation needs named owners, access reviews, cross-tenant change controls, shared-object governance, capacity allocation, evidence retention, and tested tenant exit.

## 4. FortiNAC Administrator lane

### Architecture, discovery, and isolation

Map FortiNAC-F components, manager/distributed topology, network devices, endpoint observations, groups, logical networks, enforcement points, and captive/isolation networks. Discovery creates evidence about a device; it does not establish identity or trust by itself.

**Version-specific identity example:** FortiNAC-F 7.6.3 documents options including native Entra ID authentication for RADIUS/portal flows and TEAP multiple inner authentication. Treat these as release-specific integration choices: confirm supported topology, identity-provider setup, and authentication method in the [FortiNAC-F 7.6.3 notes](https://docs.fortinet.com/document/fortinac-f/7.6.3/release-notes/590876/whats-new-in-fortinac-f-7-6-3) before testing. They are not extra FortiNAC exam objectives.

For each infrastructure device, validate supported model/firmware, credentials, SNMP/syslog/trap behavior, polling, VLAN/role controls, and a known event. Separate visibility-only deployment from active enforcement.

### Access control and security automation

Build user/host profiles and network access policies from authenticated identity, device classification, posture, location, time, and risk. Define the decision order and default behavior. Test known compliant, noncompliant, unknown, contractor, camera/card-reader, and spoofed cases.

Security rules can trigger quarantine or another response from an event. Require authenticated event sources, field normalization, deduplication, approval for disruptive actions, duration/expiry, evidence, and reversal. Validate firewall tags at both FortiNAC-F and FortiGate.

### HA, integrations, and visibility

Distinguish hot-standby from N+ designs, state synchronization, failover trigger, load distribution, capacity after loss, and management behavior. Test member, database, network, and enforcement-device failures separately.

For syslog/SNMP traps, MDM, FortiGate VPN, FortiNAC-F Manager, and Security Fabric integrations, verify identity mapping, transport trust, fields, time, scope, failure behavior, and stale-data cleanup. Device profiling combines fingerprints and observations; maintain confidence and exceptions for ambiguous devices.

Use host/device views, aging, database records, rogue/classification state, logs, reports, switch/router state, DHCP/ARP, RADIUS/authentication, VLAN/ACL/tag result, and endpoint tests to troubleshoot. Avoid broad production reclassification as a diagnostic shortcut.

**Related item: safety of enforcement.** In hospitals, factories, building systems, and physical access networks, quarantine can affect safety or availability. Use observation, simulation, canaries, bypass ownership, and emergency reversal.

## 5. FortiAnalyzer Administrator and the announced FortiVoice option

FortiAnalyzer candidates should use its four weighted domains above. In a practice environment, register a logging device in an administrative domain, verify log retention and quota, and check that a report uses the intended domain. The FortiVoice page still lists no public exam tasks. Its Q4 2026 forecast is a prompt to recheck the direct page.

For FortiVoice pre-study, review dial plans, trunks, extensions, media and signaling, availability, monitoring and call quality. For FortiAnalyzer, use its live task list to select exercises in administrator access, high availability, device registration, data retention, quotas, backups and reporting.

## Integrated scenarios

### Scenario 1: Govern 120 branches

Choose FortiManager. Design ADOMs, roles, templates, policy packages, dynamic mappings, HA management, global policies, revision/backup, canary install, failure halt, evidence, and rollback. Diagnose one device behind NAT whose import succeeds but policy install fails.

### Scenario 2: Control mixed campus endpoints

Choose FortiNAC-F. Model switches, wireless, VPN, staff, contractors, cameras, printers, and an unknown device. Define profiling confidence, logical networks, policy order, firewall tags, isolation, stale-record aging, HA, and emergency bypass. Test an incorrect MDM posture and spoofed fingerprint.

### Scenario 3: Select the pathway

An engineer administers FortiOS but spends most days on centralized change; another owns endpoint admission and device visibility. Compare role evidence, lab access, version, current availability, and downstream NSE 7 plans. Select one exam without assuming all options must be taken.

## Hands-on labs

Use only owned or explicitly authorized nonproduction environments. Record versions, entitlement limits, synthetic data, cleanup, and rollback.

1. **Credential plan:** build a dated NSE 4/NSE 6/renewal timeline with alert thresholds and alternate path.
2. **FortiManager topology:** draw management, FGFM, FortiGuard, logging, identity, backup, HA, and NAT paths; mark trust and failure boundaries.
3. **ADOM governance:** create a safe ADOM/role/workspace design; demonstrate allowed and denied administration, locking, revision, backup, and restore.
4. **Managed change:** register lab FortiGate, import, build template/policy change, preview, canary install, verify runtime, induce one failure, reconcile, and roll back.
5. **Script safety:** run a benign version-aware script against a canary and mixed target set; capture unsupported-command handling and rollback.
6. **FortiNAC discovery:** model a lab switch and synthetic endpoints; validate discovery, classification confidence, groups, aging, and reporting.
7. **Access enforcement:** implement staff, contractor, managed, IoT, unknown, and quarantine decisions; prove positive/negative results and emergency reversal.
8. **Automation/integration:** send a synthetic authenticated event, create a reversible response, verify firewall tag or VLAN effect, deduplicate, expire, and restore.
9. **HA reasoning:** test or tabletop controller/member/link/database loss and document capacity, state, management, enforcement, and recovery evidence.

## Original readiness checks

1. Is NSE 6 in Secure Networking a single exam?
2. Which prerequisite must remain active?
3. What starts the certification's two-year validity?
4. Which three Secure Networking options have published exam details as of November 23, 2026?
5. How should Coming-soon options be treated?
6. What four truth surfaces can diverge in central management?
7. What belongs in a safe managed-change record?
8. Why is a successful controller task insufficient?
9. What should define an ADOM boundary?
10. How do workspace modes and locks reduce collision?
11. What must an API integration prove beyond HTTP success?
12. What does FGFM support in this lane?
13. Why inspect import and install direction?
14. What makes a bulk script safe?
15. Which evidence supports policy installation?
16. Why investigate unused objects before deletion?
17. What must FortiManager HA testing include?
18. What proves FortiGuard distribution health?
19. How should an install failure be isolated?
20. What is the difference between discovery and trusted identity?
21. What distinguishes visibility from enforcement?
22. Which inputs can drive a network-access decision?
23. How should an unknown device be handled?
24. What makes automated quarantine safe?
25. What must a firewall-tag integration prove?
26. How do hot-standby and N+ differ conceptually?
27. Which evidence diagnoses an endpoint's access result?
28. Why maintain profiling confidence?
29. What makes stale identity dangerous?
30. Why are safety-sensitive networks special?
31. How should a candidate select an option exam?
32. What exam-content sources must be rejected?

## Answers and reasoning

1. No. It is NSE 4 plus one qualifying specialist exam within the stated window.
2. NSE 4 FortiOS; it is required for issuance and renewal.
3. The date the most recent certification requirement is completed.
4. FortiManager Administrator, FortiNAC Administrator and FortiAnalyzer Administrator.
5. Use names/availability notes only; wait for a detailed page before relying on objectives or contract.
6. Desired intent, FortiManager database, device running configuration, and runtime behavior.
7. Intent, scope, delta, approval/window, preview, target/version, result, runtime tests, failure evidence, owner, and rollback.
8. Submission/control-plane success does not prove device application or traffic outcome.
9. Tenancy, versions, administrative ownership, policy lifecycle, and blast radius.
10. They serialize or scope concurrent edits; the selected mode still needs ownership and stale-lock handling.
11. Authentication, least privilege, correct objects/data, pagination, errors, semantic result, audit, rate, and secret lifecycle.
12. FortiGate–FortiManager registration and management communication.
13. Import can overwrite manager-side intent; install changes the device. Direction mistakes can destroy the intended source of truth.
14. Exact targets, compatibility, linting, canary, bounded execution, output/error capture, stop rules, and rollback.
15. Reviewed preview, task logs, device response, database/revision comparison, runtime policy/session/log test, and rollback result.
16. References can be indirect or business-owned; deletion based only on a tool hint can cause outage.
17. Sync, election/failover, capacity, management path, jobs, database integrity, backups, and recovery.
18. Current contracts/packages, server reachability, cache/distribution state, downstream update age, and a known update.
19. Transport/FGFM, registration, ADOM/device database, validation, task, device response, revision, resources, and integrity.
20. Discovery is an observation; trust requires corroborated identity, posture, authorization, and freshness.
21. Visibility observes/classifies; enforcement actively changes access and therefore raises outage risk.
22. Identity, group, device classification/posture, location, network, time, and risk under an explicit precedence model.
23. Place it in a safe limited state, gather evidence, notify an owner, and avoid silently granting normal access.
24. Trusted normalized signal, narrow scope, deduplication, approval where needed, evidence, expiry, and reversible action.
25. Correct endpoint/identity mapping, tag value, transport, freshness, FortiGate receipt, intended policy match, and stale-tag removal.
26. Hot standby provides a passive peer; N+ supplies shared capacity/redundancy across multiple nodes. Validate actual product behavior.
27. Host record, identity/posture, rule match, endpoint classification, network-device/VLAN/ACL state, authentication, logs, and packet test.
28. Fingerprints are probabilistic and can collide or age; confidence and exceptions prevent unsafe classification.
29. A reused address or old session can bind current access to the wrong person or device.
30. Isolation can affect physical process, care, or safety, so simulation, canaries, bypass, and operational approval matter.
31. Match actual role, current exam availability/version, lab access, blueprint gaps, and intended NSE 7 track.
32. Recalled, leaked, stolen, “real,” guaranteed-match, or unauthorized question collections.

## Key terms and phrases
These terms span several electives. Use the linked sections to find the ones that apply to your chosen exam.

**Shared secure-networking foundation**

| Term or phrase | Meaning |
|---|---|
| [Control plane](#model-control-management-and-data-planes) | The part of a network system that determines how traffic should be forwarded. The data plane applies those decisions to packets. |
| [Federation](#model-control-management-and-data-planes) | An arrangement that lets one security domain rely on identity information issued by another, under agreed trust and validation rules. |
| [Least privilege](#model-control-management-and-data-planes) | Giving an identity only the permissions needed for its task, for as long as it needs them. |
| [Multifactor authentication (MFA)](#model-control-management-and-data-planes) | Authentication using factors from two or more categories. A password and a second password both use the same knowledge factor. |
| [Telemetry](#model-control-management-and-data-planes) | Logs, events and measurements supplied by managed systems. Customer attribution and collection health determine whether the records are usable. |
| [Rollback](#make-change-observable-and-reversible) | Returning a change to a known acceptable state when results do not meet defined conditions. A valid rollback also accounts for data changed in the meantime. |

**FortiManager Administrator lane**

| Term or phrase | Meaning |
|---|---|
| [Administrative domain (ADOM)](#administration-and-adoms) | A FortiManager boundary for managing a selected set of devices, policies and administrative permissions. |
| [Workspace lock](#administration-and-adoms) | A mechanism that reserves a configuration for an editor to prevent conflicting simultaneous changes. |
| [Authentication](#administration-and-adoms) | The check that establishes who a user or device is. Authorization determines what that identity may do next. |
| [Authorization](#administration-and-adoms) | Determining whether a given identity may perform a specific action on the particular resource requested. |
| [FortiManager](#administration-and-adoms) | A platform for centrally managing Fortinet device configurations and policy. A change staged in its database must reach the intended devices to affect traffic. |
| [Idempotence](#administration-and-adoms) | Making an operation safe to repeat without accumulating unintended effects. A retried request to create one case should still yield one case. |
| [Pagination](#administration-and-adoms) | Splitting a response into multiple pages. A consumer that stops after the first page can silently report an incomplete inventory. |
| [Tenant](#administration-and-adoms) | An administrative or customer boundary in a shared service. Data, identities, configurations and actions must stay within the intended tenant. |
| [Provisioning template](#device-manager-and-provisioning) | Reusable device settings populated with site-specific values when a device is brought under management. |
| [Failover](#device-manager-and-provisioning) | Transfer of service to another HA member after a failure. Some sessions may need to reconnect. |
| [FortiGate](#device-manager-and-provisioning) | The Fortinet firewall platform that applies routing, access policy and security inspection to traffic traversing its interfaces. |
| [Policy package](#policies-objects-and-installations) | A managed set of policies assigned to installation targets. Editing the package and installing it on a device are separate steps. |
| [Dynamic object](#policies-objects-and-installations) | An object whose concrete value is derived from device mapping or changing external information, depending on the feature in use. |
| [Installation target](#policies-objects-and-installations) | A device or group selected to receive a centrally managed configuration. The configured target and actually installed revision can differ. |
| [Metadata variable](#policies-objects-and-installations) | A named, site-specific value used by a shared template, such as a branch gateway address or interface identifier. |
| [Device database](#advanced-services-and-troubleshooting) | FortiManager’s stored representation of a managed device’s configuration. It can diverge from the running device after a local change. |
| [Filesystem](#advanced-services-and-troubleshooting) | The structures that organize files and directories on storage or expose a virtual hierarchy. A larger block device alone does not always enlarge its filesystem. |
| [Integrity](#advanced-services-and-troubleshooting) | Protection against unauthorized or improper modification or destruction, including the ability to identify that an expected state has changed. |

**FortiNAC Administrator lane**

| Term or phrase | Meaning |
|---|---|
| [Network access control (NAC)](#architecture-discovery-and-isolation) | A system that evaluates a device or user and directs the network to provide the appropriate level of access. |
| [Isolation network](#architecture-discovery-and-isolation) | A restricted network used to separate a device from ordinary resources while its status is assessed or corrected. |
| [Enforcement point](#architecture-discovery-and-isolation) | The switch, wireless controller or other component that actually applies the access decision. |
| [FortiNAC](#architecture-discovery-and-isolation) | A network access control platform that discovers and profiles devices and coordinates enforcement with network infrastructure. |
| [Identity provider (IdP)](#architecture-discovery-and-isolation) | The service that authenticates an identity and makes assertions or issues tokens that a relying service can validate. |
| [Remote Authentication Dial-In User Service (RADIUS)](#architecture-discovery-and-isolation) | A protocol used by network access equipment to consult a central authentication and authorization service and record accounting events. |
| [Simple Network Management Protocol (SNMP)](#architecture-discovery-and-isolation) | A protocol for reading management data and receiving notifications from network devices. How access and transport are secured depends on version and settings. |
| [Syslog](#architecture-discovery-and-isolation) | A mechanism for forwarding timestamped event messages to a collector. Receipt of one message does not show that every expected device is reporting. |
| [Virtual LAN (VLAN)](#architecture-discovery-and-isolation) | A logical Layer 2 broadcast domain. A frame moving between VLANs normally crosses a routing boundary. |
| [Deduplication](#access-control-and-security-automation) | Recognizing and handling repeated copies of the same observation or request so duplication does not inflate counts or repeat an action. |
| [Normalization](#access-control-and-security-automation) | Converting fields from different sources to a common representation so that the records can be compared. |
| [Quarantine](#access-control-and-security-automation) | A containment action that restricts a device’s connectivity while responders investigate or remediate it. |
| [Access control list (ACL)](#ha-integrations-and-visibility) | An ordered set of rules that matches traffic attributes and permits or denies traffic according to the platform’s evaluation rules. |
| [Address Resolution Protocol (ARP)](#ha-integrations-and-visibility) | The IPv4 local-link protocol that resolves a next-hop IP address to a link-layer address so a host can send a frame. |
| [Dynamic Host Configuration Protocol (DHCP)](#ha-integrations-and-visibility) | The protocol clients use to obtain settings such as an IP address, gateway and DNS servers, typically for a bounded lease. |
| [Fortinet Security Fabric](#ha-integrations-and-visibility) | Fortinet’s framework for integrating products so they can exchange context and coordinate visibility or policy-driven actions. |
| [High availability (HA)](#ha-integrations-and-visibility) | A deployment that lets a peer take over when a device fails. The peer still needs working network paths and a valid configuration. |

**FortiAnalyzer and the announced FortiVoice option**

| Term or phrase | Meaning |
|---|---|
| [Availability](#5-fortianalyzer-administrator-and-the-announced-fortivoice-option) | Timely and reliable access to a resource by authorized users. A running server may still be unavailable to the business if a required dependency fails. |
| [Event handler](#5-fortianalyzer-administrator-and-the-announced-fortivoice-option) | FortiAnalyzer logic that identifies matching log conditions and produces an event for further analysis or response. |
| [FortiAnalyzer](#5-fortianalyzer-administrator-and-the-announced-fortivoice-option) | A platform for collecting and analyzing supported Fortinet telemetry, including searching logs, generating reports and handling security events. |
| [FortiView](#5-fortianalyzer-administrator-and-the-announced-fortivoice-option) | A set of views that summarize activity from available log data and let an analyst narrow a result to its underlying records. |
| [Incident](#5-fortianalyzer-administrator-and-the-announced-fortivoice-option) | A case that groups evidence of related activity for investigation, ownership and resolution. |
| [Log retention](#5-fortianalyzer-administrator-and-the-announced-fortivoice-option) | The period for which records remain available for an investigation or other defined purpose. Missing results outside that period cannot establish inactivity. |

## Places to learn

This is a selective starting set, not a complete list and not a prescription to consume everything. Pick the option-specific documentation, course, and labs that close measured gaps. Times are planning estimates unless a publisher lists a duration; access and versions can change.

| Resource | Access | Estimated time | Best use |
|---|---|---:|---|
| [NSE 6 in Secure Networking](https://training.fortinet.com/local/staticpage/view.php?page=nse_6_secure_networking) | Public | 20–30 min | Canonical requirements, options, availability notes, renewal and exam policy summary |
| [FortiManager Administrator exam](https://training.fortinet.com/local/staticpage/view.php?page=fortimanager_administrator_exam) | Public | 45–75 min | Current contract, weighted objectives, official resources and sample-question boundary |
| [FortiManager 7.6 Administrator course](https://training.fortinet.com/course/view.php?id=66101) | Free account; labs/ILT may cost | 15–25 hr estimate plus labs | Official option-aligned instruction; verify displayed duration after sign-in |
| [FortiManager 7.6 documentation](https://docs.fortinet.com/product/fortimanager/7.6) | Public | 20–40 hr selected | ADOMs, devices, policies, APIs, HA, FortiGuard and troubleshooting |
| [FortiNAC Administrator exam](https://training.fortinet.com/local/staticpage/view.php?page=fortinac_administrator_exam) | Public | 45–75 min | Current contract, weighted objectives and official source links |
| [NSE 6 Secure Networking course library](https://training.fortinet.com/local/library/?category=Certification:NSE_6_Secure_Networking) | Free account; labs/ILT may cost | 15–30 hr selected | Find the current FortiNAC course and future option courses; verify duration/version after sign-in |
| [FortiNAC-F 7.6 documentation](https://docs.fortinet.com/product/fortinac-f/7.6) | Public | 20–40 hr selected | Architecture, deployment, Manager, access, integrations and operations |
| [FortiVoice Administrator placeholder](https://training.fortinet.com/local/staticpage/view.php?page=fortivoice_administrator_exam) and [FortiVoice 8.0 documentation](https://docs.fortinet.com/product/fortivoice-enterprise/8.0) | Public | 6–12 hr fundamentals | Pre-study only; no exam card was visible, and product documentation does not establish exam scope |
| [FortiAnalyzer 7.6 Administrator exam](https://training.fortinet.com/local/staticpage/view.php?page=fortianalyzer_administrator_exam) and [FortiAnalyzer 7.6 docs](https://docs.fortinet.com/product/fortianalyzer/7.6) | Public | 8–16 hr fundamentals | Use the weighted exam outline for scope and the product documentation for configuration practice |
| [Fortinet Training Institute exam policy](https://helpdesk.training.fortinet.com/en/support/solutions/articles/73000672593-exam-policy-recertification) | Public | 20–40 min | Retake, reuse, renewal and timing rules |
| [Fortinet YouTube](https://www.youtube.com/@Fortinet) | Free/YouTube | 3–8 hr selected | Official architecture and feature demonstrations; verify product version in current docs |
| O'Reilly, Pluralsight, Udemy and other vendor courses on centralized firewall management, NAC, network automation, and troubleshooting | Subscription/purchase may apply | 8–25 hr selected | No current course aligned to this exact post-July-2026 pathway was verified; map concepts to the chosen official blueprint |
| Authorized FortiManager or FortiNAC lab | Entitlement, VM, partner, or training lab may be required | 30–60 hr | Highest-value configuration, failure, troubleshooting and recovery practice |

## Final preparation

- Recheck the certification and chosen exam pages for availability, version, objectives, count, time, language, policy, price, and prerequisites.
- Confirm both qualifying achievements fit within two years and NSE 4 is active.
- Study only the chosen option's current blueprint; do not average domains across different exams.
- Rebuild the principal labs from blank state and explain observed results, failure isolation, and rollback.
- If choosing FortiVoice, check its direct page for the release and blueprint. If choosing FortiAnalyzer, use the published 7.6 tasks and weights.
