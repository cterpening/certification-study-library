---
exam_code: NCP-CN
vendor_id: nutanix
official_blueprint: https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-cloud-native
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# Nutanix Certified Professional – Cloud Native Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The issuer page defines the credential and published scope. This resource uses original study prompts; it does not claim human review, exam prediction or live product validation.

> **About related items:** Product release, compatibility, implementation and operational details help explain the stated domains, but do not add to exam scope.

**Candidate context:** The issuer describes 6–12 months building/managing Kubernetes clusters and Linux, plus at least six months on a Kubernetes platform or applicable training; CKA-level knowledge is expected candidate context. Confirm exact eligibility, version and booking terms in the issuer's current exam route.

**Status and version boundary:** The page publishes NCP-CN 7.5, while a beta announcement says registration reached capacity. Beta completion and general availability are unresolved; **VERIFY CURRENT** before exam booking. The public source was reviewed 2026-12-23. Product versions and exam labels are separate axes. **VERIFY CURRENT** before using a procedure, support assertion, cloud region/SKU or schedule.

## Objective map

| Published domain | Public issuer tasks |
|---|---|
| Prepare the Environment for an NKP Deployment | Seed private registry; prepare bootstrap cluster, license tier, bastion, machine images/nodes and target-provider inputs. |
| Manage Building an NKP Cluster | Customize/deploy clusters and Kommander; apply appropriate licenses. |
| Perform Day 2 NKP Operations | Configure authentication/authorization, logging, backup/recovery, monitoring, autoscaling and lifecycle management. |
| Conduct NKP Fleet Management | Configure workspaces/projects/platform apps; deploy, attach, detach and delete workload clusters. |

The table follows the public issuer page or EBG. This limited guide does not claim hidden scoring criteria or coverage beyond that map.

## Study approach

For every task, make a one-page evidence card: the scenario; required assumptions; decision; dependencies; observable success evidence; failure signal; and current source/version. Compare alternatives only when the issuer task calls for it. Keep the exam domain and the product explanation separate. The exercises below are paper-based; no Nutanix product, cloud tenant, exam or lab was accessed.

## Domain study checks

### Prepare the environment

Build a preflight checklist for private registry reachability, bootstrap cluster, license tier, bastion, machine image/node readiness and target-provider inputs. Identify which platform team owns each dependency and the evidence of readiness. A failed pull can look like a cluster issue when registry trust or credentials are wrong.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Build NKP cluster

Trace customization inputs to cluster deployment and Kommander configuration, including licenses. Keep bootstrap, management and workload clusters distinct in a diagram. Validate control-plane health and node readiness before proceeding; a successful management-plane install does not prove a workload can schedule.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Day 2 operations

Separate authentication/authorization, logging, backup/recovery, monitoring, autoscaling and lifecycle tasks. For each, define the signal and recovery boundary; backup success and cluster health are separate. Coordinate Kubernetes, NKP and provider versions because these are not interchangeable version labels.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Fleet management

Use workspaces/projects to reason about cluster and workload ownership. Practice the lifecycle consequences of deploy, attach, detach and delete, including what happens to apps, credentials and monitoring. A detach can leave resources running; a delete may remove them, so confirm intent and impact first.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.
## Applied review exercise

Scenario: a fictional platform team cannot pull an image after preparing an NKP workload cluster. Separate registry DNS/reachability, trust, credentials, image reference and workload scheduling as hypotheses. For each, name an observation that would distinguish it. After a cluster is available, map one workspace/project to a workload cluster and state the evidence needed before detach or delete. Do not invent command syntax; verify it against the exact NKP release.

## Technical context

The [NKP 2.18 technical documentation](https://portal.nutanix.com/page/documents/details?targetId=Nutanix-Kubernetes-Platform-v2_18%3Atop-cluster-statuses-r.html) supports current product-context study; it does not establish the exam map or the expected product baseline for NCP-CN 7.5. Release, licensing, topology, provider region and integrations can change. **VERIFY CURRENT** against the relevant support matrix and release notes. Detach and delete have different lifecycle effects; confirm the target release's documented behavior before acting rather than assuming either outcome.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| Published domain | Issuer-named scope area; task wording in the official page/EBG is controlling. |
| Success evidence | Observable state showing the intended result, not merely that a request was accepted. |
| Failure domain | A component or dependency whose loss can affect the workload or recovery path. |
| Compatibility matrix | Current supported combination of software, hardware, provider and configuration. |
| Release boundary | Exam or product version context; the two labels do not imply a shared version number. |
| **VERIFY CURRENT** | A detail that may vary by release, region, account, configuration or issuer delivery route. |
| Scope gap | Public details that are not exposed or not fully represented in this limited guide. |

## Places to learn

This curated list is a starting point, not a complete list or a requirement to use every resource. Confirm access, release and regional availability before planning.

| Resource | Access | Estimated time |
|---|---|---|
| [Official NCP-CN page](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-cloud-native) | Public issuer scope and exam/program route. Some booking details may need sign-in. | About 30–45 minutes (library estimate) to annotate its current scope and terms. |
| [NKP 2.18 cluster status documentation](https://portal.nutanix.com/page/documents/details?targetId=Nutanix-Kubernetes-Platform-v2_18%3Atop-cluster-statuses-r.html) | Current product-version context, not an NCP-CN exam map or proof of exam release alignment. Check exact release and cluster/provider support. | About 30–60 minutes for the cited topic (library estimate). |
| [Nutanix Kubernetes Platform Administration (NKPA)](https://www.nutanix.com/support-services/training-certification/training/course-details-nutanix-kubernetes-platform-administration) | Official course page explicitly lists NCP-CN as related. Self-paced or instructor-led with labs/voucher; course is NKP-specific and does not replace general Kubernetes prerequisite knowledge or the exam objective map. | 24 hours self-paced or 3 days instructor-led (provider listing). |

**Scope gap:** This is a limited review-required guide. Public pages do not expose private candidate materials or prove readiness, current regional appointment capacity, or complete product-version alignment. No recalled or live exam questions are used.
