---
exam_code: ARUBA-ACX-CAS
vendor_id: aruba
official_blueprint: https://certification-learning.hpe.com/tr/datasheet/certification/ACX-CAS
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# Aruba Certified Expert, Campus Access Switching Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The issuer credential description and the dated written-exam sheet below establish the scope considered here. This is not a complete current credential, release-note or hands-on practical review. The HPE pathway code identifies the credential listing; it is not asserted to be a single exam code unless HPE states that explicitly.

**Public role and skill scope:** Expert campus switching; configuration; implementation; Central-based mechanisms; performance; troubleshooting.

**Freshness and assessment boundary:** HPE names written HPE7-A06 and practical HPE4-A52; the practical page says written exam first and live equipment kits. A local guide cannot substitute for that assessment. HPE lists the paired course and duration in its October 2026 pathway PDF. Course information is learning-path metadata, not exam objectives; current enrollment access and regional availability were not checked.

> **About related items:** Product documentation below is supporting context. It does not add tasks to HPE’s public credential description.

## Study guide

### Related item: switching resilience and fault isolation

Redundant links are useful only when the design, failure domains and operational checks agree. A control-plane or stack failover, a single uplink loss and a shared power failure are different events. Define expected impact and evidence before changing a production campus.

**Worked decision:** Sketch two independent access-to-distribution paths and identify any shared power, physical or upstream dependency. Define the observation that would confirm traffic continuity after one path fails. Verify the actual switch family, topology and release against current HPE documentation before using a procedure.

