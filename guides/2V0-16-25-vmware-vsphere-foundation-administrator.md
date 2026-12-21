---
exam_code: 2V0-16-25
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Professional - VMware vSphere Foundation Administrator Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Credential or exam identifier** — 2V0-16.25 · **Library key** — 2V0-16-25

**Preparation and eligibility** — Candidate profile suggests one year in IT and at least six months with VVF or its components.

**VERIFY CURRENT.** Pearson VUE proctored, 135-minute appointment, 60 items, scaled pass score 300. Check credential requirements separately. No objective weights given. Only sections 2 and 4. Logs deployment is repeated in 4.3. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 2.1 · Virtualization value](#topic-1)

- [Objective 2.2 · Compute lifecycle](#topic-2)

- [Objective 2.3 · Storage architecture and policy](#topic-3)

- [Objective 2.4 · Switching components](#topic-4)

- [Objective 2.5 · Supervisor and Kubernetes](#topic-5)

- [Objective 4.1 · Cluster deployment](#topic-6)

- [Objective 4.2 · Access and lifecycle controls](#topic-7)

- [Objective 4.3 · Monitoring and cost attribution](#topic-8)

- [Objective 4.4 · Service delivery and workflows](#topic-9)

## Decisions and failure modes

### 2.1 · Virtualization value {#topic-1}

A virtual machine packages a workload with virtual devices while a host supplies physical capacity. Consolidate lightly used systems only after comparing their simultaneous peaks.

**Failure clue** — Individual averages look safe but all jobs start together.

**Try it** — Graph aggregate demand over one busy hour and compare it with capacity after losing one host.

[Scope · Objective 2.1](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide)

### 2.2 · Compute lifecycle {#topic-2}

ESX supplies execution capacity, vCenter coordinates cluster operations and content libraries distribute reusable deployment assets. Before deploying an encrypted VM, confirm the template version, network, storage and access to key services on eligible hosts.

**Failure clue** — A cloned workload fails after placement on a host missing a dependency.

**Try it** — Compare a template with a running VM, inspect power and relocation tasks, then check encryption and recovery prerequisites.

[Scope · Objective 2.2](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide)

### 2.3 · Storage architecture and policy {#topic-3}

vSAN combines host storage under object policies. Architecture choice affects hardware compatibility and layout, while resilience and efficiency affect usable space. Compare Express Storage Architecture (ESA) and Original Storage Architecture (OSA) support for the available hardware before forming the cluster.

**Failure clue** — Raw capacity looks ample but the policy lacks enough independent placement locations.

**Try it** — Inventory devices and failure domains, then inspect policy compliance and usable capacity for a test object.

[Scope · Objective 2.3](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide)

### 2.4 · Switching components {#topic-4}

A VM adapter connects through a port group to a virtual switch. Physical uplinks carry traffic beyond the host. Distinguish host-local switch configuration from a distributed networking policy when preparing for VM mobility.

**Failure clue** — A port group name matches across hosts but the intended network differs.

**Try it** — Follow the adapter, port group, switch and uplink on two hosts and compare VLAN assignments.

[Scope · Objective 2.4](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide)

### 2.5 · Supervisor and Kubernetes {#topic-5}

Supervisor exposes infrastructure services to authorized consumers. A VMware vSphere Kubernetes Service (VKS) cluster has its own lifecycle and workload configuration. Choose a deployment model with suitable network reachability, storage policy and namespace access before adding optional services.

**Failure clue** — A user can list a namespace but cannot provision the requested persistent volume.

**Try it** — Compare assigned roles, core and optional services, VM classes, storage and address availability against one cluster request.

[Scope · Objective 2.5](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide)

### 4.1 · Cluster deployment {#topic-6}

A VVF deployment combines managed compute, network and storage resources with operational services. Supervisor adds another set of cluster dependencies. Confirm ESX and vCenter readiness before selecting Supervisor network and storage settings.

**Failure clue** — The cluster runs VMs while a Supervisor deployment stops during resource setup.

**Try it** — Inspect host readiness and available addresses, then compare Supervisor placement and storage requirements with the cluster inventory.

[Scope · Objective 4.1](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide)

### 4.2 · Access and lifecycle controls {#topic-7}

Identity establishes the caller, roles constrain actions, certificates establish endpoint trust and licensing defines usage rights. Schedule a lifecycle change only after checking entitlement, role scope and certificate validity through the maintenance window.

**Failure clue** — A valid login reaches inventory but cannot apply a change.

**Try it** — Compare a delegated operator with a viewer, then inspect license consumption, certificate dates and lifecycle readiness.

[Scope · Objective 4.2](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide)

### 4.3 · Monitoring and cost attribution {#topic-8}

Operations collects object properties and timed measurements. Operations for Logs gathers events through separately configured integrations. Cost represents consumption expense and price represents what is charged. Map collector and log cluster placement to sources. Associate discovered services with applications, vSAN activity, hardening checks and alert policies.

**Failure clue** — A clean compliance report omits an application whose integration stopped collecting.

**Try it** — Check integration timestamps, use Explore Logs for one incident, then compare shared metric and log dashboards with an exported cost report for the same objects.

[Scope · Objective 4.3](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide)

### 4.4 · Service delivery and workflows {#topic-9}

Supervisor services expose cluster capabilities while Operations Orchestrator coordinates repeatable actions across systems. Use a service for a recurring infrastructure capability and a workflow for owner notification and inventory updates.

**Failure clue** — The service is available but a downstream inventory action failed.

**Try it** — Trace a sample request through service readiness and workflow history, checking for existing records before retry.

[Scope · Objective 4.4](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

### Performance Best Practices for VMware vSphere 9.0

DRS has fewer placement options when CPU compatibility, affinity rules, destination networks or datastore visibility rule out hosts. Check these before increasing migration aggressiveness. EVC can expose a common CPU feature baseline across compatible generations. For a slow VM, compare physical CPU activity with device, kernel and guest-visible I/O latency in esxtop. Separate a slow storage path from host contention before moving the workload. [Performance Best Practices for VMware vSphere 9.0](https://www.vmware.com/docs/vsphere-esxi-vcenter-server-90-performance-best-practices)

**Scope** — Performance guidance for 9.0. Check current compatibility and measured workload baselines before acting on a threshold.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Planning exercise

Plan maintenance for one host in a three-host cluster. Two virtual machines have placement constraints. Decide whether you can move the workloads without interrupting service. Can every workload run on an eligible destination with adequate compute, storage access and network connectivity? Identify one reason to postpone maintenance.

### Worked investigation

Three hosts each provide 80 GiB of usable memory. Four pilot machines require 32 GiB each. Maintenance takes one host offline and a fifth request arrives.

1. Calculate remaining headroom before and after the fifth machine. List storage, placement and network checks that can prevent an otherwise feasible move.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Reverse the simulated change and show which observations return to baseline.

**Expected reasoning** — Two hosts leave 160 GiB. The four guests leave 32 GiB and five leave zero before additional overhead. Verify reservations, compatibility, shared access and migration networking. Zero spare margin is a poor maintenance plan.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

Cover the explanations above. For each situation, choose the next check and explain what result would change your decision.

1. Individual averages look safe but all jobs start together.
2. A cloned workload fails after placement on a host missing a dependency.
3. Raw capacity looks ample but the policy lacks enough independent placement locations.
4. A port group name matches across hosts but the intended network differs.
5. A user can list a namespace but cannot provision the requested persistent volume.
6. The cluster runs VMs while a Supervisor deployment stops during resource setup.
7. A valid login reaches inventory but cannot apply a change.
8. A clean compliance report omits an application whose integration stopped collecting.
9. The service is available but a downstream inventory action failed.

## Answers and reasoning

1. Graph aggregate demand over one busy hour and compare it with capacity after losing one host. Consolidate lightly used systems only after comparing their simultaneous peaks.
2. Compare a template with a running VM, inspect power and relocation tasks, then check encryption and recovery prerequisites. Before deploying an encrypted VM, confirm the template version, network, storage and access to key services on eligible hosts.
3. Inventory devices and failure domains, then inspect policy compliance and usable capacity for a test object. Compare Express Storage Architecture (ESA) and Original Storage Architecture (OSA) support for the available hardware before forming the cluster.
4. Follow the adapter, port group, switch and uplink on two hosts and compare VLAN assignments. Distinguish host-local switch configuration from a distributed networking policy when preparing for VM mobility.
5. Compare assigned roles, core and optional services, VM classes, storage and address availability against one cluster request. Choose a deployment model with suitable network reachability, storage policy and namespace access before adding optional services.
6. Inspect host readiness and available addresses, then compare Supervisor placement and storage requirements with the cluster inventory. Confirm ESX and vCenter readiness before selecting Supervisor network and storage settings.
7. Compare a delegated operator with a viewer, then inspect license consumption, certificate dates and lifecycle readiness. Schedule a lifecycle change only after checking entitlement, role scope and certificate validity through the maintenance window.
8. Check integration timestamps, use Explore Logs for one incident, then compare shared metric and log dashboards with an exported cost report for the same objects. Map collector and log cluster placement to sources. Associate discovered services with applications, vSAN activity, hardening checks and alert policies.
9. Trace a sample request through service readiness and workflow history, checking for existing records before retry. Use a service for a recurring infrastructure capability and a workflow for owner notification and inventory updates.

## Readiness checklist

- [ ] Explain [Virtualization value](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Compute lifecycle](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Storage architecture and policy](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Switching components](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Supervisor and Kubernetes](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Cluster deployment](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Access and lifecycle controls](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Monitoring and cost attribution](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Service delivery and workflows](#topic-9) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Virtualization value](#topic-1) | A virtual machine packages a workload with virtual devices while a host supplies physical capacity. |
| [Compute lifecycle](#topic-2) | ESX supplies execution capacity, vCenter coordinates cluster operations and content libraries distribute reusable deployment assets. |
| [Storage architecture and policy](#topic-3) | vSAN combines host storage under object policies. Architecture choice affects hardware compatibility and layout, while resilience and efficiency affect usable space. |
| [Switching components](#topic-4) | A VM adapter connects through a port group to a virtual switch. Physical uplinks carry traffic beyond the host. |
| [Supervisor and Kubernetes](#topic-5) | Supervisor exposes infrastructure services to authorized consumers. A VMware vSphere Kubernetes Service (VKS) cluster has its own lifecycle and workload configuration. |
| [Cluster deployment](#topic-6) | A VVF deployment combines managed compute, network and storage resources with operational services. Supervisor adds another set of cluster dependencies. |
| [Access and lifecycle controls](#topic-7) | Identity establishes the caller, roles constrain actions, certificates establish endpoint trust and licensing defines usage rights. |
| [Monitoring and cost attribution](#topic-8) | Operations collects object properties and timed measurements. Operations for Logs gathers events through separately configured integrations. Cost represents consumption expense and price represents what is charged. |
| [Service delivery and workflows](#topic-9) | Supervisor services expose cluster capabilities while Operations Orchestrator coordinates repeatable actions across systems. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vmware-vsphere-foundation-administrator-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [vSphere management · HOL-2706-01-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware lab index with links to browser exercises. Verify sign-in and availability. Compare the lifecycle workflow with the target cluster image. Focus on shared vSphere concepts. The September 2026 catalog lists VCF 9.1 successors. Compare steps against the 9.0 exam version. No lab executed. | About 45–90 minutes for one guided task and notes (library estimate) |
| [VMware Cloud Foundation 9.0 lab descriptions](https://blogs.vmware.com/cloud-foundation/2025/06/19/vmware-cloud-foundation-9-0-hands-on-labs-dive-in-and-unlock-your-potential/) | Public article. VMware described the original self-paced labs as free. Compare the installer and network lab with the Operations exercise on health, flows and storage. For vSphere, focus on cluster images and lifecycle management. June 2025 index. Use the newer catalog for replacement IDs. A VCF lab does not establish VVF entitlement. | About 10–15 minutes to compare the five outlines (library estimate) |
