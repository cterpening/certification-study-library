---
exam_code: EVERPURE-FAAA-005
vendor_id: pure-storage
official_blueprint: https://www.everpuredata.com/partners/certifications/flasharray-architect-associate.html
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# Everpure Certified FlashArray Architect Associate Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The current issuer page is the identity and public-scope authority. This guide does not claim a complete or weighted objective map. Product docs support learning context only; verify current access, eligibility and product fit with Everpure.

**Issuer identifier:** FAAA_005.

**Public scope boundary:** Identify, qualify and architect FlashArray solutions; public summary names architecture, Evergreen, Pure1 and product positioning.

**Freshness and access:** The current page identifies FAAA_005 and scope around identifying, qualifying and architecting FlashArray solutions, architecture, Evergreen, Pure1 and positioning. Current linked exam guide is access-controlled. Public FAAA_004 PDF is a different ID and is excluded from current scope.

> **About related items:** Current product architecture helps explain the role boundary, but it does not reveal unpublished exam tasks.

## Study guide

### Public role and product boundary

Translate the public role summary into a decision checklist: identify the workload, required outcome, product boundary, source evidence, operator role and unresolved assumption. Do not infer a hidden task list from product breadth.

**Scenario:** A seller or administrator receives incomplete workload notes. List the missing workload, protocol, capacity, performance, availability, protection and supportability details; then name the current product document and role that must verify each one before a design recommendation.

