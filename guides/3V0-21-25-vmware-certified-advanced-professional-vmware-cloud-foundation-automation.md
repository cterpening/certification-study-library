---
exam_code: 3V0-21-25
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/VCAP-Automation-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Advanced Professional - VMware Cloud Foundation Automation Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/VCAP-Automation-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — 3V0-21.25 · **Library key** — 3V0-21-25

**Preparation and eligibility** — The guide describes at least five years of general IT experience and practical administration of complex VCF Automation environments. This is a candidate profile. Confirm credential requirements with Broadcom.

**VERIFY CURRENT.** 60 items in a 135-minute appointment. Passing scaled score of 300. Verify current scheduling details. Sections 2 through 5 have objectives. Confirm capabilities for the selected organization type. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/VCAP-Automation-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/VCAP-Automation-exam-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 2.1 · Supervisor architecture](#topic-1)

- [Objective 3.1 · Tenancy and placement](#topic-2)

- [Objective 4.1 · Provider lifecycle](#topic-3)

- [Objective 4.2 · All Apps governance](#topic-4)

- [Objective 4.3 · Catalog and orchestration](#topic-5)

- [Objective 5.1 · Operational diagnosis](#topic-6)

## Decisions and failure modes

### 2.1 · Supervisor architecture {#topic-1}

Supervisor exposes resources through namespaces while NSX supplies the network path for workloads. Separate namespace entitlement from subnet reachability when a workload deploys but cannot connect.

**Failure clue** — A responsive management endpoint can conceal a missing workload route.

**Try it** — Trace a namespace request to its compute placement and draw a separate path from workload to gateway and return.

[Scope · Objective 2.1](https://docs.broadcom.com/doc/VCAP-Automation-exam-guide)

### 3.1 · Tenancy and placement {#topic-2}

Organizations define administrative boundaries. Regions and cloud zones describe placement choices, quotas bound consumption, classes or flavors describe size, and images seed workloads. Compare All Apps for mixed workloads with VM Apps for a VM-focused tenant. Identify integration points for custom behavior.

**Failure clue** — An available image cannot overcome an excluded placement target or exhausted quota.

**Try it** — Design two tenants and map each requested service to an organization, region, allowed sizes, image and quota.

[Scope · Objective 3.1](https://docs.broadcom.com/doc/VCAP-Automation-exam-guide)

### 4.1 · Provider lifecycle {#topic-3}

The provider establishes identity, certificate trust, regions, shared libraries and service availability. Rights bundles bound delegation while roles govern actual access. Separate global administration from tenant consumption. Plan provider consumption, Orchestrator rights and data services before creating branded organizations.

**Failure clue** — A successful administrator login can hide an untrusted tenant endpoint or missing delegated right.

**Try it** — Draft a provider onboarding test with a restricted identity, then inventory dependencies, owners and retained data before retiring the organization.

[Scope · Objective 4.1](https://docs.broadcom.com/doc/VCAP-Automation-exam-guide)

### 4.2 · All Apps governance {#topic-4}

Projects group work within an organization. Identity, policy, namespace classes and connectivity profiles jointly constrain deployments. Scope Git and Orchestrator integrations, certificates and secrets to their consumers. Reserve nonoverlapping transit ranges and budget addresses per VPC.

**Failure clue** — A project can have enough compute quota but no allocatable addresses.

**Try it** — Compare approved and denied project requests against access rules, governance, namespace class, private transit gateway blocks and IP quotas.

[Scope · Objective 4.2](https://docs.broadcom.com/doc/VCAP-Automation-exam-guide)

### 4.3 · Catalog and orchestration {#topic-5}

An image provides starting software. A blueprint composes resources, property groups reuse inputs and a catalog exposes approved choices. Subscriptions can connect lifecycle events to workflows. Configure Orchestrator and the needed plug-in. Separate reusable actions from workflow sequencing, then expose a custom resource and a supported day-two operation.

**Failure clue** — A timed-out callback can leave a real resource behind and a retry can create a duplicate.

**Try it** — Follow an image from organization library to deployment. Map workflow inputs, branches, outputs and cleanup. Simulate a retry that checks the existing deployment ID before acting.

[Scope · Objective 4.3](https://docs.broadcom.com/doc/VCAP-Automation-exam-guide)

### 5.1 · Operational diagnosis {#topic-6}

Provider telemetry reveals shared dependencies while organization activity narrows a fault to one tenant or project. Correlate VCF Operations alerts with provider events and individual request timestamps before retrying.

**Failure clue** — An empty deployment view may reflect access scope or stale collection.

**Try it** — Compare two organizations in the same region, identify the last successful lifecycle step and verify service recovery with a disposable request.

[Scope · Objective 5.1](https://docs.broadcom.com/doc/VCAP-Automation-exam-guide)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

### Deliver a Unified Cloud Consumption Experience with VCF 9.0

Enterprise administrators establish organizations through the provider portal. Organization administrators can create projects for consumers. Compare two teams that need separate project budgets with tenants that need administrative isolation. Document which administrator approves each boundary and which user can deploy. [Deliver a Unified Cloud Consumption Experience with VCF 9.0](https://blogs.vmware.com/cloud-foundation/2025/06/17/unified-cloud-consumption-experience-with-vcf-9-0/)

**Scope** — VCF 9.0 article. Verify organization type, delegated rights and actual governance settings.

### Self-service Security with vDefend and VCF Automation

Provider guardrails and project-level self-service operate at different scopes. Map a proposed application rule to the relevant organization, project and VPC. Verify the permissions of the requesting identity and compare the expected application identity with the log context. [Self-service Security with vDefend and VCF Automation](https://blogs.vmware.com/security/2026/11/self-service-security-with-vdefend-and-vcf-automation.html)

**Scope** — VCF Automation 9.1 example. Check feature support and licensing on the selected build.

### VCF 9.0 Networking · VPC Distributed Network Connectivity

With centralized external connectivity, traffic passes from the transit gateway through Tier-0 on Edge VMs. In the distributed model described here, the transit gateway maps to a shared host VLAN. Compare that VLAN on source and destination hosts before approving a move. [VCF 9.0 Networking · VPC Distributed Network Connectivity](https://blogs.vmware.com/cloud-foundation/2025/06/25/vpc-distributed-network-connectivity-no-nsx-edge-vms/)

**Scope** — VCF 9.0 VPC design. This does not imply arbitrary stateful services can operate without Edge nodes.

### Self-service networking with Virtual Private Clouds

Project administrators allocate resources to VPCs. A private subnet is scoped to its VPC. Private Transit Gateway extends scope to the project, while public mode supports reachability from the physical network. If a workload receives an address but cannot reach a peer, compare the two subnet scopes before diagnosing address exhaustion. Check routing and policy separately. [Self-service networking with Virtual Private Clouds](https://blogs.vmware.com/cloud-foundation/2025/06/25/self-service-networking-with-virtual-private-clouds/)

**Scope** — VCF 9.0 guidance. Verify release-specific configuration and licensing for the deployed build.

### Mastering namespaces in VCF, vSphere Kubernetes Service and VCF Automation

Trace a request from membership in an Automation project to its vSphere Supervisor namespace and then to a Kubernetes namespace inside a provisioned VKS cluster. Infrastructure capacity and Kubernetes permissions are separate checks. A developer with pod permissions may still need an infrastructure administrator to change the enclosing resource allocation. [Mastering namespaces in VCF, vSphere Kubernetes Service and VCF Automation](https://blogs.vmware.com/cloud-foundation/2026/03/05/the-hierarchy-of-modern-infrastructure-mastering-namespaces-in-vmware-cloud-foundation-vsphere-kubernetes-service-and-vcf-automation/)

**Scope** — Conceptual hierarchy. Verify 9.0 UI and entitlement rules separately. Do not infer access to Automation from a VVF license.

### Operations in VMware Cloud Foundation 9.0

Active Findings surfaces issues matched against diagnostic signatures. Start with the affected object and timestamp, then compare metrics, logs and network flows before assigning cause. Supervisor and VKS monitoring use Telegraf to send inventory and metrics. If both disappear, test collection before assuming all guests failed. [Operations in VMware Cloud Foundation 9.0](https://blogs.vmware.com/cloud-foundation/2025/06/17/modern-infrastructure-operations-vcf-9-0/)

**Scope** — VCF 9.0 guidance. Verify release-specific configuration and licensing for the deployed build.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Planning exercise

A developer requests a test environment twice after the first request times out. Sketch how the provisioning workflow should handle both attempts and remove the environment on Friday. Can you trace both attempts to one request, confirm whether resources already exist and verify cleanup without deleting another team’s resources?

### Worked investigation

The catalog records request R17 as timed out at 10:04. The target lists one machine tagged R17 created at 10:03. An address lease is reserved. A second submission arrives at 10:05.

1. Build a state table for request, machine and lease. Mark which service owns each transition. Repeat with a missing machine and then with two machines carrying the same tag.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose one reversible change. Predict what will improve, then explain how to restore and verify the original state.

**Expected reasoning** — A timeout leaves an unknown outcome. Reconcile R17 with the existing machine before retry. If there is no machine, check for work still in progress. Quarantine duplicate records for review. On expiry confirm removal of both workload and lease.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

1. A VM exists after a catalog timeout. Should the user submit again?
2. A project can see an image but cannot place it. What has visibility proved?
3. An expiration event occurs twice. What should the cleanup workflow do?

## Answers and reasoning

1. Check ownership and request history first. Reconcile the created machine with its lease or a retry may create another billable workload.
2. Only that the item is visible. Intersect eligible zones, image availability, storage policy and remaining quota for that organization.
3. Look up the original resource identifier and current state. Treat an already completed cleanup as success and leave unrelated resources untouched.

## Readiness checklist

- [ ] Explain [Supervisor architecture](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Tenancy and placement](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Provider lifecycle](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [All Apps governance](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Catalog and orchestration](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Operational diagnosis](#topic-6) and defend your choice using the evidence in the example.

## Scenario checks and exam distinctions

**Scope check, December 31, 2026:** The official PDF still identifies the November 2026 Advanced VMware Cloud Foundation 9 Automation outline. These are original, synthetic discussion exercises keyed to the visible objectives, not actual exam items. No hands-on validation or exact version-specific configuration was performed in this pass.

### Knowledge checks

1. **2.1 · Supervisor architecture:** The provider management endpoint responds, but a namespace workload cannot reach its target network. Which paths need separate verification?
2. **3.1 · Tenancy:** A team has a usable image but a deployment is rejected by project quota or placement. Is the image necessarily bad?
3. **4.1 · Provider lifecycle:** A provider admin can log in, but an organization onboarding action fails. What must be confirmed?
4. **4.2 · Governance:** An All Apps project has spare CPU quota but no allocatable IP addresses. Why can provisioning fail?
5. **4.3 · Catalog:** An orchestration callback times out after creating a deployment. What changes a safe retry decision?
6. **5.1 · Diagnosis:** An operations metric rises immediately after a catalog update. Is that proof the update caused the issue?
7. **4.3 · Versioning:** A catalog item is updated with a new image and network schema. What should be recorded before publishing?
8. **3.1 · Organization design:** Two teams require different governance and can use different placement targets. What is a better design than a common unrestricted administrator?

### Answer checkpoints

1. The management/API path and actual workload data path. Trace namespace placement, network attachment, routing and return traffic before blaming provider availability.
2. No. Review organization type, tenancy/region/cloud zone placement, service entitlement, quota and permitted size independently of the image.
3. Check delegated access, tenant identity and endpoint trust, required prerequisites, service configuration and exact lifecycle step. Provider login alone is not tenant authorization.
4. Quotas and network capacity bound distinct resources. Review IP allocation, class, namespace/project policies and VPC/transit-network plan; extra CPU cannot create IP availability.
5. Query the intended deployment and request ID, determine which steps completed, reconcile state, and retry or compensate only the missing work. Avoid generating duplicates.
6. No. Compare old/new inputs, scoped logs, actual placement and timeline, and gather independent evidence. Test a known safe previous or controlled request if authorized.
7. Record versioned inputs/outputs, dependencies, access scope, rollback criteria, anticipated existing deployment impact and a controlled validation result.
8. Identify organization/project boundaries and supported delegation, placement constraints and roles. Keep independent consumption governance while reusing shared provider services where appropriate.

### Distinctions to explain without notes

| Concept | Do not confuse with |
|---|---|
| Governance and project quota | Physical capacity and network IP availability |
| Catalog item definition | Successfully provisioned deployment |
| Provider identity | Organization/user delegation |

Revisit the original [official blueprint](https://docs.broadcom.com/doc/VCAP-Automation-exam-guide) and the cited study resources for the precise objective and version.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Supervisor architecture](#topic-1) | Supervisor exposes resources through namespaces while NSX supplies the network path for workloads. |
| [Tenancy and placement](#topic-2) | Organizations define administrative boundaries. Regions and cloud zones describe placement choices, quotas bound consumption, classes or flavors describe size, and images seed workloads. |
| [Provider lifecycle](#topic-3) | The provider establishes identity, certificate trust, regions, shared libraries and service availability. Rights bundles bound delegation while roles govern actual access. |
| [All Apps governance](#topic-4) | Projects group work within an organization. Identity, policy, namespace classes and connectivity profiles jointly constrain deployments. |
| [Catalog and orchestration](#topic-5) | An image provides starting software. A blueprint composes resources, property groups reuse inputs and a catalog exposes approved choices. Subscriptions can connect lifecycle events to workflows. |
| [Operational diagnosis](#topic-6) | Provider telemetry reveals shared dependencies while organization activity narrows a fault to one tenant or project. |
| [Namespace](#topic-1) | A named workload boundary where access, quota and supported classes meet. |
| [NSX](#topic-1) | VMware network virtualization platform providing workload connectivity and policy. |
| [Region](#topic-2) | Placement boundary that constrains where a request can run. |
| [Cloud zone](#topic-2) | A selection of compute resources used for workload placement. |
| [Quota](#topic-2) | Consumption ceiling. A project using 18 of 20 units cannot add a four-unit machine. |
| [Image](#topic-2) | Starting software from which a workload is provisioned. |
| [Rights bundle](#topic-3) | A provider-selected set of rights available for delegation. |
| [Role](#topic-3) | Permissions assigned to a user or group within a scope. |
| [Project](#topic-4) | Team boundary used to govern requests and placement. |
| [Blueprint](#topic-5) | A design that describes resources, inputs and relationships for deployment. |
| [Property group](#topic-5) | Reusable inputs shared by multiple definitions. |
| [Subscription](#topic-5) | A link between a lifecycle event and work to run when it occurs. |
| [Telemetry](#topic-6) | Measurements and events used to locate the last successful action. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/VCAP-Automation-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [Provider management · HOL-2711-22-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Trace an organization request through provider permissions, assigned capacity and content availability. September 2026 crosswalk to VCF 9.1. Some earlier exercises were combined. Verify the selected module and compare procedures with the exam baseline. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
| [VCF 9.0 platform, Automation and Operations lab outlines](https://blogs.vmware.com/cloud-foundation/2025/06/19/vmware-cloud-foundation-9-0-hands-on-labs-dive-in-and-unlock-your-potential/) | Public VMware article with links to guided labs. Check registration and current catalog access. Select the matching module on installer and VPC design, tenant provisioning, vSAN monitoring or Supervisor. Document how you would verify one state change. June 2025 guide. Original labs were advertised as free. Find replacements in the September 2026 crosswalk. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
