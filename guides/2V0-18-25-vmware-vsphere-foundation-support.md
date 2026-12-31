---
exam_code: 2V0-18-25
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Professional - VMware vSphere Foundation Support Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Credential or exam identifier** — 2V0-18.25 · **Library key** — 2V0-18-25

**Preparation and eligibility** — Candidate profile describes two years in IT including one year supporting VVF components.

**VERIFY CURRENT.** Pearson VUE proctored, 135-minute appointment, 60 items, scaled pass score 300. Check credential requirements separately. No objective weights given. Only section 5. Verify conversion terminology. The credential line shortens the title. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 5.1 · Installation checkpoints](#topic-1)

- [Objective 5.2 · Transition readiness](#topic-2)

- [Objective 5.3 · Cluster membership and import](#topic-3)

- [Objective 5.4 · License scope and expiry](#topic-4)

- [Objective 5.5 · Compute failure boundaries](#topic-5)

- [Objective 5.6 · Storage fault isolation](#topic-6)

- [Objective 5.7 · Switch consistency](#topic-7)

- [Objective 5.8 · Evidence collection](#topic-8)

- [Objective 5.9 · Workflow failures](#topic-9)

## Decisions and failure modes

### 5.1 · Installation checkpoints {#topic-1}

Each deployment stage consumes infrastructure prepared by earlier stages. The final symptom may follow an earlier failed dependency. Check host reachability, name resolution, clock alignment and storage readiness before repeating installation.

**Failure clue** — The installer reports an unavailable component after a name lookup failed.

**Try it** — Match the deployment timeline to inventory and identify which resources already exist.

[Scope · Objective 5.1](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide)

### 5.2 · Transition readiness {#topic-2}

The published scenario begins with vSphere and targets VVF 9.0. The heading calls it an upgrade while the task calls it conversion. Identify source versions and ownership before selecting a supported transition.

**Failure clue** — A readiness check expects components missing from the starting environment.

**Try it** — Document the actual starting state and compare each prerequisite with release guidance before changing anything.

[Scope · Objective 5.2](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide)

### 5.3 · Cluster membership and import {#topic-3}

Creating a cluster, moving an existing environment under management and changing host membership affect different inventory levels. Compare source network and datastore mappings before import, then evaluate spare capacity before cluster or host removal.

**Failure clue** — Only one candidate host cannot satisfy placement requirements.

**Try it** — Compare eligible hosts before and after a proposed change, recording which workload loses its last valid target.

[Scope · Objective 5.3](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide)

### 5.4 · License scope and expiry {#topic-4}

An entitlement defines available rights while assignment associates them with managed resources. Validity dates define a separate boundary. For a newly added component, compare product coverage, assigned quantity and expiry before assuming insufficient capacity.

**Failure clue** — Other components remain licensed while the latest addition is unassigned.

**Try it** — Reconcile the component list with assigned rights and expiration dates, documenting any unmatched resource.

[Scope · Objective 5.4](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide)

### 5.5 · Compute failure boundaries {#topic-5}

A VM symptom may arise from its configuration, an ESX host, cluster policy or the vCenter management path. Compare peers on the same host, then peers in another cluster before altering placement rules.

**Failure clue** — Running VMs still answer requests while vCenter inventory is stale.

**Try it** — Align VM events, host health, cluster admission decisions and vCenter task timestamps to locate the first discrepancy.

[Scope · Objective 5.5](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide)

### 5.6 · Storage fault isolation {#topic-6}

vSAN object health depends on placement and communication. A stretched cluster also involves intersite connectivity and witness visibility. Check site and object health before comparing supported storage paths. Inspect iSCSI sessions, NFS exports or Fibre Channel visibility according to protocol.

**Failure clue** — A single host loses access while other hosts still see the datastore.

**Try it** — Build a host-by-datastore matrix and compare failing paths with peer paths, object compliance and resynchronization state.

[Scope · Objective 5.6](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide)

### 5.7 · Switch consistency {#topic-7}

A standard switch is configured per host while a distributed switch centralizes policy across participating hosts. Both still depend on physical connectivity. Compare host membership and uplink mapping before changing a shared port group.

**Failure clue** — A migrated VM loses connectivity only on one host.

**Try it** — Trace the VM adapter to its uplink on both hosts and compare VLAN, teaming and physical switch assumptions.

[Scope · Objective 5.7](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide)

### 5.8 · Evidence collection {#topic-8}

VCF Operations monitors VVF resources while Operations for Logs provides event context. Missing collection can mimic a quiet system. Check adapters, ingestion and timestamps before investigating a resource in Observability Workbench.

**Failure clue** — Only objects behind one collector lack recent samples.

**Try it** — Align an event with a metric, create a dashboard, report and alert, then document the approved support bundle and Log Assist upload procedure using synthetic data.

[Scope · Objective 5.8](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide)

### 5.9 · Workflow failures {#topic-9}

Orchestrator configuration controls access to endpoints. Workflow steps and reusable actions also depend on inputs and execution identity. For one failing action compare parameter types and permissions with a prior successful execution before changing the shared connection.

**Failure clue** — A workflow times out after the target object was created.

**Try it** — Inspect run history and target inventory to decide whether retry would duplicate work.

[Scope · Objective 5.9](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

### Performance Best Practices for VMware vSphere 9.0

DRS has fewer placement options when CPU compatibility, affinity rules, destination networks or datastore visibility rule out hosts. Check these before increasing migration aggressiveness. EVC can expose a common CPU feature baseline across compatible generations. For a slow VM, compare physical CPU activity with device, kernel and guest-visible I/O latency in esxtop. Separate a slow storage path from host contention before moving the workload. [Performance Best Practices for VMware vSphere 9.0](https://www.vmware.com/docs/vsphere-esxi-vcenter-server-90-performance-best-practices)

**Scope** — Performance guidance for 9.0. Check current compatibility and measured workload baselines before acting on a threshold.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Planning exercise

A virtual machine loses gateway connectivity after moving to another host. Other machines on the destination host are reachable. Sketch a comparison of source and destination network paths. Would a working machine on a different VLAN rule out a host networking problem? Compare the affected port group, VLAN and uplink path with a working machine on the same network.

### Worked investigation

A virtual machine works on host A and loses access only after moving to host B. Both hosts show a port group with the same name. A local peer still responds.

1. Draw a matrix for local peer, default gateway and remote application before and after moving. Compare effective VLAN, active uplink, physical trunk and route.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Reverse the simulated change and show which observations return to baseline.

**Expected reasoning** — A local response proves only a limited path. Failure to reach the gateway on B makes uplink or tagging differences a higher priority than the remote application. Restore the original placement and verify the baseline before changing the network.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

Cover the explanations above. For each situation, choose the next check and explain what result would change your decision.

1. The installer reports an unavailable component after a name lookup failed.
2. A readiness check expects components missing from the starting environment.
3. Only one candidate host cannot satisfy placement requirements.
4. Other components remain licensed while the latest addition is unassigned.
5. Running VMs still answer requests while vCenter inventory is stale.
6. A single host loses access while other hosts still see the datastore.
7. A migrated VM loses connectivity only on one host.
8. Only objects behind one collector lack recent samples.
9. A workflow times out after the target object was created.

## Answers and reasoning

1. Match the deployment timeline to inventory and identify which resources already exist. Check host reachability, name resolution, clock alignment and storage readiness before repeating installation.
2. Document the actual starting state and compare each prerequisite with release guidance before changing anything. Identify source versions and ownership before selecting a supported transition.
3. Compare eligible hosts before and after a proposed change, recording which workload loses its last valid target. Compare source network and datastore mappings before import, then evaluate spare capacity before cluster or host removal.
4. Reconcile the component list with assigned rights and expiration dates, documenting any unmatched resource. For a newly added component, compare product coverage, assigned quantity and expiry before assuming insufficient capacity.
5. Align VM events, host health, cluster admission decisions and vCenter task timestamps to locate the first discrepancy. Compare peers on the same host, then peers in another cluster before altering placement rules.
6. Build a host-by-datastore matrix and compare failing paths with peer paths, object compliance and resynchronization state. Check site and object health before comparing supported storage paths. Inspect iSCSI sessions, NFS exports or Fibre Channel visibility according to protocol.
7. Trace the VM adapter to its uplink on both hosts and compare VLAN, teaming and physical switch assumptions. Compare host membership and uplink mapping before changing a shared port group.
8. Align an event with a metric, create a dashboard, report and alert, then document the approved support bundle and Log Assist upload procedure using synthetic data. Check adapters, ingestion and timestamps before investigating a resource in Observability Workbench.
9. Inspect run history and target inventory to decide whether retry would duplicate work. For one failing action compare parameter types and permissions with a prior successful execution before changing the shared connection.

## Readiness checklist

- [ ] Explain [Installation checkpoints](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Transition readiness](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Cluster membership and import](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [License scope and expiry](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Compute failure boundaries](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Storage fault isolation](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Switch consistency](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Evidence collection](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Workflow failures](#topic-9) and defend your choice using the evidence in the example.

## Scenario checks and exam distinctions

**Scope check, December 31, 2026:** The official PDF still identifies the November 2026 vSphere Foundation 9.0 Support outline. These are original, synthetic discussion exercises keyed to the visible objectives, not actual exam items. No hands-on validation or exact version-specific configuration was performed in this pass.

### Knowledge checks

1. **5.1 · Installation:** Name resolution fails in the install precheck but some resources have been created. What is a safe next step?
2. **5.2 · Transition:** A conversion readiness check expects a component absent from this environment. Should you treat that as a generic upgrade failure?
3. **5.3 · Membership:** A host application maintenance task cannot find any eligible destination for one VM. What should be checked?
4. **5.4 · Licensing:** A new component appears unlicensed while others work. Does that prove all cluster licensing expired?
5. **5.5 · Compute:** vCenter inventory is stale but applications still answer. What should the support engineer establish first?
6. **5.6 · Storage:** Storage objects are degraded and capacity looks ample. What evidence is more discriminating than free capacity alone?
7. **5.7 · Networking:** A VM loses network access after moving to another host. Which comparison is useful?
8. **5.8 · Evidence:** A dashboard shows high latency, while a log reports a storage timeout five minutes earlier. How should these be used?
9. **5.9 · Workflow:** A service workflow reports timeout; resource inventory contains a new VM. What do you do before retry?

### Answer checkpoints

1. Capture the error/timestamps and inventory, verify DNS and documented preconditions, then follow the supported recovery path. Do not blindly repeat an installer against a partial deployment.
2. No. Compare the actual source topology and supported transition route to the versioned prerequisites, distinguishing unsupported starting states from transient errors.
3. Check placement constraints, compatible compute/network/storage, reservations and admission conditions. Distinguish total capacity from eligible capacity.
4. No. Reconcile component inventory, current entitlement and assignment scope; confirm current licensing terms with issuer documentation.
5. Distinguish a control-plane/management problem from workload failure. Correlate vCenter tasks and events, host health and direct authorized guest/application evidence before remediation.
6. Object health and policy compliance, component placement, host/disk/network state and any resynchronization. Avoid destructive repair until the failure boundary is known.
7. Compare source and destination port group/VLAN, switch/uplink configuration and upstream path; validate the VM attachment and return path.
8. Normalize timelines, align scope and units, and compare baseline/other workload signals. Correlation is a lead, not proof of causation.
9. Reconcile workflow ID, task state and actual resource state; determine whether the desired result already occurred or safe cleanup is required.

### Distinctions to explain without notes

| Concept | Do not confuse with |
|---|---|
| Management-plane inventory | Actual guest application health |
| Available raw storage | Policy-compliant data placement |
| Total capacity | Eligible capacity after constraints |

Revisit the original [official blueprint](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide) and the cited study resources for the precise objective and version.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Installation checkpoints](#topic-1) | Each deployment stage consumes infrastructure prepared by earlier stages. The final symptom may follow an earlier failed dependency. |
| [Transition readiness](#topic-2) | The published scenario begins with vSphere and targets VVF 9.0. The heading calls it an upgrade while the task calls it conversion. |
| [Cluster membership and import](#topic-3) | Creating a cluster, moving an existing environment under management and changing host membership affect different inventory levels. |
| [License scope and expiry](#topic-4) | An entitlement defines available rights while assignment associates them with managed resources. Validity dates define a separate boundary. |
| [Compute failure boundaries](#topic-5) | A VM symptom may arise from its configuration, an ESX host, cluster policy or the vCenter management path. |
| [Storage fault isolation](#topic-6) | vSAN object health depends on placement and communication. A stretched cluster also involves intersite connectivity and witness visibility. |
| [Switch consistency](#topic-7) | A standard switch is configured per host while a distributed switch centralizes policy across participating hosts. Both still depend on physical connectivity. |
| [Evidence collection](#topic-8) | VCF Operations monitors VVF resources while Operations for Logs provides event context. Missing collection can mimic a quiet system. |
| [Workflow failures](#topic-9) | Orchestrator configuration controls access to endpoints. Workflow steps and reusable actions also depend on inputs and execution identity. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vmware-vsphere-foundation-support-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [vSphere performance · HOL-2704-03-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware lab index with links to browser exercises. Verify sign-in and availability. Contrast disk delay and CPU contention using host measurements. Focus on shared vSphere concepts. The September 2026 catalog lists VCF 9.1 successors. Compare steps against the 9.0 exam version. No lab executed. | About 45–90 minutes for one guided task and notes (library estimate) |
| [vSphere performance tools workshop outline](https://blogs.vmware.com/cloud-foundation/2025/08/18/new-performance-hands-on-labs-for-vcf-9-0-at-vmware-explore-2025/) | Public VMware Explore article Compare the scope of a workload benchmark with host-level esxtop measurements. Write down how the two data sets could disagree. August 2025 workshop. Availability of the original environment is unconfirmed. | About 15–25 minutes to review the three lab descriptions and plan a measurement (library estimate) |
