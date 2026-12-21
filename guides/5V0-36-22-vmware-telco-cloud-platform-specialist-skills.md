---
exam_code: 5V0-36-22
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Telco Cloud Platform Specialist Skills Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills) is authoritative. This guide covers the January 9, 2023 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — 5V0-36.22 · **Library key** — 5V0-36-22

**Preparation and eligibility** — The candidate profile suggests three to six months with Telco Cloud Automation, vSphere knowledge and ETSI architecture familiarity.

**VERIFY CURRENT.** Historical Pearson VUE proctored exam, 50 items, 105 minutes, scaled pass score 300. Section 3 has no testable objectives. The guide prints an extra period after 2.10. Confirm legacy status, eligibility and delivery with Broadcom before booking. No weights inferred. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

**Legacy edition.** Use this guide for historical deployments. The presence of the archived PDF does not establish that this exam can still be booked.

**Training in the historical outline** — Telco Cloud Automation Fundamentals and Install, Configure, Manage for release 1.8, plus Telco Cloud Platform Foundations and Install, Configure, Manage for 2.0. Use the course name to match the software generation. Current enrollment and course duration are unverified.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 1.1–1.4 · Telco platform layers](#topic-1)

- [Objective 2.1–2.3 · Virtual infrastructure](#topic-2)

- [Objective 2.4–2.8 · Container runtime](#topic-3)

- [Objective 2.9–2.14 · Function packaging](#topic-4)

- [Objective 4.1–4.4 · Onboarding readiness](#topic-5)

- [Objective 5.1 · Late binding](#topic-6)

- [Objective 6.1–6.5 · Fault and performance evidence](#topic-7)

- [Objective 7.1–7.2 · Function lifecycle](#topic-8)

## Decisions and failure modes

**Unconfirmed — validation needed.** The issuer PDF sets historical scope. These explanations are study models. Compare the exact build with its release documentation, reproduce one success and one failure in an isolated lab and record what differs. Current support, compatibility and enrollment remain unverified.

### 1.1–1.4 · Telco platform layers {#topic-1}

vSphere provides resource capacity. Telco Cloud Automation coordinates network function operations across deployment sites. Choose a deployment layout based on site connectivity and management reachability.

**Failure clue** — A remote site has hosts but cannot receive orchestration requests.

**Try it** — Draw central and site-local responsibilities and mark what stops during a link outage.

[Scope · Objective 1.1–1.4](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills)

### 2.1–2.3 · Virtual infrastructure {#topic-2}

Start with ESXi hosts for virtual machine execution and vCenter Server for inventory and cluster management. Trace a virtual network interface through a port group and trace a virtual disk to its datastore. Label which dependency can fail while the other remains usable.

Compute placement depends on compatible networking and storage as well as processor capacity. Compare port connectivity and datastore reachability for candidate hosts.

**Failure clue** — Only one host cannot start the function.

**Try it** — Build a host matrix showing access to each required network and datastore.

[Scope · Objective 2.1–2.3](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills)

### 2.4–2.8 · Container runtime {#topic-3}

Containers package software while Kubernetes schedules and reconciles workloads across nodes. Tanzu Kubernetes Grid adds cluster management context. Separate cluster management responsibilities from application scheduling and supporting network and storage services.

**Failure clue** — An available control plane masks insufficient worker capacity.

**Try it** — Trace a deployment through scheduling, worker placement, image access and service readiness.

[Scope · Objective 2.4–2.8](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills)

### 2.9–2.14 · Function packaging {#topic-4}

A virtual network function (VNF) depends on VM artifacts. A cloud-native network function (CNF) needs container artifacts and compatible cluster services. Check descriptors against virtual hardware or container requirements, including the Harbor registry reference.

**Failure clue** — A descriptor parses but points to an unavailable image version.

**Try it** — Compare two sample package manifests for runtime, network interfaces, image references and placement constraints.

[Scope · Objective 2.9–2.14](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills)

### 4.1–4.4 · Onboarding readiness {#topic-5}

Infrastructure validation, VM deployment and package onboarding have separate acceptance criteria. Confirm VM image compatibility and CNF cluster prerequisites before scheduling an instance.

**Failure clue** — The catalog shows a package but no site meets its resource needs.

**Try it** — Match a virtual appliance and a container deployment to site inventories and explain rejected placements.

[Scope · Objective 4.1–4.4](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills)

### 5.1 · Late binding {#topic-6}

A reusable definition can defer environment-specific values until a deployment target is known. Keep site addresses and network mappings separate from common packaging.

**Failure clue** — A second site inherits the first site’s address.

**Try it** — Apply two different site input sheets to one sample function definition and compare resolved values.

[Scope · Objective 5.1](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills)

### 6.1–6.5 · Fault and performance evidence {#topic-7}

Fault events indicate state changes while measurements describe behavior over time. Logs and command-line observations can narrow the affected component. Compare dashboard alarms with function latency and site events before choosing a diagnostic tool.

**Failure clue** — The dashboard shows normal utilization because samples stopped arriving.

**Try it** — Reconstruct a timeline from mock alarm, metric and log records, identifying one read-only check to confirm the hypothesis.

[Scope · Objective 6.1–6.5](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills)

### 7.1–7.2 · Function lifecycle {#topic-8}

VM-based and container-based functions require different evidence of readiness during deployment, scaling and replacement. Check service continuity before retiring a previous instance or revision.

**Failure clue** — An instance is running but has not rejoined the service.

**Try it** — Rehearse a rollback using a virtual appliance inventory and a container release inventory, including final cleanup.

[Scope · Objective 7.1–7.2](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

**Historical version exercise** — Build a comparison sheet for 5V0-36.22. Record the component, version, management boundary, expected observation and replacement evidence. Use the [Official exam guide](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills) to distinguish the named release from a later product with a similar name. Leave migration compatibility unconfirmed until you find support for the exact pair.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Planning exercise

Design a control test before the investigation. Which evidence would you preserve for the next operator?

### Worked investigation

A function requires two independent hosts, an approved image and a network mapped at deployment. A template passes onboarding but the site supplies only one eligible host.

1. Build a matrix of descriptor requirements versus available resources. Add a second host while leaving the network unmapped. Track the first unsatisfied condition after each change.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose a reversible test, a stop condition and evidence that the original state has been restored.

**Expected reasoning** — Onboarding establishes a usable description, not placement. A second eligible host addresses the independence constraint. Binding the correct site network remains necessary for service readiness.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

Cover the explanations above. For each situation, choose the next check and explain what result would change your decision.

1. Is a valid descriptor sufficient to launch a function?
2. A pod runs but the function is not ready. What should you verify?
3. Why defer a network choice until deployment?

## Answers and reasoning

1. No. Check image availability, compatible compute and local connectivity.
2. Compare service readiness checks, configuration and dependency availability before scaling replicas.
3. The intended connectivity can stay portable while the actual attachment is site specific.

## Readiness checklist

- [ ] Explain [Telco platform layers](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Virtual infrastructure](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Container runtime](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Function packaging](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Onboarding readiness](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Late binding](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Fault and performance evidence](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Function lifecycle](#topic-8) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Telco platform layers](#topic-1) | vSphere provides resource capacity. Telco Cloud Automation coordinates network function operations across deployment sites. |
| [Virtual infrastructure](#topic-2) | Compute placement depends on compatible networking and storage as well as processor capacity. |
| [Container runtime](#topic-3) | Containers package software while Kubernetes schedules and reconciles workloads across nodes. Tanzu Kubernetes Grid adds cluster management context. |
| [Function packaging](#topic-4) | A virtual network function (VNF) depends on VM artifacts. A cloud-native network function (CNF) needs container artifacts and compatible cluster services. |
| [Onboarding readiness](#topic-5) | Infrastructure validation, VM deployment and package onboarding have separate acceptance criteria. |
| [Late binding](#topic-6) | A reusable definition can defer environment-specific values until a deployment target is known. |
| [Fault and performance evidence](#topic-7) | Fault events indicate state changes while measurements describe behavior over time. Logs and command-line observations can narrow the affected component. |
| [Function lifecycle](#topic-8) | VM-based and container-based functions require different evidence of readiness during deployment, scaling and replacement. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vmw-telco-cloud-platform-specialist-skills) | Public PDF. Compare each mapped topic with the issuer wording. | Allow about 20–35 minutes for the outline and 45–75 minutes to map the training against one historical lab (library estimates). |
