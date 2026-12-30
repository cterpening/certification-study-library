---
exam_code: NCP-DB
vendor_id: nutanix
official_blueprint: https://www.nutanix.com/en_sg/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-database-automation-v6-10
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# Nutanix Certified Professional – Database Automation Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The issuer page defines the credential and published scope. This resource uses original study prompts; it does not claim human review, exam prediction or live product validation.

> **About related items:** Product release, compatibility, implementation and operational details help explain the stated domains, but do not add to exam scope.

**Candidate context:** The issuer describes 1–2 years of database experience and at least six months of NDB experience. Confirm exact eligibility, version and booking terms in the issuer's current exam route.

**Status and version boundary:** December 30, 2026 supplemental verification: Nutanix announced NCP-DB 7.5 scheduling and September 1, 2026 appointments on August 4. Its current detail page and linked 7.5 EBG disagree on question count (75 vs 50); candidate-level appointment and contract remain **VERIFY CURRENT**. Product versions and exam labels are separate axes. Verify support and registration before practice or booking.

## Objective map

| Published domain | Public issuer tasks |
|---|---|
| Deploy and Configure NDB | Deploy NDB VM; configure NDB instance and high availability. |
| Monitor Alerts and Storage | Manage alerts and storage usage. |
| Operate and Maintain | Register database VMs/databases; provision, patch, troubleshoot, clone, restore and manage Time Machine. |
| Administer NDB | Manage profiles/upgrades/clusters/networks/access; use APIs and end clients. |

The table follows the public issuer page or EBG. This limited guide does not claim hidden scoring criteria or coverage beyond that map.

## Study approach

For every task, make a one-page evidence card: the scenario; required assumptions; decision; dependencies; observable success evidence; failure signal; and current source/version. Compare alternatives only when the issuer task calls for it. Keep the exam domain and the product explanation separate. The exercises below are paper-based; no Nutanix product, cloud tenant, exam or lab was accessed.

## Domain study checks

### Deploy and configure NDB

Separate the NDB control plane/VM from database server VMs and database engines. Check cluster registration, network, credentials and HA design before provisioning. A healthy NDB service does not prove a registered database is reachable or supported.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Monitor alerts and storage

Tie alerts to scope, severity, time and affected database/storage entity. Compare consumption trend with capacity and protection needs. A quiet alert list is not evidence of healthy storage if data collection or registration is incomplete.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Operate and maintain

Trace register, provision, patch, clone, restore and Time Machine workflows to database identity and source copy. Verify a restored or cloned database can serve its intended use. NDB manages lifecycle workflows; database-engine tuning and SQL administration require their own objective/source.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Administer

Use profiles to standardize supported database operations, then validate upgrades, cluster/network access and RBAC. APIs/end clients require credentials, version and error handling. Protect secrets and test a nonproduction request before automating changes.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.
## Applied review exercise

Scenario: a database automation request succeeds but the application cannot connect after a change. Separate database lifecycle state, network/listener access, credentials, protection status and application-side evidence. Define a safe restore validation in a non-production context and identify the specific current NDB documentation required before executing any operation.

## Technical context

