---
exam_code: D-PSC-MN-01
vendor_id: dell
official_blueprint: https://learning.dell.com/content/dam/dell-emc/documents/D-PSC-MN-01-MAINTENANCE_POWERSCALE_Exam.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# D-PSC-MN-01 Dell PowerScale Maintenance Version 2 Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The official issuer source for [Dell PowerScale Maintenance Version 2](https://learning.dell.com/content/dam/dell-emc/documents/D-PSC-MN-01-MAINTENANCE_POWERSCALE_Exam.pdf) is authoritative for exam scope. This guide maps the public outline and offers original paper practice. Product procedures, compatibility and lab behavior have not been verified.

**Candidate context:** Dell describes sufficient knowledge through product experience and/or recommended training. The exam PDF includes a OneFS upgrade path up to 9.8; keep that as the assessment baseline. Exam time, languages and booking terms are **VERIFY CURRENT** with Dell. This page does not guarantee appointment availability.

> **About related items:** Product knowledge and adjacent concepts help interpret an objective, but they do not extend the official exam scope.

## Objective map

| Official domain | Weight | Public objective topics and bounded reading |
|---|---:|---|
| PowerScale Hardware Concepts | 25% | Architecture/components and platform use cases, hardware specifications, networking and management tools. |
| PowerScale Hardware Maintenance | 25% | Preliminary maintenance tasks, node readiness, FRU and CRU requests. |
| PowerScale Hardware Installation | 25% | Installation planning, site preparation, rack/subcomponent requirements and node cabling. |
| PowerScale Implementation | 25% | Create clusters, distinguish node-join procedures, select accessories/configurations and distinguish upgrade activities. |

## How to use the outline

For each row, define the customer or operational requirement, identify the evidence needed to make a decision, compare at least two options, and record the failure or risk that would change your choice. Use the official objective source to determine scope. Treat product-specific commands, compatibility matrices, firmware, software releases, licensing and UI steps as volatile and check current Dell documentation before acting.

## Worked decision exercise

A fictional site is preparing an additional node and has a pending hardware maintenance request. Make a paper checklist for site/rack readiness, cabling, node identification, request classification, cluster join decision and upgrade scope. Separate preconditions from execution steps.

**Answer check:** The checklist should identify the exact hardware, request type and supported procedure before a node or component is changed. The exam PDF’s OneFS 9.8 boundary is not proof that a later upgrade path is supported; check the current PowerScale upgrade matrix and release documentation.

## Known evidence gaps

Do not silently substitute later OneFS procedures for the version stated in the exam blueprint. Installation and maintenance are live hardware operations and were not performed. The technical source scan located official documentation indexes, but not a complete objective-by-objective release-matched manual mapping for this guide. No Dell product, account-only training, exam appointment, or lab was accessed. These are limited drafts, not operational runbooks.

## Applied study decisions

**Public scope recheck, December 31, 2026:** 2024 issuer outline lists four 25% domains for hardware concepts, maintenance, installation and implementation; OneFS up to 9.8 is the historical exam context, not a current support claim. [Issuer scope](https://learning.dell.com/content/dam/dell-emc/documents/D-PSC-MN-01-MAINTENANCE_POWERSCALE_Exam.pdf). These original fictional examples are learning aids, not actual exam items or completed live labs.

**PowerScale hardware maintenance tabletop.** For a fictional scale-out storage cluster distinguish node category, cluster network, client access path, rack/cabling, site and software prerequisites. Inventory physical components and servicing classification; FRUs and CRUs may have different authorized service procedures, not interchangeable access rights. Before any maintenance, confirm cluster and node state, current alerts, supported replacement parts and software combinations, service authorization, resiliency, site safety and change owner. Establish a stop point if redundancy is already degraded.

**Installation vs cluster change.** Creating a separate cluster is not joining a node to an existing cluster. Compare the network/addressing plan, node eligibility, capacity balance and expected data access. Plan upgrades against the exact supported path and validate node membership, client operations and cluster health after any approved change. Study release-matched guidance; paper exercise only.

## Scenario checks and exam distinctions

### Knowledge checks

1. A cluster is already degraded and a node requires service. What should happen before removal?
2. What distinction matters between a new-cluster installation and adding a node?
3. A rack installation has enough U-space but no verified power or cooling capacity. Is site preparation complete?
4. FRU and CRU are listed on a part record. What should you determine?
5. A new node responds to management but clients experience errors. What must be checked?
6. Why not skip a OneFS intermediate version just because another cluster did?
7. What evidence confirms maintenance rather than only physical replacement?
8. A hardware type is supported in one deployment. Can it be mixed into any cluster?

### Answer checkpoints

1. Review redundancy/health, risk, support procedure and authorization; stop if required safety boundaries are not met.
2. Existing membership, network, compatibility, data distribution and operational impact.
3. No; confirm approved power, cooling, access and cabling requirements.
4. Authorized replacement classification and precise service procedure for that model.
5. Cluster participation, data/client access paths, protocol and health.
6. Upgrade paths depend on current version and supported configurations.
7. Recognized component, cluster health, client tests and cleared/understood alerts.
8. No; use current supportability/compatibility guidance and approved design.

## Key terms and phrases

| Term | Meaning for this exam |
|---|---|
| FRU | field-replaceable unit, named in the maintenance scope. |
| CRU | customer-replaceable unit, separately named in the maintenance scope. |
| OneFS | PowerScale operating system; the exam PDF cites an upgrade path through 9.8. |

## Readiness checklist

- [ ] Explain the key decision and evidence for each published domain.
- [ ] Identify assumptions, dependencies and failure conditions before choosing an option.
- [ ] Keep objective wording separate from current product implementation details.
- [ ] Recheck the issuer objective page/PDF and version before scheduling.

## Places to learn

This curated starting point is not a complete list. Verify course access, edition and product versions before use.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam description and objectives](https://learning.dell.com/content/dam/dell-emc/documents/D-PSC-MN-01-MAINTENANCE_POWERSCALE_Exam.pdf) | Public Dell issuer page or PDF. Treat as the scope baseline. | About 20–40 minutes to annotate the objective table (library estimate). |
| [Dell product documentation](https://www.dell.com/support/kbdoc/en-ca/000223684/onefs-9-8-0-0-documentation-powerscale-info-hub) | Official documentation index; choose the model and software release relevant to the objective. Some material may require sign-in. | About 30–60 minutes to locate and compare one objective’s release-matched material (library estimate; excludes lab time). |
| Recommended training | No exact course-to-exam mapping or course duration was verified. Allow about 20–30 minutes to compare the issuer PDF and public OneFS 9.8 documentation index (library estimate); this is not a course runtime. | About 20–60 minutes to review scope/access (library estimate), unless a duration is explicitly published above. |
