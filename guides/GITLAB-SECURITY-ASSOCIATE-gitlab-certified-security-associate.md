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


**Scope and identity note.** The current issuer page uses “Certified Security Associate” in its heading and “Certified GitLab Security Essentials Associate” in the exam description. It publishes the following 11-domain weighted map and a non-exhaustive skill outline. Keep the issuer's wording visible when checking current registration.

## Official weighted domain map

The issuer publishes 50 multiple-choice/multiple-response questions, 75 minutes, online unproctored delivery, no formal prerequisites, and a 75% passing score. Feature availability varies by GitLab tier and version; learning material does not change the exam map.

| Official exam domain | Weight | Guide coverage |
|---|---:|---|
| SAST | 16% | [Static source analysis and triage](#objective-sast) |
| Security Policies | 12% | [Policy scope and execution](#objective-security-policies) |
| Container Scanning | 10% | [Image and layer coverage](#objective-container-scanning) |
| DAST | 10% | [Running-app and authenticated tests](#objective-dast) |
| Dependency Scanning | 10% | [Package and SBOM analysis](#objective-dependency-scanning) |
| Secret Detection | 10% | [Current and historical secret detection](#objective-secret-detection) |
| IaC Scanning | 8% | [Infrastructure definition checks](#objective-iac-scanning) |
| License Compliance | 8% | [License obligations and policy](#objective-license-compliance) |
| Merge Request Approval Policies | 8% | [Merge request approval gates](#objective-mr-approval) |
| DevSecOps Lifecycle | 4% | [Controls across the lifecycle](#objective-devsecops-lifecycle) |
| API Security Testing | 4% | [API fuzz testing](#objective-api-security) |

The table preserves each issuer domain and weight. Existing broader teaching sections group related controls; the mapped subsections below explain the specific scanner or governance distinctions.

## Defensive control coverage in CI/CD {#domain-1}

[Issuer topic: Defensive control coverage in CI/CD](https://university.gitlab.com/courses/gitlab-certified-security-associate)

### Published evidence

The official eleven-domain map separates SAST, container scanning, DAST, secret detection, IaC scanning, and API security testing. The issuer's broader skill list is non-exhaustive; check it with the weighted table above.

### Study model

**Official domain coverage:** SAST (16%), container scanning (10%), DAST (10%), secret detection (10%), IaC scanning (8%), and API Security Testing (4%) are separate weighted domains. SAST analyzes source; container scanning evaluates image contents; DAST tests a running target and may require authenticated setup; secret detection should account for current and historical commits; IaC scanning evaluates infrastructure definitions; API testing/fuzzing probes API behavior. Select each scan from the asset and risk, record coverage and limits, and do not sum unlike reports as if one scan replaced another.

Map controls to the risk and lifecycle stage: source-code analysis, dependency analysis, secret detection, container-image checks, and dynamic or runtime testing answer different questions. A result from one category does not cover the others. Plan which branches and pipeline events execute each scanner, where the report is retained, and who handles an actionable result. Scheduled scanning can find newly disclosed dependency risk in quiet repositories; merge-request scanning can surface newly introduced risk earlier. **VERIFY CURRENT** scanner availability by tier, version, and deployment. [Application security testing overview](https://docs.gitlab.com/user/application_security/).

### SAST: static source analysis and triage (16%) {#objective-sast}

Match the analyzer to the languages and source paths in scope, then review the generated report for location, rule, evidence, and severity. Suppress or dismiss a result only with a documented reason and reconsideration trigger. A passing SAST job does not prove that every language or generated source was inspected.

### Container scanning: image and layer coverage (10%) {#objective-container-scanning}

Check the built image at a recorded digest and identify the affected package and layer. A registry image scan complements source dependency checks because the final image can contain base-image packages absent from the application lockfile. Retain the image and pipeline reference used for the report.

### DAST: running-app and authenticated tests (10%) {#objective-dast}

DAST examines a running target, so URL scope, environment, seed data, and authentication profile affect what is covered. Use a controlled non-production target and narrowly scoped test credentials for authenticated scans. A completed scan of one profile does not cover routes or roles it could not reach.

### Secret Detection: current and historical commits (10%) {#objective-secret-detection}

Secret scanning can find credentials in current changes and, when configured, repository history. Treat a confirmed secret as exposed: revoke or rotate it first, then remove it and review logs or downstream use. Deleting a string from the newest file alone does not invalidate a credential in earlier commits.

### IaC Scanning: infrastructure definition checks (8%) {#objective-iac-scanning}

IaC scanning evaluates declared configuration such as Terraform, CloudFormation, or Kubernetes manifests against rules. Review the source file, rule, and intended deployment context; configuration scanners do not confirm what a running cloud account currently contains. Custom rules or specialized compliance claims need version-specific validation.

### API Security Testing: API fuzz testing (4%) {#objective-api-security}

API security tests need an API definition or target and exercise inputs beyond ordinary happy-path checks. Review the selected REST/GraphQL endpoints, profile, authentication, and attack vectors, and run tests against an approved isolated environment. Preserve endpoint coverage and failure evidence; a fuzz job that never reached a route is not a clean result.

### Apply and check

**Scenario:** A dependency scan is clean but the release image contains an old base image with known issues. Add and verify image scanning rather than treating dependency results as complete container coverage.

**Knowledge check:** Why is a successful scan in one category insufficient to claim complete security coverage?

**Reasoning:** Different scanners inspect different assets and threat classes. Record the exact coverage, event, branch, and limits of each result.

## Policy and approval governance {#domain-2}

[Issuer topic: Policy and approval governance](https://university.gitlab.com/courses/gitlab-certified-security-associate)

### Published evidence

The weighted exam map separates Security Policies (12%) and Merge Request Approval Policies (8%). The product syntax and feature entitlements can vary by tier and release.

### Study model

**Official domain coverage:** Security Policies is 12% and Merge Request Approval Policies is 8%. Policies govern which scans/jobs must run and how findings affect changes. Keep execution policy distinct from merge-request approval: one requires evidence/controls; the other determines review gates. Define group/project scope, required reports, approver roles, exception handling, and the result when evidence is absent. Some policy features require Ultimate; check the current tier and deployment before relying on them.

Security policies can enforce scan execution, merge-request approval, pipeline jobs, or vulnerability management. Scope a policy to the intended groups/projects and define the action when reports are missing or jobs are removed. An approval rule is governance over a change, not a technical fix for a vulnerability. Separate who must approve, what finding triggers the gate, how exceptions are recorded, and which pipeline evidence must exist. **VERIFY CURRENT:** GitLab documents policies and some approval policy capabilities as Ultimate-tier features; confirm the current plan and deployment before relying on them. [Security policies](https://docs.gitlab.com/user/application_security/policies/).

### Security Policies: policy scope and execution (12%) {#objective-security-policies}

Define the projects/groups in scope, which security jobs must execute, what evidence they must publish, and what the policy does if a job or report is missing. Compare policy configuration with the pipeline’s actual jobs and results. Keep enforcement behavior and product tier/version assumptions visible.

### Merge Request Approval Policies: approval gates (8%) {#objective-mr-approval}

Set approval conditions from findings and identify eligible approver roles. Test how the rule behaves for a new finding, an existing baseline finding, a dismissed item, and absent scan evidence. A required approval can govern a risky change; it cannot replace remediation or confirm the scanner’s coverage.

### Apply and check

**Scenario:** A merge request removes the job that produces a report used by an approval policy. Treat the missing evidence as a policy condition to investigate; do not assume the removed scan means no findings.

**Knowledge check:** Why can a policy require approval when scan evidence is absent?

**Reasoning:** The policy cannot safely compare or evaluate risk without the required report. Missing evidence is not a clean scan.

## Remediation tracking {#domain-3}

[Issuer topic: Remediation tracking](https://university.gitlab.com/courses/gitlab-certified-security-associate)

### Published evidence

Vulnerability handling and remediation appear in the issuer's broader skill description. This cross-cutting section supports scanner and policy decisions; it is not a twelfth weighted domain.

### Study model

Keep a finding linked to its location, scanner, affected dependency or code, severity, owner, and decision history. Triage separates actionable vulnerabilities from duplicates, false positives, and accepted risk; each disposition needs evidence and an accountable owner. A merge request that changes code is a proposed fix, not confirmation of remediation. Re-run the relevant scan, compare the affected branch and default-branch results, and check that the finding is resolved or no longer detected. If the issue is dismissed, preserve why and when it should be reconsidered. [GitLab vulnerability triage](https://docs.gitlab.com/user/application_security/triage/) and [vulnerability reports](https://docs.gitlab.com/user/application_security/vulnerability_report/).

### Apply and check

**Scenario:** A patch is merged but the vulnerability still appears. Check whether the scanner ran against the merged commit, the vulnerable package version changed, and the report is from the expected branch.

**Knowledge check:** What evidence should close a remediation task?

**Reasoning:** A completed change plus a relevant successful scan or other verification showing the vulnerability is resolved, with the branch and evidence recorded.

## Early security review {#domain-4}

[Issuer topic: Early security review](https://university.gitlab.com/courses/gitlab-certified-security-associate)

**Official domain coverage:** DevSecOps Lifecycle is 4%. Place security checks at useful points across planning, coding, review, build, release, and operation. Early checks give faster feedback, while release/runtime review still addresses deployed configuration and exposure. Record which control runs at each stage, who owns findings, and what result blocks or permits progression.

### Published evidence

DevSecOps Lifecycle is a separate 4% weighted domain. The broader issuer skill list also connects scanner use and remediation to lifecycle practice.

### Study model

Security feedback is more useful when it arrives while a change is small. Review trust boundaries, data sensitivity, authentication and authorization, secret handling, dependencies, and failure paths before a change reaches a release branch. Merge-request findings should be compared with the target branch so reviewers can distinguish introduced findings from existing baseline risk. Review the scanner's coverage and report status, then route a finding to an owner with an actionable next step. A scan is one input to design review, not proof that threat modeling is complete. [Application security testing](https://docs.gitlab.com/user/application_security/) describes development-stage findings and pipeline integration.

### DevSecOps Lifecycle: controls across stages (4%) {#objective-devsecops-lifecycle}

Connect planning, coding, merge review, build, release, and operations with feedback paths for security results. Put automated checks where they can inform a decision, keep an owner for each finding, and define when an issue is escalated or blocks progression. Early feedback shortens correction cycles, but does not replace release or runtime checks.

### Apply and check

**Scenario:** A new endpoint adds access to customer records. Pair automated findings with a review of authorization rules and data-flow changes; record what scanner coverage did and did not inspect.

**Knowledge check:** Why can a green security pipeline fail to settle a design-risk question?

**Reasoning:** Automated scanners cover defined patterns and artifacts. They may not evaluate business logic, intended access, or every deployment behavior.

## License compliance and dependency risk {#domain-5}

[Issuer topic: License compliance and dependency risk](https://university.gitlab.com/courses/gitlab-certified-security-associate)

### Published evidence

The official weighted map assigns Dependency Scanning 10% and License Compliance 8%. The broader skill list is non-exhaustive and does not define one universal approved-license policy.

### Study model

**Official domain coverage:** Dependency Scanning is 10% and License Compliance is 8%. Dependency analysis identifies known vulnerabilities in direct and transitive packages; license review evaluates obligations/restrictions, which are not vulnerability severity. A Software Bill of Materials records components but does not establish that they are safe or legally acceptable. Verify the scanner's supported package formats, lockfile and reachability assumptions, report provenance, policy exceptions, and current tier/version before making a disposition.

### Dependency Scanning: package and SBOM analysis (10%) {#objective-dependency-scanning}

Check supported ecosystems, manifest/lockfile evidence, direct and transitive paths, and whether the scanner covers the relevant branch or commit. Review the package/version and advisory before deciding severity or remediation. An SBOM helps identify components but does not itself prove that a package is vulnerable, reachable, or license-approved.

### License Compliance: obligations and policy (8%) {#objective-license-compliance}

Compare detected license identifiers with the organization’s approved, restricted, and unknown categories. Check the component path and distribution context with the responsible legal/compliance owner; scanner output is an input to that decision, not legal advice. Record exceptions, owner, expiry/review date, and the affected package/version.

Dependencies include direct and transitive packages, runtime and development components, and container layers. Security advisories and license obligations are distinct signals: a package can be vulnerable, license-restricted, both, or neither. Review a software bill of materials or dependency report with package identity, version, path, and evidence source. Define how policy treats unknown, conflicting, or prohibited licenses, and route exceptions through legal/security ownership. **VERIFY CURRENT:** dependency scanning and license policy availability, support, and tier. GitLab's dependency scanning page currently identifies a tier boundary; do not generalize availability from one deployment. [Dependency scanning](https://docs.gitlab.com/user/application_security/dependency_scanning/).

### Apply and check

**Scenario:** A transitive library has no vulnerability advisory but uses a license blocked by policy. Route it through the license decision path rather than marking it safe based only on security severity.

**Knowledge check:** Why should vulnerability severity not decide a license finding?

**Reasoning:** Severity describes security risk, while a license finding concerns usage and obligations. They require separate evidence and decision owners.

**Related item:** Secure software design begins before scanner output. CI findings are evidence to triage, not a substitute for threat analysis or a complete proof that an application is secure.

## Integrated practice

Use a disposable project and synthetic data only. Trace one change from source/configuration through the relevant pipeline or security review, preserve the commit and report context, and name what evidence would be missing if a job were skipped or failed. No GitLab instance or exam assessment was used for this paper exercise.

## Readiness checklist

- [ ] [SAST](#objective-sast) — explain language/coverage limits and justify a finding disposition.
- [ ] [Security Policies](#objective-security-policies) — identify policy scope, required evidence, and behavior for a missing report.
- [ ] [Container Scanning](#objective-container-scanning) — connect an image digest and layer finding to the affected package.
- [ ] [DAST](#objective-dast) — explain target, authentication, route coverage, and test-environment safeguards.
- [ ] [Dependency Scanning](#objective-dependency-scanning) — distinguish package evidence, advisory, SBOM, and reachability.
- [ ] [Secret Detection](#objective-secret-detection) — explain why confirmed credentials must be revoked/rotated, not merely deleted.
- [ ] [IaC Scanning](#objective-iac-scanning) — explain what configuration scanning says and what live-state questions remain.
- [ ] [License Compliance](#objective-license-compliance) — separate license obligations from vulnerability severity.
- [ ] [Merge Request Approval Policies](#objective-mr-approval) — trace finding, evidence, approver rule, and exception path.
- [ ] [DevSecOps Lifecycle](#objective-devsecops-lifecycle) — place controls and named ownership across lifecycle stages.
- [ ] [API Security Testing](#objective-api-security) — identify target/endpoint coverage and interpret fuzz-test gaps.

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
| [Issuer course listing](https://university.gitlab.com/courses/gitlab-certified-security-associate) | Current public weighted map and a non-exhaustive scanner/policy outline; course title and exam description use slightly different credential wording. | About 20–35 minutes to annotate the 11 domains and note any unfamiliar controls (library estimate) |
| [Introduction to Security Scanners](https://university.gitlab.com/courses/introduction-to-security-scanners) | Official self-paced course covering SAST, dependency, container, IaC, DAST, and API scanning. GitLab University registration required; the publisher assumes GitLab Fundamentals and CI/CD knowledge. | 56 minutes, including optional labs (publisher estimate); lab time varies. Course is not the full weighted exam path. |
| [Application security testing](https://docs.gitlab.com/user/application_security/) | Public GitLab Docs. Select controls relevant to your version and deployment. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Security policies](https://docs.gitlab.com/user/application_security/policies/) | Public GitLab Docs. Some policy types depend on GitLab tier. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Dependency scanning](https://docs.gitlab.com/user/application_security/dependency_scanning/) | Public GitLab Docs. Confirm current tier and scanning method. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
