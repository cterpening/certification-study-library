---
exam_code: HPE7-A02
vendor_id: aruba
official_blueprint: https://certification-learning.hpe.com/tr/datasheet/exam/HPE7-A02?version=5
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# Aruba Certified Professional, Network Security Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The current HPE page identifies the credential and exam, but its current objective table is empty. This guide does not claim the older objective list is current and does not reproduce exam questions.

> **About related items:** A `Related item:` callout adds useful product context beyond the issuer objective wording; it is not an additional exam claim.

**Provider-path mapping:** The provider lists ACP-NS; HPE identifies the exam as HPE7-A02. Current exam-page detailed objectives were not available in the checked page version. The older version 3 page is retained as historical evidence only: [HPE7-A02 version 3](https://certification-learning.hpe.com/tr/datasheet/exam/HPE7-A02?version=3). HPE’s [current credential page](https://certification-learning.hpe.com/tr/datasheet/certification/ACP-NS) and current exam page remain authoritative.

**Bounded scope:** HPE’s current credential summary supports a professional network-security preparation route. Exact current task groups, weights, and release baseline remain unpublished in the checked current page. Do not infer them from the historical map or from the Implementing Network Security course.

## Objective map

| Published domain | Weight | Scope |
|---|---:|---|
| Detailed objective map | Not published on current page | Current credential/exam identity is confirmed; task-level scope and weights remain an evidence gap. |

## Study guide

### Current objective status {#domain-1}

Use the current credential and exam pages to confirm exam identity and any changes before planning study. The historical version 3 objective list may suggest questions to investigate later, but it is not a current baseline.

**Original scenario:** A security team asks whether a new access-control policy is within the current certification scope. First verify the current HPE exam page and version; if it still exposes no task map, record the missing scope rather than treating course topics as exam requirements.

**Related item:** Product security work can affect management access and client connectivity. Validate policy changes in an authorized isolated environment and preserve a tested recovery path.

## Readiness check

- Confirm the HPE7-A02 identity and the current version of the exam page.
- Record that the current fetched table has no detailed objectives or weights.
- Keep the old version 3 outline visibly historical until HPE confirms whether it still applies.
- Separate course preparation from the exam contract and from tested product behavior.

## Applied study decisions

**Public scope recheck, December 31, 2026:** Issuer role describes intermediate Zero Trust, ClearPass authentication/context, role mapping, policies and Device Insight. The versioned PDF was not readable; do not infer weights. [Issuer source](https://certification-learning.hpe.com/tr/datacard/Exam/HPE7-A02). The following synthetic exercises are original learning aids, not actual exam questions.

**Identity-driven access case.** Model three endpoint types: managed employee laptop, guest and noninteractive printer. For each, define available identity signals, expected authentication path, permitted services and behavior for unknown or failed authentication. Separate authentication (who/what), authorization (what may happen), and enforcement (where policy is applied). In a synthetic ClearPass case, capture the request context, matched mapping, resulting enforcement and observed permitted/denied tests. Device visibility is evidence, not automatically authorization. Account for certificate expiry, network connectivity to required services and a narrowly defined failure policy. No real access-control change is needed.

## Scenario checks and exam distinctions

### Knowledge checks

1. A user successfully authenticates but receives an unexpected guest role. Which policy stages should be examined?
2. How should an unknown noninteractive endpoint be handled?
3. A certificate expires and many otherwise healthy managed clients cannot connect. Which distinction matters?
4. Device Insight learns a new device type. Is that alone permission to reach sensitive resources?
5. A policy allows authenticated employee traffic to a service. How would you demonstrate least privilege?
6. The policy manager record shows a permitted role but traffic is blocked. What should be investigated?

### Answer checkpoints

1. Context, role mapping and enforcement decisions, then the network device's received/applied result.
2. Apply approved restricted enrollment/unknown-device policy rather than inventing identity or granting broad trust.
3. Authentication dependency failure versus general network connectivity; validate certificate/time/trust.
4. No; classification contributes context, but authorization/enforcement must be explicitly defined.
5. Test intended success, unrelated access denial and the corresponding enforced role/policy evidence.
6. Confirm the enforcement result reached the correct device and inspect downstream path and policies.

### Readiness checklist

- Explain the role and required behavior before choosing a feature.
- Identify the relevant layer, failure domain and authorized test scope.
- Validate current platform documentation and supported combinations before hands-on work.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Current baseline](#domain-1) | The current HPE exam page used to establish scope. |
| [Historical objective map](#domain-1) | A prior page version; useful evidence of earlier scope, not proof of current tasks. |
| [Credential identity](#domain-1) | The HPE credential name and exam code associated with this provider path. |
| [Exam weight](#domain-1) | Percentage HPE assigns to a published exam domain; none is exposed in the checked current page. |
| [Course outline](#domain-1) | Training content that can support learning but cannot define exam objectives. |
| [AAA](#domain-1) | Authentication, authorization and accounting, separate control questions in network access. |
| [RADIUS](#domain-1) | A common protocol for centralized network-access authentication and accounting. |
| [ClearPass](#domain-1) | HPE Aruba network-access control product; its current feature set is release-sensitive. |
| [Dynamic segmentation](#domain-1) | Policy-based assignment of traffic treatment or access roles across supported infrastructure. |
| [Role](#domain-1) | A named policy context used to determine permitted network access. |
| [Posture](#domain-1) | Device-state information that may influence an access decision. |
| [Certificate authentication](#domain-1) | Use of a digital certificate to establish identity in an authentication flow. |
| [WIDS/WIPS](#domain-1) | Wireless intrusion detection and prevention capabilities. |
| [NAE](#domain-1) | Network Analytics Engine, a platform-specific analytics feature. |
| [ACL](#domain-1) | Access control list that matches traffic against configured rules. |
| [Control plane](#domain-1) | Network processes that establish or exchange forwarding state. |
| [Data plane](#domain-1) | Mechanisms that forward user traffic. |
| [Management plane](#domain-1) | Interfaces used to configure and observe infrastructure. |
| [Segmentation](#domain-1) | Separation of traffic or resources using network and policy boundaries. |
| [Least privilege](#domain-1) | Granting only the access needed for a specific task. |
| [Policy evaluation](#domain-1) | Applying configured conditions to determine an access result. |
| [Device classification](#domain-1) | Identification of endpoint type from observed attributes or behavior. |
| [Guest access](#domain-1) | A controlled onboarding and access path for visitors. |
| [Onboarding](#domain-1) | Registration or configuration of a device for network access. |
| [Packet capture](#domain-1) | Recorded packets used to inspect protocol exchanges. |
| [Event timeline](#domain-1) | Ordered observations used to relate an access result to changes or failures. |
| [Certificate authority](#domain-1) | Trust anchor that signs certificates used in an identity flow. |
| [RADIUS accounting](#domain-1) | Session records used to understand network-access usage. |
| [Fallback access](#domain-1) | A separately controlled access path for recovery when normal authentication fails. |
| [Change window](#domain-1) | Approved time period for a planned policy change. |
| [Rollback](#domain-1) | A safe return to an earlier known configuration after a failed change. |
| [VERIFY CURRENT](#domain-1) | A marker for release, feature, licensing or access details that may change. |
| [Source conflict](#domain-1) | Two sources differ or one current page omits details found in an older source. |
| [Scope gap](#domain-1) | A published-exam detail that could not be confirmed from the current issuer page. |
| [Exam integrity](#domain-1) | Excluding remembered, confidential or leaked live assessment content. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource.

- [Current HPE7-A02 exam page](https://certification-learning.hpe.com/tr/datasheet/exam/HPE7-A02?version=5) — **about 30–45 minutes** to review current scope and version fields (library estimate); the detailed objective table is empty in the checked version.
- [ACP-NS credential page](https://certification-learning.hpe.com/tr/datasheet/certification/ACP-NS) — **about 15–25 minutes** to confirm current credential wording (library estimate).
- [Implementing Network Security course](https://certification-learning.hpe.com/tr/datacard/course/0001210365) — **about 45–75 minutes** to compare its training outline with the current exam page (library estimate); course topics are supplementary, not exam scope.
- [ClearPass Policy Manager 6.11 documentation](https://arubanetworking.hpe.com/techdocs/ClearPass/6.11/PolicyManager/Content/CPPM_UserGuide/About%20ClearPass/About_ClearPass.htm) — **about 45–90 minutes** for current product concepts (library estimate); its release is not an HPE7-A02 exam baseline.

**Study state:** Review required. No product, tenant, exam or lab was accessed.
