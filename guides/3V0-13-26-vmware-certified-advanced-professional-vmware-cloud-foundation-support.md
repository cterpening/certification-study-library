---
exam_code: 3V0-13-26
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vcap-support-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Advanced Professional - VMware Cloud Foundation Support Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vcap-support-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — 3V0-13.26 · **Library key** — 3V0-13-26

**Preparation and eligibility** — The candidate profile emphasizes support and troubleshooting in complex VCF deployments. Confirm formal attainment requirements with Broadcom.

**VERIFY CURRENT.** Proctored through Pearson VUE. 60 items, 135-minute appointment and scaled passing score of 300. Section 5 repeats vSAN monitoring at 5.1 and 5.30. Both are preserved without inferring additional weighting. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vcap-support-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vcap-support-exam-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 5.1 · vSAN health](#topic-1)

- [Objective 5.2 · External storage monitoring](#topic-2)

- [Objective 5.3 · vSAN fault isolation](#topic-3)

- [Objective 5.4 · External storage recovery](#topic-4)

- [Objective 5.5 · Tool selection](#topic-5)

- [Objective 5.6 · Host isolation](#topic-6)

- [Objective 5.7 · vCenter diagnosis](#topic-7)

- [Objective 5.8 · Cluster diagnosis](#topic-8)

- [Objective 5.9 · VM incident](#topic-9)

- [Objective 5.10 · Domain optimization](#topic-10)

- [Objective 5.11 · VM optimization](#topic-11)

- [Objective 5.12 · Automation monitoring](#topic-12)

- [Objective 5.13 · Provider diagnosis](#topic-13)

- [Objective 5.14 · Organization diagnosis](#topic-14)

- [Objective 5.15 · Cluster provisioning](#topic-15)

- [Objective 5.16 · Registry trust](#topic-16)

- [Objective 5.17 · VKS upgrade recovery](#topic-17)

- [Objective 5.18 · Scaling clusters](#topic-18)

- [Objective 5.19 · Operations infrastructure](#topic-19)

- [Objective 5.20 · Configuration diagnosis](#topic-20)

- [Objective 5.21 · Network visibility](#topic-21)

- [Objective 5.22 · Workload troubleshooting](#topic-22)

- [Objective 5.23 · Log correlation](#topic-23)

- [Objective 5.24 · Alert diagnosis](#topic-24)

- [Objective 5.25 · NSX diagnostic tools](#topic-25)

- [Objective 5.26 · NSX infrastructure faults](#topic-26)

- [Objective 5.27 · Routing incidents](#topic-27)

- [Objective 5.28 · Equal-cost multipath](#topic-28)

- [Objective 5.29 · Logical packet walk](#topic-29)

- [Objective 5.30 · vSAN recovery monitoring](#topic-30)

## Decisions and failure modes

### 5.1 · vSAN health {#topic-1}

Cluster health and object compliance answer different questions. Check health, capacity and resynchronization together.

**Failure clue** — Healthy devices may host noncompliant objects.

**Try it** — Compare policy state with resync progress.

[Scope · Objective 5.1](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.2 · External storage monitoring {#topic-2}

Array and host observations cover separate parts of the storage path. Compare protocol-specific connectivity across hosts.

**Failure clue** — One failed path can hide behind redundancy.

**Try it** — Record path counts and datastore latency.

[Scope · Objective 5.2](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.3 · vSAN fault isolation {#topic-3}

Network partitions can affect object accessibility. Identify affected components before replacing devices.

**Failure clue** — Rebuilding during congestion adds pressure.

**Try it** — Compare fault domains, connectivity and repair state.

[Scope · Objective 5.3](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.4 · External storage recovery {#topic-4}

Shared failures suggest a common fabric or array dependency. Compare affected hosts with healthy peers.

**Failure clue** — An export permission issue can resemble a server outage.

**Try it** — Trace presentation, network reachability and mount status.

[Scope · Objective 5.4](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.5 · Tool selection {#topic-5}

Historical trends and live measurements provide different evidence. Start with Operations for scope and host counters for detail.

**Failure clue** — Unsynchronized timestamps misorder causes.

**Try it** — Build a timeline across two tools.

[Scope · Objective 5.5](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.6 · Host isolation {#topic-6}

An unavailable management connection may coexist with running guests. Verify guest availability and management connectivity independently.

**Failure clue** — Premature reboot interrupts healthy workloads.

**Try it** — Compare host console status with vCenter events.

[Scope · Objective 5.6](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.7 · vCenter diagnosis {#topic-7}

Inventory services depend on appliance health, naming and trust. Check appliance capacity and service status first.

**Failure clue** — A certificate failure resembles a network outage.

**Try it** — Compare name resolution, expiry and service timestamps.

[Scope · Objective 5.7](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.8 · Cluster diagnosis {#topic-8}

Placement decisions depend on eligibility and capacity. Inspect admission constraints and affinity rules.

**Failure clue** — Aggregate free memory can mask insufficient per-host capacity.

**Try it** — List eligible destinations for one VM.

[Scope · Objective 5.8](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.9 · VM incident {#topic-9}

Guest symptoms can originate in shared infrastructure. Compare nearby VMs before changing guest settings.

**Failure clue** — A single alarm can obscure storage latency.

**Try it** — Correlate guest timestamps with host counters.

[Scope · Objective 5.9](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.10 · Domain optimization {#topic-10}

Domain performance depends on load distribution and shared bottlenecks. Separate host saturation from datastore contention.

**Failure clue** — Migration within a shared bottleneck changes little.

**Try it** — Compare latency across hosts sharing storage.

[Scope · Objective 5.10](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.11 · VM optimization {#topic-11}

Scheduling delay and guest CPU demand are distinct. Examine ready time and reservations before adding vCPUs.

**Failure clue** — Oversizing constrains placement.

**Try it** — Compare response at equal request rates.

[Scope · Objective 5.11](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.12 · Automation monitoring {#topic-12}

Operations relies on a working collection path. Check integration freshness before inferring service failure.

**Failure clue** — Missing telemetry mimics idle service.

**Try it** — Compare portal activity with latest metrics.

[Scope · Objective 5.12](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.13 · Provider diagnosis {#topic-13}

Shared infrastructure failures may affect multiple organizations. Inspect provider tasks and region availability.

**Failure clue** — One tenant failure does not prove platform failure.

**Try it** — Compare equivalent requests across approved test tenants.

[Scope · Objective 5.13](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.14 · Organization diagnosis {#topic-14}

Project permissions, policies and quotas shape deployment eligibility. Inspect the first rejected request stage.

**Failure clue** — An approval delay resembles provisioning failure.

**Try it** — Trace user, project and requested allocation.

[Scope · Objective 5.14](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.15 · Cluster provisioning {#topic-15}

Supervisor readiness precedes tenant cluster creation. Inspect namespace events, quota and network pools.

**Failure clue** — Insufficient addresses stall node creation.

**Try it** — Compare requested nodes with allocatable capacity.

[Scope · Objective 5.15](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.16 · Registry trust {#topic-16}

Pull failures may reflect naming, trust or authorization. Read the precise failure before changing credentials.

**Failure clue** — Rotating secrets cannot repair an unknown certificate authority.

**Try it** — Check registry name, trust chain and secret scope.

[Scope · Objective 5.16](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.17 · VKS upgrade recovery {#topic-17}

Rolling replacement needs healthy nodes and spare resources. Resolve the failed condition before a supported retry.

**Failure clue** — Repeated retries conceal the original failure.

**Try it** — Record versions, pending nodes and disruption limits.

[Scope · Objective 5.17](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.18 · Scaling clusters {#topic-18}

Pod placement depends on requested resources and node capacity. Separate workload scaling from node expansion.

**Failure clue** — More replicas can deepen a scheduling backlog.

**Try it** — Compare pending requests with available node resources.

[Scope · Objective 5.18](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.19 · Operations infrastructure {#topic-19}

Collection, processing and presentation are distinct stages. Locate the earliest gap in incoming data.

**Failure clue** — A dashboard refresh cannot fix a failed collector.

**Try it** — Compare two monitored endpoints on one collector.

[Scope · Objective 5.19](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.20 · Configuration diagnosis {#topic-20}

Baseline differences identify change candidates. Reconcile drift with the service timeline.

**Failure clue** — An approved exception may be unrelated.

**Try it** — Compare one affected and unaffected object's settings.

[Scope · Objective 5.20](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.21 · Network visibility {#topic-21}

Flow information connects endpoints and communication patterns. Select source, destination and incident interval.

**Failure clue** — Absent records may reflect incomplete collection.

**Try it** — Verify collection before interpreting flow gaps.

[Scope · Objective 5.21](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.22 · Workload troubleshooting {#topic-22}

Workload health reflects compute, memory and storage pressure. Compare symptoms with dependent resources.

**Failure clue** — An oversized average hides brief contention.

**Try it** — Match guest delay with host and datastore peaks.

[Scope · Objective 5.22](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.23 · Log correlation {#topic-23}

Related events can span several components. Filter by object, request identifier and time.

**Failure clue** — Mixed time zones invert event order.

**Try it** — Normalize timestamps and locate the earliest error.

[Scope · Objective 5.23](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.24 · Alert diagnosis {#topic-24}

Conditions, policy scope and routing determine notification. Separate alert generation from message delivery.

**Failure clue** — A suppressed notification resembles a missing alert.

**Try it** — Check symptom state, effective policy and delivery history.

[Scope · Objective 5.24](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.25 · NSX diagnostic tools {#topic-25}

Use NSX Traceflow to inspect a logical path for a synthetic test packet. Compare the last expected hop with the reported observations. A path through the overlay cannot establish that a remote application accepted a connection. [Broadcom diagnostic guidance](https://knowledge.broadcom.com/external/article/406414/datapath-capture-to-diagnose-datapath-co.html)

Realized state describes configuration while path simulation models forwarding. Choose placement evidence or a packet walk by symptom.

**Failure clue** — Simulation alone cannot prove application health.

**Try it** — Compare expected path with observed telemetry.

[Scope · Objective 5.25](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.26 · NSX infrastructure faults {#topic-26}

Transport nodes require healthy management and tunnel connectivity. Check host preparation and tunnel endpoints separately.

**Failure clue** — Management reachability masks an overlay fault.

**Try it** — Compare affected hosts with a healthy peer.

[Scope · Objective 5.26](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.27 · Routing incidents {#topic-27}

Connectivity requires a viable path in each direction. Trace local gateway, advertised prefix and return route.

**Failure clue** — A missing reverse path looks like application timeout.

**Try it** — Document forward and reverse next hops.

[Scope · Objective 5.27](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.28 · Equal-cost multipath {#topic-28}

ECMP distributes flows over equivalent next hops. Compare several independent flows before judging balance.

**Failure clue** — One large flow may use a single path.

**Try it** — Compare route costs with per-path counters.

[Scope · Objective 5.28](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.29 · Logical packet walk {#topic-29}

Simulation follows logical forwarding and filtering decisions. Use representative endpoints and protocol details.

**Failure clue** — A modeled path may differ from live traffic.

**Try it** — Identify the first unexpected hop and corroborating log.

[Scope · Objective 5.29](https://docs.broadcom.com/doc/vcap-support-exam-guide)

### 5.30 · vSAN recovery monitoring {#topic-30}

The outline repeats the vSAN monitoring objective. Use the second pass to verify recovery across time.

**Failure clue** — A cleared alarm can precede complete resynchronization.

**Try it** — Check object health, remaining repair work and normal latency.

[Scope · Objective 5.30](https://docs.broadcom.com/doc/vcap-support-exam-guide)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

### Planning a Successful VMware Cloud Foundation 9.0 Deployment

A workload domain owns its vCenter boundary. One management domain anchors each instance and additional VI domains separate workload management. Instances can share fleet services. Contrast a cluster fault, loss of one vCenter and failure of a shared identity service before deciding the impact. Fleet management covers certificate and password management, configuration, licensing and lifecycle. [Planning a Successful VMware Cloud Foundation 9.0 Deployment](https://blogs.vmware.com/cloud-foundation/2025/07/28/planning-a-successful-vmware-cloud-foundation-9-0-deployment/)

**Scope** — VCF 9.0 guidance. Verify release-specific configuration and licensing for the deployed build.

### Deployment Pathways for VMware Cloud Foundation 9

Decide which management environment should survive. Compare creating a new instance with using an existing vCenter for the management domain or bringing one under an existing instance as a workload domain. Record the current NSX topology and datastore type before choosing a pathway. [Deployment Pathways for VMware Cloud Foundation 9](https://blogs.vmware.com/cloud-foundation/2025/07/03/vcf-9-0-deployment-pathways/)

**Scope** — Recheck convergence and import prerequisites separately against the installer build. Avoid using launch-era minimums as sizing targets.

### Self-service networking with Virtual Private Clouds

Project administrators allocate resources to VPCs. A private subnet is scoped to its VPC. Private Transit Gateway extends scope to the project, while public mode supports reachability from the physical network. If a workload receives an address but cannot reach a peer, compare the two subnet scopes before diagnosing address exhaustion. Check routing and policy separately. [Self-service networking with Virtual Private Clouds](https://blogs.vmware.com/cloud-foundation/2025/06/25/self-service-networking-with-virtual-private-clouds/)

**Scope** — VCF 9.0 guidance. Verify release-specific configuration and licensing for the deployed build.

### Mastering namespaces in VCF, vSphere Kubernetes Service and VCF Automation

Trace a request from membership in an Automation project to its vSphere Supervisor namespace and then to a Kubernetes namespace inside a provisioned VKS cluster. Infrastructure capacity and Kubernetes permissions are separate checks. A developer with pod permissions may still need an infrastructure administrator to change the enclosing resource allocation. [Mastering namespaces in VCF, vSphere Kubernetes Service and VCF Automation](https://blogs.vmware.com/cloud-foundation/2026/03/05/the-hierarchy-of-modern-infrastructure-mastering-namespaces-in-vmware-cloud-foundation-vsphere-kubernetes-service-and-vcf-automation/)

**Scope** — Conceptual hierarchy. Verify 9.0 UI and entitlement rules separately. Do not infer access to Automation from a VVF license.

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

Following a maintenance window, one group of users cannot provision workloads. Prepare a support handoff comparing one failed request with a successful request from an unaffected group. Could another engineer reconstruct the incident from timestamps, request identifiers, recent changes and sanitized errors? Separate observed facts from your leading hypothesis.

### Worked investigation

A successful request and a failed request use the same image and zone. Only the failing group has a quota of 20 CPU units with 18 already consumed. Each request needs four.

1. Compare identities, entitlements, usage and placement in sequence. Test the hypothesis by modeling a two-unit request and a second run after one allocation is released.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose one reversible change. Predict what will improve, then explain how to restore and verify the original state.

**Expected reasoning** — Four units exceed the available two. A smaller request can fit the quota but still needs eligible placement. Check the rejection event and reservation timing before asking an owner to change the quota.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

1. A vSAN warning appears immediately after maintenance. Which evidence would justify waiting?
2. Two projects use the same image. Only one fails. What comparison narrows the fault?
3. Traceflow suggests a valid route but the application still times out. Why?

## Answers and reasoning

1. Check object availability, policy compliance and whether resynchronization is progressing. A stalled repair or inaccessible object needs escalation.
2. Compare entitlement, placement, quota and recent changes for the failed organization against the successful one. Shared image failure is a weaker initial explanation.
3. A logical path does not validate the server listener, application health or every physical hop. Compare with observed connection and service evidence.

## Readiness checklist

- [ ] Explain [vSAN health](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [External storage monitoring](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [vSAN fault isolation](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [External storage recovery](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Tool selection](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Host isolation](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [vCenter diagnosis](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Cluster diagnosis](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [VM incident](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Domain optimization](#topic-10) and defend your choice using the evidence in the example.
- [ ] Explain [VM optimization](#topic-11) and defend your choice using the evidence in the example.
- [ ] Explain [Automation monitoring](#topic-12) and defend your choice using the evidence in the example.
- [ ] Explain [Provider diagnosis](#topic-13) and defend your choice using the evidence in the example.
- [ ] Explain [Organization diagnosis](#topic-14) and defend your choice using the evidence in the example.
- [ ] Explain [Cluster provisioning](#topic-15) and defend your choice using the evidence in the example.
- [ ] Explain [Registry trust](#topic-16) and defend your choice using the evidence in the example.
- [ ] Explain [VKS upgrade recovery](#topic-17) and defend your choice using the evidence in the example.
- [ ] Explain [Scaling clusters](#topic-18) and defend your choice using the evidence in the example.
- [ ] Explain [Operations infrastructure](#topic-19) and defend your choice using the evidence in the example.
- [ ] Explain [Configuration diagnosis](#topic-20) and defend your choice using the evidence in the example.
- [ ] Explain [Network visibility](#topic-21) and defend your choice using the evidence in the example.
- [ ] Explain [Workload troubleshooting](#topic-22) and defend your choice using the evidence in the example.
- [ ] Explain [Log correlation](#topic-23) and defend your choice using the evidence in the example.
- [ ] Explain [Alert diagnosis](#topic-24) and defend your choice using the evidence in the example.
- [ ] Explain [NSX diagnostic tools](#topic-25) and defend your choice using the evidence in the example.
- [ ] Explain [NSX infrastructure faults](#topic-26) and defend your choice using the evidence in the example.
- [ ] Explain [Routing incidents](#topic-27) and defend your choice using the evidence in the example.
- [ ] Explain [Equal-cost multipath](#topic-28) and defend your choice using the evidence in the example.
- [ ] Explain [Logical packet walk](#topic-29) and defend your choice using the evidence in the example.
- [ ] Explain [vSAN recovery monitoring](#topic-30) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [vSAN health](#topic-1) | Cluster health and object compliance answer different questions. |
| [External storage monitoring](#topic-2) | Array and host observations cover separate parts of the storage path. |
| [vSAN fault isolation](#topic-3) | Network partitions can affect object accessibility. |
| [External storage recovery](#topic-4) | Shared failures suggest a common fabric or array dependency. |
| [Tool selection](#topic-5) | Historical trends and live measurements provide different evidence. |
| [Host isolation](#topic-6) | An unavailable management connection may coexist with running guests. |
| [vCenter diagnosis](#topic-7) | Inventory services depend on appliance health, naming and trust. |
| [Cluster diagnosis](#topic-8) | Placement decisions depend on eligibility and capacity. |
| [VM incident](#topic-9) | Guest symptoms can originate in shared infrastructure. |
| [Domain optimization](#topic-10) | Domain performance depends on load distribution and shared bottlenecks. |
| [VM optimization](#topic-11) | Scheduling delay and guest CPU demand are distinct. |
| [Automation monitoring](#topic-12) | Operations relies on a working collection path. |
| [Provider diagnosis](#topic-13) | Shared infrastructure failures may affect multiple organizations. |
| [Organization diagnosis](#topic-14) | Project permissions, policies and quotas shape deployment eligibility. |
| [Cluster provisioning](#topic-15) | Supervisor readiness precedes tenant cluster creation. |
| [Registry trust](#topic-16) | Pull failures may reflect naming, trust or authorization. |
| [VKS upgrade recovery](#topic-17) | Rolling replacement needs healthy nodes and spare resources. |
| [Scaling clusters](#topic-18) | Pod placement depends on requested resources and node capacity. |
| [Operations infrastructure](#topic-19) | Collection, processing and presentation are distinct stages. |
| [Configuration diagnosis](#topic-20) | Baseline differences identify change candidates. |
| [Network visibility](#topic-21) | Flow information connects endpoints and communication patterns. |
| [Workload troubleshooting](#topic-22) | Workload health reflects compute, memory and storage pressure. |
| [Log correlation](#topic-23) | Related events can span several components. |
| [Alert diagnosis](#topic-24) | Conditions, policy scope and routing determine notification. |
| [NSX diagnostic tools](#topic-25) | Realized state describes configuration while path simulation models forwarding. |
| [NSX infrastructure faults](#topic-26) | Transport nodes require healthy management and tunnel connectivity. |
| [Routing incidents](#topic-27) | Connectivity requires a viable path in each direction. |
| [Equal-cost multipath](#topic-28) | ECMP distributes flows over equivalent next hops. |
| [Logical packet walk](#topic-29) | Simulation follows logical forwarding and filtering decisions. |
| [vSAN recovery monitoring](#topic-30) | The outline repeats the vSAN monitoring objective. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vcap-support-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [vSphere performance · HOL-2704-03-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Compare processor demand with storage latency. Explain what a host counter can and cannot establish about guest response. September 2026 crosswalk to VCF 9.1. Some earlier exercises were combined. Verify the selected module and compare procedures with the exam baseline. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
| [vSphere performance workshop · HOL-2637-09-VCF-L](https://blogs.vmware.com/cloud-foundation/2025/08/18/new-performance-hands-on-labs-for-vcf-9-0-at-vmware-explore-2025/) | Public VMware article with links to guided labs. Check registration and current catalog access. Compare a workload benchmark with host-level esxtop readings. Decide which observation could isolate a slow storage path. August 2025 outline. Look for the successor HOL-2704-03-VCF-L and confirm current contents. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
