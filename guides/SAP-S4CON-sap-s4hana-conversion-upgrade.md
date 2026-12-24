---
exam_code: SAP-S4CON
vendor_id: sap
official_blueprint: https://learning.sap.com/certifications/sap-certified-specialist-sap-s-4hana-conversion-and-sap-system-upgrade
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# SAP-S4CON SAP Certified – SAP S/4HANA Conversion and SAP System Upgrade (E_S4CON) Study Guide

> **Independent AI-assisted resource — Published draft.** SAP describes a two-hour scenario-based assessment for E_S4CON but publishes no weighted groups or task-level outline in the captured page. The role labels and linked journey below are useful preparation context; they do not define undisclosed exam tasks.

> **About related items:** The adjacent choices below provide transition context and do not expand the published exam outline.
>
> **Related item:** New implementation and selective data transition are adjacent transition choices, not additional E_S4CON exam groups. SAP distinguishes these paths in its dated overview; verify current edition-specific scope before choosing a method.

> The current SAP credential page and applicable SAP technical documentation are authoritative; this independent guide is a provisional study aid.

**VERIFY CURRENT — assessment contract.** SAP lists one scenario-based assessment, two hours, a 60% pass score, and format-dependent language options: AI-guided roleplay displayed English, Spanish, Italian, French, Japanese, and 25 more; video recording was English only. SAP recommends Learning Hub with certification attempts and a valid SAP Universal ID. No separate formal exam-eligibility prerequisite was displayed. Confirm current delivery, languages, access, and booking with SAP. [Official E_S4CON page](https://learning.sap.com/certifications/sap-certified-specialist-sap-s-4hana-conversion-and-sap-system-upgrade)

## Published role cues and outline limit

The credential page lists Consultant, Software Maintenance, Data Migration, System Monitoring, Cloud Migration, and Code Analysis as role/product/skill cues. It did not show weighted groups or a task-level exam outline. Do not turn these broad labels into six exam domains or predict hidden tasks from the linked journey.

The exact journey summary says learners will perform an SAP S/4HANA conversion and an SAP system upgrade as an administrator. Its linked course recommendations include ADM100 (System Administration I), ADM110 (System Installation and Patching), and ADM325 (Software Logistics). These are journey/course prerequisites, not confirmed exam eligibility. The detailed journey body/runtime showed “Loading.” [Converting and Upgrading SAP S/4HANA Systems](https://learning.sap.com/learning-journeys/converting-and-upgrading-sap-s-4hana-systems)

## Separate conversion from upgrade

A **system conversion** changes an existing source system into a target SAP S/4HANA system. An **upgrade** moves an existing SAP S/4HANA system from one release to a newer release. A new implementation starts a new system and migrates/configures data and processes; selective data transition is a distinct path. SAP’s 2025 “Getting Started” guide identifies these as separate approaches and separates Private Edition from on-premise and Public Edition product families. The choice changes planning, technical ownership, data work, test evidence, and downtime expectations. [Getting Started with SAP S/4HANA 2025](https://help.sap.com/doc/819cdef021e44d7aad27b31c8bb1ebfc/2025/en-US/START_OP2025.pdf#page=6)

Before proposing a path, record source product/release, database/platform, custom code, interfaces, data volume, business downtime limits, target edition/release, and hosting/service responsibilities. Check the official target-release scope, simplification items, prerequisites, and required companions. No conversion or upgrade was executed in this guide.

## Plan, assess, and prepare

Technical change planning begins with inventory and applicability, not with a tool command. Identify source and target, environment/landscape, ownership, compatibility constraints, business blackout windows, custom extensions, integrations, test coverage, rollback criteria, and decision owners. Establish a baseline for data, configuration, interfaces, performance, and business process outcomes.

The public SAP S/4HANA 2025 guides name planning/preparation concepts such as Maintenance Planner, simplification checks, readiness checks, custom-code analysis, and follow-on activities. These are release-scoped planning cues, not instructions to run an unverified tool or claim that every item applies to every target.

Create an applicability matrix for a fictional landscape: source edition and release; database and operating system; target; required SAP Notes or companion guides; business owner; SAP ECS/partner/customer responsibility; and test/rollback evidence. Mark any unknown version, platform, or entitlement as a stop condition pending current official documentation.

## Conversion methods and technical boundaries

SAP’s 2025 introductory material says an on-premise conversion uses Software Update Manager (SUM), and may use Database Migration Option (DMO) where the source database is not SAP HANA. The separately opened [SUM 2.0 SP25 conversion guide](https://help.sap.com/doc/08e459b0d229498fb74efe4b64d34163/convsum20.25/en-US/cg_s4hana_sum2_unix.pdf#page=8) is explicitly for ABAP systems on UNIX/Linux and says the conversion guide must be used with companion SUM and DMO guides. This does not establish that the same system, database, operating system, tool support package, or service path applies to a learner’s landscape.

For SAP S/4HANA Cloud Private Edition, the [2025 Upgrade Guide](https://help.sap.com/doc/49908826699d4fcab6fe550bed34ac8f/2025/en-US/UPGR_PE2025.pdf#page=7) says SAP ECS executes the technical SUM portion. It is scoped to specified lower Private Edition releases moving to the 2025 target release/FPS/SPS levels and points to further release-specific documentation. That hosted-service responsibility boundary matters: do not translate on-premise customer-run SUM steps into Private Edition execution guidance.

The 2025 on-premise Upgrade Guide is a different product and execution context. It discusses Maintenance Planner, simplification checks, Readiness Check, custom-code checks, SUM, and application-specific preparation/follow-up for that on-premise target. It is useful for comparing concepts only; its technical steps must not be applied to a Private Edition system. [Upgrade Guide for SAP S/4HANA 2025](https://help.sap.com/doc/760ce610a2af4174a329d2d8315378e2/2025/en-US/UPGR_OP2025.pdf#page=11)

**VERIFY CURRENT — release and platform.** These official artifacts target named 2025 releases and one conversion guide targets SUM 2.0 SP25 on UNIX/Linux. Recheck the current target version, source database, operating system, SAP ECS/partner/customer responsibilities, required SAP Notes, and companion documents before using any technical detail. They are product documentation, not E_S4CON objectives.

## Code, data, integration, and monitoring evidence

Custom code, data migration, and integrations can change during a conversion or upgrade. Inventory each extension and interface, identify owner and business purpose, determine whether the target still supports it, and define a test that covers normal and failure paths. Do not infer remediation results from a static inventory.

For data, preserve source counts and key control totals; map fields and values; resolve duplicates/invalids; load only through the approved path; compare results; and document rejected, transformed, and omitted records. For integrations, test authentication, payload meaning, event/order, retries, idempotency, monitoring, and recovery. Establish a baseline before the change and compare after it.

The learning journey lists Software Logistics and Code Analysis among course prerequisites/role cues, but its detailed units are unreadable. Current tooling, reports, code check results, and monitoring behavior require release-specific SAP documentation and authorized system access. None was tested here.

## Test, cutover, and recover

Define technical and business acceptance independently. Technical checks may show that a system started while business data or process outcomes remain incorrect. Test critical flows, roles, outputs, integrations, reconciliations, period close, and exception recovery in a representative non-production environment. Trace each result to its owner and acceptance rule.

Plan the cutover window, freeze/change rules, preconditions, checkpoints, communication, fallback decision, and rollback authority. Agree what evidence triggers continuation, pause, or recovery. After transition, reconcile critical totals and business references and monitor deferred issues until owners accept them. Do not run a live upgrade or use production data as a study exercise.

## Practice exercise: choose and govern a transition path

Use a fictional landscape with an ERP source on a non-HANA database, custom code, three integrations, a short business downtime window, and a Private Edition target request. Compare conversion, new implementation, and selective transition at a conceptual level. Identify which current official guide would govern each path, the release/platform facts still needed, which work belongs to SAP ECS versus customer/partner teams, and the test/rollback evidence required. The answer must name the unverified target and entitlement questions before any procedure begins.

## Knowledge checks

1. What separates system conversion from system upgrade? — Conversion changes an existing non-S/4 source into S/4HANA; upgrade changes the release of an existing S/4HANA system.
2. Why must on-premise steps not be transferred directly to Private Edition? — Product and technical responsibility boundaries differ; the Private Edition guide assigns the technical SUM portion to SAP ECS.
3. What is the scope limit of the SUM conversion guide cited here? — It targets SUM 2.0 SP25 for ABAP on UNIX/Linux and requires companion SUM/DMO documentation.
4. Why keep technical readiness separate from business acceptance? — System-level success does not prove that critical processes, data, roles, and integrations reconcile.
5. What is the exam-outline evidence limit? — The credential page listed broad role cues but no weighted or task-level outline.

## Readiness checklist

- [ ] I can distinguish new implementation, system conversion, release upgrade, and selective data transition.
- [ ] I can collect source/target, platform, code, data, integration, downtime, and responsibility evidence before proposing work.
- [ ] I can explain why 2025 Private Edition and on-premise documents have different execution boundaries.
- [ ] I can define data, code, interface, business, cutover, monitoring, and recovery tests.
- [ ] I can name where the public E_S4CON page leaves its task-level outline unavailable.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [System conversion](#separate-conversion-from-upgrade) | Change of an existing source system into a target SAP S/4HANA system. |
| [System upgrade](#separate-conversion-from-upgrade) | Move from one existing SAP S/4HANA release to a newer release. |
| [New implementation](#separate-conversion-from-upgrade) | New target system design with data/process migration and configuration. |
| [Selective data transition](#separate-conversion-from-upgrade) | Transition path moving selected data/process scope; exact method depends on official target guidance. |
| [Source system](#plan-assess-and-prepare) | Existing product, version, database, and platform being evaluated. |
| [Target release](#plan-assess-and-prepare) | Product release that the transition is intended to reach. |
| [Landscape](#plan-assess-and-prepare) | Connected systems/environments and their roles in a change. |
| [Platform](#plan-assess-and-prepare) | Operating system, database, and hosting context affecting support. |
| [Maintenance Planner](#plan-assess-and-prepare) | SAP planning concept named in version-scoped guides; current applicability must be checked. |
| [Simplification check](#plan-assess-and-prepare) | Check for target-release changes that affect an existing implementation. |
| [Readiness check](#plan-assess-and-prepare) | Assessment of whether a system is prepared for a proposed transition. |
| [Custom code](#code-data-integration-and-monitoring-evidence) | Customer/partner extensions that may need compatibility analysis or adaptation. |
| [Readiness baseline](#plan-assess-and-prepare) | Recorded pre-change system/process values used for comparison. |
| [SUM](#conversion-methods-and-technical-boundaries) | Software Update Manager, named by SAP’s 2025 conversion/upgrade documentation. |
| [DMO](#conversion-methods-and-technical-boundaries) | Database Migration Option, named as a possible on-premise conversion method for some source databases. |
| [SAP ECS](#conversion-methods-and-technical-boundaries) | SAP Enterprise Cloud Services, which the 2025 Private Edition upgrade guide assigns the technical SUM portion. |
| [On-premise](#conversion-methods-and-technical-boundaries) | Customer-managed deployment context described separately in the cited upgrade guide. |
| [Private Edition](#conversion-methods-and-technical-boundaries) | SAP cloud deployment context with a distinct technical responsibility model. |
| [Companion guide](#conversion-methods-and-technical-boundaries) | Additional official document required to make a version-specific technical procedure complete. |
| [Operating system](#conversion-methods-and-technical-boundaries) | Platform factor that constrains applicability of technical instructions. |
| [Database migration](#conversion-methods-and-technical-boundaries) | Movement/change of database technology as part of a scoped transition. |
| [Simplification item](#plan-assess-and-prepare) | Target-release change that may require assessment or adaptation. |
| [Code analysis](#code-data-integration-and-monitoring-evidence) | Review of extensions for compatibility, usage, and remediation needs. |
| [Data mapping](#code-data-integration-and-monitoring-evidence) | Definition of how source values correspond to target values. |
| [Control total](#code-data-integration-and-monitoring-evidence) | Count or value used to compare source and resulting data. |
| [Integration test](#code-data-integration-and-monitoring-evidence) | Check of meaning, security, timing, and recovery across connected systems. |
| [Idempotency](#code-data-integration-and-monitoring-evidence) | Protection against duplicate business effect when an event is retried. |
| [Technical acceptance](#test-cutover-and-recover) | Evidence that infrastructure/technical checks meet stated criteria. |
| [Business acceptance](#test-cutover-and-recover) | Evidence that business processes and outcomes meet agreed criteria. |
| [Cutover](#test-cutover-and-recover) | Controlled move from the old production path to the target path. |
| [Rollback](#test-cutover-and-recover) | Authorized fallback path if acceptance or safety conditions fail. |
| [Downtime window](#plan-assess-and-prepare) | Agreed period when a system/service may be unavailable. |
| [Monitoring](#code-data-integration-and-monitoring-evidence) | Observation of system/process state and exceptions after a change. |
| [Recovery](#test-cutover-and-recover) | Action to restore safe operation or resolve a failed transition. |
| [E_S4CON outline gap](#published-role-cues-and-outline-limit) | No weighted or task-level exam outline was visible in the captured credential page. |

## Places to learn

This is a curated starting point, not a complete list. The official journey and version-specific SAP technical documentation are the strongest inspected starting points. The credential page exposed no task outline, and every technical guide has a named target/platform scope. **VERIFY CURRENT** all releases, tools, companion documents, SAP Notes, platform assumptions, entitlements, and ECS/customer/partner responsibilities before use.

| Resource | Access | Estimated time |
|---|---|---|
| [Official E_S4CON page](https://learning.sap.com/certifications/sap-certified-specialist-sap-s-4hana-conversion-and-sap-system-upgrade) | Public identity, scenario-based assessment contract, language differences, and broad role cues; no weighted/task outline was visible. | About 20–30 minutes (library estimate to review the contract and record the published scope limit). |
| [Converting and Upgrading SAP S/4HANA Systems](https://learning.sap.com/learning-journeys/converting-and-upgrading-sap-s-4hana-systems) | Public summary describes administrator conversion and upgrade activities. Course recommendations are journey prerequisites, not confirmed exam eligibility; detailed units/runtime showed “Loading.” | About 10–15 minutes (library estimate to read the visible summary; provider runtime and detailed units were unavailable). |
| [Getting Started with SAP S/4HANA 2025](https://help.sap.com/doc/819cdef021e44d7aad27b31c8bb1ebfc/2025/en-US/START_OP2025.pdf#page=6) | Public, version 2.0 dated February 25, 2026; distinguishes transition paths and product editions. Not a target-specific procedure or exam outline. | About 45–60 minutes (library estimate for selected overview sections). |
| [Upgrade Guide for SAP S/4HANA Cloud Private Edition 2025](https://help.sap.com/doc/49908826699d4fcab6fe550bed34ac8f/2025/en-US/UPGR_PE2025.pdf#page=7) | Public version 3.0 dated October 7, 2026; only for named Private Edition source/2025 target levels and states SAP ECS executes the technical SUM part. Required companion docs apply. | About 45–60 minutes (library estimate for selected planning/responsibility sections). |
| [Upgrade Guide for SAP S/4HANA 2025](https://help.sap.com/doc/760ce610a2af4174a329d2d8315378e2/2025/en-US/UPGR_OP2025.pdf#page=11) | Public on-premise 2025 target guide; do not apply its technical steps to Private Edition. | About 45–60 minutes (library estimate for selected comparison sections). |
| [Conversion to SAP S/4HANA or SAP BW/4HANA using SUM 2.0 SP25](https://help.sap.com/doc/08e459b0d229498fb74efe4b64d34163/convsum20.25/en-US/cg_s4hana_sum2_unix.pdf#page=8) | Public version 1.0 dated February 9, 2026; ABAP systems on UNIX/Linux, with source/target and companion SUM/DMO guides required. | About 60–90 minutes (library estimate for selected scope/prerequisite sections). |
| [SAP S/4HANA Conversion: A Guide to Executing and Simplifying Your Conversion](https://www.oreilly.com/library/view/sap-s-4hana-conversion/9781484280911/html/Cover.xhtml) | Optional intermediate-to-advanced reading on ECC conversion planning, CVI, SUM preparation and conversion project tasks. Published April 2022; do not use its release-era procedures as current runbooks. Follow the linked SAP 2025 and SUM SP25 documentation for version/platform-specific operations. Full text requires O’Reilly access. | 382 pages / 6 hours 17 minutes (provider). |
