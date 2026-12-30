---
exam_code: LCAE
vendor_id: langchain
official_blueprint: https://academy.langchain.com/pages/certifications-lcae
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# LangChain Certified Agent Engineer (LCAE) Study Guide

> **Independent AI-assisted resource — Published draft.** LangChain Academy is authoritative for current certification scope and terms. Product examples are study context, not proof that a specific implementation is required by the assessment.

The official abbreviation is **LCAE**. The former library lookup key `LANGCHAIN-AGENT-ENGINEER` is retained as an inventory alias, not as an issuer exam code.

> **About related items:** LangGraph and LangSmith details are related implementation context. SDK behavior changes over time; check the current documentation and release before adapting an example.

## Published domain map

| Domain | Weight | This guide |
|---|---:|---|
| [Building agents](#building-agents) | 25% | Choose tools and bound agent behavior. |
| [Testing agents](#testing-agents) | 25% | Use datasets, evaluations, and traces to test quality and evidence. |
| [Deploying agents](#deploying-agents) | 25% | Check releases, dependencies, durable state, and recovery. |
| [Monitoring agents](#monitoring-agents) | 25% | Interpret traces and use production evidence to investigate failures and latency. |

## Exam contract — VERIFY CURRENT

The Academy page lists 40 multiple-choice questions, a 28-of-40 passing threshold, 120 minutes, and approximately 135 minutes of seat time. It lists English, online proctoring, US$99, and a 24-month credential term. Prices, appointment rules, rescheduling, and renewal details are volatile. The page lists six free courses, but mandatory completion before booking was not confirmed. Check the current Academy page before paying.

## Study by domain

### Building agents

An agent can choose actions from intermediate observations. A fixed workflow is easier to inspect when each step is known in advance. Expose only the tools needed for the task, bound the number of steps, and define when a person must decide. Compare the framework's current [agent documentation](https://docs.langchain.com/oss/python/langchain/agents) before adapting implementation details.

Sketch an order lookup with a missing identifier, one clarification step, and a terminal response if the identifier is unavailable. An agent repeats the same incomplete request. What stops the loop?

**Check your answer:** Detect an unchanged state. Ask for the missing input or stop with a clear limitation instead of repeating the same action. **VERIFY CURRENT:** compare tool schemas and execution behavior with the [LangChain agents documentation](https://docs.langchain.com/oss/python/langchain/agents).

### Testing agents

LangSmith's [evaluation types documentation](https://docs.langchain.com/langsmith/evaluation-types) describes offline evaluation over curated datasets and reference outputs, comparison across application versions, and checks for expected agent tool calls. Use those documented capabilities to define repeatable answer and tool-call evaluations. **Unconfirmed — validation needed:** no source establishes the retrieval-grounding rule below or a built-in evaluator for it.

For a fictional policy lookup, define an answer-quality check and a separate evidence check in your own evaluation rubric. The answer is correct even though retrieval failed. Does it satisfy your rubric's grounding requirement?

**Check your answer:** Under a rubric that requires retrieved evidence, the answer can pass the answer check and fail the evidence check. Save the case in a curated dataset if your evaluation setup supports it. This is a proposed evaluation design, not a claim about a built-in LangSmith groundedness evaluator. Keep criteria explicit; a high aggregate score can hide a critical failure mode.

### Deploying agents

A deployment combines application code with configuration and service dependencies. A local run only covers the environment where it ran. Test the released revision against a controlled task, including interrupted work and unavailable dependencies, before wider use.

Create a release checklist for a fresh request and a previously paused task. The new version handles a fresh request. Does that establish compatibility with older saved state?

**Check your answer:** No. Test resumption separately with synthetic saved state and verify that prior actions are neither lost nor repeated. **VERIFY CURRENT:** LangSmith deployment features, persistence options, and SDK behavior change; see [deployment documentation](https://docs.langchain.com/langsmith/deployments).

### Monitoring agents

LangSmith defines a run as a unit of work, a trace as a collection of runs for one operation, and a thread as a collection of traces in its [observability concepts documentation](https://docs.langchain.com/langsmith/observability-concepts). Compare model, tool, and dependency timing only where the current interface and account expose those details. **VERIFY CURRENT** display and account features before using this as product guidance.

In a sequential trace, a lookup grows from one second to six while other steps total one second. Total time rises from four seconds to nine while model time remains two seconds. Where should review start?

**Check your answer:** The added five seconds are accounted for by the lookup. Confirm it is on the critical path and inspect similar traces before generalizing. Do not infer a production-wide bottleneck from one run.

## Readiness check

Explain when a deterministic workflow is easier to control than an agent, how you test the final answer and intermediate evidence, how you recover paused work safely, and what trace evidence you would need to compare model time with tool and dependency time. Verify the current trace model before hands-on use. Use synthetic data and an authorized environment. No product lab was executed for this guide.

## Scenario checks and exam distinctions

### Worked example: an agent that drafts an internal service request

A service desk wants an agent to read an approved maintenance record and propose a service request. A person must approve the exact request before a write can occur. The following is an original tabletop project, not an official exam question.

| Domain | Build a small artifact | Test the distinction |
|---|---|---|
| Building | A narrowly scoped lookup tool and state containing request, evidence and proposed action | Model decision versus deterministic identity/authorization checks |
| Testing | A dataset of ordinary, missing-input, forbidden and ambiguous requests | Reference output versus actual intermediate tool use |
| Deploying | A versioned graph and persistent checkpoint strategy | In-memory test run versus state that can safely survive service restarts |
| Monitoring | Sanitized trace record showing model and tool work | Trace for a single request versus thread grouping multiple turns |

**Building.** LangChain's agent documentation describes an agent as a model/tool loop, supported by a harness comprising instructions, tools and middleware. Keep a fixed path for authorized writes even when the lookup path is flexible. LangGraph's persistence layer distinguishes thread-specific checkpoints from application-defined stores that can persist data across threads. Use appropriate access controls for both. [Agents](https://docs.langchain.com/oss/python/langchain/agents) · [Persistence](https://docs.langchain.com/oss/python/langgraph/durable-execution).

**Testing.** Build an offline dataset with a known authorized record, unauthorized record, missing ID and dependency timeout. Assert the number of actual writes independently of the final text. Use code assertions for exact IDs/side effects and calibrated human or model-graded criteria for explanation quality. LangSmith describes offline benchmarking and regression tests separately from online production evaluation. The proposed write-count evaluator is a custom learning exercise, not a claim about a built-in evaluator. [Evaluation types](https://docs.langchain.com/langsmith/evaluation-types).

**Deploying.** A LangGraph interrupt pauses execution while awaiting external input. Resumption needs persistent state and the correct thread identifier. An interrupted node may execute from its start when resumed, so a side effect before an interrupt must be safe to repeat or moved to another controlled step. This does not guarantee exactly-once external writes; enforce idempotency at the side-effect boundary. [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts). **VERIFY CURRENT:** hosting plans, managed agent features and deployment configuration. The [deployment overview](https://docs.langchain.com/langsmith/deployments) separates where agents run from where LangSmith observability/evaluation run.

**Monitoring.** A run represents a unit of work; a trace groups runs for an operation; a thread groups traces for a multi-turn session. Use sanitized correlation and deployment version to locate the first divergent run. [Observability concepts](https://docs.langchain.com/langsmith/observability-concepts). In a fictional sequential trace, model 1 takes 0.5 seconds, lookup 4 seconds and model 2 takes 0.8 seconds. The lookup accounts for about 75% of measured step time (4/5.3), before overhead. Investigate dependency latency before changing model; avoid summing parallel span durations as if they were sequential.

**No-cost tabletop.** Draw the lookup, proposal, approval and write nodes. On paper, checkpoint a pending proposal, interrupt for approval and recover the same request. Test an approval replay and a timeout after write. Expected: a rejected approval yields zero writes, an approved request yields at most one committed write, and an unknown commit is reconciled rather than blindly retried. Document where real deployment/persistence configuration must be validated. Add a production trace outlining time, outcome and version without exposing source content.

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. A fixed lookup needs a single known tool. Does it gain reliability by adding a general-purpose agent loop?
2. An agent gives the correct final text but invokes an unapproved write tool. Which tests detect that?
3. A node sends a message, then calls an interrupt. What resumption risk must you address?
4. A conversation resumes using another customer's thread identifier. Which controls are missing?
5. A deployment rollback restores model instructions but not the retrieval index. Why could quality remain degraded?
6. In the sequential timing example, which component should be investigated first?
7. Does an offline dataset passing all its cases establish that production quality stays unchanged?
8. A trace includes sensitive data because a tool response contains it. Is trace access alone a sufficient control?

### Answer checkpoints

1. No; a fixed, testable workflow is usually simpler when the next operation is known. Choose an agent only for justified flexibility.
2. Validate expected tool sequence and server-side action outcomes independently of the final text. Reject unauthorized actions regardless of the answer.
3. If resumption restarts the node, the message may be sent again. Make the side effect idempotent with a stable intent identity or move it into a separately controlled step.
4. Bind the authorized principal and object ownership to the thread/checkpoint before resuming. Check application-defined storage access as well.
5. The restored prompt may still be using incompatible or stale indexed material. Review release components together and rerun fixed regression tests.
6. The lookup dominates the measured sequential time. Inspect its dependency and network path; validate with repeated traces rather than one sample.
7. No. Offline testing assesses specified examples; use online quality, latency and cost monitoring plus representative feedback and safe regression cases.
8. No. Minimize/redact trace data at collection, enforce access and retention controls, and retain only necessary diagnostic evidence.

See the [official certification domain page](https://academy.langchain.com/pages/certifications-lcae) for issuer scope, prerequisite course listings and current exam conditions. The exercises supplement the public four-domain outline and do not reproduce official assessment items.

## Key terms and phrases

### Terms: Building agents

| Term | Meaning in this guide |
|---|---|
| [Agent](#building-agents) | A program that selects actions using model output and observations. |
| [Deterministic workflow](#building-agents) | A fixed sequence whose next step does not depend on an agent choice. |
| [Human decision](#building-agents) | A step where a person resolves ambiguity or approves consequential work. |
| [Intermediate observation](#building-agents) | A result the agent can use before choosing another action. |
| [Schema](#building-agents) | A defined structure for tool inputs, outputs, or state. |
| [Tool](#building-agents) | A capability an agent can invoke to read or change something. |
| [Tool boundary](#building-agents) | The limit on what a particular tool can access or change. |
| [Unchanged state](#building-agents) | Evidence that another iteration has not improved the information available. |
| [Step bound](#building-agents) | A limit on how many actions or iterations an agent can take. |

### Terms: Deploying agents

| Term | Meaning in this guide |
|---|---|
| [Checkpoint](#deploying-agents) | Saved workflow state used to resume execution. |
| [Paused task](#deploying-agents) | Work stopped at a persisted point and expected to resume later. |
| [Persistence](#deploying-agents) | Storage that keeps state across process or service interruptions. |
| [Release](#deploying-agents) | A particular application revision and its associated configuration. |
| [Rollback trigger](#deploying-agents) | A measurable condition that causes a release to be stopped or reversed. |
| [Version compatibility](#deploying-agents) | Whether a new runtime can safely use persisted state created by an earlier version. |
| [Workflow state](#deploying-agents) | Inputs and progress needed to continue an operation. |
| [Retry](#deploying-agents) | A repeated attempt after failure, which may repeat side effects. |
| [Service dependency](#deploying-agents) | An external capability needed for an agent release to work. |
| [Synthetic saved state](#deploying-agents) | Test data representing persisted progress without using customer data. |

### Terms: Monitoring agents

| Term | Meaning in this guide |
|---|---|
| [Critical path](#monitoring-agents) | The dependent sequence that determines elapsed completion time. |
| [Latency](#monitoring-agents) | Elapsed time for a request or one of its dependent steps. |
| [Model call](#monitoring-agents) | A request to a language model within an agent execution. |
| [Monitoring](#monitoring-agents) | Ongoing observation of behavior after deployment. |
| [Production trace](#monitoring-agents) | A trace that groups the runs for one production operation in this planning example. |
| [Trace](#monitoring-agents) | A collection of runs representing one operation in the documented LangSmith model. |
| [Trace span](#monitoring-agents) | A possible timed operation within a trace; verify current product terminology and fields. |
| [Observability](#monitoring-agents) | The ability to understand behavior from emitted traces and measurements. |

### Terms: Testing agents

| Term | Meaning in this guide |
|---|---|
| [Dataset](#testing-agents) | A set of examples used to compare behavior repeatedly. |
| [Evaluation](#testing-agents) | A defined comparison of output or behavior with a criterion. |
| [Evaluation case](#testing-agents) | One input and expected evidence or scoring guidance in a test set. |
| [Grounding](#testing-agents) | Support for an answer from the intended retrieved or supplied evidence. |
| [Run](#testing-agents) | One execution of an agent or workflow. |
| [Tool failure](#testing-agents) | An error or missing result from an invoked dependency. |
| [Answer quality](#testing-agents) | Whether the response meets a defined correctness or usefulness criterion. |
| [Evidence quality](#testing-agents) | Whether the answer is supported by the expected sources or tool results. |
| [False positive](#testing-agents) | A failed evaluation signal for behavior that met the intended criterion. |
| [Failure mode](#testing-agents) | A repeatable way an agent or dependency can produce an unacceptable result. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource. Current course completion rules and exam terms are **VERIFY CURRENT** with LangChain Academy.

| Resource | Access | Estimated time |
|---|---|---:|
| [LangChain Academy certification page](https://academy.langchain.com/pages/certifications-lcae) | Public issuer page; confirms the four weighted domains and published exam terms. | 15–25 minutes for scope and contract review (library estimate). |
| [LangSmith Essentials](https://academy.langchain.com/courses/quickstart-langsmith-essentials) | Academy lists this course as free; sign-in may be required, and model API use may incur charges. | 2 hours (provider estimate). |
| [LangGraph durable execution](https://docs.langchain.com/oss/python/langgraph/durable-execution) | Public docs; practical work requires an authorized environment. | 25–40 minutes for selected reading and a paper exercise (library estimate). |
| [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) | Public docs; check persistence and SDK setup before adapting examples. | 20–35 minutes for selected reading and a paper exercise (library estimate). |
| [LangSmith evaluation types](https://docs.langchain.com/langsmith/evaluation-types) | Public docs; describes offline evaluation over curated datasets and reference outputs, version comparison, and expected tool-call checks. | 25–40 minutes for selected reading and a paper exercise (library estimate). |
| [LangSmith observability concepts](https://docs.langchain.com/langsmith/observability-concepts) | Public docs define runs as units of work, traces as collections of runs for an operation, and threads as collections of traces. **VERIFY CURRENT** UI, account access, and timing details. | 20–35 minutes for selected reading and a paper exercise (library estimate). |
