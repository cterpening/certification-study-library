---
exam_code: ICA
vendor_id: linux-foundation
official_blueprint: https://training.linuxfoundation.org/certification/istio-certified-associate-ica/
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# ICA Istio Certified Associate Study Guide

> **Independent AI-assisted resource — REVIEW REQUIRED; HUMAN REVIEW PENDING.** This limited first guide is based on the public objective map captured 2026-12-23. Explanatory depth, full objective-to-source validation and product labs still need work. The [official Linux Foundation exam page](https://training.linuxfoundation.org/certification/istio-certified-associate-ica/) is authoritative.

**Official objective baseline:** 2026-12-23; 4 weighted domains, total 100%<br>
**Official delivery snapshot:** This exam is an online, proctored, performance-based exam.; Certification Valid for 2 Years; Duration of Exam 2 Hours<br>
**VERIFY CURRENT:** Recheck the live version, eligibility, format, date, price, availability and blueprint before scheduling.

## How to use this limited guide

> **About related items:** A `Related item:` callout explains prerequisite, operational or adjacent concepts that help make an objective easier to understand. It is supporting context, not a claim that the topic is an exam objective.

Use the published domain map to plan study. For each competency, write a plain-language explanation, locate current authoritative documentation, and record observable evidence. Add a lab only when the official objectives and current documentation support a safe, reversible exercise. This guide remains **review-required** because it does not yet explain every competency in depth or establish that every claim and exercise has been verified.

## Published objective map

| Official domain | Weight | Guide section |
|---|---:|---|
| Installation, Upgrade & Configuration | 20% | [Domain 1](#domain-1) |
| Traffic Management | 35% | [Domain 2](#domain-2) |
| Securing Workloads | 25% | [Domain 3](#domain-3) |
| Troubleshooting | 20% | [Domain 4](#domain-4) |

## Domain study prompts

### Domain 1

**Installation, Upgrade & Configuration — 20%**

**Published competencies:**
- Installing Istio with istioctl or Helm
- Installing Istio in Sidecar or Ambient Mode
- Customizing your Istio Installation
- Upgrading Istio (Canary, In-Place)

**Study task:** Use an original scenario involving Installing Istio with istioctl or Helm; Installing Istio in Sidecar or Ambient Mode; Customizing your Istio Installation. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Installation, Upgrade & Configuration*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 2

**Traffic Management — 35%**

**Published competencies:**
- Configuring Ingress and Egress Traffic
- Configuring Routing within a Service Mesh
- Defining Traffic Policies with Destination Rules
- Configuring Traffic Shifting
- Connecting In-Mesh Workloads to External Workloads and Services
- Using Resilience Features (circuit breaking, failover, outlier detection, timeouts, retries)
- Using Fault Injection

**Study task:** Use an original scenario involving Configuring Ingress and Egress Traffic; Configuring Routing within a Service Mesh; Defining Traffic Policies with Destination Rules. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Traffic Management*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 3

**Securing Workloads — 25%**

**Published competencies:**
- Configuring Authorization
- Configuring Authentication (mTLS, JWT)
- Securing Edge Traffic with TLS

**Study task:** Use an original scenario involving Configuring Authorization; Configuring Authentication (mTLS, JWT); Securing Edge Traffic with TLS. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Securing Workloads*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 4

**Troubleshooting — 20%**

**Published competencies:**
- Troubleshooting Configuration
- Troubleshooting the Mesh Control Plane
- Troubleshooting the Mesh Data Plane

**Study task:** Use an original scenario involving Troubleshooting Configuration; Troubleshooting the Mesh Control Plane; Troubleshooting the Mesh Data Plane. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Troubleshooting*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

## Known gaps and next work

This first pass preserves the issuer objective map and points to official references. It does not yet provide complete technical explanations, objective-specific comparisons, comprehensive failure/recovery examples, detailed lab instructions or guide-wide claim validation. Learning links are starting points only. Keep the **review-required** status until those gaps and the source gate are addressed.

## Readiness checklist

- [ ] I can explain each published domain and competency in my own words.
- [ ] I can support material technical claims with current authoritative sources.
- [ ] I practiced safely where the objective requires hands-on work; I used no dumps or recalled questions.
- [ ] I checked every **VERIFY CURRENT** item against current official sources.
- [ ] I reviewed the live exam contract before scheduling.

## Applied traffic and security decisions

The [Istio documentation](https://istio.io/latest/docs/) describes traffic management, security and diagnostic configuration. Consider one storefront and two versions of a pricing service.

| Requirement | Decision | Evidence or failure |
|---|---|---|
| Split production traffic 90/10 | Declare destinations and weights, with version subsets where used | backend labels, request distribution and errors; healthy routes must reference healthy subsets |
| Authenticate workload transport | Choose appropriate peer authentication and workload identity settings | peer identity and internal connection test; ingress TLS alone is insufficient |
| Permit only checkout workload | Apply authorization using intended identities | positive and negative call tests; authentication is not authorization |
| Publish public endpoint | Configure ingress listener, host, TLS and route consistently | certificate/hostname, listener, route and backend readiness |
| Change mesh version | Supported upgrade strategy with data-plane compatibility | revision status, data-plane versions and smoke tests |

### Tabletop: traffic split regression

Draw two versions of pricing, selectors and a 90/10 route. Suppose the new subset has no matching ready endpoints; requests routed to it fail although the old subset is healthy. Verify route selection, subsets and endpoints before changing policy. Restore the good route, compare application errors, then propose an authenticated-only test with two caller identities. Add a retry decision; retries of non-idempotent transactions can duplicate effects without safeguards.

**VERIFY CURRENT:** Check deployment mode, supported APIs and version-specific commands before trying this on a disposable mesh. Tabletop not executed.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice prompts added December 30, 2026. They are not recalled exam questions.

1. Ten percent of requests route to a version with no usable endpoints. Why isn't overall Deployment replica count sufficient?
2. An encrypted mesh connection is established. Does this automatically permit calls to all services?
3. What distinguishes peer authentication from authorization?
4. An ingress certificate works but internal plaintext persists. Which boundary remains?
5. Why review retries for payment creation?
6. The Kubernetes API accepted route configuration but requests fail. What should you inspect?
7. How does a staged mesh upgrade reduce risk?
8. One workload is allowed and another denied. Which evidence is relevant?

### Answer checkpoints

1. Subset selection can narrow ready backends to zero despite available parent Service replicas. Check actual subset labels and endpoints.
2. No. Encryption/authentication and authorization differ; the request must pass applicable authorization policy. An explicit ALLOW may not be needed when no ALLOW policy applies.
3. Peer authentication governs how workload transport identities are authenticated; authorization determines permitted requests.
4. Edge TLS does not automatically secure internal transport. Check mesh peer authentication and data-plane settings.
5. Retrying a partially completed non-idempotent operation can duplicate effects. Evaluate idempotency, limits and timeouts.
6. Effective route selection, data-plane synchronization, backend readiness, request logs and metrics. Persistence in the API is not end-to-end proof.
7. A limited revision/workload cohort exposes compatibility failure before wider rollout. Compare behavior against baseline.
8. Compare source identities, selected authorization policy and request attributes. Successful access by one caller does not prove access for another.

### Distinctions to retain

- Control plane configures; data plane handles traffic; application implements business behavior.
- Routing chooses destination; authentication establishes identity; authorization determines access.
- Ingress TLS and internal mTLS protect different boundaries.

Readiness evidence: explain the split and failure path, identify ingress and internal controls, and practice version-appropriate diagnostic steps.

## Key terms and phrases

| Term or phrase | Objective section |
|---|---|
| Installing Istio with istioctl or Helm | [Domain 1](#domain-1) |
| Installing Istio in Sidecar or Ambient Mode | [Domain 1](#domain-1) |
| Customizing your Istio Installation | [Domain 1](#domain-1) |
| Upgrading Istio (Canary, In-Place) | [Domain 1](#domain-1) |
| Configuring Ingress and Egress Traffic | [Domain 2](#domain-2) |
| Configuring Routing within a Service Mesh | [Domain 2](#domain-2) |
| Defining Traffic Policies with Destination Rules | [Domain 2](#domain-2) |
| Configuring Traffic Shifting | [Domain 2](#domain-2) |
| Connecting In-Mesh Workloads to External Workloads and Services | [Domain 2](#domain-2) |
| Using Resilience Features (circuit breaking, failover, outlier detection, timeouts, retries) | [Domain 2](#domain-2) |
| Using Fault Injection | [Domain 2](#domain-2) |
| Configuring Authorization | [Domain 3](#domain-3) |
| Configuring Authentication (mTLS, JWT) | [Domain 3](#domain-3) |
| Securing Edge Traffic with TLS | [Domain 3](#domain-3) |
| Troubleshooting Configuration | [Domain 4](#domain-4) |
| Troubleshooting the Mesh Control Plane | [Domain 4](#domain-4) |
| Troubleshooting the Mesh Data Plane | [Domain 4](#domain-4) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. Choose references that fit your gaps; reading, note-taking, lab setup and review add time beyond the estimates below.

| Resource | Access | Estimated time | Best use and caveat |
|---|---|---:|---|
| [Istio documentation](https://istio.io/latest/docs/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [Istio Service Mesh Essentials (LFS245)](https://training.linuxfoundation.org/training/istio-service-mesh-essentials-lfs245/) | Paid | Duration not published | The public page positions the course as ICA preparation and lists labs; a Kubernetes cluster is required. Match course versions to the current exam. |
| [Official exam objectives](https://training.linuxfoundation.org/certification/istio-certified-associate-ica/) | Public | About 1–2 hours to map (library estimate) | Defines the exam scope baseline; it is not a complete course. |
| [CNCF public curriculum index](https://github.com/cncf/curriculum/blob/main/README.md) | Public | About 1–2 hours to locate and map (library estimate) | Objective aid, not a tutorial; use the current Linux Foundation exam page if details differ. |

Use the central [learning resources catalog](../docs/LEARNING-RESOURCES.md) for shared routes. This page has no **Sources + objectives checked** or community-review status.
