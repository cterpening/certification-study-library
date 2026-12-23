---
exam_code: OKCON1
vendor_id: okta
official_blueprint: https://certification.okta.com/okcon1-okta-certified-consultant-hands-on-configuration-exam
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# Okta Certified Consultant Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The linked Okta study guide and exam page are authoritative.

**Scope and status:** OKCON1 was refreshed in November 2026. Current exam page requires active Administrator; the study guide still says active Professional and Administrator. This prerequisite conflict is unresolved: verify directly before registration. Guide remains review-required.

## Objective map

| Issuer topic area | Study focus |
|---|---|
| [Advanced sourcing](#topic-1) | Map authoritative attributes and precedence through an example with multiple directories. |
| [Custom administration and governance](#topic-2) | Design delegated admin and governance controls for a fictional organization. |
| [Policies and federation](#topic-3) | Choose policy and federation patterns based on user population, trust direction and assurance needs. |
| [Routing rules and access campaigns](#topic-4) | Explain how routing and access-certification campaigns affect user access. |
| [Implementation and verification](#topic-5) | Break a complex rollout into dependencies, test cases, owners and rollback conditions. |

## Topic 1: Advanced sourcing

Map authoritative attributes and precedence through an example with multiple directories. Test the effect of a source change before altering write-back or profile mappings.

**Practice:** Use a sandbox or fictional case. State the expected result, inspect evidence, identify one failure mode and record a safe rollback or containment step. Mark tenant-specific behavior **VERIFY CURRENT**.

## Topic 2: Custom administration and governance

Design delegated admin and governance controls for a fictional organization. Separate who can administer from who can request, approve and certify access.

**Practice:** Use a sandbox or fictional case. State the expected result, inspect evidence, identify one failure mode and record a safe rollback or containment step. Mark tenant-specific behavior **VERIFY CURRENT**.

## Topic 3: Policies and federation

Choose policy and federation patterns based on user population, trust direction and assurance needs. Use a decision record to explain alternatives and break-glass handling.

**Practice:** Use a sandbox or fictional case. State the expected result, inspect evidence, identify one failure mode and record a safe rollback or containment step. Mark tenant-specific behavior **VERIFY CURRENT**.

## Topic 4: Routing rules and access campaigns

Explain how routing and access-certification campaigns affect user access. Define population, evidence, reviewer, exception and escalation before initiating a campaign.

**Practice:** Use a sandbox or fictional case. State the expected result, inspect evidence, identify one failure mode and record a safe rollback or containment step. Mark tenant-specific behavior **VERIFY CURRENT**.

## Topic 5: Implementation and verification

Break a complex rollout into dependencies, test cases, owners and rollback conditions. Verify one scoped change in a non-production tenant and record observable outcomes.

**Practice:** Use a sandbox or fictional case. State the expected result, inspect evidence, identify one failure mode and record a safe rollback or containment step. Mark tenant-specific behavior **VERIFY CURRENT**.

> **Related item:** The linked Okta product documentation is supporting context for implementation behavior; it does not add or replace published exam objectives.

> **About related items:** A related item supplies useful context and does not expand the public objective map.

## Applied practice

Build a short, synthetic case that exercises at least two mapped topics. Record assumptions, permissions, expected evidence, failure handling and review conditions. Do not use customer data or change production settings.

## Readiness check

**Scenario:** Two directories provide conflicting values for an employee attribute. What is your implementation approach?

**Answer checkpoint:** Identify the authoritative source and ownership rule, test profile precedence and write-back behavior on a sample identity, then document impact, exceptions and rollback before a tenant-wide change.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| trust boundary | A point where identity, data or control moves between systems or owners. |
| least privilege | The smallest access set needed for a defined task. |
| issuer | The identity authority that creates a token or assertion. |
| audience | The intended resource or consumer named for a token. |
| scope | A bounded permission requested or granted for an operation. |
| authentication | Evidence used to establish who or what is acting. |
| authorization | The decision about which action an authenticated actor may perform. |
| provisioning | Creating, updating or removing an account or entitlement in another system. |
| lifecycle | The sequence of identity changes from entry through modification to exit. |
| profile mapping | Rules that map attributes between identity sources and applications. |
| federation | A trust relationship that lets one system accept identity assertions from another. |
| policy order | The sequence in which policy rules are evaluated. |
| event evidence | A timestamped record used to investigate a system action. |
| idempotency | A property where repeating an operation does not create an unintended duplicate effect. |
| rollback | A controlled way to reverse or contain a change. |
| acceptance criteria | Observable conditions that show a design or change meets its goal. |
| Advanced sourcing | Map authoritative attributes and precedence through an example with multiple directories. |
| Custom administration and governance | Design delegated admin and governance controls for a fictional organization. |
| Policies and federation | Choose policy and federation patterns based on user population, trust direction and assurance needs. |
| Routing rules and access campaigns | Explain how routing and access-certification campaigns affect user access. |
| Implementation and verification | Break a complex rollout into dependencies, test cases, owners and rollback conditions. |
| Attribute source | The system treated as authoritative for a profile attribute. |
| Attribute precedence | The rule used when multiple sources provide a value. |
| Write-back | Sending a changed attribute to an upstream or connected system. |
| Directory agent | A component that connects an on-premises directory to an identity service. |
| Identity Governance | Controls for requesting, approving, reviewing and managing access. |
| Access certification campaign | A time-bounded review of assigned access by designated reviewers. |
| Delegated administrator | An operator assigned a limited administrative role. |
| Routing rule | A condition that directs a sign-in to a selected identity provider. |
| Inbound federation | Trusting an external identity provider to authenticate users. |
| Authorization server | A token issuer that defines audience, scopes and access policy. |
| API Access Management | Capabilities for protecting APIs with token and authorization controls. |
| Approval path | The people and decisions required to authorize a request. |
| Exception owner | The person accountable for a nonstandard access or process case. |
| Tenant boundary | The separation between an identity tenant and external systems. |
| Rollback condition | An observable condition that triggers reversal or containment. |
| Access review | A check that assigned access remains appropriate. |
| Attribute ownership | Responsibility for the correctness and update of a data field. |
| Implementation plan | A sequence of work, dependencies and acceptance evidence. |
| Change window | An agreed period for a planned operational change. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every item.

- [Official exam page](https://certification.okta.com/okcon1-okta-certified-consultant-hands-on-configuration-exam) — current credential identity and registration details. **About 15–25 minutes** to review.
- [Official study guide](https://certification.okta.com/page/occ-hoc-exam-study-guide) — current scope and preparation pointers. **About 45–90 minutes** for a first-pass topic map; estimate is based on the number of topic tables and linked resources.
- [Okta product documentation](https://help.okta.com/) — current behavior and configuration reference; select only the pages relevant to your topic map. **About 1–2 hours** for a focused subset; estimate depends on experience.

Product versions, account entitlements and exam terms can change. Verify current details with Okta before practice or registration.
