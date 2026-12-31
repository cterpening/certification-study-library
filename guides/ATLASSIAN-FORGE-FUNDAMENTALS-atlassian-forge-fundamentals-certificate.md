---
exam_code: ATLASSIAN-FORGE-FUNDAMENTALS
vendor_id: atlassian
official_blueprint: https://community.atlassian.com/learning/certifications/forge-fundamentals
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# Forge Fundamentals Certificate Study Guide

> **Independent AI-assisted resource — limited guide, review required.** Atlassian's December 2025 certificate announcement lists topic areas for Forge architecture/runtime, building and deploying, implementation patterns, and debugging/troubleshooting. It does not publish a weighted objective table. Check the live credential page for current exam format and validity; examples here are original and not exam questions.

> **About related items:** Developer documentation supports learning but does not define hidden exam scope.

## Public scope boundary

The current [Forge Fundamentals certificate page](https://community.atlassian.com/learning/certifications/forge-fundamentals) describes a developer credential about Forge architecture and app build/deploy. Atlassian's [December 2025 certificate announcement](https://www.atlassian.com/blog/development/forge-fundamentals-certificate-now-available) adds topic areas for architecture/runtime, building and deploying, implementation patterns, and debugging/troubleshooting; it states a 45-minute, 20-question open-book exam and 12-month validity as of publication. The free [Get the most out of Forge learning path](https://community.atlassian.com/learning/path/get-the-most-out-of-forge) lists 1 hour 40 minutes of modules and supports preparation. The announcement is not a weighted exam blueprint; verify current exam terms.

## Study guide

### Forge platform model

Forge is Atlassian’s cloud app development platform. A developer describes app behavior and resources, then builds, deploys and tests against supported Atlassian products. The [Forge platform overview](https://developer.atlassian.com/platform/forge/introduction/the-forge-platform/) is authoritative for current architecture and terminology. Check current runtime, product support, permissions and deployment options; do not infer a capability from an older tutorial or module title.

**Scenario:** A team proposes adding a panel to a Jira work item. Before choosing an implementation, identify the target product/surface, required data and user action, then check whether the current Forge platform supports the needed module and permissions. Record unknowns rather than assuming an app can access all site data.

### Build and deploy cycle

App development usually includes defining the app, implementing it, building/package steps, deploying to an environment, installing/testing, and promoting changes through a controlled process. Deployment and installation are distinct: an app may be deployed but not installed in the intended site/environment. Follow Atlassian’s current [build and launch guide](https://developer.atlassian.com/platform/forge/build-and-launch-your-forge-app/).

**Failure distinction:** If a feature is missing after a deploy, check which environment received the deploy, whether that app is installed in the target site, the user’s permissions and the app logs/errors. Do not assume that a successful CLI deploy proves the UI surface loaded correctly.

### Permissions and data boundaries

An app should request only the data and actions needed. Check app scopes, user permissions, product context and data handling before reading or modifying records. A developer’s access during setup does not automatically represent the end user’s access. Review the current platform docs and tenant policy before deployment. This is a design safety principle, not a claim about an undisclosed exam task.

**Check:** A prototype can read records during development but fails for a user. Compare app scopes, installation context, user authorization and requested data. Verify each against the current platform release and product configuration.

## Paper exercise

Plan a small Forge app that displays one project/work-item summary. Draw the request path from user to app surface, list the minimum required data and permissions, and define build, deploy, install and test evidence separately. Add a rollback plan if the deployment appears in the wrong environment. Do not create a live Forge app or install anything.

## Readiness check

- Explain the broad Forge app development/build/deploy purpose stated by the issuer.
- Separate app deployment from installation and successful use in a target site.
- Identify target product/module, environment and user permission prerequisites.
- Diagnose a missing app surface by checking environment, installation, authorization and execution evidence.
- Avoid claiming the learning course’s detailed modules are a complete exam objective map.

## Applied study decisions

**Public scope recheck, December 31, 2026:** Public certificate role covers Forge architecture and application build/deploy fundamentals; detailed weighted objectives not established. [Issuer scope](https://community.atlassian.com/learning/certifications/forge-fundamentals). The following scenarios are original learning aids, not actual exam items.

**A tiny Forge app on paper.** Design a fictional Jira app that reads a work-item summary and shows an internal label. Separate module placement, runtime, backend function, data access and manifest permissions. Use isolated development/test deployments, synthetic data, minimal permission and code review before approved installation. Consider retries, execution limits, logging and user-facing failure behavior; treat all exact deployment commands and runtime quotas as current-documentation checks, not universal facts.

## Scenario checks and exam distinctions

### Knowledge checks

1. An app only reads an issue summary. Should it request broad write access?
2. The user interface is visible but data retrieval fails. Which layers are distinct?
3. An app change works locally but not after testing deployment. What must be compared?
4. Why use synthetic data in a development app?
5. An API call fails intermittently. How should retry behavior be designed?
6. Does an app's successful deployment prove every user may run it?

### Answer checkpoints

1. No; define the minimum supported permission needed for the intended operation.
2. UI module, execution/backend, authorization and API/service path.
3. Actual deployment environment/version, manifest/install state, permissions and runtime logs.
4. It avoids needless disclosure and supports repeatable testing of expected and failure cases.
5. Follow current service limits; use bounded retries where safe, and do not duplicate side-effects.
6. No. Verify installation, permissions, user scope and intended behavior.

### Readiness checklist

- Explain the concept in your own words and apply it to a permitted fictional example.
- Verify source, identity, scope, and observed outcome rather than assume a feature works.
- Check the current issuer outline and product documentation before a real assessment or deployment.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| [Forge](#public-scope-boundary) | Atlassian platform for building apps. |
| [Forge app](#forge-platform-model) | Application built for supported Atlassian products/surfaces. |
| [Architecture](#forge-platform-model) | Relationship among app code, platform services, product surface and data. |
| [Module](#forge-platform-model) | Declared app capability/placement supported by Forge. |
| [Product surface](#forge-platform-model) | UI or product context where an app capability appears. |
| [Manifest](#build-and-deploy-cycle) | App configuration describing modules and related settings. |
| [Build](#build-and-deploy-cycle) | Prepare application code/resources for deployment. |
| [Deploy](#build-and-deploy-cycle) | Publish an app version to a Forge environment. |
| [Install](#build-and-deploy-cycle) | Enable a deployed app for a target site/product. |
| [Environment](#build-and-deploy-cycle) | Target context for app deployment and testing. |
| [Development environment](#build-and-deploy-cycle) | Isolated place for implementing and verifying app changes. |
| [Target site](#build-and-deploy-cycle) | Atlassian site where an app is installed and used. |
| [Runtime](#forge-platform-model) | Execution environment governed by current Forge platform behavior. |
| [Scope](#permissions-and-data-boundaries) | Permission a component needs for a data/action boundary. |
| [User authorization](#permissions-and-data-boundaries) | Permission granted to the person using an app. |
| [App permission](#permissions-and-data-boundaries) | Capability configured for an app to access data or perform operations. |
| [Data boundary](#permissions-and-data-boundaries) | Limit around information an app/user may read or change. |
| [Least privilege](#permissions-and-data-boundaries) | Request only the permissions needed for the stated behavior. |
| [Deployment evidence](#build-and-deploy-cycle) | Record showing which app version reached which environment. |
| [Installation evidence](#build-and-deploy-cycle) | Confirmation that the expected site/product has the app installed. |
| [Execution evidence](#build-and-deploy-cycle) | Logs/result showing whether an installed app feature ran. |
| [Product compatibility](#forge-platform-model) | Current support for the selected Forge module and product context. |
| [Rollback](#paper-exercise) | Restore a prior known app state after a failed change. |
| [App scopes](#permissions-and-data-boundaries) | Declared app permissions; inspect their actual current meaning. |
| [Environment mismatch](#build-and-deploy-cycle) | Deployment landed outside the intended test/production context. |
| [Install target](#build-and-deploy-cycle) | Specific product/site on which the deployed app is enabled. |
| [Current platform version](#forge-platform-model) | Release context needed to check behavior and supported features. |
| [Certificate scope gap](#public-scope-boundary) | Detailed exam objective table/weights are not public. |

## Places to learn

This curated list is a starting point, not a complete list or a requirement to consume every resource. Times are publisher-stated unless marked as a library estimate.

| Resource | Access | Estimated time |
|---|---|---|
| [Forge Fundamentals certificate page](https://community.atlassian.com/learning/certifications/forge-fundamentals) | Current role summary; detailed objectives not visible. | About 20–30 minutes to annotate scope (library estimate). |
| [Get the most out of Forge](https://community.atlassian.com/learning/path/get-the-most-out-of-forge) | Free on-demand issuer path; account/platform access may vary. | 1 hour 40 minutes, publisher-listed module total. |
| [Forge Fundamentals certificate announcement](https://www.atlassian.com/blog/development/forge-fundamentals-certificate-now-available) | Public, dated issuer topic and format summary. Treat exam details as December 2025 claims and verify current terms. | About 10–15 minutes to compare topic areas with this guide (library estimate). |
| [Forge platform overview](https://developer.atlassian.com/platform/forge/introduction/the-forge-platform/) | First-party developer docs. | About 30–45 minutes for platform architecture reading (library estimate). |
| [Build and launch a Forge app](https://developer.atlassian.com/platform/forge/build-and-launch-your-forge-app/) | First-party developer guide; live build not required for this paper guide. | About 45–75 minutes to read and map build/deploy/install stages (library estimate). |

**Scope gap:** The issuer announcement supplies topic areas but no detailed weighted objective table. Product docs and the training path do not fill that exam-map gap. No developer environment, app, deployment or exam was accessed.
