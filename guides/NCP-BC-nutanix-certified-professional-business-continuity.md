---
exam_code: NCP-BC
vendor_id: nutanix
official_blueprint: https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-business-continuity
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# NCP-BC Nutanix Certified Professional – Business Continuity Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The [official NCP-BC 7.5 page](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-business-continuity) is authoritative for scope. This guide maps the public objectives and uses fictional recovery scenarios; it does not validate product procedures or run failover.

> **About related items:** Application dependency mapping and business-approved recovery objectives help interpret the BCDR requirements. They do not add issuer-listed exam sections.

The issuer describes an exam on planning, configuring, executing and troubleshooting disaster recovery in Nutanix environments. It lists four sections and recommends the Nutanix Business Continuity Administration (NBCA) course. The page's badge image is labeled Database Automation, which conflicts with its clear NCP-BC title and body; this is preserved as an issuer metadata defect. The page lists 75 multiple-choice questions and 120 minutes; **VERIFY CURRENT** exam terms before scheduling.

> **Related item:** Application dependency mapping and business-approved recovery objectives provide context for interpreting BCDR requirements. They are planning inputs, not additional issuer-listed exam sections.

## Objective map

| Official section | Public objective topics | Independent study prompt |
|---|---|---|
| Interpret and Configure BCDR Requirements | Schedule prerequisites; harden a BCDR solution; configure recovery plans and requirements; configure network and storage for requirements | Given fictional business targets, list prerequisites, dependencies, security assumptions, network/storage needs and recovery-plan evidence before selecting a design. |
| Test BCDR Solutions | Test DR failover; test throughput and connectivity between sites | Design a non-production test with a success criterion, expected impact, observations and cleanup/return plan. No live failover was performed. |
| Perform BCDR Tasks | Self-service restore; recover from a recovery point or snapshot; execute a recovery plan for an outage; post-failover cleanup; migrate legacy domains to protection policies | Build a sequence that identifies the selected recovery point, owner approval, validation evidence and safe post-test cleanup. Check current product documentation for exact steps. |
| Troubleshoot BCDR Failures | Network-caused DR failure; failed replications; third-party backup failures; DR setup issues | Separate connectivity, replication, backup integration and configuration evidence. Avoid treating a successful control-plane status as proof of application recovery. |

## Study method

Keep recovery objectives separate from implementation details. For every scenario, write the business requirement, the protected object, the recovery point, the destination, the dependency order, the success evidence and the rollback/cleanup condition. Then compare the plan with the [issuer objectives](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-business-continuity) and current first-party BCDR documentation.

**Known gap:** objective wording does not by itself define supported releases, replication limits, third-party backup compatibility or exact failover/cleanup behavior. These are volatile and require current documentation and authorized product testing. No live lab or recovery operation was run.

### Worked reasoning: check a recovery target

Consider a fictional application with an approved recovery point objective of five minutes. A paper status report says the newest available copy is eight minutes old. The reported copy is older than the stated target, so the plan does not yet demonstrate that the target is met. Record the discrepancy, verify what object and timestamp the report covers, and escalate for an approved decision before claiming recovery readiness. This uses the RPO as a decision input; it does not assume a Nutanix replication mechanism or actual copy behavior.

**Answer check:** Compare the measured recovery point with the business target using the same object and time basis. A green replication indicator alone is not enough unless current product documentation defines what it proves and the application owner confirms consistency.

### Worked reasoning: a safe test plan

For a fictional test failover, write down the protected application, approved test window, prerequisites, connectivity evidence, recovery point, application-level success check, and a return/cleanup decision. If the application check fails, record the result and stop before treating the test as successful. If it passes, capture the evidence and follow the approved cleanup/reprotection plan. Exact action order and side effects must be taken from the current release documentation.

**Answer check:** Success means the stated application requirement was checked and the environment returned to the intended state. A control-plane transition by itself does not prove application recovery.

## Independent tabletop practice

Two fictional sites protect an application with a stated recovery point and recovery time target. Create a paper recovery plan: list prerequisite checks, required network/storage evidence, a test failover success condition, application validation, and the cleanup steps needed to return to the intended steady state. State what evidence would trigger escalation. Do not infer that a UI status proves application consistency.

## Scenario checks and exam distinctions

### Measure data loss and time to usable service

