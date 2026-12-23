---
exam_code: D-MSS-DS-23
vendor_id: dell
official_blueprint: https://learning.dell.com/content/dell/en-us/home/certification-overview/available-exams.html?exam=D-MSS-DS-23
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# Dell Midrange Storage Solutions Design Study Guide

> **Independent AI-assisted resource — limited guide, review required.** This guide follows the issuer's D-MSS-DS-23 public map and 2023 product boundary: Unity 5.2 and PowerStore 3.0. Current product documents are supplemental and must not be read as rewriting that exam scope. Dell's listing is visible, but regional appointment availability is unverified.

**Exam context:** Dell's [exact exam listing](https://learning.dell.com/content/dell/en-us/home/certification-overview/available-exams.html?exam=D-MSS-DS-23) and [exam description](https://learning.dell.com/content/dam/dell-emc/documents/en-english/D-MSS-DS-23-Design_Midrange_Exam.pdf) publish three domains: Midrange Storage Solutions Best Practice (36%), Planning, Sizing and Design (40%), and Midrange Sizing Solutions (24%). The public exam description names Unity 5.2 and PowerStore 3.0. Treat these as assessment-era references, not current support recommendations. No formal prior certification requirement was stated; the issuer describes experience and/or recommended preparation as useful. Confirm current exam eligibility and scheduling with Dell.

## Published objective map

