---
exam_code: GITLAB-CICD-ASSOCIATE
vendor_id: gitlab
official_blueprint: https://university.gitlab.com/courses/gitlab-certified-cicd-associate
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# GitLab Certified CI/CD Associate Study Guide

> **Independent AI-assisted resource — Published draft.** All practice is original. GitLab University is authoritative for award identity, current exam availability, assessment details, and scope.

> **About related items:** Callouts with the `Related item:` prefix provide context beyond the published objective map. They do not add an exam objective.


## Official weighted domain map

The current issuer page lists seven weighted domains and a non-exhaustive topic outline. Each row links to the study section that teaches that area; some broad existing sections support more than one domain.

| Official exam domain | Weight | Guide coverage |
|---|---:|---|
| YAML Configuration | 22% | [YAML, variables, artifacts and caches](#domain-1) |
| Pipeline Development | 18% | [Failure diagnosis and performance](#domain-5) and YAML examples above |
| CI/CD Fundamentals | 18% | [YAML, variables, artifacts and caches](#domain-1) and runner workflow below |
| Troubleshooting and Optimization | 14% | [Failure diagnosis and performance](#domain-5) |
| Container and Package Management | 12% | [Container and package registries](#domain-3) |
| Security Integration | 8% | [Security reporting in pipelines](#domain-4) |
| Runner Configuration | 8% | [Runner management and executors](#domain-2) |

**Issuer page:** [GitLab Certified CI/CD Associate](https://university.gitlab.com/courses/gitlab-certified-cicd-associate). It currently states 50 multiple-choice/multiple-response items, 75 minutes, online unproctored delivery, no formal prerequisites, and a 75% passing score. Verify current purchase/access terms before scheduling.

## YAML Configuration {#domain-1}

[Issuer topic: YAML, variables, artifacts and caches](https://university.gitlab.com/courses/gitlab-certified-cicd-associate)

### Published evidence

The official weighted map assigns YAML Configuration 22%. The issuer’s non-exhaustive topic list names variables, artifacts, caches, syntax, and related configuration controls.

### Study model

**Official domain coverage:** YAML Configuration (22%) includes syntax, variables, artifacts, and cache strategy. CI/CD Fundamentals (18%) covers the purpose and lifecycle role of continuous integration and delivery; Pipeline Development (18%) is a distinct domain covering how jobs and dependencies turn configuration into a working pipeline.

Model a pipeline as configured jobs connected by stage and dependency rules. Read variables as inputs whose scope and precedence matter; use protected or masked settings for secrets and avoid printing sensitive values. A cache speeds reuse of dependencies; an artifact carries output to later jobs or people. Choose deliberately: a stale cache is not a verified build output, and an artifact is not automatically a durable release store. The current YAML reference describes `artifacts`, `cache`, `needs`, and variables. **VERIFY CURRENT:** exact syntax, defaults, and supported keys can change with the GitLab version. [CI/CD YAML syntax reference](https://docs.gitlab.com/ci/yaml/).

### Apply and check

**Scenario:** A test job needs a compiled file from build, while a later pipeline can reuse package downloads. Pass the build output as an artifact and use a separately keyed cache for dependencies.

**Knowledge check:** Why should a cache not be used as proof of a particular build output?

**Reasoning:** A cache is a reuse optimization and can contain data from a prior run. Use job artifacts or a versioned registry/package to identify the output produced by the current pipeline.

## Runner Configuration {#domain-2}

[Issuer topic: Runner management and executors](https://university.gitlab.com/courses/gitlab-certified-cicd-associate)

### Published evidence

Runner Configuration is a separate 8% domain. The issuer’s non-exhaustive skills mention runner installation, management, and executors; use current Runner documentation to verify version-specific setup.

### Study model

A runner is an execution agent that must match a job's tags, runner type, status, capacity, and required capabilities. A job waiting for a runner is different from a job that started and failed. Executors determine the job environment. A shell executor runs commands on the host; container or Kubernetes executors isolate work differently and add configuration dependencies. A container is not automatically a security boundary when it is privileged or shares a host resource. **VERIFY CURRENT** executor behavior, runner registration, and available hosted capacity in the deployed GitLab and Runner versions. [Runner scheduling overview](https://docs.gitlab.com/ci/runners/).

### Apply and check

**Scenario:** A job stays pending after a pipeline is created. Compare its tags and protected-ref requirements with registered runners, then check runner status/capacity before rewriting the script.

**Knowledge check:** What evidence distinguishes a scheduling problem from a script failure?

**Reasoning:** A pending job has not started executing. Inspect matching runner tags, eligibility, status, capacity, and job log state before troubleshooting commands.

## Container and Package Management {#domain-3}

[Issuer topic: Container and package registries](https://university.gitlab.com/courses/gitlab-certified-cicd-associate)

### Published evidence

Container and Package Management is a separate 12% domain. The public skills name GitLab’s integrated container and package registries; exact supported formats and entitlements depend on the current GitLab version and tier.

### Study model

A container registry stores container images; a package registry stores versioned language packages. A pipeline artifact is generally tied to a job or pipeline, while a registry/package is meant to be found and reused beyond that one job. Use a unique image reference for each build and record the commit or digest used by deployment. Tags are names, and their mutability depends on registry behavior; do not treat a friendly tag as immutable evidence. Authenticate with a limited job identity and review cross-project allowlists. **VERIFY CURRENT** registry enablement, retention, and plan features. [GitLab's container registry guide](https://docs.gitlab.com/user/packages/container_registry/).

### Apply and check

**Scenario:** A deploy job pulls `latest` and the image differs from the one tested yesterday. Compare the image digest and pipeline provenance, then deploy an explicitly recorded image reference.

**Knowledge check:** How does a package or image registry differ from a job artifact?

**Reasoning:** A registry/package is a versioned distribution location for outputs consumed beyond one pipeline; a job artifact is associated with a specific job and its retention/access rules.

## Security Integration {#domain-4}

[Issuer topic: Security reporting in pipelines](https://university.gitlab.com/courses/gitlab-certified-cicd-associate)

### Published evidence

Security Integration is an 8% domain. The current issuer topic list includes security scanning implementation and vulnerability-report interpretation; available scanners vary by plan/version.

### Study model

Separate scan execution from report publication and result ingestion. A job can create a report artifact, but the report view may depend on a valid schema, supported scanner, completed job, and the product's current availability. A clean dashboard is not evidence that every required scan ran. Check the pipeline graph, scanner job status, report artifact, target branch, and coverage type. GitLab documents that security reports are uploaded but findings from those report types are only ingested when the producing job succeeds. **VERIFY CURRENT** scan availability by tier and deployment. [CI/CD artifacts report types](https://docs.gitlab.com/ci/yaml/artifacts_reports/).

### Apply and check

**Scenario:** A security report is missing after a scanner job failed. Record the scan as unavailable, not as zero findings, and inspect the failed producer and report artifact.

**Knowledge check:** What does a missing security report mean?

**Reasoning:** It may mean the scanner did not run, failed, produced an invalid/missing artifact, or its findings were not ingested. It does not prove the project has no findings.

## Troubleshooting and Optimization {#domain-5}

[Issuer topic: Failure diagnosis and performance](https://university.gitlab.com/courses/gitlab-certified-cicd-associate)

### Published evidence

The official exam map assigns this area 14%. Its listed subjects include diagnosis and performance practices for reliable pipelines.

### Study model

**Pipeline Development (18%)** is a separate objective area. Build the pipeline from stages and jobs, express prerequisites with dependency edges, and use DAG structure to let independent work run in parallel. Evaluate reusable includes/components and parent-child pipelines when they reduce duplication without hiding required security checks. Use rules to make event/ref-specific behavior explicit. These concepts should be understood alongside, but not collapsed into, YAML syntax.

Classify a pipeline issue by phase: configuration rejected, job excluded by rules, job pending without a matching runner, command started and failed, artifact transfer failed, or dependency graph blocked. Each phase has different evidence. Use explicit job dependencies when the pipeline is a directed acyclic graph; independent work can run in parallel when prerequisites allow. Rules are evaluated before jobs execute, so output produced by a job cannot retroactively decide earlier job inclusion. Compare push and merge-request events when a pipeline appears twice. For performance, inspect critical-path jobs, runner wait time, repeated downloads, cache hit behavior, and oversized artifact transfer. [Pipeline architecture](https://docs.gitlab.com/ci/pipelines/pipeline_architectures/) and [job rules](https://docs.gitlab.com/ci/jobs/job_rules/).

### Apply and check

**Scenario:** A pipeline became slower after a test was added. Compare runner queue time, job runtime, dependency edges, repeated setup, and artifact transfers before removing a quality gate.

**Knowledge check:** Why is a pipeline with a successful final job not necessarily a complete pipeline?

**Reasoning:** The final job may have optional dependencies or skipped scans. Inspect all required jobs, rules, artifacts, and the exact pipeline event before concluding the intended checks ran.

**Related item:** Software supply-chain security is adjacent to pipeline construction. A green build can still omit a required scan or produce an artifact that cannot be traced to its inputs.

## Integrated practice

Use a disposable project and synthetic data only. Trace one change from source/configuration through the relevant pipeline or security review, preserve the commit and report context, and name what evidence would be missing if a job were skipped or failed. No GitLab instance or exam assessment was used for this paper exercise.

## Scenario checks and exam distinctions

### Predict the pipeline before executing it

Read a pipeline as three separate models: rules decide which jobs exist, stage/dependency relationships decide when eligible jobs can run, and the runner executes a selected job in its environment. A dependency download failure in a running job is different from a job that was never created or that remains pending. The [YAML reference](https://docs.gitlab.com/ci/yaml/) and [runner documentation](https://docs.gitlab.com/ci/runners/) explain these layers.

For a service that takes 90 seconds to compile, 40 seconds to test, and 20 seconds to scan, first draw the job graph. If test and scan independently require the compile artifact, parallel execution after compilation yields a theoretical 130-second critical path, rather than 150 seconds when serialized. Runner capacity, artifact transfer and startup overhead can erase that gain. Measure elapsed time and queue delay separately before optimizing. Publish the verified image to the [container registry](https://docs.gitlab.com/user/packages/container_registry/); record its digest so a later environment receives identical content.

| Failure | First diagnostic |
|---|---|
| No job in graph | Check evaluated workflow and job rules, pipeline source, and included YAML |
| Pending job | Match runner scope, tags, protected-ref eligibility, health and capacity |
| Compile succeeds but test lacks output | Inspect artifact paths/expiry and dependency selection; a cache is not a guaranteed handoff |
| Deployment uses wrong build | Compare commit, build artifact identity, registry digest and selected environment |

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. A merge request has no test job, although tests run on the default branch. What category of configuration should you inspect first?
2. A job requires two runner tags; the available runner has only one. Why does increasing concurrent jobs not fix it?
3. A job caches downloaded packages but needs a build output from another job. Which GitLab mechanism should intentionally transfer that output?
4. Compile takes 90 seconds, QA takes 40, and scan takes 20. QA and scan depend on compile, but not on each other. What is the ideal critical path and what could lengthen it?
5. A production deploy rebuilds the same commit after staging approval. What release property has been lost?
6. An uploaded scanner report lists a finding, yet the pipeline is green. Does that establish the artifact is safe?
7. A merge-request job from untrusted code needs a production secret that was available in default-branch builds. How should you approach this?

### Answer checkpoints

1. Inspect rule evaluation and the pipeline source (including any workflow rules) before diagnosing a runner or a failing test. The job must exist before it can be scheduled.
2. The runner is not an eligible match for all the required tags. Correct the job's requirements or supply the intended eligible runner; concurrency affects throughput only after eligibility.
3. Declare the compiled output as an artifact and configure its consumption through the downstream job dependency. Cache misses must be tolerated; cache contents are an optimization.
4. 90 + max(40, 20) = 130 seconds before overhead. Limited runners, startup, downloads, or contention can lengthen execution; measure actual time instead of guaranteeing that speedup.
5. Identity of the tested output. Rebuilding can introduce different dependencies or environment effects. Promote the originally tested digest, re-test any new build, and maintain the release trace.
6. No. Inspect configured scan behavior, report contents and policy gates. A successful job means its configured exit conditions passed; it is not proof that all vulnerability classes were covered or remediated.
7. Do not expose production credentials to untrusted code. Review ref/environment protections, scoped variables, permission and runner trust; restructure testing around synthetic or least-privilege inputs and isolate production deploys.

### Distinctions to explain without notes

- Rules versus dependency graph versus runner eligibility; queue delay versus job execution.
- Artifact handoff versus cache acceleration; image tag versus digest.
- Scanner evidence versus enforcement; green pipeline versus independently verified runtime readiness.

## Readiness checklist

- [ ] [YAML Configuration (22%)](#domain-1) — distinguish variable, artifact, and cache behavior and identify safe variable scope.
- [ ] [Pipeline Development (18%)](#domain-5) — trace stages/jobs/dependencies and explain when parallel or child pipelines are appropriate.
- [ ] [CI/CD Fundamentals (18%)](#domain-1) — explain the lifecycle purpose and evidence boundary of a pipeline.
- [ ] [Troubleshooting and Optimization (14%)](#domain-5) — identify the failed phase and use evidence before changing configuration.
- [ ] [Container and Package Management (12%)](#domain-3) — trace a versioned artifact from build to registry and deployment.
- [ ] [Security Integration (8%)](#domain-4) — distinguish scan execution, report publication, and finding ingestion.
- [ ] [Runner Configuration (8%)](#domain-2) — diagnose runner matching, tags, status, capacity, and executor boundaries.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Pipeline configuration](#domain-1) | YAML file describing jobs and their relationships. |
| [Job](#domain-1) | Unit of pipeline work executed by a runner. |
| [Stage](#domain-1) | Named grouping that commonly orders jobs. |
| [DAG](#domain-1) | Directed dependency graph that can let independent jobs run concurrently. |
| [Variable](#domain-1) | Value supplied to pipeline or job configuration. |
| [Variable precedence](#domain-1) | Rule determining which duplicate variable value takes effect. |
| [Protected variable](#domain-1) | Variable restricted to protected contexts. |
| [Masked variable](#domain-1) | Variable hidden from standard job-log output when masking applies. |
| [Cache](#domain-1) | Reusable data intended to reduce repeated work. |
| [Cache key](#domain-1) | Name or expression selecting a cache entry. |
| [Artifact](#domain-1) | Output persisted from a particular job or pipeline. |
| [Report artifact](#domain-1) | Structured artifact consumed by GitLab reporting features. |
| [Dependency](#domain-1) | Prerequisite relationship between jobs. |
| [`needs`](#domain-1) | Keyword used to express job dependencies and artifact selection. |
| [Pipeline event](#domain-1) | Event such as push, schedule, or merge request that creates a pipeline. |
| [Runner](#domain-2) | Agent that receives and executes eligible jobs. |
| [Runner tag](#domain-2) | Label used in job-to-runner matching. |
| [Runner registration](#domain-2) | Association that makes a runner available to a GitLab instance or scope. |
| [Runner capacity](#domain-2) | Available concurrency/resources for executing jobs. |
| [Hosted runner](#domain-2) | Runner operated by GitLab's hosting service. |
| [Self-managed runner](#domain-2) | Runner operated by the GitLab customer. |
| [Executor](#domain-2) | Runner execution environment, such as shell, Docker, or Kubernetes. |
| [Shell executor](#domain-2) | Executor that runs commands through a shell on the runner host. |
| [Docker executor](#domain-2) | Executor that runs a job in a Docker container. |
| [Protected runner](#domain-2) | Runner limited to eligible protected refs/settings. |
| [Container image](#domain-3) | Packaged filesystem and metadata used to start a container. |
| [Container registry](#domain-3) | Repository for storing and distributing container images. |
| [Package registry](#domain-3) | Repository for versioned software packages. |
| [Image tag](#domain-3) | Human-readable label that can point to an image reference. |
| [Digest](#domain-3) | Content-addressed image identifier useful for traceability. |
| [Job token](#domain-3) | Short-lived credential used by a job for permitted operations. |
| [Registry visibility](#domain-3) | Rules controlling who can view or access registry content. |
| [Artifact retention](#domain-3) | Rules controlling how long job outputs remain available. |
| [Security scan](#domain-4) | Automated check for a defined security issue category. |
| [Scanner report](#domain-4) | Structured output from a security job. |
| [Report ingestion](#domain-4) | Processing that makes findings available in GitLab views. |
| [Missing evidence](#domain-4) | Unavailable scan/report result that must not be treated as zero findings. |
| [Runner wait time](#domain-5) | Time a job waits for an eligible runner. |
| [Pipeline critical path](#domain-5) | Longest dependency path controlling pipeline completion time. |
| [Rules](#domain-5) | Configuration determining whether jobs or pipelines are included. |
| [Pipeline lint](#domain-5) | Configuration validation before execution. |
| [Job log](#domain-5) | Execution output used to diagnose a started job. |
| [Cache hit](#domain-5) | Reuse of an available cache entry. |
| [Failure phase](#domain-5) | Stage such as configuration, scheduling, execution, or artifact transfer. |

**Curated starting point.** This learning list is not a complete list and is not a requirement to consume every resource. Use public GitLab Docs for product behavior and the issuer page for award details.

## Places to learn

| Resource | Access | Estimated time |
|---|---|---:|
| [Issuer course listing](https://university.gitlab.com/courses/gitlab-certified-cicd-associate) | Current public weighted exam map and exam terms; registration and assessment remain separate from course access. | About 20–35 minutes to annotate scope (library estimate) |
| [GitLab CI Fundamentals Learning Path](https://university.gitlab.com/learning-paths/gitlab-ci-fundamentals-e4le) | Official self-paced path; GitLab University registration/access may be required. Five current modules cover CI, runners, reusable pipelines, complex pipelines, and registries. | 185 minutes publisher-listed for those modules (60 + 18 + 45 + 31 + 31); add notes and hands-on setup time. |
| [GitLab CI/CD YAML syntax reference](https://docs.gitlab.com/ci/yaml/) | Public GitLab Docs. Select the sections matching variables, artifacts, and caches. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [GitLab runners](https://docs.gitlab.com/ci/runners/) | Public GitLab Docs. Use an authorized disposable runner only for hands-on work. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [GitLab container registry](https://docs.gitlab.com/user/packages/container_registry/) | Public GitLab Docs. Authentication and visibility depend on project settings. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