A fictional service requires at most 20 minutes of data loss and 90 minutes from outage to usable recovery. It depends on a database, an application service and a front end. The [NCP-BC public exam scope](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-business-continuity) includes recovery configuration, testing, execution and troubleshooting; the [Business Continuity Administration course](https://www.nutanix.com/support-services/training-certification/training/course-details-nutanix-business-continuity-administration) is the vendor training route.

Assume an outage at 10:00, last verified consistent recovery point 09:42, and a nominal protection schedule every 10 minutes. The actual recoverable gap is 18 minutes, within the hypothetical RPO, even though the schedule alone does not prove that. The exercise begins recovery at 10:12, completes VM restoration 10:40 and ends application verification 11:24; measured outage-to-service time is 84 minutes, not 28 minutes of VM restoration. This satisfies the stated RTO only under the given assumptions. In a real rehearsal test DNS/networking, identity, storage/data consistency, dependency order, isolation and return/failback criteria.

| Recovery phase | Evidence |
|---|---|
| Protection | Last completed recoverable point, scope and replication health |
| Pre-failover | Destination health, capacity, network, authorization and ownership |
| Startup | Dependency sequencing and correct application state |
| After exercise | Actual RPO/RTO, user verification, cleanup, protection/failback and discrepancy log |

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. What is the actual recoverable gap in the fictional example, and does it satisfy the loss tolerance?
2. The team states that the RTO was 28 minutes because VM restoration took 28. What is the correct measurement?
3. A schedule is configured for 10 minutes, but two replications fail. Which evidence establishes current recoverability?
4. The application's front end starts before the database is available. What recovery design issue is exposed?
5. A recovery rehearsal might accidentally contact the live environment. What precautions should a test plan establish?
6. The recovered service is usable, but protection replication in the reverse direction is not established. Is the entire recovery lifecycle complete?
7. A replication task repeatedly fails. Which checks precede widening network rules or repeating failover?

### Answer checkpoints

1. 10:00 − 09:42 = 18 minutes, meeting the stated 20-minute RPO if the point is recoverable and application-consistent as assumed. Schedule frequency is not the same as actual data freshness.
2. 10:00 to 11:24 = 84 minutes of outage-to-verified usable service, within the 90-minute target. Include detection/decision and dependency verification, not only VM restoration.
3. Check last completed valid recovery point, protection scope and health, replication logs and actual restore test. Failed scheduled jobs may increase the real loss window.
4. Dependency order and readiness criteria need improvement. Recover data and required services before releasing dependent application layers, with health/functional gates rather than startup delays alone.
5. Use a documented isolated test network or approved isolated environment, synthetic data/identity and explicit routing/DNS boundaries; establish cleanup and stop conditions before failover rehearsal.
6. No. Verify post-failover protection, data direction, authorized return/failback plan and cleanup as required. One-way restoration can leave the business exposed to another failure.
7. Confirm exact protected scope and time, source/destination health, network path/throughput, capacity, permissions, compatible setup and failure evidence. Escalate using the supported process instead of repeatedly invoking a risky operation.

### Distinctions to explain without notes

- Configured protection interval versus valid recovery point; RPO versus RTO.
- VM running versus application ready; isolated test versus real failover.
- Failover versus post-failover protection/failback; backup existence versus tested recovery.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| Business continuity and disaster recovery (BCDR) | The issuer's umbrella term for the planning, protection, testing and recovery scope. |
| Recovery point objective (RPO) | The acceptable data-loss window a business requirement may specify; quantify it with units and ownership. |
| Recovery time objective (RTO) | The desired time to restore a service; validate it with an end-to-end scenario. |
| Recovery plan | An ordered set of recovery actions tied to application requirements and dependencies. |
| Recovery point | A selected snapshot or other recoverable state; verify its age and consistency for the use case. |
| Failover | A controlled transition to a recovery environment, requiring preconditions, application checks and cleanup. |
| Replication | Movement of protected data between locations; diagnose separately from application-level recovery. |

## Places to learn

This curated starting point is not a complete list. **VERIFY CURRENT** access, versions and durations.

| Resource | Access | Estimated time |
|---|---|---|
| [Official NCP-BC 7.5 objectives and NBCA course](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-business-continuity) | Public issuer page. NBCA is recommended; current enrollment model and duration were not verified. | About 30–45 minutes to map the objectives and draft a tabletop (library estimate). |
| [Nutanix Business Continuity Administration (NBCA)](https://www.nutanix.com/support-services/training-certification/training/course-details-nutanix-business-continuity-administration) | Official course page explicitly lists NCP-BC as related. Covers BCDR requirements, snapshots/recovery points, DR orchestration, hybrid/multicloud recovery, and BCDR operations/troubleshooting. It does not replace release-matched docs or product practice. | 16 hours self-paced (provider listing). |
| [Nutanix product documentation](https://portal.nutanix.com/page/documents/list) | Official docs index. Match BCDR, networking, storage and backup documentation to current releases; some content may require portal access. | About 25–45 minutes for one objective's docs (library estimate; excludes lab time). |

## Readiness checklist

- [ ] Translate requirements into schedule, network, storage, hardening and recovery-plan checks.
- [ ] Design a test failover and site connectivity/throughput evidence plan.
- [ ] Explain recovery-point selection, execution, validation and cleanup.
- [ ] Diagnose network, replication, backup and setup failure classes independently.
