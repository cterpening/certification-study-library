---
exam_code: HPE6-A87
vendor_id: aruba
official_blueprint: https://certification-learning.hpe.com/tr/datasheet/exam/HPE6-A87
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# HPE Advanced Product Certified, CX10000 Study Guide

> **Independent AI-assisted resource — review required.** HPE identifies an exam for the CX10000 Switch Series. The November 2026 revision 3 public preparation PDF supports a dated weighted domain summary, with full-current scope and product compatibility still requiring review. No exam questions are reproduced.

> **About related items:** A `Related item:` callout adds useful product context beyond HPE’s published objective wording; it is not an additional exam claim.

**Credential mapping:** The provider path row “Advanced Product Certified, CX 10000” has no separate public path code. HPE maps the certification to HPE6-A87.

## Objective map

**December 31 source check:** [HPE exam preparation PDF](https://certification-learning.hpe.com/tr/datasheet/exam/HPE6-A87?version=2#page=2). November 2026 revision 3. 50 questions, 90 minutes, 70% published pass score. The map below summarizes that revision; recheck the latest issuer release and candidate route.

| Published preparation area | Weight | Study focus |
|---|---:|---|
| CX10000 overview | 10% | Distributed switching/services architecture. |
| Installation and setup | 10% | Management plane deployment, availability and retention. |
| Fabric Composer management | 10% | Network orchestration and administrative roles. |
| Fabric Composer network services | 15% | Fabric lifecycle, underlay/overlay, redundancy, DNS/NTP. |
| Fabric Composer security | 15% | Policy development, stateful filtering and workload segmentation. |
| Pensando PSM | 18% | Management, roles, virtual routing and policy. |
| Network monitoring | 22% | Host views, statistics, logs and monitoring. |

## Study guide

### Product purpose and architecture {#domain-1}

Treat the CX10000 as a specific product family. Determine where switching and distributed services fit in a data-center architecture, then verify the exact model, software and integration boundary.

**Original scenario:** An architect proposes CX10000 for a new workload. List the security, performance, scale, management and interoperability requirements that must be confirmed before design approval.

**Related item:** A product capability should be mapped to workload and failure requirements, not selected from a feature name alone.

### Installation and deployment {#domain-2}

Deployment planning includes physical connectivity, management access, addressing, software compatibility and post-change acceptance. The dated preparation PDF identifies installation/setup and role-specific areas; check required release details before implementation.

**Original scenario:** A deployment checklist is missing both management connectivity and a tested recovery plan. Identify the missing owners and acceptance evidence before authorizing installation.

**Related item:** Model- and release-specific installation instructions are authoritative for actual device work.

### Fabric Composer, policy and microsegmentation {#domain-3}

Fabric Composer is part of the published product scope. Keep network design, policy intent and enforcement point clear when reasoning about microsegmentation.

**Original scenario:** Two application tiers must communicate only on approved paths. Draw the expected flow and identify where policy must be observed; do not assume the policy is enforced merely because it appears in a management tool.

**Related item:** Policy intent and observed data-plane behavior are separate pieces of validation.

### Pensando PSM integration and monitoring {#domain-4}

The exam description includes AMD Pensando PSM integration and monitoring. Verify current integration prerequisites and supported combinations in HPE/AMD documentation before relying on a technical statement.

**Original scenario:** PSM telemetry is absent after deployment. Compare platform compatibility, registration state, integration configuration and monitoring visibility before changing policies.

**Related item:** Monitoring gaps may reflect access or licensing context as well as device health.

## Applied study and worked examples

### Distinguish architecture, policy intent, and enforcement
The CX10000 combines data-center switching with distributed services at a network attachment point. Fabric Composer models and orchestrates a fabric and related configuration. AMD Pensando PSM provides services and policy management/visibility; its integration and supported feature set depend on named versions and licenses. Keep the switch forwarding plane, distributed services and the management systems distinct. Design east-west controls close to workloads when appropriate, but identify where traffic actually enters and leaves the enforcement boundary, including traffic that follows another path. Stateful filtering tracks connection context; a stateless ACL matches parameters without necessarily tracking connection state. A policy object in a management UI is intent, not proof of enforcement.

### Plan deployment and availability
Inventory hardware, transceiver/cabling support, management IP/DNS/NTP, administration access, required hypervisor/storage resources, retention, availability and recovery. Check the supported Fabric Composer/PSM combination and documented installation formats for the chosen release. A management-plane outage can affect visibility or ability to change policy without necessarily stopping all existing data-plane traffic; verify the specific supported fail behavior. Define management backup, roles, changes, health checks and restore owner. A fabric design may combine routed underlay, EVPN reachability and VXLAN transport; separate fabric identity, node role, routing segments and workload policy. Never apply example settings to production without review.

### Worked policy and monitoring exercise
A fictional application permits frontend-to-api on an agreed service and api-to-database on an agreed database service. Frontend-to-database and unrelated east-west paths should be denied. Document source/destination groups, purpose, service, direction, return-flow expectation and owner. Compare observed permitted and denied flow evidence with the policy matrix, including workload placement and alternative paths. Inspect logs with timestamps, source/destination and rule result; correlate with application measurements and interface counters. If a policy shows installed but a flow is denied unexpectedly, verify matching identity/group, VRF, effective rule and connection state. If visibility is absent, investigate management connectivity, privileges, integration health and log retention before changing security. No production configuration, attack testing or lab executed.

## Readiness check

- Explain the published CX10000 product, deployment, Fabric Composer and PSM scope.
- Use the seven dated published weights as a planning guide; recheck current issuer scope.
- Identify model, release, license, platform integration and management access assumptions.
- Separate policy design from verification of actual traffic behavior.

## Scenario checks and exam distinctions

Original study scenarios, not vendor exam items.

### Knowledge checks

1. How do Fabric Composer and Pensando PSM differ from the switch data plane?
2. What makes microsegmentation useful?
3. What differs between stateful filtering and a stateless ACL?
4. A policy object says allow, but application traffic fails. What evidence matters?
5. Why verify DNS and NTP during onboarding?
6. What should a deployment readiness review include?
7. A management dashboard shows no data. What should be investigated before modifying the firewall?
8. How do you validate a frontend/API/database segmentation policy?

### Answer checkpoints

1. They manage/orchestrate fabric or distributed-service policies and visibility; forwarding and enforcement occur in supported dataplane components.
2. Restrict workload-to-workload access to intended flows, including east-west traffic; validate enforcement at attachment points.
3. Stateful filtering can use session/connection context; a stateless rule matches packet conditions without relying on session state.
4. Effective group/VRF, rule matching, path and connection/flow evidence; configuration alone is insufficient.
5. Management discovery, name resolution and trustworthy correlated timestamps can depend on them.
6. Compatible product/release, entitlements, compute/storage, management reachability, HA/backup, acceptance and recovery.
7. Telemetry time, permissions, collector/integration health, connectivity and retention; lack of observation is not proof of packet loss.
8. Document allowed and denied flows, observe both in an authorized test, correlate with rule logs and application service health.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [CX10000](#domain-1) | HPE data-center switch series named by this product certification. |
| [Data center](#domain-1) | Environment hosting compute, network and storage services. |
| [Microsegmentation](#domain-3) | Fine-grained control of communication between workload groups. |
| [Fabric Composer](#domain-3) | HPE management/orchestration product referenced in the exam scope. |
| [Pensando PSM](#domain-4) | AMD Pensando Policy and Services Manager named in the exam description. |
| [Data plane](#domain-3) | Mechanisms that forward user traffic. |
| [Management plane](#domain-2) | Interfaces and services used to configure infrastructure. |
| [Policy intent](#domain-3) | Desired access rule and its business reason. |
| [Enforcement point](#domain-3) | System component that applies a policy decision. |
| [East-west traffic](#domain-1) | Traffic moving between workloads within a data-center environment. |
| [North-south traffic](#domain-1) | Traffic entering or leaving a data-center environment. |
| [Telemetry](#domain-4) | Measurements and events collected to observe behavior. |
| [Integration](#domain-4) | Supported exchange of data or control between systems. |
| [Compatibility](#domain-2) | Supported combination of software, hardware and connected products. |
| [Switching](#domain-1) | Forwarding Ethernet frames between network interfaces. |
| [VLAN](#domain-1) | Virtual LAN separating layer-2 traffic. |
| [ACL](#domain-3) | Access control list matching traffic against rules. |
| [Segmentation boundary](#domain-3) | Point where access between workload groups is restricted. |
| [Control plane](#domain-2) | Processes that establish or exchange network state. |
| [Operational state](#domain-4) | Current observed condition of a system or service. |
| [Management access](#domain-2) | Authorized path for configuring and observing a device. |
| [Deployment plan](#domain-2) | Ordered, owned steps and acceptance evidence for a planned rollout. |
| [Failure domain](#domain-1) | Components likely to be affected by a common event. |
| [Release boundary](#domain-2) | Product version context applicable to a technical claim. |
| [License boundary](#domain-4) | Feature and access conditions tied to an entitlement. |
| [Monitoring gap](#domain-4) | Missing observation that limits operational understanding. |
| [Acceptance check](#domain-2) | Evidence confirming an intended deployment result. |
| [Rollback](#domain-2) | Safe recovery path after an unsuccessful change. |
| [Source of truth](#domain-2) | Current authoritative HPE documentation for a specific supported fact. |
| [Interoperability](#domain-1) | Supported operation between named products and versions. |
| [Policy verification](#domain-3) | Evidence that observed traffic matches intended policy. |
| [Current objective map](#domain-1) | HPE-published task scope; seven weights appear in the November 2026 revision. |
| [Assessment weight](#domain-1) | Percentage assigned by HPE to a published preparation area; see dated map. |
| [Product scope](#domain-1) | The bounded tasks and concepts named by the issuer for this certification. |
| [Change window](#domain-2) | Approved time for a planned device change. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource.

- [HPE6-A87 exam page](https://certification-learning.hpe.com/tr/datasheet/exam/HPE6-A87) — **about 30–45 minutes** to verify current scope and any objective-table changes (library estimate).
- [CX10000 credential page](https://certification-learning.hpe.com/tr/datasheet/certification/APC-CX10000) — **about 15–25 minutes** to confirm current identity and pathway (library estimate).
- [AOS-CX 10.16 documentation](https://arubanetworking.hpe.com/techdocs/AOS-CX/10.16/) — **about 45–90 minutes** to locate exact supported platform references (library estimate); no exam target version is claimed.
- [HPE Aruba Networking documentation index](https://arubanetworking.hpe.com/techdocs/) — **about 30–60 minutes** to locate current Fabric Composer and integration references (library estimate); this index is navigation only.

**Study state:** Review required. No CX10000, Fabric Composer or PSM environment was accessed.
