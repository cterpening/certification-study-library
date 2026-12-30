---
exam_code: PANW-IDIRA-PAM-SH
vendor_id: palo-alto-networks
official_blueprint: https://www.paloaltonetworks.com/services/education/palo-alto-networks-pam-sh-analyst
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# PANW-IDIRA-PAM-SH Palo Alto Networks Certified Privileged Access Manager Self-Hosted Analyst (Idira, formerly CyberArk) Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official PANW-IDIRA-PAM-SH scope](https://www.paloaltonetworks.com/services/education/palo-alto-networks-pam-sh-analyst) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

The two original study themes remain useful preparation; the detailed November 2026 issuer datasheet was successfully recovered December 30 and its seven weighted domains are mapped below. Check the current Idira name and the self-hosted track. [Access and preparation notes](../docs/references/cyberark.md)

**Preparation** — For administrators with three to six months of Idira PAM Self-Hosted experience. The issuer recommends its learning path and instructor-led administration course as appropriate.

**VERIFY CURRENT.** Specialist certification with a registration link to Pearson. Idira was formerly CyberArk. Confirm any legacy credential mapping separately. [Official PANW-IDIRA-PAM-SH scope](https://www.paloaltonetworks.com/services/education/palo-alto-networks-pam-sh-analyst)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

[November 2026 issuer datasheet](https://www.paloaltonetworks.com/content/dam/pan/en_US/assets/pdf/datasheets/education/pam-sh-analyst-datasheet.pdf) (checked December 30, 2026). Earlier study topics below are supporting themes, not official domain titles.

| Published domain | Weight | Supporting practice |
|---|---:|---|
| Account onboarding | 18% | [Supporting study theme](#domain-1) |
| Application management | 10% | [Supporting study theme](#domain-1) |
| Ongoing maintenance and troubleshooting | 10% | [Supporting study theme](#domain-2) |
| Password configuration and management | 25% | [Supporting study theme](#domain-1) |
| Security and audit functions management | 17% | [Supporting study theme](#domain-1) |
| Session management configuration | 10% | [Supporting study theme](#domain-1) |
| User management configuration | 10% | [Supporting study theme](#domain-1) |

## Daily administration {#domain-1}

[Official PANW-IDIRA-PAM-SH scope](https://www.paloaltonetworks.com/services/education/palo-alto-networks-pam-sh-analyst)

### 1 · Privileged access reviews {#practice-1}

A request, an approval and a record of privileged activity answer different audit questions. Tie each sensitive task to an owner, allowed scope and expiry before reviewing completion. [Idira PAM Self-Hosted Administration](https://www.paloaltonetworks.com/services/education/ilt-idira-pam-sh-administration)

**Try it** — Match three fictional requests against two activity records using a change identifier.

## Ongoing maintenance {#domain-2}

[Official PANW-IDIRA-PAM-SH scope](https://www.paloaltonetworks.com/services/education/palo-alto-networks-pam-sh-analyst)

### 2 · Service continuity {#practice-2}

Recurring administration must preserve both authorized access and a reliable audit trail through maintenance. Agree on a rollback trigger and identify who can validate the service independently after a planned change. [Idira PAM Self-Hosted Administration](https://www.paloaltonetworks.com/services/education/ilt-idira-pam-sh-administration)

**Try it** — Make a before-and-after checklist covering a synthetic authorized task, permission review and receipt of its audit event.

## Hands-on lab

The access register shows six privileged accounts. One owner has transferred departments and a weekly review is overdue.

Make a fictional evidence table with account identifier, accountable owner, approval expiry and last review. Mark incomplete rows and assign follow-up.

**Expected reasoning** — An overdue review and an unknown owner are separate exceptions. Refer each to the responsible access owner for a documented decision. Do not treat previous use as continued authorization.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Applied daily administration and ongoing maintenance

Use the November 2026 datasheet linked from the [PAM Self-Hosted Analyst scope page](https://www.paloaltonetworks.com/services/education/palo-alto-networks-pam-sh-analyst) and the public [Idira PAM Self-Hosted Administration course outline](https://www.paloaltonetworks.com/services/education/ilt-idira-pam-sh-administration). Apply the seven weighted issuer areas to everyday administration of an invented privileged access service.

| Need | Decision | Evidence |
|---|---|---|
| Onboard account | confirm owner and approved target, management and access scope | reconciled inventory and verified permitted access |
| Monitor application | verify expected service operation and dependent components | health, timestamps and representative allowed task |
| Maintain service | define scope, risk, rollback and authorized owner | before/after state, successful task and audit continuity |
| Manage password lifecycle | verify policy and authorized management status without exposing credentials | applicable schedule, operation outcome and accountable owner |
| Review audit | correlate approval, account, target and session | records matching intended usage; investigate gaps |
| Configure session/user access | independently check assigned role and permitted target/session | authorized allowed and prohibited tests |

### Tabletop: incomplete onboarding and maintenance

A fictional team tracks 24 nominated privileged accounts. Twenty have approved owners and eighteen have confirmed management evidence. Distinguish owner coverage (20/24) from verified management (18/24); determine which managed records have valid ownership before declaring readiness. An account has an expected password-management operation, but the status record is missing: check relevant policy, target and service evidence through authorized support channels, never disclose the secret itself. During planned maintenance, a synthetic approved session completes but audit evidence has not arrived. Keep the audit validation open until its source, timestamp, collection delay and destination are reconciled.

**VERIFY CURRENT:** supported configuration, role and policy details depend on version. No live privileged access or maintenance performed.

## Knowledge checks

1. [Practice 1](#practice-1) — A report lists an approved window. Does that prove the task took place?
2. [Practice 2](#practice-2) — The service reports healthy after maintenance, but evidence stops at the change boundary. Can the change close?
3. Why distinguish nominated accounts from approved owners and confirmed management?
4. If twenty of twenty-four accounts have approved owners, what is ownership coverage?
5. A scheduled credential-management operation has no recorded outcome. Is schedule configuration proof of success?
6. Why should an audit review avoid collecting actual secret values?
7. An administrator requests access to an additional safe not needed for the task. What principle applies?
8. A session is approved but the target cannot be reached. What separates authorization from availability?
9. A new administrator inherits responsibilities after staff turnover. What should be reviewed?
10. What evidence must be checked after a service maintenance window?

## Answers and reasoning

1. Approval establishes permission. The activity record supplies evidence of use. Investigate missing or unmatched records.
2. Keep validation open. Check the event source, collection delay and reporting time zone before concluding records were lost.
3. Nomination identifies candidates, ownership establishes accountability, and management evidence establishes observed lifecycle handling. Reconcile overlaps and exceptions.
4. Approximately 83.3 percent; four accounts lack documented owners in this fixture. Coverage says nothing by itself about successful management.
5. No. Inspect authorized operation result and target/service availability; configured intent differs from observed execution.
6. Accountability usually requires identity, operation, target and outcome, not sensitive credential values. Follow approved evidence and retention controls.
7. Least privilege. Grant only approved scope necessary for the task, with owner and review, rather than unrelated access.
8. Approval shows permission; check service/session path, target availability and observed outcome separately. Avoid widening permissions as a diagnostic.
9. Confirm approved role and account ownership, remove obsolete assignments as authorized, record handoff and test intended access with least privilege.
10. Expected health and approved task outcome, relevant policy and audit continuity, exceptions, and authorized rollback/recovery criteria.

### Distinctions to retain

- Onboarding nomination versus managed account versus approved owner.
- Password management intent versus observed result; authorization versus successful session.
- Service health versus audit continuity.

Readiness evidence: reconcile the fictional account register and explain how maintenance and session evidence establish separate operational outcomes.

## Readiness checklist

- [ ] [Daily administration](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Ongoing maintenance](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning in context |
|---|---|
| [Privileged access reviews](#practice-1) | Access reviews compare existing privileges with current duties, ownership and authorization. |
| [Service continuity](#practice-2) | Service continuity means keeping critical access services available or restoring them within agreed limits. |

## Places to learn

[November 2026 issuer datasheet](https://www.paloaltonetworks.com/content/dam/pan/en_US/assets/pdf/datasheets/education/pam-sh-analyst-datasheet.pdf) — current public weighted objectives; use it to prioritize study.

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official PANW-IDIRA-PAM-SH scope](https://www.paloaltonetworks.com/services/education/palo-alto-networks-pam-sh-analyst) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Idira PAM Self-Hosted Administration](https://www.paloaltonetworks.com/services/education/ilt-idira-pam-sh-administration) | Public course outline. Contact the provider for enrollment and pricing. Map routine administration and monitoring tasks to the evidence an administrator would collect before escalating a service problem. Assumes basic Windows administration and networking. Applies to an existing self-hosted deployment. | 4 instructor-led days (provider) |
| [Modern PAM for machine and agent identities](https://www.paloaltonetworks.com/blog/identity-security/securing-machine-agentic-identities-modern-pam/) | Public vendor article. Choose a service identity and identify its owner, minimum permissions and review process. Supplementary identity concepts only. The article does not establish self-hosted configuration steps or exam coverage. | About 15–25 minutes for selected reading and a paper exercise (library estimate) |
