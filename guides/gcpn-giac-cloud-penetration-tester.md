---
exam_code: GCPN
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/cloud-penetration-tester-gcpn
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GCPN Cloud Penetration Tester Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC credential page](https://www.giac.org/certifications/cloud-penetration-tester-gcpn) publishes the objective headings below. Checked 2026-12-23. This limited guide does not claim to replace the candidate-account exam version or a complete technical course. Examples and practices are original and synthetic.

> **About related items:** The items below support published objective topics and do not extend exam coverage.

> **Related item:** Use provider and standards references to understand implementation context; they are supporting material, not issuer-published exam objectives.

## Scope and public exam information

GIAC currently lists this as a Practitioner credential with Register now and Renew. Its public page states: 75 questions, 2 hours, 70% on/after 2021-02-13. GIAC directs candidates to their account for attempt-specific details; the page can change and does not establish a candidate's exact exam version.

The public page contains **12 unweighted objective headings**. They are retained as the guide boundary; no hidden weights or tasks are inferred. Product behavior, standards and course details may change.

## Objective map

| Public objective | Study focus |
|---|---|
| AWS Authentication and Cloud Services | Cloud authentication and authorization analysis asks which principal is represented, what trust and policy boundaries apply, and what resources that identity could affect. AWS… |
| Azure Functions and Windows Containers | Serverless functions and Windows containers introduce distinct identity, configuration, dependency and isolation boundaries; assessment should reason about those boundaries and… |
| Cloud CLI and Application Mapping | Command-line tools are administrative interfaces whose authority comes from the active account, identity context and configured permissions; application mapping is an inventory and… |
| Cloud Native Applications and CI/CD Pipelines | Cloud-native security review follows code, build, artifact, deployment and runtime trust boundaries, asking where provenance, approvals, dependencies and identities are checked. CI/CD… |
| Cloud Penetration Testing Fundamentals | Penetration testing is a bounded assessment conducted under explicit written authorization that defines assets, dates, methods, data handling, contacts and stop conditions. In cloud… |
| Containers and Kubernetes Structure | Container and Kubernetes architecture includes images, workloads, control-plane APIs, identities, network policy and persistence; each layer has separate security responsibilities and… |
| Discovering Cloud Services and Data | Service and data discovery should be understood as authorized inventory: determine what assets and data classes an organization believes it operates, then compare that inventory with… |
| Microsoft Azure Cloud Services and Attacks | Cloud service attack analysis can be taught as a defensive chain of preconditions, identity or configuration weakness, potential impact and mitigation, using synthetic scenarios. Keep… |
| Password Attacks on Cloud Environments | Password-related risk includes weak or reused secrets, unsafe recovery, exposed authentication material and inadequate monitoring; the study focus should be controls and recognition, not… |
| Red Team Penetration Testing of Cloud Environments | Red-team work emulates selected adversary objectives to assess people, process and technology under explicit authorization, scope and safety controls. Use ATT&CK to describe behaviors at… |
| Redirection and Attack Obfuscation | Redirects and obfuscation can complicate the interpretation of URLs, logs and observed behavior, so defenders should preserve original artifacts and document transformations and… |
| Web Application Attacks | Web application risk is best organized around trust boundaries, input handling, authentication/authorization, session/data protection and observable impact. OWASP’s testing guide… |

## Objective notes and safe practice

### AWS Authentication and Cloud Services

Cloud authentication and authorization analysis asks which principal is represented, what trust and policy boundaries apply, and what resources that identity could affect. AWS documentation shows that KMS authorization can involve key policies, IAM policies, grants and endpoint policies, illustrating why a finding must be interpreted in its exact service context. **Sources:** GIAC GCPN; AWS KMS policy best practices. **Practice:** Review a wholly fictional permission summary and identify least-privilege concerns and owner-directed mitigations; do not obtain, test or use credentials.

### Azure Functions and Windows Containers

Serverless functions and Windows containers introduce distinct identity, configuration, dependency and isolation boundaries; assessment should reason about those boundaries and deployment ownership rather than assume the host model is interchangeable. Keep conclusions tied to documented configuration and version context, and frame weaknesses as remediation findings. **Sources:** GIAC GCPN; Microsoft Azure identity and monitoring guidance; Kubernetes security concepts for container-boundary context only. **Practice:** From fictional architecture cards, identify where secrets should not be embedded, which identities need review and what evidence an owner should collect.

### Cloud CLI and Application Mapping

Command-line tools are administrative interfaces whose authority comes from the active account, identity context and configured permissions; application mapping is an inventory and relationship-modeling task. A safe review records which fictional component calls which service, data class and identity, without enumerating or probing real endpoints. **Sources:** GIAC GCPN; AWS KMS policy guidance; Azure identity guidance. **Practice:** Complete a synthetic application-to-service dependency map and flag overbroad identity scope and undocumented data flows; issue no commands.

### Cloud Native Applications and CI/CD Pipelines

Cloud-native security review follows code, build, artifact, deployment and runtime trust boundaries, asking where provenance, approvals, dependencies and identities are checked. CI/CD weaknesses can expand the blast radius of a compromised account or unreviewed change, so findings should connect a control gap to a concrete owner and defensive change. **Sources:** GIAC GCPN; Kubernetes security concepts; NIST CSF 2.0. **Practice:** Inspect an inert fictional pipeline diagram and rank missing review, artifact provenance and workload identity controls; do not execute builds or modify a real pipeline.

### Cloud Penetration Testing Fundamentals

Penetration testing is a bounded assessment conducted under explicit written authorization that defines assets, dates, methods, data handling, contacts and stop conditions. In cloud settings, shared responsibility and provider terms make authorization scope especially important; the guide should teach planning, evidence quality and reporting rather than provide reusable attack steps. **Sources:** GIAC GCPN; AWS incident-response guidance for responsibility context; OWASP WSTG for structured test planning vocabulary. **Practice:** Draft a fictional rules-of-engagement checklist and mark scope, exclusions, emergency contacts and evidence-handling requirements without performing a test.

### Containers and Kubernetes Structure

Container and Kubernetes architecture includes images, workloads, control-plane APIs, identities, network policy and persistence; each layer has separate security responsibilities and evidence. Kubernetes security and audit documentation help explain those boundaries, but the cluster’s managed-service configuration controls actual visibility and enforcement. **Sources:** GIAC GCPN; Kubernetes security concepts and auditing. **Practice:** Label a fictional cluster diagram with trust boundaries and owner-assigned hardening questions; do not deploy or attack a cluster.

### Discovering Cloud Services and Data

Service and data discovery should be understood as authorized inventory: determine what assets and data classes an organization believes it operates, then compare that inventory with approved records. Exposed or forgotten resources are risks to report through the owner’s process; this guide does not teach finding or accessing public targets. **Sources:** GIAC GCPN; NIST CSF 2.0; Google audit best practices for configuration review context. **Practice:** Reconcile a synthetic asset register against fictional architecture records and document an unowned resource as a governance finding, without querying live services.

### Microsoft Azure Cloud Services and Attacks

Cloud service attack analysis can be taught as a defensive chain of preconditions, identity or configuration weakness, potential impact and mitigation, using synthetic scenarios. Keep Azure-specific conclusions tied to current Microsoft documentation and distinguish a theoretical path from evidence that an event actually occurred. **Sources:** GIAC GCPN; Microsoft identity and monitoring/auditing guidance; MITRE ATT&CK as behavior vocabulary only. **Practice:** For a fictional service misconfiguration finding, write a four-part report—condition, possible impact, evidence limit and owner action—without reproducing exploitation.

### Password Attacks on Cloud Environments

Password-related risk includes weak or reused secrets, unsafe recovery, exposed authentication material and inadequate monitoring; the study focus should be controls and recognition, not attack execution. Defenses include appropriate authentication policy, secure recovery, least privilege, monitoring and response, with exact capabilities dependent on the identity platform and tenant configuration. **Sources:** GIAC GCPN; Azure identity guidance; NIST SP 800-61r3 for response framing. **Practice:** Review a synthetic identity-control checklist and prioritize remediation for reuse, recovery and alerting gaps; do not test or guess credentials.

### Red Team Penetration Testing of Cloud Environments

Red-team work emulates selected adversary objectives to assess people, process and technology under explicit authorization, scope and safety controls. Use ATT&CK to describe behaviors at a planning or reporting level, not as a mandatory sequence or proof of compromise; cloud provider boundaries and customer authority must be explicit. **Sources:** GIAC GCPN; MITRE ATT&CK resources; NIST SP 800-61r3. **Practice:** Build a tabletop-only scenario matrix linking a fictional objective to a defensive control, expected evidence and stop condition; no operational procedure is included.

### Redirection and Attack Obfuscation

Redirects and obfuscation can complicate the interpretation of URLs, logs and observed behavior, so defenders should preserve original artifacts and document transformations and uncertainty. Discussion should stay at the recognition and detection level; this packet intentionally provides no recipes for hiding activity, bypassing controls or steering users. **Sources:** GIAC GCPN; OWASP WSTG for safe web-assessment structure; MITRE ATT&CK as descriptive context. **Practice:** Compare a synthetic set of already-collected URL/log records and list normalization questions and detection evidence without generating redirects or obfuscated content.

### Web Application Attacks

Web application risk is best organized around trust boundaries, input handling, authentication/authorization, session/data protection and observable impact. OWASP’s testing guide provides a structured reference for authorized assessment, but this guide should explain defensive concepts and remediation rather than give exploit payloads or instructions for testing arbitrary sites. **Sources:** GIAC GCPN; OWASP WSTG; NIST CSF 2.0. **Practice:** Review an inert fictional design and synthetic finding summaries, then recommend validation and remediation owners without sending requests to any site.

## Authorization and safety boundary

Use only issuer course labs or an explicitly authorized disposable range. This guide does not provide payloads, credential attacks, evasion steps or instructions for testing public services. The practice prompts use synthetic evidence and configuration examples.

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource.

- **SEC588 Cloud Penetration Testing** — published duration: **6 days instructor-led or 36 self-paced hours**; self-paced access 4 months. This official affiliated preparation is optional, paid, and not an exam prerequisite; its scope does not guarantee full exam coverage. Confirm current delivery and details at [SANS](https://www.sans.org/cyber-security-courses/cloud-penetration-testing).

## Knowledge checks

1. What evidence supports the conclusion, and what relevant source or time period is missing?
2. Which assumption could change across versions, providers, architectures or operating contexts?
3. What authorization, privacy, safety or cost condition requires stopping?

**Review status:** review-required. No live product, customer system, paid course or lab was accessed or executed for this guide. The public outcomes, resource claims and technical details need independent review before this guide can be treated as verified.
