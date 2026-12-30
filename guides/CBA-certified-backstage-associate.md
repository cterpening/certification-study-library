---
exam_code: CBA
vendor_id: linux-foundation
official_blueprint: https://training.linuxfoundation.org/certification/certified-backstage-associate-cba/
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# CBA Certified Backstage Associate Study Guide

> **Independent AI-assisted resource — REVIEW REQUIRED; HUMAN REVIEW PENDING.** This limited first guide is based on the public objective map captured 2026-12-23. Explanatory depth, full objective-to-source validation and product labs still need work. The [official Linux Foundation exam page](https://training.linuxfoundation.org/certification/certified-backstage-associate-cba/) is authoritative.

**Official objective baseline:** 2026-12-23; 4 weighted domains, total 100%<br>
**Official delivery snapshot:** This exam is an online, proctored, multiple-choice exam.; Certification Valid for 2 Years; Duration of Exam 90 minutes<br>
**VERIFY CURRENT:** Recheck the live version, eligibility, format, date, price, availability and blueprint before scheduling.

## How to use this limited guide

> **About related items:** A `Related item:` callout explains prerequisite, operational or adjacent concepts that help make an objective easier to understand. It is supporting context, not a claim that the topic is an exam objective.

Use the published domain map to plan study. For each competency, write a plain-language explanation, locate current authoritative documentation, and record observable evidence. Add a lab only when the official objectives and current documentation support a safe, reversible exercise. This guide remains **review-required** because it does not yet explain every competency in depth or establish that every claim and exercise has been verified.

## Published objective map

| Official domain | Weight | Guide section |
|---|---:|---|
| Backstage Development Workflow | 24% | [Domain 1](#domain-1) |
| Backstage Infrastructure | 22% | [Domain 2](#domain-2) |
| Backstage Catalog | 22% | [Domain 3](#domain-3) |
| Customizing Backstage | 32% | [Domain 4](#domain-4) |

## Domain study prompts

### Domain 1

**Backstage Development Workflow — 24%**

**Published competencies:**
- Build and run Backstage projects locally
- Understand local development workflows
- Compile a Backstage project with TypeScript
- Download and install dependencies for a Backstage project with NPM/Yarn
- Use Docker to build a container image of a Backstage project

**Study task:** Use an original scenario involving Build and run Backstage projects locally; Understand local development workflows; Compile a Backstage project with TypeScript. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Backstage Development Workflow*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 2

**Backstage Infrastructure — 22%**

**Published competencies:**
- Understand the Backstage framework
- Configure Backstage
- Deploy Backstage to production
- Understand Backstage client-server architecture

**Study task:** Use an original scenario involving Understand the Backstage framework; Configure Backstage; Deploy Backstage to production. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Backstage Infrastructure*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 3

**Backstage Catalog — 22%**

**Published competencies:**
- Understand how/why to use Backstage Catalog
- Populate Backstage Catalog
- Using annotations
- Working with manually registered entity locations
- Troubleshooting entity ingestion
- Working with automated ingestion

**Study task:** Use an original scenario involving Understand how/why to use Backstage Catalog; Populate Backstage Catalog; Using annotations. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Backstage Catalog*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 4

**Customizing Backstage — 32%**

**Published competencies:**
- Understand frontend versus backend plugins
- Customizing Backstage plugins
- Make changes to React code in Backstage App
- Using Material UI components

**Study task:** Use an original scenario involving Understand frontend versus backend plugins; Customizing Backstage plugins; Make changes to React code in Backstage App. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Customizing Backstage*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

## Known gaps and next work

This first pass preserves the issuer objective map and points to official references. It does not yet provide complete technical explanations, objective-specific comparisons, comprehensive failure/recovery examples, detailed lab instructions or guide-wide claim validation. Learning links are starting points only. Keep the **review-required** status until those gaps and the source gate are addressed.

## Readiness checklist

- [ ] I can explain each published domain and competency in my own words.
- [ ] I can support material technical claims with current authoritative sources.
- [ ] I practiced safely where the objective requires hands-on work; I used no dumps or recalled questions.
- [ ] I checked every **VERIFY CURRENT** item against current official sources.
- [ ] I reviewed the live exam contract before scheduling.

## Applied developer portal and catalog decisions

Use [Backstage software catalog](https://backstage.io/docs/features/software-catalog/) and [plugin configuration](https://backstage.io/docs/getting-started/configure-app-with-plugins/) to design a portal for an inventory service.

| Problem | Decision | Evidence |
|---|---|---|
| Ownership unknown | Register catalog component and owning team metadata | discoverable entity and resolved owner reference |
| Catalog metadata stale | Treat source metadata and ingestion/processing separately | registration source, processing status and refreshed entity |
| Standard service setup | Template/scaffolding with approved parameters | generated files, repository registration and safe access |
| Add deployment visibility | Configure suitable frontend/backend plugin interfaces | displayed information, backend behavior and permission test |
| Develop extension | Test isolated configuration and plugin compatibility | local build/test, startup and expected UI/service behavior |
| Protect restricted data | authorize backend operations independently of portal navigation | explicit denied and allowed calls; hidden link is not enforcement |

### Tabletop: missing inventory service

Assume a repository contains valid service metadata, but the portal doesn't show the component. Check registration and ingestion, parse/processing evidence, entity references, then visibility/permission. Avoid manually creating a duplicate entity to conceal a stale source. Next design a service template requiring owner and environment; include an authorized repository creation step, registration and failure reporting. A plugin is visible but backend calls fail; distinguish frontend registration from service configuration and identity. Compare what the portal reports with actual deployment health.

**VERIFY CURRENT:** Backstage's architecture, plugin packages and configuration evolve. Confirm versions and supported setup steps. No portal was deployed.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. How does a catalog component relate to its ownership metadata?
2. Catalog source metadata changed but the displayed owner did not. What boundary should you inspect?
3. A link is hidden for unauthorized users. Is the corresponding backend operation necessarily protected?
4. Why distinguish a template's output from actual deployed workload health?
5. A plugin UI loads but API calls fail. Which integration should you diagnose?
6. What should an automated ingestion failure report enable an operator to identify?
7. Why ensure a service template rejects unsupported parameter values?
8. How does a catalog differ from a runtime monitoring system?

### Answer checkpoints

1. An entity represents the software component; relations/references connect it to responsible owners. Validate resolution against actual organization.
2. Registration source, ingestion and processing status or permission; verify source change and processing result rather than inserting duplicate data.
3. No. Backend authorization must enforce access irrespective of frontend presentation.
4. Generating source/configuration is a provisioning step; delivery and operational readiness require separate evidence.
5. Backend plugin availability, configuration, API endpoint, authentication/authorization and logs; visible UI doesn't establish backend health.
6. Entity/source identity, failed processing or registration stage, reason and timestamp so reconciliation can be checked.
7. Validation constrains generated resources and prevents unsupported or unauthorized actions; test both allowed and rejected fixtures.
8. Catalog organizes software metadata and ownership. Monitoring observes running behavior; integrate the two without treating catalog presence as runtime health.

### Distinctions to retain

- Source metadata versus processed entity; catalog versus live monitoring.
- Frontend plugin versus backend service; UI visibility versus authorization.
- Template request acceptance versus provisioned and ready workload.

Readiness evidence: draw registration, processing, display and backend boundaries and diagnose one failure in each.

## Key terms and phrases

| Term or phrase | Objective section |
|---|---|
| Build and run Backstage projects locally | [Domain 1](#domain-1) |
| Understand local development workflows | [Domain 1](#domain-1) |
| Compile a Backstage project with TypeScript | [Domain 1](#domain-1) |
| Download and install dependencies for a Backstage project with NPM/Yarn | [Domain 1](#domain-1) |
| Use Docker to build a container image of a Backstage project | [Domain 1](#domain-1) |
| Understand the Backstage framework | [Domain 2](#domain-2) |
| Configure Backstage | [Domain 2](#domain-2) |
| Deploy Backstage to production | [Domain 2](#domain-2) |
| Understand Backstage client-server architecture | [Domain 2](#domain-2) |
| Understand how/why to use Backstage Catalog | [Domain 3](#domain-3) |
| Populate Backstage Catalog | [Domain 3](#domain-3) |
| Using annotations | [Domain 3](#domain-3) |
| Working with manually registered entity locations | [Domain 3](#domain-3) |
| Troubleshooting entity ingestion | [Domain 3](#domain-3) |
| Working with automated ingestion | [Domain 3](#domain-3) |
| Understand frontend versus backend plugins | [Domain 4](#domain-4) |
| Customizing Backstage plugins | [Domain 4](#domain-4) |
| Make changes to React code in Backstage App | [Domain 4](#domain-4) |
| Using Material UI components | [Domain 4](#domain-4) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. Choose references that fit your gaps; reading, note-taking, lab setup and review add time beyond the estimates below.

| Resource | Access | Estimated time | Best use and caveat |
|---|---|---:|---|
| [Backstage software catalog](https://backstage.io/docs/features/software-catalog/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [Backstage plugin configuration](https://backstage.io/docs/getting-started/configure-app-with-plugins/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [Official exam objectives](https://training.linuxfoundation.org/certification/certified-backstage-associate-cba/) | Public | About 1–2 hours to map (library estimate) | Defines the exam scope baseline; it is not a complete course. |
| [CNCF public curriculum index](https://github.com/cncf/curriculum/blob/main/README.md) | Public | About 1–2 hours to locate and map (library estimate) | Objective aid, not a tutorial; use the current Linux Foundation exam page if details differ. |

Use the central [learning resources catalog](../docs/LEARNING-RESOURCES.md) for shared routes. This page has no **Sources + objectives checked** or community-review status.
