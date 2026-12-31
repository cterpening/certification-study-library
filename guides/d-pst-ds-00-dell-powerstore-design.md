---
exam_code: D-PST-DS-00
vendor_id: dell
official_blueprint: https://learning.dell.com/content/dam/dell-emc/documents/en-english/D-PST-DS-00_Exam%20Description.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# D-PST-DS-00 Dell PowerStore Design Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The official issuer source for [Dell PowerStore Design](https://learning.dell.com/content/dam/dell-emc/documents/en-english/D-PST-DS-00_Exam%20Description.pdf) is authoritative for exam scope. This guide maps the public outline and offers original paper practice. Product procedures, compatibility and lab behavior have not been verified.

**Candidate context:** Dell names solution architects, storage administrators/architects, storage implementation engineers and systems engineers. Check current requirements and product versions. Exam time, languages and booking terms are **VERIFY CURRENT** with Dell. This page does not guarantee appointment availability.

> **About related items:** Product knowledge and adjacent concepts help interpret an objective, but they do not extend the official exam scope.

## Objective map

| Official domain | Weight | Public objective topics and bounded reading |
|---|---:|---|
| Solution Design | 84% | Map workload and operating-environment requirements to storage architecture; select data-protection methods and modes; plan migrations; apply security requirements. |
| Expansion | 16% | Evaluate prerequisites and select a scale-up or scale-out method to meet the requirement. |

## How to use the outline

For each row, define the customer or operational requirement, identify the evidence needed to make a decision, compare at least two options, and record the failure or risk that would change your choice. Use the official objective source to determine scope. Treat product-specific commands, compatibility matrices, firmware, software releases, licensing and UI steps as volatile and check current Dell documentation before acting.

## Worked decision exercise

A fictional workload has capacity, latency, protection, security and growth requirements. Build a design matrix linking each requirement to a proposed storage decision, evidence needed, migration concern and scale trigger. State which choices depend on current Dell sizing/compatibility tools.

**Answer check:** A defensible design ties every choice to a customer requirement and measurable evidence. Keep protection mode, migration source and scaling method explicit; do not size from capacity alone or state product limits without current references.

## Known evidence gaps

Official PDF and page show a schedule route and objective weights; live booking and actual design-tool execution were not tested. The technical source scan located official documentation indexes, but not a complete objective-by-objective release-matched manual mapping for this guide. No Dell product, account-only training, exam appointment, or lab was accessed. These are limited drafts, not operational runbooks.

## Applied study decisions

**Public scope recheck, December 31, 2026:** Issuer public blueprint: architecture/design 84%, expansion 16%; scope covers workload-driven sizing, protection, migration, security and scaling. [Issuer scope](https://learning.dell.com/content/dam/dell-emc/documents/en-english/D-PST-DS-00_Exam%20Description.pdf). These original fictional examples are learning aids, not actual exam items or completed live labs.

**Design from workload evidence.** A fictional application has 40 TiB of current data, 25% expected growth, and requires recovery within two hours. Planning raw capacity is not as simple as buying 50 TiB: distinguish usable capacity, protection overhead, workload growth, expected reduction under measured data characteristics, snapshots and reserve. Assess throughput, latency distribution, IOPS, host protocols, connectivity and resiliency. For expansion, compare additional physical capacity in an appliance with a supported scale-out option that may change processing capacity/failure domains. Use current sizing tools and supported configurations before making a procurement commitment.

**Design handoff.** Document RPO/RTO, consistency, encryption/access requirements, intended migration source/destination, cutover/rollback and performance acceptance. A local recovery point and remote replication cover different failure scenarios. These choices require exact supported topology and workload validation, not marketing ratios.

## Scenario checks and exam distinctions

### Knowledge checks

1. A 40 TiB dataset grows 25%. What logical capacity is needed before overhead and reserves?
2. Why is a promised reduction ratio insufficient alone?
3. A customer needs more I/O headroom but has adequate capacity. What should be evaluated?
4. A customer wants a recovery point after file deletion and continuity after site loss. Are they one failure case?
5. For a storage migration, what proves readiness before cutover?
6. A storage design has encryption but shared administrator credentials. What is missing?
7. What should be in a performance sizing worksheet?
8. A cluster can accept another component physically. Does that prove supported expansion?

### Answer checkpoints

1. 50 TiB; 40 × 1.25. Size actual usable and physical capacity separately.
2. Reduction depends on the data/workload; model conservatively using measured characteristics and validation.
3. Controller/compute/network bottlenecks versus media; compare supported scale-up and scale-out, not just capacity.
4. No; plan local recovery and independent recovery/replication as appropriate.
5. Supported source/target access, consistency, data and app validation, performance, owner-approved rollback.
6. Individual authorized identities, least privilege, audit and credential lifecycle.
7. Workload mix, IOPS, throughput, latency, growth, peaks, protocol, failure assumptions and supported estimates.
8. No. Verify software, model, compatibility, limits, required resources and planned acceptance.

## Key terms and phrases

| Term | Meaning for this exam |
|---|---|
| Scale-up / scale-out | expansion paths to evaluate against the stated requirement. |
| Protection method | selected approach and operating mode for a storage resource. |
| Sizing assumption | an input that must be explicit and validated against current tools/docs. |

## Readiness checklist

- [ ] Explain the key decision and evidence for each published domain.
- [ ] Identify assumptions, dependencies and failure conditions before choosing an option.
- [ ] Keep objective wording separate from current product implementation details.
- [ ] Recheck the issuer objective page/PDF and version before scheduling.

## Places to learn

This curated starting point is not a complete list. Verify course access, edition and product versions before use.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam description and objectives](https://learning.dell.com/content/dam/dell-emc/documents/en-english/D-PST-DS-00_Exam%20Description.pdf) | Public Dell issuer page or PDF. Treat as the scope baseline. | About 20–40 minutes to annotate the objective table (library estimate). |
| [Dell product documentation](https://www.dell.com/support/kbdoc/en-ca/000130110/powerstore-info-hub-product-documentation-videos) | Official documentation index; choose the model and software release relevant to the objective. Some material may require sign-in. | About 30–60 minutes to locate and compare one objective’s release-matched material (library estimate; excludes lab time). |
| Recommended training | Three issuer-recommended OnDemand courses are listed, with 60 minutes each (3 hours total). Confirm current course access/enrollment. | Published duration above; recheck access. |
