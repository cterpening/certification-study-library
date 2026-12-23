---
exam_code: ARUBA-ACP-DCA
vendor_id: aruba
official_blueprint: https://certification-learning.hpe.com/tr/datacard/Certification/ACP-DCArc
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# Aruba Certified Professional, Data Center Architect Study Guide

> **Independent AI-assisted resource — limited guide, review required.** HPE’s current public credential description is the scope boundary. A complete objective-by-objective or weighted blueprint was not located in the reviewed sources. The HPE pathway code identifies the credential listing; it is not asserted to be a single exam code unless HPE states that explicitly.

**Public role and skill scope:** Interpret complex requirements; design scalable multi-site data center networks; architect and present a solution.

**Freshness and assessment boundary:** The matched issuer course is supplementary context; it is not a complete exam objective list. Confirm current exam identifier and experience guidance on the live credential page. HPE lists the paired course and duration in its October 2026 pathway PDF. Course information is learning-path metadata, not exam objectives; current enrollment access and regional availability were not checked.

> **About related items:** Product documentation below is supporting context. It does not add tasks to HPE’s public credential description.

## Study guide

### Related item: scaling and boundaries in a data-center design

A multi-site design must make explicit where Layer 2 adjacency is required, where routing boundaries belong, how external connectivity is handled, and which failures should remain local. Scale claims depend on exact platform, topology and release.

**Worked decision:** For a two-site workload, list mobility, latency, recovery and isolation requirements. Compare a design with stretched Layer 2 against a routed inter-site boundary, then name the requirement and operational evidence that decide between them. Treat the HPE data-center guide as a dated validated design example, not a universal template.

The issuer-published role summary remains the only claimed certification scope. This related product context is not an exam objective. Source: [Data-center architecture design](https://www.arubanetworks.com/techdocs/VSG/docs/040-dc-design/Media/PDF/Aruba_VSG_Data-Center-Design.pdf#page=7). **VERIFY CURRENT** platform family, release, topology, entitlements and interoperability.

## Readiness check

- For two data-center sites, list workload mobility, latency, recovery and isolation requirements before selecting Layer 2 or routed boundaries.
- Trace how a workload reaches an external service and identify where route exchange and policy responsibility sit.
- Identify which scale claims in a reference design are tied to named platforms or software releases.
- Compare a topology choice by failure containment, operations, growth and recovery evidence; do not use a reference design as a universal template.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Layer 2 boundary](#related-item-scaling-and-boundaries-in-a-data-center-design) | A limit on where a broadcast domain is extended; its placement affects workload mobility and failure containment. |
| [Routed underlay](#related-item-scaling-and-boundaries-in-a-data-center-design) | The IP-reachable fabric transport that connects switches and provides the base path for an overlay. |
| [EVPN-VXLAN](#related-item-scaling-and-boundaries-in-a-data-center-design) | A family of control-plane and encapsulation technologies used for fabric overlays; supported designs are platform- and release-specific. |
| [Border leaf](#related-item-scaling-and-boundaries-in-a-data-center-design) | The fabric role that provides connectivity between internal fabric segments and external networks. |
| [Inter-site dependency](#related-item-scaling-and-boundaries-in-a-data-center-design) | A network, service or operational dependency shared across data-center locations that can affect recovery or availability. |
| [Scale constraint](#related-item-scaling-and-boundaries-in-a-data-center-design) | A documented platform, topology or release limit that must be checked before extrapolating a reference design. |
| [Design tradeoff](#related-item-scaling-and-boundaries-in-a-data-center-design) | A documented comparison of requirements, alternatives, operational impact and evidence supporting the selected architecture. |

## Places to learn

This is a curated starting point, not a complete list of worthwhile learning resources. The course facts below come from the HPE October 2026 pathway PDF and need rechecking before enrollment. They are not exam objective evidence.

| Resource | Access | Estimated time |
|---|---|---|
| [HPE Aruba certification path by credential](https://networking-training.hpe.com/content/resources/documents/learning-paths/certification-paths-by-credential.pdf) | Public pathway metadata; Designing HPE Aruba Networking Data Center Solutions is listed for this credential. Account, regional access and seats were not checked. | HPE lists 3 days and eLearning; verify current availability. |
| [HPE Aruba Networking documentation](https://www.arubanetworks.com/techdocs/) | Public documentation portal; select the exact product family and release. | About 45–90 minutes to locate role-relevant documents and compare them with the exact platform/release (library estimate). |
| [Data-center architecture design](https://www.arubanetworks.com/techdocs/VSG/docs/040-dc-design/Media/PDF/Aruba_VSG_Data-Center-Design.pdf#page=7) | Related product/design context only; its version boundary and non-blueprint role are stated above. | About 30–60 minutes to annotate the relevant concepts (library estimate). |
| [HPE credential description](https://certification-learning.hpe.com/tr/datacard/Certification/ACP-DCArc) | Issuer role/skill summary; detailed objective map may not be exposed. | About 20–30 minutes to annotate the stated scope (library estimate). |

**Unresolved gap:** No complete objective-by-objective or weighted public blueprint was located for this credential in the reviewed source set. The paired course is not a substitute. The matched issuer course is supplementary context; it is not a complete exam objective list. Confirm current exam identifier and experience guidance on the live credential page. Product behavior, commands, lab performance, current booking and course availability were not tested.
