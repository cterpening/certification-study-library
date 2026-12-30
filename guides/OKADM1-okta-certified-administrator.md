---
exam_code: OKADM1
vendor_id: okta
official_blueprint: https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# OKADM1 Okta Certified Administrator Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

These nine skills describe recommended expertise. Use the Okta study guide and your booked version to confirm detailed assessment requirements. [Access and preparation notes](../docs/references/okta.md)

**Preparation** — Active Okta Certified Professional required to register. Two years in technical work and one year using Okta are recommended.

**VERIFY CURRENT.** Remotely proctored, English. 15 multiple-choice items in 30 minutes, then four hands-on use cases in 135 minutes. These skills describe recommended expertise. Avoid inferring the four scored scenarios from them. [Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

**Scope of examples.** Check whether your tenant uses Classic Engine or Identity Engine. A Classic Engine reference provides context only for an Identity Engine exercise. Confirm policy evaluation in the appropriate documentation.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. For published weights see the [Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [User and group management](#domain-1) | — | 1 |
| [Directory Integration (AD/LDAP)](#domain-2) | — | 1 |
| [SSO Configuration (SAML/OIDC)](#domain-3) | — | 1 |
| [MFA Policies](#domain-4) | — | 1 |
| [Lifecycle Management](#domain-5) | — | 1 |
| [Access and Security Policies](#domain-6) | — | 1 |
| [App Integration](#domain-7) | — | 1 |
| [Troubleshooting and Logs](#domain-8) | — | 1 |
| [Workflow Automation (OKTA workflows)](#domain-9) | — | 1 |

## User and group management {#domain-1}

[Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam)

### 1 · Membership and assignments {#practice-1}

A user can receive application access through a group or through an individual assignment. Map access to job responsibilities and review direct grants when a user changes teams. [Provision cloud applications](https://help.okta.com/en-us/content/topics/provisioning/lcm/lcm-user-provision.htm)

**Try it** — List the user’s direct assignments and remaining groups before and after the transfer.

## Directory Integration (AD/LDAP) {#domain-2}

[Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam)

### 2 · Directory authority {#practice-2}

An external directory may own profile attributes while lifecycle behavior depends on the integration settings. Identify the source of each attribute and the configured response to deactivation before changing an account. [Make Active Directory the Profile Source](https://help.okta.com/en-us/content/topics/directory/directory_ad_enable_profile_source.htm)

**Try it** — Compare the authoritative directory value with the imported profile and mapping.

## SSO Configuration (SAML/OIDC) {#domain-3}

[Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam)

### 3 · SSO configuration {#practice-3}

SAML uses assertions while OpenID Connect uses an identity token. Both require a shared understanding of the identity and intended application. Match the application’s supported integration, issuer, destination and identifier conventions. [Get started with app integrations](https://help.okta.com/en-us/Content/Topics/Apps/apps-overview-get-started.htm)

**Try it** — Compare a synthetic incoming identity claim with the app’s expected login identifier.

## MFA Policies {#domain-4}

[Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam)

### 4 · Authentication requirements {#practice-4}

An application sign-in policy can require additional assurance depending on the conditions of the matched rule. Define required factors and check whether intended users can enroll and satisfy them. [Add an app sign-in policy rule](https://help.okta.com/oie/en-us/content/topics/identity-engine/policies/add-app-sign-on-policy-rule.htm)

**Try it** — Compare the matched sign-in requirement with the authenticators available to that user.

## Lifecycle Management {#domain-5}

[Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam)

### 5 · Lifecycle decisions {#practice-5}

A directory status change and a downstream application account change are distinct events. Document joiner, mover and leaver behavior for the profile source and each connected app. [Make Active Directory the Profile Source](https://help.okta.com/en-us/content/topics/directory/directory_ad_enable_profile_source.htm)

**Try it** — Trace the configured action on source deactivation and inspect the resulting status.

## Access and Security Policies {#domain-6}

[Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam)

### 6 · Policy matching {#practice-6}

Application access and sign-in assurance answer different questions. Rules can distinguish users by group and context. Test an ordinary user and an administrator against the same app, including the fallback rule. [Add an app sign-in policy rule](https://help.okta.com/oie/en-us/content/topics/identity-engine/policies/add-app-sign-on-policy-rule.htm)

**Try it** — Record each test user’s context, first applicable rule and existing session state.

## App Integration {#domain-7}

[Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam)

### 7 · Provisioning integration {#practice-7}

Single sign-on authenticates a person. Provisioning creates or updates the corresponding account where supported. Confirm whether an existing integration supports provisioning or a separate integration is required. [Provision cloud applications](https://help.okta.com/en-us/content/topics/provisioning/lcm/lcm-user-provision.htm)

**Try it** — Compare app assignment, provisioning configuration and target-side account status.

## Troubleshooting and Logs {#domain-8}

[Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam)

### 8 · System Log evidence {#practice-8}

System Log events provide timing, actor, action and outcome evidence for investigating a failed access request. Start with the smallest relevant time interval and correlate the user and application before widening the search. [System Log](https://help.okta.com/oie/en-us/Content/topics/reports/reports_syslog.htm)

**Try it** — Separate successful authentication events from the target app events for the same user.

## Workflow Automation (OKTA workflows) {#domain-9}

[Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam)

### 9 · Workflow outcomes {#practice-9}

A flow execution can contain multiple steps and the final status alone may not establish the intended business outcome. Inspect execution history and identify the first unexpected result before retrying any write. [View flow execution history](https://help.okta.com/wf/en-us/content/Topics/Workflows/execute/execution-history-view.htm)

**Try it** — Map a successful create step followed by a failed notification using a fictional ticket ID.

## Hands-on lab

A fictional employee moves departments. The old group grants a reporting app. A separate direct assignment also grants it.

Draw both paths, record the expected state after the transfer and test a second employee who should keep access.

**Expected reasoning** — Removing the old group membership alone leaves the direct assignment. Check the entitlement owner and remove the obsolete path with approval. Verify application-side access and active sessions separately.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Dated exam contract and applied study

**VERIFY CURRENT — December 30, 2026:** [current issuer scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam) confirms active Professional prerequisite, 15 multiple-choice items in 30 minutes plus four performance-based cases in 135 minutes, English, $250 base. The listed nine skills are recommended core expertise, not scored domains. Actual enrollment and full detailed weighted outline were not verified. Do not infer the unseen cases.

### Worked practice:department transfer and application assurance

This is an original supplemental exercise, not an exam task or executed lab. Use synthetic identities in an authorized non-production tenant and check current integration settings.

Fictional baseline: Priya joins the Research department. Directory owns department and login; Okta manages group-based app assignments. Research staff use a shared analytics app; team leads need stronger assurance; the app's connector supports separate account provisioning. Priya moves to another department, and the previous entitlement must be removed.

| Check | Success | Evidence |
|---|---|---|
| Profile source | Department matches authoritative record | Source/mapping and import outcome |
| App assignment | Research grants only appropriate access | Direct and group membership grants |
| Downstream provisioning | Appropriate target account and supported role | Connector action and actual target state |
| MFA | Required policy applies to leads; normal staff policy stays intact | Matched rule and sign-in outcome |
| Group Push | Downstream group membership changes as configured | Pushed group and target membership |
| Transfer | Removed old access; new access follows documented rule | Before/after identity, app and target records |

[Directory authority](https://help.okta.com/en-us/content/topics/directory/directory_ad_enable_profile_source.htm) · [Provision cloud applications](https://help.okta.com/en-us/content/topics/provisioning/lcm/lcm-user-provision.htm) · [App sign-in policy](https://help.okta.com/oie/en-us/content/topics/identity-engine/policies/add-app-sign-on-policy-rule.htm) · [App assignments and Group Push](https://help.okta.com/oie/en-us/content/Topics/users-groups-profiles/app-assignments-group-push.htm).

**Fault isolation.** A visible tile and successful SSO do not prove a provisioning transaction or target group membership. Group Push synchronizes supported downstream groups, while assignment grants an app to Okta users; follow connector-specific requirements for these different operations. Before modifying the provisioning or sign-in rule, verify what actually failed.

**Tabletop:** define three fictional people: a normal employee, a lead and a departing contractor. Write expected access and authenticator path. Simulate an unauthorized lead grant, late directory update, target provisioning failure and approval rejected. Use [System Log](https://help.okta.com/oie/en-us/Content/topics/reports/reports_syslog.htm) to correlate the actor, target and outcome, and [workflow execution history](https://help.okta.com/wf/en-us/content/Topics/Workflows/execute/execution-history-view.htm) for automation steps if applicable. Stop on a privilege regression; record a narrow rollback of the trial rules, not a bypass of global authentication. All results are expected fictional outcomes.

## Knowledge checks

1. [Practice 1](#practice-1) — An employee leaves the finance group but still has the application. Why?
2. [Practice 2](#practice-2) — A corrected department reverts after synchronization. What is the likely cause?
3. [Practice 3](#practice-3) — Authentication succeeds at Okta but the application cannot identify the user. What should be compared?
4. [Practice 4](#practice-4) — A new user cannot complete the required verification. Which policies interact?
5. [Practice 5](#practice-5) — Disabling a test directory account leaves the Okta user active. What setting matters?
6. [Practice 6](#practice-6) — Two assigned users see different prompts. Does that indicate an application defect?
7. [Practice 7](#practice-7) — A new hire has an app tile but no account in the target system. Why?
8. [Practice 8](#practice-8) — A broad search finds successful logins but the reported application failed. Why?
9. [Practice 9](#practice-9) — A retry risks creating a second ticket because notification failed. How should the operator proceed?
10. Research staff are assigned to an app, but no downstream group exists. Is assignment proof of Group Push?
11. An external profile source sets the correct department, but a target application still has old department text. Which layer do you investigate?
12. A lead's policy is approved, but they have not enrolled an allowed authenticator. What should be planned before enforcing it?
13. A workflow reports a successful status and an offboarded user's target license remains active. What establishes the true result?
14. A support admin can edit identities outside the intended team. Should the change go beyond pilot?
15. A reported failed app login follows a successful Okta login. Which record should establish the cause?

## Answers and reasoning

1. Another group or individual assignment can preserve access. Remove obsolete grants and verify effective app access.
2. The next import may restore the source value. Correct the authoritative record or approved mapping rather than repeating local edits.
3. An authenticated identity can fail local account matching. Verify the claim mapping and application account before changing authentication requirements.
4. Requiring an authenticator does not establish that the user can enroll in it. Reconcile enrollment eligibility, readiness and policy scope.
5. A profile source can be configured to leave account status unchanged. Confirm the intended lifecycle setting and separately verify downstream deactivation.
6. Different rule matches or existing assurance can explain different prompts. Verify the rule outcome before altering access.
7. A tile can reflect assignment alone. Verify connector support, provisioning actions, attribute requirements and the last transaction result.
8. Organization sign-in and application access are different events. Check the target and outcome of the actual application transaction.
9. Verify the existing ticket and resume only the missing action where supported. Use a stable business key to prevent duplicate creation.
10. No. Application assignment and synchronization of supported groups are separate. Verify enabled connector behavior and target group membership.
11. Review target mapping and provisioning transaction, including whether updates are enabled and the connector accepted the latest values.
12. Define approved enrollment and recovery paths and verify eligible users can comply. Do not weaken assurance to conceal readiness gaps.
13. Confirm the relevant workflow step, provisioning response and actual target account/license state. Recover the missing action under approved authority.
14. No. Scope the admin permissions/resource grants to the authorized team and validate a denied negative case before expansion.
15. Correlate the actual application-target event, identity, time, policy and outcome; a successful organization login by itself is not enough.

## Readiness checklist

- [ ] [User and group management](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Directory Integration (AD/LDAP)](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [SSO Configuration (SAML/OIDC)](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [MFA Policies](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Lifecycle Management](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Access and Security Policies](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [App Integration](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Troubleshooting and Logs](#domain-8) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Workflow Automation (OKTA workflows)](#domain-9) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and decisions

| Concept | Decision to practice |
|---|---|
| [Membership and assignments](#practice-1) | Map access to job responsibilities and review direct grants when a user changes teams. |
| [Directory authority](#practice-2) | Identify the source of each attribute and the configured response to deactivation before changing an account. |
| [SSO configuration](#practice-3) | Match the application’s supported integration, issuer, destination and identifier conventions. |
| [Authentication requirements](#practice-4) | Define required factors and check whether intended users can enroll and satisfy them. |
| [Lifecycle decisions](#practice-5) | Document joiner, mover and leaver behavior for the profile source and each connected app. |
| [Policy matching](#practice-6) | Test an ordinary user and an administrator against the same app, including the fallback rule. |
| [Provisioning integration](#practice-7) | Confirm whether an existing integration supports provisioning or a separate integration is required. |
| [System Log evidence](#practice-8) | Start with the smallest relevant time interval and correlate the user and application before widening the search. |
| [Workflow outcomes](#practice-9) | Inspect execution history and identify the first unexpected result before retrying any write. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official OKADM1 scope](https://certification.okta.com/okadm1-okta-certified-administrator-performance-exam) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Okta Identity Engine — Assign a single app to groups](https://help.okta.com/oie/en-us/content/Topics/users-groups-profiles/usgp-assign-app-group.htm) | Public vendor documentation. Use an authorized sandbox for hands-on work. Map a fictional department to an application and list the expected access before and after group membership changes. Application integration and provisioning settings can affect downstream behavior. | About 15–25 minutes for reading and a paper exercise (library estimate) |
| [Okta app assignments and Group Push](https://help.okta.com/oie/en-us/content/Topics/users-groups-profiles/app-assignments-group-push.htm) | Public vendor documentation. Use an authorized sandbox for hands-on work. Distinguish assigning users to an application from synchronizing downstream groups and memberships. Sketch the two processes separately. Check the connector’s provisioning support. Assignment alone cannot establish that a downstream group exists. | About 20–30 minutes for reading and a paper exercise (library estimate) |
