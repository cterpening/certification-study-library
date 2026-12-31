---
exam_code: EVERPURE-FAAP-004
vendor_id: pure-storage
official_blueprint: https://www.everpuredata.com/partners/certifications/flasharray-architect-professional.html
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# Everpure Certified FlashArray Architect Professional Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The current issuer page is the identity and public-scope authority. This guide does not claim a complete or weighted objective map. Product docs support learning context only; verify current access, eligibility and product fit with Everpure.

**Issuer identifier:** FAAP_004.

**Public scope boundary:** Design, integrate and position scalable, high-performance FlashArray solutions for presales architecture.

**Freshness and access:** The current page identifies FAAP_004 and presales architecture, integration and positioning of scalable FlashArray solutions. The linked public guide is 2024-era; it does not establish current exam logistics. Associate certification is strongly recommended, not confirmed mandatory.

> **About related items:** Current product architecture helps explain the role boundary, but it does not reveal unpublished exam tasks.

## Study guide

### Public role and product boundary

Translate the public role summary into a decision checklist: identify the workload, required outcome, product boundary, source evidence, operator role and unresolved assumption. Do not infer a hidden task list from product breadth.

**Scenario:** A seller or administrator receives incomplete workload notes. List the missing workload, protocol, capacity, performance, availability, protection and supportability details; then name the current product document and role that must verify each one before a design recommendation.

