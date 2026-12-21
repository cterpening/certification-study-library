---
exam_code: 3V0-12-26
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vcap-architect-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Advanced Professional - VMware Cloud Foundation Architect Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vcap-architect-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — 3V0-12.26 · **Library key** — 3V0-12-26

**Preparation and eligibility** — The candidate profile emphasizes multi-region or multi-organization VCF private cloud design. Confirm formal attainment requirements with Broadcom.

**VERIFY CURRENT.** Proctored through Pearson VUE. 60 items, 135-minute appointment and scaled passing score of 300. Only sections 1–3 have testable objectives. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vcap-architect-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vcap-architect-exam-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 1.1 · Business and technical needs](#topic-1)

- [Objective 1.2 · Design evidence](#topic-2)

- [Objective 1.3 · AMPRS](#topic-3)

- [Objective 1.4 · Decision records](#topic-4)

- [Objective 1.5 · Validation strategy](#topic-5)

- [Objective 2.1 · Architecture boundaries](#topic-6)

- [Objective 2.2 · Support and guidance](#topic-7)

- [Objective 2.3 · Advanced services](#topic-8)

- [Objective 3.1 · Requirements discovery](#topic-9)

- [Objective 3.2 · Conceptual model](#topic-10)

- [Objective 3.3 · Logical model](#topic-11)

- [Objective 3.4 · Physical model](#topic-12)

- [Objective 3.5 · Availability](#topic-13)

- [Objective 3.6 · Manageability](#topic-14)

- [Objective 3.7 · Performance](#topic-15)

- [Objective 3.8 · Recoverability](#topic-16)

- [Objective 3.9 · Security architecture](#topic-17)

- [Objective 3.10 · Identity strategy](#topic-18)

- [Objective 3.11 · Consumption model](#topic-19)

- [Objective 3.12 · Monitoring design](#topic-20)

## Decisions and failure modes

### 1.1 · Business and technical needs {#topic-1}

Sales continuity describes value while a recovery target defines service behavior. Translate impact into measurable criteria.

**Failure clue** — Buying extra hosts alone proves nothing.

**Try it** — Trace one target to its sponsor.

[Scope · Objective 1.1](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 1.2 · Design evidence {#topic-2}

Requirements are mandatory, assumptions unverified, constraints limiting and risks uncertain. Assign a validation owner to each assumption.

**Failure clue** — Unconfirmed bandwidth becomes a hidden constraint.

**Try it** — Classify an expiring lease and a possible outage.

[Scope · Objective 1.2](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 1.3 · AMPRS {#topic-3}

Availability concerns uptime, manageability operational effort, performance responsiveness, recoverability restoration and security protection. Prioritize by business impact.

**Failure clue** — Replication can preserve corrupt data.

**Try it** — Rate a second site against all five qualities.

[Scope · Objective 1.3](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 1.4 · Decision records {#topic-4}

A design decision links a requirement to alternatives and consequences. Justify dedicated domains through isolation needs.

**Failure clue** — A preferred topology hides operational costs.

**Try it** — Write one rejected option and revisit trigger.

[Scope · Objective 1.4](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 1.5 · Validation strategy {#topic-5}

An acceptance test defines inputs, expected results and proof. Agree thresholds before testing.

**Failure clue** — A successful ping misses service degradation.

**Try it** — Design a timed application recovery rehearsal.

[Scope · Objective 1.5](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 2.1 · Architecture boundaries {#topic-6}

Clusters pool hosts, domains separate vCenter management, instances share fleet services. Choose a boundary matching failure tolerance.

**Failure clue** — Multiple clusters may share identity dependencies.

**Try it** — Mark the impact of losing a fleet service.

[Scope · Objective 2.1](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 2.2 · Support and guidance {#topic-7}

Supported means within published limits while recommended reflects design guidance. Verify compatibility before documenting an exception.

**Failure clue** — Two supported versions may be incompatible together.

**Try it** — List release evidence for each pairing.

[Scope · Objective 2.2](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 2.3 · Advanced services {#topic-8}

Optional capabilities extend basic infrastructure for specific workloads. Match service needs to entitlement and operations skills.

**Failure clue** — Licensing alone cannot supply capacity.

**Try it** — Record prerequisites and fallback for a requested add-on.

[Scope · Objective 2.3](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 3.1 · Requirements discovery {#topic-9}

Operational history reveals peaks and recovery dependencies. Interview service owners alongside operators.

**Failure clue** — Average demand obscures month-end peaks.

**Try it** — Write an acceptance threshold for peak demand.

[Scope · Objective 3.1](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 3.2 · Conceptual model {#topic-10}

A conceptual diagram connects consumers, services and dependencies. Represent data residency before choosing sites.

**Failure clue** — Hardware details can obscure trust boundaries.

**Try it** — Trace an order from customer to archive.

[Scope · Objective 3.2](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 3.3 · Logical model {#topic-11}

Logical designs map functions to domains, networks and policy boundaries. Separate management access from tenant access.

**Failure clue** — Shared services can bridge otherwise isolated domains.

**Try it** — Draw authentication and storage dependencies.

[Scope · Objective 3.3](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 3.4 · Physical model {#topic-12}

Physical design maps logical roles to hosts, racks, ports and sites. Distribute redundant components across independent infrastructure.

**Failure clue** — Two uplinks can terminate on one switch.

**Try it** — Simulate loss of a rack on paper.

[Scope · Objective 3.4](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 3.5 · Availability {#topic-13}

Redundancy works only with surviving resources. Reserve headroom for the specified failure.

**Failure clue** — Maintenance plus failure exceeds planned capacity.

**Try it** — Subtract the largest failure domain from usable capacity.

[Scope · Objective 3.5](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 3.6 · Manageability {#topic-14}

Shared fleet operations centralize lifecycle and configuration work. Assign responsibility for each service boundary.

**Failure clue** — An unmanaged certificate can interrupt several domains.

**Try it** — Document renewal authority and escalation.

[Scope · Objective 3.6](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 3.7 · Performance {#topic-15}

Latency, throughput and concurrency describe different service needs. Size to measured peaks and percentile latency.

**Failure clue** — Aggregate throughput can hide slow transactions.

**Try it** — Compare peak and steady-state response curves.

[Scope · Objective 3.7](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 3.8 · Recoverability {#topic-16}

RPO limits data loss while RTO limits restoration time. Match backup frequency and recovery order to each target.

**Failure clue** — A restore may depend on unavailable DNS.

**Try it** — Time a mock restore including identity recovery.

[Scope · Objective 3.8](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 3.9 · Security architecture {#topic-17}

Trust boundaries separate data, administration and consumers. Allow narrowly documented dependencies.

**Failure clue** — Shared administrative identities weaken accountability.

**Try it** — Trace and justify each cross-boundary flow.

[Scope · Objective 3.9](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 3.10 · Identity strategy {#topic-18}

Authentication establishes identity while role bindings determine authority. Define separate operator and tenant groups.

**Failure clue** — Central identity failure may lock out responders.

**Try it** — Design an audited emergency access rehearsal.

[Scope · Objective 3.10](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 3.11 · Consumption model {#topic-19}

Projects and governed templates translate capacity into approved requests. Select quotas, approvals and expiry by service class.

**Failure clue** — Unused deployments retain resources.

**Try it** — Trace request, approval, provisioning and reclamation.

[Scope · Objective 3.11](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

### 3.12 · Monitoring design {#topic-20}

Service health depends on metrics, events and collection quality. Map each alert to an owner and action.

**Failure clue** — Silent collectors mimic healthy systems.

**Try it** — Specify a freshness alarm and test event.

[Scope · Objective 3.12](https://docs.broadcom.com/doc/vcap-architect-exam-guide)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

### Planning a Successful VMware Cloud Foundation 9.0 Deployment

A workload domain owns its vCenter boundary. One management domain anchors each instance and additional VI domains separate workload management. Instances can share fleet services. Contrast a cluster fault, loss of one vCenter and failure of a shared identity service before deciding the impact. Fleet management covers certificate and password management, configuration, licensing and lifecycle. [Planning a Successful VMware Cloud Foundation 9.0 Deployment](https://blogs.vmware.com/cloud-foundation/2025/07/28/planning-a-successful-vmware-cloud-foundation-9-0-deployment/)

**Scope** — VCF 9.0 guidance. Verify release-specific configuration and licensing for the deployed build.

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

Design a private cloud for two teams with different availability targets. Compare a shared capacity pool with separate failure domains and record the trade-off. Trace each design choice to an availability requirement. If one site fails, what capacity remains and which assumptions still need testing?

### Worked investigation

A critical service can lose 15 minutes of writes and must resume within 45 minutes. Copies run every 30 minutes. Recovery takes 10 minutes for identity, 20 for data and 12 for application startup, sequentially.

1. Draw the dependency graph and compute recovery margins. Add five minutes of verification and a shared identity failure. Recommend a change to each missed target.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose one reversible change. Predict what will improve, then explain how to restore and verify the original state.

**Expected reasoning** — The copy interval alone can lose almost 30 minutes of work. Recovery initially takes 42 minutes but reaches 47 with testing. Reduce the protected interval and remove or shorten a measured critical-path step. Rehearse an end-to-end transaction.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

1. A requirement specifies four hosts. How do you classify it?
2. Can two regions share one identity endpoint and still meet a regional-loss target?
3. The recovery budget is 60 minutes and sequential phases take 12, 21 and 31. What should change?

## Answers and reasoning

1. Ask whether the sponsor requires four physical units or an availability outcome. A fixed purchase can be a constraint while availability should have its own acceptance test.
2. Only if the identity service remains available to the surviving region. Rehearse a fresh login after losing the endpoint’s region.
3. The total is 64 minutes before verification. Shorten the critical path or safely overlap independent phases and time another rehearsal.

## Readiness checklist

- [ ] Explain [Business and technical needs](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Design evidence](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [AMPRS](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Decision records](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Validation strategy](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Architecture boundaries](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Support and guidance](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Advanced services](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Requirements discovery](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Conceptual model](#topic-10) and defend your choice using the evidence in the example.
- [ ] Explain [Logical model](#topic-11) and defend your choice using the evidence in the example.
- [ ] Explain [Physical model](#topic-12) and defend your choice using the evidence in the example.
- [ ] Explain [Availability](#topic-13) and defend your choice using the evidence in the example.
- [ ] Explain [Manageability](#topic-14) and defend your choice using the evidence in the example.
- [ ] Explain [Performance](#topic-15) and defend your choice using the evidence in the example.
- [ ] Explain [Recoverability](#topic-16) and defend your choice using the evidence in the example.
- [ ] Explain [Security architecture](#topic-17) and defend your choice using the evidence in the example.
- [ ] Explain [Identity strategy](#topic-18) and defend your choice using the evidence in the example.
- [ ] Explain [Consumption model](#topic-19) and defend your choice using the evidence in the example.
- [ ] Explain [Monitoring design](#topic-20) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Business and technical needs](#topic-1) | Sales continuity describes value while a recovery target defines service behavior. |
| [Design evidence](#topic-2) | Requirements are mandatory, assumptions unverified, constraints limiting and risks uncertain. |
| [AMPRS](#topic-3) | Availability concerns uptime, manageability operational effort, performance responsiveness, recoverability restoration and security protection. |
| [Decision records](#topic-4) | A design decision links a requirement to alternatives and consequences. |
| [Validation strategy](#topic-5) | An acceptance test defines inputs, expected results and proof. |
| [Architecture boundaries](#topic-6) | Clusters pool hosts, domains separate vCenter management, instances share fleet services. |
| [Support and guidance](#topic-7) | Supported means within published limits while recommended reflects design guidance. |
| [Advanced services](#topic-8) | Optional capabilities extend basic infrastructure for specific workloads. |
| [Requirements discovery](#topic-9) | Operational history reveals peaks and recovery dependencies. |
| [Conceptual model](#topic-10) | A conceptual diagram connects consumers, services and dependencies. |
| [Logical model](#topic-11) | Logical designs map functions to domains, networks and policy boundaries. |
| [Physical model](#topic-12) | Physical design maps logical roles to hosts, racks, ports and sites. |
| [Availability](#topic-13) | Redundancy works only with surviving resources. |
| [Manageability](#topic-14) | Shared fleet operations centralize lifecycle and configuration work. |
| [Performance](#topic-15) | Latency, throughput and concurrency describe different service needs. |
| [Recoverability](#topic-16) | RPO limits data loss while RTO limits restoration time. |
| [Security architecture](#topic-17) | Trust boundaries separate data, administration and consumers. |
| [Identity strategy](#topic-18) | Authentication establishes identity while role bindings determine authority. |
| [Consumption model](#topic-19) | Projects and governed templates translate capacity into approved requests. |
| [Monitoring design](#topic-20) | Service health depends on metrics, events and collection quality. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vcap-architect-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [Capacity planning · HOL-2711-08-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Compare projected growth with surviving capacity after a host outage. Record a design trade-off and its acceptance test. September 2026 crosswalk to VCF 9.1. Some earlier exercises were combined. Verify the selected module and compare procedures with the exam baseline. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
| [VCF 9.0 platform, Automation and Operations lab outlines](https://blogs.vmware.com/cloud-foundation/2025/06/19/vmware-cloud-foundation-9-0-hands-on-labs-dive-in-and-unlock-your-potential/) | Public VMware article with links to guided labs. Check registration and current catalog access. Select the matching module on installer and VPC design, tenant provisioning, vSAN monitoring or Supervisor. Document how you would verify one state change. June 2025 guide. Original labs were advertised as free. Find replacements in the September 2026 crosswalk. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