The issuer role summary and written-exam sheet below establish the scope considered here. This related product context is not an exam objective. Source: [AOS-CX 10.09 High Availability Guide](https://www.arubanetworks.com/techdocs/AOS-CX/10.09/PDF/high_availability.pdf#page=9). **VERIFY CURRENT** platform family, release, topology, entitlements and interoperability.

## Dated written-exam scope and applied learning

**December 31 scope check:** HPE7-A06 written (November 2026, revision 6; 70 questions, two hours, 63% published passing score) and separate practical HPE4-A52. The existing practical-route caveat remains. Source: [HPE written exam preparation sheet](https://certification-learning.hpe.com/tr/datasheet/exam/HPE7-A06?version=1#page=1). Written scope: planning 23%, configuration 21%, operations 9%, troubleshooting 29%, optimization 18%. The practical exam is separate.

### Plan, deploy and operate
For an existing campus, compare HLD to actual switch models, firmware, VLANs, gateway placement, link aggregation, redundant paths, access authentication, management reachability and endpoint requirements. An access port serves a local attachment; a trunk carries agreed VLAN tags; an SVI supplies an L3 interface for a subnet. Ensure consistent native/untagged behavior at both ends and avoid accidental extension of a broadcast domain. Distinguish STP loop prevention from link aggregation and routed redundancy. Use authorized staged onboarding, configuration review and post-deployment acceptance. Track device lifecycle, change records, firmware compatibility and management reachability.

### Troubleshoot from scope to evidence
One endpoint fails while peers work: check interface state, errors, VLAN, authorization and addressing before blaming a campus route. If every endpoint in one VLAN fails, inspect trunk allowance, spanning-tree state, gateway and DHCP path. For inter-VLAN-only failure, verify routing adjacency/reachability, route selection and effective ACL policy. A switch management connection does not establish end-user forwarding. Capture prechange baselines and error counters, time window, impacted population and expected behavior. Change one justified variable, validate locally and end-to-end, and retain rollback. Monitor packet loss, latency, queue drops, link use and client experience. A busy link may be a symptom rather than root cause; tune after measuring and compare equivalent traffic before/after. No commands or equipment testing here; use exact release documentation.

## Readiness check

- For a failed access uplink, identify expected traffic impact and the independent path that should carry the affected VLAN or routed traffic.
- List shared power, switch, cable-route and upstream dependencies that could defeat two apparently redundant links.
- Distinguish a management outage from a client data-plane outage using separate observations.
- Plan a resilience acceptance check that measures traffic continuity and recovery; identify an unsafe condition that should stop a production test.

## Scenario checks and exam distinctions

Original scenarios, not actual exam items.

### Knowledge checks

1. Clients on one VLAN fail across an uplink while others work. First logical checks?
2. Why isn't LACP the same as STP?
3. Management pings work but endpoints do not. What remains?
4. A change improves utilization but increases retries and drops. Is it proven successful?
5. Before a firmware update what matters?
6. What scope evidence helps isolate a fault?
7. A trunk mismatch affects only one VLAN. Should you restart all switches?
8. What distinguishes configuration intent from successful deployment?

### Answer checkpoints

1. Allowed VLAN/tagging, STP or link bundle state, gateway and address assignment; then routing/policy as supported by evidence.
2. LACP negotiates a link aggregation; STP prevents L2 loops in the topology.
3. End-user VLAN, authentication, addressing, forwarding, routes and policy paths; management reachability alone is insufficient.
4. No; compare service latency, loss, throughput and user outcomes against baseline/requirements.
5. Compatibility, release notes, redundancy, backup, maintenance approval, rollback and post-change evidence.
6. Affected endpoint, VLAN, site, service, time, working comparison and interface/policy telemetry.
7. No; establish scope, inspect relevant configuration/state, make a bounded authorized correction and verify.
8. Actual device/interface state and end-to-end acceptance of required services.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Failure domain](#related-item-switching-resilience-and-fault-isolation) | A set of components affected by one fault; duplicated links can still share a switch, power source, cable route or upstream dependency. |
| [Redundant path](#related-item-switching-resilience-and-fault-isolation) | An alternate forwarding route intended to carry traffic after a failure; its existence does not prove convergence or service continuity. |
| [Link aggregation](#related-item-switching-resilience-and-fault-isolation) | A method of using multiple physical links as one logical connection; both ends and the failure behavior must match the intended design. |
| [Control plane](#related-item-switching-resilience-and-fault-isolation) | The functions that calculate or coordinate forwarding state; a control-plane restart and physical-link failure can have different data-plane effects. |
| [Management plane](#related-item-switching-resilience-and-fault-isolation) | The interfaces and services used to configure and observe devices; management reachability is distinct from client traffic forwarding. |
| [Failover evidence](#related-item-switching-resilience-and-fault-isolation) | A time-correlated before/after record showing which component failed, whether traffic continued, and what reconverged. |

## Places to learn

This is a curated starting point, not a complete list of worthwhile learning resources. The course facts below come from the HPE October 2026 pathway PDF and need rechecking before enrollment. They are not exam objective evidence.

| Resource | Access | Estimated time |
|---|---|---|
| [HPE Aruba certification path by credential](https://networking-training.hpe.com/content/resources/documents/learning-paths/certification-paths-by-credential.pdf) | Public pathway metadata; Advanced Campus Access for Switching is listed for this credential. Account, regional access and seats were not checked. | HPE lists 5 days and eLearning; verify current availability. |
| [HPE Aruba Networking documentation](https://www.arubanetworks.com/techdocs/) | Public documentation portal; select the exact product family and release. | About 45–90 minutes to locate role-relevant documents and compare them with the exact platform/release (library estimate). |
| [AOS-CX 10.09 High Availability Guide](https://www.arubanetworks.com/techdocs/AOS-CX/10.09/PDF/high_availability.pdf#page=9) | Related product/design context only; its version boundary and non-blueprint role are stated above. | About 30–60 minutes to annotate the relevant concepts (library estimate). |
| [HPE credential description](https://certification-learning.hpe.com/tr/datasheet/certification/ACX-CAS) | Issuer role/skill summary; detailed objective map may not be exposed. | About 20–30 minutes to annotate the stated scope (library estimate). |

**Unresolved gap:** This scoped update adds a dated written-exam domain summary, not a complete current objective-by-objective or practical-exam review. Verify current registration, release notes, recommended courses and any practical requirements with HPE. No equipment, lab performance or commands were tested.
