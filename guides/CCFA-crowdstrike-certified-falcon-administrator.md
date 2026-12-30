---
exam_code: CCFA
vendor_id: crowdstrike
official_blueprint: https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# CCFA CrowdStrike Certified Falcon Administrator Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official CCFA scope](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

These are defensive administration exercises. Use simulated records for review. Do not change production protections. [Access and preparation notes](../docs/references/crowdstrike.md)

**Preparation** — Minimum age 18. Accept the exam agreement and purchase an exam voucher. Six months of production Falcon experience recommended.

**VERIFY CURRENT.** 60 questions in 90 minutes. Score reports through Pearson. Certification lasts three years. An active University account is needed for aligned coursework. [Official CCFA scope](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. For published weights see the [Official CCFA scope](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [User Management](#domain-1) | — | 1 |
| [Sensor Deployment](#domain-2) | — | 1 |
| [Host Management and Setup](#domain-3) | — | 1 |
| [Group Creation](#domain-4) | — | 1 |
| [Policy Application](#domain-5) | — | 1 |
| [Rules Configuration](#domain-6) | — | 1 |
| [Dashboards and Reports](#domain-7) | — | 1 |
| [Workflows](#domain-8) | — | 1 |

## User Management {#domain-1}

[Official CCFA scope](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf)

### 1 · Role governance {#practice-1}

Interactive administrators and automated clients require separate ownership and approved scopes. Map each human duty and integration to the least authority needed, with a review date. [Falcon Administrator learning path](https://www.crowdstrike.com/en-us/resources/infographics/falcon-administrator-learning-path/)

**Try it** — Prepare an inventory of roles and API client owners without recording credentials.

**Additional practice** — These independent checks follow the published topic order.

- [ ] Match a reporting task to the minimum required permissions. Flag any unrelated administrative capability.
- [ ] Compare proposed role assignments with job duties. Identify who approves access and who reviews accumulated privileges.
- [ ] Review an API credential inventory for ownership, scope and expiration. Flag unowned integrations without recording credential values.

## Sensor Deployment {#domain-2}

[Official CCFA scope](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf)

### 2 · Sensor rollout {#practice-2}

Deployment readiness includes OS compatibility, workload approval and the expected initial policy. Installation and healthy reporting are separate milestones. Pilot representative systems and record approval for rollout or retirement. [FALCON 200 — Falcon Platform for Administrators](https://www.crowdstrike.com/wp-content/uploads/2023/12/csu-falcon-200-course-syllabus.pdf)

**Try it** — Reconcile deployment records with current sensor health and the approved asset inventory.

**Additional practice** — These independent checks follow the published topic order.

- [ ] Compare a proposed sensor version with the operating system and build inventory. Mark unconfirmed combinations for compatibility review.
- [ ] Review default policy scope against a pilot workload. Define required health and application checks before broad deployment.
- [ ] Reconcile a retirement ticket with asset ownership and approval. Identify the record needed to explain a later gap in reporting.
- [ ] Compare expected check-in time, version and reported health. Separate a disconnected device from a connected device reporting degraded health.

## Host Management and Setup {#domain-3}

[Official CCFA scope](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf)

### 3 · Coverage inventory {#practice-3}

An inactive record shows a reporting gap. Reduced Functionality Mode can signal limited capability even when the host remains visible. Separate inactive, impaired and formally retired hosts before reporting coverage. [Falcon Administrator learning path](https://www.crowdstrike.com/en-us/resources/infographics/falcon-administrator-learning-path/)

**Try it** — Classify synthetic host records by last contact, health, platform support and retirement evidence.

**Additional practice** — These independent checks follow the published topic order.

- [ ] Select filters for a sample operating system and site. Compare the result count with inventory to identify missing hosts.
- [ ] Assign ownership for coverage exceptions and define a review interval. Check whether all expected assets appear in coverage reports.
- [ ] Explain why a quiet detection dashboard during a reporting gap provides weak assurance. Identify an independent source of host status.
- [ ] Review a reduced functionality notice alongside compatibility and health records. Document potentially affected protections and the support escalation path.
- [ ] Group degraded hosts by build, version and last check-in. Compare with healthy peers to narrow the affected population.
- [ ] Compare stale sensor records with asset inventory. Separate retired devices from active systems needing follow-up.
- [ ] **Unconfirmed — validation needed.** Look up the current inactive sensor retention period in authorized Falcon documentation. Record the period and source date separately from local investigation holds. Distinguish record age from authorization to remove evidence.
- [ ] Draft a host report with unique identifiers, health and last seen time. Check for duplicate device names before counting assets.

## Group Creation {#domain-4}

[Official CCFA scope](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf)

### 4 · Host group design {#practice-4}

Group membership links inventory attributes or explicit selections to administrative and policy scope. Compare expected membership against actual membership before approving a group change. [FALCON 200 — Falcon Platform for Administrators](https://www.crowdstrike.com/wp-content/uploads/2023/12/csu-falcon-200-course-syllabus.pdf)

**Try it** — Test a proposed definition against a sample inventory with overlapping labels.

**Additional practice** — These independent checks follow the published topic order.

- [ ] Predict which hosts belong to a proposed group. Verify the effective policy separately for hosts in overlapping groups.
- [ ] Review group ownership, naming and membership criteria. Identify stale groups whose purpose needs confirmation before any change.

## Policy Application {#domain-5}

[Official CCFA scope](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf)

### 5 · Effective policy {#practice-5}

Assigned prevention and update policies determine expected posture. Response actions require separate roles, approval and audit evidence. Review group overlaps, effective settings and authorized containment and quarantine procedures. [Falcon Administrator learning path](https://www.crowdstrike.com/en-us/resources/infographics/falcon-administrator-learning-path/)

**Try it** — Compare sample group assignments with effective policy records and identify who reviews any exception.

**Additional practice** — These independent checks follow the published topic order.

- [ ] Compare intended prevention posture with effective host policy. Separate a recorded detection from evidence of a blocked event.
- [ ] Plan a pilot update group and health threshold. Identify when compatibility concerns should pause expansion.
- [ ] Match a response request to an authorized role. Specify how the audit trail should identify actor, target, time and action.
- [ ] Explain which communications a containment policy is intended to restrict and which management access responders still need.
- [ ] Review a proposed containment exception for business need, narrow scope, accountable approval and an expiry date.
- [ ] Trace a quarantined item to its case record. Identify the evidence and authorization required before deciding its disposition.

## Rules Configuration {#domain-6}

[Official CCFA scope](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf)

### 6 · Detection rule governance {#practice-6}

Behavior observations and indicator matches provide different evidence. Either can include legitimate activity and needs contextual review. Document business impact, affected scope and independent approval for proposed rule changes. [FALCON 200 — Falcon Platform for Administrators](https://www.crowdstrike.com/wp-content/uploads/2023/12/csu-falcon-200-course-syllabus.pdf)

**Try it** — Compare two sanitized alerts with similar labels but different business contexts and record a review decision.

**Additional practice** — These independent checks follow the published topic order.

- [ ] Compare a behavior alert with approved workload activity. Document the context a responder needs before classifying the event.
- [ ] Evaluate a reported false positive against a change ticket. Record affected systems and evidence supporting the business explanation.
- [ ] Compare an indicator match with asset context and source confidence. Identify what corroboration is missing before taking action.
- [ ] Estimate the reach of a tenant-wide change. Identify affected teams and the approval required for a shared setting.

## Dashboards and Reports {#domain-7}

[Official CCFA scope](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf)

### 7 · Reporting and accountability {#practice-7}

Sensor reports describe fleet state. Administrative audit records help establish who changed a setting and when. Correlate coverage trends with audited changes using comparable reporting windows. [Falcon Administrator learning path](https://www.crowdstrike.com/en-us/resources/infographics/falcon-administrator-learning-path/)

**Try it** — Align a fictional coverage report with a change log and inventory update.

**Additional practice** — These independent checks follow the published topic order.

- [ ] Reconcile the sensor health report with the managed asset list. Distinguish missing records from devices reporting impaired health.
- [ ] Use a sample audit record to reconstruct who changed a policy and when. Identify separate evidence for its effect on hosts.

## Workflows {#domain-8}

[Official CCFA scope](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf)

### 8 · Workflow oversight {#practice-8}

A trigger starts a workflow whose conditions and actions determine whether a case reaches the intended owner. Define approval boundaries, failure handling and duplicate case handling before activation. [Falcon Administrator learning path](https://www.crowdstrike.com/en-us/resources/infographics/falcon-administrator-learning-path/)

**Try it** — Trace a mock event through trigger criteria, conditional routing, delivery status and acknowledgment.

**Additional practice** — These independent checks follow the published topic order.

- [ ] Diagram a notification workflow from trigger through approval to case update. Define how duplicate events and failed notifications are recorded.

## Hands-on lab

The inventory has 100 assigned devices and 95 reports. Three reports are duplicates and two belong to previously retired devices.

Reconcile fictional device IDs with active assignments. List the records that need owner confirmation and the timestamp of the last observation.

**Expected reasoning** — 90 distinct active devices are accounted for if the categories do not overlap. Ten need investigation. Review ownership and reporting delays before drawing conclusions about protection.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Applied administrator governance decisions

Use the [Falcon Administrator learning path](https://www.crowdstrike.com/en-us/resources/infographics/falcon-administrator-learning-path/) and existing issuer scope for role and administration context. Consider a fictional tenant with 100 expected endpoints and an authorized pilot change for ten test devices.

| Requirement | Decision | Evidence |
|---|---|---|
| Verify coverage | reconcile expected inventory against active reporting population | device identity, freshness and supported sensor status |
| Separate operator work | scoped human roles and service clients | ownership, permitted and denied operations |
| Select pilot | inspect effective group membership and associated policies | exact pilot list and unintentional membership check |
| Confirm policy | compare intended assignment and observed endpoint state | assignment, current effective policy, approved version and health |
| Assess proposed rule change | review representative evidence and coverage consequences | documented impact and approved narrow rollout |
| Track adoption | report matching denominator, missingness and aging records | comparable baseline, coverage and remediation owners |
| Route event | approved workflow with defined conditions, recipient and retry behavior | audit history and confirmed destination receipt |

### Tabletop: find a coverage reporting error

Assume an inventory lists 100 endpoints; 96 records exist in the sensor inventory but only 90 have recent contact under the team's fictional freshness criterion. Compute observed recent contact coverage as 90 percent, not 96 percent; distinguish missing records from stale ones and do not invent a universal sensor freshness threshold. The pilot group has ten expected devices but twelve actual members. Reconcile membership and dependent policy assignments before making the change; require documented scope confirmation. A later workflow reports successful execution but no downstream owner receives it. Investigate approved routing and delivery confirmation without repeating the action blindly.

**VERIFY CURRENT:** sensor compatibility, group selection, assignment precedence, workflow capabilities and tenant roles depend on current documentation. This is a non-executed, defensive tabletop. Do not alter production policy or disable protections for practice.

## Knowledge checks

1. [Practice 1](#practice-1) — Why might a user access review miss an active reporting integration?
2. [Practice 2](#practice-2) — Why might installer success overstate endpoint coverage?
3. [Practice 3](#practice-3) — Why might a host count match inventory while effective protection remains uncertain?
4. [Practice 4](#practice-4) — Why might an intended pilot contain unrelated production systems?
5. [Practice 5](#practice-5) — Why could an approved policy change leave a pilot host on another policy?
6. [Practice 6](#practice-6) — Why is one reported false positive insufficient evidence for a customer-wide change?
7. [Practice 7](#practice-7) — Why can a fleet dashboard show a decline without explaining its cause?
8. [Practice 8](#practice-8) — Why might a recorded event produce no assigned ticket?
9. What does 90 recent contacts among 100 expected endpoints demonstrate in the fictional fixture?
10. Why document the organization's freshness criterion rather than assume an installation count equals protection?
11. A specified ten-host pilot has twelve members. What should be verified before rollout?
12. A report integration has no named owner. Which governance review is appropriate?
13. A dashboard improves after removing stale inventory from its denominator. Does that prove more endpoints are protected?
14. How does a prevention-policy assignment differ from observed endpoint behavior?
15. What evidence should a controlled rule-change pilot retain?
16. Why avoid automatically retrying a workflow whose downstream result is unclear?

## Answers and reasoning

1. A user-only review can omit service clients. Verify their scopes, business owners and credential lifecycle independently.
2. An installed sensor may not be reporting. Check compatibility, last contact and assigned policy before closing the rollout.
3. Counts can include stale or impaired records. Review supported versions and documented health causes, then apply retention rules separately.
4. A shared attribute may match both populations. Reconcile unexpected members and check dependent policies before rollout.
5. Another applicable assignment or delayed reporting can explain the difference. Verify precedence and current host evidence before widening the change.
6. The observed activity may be expected only in one context. Gather representative evidence and assess coverage impact before approval.
7. A dashboard summarizes outcomes. Audit and inventory evidence can distinguish a configuration change from population growth or delayed reporting.
8. The event may fail a condition or the ticketing action may fail. Inspect the last successful step and confirm receipt before retrying.
9. Ninety percent of expected endpoints meet that example's recent-reporting criterion. Four are missing records and six have stale contact; active protection still requires additional health and policy checks.
10. The measurement requires a defined window and expected population. Installer success, current communication and effective policy are different.
11. Match actual and intended member identities, membership criteria and dependent policy effects; resolve unexpected members with approved owner before changing policy.
12. Review service-client owner, required scope, credential lifecycle and audit accountability; don't broaden authority to compensate for unclear ownership.
13. No. The denominator changed. Compare equivalent populations and verify actual reporting/health before crediting improvement.
14. Assignment declares intended configuration; endpoint behavior requires current effective policy and supported health/operational evidence.
15. Representative original evidence, expected control behavior, approved scope, policy/rule change record, actual outcomes, impact and rollback criteria.
16. The first action may have completed despite uncertain feedback. Verify the downstream outcome or supported deduplication before authorized retry.

### Distinctions to retain

- Installed sensor count versus recent reporting and effective endpoint protection.
- Intended group membership versus actual membership and effective policy.
- Workflow trigger/execution versus verified downstream receipt.

Readiness evidence: compute the fixture coverage, explain missing versus stale records, reconcile pilot membership and describe approval and delivery verification.

## Readiness checklist

- [ ] [User Management](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Sensor Deployment](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Host Management and Setup](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Group Creation](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Policy Application](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Rules Configuration](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Dashboards and Reports](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Workflows](#domain-8) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning in context |
|---|---|
| [Role governance](#practice-1) | A role bundles permissions for a function. |
| [Sensor rollout](#practice-2) | A sensor reports observations from an endpoint. |
| [Coverage inventory](#practice-3) | Inventory reconciles expected devices with observations. |
| [Host group design](#practice-4) | A group organizes hosts by membership criteria. |
| [Effective policy](#practice-5) | Scope determines which objects a policy applies to. |
| [Detection rule governance](#practice-6) | A rule describes conditions and an outcome. |
| [Reporting and accountability](#practice-7) | A dashboard summarizes a selected population and time range. |
| [Workflow oversight](#practice-8) | A workflow connects a trigger with authorized actions. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official CCFA scope](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccfa-certification-guide.pdf) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [FALCON 200 — Falcon Platform for Administrators](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) | CrowdStrike University access; instructor-led enrollment requires eligible training credits or subscription. | 1 day / 8 hours (publisher estimate) |
| [Falcon Administrator learning path](https://www.crowdstrike.com/en-us/resources/infographics/falcon-administrator-learning-path/) | Public CrowdStrike overview. Full training access may require sign-in. Turn the listed responsibilities into a study checklist for user permissions, sensor deployment, prevention policy and administrative reporting. Overview only. Confirm the current learning sequence in CrowdStrike University. | About 15–25 minutes for reading and a paper exercise (library estimate) |

The September 2026 [CrowdStrike University Training Catalog](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) lists FALCON 200 at 8 hours. The previously linked 2023 syllabus is historical. **VERIFY CURRENT** account entitlement, course schedule and training-credit terms; this class supplements the exam guide and does not establish complete coverage.
