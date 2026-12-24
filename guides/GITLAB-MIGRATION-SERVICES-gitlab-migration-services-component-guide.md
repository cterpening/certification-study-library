---
exam_code: GITLAB-MIGRATION-SERVICES
vendor_id: gitlab
official_blueprint: https://university.gitlab.com/courses/gitlab-certified-migration-services-specialist-certification-exam
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# GitLab Migration Services Certification Exam — partner-restricted companion

> **Independent AI-assisted resource — limited partner-path preparation.** The issuer’s PSE path lists this as a required component for Authorized GitLab Partners. Its detailed rubric, current registration and Congregate procedures are not public in the reviewed sources. This is not a complete exam guide.

> **About related items:** Public GitLab Docs support general preparation only; they do not replace partner-only component training or validate the private exam rubric.

## Current scope and access check (2026-12-23)

The partner path describes selecting a migration method, using Congregate at scale, identifying what does not migrate automatically, verifying the destination data, and troubleshooting or retrying failures. A previously captured 5 hr 45 min training duration belongs to a partner Digital Training item, not to the exam. No independent exam format, score, duration or public booking route was verified. [PSE partner learning path](https://university.gitlab.com/learning-paths/gitlab-certified-professional-services-engineer-learning-path-c1b1)

## Select a method from the migration constraints

Start with the objects, source and destination versions, scale, downtime tolerance, identity requirements, and recovery plan. GitLab documents direct transfer as the recommended method for most cases and project file export/import as an alternative with documented limitations. A file export preserves most project data, including repositories, issues, merge requests and comments, but it is not a reliable backup. After import/export, only the latest merge-request diff and pipeline are preserved. Version compatibility and role permissions affect whether a transfer can succeed. **VERIFY CURRENT:** GitLab changes import/export capabilities and supported version combinations; confirm the selected release and user roles in current docs before planning a real migration. [Project export and import](https://docs.gitlab.com/user/project/settings/import_export/)

Do not equate “migration command succeeded” with “business data is complete.” Build an acceptance checklist from source inventory and destination evidence: project count, repository reachability, issue and merge-request counts, user attribution, permissions, and any source-specific objects that the selected method does not transfer. Keep a record of exceptions and obtain owner acceptance before cutover. These checks are general migration practice and do not describe the private Congregate interface.

## Failure and recovery reasoning

Before a large move, test representative projects and confirm version compatibility. For a failed item, distinguish a permissions error from a missing object, incompatible version, or transient service failure. Retry only after recording the failed object and correcting the cause. Preserve the original source until reconciliation and rollback criteria are met. GitLab’s backup/restore documentation can help frame recovery planning, but a migration export should not be treated as a backup. [Backup and restore](https://docs.gitlab.com/administration/backup_restore/)

## Original practice scenario

A fictional partner team must move a set of groups and projects to a new GitLab instance. The export path is available, but the source and destination versions differ and users report missing merge-request history after a test. Ask the learner to compare the documented direct-transfer and export/import constraints, check version compatibility and access roles, inventory expected objects, record the missing-history exception, and define acceptance and rollback evidence. Do not prescribe the partner-only Congregate workflow.

## Explicit gaps

No public source reviewed here provides the Congregate task sequence, scale limits, private training rubric, retry rules, exam score, or independent appointment route. General GitLab Docs corroborate selected migration risks only; they do not fill the component’s complete objective gap.

## Key terms and phrases

| Term | Meaning |
|---|---|
| Direct transfer | A documented GitLab transfer route recommended for most cases. |
| File export | An archive-based transfer method with documented data limitations. |
| Project import | Loading an export archive into a compatible destination project. |
| Source instance | GitLab environment from which data is moved. |
| Destination instance | GitLab environment receiving transferred data. |
| Version compatibility | Whether the selected source/destination releases support the migration method. |
| Namespace | Group or user space that owns projects. |
| Project membership | Users and roles assigned to a project. |
| Repository | Project files and commit history. |
| Issue | A tracked work item or discussion. |
| Merge request | A proposal to integrate code changes. |
| Merge-request diff | The code comparison attached to a merge request. |
| Pipeline | Automated jobs associated with repository changes. |
| Comment | Discussion attached to an issue or merge request. |
| Identity mapping | Associating source users with destination identities. |
| Project metadata | Information describing a project and its settings. |
| Export archive | Package produced by the project export feature. |
| Congregate | Partner migration tool named in the private path; detailed operation is not public here. |
| Migration method | Transfer approach selected from scope, versions, scale and constraints. |
| Scale | Amount and rate of content processed during migration. |
| Retry | Repeat a failed action after identifying its cause. |
| Reconciliation | Compare expected source items with destination results. |
| Acceptance criteria | Evidence required before a migrated project is accepted. |
| Exception record | Documented item that did not transfer as expected. |
| Rollback | Return to a prior known state after a failed move. |
| Cutover | Planned transition from source service to destination service. |
| Backup | Recoverable copy used for restoration; export is not automatically backup. |
| Restore | Recovering data or service from a backup. |
| Data integrity | Correctness and completeness of data through transfer. |
| Validation | Check actual results against defined expectations. |
| Ownership | Team accountability for migration and acceptance. |
| Compatibility test | Trial confirming the selected method across versions. |
| Migration limitation | Documented object or behavior not preserved by a method. |
| Transfer log | Record of operation results used to investigate failures. |
| Dry run | Limited trial used to expose assumptions before a larger move. |
| Migration inventory | List of projects, users, groups and required records before transfer. |

<!-- # Places to learn -->

## Places to learn

This curated list is incomplete; it is not a complete list of preparation resources.

- [PSE partner learning path](https://university.gitlab.com/learning-paths/gitlab-certified-professional-services-engineer-learning-path-c1b1) — The path includes the Migration Services component exam; **24–40 hours** is an aggregate program estimate and **2–3 hours** is the estimated exam-component time, not the duration of an open public course. Eligibility is restricted to GitLab staff and selected GitLab Certified Services Partners.
- [GitLab Certified Migration Services Engineer process](https://handbook.gitlab.com/handbook/customer-experience/professional-services-engineering/gitlab-certified-migration-services-engineer/) — Restricted, experiential certification route with supervised customer work and Congregate onboarding; it is not public self-study or a general course. Review with an eligible GitLab manager or partner representative. No reliable independent study duration is published.
- [Project export/import docs](https://docs.gitlab.com/user/project/settings/import_export/) — **about 30–60 minutes** to review the relevant constraints (library estimate; GitLab publishes no duration). This is not Congregate training.

**Review status:** review-required; partner-only audience. No partner access, migration, exam or lab was performed.
