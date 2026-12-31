---
exam_code: ARUBA-ACX-CAA
vendor_id: aruba
official_blueprint: https://certification-learning.hpe.com/tr/datacard/Certification/ACX-CamAccArc
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# Aruba Certified Expert, Campus Access Architect Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The issuer credential description and the dated written-exam sheet below establish the scope considered here. This is not a complete current credential, release-note or hands-on practical review. The HPE pathway code identifies the credential listing; it is not asserted to be a single exam code unless HPE states that explicitly.

**Public role and skill scope:** Cost-effective architecture aligned to customer requirements; high-level designs; bills of materials for large-scale network design.

**Freshness and assessment boundary:** HPE path identifies this as the Expert architecture track after the professional architecture pathway. The May 2026 issuer credential sheet lists the written and practical exams and no prerequisite for entry; check live booking/route. HPE lists the paired course and duration in its October 2026 pathway PDF. Course information is learning-path metadata, not exam objectives; current enrollment access and regional availability were not checked.

> **About related items:** Product documentation below is supporting context. It does not add tasks to HPE’s public credential description.

## Study guide

### Related item: architecture tradeoffs across a campus

Large campus architecture has to balance user experience, fault containment, policy consistency, operational ownership and migration risk. A design that meets one building’s needs may fail at multi-site scale if shared dependencies or policy boundaries are unclear.

**Worked decision:** Compare two hypothetical campus designs by failure domain, policy placement, management boundary, growth path and migration sequence. State the requirement that drives each choice and what evidence would invalidate it. The cited guide is a design reference, not an HPE exam objective map.

