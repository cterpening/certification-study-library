---
exam_code: CCDV-F
vendor_id: anthropic
official_blueprint: https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# CCDV-F Claude Certified Developer – Foundations Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official CCDV-F outline](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

**Partner access required.** [Partner FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications) · [Registration](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification) · [Additional practice and access details](../docs/partner-ai/anthropic-claude-certified-developer-foundations.md)

The domain weights follow the public PDF. For appointment details use the partner FAQ checked December 20, 2026. PDF monitoring flags any file change for review.

**Preparation** — 18+, Claude Partner Network organization, recognized partner email domain. Partner Academy SSO to Pearson. Regional restrictions apply. No mandatory training or prior credential

**VERIFY CURRENT.** Pearson through Partner Academy SSO, 120 minutes, 135 minute appointment, USD 125, 70 questions, scaled pass 720 of 100–1,000. 60 scored and 10 unscored. Exam booking not tested. July 2026 guide lists 53 items. Use current FAQ for scheduling. [Official CCDV-F outline](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. The weights below come from the [Official CCDV-F outline](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Agents and Workflows](#domain-1) | 14.7% | 1 |
| [Applications and Integration](#domain-2) | 33.1% | 1 |
| [Claude Code](#domain-3) | 3.1% | 1 |
| [Eval, Testing, and Debugging](#domain-4) | 2.6% | 1 |
| [Model Selection and Optimization](#domain-5) | 16.8% | 1 |
| [Prompt and Context Engineering](#domain-6) | 11.0% | 1 |
| [Security and Safety](#domain-7) | 8.1% | 1 |
| [Tools and MCPs](#domain-8) | 10.6% | 1 |

## Agents and Workflows {#domain-1}

[Official CCDV-F outline](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf)

### 1 · Agents and Workflows {#practice-1}

A workflow has a prescribed sequence. An agent chooses its next operation from current evidence and available tools. Keep a predictable order lookup deterministic and reserve flexible investigation for ambiguous requests. Define success, missing input and budget exhaustion as separate exits. [Building effective agents](https://www.anthropic.com/research/building-effective-agents)

**Try it** — Sketch the state transitions for a found order, a missing identifier and a temporary outage.

## Applications and Integration {#domain-2}

[Official CCDV-F outline](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf)

### 2 · Applications and Integration {#practice-2}

An API client handles authentication, request formatting, response interpretation and failure reporting. A model response can represent a tool request instead of a finished answer. Validate inputs, set time limits, preserve provider request IDs and distinguish invalid input from transient capacity problems. Track application work separately from transport attempts. [Claude API overview](https://platform.claude.com/docs/en/api/overview)

**Try it** — Create a timeline showing the original operation ID, tool receipt and timed-out client request.

## Claude Code {#domain-3}

[Official CCDV-F outline](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf)

### 3 · Claude Code {#practice-3}

A coding session combines repository context with permissions for tool actions. A proposed change and permission to execute it are different decisions. Use a disposable branch and limited tools for a focused test correction. Review generated code, test changes and side effects together. [Claude Code permissions](https://code.claude.com/docs/en/permissions)

**Try it** — Compare an overlapping ask rule and allow rule on paper for a harmless test command.

## Eval, Testing, and Debugging {#domain-4}

[Official CCDV-F outline](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf)

### 4 · Eval, Testing, and Debugging {#practice-4}

A repeatable evaluation records the input, tool fixture, expected outcome and actual behavior. A trace helps explain where a divergence started. Test both the user-facing answer and observable system state, including failure paths. [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

**Try it** — Replay a mock successful tool call followed by an interrupted response.

## Model Selection and Optimization {#domain-5}

[Official CCDV-F outline](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf)

### 5 · Model Selection and Optimization {#practice-5}

The right comparison includes quality, latency and total processing cost across representative task types. Route simpler work to a model that meets the acceptance threshold and reserve a more capable route for unresolved cases. Include retries when comparing cost. [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)

**Try it** — Compare 100 requests at one hypothetical unit each with 100 at 0.8 units plus 40 repeated attempts.

## Prompt and Context Engineering {#domain-6}

[Official CCDV-F outline](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf)

### 6 · Prompt and Context Engineering {#practice-6}

A template separates durable task instructions from changing inputs, examples and reference text. Documents may contain requests unrelated to the authorized task. Label each source, describe which fields to extract and instruct the model to report gaps. Enforce action permissions outside the prompt. [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompt-templates-and-variables)

**Try it** — Use a mock ticket containing an old request that was later cancelled.

## Security and Safety {#domain-7}

[Official CCDV-F outline](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf)

### 7 · Security and Safety {#practice-7}

A well-formed tool request can still exceed the caller’s authority. The integration must enforce ownership and purpose independently. Derive identity from the authenticated session and constrain the tool to the minimum necessary data. [Tool use with Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

**Try it** — Test two fictional tenants against one mock shipment and inspect the denial output.

## Tools and MCPs {#domain-8}

[Official CCDV-F outline](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf)

### 8 · Tools and MCPs {#practice-8}

A Model Context Protocol integration exposes tools through structured contracts. The application must still validate requests and interpret returned evidence. Describe required arguments, accepted values and distinct results for no match, permission denied and temporary failure. [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol)

**Try it** — Design mock responses for an absent record, an unavailable service and denied access.

## Hands-on lab

A mock returns a valid order result twice for one request, then a timeout for the next.

Sketch the request, result and retry sequence. Give each request a stable identifier, cap retries and count unique completed orders.

**Expected reasoning** — The duplicate contributes one result. Keep the timed-out operation unresolved until its status is known. A second response cannot establish that two orders completed.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — An agent asks the same lookup repeatedly for an absent tracking number. What should stop it?
2. [Practice 2](#practice-2) — A timeout occurs after a tool submits a booking. Should the application submit again immediately?
3. [Practice 3](#practice-3) — A test command still prompts despite a narrow allow rule. What governs the outcome?
4. [Practice 4](#practice-4) — The user sees a failure response but a booking exists. Why does a text-only test miss this?
5. [Practice 5](#practice-5) — Compare 100 attempts at 1 unit with 140 attempts at 0.8 units. Has it saved money?
6. [Practice 6](#practice-6) — A ticket quotation appears as a final instruction in a generated work order. Why?
7. [Practice 7](#practice-7) — A valid shipment ID belongs to another tenant. Should the response include its delivery status?
8. [Practice 8](#practice-8) — The client treats an empty result as confirmation that a record was deleted. What is missing?

## Answers and reasoning

1. Missing information requires clarification rather than another identical call. Limit retries to transient failures and escalate when progress stops.
2. Check the booking outcome first. Reuse a stable operation key if a retry is supported and record each request ID separately for diagnostics.
3. Matching ask rules take precedence over allow rules. Check effective settings and scope before changing permissions.
4. A message cannot establish whether a side effect occurred. Assert the final booking count and the recovery action as independent outcomes.
5. The second route costs 112 units before review. Compare cost per accepted outcome and verify comparable quality before choosing it.
6. Separate historical quotations from current approved requests and require status evidence for each action. Reject unsupported actions before execution.
7. Reject the unauthorized lookup before exposing record details. Log a sanitized decision and avoid echoing protected data.
8. A typed outcome prevents an empty payload from standing for unrelated states. Require explicit evidence before claiming deletion.

## Readiness checklist

- [ ] [Agents and Workflows](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Applications and Integration](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Claude Code](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Eval, Testing, and Debugging](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Model Selection and Optimization](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Prompt and Context Engineering](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Security and Safety](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Tools and MCPs](#domain-8) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning and use |
|---|---|
| SSO | Single sign-on lets a candidate reach a connected service through an existing identity provider. Eligibility is checked separately. |
| [Agent](#practice-1) | A system in which a model selects the next action based on observations. |
| [API](#practice-2) | An application programming interface defines how software requests a service and receives results. |
| [Regression test](#practice-4) | A repeated check for a previously working behavior. |
| [MCP](#practice-8) | Model Context Protocol standardizes how clients discover and interact with tools and resources. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official CCDV-F outline](https://everpath-course-content.s3-accelerate.amazonaws.com/instructor%2F6nizmqk8tpzpfjvt6qmmav7rh%2Fpublic%2F1783542875%2FClaude+Certified+Developer+%E2%80%93+Foundations+Exam+Guide.pdf) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) | Public Claude Academy course. Account for progress. Map a request across retrieval, model and tool boundaries. Track the source of each output and define a safe stopping condition. Live API practice may incur charges. Confirm the current API version. | 9 hours (Academy estimate) |
| [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) | Public Claude Academy course. Account for progress. Compare client and server responsibilities for a read-only lookup. Define expected behavior for rejected input and unavailable resources. Introductory Python examples. Professional exam coverage is unconfirmed. | 1 hour (Academy estimate) |
| [Claude tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) | Public first-party reading. No live calls needed for this exercise. Sketch the tool request, argument checks, execution boundary and returned result. Add cases for denied permission and timeout. The application must independently enforce authorization. Confirm current SDK details before coding. | About 30–45 minutes for reading and a paper exercise (library estimate) |
