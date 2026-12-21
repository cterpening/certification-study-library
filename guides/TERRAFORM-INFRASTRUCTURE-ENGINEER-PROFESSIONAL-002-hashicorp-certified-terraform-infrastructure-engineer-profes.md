---
exam_code: TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002
vendor_id: hashicorp
official_blueprint: https://developer.hashicorp.com/certifications/terraform-infrastructure-engineer-professional
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002 HashiCorp Certified: Terraform Infrastructure Engineer Professional (002) Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002 outline](https://developer.hashicorp.com/certifications/terraform-infrastructure-engineer-professional) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

**Preparation** — Production experience is necessary. HashiCorp strongly recommends Terraform Associate or equivalent experience.

**VERIFY CURRENT.** English, online proctored multiple choice, 90 minutes. The guide covers Terraform 1.15. Confirm current runtime and registration. This is separate from the lab-based advanced assessment. [Official TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002 outline](https://developer.hashicorp.com/certifications/terraform-infrastructure-engineer-professional)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. The weights below come from the [Official TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002 outline](https://developer.hashicorp.com/certifications/terraform-infrastructure-engineer-professional). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Scalable Terraform Configuration Design](#domain-1) | — | 8 |
| [Terraform State and Backend Operations](#domain-2) | — | 5 |
| [Infrastructure Lifecycle and Operations](#domain-3) | — | 9 |
| [CI/CD and Automation Workflows](#domain-4) | — | 4 |
| [Terraform Security and Governance](#domain-5) | — | 5 |
| [Advanced Module Usage and Registry Practices](#domain-6) | — | 4 |
| [HCP Terraform / Enterprise Operations](#domain-7) | — | 5 |

## Scalable Terraform Configuration Design {#domain-1}

[Official TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002 outline](https://developer.hashicorp.com/certifications/terraform-infrastructure-engineer-professional)

### 1a · Requirements as tests {#practice-1}

A requirement becomes useful when a reviewer can verify the planned resource properties. Turn a two-zone availability requirement into distinct placement constraints. [Validate Terraform configuration with custom conditions](https://developer.hashicorp.com/terraform/language/validate)

**Try it** — Compare planned zone identifiers.

### 1b · Predictable inputs {#practice-2}

Typed inputs and validation reject unsuitable configuration before expensive changes. Constrain environment names and require explicit choices for sensitive settings. [Terraform type constraints](https://developer.hashicorp.com/terraform/language/expressions/type-constraints)

**Try it** — Test an invalid but well-formed string.

### 1c · Value tracing {#practice-3}

Root inputs feed expressions and child module arguments. Outputs expose chosen results. Trace one non-sensitive value from assignment through locals to its consuming resource. [Terraform input variables](https://developer.hashicorp.com/terraform/language/values/variables)

**Try it** — Write the value beside each expression in the chain.

### 1d · Stable instance keys {#practice-4}

Each for_each key identifies a separate resource instance. Choose a stable business identifier instead of a changeable display name. [Refactor Terraform state](https://developer.hashicorp.com/terraform/language/state/refactor)

**Try it** — Compare old and new instance addresses.

### 1e · Expression evaluation {#practice-5}

Functions operate on values with particular types. A collection transformation can change both type and cardinality. Evaluate nested expressions from the inside outward. [Terraform functions](https://developer.hashicorp.com/terraform/language/functions)

**Try it** — Evaluate length(toset(["east","east","west"])).

### 1f · Conditional composition {#practice-6}

An expression can derive a map of enabled components before resources are instantiated. Filter entries using configuration-known keys and validate optional fields. [Terraform resource blocks](https://developer.hashicorp.com/terraform/language/resources)

**Try it** — Separate logical names from generated IDs.

### 1g · Provider selection {#practice-7}

A provider source identifies the implementation. Configurations supply connection settings and aliases distinguish instances. Pass the intended configuration explicitly into a child module with declared requirements. [Providers within modules](https://developer.hashicorp.com/terraform/language/modules/develop/providers)

**Try it** — Trace the child provider name to its caller mapping.

### 1h · AI-assisted configuration review {#practice-8}

A Terraform Model Context Protocol server can supply context to an AI coding agent. Generated configuration remains a proposal. Limit available tools and review suggested arguments against the pinned provider documentation. [Terraform validate command](https://developer.hashicorp.com/terraform/cli/commands/validate)

**Try it** — Compare the suggestion with the installed schema using a disposable example.

## Terraform State and Backend Operations {#domain-2}

[Official TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002 outline](https://developer.hashicorp.com/certifications/terraform-infrastructure-engineer-professional)

### 2a · Remote state boundaries {#practice-9}

A backend determines where state lives. A consumer reading remote outputs depends on the producer’s state location and access controls. Prefer a narrow published interface where readers should not access a state snapshot. [Remote state data source](https://developer.hashicorp.com/terraform/language/state/remote-state-data)

**Try it** — Compare backend permissions with required data.

### 2b · Drift reconciliation {#practice-10}

Drift is a difference between observed infrastructure and recorded expectations. Determine whether an external change was approved before adopting or reversing it. [Terraform state](https://developer.hashicorp.com/terraform/language/state)

**Try it** — Compare the actual size, reviewed configuration and recorded value.

### 2c · Upgrade dependencies {#practice-11}

A root configuration depends on child constraints, installed providers and state compatibility. Map version ranges and state consumers before choosing the order of upgrades. [Terraform provider requirements](https://developer.hashicorp.com/terraform/language/providers/requirements)

**Try it** — Intersect both version ranges on paper.

### 2d · Version rollout {#practice-12}

Changing the Terraform executable and changing provider selections are separate release decisions. Pilot one runtime change with a protected state copy and unchanged dependencies. [Terraform state](https://developer.hashicorp.com/terraform/language/state)

**Try it** — Compare runner versions, constraints and the last state writer.

### 2e · Read-only inspection {#practice-13}

State maps Terraform addresses to managed objects and can contain sensitive attributes. Inspect only the metadata needed to identify ownership. [Terraform state](https://developer.hashicorp.com/terraform/language/state)

**Try it** — Confirm backend, workspace, module path and instance key.

## Infrastructure Lifecycle and Operations {#domain-3}

[Official TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002 outline](https://developer.hashicorp.com/certifications/terraform-infrastructure-engineer-professional)

### 3a · Project boundaries {#practice-14}

Independently changing components can use separate root configurations and state with explicit contracts. Split by ownership, change frequency and acceptable failure impact. [Terraform remote state](https://developer.hashicorp.com/terraform/language/state/remote)

**Try it** — Draw which teams write each state and consume its outputs.

### 3b · Plan review {#practice-15}

A plan proposes a transition from observed resources to declared configuration. Review actions, unknown values and replacement causes before approval. [Terraform plan command reference](https://developer.hashicorp.com/terraform/cli/commands/plan)

**Try it** — Compare source revision, state version, variables and provider lock file.

### 3c · Apply and verification {#practice-16}

An apply performs individual operations and can stop after earlier actions have succeeded. Serialize changes and verify effective state after execution. [Terraform core workflow](https://developer.hashicorp.com/terraform/intro/core-workflow)

**Try it** — Identify completed actions and inspect a fresh plan.

### 3d · Adopting existing objects {#practice-17}

Import associates an existing remote object with a managed resource address. Define the target address and confirm provider-specific identity before adopting. [Terraform import blocks](https://developer.hashicorp.com/terraform/language/import)

**Try it** — Compare imported attributes against declared arguments.

### 3e · Lifecycle trade-offs {#practice-18}

Replacement order determines whether old and new resources must coexist. Check naming constraints and temporary capacity before choosing create-before-destroy. [Terraform lifecycle meta-argument](https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle)

**Try it** — Model a period with both resources present.

### 3f · Environment isolation {#practice-19}

Different environments may share modules without sharing state, credentials or approval paths. Use distinct execution boundaries when access requirements differ. [HCP Terraform workspaces](https://developer.hashicorp.com/terraform/cloud-docs/workspaces)

**Try it** — Compare target account and state identity against the approved environment.

### 3g · Deployment diagnosis {#practice-20}

Initialization, validation, planning and remote execution fail for different reasons. Identify the first failing phase and retain sanitized diagnostics. [Terraform validate command](https://developer.hashicorp.com/terraform/cli/commands/validate)

**Try it** — Compare local validation with the effective runtime principal.

### 3h · Published interfaces {#practice-21}

Inputs specify caller intent, data sources read existing information and outputs publish selected results. Choose an explicit output for a dependency owned by another project. [Terraform data sources](https://developer.hashicorp.com/terraform/language/data-sources)

**Try it** — Compare identifiers and expected cardinality.

### 3i · Version selection {#practice-22}

Constraints define admissible versions. The dependency lock file records selected provider versions and checksums. Review provider upgrades separately from module version changes. [Terraform dependency lock file](https://developer.hashicorp.com/terraform/language/files/dependency-lock)

**Try it** — Inspect the module source and version constraint.

## CI/CD and Automation Workflows {#domain-4}

[Official TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002 outline](https://developer.hashicorp.com/certifications/terraform-infrastructure-engineer-professional)

### 4a · Pipeline gates {#practice-23}

A pipeline separates configuration checks, plan review, authorized execution and verification. Bind approval to a revision and protect plan storage. [HCP Terraform runs](https://developer.hashicorp.com/terraform/cloud-docs/run)

**Try it** — Compare approved and queued revision IDs.

### 4b · Deployment sequencing {#practice-24}

Staging changes limits how many consumers experience an unproven release. Canary one environment before promoting a shared module change. [Terraform core workflow](https://developer.hashicorp.com/terraform/intro/core-workflow)

**Try it** — Compare provider versions, quotas and environment overrides.

### 4c · Dynamic identities {#practice-25}

Short-lived provider credentials tie a run to a configured identity and trust relationship. Map teams, projects, workspaces and provider aliases to explicitly authorized roles. [Dynamic provider credentials in HCP Terraform](https://developer.hashicorp.com/terraform/cloud-docs/dynamic-provider-credentials)

**Try it** — Trace each alias to its credential configuration and target account.

### 4d · Variable precedence {#practice-26}

Terraform automatically reads conventional variable files and ordered auto.tfvars files. Other named files require explicit selection in a local CLI workflow. Document every source of an environment override. [Terraform input variables](https://developer.hashicorp.com/terraform/language/values/variables)

**Try it** — Compare automatic filenames and explicit variable file arguments.

## Terraform Security and Governance {#domain-5}

[Official TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002 outline](https://developer.hashicorp.com/certifications/terraform-infrastructure-engineer-professional)

### 5a · Sensitive values {#practice-27}

Sensitive marking limits display but a persistent resource attribute can still enter state. Restrict state and plan access and evaluate supported ephemeral or write-only alternatives. [Manage sensitive data in Terraform](https://developer.hashicorp.com/terraform/language/manage-sensitive-data)

**Try it** — Classify each secret by display, processing and persistence.

### 5b · Rotation readiness {#practice-28}

Rotation changes a credential and the consumers that depend on it must refresh their access. Coordinate issuance, consumer verification and retirement of the previous value. [Dynamic provider credentials in HCP Terraform](https://developer.hashicorp.com/terraform/cloud-docs/dynamic-provider-credentials)

**Try it** — Trace when the job reads credentials and how long it caches them.

### 5c · Pipeline access {#practice-29}

A pipeline’s execution identity can have more authority than the contributor proposing a change. Separate speculative checks from privileged apply and constrain trusted execution contexts. [Dynamic provider credentials in HCP Terraform](https://developer.hashicorp.com/terraform/cloud-docs/dynamic-provider-credentials)

**Try it** — Compare plan and apply role permissions.

### 5d · Layered policies {#practice-30}

Baseline controls apply across a fleet while selected policy sets express project-specific constraints. Map policy scope and enforcement mode to required outcomes. [Configure HCP Terraform policy sets](https://developer.hashicorp.com/terraform/cloud-docs/workspaces/policy-enforcement/manage-policy-sets/configure)

**Try it** — Verify policy assignment, enforcement and exemption evidence.

### 5e · Destructive change review {#practice-31}

Replacement and deletion can interrupt dependencies or remove durable data. Require owner review and tested recovery evidence for critical resources. [Terraform lifecycle meta-argument](https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle)

**Try it** — Identify both addresses and compare their persistent contents.

## Advanced Module Usage and Registry Practices {#domain-6}

[Official TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002 outline](https://developer.hashicorp.com/certifications/terraform-infrastructure-engineer-professional)

### 6a · Module boundaries {#practice-32}

A module packages related resources behind a reusable interface. Extract repeated implementation when ownership and lifecycle are coherent. [Refactor modules](https://developer.hashicorp.com/terraform/language/modules/develop/refactoring)

**Try it** — Map old addresses to new child module paths.

### 6b · Module contracts {#practice-33}

Inputs, outputs, provider expectations and supported versions form a module contract. Prefer stable typed inputs and narrowly scoped outputs. [Terraform modules overview](https://developer.hashicorp.com/terraform/language/modules)

**Try it** — Trace all references to the previous output name.

### 6c · Registry selection {#practice-34}

A registry module source identifies the package while version selection chooses its implementation. Review publisher, documentation, required providers and release changes before adoption. [Terraform provider requirements](https://developer.hashicorp.com/terraform/language/providers/requirements)

**Try it** — Compare example release, selected module and provider constraints.

### 6d · Module tests {#practice-35}

Terraform test runs can assert planned values and isolate provider behavior with mocks. Test normal inputs, rejected inputs and output shape before integration tests. [Terraform tests](https://developer.hashicorp.com/terraform/language/tests)

**Try it** — List which provider responses were simulated.

## HCP Terraform / Enterprise Operations {#domain-7}

[Official TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002 outline](https://developer.hashicorp.com/certifications/terraform-infrastructure-engineer-professional)

### 7a · Workspace operations {#practice-36}

An HCP Terraform workspace joins configuration, run settings, state and permissions. Check execution mode and working directory before investigating a remote run. [HCP Terraform workspaces](https://developer.hashicorp.com/terraform/cloud-docs/workspaces)

**Try it** — Match the run revision and working directory to the intended root.

### 7b · Consumption tracking {#practice-37}

Resource inventory and estimated cost measure different aspects of consumption. Compare proposed resource changes with supported estimates and actual billing data. [Terraform plan command reference](https://developer.hashicorp.com/terraform/cli/commands/plan)

**Try it** — Identify usage-based charges and unsupported estimates.

### 7c · Workspace configuration {#practice-38}

Shared settings reduce repetition while workspace-specific inputs encode environment differences. Keep production access and state separate from shared defaults. [HCP Terraform workspaces](https://developer.hashicorp.com/terraform/cloud-docs/workspaces)

**Try it** — List every workspace receiving that value and its effective override.

### 7d · Runtime upgrades {#practice-39}

An HCP workspace selects a Terraform runtime that must satisfy configuration and provider requirements. Sequence upgrades through representative workspaces and monitor plan differences. [HCP Terraform workspaces](https://developer.hashicorp.com/terraform/cloud-docs/workspaces)

**Try it** — Compare local executable, workspace selection and required_version.

### 7e · Policy evaluation {#practice-40}

Policy as code evaluates machine-readable evidence against defined organizational rules. Distinguish warnings, blocking decisions and authorized exceptions. [HCP Terraform policy enforcement](https://developer.hashicorp.com/terraform/cloud-docs/policy-enforcement)

**Try it** — Run a synthetic violation and inspect the pipeline decision.

## Hands-on lab

A team refactors a managed object into a module without intending to replace it. A second engineer has an older saved plan. A shared backend contains the production state.

In a disposable copy, map the old and new addresses. Predict the difference between deleting a resource and moving its address. Identify the point where the earlier plan must be discarded.

**Expected reasoning** — A reviewed address move preserves identity when the provider and resource remain compatible. Inspect the new plan for unintended replacement. Serialize changes and create a fresh plan after the state changes. Keep sensitive state out of source control.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — Two servers exist but share one failure boundary. What was lost?
2. [Practice 2](#practice-2) — A typo creates an unintended environment. Why did validation pass?
3. [Practice 3](#practice-3) — The selected size differs from the supplied value. What should be inspected?
4. [Practice 4](#practice-4) — A rename plans removal and creation. Why?
5. [Practice 5](#practice-5) — Two identical input labels become one output. Which conversion matters?
6. [Practice 6](#practice-6) — An instance set is unknown until apply. How can the design change?
7. [Practice 7](#practice-7) — A secondary-region module targets the default region. Where is the selection made?
8. [Practice 8](#practice-8) — A plausible generated field fails validation. Why?
9. [Practice 9](#practice-9) — A user needs one endpoint but gains broad state access. What should change?
10. [Practice 10](#practice-10) — A refreshed plan proposes reverting an approved resize. Why?
11. [Practice 11](#practice-11) — A new root provider requirement conflicts with a child. What decides feasibility?
12. [Practice 12](#practice-12) — An older runner fails after another environment upgrades. What should be checked?
13. [Practice 13](#practice-13) — A familiar object seems absent from state. What comes before import?
14. [Practice 14](#practice-14) — A small application change requires approval from every infrastructure owner. Why?
15. [Practice 15](#practice-15) — The reviewed plan differs from a later automatic plan. What changed?
16. [Practice 16](#practice-16) — An apply stops halfway. Is it safe to restart from the original plan?
17. [Practice 17](#practice-17) — An imported object immediately shows replacement. Why?
18. [Practice 18](#practice-18) — The plan looks safe but creation fails on a duplicate name. What assumption failed?
19. [Practice 19](#practice-19) — A test run proposes production resource changes. What should stop the run?
20. [Practice 20](#practice-20) — A configuration validates but deployment authorization fails. Why?
21. [Practice 21](#practice-21) — A downstream lookup returns several matches. Which interface is missing?
22. [Practice 22](#practice-22) — A module changed despite an unchanged provider lock file. Why?
23. [Practice 23](#practice-23) — A new commit arrives after approval. Should it run automatically?
24. [Practice 24](#practice-24) — A pilot succeeds but the next target fails. Which comparison matters?
25. [Practice 25](#practice-25) — A secondary provider assumes the primary identity. What is missing?
26. [Practice 26](#practice-26) — A custom production.tfvars file appears ignored. Why?
27. [Practice 27](#practice-27) — The console masks a value. Does that guarantee it is absent from state?
28. [Practice 28](#practice-28) — A running job fails after a successful rotation. Why?
29. [Practice 29](#practice-29) — A change preview unexpectedly has write access. Where is the boundary wrong?
30. [Practice 30](#practice-30) — A project violates the baseline but its run succeeds. Why?
31. [Practice 31](#practice-31) — A plan shows one create and one destroy. Is the net impact zero?
32. [Practice 32](#practice-32) — Refactoring plans to rebuild unchanged objects. What moved?
33. [Practice 33](#practice-33) — A renamed output breaks a caller despite unchanged infrastructure. Why?
34. [Practice 34](#practice-34) — A published example fails in an existing project. Which versions matter?
35. [Practice 35](#practice-35) — A mocked plan passes but a real deployment fails. Why?
36. [Practice 36](#practice-36) — A repository update affects no planned resources. What might the run be reading?
37. [Practice 37](#practice-37) — A run reports no cost increase but the bill grows. Why?
38. [Practice 38](#practice-38) — A shared setting changes several environments. What should have been reviewed?
39. [Practice 39](#practice-39) — A local run works while a remote run rejects the version. Why?
40. [Practice 40](#practice-40) — An unsafe change emits a warning and continues. What needs to change?

## Answers and reasoning

1. A resource count checks quantity only. Assert distinct placement as well.
2. A string type checks shape. Add a permitted-values condition.
3. Find the first divergence, including an overriding assignment, transformation or omitted module argument.
4. Changing the key changes identity. Review a moved mapping for a genuine rename and confirm the resulting plan.
5. The set removes duplicates, so the length is two. Preserve a list when repeated values carry meaning.
6. Declare stable keys as inputs and keep generated values in the corresponding attributes.
7. An alias declaration alone does not select it. Check the caller’s provider assignment and effective region.
8. The agent may have used a different version. Correct the argument, validate and review the plan before approval.
9. Publishing the endpoint separately can avoid giving readers direct access to the full snapshot.
10. Updating state does not edit configuration. Encode the approved size before a normal reconciliation.
11. All applicable constraints must overlap. Upgrade the incompatible child before selecting a shared version.
12. Check state compatibility before retrying. Select a supported runtime and avoid blindly overwriting current state.
13. The object may already exist under another address or workspace. Resolve ownership before creating a second binding.
14. Shared state can couple unrelated release cycles. Separate independently owned components while preserving required dependency interfaces.
15. A fresh plan evaluates current inputs. Review the exact artifact that will be applied or obtain renewed approval.
16. Partial success changes the starting point. Correct the cause and review a new plan before continuing.
17. Import creates the binding. Configuration can still conflict with immutable attributes, so reconcile the intended settings first.
18. Coexistence requires distinct allowed names and enough capacity. Change the naming plan or schedule controlled downtime.
19. An environment label does not select the correct credentials or backend. Correct both before generating a new plan.
20. Validation does not establish remote permissions. Inspect the denied operation and resource scope before changing access.
21. A broad discovery filter is ambiguous. Publish the specific stable ID or narrow the query to a unique match.
22. The provider lock file does not pin remote modules. Select an explicit module version where reproducibility requires it.
23. The earlier approval does not cover the changed proposal. Regenerate the plan and require appropriate review.
24. A pilot validates its own constraints. Check the next target independently before widening deployment.
25. A shared default can hide a missing alias-specific mapping. Correct the assignment and check identity without logging tokens.
26. A plain custom filename is not automatically loaded. Select it explicitly and check higher-precedence assignments.
27. Redaction and omission are different. Check the provider schema and actual data path before treating storage as secret-free.
28. A consumer may still use the old value. Refresh through the approved integration and confirm the new identity before revocation.
29. Separate stages do not isolate permissions by themselves. Assign appropriately scoped credentials to each phase.
30. A missing assignment or advisory result can permit progression. Correct coverage and retest with a known violation.
31. Equal counts can conceal replacement of a stateful resource. Compare identities, restore options and downtime before approval.
32. The configuration structure changed object addresses. Preserve identity through reviewed moved mappings.
33. Consumers depend on interface names and types. Provide a migration path or versioned contract change.
34. Examples can describe another version. Align the documentation with the selected release and resolve provider requirements.
35. A mock cannot establish actual service availability, remote validation or permissions. Verify those separately in an approved test environment.
36. The workspace may point at a different configuration path. Verify source linkage before changing infrastructure.
37. Planned infrastructure alone cannot determine every variable charge. Reconcile measured usage and billing period with the estimate.
38. The change has inherited scope. Test a restricted assignment before modifying shared settings globally.
39. The local runtime does not choose the remote workspace runtime. Align the remote selection with supported constraints.
40. The pipeline must enforce the policy result at the intended gate. Verify enforcement mode and exception records.

## Readiness checklist

- [ ] [Scalable Terraform Configuration Design](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Terraform State and Backend Operations](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Infrastructure Lifecycle and Operations](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [CI/CD and Automation Workflows](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Terraform Security and Governance](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Advanced Module Usage and Registry Practices](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [HCP Terraform / Enterprise Operations](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning and use |
|---|---|
| [Requirements as tests](#practice-1) | A requirement becomes useful when a reviewer can verify the planned resource properties. |
| [Predictable inputs](#practice-2) | Typed inputs and validation reject unsuitable configuration before expensive changes. |
| [Value tracing](#practice-3) | Root inputs feed expressions and child module arguments. Outputs expose chosen results. |
| [Stable instance keys](#practice-4) | Each for_each key identifies a separate resource instance. |
| [Expression evaluation](#practice-5) | Functions operate on values with particular types. A collection transformation can change both type and cardinality. |
| [Conditional composition](#practice-6) | An expression can derive a map of enabled components before resources are instantiated. |
| [Provider selection](#practice-7) | A provider source identifies the implementation. Configurations supply connection settings and aliases distinguish instances. |
| [AI-assisted configuration review](#practice-8) | A Terraform Model Context Protocol server can supply context to an AI coding agent. Generated configuration remains a proposal. |
| [Remote state boundaries](#practice-9) | A backend determines where state lives. A consumer reading remote outputs depends on the producer’s state location and access controls. |
| [Drift reconciliation](#practice-10) | Drift is a difference between observed infrastructure and recorded expectations. |
| [Upgrade dependencies](#practice-11) | A root configuration depends on child constraints, installed providers and state compatibility. |
| [Version rollout](#practice-12) | Changing the Terraform executable and changing provider selections are separate release decisions. |
| [Read-only inspection](#practice-13) | State maps Terraform addresses to managed objects and can contain sensitive attributes. |
| [Project boundaries](#practice-14) | Independently changing components can use separate root configurations and state with explicit contracts. |
| [Plan review](#practice-15) | A plan proposes a transition from observed resources to declared configuration. |
| [Apply and verification](#practice-16) | An apply performs individual operations and can stop after earlier actions have succeeded. |
| [Adopting existing objects](#practice-17) | Import associates an existing remote object with a managed resource address. |
| [Lifecycle trade-offs](#practice-18) | Replacement order determines whether old and new resources must coexist. |
| [Environment isolation](#practice-19) | Different environments may share modules without sharing state, credentials or approval paths. |
| [Deployment diagnosis](#practice-20) | Initialization, validation, planning and remote execution fail for different reasons. |
| [Published interfaces](#practice-21) | Inputs specify caller intent, data sources read existing information and outputs publish selected results. |
| [Version selection](#practice-22) | Constraints define admissible versions. The dependency lock file records selected provider versions and checksums. |
| [Pipeline gates](#practice-23) | A pipeline separates configuration checks, plan review, authorized execution and verification. |
| [Deployment sequencing](#practice-24) | Staging changes limits how many consumers experience an unproven release. |
| [Dynamic identities](#practice-25) | Short-lived provider credentials tie a run to a configured identity and trust relationship. |
| [Variable precedence](#practice-26) | Terraform automatically reads conventional variable files and ordered auto.tfvars files. Other named files require explicit selection in a local CLI workflow. |
| [Sensitive values](#practice-27) | Sensitive marking limits display but a persistent resource attribute can still enter state. |
| [Rotation readiness](#practice-28) | Rotation changes a credential and the consumers that depend on it must refresh their access. |
| [Pipeline access](#practice-29) | A pipeline’s execution identity can have more authority than the contributor proposing a change. |
| [Layered policies](#practice-30) | Baseline controls apply across a fleet while selected policy sets express project-specific constraints. |
| [Destructive change review](#practice-31) | Replacement and deletion can interrupt dependencies or remove durable data. |
| [Module boundaries](#practice-32) | A module packages related resources behind a reusable interface. |
| [Module contracts](#practice-33) | Inputs, outputs, provider expectations and supported versions form a module contract. |
| [Registry selection](#practice-34) | A registry module source identifies the package while version selection chooses its implementation. |
| [Module tests](#practice-35) | Terraform test runs can assert planned values and isolate provider behavior with mocks. |
| [Workspace operations](#practice-36) | An HCP Terraform workspace joins configuration, run settings, state and permissions. |
| [Consumption tracking](#practice-37) | Resource inventory and estimated cost measure different aspects of consumption. |
| [Workspace configuration](#practice-38) | Shared settings reduce repetition while workspace-specific inputs encode environment differences. |
| [Runtime upgrades](#practice-39) | An HCP workspace selects a Terraform runtime that must satisfy configuration and provider requirements. |
| [Policy evaluation](#practice-40) | Policy as code evaluates machine-readable evidence against defined organizational rules. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official TERRAFORM-INFRASTRUCTURE-ENGINEER-PROFESSIONAL-002 outline](https://developer.hashicorp.com/certifications/terraform-infrastructure-engineer-professional) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [HashiCorp module refactoring](https://developer.hashicorp.com/terraform/language/modules/develop/refactoring) | Free public documentation Map old addresses to new ones and inspect the expected plan before applying any change. Check version support. A single refactoring exercise covers only part of the 002 objectives. | About 45–90 minutes for a sample module move and plan review (library estimate) |
| [HashiCorp state locking](https://developer.hashicorp.com/terraform/language/state/locking) | Free public documentation Trace competing state writes and explain which job should wait. Backend support varies. Use a disposable example without interfering with shared state. | About 30–60 minutes to compare two concurrent pipeline runs (library estimate) |
| [HashiCorp Advanced import labs](https://developer.hashicorp.com/terraform/tutorials/pro-cert/adv-practice-landing) | Free landing page. Interactive access varies. Practice mapping an existing object to configuration and reconciling state in an authorized sandbox. These labs target a separate Advanced credential. The 002 page describes a multiple-choice assessment. Cloud charges may apply. | About 4–10 hours of repeated import and verification exercises (library estimate) |
