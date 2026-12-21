---
exam_code: 3V0-22-25
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/VCAP-Operation-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Advanced Professional - VMware Cloud Foundation Operations Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — 3V0-22.25 · **Library key** — 3V0-22-25

**Preparation and eligibility** — The guide describes six to twelve months managing VCF and monitoring performance, optimization and capacity. This is a candidate profile. Confirm credential requirements with Broadcom.

**VERIFY CURRENT.** 60 items in a 135-minute appointment. Passing scaled score of 300. Verify current scheduling details. Only section 4 lists testable objectives. Verify current integration names and supported releases. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide) to check the wording of each objective. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Objective 4.1 · Collection and operational jobs](#topic-1)

- [Objective 4.2 · Capacity and reclamation](#topic-2)

- [Objective 4.3 · Capacity scenarios](#topic-3)

- [Objective 4.4 · Cost and price](#topic-4)

- [Objective 4.5 · Policy inheritance](#topic-5)

- [Objective 4.6 · Optimization intent](#topic-6)

- [Objective 4.7 · Application visibility](#topic-7)

- [Objective 4.8 · Management packs](#topic-8)

- [Objective 4.9 · Alert handling](#topic-9)

- [Objective 4.10 · Views and reporting](#topic-10)

- [Objective 4.11 · Super metrics](#topic-11)

- [Objective 4.12 · Log event monitoring](#topic-12)

- [Objective 4.13 · Network monitoring](#topic-13)

- [Objective 4.14 · Fleet operations](#topic-14)

- [Objective 4.15 · License reconciliation](#topic-15)

- [Objective 4.16 · Compliance and drift](#topic-16)

## Decisions and failure modes

### 4.1 · Collection and operational jobs {#topic-1}

Proxies and collector groups bring integration data into Operations. Metrics, logs and network flows can create different scaling bottlenecks. Measure collection delay, ingest volume and flow demand separately before expanding nodes. Scope Automation Central jobs and roles narrowly.

**Failure clue** — A valid integration login does not prove fresh collection.

**Try it** — Compare source timestamps with last collection, then preview one job against a test group with limited privileges.

[Scope · Objective 4.1](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.2 · Capacity and reclamation {#topic-2}

Allocation models account for committed sizes while demand models use observed consumption. Rightsizing changes resource size and reclamation removes unused allocations. Define a workload profile and observation period. Separate oversized and undersized VMs from idle or powered-off machines, snapshots and apparently orphaned disks.

**Failure clue** — An overnight sample can misclassify a monthly processing server.

**Try it** — Document ownership, retention, exclusions and policy settings before comparing modeled headroom after each proposed action.

[Scope · Objective 4.2](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.3 · Capacity scenarios {#topic-3}

A forecast projects trends while a what-if scenario changes assumptions about workload, host count or migration. Model adding or removing workloads, ordinary hosts and HCI hosts separately. Compare private and public cloud moves before combining scenarios.

**Failure clue** — Counting outgoing capacity twice can make a migration appear feasible.

**Try it** — Commit a combined planning scenario and reconcile source and destination demand, including compute and storage changes on HCI hosts.

[Scope · Objective 4.3](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.4 · Cost and price {#topic-4}

Cost drivers estimate provider expense. A rate card determines how resource consumption translates into consumer charges. Choose a currency, unit and billing interval before enabling chargeback.

**Failure clue** — An hourly price multiplied by a monthly count gives an invalid bill.

**Try it** — For 100 consumed hours at 0.08 currency units per hour, reconcile a charge of 8 with the bill and compare it to provider cost.

[Scope · Objective 4.4](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.5 · Policy inheritance {#topic-5}

Effective settings depend on the policy hierarchy, overrides and object assignment. Use a narrow exception when only a pilot group requires different thresholds.

**Failure clue** — Editing a parent may leave an overridden setting unchanged.

**Try it** — Record inherited and effective values for one pilot and one control object before and after assignment.

[Scope · Objective 4.5](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.6 · Optimization intent {#topic-6}

Business intent limits eligible hosts or clusters. Operational intent shapes distribution within eligible capacity. Compare Consolidate, Balanced and Moderate against migration tolerance and buffer requirements. Apply constraints before Automation placement.

**Failure clue** — A concentrated placement may exhaust maintenance headroom.

**Try it** — Eliminate prohibited hosts, subtract the required buffer and compare capacity before and after a hypothetical move.

[Scope · Objective 4.6](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.7 · Application visibility {#topic-7}

Service discovery identifies running services. Agent collection adds operating system and application measurements. Business applications relate dependent components. Choose managed Telegraf for centrally managed agents or plan separate ownership for open-source agents. Group related workloads consistently.

**Failure clue** — A discovered database service may lack usable transaction metrics.

**Try it** — Map a frontend to its database, confirm agent health and compare host utilization with application response time.

[Scope · Objective 4.7](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.8 · Management packs {#topic-8}

A pack describes how additional objects and metrics enter the inventory. Check a supported pack before using Management Pack Builder for a new source. Define identifiers and relationships before collecting.

**Failure clue** — Changing identifiers can duplicate a previously discovered cluster.

**Try it** — Configure a pilot integration and reconcile one Kubernetes cluster and its child objects over two collections.

[Scope · Objective 4.8](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.9 · Alert handling {#topic-9}

Conditions trigger alerts. Notification rules and outbound plug-ins determine delivery. Use the troubleshooting workbench to relate timing, changes and symptoms before escalating through an approved Log Assist process.

**Failure clue** — An active alert can exist without a matching notification route.

**Try it** — Use a harmless test alert to verify the rule, destination and recovery notice. Review any bundle for sensitive data before sharing.

[Scope · Objective 4.9](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.10 · Views and reporting {#topic-10}

A view organizes selected data, a dashboard supports interactive investigation and a report captures a repeatable presentation. Use the same scoped view for daily operations and the periodic report.

**Failure clue** — Different time windows can reverse a trend.

**Try it** — Compare the same object and interval in all three outputs and check measurement units.

[Scope · Objective 4.10](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.11 · Super metrics {#topic-11}

A derived metric combines measured values into a new quantity. Use total consumed divided by total available for a weighted pool utilization rate.

**Failure clue** — Averaging percentages gives small and large pools equal influence.

**Try it** — For pools using 1 of 2 and 2 of 8 units, verify 30 percent combined utilization and define behavior when capacity is unknown.

[Scope · Objective 4.11](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.12 · Log event monitoring {#topic-12}

Content packs help interpret logs, queries identify events and alert rules define actionable frequency. Filter by source and event type before adding a dashboard and notification threshold.

**Failure clue** — Duplicate forwarding can inflate failure counts.

**Try it** — Compare event IDs in a five-minute sample with matched events and verify the alert threshold against the deduplicated count.

[Scope · Objective 4.12](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.13 · Network monitoring {#topic-13}

Network telemetry relates observed flows to communicating workloads and topology. Narrow an intermittent symptom by endpoint pair, direction and interval.

**Failure clue** — A collection gap can resemble a traffic outage.

**Try it** — Compare a known working flow with the affected application and check telemetry freshness at both endpoints.

[Scope · Objective 4.13](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.14 · Fleet operations {#topic-14}

Fleet maintenance spans component versions, identity, password dependencies and certificate trust. Plan lifecycle capacity and compatibility before upgrades. Stage certificate and password changes separately from SSO changes.

**Failure clue** — A rotated secret can leave an integration using the previous credential.

**Try it** — Build a dependency matrix with change order, rollback owner and a post-change authentication and collection test.

[Scope · Objective 4.14](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.15 · License reconciliation {#topic-15}

License management relates product use to entitlement records. Compare the licensed unit, applicable product and reporting period before expanding capacity.

**Failure clue** — A count of hosts may not represent the licensed quantity.

**Try it** — Match an inventory sample to its entitlement and investigate an unassigned component before projecting growth.

[Scope · Objective 4.15](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

### 4.16 · Compliance and drift {#topic-16}

A benchmark evaluates expected controls. Drift compares settings against a baseline. User auditing provides access evidence. Compare configuration changes with approved exceptions and logon history.

**Failure clue** — A nearby logon alone cannot prove who changed a setting.

**Try it** — Reconstruct a timeline with the last compliant check, changed setting, ticket and subsequent validation.

[Scope · Objective 4.16](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

### What’s New in Capacity Management for VMware Cloud Foundation 9.0

Time remaining depends on the resource under examination and the chosen allocation or demand model. Compare the earliest projected constraint for CPU, memory and storage. Model a proposed application separately and check whether an exceptional historical spike changes the forecast. [What’s New in Capacity Management for VMware Cloud Foundation 9.0](https://blogs.vmware.com/cloud-foundation/2025/08/06/whats-new-in-capacity-management-for-vmware-cloud-foundation-9/)

**Scope** — VCF 9.0 overview. Treat projections as planning evidence rather than guaranteed exhaustion dates.

### Operations in VMware Cloud Foundation 9.0

Active Findings surfaces issues matched against diagnostic signatures. Start with the affected object and timestamp, then compare metrics, logs and network flows before assigning cause. Supervisor and VKS monitoring use Telegraf to send inventory and metrics. If both disappear, test collection before assuming all guests failed. [Operations in VMware Cloud Foundation 9.0](https://blogs.vmware.com/cloud-foundation/2025/06/17/modern-infrastructure-operations-vcf-9-0/)

**Scope** — VCF 9.0 guidance. Verify release-specific configuration and licensing for the deployed build.

### Performance Best Practices for VMware vSphere 9.0

DRS has fewer placement options when CPU compatibility, affinity rules, destination networks or datastore visibility rule out hosts. Check these before increasing migration aggressiveness. EVC can expose a common CPU feature baseline across compatible generations. For a slow VM, compare physical CPU activity with device, kernel and guest-visible I/O latency in esxtop. Separate a slow storage path from host contention before moving the workload. [Performance Best Practices for VMware vSphere 9.0](https://www.vmware.com/docs/vsphere-esxi-vcenter-server-90-performance-best-practices)

**Scope** — Performance guidance for 9.0. Check current compatibility and measured workload baselines before acting on a threshold.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Planning exercise

A cluster has rising CPU demand but only one application reports slow responses. Sketch a timeline comparing application latency, CPU demand and recent workload changes. Identify an observation that would support contention and one that would weaken that explanation. State how you would verify improvement after a change.

### Worked investigation

An alert fires at 09:10. Cluster CPU rises from 40 to 65 percent. Only app A slows down. Its datastore latency rises from 3 to 30 ms while B uses another datastore. Collection stops at 09:12.

1. Align the samples for each service and graph the reporting gap separately. Compare A with another consumer of its datastore. Specify a query that would weaken the storage hypothesis.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose one reversible change. Predict what will improve, then explain how to restore and verify the original state.

**Expected reasoning** — The tenfold increase merits investigation but does not prove causation. Normal latency for other consumers would shift attention to A’s workload or path. Missing samples after 09:12 cannot show recovery. Confirm collection first.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

1. A chart flatlines after a collector restart. Can you close the incident?
2. A forecast says six weeks remain but hardware takes eight weeks. What decision is due?
3. An alert fires whenever backups run. Should it be silenced?

## Answers and reasoning

1. Check sample timestamps and compare another object from that collector. A frozen last value cannot demonstrate recovery.
2. Start procurement or reduce demand immediately. The expected two-week gap exists even before allowing time to install capacity.
3. Compare backup windows with user latency and recovery targets. Scope any adjustment to the known job only after verifying that it causes no service breach.

## Readiness checklist

- [ ] Explain [Collection and operational jobs](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Capacity and reclamation](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Capacity scenarios](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Cost and price](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Policy inheritance](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Optimization intent](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Application visibility](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Management packs](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Alert handling](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Views and reporting](#topic-10) and defend your choice using the evidence in the example.
- [ ] Explain [Super metrics](#topic-11) and defend your choice using the evidence in the example.
- [ ] Explain [Log event monitoring](#topic-12) and defend your choice using the evidence in the example.
- [ ] Explain [Network monitoring](#topic-13) and defend your choice using the evidence in the example.
- [ ] Explain [Fleet operations](#topic-14) and defend your choice using the evidence in the example.
- [ ] Explain [License reconciliation](#topic-15) and defend your choice using the evidence in the example.
- [ ] Explain [Compliance and drift](#topic-16) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Collection and operational jobs](#topic-1) | Proxies and collector groups bring integration data into Operations. Metrics, logs and network flows can create different scaling bottlenecks. |
| [Capacity and reclamation](#topic-2) | Allocation models account for committed sizes while demand models use observed consumption. Rightsizing changes resource size and reclamation removes unused allocations. |
| [Capacity scenarios](#topic-3) | A forecast projects trends while a what-if scenario changes assumptions about workload, host count or migration. |
| [Cost and price](#topic-4) | Cost drivers estimate provider expense. A rate card determines how resource consumption translates into consumer charges. |
| [Policy inheritance](#topic-5) | Effective settings depend on the policy hierarchy, overrides and object assignment. |
| [Optimization intent](#topic-6) | Business intent limits eligible hosts or clusters. Operational intent shapes distribution within eligible capacity. |
| [Application visibility](#topic-7) | Service discovery identifies running services. Agent collection adds operating system and application measurements. Business applications relate dependent components. |
| [Management packs](#topic-8) | A pack describes how additional objects and metrics enter the inventory. |
| [Alert handling](#topic-9) | Conditions trigger alerts. Notification rules and outbound plug-ins determine delivery. |
| [Views and reporting](#topic-10) | A view organizes selected data, a dashboard supports interactive investigation and a report captures a repeatable presentation. |
| [Super metrics](#topic-11) | A derived metric combines measured values into a new quantity. |
| [Log event monitoring](#topic-12) | Content packs help interpret logs, queries identify events and alert rules define actionable frequency. |
| [Network monitoring](#topic-13) | Network telemetry relates observed flows to communicating workloads and topology. |
| [Fleet operations](#topic-14) | Fleet maintenance spans component versions, identity, password dependencies and certificate trust. |
| [License reconciliation](#topic-15) | License management relates product use to entitlement records. |
| [Compliance and drift](#topic-16) | A benchmark evaluates expected controls. Drift compares settings against a baseline. User auditing provides access evidence. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [Operations troubleshooting · HOL-2711-02-VCF-L](https://blogs.vmware.com/hol/2026/09/the-next-generation-of-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Use a reported symptom to choose a time window, compare dependent objects and write a testable hypothesis. September 2026 crosswalk to VCF 9.1. Some earlier exercises were combined. Verify the selected module and compare procedures with the exam baseline. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
| [VCF 9.0 platform, Automation and Operations lab outlines](https://blogs.vmware.com/cloud-foundation/2025/06/19/vmware-cloud-foundation-9-0-hands-on-labs-dive-in-and-unlock-your-potential/) | Public VMware article with links to guided labs. Check registration and current catalog access. Select the matching module on installer and VPC design, tenant provisioning, vSAN monitoring or Supervisor. Document how you would verify one state change. June 2025 guide. Original labs were advertised as free. Find replacements in the September 2026 crosswalk. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
| [vSphere performance workshop · HOL-2637-09-VCF-L](https://blogs.vmware.com/cloud-foundation/2025/08/18/new-performance-hands-on-labs-for-vcf-9-0-at-vmware-explore-2025/) | Public VMware article with links to guided labs. Check registration and current catalog access. Compare a workload benchmark with host-level esxtop readings. Decide which observation could isolate a slow storage path. August 2025 outline. Look for the successor HOL-2704-03-VCF-L and confirm current contents. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
