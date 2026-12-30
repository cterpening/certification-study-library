---
exam_code: NCX-MCI
vendor_id: nutanix
official_blueprint: https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-expert-multicloud-infrastructure
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# Nutanix Certified Expert – Multicloud Infrastructure Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The issuer page defines the credential and published scope. This resource uses original study prompts; it does not claim human review, exam prediction or live product validation.

> **About related items:** Product release, compatibility, implementation and operational details help explain the stated domains, but do not add to exam scope.

**Candidate context:** The official EBG requires active NCP-MCI and completion of Nutanix Multicloud Infrastructure Design (NMCID) before scheduling. Assessment is a 60-minute oral defense with two examiners per public page. Confirm exact eligibility, version and booking terms in the issuer's current exam route.

**Status and version boundary:** Treat as design/oral assessment. Public sources do not expose every panel scoring criterion. Current program logistics and course access should be verified with Nutanix. The public source was reviewed 2026-12-23. Product versions and exam labels are separate axes. **VERIFY CURRENT** before using a procedure, support assertion, cloud region/SKU or schedule.

## Objective map

| Published domain | Public issuer tasks |
|---|---|
| Customer Consultation | Gather traceable requirements; identify risks, constraints and assumptions; assess operational readiness; plan low-risk migration/rollback. |
| Conceptual and Logical Design | Trace scalability relationships, resilience, performance validation, BAU operations, logical VM specifications/interoperability, third-party integration value, storage protocols/I/O/data transforms, protection/recovery, compliance/security and TCO/ROI to requirements. |
| Logical Sizing and Capacity Planning | Relate working set and application demand to growth, usable capacity, protection overhead and headroom; document assumptions and validation evidence. |
| Physical Design | Justify platform/components, physical VM SCSI/NIC selection, networking, storage, management and datacenter space/power/heat against the chosen design. |

The table follows the public issuer page or EBG. This limited guide does not claim hidden scoring criteria or coverage beyond that map.

## Study approach

For every task, make a one-page evidence card: the scenario; required assumptions; decision; dependencies; observable success evidence; failure signal; and current source/version. Compare alternatives only when the issuer task calls for it. Keep the exam domain and the product explanation separate. The exercises below are paper-based; no Nutanix product, cloud tenant, exam or lab was accessed.

## Domain study checks

### Customer consultation

Ask for measurable, traceable requirements and record assumptions, constraints, risks and operational readiness. Link each to owner and impact. A requirement without a test or an unowned assumption weakens the design.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Conceptual/logical design

Use a fictional customer to connect scalability relationships, resilience, performance, manageability, data protection/recovery, compliance/security and TCO/ROI. Specify the validation workload and tools (for example FIO, IOMeter or JetStress where appropriate), state when to investigate a bottleneck before changing defaults, and show BAU patching/upgrades/configuration management. Draw failure domains and show how design meets SLAs/RPO/RTO. Explain trade-offs rather than listing products.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Physical design and defense

Translate the logical design into sizing, platform, network, storage and management choices backed by current support evidence. For a hypothetical 80 TiB working set, 30% planned growth and 20% headroom imply 124.8 TiB usable before protection and vendor-specific overhead (80 × 1.30 × 1.20); label inputs, confirm whether the sizing tool uses usable or raw capacity, and validate workload assumptions. Compare logical VM SCSI/NIC needs with physical compatibility, and account for rack space, power and heat. Prepare a migration and rollback narrative, then state what evidence would validate performance and recovery. The public guide does not disclose panel scoring or templates; use the official NMCID course and issuer instructions.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.
## Applied review exercise

Scenario: a fictional service has an 80 TiB working set, quarterly growth, a recovery objective and a maintenance window. Record source and owner for each assumption; calculate capacity using explicit growth/headroom inputs; choose a validation workload and explain why a storage protocol or data transform fits the I/O pattern; map a failure domain to recovery evidence; and describe BAU patch/upgrade and rollback. Mark unsupported combinations for current compatibility validation.

## Technical context

