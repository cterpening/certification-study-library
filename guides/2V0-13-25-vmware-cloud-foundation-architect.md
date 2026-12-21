---
exam_code: 2V0-13-25
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Professional - VMware Cloud Foundation Architect Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Credential or exam identifier** — 2V0-13.25 · **Library key** — 2V0-13-25

**Preparation and eligibility** — Candidate profile suggests one to two years designing VMware solutions, including at least six months with VCF.

**VERIFY CURRENT.** Pearson VUE proctored, 135-minute appointment, 60 items, scaled pass score 300. Check credential requirements separately. No objective weights given. Sections 4 and 5 excluded. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 1.1 · Business outcomes and service targets](#topic-1)

- [Objective 1.2 · Three design views](#topic-2)

- [Objective 1.3 · Classifying design inputs](#topic-3)

- [Objective 1.4 · Five quality attributes](#topic-4)

- [Objective 1.5 · Risk treatment](#topic-5)

- [Objective 1.6 · Decision traceability](#topic-6)

- [Objective 1.7 · Validation design](#topic-7)

- [Objective 2.1 · Architecture alternatives](#topic-8)

- [Objective 3.1 · Stakeholder discovery](#topic-9)

- [Objective 3.2 · Conceptual model](#topic-10)

- [Objective 3.3 · Fleet and domain relationships](#topic-11)

- [Objective 3.4 · Physical placement](#topic-12)

- [Objective 3.5 · Availability zones](#topic-13)

- [Objective 3.6 · Lifecycle and growth](#topic-14)

- [Objective 3.7 · Performance budgets](#topic-15)

- [Objective 3.8 · Continuity and recovery](#topic-16)

- [Objective 3.9 · Management and workload protection](#topic-17)

- [Objective 3.10 · Migration waves](#topic-18)

- [Objective 3.11 · Tenant consumption](#topic-19)

- [Objective 3.12 · Monitoring coverage](#topic-20)

## Decisions and failure modes

### 1.1 · Business outcomes and service targets {#topic-1}

The customer describes the loss the organization cannot tolerate. Engineers turn that boundary into a test. Translate uninterrupted order entry into a maximum outage and acceptable number of missing orders.

**Failure clue** — A hardware count alone cannot demonstrate continuity.

**Try it** — Give the sponsor an outage timeline and ask which transactions must survive.

[Scope · Objective 1.1](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 1.2 · Three design views {#topic-2}

A concept names participants and services. Logical design allocates functions. Physical design assigns resources and locations. Show an order service, its isolated workload domain and the racks supporting it on separate diagrams.

**Failure clue** — A requirement disappears between the service and rack views.

**Try it** — Trace a single order to a host and back through the three diagrams.

[Scope · Objective 1.2](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 1.3 · Classifying design inputs {#topic-3}

A requirement states an outcome, a constraint limits choices, an assumption needs confirmation and a risk describes possible harm. Treat existing racks as a constraint and spare power as an assumption until measured.

**Failure clue** — A plan counts unconfirmed rack power as guaranteed capacity.

**Try it** — Assign an owner and verification date to each assumption.

[Scope · Objective 1.3](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 1.4 · Five quality attributes {#topic-4}

Availability concerns continued service, manageability the effort to operate it, performance the response under load, recoverability the return after loss and security the permitted actions. Evaluate redundant instances against both uptime and patching effort.

**Failure clue** — A second copy survives host loss but contains the same unwanted change.

**Try it** — Compare an outage with a corrupt update. Identify the historical copy you could restore and how you would verify its contents.

[Scope · Objective 1.4](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 1.5 · Risk treatment {#topic-5}

Express uncertainty as a cause, event and consequence. A mitigation reduces likelihood or impact and leaves residual exposure. For a delayed circuit, schedule a capacity test on an alternate path and define a postponement threshold.

**Failure clue** — A mitigation depends on the same circuit as the primary service.

**Try it** — Record an owner, trigger and recovery action, then rehearse a missed delivery.

[Scope · Objective 1.5](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 1.6 · Decision traceability {#topic-6}

A design record ties a choice and rejected alternatives to a specific requirement and its consequences. Justify dedicated test capacity by release isolation and record its idle cost.

**Failure clue** — Nobody can explain why a less expensive shared cluster was rejected.

**Try it** — Remove the release isolation requirement on paper and reassess the choice.

[Scope · Objective 1.6](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 1.7 · Validation design {#topic-7}

Acceptance evidence includes the initial conditions, test stimulus, measured result and a threshold. Use a synthetic checkout at peak load while simulating one unavailable host in a capacity model.

**Failure clue** — A passing idle test hides a peak shortfall.

**Try it** — Write a pass condition and stop rule before evaluating the model.

[Scope · Objective 1.7](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 2.1 · Architecture alternatives {#topic-8}

Sharing infrastructure can improve utilization while independent management boundaries can limit coordinated maintenance. Compare shared and separate workload domains for teams with conflicting maintenance windows.

**Failure clue** — A shared dependency forces both services to stop together.

**Try it** — Draw the components affected by each maintenance event for both options.

[Scope · Objective 2.1](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 3.1 · Stakeholder discovery {#topic-9}

Business owners, support teams and compliance staff often define success differently. Ask how long payroll can pause at month end before selecting recovery infrastructure.

**Failure clue** — An annual average hides the payroll cutoff.

**Try it** — Record peak timing, tolerable downtime and the signatory for each condition.

[Scope · Objective 3.1](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 3.2 · Conceptual model {#topic-10}

The model identifies services, actors and trust boundaries without committing to hardware. Separate the tenant request path from the operator approval path.

**Failure clue** — A diagram shows servers but no owner for approval.

**Try it** — Walk through a rejected request and identify who can resolve it.

[Scope · Objective 3.2](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 3.3 · Fleet and domain relationships {#topic-11}

Model shared identity, naming and time services, fleet boundaries, management and workload domains, and how Automation and Operations reach each domain. Separate infrastructure transport from tenant routing and map who can provision and observe each network.

**Failure clue** — An isolated workload still depends on an unreachable management service.

**Try it** — Trace provisioning and telemetry across the diagram, marking each dependency and access boundary.

[Scope · Objective 3.3](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 3.4 · Physical placement {#topic-12}

Translate fleet services, management and workload domains into actual hosts, storage, links, addresses and locations. Place redundant paths on separate switches and identify where gateways, Automation and Operations run.

**Failure clue** — Two logical paths share one rack power source.

**Try it** — Check address allocation, name resolution, time sources, port capacity and rack failure exposure against the equipment list.

[Scope · Objective 3.4](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 3.5 · Availability zones {#topic-13}

Protection from a local host outage and protection from an entire zone outage require different independence assumptions. Size spare resources in each surviving zone for the services promised there.

**Failure clue** — Redundant hosts rely on the failed zone for identity.

**Try it** — Cross out one host and then a whole zone, recalculating available capacity and access each time.

[Scope · Objective 3.5](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 3.6 · Lifecycle and growth {#topic-14}

Maintenance temporarily reduces usable capacity while demand continues to grow. For four identical hosts with ten usable units each, reserve one host and plan against thirty units before other overhead.

**Failure clue** — Projected demand reaches thirty-two units during maintenance.

**Try it** — Calculate when demand first exceeds the reduced capacity and subtract procurement lead time.

[Scope · Objective 3.6](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 3.7 · Performance budgets {#topic-15}

A response budget must cover the entire request at representative load. For a 200 ms target with 140 ms spent in the application, allocate the remaining 60 ms across serial dependencies.

**Failure clue** — An average response masks slow requests at peak.

**Try it** — Compare the agreed percentile against a trace of peak requests and isolate the slow stage.

[Scope · Objective 3.7](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 3.8 · Continuity and recovery {#topic-16}

Continuity keeps an essential service usable during disruption. Recovery restores systems and data in dependency order. Set separate recovery time and data loss limits for management services and workload data.

**Failure clue** — A workload copy is ready before the identity service needed to use it.

**Try it** — Build a timed recovery sequence and compare the last usable transaction with the recovery point target.

[Scope · Objective 3.8](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 3.9 · Management and workload protection {#topic-17}

A control plane can affect many workloads, so its access model needs explicit boundaries. Separate infrastructure administration from application operation and document emergency access.

**Failure clue** — An application role can alter unrelated management objects.

**Try it** — Construct a permissions matrix and check one allowed and one denied action per role.

[Scope · Objective 3.9](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 3.10 · Migration waves {#topic-18}

A migration unit includes the application and the dependencies that must move with it. Pilot a reversible workload before moving a service with shared data and tight latency limits.

**Failure clue** — A moved application still calls a distant database over a slower link.

**Try it** — Compare dependency latency and transaction consistency before and after a simulated cutover, then define a rollback point.

[Scope · Objective 3.10](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 3.11 · Tenant consumption {#topic-19}

Tenant boundaries govern which users can request infrastructure and how consumption is controlled. Define approved content, quotas, automated network allocation and a separate path for namespace-based applications.

**Failure clue** — A request is approved but has no eligible storage or address pool.

**Try it** — Trace a VM and a modern application request from tenant identity through placement and cleanup.

[Scope · Objective 3.11](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

### 3.12 · Monitoring coverage {#topic-20}

Management telemetry describes platform health while workload measures reveal user impact. Pair a management collection heartbeat with a synthetic application transaction and assign separate responders.

**Failure clue** — An empty dashboard is mistaken for a healthy environment.

**Try it** — Simulate missing telemetry and slow transactions separately and identify the expected alert owner.

[Scope · Objective 3.12](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide)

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

A retailer needs separate production and test environments. Production must survive a host outage during seasonal peaks. Compare a shared cluster with dedicated clusters and justify a design. Can you show which resources remain after one host fails, how test workloads are constrained and what extra cost buys stronger isolation?

### Worked investigation

A proposed cluster has four hosts with 100 usable units each. Peak demand is 270 units and next year’s growth forecast is 20 percent.

1. Show normal and one-host-down capacity at both dates. Compare adding a host with reducing the growth commitment. Identify what else must be measured before signing off.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Reverse the simulated change and show which observations return to baseline.

**Expected reasoning** — The surviving hosts supply 300 units. Today’s margin is 30 units, but the forecast needs 324, a deficit of 24. A fifth identical host leaves 76 after one failure. Validate storage, network and placement constraints separately.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

Cover the explanations above. For each situation, choose the next check and explain what result would change your decision.

1. A hardware count alone cannot demonstrate continuity.
2. A requirement disappears between the service and rack views.
3. A plan counts unconfirmed rack power as guaranteed capacity.
4. A second copy survives host loss but contains the same unwanted change.
5. A mitigation depends on the same circuit as the primary service.
6. Nobody can explain why a less expensive shared cluster was rejected.
7. A passing idle test hides a peak shortfall.
8. A shared dependency forces both services to stop together.
9. An annual average hides the payroll cutoff.
10. A diagram shows servers but no owner for approval.
11. An isolated workload still depends on an unreachable management service.
12. Two logical paths share one rack power source.
13. Redundant hosts rely on the failed zone for identity.
14. Projected demand reaches thirty-two units during maintenance.
15. An average response masks slow requests at peak.
16. A workload copy is ready before the identity service needed to use it.
17. An application role can alter unrelated management objects.
18. A moved application still calls a distant database over a slower link.
19. A request is approved but has no eligible storage or address pool.
20. An empty dashboard is mistaken for a healthy environment.

## Answers and reasoning

1. Give the sponsor an outage timeline and ask which transactions must survive. Translate uninterrupted order entry into a maximum outage and acceptable number of missing orders.
2. Trace a single order to a host and back through the three diagrams. Show an order service, its isolated workload domain and the racks supporting it on separate diagrams.
3. Assign an owner and verification date to each assumption. Treat existing racks as a constraint and spare power as an assumption until measured.
4. Redundancy protects availability during a host failure, but it can replicate a bad change. Restore a known-good historical copy in isolation. Measure elapsed recovery time and identify the last correct transaction. Compare both with the recovery time and recovery point targets.
5. Record an owner, trigger and recovery action, then rehearse a missed delivery. For a delayed circuit, schedule a capacity test on an alternate path and define a postponement threshold.
6. Remove the release isolation requirement on paper and reassess the choice. Justify dedicated test capacity by release isolation and record its idle cost.
7. Write a pass condition and stop rule before evaluating the model. Use a synthetic checkout at peak load while simulating one unavailable host in a capacity model.
8. Draw the components affected by each maintenance event for both options. Compare shared and separate workload domains for teams with conflicting maintenance windows.
9. Record peak timing, tolerable downtime and the signatory for each condition. Ask how long payroll can pause at month end before selecting recovery infrastructure.
10. Walk through a rejected request and identify who can resolve it. Separate the tenant request path from the operator approval path.
11. Trace provisioning and telemetry across the diagram, marking each dependency and access boundary. Separate infrastructure transport from tenant routing and map who can provision and observe each network.
12. Check address allocation, name resolution, time sources, port capacity and rack failure exposure against the equipment list. Place redundant paths on separate switches and identify where gateways, Automation and Operations run.
13. Cross out one host and then a whole zone, recalculating available capacity and access each time. Size spare resources in each surviving zone for the services promised there.
14. Calculate when demand first exceeds the reduced capacity and subtract procurement lead time. For four identical hosts with ten usable units each, reserve one host and plan against thirty units before other overhead.
15. Compare the agreed percentile against a trace of peak requests and isolate the slow stage. For a 200 ms target with 140 ms spent in the application, allocate the remaining 60 ms across serial dependencies.
16. Build a timed recovery sequence and compare the last usable transaction with the recovery point target. Set separate recovery time and data loss limits for management services and workload data.
17. Construct a permissions matrix and check one allowed and one denied action per role. Separate infrastructure administration from application operation and document emergency access.
18. Compare dependency latency and transaction consistency before and after a simulated cutover, then define a rollback point. Pilot a reversible workload before moving a service with shared data and tight latency limits.
19. Trace a VM and a modern application request from tenant identity through placement and cleanup. Define approved content, quotas, automated network allocation and a separate path for namespace-based applications.
20. Simulate missing telemetry and slow transactions separately and identify the expected alert owner. Pair a management collection heartbeat with a synthetic application transaction and assign separate responders.

## Readiness checklist

- [ ] Explain [Business outcomes and service targets](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Three design views](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Classifying design inputs](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Five quality attributes](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Risk treatment](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Decision traceability](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Validation design](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Architecture alternatives](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Stakeholder discovery](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Conceptual model](#topic-10) and defend your choice using the evidence in the example.
- [ ] Explain [Fleet and domain relationships](#topic-11) and defend your choice using the evidence in the example.
- [ ] Explain [Physical placement](#topic-12) and defend your choice using the evidence in the example.
- [ ] Explain [Availability zones](#topic-13) and defend your choice using the evidence in the example.
- [ ] Explain [Lifecycle and growth](#topic-14) and defend your choice using the evidence in the example.
- [ ] Explain [Performance budgets](#topic-15) and defend your choice using the evidence in the example.
- [ ] Explain [Continuity and recovery](#topic-16) and defend your choice using the evidence in the example.
- [ ] Explain [Management and workload protection](#topic-17) and defend your choice using the evidence in the example.
- [ ] Explain [Migration waves](#topic-18) and defend your choice using the evidence in the example.
- [ ] Explain [Tenant consumption](#topic-19) and defend your choice using the evidence in the example.
- [ ] Explain [Monitoring coverage](#topic-20) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Business outcomes and service targets](#topic-1) | The customer describes the loss the organization cannot tolerate. Engineers turn that boundary into a test. |
| [Three design views](#topic-2) | A concept names participants and services. Logical design allocates functions. Physical design assigns resources and locations. |
| [Classifying design inputs](#topic-3) | A requirement states an outcome, a constraint limits choices, an assumption needs confirmation and a risk describes possible harm. |
| [Five quality attributes](#topic-4) | Availability concerns continued service, manageability the effort to operate it, performance the response under load, recoverability the return after loss and security the permitted actions. |
| [Risk treatment](#topic-5) | Express uncertainty as a cause, event and consequence. A mitigation reduces likelihood or impact and leaves residual exposure. |
| [Decision traceability](#topic-6) | A design record ties a choice and rejected alternatives to a specific requirement and its consequences. |
| [Validation design](#topic-7) | Acceptance evidence includes the initial conditions, test stimulus, measured result and a threshold. |
| [Architecture alternatives](#topic-8) | Sharing infrastructure can improve utilization while independent management boundaries can limit coordinated maintenance. |
| [Stakeholder discovery](#topic-9) | Business owners, support teams and compliance staff often define success differently. |
| [Conceptual model](#topic-10) | The model identifies services, actors and trust boundaries without committing to hardware. |
| [Fleet and domain relationships](#topic-11) | Model shared identity, naming and time services, fleet boundaries, management and workload domains, and how Automation and Operations reach each domain. |
| [Physical placement](#topic-12) | Translate fleet services, management and workload domains into actual hosts, storage, links, addresses and locations. |
| [Availability zones](#topic-13) | Protection from a local host outage and protection from an entire zone outage require different independence assumptions. |
| [Lifecycle and growth](#topic-14) | Maintenance temporarily reduces usable capacity while demand continues to grow. |
| [Performance budgets](#topic-15) | A response budget must cover the entire request at representative load. |
| [Continuity and recovery](#topic-16) | Continuity keeps an essential service usable during disruption. Recovery restores systems and data in dependency order. |
| [Management and workload protection](#topic-17) | A control plane can affect many workloads, so its access model needs explicit boundaries. |
| [Migration waves](#topic-18) | A migration unit includes the application and the dependencies that must move with it. |
| [Tenant consumption](#topic-19) | Tenant boundaries govern which users can request infrastructure and how consumption is controlled. |
| [Monitoring coverage](#topic-20) | Management telemetry describes platform health while workload measures reveal user impact. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vmware-cloud-foundation-architect-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [Capacity planning · HOL-2711-08-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware lab index with links to browser exercises. Verify sign-in and availability. Compare headroom after a host outage with planned growth and document the resource trade-off. The September 2026 catalog lists VCF 9.1 successors. Compare steps against the 9.0 exam version. No lab executed. | About 45–90 minutes for one guided task and notes (library estimate) |
| [VMware Cloud Foundation 9.0 lab descriptions](https://blogs.vmware.com/cloud-foundation/2025/06/19/vmware-cloud-foundation-9-0-hands-on-labs-dive-in-and-unlock-your-potential/) | Public article. VMware described the original self-paced labs as free. Compare the installer and network lab with the Operations exercise on health, flows and storage. For vSphere, focus on cluster images and lifecycle management. June 2025 index. Use the newer catalog for replacement IDs. A VCF lab does not establish VVF entitlement. | About 10–15 minutes to compare the five outlines (library estimate) |
