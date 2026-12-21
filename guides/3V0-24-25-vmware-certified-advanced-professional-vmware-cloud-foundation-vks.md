---
exam_code: 3V0-24-25
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Advanced Professional - VMware Cloud Foundation VKS Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — 3V0-24.25 · **Library key** — 3V0-24-25

**Preparation and eligibility** — The VKS candidate profile describes six to twelve months with VKS and experience with Kubernetes, containers and YAML. This is a candidate profile. Confirm credential requirements with Broadcom.

**VERIFY CURRENT.** 60 items in a 135-minute appointment. Passing scaled score of 300. Verify current scheduling details. Check the compatibility matrix for the Supervisor, VKS release, networking mode and add-ons. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 1.1 · Compute boundaries](#topic-1)

- [Objective 1.2 · Kubernetes building blocks](#topic-2)

- [Objective 1.3 · Reference layout](#topic-3)

- [Objective 2.1 · Supervisor capabilities](#topic-4)

- [Objective 2.2 · Supervisor connectivity](#topic-5)

- [Objective 2.3 · Persistent storage across zones](#topic-6)

- [Objective 2.4 · Identity and permissions](#topic-7)

- [Objective 2.5 · Release distribution](#topic-8)

- [Objective 2.6 · Cluster network trust](#topic-9)

- [Objective 3.1 · Load balancer sizing](#topic-10)

- [Objective 3.2 · Namespace networks](#topic-11)

- [Objective 3.3 · Ingress and egress](#topic-12)

- [Objective 3.4 · Enablement sequence](#topic-13)

- [Objective 3.5 · Service mesh](#topic-14)

- [Objective 4.1 · Deploying the network model](#topic-15)

- [Objective 4.2 · Namespace placement](#topic-16)

- [Objective 4.3 · Workload types](#topic-17)

- [Objective 4.4 · Add-on lifecycle](#topic-18)

- [Objective 4.5 · Cluster operations](#topic-19)

- [Objective 4.6 · Rolling changes](#topic-20)

- [Objective 4.7 · Autoscaler lifecycle](#topic-21)

- [Objective 4.8 · Package delivery](#topic-22)

- [Objective 4.9 · Snapshot handling](#topic-23)

- [Objective 4.10 · Supervisor service upgrade](#topic-24)

- [Objective 4.11 · Volume strategy](#topic-25)

- [Objective 4.12 · Application layout](#topic-26)

- [Objective 4.13 · Velero recovery](#topic-27)

- [Objective 4.14 · YAML changes](#topic-28)

- [Objective 5.1 · Provisioning triage](#topic-29)

- [Objective 5.2 · Resource prerequisites](#topic-30)

- [Objective 5.3 · Image pull diagnosis](#topic-31)

- [Objective 5.4 · Upgrade recovery](#topic-32)

- [Objective 5.5 · Performance diagnosis](#topic-33)

## Decisions and failure modes

### 1.1 · Compute boundaries {#topic-1}

A virtual machine includes a guest operating system while containers generally share a host kernel. Choose a VM for a dependency on a particular guest kernel.

**Failure clue** — Packaging a program does not remove kernel dependencies.

**Try it** — Classify a legacy appliance and a stateless API by isolation needs.

[Scope · Objective 1.1](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 1.2 · Kubernetes building blocks {#topic-2}

Controllers reconcile desired state, Services provide stable access and claims request storage. Helm packages manifests while a mesh governs service communications. Choose the layer that owns the change.

**Failure clue** — A successful chart installation does not prove workload readiness.

**Try it** — Trace a chart value into a workload, Service and backing volume.

[Scope · Objective 1.2](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 1.3 · Reference layout {#topic-3}

Distributed switching, NSX services and zones address connectivity and placement at different levels. Select a supported topology from isolation and availability requirements.

**Failure clue** — A zone name alone cannot provide independent infrastructure.

**Try it** — Draw a failure boundary and identify shared upstream dependencies.

[Scope · Objective 1.3](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 2.1 · Supervisor capabilities {#topic-4}

Supervisor exposes infrastructure services through a Kubernetes interface. Match available services and topology to workload requirements.

**Failure clue** — A registered service can still lack a namespace entitlement.

**Try it** — List the prerequisites for a test namespace to consume one service.

[Scope · Objective 2.1](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 2.2 · Supervisor connectivity {#topic-5}

Distributed switch networks, NSX segments and VPCs represent different network designs. Pair the chosen model with supported load balancing and address ranges.

**Failure clue** — A usable management network does not guarantee workload endpoint access.

**Try it** — Trace API and application paths independently.

[Scope · Objective 2.2](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 2.3 · Persistent storage across zones {#topic-6}

A policy links storage requirements to compatible backing resources. Check zone accessibility before scheduling a persistent workload.

**Failure clue** — A pod can move to a zone where its volume cannot attach.

**Try it** — Map a persistent claim and candidate nodes to the same storage topology.

[Scope · Objective 2.3](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 2.4 · Identity and permissions {#topic-7}

Authentication identifies a user while role bindings authorize specific operations. Use scoped external identities for routine work and reserve admin credentials for controlled recovery.

**Failure clue** — An authenticated user can still be forbidden to create clusters.

**Try it** — Compare permitted actions for a developer and platform operator.

[Scope · Objective 2.4](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 2.5 · Release distribution {#topic-8}

Content libraries supply release artifacts through synchronization or local import. Use a verified import process when disconnected from upstream repositories.

**Failure clue** — A catalog entry can exist before its payload is available.

**Try it** — Match target release, artifact availability and compatibility before provisioning.

[Scope · Objective 2.5](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 2.6 · Cluster network trust {#topic-9}

A container network interface connects pods while NSX supplies infrastructure connectivity. TLS validates endpoint identity. Check route and certificate trust separately.

**Failure clue** — A reachable endpoint can present a certificate for another name.

**Try it** — Match the advertised endpoint to its certificate names and trusted issuer.

[Scope · Objective 2.6](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 3.1 · Load balancer sizing {#topic-10}

Control endpoints and application Services compete for addresses and processing capacity. Include peak connections, throughput and upgrade overlap in sizing.

**Failure clue** — An undersized address pool can leave new Services pending despite spare CPU.

**Try it** — Budget 12 active and three temporary addresses against a pool of 14.

[Scope · Objective 3.1](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 3.2 · Namespace networks {#topic-11}

A namespace network shapes address allocation, reachability and isolation. Choose a shared or separated design according to tenant communication needs and supported options.

**Failure clue** — Overlapping ranges complicate routed communication.

**Try it** — Compare a shared development environment with two isolated tenants.

[Scope · Objective 3.2](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 3.3 · Ingress and egress {#topic-12}

Incoming service access and outbound dependency access use different paths. Plan external listener, backend, outbound gateway and return route independently.

**Failure clue** — A public endpoint may work while outbound image pulls fail.

**Try it** — Draw a client request and an outbound registry request with their replies.

[Scope · Objective 3.3](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 3.4 · Enablement sequence {#topic-13}

Supervisor enablement depends on eligible compute, networking, storage and management services. Complete dependency checks before provisioning and entitlement.

**Failure clue** — Creating workloads before control services settle obscures root causes.

**Try it** — Order prechecks, enablement, readiness checks and a namespace smoke test.

[Scope · Objective 3.4](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 3.5 · Service mesh {#topic-14}

A mesh applies common communication policy and telemetry between services. Start with a small pair of services and explicit identity expectations.

**Failure clue** — Changing trust requirements everywhere at once can disrupt existing calls.

**Try it** — Compare a pilot request and its telemetry before and after policy rollout.

[Scope · Objective 3.5](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.1 · Deploying the network model {#topic-15}

Supervisor construction requires consistent network selections, endpoint ranges and load balancing. Validate NSX VPC, segment or distributed switch support and Avi prerequisites for the chosen combination.

**Failure clue** — Mixing incompatible configuration choices can block endpoint creation.

**Try it** — Prepare a build sheet and confirm an allocated API address responds.

[Scope · Objective 4.1](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.2 · Namespace placement {#topic-16}

A vSphere namespace scopes resource access while zones describe placement boundaries. Assign eligible classes, storage policies and permissions together.

**Failure clue** — Adding quota cannot make an unavailable class visible.

**Try it** — Compare effective resources for two namespaces in different zones.

[Scope · Objective 4.2](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.3 · Workload types {#topic-17}

Supervisor pods and VM Service expose different workload objects and lifecycles. Choose a supported pod for a containerized job or a VM for guest-managed software.

**Failure clue** — A VM image cannot stand in for a container image.

**Try it** — Map each workload to its image, resource specification and readiness signal.

[Scope · Objective 4.3](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.4 · Add-on lifecycle {#topic-18}

Supervisor add-ons introduce controllers and external dependencies such as registry or DNS infrastructure. Inventory consumers before removing Harbor or external-dns.

**Failure clue** — Deleting an add-on can leave dependent deployments unable to pull or resolve images.

**Try it** — Prepare installation, readiness, migration and removal checks.

[Scope · Objective 4.4](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.5 · Cluster operations {#topic-19}

Cluster specifications express desired topology while status reports reconciliation. Confirm the kubectl or VCF CLI context before creating, scaling or deleting resources.

**Failure clue** — A correct request sent to the wrong namespace affects the wrong environment.

**Try it** — Compare desired and ready worker counts and document persistent data ownership before cleanup.

[Scope · Objective 4.5](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.6 · Rolling changes {#topic-20}

A rolling update replaces capacity in stages while current workloads continue serving. Budget temporary capacity and respect disruption constraints.

**Failure clue** — A blocked eviction can stall a node replacement.

**Try it** — Model a three-replica service requiring two available instances and check each replacement gate.

[Scope · Objective 4.6](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.7 · Autoscaler lifecycle {#topic-21}

Workload scaling adjusts replicas while node scaling changes scheduling capacity. Choose a compatible autoscaler and measurable signal with lower and upper bounds.

**Failure clue** — Missing measurements can prevent an otherwise valid scaling decision.

**Try it** — Compare scaling events for a demand spike before and after an upgrade.

[Scope · Objective 4.7](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.8 · Package delivery {#topic-22}

A package repository provides installable definitions and a registry supplies artifacts. Verify version compatibility, registry trust and scoped access before installation.

**Failure clue** — An indexed package may reference an inaccessible private image.

**Try it** — Follow a package version to its image and identify the credential reference without exposing it.

[Scope · Objective 4.8](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.9 · Snapshot handling {#topic-23}

A volume snapshot captures a point in time using supported storage capabilities. Check snapshot class, readiness and retention before relying on recovery.

**Failure clue** — A successful request may still be waiting for storage completion.

**Try it** — Restore into a separate claim and compare a known test file.

[Scope · Objective 4.9](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.10 · Supervisor service upgrade {#topic-24}

Service versions can depend on platform and workload versions. Check supported ordering and recovery options before changing a service.

**Failure clue** — A healthy Supervisor does not guarantee each add-on reconciled.

**Try it** — Compare service conditions and a representative consumer before and after the upgrade.

[Scope · Objective 4.10](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.11 · Volume strategy {#topic-25}

Dynamic provisioning creates backing storage for a claim while static provisioning uses a prepared volume. Choose a class supporting the intended access and expansion behavior.

**Failure clue** — A larger requested size may exceed provider or filesystem capabilities.

**Try it** — Compare requested capacity, bound volume size and application-visible space.

[Scope · Objective 4.11](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.12 · Application layout {#topic-26}

A deployment may combine pods, VM dependencies, an ingress controller and private images. Separate artifact access from runtime traffic and publish only intended endpoints.

**Failure clue** — An ingress rule without a functioning controller cannot route a request.

**Try it** — Trace the registry pull and a client request through separate diagrams.

[Scope · Objective 4.12](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.13 · Velero recovery {#topic-27}

Velero can store backup metadata externally and use configured mechanisms for volume data. Define which namespaces and persistent content must survive cluster loss.

**Failure clue** — Recovering object definitions alone may leave empty data.

**Try it** — Restore an isolated workload and verify a known record plus application readiness.

[Scope · Objective 4.13](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 4.14 · YAML changes {#topic-28}

Key nesting and value types determine which fields the API receives. Edit the intended resource specification and compare the rendered difference against its schema.

**Failure clue** — Misplaced indentation can attach a setting to the wrong object.

**Try it** — Validate a proposed worker-count change and verify the resulting desired and ready states.

[Scope · Objective 4.14](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 5.1 · Provisioning triage {#topic-29}

Namespace admission, Supervisor reconciliation and workload cluster startup have separate status signals. Find the earliest failed condition before attempting another request.

**Failure clue** — Later timeouts can hide an initial permissions problem.

**Try it** — Order events for one failed request and compare them with a successful namespace.

[Scope · Objective 5.1](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 5.2 · Resource prerequisites {#topic-30}

A plan depends on an eligible class, available release image, storage and network capacity. Check each referenced object within the requesting namespace.

**Failure clue** — Global inventory visibility can obscure a missing local assignment.

**Try it** — Mark each dependency present, authorized and usable before retrying.

[Scope · Objective 5.2](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 5.3 · Image pull diagnosis {#topic-31}

A registry request depends on name resolution, transport, certificate trust, authentication and a valid image reference. Use event details to distinguish unknown authority from denied access or missing tags.

**Failure clue** — Rotating credentials cannot repair an invalid certificate chain.

**Try it** — Classify three sample errors and identify the next evidence needed for each.

[Scope · Objective 5.3](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 5.4 · Upgrade recovery {#topic-32}

An interrupted rollout can leave control components and workers on different versions. Preserve status and determine the last successful stage before a supported retry.

**Failure clue** — Blind restarts can reduce availability or discard useful evidence.

**Try it** — Identify the blocked node, remediation prerequisite and healthy state required to resume.

[Scope · Objective 5.4](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

### 5.5 · Performance diagnosis {#topic-33}

Resource requests influence scheduling while observed load and latency reveal pressure. Distinguish insufficient nodes from insufficient replicas or a slow dependency.

**Failure clue** — Scaling replicas against a saturated database can increase contention.

**Try it** — Compare response time, pending pods and utilization under the same test load.

[Scope · Objective 5.5](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

### Operationalizing VMware Avi Load Balancer with VCF 9.1

Trace controller deployment in VCF Operations, Supervisor registration and the service engine group template through to a VKS cluster using Avi Kubernetes Operator. Separate the cluster integration check from the application exposure check. An installed controller alone does not show that an ingress routes traffic. [Operationalizing VMware Avi Load Balancer with VCF 9.1](https://blogs.vmware.com/load-balancing/2026/07/14/operationalizing-avi-with-vcf-9-1/)

**Scope** — VCF 9.1 workflow published July 2026. Confirm VKS compatibility, entitlements and Avi version before assuming automatic setup.

### Architecting VMware vSphere Kubernetes Service on VCF · Field Questions

Distribution of worker nodes across zones does not establish synchronous replication of a persistent volume across those zones. Plan failure recovery at the application and storage layers. A workload backup using Velero is separate from a Supervisor backup. Validate both procedures independently. [Architecting VMware vSphere Kubernetes Service on VCF · Field Questions](https://blogs.vmware.com/cloud-foundation/2026/06/09/architecting-vmware-vsphere-kubernetes-service-on-vcf-top-webinar-and-field-questions-answered/)

**Scope** — VCF 9.1 field guidance from June 2026. Verify storage class, backup tooling and supported topology.

### Mastering namespaces in VCF, vSphere Kubernetes Service and VCF Automation

Trace a request from membership in an Automation project to its vSphere Supervisor namespace and then to a Kubernetes namespace inside a provisioned VKS cluster. Infrastructure capacity and Kubernetes permissions are separate checks. A developer with pod permissions may still need an infrastructure administrator to change the enclosing resource allocation. [Mastering namespaces in VCF, vSphere Kubernetes Service and VCF Automation](https://blogs.vmware.com/cloud-foundation/2026/03/05/the-hierarchy-of-modern-infrastructure-mastering-namespaces-in-vmware-cloud-foundation-vsphere-kubernetes-service-and-vcf-automation/)

**Scope** — Conceptual hierarchy. Verify 9.0 UI and entitlement rules separately. Do not infer access to Automation from a VVF license.

### Operations in VMware Cloud Foundation 9.0

Active Findings surfaces issues matched against diagnostic signatures. Start with the affected object and timestamp, then compare metrics, logs and network flows before assigning cause. Supervisor and VKS monitoring use Telegraf to send inventory and metrics. If both disappear, test collection before assuming all guests failed. [Operations in VMware Cloud Foundation 9.0](https://blogs.vmware.com/cloud-foundation/2025/06/17/modern-infrastructure-operations-vcf-9-0/)

**Scope** — VCF 9.0 guidance. Verify release-specific configuration and licensing for the deployed build.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Planning exercise

A Kubernetes deployment requests six replicas but only four become ready. Draw a decision tree that separates scheduling problems from application startup failures. Which pod events would show that a replica never reached a node? For a scheduled pod, identify the readiness evidence you would examine next.

### Worked investigation

Six replicas each request two CPU units. Two nodes offer five allocatable units each with no other workloads. Four pods are running and two remain pending.

1. Place whole pods on the two nodes. Compare adding two units to just one node with adding a third node offering four units. Repeat with one running container failing a readiness probe.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose one reversible change. Predict what will improve, then explain how to restore and verify the original state.

**Expected reasoning** — Each original node fits two pods with one unit left. Adding two units to one node fits only one more. A four-unit node fits both. A scheduled but unready container calls for probe and application checks rather than new capacity.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

1. A pod is pending with spare CPU but no volume. What evidence matters?
2. Why might an API client list a namespace but fail to deploy a cluster?
3. An upgrade succeeded but the service has no usable endpoints. Is rollback the first step?

## Answers and reasoning

1. Inspect the claim, storage class, topology and binding events. Additional compute cannot satisfy an unavailable storage policy.
2. Reading and creating require different permissions. Check create rights, assigned classes and quotas before blaming networking.
3. Inspect readiness, selectors and endpoint membership first. Separate workload health from cluster version before choosing a rollback.

## Readiness checklist

- [ ] Explain [Compute boundaries](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Kubernetes building blocks](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Reference layout](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Supervisor capabilities](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Supervisor connectivity](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Persistent storage across zones](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Identity and permissions](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Release distribution](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Cluster network trust](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Load balancer sizing](#topic-10) and defend your choice using the evidence in the example.
- [ ] Explain [Namespace networks](#topic-11) and defend your choice using the evidence in the example.
- [ ] Explain [Ingress and egress](#topic-12) and defend your choice using the evidence in the example.
- [ ] Explain [Enablement sequence](#topic-13) and defend your choice using the evidence in the example.
- [ ] Explain [Service mesh](#topic-14) and defend your choice using the evidence in the example.
- [ ] Explain [Deploying the network model](#topic-15) and defend your choice using the evidence in the example.
- [ ] Explain [Namespace placement](#topic-16) and defend your choice using the evidence in the example.
- [ ] Explain [Workload types](#topic-17) and defend your choice using the evidence in the example.
- [ ] Explain [Add-on lifecycle](#topic-18) and defend your choice using the evidence in the example.
- [ ] Explain [Cluster operations](#topic-19) and defend your choice using the evidence in the example.
- [ ] Explain [Rolling changes](#topic-20) and defend your choice using the evidence in the example.
- [ ] Explain [Autoscaler lifecycle](#topic-21) and defend your choice using the evidence in the example.
- [ ] Explain [Package delivery](#topic-22) and defend your choice using the evidence in the example.
- [ ] Explain [Snapshot handling](#topic-23) and defend your choice using the evidence in the example.
- [ ] Explain [Supervisor service upgrade](#topic-24) and defend your choice using the evidence in the example.
- [ ] Explain [Volume strategy](#topic-25) and defend your choice using the evidence in the example.
- [ ] Explain [Application layout](#topic-26) and defend your choice using the evidence in the example.
- [ ] Explain [Velero recovery](#topic-27) and defend your choice using the evidence in the example.
- [ ] Explain [YAML changes](#topic-28) and defend your choice using the evidence in the example.
- [ ] Explain [Provisioning triage](#topic-29) and defend your choice using the evidence in the example.
- [ ] Explain [Resource prerequisites](#topic-30) and defend your choice using the evidence in the example.
- [ ] Explain [Image pull diagnosis](#topic-31) and defend your choice using the evidence in the example.
- [ ] Explain [Upgrade recovery](#topic-32) and defend your choice using the evidence in the example.
- [ ] Explain [Performance diagnosis](#topic-33) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Compute boundaries](#topic-1) | A virtual machine includes a guest operating system while containers generally share a host kernel. |
| [Kubernetes building blocks](#topic-2) | Controllers reconcile desired state, Services provide stable access and claims request storage. Helm packages manifests while a mesh governs service communications. |
| [Reference layout](#topic-3) | Distributed switching, NSX services and zones address connectivity and placement at different levels. |
| [Supervisor capabilities](#topic-4) | Supervisor exposes infrastructure services through a Kubernetes interface. |
| [Supervisor connectivity](#topic-5) | Distributed switch networks, NSX segments and VPCs represent different network designs. |
| [Persistent storage across zones](#topic-6) | A policy links storage requirements to compatible backing resources. |
| [Identity and permissions](#topic-7) | Authentication identifies a user while role bindings authorize specific operations. |
| [Release distribution](#topic-8) | Content libraries supply release artifacts through synchronization or local import. |
| [Cluster network trust](#topic-9) | A container network interface connects pods while NSX supplies infrastructure connectivity. TLS validates endpoint identity. |
| [Load balancer sizing](#topic-10) | Control endpoints and application Services compete for addresses and processing capacity. |
| [Namespace networks](#topic-11) | A namespace network shapes address allocation, reachability and isolation. |
| [Ingress and egress](#topic-12) | Incoming service access and outbound dependency access use different paths. |
| [Enablement sequence](#topic-13) | Supervisor enablement depends on eligible compute, networking, storage and management services. |
| [Service mesh](#topic-14) | A mesh applies common communication policy and telemetry between services. |
| [Deploying the network model](#topic-15) | Supervisor construction requires consistent network selections, endpoint ranges and load balancing. |
| [Namespace placement](#topic-16) | A vSphere namespace scopes resource access while zones describe placement boundaries. |
| [Workload types](#topic-17) | Supervisor pods and VM Service expose different workload objects and lifecycles. |
| [Add-on lifecycle](#topic-18) | Supervisor add-ons introduce controllers and external dependencies such as registry or DNS infrastructure. |
| [Cluster operations](#topic-19) | Cluster specifications express desired topology while status reports reconciliation. |
| [Rolling changes](#topic-20) | A rolling update replaces capacity in stages while current workloads continue serving. |
| [Autoscaler lifecycle](#topic-21) | Workload scaling adjusts replicas while node scaling changes scheduling capacity. |
| [Package delivery](#topic-22) | A package repository provides installable definitions and a registry supplies artifacts. |
| [Snapshot handling](#topic-23) | A volume snapshot captures a point in time using supported storage capabilities. |
| [Supervisor service upgrade](#topic-24) | Service versions can depend on platform and workload versions. |
| [Volume strategy](#topic-25) | Dynamic provisioning creates backing storage for a claim while static provisioning uses a prepared volume. |
| [Application layout](#topic-26) | A deployment may combine pods, VM dependencies, an ingress controller and private images. |
| [Velero recovery](#topic-27) | Velero can store backup metadata externally and use configured mechanisms for volume data. |
| [YAML changes](#topic-28) | Key nesting and value types determine which fields the API receives. |
| [Provisioning triage](#topic-29) | Namespace admission, Supervisor reconciliation and workload cluster startup have separate status signals. |
| [Resource prerequisites](#topic-30) | A plan depends on an eligible class, available release image, storage and network capacity. |
| [Image pull diagnosis](#topic-31) | A registry request depends on name resolution, transport, certificate trust, authentication and a valid image reference. |
| [Upgrade recovery](#topic-32) | An interrupted rollout can leave control components and workers on different versions. |
| [Performance diagnosis](#topic-33) | Resource requests influence scheduling while observed load and latency reveal pressure. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [Supervisor and Kubernetes · HOL-2704-07-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Trace a workload request from the Supervisor namespace into a cluster and compare the two resource boundaries. September 2026 crosswalk to VCF 9.1. Some earlier exercises were combined. Verify the selected module and compare procedures with the exam baseline. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
| [VKS ingress and security · HOL-2740-01](https://blogs.vmware.com/security/2026/10/mastering-cybersecurity-with-vmware-vdefend-and-avi-via-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Compare the application endpoint with the workload protection boundary. Explain which team would investigate missing ingress versus a policy discrepancy. Supplementary integration example. The October 2026 guide uses a more specific title than the September crosswalk. Confirm the current catalog description. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
| [VCF 9.0 platform, Automation and Operations lab outlines](https://blogs.vmware.com/cloud-foundation/2025/06/19/vmware-cloud-foundation-9-0-hands-on-labs-dive-in-and-unlock-your-potential/) | Public VMware article with links to guided labs. Check registration and current catalog access. Select the matching module on installer and VPC design, tenant provisioning, vSAN monitoring or Supervisor. Document how you would verify one state change. June 2025 guide. Original labs were advertised as free. Find replacements in the September 2026 crosswalk. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
