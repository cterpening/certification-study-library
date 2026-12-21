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
