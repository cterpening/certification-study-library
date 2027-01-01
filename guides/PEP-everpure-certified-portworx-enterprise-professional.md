---
exam_code: PEP
vendor_id: pure-storage
official_blueprint: https://support.everpuredata.com/r/certifications/exam-objectives-and-resources-for-portworx-enterprise-professional-certification
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-24
---

# Everpure Certified Portworx Enterprise Professional Study Guide

> **Independent AI-assisted resource — review required.** The official objective page and study guide are authoritative. This guide summarizes public scope and does not reproduce sample exam questions or answers.

**Version boundary:** Latest questions noted as Portworx Enterprise Version 3.4.0; earlier applicable questions remain. Exact current version and assessment terms must be verified. Product behavior, exam route and current registration must be verified against current official sources. **VERIFY CURRENT** before operational use.

## Objective map

| Published domain | Weight | Public scope |
|---|---:|---|
| [Installation](#domain-1) | 27% | Plan prerequisites and deployment; configure the installation spec; understand components and validate deployment. |
| [Volume management](#domain-2) | 17% | Provision and operate storage; snapshots, clones, migration and stateful scheduling. |
| [Operations and configuration](#domain-3) | 43% | Licensing, encryption/security, upgrades, placement, storage pools, architectures and disaster recovery. |
| [Observability and troubleshooting](#domain-4) | 13% | Monitor health, performance and alerts; diagnose cluster and storage failures. |

## Study guide

> **About related items:** `Related item:` callouts provide professional context beyond the official objective wording. They are not additional exam claims.

## Installation — 27% {#domain-1}

**Official objective focus:** Plan prerequisites and deployment; configure the installation spec; understand components and validate deployment. [Portworx Enterprise Professional public objectives](https://support.everpuredata.com/r/certifications/exam-objectives-and-resources-for-portworx-enterprise-professional-certification).

Check Kubernetes/platform version, network, devices, node resources, topology and quorum before installation. After deployment, verify cluster and node status, not only pod creation.

**Worked scenario:** A team is planning an air-gapped cluster. Validate platform and Kubernetes version, private image/chart mirror, nodes, CPU/memory, devices, network, topology labels and quorum plan before applying the installation spec. After install, inspect StorageNode and cluster status.

**Failure mode:** declaring success because operator pods exist while the storage cluster has not reached healthy quorum.

**Self-check:** Name the evidence that would show the issue is resolved, the responsible owner and one current product-version detail to verify. This is a conceptual exercise; no product procedure was executed.

**Related item:** Use the current product documentation to validate any release-specific behavior; public exam objectives do not establish that a procedure is safe for a live environment.

## Volume management — 17% {#domain-2}

**Official objective focus:** Provision and operate storage; snapshots, clones, migration and stateful scheduling. [Portworx Enterprise Professional public objectives](https://support.everpuredata.com/r/certifications/exam-objectives-and-resources-for-portworx-enterprise-professional-certification).

Match access mode, replication and reclaim behavior to the workload. Test restore and application consistency; a successful PVC bind does not prove the application’s recovery goal.

**Worked scenario:** A workload needs persistent volumes shared by several pods. Compare access mode, StorageClass, replication and reclaim behavior to the app’s concurrency and recovery needs. Test a PVC lifecycle and document what happens after deletion.

**Failure mode:** assuming a bound claim proves correct data sharing or safe reclamation.

**Self-check:** Name the evidence that would show the issue is resolved, the responsible owner and one current product-version detail to verify. This is a conceptual exercise; no product procedure was executed.

## Operations and configuration — 43% {#domain-3}

**Official objective focus:** Licensing, encryption/security, upgrades, placement, storage pools, architectures and disaster recovery. [Portworx Enterprise Professional public objectives](https://support.everpuredata.com/r/certifications/exam-objectives-and-resources-for-portworx-enterprise-professional-certification).

Treat security and DR as architecture decisions with explicit credentials, failure domains and recovery objectives. Validate the chosen procedure against current product docs before execution.

**Worked scenario:** A cluster has encrypted volumes and a planned node change. Confirm key/secret ownership, PX-Security state, maintenance impact and recovery path. For DR, verify ClusterPair state and choose asynchronous or Metro based on latency and data-loss objectives.

**Failure mode:** rotating a cluster-wide key or initiating failover without checking existing volume and application implications.

**Self-check:** Name the evidence that would show the issue is resolved, the responsible owner and one current product-version detail to verify. This is a conceptual exercise; no product procedure was executed.

## Observability and troubleshooting — 13% {#domain-4}

**Official objective focus:** Monitor health, performance and alerts; diagnose cluster and storage failures. [Portworx Enterprise Professional public objectives](https://support.everpuredata.com/r/certifications/exam-objectives-and-resources-for-portworx-enterprise-professional-certification).

Correlate Kubernetes events, Portworx state, capacity and logs. Start with read-only evidence collection; do not restart or modify a production cluster based on a single signal.

**Worked scenario:** A stateful application is slow and a pool approaches capacity. Correlate Kubernetes events, Portworx status, volume placement, node/pool capacity and Prometheus trends. Collect logs and identify whether the bottleneck is a device, network, quorum, placement or application.

**Failure mode:** restarting a component based on one dashboard signal without preserving diagnostic evidence.

**Self-check:** Name the evidence that would show the issue is resolved, the responsible owner and one current product-version detail to verify. This is a conceptual exercise; no product procedure was executed.


## Applied learning and worked example

Synthetic cluster has three independent eligible storage nodes, a workload requests a 100 GiB logical volume and three replicas. Simplified raw replica allocation is 300 GiB before metadata, overhead, reserve, compression and snapshots; cannot equate requested size to actual available capacity or guarantee three distinct site failures. With only two eligible nodes, strict placement may be unsatisfiable; inspect scheduling/provisioning events and topology before redesign.

**Evidence boundary (December 31, 2026):** Direct exact objective scope opened; added safe storage/operations examples and original checks. Sources: [current StorageClass reference](https://docs.portworx.com/portworx-enterprise/reference/storageclass), [storage pool concepts](https://docs.portworx.com/portworx-enterprise/concepts/storage-pools).

## Scenario checks and exam distinctions

Original learning questions, not real or recalled exam items.

1. Operator pods are Running but StorageNode status reports unavailable storage. Is installation accepted?

    **Answer:** No; verify storage cluster health/quorum and representative volume provisioning, not only pod lifecycle.

2. Air-gapped nodes cannot pull images. What should pre-install planning establish?

    **Answer:** Compatible offline artifacts/mirror, dependencies, supported release, credentials, network reachability, resource and device readiness.

3. PVC is Bound and app pods are rescheduled onto several hosts; multiple writers fail. What should be compared?

    **Answer:** Application concurrency requirements, access mode, StorageClass/provisioner behavior, mount support and actual identity/placement.

4. A 100 GiB volume requests 3 replicas; what capacity should you plan in the simple model?

    **Answer:** 300 GiB replica space before other overhead or optimizations; verify actual eligible capacity and failure domains.

5. Deleting a PVC with reclaimPolicy Retain means what at the policy level?

    **Answer:** Released storage is retained instead of automatically deleted; verify actual workflow and ownership for final cleanup and recovery.

6. A high priority_io tier did not deliver expected bandwidth. Why?

    **Answer:** Tier expresses a provisioning preference and isn't a guarantee of runtime throughput; measure pool, device, network and application bottlenecks.

7. A replicated volume has all copies in a common failure domain. What's the limitation?

    **Answer:** Copy count alone doesn't establish site/rack isolation. Validate actual placement and support against recovery goals.

8. A rising pool utilization chart coincides with slow stateful workloads. Should you restart storage components?

    **Answer:** Not based on this alone; correlate PVC events, volume placement, pool/node/device metrics and logs, then choose a supported approved action.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [objective weight](#domain-1) | Issuer-published relative domain value; preserve the source figure and its limitations. |
| [failure domain](#domain-1) | Components likely to be affected by a shared event. |
| [baseline](#domain-1) | Measured reference used for comparison. |
| [assumption](#domain-1) | Condition accepted for analysis that still requires confirmation. |
| [evidence](#domain-1) | Observed information supporting a conclusion. |
| [rollback](#domain-2) | Planned way to return to a known state if a change fails. |
| [version boundary](#domain-2) | Product releases named by issuer as relevant to newly added exam questions. |
| [recovery objective](#domain-2) | Business-defined target for data loss or restoration time. |
| [validation](#domain-2) | Evidence that a configuration or result meets its stated requirement. |
| [least privilege](#domain-2) | Access limited to the permissions needed for a defined task. |
| [trade-off](#domain-3) | Choice balancing competing requirements. |
| [telemetry](#domain-3) | Measurements and events used to observe system behavior. |
| [capacity](#domain-3) | Available resource relative to current and expected demand. |
| [latency](#domain-3) | Time taken for a request or operation. |
| [throughput](#domain-3) | Amount of work or data completed per unit time. |
| [availability](#domain-4) | Ability to provide a service when needed. |
| [change window](#domain-4) | Approved time and conditions for a planned change. |
| [dependency](#domain-4) | Relationship that can affect sequencing, behavior or outcome. |
| [identity](#domain-4) | Principal or service account whose actions are authenticated. |
| [access policy](#domain-4) | Rule governing whether a request is permitted. |

## Places to learn

This is a curated starting point, not a complete list. The official prep route is account/subscription-gated; the public PDF may lag behind the signed-in course listing.

| Resource | Access | Estimated time |
|---|---|---|
| [Portworx Enterprise Professional Prep Course](https://support.everpuredata.com/r/certifications/study-resources-for-portworx-enterprise-professional-certification?contentId=3Qs~uMBwX5sHOV9Y~RcfAw) | Official study-resources page routes candidates to Everpure Academy → Browse Topics → IT Professional Certifications. Partner/customer access uses Pure1; employees use Okta. | Not stated on the resource page. |
| [PEP course description](https://www.everpuredata.com/content/dam/pdf/en/certifications/cf-portworx-enterprise-professional-prep.pdf) | Official course description with instructor-guided labs covering install, operations, backup/restore, DR, upgrades, observability, security and troubleshooting. Confirm current course version in Academy. | ILT 3 days; vILT 3 days; on-demand 4.1 hours, as listed in the public description. |
| [PEP objectives and commonly referenced documentation](https://support.everpuredata.com/r/certifications/exam-objectives-and-commonly-referenced-documentation-for-portworx-enterprise-professional-certification) | Public weighted objective map plus release-specific Portworx documentation. Product docs may be newer than exam question baselines. | About 45–75 minutes to map a learning gap (library estimate). |

No exact O’Reilly, Pluralsight or Sander van Vugt PEP course was found. **VERIFY CURRENT** Academy access, course PDF/current version and Portworx release-specific behavior directly with Everpure.