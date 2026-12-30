---
exam_code: NCA
vendor_id: nutanix
official_blueprint: https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-associate
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# NCA Nutanix Certified Associate Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The [official NCA 7.5 page](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-associate) is authoritative. This guide records its public objectives and gives paper-based study prompts. It does not validate current product behavior or replace the official blueprint.

> **About related items:** Supporting fundamentals help interpret the listed platform tasks. They do not add objectives to the official outline.

The issuer describes NCA 7.5 as an associate exam covering awareness of Nutanix products and use cases, Prism navigation, basic operational tasks, and interpreting platform health. The page lists 50 multiple-choice questions and a 90-minute limit; these logistics are **VERIFY CURRENT** before scheduling. The issuer recommends Nutanix Hybrid Cloud Fundamentals (NHCF), but does not state that course is mandatory.

The badge description on the same page says “Multicloud Infrastructure,” which appears broader than the NCA title. Use the title, NCA code, body and objective list as the identity evidence; keep the badge wording as a page metadata discrepancy.

> **Related item:** Basic virtualization, networking and storage knowledge helps explain the product and platform tasks named in the NCA objectives; treat those fundamentals as supporting knowledge unless the official outline explicitly names them.

## Objective map

| Official section | Public topics | Study check |
|---|---|---|
| Recognize Nutanix Solutions and Tools | NCI and non-NCI solutions, use cases, features and Nutanix tools | For a fictional support request, name the product family that appears relevant and what additional evidence would distinguish it from a neighboring service. |
| Describe Nutanix Platform Administration | VM tasks, virtual networking, storage operations and licensing tasks | Draw the objects and decisions involved in a basic VM request. Separate compute, network, storage and entitlement questions. |
| Describe Cluster Configuration and Maintenance | Valid cluster options; hardware and software maintenance tasks | Build a pre-maintenance checklist that captures compatibility, health, capacity and rollback evidence without assuming a particular UI workflow. |
| Demonstrate and Understand Platform Health and Monitoring | Health checks, alerts/events, support functions and workload performance | Given a fictional alert and workload symptom, identify what to inspect, what to record, and when to escalate. |

## How to study the visible scope

Use the [official English blueprint](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-associate) beside current Nutanix documentation. For each listed topic, write one explanation in your own words, one decision between two plausible options, and one piece of evidence you would inspect. Keep the task at associate level: recognize purpose, navigate information, and perform basic operations. Do not import NCP-MCI topics unless the NCA source also names them.

**Known gap:** the issuer page is a high-level objective list. Detailed procedures, supported versions, current interface steps and troubleshooting outcomes need release-matched first-party documentation. This guide does not claim those details are verified.

### Worked interpretation: health versus performance

Suppose a fictional dashboard shows a warning and one application reports slower responses. The warning establishes that an event needs interpretation; it does not establish that the warning caused the latency. First record the affected object and time range, then compare workload observations with nearby alerts/events and the health-check results. If the evidence does not line up in time or scope, keep the causes separate and collect the support information needed for escalation. This reasoning aligns to the issuer's health, alert/event, support and workload-performance objectives; the exact screens and diagnostic rules depend on the current release.

**Answer check:** A sound conclusion names the evidence still needed, not a guessed root cause. Do not treat “cluster healthy” as proof that a particular workload performs well, or a workload symptom as proof that the cluster is unhealthy.

### Worked interpretation: basic administration request

A fictional team asks for a VM with a specific network and data volume. Split the request into four checks: the VM task and owner, the intended virtual network, the storage operation and capacity/placement evidence, and any licensing question. Each maps to a separate topic listed by the issuer. A missing network or storage decision is a requirements gap; it cannot be answered by choosing a VM size alone.

**Answer check:** Keep the request incomplete until every dependency has an owner and evidence. This is a planning model, not a verified Nutanix UI workflow.

## Independent tabletop practice

An imaginary operations ticket reports that a VM is slow and a cluster has a new warning. List the distinct questions you would ask about workload performance, platform health, recent events and support evidence. Do not infer a cause from the warning alone. No Nutanix system was accessed.

## Scenario checks and exam distinctions

### Translate a support request into platform decisions

A fictional library's computer lab asks for a small VM to host a testing application. The support operator should know how to read Prism for the relevant cluster and VM state, locate the intended network and storage resources, and identify which changes require a reviewer or platform administrator. Do not treat an available host as proof of a complete VM request: CPU, memory, storage, network, entitlement and permissions address different requirements. The [NCA issuer page](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-associate) and [Hybrid Cloud Fundamentals course](https://www.nutanix.com/support-services/training-certification/training/course-details-nutanix-hybrid-cloud-fundamentals) frame these as product recognition, basic administration, maintenance and monitoring.

