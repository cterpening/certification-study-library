---
exam_code: GITLAB-FUNDAMENTALS
vendor_id: gitlab
official_blueprint: https://university.gitlab.com/courses/gitlab-certified-fundamentals-associate
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GitLab Certified Fundamentals Associate Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The issuer page publishes the task list and weighted outline below. Practice scenarios are original; they are not exam questions or predictions. GitLab’s page is authoritative for current exam scope and terms.

> **Related item:** Product, tier and role details explain how to practice a published task; they do not expand the exam scope.

**Scope and logistics:** The current public issuer page lists six domains and nine tasks. Its topic list is non-exhaustive. The page describes a 50-question, 75-minute, online unproctored exam with two attempts per registration and a 14-day access period. These delivery details can change; **VERIFY CURRENT** at registration. [Official exam page](https://university.gitlab.com/courses/gitlab-certified-fundamentals-associate).


> **About related items:** Supporting product context and learning material are distinguished from the issuer-published exam scope.

## Published objective map

| Domain | Weight | Public tasks represented |
|---|---:|---|
| Essential GitLab Functions | 28% | Explain GitLab’s purpose; create and submit merge requests; create, assign and manage issues; configure visibility and member permissions. |
| GitLab CI/CD Functions | 20% | Create a basic `.gitlab-ci.yml`, configure stages and jobs, and identify or resolve common pipeline failures. |
| GitLab Overview | 16% | Explain the platform and its role across collaborative software delivery. |
| GitLab Security Functions | 14% | Set up security scanning and interpret scan results/reports. |
| GitLab Agile Planning | 12% | Organize issues using labels, milestones and boards. |
| Package and Release Functions | 10% | The issuer publishes this weighted domain, but its captured nine-task list does not define a separate task for it. The non-exhaustive topic list names registries and release-related functions. |

Weights and task wording follow the issuer’s published outline. The weighted Package and Release domain is named by the issuer, but no separate package/release task appears in the captured task list. The non-exhaustive topic list names registries and release-related functions. The study section below is **Related item:** bounded product context, not an inferred task. Product-documentation detail does not expand the exam contract. [Issuer outline and topics](https://university.gitlab.com/courses/gitlab-certified-fundamentals-associate).

## Study guide

### Essential GitLab Functions — 28%

GitLab brings source control, review, issues, CI/CD and security workflows into a project workspace. A group can organize projects and membership; project visibility and role permissions control who can discover or change work. Confirm permission inheritance and current role capabilities in [GitLab permissions](https://docs.gitlab.com/user/permissions/) and [group documentation](https://docs.gitlab.com/user/group/).

For review, a branch holds a proposed change and a merge request presents it for discussion, checks and integration. A green pipeline is evidence that configured jobs passed; it does not prove the change is correct or adequately reviewed. [Merge request documentation](https://docs.gitlab.com/user/project/merge_requests/).

**Worked scenario:** A team wants contractors to report issues but not read source code. Separate the project’s visibility from each member’s role, check inherited group access, and test the planned role using a non-sensitive project. Record which pages/actions are visible before inviting anyone. Avoid assuming that a role name has identical effects across versions or offerings.

**Check:** Why can changing project visibility fail to protect a project if a broader group already grants access? The permission review must include inherited membership and the effective role, not only the project’s visibility selector.

### GitLab CI/CD Functions — 20%

A pipeline is a graph of jobs connected by stage order and explicit dependencies. `.gitlab-ci.yml` defines jobs and rules; runners execute eligible jobs. Start with one test job, then add build and review stages only when they have clear inputs and outputs. The [pipeline overview](https://docs.gitlab.com/ci/pipelines/), [YAML reference](https://docs.gitlab.com/ci/yaml/) and [debugging guide](https://docs.gitlab.com/ci/debugging/) describe current behavior.

**Worked scenario:** A test job is pending. First distinguish “never scheduled” from “started and failed.” For a pending job, inspect whether any online runner matches its tags, protected-ref settings and executor requirements. For a failed job, read the job log and validate the YAML and command separately. Do not rewrite the test script until evidence shows it ran.

**Check:** What does a pending job tell you that a failed job does not? A pending job has not begun execution, so runner eligibility/capacity is a first diagnostic branch.

### GitLab Overview — 16%

Map the workflow from repository and issue, through branch and merge request, to pipeline, artifact/package and release. Each object answers a different question: issue tracks work; merge request records a proposed code change; pipeline records automated jobs; artifact is output tied to a job; package/registry is a distribution location; release communicates a versioned delivery. Git and GitLab are related but distinct: Git is the version-control system, while GitLab adds hosted collaboration and delivery features. [GitLab user documentation](https://docs.gitlab.com/user/) and [Git topics](https://docs.gitlab.com/topics/git/).

**Check:** A team has a work request but no code yet. Which object tracks the request, and which object later supports code review? Use an issue first, then a merge request when there is a proposed repository change.

### GitLab Security Functions — 14%

Security scans produce evidence about specific classes of risk; scan coverage depends on scanner, project type, product tier, version and configuration. A missing report is not a clean result. Check that the scanner job ran, completed successfully and produced an accepted report before interpreting findings. The [application security overview](https://docs.gitlab.com/user/application_security/) and [vulnerability report guide](https://docs.gitlab.com/user/application_security/vulnerability_report/) describe the workflow; verify current plan availability.

**Worked scenario:** A pipeline has no dependency findings. Inspect whether the dependency scanner ran and completed, then confirm the report appears for the expected commit/branch. Record “scan unavailable” if the job did not run; do not write “zero vulnerabilities.”

### GitLab Agile Planning — 12%

Issues describe work; labels classify it; milestones group work toward a target; boards visualize issue state. Labels and board columns are workflow conventions and do not guarantee a team follows the process. Check project/group scope and permissions before interpreting a board. [Issues](https://docs.gitlab.com/user/project/issues/), [labels](https://docs.gitlab.com/user/project/labels/), [milestones](https://docs.gitlab.com/user/project/milestones/) and [issue boards](https://docs.gitlab.com/user/project/issue_board/) explain current product behavior.

**Worked scenario:** A board shows ten issues in “Doing.” Add an agreed scoped label, assign each issue, and define a milestone date; then compare the board to actual ownership and progress. A board column alone is not evidence that a change is under review or deployed.

### Related item: Package and Release Functions

A job artifact is commonly attached to a particular job and governed by its retention/access rules. A package or container image is published to a registry for later discovery and use. A release groups version information and notes around a delivery. Record an immutable digest or version where supported rather than relying on a mutable friendly tag. These distinctions explain the issuer’s weighted domain, but the captured task list does not expose a separate package/release task. See [packages](https://docs.gitlab.com/user/packages/), [container registry](https://docs.gitlab.com/user/packages/container_registry/) and [releases](https://docs.gitlab.com/user/project/releases/). Formats, retention and feature access vary; **VERIFY CURRENT**.

**Check:** Which record should you inspect to identify the exact output a deployment consumed: a pipeline artifact, release note, or the resolved package/image version? Trace the deployment to its recorded artifact/package identity, then use the release as human-readable context.

## Practice lab

In a disposable project, create one issue, branch and merge request; add a minimal test pipeline; and record the expected job state. Introduce a harmless syntax error, observe the configuration or job failure, repair it, and attach one generated artifact. If your account lacks a required tier or runner, complete the same trace on paper and label unexecuted steps. Never use production secrets. GitLab documents a [first pipeline tutorial](https://docs.gitlab.com/ci/quick_start/).

## Scenario checks and exam distinctions

### Follow one change through the lifecycle

An issue explains the desired outcome; a branch isolates implementation; a merge request exposes the proposed difference and review history; a pipeline verifies configured checks; a deployment updates a target environment. Keep these identifiers linked so a reviewer can move from the original requirement to the exact change. Follow GitLab's [first pipeline tutorial](https://docs.gitlab.com/ci/quick_start/) and [application security overview](https://docs.gitlab.com/user/application_security/) for the pipeline and scanner boundaries.

Imagine a team correcting a product-tax rounding error. Create an issue with an example and expected result, branch from the intended target, implement a test and fix, then open a merge request linked to the issue. Review the behavioral difference and pipeline result before merging. A secure release still needs the correct approval policy, target environment, and follow-up evidence; committing the code does not prove that production contains it. In this exercise no real financial or customer data is needed.

| Observable symptom | Interpret before acting |
|---|---|
| Commit exists but is not in shared repository | Confirm the local branch and whether it was pushed |
| Pipeline green but review incomplete | Automated test result is not human authorization |
| Scanner warns about vulnerable library | Inspect finding, affected component and remediation, not just status color |
| Feature works in branch but not in production | Trace merge, build, release and environment state as different milestones |

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. A developer has committed locally; the reviewer sees no branch on GitLab. What is missing?
2. Several commits are made for the same work item. Should each one necessarily become a separate issue and merge request?
3. A merge request cannot proceed because its required approval is outstanding despite passing tests. Which requirement is unmet?
4. A job remains pending and does not have execution output. What should the team inspect before rewriting the job script?
5. Which type of scanner primarily examines source code without running the application, and why would that not establish runtime security?
6. A team wants to organize a month of tasks and filter only security work on a board. Which planning concepts would help?
7. A bug is merged, but users still see the old behavior. Which evidence establishes whether the intended version reached them?

### Answer checkpoints

1. The local branch and commits need publishing to the authorized remote. A local commit is durable history on that local repository, not proof that another user can access it.
2. No. Organize issues around a coherent outcome and merge requests around reviewable change. Several commits can contribute to one reviewed change; keep traceability to the issue.
3. The human or policy authorization gate. Tests can show encoded checks passed but do not replace a required approval.
4. Runner availability, scope, tags and job/ref eligibility. Pending means execution has not begun; inspect scheduling first.
5. SAST analyzes source code statically. Running service behavior, configuration, missing dependencies and authorization flaws may require other forms of testing and review.
6. Use work items for actual tasks, milestones/iterations as appropriate for scheduling, labels for classification, and a board filtered by those labels. A view is not a separate copy of work.
7. Follow the merged commit to the built artifact, deployment event/environment, and a request against the running service. Merge alone is evidence of source integration, not runtime version.

### Distinctions to explain without notes

- Local commit versus remote push; source branch versus merge request.
- Pipeline result versus approval; static findings versus running-service behavior.
- Issue versus label versus milestone; merge versus release versus deployment.

## Readiness check

- Explain the role of groups, projects, issues, branches, merge requests, pipelines, artifacts and releases.
- Distinguish project visibility from effective member permissions, including inherited access.
- Classify a pipeline failure as configuration, scheduling, execution or output/report handling before proposing a fix.
- Explain why an absent security report cannot be read as a clean scan.
- Select labels, milestones and boards to represent work while recognizing that the tools do not prove progress.
- Check current tier/version support for scanners, planning features, registries and release behavior.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Group](#essential-gitlab-functions-28) | Container for projects and shared membership; access may inherit. |
| [Project](#essential-gitlab-functions-28) | Repository and collaboration workspace with project settings. |
| [Project visibility](#essential-gitlab-functions-28) | Discoverability setting; it is separate from the effective member role. |
| [Member role](#essential-gitlab-functions-28) | Permission set assigned directly or inherited from a group. |
| [Least privilege](#essential-gitlab-functions-28) | Grant only the access needed for the person’s task. |
| [Git](#gitlab-overview-16) | Version-control system used to track repository changes. |
| [Branch](#essential-gitlab-functions-28) | Named line of work for isolated changes. |
| [Merge request](#essential-gitlab-functions-28) | Review and integration record for a proposed change. |
| [Issue](#gitlab-agile-planning-12) | Work item used to record and track a request or task. |
| [Label](#gitlab-agile-planning-12) | Classification applied to issues or other work items. |
| [Scoped label](#gitlab-agile-planning-12) | Label convention limiting one value per scope, such as `priority::high`. |
| [Milestone](#gitlab-agile-planning-12) | Time-bounded grouping of work. |
| [Issue board](#gitlab-agile-planning-12) | Visual view of work items grouped into workflow lists. |
| [Board column](#gitlab-agile-planning-12) | List that displays issues matching a board configuration. |
| [DevSecOps](#gitlab-overview-16) | Integrated development, security and operations practices across delivery. |
| [Pipeline](#gitlab-cicd-functions-20) | Automated workflow made of jobs and execution rules. |
| [Job](#gitlab-cicd-functions-20) | A unit of pipeline work executed by a runner. |
| [Stage](#gitlab-cicd-functions-20) | Pipeline grouping/order for jobs. |
| [Runner](#gitlab-cicd-functions-20) | Agent that executes eligible jobs. |
| [Runner tag](#gitlab-cicd-functions-20) | Scheduling label a job and runner use to match. |
| [`.gitlab-ci.yml`](#gitlab-cicd-functions-20) | YAML file that defines pipeline jobs and behavior. |
| [Pipeline rule](#gitlab-cicd-functions-20) | Condition controlling whether a job or pipeline is included. |
| [Pending job](#gitlab-cicd-functions-20) | Job that has not started, often due to eligibility or capacity. |
| [Failed job](#gitlab-cicd-functions-20) | Job that started but ended unsuccessfully. |
| [Artifact](#related-item-package-and-release-functions) | Output associated with a job/pipeline and its retention rules. |
| [Cache](#gitlab-cicd-functions-20) | Reusable data intended to speed repeated jobs, not prove build identity. |
| [Package registry](#related-item-package-and-release-functions) | Repository for versioned packages. |
| [Container registry](#related-item-package-and-release-functions) | Registry that stores container images. |
| [Image digest](#related-item-package-and-release-functions) | Content-addressed identifier useful for tracing the deployed image. |
| [Release](#related-item-package-and-release-functions) | Version-oriented delivery record with related notes/assets. |
| [Security scanner](#gitlab-security-functions-14) | Tool that checks a defined risk class in supported projects. |
| [Security report](#gitlab-security-functions-14) | Structured scan output consumed by GitLab workflows. |
| [Vulnerability finding](#gitlab-security-functions-14) | Reported potential weakness requiring triage. |
| [Scan coverage](#gitlab-security-functions-14) | What a completed scanner actually examined. |
| [Unsuccessful scan](#gitlab-security-functions-14) | Scan not completed or report missing; not evidence of zero findings. |
| [Tier limitation](#gitlab-security-functions-14) | Feature availability that depends on current product plan. |
| [Effective permission](#essential-gitlab-functions-28) | Result after direct and inherited access rules are considered. |

## Places to learn

This curated list is a starting point, not a complete list or a requirement to consume every resource. Time ranges marked as library estimates are planning aids, not vendor durations.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam page](https://university.gitlab.com/courses/gitlab-certified-fundamentals-associate) | Exam task list and weighted outline; registration terms can change. | About 30–45 minutes to annotate scope (library estimate). |
| [GitLab Fundamentals self-paced route](https://university.gitlab.com/pages/getting-started) | Free/self-paced path; account and lab access may be required. Not the exam blueprint. | About 20–30 minutes to review route (library estimate). |
| [First pipeline tutorial](https://docs.gitlab.com/ci/quick_start/) | First-party documentation; hands-on needs a suitable project and runner. | About 45–75 minutes for reading plus a disposable pipeline (library estimate). |
| [GitLab application security overview](https://docs.gitlab.com/user/application_security/) | First-party docs; scanners and reports vary by plan/version/project. | About 30–60 minutes to map scan types and evidence (library estimate). |

**Scope gap:** The public topics list is non-exhaustive, and product feature availability varies by plan, offering and version. No GitLab exam, paid course or live lab was accessed.

