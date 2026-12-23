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

**Status and version boundary:** A 7.5 objective map is public, but the beta announcement left live release pending and another issuer post says Version 7. Do not infer GA from a generic exam button; **VERIFY CURRENT**. The public source was reviewed 2026-12-23. Product versions and exam labels are separate axes. **VERIFY CURRENT** before using a procedure, support assertion, cloud region/SKU or schedule.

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
