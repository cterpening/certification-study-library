---
exam_code: ACP-620
vendor_id: atlassian
official_blueprint: https://community.atlassian.com/learning/certifications/managing-jira-projects-for-cloud-certification
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: retirement-announced
upcoming_change_checked: 2026-12-21
---

# ACP-620 Managing Jira Projects for Cloud Study Guide

> **Independent AI-assisted resource — Published draft.** The issuer controls assessment content and delivery. All practice is original.

> **About related items:** Callouts with the `Related item:` prefix provide context beyond the published objective map. They do not add an exam objective.

**VERIFY CURRENT.** Proctored online, 180 minutes, 63 questions, 38 correct to pass. Valid 24 months. The issuer states that Managing Jira Projects for Cloud retires in January 2027, and selected content moves to the revised Jira Administration for Cloud exam. The exact retirement day is not published. **VERIFY CURRENT** the appointment code and edition before scheduling.

The Managing Jira Projects for Cloud certification exam is for Jira project admins who want to prove their expertise in managing and streamlining Jira scrum and kanban projects for their teams.

**Scope limits.** Formal prerequisites not verified.


## Published topic map

| Domain | Published weight | Published subobjectives |
|---|---:|---:|
| [Project creation](#domain-1) | 13% | 4 |
| [Board configuration](#domain-2) | 29% | 7 |
| [Managing projects](#domain-3) | 25% | 7 |
| [Automation](#domain-4) | 14% | 3 |
| [Reporting](#domain-5) | 19% | 3 |

**Scope note.** Use the dated public outline and verify the edition shown for your appointment. The ACP-620 V3 PDF also publishes domain ranges that differ from the fixed percentages on the certification listing; retain both as an unresolved issuer-source discrepancy.

**Detailed issuer outline:** [Open the dated exam topics PDF](https://assets.ctfassets.net/xkfunaz6zr9g/7qWj3LA3OyYvw4UUapVHxw/515ee3535e2f039c6d94256adea20aff/ACP-620_Exam_Topics_V3.pdf)

## Project creation {#domain-1}

[Published project creation domain](<https://community.atlassian.com/learning/certifications/managing-jira-projects-for-cloud-certification>) · **13%**

### Published subobjectives

- 620.1.1 Recommend company-managed or team-managed implementation, template, and shared configuration.
- 620.1.2 Create team-managed projects, set access and permissions, and add users.
- 620.1.3 Choose epic, standard, and sub-task work-type structure for business requirements.
- 620.1.4 Manage project details, sidebar, categories, and project trash.

### Study model

Choose project type by ownership and reuse. Team-managed projects keep many settings local to a team; company-managed projects can reuse centrally administered schemes. Neither label alone tells you whether the setup fits: compare required workflows, permissions, reporting, and cross-project consistency. For a company-managed hierarchy, use epics for larger work, standard work types for deliverables, and subtasks for decomposed work when those relationships match the team's tracking need. Before changing details, sidebar, category, or trash state, inventory links and stakeholders. [Atlassian's project-type overview](https://support.atlassian.com/jira-software-cloud/docs/what-are-team-managed-and-company-managed-spaces/) is the first comparison; use the captured ACP-620 V3 topic outline for the full subobjective list.

### Apply and check

**Scenario:** Two departments need the same workflow and release reporting, while one small team wants local settings. Recommend the shared company-managed pattern for the common process and a team-managed project only if its isolation and feature differences meet the small team's needs.

**Knowledge check:** What evidence supports choosing a project type?

**Reasoning:** Requirements for shared configuration, workflow, permissions, reporting, and administration. Project size alone is not a sufficient decision rule.

## Board configuration {#domain-2}

[Published board configuration domain](<https://community.atlassian.com/learning/certifications/managing-jira-projects-for-cloud-certification>) · **29%**

### Published subobjectives

- 620.2.1 Choose Scrum, Kanban, or Kanban with backlog for the team's work pattern.
- 620.2.2 Build cross-project boards and check the implications and supported configurations.
- 620.2.3 Map workflow statuses to columns and predict the effect of adding or removing columns.
- 620.2.4 Build board filters, sub-filters, and quick filters; assess changes to the saved filter.
- 620.2.5 Configure Scrum estimation and understand its relationship with reports and time tracking.
- 620.2.6 Configure swimlanes, card colors/layout, working days, and issue detail view.
- 620.2.7 Troubleshoot board/filter scope, permissions, rank, and stacked quick-filter behavior.

### Study model

A board displays work selected by a saved filter and organized by board settings. A column maps one or more workflow statuses; moving or omitting statuses can make work appear missing even when it remains in the project. A custom filter further narrows the base result. Cross-project boards can combine work from multiple projects, which makes filter membership and permissions shared dependencies. Scrum estimation and working-day settings affect how reports are interpreted. **VERIFY CURRENT:** Atlassian is rolling out a new board view, so confirm the board type and available settings in the target project. Its docs cover [status-to-column mapping](https://support.atlassian.com/jira-software-cloud/docs/configure-columns/), [custom board filters](https://support.atlassian.com/jira-software-cloud/docs/configure-quick-filters/), [boards based on filters across projects](https://support.atlassian.com/jira-software-cloud/docs/create-a-board-based-on-filters/), [Scrum estimation and tracking](https://support.atlassian.com/jira-software-cloud/docs/configure-estimation-and-tracking), and [working-day settings](https://support.atlassian.com/jira-software-cloud/docs/configure-working-days/). The [swimlane guide](https://support.atlassian.com/jira-software-cloud/docs/configure-swimlanes/) covers swimlane types and query behavior. On company-managed boards, card colors can distinguish work by type, priority, assignee, or JQL, and cards can show up to three additional fields. Selecting a card opens its work-item detail view, whose field visibility and order are configured separately by a space administrator. **VERIFY CURRENT:** card and detail-view controls vary by board type and the new-view rollout; see the [card customization](https://support.atlassian.com/jira-software-cloud/docs/customize-cards/) and [work-item detail layout](https://support.atlassian.com/jira-software-cloud/docs/configure-the-issue-detail-view/) documentation.

### Apply and check

**Scenario:** A work item is absent from a board. Compare its project and filter match, filter sharing, workflow status-to-column mapping, quick-filter stack, and rank before changing the issue itself.

**Knowledge check:** Why can a work item match the project but remain invisible on a board?

**Reasoning:** The board filter, filter permissions, quick filters, status-to-column mapping, or board configuration can exclude it. Trace each view layer before editing data.

## Managing projects {#domain-3}

[Published managing projects domain](<https://community.atlassian.com/learning/certifications/managing-jira-projects-for-cloud-certification>) · **25%**

### Published subobjectives

- 620.3.1 Select project/global permissions and understand permission dependencies.
- 620.3.2 Assign project roles and explain their relationship to permission schemes and Administer Projects.
- 620.3.3 Manage versions/releases/roadmaps and predict scope changes in reports.
- 620.3.4 Choose components, labels, or custom fields to classify work.
- 620.3.5 Configure default, component, or automation-driven assignment and resolve multiple-component cases.
- 620.3.6 Configure the work-item field layout and its relationship to permissions.
- 620.3.7 Enrich issues with attachments, links, time tracking, mentions/watchers, and developer information.

### Study model

Project roles name groups of participants; permission schemes grant actions to users, groups, or roles. A role assignment can therefore change access without editing every permission entry, while global permissions and app access still form separate gates. Select classification fields by meaning: components model owned parts, labels give flexible tags, and custom fields store structured attributes that support consistent search. For assignment, document precedence among the project default, component lead, and automation. Layout and time-tracking options may require an app administrator. [Jira permission schemes](https://support.atlassian.com/jira-cloud-administration/docs/what-are-permission-schemes-in-jira/).

### 620.3.3 Versioning, releases, and roadmaps

A version groups work planned for a release. Create or modify its name and dates, then assign the work items that belong in it. Before releasing, inspect unresolved items and decide whether to move, keep, or close them according to the release plan. The Releases page shows progress and warnings; the project roadmap/timeline places scheduled work and releases against dates so teams can see sequence and dependencies. **VERIFY CURRENT:** Jira's newer interface calls projects “spaces” and roadmaps “timelines,” while this exam outline uses project/roadmap terminology; board and project type affect available controls. See [Jira's version and release guide](https://support.atlassian.com/jira-software-cloud/docs/release-your-teams-work-in-versions/), [release-page progress](https://support.atlassian.com/jira-software-cloud/docs/use-the-release-page-to-check-the-progress-of-a-version/), and [roadmap/timeline behavior](https://support.atlassian.com/jira-software-cloud/docs/what-is-the-roadmap/).

Scope changes affect report interpretation. In the company-managed Scrum Release Burndown report, adding an already-estimated item to a version after work starts appears as added scope; re-estimating an item added after start can also change the reported scope. Predictions rely on estimated work, the board's estimation statistic and mapped statuses, and the version's work population. Check the board filter and estimation/status configuration before comparing reports or treating a forecast as a commitment. This release-burndown behavior is one specific report example; other board reports use their own populations and rules. **VERIFY CURRENT:** report availability and scope semantics can vary by board and project type. See the [Release Burndown report guide](https://support.atlassian.com/jira-software-cloud/docs/what-is-the-release-burndown-report/).

**Scenario:** Version 2.4 is already in progress. A new estimated work item is assigned to it and a second item is re-estimated. Update the roadmap, inspect the release page's unresolved-work warnings, and explain how those changes affect the company-managed Scrum Release Burndown report. Before predicting the ship date, check estimate coverage, board-filter membership, status-to-column mapping, and whether the report is using the intended version.

**Knowledge check:** How can adding a work item after a version is in progress change a release report, and what assumptions can make the forecast misleading?

**Reasoning:** Added work can appear as scope change in the company-managed Scrum Release Burndown report. Low estimate coverage, a different board filter, or unmapped statuses can make the resulting forecast incomplete or unreliable.

### 620.3.7 Enrich issues with context

Choose the right kind of context. Attach a file or add a URL/Confluence link when readers need supporting material; use an issue relationship such as “blocks,” “is blocked by,” or “relates to” to represent how two work items depend on one another. Estimate work and log time separately: a work log records effort spent, while remaining estimate and original estimate support planning. The time-tracking field and actions depend on site settings and permissions. An `@mention` in a comment notifies a teammate, while watching subscribes a person to later work-item activity; the ability to view or manage other watchers is permission controlled. **VERIFY CURRENT:** Jira's issue view and attachment controls are changing across Cloud rollouts. See [attachments and linked content](https://support.atlassian.com/jira-software-cloud/docs/add-files-images-and-other-content-to-describe-an-issue), [watching, sharing, comments, and mentions](https://support.atlassian.com/jira-software-cloud/docs/watch-share-and-comment-on-a-work-item/), and [time tracking on a work item](https://support.atlassian.com/jira-software-cloud/docs/log-time-on-an-issue/).

Developer information appears only when an administrator has configured a supported development integration, Jira can associate activity with the work item key, and the viewer has the required permissions. A branch, commit, or pull request that includes the Jira key can link development activity; the panel may then show connected branches, commits, pull requests, builds, or deployments. Do not treat an empty panel as proof that no development work exists. **VERIFY CURRENT:** integration support and panel details vary; see [development information on work items](https://support.atlassian.com/jira-software-cloud/docs/view-development-information-for-an-issue/) and [references in development work](https://support.atlassian.com/jira-software-cloud/docs/reference-issues-in-your-development-work/).

### Apply and check

**Scenario:** A team member can view a work item but cannot edit its estimate. Check app access, project role, permission scheme, field configuration, and screen/layout separately; do not grant project administration as a first fix. Then prepare a work item for handoff: attach a log, link a blocking work item, mention the reviewer, and verify whether a linked pull request appears in the development panel. Check watcher and development-data permissions before concluding the notifications or panel are broken.

**Knowledge check:** What is the difference between a project role and a permission, and why might a linked pull request be absent from the development panel?

**Reasoning:** A role groups users in a project context; a permission scheme uses roles or other principals to grant actions. Membership alone does not imply every action. Development information also depends on a configured integration, an associated Jira key, and access to the connected development data.

## Automation {#domain-4}

[Published automation domain](<https://community.atlassian.com/learning/certifications/managing-jira-projects-for-cloud-certification>) · **14%**

### Published subobjectives

- 620.4.1 Compare bulk change, workflow functions, automation, filter subscriptions, and apps.
- 620.4.2 Configure triggers, conditions, actions, branches, and smart values for a requirement.
- 620.4.3 Diagnose permissions and common rule failures.

### Study model

Select the smallest mechanism that expresses the requirement. Bulk change handles a bounded one-time set; automation responds to events and conditions; workflows control valid transitions; subscriptions send a saved-filter result; apps can add capabilities but introduce another dependency. In a rule, reason from trigger through conditions to actions and branch scope. A rule that sees the triggering work item may not automatically affect related items. **VERIFY CURRENT:** inspect the rule actor's permissions, audit output, execution limits, and current feature availability before enabling a rule across projects. Atlassian's [automation action reference](https://support.atlassian.com/cloud-automation/docs/jira-automation-actions/) explains action behavior, while its [automation audit log guide](https://support.atlassian.com/cloud-automation/docs/what-is-the-automation-audit-log/) describes execution details to inspect.

### Apply and check

**Scenario:** When a field change should assign a component owner, define the trigger and condition, test a one-item case and a no-match case, then inspect the audit log and confirm what happens when multiple components exist.

**Knowledge check:** A rule succeeds for the trigger but not a related issue. Which part deserves inspection?

**Reasoning:** Check branch scope, actor permissions, issue relationship, and audit details. A successful trigger does not prove every branch action completed.

## Reporting {#domain-5}

[Published reporting domain](<https://community.atlassian.com/learning/certifications/managing-jira-projects-for-cloud-certification>) · **19%**

### Published subobjectives

- 620.5.1 Translate requirements into JQL fields, functions, operators, keywords, filters, and sorting.
- 620.5.2 Select dashboard visibility and gadgets for a decision need.
- 620.5.3 Interpret Scrum and Kanban reports, including flow, control, epic, sprint, burnup, and burndown views.

### Study model

Start with the decision, then select a query and visualization that preserve its scope. JQL filters define the population; dashboards and gadgets present selected measures; Agile reports add workflow-specific context. A report cannot compensate for incomplete statuses, unstable estimates, or an inappropriate board filter. For trends, check the date range, work-item population, and configuration before comparing teams. **VERIFY CURRENT:** Jira has new and classic dashboard/report experiences. Classic software reports run against the board being viewed, while space insights use the whole space; confirm the experience and data population before comparing values. See Atlassian's [report guide](https://support.atlassian.com/jira-software-cloud/docs/generate-a-report/) and [dashboard widget and gadget guide](https://support.atlassian.com/jira-software-cloud/docs/add-edit-and-manage-widgets-and-gadgets/). Use the issuer's published topic outline to distinguish board reports from broader planning products; do not infer an unlisted roadmap feature is an exam subobjective.

### Apply and check

**Scenario:** A dashboard's sprint chart appears to show a sudden throughput drop. Check the board filter, sprint population, estimate method, and whether work was added or removed mid-sprint before drawing a staffing conclusion.

**Knowledge check:** What must be checked before comparing two Agile report values?

**Reasoning:** Confirm both reports use comparable board filters, time periods, workflow states, and estimation assumptions.

**Related item:** Agile team practice is useful context, but the board and reporting objectives test configuration choices. Keep team process preferences separate from what the product's filter, workflow, and permissions actually enforce.

## Integrated practice

Use the domain scenarios as a single change review. Write the actor, target object, access boundary, expected result, failure signal, and evidence needed to reverse or escalate the change. This is a paper exercise; no paid site, exam booking, or live product configuration was tested.

## Readiness checklist

- [ ] [Explain project creation](#domain-1) using the published subobjectives and one failure case.
- [ ] [Explain board configuration](#domain-2) using the published subobjectives and one failure case.
- [ ] [Explain managing projects](#domain-3) using the published subobjectives and one failure case.
- [ ] [Explain automation](#domain-4) using the published subobjectives and one failure case.
- [ ] [Explain reporting](#domain-5) using the published subobjectives and one failure case.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Team-managed project](#domain-1) | Project with many settings managed locally by its team. |
| [Company-managed project](#domain-1) | Project using centrally managed configuration that can be shared. |
| [Project template](#domain-1) | Starting configuration selected at project creation. |
| [Shared configuration](#domain-1) | Scheme or setting reused by more than one project. |
| [Epic](#domain-1) | Parent work type for a larger body of related work. |
| [Standard work type](#domain-1) | A regular work item used to track a deliverable or task. |
| [Sub-task](#domain-1) | Child work item used to split a parent item's execution. |
| [Project category](#domain-1) | Grouping used to organize projects; check its intended scope. |
| [Board](#domain-2) | Visual work view driven by a filter and board settings. |
| [Scrum board](#domain-2) | Board pattern organized around sprint planning and execution. |
| [Kanban board](#domain-2) | Board pattern for continuous flow of work. |
| [Kanban with backlog](#domain-2) | Kanban pattern that separates selected work in a backlog view. |
| [Board filter](#domain-2) | Saved query selecting work visible to a board. |
| [Sub-filter](#domain-2) | Additional board query used to constrain results. |
| [Quick filter](#domain-2) | User-selected refinement applied over a board's base view. |
| [Cross-project board](#domain-2) | Board whose filter spans multiple projects. |
| [Workflow status](#domain-2) | State assigned to a work item by a workflow. |
| [Column mapping](#domain-2) | Association of workflow statuses with board columns. |
| [Swimlane](#domain-2) | Horizontal grouping of work on a board. |
| [Card color](#domain-2) | Board signal based on a work type, priority, assignee, or query. |
| [Card layout](#domain-2) | Small set of fields shown on the board card. |
| [Work-item detail view](#domain-2) | Full field view opened from a card; its layout has separate controls. |
| [Estimation statistic](#domain-2) | Measure used to estimate or track work on a Scrum board. |
| [Working days](#domain-2) | Calendar assumptions that may affect board reports. |
| [Project role](#domain-3) | Project-scoped user grouping used by permissions. |
| [Permission scheme](#domain-3) | Rules associating actions with users, groups, and roles. |
| [Global permission](#domain-3) | App-level permission that can affect many projects. |
| [Administer Projects](#domain-3) | Permission highlighted by the issuer for project administration. |
| [Version](#domain-3) | Named release milestone used to organize and report work. |
| [Release hub](#domain-3) | View for inspecting version and release progress. |
| [Roadmap](#domain-3) | Planning view that relates work over time. |
| [Scope change](#domain-3) | Work added, removed, or re-estimated after planning has started. |
| [Component](#domain-3) | Structured project classification for a project area or owner. |
| [Label](#domain-3) | Flexible text tag on a work item. |
| [Custom field](#domain-3) | Structured field defined for selected work-item data. |
| [Default assignee](#domain-3) | Project fallback used when no more specific assignee is selected. |
| [Field layout](#domain-3) | Arrangement and visibility of fields in a work-item view. |
| [Issue link](#domain-3) | Relationship connecting two work items. |
| [Attachment](#domain-3) | File or linked context added to a work item; it remains subject to access controls. |
| [Work log](#domain-3) | Record of time spent on a work item. |
| [Mention](#domain-3) | Comment reference that notifies a selected teammate. |
| [Watcher](#domain-3) | Person subscribed to work-item activity notifications. |
| [Development panel](#domain-3) | View of linked development activity from a configured integration. |
| [Automation trigger](#domain-4) | Event that starts a rule. |
| [Automation condition](#domain-4) | Test that determines whether a rule continues. |
| [Automation action](#domain-4) | Operation performed by a rule. |
| [Branch](#domain-4) | Rule scope applied to related work items. |
| [Smart value](#domain-4) | Dynamic value referenced by an automation rule. |
| [JQL](#domain-5) | Jira Query Language used to search work items. |
| [Filter sharing](#domain-5) | Settings controlling who can use a saved query. |
| [Dashboard gadget](#domain-5) | Dashboard component that presents query or project data. |
| [Cumulative flow diagram](#domain-5) | Report showing work-item counts across states over time. |
| [Control chart](#domain-5) | Report used to inspect cycle-time distribution. |
| [Burndown](#domain-5) | Report showing remaining work over an interval. |
| [Burnup](#domain-5) | Report showing completed work and scope over an interval. |
| [Rank](#domain-5) | Ordering value used for prioritization on supported board views. |

**Curated starting point.** The resources below are selected entry points, not a complete list and not a requirement to consume every item. Match their scope to the objectives above.

## Places to learn

| Resource | Access | Estimated time |
|---|---|---:|
| [Issuer assessment listing](https://community.atlassian.com/learning/certifications/managing-jira-projects-for-cloud-certification) | Match the title and edition. Confirm delivery directly. | About 5–10 minutes to confirm title and edition (library estimate) |
| [Jira Cloud — Configure workflow schemes](https://support.atlassian.com/jira-cloud-administration/docs/configure-workflow-schemes/) | Public vendor documentation. Use an authorized sandbox for hands-on work. Map work types to workflows in two company-managed spaces. Compare the impact of changing a shared scheme with configuring a separate copy. Atlassian uses spaces and work types in current guidance. Confirm terminology and project type for your site | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Cloud — Permission schemes](https://support.atlassian.com/jira-cloud-administration/docs/what-are-permission-schemes-in-jira/) | Public vendor documentation. Use an authorized sandbox for hands-on work. Trace a permission from its scheme through a space role to a test user. Compare role membership across spaces sharing one scheme. Verify plan limits and administrative permissions. Team-managed settings can differ | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Cloud — Add files and linked content to a work item](https://support.atlassian.com/jira-software-cloud/docs/add-files-images-and-other-content-to-describe-an-issue) | Public vendor documentation. Classify examples as an attachment, web/Confluence link, or relationship to another work item. Check that readers have permission to open the linked content. | About 20–30 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Cloud — Watch, share, comment, and mention teammates](https://support.atlassian.com/jira-software-cloud/docs/watch-share-and-comment-on-a-work-item/) | Public vendor documentation. Draft a comment with an @mention, identify who receives notifications, and distinguish watching from assigning the work item. Verify watcher permissions. | About 15–25 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Cloud — Log time on a work item](https://support.atlassian.com/jira-software-cloud/docs/log-time-on-an-issue/) | Public vendor documentation. Compare original estimate, time logged, and time remaining for a sample work item. Check the required work permission and field visibility. | About 20–30 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Cloud — View development information for a work item](https://support.atlassian.com/jira-software-cloud/docs/view-development-information-for-an-issue/) | Public vendor documentation. Explain how a Jira key in a branch, commit, or pull request can associate development activity, and list the integration and permission checks when the panel is empty. | About 20–30 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Software Cloud — Versions, releases, and roadmaps](https://support.atlassian.com/jira-software-cloud/docs/release-your-teams-work-in-versions/) | Public vendor documentation. Plan a version and assign work, inspect [release-page progress](https://support.atlassian.com/jira-software-cloud/docs/use-the-release-page-to-check-the-progress-of-a-version/), compare the [roadmap/timeline](https://support.atlassian.com/jira-software-cloud/docs/what-is-the-roadmap/), and note the scope rules for the [company-managed Scrum Release Burndown report](https://support.atlassian.com/jira-software-cloud/docs/what-is-the-release-burndown-report/). | About 30–45 minutes for selected reading and a paper exercise (library estimate) |
