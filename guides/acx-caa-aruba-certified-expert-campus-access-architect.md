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

> **Independent AI-assisted resource — limited guide, review required.** HPE’s current public credential description is the scope boundary. A complete objective-by-objective or weighted blueprint was not located in the reviewed sources. The HPE pathway code identifies the credential listing; it is not asserted to be a single exam code unless HPE states that explicitly.

**Public role and skill scope:** Cost-effective architecture aligned to customer requirements; high-level designs; bills of materials for large-scale network design.

**Freshness and assessment boundary:** HPE path identifies this as the Expert architecture track after the professional architecture pathway. Exact current exam identity and prerequisites need recheck. HPE lists the paired course and duration in its October 2026 pathway PDF. Course information is learning-path metadata, not exam objectives; current enrollment access and regional availability were not checked.

> **About related items:** Product documentation below is supporting context. It does not add tasks to HPE’s public credential description.

## Study guide

### Related item: architecture tradeoffs across a campus

Large campus architecture has to balance user experience, fault containment, policy consistency, operational ownership and migration risk. A design that meets one building’s needs may fail at multi-site scale if shared dependencies or policy boundaries are unclear.

**Worked decision:** Compare two hypothetical campus designs by failure domain, policy placement, management boundary, growth path and migration sequence. State the requirement that drives each choice and what evidence would invalidate it. The cited guide is a design reference, not an HPE exam objective map.

The issuer-published role summary remains the only claimed certification scope. This related product context is not an exam objective. Source: [Campus access architecture design context](https://www.arubanetworks.com/techdocs/VSG/docs/010-campus-design/Media/PDF/Aruba_VSG_Campus-Design.pdf#page=80). **VERIFY CURRENT** platform family, release, topology, entitlements and interoperability.

## Readiness check

- Compare two campus designs by policy boundary, fault containment, operational ownership, growth path and migration risk.
- Identify a shared dependency that would defeat a claimed site-level resilience target and propose evidence to test it.
- For a multi-site rollout, define migration waves, acceptance criteria and rollback authority for each wave.
- Explain which design assumption would change your choice and name the HPE source or stakeholder that can verify it.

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

**Unresolved gap:** No complete objective-by-objective or weighted public blueprint was located for this credential in the reviewed source set. The paired course is not a substitute. HPE path identifies this as the Expert architecture track after the professional architecture pathway. Exact current exam identity and prerequisites need recheck. Product behavior, commands, lab performance, current booking and course availability were not tested.
