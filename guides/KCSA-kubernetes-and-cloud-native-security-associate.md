---
exam_code: KCSA
vendor_id: linux-foundation
official_blueprint: https://training.linuxfoundation.org/certification/kubernetes-and-cloud-native-security-associate-kcsa/
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# KCSA Kubernetes and Cloud Native Security Associate Study Guide

> **Independent AI-assisted resource — REVIEW REQUIRED; HUMAN REVIEW PENDING.** This limited first guide is based on the public objective map captured 2026-12-23. Explanatory depth, full objective-to-source validation and product labs still need work. The [official Linux Foundation exam page](https://training.linuxfoundation.org/certification/kubernetes-and-cloud-native-security-associate-kcsa/) is authoritative.

**Official objective baseline:** 2026-12-23; 6 weighted domains, total 100%<br>
**Official delivery snapshot:** This exam is an online, proctored, multiple-choice exam.; There are no prerequisites for this exam.; Certification Valid for 2 Years; Duration of Exam 90 minutes<br>
**VERIFY CURRENT:** Recheck the live version, eligibility, format, date, price, availability and blueprint before scheduling.

## How to use this limited guide

> **About related items:** A `Related item:` callout explains prerequisite, operational or adjacent concepts that help make an objective easier to understand. It is supporting context, not a claim that the topic is an exam objective.

Use the published domain map to plan study. For each competency, write a plain-language explanation, locate current authoritative documentation, and record observable evidence. Add a lab only when the official objectives and current documentation support a safe, reversible exercise. This guide remains **review-required** because it does not yet explain every competency in depth or establish that every claim and exercise has been verified.

## Published objective map

| Official domain | Weight | Guide section |
|---|---:|---|
| Overview of Cloud Native Security | 14% | [Domain 1](#domain-1) |
| Kubernetes Cluster Component Security | 22% | [Domain 2](#domain-2) |
| Kubernetes Security Fundamentals | 22% | [Domain 3](#domain-3) |
| Kubernetes Threat Model | 16% | [Domain 4](#domain-4) |
| Platform Security | 16% | [Domain 5](#domain-5) |
| Compliance and Security Frameworks | 10% | [Domain 6](#domain-6) |

## Domain study prompts

### Domain 1

**Overview of Cloud Native Security — 14%**

**Published competencies:**
- The 4Cs of Cloud Native Security
- Cloud Provider and Infrastructure Security
- Controls and Frameworks
- Isolation Techniques
- Artifact Repository and Image Security
- Workload and Application Code Security

**Study task:** Use an original scenario involving The 4Cs of Cloud Native Security; Cloud Provider and Infrastructure Security; Controls and Frameworks. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Overview of Cloud Native Security*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 2

**Kubernetes Cluster Component Security — 22%**

**Published competencies:**
- API Server
- Controller Manager
- Scheduler
- Kubelet
- Container Runtime
- KubeProxy
- Pod
- Etcd
- Container Networking
- Client Security
- Storage

**Study task:** Use an original scenario involving API Server; Controller Manager; Scheduler. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Kubernetes Cluster Component Security*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 3

**Kubernetes Security Fundamentals — 22%**

**Published competencies:**
- Pod Security Standards
- Pod Security Admissions
- Authentication
- Authorization
- Secrets
- Isolation and Segmentation
- Audit Logging
- Network Policy

**Study task:** Use an original scenario involving Pod Security Standards; Pod Security Admissions; Authentication. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Kubernetes Security Fundamentals*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 4

**Kubernetes Threat Model — 16%**

**Published competencies:**
- Kubernetes Trust Boundaries and Data Flow
- Persistence
- Denial of Service
- Malicious Code Execution and Compromised Applications in Containers
- Attacker on the Network
- Access to Sensitive Data
- Privilege Escalation

**Study task:** Use an original scenario involving Kubernetes Trust Boundaries and Data Flow; Persistence; Denial of Service. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Kubernetes Threat Model*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 5

**Platform Security — 16%**

**Published competencies:**
- Supply Chain Security
- Image Repository
- Observability
- Service Mesh
- PKI
- Connectivity
- Admission Control

**Study task:** Use an original scenario involving Supply Chain Security; Image Repository; Observability. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Platform Security*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 6

**Compliance and Security Frameworks — 10%**

**Published competencies:**
- Compliance Frameworks
- Threat Modelling Frameworks
- Supply Chain Compliance
- Automation and Tooling

**Study task:** Use an original scenario involving Compliance Frameworks; Threat Modelling Frameworks; Supply Chain Compliance. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Compliance and Security Frameworks*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

## Known gaps and next work

This first pass preserves the issuer objective map and points to official references. It does not yet provide complete technical explanations, objective-specific comparisons, comprehensive failure/recovery examples, detailed lab instructions or guide-wide claim validation. Learning links are starting points only. Keep the **review-required** status until those gaps and the source gate are addressed.

## Readiness checklist

- [ ] I can explain each published domain and competency in my own words.
- [ ] I can support material technical claims with current authoritative sources.
- [ ] I practiced safely where the objective requires hands-on work; I used no dumps or recalled questions.
- [ ] I checked every **VERIFY CURRENT** item against current official sources.
- [ ] I reviewed the live exam contract before scheduling.

## Applied architecture and failure modes

In a fictitious multitenant checkout cluster, a build publishes a container image and a deployment team runs it under a service account. Follow the trust boundaries in [Kubernetes security concepts](https://kubernetes.io/docs/concepts/security/). Separate cloud infrastructure, cluster, container and code threats; no single layer substitutes for the others.

| Exposure | Control decision | Verification evidence |
|---|---|---|
| Excessive Kubernetes API permissions | narrowly scoped Role/RoleBinding or appropriate ClusterRole reference; distinct service account | test whether intended resource verbs are permitted and unrelated ones denied |
| Pod permitted to run privileged | Pod Security Standards admission controls at suitable namespace level | admission rejection for a known noncompliant manifest; audit and warn are not enforcement |
| Compromised frontend reaches internal tiers | supported NetworkPolicy implementation; least-privilege ingress and egress | permitted frontend→API, denied frontend→database, DNS behavior |
| Untrusted build artifact | trusted registries, scan and verify provenance as appropriate, deploy known image digest | compare admitted digest to approved artifact; a clean scan is not proof of integrity |
| Sensitive values exposed | restrictive Secret access, encryption at rest as configured, avoid printing Secret payloads | access rules and relevant configuration; base64 representation is not encryption |
| Incident evidence lost | preserve audit and application records with protected retention and timestamps | actor, action, resource and outcome sufficient for investigation |

### Tabletop: investigate an unintended API read

Assume a workload account intended only to read a ConfigMap can also list Secrets. Record suspected blast radius, identify existing RoleBindings and ClusterRoleBindings, then design a narrowed permission set. Check both expected and prohibited actions as that identity; do not widen privileges to make the application work. Next sketch an admission policy that blocks privilege escalation and a traffic policy that isolates a private database. Record the distinction between current policy and historical audit evidence. **VERIFY CURRENT:** admission and network enforcement depend on cluster configuration; run on a disposable lab only. No live exercise executed.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice prompts added December 30, 2026. They are not recalled exam questions.

1. An API caller has authenticated successfully but receives Forbidden when reading a Secret. Which security function now matters?
2. Pod Security Admission is configured in warn mode only. Does a warning prevent admission?
3. A frontend can talk to every namespace. Which Kubernetes control can limit workload communications when supported by the data plane?
4. Why is merely base64-encoding a Secret inadequate protection?
5. An image has no known vulnerabilities in a scanner report. What separate supply-chain assurance is missing?
6. What evidence can show who changed a RoleBinding yesterday?
7. An application running as a nonroot user is exploited through an insecure API. Which security lesson applies?
8. A compliance requirement specifies restricted data access. What should an assessor collect beyond a policy document?

### Answer checkpoints

1. Authorization. Authentication establishes identity; RBAC or another configured authorizer determines whether an action is permitted.
2. No. Warn communicates violations; use the correct enforcing mode for denial and test its behavior.
3. NetworkPolicy, with an enforcing network plugin and rules matching the intended traffic. RBAC does not restrict ordinary Pod-to-Pod packets.
4. Base64 is reversible encoding; limit API access and confirm encryption-at-rest requirements separately.
5. Origin and integrity: for example artifact provenance and digest/signature verification. Vulnerability findings and artifact authenticity answer different questions.
6. Kubernetes audit records if enabled and retained, correlating actor, request and result. Current binding state alone cannot establish historical authorship.
7. Layered security. Container execution restrictions reduce certain risks but do not remove vulnerable application logic.
8. Current configuration, successful allowed-access test, failed prohibited-access test, retained logs and remediation records. Control operation is stronger evidence than intent.

### Distinctions to retain

- Authentication identifies; authorization grants verbs; admission evaluates requests after authorization and before persistence.
- Pod Security Standards describe workload configuration; RBAC governs API access; NetworkPolicy governs selected traffic under an enforcing plugin.
- Scan, signature, audit and compliance evidence are complementary, not synonyms.

Readiness evidence: explain the six-domain trust map, describe both prevention and detection for each exposure, and identify how a control failure would be observed.

## Key terms and phrases

| Term or phrase | Objective section |
|---|---|
| The 4Cs of Cloud Native Security | [Domain 1](#domain-1) |
| Cloud Provider and Infrastructure Security | [Domain 1](#domain-1) |
| Controls and Frameworks | [Domain 1](#domain-1) |
| Isolation Techniques | [Domain 1](#domain-1) |
| Artifact Repository and Image Security | [Domain 1](#domain-1) |
| Workload and Application Code Security | [Domain 1](#domain-1) |
| API Server | [Domain 2](#domain-2) |
| Controller Manager | [Domain 2](#domain-2) |
| Scheduler | [Domain 2](#domain-2) |
| Kubelet | [Domain 2](#domain-2) |
| Container Runtime | [Domain 2](#domain-2) |
| KubeProxy | [Domain 2](#domain-2) |
| Pod | [Domain 2](#domain-2) |
| Etcd | [Domain 2](#domain-2) |
| Container Networking | [Domain 2](#domain-2) |
| Client Security | [Domain 2](#domain-2) |
| Storage | [Domain 2](#domain-2) |
| Pod Security Standards | [Domain 3](#domain-3) |
| Pod Security Admissions | [Domain 3](#domain-3) |
| Authentication | [Domain 3](#domain-3) |
| Authorization | [Domain 3](#domain-3) |
| Secrets | [Domain 3](#domain-3) |
| Isolation and Segmentation | [Domain 3](#domain-3) |
| Audit Logging | [Domain 3](#domain-3) |
| Network Policy | [Domain 3](#domain-3) |
| Kubernetes Trust Boundaries and Data Flow | [Domain 4](#domain-4) |
| Persistence | [Domain 4](#domain-4) |
| Denial of Service | [Domain 4](#domain-4) |
| Malicious Code Execution and Compromised Applications in Containers | [Domain 4](#domain-4) |
| Attacker on the Network | [Domain 4](#domain-4) |
| Access to Sensitive Data | [Domain 4](#domain-4) |
| Privilege Escalation | [Domain 4](#domain-4) |
| Supply Chain Security | [Domain 5](#domain-5) |
| Image Repository | [Domain 5](#domain-5) |
| Observability | [Domain 5](#domain-5) |
| Service Mesh | [Domain 5](#domain-5) |
| PKI | [Domain 5](#domain-5) |
| Connectivity | [Domain 5](#domain-5) |
| Admission Control | [Domain 5](#domain-5) |
| Compliance Frameworks | [Domain 6](#domain-6) |
| Threat Modelling Frameworks | [Domain 6](#domain-6) |
| Supply Chain Compliance | [Domain 6](#domain-6) |
| Automation and Tooling | [Domain 6](#domain-6) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. Choose references that fit your gaps; reading, note-taking, lab setup and review add time beyond the estimates below.

| Resource | Access | Estimated time | Best use and caveat |
|---|---|---:|---|
| [Kubernetes security concepts](https://kubernetes.io/docs/concepts/security/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [Kubernetes Security Essentials (LFS260)](https://training.linuxfoundation.org/training/kubernetes-security-essentials-lfs260/) | Paid | About 26–30 hours (publisher estimate) | The public course targets CKS. It is supplementary for KCSA, not KCSA exam preparation. |
| [Official exam objectives](https://training.linuxfoundation.org/certification/kubernetes-and-cloud-native-security-associate-kcsa/) | Public | About 1–2 hours to map (library estimate) | Defines the exam scope baseline; it is not a complete course. |
| [CNCF public curriculum index](https://github.com/cncf/curriculum/blob/main/README.md) | Public | About 1–2 hours to locate and map (library estimate) | Objective aid, not a tutorial; use the current Linux Foundation exam page if details differ. |

Use the central [learning resources catalog](../docs/LEARNING-RESOURCES.md) for shared routes. This page has no **Sources + objectives checked** or community-review status.
