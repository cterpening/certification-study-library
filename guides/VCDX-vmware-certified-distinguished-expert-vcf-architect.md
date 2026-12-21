---
exam_code: VCDX
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Distinguished Expert – VCF Architect Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint) is authoritative. This guide covers the December 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — VCDX · **Library key** — VCDX

**Preparation and eligibility** — Hold VCP-VCF Architect, VCAP-VCF Architect, VCAP-VCF VKS and any two VCAP-VCF credentials from Storage, Networking, Operations and Automation before applying.

**VERIFY CURRENT.** Submit an individual design portfolio with the application. After approval, lead a 60-minute English whiteboard workshop on a new customer scenario. The submitted design is not presented. The [Architect handbook](https://docs.broadcom.com/doc/vcdx-handbook) separates administrative registration from assessment. Prepare for questions on the prerequisite objectives too. VCDX identifies the designation. The blueprint publishes no scoring formula. Its eight domains apply to the portfolio and the panel. Section 3.9 adds unnumbered workshop criteria. Identify contributors and template sources. Shared designs are ineligible. Confirm current administrative requirements, fees and deadlines. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

Use the [VCF Architect handbook](https://docs.broadcom.com/doc/vcdx-handbook) for prerequisites, portfolio ownership and workshop logistics. The two panel rows summarize separate workshop guidance. The numbered criteria come from the visual blueprint. The monitor flags any change to the scanned document for another visual comparison.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint) to check the wording of each criterion. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Criterion 1.1 · Availability under failure](#topic-1)

- [Criterion 2.1 · Installation acceptance](#topic-2)

- [Criterion 2.2 · Implementation sequencing](#topic-3)

- [Criterion 2.3 · Requirements validation](#topic-4)

- [Criterion 2.4 · Proof of business outcomes](#topic-5)

- [Criterion 3.1 · Resource governance](#topic-6)

- [Criterion 3.2 · Organizational responsibilities](#topic-7)

- [Criterion 3.3 · Lifecycle design](#topic-8)

- [Criterion 3.4 · Tenant-aware observability](#topic-9)

- [Criterion 4.1 · Management security](#topic-10)

- [Criterion 4.2 · Business workload security](#topic-11)

- [Criterion 4.3 · Compliance evidence](#topic-12)

- [Criterion 4.4 · Tenant separation](#topic-13)

- [Criterion 5.1 · Disaster recovery](#topic-14)

- [Criterion 5.2 · Management recovery](#topic-15)

- [Criterion 6.1 · Stakeholder discovery](#topic-16)

- [Criterion 6.2 · Dependency mapping](#topic-17)

- [Criterion 6.3 · Option selection](#topic-18)

- [Criterion 6.4 · Communicating trade-offs](#topic-19)

- [Criterion 7.1 · Performance dependencies](#topic-20)

- [Criterion 7.2 · Capacity planning horizons](#topic-21)

- [Criterion 7.3 · Scalability design](#topic-22)

- [Criterion 8.1 · Consumption use cases](#topic-23)

- [Criterion 8.2 · Provisioning lifecycle](#topic-24)

- [Criterion 8.3 · Integration and orchestration](#topic-25)

- [Criterion Panel judgment · Live panel judgment and adaptation](#topic-26)

- [Criterion Panel workshop · Interactive whiteboard workshop](#topic-27)

## Decisions and failure modes

### 1.1 · Availability under failure {#topic-1}

Trace the service through management, compute, networking and storage to find common dependencies. For a 99.95% target over 30 days with no exclusions, budget 21.6 minutes of downtime and select redundancy that meets the budget.

**Failure clue** — Redundant hosts can share a single upstream switch.

**Try it** — Mark every dependency lost with one rack and estimate the resulting service interruption.

[Scope · Criterion 1.1](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 2.1 · Installation acceptance {#topic-2}

An installation succeeds when the built environment exhibits the designed behavior. Tie each key decision to a measurable post-installation check.

**Failure clue** — A successful installer does not establish workload reachability.

**Try it** — Compare the intended and observed traffic path for a pilot service.

[Scope · Criterion 2.1](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 2.2 · Implementation sequencing {#topic-3}

A build strategy connects prerequisites, deployment steps, handover and safe stopping points. Stage a pilot before scaling and name the owner who authorizes each transition.

**Failure clue** — A rollback procedure may depend on a management service being replaced.

**Try it** — Give an operator the network prerequisites, readiness tests and recovery decision for one phase.

[Scope · Criterion 2.2](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 2.3 · Requirements validation {#topic-4}

Stakeholders must agree on what a requirement means and how it will be measured. Clarify whether a latency target applies to median or peak-period tail behavior.

**Failure clue** — Two teams can use the same target with different measurement windows.

**Try it** — Record who accepts each criterion, the measurement point and exclusions.

[Scope · Criterion 2.3](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 2.4 · Proof of business outcomes {#topic-5}

Trace each validated requirement to architecture, implementation evidence and test results. Use a service-level test alongside component health reports.

**Failure clue** — A passing host check can coexist with failed customer transactions.

**Try it** — Build a matrix linking one requirement to a design choice, test method, expected result and evidence owner.

[Scope · Criterion 2.4](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 3.1 · Resource governance {#topic-6}

Consumers compete for finite processor, memory, network and storage resources. Protect management capacity and model tenant growth against surviving resources.

**Failure clue** — Allocating all raw capacity leaves no maintenance margin.

**Try it** — Calculate headroom after removing one host at peak load.

[Scope · Criterion 3.1](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 3.2 · Organizational responsibilities {#topic-7}

Platform operators, tenant administrators and developers need different authority. Map job duties to the narrowest suitable role and record escalation ownership.

**Failure clue** — An unresolved handoff can leave an approved deployment stalled.

**Try it** — Trace who approves, provisions, monitors and retires a service.

[Scope · Criterion 3.2](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 3.3 · Lifecycle design {#topic-8}

Release dependencies, support windows and maintenance constraints shape long-term operability. Arrange compatibility checks and recovery points around the customer change window.

**Failure clue** — Updating a shared service can disrupt an otherwise untouched tenant.

**Try it** — Draw the upgrade order and evidence required to advance or stop.

[Scope · Criterion 3.3](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 3.4 · Tenant-aware observability {#topic-9}

Operators require cross-platform visibility while tenants need scoped service insights. Specify collection, retention, access and escalation for each signal.

**Failure clue** — A shared dashboard may disclose another tenant’s identifiers.

**Try it** — Design a platform view and a tenant view of the same outage and test for missing telemetry.

[Scope · Criterion 3.4](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 4.1 · Management security {#topic-10}

Privileged access to management services affects the entire platform. Separate routine administration from audited emergency recovery.

**Failure clue** — An identity outage may lock out the recovery team.

**Try it** — Draw administrative entry points, trust boundaries and an authorized recovery route.

[Scope · Criterion 4.1](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 4.2 · Business workload security {#topic-11}

Different data classifications require different controls across the service path. Define expected flows among users, applications, storage and backup services.

**Failure clue** — An unrestricted shared service can undermine application isolation.

**Try it** — Map a sensitive transaction to protective controls and audit records at each boundary.

[Scope · Criterion 4.2](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 4.3 · Compliance evidence {#topic-12}

A regulatory obligation becomes actionable through an owned control and repeatable proof. Translate a customer retention requirement into configuration, access restrictions and review cadence.

**Failure clue** — A baseline report can omit approved exceptions or expired waivers.

**Try it** — Provide an evidence item, reviewer and exception expiry for one control.

[Scope · Criterion 4.3](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 4.4 · Tenant separation {#topic-13}

Isolation covers identities, network paths, data, quotas and management views. Compare shared and dedicated environments against the required assurance level.

**Failure clue** — Separate network ranges alone do not prevent cross-tenant administration.

**Try it** — Design positive and negative authorization tests for two fictional tenants.

[Scope · Criterion 4.4](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 5.1 · Disaster recovery {#topic-14}

Recovery point and recovery time objectives constrain acceptable data loss and interruption. Select copy frequency, site capacity and service startup order against both targets.

**Failure clue** — A secondary site without working identity or name resolution cannot restore the application.

**Try it** — Rehearse a paper failover and include time for verification and failback planning.

[Scope · Criterion 5.1](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 5.2 · Management recovery {#topic-15}

Control services depend on configuration backups, trust material and accessible recovery infrastructure. Define a bootstrap sequence that works when the normal management plane is unavailable.

**Failure clue** — Recovery credentials stored only inside the affected environment create a dependency loop.

**Try it** — Trace access to backup media and keys before restoring control services and verifying inventory.

[Scope · Criterion 5.2](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 6.1 · Stakeholder discovery {#topic-16}

A design brief contains confirmed needs, fixed constraints and assumptions that require validation. Interview business and technical owners separately before resolving conflicting priorities.

**Failure clue** — A preferred vendor can be mistaken for a contractual requirement.

**Try it** — Ask what makes a constraint binding and name an owner and mitigation for each uncertain assumption.

[Scope · Criterion 6.1](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 6.2 · Dependency mapping {#topic-17}

An end-to-end architecture includes external services beyond the VCF boundary. Move from business capability to logical service relationships and finally physical connections.

**Failure clue** — A secondary site can depend on a primary-site-only authentication service.

**Try it** — Overlay DNS, identity and external data paths on a two-site diagram.

[Scope · Criterion 6.2](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 6.3 · Option selection {#topic-18}

Design alternatives exchange cost, isolation, operational burden and recovery effort. Reject options violating hard constraints before comparing feasible designs.

**Failure clue** — An apparently cheaper solution can require staffing the customer lacks.

**Try it** — Compare two alternatives and state which changed assumption would reverse the decision.

[Scope · Criterion 6.3](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 6.4 · Communicating trade-offs {#topic-19}

The rationale for a choice should be understandable at business and engineering levels. Describe customer impact before explaining placement and configuration details.

**Failure clue** — A revised diagram without an updated decision record leaves conflicting instructions.

**Try it** — Explain one accepted risk to a sponsor and its mitigation to an operator.

[Scope · Criterion 6.4](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 7.1 · Performance dependencies {#topic-20}

Service response reflects contention and delay along the entire request path. Locate the limiting resource before prescribing more compute, storage or bandwidth.

**Failure clue** — Adding hosts may leave a congested external connection unchanged.

**Try it** — Sketch a response-time budget and identify counters that distinguish storage delay from processor contention.

[Scope · Criterion 7.1](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 7.2 · Capacity planning horizons {#topic-21}

Immediate headroom, procurement lead time and longer-term growth produce different capacity decisions. Compare normal, seasonal and failure demand against usable capacity for each horizon.

**Failure clue** — A purchase triggered only at exhaustion arrives too late.

**Try it** — At 2 TiB monthly growth and three months of lead time, budget at least 6 TiB for growth plus the operating reserve.

[Scope · Criterion 7.2](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 7.3 · Scalability design {#topic-22}

Scaling must remain feasible across hardware, networking, storage and management boundaries. Define triggers for host expansion, additional clusters and changes to the management design.

**Failure clue** — A host expansion can exhaust network ports or addressing first.

**Try it** — Describe the first limiting component today, next quarter and after demand doubles.

[Scope · Criterion 7.3](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 8.1 · Consumption use cases {#topic-23}

The desired service experience determines what the platform should expose. Compare temporary developer environments with governed production requests.

**Failure clue** — One approval path can delay routine work or underprotect sensitive workloads.

**Try it** — Define eligibility, lifecycle, data handling and success measures for two service classes.

[Scope · Criterion 8.1](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 8.2 · Provisioning lifecycle {#topic-24}

A request passes through authorization, resource selection, delivery and eventual reclamation. Specify ownership and evidence for each step, including failed allocations.

**Failure clue** — A failed request can leave reserved addresses or capacity behind.

**Try it** — Follow a sample request through approval, deployment, verification, expiry and cleanup.

[Scope · Criterion 8.2](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### 8.3 · Integration and orchestration {#topic-25}

Self-service often coordinates provisioning with external approval, network and inventory systems. Give each integration a request identifier, completion condition and recovery owner.

**Failure clue** — A timeout after successful allocation can cause a duplicate on retry.

**Try it** — Simulate a lost response and show how the workflow reconciles existing resources before retrying.

[Scope · Criterion 8.3](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### Panel judgment · Live panel judgment and adaptation {#topic-26}

The panel introduces incomplete information and changing constraints to assess reasoning. State assumptions aloud, compare feasible alternatives and explain departures from guidance.

**Failure clue** — A changed budget can invalidate earlier capacity and recovery decisions.

**Try it** — Have a peer remove one site mid-rehearsal and update the diagram, risks and acceptance tests.

[Scope · Criterion Panel judgment](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

### Panel workshop · Interactive whiteboard workshop {#topic-27}

The candidate leads a new customer scenario and develops conceptual and logical views while conversing. Ask focused questions, answer interruptions and keep a visible decision trail.

**Failure clue** — A rehearsed portfolio presentation consumes time without discovering the new customer’s needs.

**Try it** — Use a fresh fictional brief for a timed English rehearsal and close by connecting each major choice to a business outcome.

[Scope · Criterion Panel workshop](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

Build a traceability table with one row per business requirement, a measurable acceptance test and the drawing where the decision appears. List assumptions separately from approved constraints. Review a design you authored against the [portfolio and panel instructions](https://docs.broadcom.com/doc/vcdx-handbook). Use an original project and document contributions. Keep private customer data out of practice materials.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Planning exercise

Design a control test before the investigation. Which evidence would you preserve for the next operator?

### Worked investigation

A clinic needs clinical access during loss of one building. The sponsor asks for 99.95 percent monthly availability and no more than ten minutes of lost writes. The proposed recovery site depends on the original identity service.

1. Run a 60-minute mock workshop with a colleague using fictional data. Draw conceptual and logical views. Halfway through, have the sponsor remove the second network circuit. Record the decision that must be revisited.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose a reversible test, a stop condition and evidence that the original state has been restored.

**Expected reasoning** — A 30-day month allows 21.6 minutes of downtime before exclusions. Write loss is a different target. Test fresh authentication and recovery of the last committed record. Document the impact of the lost circuit and ask the sponsor to approve a revised risk or budget.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

Cover the explanations above. For each situation, choose the next check and explain what result would change your decision.

1. Which parts of a design prove recoverability?
2. Why prepare for a different scenario after submitting a portfolio?
3. A sponsor rejects a second circuit. What should the decision record contain?

## Answers and reasoning

1. Show a dependency-aware restore sequence, a time budget and a trustworthy point from which to recover. Test the transaction after restoration.
2. The panel assesses live discovery and design judgment. A memorized presentation cannot elicit constraints from a new customer.
3. Identify the changed assumption, affected targets, feasible alternatives and residual risk. Name who accepts the decision and how it will be validated.

## Readiness checklist

- [ ] Explain [Availability under failure](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Installation acceptance](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Implementation sequencing](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Requirements validation](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Proof of business outcomes](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Resource governance](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Organizational responsibilities](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Lifecycle design](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Tenant-aware observability](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Management security](#topic-10) and defend your choice using the evidence in the example.
- [ ] Explain [Business workload security](#topic-11) and defend your choice using the evidence in the example.
- [ ] Explain [Compliance evidence](#topic-12) and defend your choice using the evidence in the example.
- [ ] Explain [Tenant separation](#topic-13) and defend your choice using the evidence in the example.
- [ ] Explain [Disaster recovery](#topic-14) and defend your choice using the evidence in the example.
- [ ] Explain [Management recovery](#topic-15) and defend your choice using the evidence in the example.
- [ ] Explain [Stakeholder discovery](#topic-16) and defend your choice using the evidence in the example.
- [ ] Explain [Dependency mapping](#topic-17) and defend your choice using the evidence in the example.
- [ ] Explain [Option selection](#topic-18) and defend your choice using the evidence in the example.
- [ ] Explain [Communicating trade-offs](#topic-19) and defend your choice using the evidence in the example.
- [ ] Explain [Performance dependencies](#topic-20) and defend your choice using the evidence in the example.
- [ ] Explain [Capacity planning horizons](#topic-21) and defend your choice using the evidence in the example.
- [ ] Explain [Scalability design](#topic-22) and defend your choice using the evidence in the example.
- [ ] Explain [Consumption use cases](#topic-23) and defend your choice using the evidence in the example.
- [ ] Explain [Provisioning lifecycle](#topic-24) and defend your choice using the evidence in the example.
- [ ] Explain [Integration and orchestration](#topic-25) and defend your choice using the evidence in the example.
- [ ] Explain [Live panel judgment and adaptation](#topic-26) and defend your choice using the evidence in the example.
- [ ] Explain [Interactive whiteboard workshop](#topic-27) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Availability under failure](#topic-1) | Trace the service through management, compute, networking and storage to find common dependencies. |
| [Installation acceptance](#topic-2) | An installation succeeds when the built environment exhibits the designed behavior. |
| [Implementation sequencing](#topic-3) | A build strategy connects prerequisites, deployment steps, handover and safe stopping points. |
| [Requirements validation](#topic-4) | Stakeholders must agree on what a requirement means and how it will be measured. |
| [Proof of business outcomes](#topic-5) | Trace each validated requirement to architecture, implementation evidence and test results. |
| [Resource governance](#topic-6) | Consumers compete for finite processor, memory, network and storage resources. |
| [Organizational responsibilities](#topic-7) | Platform operators, tenant administrators and developers need different authority. |
| [Lifecycle design](#topic-8) | Release dependencies, support windows and maintenance constraints shape long-term operability. |
| [Tenant-aware observability](#topic-9) | Operators require cross-platform visibility while tenants need scoped service insights. |
| [Management security](#topic-10) | Privileged access to management services affects the entire platform. |
| [Business workload security](#topic-11) | Different data classifications require different controls across the service path. |
| [Compliance evidence](#topic-12) | A regulatory obligation becomes actionable through an owned control and repeatable proof. |
| [Tenant separation](#topic-13) | Isolation covers identities, network paths, data, quotas and management views. |
| [Disaster recovery](#topic-14) | Recovery point and recovery time objectives constrain acceptable data loss and interruption. |
| [Management recovery](#topic-15) | Control services depend on configuration backups, trust material and accessible recovery infrastructure. |
| [Stakeholder discovery](#topic-16) | A design brief contains confirmed needs, fixed constraints and assumptions that require validation. |
| [Dependency mapping](#topic-17) | An end-to-end architecture includes external services beyond the VCF boundary. |
| [Option selection](#topic-18) | Design alternatives exchange cost, isolation, operational burden and recovery effort. |
| [Communicating trade-offs](#topic-19) | The rationale for a choice should be understandable at business and engineering levels. |
| [Performance dependencies](#topic-20) | Service response reflects contention and delay along the entire request path. |
| [Capacity planning horizons](#topic-21) | Immediate headroom, procurement lead time and longer-term growth produce different capacity decisions. |
| [Scalability design](#topic-22) | Scaling must remain feasible across hardware, networking, storage and management boundaries. |
| [Consumption use cases](#topic-23) | The desired service experience determines what the platform should expose. |
| [Provisioning lifecycle](#topic-24) | A request passes through authorization, resource selection, delivery and eventual reclamation. |
| [Integration and orchestration](#topic-25) | Self-service often coordinates provisioning with external approval, network and inventory systems. |
| [Live panel judgment and adaptation](#topic-26) | The panel introduces incomplete information and changing constraints to assess reasoning. |
| [Interactive whiteboard workshop](#topic-27) | The candidate leads a new customer scenario and develops conceptual and logical views while conversing. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vcdx-architect-exam-blueprint) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [Architect handbook](https://docs.broadcom.com/doc/vcdx-handbook) | Public PDF. Audit prerequisites and rehearse a new design brief. | About 35–50 minutes to annotate the submission requirements (library estimate). |
