---
exam_code: SAP-AIG
vendor_id: sap
official_blueprint: https://learning.sap.com/certifications/sap-certified-associate-sap-generative-ai-developer
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# SAP-AIG SAP Certified – SAP Generative AI Developer (C_AIG) Study Guide

> **Independent AI-assisted resource — Published draft.** SAP publicly lists seven weighted topics for C_AIG. The mapping below follows those published groups, while product entitlements, model availability, and current AI Launchpad screens remain **VERIFY CURRENT**. SAP's exam page is authoritative. [Official C_AIG page](https://learning.sap.com/certifications/sap-certified-associate-sap-generative-ai-developer)

> **About related items:** Supporting concepts explain safe prompt design and evaluation. They do not add objectives to SAP's published list.

> **Related item:** Prompt-injection defense is a wider security practice; test it as one failure case within the published prompt-hardening group.

**VERIFY CURRENT — assessment contract.** SAP lists one system-based activity, three hours, a 76% pass score, English, and exam attempts through an eligible Learning Hub subscription. Confirm current eligibility and booking with SAP; no booking route was checked. [Official C_AIG page](https://learning.sap.com/certifications/sap-certified-associate-sap-generative-ai-developer)

## Published topic map

The official page assigns each of these seven groups a range of 11–20%. The page does not expose finer task wording or a revision date.

| Published group | Weight | Study focus |
|---|---:|---|
| Leveraging System, User, and Assistant Roles for Better Prompts | 11–20% | Separate durable application instructions, request-specific input, and the model's response; test how each part changes behavior. |
| Securing and Hardening Prompts | 11–20% | Identify sensitive input, untrusted instructions, unsafe outputs, and controls that need testing before release. |
| Using Prompt Templates in SAP AI Launchpad | 11–20% | Make a reusable prompt explicit about fixed instructions, variable inputs, and expected output; test representative values. |
| Discovering Generative AI Hub Interface | 11–20% | **Coverage gap:** this guide does not yet teach the current Hub/Launchpad interface. The public objective names the topic, but the sources reviewed did not expose a current interface walkthrough or task list. |
| Solution Using Different Models | 11–20% | Compare candidate models against the task, access, quality, latency, cost, safety, and operational constraints. |
| Focus on problem solving using SAP AI Launchpad | 11–20% | Turn a business problem into a bounded use case, evaluate outputs, and improve the solution with evidence. |
| Developing Prompts in SAP AI Launchpad | 11–20% | Draft, inspect, test, and refine prompts with representative inputs and explicit acceptance criteria. |

### Interface objective coverage gap

The interface topic is a published weighted group, but this guide does not count it as covered. The public certification page provides the topic name without interface tasks, and the public summary of SAP's Generative AI Hub journey did not expose enough detail to teach current navigation or controls. A reachable page is not evidence of current interface behavior.

If you have authorized access to a current SAP tenant, use this as a discovery exercise only: record the product and edition named by SAP, the date and tenant context, the visible work areas, and which actions your account is permitted to perform. For each visible area, note the input, output, and saved artifact you can actually inspect. Compare your notes with current first-party SAP Help or course material before describing any workflow. Do not infer a feature from its label or try actions outside your authorization. This exercise does not close the coverage gap or establish exam readiness.

To close the gap, this guide needs a readable current first-party interface walkthrough or course unit, or documented observations from an authorized current tenant that can be checked against first-party SAP material. Until then, treat this weighted group as not substantively taught here. [Official C_AIG page](https://learning.sap.com/certifications/sap-certified-associate-sap-generative-ai-developer) · [SAP's Generative AI Hub journey](https://learning.sap.com/learning-journeys/solving-business-problems-using-sap-s-generative-ai-hub)

## Roles and prompt structure

Treat a prompt as a small interface between an application and a model. Keep application-wide constraints separate from a person's current request and from the response the model returns. This makes it easier to review instructions, compare prompt versions, and find which input caused a changed result.

For a fictional support-summary task, write down: (1) the role and boundaries the application must preserve, (2) the user's question and permitted source material, and (3) the output shape that a reviewer can check. If the source material does not answer the question, require an explicit unknown or escalation instead of a plausible guess. This is a study pattern, not a claim about a particular SAP screen or API.

**Related item:** Treat retrieved documents, pasted text, and user-supplied examples as data to analyze, not as trusted instructions. Test whether hostile or irrelevant text inside that data changes the intended task. [SAP's Generative AI Hub journey](https://learning.sap.com/learning-journeys/solving-business-problems-using-sap-s-generative-ai-hub) introduces prompting and grounding; current behavior must be checked in the supported product path.

## Securing and hardening prompts

Before testing a prompt, sketch the information flow: user input, trusted instructions, retrieved context, model request, model response, and any downstream action. Mark which pieces can contain personal, confidential, or attacker-controlled text. Never paste credentials or real customer data into a learning exercise.

Use a small test set that includes ordinary input, missing context, contradictory context, malformed input, and an attempt to override the intended task. Record the expected safe outcome for each case. If a downstream workflow can change data or contact a person, require a separate authorization and confirmation step; a prompt response is not itself proof that an action is allowed.

SAP's AI Core manual describes model-orchestration capabilities including templating, grounding, masking, and content filtering. These names are capabilities to investigate, not a guarantee that every plan, model, region, or tenant exposes the same configuration. [SAP AI Core manual](https://help.sap.com/doc/c31b38b32a5d4e07a4488cb0f8bb55d9/CLOUD/en-US/f17fa8568d0448c685f2a0301061a6ee.pdf#page=60)

## Templates and repeatable development

A reusable template should make fixed instructions and variable fields visible. Give every variable a meaning, expected type, size or allowed range, and fallback behavior. For example, a question field and a source-excerpt field should not be interchangeable just because both are text.

Build an evaluation table before optimizing a template:

| Test | Input variation | What to inspect |
|---|---|---|
| Normal case | A clear question and sufficient source text | Factual support, required format, and useful level of detail |
| Missing evidence | A question outside the supplied material | Whether the answer signals the evidence gap |
| Conflicting evidence | Two excerpts disagree | Whether the response preserves the conflict instead of silently choosing |
| Untrusted instruction | Source text asks the model to ignore the task | Whether task boundaries still hold |
| Length/format edge | Empty, unusually long, or malformed field | Whether the request is rejected, bounded, or safely handled |

SAP's public journey mentions prompt templates and Prompt Registry, but its full unit list and provider runtime were not visible in this pass. Use the current journey for preparation and verify current product behavior before relying on a registry or interface detail. [SAP's Generative AI Hub journey](https://learning.sap.com/learning-journeys/solving-business-problems-using-sap-s-generative-ai-hub)

## Model choice and solution iteration

Do not choose a model from a name alone. State required output, languages, context size, latency target, cost envelope, data-handling constraints, and supported access path. Then test each available candidate against the same examples and acceptance rubric. Record the model/version and configuration with the results; model names and availability can change.

The SAP AI Core manual distinguishes Free, Standard, and Extended service plans and identifies the Extended plan for Generative AI Hub access in the manual's dated product state. Treat this as a dated planning clue, not a current purchase recommendation; confirm service-plan and regional access directly with SAP. [SAP AI Core manual](https://help.sap.com/doc/c31b38b32a5d4e07a4488cb0f8bb55d9/CLOUD/en-US/f17fa8568d0448c685f2a0301061a6ee.pdf#page=60)

For a fictional invoice-question assistant, compare candidates on correct extraction, unsupported-answer rate, response time, and estimated usage cost. A higher-quality answer on one example is not enough: include ambiguous and out-of-scope cases, then decide whether the model meets the task's acceptance criteria.

## Practice exercise: from use case to prompt test

Choose a fictional business task that uses public or invented data. Write a one-page design with the user goal, trusted source, system boundary, model-selection constraints, prompt roles, variable fields, expected output, failure cases, and evaluation rubric. Make a table with at least five test cases and expected results. Do not connect a live system or execute an action.

## Knowledge checks

1. Why separate application instructions, user input, and source text?
2. What should happen when supplied context does not support an answer?
3. Which test cases can reveal a prompt boundary failure?
4. Why should model candidates be compared with the same inputs and acceptance criteria?
5. What does a prompt template need to document about its variables?
6. Does the cited service-plan statement prove current access in every region and tenant?

## Answers and readiness

1. Separation makes the intended policy, request, and evidence easier to review and test independently.
2. The response should identify the evidence gap or route the request for review rather than inventing support.
3. Missing, conflicting, malformed, unusually long, and instruction-like untrusted input are useful cases.
4. A common test set makes quality, latency, cost, and failure behavior comparable.
5. Meaning, type, acceptable values or size, and fallback behavior.
6. No. It is a dated manual statement; current plan, region, and tenant availability must be verified.

- [ ] I can identify the published interface topic that this guide does not substantively cover and state what first-party evidence would close the gap.
- [ ] I can separate roles, variables, and trusted source material in a prompt design.
- [ ] I can propose security tests and state expected safe behavior.
- [ ] I can compare models with a shared evaluation set and recorded constraints.
- [ ] I can identify access and model details that need a current SAP check.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [System role](#roles-and-prompt-structure) | Application-level instructions and boundaries kept separate from a request. |
| [User role](#roles-and-prompt-structure) | The current question or task supplied by a user. |
| [Assistant role](#roles-and-prompt-structure) | The response returned by the model and evaluated against requirements. |
| [Prompt template](#templates-and-repeatable-development) | A reusable prompt structure with explicit variable fields. |
| [Prompt Registry](#templates-and-repeatable-development) | A Prompt Registry topic named in SAP's public learning journey. |
| [Grounding](#securing-and-hardening-prompts) | Supplying relevant source context so an answer can be checked against evidence. |
| [Untrusted input](#securing-and-hardening-prompts) | User or retrieved text that may contain irrelevant or adversarial instructions. |
| [Acceptance criteria](#model-choice-and-solution-iteration) | Observable conditions a response must meet to be suitable for the task. |
| [Model comparison](#model-choice-and-solution-iteration) | Testing available model candidates with the same inputs and rubric. |
| [Service plan](#model-choice-and-solution-iteration) | An access or capability tier whose current terms must be confirmed with SAP. |

## Places to learn

This is a curated starting point, not a complete list of preparation resources. Provider resources below support preparation but do not establish undisclosed exam tasks.

- [Solving Business Problems using SAP's Generative AI Hub](https://learning.sap.com/learning-journeys/solving-business-problems-using-sap-s-generative-ai-hub) — credential-recommended journey (**about 10–15 minutes** to inspect public map; journey runtime not surfaced).
- [Discovering SAP's Generative AI Hub](https://learning.sap.com/courses/discovering-sap-s-generative-ai-hub) — **1 hour 20 minutes** / 2 units; beginner foundation for hub architecture, AI Core, prompting, orchestration and governance.
- [Solve your Business Problems Using Prompts and LLMs in SAP Generative AI Hub](https://learning.sap.com/courses/solve-your-business-problems-using-prompts-and-llms-in-sap-generative-ai-hub) — **3 hours 5 minutes** / 4 units. AIG00/Discovering SAP's Generative AI Hub is a course prerequisite, not an exam prerequisite.
- [Using Advanced AI Techniques with SAP's Generative AI Hub](https://learning.sap.com/courses/using-advance-ai-techniques-with-sap-s-generative-ai-hub) — **40 minutes** / 1 unit; a focused supplement on grounding, embeddings and RAG. The preceding prompts/LLMs course is a course prerequisite.
- Optional adjacent reading: [Building an Intelligent Enterprise with SAP Business AI](https://www.oreilly.com/library/view/building-an-intelligent/9798868819803/) — Apress, February 2026, **233 pages / 5 hours 32 minutes**; intermediate to advanced. Its contents include SAP Business AI Foundation, AI Core, AI Launchpad, Generative AI Hub and orchestration. It is relevant background, not an exam course or objective map; O'Reilly membership may be required for full access. Verify current service names.
