---
exam_code: GITLAB-AGILE-PORTFOLIO
vendor_id: gitlab
official_blueprint: https://university.gitlab.com/courses/gitlab-certified-agile-portfolio-management-associate
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GitLab Certified Agile Portfolio Management Associate Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The issuer’s public page supplies the weighted domains and tasks. The scenarios and checks here are original; they are not exam questions or predictions. GitLab controls the exam scope and current delivery terms.

> **Related item:** GitLab product behavior and generic Agile practices help explain the issuer’s tasks; they do not add exam objectives.

**Scope and logistics:** The issuer page describes five task groups and a 50-question, 75-minute online unproctored exam. Registration and terms change; **VERIFY CURRENT** on the official route. Its topic list is non-exhaustive. [Official exam page](https://university.gitlab.com/courses/gitlab-certified-agile-portfolio-management-associate).


> **About related items:** Supporting product context and learning material are distinguished from the issuer-published exam scope.

## Published objective map

| Domain | Weight | Public tasks represented |
|---|---:|---|
| Issues | 32% | Create/configure issues, labels, templates, relationships/dependencies, confidentiality, comments, time tracking and closing patterns. |
| Workflow Management | 30% | Configure project/group boards, columns, swimlanes and filters; use epic boards, burndown/burnup charts and velocity tracking. |
| Projects | 22% | Configure projects, wikis, collaboration, notifications and work-item links; connect planning to development workflows. |
| Organization Setup | 10% | Configure groups/subgroups/projects, visibility and member roles/permissions, including inherited settings. |
| Plan Stage Overview | 6% | Explain GitLab Plan’s place in the DevSecOps lifecycle. |

The task list and weights follow the issuer page, not generic Agile curricula. [Official exam outline](https://university.gitlab.com/courses/gitlab-certified-agile-portfolio-management-associate).

## Study guide

### Issues — 32%

An issue should state an outcome, owner and evidence of completion. Labels classify work; scoped labels can represent one choice within a category. Relationships and dependencies expose sequencing, but the issue link alone does not make dependent work impossible to start. Templates standardize a prompt; they do not replace team decisions. GitLab documents [issues](https://docs.gitlab.com/user/project/issues/) and [labels](https://docs.gitlab.com/user/project/labels/); exact work-item capabilities can depend on edition, tier and version.

**Worked scenario:** A release has an API change, a migration and a user guide. Create three issues, name owners and acceptance evidence, connect the migration dependency to the API change, and apply scoped `type::` and `priority::` labels. Keep a confidential security report restricted and link a sanitized remediation issue where appropriate.

**Check:** If a dependent issue is still open, what must a reviewer inspect before assuming the dependency is blocking? Check the relationship type, owner/status and the team’s workflow; a link may document dependency without enforcing it.

### Workflow Management — 30%

Boards show work through lists, filters and swimlanes. Their meaning comes from configuration and team practice. A milestone groups work around a release/time target; an iteration is a timebox in a cadence. Epics organize broader work; a roadmap displays planned epics over time. Feature availability is tier/namespace sensitive: for example, GitLab documents epics and roadmaps with specific entitlement conditions. Verify the current plan before treating a feature as universal. See [issue boards](https://docs.gitlab.com/user/project/issue_board/), [epics](https://docs.gitlab.com/user/group/epics/), [iterations](https://docs.gitlab.com/user/group/iterations/), [milestones](https://docs.gitlab.com/user/project/milestones/) and [roadmaps](https://docs.gitlab.com/user/group/roadmap/).

**Worked scenario:** A “Ready” column looks empty. First inspect board scope and filters; then confirm the issue has the label/list value required by that board and is in the selected project/group. Do not infer that no work is ready until the view’s scope is known.

**Compare the time and hierarchy views:** For a fictional two-team release, use a milestone for the release grouping and an iteration cadence for the team’s next timebox. Put the larger cross-project initiative in an epic and check its placement on the roadmap. On the board, set a swimlane grouping and filter; explain which issues disappear when project scope changes. If a burnup chart shows total scope rising while completed work is flat, identify scope growth as a possible explanation before judging the team’s pace. A velocity trend is useful for the same team’s planning history, not as a productivity comparison. See [burndown and burnup charts](https://docs.gitlab.com/user/project/milestones/burndown_and_burnup_charts/).

**Check:** Why might a project board and a group board show different work? They may have different scope, filters and permissions, even when teams use similar labels.

### Projects — 22%

Projects provide issue, repository and collaboration context. Wikis, comments, mentions and notifications support coordination; notification settings do not guarantee that a recipient saw or acted on a message. Link planning items to development work where that association helps trace progress. Avoid treating activity volume as delivery evidence. [Project documentation](https://docs.gitlab.com/user/project/) and [issue documentation](https://docs.gitlab.com/user/project/issues/) describe current behavior.

**Worked scenario:** A product owner sees an issue marked closed but no merge request. Review the issue’s closing pattern and linked development record. Confirm whether a documented workflow automatically closes issues and whether the delivered change exists; state “status indicates closed” until the implementation evidence is found.

### Organization Setup — 10%

Groups and subgroups organize projects and membership. Roles, visibility and inheritance affect effective access. Prefer least privilege, and review the full ancestry before concluding who can view or change an issue/project. [Groups](https://docs.gitlab.com/user/group/) and [permissions](https://docs.gitlab.com/user/permissions/) are first-party references; exact options vary by version and tier.

**Worked scenario:** A private project appears accessible to a contractor. Check direct membership, inherited group membership, invitation expiry and effective role before changing project visibility. Keep a private project private while narrowing the unintended grant.

### Plan Stage Overview — 6%

Plan is the work-organization context for describing, prioritizing and tracking issues and broader initiatives. It connects with development workflows, but issue/board states are planning records, not proof that code shipped. Keep planning metrics distinct: iteration velocity estimates completed work under a team’s chosen method; DORA metrics describe software delivery performance and are not interchangeable with story points. Verify current metrics access and definitions in [Value Stream Analytics](https://docs.gitlab.com/user/group/value_stream_analytics/) and [DORA metrics](https://docs.gitlab.com/user/analytics/dora_metrics/).

**Check:** Why should an organization avoid comparing two teams’ velocity numbers as if they were a common unit? Estimation conventions differ; use the metric for a team’s planning trend, not as a universal productivity score.

## Practice lab

In a disposable group/project, create a group-level planning item if your tier supports it, add three issues, scoped labels, an owner, a board and a milestone or iteration. Set one dependency and apply a board filter; then explain why an issue is or is not visible. If a feature is unavailable, complete a paper design and label it as unexecuted. No live GitLab account or feature entitlement is assumed. The official [Agile learning route](https://university.gitlab.com/learning-paths/agile-portfolio-management) is supporting instruction, not a replacement for the exam map.

## Scenario checks and exam distinctions

### Plan an increment with evidence

A board is a representation of work, not the work itself. Use consistent group-level vocabulary where teams share reporting and project-specific labels where only one team needs them. Avoid splitting projects merely to represent statuses: the project boundary can also affect membership, repositories, and automation. Compare [groups](https://docs.gitlab.com/user/group/) and the [iteration tutorial](https://docs.gitlab.com/tutorials/agile_sprint/).

For a two-team portal release, create a customer-search work item and link its API dependency. Place both under the larger delivery objective, assign explicit owners, and schedule each team's achievable work into the current iteration. Use a shared milestone for the release target if appropriate. A board filtered by the relevant labels helps surface stalled work; it does not make blocked work complete. At the review, reconcile completed scope, added scope, blockers, and carried work separately, rather than claiming a falling chart proves customer value.

| Decision | Evidence to inspect |
|---|---|
| Work appears twice | Confirm shared issue identity rather than duplicate copies across boards |
| Work cannot be scheduled | Identify whether an external dependency is blocking it; establish an owner and decision date |
| Chart changes unexpectedly | Compare estimate/scope changes with actual issue completions |
| External contributor needs only one project | Check inherited and direct permissions before granting access |

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. Two teams need the same issue for different board views. Should you duplicate it?
2. A release extends over three iterations. Which planning objects distinguish the release target from a short delivery cadence?
3. API work must complete before UI integration can start. How should this relationship be captured?
4. A new team member can see a confidential sibling project unexpectedly. Where do you investigate before changing visibility?
5. A chart shows 8 points remaining Monday and 15 Tuesday, with no issues reopened. What could explain the increase?
6. A portfolio objective is delivered by several projects. How would you report meaningful progress without relying solely on closed issue count?

### Answer checkpoints

1. No. Reuse the underlying issue with applicable board filters; duplicates create divergent ownership and reporting. Check that participating teams have authorized access.
2. A milestone can express a release target; iterations represent recurring timeboxes. Keep the relationship explicit so carrying work into the next iteration does not silently redefine the release commitment.
3. Add the appropriate dependency relationship to the existing work items, document the reason and owner, and verify the prerequisite is complete before treating integration as unblocked. A label alone is not the dependency.
4. Trace group ancestry and direct/inherited membership first, then review project visibility and the user's effective access. Narrow the actual grant rather than indiscriminately privatizing unrelated projects.
5. Added or re-estimated work can increase remaining scope. Compare issue changes with the chart, then explain scope change separately from lack of delivery.
6. Relate work to the higher-level outcome, show completed and pending deliverables, blocked dependencies, dates, and validation of acceptance criteria. A count does not distinguish the value or size of closed items.

### Distinctions to explain without notes

- Milestone target versus timeboxed iteration; issue status versus board view.
- Group inheritance versus project-specific membership; estimate versus actual completion.
- Dependency visibility versus authorization; completed items versus accepted business outcome.

## Readiness check

- Design an issue with owner, outcome, acceptance evidence, labels and a meaningful relationship.
- Explain how board scope, lists, filters and permissions affect what a user sees.
- Distinguish project-level work from group-level hierarchy and state tier/version caveats.
- Trace a planning issue into development evidence without treating a closed state as proof of deployment.
- Explain the difference between team velocity and delivery metrics, and avoid using either as a universal productivity score.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Issue](#issues-32) | Work item describing an outcome, owner and progress. |
| [Issue template](#issues-32) | Reusable prompt for consistent issue content. |
| [Label](#issues-32) | Classification applied to work. |
| [Scoped label](#issues-32) | Label convention that limits one active value within a scope. |
| [Confidential issue](#issues-32) | Restricted work item for sensitive discussion. |
| [Issue relationship](#issues-32) | Link that records a relation between work items. |
| [Dependency](#issues-32) | Relationship where one item relies on another. |
| [Acceptance evidence](#issues-32) | Observable result used to decide whether work is done. |
| [Quick action](#issues-32) | Text command that applies a supported issue action. |
| [Time tracking](#issues-32) | Recording effort estimates or elapsed work. |
| [Issue closing pattern](#issues-32) | Workflow or linked change that closes an issue. |
| [Board](#workflow-management-30) | Visual work view with configured scope and lists. |
| [Board list](#workflow-management-30) | Column-like view grouping issues by a configured condition. |
| [Swimlane](#workflow-management-30) | Board subdivision for comparing work segments. |
| [Board filter](#workflow-management-30) | Constraint that narrows visible work. |
| [Group board](#workflow-management-30) | Board whose work scope can span projects in a group. |
| [Project board](#workflow-management-30) | Board scoped to a project. |
| [Epic](#workflow-management-30) | Broader planning item that can group related work. |
| [Epic hierarchy](#workflow-management-30) | Parent/child organization of broader work items. |
| [Milestone](#workflow-management-30) | Time or release grouping for related issues; distinguish it from a timeboxed iteration. |
| [Iteration](#workflow-management-30) | Timeboxed planning interval. |
| [Iteration cadence](#workflow-management-30) | Repeating schedule for iterations. |
| [Roadmap](#workflow-management-30) | Timeline view of larger planned work such as epics; use it to inspect planned timing, not task execution. |
| [Burndown chart](#workflow-management-30) | View of remaining work over a time period; interpret the scope and time window. |
| [Burnup chart](#workflow-management-30) | View comparing completed work and total scope over time; scope growth can explain a flat completion trend. |
| [Velocity](#workflow-management-30) | Team-specific measure of work completed per iteration. |
| [Project](#projects-22) | Workspace for repository, planning and collaboration. |
| [Wiki](#projects-22) | Project knowledge pages. |
| [Mention](#projects-22) | Addressed reference to a user or work item. |
| [Notification](#projects-22) | Message generated by a subscribed/triggering event. |
| [Work-item link](#projects-22) | Trace between planning item and related development record. |
| [Group](#organization-setup-10) | Parent namespace organizing projects and membership. |
| [Subgroup](#organization-setup-10) | Nested group under a parent group. |
| [Visibility](#organization-setup-10) | Setting that influences discoverability/access. |
| [Role](#organization-setup-10) | Permission set assigned to a member. |
| [Inherited membership](#organization-setup-10) | Access received from a parent group or broader scope. |
| [Effective access](#organization-setup-10) | Permissions after direct and inherited rules are considered. |
| [Plan stage](#plan-stage-overview-6) | GitLab lifecycle area for organizing and tracking planned work. |
| [Iteration estimate](#plan-stage-overview-6) | Team-local forecast measure; not directly comparable across teams. |
| [DORA metric](#plan-stage-overview-6) | Software delivery performance measure, distinct from story points. |

## Places to learn

This curated list is a starting point, not a complete list or a requirement to consume every resource. Time ranges marked as library estimates are planning aids, not vendor durations.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam page](https://university.gitlab.com/courses/gitlab-certified-agile-portfolio-management-associate) | Task map, weights and current exam route. | About 30–45 minutes to annotate the published scope (library estimate). |
| [Agile Portfolio Management self-paced path](https://university.gitlab.com/learning-paths/agile-portfolio-management) | Official path; register for GitLab University access. Its three required modules cover Plan stage, organization structure, and work tracking. It supports, but does not replace, the weighted exam outline. | 129 minutes published across the listed modules (15 + 52 + 62 minutes); add time for notes and a paper exercise. |
| [GitLab groups and permissions](https://docs.gitlab.com/user/group/) | First-party product documentation; feature tiers and role details vary. | About 30–45 minutes to review hierarchy and access cases (library estimate). |
| [Agile sprint tutorial](https://docs.gitlab.com/tutorials/agile_sprint/) | First-party tutorial; some group/epic features need eligible tiers. | About 1–2 hours for reading and a disposable-project exercise (library estimate). |

**Scope gap:** The task topics are non-exhaustive. Current objective alignment, feature entitlements and exam logistics must be checked against GitLab’s page and account route. No exam or product lab was accessed.
