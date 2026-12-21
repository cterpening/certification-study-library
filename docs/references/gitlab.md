# GitLab Certified Fundamentals Associate

**GitLab** · Library lookup key **GITLAB-FUNDAMENTALS** · December 20, 2026

> **Independent AI-assisted reference** · Public evidence checked, human review pending. **VERIFY CURRENT** access, eligibility and exam version with the issuer. Official terms take precedence.

[Compare GitLab certifications and partner exams](https://cterpening.github.io/certification-study-library/exams/gitlab/#catalog) · [Partner journey](../learning-journeys/README.md#outside-microsoft)

## Access and scope

Online and unproctored. The published exam window is 14 days from registration.

Trace an issue through a merge request, review and a basic CI/CD pipeline.

## Practice scenario

Sketch a pipeline with a failing test. Explain which change should remain unmerged, then identify the evidence required before approval.

Related study for comparison — [GH-200 · GitHub Actions](../../guides/GH-200-github-actions.md). This is optional background. The practice scenario is independent of the issuer’s assessment.

## What to recheck

The direct listing offers Certified GitLab Fundamentals Associate. The general catalog recommends GitLab Certified Git Associate and omits this listing. Confirm the intended award and registration window directly before paying.

**Evidence confidence** · High for the rendered official exam description. Direct automated reads may return a page shell. This reference covers selected topics only. No enrollment or lab was performed.

## Official sources

- [Credential listing or guide · university.gitlab.com](<https://university.gitlab.com/courses/gitlab-certified-fundamentals-associate>)
- [Program and registration information · university.gitlab.com](<https://university.gitlab.com/pages/ubs-certifications>)

## Independent practice

Use a disposable training environment and synthetic data. These examples are study suggestions. A public weighted outline could not be verified.

### Planning work

Issues describe desired behavior and acceptance evidence. Labels classify work, milestones track delivery commitments and boards show progress. Break a feature into independently reviewable issues and identify which item blocks release.

Trace one acceptance criterion to its issue, linked change and verification evidence. A milestone shows every issue closed but the workflow still fails. What did closure miss?

**Check your answer** — Issue status records a decision. Validate the integrated outcome and reopen or create a tracked gap for unmet criteria. [Supporting material](https://docs.gitlab.com/user/get_started/get_started_planning_work/)

### Version control

Commits identify revisions while branches move as new work is added. A merge request compares proposed changes with a target. Use a focused source branch and review the exact revision intended for integration.

Compare the tested commit ID with the current branch head and list changed files. A reviewer tested a change yesterday but another commit arrived today. Is the previous result sufficient?

**Check your answer** — The prior result describes an earlier revision. Evaluate the new diff and rerun affected checks before accepting it. [Supporting material](https://docs.gitlab.com/user/project/merge_requests/)

### Merge review

Review discussions document decisions on specific changes. A remaining issue may be blocking or separately tracked. Resolve threads only when evidence addresses the concern or an agreed follow-up records ownership.

Map each blocking concern to a corrective diff, a test or a justified disposition. All threads are marked resolved but a required behavior is untested. What evidence is missing?

**Check your answer** — Discussion status does not demonstrate a behavior. Require the missing verification and confirm that it covers the current change. [Supporting material](https://docs.gitlab.com/user/project/merge_requests/)

### Pipeline scope

A merge request pipeline can validate the source branch without testing the combined result with the current target branch. Choose an appropriate integration check when a target branch changes, and inspect which test and security jobs actually ran.

Compare revisions and inputs for the source-only pipeline and a combined-result test. A source pipeline succeeds but the integrated change breaks a shared interface. Why?

**Check your answer** — Source-only execution omitted the conflicting target change. Validate the combined revision and examine required job outcomes before merging. [Supporting material](https://docs.gitlab.com/ci/pipelines/merge_request_pipelines/)

### Suggested reading

- [GitLab tutorial — Create and run your first CI/CD pipeline](https://docs.gitlab.com/ci/quick_start/) — Trace a pipeline definition through jobs, stages and runner assignment. Compare a job waiting for a runner with a job that started and failed. Public vendor documentation. Use an authorized sandbox for hands-on work. About 30–50 minutes for reading and a paper exercise (library estimate). Check runner availability and compute quotas before running examples.

- [GitLab tutorial — Review a merge request](https://docs.gitlab.com/tutorials/reviews/) — Use a fictional change to distinguish an unresolved discussion from a failed pipeline. Explain what evidence each reviewer should request. Public vendor documentation. Use an authorized sandbox for hands-on work. About 25–40 minutes for reading and a paper exercise (library estimate). Approval and merge checks depend on project settings and tier.