The [official technical documentation](https://portal.nutanix.com/page/documents/details?targetId=Nutanix-NDB-User-Guide) supports one product-context area; it does not establish the exam map. Release, licensing, topology, provider region and integrations can change. **VERIFY CURRENT** against the relevant support matrix and release notes. Official NDMA page lists 16-hour self-paced and 2-day instructor-led formats; seat price/availability and current 7.5 alignment need confirmation. It is NDB administration, not database-engine administration.

**Current issuer evidence (December 30, 2026):** [NCP-DB 7.5 official Exam Blueprint Guide](https://www.nutanix.com/content/dam/nutanix/en/resources/datasheets/ds-ebg-ncp-db.pdf) · [NCP-DB official current 7.5 detail page](https://www.nutanix.com/en_sg/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-database-automation) · [NCP-DB Version 7 launch announcement](https://next.nutanix.com/education-blog-153/validate-your-nutanix-database-skills-with-ncp-db-version-7-45763).

## Scenario checks and exam distinctions

### Verify the database lifecycle, not just the control plane

The [NCP-DB official detail route](https://www.nutanix.com/en_sg/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-database-automation-v6-10) now redirects to the 7.5 page, with scope covering deployment, monitoring, operations, recovery and NDB administration. The [Database Management & Automation course](https://www.nutanix.com/support-services/training-certification/training/course-details-nutanix-database-management-and-automation) provides supporting training. Check supported engine versions, profiles, topology and actual contract before registration or practice. Current public page and Exam Blueprint Guide disagree on exact question count; do not rely on either count for timing without confirmation.

A fictional application team needs a test database refreshed from a sanitized source every week. Separate the NDB management appliance/control plane, target registered cluster and database server/engine. Define software/compute/network/database parameter profiles, owner, permitted access and retained recovery points. Record the required version and lifecycle action, and validate the resulting database with approved synthetic app requests. A managed database entry is not evidence that the engine is available or the data is correct.

For a recovery design, assume a last usable recovery point at 08:20 and incident at 08:35. A 15-minute gap meets a hypothetical maximum 20-minute loss tolerance if the recovery point is consistent and recoverable. Actual recovery time must include restoration, network/identity dependencies and application validation; a protection schedule alone proves neither RPO nor RTO.

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. NDB is running, but a database server VM remains unregistered. Does management availability establish database readiness?
2. A team provisions three databases inconsistently using manual settings. What design use do profiles serve?
3. A test clone requires sensitive fields from production only for structural validation. What safeguard should be imposed before cloning?
4. Last verified recoverable point is 08:20; the incident occurs 08:35. What is the data gap, and does it meet the example's 20-minute RPO?
5. A patch job fails for one managed engine after infrastructure maintenance. Which evidence should be gathered before patching again?
6. An operator wants to allow a developer to create test databases but not change global NDB configuration. What must the access design establish?
7. A database restore task completes successfully. What proves the recovery is usable for business purposes?

### Answer checkpoints

1. No. Check registered cluster/server identities, network connectivity, permissions, supported engine configuration and database service readiness separately from management health.
2. Use supported versioned profiles to capture standard choices and reduce configuration drift. Verify compatibility and ownership of compute, software, networking and database parameters, rather than assuming a generic profile fits every engine.
3. Use authorized sanitized or synthetic datasets and restrict clone access, retention and destination. A clone must not bypass data classification or expose real sensitive values merely for testing.
4. 08:35 − 08:20 = 15 minutes, within 20 minutes if the point is truly consistent/recoverable. Measure service recovery separately.
5. Identify precise task/engine/version, completed and failed steps, maintenance dependencies, logs, current state and supported recovery/retry options. Retrying without reconciliation may compound a partial change.
6. Use scoped roles and the appropriate project/cluster/database permissions; test that authorized provisioning works and global settings/unrelated databases remain inaccessible. Separate service identity from user privileges.
7. Validate restored data and expected consistency, engine/service availability, authorized client access, representative application operations and measured recovery time. Administrative task status alone is not full restoration.

### Distinctions to explain without notes

- NDB control plane versus registered server VM versus database engine.
- Profile versus deployed settings; clone versus production restore; schedule versus recoverable point.
- Alert absence versus healthy collection; completed task versus verified database service.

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
| [Official NCP-DB page](https://www.nutanix.com/en_sg/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-database-automation-v6-10) | Public issuer scope and exam/program route. Some booking details may need sign-in. | About 30–45 minutes (library estimate) to annotate its current scope and terms. |
| [Official product documentation](https://portal.nutanix.com/page/documents/details?targetId=Nutanix-NDB-User-Guide) | First-party product context; version and access may vary. It is not a blueprint. | About 30–60 minutes (library estimate) to read the relevant topic and record dependencies. |
| [Official learning resource](https://www.nutanix.com/support-services/training-certification/training/course-details-nutanix-database-management-and-automation) | Official NDMA page lists 16-hour self-paced and 2-day instructor-led formats; seat price/availability and current 7.5 alignment need confirmation. It is NDB administration, not database-engine administration. | About 20–40 minutes (library estimate) to review public course outline and access notes; course runtime is not counted here. |

**Scope gap:** This is a limited review-required guide. Public pages do not expose private candidate materials or prove readiness, current regional appointment capacity, or complete product-version alignment. No recalled or live exam questions are used.
