# LangChain Certified Agent Engineer (LCAE)

**LangChain** · Library lookup key **LANGCHAIN-AGENT-ENGINEER** · December 20, 2026

> **Independent AI-assisted reference** · Public evidence checked. **VERIFY CURRENT** access, eligibility and exam version with the issuer. Official terms take precedence.

## Access and scope

Online proctored exam in English. US$99 for 120 minutes with approximately 135 minutes of seat time. The Academy lists free prerequisite courses.

Building, testing, deploying and monitoring agents each carry 25%. The exam requires 28 correct responses out of 40. The credential lasts 24 months.

## Practice scenario

Trace a fictional customer support request through a tool call. Define an evaluation case, a rollback trigger and a production latency measure.

Related study for comparison — [AI-103 · Developing AI Apps and Agents on Azure](../../guides/AI-103-developing-ai-apps-and-agents-on-azure.md). This is optional background. The practice scenario is independent of the issuer’s assessment.

## What to recheck

Check the exam guide and prerequisite completion rules before paying. Verify scheduling and renewal details.

**Evidence confidence** · High for the published assessment contract. Booking and course completion untested. This reference covers selected topics only. No enrollment or lab was performed.

## Official sources

- [Credential listing or guide · academy.langchain.com](<https://academy.langchain.com/pages/certifications-lcae>)
- [Program and registration information · academy.langchain.com](<https://academy.langchain.com/>)

## Study plan by topic

The four percentages come from the indexed academy outline. Direct automated access was blocked. Recheck the edition when scheduling.

The Academy lists six free prerequisite courses. Verify completion requirements before paying. Online proctored in English, 120 minutes, about 135 minutes seated. 40 multiple-choice items, 28 correct to pass. USD 99. Valid 24 months. Rescheduling closes 48 hours before the appointment.

[Issuer information](https://academy.langchain.com/pages/certifications-lcae)

### Building Agents (25%)

**Practice focus** — Tool decisions

An agent can choose actions based on intermediate observations. A fixed workflow is easier to inspect when every step is known in advance. Expose only the tools needed for a task, bound the number of steps and define when a person must decide.

Sketch an order lookup with a missing identifier, one clarification step and a terminal response if the identifier is unavailable. An agent keeps requesting the same incomplete record. What stops the loop?

**Check your answer** — Detect the unchanged state. Ask for the missing input or stop with a clear limitation instead of repeating the same request. [Supporting material](https://docs.langchain.com/oss/python/langchain/agents)

### Testing Agents (25%)

**Practice focus** — Evaluation datasets

A dataset captures examples for repeatable comparisons. A trace shows what happened in an individual run. Test the final answer and critical intermediate decisions separately using representative positive, negative and ambiguous cases.

Write one answer-quality check and one evidence check for a fictional policy lookup. An answer happens to be correct despite a failed retrieval. Should the run count as grounded?

**Check your answer** — It can pass the answer check and fail grounding. Add the failed retrieval to the evaluation set so a later change can be compared. [Supporting material](https://academy.langchain.com/courses/quickstart-langsmith-essentials)

### Deploying Agents (25%)

**Practice focus** — Release readiness

An agent deployment combines application code with configuration and service dependencies. A local run covers only the environment where it was executed. Test the released revision against a controlled task, including interrupted work and unavailable dependencies, before wider use.

Create a release checklist for one fresh request and one previously paused task. Define evidence that would trigger rollback. The new version responds to a fresh request. Does that establish compatibility with older saved state?

**Check your answer** — No. Check resumption independently using synthetic saved state and verify that prior actions are neither lost nor repeated. [Supporting material](https://docs.langchain.com/langsmith/deployments)

### Monitoring Agents (25%)

**Practice focus** — Trace interpretation

A trace collects related runs for one operation. Individual runs can expose where model calls, tools or other steps consumed time. Compare similar requests by release and inspect the slowest dependent step before choosing an optimization.

Sketch a sequential trace with a lookup growing from one second to six and other steps totaling one second. Total time rises from four seconds to nine while the model remains at two seconds. Where should review start?

**Check your answer** — The extra five seconds are accounted for by the lookup. Verify that its duration is on the critical path and inspect similar traces before generalizing. [Supporting material](https://docs.langchain.com/langsmith/observability-concepts)

### Suggested reading

- [LangSmith Essentials](https://academy.langchain.com/courses/quickstart-langsmith-essentials) — Use a sample trace to identify a failure, turn it into a dataset example and decide whether to evaluate it offline or monitor it online. Free Academy course. Sign-in may be required and model API usage may incur charges. 2 hours (provider). The course focuses on observability and evaluation. Check the SDK version for implementation details.

- [LangGraph durable execution](https://docs.langchain.com/oss/python/langgraph/durable-execution) — Sketch an interrupted workflow and identify which saved state enables recovery. Mark operations whose repetition could create duplicate effects. Public documentation. Hands-on work requires an authorized environment. About 25–40 minutes for selected reading and a paper exercise (library estimate). Python SDK examples depend on the persistence setup and release.

- [LangGraph interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) — Diagram a human approval step and record which value pauses execution, which decision resumes it and what code runs again. Public documentation. Hands-on work requires an authorized environment. About 20–35 minutes for selected reading and a paper exercise (library estimate). Check the Python SDK version and checkpoint configuration before adapting examples.
