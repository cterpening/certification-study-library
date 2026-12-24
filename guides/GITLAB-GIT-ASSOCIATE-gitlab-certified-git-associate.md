---
exam_code: GITLAB-GIT-ASSOCIATE
vendor_id: gitlab
official_blueprint: https://university.gitlab.com/pages/certifications
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# GitLab Certified Git Associate — public skill companion

> **Independent AI-assisted resource — limited public-scope companion.** GitLab currently names this credential and publishes a broad skill summary, but the exact standalone exam route and contract were not verified. Do not use this page as booking evidence or a complete blueprint.

## Current public scope check (2026-12-23)

GitLab describes foundational Git and GitLab skills: explain GitLab’s purpose, use basic local and remote branching/merging, and apply GitLab in a DevOps lifecycle. The issuer has conflicting “start with Git Associate” versus “start with Fundamentals” recommendations on two overview routes. The exact exam code, format, score, duration and current registration path remain unknown. [Current certification listing](https://university.gitlab.com/pages/certifications)

> **About related items:** These Git and GitLab concepts support the public skill summary; they do not confirm a hidden exam task list.

## A basic repository workflow

A change usually starts from a known repository state. Clone or open the repository, inspect its status, and create a branch for one focused change. Branches provide separate lines of work; commits record snapshots with messages. The remote repository is a shared copy hosted by GitLab. The commands below are familiar Git operations, while a merge request is a GitLab collaboration record used for review and discussion. [GitLab Docs: Use Git](https://docs.gitlab.com/topics/git/) · [First commit tutorial](https://docs.gitlab.com/tutorials/make_first_git_commit/)

For a disposable practice repository, a learner should be able to explain this sequence: inspect the current branch and working tree; create a feature branch; edit one file; review the diff; stage only intended changes; commit; push the branch; open a merge request; respond to review; and merge only after required checks and approval. A successful push proves the remote accepted the commit; it does not prove that the change was reviewed or safe to merge.

### Git and GitLab responsibilities

| Action | Main responsibility | Evidence to inspect |
|---|---|---|
| Create and switch branches | Git | Current branch and branch history |
| Compare local changes | Git | Working-tree status and diff |
| Commit a snapshot | Git | Commit message and changed paths |
| Share a branch | Git plus configured remote | Push result and remote branch |
| Review and discuss a change | GitLab merge request | Diff, comments, approvals and checks |
| Merge the change | Git operation under GitLab policy | Target branch, merge result and pipeline state |

The exact permissions and merge rules are project-configured. Check the project’s current settings instead of assuming every contributor can approve or merge. [GitLab repository documentation](https://docs.gitlab.com/user/project/repository/)

## Original practice scenario

A fictional team is updating a deployment script. Ask the learner to create a separate branch, change one line, identify the expected diff, commit with a specific message, push it, and explain what reviewers should inspect in a merge request. Have the learner produce a branch name, a short diff, a commit message, a push result, a merge-request link, and a written decision for a failing pipeline. Then decide whether to fix the change, retry a job, or block merge. State the evidence that justifies the choice. This is original Git/GitLab practice, not an issuer exam item.

## Readiness checks

1. What is the difference between a commit and a merge request?
2. Why inspect status and diff before staging?
3. What does a successful push establish, and what does it not establish?
4. Which review and merge behaviors depend on project settings?
5. Can this page confirm the standalone exam’s current availability or contract?

**Answer check:** A commit records repository history; a merge request supports GitLab review and collaboration. Status and diff show what will be staged. Push confirms remote transfer, not approval or quality. Project permissions and rules vary. Exam availability and contract are not verified.

## Key terms and phrases

| Term | Meaning |
|---|---|
| Git | Distributed version control system used to record and exchange repository history. |
| GitLab | Collaboration platform that hosts repositories and project workflows. |
| Version control | Tracking changes over time so work can be compared and recovered. |
| Distributed repository | A local repository with its own history that can exchange changes with remotes. |
| Repository | Files and version history for a project. |
| Working tree | Checked-out files where local edits are made. |
| Clone | Create a local copy of a remote repository. |
| Remote | A named location for exchanging repository data. |
| Origin | A conventional name often used for the default remote. |
| Default branch | The project branch used as the normal starting or integration branch. |
| Feature branch | A branch used to isolate one change or task. |
| Branch | A movable name pointing to a line of repository history. |
| Branch switch | Changing which branch is checked out in the working tree. |
| Stage | Select changes for the next commit. |
| Index | Git’s staging area between working tree and commit. |
| Commit | A recorded snapshot with parent history and message. |
| Commit message | Short explanation attached to a commit. |
| Diff | A comparison showing changed lines or files. |
| Uncommitted change | A working-tree or staged edit not yet recorded in a commit. |
| Merge | Combine changes from one line of history into another. |
| Fast-forward | Advance a branch pointer when no divergent history must be combined. |
| Merge conflict | Overlapping changes that require an explicit resolution. |
| Push | Send local commits to a remote repository. |
| Fetch | Retrieve remote refs and objects without integrating them into the current branch. |
| Pull | Fetch remote changes and integrate them according to configuration. |
| Upstream branch | Remote branch associated with a local branch for exchange operations. |
| Merge request | GitLab record for proposing and reviewing changes before integration. |
| Source branch | Branch containing proposed changes in a merge request. |
| Target branch | Branch into which the proposed changes would be merged. |
| Review | Inspection and discussion of proposed changes. |
| Approval | A review decision that may be required by project rules. |
| Pipeline | Automated jobs associated with a commit or merge request. |
| Job | One unit of work executed by a pipeline. |
| Artifact | Output retained or passed between pipeline jobs. |
| CI/CD | Automation for building, testing and delivering changes. |
| Protected branch | Branch governed by restrictions on push, approval or merge. |
| DevOps lifecycle | The connected planning, development, verification, delivery and operations work around software. |
| Repository history | The sequence of commits and relationships that record project changes. |


<!-- # Places to learn -->

## Places to learn

This curated list is incomplete; it is not a complete list of preparation resources.

- [GitLab certifications and Git Associate overview](https://university.gitlab.com/pages/certifications) — current public issuer catalog still lists Git Associate and recommends it as a first credential, but this pass found no current standalone exam product page or dedicated course listing. Current purchasability is unverified. Allow about 15–25 minutes to inspect the current route and compare it with account-visible registration (library estimate).
- [GitLab Docs: Use Git](https://docs.gitlab.com/topics/git/) — current product learning; **about 30–60 minutes** to review the basic operations sections (library estimate; GitLab publishes no duration).
- [GitLab Docs: make your first commit](https://docs.gitlab.com/tutorials/make_first_git_commit/) — **about 20–40 minutes** to work through (library estimate); requires local Git and GitLab access.
- [GitLab Fundamentals course](https://university.gitlab.com/courses/gitlab-with-git-fundamentals) — adjacent foundation only. Its Git Fundamentals module covers concepts, commands, local workflow and practice, but the public description does not establish a dedicated, current Git Associate course or full objective match. No reliable total course duration was exposed; verify current self-paced availability and access.

**Review status:** review-required. No exam registration, purchase, GitLab project or lab was accessed.