| Domain | Published tasks | Guide sections |
|---|---|---|
| Midrange Storage Solutions Best Practice (36%) | System configuration and upgrades; backend connectivity; drive configuration; networking performance and front-end connectivity; pools, RAID, capacity and resource use; data reduction, snapshots, thin clones, replication and cluster migration; host application configuration, including AppsON. | [Best practice](#midrange-storage-solutions-best-practice-36); [Block and file provisioning concepts](#midrange-storage-solutions-best-practice-36); [Sizing](#midrange-sizing-solutions-24). |
| Planning, Sizing and Design (40%) | Sales engagement planning/sizing/design phases; site evaluation and remediation; performance parameters, environmental limits and workload characterization; migration and data-protection planning. | [Planning, sizing and design](#planning-sizing-and-design-40); [Best practice](#midrange-storage-solutions-best-practice-36). |
| Midrange Sizing Solutions (24%) | Unity Midrange Sizer and PowerStore PowerSizer methods and deliverables. | [Midrange sizing](#midrange-sizing-solutions-24). |

This task crosswalk follows the public 2023 exam PDF; no unweighted or version-specific task has been inferred.

> **About related items:** Current product, standards and training references provide useful context around an objective, but only the Dell exam map defines tested scope.

## Midrange Storage Solutions Best Practice (36%)

Begin with the workload and service outcome rather than a product name. Gather I/O size and mix, read/write ratio, concurrency, growth, latency sensitivity, capacity, availability targets and recovery needs. Establish which measurements are observed, which are forecasts, and which are constraints. Separate a business requirement such as “restore the service within four hours” from an architecture choice such as synchronous replication.

Map host access to the intended data service. Block storage presents addressable volumes to hosts; file storage presents shared namespace and file protocols. Unified platforms can support both, but their controllers, network paths and protection behavior remain release and model dependent. Dell's [Unity NAS overview](https://www.dell.com/en-us/infohub/articles/dell-unity-nas-capabilities) describes one Unity file architecture; the [PowerStore replication overview](https://www.dell.com/en-us/infohub/articles/dell-powerstore-replication-technologies) describes current PowerStore resource and replication distinctions. Neither page changes the 2023 exam baseline.

Best practice is to make design decisions traceable: requirement → assumption → capacity/performance estimate → resource/protection choice → validation evidence. A design should identify dependencies such as host multipathing, network paths, authentication, backup targets, support boundaries and change windows. Keep model-specific compatibility and sizing decisions tied to current vendor matrices and tools; do not infer a supported configuration from a conceptual diagram.

**Decision check:** If two workloads have different recovery objectives, do not assign one protection policy by convenience. Explain the data-loss and recovery-time tradeoff, then identify the test that would show whether the selected policy meets the service target.

## Planning, Sizing and Design (40%)

Sizing is a reasoned estimate from measured workload and constraints, not a capacity guess. Collect usable and raw capacity separately, account for growth and protection copies, and state uncertainty. For performance, retain the units and observation window: IOPS describes operations per second, throughput describes bytes per second, and latency describes response time. One metric cannot stand in for the others.

Build a design with separate views for host connectivity, storage resources, data protection, management and failure domains. Check that a single component or path failure does not erase the intended redundancy. Redundant paths also need independent failure domains; two links through one switch or one power source do not provide full independence. State which assumptions rely on exact model, software version, drives, licenses or external infrastructure.

Use Dell's [PowerStore data-efficiency overview](https://www.dell.com/en-us/infohub/articles/dell-powerstore-data-efficiencies) and [PowerStore Manager overview](https://www.dell.com/en-us/infohub/articles/dell-powerstore-manager-overview-1) for present-day concepts and release-aware context. Those pages include behavior from later releases. PowerStoreOS 4.x capabilities, later synchronous/Metro replication, current interface flows and new platform support must not be attributed to the exam's PowerStore 3.0 baseline without a matching 3.0 source.

**Synthetic sizing exercise:** A fictional application needs 18 TiB usable, 25% annual growth for three years, a 15-minute recovery point, and a 2-hour recovery time. Calculate a simple growth envelope, then list the missing inputs needed before selecting a platform: workload profile, retention, copies, efficiency assumptions, host paths, network distance and restore-test evidence. The arithmetic is only a planning prompt, not a Dell sizing result.

## Midrange Sizing Solutions (24%)

Separate workload characterization from platform selection. Record peak and typical I/O, read/write pattern, block size, concurrency, latency, data reduction assumptions, capacity growth and protection overhead. Averages can hide bursts; use a representative interval and disclose how it was collected. If test data is synthetic, label it and avoid presenting it as production demand.

Compare candidate architectures against the same workload and service constraints. Ask whether the design can meet performance, capacity, availability and recovery needs together. An option that meets capacity but misses latency is not an acceptable fit. An efficiency ratio is an estimate whose result depends on data, workload, software and measurement method; do not use a marketing ratio as guaranteed usable capacity.

For a design review, state what evidence could change the choice: updated workload traces, a different retention policy, a revised growth forecast, a new host platform or a changed recovery objective. If the model/version matrix or sizing tool is not available, record the assumption and defer final configuration to Dell's current sizing process.

**Review check:** A reviewer should be able to follow each major decision back to a requirement, source or assumption. They should also be able to identify which figures are measured, calculated, vendor-estimated or unresolved.

## Readiness checks

- Explain how the 36/40/24 weight split should guide preparation without treating weights as a guaranteed question count.
- Translate a workload profile into separate performance, capacity, protection and availability requirements.
- Distinguish block and file access and identify a host/network dependency for each.
- Explain IOPS, throughput, latency and usable capacity with units and measurement context.
- Compare snapshots, replication, backup and migration by purpose and recovery evidence.
- Identify when a capacity-efficiency assumption needs measured validation.
- Keep Unity 5.2 and PowerStore 3.0 exam context separate from later product capabilities.
- State what additional evidence is needed before a platform-specific bill of materials or supported design is approved.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Workload profile](#planning-sizing-and-design-40) | Observed or forecast characteristics used to size a system. |
| [IOPS](#planning-sizing-and-design-40) | Input/output operations completed per second during a stated interval. |
| [Throughput](#planning-sizing-and-design-40) | Data transferred per unit of time, usually expressed in bytes per second. |
| [Latency](#planning-sizing-and-design-40) | Time taken for an operation to complete. |
| [Read/write ratio](#planning-sizing-and-design-40) | The workload's distribution of read and write operations. |
| [Block storage](#midrange-storage-solutions-best-practice-36) | Host-addressable storage presented as logical blocks or volumes. |
| [File storage](#midrange-storage-solutions-best-practice-36) | Data access through files and shared directory namespaces. |
| [Unified storage](#midrange-storage-solutions-best-practice-36) | A platform supporting more than one storage access model. |
| [Host](#midrange-storage-solutions-best-practice-36) | A server or system that consumes storage resources. |
| [Multipathing](#planning-sizing-and-design-40) | Using multiple paths between a host and storage for resilience or load distribution. |
| [Storage pool](#planning-sizing-and-design-40) | A managed group of capacity from which storage resources are allocated. |
| [Volume](#midrange-storage-solutions-best-practice-36) | A block storage resource presented to a host. |
| [Namespace](#midrange-storage-solutions-best-practice-36) | A structured view of files and directories available to clients. |
| [Usable capacity](#planning-sizing-and-design-40) | Capacity available to workload after platform and protection overhead. |
| [Raw capacity](#planning-sizing-and-design-40) | Total physical media capacity before system overhead and protection. |
| [Capacity growth](#planning-sizing-and-design-40) | Expected increase in consumed capacity over a defined period. |
| [Thin provisioning](#midrange-sizing-solutions-24) | Allocating logical capacity ahead of physical consumption. |
| [Data reduction](#midrange-sizing-solutions-24) | Space savings from methods such as compression or deduplication. |
| [Efficiency ratio](#midrange-sizing-solutions-24) | An estimate comparing logical data to consumed physical capacity. |
| [Snapshot](#midrange-storage-solutions-best-practice-36) | A point-in-time representation used for recovery or other supported purposes. |
| [Replication](#midrange-storage-solutions-best-practice-36) | Maintaining a copy of data at another location or resource. |
| [Backup](#midrange-storage-solutions-best-practice-36) | A retained recovery copy designed for restore after loss or corruption. |
| [Migration](#midrange-storage-solutions-best-practice-36) | Moving data between systems or storage locations. |
| [RPO](#midrange-storage-solutions-best-practice-36) | Recovery point objective: the acceptable amount of data loss measured in time. |
| [RTO](#midrange-storage-solutions-best-practice-36) | Recovery time objective: the target time to restore a service. |
| [Protection policy](#midrange-storage-solutions-best-practice-36) | A set of rules defining data protection behavior and schedule. |
| [Retention](#midrange-storage-solutions-best-practice-36) | How long protected copies or records are kept. |
| [Failure domain](#planning-sizing-and-design-40) | A component or boundary whose failure can affect a set of resources. |
| [Redundancy](#planning-sizing-and-design-40) | Duplication intended to preserve service when a component fails. |
| [Availability](#midrange-storage-solutions-best-practice-36) | The degree to which a service is ready for use when needed. |
| [Growth envelope](#midrange-sizing-solutions-24) | A planning estimate of future capacity need under stated assumptions. |
| [Workload trace](#midrange-sizing-solutions-24) | Time-series observations of application I/O behavior. |
| [Performance constraint](#planning-sizing-and-design-40) | A limit such as response-time target or throughput requirement. |
| [Compatibility matrix](#planning-sizing-and-design-40) | Vendor evidence identifying supported combinations of components and versions. |
| [Design assumption](#planning-sizing-and-design-40) | An unverified input used provisionally in a design decision. |

## Places to learn

This curated starting point is not a complete list or a requirement to consume every resource.

- **Estimated time: about 20–35 minutes** (guide estimate) — [Dell exam description](https://learning.dell.com/content/dam/dell-emc/documents/en-english/D-MSS-DS-23-Design_Midrange_Exam.pdf) — about 20–35 minutes to map the three weighted domains and 2023 product baseline; estimate based on reading the PDF, not course runtime.
- **Estimated time: 1 hour 30 minutes** (issuer-listed course runtime) — [Dell Midrange Storage Solution Design course record](https://learning.dell.com/content/dell/en-us/home/store/search/course-details.html?courseID=ESSTGD04959) — issuer lists 1 hour 30 minutes on demand; paid/account access and current availability need verification.
- **Estimated time: 4 hours** (issuer-listed course runtime) — [Dell Midrange Storage Performance Planning course record](https://learning.dell.com/content/dell/en-us/home/store/search/course-details.html?courseID=ESSTGD05299) — issuer lists four hours on demand; paid/account access and current availability need verification. The two course records together provide about 5.5 hours of stated runtime, but are optional preparation.
- **Estimated time: about 60–90 minutes** (guide estimate) — [PowerStore documentation and videos hub](https://www.dell.com/support/kbdoc/en-us/000130110/powerstore-info-hub-product-documentation-videos) — about 60–90 minutes to locate and compare current release-specific topics; estimated navigation/reading time. Current docs are supplemental, not the PowerStore 3.0 exam baseline.
- **Estimated time: about 45–75 minutes** (guide estimate) — [Unity documentation hub](https://www.dell.com/support/kbdoc/en-us/000126652/dell-emc-unity-info-hub-product-documents-and-information) — about 45–75 minutes to review architecture and release-matrix references; estimate only. Verify the exact Unity release before applying technical steps.

**Exam integrity:** No recalled questions or answers are included. Examples use invented workloads and requirements.