Use a simple triage pattern: record the affected VM/cluster, symptom and time, then look at platform state, alerts, event history and resource metrics. A slow application can have an internal bottleneck while the infrastructure is healthy. Before planned host or software maintenance, identify health, capacity, workload impact, compatible update path and the operator's authority. Practice on paper or an approved disposable environment; do not initiate a cluster update just to learn the interface.

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. A VM is requested with four vCPUs but no network or storage requirements. Is the request complete?
2. The cluster appears healthy while only one application is slow. Which scope should be inspected before blaming the whole cluster?
3. An operator sees a platform alert. What context distinguishes an alert from a confirmed service outage?
4. A VM is running, but a user cannot reach its application. Does its power state prove connectivity?
5. A maintenance task requires taking one host out of service. What information should the operator obtain before approving work?
6. An operator can view a VM but cannot change its configuration. Is that necessarily a product failure?
7. A team asks for shared files rather than a virtual machine disk. What storage distinction should be discussed?

### Answer checkpoints

1. No. Compute allocation alone does not specify workload placement, required virtual network, persistent storage or ownership. Obtain these requirements and verify appropriate access/capacity.
2. Inspect the affected workload's time range, CPU/memory/storage/network indicators and related alerts. Evaluate wide infrastructure symptoms separately; one workload can be slow without cluster-wide failure.
3. Identify affected object, timestamp, severity, underlying event and current status. Corroborate with observable service impact; neither an alert alone nor clearing it establishes the application's state.
4. No. Inspect approved virtual network configuration, address/route/security path and application listener with the responsible owner. A powered-on VM can still be unregistered or unreachable.
5. Check health, surviving capacity, workload migration/placement, active tasks, supported maintenance path and recovery plan. Escalate if required authorization or evidence is missing.
6. No. Role-based access may deliberately permit observation but not modification. Confirm authorized permissions and request approved changes rather than circumventing controls.
7. Shared file services expose a filesystem to authorized clients, while VM/block storage supports disk-like access. Select storage by application and access requirements, not by superficial capacity equivalence.

### Distinctions to explain without notes

- Cluster health versus workload health; alert versus confirmed user impact.
- VM power state versus network reachability; resource allocation versus authorization.
- Compute, storage and network responsibilities; hardware maintenance versus workload change.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| Nutanix Cloud Infrastructure (NCI) | A platform family named by the issuer; confirm exact products and capabilities against current documentation. |
| Prism | The platform interface named in the exam description; objective scope includes navigation and interpreting information. |
| Cluster health | Evidence about platform condition that should be interpreted with alerts, events and workload context. |
| Workload performance | Observations about a workload; the issuer expects candidates to review and interpret performance. |
| Maintenance task | A planned hardware or software operation whose prerequisites and evidence must be identified. |

## Places to learn

This curated starting point is not a complete list. **VERIFY CURRENT** access, versions and durations.

| Resource | Access | Estimated time |
|---|---|---|
| [Official NCA objectives and NHCF link](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-associate) | Public issuer page; NHCF is recommended preparation, not stated as mandatory. Current enrollment terms were not verified. | About 20–40 minutes to mark unfamiliar objectives (library estimate). |
| [Nutanix Hybrid Cloud Fundamentals (NHCF)](https://www.nutanix.com/support-services/training-certification/training/course-details-nutanix-hybrid-cloud-fundamentals) | Official course page lists NCA as related. Self-paced or instructor-led with guided labs; the instructor-led option includes a voucher. Course page states 16 hours self-paced, while Nutanix University overview lists 14h 35m. | 16 hours self-paced or 2 days instructor-led (course page; duration differs on University overview). |
| [NCA Exam Prep (6.10)](https://www.nutanix.com/support-services/training-certification/training/course-details-nca-exam-prep) | Official but legacy-edition prep: course page describes NCA 6.10, two months' online access, 50+ practice questions with explanations, and a voucher. The guide covers NCA 7.5; do not assume this question set or map matches 7.5. | 1 day instructor-led; online consumption runtime not stated. |
| [Nutanix product documentation](https://portal.nutanix.com/page/documents/list) | Official documentation index. Select documentation matching the current exam and product release; some documents may require portal access. | About 20–40 minutes for one selected objective (library estimate; excludes lab time). |

## Readiness checklist

- [ ] Explain the purpose and use case of the solutions and tools named in the current blueprint.
- [ ] Separate basic VM, network, storage and licensing decisions.
- [ ] Describe what evidence informs a health, alert, event or performance interpretation.
- [ ] Check product documentation for the current release before relying on a procedure.
