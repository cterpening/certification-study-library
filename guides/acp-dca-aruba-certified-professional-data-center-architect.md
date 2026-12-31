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

> **Independent AI-assisted resource — limited guide, review required.** The issuer credential description and the dated written-exam sheet below establish the scope considered here. This is not a complete current credential, release-note or hands-on practical review. The HPE pathway code identifies the credential listing; it is not asserted to be a single exam code unless HPE states that explicitly.

**Public role and skill scope:** Interpret complex requirements; design scalable multi-site data center networks; architect and present a solution.

**Freshness and assessment boundary:** The matched issuer course is supplementary context; it is not a complete exam objective list. The dated issuer sheet identifies HPE7-A12 and no prerequisite for new candidates; verify current booking and route. HPE lists the paired course and duration in its October 2026 pathway PDF. Course information is learning-path metadata, not exam objectives; current enrollment access and regional availability were not checked.

> **About related items:** Product documentation below is supporting context. It does not add tasks to HPE’s public credential description.

## Study guide

### Related item: scaling and boundaries in a data-center design

A multi-site design must make explicit where Layer 2 adjacency is required, where routing boundaries belong, how external connectivity is handled, and which failures should remain local. Scale claims depend on exact platform, topology and release.

**Worked decision:** For a two-site workload, list mobility, latency, recovery and isolation requirements. Compare a design with stretched Layer 2 against a routed inter-site boundary, then name the requirement and operational evidence that decide between them. Treat the HPE data-center guide as a dated validated design example, not a universal template.

The issuer role summary and written-exam sheet below establish the scope considered here. This related product context is not an exam objective. Source: [Data-center architecture design](https://www.arubanetworks.com/techdocs/VSG/docs/040-dc-design/Media/PDF/Aruba_VSG_Data-Center-Design.pdf#page=7). **VERIFY CURRENT** platform family, release, topology, entitlements and interoperability.

## Dated written-exam scope and applied learning

**December 31 scope check:** HPE7-A12 written (November 2025, revision 3; 70 questions, two hours, 66% published passing score). The December 2025 revision 2 credential sheet lists this exam for new candidates with no prerequisite; recommended 3-day course is not an exam prerequisite. Credential sheet: [HPE Data Center Architect path](https://certification-learning.hpe.com/tr/datasheet/certification/ACP-DCArc?version=1#page=1). Source: [HPE written exam preparation sheet](https://certification-learning.hpe.com/tr/datasheet/exam/HPE7-A12?version=1#page=2). Written scope: determine customer requirements 19%, analyze requirements 25%, architect solution 39%, prepare/present solution 17%.

### Translate multi-site requirements into architecture
Identify current site, workload, growth, latency, availability, policy, recovery and budget constraints; distinguish workload mobility from disaster recovery. Determine whether a requirement truly needs extending L2 across sites or can be solved with routed connectivity and workload replication. A leaf-spine topology supports predictable east-west paths. A routed underlay provides IP reachability; an EVPN control plane distributes overlay reachability; VXLAN carries data across the overlay using VNIs and tunnel endpoints. A border leaf connects outside the fabric. Define routing and security policy per tenant/VRF rather than assuming segmentation from physical location.

### Worked design capacity and failure case
A fictional rack has 32 server-facing 25-Gb/s connections and four 100-Gb/s uplinks. Nominal upper-bound ratio 800/400=2:1; loss of one uplink gives 800/300≈2.67:1. Verify actual demand, path distribution, packet size, failure budgets, interoperability and design constraints. If two data centers share the same external connectivity dependency, a second site alone does not guarantee service continuity. Compare routed DCI and required overlay extension against fault propagation, recovery and operations. Draw network, security and management views; reconcile transceivers, fibers, ports, power and license/support needs. Document design validation criteria including MTU, tenant isolation, external routing and authorized failure tests. Provide assumptions, alternatives, intervention boundaries and decision record. No product release compatibility or lab execution claimed.

## Readiness check

- For two data-center sites, list workload mobility, latency, recovery and isolation requirements before selecting Layer 2 or routed boundaries.
- Trace how a workload reaches an external service and identify where route exchange and policy responsibility sit.
- Identify which scale claims in a reference design are tied to named platforms or software releases.
- Compare a topology choice by failure containment, operations, growth and recovery evidence; do not use a reference design as a universal template.

## Scenario checks and exam distinctions

Original scenarios, not actual exam items.

### Knowledge checks

1. Does every multi-site application need stretched Layer 2?
2. What is the difference between EVPN and VXLAN?
3. What do VRFs provide?
4. 32×25 and 4×100 Gb/s nominal oversubscription?
5. What does a border leaf provide?
6. Why evaluate existing topology before selecting hardware?
7. What is the difference between workload mobility and disaster recovery?
8. What must a design proposal demonstrate?

### Answer checkpoints

1. No; verify actual mobility, data consistency and recovery requirements, and compare routed alternatives.
2. EVPN is a control-plane approach for reachability; VXLAN carries overlay data over IP transport.
3. Separate routing tables/boundaries; enforce and validate intended route exchange and security.
4. 800/400=2:1; 800/300≈2.67:1 after loss of one uplink, under assumptions.
5. An external connectivity/route boundary; exact functions depend on design and release.
6. Current constraints, optics, power, cabling, interoperability and migration requirements determine fit.
7. Mobility is moving workload attachment/process; recovery requires separately validated service/data recovery and objectives.
8. Traceable requirements, alternatives, choices, assumptions, validated BOM, acceptance and known risks.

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

**Unresolved gap:** This scoped update adds a dated written-exam domain summary, not a complete current objective-by-objective or practical-exam review. Verify current registration, release notes, recommended courses and any practical requirements with HPE. No equipment, lab performance or commands were tested.
