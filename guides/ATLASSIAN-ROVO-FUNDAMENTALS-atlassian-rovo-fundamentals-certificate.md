---
exam_code: ATLASSIAN-ROVO-FUNDAMENTALS
vendor_id: atlassian
official_blueprint: https://community.atlassian.com/learning/certifications/rovo-fundamentals
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# Rovo Fundamentals Certificate Study Guide

> **Independent AI-assisted resource — limited guide, review required.** Atlassian lists this as a free certificate exam and describes finding, learning and acting with Rovo Search, Chat and Agents across Atlassian and connected apps. Detailed exam objectives and weights were not publicly visible. This guide uses that short issuer summary as its boundary; examples are original.

> **About related items:** Product documentation and the recommended learning path explain current behavior but do not define hidden exam objectives.

## Public scope boundary

The current issuer page describes using Rovo Search, Chat and Agents to find information, learn from context and act across Atlassian and connected third-party apps. See the [current certificate page](https://community.atlassian.com/learning/certifications/rovo-fundamentals). The free [recommended learning path](https://community.atlassian.com/learning/path/get-the-most-out-of-rovo) lasts 1 hour 40 minutes by its listed modules; it is preparation content, not a published exam blueprint.

## Study guide

### Find information with Search

Rovo Search can surface content from connected sources, subject to the user’s access and the integration’s configuration. A search result is a lead: open the underlying item, check its owner/date and confirm that it answers the question. Missing results may reflect connector/index state, permissions, wording or source scope; do not interpret them as proof that no information exists. Review [Rovo features](https://support.atlassian.com/rovo/docs/explore-rovo-features/) and [data privacy/usage guidance](https://support.atlassian.com/rovo/docs/rovo-data-privacy-and-usage-guidelines/). **VERIFY CURRENT** connected sources and rollout.

**Scenario:** A teammate searches for a runbook and gets no result. Check which spaces/apps are connected, whether the teammate can open the source directly, and whether the query matches the source terminology. Then confirm the canonical runbook with its owner before using a result.

### Learn through Chat

Chat can help synthesize context, but a fluent answer is not a verified fact. Ask a bounded question, inspect the cited or linked context, and compare important claims with the underlying source. Avoid entering secrets or restricted customer data unless organizational policy and current data-handling terms explicitly permit it. [Chat with a Rovo agent](https://support.atlassian.com/rovo/docs/chat-to-a-rovo-agent/).

**Check:** If Chat summarizes a policy as “all users can access,” what should you inspect? Open the current policy and access settings; the generated summary may omit a group, exception or newer revision.

### Use Agents and actions

Agents can use instructions and configured actions to assist with work. Before an action that changes a record or invokes another service, verify the user/agent’s permissions, action scope and intended side effect. An action can be authorized without being correct for the request. [Agent actions](https://support.atlassian.com/rovo/docs/agent-actions/) are current product documentation, not proof of which actions the certificate exam covers.

**Scenario:** An agent proposes to assign a Jira issue and post a comment. Check target issue, assignee, message audience and current permissions. Require human confirmation if the action is consequential or the context is ambiguous. Verify the resulting issue state after execution.

### Connected apps and trust boundaries

Connected apps add information/action sources, but access rules, connector state and product entitlements vary. The data a user can retrieve is bounded by identity and configuration. Recheck the original source before taking an action; do not assume an app connection grants access to every item in that app. Current privacy and use guidance governs data handling.

## Paper exercise

For a fictional product release, find the latest runbook, ask Chat to summarize the rollback section, and have an Agent draft a work-item comment. Write the source check for Search, two claims to verify in Chat’s answer, the permission/side-effect check for the comment, and the post-action evidence. Keep all steps on paper; no real connected app, tenant or action is assumed.

## Readiness check

- Distinguish finding a source, synthesizing its content and taking an action.
- Explain how permissions and connector configuration affect Search results.
- Verify an answer against the underlying source and its date/owner.
- Check action target, permission, audience and side effects before execution.
- Protect restricted information and follow current organizational policy.
- State that the public exam summary does not expose detailed objectives or weights.

## Applied study decisions

**Public scope recheck, December 31, 2026:** Issuer describes Search, Chat and Agents across Atlassian and connected applications, not full weighted exam detail. [Issuer scope](https://community.atlassian.com/learning/certifications/rovo-fundamentals). The following scenarios are original learning aids, not actual exam items.

**Choose the right Rovo mode.** For a fictional team, distinguish locating an existing policy, asking a contextual question, and running a repeatable task. Use the approved source set and identity permissions; check cited records, freshness and ambiguities rather than trusting a fluent answer. Define agent purpose, instructions, boundaries, responsible owner and approval for consequential actions. A connected source is not proof that all information is available to every user; test role-specific access and avoid sensitive prompts in unapproved contexts.

## Scenario checks and exam distinctions

### Knowledge checks

1. You want the latest approved travel policy. Which initial task fits Search?
2. You want a synthesized answer from permitted documents. Which mode is a natural candidate?
3. A repeatable intake workflow needs review before filing records. How should an agent be bounded?
4. A result cites a restricted source the requester should not see. What is the right action?
5. A generated summary appears plausible but gives two contradictory dates. How resolve?
6. An agent drafts a change but no external action occurred. Should reporting say it completed the change?

### Answer checkpoints

1. Find the authoritative source and verify its date and owner.
2. Chat, then verify source references and important claims.
3. Specify eligible input, actions, approval requirement, permitted identities and escalation.
4. Stop and review permission/connector configuration; never redistribute restricted information.
5. Check original authorized sources and acknowledge unresolved uncertainty.
6. No; distinguish draft, approved execution and verified outcome.

### Readiness checklist

- Explain the concept in your own words and apply it to a permitted fictional example.
- Verify source, identity, scope, and observed outcome rather than assume a feature works.
- Check the current issuer outline and product documentation before a real assessment or deployment.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| [Rovo](#public-scope-boundary) | Atlassian AI capabilities named in the certificate summary. |
| [Search](#find-information-with-search) | Finding content across accessible connected sources. |
| [Chat](#learn-through-chat) | Conversational synthesis of available context. |
| [Agent](#use-agents-and-actions) | Configured AI capability that can assist with a defined task. |
| [Action](#use-agents-and-actions) | Operation an agent may request or perform under permission controls. |
| [Connected app](#connected-apps-and-trust-boundaries) | External/Atlassian application connected as a possible information source. |
| [Connector](#find-information-with-search) | Integration that makes configured source content available to Rovo. |
| [Index](#find-information-with-search) | Searchable representation of source content. |
| [Search result](#find-information-with-search) | Candidate source surfaced by a query; verify it before relying on it. |
| [Source owner](#find-information-with-search) | Person/team responsible for the canonical information. |
| [Canonical source](#find-information-with-search) | Authoritative current item used to confirm a claim. |
| [Prompt context](#learn-through-chat) | Information supplied to Chat for a response. |
| [Synthesis](#learn-through-chat) | Combining source information into a response. |
| [Citation/link](#learn-through-chat) | Trace from an answer to its underlying information. |
| [Hallucination risk](#learn-through-chat) | Possibility that generated text is unsupported or wrong. |
| [Permission](#connected-apps-and-trust-boundaries) | Authorization boundary for viewing or changing source content. |
| [Side effect](#use-agents-and-actions) | Change caused by an action, such as posting or assigning work. |
| [Action scope](#use-agents-and-actions) | Target and operation an action is allowed to affect. |
| [Human confirmation](#paper-exercise) | Review before an ambiguous or consequential action. |
| [Privacy boundary](#connected-apps-and-trust-boundaries) | Rule governing which information may be processed or shared. |
| [Sensitive information](#connected-apps-and-trust-boundaries) | Restricted information requiring approved handling. |
| [Connector state](#connected-apps-and-trust-boundaries) | Current setup/availability that affects connected-source results. |
| [Access inheritance](#connected-apps-and-trust-boundaries) | Permissions derived through groups or application configuration. |
| [Data handling](#connected-apps-and-trust-boundaries) | Collection, processing, retention and use under current policy. |
| [Result verification](#paper-exercise) | Check of generated output against a source or resulting state. |
| [Exam scope gap](#public-scope-boundary) | Detailed exam objectives and weights are not public in inspected materials. |

## Places to learn

This curated list is a starting point, not a complete list or a requirement to consume every resource. Time estimates are publisher-stated unless marked as a library estimate.

| Resource | Access | Estimated time |
|---|---|---|
| [Rovo Fundamentals certificate page](https://community.atlassian.com/learning/certifications/rovo-fundamentals) | Current role summary; no detailed objective map visible. | About 20–30 minutes to annotate scope/gaps (library estimate). |
| [Get the most out of Rovo](https://community.atlassian.com/learning/path/get-the-most-out-of-rovo) | Free on-demand issuer path; account/feature access may vary. | 1 hour 40 minutes, publisher-listed total (25 + 30 + 45 minutes). |
| [Work with Rovo agents and build your own](https://learning.atlassian.com/learning/course/work-with-rovo-agents-and-build-your-own) | Free on-demand issuer course; building and using agents depends on plan and administrator permissions. Supplemental to the certificate path. | 35 minutes, publisher-listed. |
| [Explore Rovo features](https://support.atlassian.com/rovo/docs/explore-rovo-features/) | First-party product docs; current plan and rollout apply. | About 20–30 minutes (library estimate). |
| [Agent actions](https://support.atlassian.com/rovo/docs/agent-actions/) | First-party docs; permissions and action availability vary. | About 20–30 minutes to review controls (library estimate). |

**Scope gap:** No detailed objective table or weights were public in the sources inspected. Product and connected-app behavior is volatile; **VERIFY CURRENT**. No Rovo tenant, model, connector or live action was used.
