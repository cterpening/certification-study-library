---
exam_code: FASS
vendor_id: pure-storage
official_blueprint: https://support.everpuredata.com/r/certifications/fass-exam-objectives-and-commonly-referenced-documentation
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# Everpure Certified FlashArray Support Specialist Study Guide

> **Independent AI-assisted resource — review required.** The official Everpure objective page and study guide are authoritative. This guide maps their public scope and does not reproduce sample exam questions or answers.

**Recommended experience:** 1–2 years of Everpure experience is typical recommended experience, not a formal prerequisite.

**Version and access boundary:** Purity//FA 6.11.x for newly added questions; earlier applicable questions remain. Product and procedure details may be newer or older than the exam boundary. Current registration, regional eligibility and booking were not verified. **VERIFY CURRENT** model, release, entitlement, access and operational details before acting.

## Objective map

| Published domain | Weight | Scope summary |
|---|---:|---|
| [Hardware](#domain-1) | 10% | System health, alerts and smart signals; shelf evacuations/adds; errors, NDU and hardware diagnostics; identify replacement components and cabling. |
| [Software](#domain-2) | 28% | Failover, logs, SSD write groups, quorum and host personalities; file authorization; health checks, SafeMode, Fusion, RBAC/SSO/directory services and self-service upgrades. |
| [Networking](#domain-3) | 15% | IPv4/IPv6, Phone Home, port speed and replication networking; FC WWNs, SFPs, CTIO/CRC/B2B; NAS/SMB/LDAP; certificates, SSL, SAML and MFA. |
| [Performance](#domain-4) | 30% | Latency, driver stalls/throttling, slow drain, timelines/logs, SAN vs queue time, space/reclaimable capacity and QoS. |
| [Replication](#domain-5) | 17% | Troubleshoot replication, ActiveCluster and ActiveDR, including networking, state and failover considerations. |

The official page remains canonical for all numbered subtopics and later changes. Domain weights are reproduced only where the issuer prints them.

## Study guide

> **About related items:** `Related item:` callouts add practical context beyond the issuer’s objective wording and are not additional exam claims.

## Hardware — 10% {#domain-1}

**Official objective focus:** System health, alerts and smart signals; shelf evacuations/adds; errors, NDU and hardware diagnostics; identify replacement components and cabling. [Objective map](https://support.everpuredata.com/r/certifications/fass-exam-objectives-and-commonly-referenced-documentation).

Treat a health check as evidence collection: correlate alerts, counters, component identity and recent change before selecting an escalation. Root-level support commands are privileged and not universal public instructions.

**Original scenario:** A shelf alert follows a recent maintenance window. Build an evidence list before any intervention: system state, event chronology, affected workloads, component identity and approved support path.

Hardware signals can be symptoms or consequences. Correlate the timestamp, affected component, workload impact and recent change before choosing replacement or escalation. A non-disruptive upgrade (NDU) is a planned change whose impact still depends on compatibility, health and supported procedure; the exam topic does not authorize a live change.

**Self-check:** Explain the decision, the evidence required, the failure mode to rule out, and the facts that remain **VERIFY CURRENT**. This is a conceptual exercise; no product procedure was performed.

**Related item:** Keep the support case timeline, host impact and authorized ownership together. This helps the next support tier distinguish a transient alert from an active service risk; follow the issuer’s current case and escalation process.

## Software — 28% {#domain-2}

**Official objective focus:** Failover, logs, SSD write groups, quorum and host personalities; file authorization; health checks, SafeMode, Fusion, RBAC/SSO/directory services and self-service upgrades. [Objective map](https://support.everpuredata.com/r/certifications/fass-exam-objectives-and-commonly-referenced-documentation).

Separate service state, host access, authentication and data-protection controls. A symptom can cross these boundaries, so logs and recent configuration changes should be considered together.

**Original scenario:** A host loses access after an identity change. Distinguish array health, host persona, directory/SSO state and authorization evidence; identify the least privileged owner to investigate.

Separate a host's presentation/personality, its data path, array service state and authorization. SafeMode is a protection boundary, while RBAC and directory/SSO govern who can administer; authentication success does not imply permission to modify data. Use only procedures available to the role and account in the current support channel.

**Self-check:** Explain the decision, the evidence required, the failure mode to rule out, and the facts that remain **VERIFY CURRENT**. This is a conceptual exercise; no product procedure was performed.

**Related item:** Review the system’s supported access role before following a troubleshooting reference. The issuer targets specialist and root-access roles, so public learners may not have access to every referenced tool or operation.

## Networking — 15% {#domain-3}

**Official objective focus:** IPv4/IPv6, Phone Home, port speed and replication networking; FC WWNs, SFPs, CTIO/CRC/B2B; NAS/SMB/LDAP; certificates, SSL, SAML and MFA. [Objective map](https://support.everpuredata.com/r/certifications/fass-exam-objectives-and-commonly-referenced-documentation).

Trace the path from host identity through fabric or Ethernet, array endpoint, name resolution and authentication. Correlate counters at both ends before changing topology.

**Original scenario:** A replication link degrades while local access works. Compare link errors, path configuration, DNS/certificate state and replication network evidence; label model/release-dependent checks VERIFY CURRENT.

Trace initiator identity to fabric or Ethernet path, array endpoint and upper-layer service. WWN identifies Fibre Channel endpoints; SFP/cable and port counters help locate physical or link problems, while CRC and buffer-to-buffer credit evidence point to different path issues. Phone Home and certificate/identity failures concern management/support connectivity and must be evaluated separately from host data access.

**Self-check:** Explain the decision, the evidence required, the failure mode to rule out, and the facts that remain **VERIFY CURRENT**. This is a conceptual exercise; no product procedure was performed.

**Related item:** Keep management connectivity separate from workload connectivity. A working host path does not prove that support services, directory services or identity federation are reachable.

## Performance — 30% {#domain-4}

**Official objective focus:** Latency, driver stalls/throttling, slow drain, timelines/logs, SAN vs queue time, space/reclaimable capacity and QoS. [Objective map](https://support.everpuredata.com/r/certifications/fass-exam-objectives-and-commonly-referenced-documentation).

Break response time into host, fabric, array and queue components. A graph is a clue, not a root cause; compare time windows and workload context.

**Original scenario:** A latency spike coincides with a backup. Compare host queue time, array response, port counters, workload timing and configured QoS before attributing cause.

Treat latency as an end-to-end observation. Compare host queue time with array service time, port counters and workload timing. A slow-drain condition can affect shared fabric behavior; it is not the same as an array-side QoS limit. Everpure distinguishes always-on fairness from configurable volume or volume-group rate limiting; controls depend on Purity version ([QoS documentation](https://support.everpuredata.com/r/troubleshooting-for-vmware-solutions/quality-of-service-qos-on-the-everpure-flasharray?contentId=yUzfTISGoTfYmzgihnnwGw)).

**Self-check:** Explain the decision, the evidence required, the failure mode to rule out, and the facts that remain **VERIFY CURRENT**. This is a conceptual exercise; no product procedure was performed.

**Related item:** Compare repeated observations over the same workload window before making a capacity or performance recommendation; a single snapshot can hide scheduled workload effects.

## Replication — 17% {#domain-5}

**Official objective focus:** Troubleshoot replication, ActiveCluster and ActiveDR, including networking, state and failover considerations. [Objective map](https://support.everpuredata.com/r/certifications/fass-exam-objectives-and-commonly-referenced-documentation).

Replication health is a chain of source, target, link, policy and recovery state. A green link alone does not prove that application recovery is usable.

**Original scenario:** A planned recovery test reports lag. Record source/target state, link history, network conditions, recovery objective and approved test scope before escalation.

ActiveCluster is synchronous active-active replication for stretched pods; ActiveDR is continuous asynchronous pod replication. Their failure and latency tradeoffs differ, and both depend on supported model, host, release and network combinations. Compare intended RPO/RTO and application recovery, then consult [ActiveCluster](https://support.everpuredata.com/r/activecluster/activecluster-02) and [ActiveDR](https://support.everpuredata.com/r/activedr/activedr-landing-page?contentId=cmfh3r8kppMi_tsutM84Zg).

**Self-check:** Explain the decision, the evidence required, the failure mode to rule out, and the facts that remain **VERIFY CURRENT**. This is a conceptual exercise; no product procedure was performed.

**Related item:** A storage-level replication state is only one part of disaster recovery. Application dependencies, identity, network reachability and recovery ownership also need an approved test plan.

## Readiness check

- Map every numbered objective on the issuer page to notes or supporting documentation; this short guide is an entry point, not a complete procedure manual.
- Explain the relevant failure boundary and name the evidence that would distinguish likely causes.
- Identify model, release, entitlement, account and authorization assumptions before acting.
- Distinguish an explanation or plan from a live change, tested recovery or successful lab.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Health check](#domain-1) | Structured review of component and service health before troubleshooting or maintenance. |
| [Smart signal](#domain-1) | Vendor diagnostic indicator that can expose a condition not represented by a simple component alarm. |
| [Shelf evacuation](#domain-1) | Support workflow that moves data away from a shelf before authorized service work. |
| [NDU](#domain-1) | Non-disruptive upgrade: a supported software change intended to preserve service; prerequisites remain release-specific. |
| [Quorum](#domain-2) | Agreement or state needed among participating components to make a safe availability decision. |
| [Host personality](#domain-2) | Array-side host setting that determines host-specific presentation behavior. |
| [SafeMode](#domain-2) | Protection feature that adds a governed barrier around certain destructive actions. |
| [Fusion](#domain-2) | Everpure fleet-management service for grouped systems and shared workflows. |
| [RBAC](#domain-2) | Role-based access control: permissions granted through roles and scope. |
| [SSO](#domain-2) | Single sign-on: an identity-provider flow used to authenticate to a service. |
| [Directory service](#domain-2) | Central identity store used to look up users and groups. |
| [Phone Home](#domain-3) | Support connectivity used to send system information to vendor services. |
| [WWN](#domain-3) | World Wide Name, a persistent identifier for a Fibre Channel endpoint. |
| [SFP](#domain-3) | Small form-factor pluggable transceiver used for a network or FC link. |
| [CTIO](#domain-3) | Fibre Channel exchange timing measurement used in fabric diagnostics. |
| [CRC](#domain-3) | Cyclic redundancy check error, indicating corrupted frames on a link. |
| [B2B credit](#domain-3) | Buffer-to-buffer credit that lets an FC transmitter send frames without overrunning a receiver. |
| [Slow drain](#domain-3) | Endpoint or path that returns frames or credits slowly and can affect fabric flow. |
| [Queue time](#domain-4) | Time an I/O operation waits in a queue before service. |
| [QoS](#domain-4) | Quality-of-service controls for managing or limiting workload resource use. |
| [ActiveCluster](#domain-5) | Synchronous active-active replication between supported FlashArray systems. |
| [ActiveDR](#domain-5) | Continuous asynchronous replication between FlashArray pods. |
| [Replication link](#domain-5) | Configured transport and relationship that carries protected data between systems. |
| [Failover](#domain-5) | Moving service to a recovery system after an approved failure decision. |
| [Latency](#domain-4) | Elapsed time between issuing and completing an operation. |
| [Reclaimable capacity](#domain-4) | Space that may become available after data is unmapped or removed, subject to system behavior. |
| [SAML](#domain-2) | Security Assertion Markup Language, a standard for federated authentication assertions. |
| [MFA](#domain-2) | Multi-factor authentication, requiring more than one form of identity proof. |
| [LDAP](#domain-3) | Lightweight Directory Access Protocol, often used to query a directory service. |
| [SAN](#domain-3) | Storage area network connecting hosts to block-storage targets. |
| [NAS](#domain-3) | Network-attached storage presenting file services over a network. |
| [SMB](#domain-3) | Server Message Block protocol commonly used by Windows file clients. |
| [IPv6](#domain-3) | Internet Protocol version 6 addressing and routing. |
| [Telemetry](#domain-4) | Collected measurements and events used to observe system behavior. |
| [Escalation](#domain-2) | Handing an issue to an authorized team with evidence and impact context. |
| [Change window](#domain-1) | Approved time period for planned maintenance. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource. Course access and current availability vary by account and region.

- [Official FASS exam objectives](https://support.everpuredata.com/r/certifications/fass-exam-objectives-and-commonly-referenced-documentation) — public scope authority; about 60–90 minutes to annotate the published domains (library estimate).
- [Official FASS study guide](https://support.everpuredata.com/r/certifications/flasharray-support-specialist-study-guide) — issuer preparation references and version notes; about 45–90 minutes to compare its guidance with the objective map (library estimate).
- [FASS study resources](https://support.everpuredata.com/r/certifications/study-resources-for-flasharray-support-specialist-certification?contentId=AR6wDRuQfs_oYgLj3OVLVQ) — about 20–30 minutes to compare options (library estimate). The PEAK overview says “COMING SOON,” while the 2026 PEAK catalog lists modalities; confirm current account access.
- [FASS prep course outline](https://www.everpuredata.com/content/dam/pdf/en/certifications/cf-flasharray-support-specialist-prep.pdf) — official course description, not blueprint; vendor lists 2-day ILT, 2-day vILT and 1-day on-demand options with virtual labs. about 30–60 minutes to inspect (library estimate); availability remains unresolved.
- [ActiveCluster documentation](https://support.everpuredata.com/r/activecluster/activecluster-02) and [ActiveDR documentation](https://support.everpuredata.com/r/activedr/activedr-landing-page?contentId=cmfh3r8kppMi_tsutM84Zg) — about 45–90 minutes for relevant overview and requirements (library estimate).
- [FlashArray QoS documentation](https://support.everpuredata.com/r/troubleshooting-for-vmware-solutions/quality-of-service-qos-on-the-everpure-flasharray?contentId=yUzfTISGoTfYmzgihnnwGw) — **about 20–40 minutes** (library estimate).
- [Product documentation index](https://support.everpuredata.com/p/flasharray) — about 30–60 minutes to locate the exact current technical page for a subtopic (library estimate); the index is navigation, not technical evidence by itself.

**Study state:** Review required. Sources were checked for publication and scope; no hardware, privileged support task, installation or recovery procedure was executed.
