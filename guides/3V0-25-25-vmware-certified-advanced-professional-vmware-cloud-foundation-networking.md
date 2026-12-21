---
exam_code: 3V0-25-25
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vcap-networking-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Advanced Professional - VMware Cloud Foundation Networking Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vcap-networking-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — 3V0-25.25 · **Library key** — 3V0-25-25

**Preparation and eligibility** — The candidate profile calls for one to two years designing and administering NSX and at least two years in enterprise networking. This is a candidate profile. Confirm credential requirements with Broadcom.

**VERIFY CURRENT.** 60 items in a 135-minute appointment. Passing scaled score of 300. Verify current scheduling details. The first numbered objective in the supplied guide is 3.2. Sections 1 and 2 contain no testable objectives. Confirm current topology and feature support. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vcap-networking-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vcap-networking-exam-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 3.2 · NSX planes](#topic-1)

- [Objective 3.3 · Routing location](#topic-2)

- [Objective 3.4 · Multisite scope](#topic-3)

- [Objective 3.5 · Fleet boundaries](#topic-4)

- [Objective 3.6 · Path optimization](#topic-5)

- [Objective 4.1 · Federation rollout](#topic-6)

- [Objective 4.2 · Transport preparation](#topic-7)

- [Objective 4.3 · Edge cluster placement](#topic-8)

- [Objective 4.4 · Tier-0 routing](#topic-9)

- [Objective 4.5 · Logical segments](#topic-10)

- [Objective 4.6 · Tier-1 routing](#topic-11)

- [Objective 4.7 · Virtual private clouds](#topic-12)

- [Objective 4.8 · Stateful services](#topic-13)

- [Objective 4.9 · Project separation](#topic-14)

- [Objective 4.10 · Integration contracts](#topic-15)

- [Objective 4.11 · Operational continuity](#topic-16)

- [Objective 4.12 · Monitoring sources](#topic-17)

- [Objective 5.1 · Troubleshooting tools](#topic-18)

- [Objective 5.2 · Infrastructure faults](#topic-19)

- [Objective 5.3 · Routing faults](#topic-20)

- [Objective 5.4 · ECMP and availability](#topic-21)

- [Objective 5.5 · Packet walk](#topic-22)

## Decisions and failure modes

### 3.2 · NSX planes {#topic-1}

Management expresses intent, the control plane distributes state and the data plane forwards packets. Identify which plane should contain evidence of a change.

**Failure clue** — A saved segment does not establish working forwarding.

**Try it** — Compare declared configuration, realization status and a test flow.

[Scope · Objective 3.2](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 3.3 · Routing location {#topic-2}

Distributed routing can handle local forwarding near workloads while centralized paths concentrate selected services. Place flows according to state requirements and expected traffic volume.

**Failure clue** — Sending local traffic through a remote service point can increase latency.

**Try it** — Compare the hops for two internal subnets and an external destination.

[Scope · Objective 3.3](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 3.4 · Multisite scope {#topic-3}

A multisite design separates local failure boundaries from resources spanning locations. Stretch only resources that need shared reachability or mobility.

**Failure clue** — An intersite dependency can undermine local recovery.

**Try it** — Isolate one location on paper and list the remaining gateways and application paths.

[Scope · Objective 3.4](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 3.5 · Fleet boundaries {#topic-4}

A fleet groups environments for coordinated management while local instances retain distinct dependencies. Choose lifecycle boundaries based on ownership, compatibility and failure scope.

**Failure clue** — A shared maintenance window can affect redundant locations simultaneously.

**Try it** — Map each instance to its update order, dependencies and recovery owner.

[Scope · Objective 3.5](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 3.6 · Path optimization {#topic-5}

Forwarding cost depends on path length, available processing and the services traversed. Establish a baseline before considering a supported acceleration option.

**Failure clue** — Optimizing the datapath cannot fix a slow application dependency.

**Try it** — Compare throughput, latency and CPU at a fixed workload before and after a proposed change.

[Scope · Objective 3.6](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 4.1 · Federation rollout {#topic-6}

Global and local management coordinate policy spanning multiple locations. Validate manager compatibility, trust and intersite connectivity before onboarding locations.

**Failure clue** — A global object may fail to realize at one location.

**Try it** — Pilot a narrowly scoped object and compare its intended and realized locations.

[Scope · Objective 4.1](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 4.2 · Transport preparation {#topic-7}

Transport zones define participation while uplinks and tunnel endpoints carry connectivity. Match host preparation to physical VLANs, address pools and MTU requirements.

**Failure clue** — Small packets may pass across a path that cannot accommodate encapsulation.

**Try it** — Reconcile both tunnel endpoints and the minimum supported path MTU.

[Scope · Objective 4.2](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 4.3 · Edge cluster placement {#topic-8}

Edge nodes provide placement for services requiring centralized processing. Distribute nodes across independent physical failure boundaries and verify uplinks before assigning services.

**Failure clue** — Two nodes on one host may disappear together.

**Try it** — Model one failed host and check surviving service capacity and external connectivity.

[Scope · Objective 4.3](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 4.4 · Tier-0 routing {#topic-9}

A Tier-0 gateway connects logical networks to upstream routing. Select a compatible availability mode and plan interfaces, neighbors and prefixes before advertising.

**Failure clue** — An established routing adjacency does not guarantee a usable return route.

**Try it** — Compare the prefixes received by the upstream router with the expected workload ranges.

[Scope · Objective 4.4](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 4.5 · Logical segments {#topic-10}

A segment provides a layer-two attachment domain within an appropriate transport zone. Choose VLAN or overlay backing and the required gateway attachment.

**Failure clue** — A host outside the intended transport scope cannot provide the expected connectivity.

**Try it** — Compare same-segment and routed reachability for two test workloads.

[Scope · Objective 4.5](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 4.6 · Tier-1 routing {#topic-11}

A Tier-1 gateway connects workload segments and can link to Tier-0 for upstream destinations. Define which connected prefixes should be advertised northbound.

**Failure clue** — Local segment routing can succeed without external return reachability.

**Try it** — Trace one subnet from its gateway through Tier-0 to the upstream routing table.

[Scope · Objective 4.6](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 4.7 · Virtual private clouds {#topic-12}

A VPC defines a scoped networking environment with subnets and external connectivity choices. Select appropriate address ranges and an approved connectivity profile.

**Failure clue** — An internal subnet does not imply reachability outside the VPC.

**Try it** — Draw the allowed paths between two subnets and an external service.

[Scope · Objective 4.7](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 4.8 · Stateful services {#topic-13}

A stateful service retains information about active flows and may require consistent processing of both directions. Check the service placement and availability mode before enabling translation.

**Failure clue** — An asymmetric return path can miss the state associated with the original flow.

**Try it** — Record addresses before and after translation and map the reply to the responsible service.

[Scope · Objective 4.8](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 4.9 · Project separation {#topic-14}

Projects scope administrative ownership, delegated permissions and allocated resources. Separate provider-managed infrastructure from tenant-controlled objects.

**Failure clue** — A broad inherited role can undermine intended separation.

**Try it** — Compare object visibility and allowed changes for two restricted test roles.

[Scope · Objective 4.9](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 4.10 · Integration contracts {#topic-15}

An integration depends on endpoint identity, permissions, supported versions and synchronized object mappings. Plan ownership and reconciliation before connecting another management system.

**Failure clue** — Two controllers writing the same setting can cause repeated drift.

**Try it** — Trace one approved change from the authoritative system to its realized object.

[Scope · Objective 4.10](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 4.11 · Operational continuity {#topic-16}

Remote syslog preserves event history while backups preserve recoverable configuration. Set distinct retention and recovery targets for each.

**Failure clue** — A successful scheduled backup does not demonstrate restore readiness.

**Try it** — Verify a test event at the collector and document an isolated restore rehearsal with compatible software.

[Scope · Objective 4.11](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 4.12 · Monitoring sources {#topic-17}

Component health, network flow telemetry and event logs answer different operational questions. Use VCF Operations for trends and network-specific visibility for endpoint relationships.

**Failure clue** — An aggregate throughput graph can hide loss on one path.

**Try it** — Compare a fleet-level signal with flow observations from the same interval.

[Scope · Objective 4.12](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 5.1 · Troubleshooting tools {#topic-18}

Use NSX Traceflow to inspect a logical path for a synthetic test packet. Compare the last expected hop with the reported observations. A path through the overlay cannot establish that a remote application accepted a connection. [Broadcom diagnostic guidance](https://knowledge.broadcom.com/external/article/406414/datapath-capture-to-diagnose-datapath-co.html)

Inventory state describes intent while path analysis and logs help locate a failed transition. Start with configuration evidence for a realization error and flow evidence for a delivery complaint.

**Failure clue** — A simulated path may not reflect every physical dependency.

**Try it** — Compare the predicted next hop with available observations and identify an unverified boundary.

[Scope · Objective 5.1](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 5.2 · Infrastructure faults {#topic-19}

Management health, host preparation and tunnel connectivity can fail independently. Determine whether symptoms follow a host, edge or location before making changes.

**Failure clue** — Recreating a logical network can obscure an underlying uplink problem.

**Try it** — Compare a working transport node with the affected node and locate the first difference.

[Scope · Objective 5.2](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 5.3 · Routing faults {#topic-20}

Communication requires usable forwarding in both directions and applicable policy permission. Check attachment, gateway, route selection and return advertisements in order.

**Failure clue** — A default route may conceal a more specific incorrect route.

**Try it** — Perform a longest-prefix lookup for each direction and compare actual next hops.

[Scope · Objective 5.3](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 5.4 · ECMP and availability {#topic-21}

Equal-cost multipath provides multiple eligible next hops. High availability concerns continuity after a failure. Check whether the selected service supports the proposed path and failover behavior.

**Failure clue** — One long-lived flow may not use every equal-cost link.

**Try it** — Simulate removing one next hop and compare capacity for new flows with continuity of existing sessions.

[Scope · Objective 5.4](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

### 5.5 · Packet walk {#topic-22}

A packet walk follows the current source, destination, forwarding decision and service transformations at each boundary. Trace same-segment, routed internal and external traffic separately.

**Failure clue** — Assuming every packet visits an Edge can misplace the fault.

**Try it** — Draw the forward and return paths, marking each gateway lookup and any address translation.

[Scope · Objective 5.5](https://docs.broadcom.com/doc/vcap-networking-exam-guide)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

### Self-service Security with vDefend and VCF Automation

Provider guardrails and project-level self-service operate at different scopes. Map a proposed application rule to the relevant organization, project and VPC. Verify the permissions of the requesting identity and compare the expected application identity with the log context. [Self-service Security with vDefend and VCF Automation](https://blogs.vmware.com/security/2026/11/self-service-security-with-vdefend-and-vcf-automation.html)

**Scope** — VCF Automation 9.1 example. Check feature support and licensing on the selected build.

### VCF 9.0 Networking · VPC Distributed Network Connectivity

With centralized external connectivity, traffic passes from the transit gateway through Tier-0 on Edge VMs. In the distributed model described here, the transit gateway maps to a shared host VLAN. Compare that VLAN on source and destination hosts before approving a move. [VCF 9.0 Networking · VPC Distributed Network Connectivity](https://blogs.vmware.com/cloud-foundation/2025/06/25/vpc-distributed-network-connectivity-no-nsx-edge-vms/)

**Scope** — VCF 9.0 VPC design. This does not imply arbitrary stateful services can operate without Edge nodes.

### Self-service networking with Virtual Private Clouds

Project administrators allocate resources to VPCs. A private subnet is scoped to its VPC. Private Transit Gateway extends scope to the project, while public mode supports reachability from the physical network. If a workload receives an address but cannot reach a peer, compare the two subnet scopes before diagnosing address exhaustion. Check routing and policy separately. [Self-service networking with Virtual Private Clouds](https://blogs.vmware.com/cloud-foundation/2025/06/25/self-service-networking-with-virtual-private-clouds/)

**Scope** — VCF 9.0 guidance. Verify release-specific configuration and licensing for the deployed build.

### Operations in VMware Cloud Foundation 9.0

Active Findings surfaces issues matched against diagnostic signatures. Start with the affected object and timestamp, then compare metrics, logs and network flows before assigning cause. Supervisor and VKS monitoring use Telegraf to send inventory and metrics. If both disappear, test collection before assuming all guests failed. [Operations in VMware Cloud Foundation 9.0](https://blogs.vmware.com/cloud-foundation/2025/06/17/modern-infrastructure-operations-vcf-9-0/)

**Scope** — VCF 9.0 guidance. Verify release-specific configuration and licensing for the deployed build.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Planning exercise

A new application subnet can reach a service by address but fails when clients use its name. Diagram both request paths and choose the first two checks. Compare the returned address with the working destination and verify the client can reach its configured resolver. What result would shift the investigation away from DNS?

### Worked investigation

A service works by address from two segments. Only segment B fails by name. The local resolver answers with yesterday’s address and a 120-second remaining lifetime. The authoritative answer is correct.

1. Draw the resolution chain and subsequent connection separately. Predict the first result after expiry. Repeat with identical correct answers and a certificate issued for another host.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose one reversible change. Predict what will improve, then explain how to restore and verify the original state.

**Expected reasoning** — Check the cached answer after expiry before editing routes. When both answers match but identity validation fails, compare the requested name and certificate. A working address test can bypass both DNS and hostname validation.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

1. A VM reaches its peer on the same host but fails across hosts. What changed?
2. Policy intent looks correct. How do you distinguish publication from actual delivery?
3. Only return traffic fails between sites. Which lookup do you perform?

## Answers and reasoning

1. The second path uses additional transport dependencies. Compare tunnel health, physical reachability and supported frame size across the two hosts.
2. Check realization on the affected objects and compare a logical path analysis with endpoint observations. Intent alone does not prove forwarding.
3. Trace the destination’s route back to the original source, including any translation. A valid outward route cannot establish symmetry.

## Readiness checklist

- [ ] Explain [NSX planes](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Routing location](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Multisite scope](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Fleet boundaries](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Path optimization](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Federation rollout](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Transport preparation](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Edge cluster placement](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Tier-0 routing](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Logical segments](#topic-10) and defend your choice using the evidence in the example.
- [ ] Explain [Tier-1 routing](#topic-11) and defend your choice using the evidence in the example.
- [ ] Explain [Virtual private clouds](#topic-12) and defend your choice using the evidence in the example.
- [ ] Explain [Stateful services](#topic-13) and defend your choice using the evidence in the example.
- [ ] Explain [Project separation](#topic-14) and defend your choice using the evidence in the example.
- [ ] Explain [Integration contracts](#topic-15) and defend your choice using the evidence in the example.
- [ ] Explain [Operational continuity](#topic-16) and defend your choice using the evidence in the example.
- [ ] Explain [Monitoring sources](#topic-17) and defend your choice using the evidence in the example.
- [ ] Explain [Troubleshooting tools](#topic-18) and defend your choice using the evidence in the example.
- [ ] Explain [Infrastructure faults](#topic-19) and defend your choice using the evidence in the example.
- [ ] Explain [Routing faults](#topic-20) and defend your choice using the evidence in the example.
- [ ] Explain [ECMP and availability](#topic-21) and defend your choice using the evidence in the example.
- [ ] Explain [Packet walk](#topic-22) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [NSX planes](#topic-1) | Management expresses intent, the control plane distributes state and the data plane forwards packets. |
| [Routing location](#topic-2) | Distributed routing can handle local forwarding near workloads while centralized paths concentrate selected services. |
| [Multisite scope](#topic-3) | A multisite design separates local failure boundaries from resources spanning locations. |
| [Fleet boundaries](#topic-4) | A fleet groups environments for coordinated management while local instances retain distinct dependencies. |
| [Path optimization](#topic-5) | Forwarding cost depends on path length, available processing and the services traversed. |
| [Federation rollout](#topic-6) | Global and local management coordinate policy spanning multiple locations. |
| [Transport preparation](#topic-7) | Transport zones define participation while uplinks and tunnel endpoints carry connectivity. |
| [Edge cluster placement](#topic-8) | Edge nodes provide placement for services requiring centralized processing. |
| [Tier-0 routing](#topic-9) | A Tier-0 gateway connects logical networks to upstream routing. |
| [Logical segments](#topic-10) | A segment provides a layer-two attachment domain within an appropriate transport zone. |
| [Tier-1 routing](#topic-11) | A Tier-1 gateway connects workload segments and can link to Tier-0 for upstream destinations. |
| [Virtual private clouds](#topic-12) | A VPC defines a scoped networking environment with subnets and external connectivity choices. |
| [Stateful services](#topic-13) | A stateful service retains information about active flows and may require consistent processing of both directions. |
| [Project separation](#topic-14) | Projects scope administrative ownership, delegated permissions and allocated resources. |
| [Integration contracts](#topic-15) | An integration depends on endpoint identity, permissions, supported versions and synchronized object mappings. |
| [Operational continuity](#topic-16) | Remote syslog preserves event history while backups preserve recoverable configuration. |
| [Monitoring sources](#topic-17) | Component health, network flow telemetry and event logs answer different operational questions. |
| [Troubleshooting tools](#topic-18) | Inventory state describes intent while path analysis and logs help locate a failed transition. |
| [Infrastructure faults](#topic-19) | Management health, host preparation and tunnel connectivity can fail independently. |
| [Routing faults](#topic-20) | Communication requires usable forwarding in both directions and applicable policy permission. |
| [ECMP and availability](#topic-21) | Equal-cost multipath provides multiple eligible next hops. High availability concerns continuity after a failure. |
| [Packet walk](#topic-22) | A packet walk follows the current source, destination, forwarding decision and service transformations at each boundary. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vcap-networking-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [VPC networking · HOL-2704-02-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Compare network reachability within one VPC and across a project boundary. Draw the return path. September 2026 crosswalk to VCF 9.1. Some earlier exercises were combined. Verify the selected module and compare procedures with the exam baseline. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
| [VCF 9.0 platform, Automation and Operations lab outlines](https://blogs.vmware.com/cloud-foundation/2025/06/19/vmware-cloud-foundation-9-0-hands-on-labs-dive-in-and-unlock-your-potential/) | Public VMware article with links to guided labs. Check registration and current catalog access. Select the matching module on installer and VPC design, tenant provisioning, vSAN monitoring or Supervisor. Document how you would verify one state change. June 2025 guide. Original labs were advertised as free. Find replacements in the September 2026 crosswalk. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