The [official technical documentation](https://portal.nutanix.com/page/documents/solutions/details?targetId=NVD-2174-Hybrid-Cloud-6-5-Mid-Market-Design%3ANVD-2174-Hybrid-Cloud-6-5-Mid-Market-Design) supports one product-context area; it does not establish the exam map. Release, licensing, topology, provider region and integrations can change. **VERIFY CURRENT** against the relevant support matrix and release notes. Official NMCID design course, four-day instructor-led per public course page; price/schedule on request. Training and private templates are not reproduced.

## Scenario checks and exam distinctions

### Build a traceable design defense

A fictional regional manufacturer asks for resilient infrastructure for several business applications. Unknowns include transaction latency tolerance and the length of a planned migration window. Capture these as assumptions requiring confirmation rather than representing them as approved requirements. The [NCX-MCI public program](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-expert-multicloud-infrastructure) explicitly spans consultation, logical/physical architecture, validation, and business value. Use the [NMCID course](https://www.nutanix.com/support-services/training-certification/training/nutanix-multicloud-infrastructure-design) to prepare the design method and do not treat this tabletop as the issuer's oral defense rubric.

For a fictional three-year cost comparison, solution A requires $240,000 upfront and $60,000/year to operate; B requires $180,000 upfront and $85,000/year. With no discounting, tax, growth or residual value, TCO is $420,000 versus $435,000. This does not settle the design: each must meet the same capacity, recovery, security and operational constraints, and the $15,000 margin may be smaller than uncertainty in operating estimates. Include migration, support, power and staffing if not already included, without double counting.

| Architecture defense | Evidence |
|---|---|
| Customer need | Signed measurable objective, owner and constraints |
| Physical design | Sizing assumptions, supported hardware/storage/network, failure tests |
| Performance | Representative workload and latency/throughput measurements |
| Transition | Dependency discovery, waves, acceptance criteria and rollback |

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. A customer specifies 99.9% infrastructure availability but never specifies application recovery or data-loss objectives. Can you infer them?
2. Compute the three-year illustrative TCO for solutions A and B. Which is lower under the stated assumptions?
3. Should the team choose A solely from that result?
4. A synthetic benchmark reaches high storage throughput but has a much smaller working set than the target database. What evidence is missing?
5. A team desires a particular physical network design because it is familiar but has not shown support for an independent failure path. How should an architect proceed?
6. During discovery, the customer mentions that operators have never performed a restore. Where does this affect a complete design?
7. During a migration wave the new system's checks fail after the old system is disabled. What should have been established in the transition plan?

### Answer checkpoints

1. No. Availability, RTO and RPO address related but distinct outcomes. Obtain explicit objectives, service boundaries, dependencies and failure assumptions with responsible owners.
2. A: $240,000 + 3 × $60,000 = $420,000. B: $180,000 + 3 × $85,000 = $435,000. A is $15,000 lower in the simplified estimate.
3. No. Validate all functional/nonfunctional constraints and uncertainty, account for actual migration/maintenance/support expenses and compare risk, recoverability and operating model. Lowest projected cost is not a universal winner.
4. A representative working set, access pattern, concurrency, duration, latency distribution and comparison under applicable failure/pressure conditions. Throughput from a small test does not establish customer workload performance.
5. Trace the logical requirement to physical paths and failure dependencies; evaluate supported alternatives and validate their behavior. Familiarity can reduce operational complexity but cannot replace resilience evidence.
6. Operational readiness is part of the design: create runbooks, assign roles, train operators and rehearse recovery with documented timing and business verification.
7. Predefined go/no-go indicators, a viable reversal route and data reconciliation plan, authorized decision owners, continued availability of the old destination until safe, and a tested rollback within the window.

### Distinctions to explain without notes

- Infrastructure SLA versus application RTO/RPO; logical need versus physical choice.
- Benchmark result versus representative workload evidence; TCO versus ROI.
- Migration success versus readiness; operational handover versus technical deployment.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| Published domain | Issuer-named scope area; task wording in the official page/EBG is controlling. |
| Success evidence | Observable state showing the intended result, not merely that a request was accepted. |
| Failure domain | A component or dependency whose loss can affect the workload or recovery path. |
| Compatibility matrix | Current supported combination of software, hardware, provider and configuration. |
| Release boundary | Exam or product version context; the two labels do not imply a shared version number. |
| **VERIFY CURRENT** | A detail that may vary by release, region, account, configuration or issuer delivery route. |
| Scope gap | Public details that are not exposed or not fully represented in this limited guide. |

## Places to learn

This curated list is a starting point, not a complete list or a requirement to use every resource. Confirm access, release and regional availability before planning.

| Resource | Access | Estimated time |
|---|---|---|
| [Official NCX-MCI page](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-expert-multicloud-infrastructure) | Public issuer scope and exam/program route. Some booking details may need sign-in. | About 30–45 minutes (library estimate) to annotate its current scope and terms. |
| [Official product documentation](https://portal.nutanix.com/page/documents/solutions/details?targetId=NVD-2174-Hybrid-Cloud-6-5-Mid-Market-Design%3ANVD-2174-Hybrid-Cloud-6-5-Mid-Market-Design) | First-party product context; version and access may vary. It is not a blueprint. | About 30–60 minutes (library estimate) to read the relevant topic and record dependencies. |
| [Official learning resource](https://www.nutanix.com/support-services/training-certification/training/nutanix-multicloud-infrastructure-design) | Official NMCID design course, four-day instructor-led per public course page; price/schedule on request. Training and private templates are not reproduced. | About 20–40 minutes (library estimate) to review public course outline and access notes; course runtime is not counted here. |

**Scope gap:** This is a limited review-required guide. Public pages do not expose private candidate materials or prove readiness, current regional appointment capacity, or complete product-version alignment. No recalled or live exam questions are used.
