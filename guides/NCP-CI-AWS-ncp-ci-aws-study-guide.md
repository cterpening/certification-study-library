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

## Scenario checks and exam distinctions

### Establish AWS integration boundaries before migration

A fictional engineering firm deploys NC2 on AWS to add capacity without abandoning its current infrastructure operating model. The [official NC2 AWS exam page](https://www.nutanix.com/support-services/training-certification/certifications/certification-details-nutanix-certified-professional-cloud-integration-aws) covers preparing, deploying, configuring and managing NC2; the [NC2A-AWS course](https://www.nutanix.com/support-services/training-certification/training/course-details-nutanix-cloud-clusters-on-aws-administration-nc2a-aws) provides the vendor preparation route. **VERIFY CURRENT** region, instance requirements, network dependencies, service onboarding, IAM and limits using current documentation; the paper design makes no assertion about exact AWS instance or connectivity requirements.

Before creating a cluster, define the AWS account/control prerequisites, approved VPC connectivity and address allocations, cost baseline, node lifecycle and monitoring ownership. Establish the management reachability and separately demonstrate intended workload communication to a service in another authorized network. Identify route/security behavior on each leg rather than assuming a functioning VPC implies every application path works.

| Observation | Next diagnostic |
|---|---|
| Creation denied | AWS identity/permissions and requested resource scope |
| Creation pending or rejected for capacity | Supported configuration, quota and actual availability |
| One direction of traffic fails | Address/route/return route and stateful/stateless policy on each boundary |
| Node looks healthy but service slow | Workload, network and storage performance under representative demand |

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. The cloud deployment service cannot allocate a required resource despite successful authentication. What distinction should you investigate?
2. The AWS VPC exists, but overlapping address space makes one destination ambiguous. What is the design problem?
3. A supported configuration fails because the provider cannot place resources in the intended location. Does unused quota prove capacity?
4. A test workload can initiate a connection against a service, but responses never arrive. Where should you look?
5. The cloud cluster-management path is reachable from the operations network. Does that prove that a VM can reach its downstream service?
6. A planned node maintenance reduces available capacity. Which evidence must be checked?
7. Who needs to monitor which parts of the hybrid service after migration?

### Answer checkpoints

1. Authentication proves identity; authorization and trust policies govern permission for the requested actions. Inspect the actual principal, scope and deployment requirement before broadening access.
2. A predictable end-to-end path requires unambiguous destination routing. Inventory subnets, any translations, return routes and dependent services; adopt a supported address/connectivity design.
3. No. Quota is administrative allowance, while capacity is the provider's ability to supply a supported resource. Check both and use a permitted alternative where requirements allow.
4. Verify the source/destination tuple, forward and return route selections, connectivity component status, relevant security controls and observed transport. A successful outbound attempt does not establish return connectivity.
5. No. Management and VM/application paths can have different network, policy and identity requirements. Test the application destination from the authorized workload.
6. Cluster health, workload placement, spare CPU/memory/storage, network and dependency capacity, supported maintenance sequencing and rollback. Confirm surviving resources actually fit workload requirements.
7. Assign cloud resource/connection/account health and Nutanix cluster/node/workload monitoring, plus service owner verification, alert escalation and spend review. Coverage requires coordination, not two disconnected dashboards.

### Distinctions to explain without notes

- Account identity versus network permission; quota versus provider capacity.
- AWS VPC reachability versus workload path; forward direction versus return direction.
- Cloud resource health versus user service health; node count versus resilient workload placement.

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