**Evidence boundary:** The current page identifies FAAP_004 and presales architecture, integration and positioning of scalable FlashArray solutions. The linked public guide is 2024-era; it does not establish current exam logistics. Associate certification is strongly recommended, not confirmed mandatory. [Current product documentation](https://support.everpuredata.com/p/flasharray). **VERIFY CURRENT** model, release, service access, permissions and supported combinations.

## Readiness check

- Which details are directly stated on the current issuer page, and which remain unavailable?
- For the scenario above, identify a requirement, evidence source, version/access assumption and question to resolve before proposing a solution.
- Which claims depend on current model, release, service access, permission or entitlement? Name the first-party source and role that would verify them.
- Explain why a course or older exam guide cannot fill an undisclosed current objective map.


## Applied learning and practical examples

### Architecture decision record

The [FAAP_004 public role](https://www.everpuredata.com/partners/certifications/flasharray-architect-professional.html) emphasizes scalable, high-performance design and integration in diverse environments. The current detailed guide is account-gated; the public FAAP_004 preparation PDF is dated. This section is practical architecture depth aligned to the public role rather than a full current objective map. Document workload ownership, client interface, dependencies, baseline performance, growth, failure modes, protection, security, and commercial scope. Verify exact FlashArray capabilities in the [release-specific product documentation](https://support.everpuredata.com/p/flasharray). An architecture should identify which features are required, optional or unsupported and the impact of each.

### Integrating a migration with a measurable acceptance test

Consider a fictional database cluster migrating from an existing storage environment. Compare an online replication/transition path with an approved outage copy when those options are supported. Track network and host compatibility, path redundancy, zoning or authorized network segmentation where relevant, identity and host access, application quiescing, data integrity, rollback point, cutover ownership, and the performance target. A signed migration plan is not a successful migration. Establish baseline p95/p99 latency, throughput, consistency and read/write patterns; confirm dataset and application behavior after migration. Avoid treating storage telemetry as a substitute for application acceptance.

A synthetic workload has 30,000 IOPS averaging 16 KiB per operation. The approximate data rate is 480,000 KiB/s, or 468.75 MiB/s, before path overhead and other traffic. A small-block random workload and large-block sequential workload can produce similar throughput but very different IOPS, latency and queue-depth requirements. Treat this as a planning exercise; a current sizing model, realistic tests and reserve for peaks are still necessary.

### Compare resiliency and cost under explicit assumptions

Model component failure, link/path loss, maintenance, site disruption, accidental deletion and corruption separately. A replicated copy might replicate bad data too; define retention and independent recoverability and test restoration. For a service that tolerates 15 minutes of lost data and 60 minutes of restore time, a recovery test restoring 25 minutes of data loss in 40 minutes meets RTO but not RPO. Do not conflate a marketing zero-RPO/RTO statement with an unconditional guarantee. Confirm exact topology, replication, distance, supported scope, recovery steps and evidence for the selected release.

Include capacity and workload growth, subscription/ownership terms, migration expense, support, disaster-recovery dependencies, operational effort and exit plan in a decision. A program name is not an entitlement. Document current terms and evidence; separate commercial quotes from architecture characteristics. **VERIFY CURRENT:** every product/model, integration path, limits, service terms and applicable software release.

### Paper lab: compare designs

Draft two designs for the migration and score each against failure containment, workload performance, recovery, operations, support status and cost. Write a rollback threshold and sign-off criteria for data integrity, app availability and percentile latency. Use the exact current product documents to validate design choices in an authorized non-production lab if available. No performance or migration test was executed.

## Scenario checks and exam distinctions

These are original learning questions, not recalled or reconstructed exam items. Use the public role/domain boundaries above when interpreting them.

### Knowledge checks

1. 30,000 operations/s × 16 KiB yields approximately what throughput?
2. Two workloads have equal average throughput but different block sizes. Why do they require separate tests?
3. An app meets storage throughput but user transaction latency worsens after cutover. What acceptance criterion is missing?
4. Recovery took 40 minutes and restored a point 25 minutes before failure. Targets are RTO 60 and RPO 15 minutes. Result?
5. Replication is healthy. Is that proof that a past point before accidental deletion can be recovered?
6. Why record exact interfaces, host compatibility and path support before proposing an architecture?
7. A cheaper hardware quote omits protection and managed support. Is it ready to compare?
8. The partner training recommends Associate certification before FAAP_004. Does that prove a mandatory prerequisite?

### Answer checkpoints

1. 480,000 KiB/s, or 468.75 MiB/s, before overhead; this does not establish link capacity or performance guarantees.
2. IOPS, queue behavior, latency and random/sequential characteristics differ; equal byte rate does not establish equivalent performance.
3. Application-side latency/consistency under representative load; inspect end-to-end dependencies rather than declaring success from storage metrics alone.
4. RTO is met; RPO is missed. Restoration speed and data-loss interval are independent.
5. No. Verify retained historical points, isolation and a representative restore test.
6. A product family's theoretical capability is not proof of supported integration for the exact model, OS, fabric and release.
7. No. Include equivalent requirements, growth, lifecycle, migration, protection and support using current documented terms.
8. No. Recommendation is distinct from stated eligibility; verify the current issuer contract.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| Block access | Data interface presenting addressable blocks. |
| File access | Network access to a filesystem namespace where supported. |
| Object access | API-oriented access to objects by identifiers. |
| IOPS | Input/output operations per second. |
| Throughput | Amount of data transferred per unit time. |
| p95/p99 latency | Request latency threshold for 95%/99% of observations. |
| RPO | Maximum acceptable data-loss time. |
| RTO | Maximum acceptable recovery time. |
| Recovery point | Retained point used to restore data. |
| Cutover | Transition of production service to a new data path. |
| Rollback | Controlled return to prior known state. |

## Places to learn

This is a curated starting point, not a complete list. Current detailed exam-guide links may require account access, and dated examples should not be treated as current product instructions.

| Resource | Access | Estimated time |
|---|---|---|
| [Current FlashArray Architect Professional credential page (FAAP_004)](https://www.everpuredata.com/partners/certifications/flasharray-architect-professional.html) | Public role and credential identity. The issuer recommends FlashArray Architect Associate first; it is not stated as a mandatory prerequisite. | About 20–30 minutes for the public boundary (library estimate). |
| [FAAP_004 exam guide](https://www.everpuredata.com/content/dam/pdf/en/certifications/cf-flasharray-architect-professional-exam-guide.pdf) | Official version-specific prep material; public PDF is 2024-era, while the current page links a newer account-gated guide. Use current product docs for changing models/features. | About 45–90 minutes to annotate (library estimate; issuer runtime not stated). |
| FlashArray Architect Associate learning route | The FAAP_004 guide references the associate instructor-led course and recommends the Associate credential before this level. This is progression context, not a separate FAAP exam-prep course. | Runtime not established for this credential route. |

No separate exact third-party or public FAAP_004 prep course was verified. **VERIFY CURRENT** exam-guide edition, course route, eligibility and product details directly with Everpure.