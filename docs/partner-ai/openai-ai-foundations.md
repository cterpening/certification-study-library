---
title: OpenAI AI Foundations certification reference and learning map
description: A provisional, partner-oriented OpenAI learning map based on public first-party documentation, not an inferred exam blueprint.
---

# OpenAI AI Foundations certification reference and learning map

> **Independent AI-assisted reference** · Public sources checked. **VERIFY CURRENT** access, fees and timing with the issuer. Official terms take precedence.

🟠 **Restricted access** · December 20, 2026

The [OpenAI Certified app](https://help.openai.com/en/articles/20001151-openai-certified-app) requires OpenAI to invite an eligible Enterprise or Edu workspace. A workspace administrator must enable the app before you can connect it. Ask which credentials your invitation covers. The [launch announcement](https://openai.com/index/openai-certificate-courses/) describes AI Foundations. Public registration and an assessment blueprint remain unverified.

For public options, compare [Academy pathways](openai-academy.md) and [ChatGPT Foundations for Teachers](openai-teachers.md). The [Applied AI Foundations pilot](openai-applied-ai-foundations-pilot.md) has separate evidence. This access check leaves the September technical review unchanged.

This page gives partner learners something useful now without presenting an
independent curriculum as official assessment scope. Its learning map uses
current first-party OpenAI documentation. If your employer, school, or partner
organization gives you authorized course objectives, use those objectives as
the source of truth and treat this page as preparation and technical context.

## Public certification contract

| Contract element | Public status on December 20, 2026 | How to use it |
|---|---|---|
| AI Foundations certification | Announced and in limited rollout | OpenAI says completion can earn a job-ready-skills certification and contribute toward a broader OpenAI Certification. |
| Current access | Invite-only for eligible ChatGPT Enterprise and Edu workspaces | Contact the OpenAI account representative; a workspace admin must enable OpenAI Certified before an eligible learner connects it. |
| Delivery and credential services | OpenAI Certified in ChatGPT, powered by Coursera; eligible credentials distributed through Credly | A Coursera account is required for the certification experience and a Credly account is required to receive the credential. |
| Stable exam or assessment code | Not found | OPENAI-AI-FOUNDATIONS is a library lookup key only. Use the issuer’s title on résumés. |
| Published objective list and weights | Not found | The learning areas below are editorial, not official domains. |
| Candidate profile or prerequisites | Broad workforce skills are described; no stable formal candidate profile was found | Authorized program instructions override this page. |
| Assessment mechanics | The app supports assessments and OpenAI's help page refers to a final assessment, but no AI Foundations-specific public format or scoring contract was found | Do not infer item types, question count, score, or retake policy from general app examples. |
| Duration, price, languages, score, retakes | Not found in a stable AI Foundations certification contract | Verify in the authorized experience. |
| Public practice assessment | Not found | Use the evidence checks below as formative practice only. |
| Expiration or renewal rules | Not found | Do not claim that the certificate expires or remains permanent. |

**Promotion rule:** convert this reference into a regular certification guide
only after OpenAI publishes a durable assessment page with public scope or
objectives and enough assessment/lifecycle information to monitor. Keep the old
dated reference in history so readers can see what changed.

## Two similarly named offerings

Do not confuse the limited-access certification with the public OpenAI Academy
course. Both use **AI Foundations**, but the evidence they issue is different.

| Offering | Access and delivery | Evidence | What is public |
|---|---|---|---|
| **AI Foundations / OpenAI Certified delivery route** | Invite-only for eligible ChatGPT Enterprise and Edu workspaces; delivered through the Coursera-powered OpenAI Certified app in ChatGPT | Eligible learners may receive an OpenAI-issued credential through Coursera and Credly | Program purpose and access path are public; a detailed objective and scoring contract is not. |
| **OpenAI Academy — AI Foundations** | Free with a ChatGPT account; hosted through Gradual | Course badge through Accredible after completion and a passing assessment | A 60–75 minute course; part of the Foundations pathway. This is not an OpenAI Certification. |

Use the credential label actually earned: an **Academy course badge** or a
**pathway completion certificate**.

## Academy catalog — December 20, 2026

The [official course catalog and credential rules](https://help.openai.com/en/articles/20001270-openai-academy-courses)
separate these learning routes:

| Route | Courses |
|---|---|
| Foundations | AI Foundations; Applied AI Foundations; Agents and Workflows |
| Codex | Get Started with Codex; Extend Codex Workflows; Scale Codex Across Governed Teams and Systems |
| API | Scope AI Solutions; Evaluate AI Applications; Design and Build Agentic Systems; Build with Retrieval-Augmented Generation; Optimize AI Application Performance |
| Standalone | AI Leadership; AI for Educators; AI for College Students |

Codex and API routes are useful additions for builders. The independent technical
map below remains editorial preparation, not an official certification blueprint.

## Who this learning map is for

The map supports a partner audience that needs to explain, demonstrate, govern,
or implement OpenAI capabilities. It intentionally spans three viewpoints:

- a business practitioner who uses ChatGPT and must judge outputs responsibly;
- a solution practitioner who maps a customer outcome to models, data, tools,
  evaluation, and controls; and
- a developer who can implement a small, testable Responses API workflow.

An introductory certificate may assess less technical depth. The extra depth is
useful partner context, not a claim about exam difficulty. Start with the first
four areas and add the developer and production areas when they match your role.

> **About related items:** A **Related item** is useful context that clarifies a
> decision or connects the topic to real delivery, but has not been verified as
> certification scope. Related items are included to deepen understanding, not
> to predict questions.

## Choose a public learning depth

These are planning routes, not predicted exam-preparation requirements:

| Route | Suggested work | Planning estimate |
|---|---|---:|
| **Core AI user** | Complete the three Foundations pathway courses, practice one recurring work task, and review areas 1, 2, 5, and 6 below. | 5–8 hr |
| **Partner practitioner** | Complete the core route, all seven learning areas, scenarios A and C, and evidence activities 1, 2, and 7. | 12–20 hr |
| **Builder or solution practitioner** | Complete the full map, selected API documentation, all scenarios, and evidence activities 3–8 in a small working solution. | 24–40 hr |

If you have the invite-only certification, reconcile this route against the
authorized course and assessment instructions. Do not assume the most technical
route represents official AI Foundations scope.

## Independent learning map

### 1. Generative AI and responsible use

Be able to explain that a language model generates outputs from patterns in its
inputs and learned representation; it is not a database of guaranteed facts or
an accountable decision maker. Distinguish useful fluency from factuality. A
good workflow gives the model relevant context, asks for an inspectable result,
and lets a person or deterministic system own consequential decisions.

Know the practical risk categories: inaccurate or unsupported content, harmful
content, bias, privacy leakage, prompt injection, excessive agency, insecure
tool use, and overreliance. Controls should follow the data and action path:
minimize inputs, authorize access, constrain tools, validate structured results,
moderate when appropriate, require approval for consequential actions, log
evidence, and test misuse cases. OpenAI's public safety guidance recommends
moderation, adversarial testing, human review in high-stakes uses, constrained
inputs/outputs, and mechanisms for users to report problems.

**Related item — risk versus capability:** blocking every open-ended response
can destroy the value of an assistant, while unrestricted tools can create
unacceptable impact. Design controls from the task's consequence, data
sensitivity, reversibility, and user population rather than from a generic
"AI-safe" label.

### 2. Effective ChatGPT use and prompting

A useful prompt communicates the outcome, context, relevant source material,
constraints, audience, and success criteria. Treat prompting as iterative work:
inspect the answer, identify the failure, improve the instruction or evidence,
and rerun a representative task. Examples help when they encode a real pattern,
but many examples can also make a prompt brittle or expensive.

Separate instructions from untrusted content. A document, webpage, or retrieved
passage can contain text that looks like an instruction; it must not silently
override the application's rules. Ask for citations or evidence when claims
need grounding, then check whether the cited material actually supports the
claim. A confident answer is not verification.

In ChatGPT, understand the difference between a conversation instruction,
uploaded or connected source material, and the model's generated response.
Product features and names change frequently, so learn the purpose of the
capability rather than memorizing a transient menu location.

**Related item — prompt versus product control:** a prompt expresses desired
behavior. Authentication, authorization, retention, allowed tools, schemas,
approvals, and monitoring are application or platform controls. Do not ask a
prompt to enforce a security boundary that the surrounding system can enforce.

### 3. Models, inputs, outputs, and the Responses API

Choose a model through measured requirements: supported modalities and tools,
quality on representative cases, latency, throughput, context needs, cost, and
deployment constraints. A newer or larger model is not automatically the best
production choice. Pin or record versions when reproducibility matters and
rerun evaluations before migrations.

For new API applications, understand the Responses API request-and-result
shape. Instructions influence the response; input can contain text, images, or
files when supported; output is a sequence of typed items, not necessarily one
plain assistant string. Use the SDK's output helper only when a text-only result
is truly expected. Understand conversation state versus explicitly resending
context, and decide whether response storage is acceptable for the workload.

Use Structured Outputs when downstream software needs a schema. A valid JSON
string is weaker than a schema-conforming business result, and schema validity
still does not prove that field values are factually correct. Validate values,
permissions, and business invariants in application code.

**Related item — reliability layers:** transport success, schema validity,
semantic correctness, authorization, and business acceptance are separate
checks. A `200` response with valid JSON can still be wrong or unsafe.

### 4. Grounding, retrieval, and tool use

Grounding supplies relevant evidence at run time. File search can retrieve from
managed vector stores; web search can obtain current public information; custom
function tools connect the model to an application's controlled capabilities.
Retrieval should respect identity and source permissions, return enough
provenance for verification, and be evaluated for both retrieval quality and
answer quality.

Function calling is a loop, not magic execution: define a tool and schema, let
the model request it, validate and authorize the arguments, execute trusted
application code, return the result, and let the model produce or request the
next output. Use strict schemas where supported. Keep tool descriptions clear,
limit the tools available for each step, treat tool output as untrusted input,
and make side effects idempotent or explicitly approved.

Know when not to use a tool. If the answer is already in supplied context, a
network call adds cost and failure modes. If an action is irreversible or
high-impact, require policy checks and human confirmation outside the model.

**Related item — retrieval is not training:** adding files to retrieval changes
the context available to a request; it does not retrain the base model. Model
customization, retrieval, prompt changes, and deterministic application logic
solve different problems.

### 5. Agents and workflow design

An agent combines a model with instructions, tools, state, and a run loop to
pursue an outcome. Start with the smallest workflow that works. A deterministic
sequence is easier to reason about than open-ended autonomy; add model-directed
routing only when the task genuinely requires it.

Define the agent's authority: what it may read, what it may propose, what it may
change, and what needs approval. Bound iterations, time, cost, and tool calls.
Preserve traceable inputs, tool requests, results, handoffs, and final outputs.
Guardrails can check inputs or outputs, but they do not replace authorization or
secure tool implementation.

Multi-agent designs are justified when roles need different context, tools, or
independent work. They add handoff ambiguity, duplicated work, latency, and
observability needs. Prefer a single agent or deterministic orchestration until
evaluation evidence shows a benefit.

**Related item — human in the loop:** human approval is a designed state in the
workflow, not a vague instruction to "be careful." Specify what evidence the
reviewer sees, what choices they can make, what expires, and how rejection or
timeout is handled.

### 6. Evaluation and improvement

Define success before optimizing. Build a dataset of representative normal,
edge, and adversarial cases; retain expected qualities or reference outputs;
and use graders appropriate to the task. Exact match can test a fixed code,
schema checks can test structure, rubric or model graders can help with nuanced
quality, and human review remains important for consequential or subjective
outcomes.

Evaluate the complete workflow, not only the final prose. For a grounded agent,
inspect retrieval relevance, citations, tool selection, tool arguments,
handoffs, approvals, latency, token usage, and final correctness. Track false
acceptance as well as false rejection. Re-run the same regression set after
model, prompt, tool, policy, or knowledge changes.

The public agent-evaluation guidance distinguishes reproducible evaluation from
manual inspection and supports trace-based grading. Partners should be able to
explain not just that a demo worked, but what evidence shows it will keep
working across representative customer cases.

**Related item — production feedback:** user ratings are signals, not ground
truth. Segment feedback, investigate failures, protect privacy, and turn useful
cases into reviewed regression tests.

### 7. Security, data, and production operations

Protect API keys and service credentials on the server; never embed them in
client code or public repositories. Separate projects and service identities by
environment or workload, grant least privilege, rotate credentials, and monitor
usage. Apply rate, spend, timeout, retry, and concurrency controls. Retries need
backoff and must not repeat unsafe side effects.

Read the current data-control documentation for the exact endpoint, feature,
account type, region, and retention requirement. Do not generalize one feature's
data behavior to all OpenAI products. Minimize sensitive data, define legal and
organizational approval, and document subprocessors or residency requirements
where they matter.

Production readiness includes observable request identifiers and traces,
versioned prompts/configuration, tested fallbacks, error classification,
capacity and cost monitoring, incident ownership, and a rollback plan. Current
model aliases, quotas, pricing, limits, and feature maturity are volatile facts;
verify them at implementation time rather than memorizing this page.

**Related item — shared responsibility:** OpenAI secures and operates its
services; the customer and partner remain responsible for application identity,
data selection, tool authorization, business logic, user experience, monitoring,
and appropriate use.

## Integrated partner scenarios

### Scenario A: grounded support assistant

A customer wants an assistant over approved product manuals. Define authorized
sources and document owners, ingest only current material, preserve citations,
and create evaluation cases for correct answers, missing answers, conflicting
versions, and prompt injection inside documents. The assistant may draft an
answer but must not change an entitlement or issue a refund. Measure retrieval,
support accuracy, abstention, citation support, latency, and escalations.

### Scenario B: controlled order-change agent

The agent can retrieve an order and propose a change. Use separate read and
write tools, authorize both against the signed-in user, validate schemas and
business limits, show the proposed side effect, require confirmation, attach an
idempotency key, log the result, and handle partial failure. A natural-language
promise that the agent will ask first is not the approval control.

### Scenario C: partner discovery workshop

Turn "we need an AI chatbot" into an evidence plan. Identify users, outcome,
source data, actions, risk, integration, latency, volume, quality threshold,
operating owner, and economics. Build a thin vertical slice and an evaluation
set before committing to a large architecture. Present measured gaps and a
controlled next stage instead of treating an impressive conversation as proof.

## Hands-on evidence plan

Complete the activities that match your role. A partner learner should retain
the artifact and be able to explain its tradeoffs.

1. **Prompt comparison (45–75 minutes):** run five representative tasks with a
   baseline and improved prompt. Record the success criteria and failure types.
2. **Grounded answer (60–120 minutes):** use an approved small document set,
   require citations, and test relevant, irrelevant, missing, and malicious
   passages.
3. **Structured result (45–90 minutes):** return a schema-conforming business
   object; separately test schema validation and business-rule validation.
4. **Read-only function tool (60–120 minutes):** implement and validate a tool
   call, including malformed and unauthorized arguments.
5. **Approved side effect (90–180 minutes):** add explicit confirmation,
   idempotency, audit evidence, rejection, timeout, and retry behavior.
6. **Agent trace review (60–120 minutes):** inspect a successful and failed run,
   identifying state, tool choices, results, and the earliest bad decision.
7. **Evaluation set (90–180 minutes):** create at least 20 normal, edge, and
   adversarial cases and report pass rate by failure category.
8. **Production review (60–120 minutes):** create a one-page threat, data,
   capacity, cost, monitoring, incident, and rollback checklist.

## Readiness checks

You should be able to answer these without relying on product-menu memory:

1. Why can a fluent answer still be wrong?
2. Which facts should be grounded or independently verified?
3. What makes a prompt clear without turning it into a security control?
4. How do model capability, quality, latency, cost, and data constraints affect selection?
5. Why is a Response made of typed output items rather than guaranteed plain text?
6. When should Structured Outputs be used, and what do they not validate?
7. How is retrieval different from model training or customization?
8. What is the complete function-calling loop?
9. Where are tool arguments authorized and validated?
10. How do you prevent duplicate side effects after a retry?
11. When is deterministic orchestration preferable to an agent?
12. What authority, iteration, time, and cost boundaries should an agent have?
13. What evidence must accompany a human approval?
14. Why can a multi-agent design reduce reliability?
15. What belongs in a representative evaluation set?
16. Which parts of a grounded tool-using workflow need separate evaluation?
17. Why are user ratings insufficient as a quality measure?
18. How should secrets and service identities be isolated?
19. Which data-control facts must be checked for the exact product and endpoint?
20. What observability and rollback evidence is needed before production?
21. Which responsibilities remain with the customer and implementation partner?
22. Which facts on this page are volatile and must be checked again?
23. What public evidence is still missing from the certification contract?
24. What event would justify promoting this page into a normal exam guide?

## Places to learn

This is **not a complete list**, and it is not meant to be consumed end to end.
Pick the format and depth that fit your role, then use hands-on evidence and
evaluation results to close the gaps. Times are planning estimates for selected
reading and practice, not vendor promises.

| Resource | Access | Estimated time |
|---|---|---:|
| [OpenAI certificate-course announcement](https://openai.com/index/openai-certificate-courses/) | Public; program-level context | 10–20 min |
| [OpenAI Certified app and access requirements](https://help.openai.com/en/articles/20001151-openai-certified-app) | Public help page; certification experience is invite-only for eligible Enterprise/Edu workspaces | 15–30 min |
| [OpenAI Academy course and certificate distinction](https://help.openai.com/en/articles/20001270-openai-academy-courses) | Public | 10–20 min |
| [OpenAI Academy — AI Foundations](https://academy.openai.com/public/courses/ai-foundations-juzjs) | Free; ChatGPT sign-in required; course badge requires completion and a passing assessment | 60–75 min |
| [OpenAI Academy — Applied AI Foundations](https://academy.openai.com/public/courses/applied-ai-foundations-hgk7r) | Free; ChatGPT sign-in required | 75–90 min |
| [OpenAI Academy — Agents and Workflows](https://academy.openai.com/public/courses/agents-and-workflows-bieml) | Free; ChatGPT sign-in required | 75–90 min |
| [ChatGPT prompting](https://learn.chatgpt.com/docs/prompting) | Public | 30–60 min plus practice |
| [OpenAI developer quickstart](https://developers.openai.com/api/docs/quickstart) | Public; API account/usage may be needed for labs | 45–90 min |
| [Text generation and Responses API](https://developers.openai.com/api/docs/guides/text) | Public | 45–90 min |
| [Structured model outputs](https://developers.openai.com/api/docs/guides/structured-outputs) | Public | 60–120 min plus lab |
| [Function calling](https://developers.openai.com/api/docs/guides/function-calling) | Public | 90–180 min plus lab |
| [File search](https://developers.openai.com/api/docs/guides/tools-file-search) | Public | 60–120 min plus lab |
| [Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals) | Public | 60–120 min plus dataset work |
| [Safety best practices](https://developers.openai.com/api/docs/guides/safety-best-practices) | Public | 30–60 min plus threat review |
| [Data controls in the OpenAI platform](https://developers.openai.com/api/docs/guides/your-data) | Public | 45–90 min; verify current workload details |
| OpenAI Certified learning assigned by an eligible employer or school | Invite-only; Enterprise/Edu workspace, admin enablement, Coursera, and Credly requirements apply | Verify the assigned course and assessment schedule in the authorized experience |

## Maintenance triggers

Check this page weekly for the following changes:

- a public AI Foundations credential or assessment page;
- a stable objective list, candidate profile, or assessment guide;
- broader OpenAI Certified availability or a change to the Enterprise/Edu invite model;
- AI Foundations-specific duration, scoring, language, price, retake, expiration, or renewal details;
- any change in the boundary between Academy completion certificates and OpenAI Certifications;
- a public practice assessment or official preparation path;
- renamed or deprecated core APIs and agent/evaluation guidance; and
- data-control, safety, or production guidance that changes the learning map.

The inventory tracks this credential with a library key. Keep it outside
`config/exams.json` until an official assessment contract supports a full guide.

## Independent practice

These exercises use fictional data. The issuer has not supplied a public objective map we could verify. These are learning suggestions only.

### Generative AI and responsible use

An AI-generated summary is a draft whose claims need verification against source material. Use synthetic examples and retain review responsibility for consequential decisions.

Compare every named decision with a mock meeting record. A summary invents a staff member’s approval. What should happen?

**Check your answer** — Remove unsupported approvals and request confirmation from the decision owner before use. [Supporting material](https://developers.openai.com/api/docs/guides/safety-best-practices)

### Effective prompting

A reusable request specifies audience, purpose, supporting material and handling of omissions. Define what to preserve when simplifying a technical memo.

Compare two versions against a list of mandatory facts. An exception disappears from the simplified version. How should the prompt change?

**Check your answer** — Require an explicit exceptions field and grade each required fact independently of readability. [Supporting material](https://developers.openai.com/api/docs/guides/text)

### Model inputs and structured responses

A structured response can constrain data shape without establishing factual accuracy. Define required fields and separate missing evidence from negative findings.

Match each proposed department to an approved directory entry. A response passes format checks but assigns the wrong department. What is missing?

**Check your answer** — Verify the relationship against authoritative data before accepting it. Schema compliance alone cannot establish ownership. [Supporting material](https://developers.openai.com/api/docs/guides/structured-outputs)

### Grounding and retrieval

Retrieval supplies candidate evidence from a selected collection. Relevance and authority still require review. Require a source reference and an effective date for each policy answer.

Compare the publication and effective dates for an invented leave rule. Two versions of a handbook are retrieved. Which determines the answer?

**Check your answer** — Use the version governing the requested date and escalate if applicability remains unclear. [Supporting material](https://developers.openai.com/api/docs/guides/tools-file-search)

### Agent workflow boundaries

A tool request proposes an operation. The application determines whether to run it and what result to return. Keep read and write operations separate and require confirmation for significant changes.

Trace a proposed call, its execution result and the final message. A tool call is shown but the requested update never appears. What is the distinction?

**Check your answer** — A proposed call is not a receipt. Confirm execution and report only verified changes. [Supporting material](https://developers.openai.com/api/docs/guides/function-calling)

### Evaluation and improvement

A repeatable evaluation separates expected behavior from observed results across representative cases. Hold back examples for checking revisions and report errors by category.

Compare labels on familiar and unseen examples using one rubric. Training examples improve but new requests still fail. What changed?

**Check your answer** — The change may fit familiar examples too narrowly. Expand coverage and retain independent checks for regressions. [Supporting material](https://developers.openai.com/api/docs/guides/agent-evals)

### Data and operational controls

Data handling depends on the selected product, account configuration, features and workflow. Document where inputs, outputs and diagnostics travel before using sensitive information.

Create a data-flow diagram containing an application log and a model endpoint. A team assumes a setting in one product applies to another. How should it proceed?

**Check your answer** — Verify each destination separately with its responsible administrator and the applicable documentation. Minimize input until handling is understood. [Supporting material](https://developers.openai.com/api/docs/guides/your-data)

### Suggested reading

- [OpenAI Academy AI Foundations](https://academy.openai.com/public/courses/ai-foundations-juzjs) — Extract owners and due dates from a fictional meeting. Mark every missing detail for clarification. Free Academy course with ChatGPT sign-in. 60–75 minutes (Academy estimate). Academy badges and pathway certificates are distinct from OpenAI Certified access and the Applied pilot credential.

- [OpenAI Academy Applied AI Foundations](https://academy.openai.com/public/courses/applied-ai-foundations-hgk7r) — Create a small set of fictional requests with known labels. Compare assisted routing against the manual labels and analyze errors. Free Academy course with ChatGPT sign-in. 75–90 minutes (Academy estimate). Academy badges and pathway certificates are distinct from OpenAI Certified access and the Applied pilot credential.

- [OpenAI prompting guide](https://learn.chatgpt.com/docs/prompting) — Revise a vague task to specify audience, context and output structure. Compare both responses against a short source paragraph. Public first-party reading. No live calls needed for this exercise. About 20–30 minutes for reading and a paper exercise (library estimate). General skill practice. Confirm current interface availability.
