---
exam_code: GITLAB-SECURITY-ASSOCIATE
vendor_id: gitlab
official_blueprint: https://university.gitlab.com/courses/gitlab-certified-security-associate
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# GitLab Certified Security Associate Study Guide

> **Independent AI-assisted resource — Published draft.** All practice is original. GitLab University is authoritative for award identity, current exam availability, assessment details, and scope.

> **About related items:** Callouts with the `Related item:` prefix provide context beyond the published objective map. They do not add an exam objective.


**Scope evidence limitation.** The issuer's course page returned a JavaScript shell in the captured check. The indexed issuer text uses both “GitLab Certified Security Associate” and “Security Essentials Associate”; the display name in this draft is provisional until direct issuer evidence resolves that conflict. The topic list below comes from dated indexed issuer text; direct current exam objectives, weights, and complete blueprint were not available. Topic detail in this guide is product-learning context, not a claim about undisclosed exam items.

## Published topic map

| Indexed issuer topic | Detailed outline |
|---|---|
| [Defensive control coverage in CI/CD](#domain-1) | Topic title found; detailed IDs, weights, and full objectives not exposed in the saved issuer text. |
| [Policy and approval governance](#domain-2) | Topic title found; detailed IDs, weights, and full objectives not exposed in the saved issuer text. |
| [Remediation tracking](#domain-3) | Topic title found; detailed IDs, weights, and full objectives not exposed in the saved issuer text. |
| [Early security review](#domain-4) | Topic title found; detailed IDs, weights, and full objectives not exposed in the saved issuer text. |
| [License compliance and dependency risk](#domain-5) | Topic title found; detailed IDs, weights, and full objectives not exposed in the saved issuer text. |

**Issuer page:** [GitLab Certified Security Associate course listing](https://university.gitlab.com/courses/gitlab-certified-security-associate). **VERIFY CURRENT** award name, active booking, prerequisites, assessment format, and current threshold with GitLab. Dated indexed issuer text reported 50 questions, 75 minutes, and two attempts within 14 days, while legacy text conflicts on a passing threshold. Those details remain unconfirmed.

## Defensive control coverage in CI/CD {#domain-1}

[Issuer topic: Defensive control coverage in CI/CD](https://university.gitlab.com/courses/gitlab-certified-security-associate)

### Published evidence

The indexed issuer summary names defensive control coverage in CI/CD. It gives no full list of required scanner types or detailed objective IDs.

### Study model

Map controls to the risk and lifecycle stage: source-code analysis, dependency analysis, secret detection, container-image checks, and dynamic or runtime testing answer different questions. A result from one category does not cover the others. Plan which branches and pipeline events execute each scanner, where the report is retained, and who handles an actionable result. Scheduled scanning can find newly disclosed dependency risk in quiet repositories; merge-request scanning can surface newly introduced risk earlier. **VERIFY CURRENT** scanner availability by tier, version, and deployment. [Application security testing overview](https://docs.gitlab.com/user/application_security/).

### Apply and check

**Scenario:** A dependency scan is clean but the release image contains an old base image with known issues. Add and verify image scanning rather than treating dependency results as complete container coverage.

**Knowledge check:** Why is a successful scan in one category insufficient to claim complete security coverage?

**Reasoning:** Different scanners inspect different assets and threat classes. Record the exact coverage, event, branch, and limits of each result.

## Policy and approval governance {#domain-2}

[Issuer topic: Policy and approval governance](https://university.gitlab.com/courses/gitlab-certified-security-associate)

### Published evidence

The indexed issuer summary names policy and approval governance. It does not expose exact policy syntax or current feature entitlement.

### Study model

Security policies can enforce scan execution, merge-request approval, pipeline jobs, or vulnerability management. Scope a policy to the intended groups/projects and define the action when reports are missing or jobs are removed. An approval rule is governance over a change, not a technical fix for a vulnerability. Separate who must approve, what finding triggers the gate, how exceptions are recorded, and which pipeline evidence must exist. **VERIFY CURRENT:** GitLab documents policies and some approval policy capabilities as Ultimate-tier features; confirm the current plan and deployment before relying on them. [Security policies](https://docs.gitlab.com/user/application_security/policies/).

### Apply and check

**Scenario:** A merge request removes the job that produces a report used by an approval policy. Treat the missing evidence as a policy condition to investigate; do not assume the removed scan means no findings.

**Knowledge check:** Why can a policy require approval when scan evidence is absent?

**Reasoning:** The policy cannot safely compare or evaluate risk without the required report. Missing evidence is not a clean scan.

## Remediation tracking {#domain-3}

[Issuer topic: Remediation tracking](https://university.gitlab.com/courses/gitlab-certified-security-associate)

### Published evidence

The indexed issuer summary names remediation tracking. It does not publish detailed status-transition criteria.

### Study model

Keep a finding linked to its location, scanner, affected dependency or code, severity, owner, and decision history. Triage separates actionable vulnerabilities from duplicates, false positives, and accepted risk; each disposition needs evidence and an accountable owner. A merge request that changes code is a proposed fix, not confirmation of remediation. Re-run the relevant scan, compare the affected branch and default-branch results, and check that the finding is resolved or no longer detected. If the issue is dismissed, preserve why and when it should be reconsidered. [GitLab vulnerability triage](https://docs.gitlab.com/user/application_security/triage/) and [vulnerability reports](https://docs.gitlab.com/user/application_security/vulnerability_report/).

### Apply and check

**Scenario:** A patch is merged but the vulnerability still appears. Check whether the scanner ran against the merged commit, the vulnerable package version changed, and the report is from the expected branch.

**Knowledge check:** What evidence should close a remediation task?

**Reasoning:** A completed change plus a relevant successful scan or other verification showing the vulnerability is resolved, with the branch and evidence recorded.

## Early security review {#domain-4}

[Issuer topic: Early security review](https://university.gitlab.com/courses/gitlab-certified-security-associate)

### Published evidence

The indexed issuer summary names early security review. It does not publish a complete design-review rubric.

### Study model

Security feedback is more useful when it arrives while a change is small. Review trust boundaries, data sensitivity, authentication and authorization, secret handling, dependencies, and failure paths before a change reaches a release branch. Merge-request findings should be compared with the target branch so reviewers can distinguish introduced findings from existing baseline risk. Review the scanner's coverage and report status, then route a finding to an owner with an actionable next step. A scan is one input to design review, not proof that threat modeling is complete. [Application security testing](https://docs.gitlab.com/user/application_security/) describes development-stage findings and pipeline integration.

### Apply and check

**Scenario:** A new endpoint adds access to customer records. Pair automated findings with a review of authorization rules and data-flow changes; record what scanner coverage did and did not inspect.

**Knowledge check:** Why can a green security pipeline fail to settle a design-risk question?

**Reasoning:** Automated scanners cover defined patterns and artifacts. They may not evaluate business logic, intended access, or every deployment behavior.

## License compliance and dependency risk {#domain-5}

[Issuer topic: License compliance and dependency risk](https://university.gitlab.com/courses/gitlab-certified-security-associate)

### Published evidence

The indexed issuer summary names license compliance and dependency risk. No complete license matrix or approved-policy list was present.

### Study model

Dependencies include direct and transitive packages, runtime and development components, and container layers. Security advisories and license obligations are distinct signals: a package can be vulnerable, license-restricted, both, or neither. Review a software bill of materials or dependency report with package identity, version, path, and evidence source. Define how policy treats unknown, conflicting, or prohibited licenses, and route exceptions through legal/security ownership. **VERIFY CURRENT:** dependency scanning and license policy availability, support, and tier. GitLab's dependency scanning page currently identifies a tier boundary; do not generalize availability from one deployment. [Dependency scanning](https://docs.gitlab.com/user/application_security/dependency_scanning/).

### Apply and check

**Scenario:** A transitive library has no vulnerability advisory but uses a license blocked by policy. Route it through the license decision path rather than marking it safe based only on security severity.

**Knowledge check:** Why should vulnerability severity not decide a license finding?

**Reasoning:** Severity describes security risk, while a license finding concerns usage and obligations. They require separate evidence and decision owners.

**Related item:** Secure software design begins before scanner output. CI findings are evidence to triage, not a substitute for threat analysis or a complete proof that an application is secure.

## Integrated practice

Use a disposable project and synthetic data only. Trace one change from source/configuration through the relevant pipeline or security review, preserve the commit and report context, and name what evidence would be missing if a job were skipped or failed. No GitLab instance or exam assessment was used for this paper exercise.

## Readiness checklist

- [ ] [Defensive control coverage in CI/CD](#domain-1) — explain one correct configuration choice, one failure mode, and one evidence limit.
- [ ] [Policy and approval governance](#domain-2) — explain one correct configuration choice, one failure mode, and one evidence limit.
- [ ] [Remediation tracking](#domain-3) — explain one correct configuration choice, one failure mode, and one evidence limit.
- [ ] [Early security review](#domain-4) — explain one correct configuration choice, one failure mode, and one evidence limit.
- [ ] [License compliance and dependency risk](#domain-5) — explain one correct configuration choice, one failure mode, and one evidence limit.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [SAST](#domain-1) | Static application security testing of source code. |
| [DAST](#domain-1) | Dynamic application security testing against a running application. |
| [Dependency scan](#domain-1) | Check of package dependencies for known risk. |
| [Secret detection](#domain-1) | Search for exposed credentials or secret-like values. |
| [Container scan](#domain-1) | Check of container images for identified risk. |
| [IaC scan](#domain-1) | Check of infrastructure-as-code configuration. |
| [Coverage map](#domain-1) | Record of which assets and risks a control actually inspects. |
| [Security finding](#domain-1) | Scanner or review result requiring triage. |
| [Baseline](#domain-1) | Reference result used to identify new or existing findings. |
| [Scan execution policy](#domain-2) | Policy that enforces scans to run. |
| [Merge request approval policy](#domain-2) | Policy that sets approval requirements for a merge request. |
| [Pipeline execution policy](#domain-2) | Policy that enforces pipeline jobs or behavior. |
| [Policy scope](#domain-2) | Projects/groups to which a policy applies. |
| [Approval gate](#domain-2) | Condition that requires review before integration. |
| [Exception](#domain-2) | Documented deviation from a normal policy decision. |
| [Required report](#domain-2) | Artifact evidence a policy expects for evaluation. |
| [Triage](#domain-3) | Assessment and disposition of a finding. |
| [Needs triage](#domain-3) | Finding awaiting an accountable decision. |
| [False positive](#domain-3) | Finding judged not to describe a real issue, with evidence. |
| [Accepted risk](#domain-3) | Documented decision to retain a known risk. |
| [Remediation](#domain-3) | Change that addresses a confirmed risk. |
| [Default branch](#domain-3) | Project branch treated as the primary integrated state. |
| [Finding status](#domain-3) | Current disposition of a vulnerability record. |
| [Evidence trail](#domain-3) | Links connecting finding, decision, change, and verification. |
| [Shift left](#domain-4) | Move useful security checks earlier in development. |
| [Merge request pipeline](#domain-4) | Pipeline associated with a proposed code change. |
| [Business logic](#domain-4) | Application behavior and rules specific to its use case. |
| [Threat model](#domain-4) | Structured analysis of assets, actors, trust boundaries, and threats. |
| [Target branch](#domain-4) | Branch receiving a proposed merge request. |
| [New finding](#domain-4) | Finding introduced in a change relative to the selected baseline. |
| [Direct dependency](#domain-5) | Package explicitly declared by a project. |
| [Transitive dependency](#domain-5) | Package included through another dependency. |
| [SBOM](#domain-5) | Software bill of materials listing components. |
| [License policy](#domain-5) | Rule for evaluating licenses and approval requirements. |
| [License obligation](#domain-5) | Requirement arising from use or distribution of a component. |
| [Dependency path](#domain-5) | Chain connecting a project to an included package. |
| [Advisory](#domain-5) | Published notice of known security risk in a component. |
| [Vulnerability severity](#domain-5) | Security risk rating, separate from license status. |
| [Exception owner](#domain-5) | Person accountable for reviewing a policy exception. |
| [Scanner coverage](#domain-5) | Asset types, branches, and risks included by a scan. |
| [Report provenance](#domain-5) | Scanner, job, commit, and branch that produced a report. |

**Curated starting point.** This learning list is not a complete list and is not a requirement to consume every resource. Use public GitLab Docs for product behavior and the issuer page for award details.

## Places to learn

| Resource | Access | Estimated time |
|---|---|---:|
| [Issuer course listing](https://university.gitlab.com/courses/gitlab-certified-security-associate) | Public issuer page; direct listing rendered a JavaScript shell in this check. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Application security testing](https://docs.gitlab.com/user/application_security/) | Public GitLab Docs. Select controls relevant to your version and deployment. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Security policies](https://docs.gitlab.com/user/application_security/policies/) | Public GitLab Docs. Some policy types depend on GitLab tier. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Dependency scanning](https://docs.gitlab.com/user/application_security/dependency_scanning/) | Public GitLab Docs. Confirm current tier and scanning method. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
