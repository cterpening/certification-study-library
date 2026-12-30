---
exam_code: NCP-MCI
vendor_id: nutanix
official_blueprint: https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-multicloud-infrastructure
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# NCP-MCI Nutanix Certified Professional – Multicloud Infrastructure (NCP-MCI) Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official NCP-MCI scope](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-multicloud-infrastructure) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

The issuer lists four knowledge areas. Use the version 7.5 exam material for this edition. [Access and preparation notes](../docs/references/nutanix.md)

**Preparation** — Approximately a year or more in IT infrastructure and comparable Nutanix experience is typical. Enterprise Cloud Administration is suggested preparation.

**VERIFY CURRENT.** Nutanix University. 75 multiple-choice questions in 120 minutes, English or Japanese. NCP-MCI 7.5 is the exam for NCP-MCI 7. Check the edition of any translated blueprint. [Official NCP-MCI scope](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-multicloud-infrastructure)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. For published weights see the [Official NCP-MCI scope](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-multicloud-infrastructure). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Manage Clusters in a Multicloud Environment](#domain-1) | — | 5 |
| [Manage Workloads in a Multicloud Environment](#domain-2) | — | 5 |
| [Perform DR and Data Protection in a Multicloud Environment](#domain-3) | — | 3 |
| [Perform Operations and Monitoring in a Multicloud Environment](#domain-4) | — | 3 |

## Manage Clusters in a Multicloud Environment {#domain-1}

[Official NCP-MCI scope](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-multicloud-infrastructure)

### 1 · Cluster services and placement {#practice-1}

A cluster combines hosts, controller VMs, network paths and storage. Prism Central and local Prism Element have different administration scopes. Validate cluster identity, management networking, time synchronization, storage health and delegated administration before admitting workloads. [The Nutanix Bible — AHV](https://www.nutanixbible.com/pdf/5b-book-of-ahv-how-it-works.pdf#page=1)

**Try it** — Compare a proposed new host’s networking, available storage paths and admission constraints with an existing host.
**Objective practice** — Use the linked outline for scope. These are independent decision exercises. Verify release-specific behavior before implementation.

- [ ] **Cluster bring-up** — Compare planned host addresses, time sources and fault domains with the inventory before admitting a node.
- [ ] **Central management** — Draw the registration path between a cluster and Prism Central. Identify which management view remains local.
- [ ] **Network placement** — Match guest VLANs, available uplinks and switch-side tagging on every candidate host.
- [ ] **Storage allocation** — Compare raw capacity with usable space after redundancy and existing reservations.
- [ ] **Administrative access** — Separate the privileges needed to observe cluster health from those needed to change configuration.


## Manage Workloads in a Multicloud Environment {#domain-2}

[Official NCP-MCI scope](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-multicloud-infrastructure)

### 2 · Workload conversion and storage {#practice-2}

A storage container groups VM disks within a storage pool. A migration must preserve access to the intended disks and networks as well as the ability to boot. Document source settings, compatible device drivers and target networking before conversion. Isolate the test copy and preserve the rollback point. [The Nutanix Cloud Bible](https://www.nutanixbible.com/4g-book-of-aos-data-io-path.html)

**Try it** — Reconcile the source and target disk inventories, container placement and guest mount points.
**Objective practice** — Use the linked outline for scope. These are independent decision exercises. Verify release-specific behavior before implementation.

- [ ] **Guest lifecycle** — Record memory, CPUs and restart behavior before a resize. Check workload health after it.
- [ ] **Container policy** — Compare redundancy and space efficiency requirements for two workloads before sharing a container.
- [ ] **Disk assignment** — Trace a virtual disk to its storage backing and identify its capacity limit.
- [ ] **Migration** — Inventory disk formats and guest drivers. Test boot and application consistency before retiring the source.
- [ ] **Workload isolation** — Draw an allowed application flow and an unrelated one that policy should exclude.


## Perform DR and Data Protection in a Multicloud Environment {#domain-3}

[Official NCP-MCI scope](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-multicloud-infrastructure)

### 3 · Protecting management and application data {#practice-3}

A Prism Central backup targets the management environment. Application VMs and volumes require their own protection and recovery arrangements. Identify the owner, recovery point and recovery destination for each protected object, including the management service. [The Nutanix Cloud Bible](https://www.nutanixbible.com/3e-book-of-prism-pc-backup.html)

**Try it** — Map a management backup and an application recovery point to the objects each can restore.
**Objective practice** — Use the linked outline for scope. These are independent decision exercises. Verify release-specific behavior before implementation.

- [ ] **Management recovery** — Record where management backups live and how to reach them if the central interface is unavailable.
- [ ] **Central recovery plan** — Group dependent guests and volumes and specify the order in which their applications should return.
- [ ] **Local recovery plan** — Identify the protection schedule and remote target visible from the cluster. Compare the latest recovery point with the business target.


## Perform Operations and Monitoring in a Multicloud Environment {#domain-4}

[Official NCP-MCI scope](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-multicloud-infrastructure)

### 4 · Capacity and maintenance {#practice-4}

A cluster must sustain active workloads during maintenance and have space for any recovery work. VM high availability depends on suitable surviving hosts. Evaluate host-level headroom and placement restrictions alongside aggregate capacity before scheduling maintenance. [The Nutanix Bible — AHV](https://www.nutanixbible.com/pdf/5b-book-of-ahv-how-it-works.pdf#page=1)

**Try it** — Model two eligible hosts with 6 GiB free each and a VM requiring 10 GiB.
**Objective practice** — Use the linked outline for scope. These are independent decision exercises. Verify release-specific behavior before implementation.

- [ ] **Headroom** — Recalculate free memory after the largest node leaves service.
- [ ] **Performance** — Compare request latency and throughput over the same interval. A higher request count alone cannot identify a bottleneck.
- [ ] **Maintenance** — Check resilience before taking a node offline and wait for health to recover before proceeding to another.


## Hands-on lab

Four identical nodes each have 64 GiB of usable guest memory. Running guests require 175 GiB. A proposed guest requires another 24 GiB.

Compare normal placement with one node unavailable. Record other constraints to check before maintenance.

**Expected reasoning** — Normal demand of 199 GiB fits 256 GiB. During maintenance only 192 GiB remains. Defer the guest or free capacity. Verify storage resilience, CPU and placement rules independently.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Applied scenario and distinctions

### Validate cluster and workload transitions without hiding risk

A fictional platform team plans monthly maintenance and must keep a test service available during one node outage. The [NCP-MCI 7.5 issuer page](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-multicloud-infrastructure) covers cluster and workload management, data protection, operations and monitoring; the [Enterprise Cloud Administration course](https://www.nutanix.com/support-services/training-certification/training/course-details-nutanix-enterprise-cloud-administration) connects those skills with centralized management.

Track health and lifecycle at both application/workload and cluster level. Suppose the surviving eligible hosts each have 8, 8 and 4 GiB of free memory after accounting for current reservations, while one workload needs an uninterrupted 12 GiB placement on one host. Aggregate free memory is 20 GiB, but no host has 12 GiB free. Plan placement/capacity differently before maintenance. These invented figures deliberately simplify memory placement and do not assert a Nutanix reservation algorithm. Verify exact supported features, dependencies and current placement rules before any authorized change.

| Transition | Acceptance evidence |
|---|---|
| Node maintenance | Health, eligible surviving placement, supported lifecycle sequence, verified workloads |
| VM conversion/migration | Boot, attached storage, network identity/addresses, app correctness and reversal |
| Management recovery | Management plane, managed inventory, permissions and administration functions |
| Workload recovery | Protected application state, target access, user tests and actual RPO/RTO |

### Distinctions to explain without notes

- Cluster health versus application availability; aggregate memory versus compatible single-host placement.
- Management plane recovery versus recovered workload data; migration result versus business verification.
- Configured policy versus verified behavior; capacity estimate versus measured workload performance.

## Knowledge checks

1. [Practice 1](#practice-1) — A newly added host contributes compute but fails placement checks. Which assumption was wrong?
2. [Practice 2](#practice-2) — A converted VM starts but the application cannot find its data. What should be checked?
3. [Practice 3](#practice-3) — Prism Central has been restored but a database remains absent. Why?
4. [Practice 4](#practice-4) — A cluster shows free memory yet a large VM cannot restart. How is that possible?
5. If eligible remaining hosts have 8, 8 and 4 GiB free and one VM needs 12 GiB on one host, why is its restart not proven by 20 GiB aggregate free?
6. A VM conversion completes, but its downstream storage is unavailable. What should be checked before moving traffic?
7. Prism Central recovers successfully. How do you demonstrate that actual protected VM and application data also recovered?
8. A scheduled platform upgrade starts when a warning has not been assessed. Why can a successful precheck from last week be insufficient?
9. After changing a workload security policy, intended connectivity still works. What additional evidence should be gathered?
10. When users report slower requests, a cluster-wide utilization average appears normal. What evidence should operations compare?
11. A new storage allocation meets today’s demand. What must be established before declaring capacity adequate for growth and failure?

## Answers and reasoning

1. Cluster membership alone does not establish eligibility. Resolve the first unmet requirement before moving production work.
2. Boot success checks only part of the workload. Verify every data disk and application dependency before redirecting users.
3. Restoring management does not restore every managed workload. Use the separately verified application recovery procedure and confirm data consistency.
4. The 12 GiB aggregate cannot provide one 10 GiB placement. Check reservations and the remaining eligible hosts before accepting the maintenance plan.
5. No eligible individual host has the required 12 GiB, even though combined free memory is larger. Resolve the placement constraint and account for reserves and other resource requirements before proceeding.
6. Verify all data disks/volumes, required storage and network paths, guest configuration, application permissions and functional tests. Conversion task success proves only a subset of the service contract.
7. Management recovery and workload recovery are separate. Validate the inventory and applicable protection plans, then test restoring workload/application state and actual user transactions against recovery objectives.
8. Current health, active tasks, resource pressure, updated prerequisites and changed dependencies may differ. Re-run approved current checks and review the documented supported path, expected impact and recovery plan.
9. Verify intentionally prohibited traffic from appropriate test identities/workloads and inspect applicable policy scope/mode and evidence. Allowed-path success alone does not establish enforcement.
10. Scope metrics by host/VM and time; compare compute, memory, storage/network I/O, logs and application dependency timing. Aggregate values can conceal hot spots or an external bottleneck.
11. Model growth, actual usable capacity after protection/reserves, failure domains, workload placement and maintenance margins; verify representative performance and monitoring before accepting the capacity forecast.

## Readiness checklist

- [ ] [Manage Clusters in a Multicloud Environment](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Manage Workloads in a Multicloud Environment](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Perform DR and Data Protection in a Multicloud Environment](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Perform Operations and Monitoring in a Multicloud Environment](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and decisions

| Concept | Decision to practice |
|---|---|
| [Cluster services and placement](#practice-1) | Validate cluster identity, management networking, time synchronization, storage health and delegated administration before admitting workloads. |
| [Workload conversion and storage](#practice-2) | Document source settings, compatible device drivers and target networking before conversion. Isolate the test copy and preserve the rollback point. |
| [Protecting management and application data](#practice-3) | Identify the owner, recovery point and recovery destination for each protected object, including the management service. |
| [Capacity and maintenance](#practice-4) | Evaluate host-level headroom and placement restrictions alongside aggregate capacity before scheduling maintenance. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official NCP-MCI scope](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-multicloud-infrastructure) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Nutanix Enterprise Cloud Administration](https://www.nutanix.com/support-services/training-certification/training/course-details-nutanix-enterprise-cloud-administration) | Public course outline. Online registration or instructor-led enrollment required. Confirm pricing. Compare single-cluster and multi-cluster administration in Prism. Draw how storage pools, containers and volume groups support workloads. Check the release against NCP-MCI 7.5. Online material uses lab demonstrations. Instructor-led delivery includes hands-on labs. | 32 hours online or four instructor-led days (provider) |
| [Getting Started with AHV in the Nutanix training roundup](https://next.nutanix.com/education-blog-153/nutanix-ahv-training-resources-39896) | Public Nutanix Community overview. Confirm training access separately. Review the hyperconverged infrastructure and virtualization prerequisites. Sketch where host, VM and storage management meet. Historical community post. The linked course was described as free. Availability, duration and current version remain unverified. | About 20–30 minutes for reading and a paper exercise (library estimate) |
