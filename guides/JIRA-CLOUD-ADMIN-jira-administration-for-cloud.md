---
exam_code: JIRA-CLOUD-ADMIN
vendor_id: atlassian
official_blueprint: https://community.atlassian.com/learning/certifications/jira-administration-for-cloud
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: scheduled
upcoming_change_checked: 2026-12-21
---

# JIRA-CLOUD-ADMIN Jira Administration for Cloud Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official JIRA-CLOUD-ADMIN scope](https://community.atlassian.com/learning/certifications/jira-administration-for-cloud) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

The issuer gives percentage ranges for the current version. Recheck before a January 2027 appointment. [Access and preparation notes](../docs/references/atlassian.md)

**Preparation** — Intended for Jira Cloud administrators. No mandatory credential identified on the listing.

**VERIFY CURRENT.** Online proctored. 60 questions in 180 minutes, 38 correct to pass. Credential valid 24 months. A new version is announced for January 2027. These ranges apply to the current listing only. Verify the version when scheduling. [Official JIRA-CLOUD-ADMIN scope](https://community.atlassian.com/learning/certifications/jira-administration-for-cloud)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

**Scope of examples.** The configuration links give context. Automation tests are independent examples. Verify the project type, permissions and plan in your training site.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. For published weights see the [Official JIRA-CLOUD-ADMIN scope](https://community.atlassian.com/learning/certifications/jira-administration-for-cloud). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Access, permissions, and security](#domain-1) | 25%-30% | 1 |
| [General project configuration](#domain-2) | 10%-15% | 1 |
| [Issue types, fields, and screens](#domain-3) | 15%-20% | 1 |
| [Workflows and automation](#domain-4) | 15%-20% | 1 |
| [Notifications](#domain-5) | 5%-10% | 1 |
| [Advanced user features](#domain-6) | 10%-15% | 1 |
| [System administration](#domain-7) | 5%-10% | 1 |

## Access, permissions, and security {#domain-1}

[Official JIRA-CLOUD-ADMIN scope](https://community.atlassian.com/learning/certifications/jira-administration-for-cloud)

### 1 · Permission boundaries {#practice-1}

Product access, project permissions and issue security apply at different levels. A project role may confer different permissions in each project. Trace the affected user's group and role membership to the specific permission and issue visibility conditions. [How permissions interact with each other](https://support.atlassian.com/jira-cloud-administration/docs/how-does-jira-field-editability-work/)

**Try it** — Compare two fictional users against a browse permission and a restricted issue security level.

## General project configuration {#domain-2}

[Official JIRA-CLOUD-ADMIN scope](https://community.atlassian.com/learning/certifications/jira-administration-for-cloud)

### 2 · Shared project settings {#practice-2}

Company-managed projects can share schemes. A workflow scheme maps work types to workflows and can supply a default mapping. Identify every project using a scheme before introducing a project-specific workflow. [Jira Cloud — Configure workflow schemes](https://support.atlassian.com/jira-cloud-administration/docs/configure-workflow-schemes/)

**Try it** — Draw two projects using a shared scheme and mark which configuration objects must diverge for a local change.

## Issue types, fields, and screens {#domain-3}

[Official JIRA-CLOUD-ADMIN scope](https://community.atlassian.com/learning/certifications/jira-administration-for-cloud)

### 3 · Field visibility {#practice-3}

Field context controls where a custom field applies. Field configuration and operation-specific screens also affect whether a user sees it. Compare the project and work type against the field context before editing shared screens. [Fields not visible or missing on Jira Cloud work items](https://support.atlassian.com/jira/kb/fields-not-visible-or-missing-on-issue-types/)

**Try it** — Trace a sample work type through its screen scheme and compare create and edit fields.

## Workflows and automation {#domain-4}

[Official JIRA-CLOUD-ADMIN scope](https://community.atlassian.com/learning/certifications/jira-administration-for-cloud)

### 4 · Workflow transitions and automation {#practice-4}

A work type's effective workflow defines permitted transitions. An automation rule still depends on the issue's current status and the rule actor's authority. Match the intended transition to the active workflow and check execution evidence for the rule actor. [Jira Cloud — Configure workflow schemes](https://support.atlassian.com/jira-cloud-administration/docs/configure-workflow-schemes/)

**Try it** — Map two work types to their workflows and mark the available transitions from the starting status.

## Notifications {#domain-5}

[Official JIRA-CLOUD-ADMIN scope](https://community.atlassian.com/learning/certifications/jira-administration-for-cloud)

### 5 · Event notifications {#practice-5}

A notification scheme maps events to recipients. A recipient also needs access to the affected issue. Identify the actual event and resolve its recipient list before investigating mail delivery. [Configure notification schemes](https://support.atlassian.com/jira-cloud-administration/docs/configure-notification-schemes/)

**Try it** — Create an event-by-recipient table for assignment, updates and comments.

## Advanced user features {#domain-6}

[Official JIRA-CLOUD-ADMIN scope](https://community.atlassian.com/learning/certifications/jira-administration-for-cloud)

### 6 · Shared searches {#practice-6}

A saved filter stores search criteria. Sharing it makes the search available while results still depend on the viewer's access and user-relative criteria. Compare the query and issue permissions under both identities before changing a dashboard. [Manage filters](https://support.atlassian.com/jira-software-cloud/docs/manage-filters/)

**Try it** — Evaluate a sample assignee = currentUser() query for two viewers and compare it with a fixed assignee query.

## System administration {#domain-7}

[Official JIRA-CLOUD-ADMIN scope](https://community.atlassian.com/learning/certifications/jira-administration-for-cloud)

### 7 · Administration and change scope {#practice-7}

Administrative permissions and project roles control different actions. Shared configurations can affect multiple teams even when a request comes from a single project. Separate a project role membership change from a global permission or shared scheme edit. [How permissions interact with each other](https://support.atlassian.com/jira-cloud-administration/docs/how-does-jira-field-editability-work/)

**Try it** — Assign a responsible administrator to each proposed action and record the projects affected and a rollback step.

## Hands-on lab

Two projects share a workflow. Only one needs a new approval step.

Sketch the scheme associations before and after the change. Plan a test with an approver and an ordinary contributor in both projects.

**Expected reasoning** — Isolate the changed workflow and its association before publication. Verify allowed transitions and existing issue mappings. The second project should retain its old path. Record the prior association for rollback.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — Why can a colleague open a project but miss one issue visible to the team lead?
2. [Practice 2](#practice-2) — How could a change intended for one team alter another team's process?
3. [Practice 3](#practice-3) — Why can a field appear on edit but be absent during creation for the same work type?
4. [Practice 4](#practice-4) — Why might automation complete a task but fail to move a bug to the same status?
5. [Practice 5](#practice-5) — Why might an assignee receive assignment mail but miss a later update?
6. [Practice 6](#practice-6) — Why might a shared filter return different issues for two users?
7. [Practice 7](#practice-7) — Why could a project administrator manage members yet be unable to change a shared permission scheme?

## Answers and reasoning

1. Project access can succeed while the issue's security level excludes the colleague. Check the level and membership before broadening project permissions.
2. Both projects may reference the changed scheme or workflow. Isolate the appropriate copies and verify the associations.
3. The create operation may use a different screen. Check its field list and the user's create form settings.
4. The bug may follow another workflow or impose a different condition. Compare the transition path and actor permissions with the rule log.
5. The update event can have a different recipient list. Check the associated scheme, issue visibility and personal settings.
6. The function resolves to each viewer. Even a fixed query returns only issues the viewer can access.
7. Managing a local role does not grant Jira-wide scheme administration. Route the shared change to an authorized administrator and verify its scope.

## Readiness checklist

- [ ] [Access, permissions, and security](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [General project configuration](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Issue types, fields, and screens](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Workflows and automation](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Notifications](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Advanced user features](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [System administration](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and decisions

| Concept | Decision to practice |
|---|---|
| [Permission boundaries](#practice-1) | Trace the affected user's group and role membership to the specific permission and issue visibility conditions. |
| [Shared project settings](#practice-2) | Identify every project using a scheme before introducing a project-specific workflow. |
| [Field visibility](#practice-3) | Compare the project and work type against the field context before editing shared screens. |
| [Workflow transitions and automation](#practice-4) | Match the intended transition to the active workflow and check execution evidence for the rule actor. |
| [Event notifications](#practice-5) | Identify the actual event and resolve its recipient list before investigating mail delivery. |
| [Shared searches](#practice-6) | Compare the query and issue permissions under both identities before changing a dashboard. |
| [Administration and change scope](#practice-7) | Separate a project role membership change from a global permission or shared scheme edit. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official JIRA-CLOUD-ADMIN scope](https://community.atlassian.com/learning/certifications/jira-administration-for-cloud) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Jira Administration for Cloud certification prep collection](https://learning.atlassian.com/learning/collection/certification-prep/jira-administration-for-cloud-prep) | Free on-demand issuer collection; feature access depends on subscription. Includes sample questions, sandbox challenges and a prep board. | No combined collection duration published. Its [global settings path](https://learning.atlassian.com/learning/path/configure-jira-global-settings) is 1 hour 30 minutes and its [shared configuration path](https://community.atlassian.com/learning/path/explore-jira-shared-configuration) is 4 hours 25 minutes (publisher-listed). |
| [Jira Cloud — Configure workflow schemes](https://support.atlassian.com/jira-cloud-administration/docs/configure-workflow-schemes/) | Public vendor documentation. Use an authorized sandbox for hands-on work. Map work types to workflows in two company-managed spaces. Compare the impact of changing a shared scheme with configuring a separate copy. Atlassian uses spaces and work types in current guidance. Confirm terminology and project type for your site. | About 25–40 minutes for reading and a paper exercise (library estimate) |
| [Jira Cloud — Permission schemes](https://support.atlassian.com/jira-cloud-administration/docs/what-are-permission-schemes-in-jira/) | Public vendor documentation. Use an authorized sandbox for hands-on work. Trace a permission from its scheme through a space role to a test user. Compare role membership across spaces sharing one scheme. Verify plan limits and administrative permissions. Team-managed settings can differ. | About 20–30 minutes for reading and a paper exercise (library estimate) |