The issuer role summary and written-exam sheet below establish the scope considered here. This related product context is not an exam objective. Source: [Campus access architecture design context](https://www.arubanetworks.com/techdocs/VSG/docs/010-campus-design/Media/PDF/Aruba_VSG_Campus-Design.pdf#page=80). **VERIFY CURRENT** platform family, release, topology, entitlements and interoperability.

## Dated written-exam scope and applied learning

**December 31 scope check:** HPE7-A13 written (July 2026, revision 1; 60 questions, two hours, 65% published passing score). HPE's May 2026 credential sheet identifies HPE7-A13 and HPE4-A54 practical for new candidates, with no prerequisite for entering the path; verify individual practical booking requirements. Credential sheet: [HPE Campus Access Architect path](https://certification-learning.hpe.com/tr/datasheet/certification/ACX-CamAccArc#page=1). Source: [HPE written exam preparation sheet](https://certification-learning.hpe.com/tr/datasheet/exam/HPE7-A13#page=1). The written scope is requirements discovery (20%), high-level design (30%), design documentation (30%) and solution proposal (20%). This map applies to the dated written exam sheet, not the practical exam.

### Requirements and architectural decisions
Separate locations, client counts, concurrent demand, application latency, security policy, existing cabling, power/PoE, uplinks, regulatory constraints, growth and operational ownership. Document evidence, assumptions and exclusions. A high-level design sets site, routing, access-policy and management boundaries; a low-level design specifies interfaces, addressing, redundancy and implementation details. A proposed bill of materials (BoM) must reconcile ports, optics, cables, power, HA capacity, licenses and support with the exact platform/release and validated design. Do not select a SKU solely because a product family advertises a feature.

### Worked campus design and migration
A fictional campus has 12 access switches, each with two 10-Gb/s uplinks to separate distribution nodes. Nominal uplink capacity is 20 Gb/s per switch, but a single link loss leaves 10 Gb/s; for 48 one-gigabit client ports the upper-bound oversubscription is 48/20=2.4:1 normally and 48/10=4.8:1 after one link loss, ignoring protocol overhead and workload variation. Use actual concurrent demand, failure behavior and congestion requirements to assess suitability; do not confuse sum of link rates with a single flow's maximum. Isolate shared power, upstream network and policy-service dependencies. Compare routed access and extended Layer 2 against mobility need and failure containment. During migration, inventory current configuration, pilot a representative building, define validation of authentication, segmentation and critical apps, and specify rollback ownership and thresholds. Document known gaps and support cost before presenting the proposal.

### Explain the proposal
Give technical reviewers diagrams, assumptions, interfaces, security and acceptance tests; give decision-makers the requirements, tradeoffs, risks, cost drivers and phased options. Make every BOM line traceable to a design need. An approved proposal is not a completed deployment; no implementation or practical exam has been performed here.

## Readiness check

- Compare two campus designs by policy boundary, fault containment, operational ownership, growth path and migration risk.
- Identify a shared dependency that would defeat a claimed site-level resilience target and propose evidence to test it.
- For a multi-site rollout, define migration waves, acceptance criteria and rollback authority for each wave.
- Explain which design assumption would change your choice and name the HPE source or stakeholder that can verify it.

## Scenario checks and exam distinctions

Original scenarios, not actual exam items.

### Knowledge checks

1. What should precede a campus BOM?
2. 48×1 Gb/s access ports and 2×10 Gb/s uplinks: nominal ratio?
3. Why isn't a dual uplink automatically resilient?
4. What distinguishes HLD and LLD?
5. A vendor feature requires a license. Where should this be noted?
6. How should a design be validated before a full migration?
7. Should all proposal alternatives be judged on acquisition cost?
8. Does passing the written exam alone establish practical competence?

### Answer checkpoints

1. Document current environment, requirements, constraints, assumptions and high-level topology; then reconcile compatible components and entitlements.
2. 48/20=2.4:1; after one 10-Gb/s link loss, 4.8:1 under the stated assumptions.
3. Shared upstream nodes, power, cabling, control plane or policy service may still be a common failure.
4. HLD establishes functional architecture and boundaries; LLD specifies deployable interface, addressing, policy and settings.
5. In BOM, assumptions and cost/support summary, with release and entitlement verification.
6. A scoped pilot with critical service and policy acceptance, failure checks and rollback criteria.
7. No; include operability, lifecycle/support, capacity, compliance, migration and resilience risks.
8. No; issuer identifies a separate practical exam. Use hands-on experience and verify the current route.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Design boundary](#related-item-architecture-tradeoffs-across-a-campus) | A point where responsibility, forwarding, policy or management changes between parts of an architecture. |
| [Fault containment](#related-item-architecture-tradeoffs-across-a-campus) | The property that a failure remains within a defined part of the system instead of spreading to unrelated users or sites. |
| [Policy consistency](#related-item-architecture-tradeoffs-across-a-campus) | The degree to which an access rule produces the intended result across different attachment methods and sites; verify enforcement behavior at each boundary. |
| [Management boundary](#related-item-architecture-tradeoffs-across-a-campus) | The place where configuration ownership or tooling changes; unclear ownership can leave intended policy unapplied. |
| [Migration wave](#related-item-architecture-tradeoffs-across-a-campus) | A controlled group of users, devices or sites moved under a documented sequence with acceptance and rollback conditions. |
| [Architecture evidence](#related-item-architecture-tradeoffs-across-a-campus) | The diagrams, compatibility records, capacity assumptions and test results used to show that a proposed design meets requirements. |

## Places to learn

This is a curated starting point, not a complete list of worthwhile learning resources. The course facts below come from the HPE October 2026 pathway PDF and need rechecking before enrollment. They are not exam objective evidence.

| Resource | Access | Estimated time |
|---|---|---|
| [HPE Aruba certification path by credential](https://networking-training.hpe.com/content/resources/documents/learning-paths/certification-paths-by-credential.pdf) | Public pathway metadata; Designing Advanced HPE Networking Campus Access Architect Solution is listed for this credential. Account, regional access and seats were not checked. | HPE lists 2 days and eLearning; verify current availability. |
| [HPE Aruba Networking documentation](https://www.arubanetworks.com/techdocs/) | Public documentation portal; select the exact product family and release. | About 45–90 minutes to locate role-relevant documents and compare them with the exact platform/release (library estimate). |
| [Campus access architecture design context](https://www.arubanetworks.com/techdocs/VSG/docs/010-campus-design/Media/PDF/Aruba_VSG_Campus-Design.pdf#page=80) | Related product/design context only; its version boundary and non-blueprint role are stated above. | About 30–60 minutes to annotate the relevant concepts (library estimate). |
| [HPE credential description](https://certification-learning.hpe.com/tr/datacard/Certification/ACX-CamAccArc) | Issuer role/skill summary; detailed objective map may not be exposed. | About 20–30 minutes to annotate the stated scope (library estimate). |

**Unresolved gap:** This scoped update adds a dated written-exam domain summary, not a complete current objective-by-objective or practical-exam review. Verify current registration, release notes, recommended courses and any practical requirements with HPE. No equipment, lab performance or commands were tested.
