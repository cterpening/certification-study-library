---
exam_code: 3V0-11-26
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vcap-admin-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Advanced Professional - VMware Cloud Foundation Administrator Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vcap-admin-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — 3V0-11.26 · **Library key** — 3V0-11-26

**Preparation and eligibility** — The candidate profile emphasizes operating, maintaining and scaling complex VCF deployments. Confirm formal attainment requirements with Broadcom.

**VERIFY CURRENT.** Proctored through Pearson VUE. 60 items, 135-minute appointment and scaled passing score of 300. The 60 objectives are in section 4. Their number does not establish one question per objective. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vcap-admin-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vcap-admin-exam-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 4.1 · vSAN cluster](#topic-1)

- [Objective 4.2 · Stretched storage](#topic-2)

- [Objective 4.3 · External storage](#topic-3)

- [Objective 4.4 · Capacity sharing](#topic-4)

- [Objective 4.5 · vSAN encryption](#topic-5)

- [Objective 4.6 · Data protection](#topic-6)

- [Objective 4.7 · Cluster maintenance](#topic-7)

- [Objective 4.8 · Stretched maintenance](#topic-8)

- [Objective 4.9 · Storage policy](#topic-9)

- [Objective 4.10 · Advanced controls](#topic-10)

- [Objective 4.11 · VM administration](#topic-11)

- [Objective 4.12 · Advanced networking](#topic-12)

- [Objective 4.13 · CPU tuning](#topic-13)

- [Objective 4.14 · Memory tuning](#topic-14)

- [Objective 4.15 · vCenter performance](#topic-15)

- [Objective 4.16 · Component health](#topic-16)

- [Objective 4.17 · vSphere access](#topic-17)

- [Objective 4.18 · Trusted environments](#topic-18)

- [Objective 4.19 · Provider sign-in](#topic-19)

- [Objective 4.20 · Provider libraries](#topic-20)

- [Objective 4.21 · Provider roles](#topic-21)

- [Objective 4.22 · Organization setup](#topic-22)

- [Objective 4.23 · Provider consumption](#topic-23)

- [Objective 4.24 · Tenant identity](#topic-24)

- [Objective 4.25 · Tenant roles](#topic-25)

- [Objective 4.26 · Projects](#topic-26)

- [Objective 4.27 · Governance](#topic-27)

- [Objective 4.28 · Namespace classes](#topic-28)

- [Objective 4.29 · VPC connectivity](#topic-29)

- [Objective 4.30 · Supervisor network](#topic-30)

- [Objective 4.31 · Supervisor add-ons](#topic-31)

- [Objective 4.32 · VKS rolling changes](#topic-32)

- [Objective 4.33 · Package sources](#topic-33)

- [Objective 4.34 · Supervisor service upgrades](#topic-34)

- [Objective 4.35 · Operations upkeep](#topic-35)

- [Objective 4.36 · Reclamation](#topic-36)

- [Objective 4.37 · Rightsizing](#topic-37)

- [Objective 4.38 · Capacity scenarios](#topic-38)

- [Objective 4.39 · Cost management](#topic-39)

- [Objective 4.40 · Operations policy](#topic-40)

- [Objective 4.41 · Placement intent](#topic-41)

- [Objective 4.42 · Business applications](#topic-42)

- [Objective 4.43 · Alert construction](#topic-43)

- [Objective 4.44 · Fleet expansion](#topic-44)

- [Objective 4.45 · Fleet upgrades](#topic-45)

- [Objective 4.46 · Single sign-on](#topic-46)

- [Objective 4.47 · Configuration drift](#topic-47)

- [Objective 4.48 · NSX Federation deployment](#topic-48)

- [Objective 4.49 · Transport components](#topic-49)

- [Objective 4.50 · Edge clusters](#topic-50)

- [Objective 4.51 · Tier-0 gateway](#topic-51)

- [Objective 4.52 · VRF separation](#topic-52)

- [Objective 4.53 · Logical segments](#topic-53)

- [Objective 4.54 · Tier-1 gateway](#topic-54)

- [Objective 4.55 · Virtual private cloud](#topic-55)

- [Objective 4.56 · DHCP](#topic-56)

- [Objective 4.57 · Address translation](#topic-57)

- [Objective 4.58 · NSX projects](#topic-58)

- [Objective 4.59 · NSX integrations](#topic-59)

- [Objective 4.60 · NSX operations](#topic-60)

## Decisions and failure modes

### 4.1 · vSAN cluster {#topic-1}

Local devices form shared policy-managed storage. Validate supported hardware and storage networking before claiming disks.

**Failure clue** — Inconsistent MTU interrupts communication.

**Try it** — Compare host health and datastore capacity.

[Scope · Objective 4.1](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.2 · Stretched storage {#topic-2}

Two data sites depend on independent witness placement. Map fault domains before assigning hosts.

**Failure clue** — Witness placement can share site risk.

**Try it** — Diagram quorum after each site loss.

[Scope · Objective 4.2](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.3 · External storage {#topic-3}

Hosts need consistent access to shared storage. Verify supported NFS or block topology.

**Failure clue** — Missing presentation prevents placement.

**Try it** — Compare datastore visibility across hosts.

[Scope · Objective 4.3](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.4 · Capacity sharing {#topic-4}

Client clusters consume storage from another cluster. Compare remote capacity with network cost.

**Failure clue** — Remote path failure impacts healthy compute.

**Try it** — Map datastore consumers to serving clusters.

[Scope · Objective 4.4](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.5 · vSAN encryption {#topic-5}

Data at rest and data in transit address different exposure. Verify key recovery before enabling storage encryption.

**Failure clue** — Lost keys threaten recovery.

**Try it** — Document key backup and restore dependencies.

[Scope · Objective 4.5](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.6 · Data protection {#topic-6}

Recovery points preserve earlier workload states. Choose schedules against data-loss tolerance.

**Failure clue** — Local history may share storage failure.

**Try it** — Plan an isolated restore and verify timestamps.

[Scope · Objective 4.6](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.7 · Cluster maintenance {#topic-7}

Host evacuation changes placement and free capacity. Preview policy impact before maintenance.

**Failure clue** — Resynchronization exhausts space.

**Try it** — Check compliance after resync.

[Scope · Objective 4.7](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.8 · Stretched maintenance {#topic-8}

Site and witness health affect maintenance safety. Review existing faults before removing capacity.

**Failure clue** — Simultaneous site work threatens quorum.

**Try it** — Compare witness reachability from both sites.

[Scope · Objective 4.8](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.9 · Storage policy {#topic-9}

Object placement follows resilience and efficiency rules. Choose compatible failure tolerance.

**Failure clue** — Assigned policies may remain noncompliant.

**Try it** — Inspect effective compliance after placement.

[Scope · Objective 4.9](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.10 · Advanced controls {#topic-10}

Host settings alter behavior beyond cluster defaults. Record scope and previous value before changes.

**Failure clue** — Overrides create inconsistent hosts.

**Try it** — Compare against an approved baseline.

[Scope · Objective 4.10](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.11 · VM administration {#topic-11}

Templates, placement and migration govern VM lifecycle. Check destination compatibility before migration.

**Failure clue** — Missing network breaks guest access.

**Try it** — Validate guest health after relocation.

[Scope · Objective 4.11](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.12 · Advanced networking {#topic-12}

Distributed switching separates port policy from physical uplinks. Map traffic classes to uplink redundancy.

**Failure clue** — Mismatched VLANs cause intermittent loss.

**Try it** — Trace a VM port to each physical switch.

[Scope · Objective 4.12](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.13 · CPU tuning {#topic-13}

Ready time reflects scheduling delays. Compare contention with guest demand before resizing.

**Failure clue** — Excess vCPUs reduce placement flexibility.

**Try it** — Compare ready time at equivalent loads.

[Scope · Objective 4.13](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.14 · Memory tuning {#topic-14}

Guest pressure differs from host reclamation. Inspect swapping and active demand before reserving RAM.

**Failure clue** — Excess reservations narrow placement choices.

**Try it** — Compare guest paging with host swap activity.

[Scope · Objective 4.14](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.15 · vCenter performance {#topic-15}

Management workloads include inventory queries and scheduled tasks. Correlate task delays with appliance pressure.

**Failure clue** — Aggressive polling adds load.

**Try it** — Compare task duration before and after staggering reports.

[Scope · Objective 4.15](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.16 · Component health {#topic-16}

Host, cluster and VM metrics provide different perspectives. Select counters matching symptom scope.

**Failure clue** — Long averages hide bursts.

**Try it** — Align sampling windows for affected objects.

[Scope · Objective 4.16](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.17 · vSphere access {#topic-17}

Permissions bind identities and roles to inventory objects. Scope grants to required objects.

**Failure clue** — Inherited rights broaden access.

**Try it** — Compare effective permissions for two test users.

[Scope · Objective 4.17](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.18 · Trusted environments {#topic-18}

VM encryption protects data while attestation evaluates host trust. Map key and trust dependencies before migration.

**Failure clue** — Destination hosts may lack key access.

**Try it** — Specify restore and trust checks.

[Scope · Objective 4.18](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.19 · Provider sign-in {#topic-19}

The provider portal depends on a trusted identity source. Validate issuer, claims and group mapping.

**Failure clue** — Successful authentication can lack operator rights.

**Try it** — Test a designated provider identity.

[Scope · Objective 4.19](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.20 · Provider libraries {#topic-20}

Published content supplies reusable deployment artifacts. Version and validate images before sharing.

**Failure clue** — Stale replicas distribute obsolete templates.

**Try it** — Compare source version with tenant-visible content.

[Scope · Objective 4.20](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.21 · Provider roles {#topic-21}

Provider authority controls shared administrative functions. Separate catalog maintenance from organization administration.

**Failure clue** — Overbroad roles expose unrelated tenants.

**Try it** — List allowed actions for each operator group.

[Scope · Objective 4.21](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.22 · Organization setup {#topic-22}

Organizations separate consumers and their allocated resources. Define ownership, identity and service scope first.

**Failure clue** — A tenant without capacity cannot deploy.

**Try it** — Trace a pilot request to its region.

[Scope · Objective 4.22](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.23 · Provider consumption {#topic-23}

A provider consumption organization supports internal consumption. Separate internal requests from administrative duties.

**Failure clue** — Provider permissions can mask missing consumer access.

**Try it** — Validate catalog access as an internal consumer.

[Scope · Objective 4.23](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.24 · Tenant identity {#topic-24}

An All Apps organization needs identity mappings for its users. Choose the correct organization and identity source.

**Failure clue** — Similar group names cause incorrect assignment.

**Try it** — Compare issuer and claims against the intended tenant.

[Scope · Objective 4.24](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.25 · Tenant roles {#topic-25}

Organization and project permissions have different reach. Grant project access for a single team.

**Failure clue** — Organization-wide rights exceed project needs.

**Try it** — Check a second project remains inaccessible.

[Scope · Objective 4.25](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.26 · Projects {#topic-26}

Projects connect members to approved resources. Assign deployment scope and capacity by team.

**Failure clue** — Membership alone supplies no capacity.

**Try it** — Verify eligible placement for a small request.

[Scope · Objective 4.26](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.27 · Governance {#topic-27}

Policies constrain requests and their lifecycle. Match approvals and leases to risk.

**Failure clue** — Overlapping rules produce unexpected outcomes.

**Try it** — Compare two sample requests against effective rules.

[Scope · Objective 4.27](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.28 · Namespace classes {#topic-28}

Reusable settings standardize namespace provisioning. Choose resource limits and permitted storage by workload.

**Failure clue** — A class may reference unavailable resources.

**Try it** — Compare resulting namespace settings with the class.

[Scope · Objective 4.28](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.29 · VPC connectivity {#topic-29}

Connectivity profiles define how tenant networks reach other networks. Select external reachability only where needed.

**Failure clue** — Address overlap undermines routing.

**Try it** — Trace address allocation and return path.

[Scope · Objective 4.29](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.30 · Supervisor network {#topic-30}

Supervisor deployment requires compatible networking and load balancing. Compare NSX VPC, segment and distributed switch options with Avi support.

**Failure clue** — Unsupported combinations prevent provisioning.

**Try it** — Document endpoint, address pool and routing dependencies.

[Scope · Objective 4.30](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.31 · Supervisor add-ons {#topic-31}

Services extend platform functionality for dependent workloads. Inventory dependencies before removing registry or DNS services.

**Failure clue** — Removal disrupts consumers.

**Try it** — Check service health and one dependent workload.

[Scope · Objective 4.31](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.32 · VKS rolling changes {#topic-32}

Node replacement needs spare capacity and workload availability. Check versions and disruption budgets before rollout.

**Failure clue** — A restrictive budget stalls eviction.

**Try it** — Track replacement readiness and remaining replicas.

[Scope · Objective 4.32](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.33 · Package sources {#topic-33}

Repositories describe available packages while registries serve images. Validate credentials and trust for both.

**Failure clue** — Visible metadata does not prove image access.

**Try it** — Compare package status with image pull events.

[Scope · Objective 4.33](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.34 · Supervisor service upgrades {#topic-34}

Service versions must align with the underlying platform. Check compatibility before sequencing upgrades.

**Failure clue** — Unsupported dependencies break reconciliation.

**Try it** — Compare service conditions and consumer health.

[Scope · Objective 4.34](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.35 · Operations upkeep {#topic-35}

Reliable dashboards depend on functioning collectors and integrations. Review collection failures before tuning alerts.

**Failure clue** — Stale samples hide outages.

**Try it** — Check last successful collection per account.

[Scope · Objective 4.35](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.36 · Reclamation {#topic-36}

Idle resources may retain capacity without serving demand. Obtain owner confirmation before decommissioning.

**Failure clue** — Seasonal workloads appear abandoned.

**Try it** — Document recoverability and expected savings.

[Scope · Objective 4.36](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.37 · Rightsizing {#topic-37}

Resource allocation should reflect measured demand. Adjust one dimension against representative peaks.

**Failure clue** — Short observation windows understate demand.

**Try it** — Compare percentile latency after a proposed resize.

[Scope · Objective 4.37](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.38 · Capacity scenarios {#topic-38}

Forecasts model future demand against available headroom. Test growth together with host maintenance.

**Failure clue** — Ignoring reservations inflates usable capacity.

**Try it** — Compare time to exhaustion under two assumptions.

[Scope · Objective 4.38](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.39 · Cost management {#topic-39}

Cost drivers translate infrastructure consumption into estimates. Set rates and allocation rules before comparing teams.

**Failure clue** — Inconsistent billing periods distort results.

**Try it** — Reconcile one workload estimate with its consumption.

[Scope · Objective 4.39](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.40 · Operations policy {#topic-40}

Policy scope determines which monitoring settings apply. Test changes on a limited object group.

**Failure clue** — A higher-priority policy may override changes.

**Try it** — Inspect effective policy for a sample object.

[Scope · Objective 4.40](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.41 · Placement intent {#topic-41}

Business restrictions and operational optimization serve different goals. Document mandatory separation before optimizing placement.

**Failure clue** — Optimization cannot resolve contradictory restrictions.

**Try it** — Compare candidate hosts before and after constraints.

[Scope · Objective 4.41](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.42 · Business applications {#topic-42}

Grouping dependent components gives service-level context. Include shared dependencies explicitly.

**Failure clue** — Missing tiers conceal service impact.

**Try it** — Trace a frontend alert through the application map.

[Scope · Objective 4.42](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.43 · Alert construction {#topic-43}

Symptoms and thresholds determine when alerts fire. Use persistence to distinguish spikes from sustained faults.

**Failure clue** — Overly broad scope creates noise.

**Try it** — Specify trigger, notification and clearing criteria.

[Scope · Objective 4.43](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.44 · Fleet expansion {#topic-44}

Scaling changes shared management demand and failure boundaries. Compare additional clusters with separate instances.

**Failure clue** — Ignoring collector limits leaves gaps.

**Try it** — Calculate added objects and monitoring load.

[Scope · Objective 4.44](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.45 · Fleet upgrades {#topic-45}

Component compatibility governs upgrade order. Review prechecks and recovery plans before each stage.

**Failure clue** — Partial upgrades leave mixed releases.

**Try it** — Check component versions and health between stages.

[Scope · Objective 4.45](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.46 · Single sign-on {#topic-46}

Federated authentication depends on identity trust and role mapping. Establish recovery access before changing providers.

**Failure clue** — Clock or certificate errors interrupt sign-in.

**Try it** — Validate login and effective roles separately.

[Scope · Objective 4.46](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.47 · Configuration drift {#topic-47}

Drift compares observed settings with an intended baseline. Classify approved exceptions before remediation.

**Failure clue** — An obsolete baseline flags valid changes.

**Try it** — Compare a changed setting with its approval record.

[Scope · Objective 4.47](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.48 · NSX Federation deployment {#topic-48}

Global Manager coordinates policy across participating locations in NSX Federation. Each site has a Local Manager. For site registration, verify the cluster virtual IP or its fully qualified domain name. An individual node can answer management requests while location registration fails. [Broadcom registration example](https://knowledge.broadcom.com/external/article/401580/nsxt-federation-deployment-unable-to-add.html)

Prepare the Global Manager and the Local Manager clusters. Check compatible releases, connectivity and trust before registering each location. Confirm synchronization before applying a pilot policy.

**Failure clue** — Manager availability alone cannot prove forwarding.

**Try it** — Check registered locations and compare the global policy with its realized scope on each Local Manager.

[Scope · Objective 4.48](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.49 · Transport components {#topic-49}

Uplink profiles and transport zones define host connectivity. Match logical uplinks to physical adapters.

**Failure clue** — A missing zone limits segment reachability.

**Try it** — Compare host transport configuration across clusters.

[Scope · Objective 4.49](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.50 · Edge clusters {#topic-50}

Edge nodes host centralized network functions. Distribute nodes across failure domains.

**Failure clue** — Colocation defeats redundancy.

**Try it** — Map each node to uplinks and host placement.

[Scope · Objective 4.50](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.51 · Tier-0 gateway {#topic-51}

Tier-0 connects virtual networks to upstream routing. Coordinate interfaces and route exchange with physical networking.

**Failure clue** — Missing return routes cause asymmetric failures.

**Try it** — Trace advertised prefixes and upstream next hops.

[Scope · Objective 4.51](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.52 · VRF separation {#topic-52}

Virtual routing and forwarding separates routing tables. Choose separate contexts for independent address spaces.

**Failure clue** — Unplanned route sharing breaks isolation.

**Try it** — Compare identical prefixes in two contexts.

[Scope · Objective 4.52](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.53 · Logical segments {#topic-53}

A segment provides a logical layer-two network. Choose the correct transport zone and gateway.

**Failure clue** — A detached segment lacks routed connectivity.

**Try it** — Compare same-subnet and gateway reachability.

[Scope · Objective 4.53](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.54 · Tier-1 gateway {#topic-54}

Tier-1 connects application segments to higher-level routing. Configure route advertisement for required networks.

**Failure clue** — Local routing may work without upstream visibility.

**Try it** — Trace a workload prefix toward Tier-0.

[Scope · Objective 4.54](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.55 · Virtual private cloud {#topic-55}

A VPC delegates networking to a consumer boundary. Choose subnet scope by required reachability.

**Failure clue** — Private addresses alone do not ensure inter-project connectivity.

**Try it** — Compare local and external flows.

[Scope · Objective 4.55](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.56 · DHCP {#topic-56}

Address assignment depends on available leases and server reachability. Choose local service or relay according to server location.

**Failure clue** — Exhausted pools strand new clients.

**Try it** — Verify lease, gateway and resolver options.

[Scope · Objective 4.56](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.57 · Address translation {#topic-57}

Source translation changes outbound identity while destination translation maps inbound targets. Match translation direction to the requested flow.

**Failure clue** — Translation alone does not grant permission.

**Try it** — Write original and translated address pairs.

[Scope · Objective 4.57](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.58 · NSX projects {#topic-58}

Projects partition delegated network administration. Assign scoped roles and resource limits.

**Failure clue** — Shared objects may have different ownership.

**Try it** — Compare project visibility for two administrators.

[Scope · Objective 4.58](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.59 · NSX integrations {#topic-59}

External integrations depend on identity, compatibility and endpoint trust. Validate service account permissions before onboarding.

**Failure clue** — Expired credentials stop synchronization.

**Try it** — Compare inventory timestamps on both sides.

[Scope · Objective 4.59](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

### 4.60 · NSX operations {#topic-60}

Remote logs preserve events while backups protect configuration. Define retention and recovery objectives separately.

**Failure clue** — Successful backups may lack tested restoration.

**Try it** — Verify a timestamped log and document isolated restore criteria.

[Scope · Objective 4.60](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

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

Prepare a phased upgrade plan for a fictional environment with a short maintenance window. Include dependencies, recovery preparation and a checkpoint before the next phase. Specify the evidence needed to proceed, a measurable stop condition and a supported recovery option to confirm for the installed release.

### Worked investigation

A maintenance window is 90 minutes. Prechecks require 10, the pilot 25, validation 15 and rollback 30. A second change needs 20 minutes plus another 10 for verification.

1. Calculate the latest safe rollback decision. Add a retry taking 15 minutes during the pilot. Decide whether either run can safely include the second change.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose one reversible change. Predict what will improve, then explain how to restore and verify the original state.

**Expected reasoning** — Rollback must start by minute 60. The first plan reaches the pilot checkpoint at 50, leaving 10 minutes of contingency. The retry moves the checkpoint to 65. Define the earlier stop rule and schedule the second phase separately.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

1. A small network probe succeeds but large storage transfers stall. Which setting should you reconcile?
2. Global Manager cannot add a location. Which address do you validate?
3. A pilot upgrade is healthy but the rollback deadline has passed. Can the next wave start?

## Answers and reasoning

1. Compare the maximum transmission unit across the VMkernel interface, virtual switch and physical path. A small probe cannot establish end-to-end support for larger frames.
2. Check the cluster virtual endpoint and trust relationship. An individual Manager node address is not equivalent to the cluster endpoint.
3. Stop. Restore a safe decision window and confirm recovery readiness. Pilot health does not extend the approved window.

## Readiness checklist

- [ ] Explain [vSAN cluster](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Stretched storage](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [External storage](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Capacity sharing](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [vSAN encryption](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Data protection](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Cluster maintenance](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Stretched maintenance](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Storage policy](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Advanced controls](#topic-10) and defend your choice using the evidence in the example.
- [ ] Explain [VM administration](#topic-11) and defend your choice using the evidence in the example.
- [ ] Explain [Advanced networking](#topic-12) and defend your choice using the evidence in the example.
- [ ] Explain [CPU tuning](#topic-13) and defend your choice using the evidence in the example.
- [ ] Explain [Memory tuning](#topic-14) and defend your choice using the evidence in the example.
- [ ] Explain [vCenter performance](#topic-15) and defend your choice using the evidence in the example.
- [ ] Explain [Component health](#topic-16) and defend your choice using the evidence in the example.
- [ ] Explain [vSphere access](#topic-17) and defend your choice using the evidence in the example.
- [ ] Explain [Trusted environments](#topic-18) and defend your choice using the evidence in the example.
- [ ] Explain [Provider sign-in](#topic-19) and defend your choice using the evidence in the example.
- [ ] Explain [Provider libraries](#topic-20) and defend your choice using the evidence in the example.
- [ ] Explain [Provider roles](#topic-21) and defend your choice using the evidence in the example.
- [ ] Explain [Organization setup](#topic-22) and defend your choice using the evidence in the example.
- [ ] Explain [Provider consumption](#topic-23) and defend your choice using the evidence in the example.
- [ ] Explain [Tenant identity](#topic-24) and defend your choice using the evidence in the example.
- [ ] Explain [Tenant roles](#topic-25) and defend your choice using the evidence in the example.
- [ ] Explain [Projects](#topic-26) and defend your choice using the evidence in the example.
- [ ] Explain [Governance](#topic-27) and defend your choice using the evidence in the example.
- [ ] Explain [Namespace classes](#topic-28) and defend your choice using the evidence in the example.
- [ ] Explain [VPC connectivity](#topic-29) and defend your choice using the evidence in the example.
- [ ] Explain [Supervisor network](#topic-30) and defend your choice using the evidence in the example.
- [ ] Explain [Supervisor add-ons](#topic-31) and defend your choice using the evidence in the example.
- [ ] Explain [VKS rolling changes](#topic-32) and defend your choice using the evidence in the example.
- [ ] Explain [Package sources](#topic-33) and defend your choice using the evidence in the example.
- [ ] Explain [Supervisor service upgrades](#topic-34) and defend your choice using the evidence in the example.
- [ ] Explain [Operations upkeep](#topic-35) and defend your choice using the evidence in the example.
- [ ] Explain [Reclamation](#topic-36) and defend your choice using the evidence in the example.
- [ ] Explain [Rightsizing](#topic-37) and defend your choice using the evidence in the example.
- [ ] Explain [Capacity scenarios](#topic-38) and defend your choice using the evidence in the example.
- [ ] Explain [Cost management](#topic-39) and defend your choice using the evidence in the example.
- [ ] Explain [Operations policy](#topic-40) and defend your choice using the evidence in the example.
- [ ] Explain [Placement intent](#topic-41) and defend your choice using the evidence in the example.
- [ ] Explain [Business applications](#topic-42) and defend your choice using the evidence in the example.
- [ ] Explain [Alert construction](#topic-43) and defend your choice using the evidence in the example.
- [ ] Explain [Fleet expansion](#topic-44) and defend your choice using the evidence in the example.
- [ ] Explain [Fleet upgrades](#topic-45) and defend your choice using the evidence in the example.
- [ ] Explain [Single sign-on](#topic-46) and defend your choice using the evidence in the example.
- [ ] Explain [Configuration drift](#topic-47) and defend your choice using the evidence in the example.
- [ ] Explain [NSX Federation deployment](#topic-48) and defend your choice using the evidence in the example.
- [ ] Explain [Transport components](#topic-49) and defend your choice using the evidence in the example.
- [ ] Explain [Edge clusters](#topic-50) and defend your choice using the evidence in the example.
- [ ] Explain [Tier-0 gateway](#topic-51) and defend your choice using the evidence in the example.
- [ ] Explain [VRF separation](#topic-52) and defend your choice using the evidence in the example.
- [ ] Explain [Logical segments](#topic-53) and defend your choice using the evidence in the example.
- [ ] Explain [Tier-1 gateway](#topic-54) and defend your choice using the evidence in the example.
- [ ] Explain [Virtual private cloud](#topic-55) and defend your choice using the evidence in the example.
- [ ] Explain [DHCP](#topic-56) and defend your choice using the evidence in the example.
- [ ] Explain [Address translation](#topic-57) and defend your choice using the evidence in the example.
- [ ] Explain [NSX projects](#topic-58) and defend your choice using the evidence in the example.
- [ ] Explain [NSX integrations](#topic-59) and defend your choice using the evidence in the example.
- [ ] Explain [NSX operations](#topic-60) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [vSAN cluster](#topic-1) | Local devices form shared policy-managed storage. |
| [Stretched storage](#topic-2) | Two data sites depend on independent witness placement. |
| [External storage](#topic-3) | Hosts need consistent access to shared storage. |
| [Capacity sharing](#topic-4) | Client clusters consume storage from another cluster. |
| [vSAN encryption](#topic-5) | Data at rest and data in transit address different exposure. |
| [Data protection](#topic-6) | Recovery points preserve earlier workload states. |
| [Cluster maintenance](#topic-7) | Host evacuation changes placement and free capacity. |
| [Stretched maintenance](#topic-8) | Site and witness health affect maintenance safety. |
| [Storage policy](#topic-9) | Object placement follows resilience and efficiency rules. |
| [Advanced controls](#topic-10) | Host settings alter behavior beyond cluster defaults. |
| [VM administration](#topic-11) | Templates, placement and migration govern VM lifecycle. |
| [Advanced networking](#topic-12) | Distributed switching separates port policy from physical uplinks. |
| [CPU tuning](#topic-13) | Ready time reflects scheduling delays. |
| [Memory tuning](#topic-14) | Guest pressure differs from host reclamation. |
| [vCenter performance](#topic-15) | Management workloads include inventory queries and scheduled tasks. |
| [Component health](#topic-16) | Host, cluster and VM metrics provide different perspectives. |
| [vSphere access](#topic-17) | Permissions bind identities and roles to inventory objects. |
| [Trusted environments](#topic-18) | VM encryption protects data while attestation evaluates host trust. |
| [Provider sign-in](#topic-19) | The provider portal depends on a trusted identity source. |
| [Provider libraries](#topic-20) | Published content supplies reusable deployment artifacts. |
| [Provider roles](#topic-21) | Provider authority controls shared administrative functions. |
| [Organization setup](#topic-22) | Organizations separate consumers and their allocated resources. |
| [Provider consumption](#topic-23) | A provider consumption organization supports internal consumption. |
| [Tenant identity](#topic-24) | An All Apps organization needs identity mappings for its users. |
| [Tenant roles](#topic-25) | Organization and project permissions have different reach. |
| [Projects](#topic-26) | Projects connect members to approved resources. |
| [Governance](#topic-27) | Policies constrain requests and their lifecycle. |
| [Namespace classes](#topic-28) | Reusable settings standardize namespace provisioning. |
| [VPC connectivity](#topic-29) | Connectivity profiles define how tenant networks reach other networks. |
| [Supervisor network](#topic-30) | Supervisor deployment requires compatible networking and load balancing. |
| [Supervisor add-ons](#topic-31) | Services extend platform functionality for dependent workloads. |
| [VKS rolling changes](#topic-32) | Node replacement needs spare capacity and workload availability. |
| [Package sources](#topic-33) | Repositories describe available packages while registries serve images. |
| [Supervisor service upgrades](#topic-34) | Service versions must align with the underlying platform. |
| [Operations upkeep](#topic-35) | Reliable dashboards depend on functioning collectors and integrations. |
| [Reclamation](#topic-36) | Idle resources may retain capacity without serving demand. |
| [Rightsizing](#topic-37) | Resource allocation should reflect measured demand. |
| [Capacity scenarios](#topic-38) | Forecasts model future demand against available headroom. |
| [Cost management](#topic-39) | Cost drivers translate infrastructure consumption into estimates. |
| [Operations policy](#topic-40) | Policy scope determines which monitoring settings apply. |
| [Placement intent](#topic-41) | Business restrictions and operational optimization serve different goals. |
| [Business applications](#topic-42) | Grouping dependent components gives service-level context. |
| [Alert construction](#topic-43) | Symptoms and thresholds determine when alerts fire. |
| [Fleet expansion](#topic-44) | Scaling changes shared management demand and failure boundaries. |
| [Fleet upgrades](#topic-45) | Component compatibility governs upgrade order. |
| [Single sign-on](#topic-46) | Federated authentication depends on identity trust and role mapping. |
| [Configuration drift](#topic-47) | Drift compares observed settings with an intended baseline. |
| [NSX Federation deployment](#topic-48) | Managers and prepared hosts serve distinct purposes. |
| [Transport components](#topic-49) | Uplink profiles and transport zones define host connectivity. |
| [Edge clusters](#topic-50) | Edge nodes host centralized network functions. |
| [Tier-0 gateway](#topic-51) | Tier-0 connects virtual networks to upstream routing. |
| [VRF separation](#topic-52) | Virtual routing and forwarding separates routing tables. |
| [Logical segments](#topic-53) | A segment provides a logical layer-two network. |
| [Tier-1 gateway](#topic-54) | Tier-1 connects application segments to higher-level routing. |
| [Virtual private cloud](#topic-55) | A VPC delegates networking to a consumer boundary. |
| [DHCP](#topic-56) | Address assignment depends on available leases and server reachability. |
| [Address translation](#topic-57) | Source translation changes outbound identity while destination translation maps inbound targets. |
| [NSX projects](#topic-58) | Projects partition delegated network administration. |
| [NSX integrations](#topic-59) | External integrations depend on identity, compatibility and endpoint trust. |
| [NSX operations](#topic-60) | Remote logs preserve events while backups protect configuration. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vcap-admin-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [Private cloud maintenance · HOL-2704-01-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Choose a maintenance task and prepare an inventory, compatibility check and rollback condition. September 2026 crosswalk to VCF 9.1. Some earlier exercises were combined. Verify the selected module and compare procedures with the exam baseline. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
| [VCF 9.0 platform, Automation and Operations lab outlines](https://blogs.vmware.com/cloud-foundation/2025/06/19/vmware-cloud-foundation-9-0-hands-on-labs-dive-in-and-unlock-your-potential/) | Public VMware article with links to guided labs. Check registration and current catalog access. Select the matching module on installer and VPC design, tenant provisioning, vSAN monitoring or Supervisor. Document how you would verify one state change. June 2025 guide. Original labs were advertised as free. Find replacements in the September 2026 crosswalk. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
