---
exam_code: CCAR-F
vendor_id: anthropic
official_blueprint: https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# CCAR-F Claude Certified Architect – Foundations Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official CCAR-F outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf) is authoritative. This guide uses v1.1, effective November 2026, as the current public exam edition. Examples and checks are original practice.

**Partner access required.** [Partner FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications) · [Registration](https://anthropic-partners.skilljar.com/claude-certified-architect-foundations-certification) · [Additional practice and access details](../docs/partner-ai/anthropic-claude-certified-architect-foundations.md)

The domain weights follow the public PDF. For appointment details use the partner FAQ checked December 20, 2026. PDF monitoring flags any file change for review.

**Preparation** — 18+, Claude Partner Network organization, recognized partner email domain. Partner Academy SSO to Pearson. Regional restrictions apply. No exam-specific requirement confirmed

**VERIFY CURRENT.** Pearson through Partner Academy SSO, 120 minutes, 135 minute appointment, USD 125, 60 questions, scaled pass 720 of 100–1,000. No scored split confirmed. Exam booking not tested. Four scenarios from six per guide. [Official CCAR-F outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. The weights below come from the [Official CCAR-F outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Agentic Architecture & Orchestration](#domain-1) | 27% | Workflow/agent choice, orchestration, state and failure boundaries. |
| [Tool Design & MCP Integration](#domain-2) | 18% | Tool contracts, permissions, MCP servers and integration reliability. |
| [Claude Code Configuration & Workflows](#domain-3) | 20% | Settings, permissions, extensions and repeatable coding workflows. |
| [Prompt Engineering & Structured Output](#domain-4) | 20% | Prompt patterns, constraints, schemas and validation. |
| [Context Management & Reliability](#domain-5) | 15% | Context lifecycle, retrieval, long-task continuity and recovery. |

## Agentic Architecture & Orchestration {#domain-1}

[Official CCAR-F outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf)

### 1 · Agentic Architecture & Orchestration {#practice-1}

A coordinator can decompose uncertain work and delegate subtasks. A fixed workflow is easier to verify when the sequence is known. Parallelize independent evidence gathering and serialize decisions that depend on prior approval. Set a total step budget and an explicit escalation condition. [Building effective agents](https://www.anthropic.com/research/building-effective-agents)

**Try it** — Draw a dispatch flow containing an authoritative ledger and a cached report with different timestamps.

**Task practice** — Independent exercises keyed to the exam guide.

- **1.1** Stop a loop when the user goal is met or its budget expires. Test an unchanged result twice and record why another call would add no evidence.
- **1.2** Assign independent checks to two workers. Give the coordinator responsibility for resolving disagreement against the authoritative record.
- **1.3** Send each worker only the fields needed for its role. Reject a child result that lacks its task identifier.
- **1.4** Require an approval record between drafting and sending. A missing record should hold the draft for review.
- **1.5** Sketch an Agent SDK pre-action hook that validates required fields and normalizes a date. Preserve the original value for audit.
- **1.6** Split a reconciliation by independent accounts before aggregating totals. Serialize steps that change a shared balance.
- **1.7** Resume an interrupted session from saved decisions. Fork a separate scenario to compare alternatives without overwriting the agreed plan.

## Tool Design & MCP Integration {#domain-2}

[Official CCAR-F outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf)

### 2 · Tool Design & MCP Integration {#practice-2}

A useful tool contract explains the action, required inputs, authorization context and result semantics. An MCP server can expose related capabilities to more than one client. Separate read-only preview from consequential execution. Require a server-side authorization decision at execution even after a successful preview. [Tool use with Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

**Try it** — Compare identical arguments under two synthetic approval limits.

**Task practice** — Independent exercises keyed to the exam guide.

- **2.1** Separate reading an invoice from issuing a credit. Make the effect and required inputs explicit in each interface.
- **2.2** Return a stable error category, recovery guidance and correlation ID. Route a missing record differently from an unavailable service.
- **2.3** Compare automatic tool choice with a forced lookup. Give a search worker only the retrieval tool. Reserve updates for a separately authorized role.
- **2.4** Draw the MCP client and server boundary. Verify the advertised tool schema and permitted resource before connecting a workflow.
- **2.5** Distinguish Glob, Grep and Read from Edit, Write and Bash. Locate candidate files by pattern, search for a symbol and read the surrounding code before proposing a narrow edit. Reserve shell execution for an approved check.

## Claude Code Configuration & Workflows {#domain-3}

[Official CCAR-F outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf)

### 3 · Claude Code Configuration & Workflows {#practice-3}

Project instructions describe intended work, while permission rules determine how tool calls are handled. A prompt asking for caution cannot replace a restrictive configuration. Separate repository conventions, managed safeguards and local developer choices. Use narrow approvals for a disposable fixture and review every resulting diff. [Claude Code permissions](https://code.claude.com/docs/en/permissions)

**Try it** — Trace an illustrative tool request against matching deny, ask and allow rules.

**Task practice** — Independent exercises keyed to the exam guide.

- **3.1** Place shared conventions in a project CLAUDE.md file and local preferences in personal settings. Check the effective instructions in a nested directory.
- **3.2** Compare a custom slash command with a reusable skill for a repeated review procedure. Document its inputs, invocation and expected evidence.
- **3.3** Scope a rule to a test directory. Compare the instructions relevant to a fixture with those for a production file.
- **3.4** Plan a change spanning several packages before editing. A single spelling correction can proceed directly after inspecting the line.
- **3.5** Run a small acceptance check after each revision. Keep the failing example so the next edit can be evaluated against the same criterion.
- **3.6** Use a read-only CI/CD review job on a proposed change. Require separate approval for publication and keep credentials out of prompts.

## Prompt Engineering & Structured Output {#domain-4}

[Official CCAR-F outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf)

### 4 · Prompt Engineering & Structured Output {#practice-4}

A response contract governs shape. Source grounding and business rules govern meaning. Specify field definitions, missing-value behavior and evidence requirements separately. Use examples for ambiguous classifications and deterministic validation for required values and relationships between fields. [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompt-templates-and-variables)

**Try it** — Create valid, missing and excessive refund fixtures using a mock payment record.

**Task practice** — Independent exercises keyed to the exam guide.

- **4.1** Define a positive case and a close negative case before tuning a classification prompt. Count false alarms on held-out examples.
- **4.2** Choose examples that exercise different output categories, including a missing value. Verify that the model does not copy the example data.
- **4.3** Specify required fields and allowed values in a JSON Schema for tool use. Compare a valid but incorrect total with the source invoice.
- **4.4** On invalid extraction return the offending field and rule for one correction. Escalate persistent mismatches.
- **4.5** Group independent requests under stable IDs. Reconcile out-of-order results and retry only unresolved items.
- **4.6** Have one pass draft and another compare claims with the original evidence. Keep disagreements visible until resolved.

## Context Management & Reliability {#domain-5}

[Official CCAR-F outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf)

### 5 · Context Management & Reliability {#practice-5}

A long-running task needs durable facts, decisions, pending work and evidence references. A conversational summary can compress history but may lose exact conditions. Checkpoint confirmed operations outside the conversation and restore the minimum relevant facts at resumption. Keep stable instructions separate from changing request data. [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

**Try it** — Compare a shortened handoff note with a mock operation ledger containing a completion receipt.

**Task practice** — Independent exercises keyed to the exam guide.

- **5.1** Keep a compact decision log with open questions and source identifiers. Check that a handoff preserves the last approved amount.
- **5.2** If two records disagree about the intended recipient, pause delivery and request an authoritative choice.
- **5.3** Carry the failing worker ID and cause into the parent result. Distinguish partial output from complete success.
- **5.4** Map modules before reading implementations. Retain relevant symbol locations instead of filling context with unrelated files.
- **5.5** Route low-confidence cases to a reviewer and sample high-confidence cases for missed errors. Compare outcomes by confidence band.
- **5.6** Attach the source and observation date to each claim. Show unresolved conflicting figures separately instead of averaging them.

## Hands-on lab

A returns assistant collects invoices and recommends credits. The order system and a cached report disagree about the amount.

Sketch the worker inputs, lookup results, approval checkpoint and recovery path. Run the same paper trace with a missing approver and then a duplicate callback.

**Expected reasoning** — Prefer the authoritative system and preserve the discrepancy. Hold the draft without approval. Reconcile the callback with the original action identifier before recording a single credit.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Applied study practice

### Architecture practice: route, isolate and validate

Imagine an internal facilities intake service. Requests to reserve an ordinary room follow a known sequence; a damaged-equipment investigation could require several independent evidence sources. Use a fixed workflow for reservations; let an agent select investigation steps within defined limits. An agent is not automatically advantageous when the sequence is already known. [Architecture patterns](https://www.anthropic.com/research/building-effective-agents).

| Requirement | Design decision | Why |
|---|---|---|
| Inspect floor-plan inventory and maintenance history | Parallel independent lookups; coordinator reconciles findings | No dependency between reads |
| Request a room and then issue confirmation | Sequential reservation check, authorized action, receipt | Confirmation depends on successful booking |
| Ambiguous facilities message | Bounded agent loop; escalate if request or identity cannot be resolved | Flexibility without indefinite repetition |
| Change shared room allocation | Server-side policy check; human approval where required | Model output is a proposal, not authority |

**Tool and context handoff.** Design separate lookup and change tools. Supply the tool with a typed request ID and service-side identity; distinguish not found from unavailable. Keep an evidence record containing the source ID, version and observation. Do not hide details needed for a downstream decision inside a lossy prose summary. [Claude tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview).

**Claude Code practice.** A coding agent is asked to update a room validator. Give it the task and local test fixture, not production access. Ask for a plan when scope is uncertain. Review effective permission rules separately from repository instructions; passing tests do not authorize a remote deployment. [Permissions](https://code.claude.com/docs/en/permissions).

**Extraction contract.** For an inventory item, record item ID, requested operation, requested date and source reference; allow unknown where the form is incomplete. Validate that the requested date is permissible and the item belongs to the caller; JSON that conforms to a schema can still have incorrect meaning. Keep source snippets separate from task instructions and authorized actions. [Prompt templates](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompt-templates-and-variables).

Tabletop: draw the graph with the reservation and investigation branches. Mock three cases: an available room, two conflicting reports of damage and a depleted investigation budget. For each, record the completed action or reason to escalate. Expected: only the authorized reservation is mutated, while the remaining cases produce a clear status.

## Knowledge checks

1. [Practice 1](#practice-1) — Two workers return contradictory account balances. Should the coordinator average them?
2. [Practice 2](#practice-2) — The model supplies a correctly typed quantity that exceeds the caller’s approved limit. Why did schema checking miss this?
3. [Practice 3](#practice-3) — A project rule allows an operation yet a broader deny rule blocks it. Can a more specific allow resolve this?
4. [Practice 4](#practice-4) — A valid JSON response lists a refund larger than the original payment. What additional check is needed?
5. [Practice 5](#practice-5) — After a handoff an agent repeats an already completed update. What should the resume step verify?
6. A vendor lookup and a facility record lookup are independent, but the final action requires both. What order is appropriate?
7. An extracted item ID is well-formed, but the item is assigned to another building. Which boundary must reject the request?
8. A coding task requests a validator change but the agent proposes updating the deployment configuration too. What should happen before execution?
9. A delegated report omits the original observation date. How should the coordinator treat the evidence?

## Answers and reasoning

1. The sources have different authority and freshness. Reconcile them against the ledger or escalate when its validity is unclear. Averaging would invent a balance.
2. A schema establishes structural validity. The service must apply the authenticated caller’s current entitlement and return a clear decision before changing state.
3. Claude Code evaluates matching deny rules before ask and allow. Review the governing policy with its owner and choose an approved alternative rather than assuming specificity overrides denial.
4. Compare the amount and currency with the authorized remaining balance. Return an explicit exception instead of treating syntactic validity as permission.
5. Reconcile outstanding work against confirmed receipts before retrying. Context reuse can reduce repeated processing but cannot establish whether an external change succeeded.
6. Parallelize the two reads, then reconcile them before any authorized action. Parallelism does not remove the dependency at the decision.
7. The tool/service must enforce object access and applicability. Schema validation alone does not establish either.
8. Return to the agreed scope, inspect a plan and get explicit approval for any expanded work; leave production controls intact.
9. Ask for the evidence reference and date or mark the finding unverified. A plausible summary is not an authoritative observation.

## Readiness checklist

- [ ] [Agentic Architecture & Orchestration](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Tool Design & MCP Integration](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Claude Code Configuration & Workflows](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Prompt Engineering & Structured Output](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Context Management & Reliability](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning and use |
|---|---|
| SSO | Single sign-on lets a candidate reach a connected service through an existing identity provider. Eligibility is checked separately. |
| [Hook](#practice-1) | A configured callback at a defined step in an agent workflow. |
| [MCP](#practice-2) | Model Context Protocol defines a common interface for clients and servers exposing tools and resources. |
| [CI/CD](#practice-3) | Continuous integration and delivery use automated checks and controlled release steps. |
| [JSON Schema](#practice-4) | A vocabulary for specifying constraints on the structure and values of JSON documents. |
| [Provenance](#practice-5) | A record connecting an assertion to the source that supports it. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official CCAR-F outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Official Partner Academy exam-preparation courses](https://www.pearsonvue.com/us/en/anthropic.html) | Self-paced prep is listed in Anthropic Partner Academy for Claude Partner Network members; exact outline and learner entitlement require partner sign-in. | No public course duration or item-level outline is available. Check alignment with the current CCAR-F guide. |
| [CCAR-F two-hour exam-prep crash course](https://www.oreilly.com/live-events/claude-certified-architect-foundations-exam-prep-a-two-hour-crash-course/0642572438319/) | O'Reilly Live Event listing by Lucas Soares. It names CCAR-F and the current five domains; verify schedule/replay availability and membership. Public course description only; lessons were not viewed. | 2 hours, publisher-listed. |
| [The Claude Certified Architect Study Guide](https://www.oreilly.com/library/view/the-claude-certified/9781808828133/) | O'Reilly membership required. November 2026 book; its CCAR-F section maps to the five published domains. Use the official guide for scope and verify current platform behavior. Book interior was not inspected. | 13 hours reading time, publisher-listed; 516 pages. |
| [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) | Public Claude Academy course. Account for progress. Map a request across retrieval, model and tool boundaries. Track the source of each output and define a safe stopping condition. Live API practice may incur charges. Confirm the current API version. | 9 hours (Academy estimate) |
| [Claude Platform 101](https://academy.claude.com/courses/claude-platform-101) | Public Claude Academy course. Account for progress. Draw a tool loop, justify a model choice and define when to stop or ask for approval. The Academy course does not confer partner certification. | 1.5 hours (Academy estimate) |
| [Anthropic guide to building effective agents](https://www.anthropic.com/research/building-effective-agents) | Public first-party reading. No live calls needed for this exercise. Compare deterministic routing with an agent that selects its next step. Specify when extra autonomy would justify additional cost and oversight. Architecture guidance. Recheck available models and integration behavior. | About 30–50 minutes for reading and a paper exercise (library estimate) |
