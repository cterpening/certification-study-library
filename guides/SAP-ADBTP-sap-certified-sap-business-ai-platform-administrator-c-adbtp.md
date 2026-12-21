---
exam_code: SAP-ADBTP
vendor_id: sap
official_blueprint: https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# SAP-ADBTP SAP Certified – SAP Business AI Platform Administrator (C_ADBTP) Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

The ten sections follow the recommended learning journey. SAP does not disclose the actual system task here. [Access and preparation notes](../docs/references/sap.md)

**Preparation** — Check your SAP Universal ID including a secondary email, Learning Hub subscription and remaining certification attempts.

**VERIFY CURRENT.** English. One system-based assessment activity, two hours, listed pass score 100%. Issuer code C_ADBTP. SAP-ADBTP is a local key. The SAP Business AI Platform Administrator title covers SAP BTP administration. [Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

**Scope of examples.** The product links support selected concepts. Cost checks, provisioning decisions, log interpretation and acceptance exercises are independent application examples. Verify the available tools and permissions in your subaccount.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. For published weights see the [Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Platform setup and operation](#domain-1) | — | 1 |
| [User access and authorizations](#domain-2) | — | 1 |
| [SAP Cloud Identity Services](#domain-3) | — | 1 |
| [Connectivity and Cloud Connector](#domain-4) | — | 1 |
| [Observability](#domain-5) | — | 1 |
| [DevOps cloud services](#domain-6) | — | 1 |
| [Agile projects](#domain-7) | — | 1 |
| [Configuration tooling](#domain-8) | — | 1 |
| [Terraform](#domain-9) | — | 1 |
| [Cost and consumption](#domain-10) | — | 1 |

## Platform setup and operation {#domain-1}

[Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator)

### 1 · Account structure and service allocation {#practice-1}

A global account holds commercial entitlements. Directories organize subaccounts, where teams enable environments and allocate services. Check the service plan, region and entitlement in the intended subaccount before changing a runtime. [Get Started with the Terraform Provider for BTP](https://developers.sap.com/tutorials/btp-terraform-get-started)

**Try it** — Sketch a directory with production and development subaccounts and divide a finite quota.

## User access and authorizations {#domain-2}

[Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator)

### 2 · Scoped role collections {#practice-2}

Role collections group permissions that administrators assign in a specific account context. Give a reporting analyst the relevant viewer collection at the narrowest useful scope. [Managing SAP BTP Accounts](https://learning.sap.com/courses/architecting-security-for-sap-business-technology-platform/managing-the-btp-accounts)

**Try it** — Create a matrix of two identities, their collections and the accounts where they apply.

## SAP Cloud Identity Services {#domain-3}

[Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator)

### 3 · Authentication and identity provisioning {#practice-3}

Authentication establishes who signed in. Provisioning creates or updates identity records in a target system, where assignments determine authorization. Trace the identity provider, target identity and resulting roles as separate steps. [Managing SAP BTP Accounts](https://learning.sap.com/courses/architecting-security-for-sap-business-technology-platform/managing-the-btp-accounts)

**Try it** — Compare a sample sign-in identity with a target user and its expected group mapping.

## Connectivity and Cloud Connector {#domain-4}

[Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator)

### 4 · Cloud Connector request tracing {#practice-4}

Cloud Connector links a subaccount to selected internal resources. A connected tunnel alone cannot establish whether a request reached its intended backend. Use the request time and connector audit evidence to separate routing problems from backend responses. [Monitoring Cloud Connector](https://learning.sap.com/courses/connecting-sap-btp-with-on-premise-via-cloud-connector/monitoring-cloud-connector_a84a0698-ac74-40a5-b084-064b102a722c)

**Try it** — Draw the route from a destination through the virtual mapping to an internal service and mark the logs at each boundary.

## Observability {#domain-5}

[Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator)

### 5 · Service health and application logs {#practice-5}

An operational alert identifies an affected service or process. Application logs supply request details that help explain the symptom. Start with SAP Cloud ALM for a monitored service and use SAP Cloud Logging where configured to investigate the affected interval. [Introducing SAP BTP Services for DevOps](https://learning.sap.com/courses/exploring-devops-with-sap-btp/introducing-sap-btp-services-for-devops_b6cd91b9-4ae7-43d8-8b56-793fd08fa488)

**Try it** — Align a sample alert timestamp, deployment marker and request log using one time zone.

## DevOps cloud services {#domain-6}

[Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator)

### 6 · Build and transport responsibilities {#practice-6}

SAP Continuous Integration and Delivery can build and test changes. SAP Cloud Transport Management coordinates movement of content across environments. Ensure the release process hands the tested artifact to the right transport route. [Introducing SAP BTP Services for DevOps](https://learning.sap.com/courses/exploring-devops-with-sap-btp/introducing-sap-btp-services-for-devops_b6cd91b9-4ae7-43d8-8b56-793fd08fa488)

**Try it** — Trace a sample revision through build output, transport request and import history.

## Agile projects {#domain-7}

[Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator)

### 7 · Agile delivery and feedback {#practice-7}

Small changes with explicit acceptance criteria let teams connect a requirement to a test and an observed outcome. Split a broad release into independently testable increments with owners for acceptance and operational follow-up. [Introducing SAP BTP Services for DevOps](https://learning.sap.com/courses/exploring-devops-with-sap-btp/introducing-sap-btp-services-for-devops_b6cd91b9-4ae7-43d8-8b56-793fd08fa488)

**Try it** — Write one acceptance example for a user journey and identify where the pipeline checks it.

## Configuration tooling {#domain-8}

[Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator)

### 8 · Command-line context {#practice-8}

The btp CLI manages platform resources. Environment tools address resources within a runtime and may maintain separate target settings. Confirm the account target and runtime context before proposing a configuration change. [Get Started with the SAP BTP Command Line Interface (btp CLI)](https://developers.sap.com/tutorials/cp-sapcp-getstarted)

**Try it** — Annotate mock account and runtime target outputs with the expected subaccount, organization and space.

## Terraform {#domain-9}

[Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator)

### 9 · Declarative infrastructure {#practice-9}

The SAP BTP provider lets Terraform describe account resources and their dependencies. State associates configured addresses with managed objects. Inspect the planned changes and provider target before approving an update. [Get Started with the Terraform Provider for BTP](https://developers.sap.com/tutorials/btp-terraform-get-started)

**Try it** — Compare a sample resource address, state entry and existing subaccount identifier.

## Cost and consumption {#domain-10}

[Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator)

### 10 · Consumption reporting {#practice-10}

Allocated quota describes available capacity. Usage reports show consumption for a specific scope and period, which must be interpreted under the applicable commercial model. Compare like periods and service plans before attributing a cost increase to one application. [Managing SAP BTP Accounts](https://learning.sap.com/courses/architecting-security-for-sap-business-technology-platform/managing-the-btp-accounts)

**Try it** — Reconcile two sample subaccount reports against a directory total using the same period and unit.

## Hands-on lab

A team receives ten units of a fictional service entitlement. Development already has six and test requests five.

Draw the account hierarchy and record each allocation. Distinguish entitlement, subscription and user authorization failures.

**Expected reasoning** — Four units remain. Request additional capacity or approve a reallocation before assigning five. A role change cannot increase the available entitlement. Verify service availability in the selected region.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — Why can an administrator see a plan globally but find no capacity in development?
2. [Practice 2](#practice-2) — Why might a subaccount administrator lack access to a directory report?
3. [Practice 3](#practice-3) — Why can a new employee sign in yet have no application access?
4. [Practice 4](#practice-4) — Where should a team look if a destination fails but the connector appears healthy?
5. [Practice 5](#practice-5) — Why might an alert appear without a matching application exception?
6. [Practice 6](#practice-6) — Why might production still serve the previous version after a successful build?
7. [Practice 7](#practice-7) — Why might every build pass yet users still reject the increment?
8. [Practice 8](#practice-8) — Why might a developer list the correct subaccount but see the wrong applications?
9. [Practice 9](#practice-9) — Why might a plan propose a second subaccount when one with a similar name already exists?
10. [Practice 10](#practice-10) — Why might a directory total exceed the usage visible to a project owner?

## Answers and reasoning

1. Global entitlement alone does not demonstrate a local allocation. Trace the quota down to development and check existing usage.
2. The directory has its own authorization context. Check the viewer assignment there before expanding privileges.
3. A successful sign-in proves only authentication. Verify that the intended identity exists and has the required mapped access.
4. Check the destination and subaccount association first. If a matching request reached the connector, inspect the exposed resource and downstream status.
5. Check that the component sends logs and that the filters cover its instance and time range. Failures upstream may never reach the application.
6. A successful build leaves the handover and import unproven. Locate the last matching artifact identifier and check the next stage.
7. Build tests may omit the desired business outcome. Compare the accepted scenario with test coverage and add the missing verification.
8. A platform target does not establish the runtime session's organization and space. Inspect both contexts.
9. An existing display name does not establish a state binding. Confirm state ownership and intended target before reconciling the resource.
10. The project report may cover only one subaccount. Check reporting scope, viewer permissions and unit consistency before estimating charges.

## Readiness checklist

- [ ] [Platform setup and operation](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [User access and authorizations](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [SAP Cloud Identity Services](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Connectivity and Cloud Connector](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Observability](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [DevOps cloud services](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Agile projects](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Configuration tooling](#domain-8) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Terraform](#domain-9) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Cost and consumption](#domain-10) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and decisions

| Concept | Decision to practice |
|---|---|
| [Account structure and service allocation](#practice-1) | Check the service plan, region and entitlement in the intended subaccount before changing a runtime. |
| [Scoped role collections](#practice-2) | Give a reporting analyst the relevant viewer collection at the narrowest useful scope. |
| [Authentication and identity provisioning](#practice-3) | Trace the identity provider, target identity and resulting roles as separate steps. |
| [Cloud Connector request tracing](#practice-4) | Use the request time and connector audit evidence to separate routing problems from backend responses. |
| [Service health and application logs](#practice-5) | Start with SAP Cloud ALM for a monitored service and use SAP Cloud Logging where configured to investigate the affected interval. |
| [Build and transport responsibilities](#practice-6) | Ensure the release process hands the tested artifact to the right transport route. |
| [Agile delivery and feedback](#practice-7) | Split a broad release into independently testable increments with owners for acceptance and operational follow-up. |
| [Command-line context](#practice-8) | Confirm the account target and runtime context before proposing a configuration change. |
| [Declarative infrastructure](#practice-9) | Inspect the planned changes and provider target before approving an update. |
| [Consumption reporting](#practice-10) | Compare like periods and service plans before attributing a cost increase to one application. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official SAP-ADBTP scope](https://learning.sap.com/certifications/sap-certified-associate-sap-business-ai-platform-administrator) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [SAP Learning — Administering global accounts, directories and subaccounts](https://learning.sap.com/courses/sap-btp-fundamentals-level-2-administration-security-extensibility-data-to-value/administering-global-accounts-directories-and-subaccounts) | Public SAP Learning lesson. Hands-on administration requires a suitable environment. Compare platform and business users. Draw the scope of a role collection for a subaccount administrator. Check the account model and available identity providers before applying the example. | 11 minutes (provider) |
| [SAP Learning — Governing services](https://learning.sap.com/courses/operating-sap-business-ai-platform/governing-services_d7e39988-ebf8-4d7e-8fef-a8ec3e01d79d) | Public SAP Learning lesson. Practical access depends on entitlements. Separate centrally managed SAP BTP cockpit tasks from service-specific configuration. Name the responsible team for each step. A lesson does not confer access to the assessment environment. Verify service-specific capabilities. | 25 minutes (provider) |
