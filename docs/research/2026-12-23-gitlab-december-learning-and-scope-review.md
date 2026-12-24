# GitLab December certification learning and scope review

Checked December 23, 2026. Scope: the eight December entries in packet batches `gitlab-17` and `gitlab-18`. Sources were public issuer course/certification pages, GitLab University learning paths and GitLab Handbook. No paid class, partner-restricted learning content, exam, or live product lab was accessed.

## Learning routes found

All eight entries have a useful official route, but route type and access differ:

| Exam code | Finding and bounded use |
|---|---|
| `GITLAB-AGILE-PORTFOLIO` | The official [Agile Portfolio Management path](https://university.gitlab.com/learning-paths/agile-portfolio-management) has required lessons on Plan, organization structure, and work tracking. Their listed runtimes are 15, 52, and 62 minutes (129 minutes combined). Sign-in/access may apply. Use the exam page for the weighted map. |
| `GITLAB-CICD-ASSOCIATE` | The current [GitLab CI Fundamentals path](https://university.gitlab.com/learning-paths/gitlab-ci-fundamentals-e4le) has five listed modules at 60, 18, 45, 31, and 31 minutes (185 minutes total), covering CI, runners, reuse, complex pipelines, and registries. Registration may be needed. |
| `GITLAB-DUO-AGENT-PLATFORM` | Official [Introduction](https://university.gitlab.com/courses/introduction-to-gitlab-duo-agent-platform) and [Building Custom Agents](https://university.gitlab.com/courses/building-custom-agents) courses list 35 and 22 minutes on their course pages. The newer catalog and developer path list the Introduction at 49 minutes; preserve the 35/49-minute conflict. These courses do not supply the gated detailed exam rubric. |
| `GITLAB-FUNDAMENTALS` | [Get Started with GitLab](https://university.gitlab.com/pages/getting-started) and the official Fundamentals route cover the full platform lifecycle. No stable total runtime was visible. Exam is separate and paid. |
| `GITLAB-GIT-ASSOCIATE` | GitLab’s [certification catalog](https://university.gitlab.com/pages/certifications) still lists Git Associate and recommends it as a first credential, but no current standalone exam purchase page or exact course was verified. The [GitLab Fundamentals course](https://university.gitlab.com/courses/gitlab-with-git-fundamentals) has adjacent Git basics; do not claim that it covers every Git Associate topic or that it replaces the exam. Availability remains unverified. |
| `GITLAB-IMPLEMENTATION-SERVICES` | The [Certified Professional Services Engineer path](https://university.gitlab.com/learning-paths/gitlab-certified-professional-services-engineer-learning-path-c1b1) includes the Implementation Services assessment and is restricted to Authorized GitLab Partners. Its 24–40 hour estimate covers the whole multi-component path; 2–3 hours is listed for hands-on exam components, not a standalone course duration. |
| `GITLAB-MIGRATION-SERVICES` | The PSE path plus the [Migration Services Engineer process](https://handbook.gitlab.com/handbook/customer-experience/professional-services-engineering/gitlab-certified-migration-services-engineer/) describe a restricted, experiential route for GitLab staff and selected partners: Congregate onboarding, migration shadowing, and supervised engagement. [Migrating from GitLab to GitLab](https://university.gitlab.com/courses/migrating-from-gitlab-to-gitlab) is only partial public background, not the service certification. |
| `GITLAB-SECURITY-ASSOCIATE` | [Introduction to Security Scanners](https://university.gitlab.com/courses/introduction-to-security-scanners) is 56 minutes including optional labs; it assumes GitLab Fundamentals and CI/CD knowledge. It covers SAST, dependency, container, IaC, DAST, and API scanning. Supplement with the full weighted exam map, policy topics, and first-party docs. GitLab’s 4-hour exam-page instructor session and its 1-day public ILT listing differ; the optional paid ILT is not used as a stable time estimate here. |

No compelling current O’Reilly route mapped to these exact credentials. Pluralsight candidates were stale (GitLab 15) or too narrow to recommend as full exam preparation.

## Current exam scope evidence

The direct [CI/CD Associate page](https://university.gitlab.com/courses/gitlab-certified-cicd-associate) now exposes seven weighted domains: YAML Configuration 22%; Pipeline Development 18%; CI/CD Fundamentals 18%; Troubleshooting and Optimization 14%; Container and Package Management 12%; Security Integration 8%; and Runner Configuration 8%. It lists a 50-item, 75-minute online unproctored exam and 75% passing score. The guide map links each domain and has distinct pipeline-development and fundamentals coverage. A manual objective snapshot replaces the older five-topic indexed text; the exact former bytes are preserved in `data/objective-snapshots/archive/`.

The direct [Security Associate page](https://university.gitlab.com/courses/gitlab-certified-security-associate) exposes 11 domains: SAST 16%; Security Policies 12%; Container Scanning 10%; DAST 10%; Dependency Scanning 10%; Secret Detection 10%; IaC Scanning 8%; License Compliance 8%; Merge Request Approval Policies 8%; DevSecOps Lifecycle 4%; and API Security Testing 4%. The page’s heading and body use slightly different credential display wording. The guide preserves that naming difference and now has a separate weight, unique map link, skill subsection, and readiness check for each domain. Its public topic description includes authenticated DAST, SBOMs, API fuzzing, scanner/policy configuration, and vulnerability handling. The prior broad five-topic snapshot is archived; the replacement is a manual transcription/paraphrase, not an automated capture.

GitLab University pages commonly render dynamic content, but the current indexed and public course text provided full objective weights for these two assessments. Older catalog/handbook text contains conflicting generic exam-format statements; current course-specific exam pages take precedence for these two exams. Prices, access windows, appointment details, product tier/version availability, and booking remain volatile.

## Research limits and unresolved evidence

- A separate technical product-documentation research subtask could not complete. The coordinator used direct GitLab documentation links already cited in the guides and bounded the added claims to the directly visible issuer map and current course descriptions. This batch has no independent technical subagent review.
- Git Associate current purchasability and whether GitLab intends it to remain active are unresolved. No retirement notice or explicit replacement statement was found.
- Duo Agent Platform Associate’s detailed rubric, weights, format, and private course mapping remain unavailable in reviewed public pages. The existing guide remains limited and does not infer exam domains from product courses.
- Implementation/Migration private exam rubrics and candidate-specific registration remain inaccessible. Restricted routes are labeled as such; course/path access does not constitute independent proof of assessment readiness.
- Course page text was inspected; course interiors, hands-on labs and assessment items were not. No human guide review is claimed. A fresh-context guide review is required after the edits.
- The scoped automated source-health check ran at the end of December 23 local time; the machine writes its ISO timestamps in UTC, so `checked_at` appears as early December 24. This time-zone boundary is not a later research pass.

## Fresh-context review and validation

The first independent guide review matched the eight original guide hashes and identified a moderate issue: the Security map listed all 11 weights but pointed several domains only to five broad sections. The coordinator repaired this with a unique map target, visible skill subsection, and readiness check for every weighted Security domain. CI/CD keeps its seven exact weighted domains and distinct Pipeline Development/CI/CD Fundamentals coverage.

A second fresh-context read-only review verified all eight post-repair guide hashes and passed with notes. It found the Security mapping issue resolved and the resource-access/time caveats consistent with the research record. The reviewer did not perform live product, course, exam, or lab checks. It also noted the technical research subtask did not complete. Both limitations remain explicit; the guides retain their existing review state.

Validation after these edits: `python scripts/validate_repository.py` passed; `python scripts/prepare_site.py` generated 759 guide pages across 765 credentials; `python -m mkdocs build --strict --config-file .site-build/mkdocs.yml` passed; and `python scripts/validate_site.py` passed. The explicit-lab-anchor fix in `scripts/prepare_site.py` was triggered by a broken jump discovered in the first generated-site validation and verified in the final pass.

## Primary sources

- [GitLab CI/CD Associate](https://university.gitlab.com/courses/gitlab-certified-cicd-associate)
- [GitLab Security Associate](https://university.gitlab.com/courses/gitlab-certified-security-associate)
- [GitLab certifications](https://university.gitlab.com/pages/certifications)
- [GitLab University support](https://university.gitlab.com/support)
- GitLab University course/path links in the table above
- [GitLab migration certification process](https://handbook.gitlab.com/handbook/customer-experience/professional-services-engineering/gitlab-certified-migration-services-engineer/)
