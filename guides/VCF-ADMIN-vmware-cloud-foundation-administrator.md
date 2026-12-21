---
exam_code: VCF-ADMIN
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Professional - VMware Cloud Foundation Administrator Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Credential or exam identifier** — 2V0-17.25 · **Library key** — VCF-ADMIN

**Preparation and eligibility** — Candidate profile suggests one year in IT and at least six months with VCF or its components.

**VERIFY CURRENT.** Pearson VUE proctored, 135-minute appointment, 60 items, scaled pass score 300. Check credential requirements separately. No objective weights given. Only sections 2 and 4 have testable objectives. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 2.1 · Private cloud value](#topic-1)

- [Objective 2.2 · Hosts, clusters and virtual machines](#topic-2)

- [Objective 2.3 · Storage architecture and policy](#topic-3)

- [Objective 2.4 · Network connectivity](#topic-4)

- [Objective 2.5 · Supervisor and Kubernetes](#topic-5)

- [Objective 4.1 · From infrastructure to a workload domain](#topic-6)

- [Objective 4.2 · Fleet administration](#topic-7)

- [Objective 4.3 · Operations evidence](#topic-8)

- [Objective 4.4 · Governed automation](#topic-9)

## Decisions and failure modes

### 2.1 · Private cloud value {#topic-1}

A private cloud combines pooled resources with governed service delivery for an organization. Offer a standard development environment when teams repeat the same manual build.

**Failure clue** — Infrastructure is virtualized but every request still requires individual sizing and approvals.

**Try it** — Compare provisioning effort, waiting time and reclamation for one manual and one catalog request.

[Scope · Objective 2.1](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide)

### 2.2 · Hosts, clusters and virtual machines {#topic-2}

ESX runs workloads and vCenter provides a management view across hosts. Cluster policy shapes placement and mobility. Choose a compatible cluster, datastore and network before deploying a virtual machine (VM).

**Failure clue** — A VM starts on one host but lacks network connectivity on another.

**Try it** — In a lab compare eligible hosts, inspect VM settings and follow the deployment task through the first power-on.

[Scope · Objective 2.2](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide)

### 2.3 · Storage architecture and policy {#topic-3}

vSAN combines host storage under object policies. Architecture choice affects hardware compatibility and layout, while resilience and efficiency affect usable space. Compare Express Storage Architecture (ESA) and Original Storage Architecture (OSA) support for the available hardware before forming the cluster.

**Failure clue** — Raw capacity looks ample but the policy lacks enough independent placement locations.

**Try it** — Inventory devices and failure domains, then inspect policy compliance and usable capacity for a test object.

[Scope · Objective 2.3](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide)

### 2.4 · Network connectivity {#topic-4}

A virtual fabric connects endpoints, routing joins networks and network services support clients. For an application in another subnet, map its segment, uplink, gateway, return route and required address services.

**Failure clue** — Local peers are reachable but remote clients lack a return path.

**Try it** — Draw both directions of a test connection and identify where each address is learned and forwarded.

[Scope · Objective 2.4](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide)

### 2.5 · Supervisor and Kubernetes {#topic-5}

Supervisor exposes infrastructure services to authorized consumers. A VMware vSphere Kubernetes Service (VKS) cluster has its own lifecycle and workload configuration. Choose a deployment model with suitable network reachability, storage policy and namespace access before adding optional services.

**Failure clue** — A user can list a namespace but cannot provision the requested persistent volume.

**Try it** — Compare assigned roles, core and optional services, VM classes, storage and address availability against one cluster request.

[Scope · Objective 2.5](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide)

### 4.1 · From infrastructure to a workload domain {#topic-6}

The deployment model determines which management components already exist and which platform services still need provisioning. Validate the management foundation before assigning gateway connectivity, domain storage and Supervisor resources.

**Failure clue** — The platform is reachable but a new workload domain lacks a viable routed network.

**Try it** — Mark deployment dependencies, then verify a test namespace can reach its intended network and use assigned storage.

[Scope · Objective 4.1](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide)

### 4.2 · Fleet administration {#topic-7}

Fleet inventory makes lifecycle, licensing and trust decisions visible across instances. Authentication and role assignment solve different problems. Before importing an existing vCenter, check supported versions, identity mapping, certificate trust, password ownership and license scope.

**Failure clue** — An imported system appears in inventory but a service account cannot complete a lifecycle task.

**Try it** — Inspect import checks and effective permissions, then record renewal owners, credential rotation dependencies and the next maintenance check.

[Scope · Objective 4.2](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide)

### 4.3 · Operations evidence {#topic-8}

A metric changes over time, a property describes an object and a log records an event. Operations cluster layout and collection coverage determine which evidence is available. Combine application latency with vSAN, network and component health views. Use policies to flag compliance drift and alert the accountable team.

**Failure clue** — A change in alert volume coincides with a collector outage rather than a workload change.

**Try it** — Verify collection freshness and Health and Diagnostics results, correlate a log event with a metric, then share a dashboard and export a report for the same time range.

[Scope · Objective 4.3](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide)

### 4.4 · Governed automation {#topic-9}

The provider makes regional infrastructure, networks and library content available. Organization administrators select permitted resources and enforce request policies. Map Automation service placement, region, tenant network and content library before attaching a business approval extension to a Supervisor service request.

**Failure clue** — A published image is visible but the organization lacks a suitable network or policy grant.

**Try it** — Compare two tenant requests, check placement and approval records, and verify only authorized content can be deployed.

[Scope · Objective 4.4](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide)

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

A team wants a vSAN policy that tolerates one failure. Sketch how you would check placement, available capacity and cluster health before applying the policy to a pilot workload. What evidence would show the workload actually meets its policy after the change? Include policy compliance, outstanding resynchronization and remaining capacity.

### Worked investigation

A pool has 30 TiB free, three healthy fault domains and a planned outage in one domain. A pilot requests 12 TiB of new logical storage with two mirrored copies.

1. Model the two copies, add 3 TiB of growth per copy, then repeat with one placement domain unavailable. Identify what the arithmetic omits.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Reverse the simulated change and show which observations return to baseline.

**Expected reasoning** — Initial data uses about 24 TiB. Growth brings the illustrative total to 30 TiB before overhead, repair space or snapshots. Capacity alone cannot guarantee valid placement. Defer the rollout until both tests pass.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

Cover the explanations above. For each situation, choose the next check and explain what result would change your decision.

1. Infrastructure is virtualized but every request still requires individual sizing and approvals.
2. A VM starts on one host but lacks network connectivity on another.
3. Raw capacity looks ample but the policy lacks enough independent placement locations.
4. Local peers are reachable but remote clients lack a return path.
5. A user can list a namespace but cannot provision the requested persistent volume.
6. The platform is reachable but a new workload domain lacks a viable routed network.
7. An imported system appears in inventory but a service account cannot complete a lifecycle task.
8. A change in alert volume coincides with a collector outage rather than a workload change.
9. A published image is visible but the organization lacks a suitable network or policy grant.

## Answers and reasoning

1. Compare provisioning effort, waiting time and reclamation for one manual and one catalog request. Offer a standard development environment when teams repeat the same manual build.
2. In a lab compare eligible hosts, inspect VM settings and follow the deployment task through the first power-on. Choose a compatible cluster, datastore and network before deploying a virtual machine (VM).
3. Inventory devices and failure domains, then inspect policy compliance and usable capacity for a test object. Compare Express Storage Architecture (ESA) and Original Storage Architecture (OSA) support for the available hardware before forming the cluster.
4. Draw both directions of a test connection and identify where each address is learned and forwarded. For an application in another subnet, map its segment, uplink, gateway, return route and required address services.
5. Compare assigned roles, core and optional services, VM classes, storage and address availability against one cluster request. Choose a deployment model with suitable network reachability, storage policy and namespace access before adding optional services.
6. Mark deployment dependencies, then verify a test namespace can reach its intended network and use assigned storage. Validate the management foundation before assigning gateway connectivity, domain storage and Supervisor resources.
7. Inspect import checks and effective permissions, then record renewal owners, credential rotation dependencies and the next maintenance check. Before importing an existing vCenter, check supported versions, identity mapping, certificate trust, password ownership and license scope.
8. Verify collection freshness and Health and Diagnostics results, correlate a log event with a metric, then share a dashboard and export a report for the same time range. Combine application latency with vSAN, network and component health views. Use policies to flag compliance drift and alert the accountable team.
9. Compare two tenant requests, check placement and approval records, and verify only authorized content can be deployed. Map Automation service placement, region, tenant network and content library before attaching a business approval extension to a Supervisor service request.

## Readiness checklist

- [ ] Explain [Private cloud value](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Hosts, clusters and virtual machines](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Storage architecture and policy](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Network connectivity](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Supervisor and Kubernetes](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [From infrastructure to a workload domain](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Fleet administration](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Operations evidence](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Governed automation](#topic-9) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Private cloud value](#topic-1) | A private cloud combines pooled resources with governed service delivery for an organization. |
| [Hosts, clusters and virtual machines](#topic-2) | ESX runs workloads and vCenter provides a management view across hosts. Cluster policy shapes placement and mobility. |
| [Storage architecture and policy](#topic-3) | vSAN combines host storage under object policies. Architecture choice affects hardware compatibility and layout, while resilience and efficiency affect usable space. |
| [Network connectivity](#topic-4) | A virtual fabric connects endpoints, routing joins networks and network services support clients. |
| [Supervisor and Kubernetes](#topic-5) | Supervisor exposes infrastructure services to authorized consumers. A VMware vSphere Kubernetes Service (VKS) cluster has its own lifecycle and workload configuration. |
| [From infrastructure to a workload domain](#topic-6) | The deployment model determines which management components already exist and which platform services still need provisioning. |
| [Fleet administration](#topic-7) | Fleet inventory makes lifecycle, licensing and trust decisions visible across instances. Authentication and role assignment solve different problems. |
| [Operations evidence](#topic-8) | A metric changes over time, a property describes an object and a log records an event. Operations cluster layout and collection coverage determine which evidence is available. |
| [Governed automation](#topic-9) | The provider makes regional infrastructure, networks and library content available. Organization administrators select permitted resources and enforce request policies. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vmware-cloud-foundation-administrator-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [Getting started with VCF Operations · HOL-2711-01-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware lab index with links to browser exercises. Verify sign-in and availability. Find the network and storage views and identify how a warning would affect maintenance readiness. The September 2026 catalog lists VCF 9.1 successors. Compare steps against the 9.0 exam version. No lab executed. | About 45–90 minutes for one guided task and notes (library estimate) |
| [VMware Cloud Foundation 9.0 lab descriptions](https://blogs.vmware.com/cloud-foundation/2025/06/19/vmware-cloud-foundation-9-0-hands-on-labs-dive-in-and-unlock-your-potential/) | Public article. VMware described the original self-paced labs as free. Compare the installer and network lab with the Operations exercise on health, flows and storage. For vSphere, focus on cluster images and lifecycle management. June 2025 index. Use the newer catalog for replacement IDs. A VCF lab does not establish VVF entitlement. | About 10–15 minutes to compare the five outlines (library estimate) |