**Evidence boundary:** The current page identifies FAAA_005 and scope around identifying, qualifying and architecting FlashArray solutions, architecture, Evergreen, Pure1 and positioning. Current linked exam guide is access-controlled. Public FAAA_004 PDF is a different ID and is excluded from current scope. [Current product documentation](https://support.everpuredata.com/p/flasharray). **VERIFY CURRENT** model, release, service access, permissions and supported combinations.

## Readiness check

- Which details are directly stated on the current issuer page, and which remain unavailable?
- For the scenario above, identify a requirement, evidence source, version/access assumption and question to resolve before proposing a solution.
- Which claims depend on current model, release, service access, permission or entitlement? Name the first-party source and role that would verify them.
- Explain why a course or older exam guide cannot fill an undisclosed current objective map.


## Applied learning and practical examples

### Start with the workload's interface, not a model name

The [current FAAA_005 issuer page](https://www.everpuredata.com/partners/certifications/flasharray-architect-associate.html) describes qualification, architecture, Evergreen, Pure1 and solution positioning. It is not a public detailed blueprint. The following is **practical role context**, not a prediction about undisclosed objectives. First ask how applications access data: a database may require a block device; a shared data set may require file access; an application may require object semantics. Record required protocols, client behavior, supported access paths, security, recovery targets and growth horizon. FlashArray's current product family has multiple supported interfaces; never promise any protocol or data service merely from the family name. Use the [FlashArray documentation](https://support.everpuredata.com/p/flasharray) to confirm the exact release, model and integration.

### Sizing and differentiating measurements

Capacity, performance and availability are distinct. Raw capacity is media-level inventory, usable capacity is capacity net of platform overhead, and effective capacity additionally reflects data reduction assumptions. A fictional 80 TB logical dataset growing 20% annually is 96 TB after one year and about 115.2 TB after two. If a planning model assumes a 2:1 logical-to-physical data reduction ratio, the simplified two-year physical demand is 57.6 TB *before* reserve, metadata, snapshots and platform overhead. This is illustrative arithmetic, not a guarantee or a vendor sizing tool. Already-compressed/encrypted data or changed workload mix may produce a different ratio. Measure IOPS, throughput, read/write mix, latency percentiles, peak concurrency and retention; capacity alone cannot describe a workload.

### Lifecycle, protection and observability

Evergreen refers to the issuer's lifecycle and service offerings; avoid treating every commercial plan as equivalent. Compare delivery model, included capacity/performance/support, upgrade conditions, exit and growth terms. Pure1 provides fleet visibility and decision support, subject to access and current capability; inspect the underlying workload and alert evidence instead of using a dashboard color as a procurement recommendation. **Related item:** distinguish availability (keep a service working) from backup/recovery (restore a retained point). RPO bounds tolerated data loss; RTO bounds time to restore. A qualification worksheet should collect both targets, failure scenarios, recovery validation and ownership.

### Paper exercise: qualify an application

A team supplies only “100 TB, faster, no downtime.” Write a qualification list: application/interface, current performance observations, peak workload, change window, recovery and retention targets, dependencies, security and support matrix. Identify which claims need workload telemetry versus current product documentation versus contractual confirmation. Present two feasible paths with assumptions, unknowns and a test before making a recommendation. No hardware or gated preparation material was accessed; **VERIFY CURRENT** features, supported configurations and service terms.

## Scenario checks and exam distinctions

These are original learning questions, not recalled or reconstructed exam items. Use the public role/domain boundaries above when interpreting them.

### Knowledge checks

1. A client says its database needs 100 TB. What is the first missing fact?
2. At 20% compounded yearly growth, what is 80 TB after two years?
3. A sizing model assumes 2:1 reduction. Can it be guaranteed for encrypted data?
4. Is a low latency average sufficient to guarantee that an application meets its performance goal?
5. A Pure1 dashboard flags capacity. Does the alert itself prove that a replacement array is needed?
6. A customer requests no outage and recovery to a point before corruption. Does HA alone resolve both?
7. Can a lifecycle offer be quoted based solely on the Evergreen name?
8. A prior FAAA_004 study guide is accessible. Does this establish FAAA_005 exam weights?

### Answer checkpoints

1. The actual access interface and workload requirements, including peak I/O and latency; nominal capacity alone cannot establish suitable design.
2. 115.2 TB logical (80 × 1.2 × 1.2). Add appropriate data-reduction, reserve, protection and capacity overhead assumptions separately.
3. No. Reduction depends on observed dataset characteristics and platform behavior; use measured evidence and conservative contingency.
4. No. Compare percentile latency, concurrency and peak throughput/IOPS against the agreed workload and target.
5. No. Verify affected resources, trend, workload growth, existing configuration and the authorized sizing options.
6. No. Availability and retained recovery are distinct. Define backup/retention, RPO/RTO and test recovery.
7. No. Confirm exact program, scope, support, term and eligibility with current official documentation.
8. No. It is a different version and does not establish current unpublished objectives. Use the current issuer page and authorized guide.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| Logical capacity | Application-visible volume of data. |
| Raw capacity | Physical media capacity before overhead. |
| Usable capacity | Capacity after platform overhead according to the exact sizing definition. |
| Effective capacity | Estimate incorporating data-reduction assumptions. |
| Data reduction | Reduction of physical footprint relative to logical data. |
| IOPS | Input/output operations per second. |
| Percentile latency | Threshold below which the stated fraction of requests complete. |
| RPO | Maximum acceptable data loss expressed as time. |
| RTO | Maximum acceptable restoration time. |
| Evergreen | Issuer lifecycle/service offerings; precise terms depend on plan. |
| Pure1 | Issuer fleet management and observability environment. |

## Places to learn

This is a curated starting point, not a complete list. Keep the current FAAA_005 identity separate from older FAAA_004 materials.

| Resource | Access | Estimated time |
|---|---|---|
| [Current FlashArray Architect Associate credential page (FAAA_005)](https://www.everpuredata.com/partners/certifications/flasharray-architect-associate.html) | Public identity and recommended route. The current exam guide linked from the page requires account access; the publicly indexed FAAA_004 PDF is a different exam ID and is excluded. | About 20–30 minutes to review the public page (library estimate). |
| [Everpure Global Enablement certifications](https://www.everpuredata.com/partners/certifications.html) | Official program page says training is not generally required, recommends Platform Positioning before associate exams, and lists a free FAAA practice exam. Practice exam access is via ExamStudio; do not reproduce its items. | Not stated. |
| Pure Core Portfolio and FlashArray Architect Associate instructor-led training | The official FAAA_005 exam guide recommends these as learning routes; the architect course is not described as an exam-prep course. Pure Core Portfolio is self-paced. Confirm current catalog, account access and schedule. | Pure Core Portfolio: 4 hours, guide-stated; architect ILT duration not public here. |

No exact third-party FAAA_005 course was verified. **VERIFY CURRENT** exam-guide access, course availability, program terms and practice-exam access with Everpure.