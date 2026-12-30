---
exam_code: KCNA
vendor_id: linux-foundation
official_blueprint: https://training.linuxfoundation.org/certification/kubernetes-cloud-native-associate/
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# KCNA Kubernetes and Cloud Native Associate Study Guide

> **Independent AI-assisted resource — REVIEW REQUIRED; HUMAN REVIEW PENDING.** This limited first guide is based on the public objective map captured 2026-12-23. Explanatory depth, full objective-to-source validation and product labs still need work. The [official Linux Foundation exam page](https://training.linuxfoundation.org/certification/kubernetes-cloud-native-associate/) is authoritative.

**Official objective baseline:** 2026-12-23; 4 weighted domains, total 100%<br>
**Official delivery snapshot:** This exam is an online, proctored, multiple-choice exam.; There are no prerequisites for this exam.; Certification Valid for 2 Years; Duration of Exam 90 minutes<br>
**VERIFY CURRENT:** Recheck the live version, eligibility, format, date, price, availability and blueprint before scheduling.

## How to use this limited guide

> **About related items:** A `Related item:` callout explains prerequisite, operational or adjacent concepts that help make an objective easier to understand. It is supporting context, not a claim that the topic is an exam objective.

Use the published domain map to plan study. For each competency, write a plain-language explanation, locate current authoritative documentation, and record observable evidence. Add a lab only when the official objectives and current documentation support a safe, reversible exercise. This guide remains **review-required** because it does not yet explain every competency in depth or establish that every claim and exercise has been verified.

## Published objective map

| Official domain | Weight | Guide section |
|---|---:|---|
| Kubernetes Fundamentals | 44% | [Domain 1](#domain-1) |
| Container Orchestration | 28% | [Domain 2](#domain-2) |
| Cloud Native Application Delivery | 16% | [Domain 3](#domain-3) |
| Cloud Native Architecture | 12% | [Domain 4](#domain-4) |

## Domain study prompts

### Domain 1

**Kubernetes Fundamentals — 44%**

**Published competencies:**
- Kubernetes Core Concepts
- Administration
- Scheduling
- Containerization

**Study task:** Use an original scenario involving Kubernetes Core Concepts; Administration; Scheduling. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Kubernetes Fundamentals*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 2

**Container Orchestration — 28%**

**Published competencies:**
- Networking
- Security
- Troubleshooting
- Storage

**Study task:** Use an original scenario involving Networking; Security; Troubleshooting. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Container Orchestration*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 3

**Cloud Native Application Delivery — 16%**

**Published competencies:**
- Application Delivery
- Debugging

**Study task:** Use an original scenario involving Application Delivery; Debugging. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Cloud Native Application Delivery*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 4

**Cloud Native Architecture — 12%**

**Published competencies:**
- Observability
- Cloud Native Ecosystem and Principles
- Cloud Native Community and Collaboration

**Study task:** Use an original scenario involving Observability; Cloud Native Ecosystem and Principles; Cloud Native Community and Collaboration. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Cloud Native Architecture*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

## Known gaps and next work

This first pass preserves the issuer objective map and points to official references. It does not yet provide complete technical explanations, objective-specific comparisons, comprehensive failure/recovery examples, detailed lab instructions or guide-wide claim validation. Learning links are starting points only. Keep the **review-required** status until those gaps and the source gate are addressed.

## Readiness checklist

- [ ] I can explain each published domain and competency in my own words.
- [ ] I can support material technical claims with current authoritative sources.
- [ ] I practiced safely where the objective requires hands-on work; I used no dumps or recalled questions.
- [ ] I checked every **VERIFY CURRENT** item against current official sources.
- [ ] I reviewed the live exam contract before scheduling.

## Applied architecture and failure modes

Use the [Kubernetes concepts](https://kubernetes.io/docs/concepts/) reference to trace a declarative application from its API object through scheduling, runtime, networking and observation. Consider an inventory API with a read-only web tier and persistent database.

| Need | Decision | Evidence or failure to inspect |
|---|---|---|
| Replace unhealthy stateless replicas | Deployment owns ReplicaSets that maintain Pods; use readiness to remove unavailable endpoints | desired/available replicas, Pod events, EndpointSlice readiness |
| Preserve database files | PersistentVolumeClaim requests durable storage independently of the container filesystem | PVC binding, storage class and application recovery; persistence alone is not backup |
| Reach changing Pod addresses | Service selects application labels and supplies a stable logical endpoint | compare Service selector, Pod labels, destination port and endpoints |
| Deploy a new image | CI builds/tests image, delivery changes desired Deployment state | approved artifact identity, rollout status and error-rate change |
| Interpret health | metrics indicate rate/latency/errors, logs show events, traces represent request paths | time-correlate telemetry rather than treating infrastructure uptime as successful transactions |

### Tabletop: one application, four layers

Sketch source → image registry → Deployment → ReplicaSet → Pod → Service → caller, then add PVC and API server. For each of these fictional states, write the component responsible and next evidence: no eligible nodes, `Running` but readiness fails, empty Service endpoints, an image pull failure, or a persistent claim that remains pending. Resolve only the indicated layer first; a restart does not fix a wrong selector or missing storage provisioning. **VERIFY CURRENT:** test equivalent manifests on a disposable cluster using the current docs; this exercise has not been run.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice prompts added December 30, 2026. They are not recalled exam questions.

1. A Deployment requests three replicas, two are ready. What is the difference between desired and available state?
2. A Pod stays Pending; the event reports insufficient CPU. Which component decision should you investigate before app logs?
3. Why should a client contact a Service instead of hard-coding a Pod IP?
4. A container is running but fails its readiness probe. Should it receive ordinary Service traffic?
5. A container filesystem is recreated during replacement. What resource relationship would protect database files from this lifecycle?
6. A pipeline produces an image successfully. Does this alone prove a production rollout completed?
7. Error rate rose during release but CPU utilization is unchanged. Which additional signals help localize the failure?
8. Why isn't a replica count of three evidence that a database can recover deleted data?

### Answer checkpoints

1. Three is the requested outcome; two is observed availability. Check controller status and unavailable Pods to find the gap.
2. The scheduler's placement decision, node allocatable capacity and requested CPU; a workload that never started may have no app logs.
3. Pod addresses can change as replicas are replaced. A Service provides stable discovery and selects eligible backends.
4. No: normally readiness determines endpoint eligibility. Investigate probe behavior rather than treating Running as healthy.
5. Mount a volume through a PVC bound to persistent storage; ensure the chosen storage semantics and recovery plan suit the database.
6. No: build success and deployment success are distinct. Verify desired artifact, rollout completion and live behavior.
7. Correlate request metrics, application logs and traces for the affected interval to distinguish downstream dependency failure from request rejection or latency.
8. Replicas address availability, not independent recoverability. Deletion can affect all copies; tested backups and restore objectives are separate.

### Distinctions to retain

- Image is packaged content; container is its running instance; Pod is the scheduling unit.
- Scheduler chooses a node; controller reconciles desired state; kubelet manages workload execution on the node.
- Readiness decides traffic eligibility, liveness assesses whether restart is appropriate, and successful business transactions need separate evidence.

Readiness evidence: explain the sketch and the five failure states without notes; use all four domains in the objective map and verify remaining scope before booking.

## Key terms and phrases

| Term or phrase | Objective section |
|---|---|
| Kubernetes Core Concepts | [Domain 1](#domain-1) |
| Administration | [Domain 1](#domain-1) |
| Scheduling | [Domain 1](#domain-1) |
| Containerization | [Domain 1](#domain-1) |
| Networking | [Domain 2](#domain-2) |
| Security | [Domain 2](#domain-2) |
| Troubleshooting | [Domain 2](#domain-2) |
| Storage | [Domain 2](#domain-2) |
| Application Delivery | [Domain 3](#domain-3) |
| Debugging | [Domain 3](#domain-3) |
| Observability | [Domain 4](#domain-4) |
| Cloud Native Ecosystem and Principles | [Domain 4](#domain-4) |
| Cloud Native Community and Collaboration | [Domain 4](#domain-4) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. Choose references that fit your gaps; reading, note-taking, lab setup and review add time beyond the estimates below.

| Resource | Access | Estimated time | Best use and caveat |
|---|---|---:|---|
| [Kubernetes concepts](https://kubernetes.io/docs/concepts/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [Official exam objectives](https://training.linuxfoundation.org/certification/kubernetes-cloud-native-associate/) | Public | About 1–2 hours to map (library estimate) | Defines the exam scope baseline; it is not a complete course. |
| [CNCF public curriculum index](https://github.com/cncf/curriculum/blob/main/README.md) | Public | About 1–2 hours to locate and map (library estimate) | Objective aid, not a tutorial; use the current Linux Foundation exam page if details differ. |

Use the central [learning resources catalog](../docs/LEARNING-RESOURCES.md) for shared routes. This page has no **Sources + objectives checked** or community-review status.
