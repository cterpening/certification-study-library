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

> **Independent AI-assisted resource — limited guide, review required.** HPE’s current public credential description is the scope boundary. A complete objective-by-objective or weighted blueprint was not located in the reviewed sources. The HPE pathway code identifies the credential listing; it is not asserted to be a single exam code unless HPE states that explicitly.

**Public role and skill scope:** Expert campus switching; configuration; implementation; Central-based mechanisms; performance; troubleshooting.

**Freshness and assessment boundary:** HPE names written HPE7-A06 and practical HPE4-A52; the practical page says written exam first and live equipment kits. A local guide cannot substitute for that assessment. HPE lists the paired course and duration in its October 2026 pathway PDF. Course information is learning-path metadata, not exam objectives; current enrollment access and regional availability were not checked.

> **About related items:** Product documentation below is supporting context. It does not add tasks to HPE’s public credential description.

## Study guide

### Related item: switching resilience and fault isolation

Redundant links are useful only when the design, failure domains and operational checks agree. A control-plane or stack failover, a single uplink loss and a shared power failure are different events. Define expected impact and evidence before changing a production campus.

**Worked decision:** Sketch two independent access-to-distribution paths and identify any shared power, physical or upstream dependency. Define the observation that would confirm traffic continuity after one path fails. Verify the actual switch family, topology and release against current HPE documentation before using a procedure.

The issuer-published role summary remains the only claimed certification scope. This related product context is not an exam objective. Source: [AOS-CX 10.09 High Availability Guide](https://www.arubanetworks.com/techdocs/AOS-CX/10.09/PDF/high_availability.pdf#page=9). **VERIFY CURRENT** platform family, release, topology, entitlements and interoperability.

## Readiness check

- For a failed access uplink, identify expected traffic impact and the independent path that should carry the affected VLAN or routed traffic.
- List shared power, switch, cable-route and upstream dependencies that could defeat two apparently redundant links.
- Distinguish a management outage from a client data-plane outage using separate observations.
- Plan a resilience acceptance check that measures traffic continuity and recovery; identify an unsafe condition that should stop a production test.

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

**Unresolved gap:** No complete objective-by-objective or weighted public blueprint was located for this credential in the reviewed source set. The paired course is not a substitute. HPE names written HPE7-A06 and practical HPE4-A52; the practical page says written exam first and live equipment kits. A local guide cannot substitute for that assessment. Product behavior, commands, lab performance, current booking and course availability were not tested.
