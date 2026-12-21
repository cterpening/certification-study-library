---
exam_code: 3V0-23-25
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/storage-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Advanced Professional - VMware Cloud Foundation Storage Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/storage-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — 3V0-23.25 · **Library key** — 3V0-23-25

**Preparation and eligibility** — Broadcom describes 12 to 18 months or more working with vSAN, including ESA. This is a candidate profile. Confirm credential requirements with Broadcom.

**VERIFY CURRENT.** 60 items in a 135-minute appointment. Passing scaled score of 300. Verify current scheduling details. Verify hardware, protocol, domain type and architecture compatibility before selecting any feature. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/storage-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/storage-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 1.1 · Architecture boundaries](#topic-1)

- [Objective 1.2 · Growth patterns](#topic-2)

- [Objective 1.3 · Storage types](#topic-3)

- [Objective 2.1 · Original and Express architectures](#topic-4)

- [Objective 2.2 · Data components](#topic-5)

- [Objective 2.3 · Principal and supplemental storage](#topic-6)

- [Objective 2.4 · Advanced services](#topic-7)

- [Objective 2.5 · Datastore organization](#topic-8)

- [Objective 2.6 · Supervisor storage](#topic-9)

- [Objective 3.1 · Resilience design](#topic-10)

- [Objective 3.2 · Sizing](#topic-11)

- [Objective 3.3 · External array design](#topic-12)

- [Objective 4.1 · Cluster creation](#topic-13)

- [Objective 4.2 · Stretched deployment](#topic-14)

- [Objective 4.3 · Two-node topology](#topic-15)

- [Objective 4.4 · Protection readiness](#topic-16)

- [Objective 4.5 · Domain on external storage](#topic-17)

- [Objective 4.6 · Remote capacity](#topic-18)

- [Objective 4.7 · Encryption boundaries](#topic-19)

- [Objective 4.8 · File service deployment](#topic-20)

- [Objective 4.9 · Block target service](#topic-21)

- [Objective 4.10 · Protection policy](#topic-22)

- [Objective 4.11 · Datastore setup](#topic-23)

- [Objective 4.12 · Placement groups](#topic-24)

- [Objective 4.13 · Cluster maintenance](#topic-25)

- [Objective 4.14 · Stretched maintenance](#topic-26)

- [Objective 4.15 · Storage policies](#topic-27)

- [Objective 4.16 · Recovery planning](#topic-28)

- [Objective 4.17 · Share configuration](#topic-29)

- [Objective 4.18 · Target and LUN](#topic-30)

- [Objective 4.19 · Array maintenance](#topic-31)

- [Objective 5.1 · vSAN telemetry](#topic-32)

- [Objective 5.2 · External telemetry](#topic-33)

- [Objective 5.3 · vSAN diagnosis](#topic-34)

- [Objective 5.4 · External diagnosis](#topic-35)

## Decisions and failure modes

### 1.1 · Architecture boundaries {#topic-1}

Hyperconverged infrastructure pools storage from compute hosts. Traditional designs often place storage on external systems. Map the equipment that owns each copy of data.

**Failure clue** — Losing one HCI host can affect both compute and storage.

**Try it** — Draw the remaining resources after one host fails.

[Scope · Objective 1.1](https://docs.broadcom.com/doc/storage-guide)

### 1.2 · Growth patterns {#topic-2}

Workload growth can exhaust disk capacity while leaving CPU idle. Compare converged expansion with independent storage scaling for a growing archive.

**Failure clue** — Buying compute simply to gain disks can strand capacity.

**Try it** — Estimate utilization after doubling storage demand at unchanged CPU usage.

[Scope · Objective 1.2](https://docs.broadcom.com/doc/storage-guide)

### 1.3 · Storage types {#topic-3}

NFS exposes files, iSCSI and Fibre Channel commonly carry block storage, NVMe defines a storage command interface and vSAN pools distributed resources. Match access semantics and transport to host and fabric support.

**Failure clue** — A protocol label cannot establish deployment support.

**Try it** — Identify the client, transport and presented storage object for each option.

[Scope · Objective 1.3](https://docs.broadcom.com/doc/storage-guide)

### 2.1 · Original and Express architectures {#topic-4}

Original Storage Architecture uses disk groups with distinct cache and capacity roles. Express Storage Architecture organizes suitable devices into host storage pools. Check device qualification before considering a transition.

**Failure clue** — Carrying disk group assumptions into an ESA plan misstates usable resources.

**Try it** — Annotate a host device inventory with its role in each design.

[Scope · Objective 2.1](https://docs.broadcom.com/doc/storage-guide)

### 2.2 · Data components {#topic-5}

A logical object can span components placed across multiple hosts and failure domains. Model component placement separately from VM execution location.

**Failure clue** — Replicas in one physical fault boundary can fail together.

**Try it** — Mark the components lost with one rack and assess remaining protection.

[Scope · Objective 2.2](https://docs.broadcom.com/doc/storage-guide)

### 2.3 · Principal and supplemental storage {#topic-6}

Principal storage supports initial cluster creation. Supplemental storage adds a later consumption option. Check supported initial storage before choosing additional datastores.

**Failure clue** — A mountable datastore may not qualify for initial deployment.

**Try it** — Split a workload-domain build sheet into initial and subsequent steps.

[Scope · Objective 2.3](https://docs.broadcom.com/doc/storage-guide)

### 2.4 · Advanced services {#topic-7}

Sharing, data protection and encryption solve different requirements. Choose capacity sharing for remote consumption and protection schedules for recovery points.

**Failure clue** — Shared capacity alone cannot recover an overwritten file.

**Try it** — Match each requested outcome with a separate acceptance test.

[Scope · Objective 2.4](https://docs.broadcom.com/doc/storage-guide)

### 2.5 · Datastore organization {#topic-8}

A datastore exposes usable storage. A datastore cluster groups compatible datastores for management and placement. Group by service level and host visibility.

**Failure clue** — One group name can hide uneven connectivity.

**Try it** — Build a host-by-datastore reachability matrix.

[Scope · Objective 2.5](https://docs.broadcom.com/doc/storage-guide)

### 2.6 · Supervisor storage {#topic-9}

Namespace policy availability constrains storage choices for workloads. Expose compatible policies for the intended workload and zone.

**Failure clue** — Free physical space cannot satisfy an unavailable policy.

**Try it** — Follow a claim from namespace through class to backing datastore.

[Scope · Objective 2.6](https://docs.broadcom.com/doc/storage-guide)

### 3.1 · Resilience design {#topic-10}

A storage policy expresses protection requirements while topology determines whether placement can meet them. Choose failure domains before estimating resilience.

**Failure clue** — Baseline compliance does not guarantee enough repair space after a failure.

**Try it** — Simulate a host outage and identify where replacement components could land.

[Scope · Objective 3.1](https://docs.broadcom.com/doc/storage-guide)

### 3.2 · Sizing {#topic-11}

Logical demand, protection overhead, growth and maintenance reserve all consume capacity. Model protection overhead per workload before adding headroom.

**Failure clue** — Counting raw device capacity as usable ignores copies.

**Try it** — For a simplified two-copy mirror, budget 20 TiB for 10 TiB of data before other overhead.

[Scope · Objective 3.2](https://docs.broadcom.com/doc/storage-guide)

### 3.3 · External array design {#topic-12}

Availability depends on both storage controllers and independent host paths. Design independent fabrics or IP paths supported by the selected array.

**Failure clue** — Two paths can traverse a single switch.

**Try it** — Trace paths end to end and remove each common dependency on paper.

[Scope · Objective 3.3](https://docs.broadcom.com/doc/storage-guide)

### 4.1 · Cluster creation {#topic-13}

A vSAN deployment combines eligible hosts, storage devices and a working storage network. Validate host compatibility and network reachability before claiming devices.

**Failure clue** — A missing host can invalidate planned placement.

**Try it** — Compare discovered capacity and health with the build sheet.

[Scope · Objective 4.1](https://docs.broadcom.com/doc/storage-guide)

### 4.2 · Stretched deployment {#topic-14}

Data sites form distinct fault boundaries and an independent witness contributes to quorum. Validate intersite and witness connectivity before placing workloads.

**Failure clue** — Co-locating the witness with one data site creates correlated risk.

**Try it** — Model each site loss and identify the surviving communication paths.

[Scope · Objective 4.2](https://docs.broadcom.com/doc/storage-guide)

### 4.3 · Two-node topology {#topic-15}

Two data nodes rely on a witness for arbitration. Design a witness path independent of the protected pair.

**Failure clue** — The witness does not supply general workload capacity.

**Try it** — Draw both data nodes and distinguish witness traffic from replicated data.

[Scope · Objective 4.3](https://docs.broadcom.com/doc/storage-guide)

### 4.4 · Protection readiness {#topic-16}

Data protection deployment establishes the service needed for future protection jobs. Check release support, dependencies and available capacity before enrollment.

**Failure clue** — Service installation alone leaves workloads without scheduled protection.

**Try it** — Verify service health and inventory visibility with a disposable VM.

[Scope · Objective 4.4](https://docs.broadcom.com/doc/storage-guide)

### 4.5 · Domain on external storage {#topic-17}

A cluster using external principal storage needs consistent presentation during deployment. Prepare fabric access or exports before domain creation.

**Failure clue** — A datastore visible to only one host can interrupt the build.

**Try it** — Compare all host views of the same backing identifier.

[Scope · Objective 4.5](https://docs.broadcom.com/doc/storage-guide)

### 4.6 · Remote capacity {#topic-18}

A storage cluster can provide datastore capacity to a different compute cluster. Evaluate network and provider failure dependencies before mounting remotely.

**Failure clue** — A local compute cluster may stay healthy while remote storage is unavailable.

**Try it** — Trace client-to-provider paths and record where capacity is actually consumed.

[Scope · Objective 4.6](https://docs.broadcom.com/doc/storage-guide)

### 4.7 · Encryption boundaries {#topic-19}

At-rest encryption protects stored content while in-transit protection covers data moving between endpoints. Plan key recovery and verify architecture-specific prerequisites separately for each mode.

**Failure clue** — Encrypted disks do not establish transport protection.

**Try it** — Record protection state and key-provider recovery evidence without exposing key material.

[Scope · Objective 4.7](https://docs.broadcom.com/doc/storage-guide)

### 4.8 · File service deployment {#topic-20}

File services expose shared files through managed endpoints. Plan endpoint addresses, name resolution and identity dependencies before share creation.

**Failure clue** — A healthy datastore alone cannot prove clients can resolve the service.

**Try it** — Check endpoint health and name lookup from an intended test client.

[Scope · Objective 4.8](https://docs.broadcom.com/doc/storage-guide)

### 4.9 · Block target service {#topic-21}

The target service enables block presentation to supported initiators. Confirm architecture support and select a reachable storage network before creating targets.

**Failure clue** — An enabled service does not imply an authorized LUN exists.

**Try it** — Separate service availability, target discovery and volume access tests.

[Scope · Objective 4.9](https://docs.broadcom.com/doc/storage-guide)

### 4.10 · Protection policy {#topic-22}

A schedule controls how often recovery points are created while retention controls how long they remain. Match both to the recovery requirement and expected change rate.

**Failure clue** — Frequent snapshots can still expire before an error is noticed.

**Try it** — Plot which points would remain when a three-day-old mistake is reported.

[Scope · Objective 4.10](https://docs.broadcom.com/doc/storage-guide)

### 4.11 · Datastore setup {#topic-23}

External datastore configuration connects hosts to an exported file system or block volume. Identify existing data and shared identifiers before any initialization.

**Failure clue** — Formatting an existing volume risks destroying data.

**Try it** — In a read-only exercise compare export paths or device IDs across hosts.

[Scope · Objective 4.11](https://docs.broadcom.com/doc/storage-guide)

### 4.12 · Placement groups {#topic-24}

Datastore clusters provide a scope for placement decisions. Check policy compatibility and placement constraints before enabling automation.

**Failure clue** — Combining dissimilar storage can violate workload expectations.

**Try it** — Compare a proposed destination with the source workload requirements.

[Scope · Objective 4.12](https://docs.broadcom.com/doc/storage-guide)

### 4.13 · Cluster maintenance {#topic-25}

Host maintenance can temporarily reduce available components or move data. Select an evacuation approach based on duration, spare capacity and required availability.

**Failure clue** — Starting another maintenance task during repair can compound risk.

**Try it** — Check resynchronization progress and policy compliance before proceeding.

[Scope · Objective 4.13](https://docs.broadcom.com/doc/storage-guide)

### 4.14 · Stretched maintenance {#topic-26}

Site locality and witness health affect maintenance safety. Check each site independently before scheduling host work.

**Failure clue** — An already isolated witness can invalidate the planned failure budget.

**Try it** — Evaluate a witness communication failure alongside the proposed outage.

[Scope · Objective 4.14](https://docs.broadcom.com/doc/storage-guide)

### 4.15 · Storage policies {#topic-27}

Policy rules declare desired protection and placement for objects. Check eligible datastores and expected capacity impact before assignment.

**Failure clue** — A saved policy may still be unsatisfied by its assigned objects.

**Try it** — Compare requested rules with actual compliance after a pilot change.

[Scope · Objective 4.15](https://docs.broadcom.com/doc/storage-guide)

### 4.16 · Recovery planning {#topic-28}

A recovery plan connects protected objects, recovery points and application dependencies. Restore dependencies before consumers and isolate recovered copies.

**Failure clue** — Recovered systems can conflict with production identities.

**Try it** — Draft an isolated restore order and an application-level acceptance check.

[Scope · Objective 4.16](https://docs.broadcom.com/doc/storage-guide)

### 4.17 · Share configuration {#topic-29}

A file share defines an accessible path and client permissions. Select the protocol and least access required by intended clients.

**Failure clue** — A reachable share may still deny file operations.

**Try it** — Compare read and write outcomes for two disposable identities.

[Scope · Objective 4.17](https://docs.broadcom.com/doc/storage-guide)

### 4.18 · Target and LUN {#topic-30}

A target is a connection endpoint and a logical unit is the presented block device. Map a test volume only to its approved initiator.

**Failure clue** — Successful discovery can coexist with missing volume access.

**Try it** — Compare the initiator identity, target mapping and visible device size.

[Scope · Objective 4.18](https://docs.broadcom.com/doc/storage-guide)

### 4.19 · Array maintenance {#topic-31}

External storage changes must be reflected consistently at the array and host layers. Coordinate expansion and path checks across owners.

**Failure clue** — An expanded volume may leave the datastore at its old size.

**Try it** — Compare array, device and datastore capacities before declaring success.

[Scope · Objective 4.19](https://docs.broadcom.com/doc/storage-guide)

### 5.1 · vSAN telemetry {#topic-32}

Health, latency and resynchronization measure different aspects of service. Correlate VCF Operations trends with vSAN health before attributing delay.

**Failure clue** — A normal cluster average can conceal a hot host.

**Try it** — Compare affected object timing with host activity and recovery traffic.

[Scope · Objective 5.1](https://docs.broadcom.com/doc/storage-guide)

### 5.2 · External telemetry {#topic-33}

Host-observed delay reflects several layers beyond the array. Align VCF datastore metrics with array and path counters.

**Failure clue** — A time-zone mismatch can create misleading correlations.

**Try it** — Match one latency interval across host and storage reports.

[Scope · Objective 5.2](https://docs.broadcom.com/doc/storage-guide)

### 5.3 · vSAN diagnosis {#topic-34}

Inaccessible objects, reduced redundancy and ongoing repair require different responses. Check health, connectivity and remaining components before changing placement.

**Failure clue** — Premature device removal can worsen availability.

**Try it** — Explain the least disruptive response to a missing host and verify restored compliance.

[Scope · Objective 5.3](https://docs.broadcom.com/doc/storage-guide)

### 5.4 · External diagnosis {#topic-35}

Access failures can originate in the host, transport, export or presentation policy. Compare one affected host with a working peer before escalating to the array.

**Failure clue** — A shared service outage can be mistaken for a local path problem.

**Try it** — Identify the first divergent path or access setting and define a read-only recovery test.

[Scope · Objective 5.4](https://docs.broadcom.com/doc/storage-guide)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

### Modernize Storage with VMware vSAN in VMware Cloud Foundation 9.0

A protection group links VM selection with snapshot frequency and retention. Remote replication adds a separate destination, which in this example is an ESA datastore. Check both local recovery-point age and the latest available remote point before promising a restore. For storage clusters, map separate compute and storage traffic paths. [Modernize Storage with VMware vSAN in VMware Cloud Foundation 9.0](https://blogs.vmware.com/cloud-foundation/2025/06/17/announcing-availability-of-vsan-9-0/)

**Scope** — VCF 9.0 overview. Recheck source and target requirements. No measured throughput or recovery guarantees.

### Architecting VMware vSphere Kubernetes Service on VCF · Field Questions

Distribution of worker nodes across zones does not establish synchronous replication of a persistent volume across those zones. Plan failure recovery at the application and storage layers. A workload backup using Velero is separate from a Supervisor backup. Validate both procedures independently. [Architecting VMware vSphere Kubernetes Service on VCF · Field Questions](https://blogs.vmware.com/cloud-foundation/2026/06/09/architecting-vmware-vsphere-kubernetes-service-on-vcf-top-webinar-and-field-questions-answered/)

**Scope** — VCF 9.1 field guidance from June 2026. Verify storage class, backup tooling and supported topology.

### Stretched topologies using vSAN storage clusters in VCF 9.0

Draw the two data sites and a third witness site for a stretched vSAN storage cluster. A stretched compute cluster mounting this datastore does not require a second witness of its own. Align compute fault domains with the data sites so I/O can use the local path. If cross-site traffic increases, compare VM placement and site mapping. [Stretched topologies using vSAN storage clusters in VCF 9.0](https://blogs.vmware.com/cloud-foundation/2025/06/19/stretched-topologies-using-vsan-storage-clusters-in-vcf-9-0/)

**Scope** — This topology-specific example does not establish requirements for every stretched deployment.

### Operations in VMware Cloud Foundation 9.0

Active Findings surfaces issues matched against diagnostic signatures. Start with the affected object and timestamp, then compare metrics, logs and network flows before assigning cause. Supervisor and VKS monitoring use Telegraf to send inventory and metrics. If both disappear, test collection before assuming all guests failed. [Operations in VMware Cloud Foundation 9.0](https://blogs.vmware.com/cloud-foundation/2025/06/17/modern-infrastructure-operations-vcf-9-0/)

**Scope** — VCF 9.0 guidance. Verify release-specific configuration and licensing for the deployed build.

### Performance Best Practices for VMware vSphere 9.0

DRS has fewer placement options when CPU compatibility, affinity rules, destination networks or datastore visibility rule out hosts. Check these before increasing migration aggressiveness. EVC can expose a common CPU feature baseline across compatible generations. For a slow VM, compare physical CPU activity with device, kernel and guest-visible I/O latency in esxtop. Separate a slow storage path from host contention before moving the workload. [Performance Best Practices for VMware vSphere 9.0](https://www.vmware.com/docs/vsphere-esxi-vcenter-server-90-performance-best-practices)

**Scope** — Performance guidance for 9.0. Check current compatibility and measured workload baselines before acting on a threshold.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Planning exercise

A team plans host maintenance while storage capacity is tight. List the checks you would perform before moving workloads and the evidence you would gather afterward. Does the plan account for available space, the required failure tolerance and the time needed to restore policy compliance? Name a reason to defer maintenance.

### Worked investigation

A four-host cluster has 20 TiB usable per host before overhead. On the host to be serviced, 12 TiB must be relocated. The three destinations report 3, 4 and 6 TiB free.

1. Model a full evacuation. Recalculate with 2 TiB reserved for incoming writes. Draw the fault domains for both copies of a sample object and flag invalid destinations.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose one reversible change. Predict what will improve, then explain how to restore and verify the original state.

**Expected reasoning** — Thirteen TiB free leaves only one TiB after the move, or a deficit of one with growth. Even positive headroom cannot prove compliant placement. Defer maintenance until the precheck, placement and resynchronization results support it.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

1. A four-node cluster has enough free bytes. Why might a rebuild wait?
2. One host reports storage loss while peers remain healthy. What is the first comparison?
3. Does a mirror recover yesterday’s deleted file?

## Answers and reasoning

1. The policy may require an independent placement location unavailable during maintenance. Check remaining fault domains and object compliance.
2. Compare its storage interfaces and paths with a healthy host, including the effective frame size along each hop. A cluster-wide capacity purchase would not isolate this symptom.
3. Mirroring can propagate deletion. Use a retained recovery point and verify the restored file independently.

## Readiness checklist

- [ ] Explain [Architecture boundaries](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Growth patterns](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Storage types](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Original and Express architectures](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Data components](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Principal and supplemental storage](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Advanced services](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Datastore organization](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Supervisor storage](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Resilience design](#topic-10) and defend your choice using the evidence in the example.
- [ ] Explain [Sizing](#topic-11) and defend your choice using the evidence in the example.
- [ ] Explain [External array design](#topic-12) and defend your choice using the evidence in the example.
- [ ] Explain [Cluster creation](#topic-13) and defend your choice using the evidence in the example.
- [ ] Explain [Stretched deployment](#topic-14) and defend your choice using the evidence in the example.
- [ ] Explain [Two-node topology](#topic-15) and defend your choice using the evidence in the example.
- [ ] Explain [Protection readiness](#topic-16) and defend your choice using the evidence in the example.
- [ ] Explain [Domain on external storage](#topic-17) and defend your choice using the evidence in the example.
- [ ] Explain [Remote capacity](#topic-18) and defend your choice using the evidence in the example.
- [ ] Explain [Encryption boundaries](#topic-19) and defend your choice using the evidence in the example.
- [ ] Explain [File service deployment](#topic-20) and defend your choice using the evidence in the example.
- [ ] Explain [Block target service](#topic-21) and defend your choice using the evidence in the example.
- [ ] Explain [Protection policy](#topic-22) and defend your choice using the evidence in the example.
- [ ] Explain [Datastore setup](#topic-23) and defend your choice using the evidence in the example.
- [ ] Explain [Placement groups](#topic-24) and defend your choice using the evidence in the example.
- [ ] Explain [Cluster maintenance](#topic-25) and defend your choice using the evidence in the example.
- [ ] Explain [Stretched maintenance](#topic-26) and defend your choice using the evidence in the example.
- [ ] Explain [Storage policies](#topic-27) and defend your choice using the evidence in the example.
- [ ] Explain [Recovery planning](#topic-28) and defend your choice using the evidence in the example.
- [ ] Explain [Share configuration](#topic-29) and defend your choice using the evidence in the example.
- [ ] Explain [Target and LUN](#topic-30) and defend your choice using the evidence in the example.
- [ ] Explain [Array maintenance](#topic-31) and defend your choice using the evidence in the example.
- [ ] Explain [vSAN telemetry](#topic-32) and defend your choice using the evidence in the example.
- [ ] Explain [External telemetry](#topic-33) and defend your choice using the evidence in the example.
- [ ] Explain [vSAN diagnosis](#topic-34) and defend your choice using the evidence in the example.
- [ ] Explain [External diagnosis](#topic-35) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Architecture boundaries](#topic-1) | Hyperconverged infrastructure pools storage from compute hosts. Traditional designs often place storage on external systems. |
| [Growth patterns](#topic-2) | Workload growth can exhaust disk capacity while leaving CPU idle. |
| [Storage types](#topic-3) | NFS exposes files, iSCSI and Fibre Channel commonly carry block storage, NVMe defines a storage command interface and vSAN pools distributed resources. |
| [Original and Express architectures](#topic-4) | Original Storage Architecture uses disk groups with distinct cache and capacity roles. Express Storage Architecture organizes suitable devices into host storage pools. |
| [Data components](#topic-5) | A logical object can span components placed across multiple hosts and failure domains. |
| [Principal and supplemental storage](#topic-6) | Principal storage supports initial cluster creation. Supplemental storage adds a later consumption option. |
| [Advanced services](#topic-7) | Sharing, data protection and encryption solve different requirements. |
| [Datastore organization](#topic-8) | A datastore exposes usable storage. A datastore cluster groups compatible datastores for management and placement. |
| [Supervisor storage](#topic-9) | Namespace policy availability constrains storage choices for workloads. |
| [Resilience design](#topic-10) | A storage policy expresses protection requirements while topology determines whether placement can meet them. |
| [Sizing](#topic-11) | Logical demand, protection overhead, growth and maintenance reserve all consume capacity. |
| [External array design](#topic-12) | Availability depends on both storage controllers and independent host paths. |
| [Cluster creation](#topic-13) | A vSAN deployment combines eligible hosts, storage devices and a working storage network. |
| [Stretched deployment](#topic-14) | Data sites form distinct fault boundaries and an independent witness contributes to quorum. |
| [Two-node topology](#topic-15) | Two data nodes rely on a witness for arbitration. |
| [Protection readiness](#topic-16) | Data protection deployment establishes the service needed for future protection jobs. |
| [Domain on external storage](#topic-17) | A cluster using external principal storage needs consistent presentation during deployment. |
| [Remote capacity](#topic-18) | A storage cluster can provide datastore capacity to a different compute cluster. |
| [Encryption boundaries](#topic-19) | At-rest encryption protects stored content while in-transit protection covers data moving between endpoints. |
| [File service deployment](#topic-20) | File services expose shared files through managed endpoints. |
| [Block target service](#topic-21) | The target service enables block presentation to supported initiators. |
| [Protection policy](#topic-22) | A schedule controls how often recovery points are created while retention controls how long they remain. |
| [Datastore setup](#topic-23) | External datastore configuration connects hosts to an exported file system or block volume. |
| [Placement groups](#topic-24) | Datastore clusters provide a scope for placement decisions. |
| [Cluster maintenance](#topic-25) | Host maintenance can temporarily reduce available components or move data. |
| [Stretched maintenance](#topic-26) | Site locality and witness health affect maintenance safety. |
| [Storage policies](#topic-27) | Policy rules declare desired protection and placement for objects. |
| [Recovery planning](#topic-28) | A recovery plan connects protected objects, recovery points and application dependencies. |
| [Share configuration](#topic-29) | A file share defines an accessible path and client permissions. |
| [Target and LUN](#topic-30) | A target is a connection endpoint and a logical unit is the presented block device. |
| [Array maintenance](#topic-31) | External storage changes must be reflected consistently at the array and host layers. |
| [vSAN telemetry](#topic-32) | Health, latency and resynchronization measure different aspects of service. |
| [External telemetry](#topic-33) | Host-observed delay reflects several layers beyond the array. |
| [vSAN diagnosis](#topic-34) | Inaccessible objects, reduced redundancy and ongoing repair require different responses. |
| [External diagnosis](#topic-35) | Access failures can originate in the host, transport, export or presentation policy. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/storage-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [vSAN storage · HOL-2734-01-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Follow the vSAN entry. Compare the intended storage policy with reported compliance and list any unmet constraints. September 2026 crosswalk to VCF 9.1. Some earlier exercises were combined. Verify the selected module and compare procedures with the exam baseline. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
| [VCF 9.0 platform, Automation and Operations lab outlines](https://blogs.vmware.com/cloud-foundation/2025/06/19/vmware-cloud-foundation-9-0-hands-on-labs-dive-in-and-unlock-your-potential/) | Public VMware article with links to guided labs. Check registration and current catalog access. Select the matching module on installer and VPC design, tenant provisioning, vSAN monitoring or Supervisor. Document how you would verify one state change. June 2025 guide. Original labs were advertised as free. Find replacements in the September 2026 crosswalk. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
