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

Two study sections organize the public description. The linked datasheet remains the authority on detailed coverage. Check the current Idira name and the self-hosted track. [Access and preparation notes](../docs/references/cyberark.md)

**Preparation** — For administrators with three to six months of Idira PAM Self-Hosted experience. The issuer recommends its learning path and instructor-led administration course as appropriate.

**VERIFY CURRENT.** Specialist certification with a registration link to Pearson. Idira was formerly CyberArk. Confirm any legacy credential mapping separately. [Official PANW-IDIRA-PAM-SH scope](https://www.paloaltonetworks.com/services/education/palo-alto-networks-pam-sh-analyst)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. For published weights see the [Official PANW-IDIRA-PAM-SH scope](https://www.paloaltonetworks.com/services/education/palo-alto-networks-pam-sh-analyst). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Daily administration](#domain-1) | — | 1 |
| [Ongoing maintenance](#domain-2) | — | 1 |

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

## Knowledge checks

1. [Practice 1](#practice-1) — A report lists an approved window. Does that prove the task took place?
2. [Practice 2](#practice-2) — The service reports healthy after maintenance, but evidence stops at the change boundary. Can the change close?

## Answers and reasoning

1. Approval establishes permission. The activity record supplies evidence of use. Investigate missing or unmatched records.
2. Keep validation open. Check the event source, collection delay and reporting time zone before concluding records were lost.

## Readiness checklist

- [ ] [Daily administration](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Ongoing maintenance](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning in context |
|---|---|
| [Privileged access reviews](#practice-1) | Access reviews compare existing privileges with current duties, ownership and authorization. |
| [Service continuity](#practice-2) | Service continuity means keeping critical access services available or restoring them within agreed limits. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official PANW-IDIRA-PAM-SH scope](https://www.paloaltonetworks.com/services/education/palo-alto-networks-pam-sh-analyst) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Idira PAM Self-Hosted Administration](https://www.paloaltonetworks.com/services/education/ilt-idira-pam-sh-administration) | Public course outline. Contact the provider for enrollment and pricing. Map routine administration and monitoring tasks to the evidence an administrator would collect before escalating a service problem. Assumes basic Windows administration and networking. Applies to an existing self-hosted deployment. | 4 instructor-led days (provider) |
| [Modern PAM for machine and agent identities](https://www.paloaltonetworks.com/blog/identity-security/securing-machine-agentic-identities-modern-pam/) | Public vendor article. Choose a service identity and identify its owner, minimum permissions and review process. Supplementary identity concepts only. The article does not establish self-hosted configuration steps or exam coverage. | About 15–25 minutes for selected reading and a paper exercise (library estimate) |
