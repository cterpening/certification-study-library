---
exam_code: ATLASSIAN-JSM-AI-FUNDAMENTALS
vendor_id: atlassian
official_blueprint: https://community.atlassian.com/learning/certifications/jira-service-management-with-AI-fundamentals
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# Jira Service Management with AI Fundamentals Certificate Study Guide

> **Independent AI-assisted resource — limited guide, review required.** Atlassian’s current certificate page describes navigating Jira Service Management, managing service-space work and resolving requests. It does not expose detailed current objectives or weights. The issuer’s June 2026 announcement lists four broad areas as dated context only, not a complete/current blueprint.

> **About related items:** Product docs and AI administration material explain current behavior but do not define undisclosed certificate objectives.

## Public scope boundary

The current [certificate page](https://community.atlassian.com/learning/certifications/jira-service-management-with-AI-fundamentals) is the authority for award identity and its short role summary. The June 2026 [issuer announcement](https://community.atlassian.com/forums/discussion/3249237/say-hello-to-jira-service-management-with-ai-certificate-exam) discussed communication, SLA/prioritization, request/ticket handling, and navigation/interface. Those are dated supplementary topics, not verified current weights or a complete exam map.

## Study guide

### Navigate service work

Service requests and internal work items have different audiences and purposes. An agent needs enough context to triage, communicate and record progress. Use current [requests/issues guidance](https://support.atlassian.com/jira-service-management-cloud/docs/what-are-issues-and-requests/) to understand the customer-facing/internal boundary; product terminology and interface can change.

**Scenario:** A requester asks for an account change. Identify what the user needs, what internal information is required, and which update should be visible to the requester. Keep internal notes separate from customer-facing communication.

### Organize and prioritize requests

Queues are filtered views for agents; verify queue filters, request values and permissions when an item appears missing. SLA goals and priority fields provide operational signals but do not independently describe customer impact or quality. Check the current [queue docs](https://support.atlassian.com/jira-service-management-cloud/docs/what-are-queues/) and current subscription features.

**Check:** If a request disappears from an “urgent” queue, inspect the saved filter, status/priority fields and agent access before assuming it was closed or deleted.

### AI-assisted response and resolution

The public credential name includes AI, but the inspected issuer page does not provide a detailed AI objective list. Atlassian documents features such as AI-assisted request handling, but current availability, permissions, credit consumption, execution modes and product rollout vary. **VERIFY CURRENT** with [Atlassian Intelligence for JSM](https://support.atlassian.com/organization-administration/docs/atlassian-intelligence-features-in-jira-service-management/) and [Request Resolver execution modes](https://support.atlassian.com/jira-service-management-cloud/docs/about-execution-modes-in-request-resolver/).

Treat generated answers as drafts. Check linked knowledge, request context and policy before responding. If an AI feature proposes a side effect, confirm target and authorization and review the final record. A generated answer is not proof of a resolved request.

**Scenario:** AI suggests a resolution article and a status change. Verify that the article matches the product/version, that the requester is allowed to see it, and that the status transition is supported by current workflow rules. Have the agent review the draft before sending or changing state.

### Communication and evidence

Customer updates should state what is known, what is being checked and when to expect another update without exposing internal-only details. Record evidence and next owner so another agent can continue. Reports and dashboards need correct filters and time ranges; they do not replace checking the underlying request.

## Paper exercise

For a fictional login issue, write a customer update, an internal note and an AI-assisted draft response. Mark any source the AI should consult, define the queue/SLA signal that would affect urgency, list a human verification step, and state what record evidence would justify resolving the request. No AI feature or JSM environment is assumed available.

## Readiness check

- Navigate the current service-space role context while preserving customer/internal boundaries.
- Explain how queues, filters, request values and permissions affect visibility.
- Treat SLA/priority as signals that require impact context.
- Verify AI-assisted content against current knowledge and request details.
- Check plan, permissions and execution mode before relying on an AI feature.
- Separate the current public certificate summary from dated 2026 topic context and unknown weights.

## Applied study decisions

**Public scope recheck, December 31, 2026:** Public certificate focuses on service-space navigation, managing workload and efficient request resolution for service agents. No admin or hidden AI feature scope is inferred. [Issuer scope](https://community.atlassian.com/learning/certifications/jira-service-management-with-AI-fundamentals). The following scenarios are original learning aids, not actual exam items.

**AI-assisted triage.** In a fictional service desk, sort an access request and a widespread outage by impact and urgency, verify source evidence, choose an owner and capture useful communication. AI may support summarization, drafting or discovery where available; it does not determine approval authority or make an answer correct. Use approved knowledge, validate affected users and prohibit disclosure of sensitive ticket data. A successful draft is not a completed action. Test the actual workflow and communications after resolution.

## Scenario checks and exam distinctions

### Knowledge checks

1. An AI summary suggests an outage, but the ticket only describes one failed workstation. What should an agent do?
2. An access request requires manager approval. Can a drafted AI response replace approval?
3. What is the difference between priority and queue?
4. A proposed response cites an outdated knowledge article. What is next?
5. An internal note contains privileged information. Should it be copied to a public customer reply?
6. When is resolution supported?

### Answer checkpoints

1. Verify scope from the request and available telemetry; do not escalate on unsupported summary alone.
2. No. Follow the authorized approval workflow and verify the recorded decision.
3. Priority represents attention/urgency under policy; a queue is an organized view of work.
4. Check the current approved article and correct the response before sending.
5. No; retain role-appropriate access and redact where necessary.
6. When the requested outcome is confirmed and the ticket's status, evidence and communication reflect it.

### Readiness checklist

- Explain the concept in your own words and apply it to a permitted fictional example.
- Verify source, identity, scope, and observed outcome rather than assume a feature works.
- Check the current issuer outline and product documentation before a real assessment or deployment.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| [Service space](#navigate-service-work) | JSM work context for agents and requests. |
| [Service request](#navigate-service-work) | Customer-facing request for help or a standard service. |
| [Work item](#navigate-service-work) | Internal record used to track service work. |
| [Customer-facing update](#communication-and-evidence) | Message intended for the requester. |
| [Internal note](#navigate-service-work) | Team-only information used during investigation. |
| [Queue](#organize-and-prioritize-requests) | Filtered view that helps agents find work. |
| [Queue filter](#organize-and-prioritize-requests) | Query determining what appears in a queue. |
| [Priority](#organize-and-prioritize-requests) | Ordering signal applied under team policy. |
| [SLA](#organize-and-prioritize-requests) | Configured service-level goal measurement. |
| [Request context](#ai-assisted-response-and-resolution) | User and issue information relevant to a response. |
| [Knowledge article](#ai-assisted-response-and-resolution) | Reference material used to answer a request. |
| [Generated answer](#ai-assisted-response-and-resolution) | AI-drafted content that still requires verification. |
| [Request Resolver](#ai-assisted-response-and-resolution) | Atlassian JSM feature with current execution-mode behavior. |
| [Execution mode](#ai-assisted-response-and-resolution) | Current setting affecting how a feature handles a request. |
| [AI feature availability](#ai-assisted-response-and-resolution) | Access that depends on product and account conditions. |
| [Credit usage](#ai-assisted-response-and-resolution) | Consumption behavior that may apply to AI features. |
| [Permission](#ai-assisted-response-and-resolution) | Authorization boundary for a person or feature. |
| [Side effect](#ai-assisted-response-and-resolution) | Change made to a record or external system. |
| [Human verification](#ai-assisted-response-and-resolution) | Review of AI output before sending or applying it. |
| [Resolution](#ai-assisted-response-and-resolution) | Recorded outcome; generated text alone does not prove it. |
| [Status transition](#ai-assisted-response-and-resolution) | Change from one workflow state to another. |
| [Impact](#organize-and-prioritize-requests) | Consequence of an issue for users or service. |
| [Time range](#communication-and-evidence) | Period represented by a report/dashboard. |
| [Internal-only detail](#communication-and-evidence) | Information that should not appear in a public requester message. |
| [Service agent](#public-scope-boundary) | Role that manages and resolves service work. |
| [SLA signal](#organize-and-prioritize-requests) | Time-based indicator interpreted alongside impact and context. |
| [Dated topic context](#public-scope-boundary) | Issuer announcement topics that are not a current complete blueprint. |
| [Current certificate summary](#public-scope-boundary) | Short live issuer scope description. |
| [Objective-map gap](#public-scope-boundary) | Detailed current tasks and weights were not exposed. |

## Places to learn

This curated list is a starting point, not a complete list or a requirement to consume every resource. Times are publisher-stated unless marked library estimate.

| Resource | Access | Estimated time |
|---|---|---|
| [JSM with AI Fundamentals certificate page](https://community.atlassian.com/learning/certifications/jira-service-management-with-AI-fundamentals) | Current role summary; detailed objective map not visible. | About 20–30 minutes to annotate current scope (library estimate). |
| [Get the most out of Jira Service Management](https://community.atlassian.com/learning/path/get-the-most-out-of-jira-service-management) | Free on-demand route; account/feature access can vary. | 1 hour 35 minutes, publisher-listed module total. |
| [Jira Service Management with AI Fundamentals community study session](https://ace.atlassian.com/events/details/atlassian-community-led-classes-presents-lets-earn-the-jira-service-management-with-ai-fundamentals-ach/) | Free community-led recording; event page names a community instructor and an Atlassian Community credential subject-matter expert. Supplemental, not an issuer blueprint. | 2 hours, event-page session duration. |
| [Atlassian Intelligence features in JSM](https://support.atlassian.com/organization-administration/docs/atlassian-intelligence-features-in-jira-service-management/) | First-party admin docs; eligibility/plan restrictions apply. | About 20–30 minutes (library estimate). |
| [Request Resolver execution modes](https://support.atlassian.com/jira-service-management-cloud/docs/about-execution-modes-in-request-resolver/) | First-party docs; version/plan behavior is volatile. | About 20–30 minutes (library estimate). |

**Scope gap:** Detailed current certificate objectives/weights were not public in the inspected sources. The recording's topic list is supplementary and does not establish a complete issuer objective map. No JSM tenant or AI feature was accessed.
