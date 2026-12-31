---
exam_code: HPE6-A88
vendor_id: aruba
official_blueprint: https://certification-learning.hpe.com/tr/datasheet/exam/HPE6-A88?version=2
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# HPE Advanced Product Certified, ClearPass Study Guide

> **Independent AI-assisted resource — review required.** HPE’s exam page publishes the weighted domains below. Product behavior and version-sensitive configuration require current documentation; this guide is not a production runbook.

> **About related items:** A `Related item:` callout adds useful product context beyond HPE’s published objective wording; it is not an additional exam claim.

**Credential mapping:** The provider path labels this Advanced Product Certified, ClearPass and has no public path code. HPE maps the exam to HPE6-A88.

**December 31 scope check:** The [June 2025 revision 4 HPE exam preparation PDF](https://certification-learning.hpe.com/tr/datasheet/exam/HPE6-A88?version=1#page=2) confirms the eight existing published weights and lists 50 questions, 90 minutes and 70% passing. This is a dated scope confirmation, not a full-current release or lab review.

## Objective map

| Published domain | Weight | Scope summary |
|---|---:|---|
| NAC and Security | 15% | Network access control and security concepts. |
| Modules and Components | 10% | ClearPass modules and system components. |
| AAA | 10% | Authentication, authorization and accounting setup. |
| Service Configuration | 15% | Configuration of access services and policy flow. |
| Guest and Captive Portal | 10% | Guest access and captive portal workflows. |
| Roles and Segmentation | 15% | Role assignment and network segmentation. |
| Onboarding and Posture | 10% | Device onboarding and posture-related workflow. |
| Server Administration | 15% | ClearPass administration, monitoring and reporting. |

## Study guide

### NAC and Security — 15% {#domain-1}

Network access control combines identity, device context and policy to decide whether a connection is allowed and what access it receives. Security depends on both policy design and the availability of authentication services.

**Original scenario:** An employee connects successfully but reaches a restricted role. Compare identity, device classification, policy evaluation and endpoint state before changing access.

**Related item:** Keep an approved fallback for administrator access so a failed policy update does not lock out management.

### Modules and Components — 10% {#domain-2}

ClearPass includes components for policy, guest, onboarding and posture workflows. Understand each component’s role, data dependencies and responsibility boundary from the current guide.

**Original scenario:** A guest portal works but a registered device does not receive the expected access. Map the workflow across identity, service, enforcement and endpoint state.

**Related item:** A component health signal should be correlated with service impact and event history.

### AAA — 10% {#domain-3}

Authentication establishes identity; authorization selects permitted actions or access; accounting records session activity. An accepted login is not proof that role or network authorization is correct.

**Original scenario:** A client authenticates but cannot reach its expected application. Separate authentication outcome, role assignment, enforcement result and network forwarding evidence.

**Related item:** RADIUS and directory dependencies should be documented with ownership and failure behavior.

### Service Configuration — 15% {#domain-4}

Services select policy logic using configured conditions and sources. Compare the request attributes and expected service match before editing rules.

**Original scenario:** A device matches a catch-all service instead of the intended policy. Review service conditions, evaluation order and observed request attributes in an authorized environment.

**Related item:** Preserve the working policy and a recovery path before changing service matching.

### Guest and Captive Portal — 10% {#domain-5}

Guest workflows provide limited access and may use a portal for registration or terms. Validate both portal reachability and the resulting network authorization.

**Original scenario:** A visitor completes registration but cannot reach the internet. Distinguish portal completion from role assignment, VLAN/segment delivery and upstream forwarding.

**Related item:** Guest identity and retention rules should align with organizational policy.

### Roles and Segmentation — 15% {#domain-6}

Roles can map identity and context to different access. Segmentation reduces the traffic a user or device can reach, but actual behavior depends on policy, enforcement and supported infrastructure.

**Original scenario:** A managed endpoint receives a broader role than intended. Compare classification, authorization attributes, role mapping and enforcement points.

**Related item:** Role changes can affect active sessions; test policies in a bounded environment and define rollback.

### Onboarding and Posture — 10% {#domain-7}

Onboarding registers or configures endpoints. Posture evaluates device state against policy. Both depend on client/platform support and current system configuration.

**Original scenario:** A newly enrolled device is quarantined. Compare enrollment state, posture evidence, policy decision and required remediation without assuming a single component is responsible.

**Related item:** Device readiness rules should state what is measured and what remediation is approved.

### Server Administration — 15% {#domain-8}

Administration includes service health, capacity, reporting, changes and integration status. Monitoring should connect alerts to an owner and a response path.

**Original scenario:** Authentication delays begin after an upstream directory change. Correlate event time, server health, request latency and dependency state before attributing cause.

**Related item:** Keep an auditable record of policy changes and administrator access.

## Applied learning and worked examples

### Follow a network access request end to end
A typical network access design separates the supplicant (client), authenticator (network access device), and AAA service. RADIUS carries requests/results between compatible network equipment and the AAA server; directories or certificate services may validate identity. Authentication identifies a claimant, authorization determines permitted role/access, and accounting provides session/event evidence. ClearPass Policy Manager evaluates configured services and enforcement logic. Guest supports visitor access, Onboard supports device credential provisioning, and OnGuard provides posture-related context; exact licensing, feature behavior and integration depend on supported current versions. Device profiling is context, not independent identity proof.

### Policy selection and segmentation
A fictional employee connects through a wired port. Compare observed request attributes, selected service, authentication method, identity source, role mapping, enforcement result and effective network access. A certificate-based method depends on trust chain, validity, identity and configuration; do not bypass trust to fix an error. A managed device may qualify for employee role, guest for limited internet access, and unidentified endpoints for restricted access according to approved policy. Dynamic assignment is only meaningful if switches/gateways support the returned enforcement attributes and apply them. Test approved permitted and denied flows in an authorized sandbox; do not equate an accept response with end-to-end success.

### Guest, posture, availability and operations
Successful guest portal registration does not prove correct VLAN/role or upstream reachability. Onboarding establishes credentials and supported configuration; a posture check can assess device compliance context, not establish identity alone. Compare access-request logs and policy decision evidence with network/client state before changing policy. Plan server/cluster compatibility, DNS/NTP, certificates, directory connectivity, authorized administrators, backups and recovery; a failed AAA dependency should have an explicitly approved failure behavior, not automatic unrestricted access. Manage retention and least-privilege access to diagnostics. No actual account, network, configuration or lab was used.

## Readiness check

- Explain the eight weighted domains and the distinct AAA responsibilities.
- Trace a request through service selection, identity, authorization and enforcement.
- Distinguish guest, onboarding, posture and role/segmentation workflows.
- Identify product release, directory, RADIUS, license and infrastructure dependencies.
- Validate behavior only in a current, authorized test environment.

## Scenario checks and exam distinctions

Original scenarios, not actual exam questions. Calculations and situations are fictional.

### Knowledge checks

1. What's the difference between authentication and authorization?
2. ClearPass accepts the session but client cannot reach an approved app. What should be verified?
3. Is device profiling proof of identity?
4. Which product areas support guest, device onboarding and posture?
5. A request selects an unexpected service. First evidence?
6. A certificate has expired. Should trust validation be disabled?
7. Portal registration succeeded but no internet access. Why?
8. Why plan AAA failure conditions?

### Answer checkpoints

1. Identity validation versus the resulting permitted actions/access.
2. Returned role, effective enforcement, VLAN/route and client path; accept alone does not prove authorization.
3. No; it provides contextual classification and risk evidence.
4. Guest, Onboard, OnGuard respectively; check current capabilities and entitlements.
5. Request attributes and matched service conditions/order, then role and enforcement results.
6. No; correct supported certificate/trust configuration via authorized process.
7. Check resulting role/VLAN, address, gateway, forwarding and policy; portal and network admission differ.
8. Identity dependency downtime can affect access; use approved restricted fallback and management recovery, not broad bypass.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [NAC](#domain-1) | Network access control evaluates who or what may connect and under which policy. |
| [AAA](#domain-3) | Authentication, authorization and accounting. |
| [Authentication](#domain-3) | Establishing identity of a user or device. |
| [Authorization](#domain-3) | Determining what an authenticated identity may access. |
| [Accounting](#domain-3) | Recording session activity and usage. |
| [RADIUS](#domain-3) | Protocol commonly used for network access authentication and accounting. |
| [Directory service](#domain-3) | Central identity store queried for users or groups. |
| [Service](#domain-4) | Policy processing configuration selected for an access request. |
| [Policy evaluation](#domain-4) | Applying rules and attributes to reach an access decision. |
| [Enforcement](#domain-6) | Applying the result of a policy decision to network access. |
| [Role](#domain-6) | Named access context assigned to a user or device. |
| [Segmentation](#domain-6) | Separation of reachable network resources by policy or topology. |
| [Guest access](#domain-5) | Controlled network access for visitors. |
| [Captive portal](#domain-5) | Web flow used for guest registration or access policy interaction. |
| [Onboarding](#domain-7) | Registration or configuration of an endpoint for network access. |
| [Posture](#domain-7) | Endpoint-state information used in access decisions. |
| [Endpoint](#domain-1) | User or device requesting a network connection. |
| [Device classification](#domain-7) | Identification of endpoint type or attributes. |
| [Remediation](#domain-7) | Approved action to address a posture or policy finding. |
| [ClearPass Policy Manager](#domain-2) | Central policy component in the HPE Aruba ClearPass platform. |
| [ClearPass Guest](#domain-5) | Guest workflow component in the ClearPass product family. |
| [ClearPass OnGuard](#domain-7) | ClearPass posture-related component; current feature support must be checked. |
| [ClearPass Onboard](#domain-7) | ClearPass onboarding-related component. |
| [Authentication source](#domain-3) | System queried to validate identity or attributes. |
| [Certificate](#domain-3) | Signed credential used to establish identity or trust. |
| [Trust chain](#domain-1) | Sequence of certificate issuers leading to a trusted authority. |
| [Dynamic segmentation](#domain-6) | Policy-driven assignment of network traffic treatment. |
| [VLAN](#domain-6) | Virtual LAN used to separate layer-2 traffic. |
| [RADIUS accounting](#domain-3) | Records of authentication and session activity. |
| [Audit log](#domain-8) | Time-ordered record of administrative or system events. |
| [Service health](#domain-8) | Operational state of an access-policy service and its dependencies. |
| [Fallback access](#domain-1) | Controlled recovery route when normal authentication is unavailable. |
| [Least privilege](#domain-8) | Granting only the permissions required for a task. |
| [Change record](#domain-8) | Account of the reason, owner and outcome of a configuration change. |
| [Release boundary](#domain-8) | Product version context to which a feature statement applies. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource.

- [HPE6-A88 exam objectives](https://certification-learning.hpe.com/tr/datasheet/exam/HPE6-A88?version=2) — **about 45–75 minutes** to map all weighted domains (library estimate).
- [APC ClearPass credential page](https://certification-learning.hpe.com/tr/datasheet/certification/APC-ClearPass?version=2) — **about 15–25 minutes** to confirm credential details (library estimate).
- [ClearPass Policy Manager 6.11 guide](https://arubanetworking.hpe.com/techdocs/ClearPass/6.11/PolicyManager/Content/CPPM_UserGuide/About%20ClearPass/About_ClearPass.htm) — **about 60–90 minutes** to inspect concepts and linked guides (library estimate); release 6.11 is not asserted as the exam baseline.
- [Implementing Network Security course](https://certification-learning.hpe.com/tr/datasheet/course/0001210365?version=1) — five-day course with labs; **about 60–90 minutes** to compare its outline against the exam map (library estimate); training is supplementary.

**Study state:** Review required. No ClearPass system or lab was accessed.
