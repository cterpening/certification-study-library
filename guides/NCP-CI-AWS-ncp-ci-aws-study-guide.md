---
exam_code: NCP-CI-AWS
vendor_id: nutanix
official_blueprint: https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-cloud-integration-aws
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# Nutanix Certified Professional – Cloud Integration – AWS Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The issuer page defines the credential and published scope. This resource uses original study prompts; it does not claim human review, exam prediction or live product validation.

> **About related items:** Product release, compatibility, implementation and operational details help explain the stated domains, but do not add to exam scope.

**Candidate context:** The issuer describes about two years general IT, 12 months with Nutanix and six months using AWS as candidate experience. Confirm exact eligibility, version and booking terms in the issuer's current exam route.

**Status and version boundary:** The official 6.10 EBG is the strongest objective baseline found. Confirm current registration/version; older 6.7 beta references are historical. AWS resources, regions, quotas and IAM change. The public source was reviewed 2026-12-23. Product versions and exam labels are separate axes. **VERIFY CURRENT** before using a procedure, support assertion, cloud region/SKU or schedule.

## Objective map

| Published domain | Public issuer tasks |
|---|---|
| Prepare AWS environment | Prepare the cloud environment, subscribe to NC2, determine implementation requirements and identify networking needs. |
| Deploy NC2 on AWS | Deploy a cloud cluster, configure provider networking and troubleshoot deployment. |
| Configure NC2 on AWS | Configure cloud networking/security and troubleshoot connectivity. |
| Manage NC2 on AWS | Identify node/cluster tasks and monitor cluster/cloud resource health. |

The table follows the public issuer page or EBG. This limited guide does not claim hidden scoring criteria or coverage beyond that map.

## Study approach

For every task, make a one-page evidence card: the scenario; required assumptions; decision; dependencies; observable success evidence; failure signal; and current source/version. Compare alternatives only when the issuer task calls for it. Keep the exam domain and the product explanation separate. The exercises below are paper-based; no Nutanix product, cloud tenant, exam or lab was accessed.

## Domain study checks

### Prepare AWS environment

Treat AWS account/subscription, NC2 service access, region/AZ, quotas, IAM, VPC/DNS and network prerequisites as distinct checks. Record current limits and owners; these change over time. A missing quota or permission may appear as deployment failure after cluster creation starts.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Deploy cluster

Plan cluster topology and provider networking from supported region/instance inputs. Verify each precondition before provisioning and compare deployment output with intended resources. Do not copy fixed instance families or region lists from an old guide.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Configure and troubleshoot

Trace management, data and cluster paths across AWS and Nutanix. Compare security groups/routes and Nutanix networking separately; validate DNS and reachability end-to-end. A working cloud console does not prove cluster-to-provider connectivity.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Manage and monitor

Track cluster and cloud-resource health, node operations, capacity and provider-side events together. Define which team owns each signal and escalation. AWS billing/quotas and supported bare-metal availability are dynamic; verify current official matrices.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.
## Applied review exercise

Scenario: a fictional team plans an NC2 cluster in one AWS region. Before deployment, make a dependency sheet for service access, account/IAM, region and availability zones, quotas, VPC/subnets, DNS, routes and supported node configuration. Mark an owner and current official evidence for every prerequisite. After a simulated deployment, compare intended with observed cloud resources, then trace a failed workload connection from endpoint through Nutanix and AWS paths. Do not assume a particular region, SKU or command.

## Technical context

The [official technical documentation](https://portal.nutanix.com/page/documents/details?targetId=Nutanix-Clusters-AWS%3Aaws-clusters-aws-requirements-c.html) supports one product-context area; it does not establish the exam map. Release, licensing, topology, provider region and integrations can change. **VERIFY CURRENT** against the relevant support matrix and release notes. Official NC2 AWS Administration course page states 16-hour self-paced training; paid seat and region. Course detail references older 6.7 exam content, so do not treat it as exact 6.10 alignment.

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
| [Official NCP-CI-AWS page](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-cloud-integration-aws) | Public issuer scope and exam/program route. Some booking details may need sign-in. | About 30–45 minutes (library estimate) to annotate its current scope and terms. |
| [Official product documentation](https://portal.nutanix.com/page/documents/details?targetId=Nutanix-Clusters-AWS%3Aaws-clusters-aws-requirements-c.html) | First-party product context; version and access may vary. It is not a blueprint. | About 30–60 minutes (library estimate) to read the relevant topic and record dependencies. |
| [NC2 on AWS Administration (NC2A-AWS)](https://www.nutanix.com/support-services/training-certification/training/course-details-nutanix-cloud-clusters-on-aws-administration-nc2a-aws) | Official course page lists 16-hour self-paced training and lab demonstrations; the current 6.10 blueprint recommends this course. The course page's audience text still names 6.7, so preserve the edition mismatch; course is directly recommended but not complete objective proof. | 16 hours self-paced (provider listing), plus about 20–40 minutes to review access and prerequisites (library estimate). |

**Scope gap:** This is a limited review-required guide. Public pages do not expose private candidate materials or prove readiness, current regional appointment capacity, or complete product-version alignment. No recalled or live exam questions are used.
