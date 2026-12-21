---
exam_code: 2V0-15-25
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Professional - VMware Cloud Foundation Support Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Credential or exam identifier** — 2V0-15.25 · **Library key** — 2V0-15-25

**Preparation and eligibility** — Candidate profile describes two years in IT including one year supporting VCF components.

**VERIFY CURRENT.** Pearson VUE proctored, 135-minute appointment, 60 items, scaled pass score 300. Check credential requirements separately. No objective weights given. Only section 5. Verify conversion terminology and supported versions. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 5.1 · Deployment and fleet membership](#topic-1)

- [Objective 5.2 · Upgrade versus conversion](#topic-2)

- [Objective 5.3 · Domain expansion and import](#topic-3)

- [Objective 5.4 · Fleet identity and trust](#topic-4)

- [Objective 5.5 · License scope and expiry](#topic-5)

- [Objective 5.6 · Compute failure boundaries](#topic-6)

- [Objective 5.7 · Storage fault isolation](#topic-7)

- [Objective 5.8 · Distributed and routed networking](#topic-8)

- [Objective 5.9 · Observability during incidents](#topic-9)

- [Objective 5.10 · Automation request diagnosis](#topic-10)

## Decisions and failure modes

### 5.1 · Deployment and fleet membership {#topic-1}

Initial installation establishes the management environment. A later instance addition or removal changes fleet membership and shared dependencies. If existing instances work, compare the new instance’s names, clock, reachability and registration state before changing fleet services.

**Failure clue** — One installation step failed after resources were already allocated.

**Try it** — Compare deployment records with current inventory and mark what a retry might create twice.

[Scope · Objective 5.1](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide)

### 5.2 · Upgrade versus conversion {#topic-2}

Moving a VCF 5.x environment to 9.0 starts with an existing control plane. Bringing vSphere into VCF begins with a different inventory and ownership model. Determine the actual source build and supported transition before interpreting a readiness error.

**Failure clue** — A component version is supported individually but absent from the proposed transition path.

**Try it** — Compare installed versions and dependencies to the approved path, then isolate the first failed prerequisite.

[Scope · Objective 5.2](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide)

### 5.3 · Domain expansion and import {#topic-3}

Domain creation, cluster membership, ESX host membership and isolated imports have different scopes. Check domain-level dependencies before adding a cluster and evacuation capacity before removing a host.

**Failure clue** — An imported environment exists in vCenter but its isolated domain registration is incomplete.

**Try it** — Compare source inventory, target network and storage mappings, remaining placement capacity and last successful task.

[Scope · Objective 5.3](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide)

### 5.4 · Fleet identity and trust {#topic-4}

Certificate issuance, password rotation and identity federation use separate trust relationships. For a renewal failure compare certificate signing request names, authority configuration, imported chain and renewal history before investigating Identity Broker roles.

**Failure clue** — A service stopped authenticating immediately after credential rotation while interactive access still works.

**Try it** — Build a timeline of certificate, password and broker changes using public certificate metadata and redacted audit events.

[Scope · Objective 5.4](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide)

### 5.5 · License scope and expiry {#topic-5}

An entitlement defines available rights while assignment associates them with managed resources. Validity dates define a separate boundary. For a newly added component, compare product coverage, assigned quantity and expiry before assuming insufficient capacity.

**Failure clue** — Other components remain licensed while the latest addition is unassigned.

**Try it** — Reconcile the component list with assigned rights and expiration dates, documenting any unmatched resource.

[Scope · Objective 5.5](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide)

### 5.6 · Compute failure boundaries {#topic-6}

A VM symptom may arise from its configuration, an ESX host, cluster policy or the vCenter management path. Compare peers on the same host, then peers in another cluster before altering placement rules.

**Failure clue** — Running VMs still answer requests while vCenter inventory is stale.

**Try it** — Align VM events, host health, cluster admission decisions and vCenter task timestamps to locate the first discrepancy.

[Scope · Objective 5.6](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide)

### 5.7 · Storage fault isolation {#topic-7}

vSAN object health depends on placement and communication. A stretched cluster also involves intersite connectivity and witness visibility. Check site and object health before comparing supplemental storage paths. Inspect iSCSI sessions, NFS exports or Fibre Channel visibility according to protocol.

**Failure clue** — A single host loses access while other hosts still see the datastore.

**Try it** — Build a host-by-datastore matrix and compare failing paths with peer paths, object compliance and resynchronization state.

[Scope · Objective 5.7](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide)

### 5.8 · Distributed and routed networking {#topic-8}

A distributed switch connects hosts while NSX constructs logical networks, gateways and services within the intended routing context. Separate local switching from gateway and return routing, then check DHCP or VPN state within the affected virtual private cloud (VPC).

**Failure clue** — Local traffic works but a single VPC cannot reach a remote service.

**Try it** — Trace one authorized test flow through port group, segment, gateway and return path, comparing the failing tenant with a working peer.

[Scope · Objective 5.8](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide)

### 5.9 · Observability during incidents {#topic-9}

Operations, network telemetry and logs offer independent views of a shared incident. Collection failure can resemble service recovery. Check integration health before correlating network observations and application events in Observability Workbench.

**Failure clue** — A flat chart begins exactly when log ingestion stops.

**Try it** — Create a time-bounded dashboard, report and alert for the affected object. Document the approved Log Assist bundle and upload process without sharing sensitive data.

[Scope · Objective 5.9](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide)

### 5.10 · Automation request diagnosis {#topic-10}

A deployment crosses identity, organization settings, regional capacity and Supervisor readiness boundaries. Check Identity Broker access and VM-App or All-App organization settings before comparing provider region, VPC, regional networks, library image, storage and VM classes.

**Failure clue** — Only one organization fails to deploy an image that another can use.

**Try it** — Compare two sanitized request histories and mark the first difference in authorization, placement or provisioning.

[Scope · Objective 5.10](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide)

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

Several provisioning requests stalled after a maintenance window, while existing workloads still respond. Build a timeline from the last success, the first failed task and the maintenance record. Can you identify the first failed dependency, separate provisioning impact from runtime impact and explain which evidence to preserve before retrying?

### Worked investigation

An import fails after name resolution succeeds. A certificate was rotated at 09:00. The failing request uses an alias absent from its names. The existing management connection still works.

1. Draw the two client paths. List each requested name, certificate identity, issuer and last connection time. Compare a fresh connection using the intended name with a fresh connection through the alias.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Reverse the simulated change and show which observations return to baseline.

**Expected reasoning** — A persistent connection is weak evidence about a new handshake. Failure limited to the alias supports a name mismatch. Preserve the failure, correct the name or identity through the supported process and repeat without disabling verification.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

Cover the explanations above. For each situation, choose the next check and explain what result would change your decision.

1. One installation step failed after resources were already allocated.
2. A component version is supported individually but absent from the proposed transition path.
3. An imported environment exists in vCenter but its isolated domain registration is incomplete.
4. A service stopped authenticating immediately after credential rotation while interactive access still works.
5. Other components remain licensed while the latest addition is unassigned.
6. Running VMs still answer requests while vCenter inventory is stale.
7. A single host loses access while other hosts still see the datastore.
8. Local traffic works but a single VPC cannot reach a remote service.
9. A flat chart begins exactly when log ingestion stops.
10. Only one organization fails to deploy an image that another can use.

## Answers and reasoning

1. Compare deployment records with current inventory and mark what a retry might create twice. If existing instances work, compare the new instance’s names, clock, reachability and registration state before changing fleet services.
2. Compare installed versions and dependencies to the approved path, then isolate the first failed prerequisite. Determine the actual source build and supported transition before interpreting a readiness error.
3. Compare source inventory, target network and storage mappings, remaining placement capacity and last successful task. Check domain-level dependencies before adding a cluster and evacuation capacity before removing a host.
4. Build a timeline of certificate, password and broker changes using public certificate metadata and redacted audit events. For a renewal failure compare certificate signing request names, authority configuration, imported chain and renewal history before investigating Identity Broker roles.
5. Reconcile the component list with assigned rights and expiration dates, documenting any unmatched resource. For a newly added component, compare product coverage, assigned quantity and expiry before assuming insufficient capacity.
6. Align VM events, host health, cluster admission decisions and vCenter task timestamps to locate the first discrepancy. Compare peers on the same host, then peers in another cluster before altering placement rules.
7. Build a host-by-datastore matrix and compare failing paths with peer paths, object compliance and resynchronization state. Check site and object health before comparing supplemental storage paths. Inspect iSCSI sessions, NFS exports or Fibre Channel visibility according to protocol.
8. Trace one authorized test flow through port group, segment, gateway and return path, comparing the failing tenant with a working peer. Separate local switching from gateway and return routing, then check DHCP or VPN state within the affected virtual private cloud (VPC).
9. Create a time-bounded dashboard, report and alert for the affected object. Document the approved Log Assist bundle and upload process without sharing sensitive data. Check integration health before correlating network observations and application events in Observability Workbench.
10. Compare two sanitized request histories and mark the first difference in authorization, placement or provisioning. Check Identity Broker access and VM-App or All-App organization settings before comparing provider region, VPC, regional networks, library image, storage and VM classes.

## Readiness checklist

- [ ] Explain [Deployment and fleet membership](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Upgrade versus conversion](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Domain expansion and import](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Fleet identity and trust](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [License scope and expiry](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Compute failure boundaries](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Storage fault isolation](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Distributed and routed networking](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Observability during incidents](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Automation request diagnosis](#topic-10) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Deployment and fleet membership](#topic-1) | Initial installation establishes the management environment. A later instance addition or removal changes fleet membership and shared dependencies. |
| [Upgrade versus conversion](#topic-2) | Moving a VCF 5.x environment to 9.0 starts with an existing control plane. Bringing vSphere into VCF begins with a different inventory and ownership model. |
| [Domain expansion and import](#topic-3) | Domain creation, cluster membership, ESX host membership and isolated imports have different scopes. |
| [Fleet identity and trust](#topic-4) | Certificate issuance, password rotation and identity federation use separate trust relationships. |
| [License scope and expiry](#topic-5) | An entitlement defines available rights while assignment associates them with managed resources. Validity dates define a separate boundary. |
| [Compute failure boundaries](#topic-6) | A VM symptom may arise from its configuration, an ESX host, cluster policy or the vCenter management path. |
| [Storage fault isolation](#topic-7) | vSAN object health depends on placement and communication. A stretched cluster also involves intersite connectivity and witness visibility. |
| [Distributed and routed networking](#topic-8) | A distributed switch connects hosts while NSX constructs logical networks, gateways and services within the intended routing context. |
| [Observability during incidents](#topic-9) | Operations, network telemetry and logs offer independent views of a shared incident. Collection failure can resemble service recovery. |
| [Automation request diagnosis](#topic-10) | A deployment crosses identity, organization settings, regional capacity and Supervisor readiness boundaries. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vmware-cloud-foundation-support-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [Troubleshooting with VCF Operations · HOL-2711-02-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware lab index with links to browser exercises. Verify sign-in and availability. Trace a symptom across metrics and identify the first affected dependency. The September 2026 catalog lists VCF 9.1 successors. Compare steps against the 9.0 exam version. No lab executed. | About 45–90 minutes for one guided task and notes (library estimate) |
| [VMware Cloud Foundation 9.0 lab descriptions](https://blogs.vmware.com/cloud-foundation/2025/06/19/vmware-cloud-foundation-9-0-hands-on-labs-dive-in-and-unlock-your-potential/) | Public article. VMware described the original self-paced labs as free. Compare the installer and network lab with the Operations exercise on health, flows and storage. For vSphere, focus on cluster images and lifecycle management. June 2025 index. Use the newer catalog for replacement IDs. A VCF lab does not establish VVF entitlement. | About 10–15 minutes to compare the five outlines (library estimate) |
| [vSphere performance tools workshop outline](https://blogs.vmware.com/cloud-foundation/2025/08/18/new-performance-hands-on-labs-for-vcf-9-0-at-vmware-explore-2025/) | Public VMware Explore article Compare the scope of a workload benchmark with host-level esxtop measurements. Write down how the two data sets could disagree. August 2025 workshop. Availability of the original environment is unconfirmed. | About 15–25 minutes to review the three lab descriptions and plan a measurement (library estimate) |
