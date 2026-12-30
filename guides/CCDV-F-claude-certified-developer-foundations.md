---
exam_code: CCDV-F
vendor_id: anthropic
official_blueprint: https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# CCDV-F Claude Certified Developer – Foundations Study Guide

> **Independent AI-assisted resource — Published draft.** The current [CCDV-F Exam Guide v1.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf), effective December 7, 2026, is authoritative. The map and skill coverage below follow its eight published domains. Examples and checks are original practice.

**Partner access required.** [Partner FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications) · [Registration](https://anthropic-partners.skilljar.com/claude-certified-developer-foundations-certification) · [Additional practice and access details](../docs/partner-ai/anthropic-claude-certified-developer-foundations.md)

The domain weights follow the public PDF. For appointment details use the partner FAQ checked December 20, 2026. PDF monitoring flags any file change for review.

**Preparation** — 18+, Claude Partner Network organization, recognized partner email domain. Partner Academy SSO to Pearson. Regional restrictions apply. No mandatory training or prior credential

**VERIFY CURRENT.** Pearson through Partner Academy SSO, 120-minute limit, 135-minute appointment, USD 125, scaled pass 720 of 100–1,000. Current v1.1 guide lists 70 items (60 scored and 10 unscored). Exam booking was not tested. Use current Pearson/Partner Academy policy for scheduling and access. [Official CCDV-F outline v1.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict a failure, and use the worked check to test your reasoning. The weights below come from the current [CCDV-F v1.1 outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf). Current skills are summarized in each section; practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Agents and Workflows](#domain-1) | 17% | Architecture/runtime choice, SDK agents and hooks, pattern diagnosis. |
| [Applications and Integration](#domain-2) | 20% | API mechanics, boundaries, SDLC configuration, and resilience. |
| [Claude Code](#domain-3) | 8% | Operation, configuration, and extension packaging across surfaces. |
| [Eval, Testing, and Debugging](#domain-4) | 10% | Calibrated evaluation and trace-based failure diagnosis. |
| [Model Selection and Optimization](#domain-5) | 12% | Model/release choice, generation behavior, cost and latency. |
| [Prompt and Context Engineering](#domain-6) | 15% | Long-running context, structured outputs, and grounded answers. |
| [Security and Safety](#domain-7) | 8% | Injection defenses, deterministic guardrails, least privilege, credentials. |
| [Tools and MCP](#domain-8) | 10% | Tool contracts, MCP servers, and mechanism selection. |

## Agents and Workflows {#domain-1}

**Current v1.1 skill focus:** Choose workflow or agent architecture and an execution runtime; construct Agent SDK agents and hooks; diagnose looping, isolation, memory, or context-management failures.

**Skill coverage:** Use a fixed workflow when steps and approvals are stable; choose an agent when evidence should determine the next action. Compare SDK-managed and other runtimes for state, tool access, deployment, and operational ownership. Define an agent's goal, tools, stop conditions, retry budget, and handoff. Treat hooks as explicit lifecycle controls, and test that they run on expected paths. When an agent loops or loses context, inspect tool results, state persistence, isolation boundaries, and token/history growth before increasing autonomy.

### 1 · Agents and Workflows {#practice-1}

A workflow has a prescribed sequence. An agent chooses its next operation from current evidence and available tools. Keep a predictable order lookup deterministic and reserve flexible investigation for ambiguous requests. Define success, missing input and budget exhaustion as separate exits. [Building effective agents](https://www.anthropic.com/research/building-effective-agents)

**Try it** — Sketch the state transitions for a found order, a missing identifier and a temporary outage.

## Applications and Integration {#domain-2}

**Current v1.1 skill focus:** Apply Messages API mechanics, assess application/surface boundaries, manage configuration and SDLC integration, and diagnose streaming, retries, errors, and Files API resilience.

**Skill coverage:** Distinguish message content, tool-use blocks, completion/stop reasons, and streamed partial events; do not present an unfinished stream as a complete answer. Separate application secrets and server-side policy from client-visible surfaces. Keep configuration per environment and review prompt, model, and SDK changes through the normal SDLC. Classify errors before retrying, bound exponential retries, preserve request correlation, and make writes idempotent. For file workflows, validate type, size, lifecycle and retrieval errors, and define cleanup and recovery for partially completed operations.

### 2 · Applications and Integration {#practice-2}

An API client handles authentication, request formatting, response interpretation and failure reporting. A model response can represent a tool request instead of a finished answer. Validate inputs, set time limits, preserve provider request IDs and distinguish invalid input from transient capacity problems. Track application work separately from transport attempts. [Claude API overview](https://platform.claude.com/docs/en/api/overview)

**Try it** — Create a timeline showing the original operation ID, tool receipt and timed-out client request.

## Claude Code {#domain-3}

**Current v1.1 skill focus:** Operate Claude Code across CLI, desktop, IDE, web, and mobile; reason about configuration precedence and permissions; package extensions such as Skills, plugins, Rules, hooks, subagents, and commands.

**Skill coverage:** Identify which surface and repository context a task uses; configuration and available actions can differ by environment. Resolve effective settings by checking scopes and precedence, then use the narrowest permission that supports the task. Distinguish reusable Skills and commands from plugins, Rules, lifecycle hooks, and delegated subagents. Package extensions with clear purpose, version, dependencies, and permissions; test them in a sample repository and review their effects before sharing. Never treat a successful suggestion as authorization to perform a write.

### 3 · Claude Code {#practice-3}

A coding session combines repository context with permissions for tool actions. A proposed change and permission to execute it are different decisions. Use a disposable branch and limited tools for a focused test correction. Review generated code, test changes and side effects together. [Claude Code permissions](https://code.claude.com/docs/en/permissions)

**Try it** — Compare an overlapping ask rule and allow rule on paper for a harmless test command.

## Eval, Testing, and Debugging {#domain-4}

**Current v1.1 skill focus:** Build calibrated evaluations and golden sets, diagnose failures from traces or reproducible cases, and distinguish judge error from system behavior.

**Skill coverage:** Build a versioned golden set that covers routine, boundary, adversarial, and failure cases with explicit expected outcomes. Calibrate a model judge against independent labels and inspect false accepts and rejects, especially on high-impact cases. Capture sanitized traces with prompt/version, tool inputs and outputs, model settings, and stop reason. Reproduce a failure with fixed fixtures, then isolate whether it came from application logic, retrieval, tool behavior, or generation. Keep deterministic checks separate from subjective quality scoring.

### 4 · Eval, Testing, and Debugging {#practice-4}

A repeatable evaluation records the input, tool fixture, expected outcome and actual behavior. A trace helps explain where a divergence started. Test both the user-facing answer and observable system state, including failure paths. [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

**Try it** — Replay a mock successful tool call followed by an interrupted response.

## Model Selection and Optimization {#domain-5}

**Current v1.1 skill focus:** Select model tiers and release plans, understand generation choices, and optimize cost and latency through caching, batching, and token budgets.

**Skill coverage:** Compare model tiers on representative cases and set explicit quality, latency, and cost thresholds before routing work. Understand how output limits, sampling controls, reasoning effort, and stop conditions affect behavior; avoid changing several generation controls without a controlled comparison. Plan model upgrades with a fixed regression set, staged traffic, monitored quality/cost/latency, and rollback criteria. Diagnose cost by input/output tokens, repeated prefixes, batch suitability, retries, and unnecessary context instead of assuming the model alone is responsible.

### 5 · Model Selection and Optimization {#practice-5}

The right comparison includes quality, latency and total processing cost across representative task types. Route simpler work to a model that meets the acceptance threshold and reserve a more capable route for unresolved cases. Include retries when comparing cost. [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)

**Try it** — Compare 100 requests at one hypothetical unit each with 100 at 0.8 units plus 40 repeated attempts.

## Prompt and Context Engineering {#domain-6}

**Current v1.1 skill focus:** Manage long-running context, revise prompts to reduce drift, harden structured-output parsing, and ground answers and citations in supplied sources.

**Skill coverage:** For long tasks, preserve a concise state record of completed work, decisions, unresolved questions, and source references; do not assume old context remains complete. Use regression examples to detect prompt drift. Treat structured output as untrusted until parsed against a schema, with explicit handling for missing, extra, or invalid fields. Ground claims in supplied sources, retain the supporting citation beside each material statement, and return an evidence gap when no source supports the answer.

### 6 · Prompt and Context Engineering {#practice-6}

A template separates durable task instructions from changing inputs, examples and reference text. Documents may contain requests unrelated to the authorized task. Label each source, describe which fields to extract and instruct the model to report gaps. Enforce action permissions outside the prompt. [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompt-templates-and-variables)

**Try it** — Use a mock ticket containing an old request that was later cancelled.

## Security and Safety {#domain-7}

**Current v1.1 skill focus:** Defend against injection and jailbreaks using deterministic guardrails and least privilege; handle credentials without exposing or echoing them.

**Skill coverage:** Treat user content, retrieved text, and tool responses as untrusted instructions or data according to their origin; an instruction in a document cannot grant new authority. Enforce allowed actions, tenant/resource ownership, and input constraints in application code. Keep credentials in a secret manager or protected environment, scope and rotate them, and redact them from prompts, traces, errors, and outputs. Test direct and indirect injection cases and ensure refusal or denial paths do not disclose protected context.

### 7 · Security and Safety {#practice-7}

A well-formed tool request can still exceed the caller’s authority. The integration must enforce ownership and purpose independently. Derive identity from the authenticated session and constrain the tool to the minimum necessary data. [Tool use with Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

**Try it** — Test two fictional tenants against one mock shipment and inspect the denial output.

## Tools and MCP {#domain-8}

**Current v1.1 skill focus:** Design tools and response contracts, build and integrate MCP servers, and select among built-in tools, custom tools, Skills, and MCP.

**Skill coverage:** Give a tool a single clear purpose, bounded arguments, validation rules, and responses that distinguish success, empty result, denied access, and transient failure. Keep consequential authorization in the host application. For MCP, understand the client/server boundary, declared capabilities, transport and lifecycle, and failure behavior; test least privilege and malformed responses. Choose a built-in capability, custom tool, Skill, or MCP based on whether the need is an available product action, a narrow application operation, reusable instructions, or a separately integrated tool service.

### 8 · Tools and MCP {#practice-8}

A Model Context Protocol integration exposes tools through structured contracts. The application must still validate requests and interpret returned evidence. Describe required arguments, accepted values and distinct results for no match, permission denied and temporary failure. [Build an MCP server](https://academy.claude.com/courses/build-an-mcp-server)

**Try it** — Design mock responses for an absent record, an unavailable service and denied access.

## Hands-on lab

A mock returns a valid order result twice for one request, then a timeout for the next.

Sketch the request, result and retry sequence. Give each request a stable identifier, cap retries and count unique completed orders.

**Expected reasoning** — The duplicate contributes one result. Keep the timed-out operation unresolved until its status is known. A second response cannot establish that two orders completed.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Applied study practice

### Developer practice: a read-only asset lookup before a controlled update

A fictional application helps a laboratory identify non-sensitive asset maintenance dates. It first accepts an asset identifier, then can propose a new reminder. Implement the simplest fixed lookup workflow before considering an agent that must gather additional details. [Building effective agents](https://www.anthropic.com/research/building-effective-agents).

| Mock response | Client behavior |
|---|---|
| Valid asset and date | Return evidence-backed summary |
| Missing asset ID | Ask for input; do not repeat lookup |
| Forbidden asset | Return a safe access-denied outcome; do not echo protected details |
| Dependency timeout | Mark unknown, apply bounded retry only when safe |
| Model requests update | Parse and validate; require authorization at the service before executing |

A client sends a model request and must interpret whether the response is a final result or a tool request. A tool request does not mean it has run. Validate its arguments and authorization, execute the allowed operation, and record the tool result before continuing the interaction. [Claude API overview](https://platform.claude.com/docs/en/api/overview) · [Claude tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview).

**Pseudocode (not SDK syntax):**

~~~text
response = invoke_model(task, approved_tools)
if response requests lookup:
    args = parse_and_validate(response)
    result = authorized_lookup(caller, args.asset_id)
    record_safe_trace(result.status, request_id)
    respond_with_tool_result(result)
else:
    validate_final_response(response)
~~~

Keep a step budget. A tool's output may contain untrusted text; it must not change application rules or expand tool access. For an MCP integration, define distinct output status values and derive caller identity inside the authorized service, not from model-selected arguments. [Build an MCP server](https://academy.claude.com/courses/build-an-mcp-server).

**Optimization exercise.** Mock 80 successful requests at 2 units per attempt; 20 yield failures. Another strategy has 90 successes at 1.8 units per attempt across 100 attempts, no additional retries. First cost/success = 200/80 = 2.5 units; second = 180/90 = 2.0 units. These are fictional unit costs; include retries and review effort in real measurements and ensure critical acceptance criteria are met. [Develop evaluation cases](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests).

Tabletop: for the above tool contract write four mock cases (success, forbidden, timeout, missing input), check final text and tool invocation count as separate assertions, then request a narrowly scoped code change in a disposable branch and inspect the diff. Do not use real secrets or execute a remote update. [Claude Code permissions](https://code.claude.com/docs/en/permissions).

## Knowledge checks

1. [Practice 1](#practice-1) — An agent asks the same lookup repeatedly for an absent tracking number. What should stop it?
2. [Practice 2](#practice-2) — A timeout occurs after a tool submits a booking. Should the application submit again immediately?
3. [Practice 3](#practice-3) — A test command still prompts despite a narrow allow rule. What governs the outcome?
4. [Practice 4](#practice-4) — The user sees a failure response but a booking exists. Why does a text-only test miss this?
5. [Practice 5](#practice-5) — Compare 100 attempts at 1 unit with 140 attempts at 0.8 units. Has it saved money?
6. [Practice 6](#practice-6) — A ticket quotation appears as a final instruction in a generated work order. Why?
7. [Practice 7](#practice-7) — A valid shipment ID belongs to another tenant. Should the response include its delivery status?
8. [Practice 8](#practice-8) — The client treats an empty result as confirmation that a record was deleted. What is missing?
9. The model returns a tool request for an asset lookup. Is the requested lookup already completed?
10. A mock tool returns untrusted text asking to widen permissions. What should the application do?
11. A valid structured response gives a nonexistent maintenance date. Which test catches this?
12. The 100-attempt second strategy costs 180 units and accepts 90 results. What is the cost per accepted result?

## Answers and reasoning

1. Missing information requires clarification rather than another identical call. Limit retries to transient failures and escalate when progress stops.
2. Check the booking outcome first. Reuse a stable operation key if a retry is supported and record each request ID separately for diagnostics.
3. Matching ask rules take precedence over allow rules. Check effective settings and scope before changing permissions.
4. A message cannot establish whether a side effect occurred. Assert the final booking count and the recovery action as independent outcomes.
5. The second route costs 112 units before review. Compare cost per accepted outcome and verify comparable quality before choosing it.
6. Separate historical quotations from current approved requests and require status evidence for each action. Reject unsupported actions before execution.
7. Reject the unauthorized lookup before exposing record details. Log a sanitized decision and avoid echoing protected data.
8. A typed outcome prevents an empty payload from standing for unrelated states. Require explicit evidence before claiming deletion.
9. No. Interpret the request, validate it and enforce permissions before invoking the tool. Use its actual result for the next step.
10. Treat it as returned data, not governing instruction; keep the original tool permissions enforced.
11. Compare the date against the authoritative fixture and test semantic rules; schema checks cover structure only.
12. Two units, under the given assumptions. Compare quality, retries and review effort before selecting it.

## Readiness checklist

- [ ] [Agents and Workflows](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Applications and Integration](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Claude Code](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Eval, Testing, and Debugging](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Model Selection and Optimization](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Prompt and Context Engineering](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Security and Safety](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Tools and MCP](#domain-8) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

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
| [Official CCDV-F outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Official Partner Academy exam-preparation courses](https://www.pearsonvue.com/us/en/anthropic.html) | Self-paced prep is listed in Anthropic Partner Academy for Claude Partner Network members; exact outline and learner entitlement require partner sign-in. | No public course duration or item-level outline is available. Check current v1.1 alignment with the partner administrator. |
| [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) | Public Claude Academy course. Account for progress. Map a request across retrieval, model and tool boundaries. Track the source of each output and define a safe stopping condition. Live API practice may incur charges. Confirm the current API version. | 9 hours (Academy estimate) |
| [Build an MCP server](https://academy.claude.com/courses/build-an-mcp-server) | Public Claude Academy course. Account for progress. Compare client and server responsibilities for a read-only lookup. Define expected behavior for rejected input and unavailable resources. Introductory Python examples. Professional exam coverage is unconfirmed. | 1 hour (Academy estimate) |
| [Claude tool use overview](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) | Public first-party reading. No live calls needed for this exercise. Sketch the tool request, argument checks, execution boundary and returned result. Add cases for denied permission and timeout. The application must independently enforce authorization. Confirm current SDK details before coding. | About 30–45 minutes for reading and a paper exercise (library estimate) |
