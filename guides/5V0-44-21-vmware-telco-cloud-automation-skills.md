---
exam_code: 5V0-44-21
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Telco Cloud Automation Skills Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide) is authoritative. This guide covers the July 22, 2020 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — 5V0-44.21 · **Library key** — 5V0-44-21

**Preparation and eligibility** — The candidate profile suggests three to six months with Telco Cloud Automation plus vSphere, ETSI, DevOps, Kubernetes and descriptor basics.

**VERIFY CURRENT.** Historical Pearson VUE proctored exam, 55 items, 105 minutes, scaled pass score 300. The printed update date predates the exam code suffix. The historical outline extends through section 11 and references TCA 1.8 training. Confirm legacy status, eligibility and delivery with Broadcom before booking. No weights inferred. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

**Legacy edition.** Use this guide for historical deployments. The presence of the archived PDF does not establish that this exam can still be booked.

**Training in the historical outline** — Telco Cloud Automation Fundamentals and ICM for release 1.8. Use the course name to match the software generation. Current enrollment and course duration are unverified.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 1.1–1.5 · Orchestration scope](#topic-1)

- [Objective 2.1–2.6 · Distributed integration](#topic-2)

- [Objective 3.1–3.2 · Endpoint and capacity profiles](#topic-3)

- [Objective 4.1–4.3 · Managed Kubernetes](#topic-4)

- [Objective 4.4–4.7 · Deployment and scaling](#topic-5)

- [Objective 5.1–5.2 · Partner integration](#topic-6)

- [Objective 6.1–6.2 · Versioned infrastructure automation](#topic-7)

- [Objective 7.1–7.4 · Function and service descriptions](#topic-8)

- [Objective 7.5–7.8 · Onboarding and binding](#topic-9)

- [Objective 7.9–7.11 · Instance inventory](#topic-10)

- [Objective 8.1–8.4 · Scoped authorization](#topic-11)

- [Objective 9.1–9.6 · Upgrades and healing](#topic-12)

- [Objective 10.1–10.4 · Service triage](#topic-13)

- [Objective 11.1 · API outcomes](#topic-14)

## Decisions and failure modes

**Unconfirmed — validation needed.** The issuer PDF sets historical scope. These explanations are study models. Compare the exact build with its release documentation, reproduce one success and one failure in an isolated lab and record what differs. Current support, compatibility and enrollment remain unverified.

### 1.1–1.5 · Orchestration scope {#topic-1}

Telco Cloud Automation (TCA) coordinates network function lifecycles. An Open Virtualization Format package supplies virtual appliance metadata while a Helm chart describes a Kubernetes release. Distinguish a planned upgrade from a healing event that restores expected service.

**Failure clue** — Repeated replacement does not correct an invalid package.

**Try it** — Sort sample events into onboarding, instantiation, repair and termination, identifying the needed artifacts.

[Scope · Objective 1.1–1.5](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 2.1–2.6 · Distributed integration {#topic-2}

Management, site control and virtual infrastructure managers (VIMs) coordinate work. Orchestration integrations and tags connect workflows to appropriate targets. Verify reachability and trust for each site before binding vRealize Orchestrator workflows and resource tags.

**Failure clue** — Inventory is visible but a workflow selects an unintended target.

**Try it** — Draw management-to-site paths and compare expected tag matches against a small inventory.

[Scope · Objective 2.1–2.6](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 3.1–3.2 · Endpoint and capacity profiles {#topic-3}

The VIM endpoint identifies the infrastructure. A compute profile expresses which resources a deployment may use. Validate the endpoint identity before selecting site-specific capacity.

**Failure clue** — The integration connects but the expected resource pool is absent.

**Try it** — Match endpoint names and profile identifiers to an approved site inventory.

[Scope · Objective 3.1–3.2](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 4.1–4.3 · Managed Kubernetes {#topic-4}

Automating containers as a service reduces variation between sites. Kubernetes runs workloads while Tanzu Kubernetes Grid distinguishes management and workload clusters. Separate platform administration from the capacity used by network functions.

**Failure clue** — Adding management capacity fails to resolve pending application pods.

**Try it** — Classify each node and identify which cluster should receive additional workers.

[Scope · Objective 4.1–4.3](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 4.4–4.7 · Deployment and scaling {#topic-5}

Workload clusters depend on available management services, networking and release artifacts. A disconnected site must supply dependencies locally. Prepare a compatible image inventory and capacity plan before adding a node pool.

**Failure clue** — The existing nodes work but new nodes cannot retrieve their images.

**Try it** — Compare a disconnected-site manifest against registry contents and compute the resource increase for two workers.

[Scope · Objective 4.4–4.7](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 5.1–5.2 · Partner integration {#topic-6}

Harbor supplies artifacts. A specialized virtual network function manager may implement vendor-specific lifecycle behavior beyond generic orchestration. Assign each lifecycle action to one responsible manager and confirm registry access.

**Failure clue** — Two systems both attempt the same recovery.

**Try it** — Map a package reference to an artifact and identify who owns retries and rollback.

[Scope · Objective 5.1–5.2](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 6.1–6.2 · Versioned infrastructure automation {#topic-7}

An automation revision records reusable intent and allows comparison across deployments. Promote a tested revision with known site inputs and retain the prior revision.

**Failure clue** — The same template name produces different network layouts at two sites.

**Try it** — Compare version identifiers, input differences and expected resource changes before promotion.

[Scope · Objective 6.1–6.2](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 7.1–7.4 · Function and service descriptions {#topic-8}

A network function descriptor describes a component. A network service descriptor links components and their interfaces into a service. Locate the deployment unit that distinguishes a virtual appliance from a containerized function.

**Failure clue** — The service references a function version absent from the catalog.

**Try it** — Trace one descriptor attribute from a topology node to its artifact and network attachment.

[Scope · Objective 7.1–7.4](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 7.5–7.8 · Onboarding and binding {#topic-9}

Onboarding records reusable definitions. Late binding supplies environment-specific values when choosing a target. Validate all component references before onboarding the composite service.

**Failure clue** — A topology looks complete but one connection point lacks a site mapping.

**Try it** — Resolve two example sites against one service definition and flag unbound attributes.

[Scope · Objective 7.5–7.8](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 7.9–7.11 · Instance inventory {#topic-10}

A VM-based function and a container release use different runtime evidence. Inventory should connect each instance back to its definition. Check target resources and existing instances before starting a new deployment.

**Failure clue** — Retrying a delayed request creates a duplicate instance.

**Try it** — Correlate a request identifier with VM or cluster objects and count expected instances.

[Scope · Objective 7.9–7.11](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 8.1–8.4 · Scoped authorization {#topic-11}

For vCenter Server credential management, distinguish the identity used by Telco Cloud Automation from the privileges granted on inventory objects. Plan a controlled credential rotation, verify a read-only inventory refresh and confirm the account retains only the required role.

Credential management identifies the operator. A permission connects that identity to role capabilities within a resource scope. Apply tag-based restrictions to limit a site operator to the intended objects.

**Failure clue** — An operator with the right role cannot see an untagged resource.

**Try it** — Compare two synthetic users and include both matching and nonmatching tags in a permissions test.

[Scope · Objective 8.1–8.4](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 9.1–9.6 · Upgrades and healing {#topic-12}

Platform upgrades, individual function updates and composite service changes have distinct recovery boundaries. Verify management integrations after upgrade and choose function repair or version rollback according to the failure.

**Failure clue** — The platform reports healthy but service dependencies still reference an earlier version.

**Try it** — Build a table of VNF, CNF and service versions before and after a simulated update, including post-upgrade checks.

[Scope · Objective 9.1–9.6](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 10.1–10.4 · Service triage {#topic-13}

Dashboard configuration and alarms explain scope. Fault events and performance trends answer different questions. Compare VIM health, function state and latency before selecting a management or runtime log.

**Failure clue** — A missing observation is interpreted as zero traffic.

**Try it** — Align a synthetic fault, performance sample and operation log on one clock.

[Scope · Objective 10.1–10.4](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

### 11.1 · API outcomes {#topic-14}

Request acceptance and successful completion can occur at different times. Interpret the target, operation, response and any job identifier together before repeating a request.

**Failure clue** — A client reports success while a background task is still pending.

**Try it** — Read a sample request and response, then identify the status evidence needed to confirm the final state.

[Scope · Objective 11.1](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

**Historical version exercise** — Build a comparison sheet for 5V0-44.21. Record the component, version, management boundary, expected observation and replacement evidence. Use the [Official exam guide](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide) to distinguish the named release from a later product with a similar name. Leave migration compatibility unconfirmed until you find support for the exact pair.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Planning exercise

Design a control test before the investigation. Which evidence would you preserve for the next operator?

### Worked investigation

An orchestration request times out at the site after the manager creates a workload. The central record still says deploying. A second operator proposes sending the same request again.

1. Record the service identifier, function instance, local object and event timestamps. Compare a late acknowledgement with a real creation failure. Describe how to restore agreement before retrying.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose a reversible test, a stop condition and evidence that the original state has been restored.

**Expected reasoning** — A local instance could be valid despite a stale central status. Reconcile against the request identity and current lifecycle state. A second creation risks duplication and a second allocation.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

Cover the explanations above. For each situation, choose the next check and explain what result would change your decision.

1. A site is connected but offers no eligible capacity. Which layer should you inspect?
2. What distinguishes onboarding from instantiation?
3. Why record identifiers before a retry?

## Answers and reasoning

1. Inspect resource and placement profiles and their mapping to actual infrastructure.
2. Onboarding registers the package and description. Instantiation allocates resources and creates an instance.
3. They let you detect existing work and avoid duplicating a function after an acknowledgement fails.

## Readiness checklist

- [ ] Explain [Orchestration scope](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Distributed integration](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Endpoint and capacity profiles](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Managed Kubernetes](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Deployment and scaling](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Partner integration](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Versioned infrastructure automation](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Function and service descriptions](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Onboarding and binding](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Instance inventory](#topic-10) and defend your choice using the evidence in the example.
- [ ] Explain [Scoped authorization](#topic-11) and defend your choice using the evidence in the example.
- [ ] Explain [Upgrades and healing](#topic-12) and defend your choice using the evidence in the example.
- [ ] Explain [Service triage](#topic-13) and defend your choice using the evidence in the example.
- [ ] Explain [API outcomes](#topic-14) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Orchestration scope](#topic-1) | Telco Cloud Automation (TCA) coordinates network function lifecycles. An Open Virtualization Format package supplies virtual appliance metadata while a Helm chart describes a Kubernetes release. |
| [Distributed integration](#topic-2) | Management, site control and virtual infrastructure managers (VIMs) coordinate work. Orchestration integrations and tags connect workflows to appropriate targets. |
| [Endpoint and capacity profiles](#topic-3) | The VIM endpoint identifies the infrastructure. A compute profile expresses which resources a deployment may use. |
| [Managed Kubernetes](#topic-4) | Automating containers as a service reduces variation between sites. Kubernetes runs workloads while Tanzu Kubernetes Grid distinguishes management and workload clusters. |
| [Deployment and scaling](#topic-5) | Workload clusters depend on available management services, networking and release artifacts. A disconnected site must supply dependencies locally. |
| [Partner integration](#topic-6) | Harbor supplies artifacts. A specialized virtual network function manager may implement vendor-specific lifecycle behavior beyond generic orchestration. |
| [Versioned infrastructure automation](#topic-7) | An automation revision records reusable intent and allows comparison across deployments. |
| [Function and service descriptions](#topic-8) | A network function descriptor describes a component. A network service descriptor links components and their interfaces into a service. |
| [Onboarding and binding](#topic-9) | Onboarding records reusable definitions. Late binding supplies environment-specific values when choosing a target. |
| [Instance inventory](#topic-10) | A VM-based function and a container release use different runtime evidence. Inventory should connect each instance back to its definition. |
| [Scoped authorization](#topic-11) | Credential management identifies the operator. A permission connects that identity to role capabilities within a resource scope. |
| [Upgrades and healing](#topic-12) | Platform upgrades, individual function updates and composite service changes have distinct recovery boundaries. |
| [Service triage](#topic-13) | Dashboard configuration and alarms explain scope. Fault events and performance trends answer different questions. |
| [API outcomes](#topic-14) | Request acceptance and successful completion can occur at different times. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vmware-telco-cloud-automation-skills-exam-preparation-guide) | Public PDF. Compare each mapped topic with the issuer wording. | Allow about 20–35 minutes for the outline and 45–75 minutes to map the training against one historical lab (library estimates). |
