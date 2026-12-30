---
exam_code: KCA
vendor_id: linux-foundation
official_blueprint: https://training.linuxfoundation.org/certification/kyverno-certified-associate-kca/
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# KCA Kyverno Certified Associate Study Guide

> **Independent AI-assisted resource — REVIEW REQUIRED; HUMAN REVIEW PENDING.** This limited first guide is based on the public objective map captured 2026-12-23. Explanatory depth, full objective-to-source validation and product labs still need work. The [official Linux Foundation exam page](https://training.linuxfoundation.org/certification/kyverno-certified-associate-kca/) is authoritative.

**Official objective baseline:** 2026-12-23; 6 weighted domains, total 100%<br>
**Official delivery snapshot:** This exam is an online, proctored, multiple-choice exam.; Certification Valid for 2 Years; Duration of Exam 90 minutes<br>
**VERIFY CURRENT:** Recheck the live version, eligibility, format, date, price, availability and blueprint before scheduling.

## How to use this limited guide

> **About related items:** A `Related item:` callout explains prerequisite, operational or adjacent concepts that help make an objective easier to understand. It is supporting context, not a claim that the topic is an exam objective.

Use the published domain map to plan study. For each competency, write a plain-language explanation, locate current authoritative documentation, and record observable evidence. Add a lab only when the official objectives and current documentation support a safe, reversible exercise. This guide remains **review-required** because it does not yet explain every competency in depth or establish that every claim and exercise has been verified.

## Published objective map

| Official domain | Weight | Guide section |
|---|---:|---|
| Fundamentals of Kyverno | 18% | [Domain 1](#domain-1) |
| Installation, Configuration, and Upgrades | 18% | [Domain 2](#domain-2) |
| Kyverno CLI | 12% | [Domain 3](#domain-3) |
| Applying Policies | 10% | [Domain 4](#domain-4) |
| Writing Policies | 32% | [Domain 5](#domain-5) |
| Policy Management | 10% | [Domain 6](#domain-6) |

## Domain study prompts

### Domain 1

**Fundamentals of Kyverno — 18%**

**Published competencies:**
- Kyverno Policies & Rules
- YAML Manifests
- Admission Controllers
- OCI Images

**Study task:** Use an original scenario involving Kyverno Policies & Rules; YAML Manifests; Admission Controllers. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Fundamentals of Kyverno*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 2

**Installation, Configuration, and Upgrades — 18%**

**Published competencies:**
- Helm-based Installation and Configuration
- Kyverno Custom Resource Definitions (CRDs)
- Controller Configuration with Flags
- Configuring Kyverno RBAC, roles, and permissions
- High Availability Installations
- Upgrading Kyverno

**Study task:** Use an original scenario involving Helm-based Installation and Configuration; Kyverno Custom Resource Definitions (CRDs); Controller Configuration with Flags. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Installation, Configuration, and Upgrades*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 3

**Kyverno CLI — 12%**

**Published competencies:**
- apply
- test
- jp
- Installing Kyverno CLI

**Study task:** Use an original scenario involving apply; test; jp. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Kyverno CLI*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 4

**Applying Policies — 10%**

**Published competencies:**
- Applying Policy in Cluster
- Resource Selection
- Common Policy Settings for Kyverno Rules

**Study task:** Use an original scenario involving Applying Policy in Cluster; Resource Selection; Common Policy Settings for Kyverno Rules. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Applying Policies*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 5

**Writing Policies — 32%**

**Published competencies:**
- Validation Rules
- Preconditions
- Background Scans
- Mutation Rules
- Generation Rules
- VerifyImage Rules
- Variables & API Calls in Policies
- JSON Patches
- Autogen Rules
- Cleanup Policies
- Common Expression Language (CEL)

**Study task:** Use an original scenario involving Validation Rules; Preconditions; Background Scans. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Writing Policies*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 6

**Policy Management — 10%**

**Published competencies:**
- Policy Reports
- PolicyExceptions
- Kyverno Metrics

**Study task:** Use an original scenario involving Policy Reports; PolicyExceptions; Kyverno Metrics. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Policy Management*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

## Known gaps and next work

This first pass preserves the issuer objective map and points to official references. It does not yet provide complete technical explanations, objective-specific comparisons, comprehensive failure/recovery examples, detailed lab instructions or guide-wide claim validation. Learning links are starting points only. Keep the **review-required** status until those gaps and the source gate are addressed.

## Readiness checklist

- [ ] I can explain each published domain and competency in my own words.
- [ ] I can support material technical claims with current authoritative sources.
- [ ] I practiced safely where the objective requires hands-on work; I used no dumps or recalled questions.
- [ ] I checked every **VERIFY CURRENT** item against current official sources.
- [ ] I reviewed the live exam contract before scheduling.

## Applied policy and lifecycle decisions

Use [Kyverno documentation](https://kyverno.io/docs/) for current policy types and versions. A platform requires ownership labels, approved images, constraints and namespace dependencies.

| Requirement | Policy responsibility | Verify |
|---|---|---|
| Reject missing labels | Validation | accepted conforming/rejected nonconforming tests |
| Supply safe default | Mutation | admitted resource preserves valid user input |
| Create supporting configuration | Generation | target resource, lifecycle and permissions |
| Verify artifact origin | Image verification | trusted signer/policy and precise image identity |
| Evaluate existing resources | Supported background/reporting | policy result and evaluation age; not evidence of denial |

### Tabletop: rollout label policy

Define three namespaces: new apps, legacy and restricted test. Specify ownership-label validation, with fixtures for correct label, missing label, unrelated resource kind and explicitly excluded namespace. Predict reporting-only and enforcement results separately. Use the current Kyverno CLI to test saved fixtures before cluster deployment, then test actual admission separately. Propose a bounded exception for legacy with owner, reason and expiry. Check policy reports, admission outcomes and controller permissions. For upgrade planning compare chart/CRD compatibility and retest positive and negative fixtures.

**VERIFY CURRENT:** Kyverno policy API types evolve (including CEL-based types); match exam coverage and installed release. Check CLI/Helm documentation. Tabletop not executed.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice prompts added December 30, 2026. They are not recalled exam questions.

1. Which policy responsibility rejects missing ownership labels?
2. Which supplies a safe default rather than rejecting an optional field?
3. Which creates a companion namespace resource?
4. A violation is reported but the Pod exists. Does that prove enforcement failed?
5. Why verify artifact origin rather than rely on mutable image tags?
6. Local CLI test passes but cluster admission fails. What should be compared?
7. What makes a temporary policy exception manageable?
8. What should an operator verify before and after upgrade?

### Answer checkpoints

1. Validation. Define matching scope and test both compliant and missing-label inputs.
2. Mutation. Check resulting admitted values and avoid overriding valid intent.
3. Generation. Verify companion resource, required permissions and configured lifecycle.
4. No. Reports, background evaluation, audit behavior and enforcement differ; inspect mode, resource age and request result.
5. Tags can change bytes; exact approved identity and signer verification support integrity and provenance independent of scan results.
6. API version, live request context, controller/CRDs, matching rules, exceptions and webhook configuration. Offline and admission environments differ.
7. Exact scope, accountable owner, justification, expiry and remediation; retest after removal.
8. Supported versions, chart/CRD compatibility, webhook/controller health and policy regression outcomes. Deployment health alone isn't policy success.

### Distinctions to retain

- Validation tests; mutation modifies; generation produces separate resources.
- Offline evaluation is not actual admission; reports and enforcement are different evidence.
- Exceptions should solve bounded requirements, not become untracked global bypasses.

Readiness evidence: explain rules and predict allowed/denied cases; practice version-matched CLI and installed policy tests.

## Key terms and phrases

| Term or phrase | Objective section |
|---|---|
| Kyverno Policies & Rules | [Domain 1](#domain-1) |
| YAML Manifests | [Domain 1](#domain-1) |
| Admission Controllers | [Domain 1](#domain-1) |
| OCI Images | [Domain 1](#domain-1) |
| Helm-based Installation and Configuration | [Domain 2](#domain-2) |
| Kyverno Custom Resource Definitions (CRDs) | [Domain 2](#domain-2) |
| Controller Configuration with Flags | [Domain 2](#domain-2) |
| Configuring Kyverno RBAC, roles, and permissions | [Domain 2](#domain-2) |
| High Availability Installations | [Domain 2](#domain-2) |
| Upgrading Kyverno | [Domain 2](#domain-2) |
| apply | [Domain 3](#domain-3) |
| test | [Domain 3](#domain-3) |
| jp | [Domain 3](#domain-3) |
| Installing Kyverno CLI | [Domain 3](#domain-3) |
| Applying Policy in Cluster | [Domain 4](#domain-4) |
| Resource Selection | [Domain 4](#domain-4) |
| Common Policy Settings for Kyverno Rules | [Domain 4](#domain-4) |
| Validation Rules | [Domain 5](#domain-5) |
| Preconditions | [Domain 5](#domain-5) |
| Background Scans | [Domain 5](#domain-5) |
| Mutation Rules | [Domain 5](#domain-5) |
| Generation Rules | [Domain 5](#domain-5) |
| VerifyImage Rules | [Domain 5](#domain-5) |
| Variables & API Calls in Policies | [Domain 5](#domain-5) |
| JSON Patches | [Domain 5](#domain-5) |
| Autogen Rules | [Domain 5](#domain-5) |
| Cleanup Policies | [Domain 5](#domain-5) |
| Common Expression Language (CEL) | [Domain 5](#domain-5) |
| Policy Reports | [Domain 6](#domain-6) |
| PolicyExceptions | [Domain 6](#domain-6) |
| Kyverno Metrics | [Domain 6](#domain-6) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. Choose references that fit your gaps; reading, note-taking, lab setup and review add time beyond the estimates below.

| Resource | Access | Estimated time | Best use and caveat |
|---|---|---:|---|
| [Kyverno documentation](https://kyverno.io/docs/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [Mastering Kubernetes Security with Kyverno (LFS255)](https://training.linuxfoundation.org/training/mastering-kubernetes-security-with-kyverno-lfs255/) | Paid | About 30–35 hours (publisher estimate) | KCA page recommends the course. The public course page does not promise complete exam alignment; map CLI, policy and management objectives first. |
| [Official exam objectives](https://training.linuxfoundation.org/certification/kyverno-certified-associate-kca/) | Public | About 1–2 hours to map (library estimate) | Defines the exam scope baseline; it is not a complete course. |
| [CNCF public curriculum index](https://github.com/cncf/curriculum/blob/main/README.md) | Public | About 1–2 hours to locate and map (library estimate) | Objective aid, not a tutorial; use the current Linux Foundation exam page if details differ. |

Use the central [learning resources catalog](../docs/LEARNING-RESOURCES.md) for shared routes. This page has no **Sources + objectives checked** or community-review status.
