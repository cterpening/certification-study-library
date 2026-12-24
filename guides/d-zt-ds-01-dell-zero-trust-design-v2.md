---
exam_code: D-ZT-DS-01
vendor_id: dell
official_blueprint: https://learning.dell.com/content/dell/en-us/home/certification-overview/available-exams.html?exam=D-ZT-DS-01
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# Dell Zero Trust Design v2 Study Guide

> **Independent AI-assisted resource — review required.** D-ZT-DS-01 is the current v2 assessment map. This guide teaches product-independent design reasoning and keeps Dell product examples supplemental. No product, identity tenant, lab or exam was accessed.

**Exam context:** Dell's [D-ZT-DS-01 page](https://learning.dell.com/content/dell/en-us/home/certification-overview/available-exams.html?exam=D-ZT-DS-01) publishes ten weighted domains: Introduction to Zero Trust (8%); Tenets and Pillars (14%); Applying Zero Trust (22%); Networks (12%); Data-centric (8%); Identity-based (8%); Cloud (4%); AI (6%); Hybrid (4%); Monitoring and Maintenance (14%). Dell's [D-ZT-DS-23 predecessor page](https://learning.dell.com/content/dell/en-us/home/certification-overview/available-exams.html?exam=D-ZT-DS-23) states it retired September 10, 2026; D-ZT-DS-01 became available September 11, 2026. The guide maps -01 only. Regional appointment availability and current training are unverified.

> **About related items:** Current product, standards and training references provide useful context around an objective, but only the Dell exam map defines tested scope.

## Introduction to Zero Trust (8%)

Zero Trust is a security approach that avoids granting implicit trust solely because a user or device is inside a network boundary. NIST SP 800-207 describes architecture concepts and deployment models. A design begins with protected resources, business risk, identities, devices, workloads, data flows and policy enforcement points. It then asks which context is needed to grant a particular access request and how the decision is observed.

Do not treat Zero Trust as a product, a one-time project or a claim that every access can be perfectly verified. Existing networks and applications may require phased migration. State the threat assumptions and what the design can and cannot enforce.

## Tenets and Pillars (14%)

Design around explicit verification, least privilege and a response to assumed compromise. Identity, device, network, application/workload, data and visibility/analytics are useful design lenses. These pillars interact: a strong identity decision can still be undermined by an unmanaged device, excessive data access or missing telemetry.

Map one business transaction from subject to resource. Identify the policy decision point, policy enforcement point, attributes used, decision result, session limits and evidence recorded. Dell's [Automation Platform security brief](https://www.dell.com/en-us/infohub/articles/dell-automation-platform-security-architecture-and-zero-trust-design-security-solution-brief) is one product-specific illustration, not a universal pillar taxonomy.

## Applying Zero Trust (22%)

This is the largest domain. Apply principles to a bounded resource and workflow. First identify the resource and owner, then define subject and device context, policy, authentication strength, allowed actions, data sensitivity and monitoring. Make access conditional on relevant evidence and revisit it as context changes. Avoid broad permanent privileges where a narrower time or task boundary is possible.

Account for legacy protocols, service identities, machine-to-machine access and user experience. A policy that cannot be enforced consistently can create bypass paths. Document exception owner, duration, compensating controls and removal condition. Introduce changes in phases with tests for legitimate access, denied access, logging and recovery.

**Scenario:** A fictional contractor needs read access to a sensitive project repository for two weeks. Specify identity proof, device posture, resource scope, expiration, download controls, monitoring, exception handling and the evidence that shows access was removed. Explain what changes if the contractor's device becomes noncompliant.

## Networks (12%)

Network controls can limit communication between users, devices, workloads and data. Segment by function and risk, reduce unnecessary reachability, and observe allowed flows. Network location alone is a weak identity signal; access decisions also need identity and resource context. Microsegmentation is useful when its policy and dependencies are understood, but broad segmentation labels do not prove that traffic is restricted as intended.

Design for policy enforcement across on-premises, cloud and remote access. Make dependency paths visible, including management and monitoring. Test both intended and unintended paths, and preserve a controlled route for administration and recovery. A network diagram is a hypothesis until configuration and observed traffic confirm it.

## Data-centric (8%)

Protect data according to sensitivity, business use and lifecycle. Classify it, identify owners, control access, protect it in transit and at rest where appropriate, monitor use and define retention/disposal. Data controls should follow the information across applications and locations. Encryption helps protect confidentiality but does not replace authorization, key management or endpoint protection.

For a data-sharing workflow, identify where copies are created, which users and workloads can access them, how labels and controls travel, and what happens at retention expiry. Minimize data exposure and define approved use. Legal and regulatory duties vary by context and require current specialist review.

## Identity-based (8%)

Identity decisions include human, workload and device principals. Use strong authentication appropriate to risk, least-privilege authorization, lifecycle management and protected credentials. Separate authentication (who or what is requesting) from authorization (which action is permitted). A successful login should not automatically grant access to every resource.

Review role and attribute assignments, privileged access, service identities, federation and deprovisioning. Expire or rotate access according to current policy; do not invent a universal interval. A strong design makes ownership and evidence visible for each identity type.

## Cloud (4%)

Cloud introduces provider and customer responsibility boundaries, dynamic resources and service-specific identity and logging controls. Identify what the provider manages and what the customer configures for the exact service. Apply the same resource-centric reasoning across public, private and managed services while accounting for provider-specific controls.

Avoid treating a cloud provider's native control as automatically sufficient for every workload. Verify service availability, identity integration, data location, logs and recovery behavior under the current contract and release.

## AI (6%)

AI services introduce model, data, prompt, tool and retrieval risks. Identify what a user can submit, what context the model can retrieve, which tools it can invoke, how outputs are used and what is logged. Apply least privilege to model-connected tools and data. Treat model-generated output as untrusted until checked against evidence and policy.

Protect training and inference data; consider prompt injection, sensitive-data exposure, model supply chain, unsafe tool calls and uneven outcomes. Test realistic misuse as well as expected use. Model families and safeguards change quickly, so product claims and policy requirements are **VERIFY CURRENT**.

## Hybrid (4%)

Hybrid designs span on-premises, cloud and remote environments. Maintain consistent identity and policy intent while documenting where enforcement, telemetry and administration differ. Shared credentials, direct network paths or duplicated policy can create gaps. Design explicit trust relationships and test the failure of a connecting identity, network or control service.

## Monitoring and Maintenance (14%)

Monitor policy decisions, identity changes, device posture, access patterns, data activity, control health and exceptions. Correlate events to investigate unusual or denied access without collecting more personal data than necessary. An alert needs an owner, triage method and response path. Measures should connect control behavior to risk reduction and user impact.

Maintain the design as resources, threats, providers and business use change. Review exceptions, privileged roles, segmentation, keys, integrations, logging coverage and recovery. Dell's [Zero Trust security solution brief](https://www.dell.com/en-us/infohub/articles/dell-powerprotect-data-domain-cybersecurity-framework-and-zero-trust-architecture) and [private-cloud security guidance](https://www.dell.com/en-us/infohub/articles/dell-distributed-private-cloud-solutions-security-best-practices) are product examples. They do not establish a universal implementation or the Dell exam's only design.

## Readiness checks

- Explain why network location alone should not create implicit trust.
- Draw a request path with subject, device, resource, policy decision, enforcement and telemetry.
- Design least-privilege access and an accountable time-bounded exception.
- Describe controls for network, data, identity, cloud, AI and hybrid domains without equating Zero Trust with one product.
- Identify monitoring evidence and a response owner for suspicious access.
- Explain how to phase and test a migration while maintaining recovery and legitimate-user access.
- Distinguish the current -01 scope from retired -23 and verify all volatile technical claims.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Zero Trust](#introduction-to-zero-trust-8) | Security approach that avoids implicit trust based only on network location. |
| [Protected resource](#introduction-to-zero-trust-8) | Data, service or system whose access must be governed. |
| [Subject](#tenets-and-pillars-14) | A human or workload identity requesting an action. |
| [Resource](#tenets-and-pillars-14) | The service or data object an access decision protects. |
| [Policy decision point](#tenets-and-pillars-14) | Function that evaluates context and determines whether access is allowed. |
| [Policy enforcement point](#tenets-and-pillars-14) | Function that applies the decision to a request or session. |
| [Explicit verification](#tenets-and-pillars-14) | Evaluating relevant identity and context before granting access. |
| [Least privilege](#tenets-and-pillars-14) | Limiting permissions to what a task needs. |
| [Assume breach](#tenets-and-pillars-14) | Design premise that compromise may occur and should be contained and detected. |
| [Pillar](#tenets-and-pillars-14) | A design lens such as identity, device, network, application, data or visibility. |
| [Contextual access](#applying-zero-trust-22) | Access decision based on relevant current attributes and risk. |
| [Continuous evaluation](#applying-zero-trust-22) | Reassessing access when context or risk changes. |
| [Exception](#applying-zero-trust-22) | Time-bounded departure from a standard policy with an owner and controls. |
| [Legacy protocol](#applying-zero-trust-22) | Older communication mechanism that may limit modern policy enforcement. |
| [Microsegmentation](#networks-12) | Restricting communication between workloads or resource groups. |
| [Network segment](#networks-12) | A grouping of network-connected systems with defined communication rules. |
| [Allowed flow](#networks-12) | A communication path explicitly permitted by policy. |
| [Data classification](#data-centric-8) | Categorizing information by sensitivity or handling requirements. |
| [Data lifecycle](#data-centric-8) | Creation, use, sharing, retention and disposal of information. |
| [Encryption](#data-centric-8) | Transforming data to limit readability without an appropriate key. |
| [Key management](#data-centric-8) | Governance and protection of cryptographic keys. |
| [Authentication](#identity-based-8) | Establishing which identity is making a request. |
| [Authorization](#identity-based-8) | Determining the actions an identity may perform. |
| [Workload identity](#identity-based-8) | Identity used by software, service or automation. |
| [Privileged access](#identity-based-8) | Access capable of changing security or system state. |
| [Federation](#identity-based-8) | Trust relationship that lets identities be recognized across systems. |
| [Shared responsibility](#cloud-4) | Division of security and operational duties between cloud provider and customer. |
| [Cloud service boundary](#cloud-4) | Provider-specific point where service operation and customer control divide. |
| [Prompt injection](#ai-6) | Input designed to alter model behavior or override intended instructions. |
| [Tool invocation](#ai-6) | Model-triggered request to an external function or system. |
| [Training data](#ai-6) | Examples used to fit model parameters. |
| [Inference data](#ai-6) | Inputs and context processed while producing an output. |
| [Hybrid environment](#hybrid-4) | Connected on-premises, cloud and remote resources with differing controls. |
| [Telemetry](#monitoring-and-maintenance-14) | Events and measurements used to observe system and policy behavior. |
| [Control health](#monitoring-and-maintenance-14) | Evidence that a security mechanism is operating as intended. |
| [Exception review](#monitoring-and-maintenance-14) | Periodic reassessment of approved deviations and their owners. |
| [Policy drift](#monitoring-and-maintenance-14) | Difference between intended policy and current implemented behavior. |

## Places to learn

This curated starting point is not a complete list or a requirement to consume every resource.

- **Estimated time: about 20–35 minutes** (guide estimate) — [Dell D-ZT-DS-01 exam page](https://learning.dell.com/content/dell/en-us/home/certification-overview/available-exams.html?exam=D-ZT-DS-01) — about 20–35 minutes to map the ten weights and -01 boundary; estimate from the public page.
- **Estimated time: not published** — [Dell Cybersecurity Training and Certification learning journey](https://learning.dell.com/content/dell/en-us/home/training/cybersecurity.html) — Dell's current page links an “Implement Zero Trust” learning step to the Zero Trust Design Proven Professional certification. The public page does not expose course components, total time, enrollment terms or a current D-ZT-DS-01 map; check the authenticated catalog and use official exam objectives for scope.
- **Estimated time: 4 hours in the overview; 5 hours 36 minutes in the course header** (O'Reilly listing conflict) — [CCZT Mindset Unlocked — Zero Trust Architecture Mastery](https://www.oreilly.com/videos/cczt-mindset-unlocked/9781808082610/) — optional third-party Zero Trust foundation covering architecture, governance, planning and implementation. It is tied to a CCZT badge, not Dell's credential, and does not address Dell products or prove D-ZT-DS-01 coverage. O'Reilly membership required; verify the current runtime.
- **Estimated time: about 60–90 minutes** (guide estimate) — [NIST SP 800-207: Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final) — about 60–90 minutes to read core principles and architecture models; estimate. It supports general concepts, not Dell-specific scope or products.
- **Estimated time: about 45–75 minutes** (guide estimate) — [NIST SP 800-207A](https://csrc.nist.gov/pubs/sp/800/207/a/final) — about 45–75 minutes for cloud-native application access concepts; estimated and supplemental.
- **Estimated time: about 60–90 minutes** (guide estimate) — [CISA Zero Trust Maturity Model v2.0](https://www.cisa.gov/sites/default/files/2023-04/CISA_Zero_Trust_Maturity_Model_Version_2_508c.pdf) — about 60–90 minutes, estimated, to compare pillars and maturity stages. CISA frames the model for federal agencies; use as guidance, not as a Dell blueprint.
- **Estimated time: about 20–35 minutes** (guide estimate) — [Dell PowerProtect Zero Trust architecture article](https://www.dell.com/en-us/infohub/articles/dell-powerprotect-data-domain-cybersecurity-framework-and-zero-trust-architecture) — about 20–35 minutes, estimated; one product-specific design example with release-dependent behavior.

**VERIFY CURRENT:** Identity products, AI threats and safeguards, cloud controls, service support, legal obligations and Dell product examples.

**Exam integrity:** No recalled questions or answers are included. All scenarios are original and hypothetical.
