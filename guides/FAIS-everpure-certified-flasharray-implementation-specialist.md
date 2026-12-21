---
exam_code: FAIS
vendor_id: pure-storage
official_blueprint: https://customeracademy.purestorage.com/student/activity/2164533-certification-fais
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# FAIS Everpure Certified FlashArray Implementation Specialist Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official FAIS scope](https://customeracademy.purestorage.com/student/activity/2164533-certification-fais) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

These are four implementation stages described in the public course information. Detailed scored tasks and weights were unavailable. [Access and preparation notes](../docs/references/pure-storage.md)

**Preparation** — Intended for support teams and customers with authorized system access. Preparation course access depends on the partner or customer academy and subscription.

**VERIFY CURRENT.** Online proctored with webcam. 120 minutes, 60 scored multiple-choice items plus an average of 15 unscored items. The academy retains a Pure Storage domain. Verify account and voucher terms. Target-role access descriptions are not a published registration prerequisite. [Official FAIS scope](https://customeracademy.purestorage.com/student/activity/2164533-certification-fais)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. For published weights see the [Official FAIS scope](https://customeracademy.purestorage.com/student/activity/2164533-certification-fais). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Pre-installation](#domain-1) | — | 1 |
| [Installation](#domain-2) | — | 1 |
| [Upgrades](#domain-3) | — | 1 |
| [Post-installation](#domain-4) | — | 1 |

## Pre-installation {#domain-1}

[Official FAIS scope](https://customeracademy.purestorage.com/student/activity/2164533-certification-fais)

### 1 · Host connectivity planning {#practice-1}

FlashArray block access depends on a supported transport and a path between host initiators and array targets. Confirm the host support matrix and redundant path design for the selected protocol. [Everpure FlashArray block services](https://support.everpuredata.com/r/flasharray-block-services/flasharray-block-services)

**Try it** — Trace both proposed host paths through adapters, switches and array ports.

## Installation {#domain-2}

[Official FAIS scope](https://customeracademy.purestorage.com/student/activity/2164533-certification-fais)

### 2 · Volume presentation {#practice-2}

An array volume becomes usable through host identification, connectivity, presentation and host discovery. The host supplies filesystem services where required. Confirm initiator identity and intended volume mapping before handing storage to a server. [Everpure FlashArray block services](https://support.everpuredata.com/r/flasharray-block-services/flasharray-block-services)

**Try it** — Match a mock host identifier and volume serial to an array mapping and host inventory.

## Upgrades {#domain-3}

[Official FAIS scope](https://customeracademy.purestorage.com/student/activity/2164533-certification-fais)

### 3 · Maintenance readiness {#practice-3}

A multipathed host can tolerate a path outage only when a supported alternate path is usable. Review path health, release compatibility and escalation criteria before maintenance. [FlashArray and VMware native multipathing](https://support.everpuredata.com/r/user-guides-for-vmware-solutions/vmware-native-multipathing-plugin-nmp-configuration?tocId=3BWq151ib_c7Ect_fd~v1A)

**Try it** — Compare host path inventories before and after a paper maintenance scenario.

## Post-installation {#domain-4}

[Official FAIS scope](https://customeracademy.purestorage.com/student/activity/2164533-certification-fais)

### 4 · Acceptance and handoff {#practice-4}

Multipathing policy determines which eligible paths carry I/O. A latency-sensitive policy can distribute activity unevenly. Validate expected connectivity and workload behavior before interpreting path utilization. [FlashArray and VMware native multipathing](https://support.everpuredata.com/r/user-guides-for-vmware-solutions/vmware-native-multipathing-plugin-nmp-configuration?tocId=3BWq151ib_c7Ect_fd~v1A)

**Try it** — Compare a complete but unevenly used path set with one missing an expected controller connection.

## Hands-on lab

A change plan lists two storage paths but both pass through one switch.

Draw host, fabric and array dependencies and cross out each shared component in turn. Record acceptance criteria for the handoff.

**Expected reasoning** — Two paths still fail together when the shared switch goes offline. Plan independent fabrics, confirm supported multipathing and require documented validation before handoff.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — Why could a redundant controller design still have a single failure point?
2. [Practice 2](#practice-2) — Why might a logged-in initiator see no new device?
3. [Practice 3](#practice-3) — Why is a healthy array an incomplete upgrade readiness check?
4. [Practice 4](#practice-4) — Why might unequal path counters be acceptable after deployment?

## Answers and reasoning

1. Both paths may share a switch or adapter. Identify shared components and compare with the availability requirement.
2. A transport login confirms a connection. Verify that the correct volume is connected to the intended host and discovered by it.
3. An individual host may already have lost redundancy. Resolve unexpected missing paths before accepting further risk.
4. Unequal traffic can follow path selection policy. A missing expected connection is separate evidence of degraded redundancy.

## Readiness checklist

- [ ] [Pre-installation](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Installation](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Upgrades](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Post-installation](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning in context |
|---|---|
| [Host connectivity planning](#practice-1) | Readiness covers prerequisites and dependencies. |
| [Volume presentation](#practice-2) | A path connects a host to a storage target. |
| [Maintenance readiness](#practice-3) | A compatibility matrix records supported version combinations. |
| [Acceptance and handoff](#practice-4) | Acceptance evidence shows the installation met agreed criteria. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official FAIS scope](https://customeracademy.purestorage.com/student/activity/2164533-certification-fais) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Everpure FlashArray block services](https://support.everpuredata.com/r/flasharray-block-services/flasharray-block-services) | Public documentation. Hands-on work requires an authorized environment. Trace a volume from the array to the host. Compare Fibre Channel, iSCSI and NVMe over Fabrics, then identify which layer supplies the filesystem. Architecture overview. Hardware installation and cabling vary by array model. | About 20–30 minutes for reading and a paper exercise (library estimate) |
| [FlashArray and VMware native multipathing](https://support.everpuredata.com/r/user-guides-for-vmware-solutions/vmware-native-multipathing-plugin-nmp-configuration?tocId=3BWq151ib_c7Ect_fd~v1A) | Public documentation. Hands-on work requires an authorized environment. Compare host initiator logins with controller connectivity before and after a maintenance rehearsal. Explain why uneven I/O alone may be normal under latency-based path selection. VMware-specific settings. Confirm host version, supported path policy and storage protocol before applying changes. | About 30–45 minutes for reading and a paper exercise (library estimate) |
