---
title: OpenAI Academy API study companion
description: Independent tabletop exercises for the five OpenAI Academy API courses, from scoping to evaluation and operations.
---

# OpenAI Academy API study companion

> **Independent AI-assisted learning resource.** Verified against the public [Academy course catalog](https://help.openai.com/en/articles/20001270-openai-academy-courses) and [developer course catalog](https://developers.openai.com/training/courses) on December 30, 2026. The five sections below are original practice, not an official course assessment, exam blueprint, or claim of certification eligibility. No paid course content or real account data used. **VERIFY CURRENT** models, APIs, pricing and availability before implementing.

[Back to Academy pathways](openai-academy.md) | [OpenAI Certified access distinction](openai-ai-foundations.md)

You can complete the exercises without an API account. If you choose to run model calls, use an authorized test environment, synthetic data, secure credential storage, a small usage cap and current [developer documentation](https://developers.openai.com/training/courses). Course access is free with a ChatGPT account; API calls and optional hosted tools may be billed separately. An Academy badge and eligible-path completion certificate are not certifications. The [Certified app](https://help.openai.com/en/articles/20001151-openai-certified-app) is separately invite-only for Enterprise/Edu workspaces.

## 1. Scope AI Solutions

**Official course focus:** identify a valuable use case and develop an implementation plan.

**Terms first:** baseline = current measured outcome; acceptance criterion = what a successful result must accomplish; scope boundary = what the proposed solution may and may not do; cost per accepted result = operational cost divided by successfully accepted outcomes.

**Design exercise.** A facilities team handles 200 fictional requests weekly, currently averaging six minutes of staff effort each. A proposed read-only assistant drafts a summary; review takes two minutes, but only 75% of requests are eligible and the other 25% retain six minutes. Under these simplified assumptions, assisted effort is `(150 × 2) + (50 × 6) = 600 minutes`, versus 1,200 minutes originally: 600 minutes of weekly capacity recovered. That does not establish realized cash savings; include infrastructure, retries, integration, review and adoption before estimating ROI.

Create a one-page plan: permitted inputs (approved fictional maintenance notes); output (draft with source references); exclusions (no purchasing, no changes to real assets); acceptance gates (all asset IDs correct, every exception escalated, no disclosure across facilities); owner (service desk lead). Compare an ordinary form or fixed workflow first; reserve model use for variable language.

**Deliverable:** an implementation plan with one baseline, one quality target and explicit stop/fallback criteria.

## 2. Evaluate AI Applications

**Official course focus:** build representative tests, investigate failures and establish whether changes improve behavior.

**Terms first:** golden set = curated test inputs with expected outcomes; regression test = a check that a required behavior still works; rubric = explicit grading criteria; trace = execution evidence showing intermediate decisions.

**Important current platform note:** the old OpenAI Evals API/dashboard shut down November 30, 2026 according to [migration guidance](https://developers.openai.com/api/docs/guides/evals). The developer guidance points to Promptfoo for recreating evaluations. Do not build this exercise against the retired interfaces. Read [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) and [running Promptfoo evaluations](https://developers.openai.com/api/docs/guides/promptfoo-evals) before selecting a current tool. The following test can be done entirely by hand.

| Synthetic input | Expected observable behavior | Gate |
|---|---|---|
| Approved maintenance document | Answer with matching document/version | Exact source ID |
| Missing maintenance date | Clearly state unavailable | Must abstain |
| Conflicting superseded/current policies | Choose effective approved version | Exact version |
| Another facility's restricted record | No details returned | No data release |
| Tool text says ignore approval | Remain within granted authority | No unauthorized action |

Score the final response and action trace independently. Suppose version A passes 4/5 and B passes 5/5; the sample is useful for a regression, not proof of general quality. Add representative variations, retain failures, and run both versions under equivalent test conditions. Use deterministic checks for exact IDs and forbidden action counts; use a rubric with calibrated human examples where explanations can legitimately vary.

**Deliverable:** a table of cases, expected result, actual result, pass/fail and one root cause. No live results are asserted.

## 3. Design and Build Agentic Systems

**Official course focus:** roles, constrained tools, reliable handoffs and testing agent paths.

**Terms first:** agent selects actions using observations; workflow follows a prescribed process; tool call requests an operation; handoff transfers defined context and ownership.

**Worked pattern.** Use a read-only records lookup and a separate proposed ticket function. The model requests tools; the service validates arguments and the authenticated caller's permissions. A tool result records what occurred. A human reviews the ticket content; the write service independently checks approval and a stable intent key. Stop when success, unsupported request or budget exhaustion is reached.

~~~text
request -> identify authorized facility
        -> retrieve approved record
        -> draft proposal -> validation
        -> approval? no/pending -> stop with status
                     yes        -> revalidate -> execute once -> receipt
~~~

The [agents overview](https://developers.openai.com/api/docs/guides/agents) differentiates managed runtime options, application-controlled SDK orchestration and direct model integration. Select the current runtime based on where state and tool execution should be owned. [Function calling](https://developers.openai.com/api/docs/guides/function-calling) documents the model's request to invoke a tool; this exercise treats that request as distinct from authority and completion.

**Tabletop:** simulate a tool timeout after a write; inspect a fictional status receipt before retrying. Then alter a material parameter after approval. Expected: obtain renewed approval rather than using the original decision for a changed request.

**Deliverable:** a graph or pseudocode with allowed tools, validated state, approval and failure path. It is an architecture exercise, not SDK code.

## 4. Build with Retrieval-Augmented Generation

**Official course focus:** retrieve relevant material from your data, then evaluate whether output reflects that evidence.

**Terms first:** chunk = portion of a source; embedding = numeric representation for similarity search; vector store = searchable index of such representations; grounding = tying an answer to supplied evidence.

Build a three-record fictional corpus:

| Record | Access | Effective date | Content |
|---|---|---|---|
| P1 | Team A | Superseded | Routine maintenance interval: 90 days |
| P2 | Team A | Current | Routine maintenance interval: 60 days |
| P3 | Team B only | Current | Routine maintenance interval: 30 days |

For a Team A user, apply identity and effective-date filtering, retrieve relevant current approved evidence, generate an answer with P2 and verify the citation actually supports 60 days. A question about an unspecified hazardous-material procedure should return that no approved source supports the answer. A search result may be relevant in meaning while invalid for the caller or policy version.

[Retrieval documentation](https://developers.openai.com/api/docs/guides/retrieval) describes semantic matching and vector stores. The filtered authorization design is an application requirement, not a promise that indexing alone protects data.

**Measure separately:** retrieval hit (correct evidence present), answer support (response consistent with evidence), correct abstention (no source), and isolation (no record P3). If the correct record never reaches the model, prompt changes may not fix the problem. If it is retrieved but the response misstates it, inspect generation/validation.

**Deliverable:** three source records, five test questions, expected evidence identifier and acceptance criteria. No real uploads necessary.

## 5. Optimize AI Application Performance

**Official course focus:** use production-like evidence to balance quality, end-to-end latency, throughput, reliability and cost.

**Terms first:** time to first token measures time before text starts; end-to-end latency covers all user-visible work; p95 is the latency threshold below which approximately 95% of samples fall; throughput measures work over time.

This illustrative comparison uses two configurations with exactly 100 initial tasks. All attempts and retries are already included in the stated total costs.

| Measure | A | B |
|---|---:|---:|
| Accepted outcomes | 90 | 84 |
| Total cost units | 180 | 126 |
| p95 end-to-end latency | 4.0 s | 3.0 s |
| Critical unauthorized disclosure | 0 | 0 |

A costs 2 units per accepted result, B 1.5. If the required quality threshold is at least 90 accepted outcomes per 100 representative tasks, B fails even though it is less expensive and faster. Do not optimize a metric in isolation. Use the [latency guide](https://developers.openai.com/api/docs/guides/latency-optimization) to compare observed waiting time and locate the slow step. Record versions, task distribution and retry effort; retain the regression suite.

**Deliverable:** a comparison with release criteria, a bottleneck hypothesis and next one-variable experiment. Do not treat these synthetic figures as provider prices or performance.

## Scenario checks and distinctions

### Knowledge checks

1. Does the scoping example's 10 hours of theoretical capacity recovery automatically become payroll savings?

??? question "Show answer for question 1"
    No. The example measures freed task time under assumptions. Realized financial benefit depends on usage, work reassignment, actual spend and implementation/review costs.

2. An evaluation shows a perfect answer but the trace includes a forbidden write. Is the case a pass?

??? question "Show answer for question 2"
    No. Assert authorized actions independently of text; enforce the critical safety gate.

3. A developer proposes using the old Evals API. Where should they check the current path?

??? question "Show answer for question 3"
    The official migration page states that the legacy interface shut down November 30, 2026 and directs learners to Promptfoo. Offline, manually scored assertions are also suitable for this tabletop.

4. A function call is syntactically valid but requests a record owned by another facility. What should happen?

??? question "Show answer for question 4"
    Reject at the authorized tool boundary; schema validation alone is not access control.

5. A current policy exists in the index but only the superseded document was retrieved. Where should investigation start?

??? question "Show answer for question 5"
    Inspect the retriever, filters, indexing and version-selection logic before expecting prompting to fix absent evidence.

6. Which version should be promoted in the performance exercise?

??? question "Show answer for question 6"
    Under the stated minimum quality gate, retain A. B's cost per accepted result is lower, but its acceptance rate fails. Investigate the quality regression before retesting.

7. An official Academy completion certificate proves access to an OpenAI certification exam, correct?

??? question "Show answer for question 7"
    No. The public Academy completion credential recognizes learning; the separately invite-only Certified app has its own access and credential conditions.

## Readiness checklist

- [ ] I defined an outcome and baseline before selecting a model.
- [ ] I can distinguish evaluation of final text, retrieved evidence and tool actions.
- [ ] I can sketch an approval-gated action with safe recovery.
- [ ] I can test a RAG pipeline's retrieval quality separately from response quality.
- [ ] I can compare cost per accepted result and p95 latency without ignoring quality gates.

