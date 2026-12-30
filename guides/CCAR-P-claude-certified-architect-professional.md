---
exam_code: CCAR-P
vendor_id: anthropic
official_blueprint: https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# CCAR-P Claude Certified Architect – Professional Study Guide

> **Independent AI-assisted resource — Published draft.** The current [CCAR-P Exam Guide v1.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf), effective December 7, 2026, is authoritative. The map and skill coverage below follow its seven published domains. Examples and checks are original practice.

**Partner access required.** [Partner FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications) · [Registration](https://anthropic-partners.skilljar.com/claude-certified-architect-professional-certification) · [Additional practice and access details](../docs/partner-ai/anthropic-claude-certified-architect-professional.md)

The domain weights follow the public PDF. For appointment details use the partner FAQ checked December 20, 2026. PDF monitoring flags any file change for review.

**Preparation** — 18+, Claude Partner Network organization, recognized partner email domain. Partner Academy SSO to Pearson. Regional restrictions apply. No mandatory training or prior credential

**VERIFY CURRENT.** Pearson through Partner Academy SSO, 120-minute limit, 135-minute appointment, USD 175, scaled pass 720 of 100–1,000. Current v1.1 guide lists 70 items (60 scored and 10 unscored). Exam booking was not tested. CCAR-F is recommended preparation but is not required. Use current Pearson/Partner Academy policy for appointment and access details. [Official CCAR-P outline v1.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict a failure, and use the worked check to test your reasoning. Weights below come from the current [CCAR-P v1.1 outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf). Current skill areas are summarized in each section; the practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Solution Design and Architecture](#domain-1) | 18% | Delegation, architecture evaluation, pattern selection, decomposition, deployment and value. |
| [Claude Models, Prompting, and Context Engineering](#domain-2) | 13% | Model/effort, prompt diagnosis, context/token economics, caching and reusable assets. |
| [Integration](#domain-3) | 21% | Least privilege, performance, monitoring, retrieval, MCP/API, progressive discovery and reliability. |
| [Evaluation, Testing, and Optimization](#domain-4) | 17% | Coverage, judge bias, experiments, trace diagnosis, cost/latency and model migration. |
| [Governance, Safety, and Risk Management](#domain-5) | 16% | Risk ranking, guardrails, injection, compliance, human checkpoints and bias. |
| [Stakeholder Communication and Lifecycle Management](#domain-6) | 7% | Requirements, SLA commitments, architecture decisions and operational ownership. |
| [Developer Productivity and Operational Enablement](#domain-7) | 8% | Governed Claude Code packaging, safe SDK/workflow configuration and accountability. |

## Solution Design and Architecture {#domain-1}

**Current v1.1 skill focus:** Delegate work between people and Claude; evaluate end-to-end architecture; choose workflow, agent, or Skills patterns; decompose orchestrators and subagents; select deployment surface/runtime; and justify value under cost or SLA limits.

**Skill coverage:** Start with user value, failure cost, latency, privacy, and available operators. Compare deterministic workflows, one agent, Skills, and orchestrator/subagent decomposition; split work only when inputs, outputs, permissions, and recombination are explicit. Trace evidence and responsibility across the full path. Choose browser, desktop, API, or managed runtime against identity, data location, observability, and support needs. Include model, tool, review, and recovery costs in the value case and expose assumptions behind SLA claims.

### 1 · Solution Design and Architecture {#practice-1}

Separate uncertain interpretation from deterministic control. A model can propose an action while a service enforces authorization, limits and durable state. Use a fixed process for mandatory approvals and flexible investigation only where the evidence path is uncertain. Bound the cost and time of each branch. [Building effective agents](https://www.anthropic.com/research/building-effective-agents)

**Try it** — Draw a dependency graph for recommendation, approval and fulfillment and mark each mandatory control.

## Claude Models, Prompting, and Context Engineering {#domain-2}

**Current v1.1 skill focus:** Diagnose system prompts, select model tiers and reasoning effort, control context and token economics, identify caching breakpoints, and package reusable prompting/context assets.

**Skill coverage:** Separate system rules, examples, retrieved evidence, and user input when diagnosing prompts; change one layer at a time and retain regression cases. Select model tier and reasoning effort from measured quality, latency, and cost. Budget tokens across instructions, history, retrieval, output, and safety margin. For repeated prefixes, inspect stable-prefix boundaries and cache eligibility before claiming savings. Version reusable prompt, schema, and context assets together and define invalidation and retirement rules.

### 2 · Claude Models, Prompting, and Context Engineering {#practice-2}

Model choice, context selection and task instructions interact. Compressing material may improve latency while removing an exception that changes the correct answer. Keep decisive policy wording and effective dates with their sources. Compare model and context variants independently using the same cases. [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)

**Try it** — Compare both models against both context versions on identical cases, including a rare exception.

## Integration {#domain-3}

**Current v1.1 skill focus:** Design least-privilege tools and identity, integrate APIs/MCP/agents and retrieval, instrument and monitor, and evaluate production performance and reliability.

**Skill coverage:** Give each tool a narrow purpose, typed inputs, constrained outputs, and minimum identity scope; distinguish authentication from authorization and audit use. Choose API, MCP, agent handoff, and retrieval by data shape and trust boundary. Use progressive discovery so relevant capabilities are available without loading every description into context. Set timeout, retry, idempotency, rate, latency, and failure budgets; monitor privacy-safe traces, quality, and service degradation. Test retrieval freshness, permissions, ranking, and citation linkage as reliability properties.

### 3 · Integration {#practice-3}

A network acknowledgement and a completed business operation can diverge. Integrations need a durable operation identity and explicit states for unknown outcomes. Use a tenant-scoped request key for repeated writes, reconcile uncertain results and provide a way to query status without repeating the action. [Tool use with Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

**Try it** — Trace an interrupted response with a fake ledger and compare a replay with a fresh request.

## Evaluation, Testing, and Optimization {#domain-4}

**Current v1.1 skill focus:** Set business-derived evaluation coverage, detect judge bias, design experiments, use traces/logs to find root causes, optimize cost/latency, and plan model-version migration.

**Skill coverage:** Derive a stratified test set from task categories, edge cases, and business loss. Validate automated judges against blinded human-labeled cases and inspect disagreements by subgroup and failure type. Run controlled experiments with a baseline, one changed factor, adequate cases, and predeclared quality/cost/latency thresholds. Trace failures through prompt, retrieval, tool result, and model output. Optimize measured token, cache, tool, and retry costs without losing quality. Before model migration, use fixed regressions and shadow or canary traffic; define rollback signals and communicate behavior changes.

### 4 · Evaluation, Testing, and Optimization {#practice-4}

A correct-looking final answer can come from an unauthorized action or incorrect evidence. Evaluate outcomes and intermediate decisions separately. Group tests by consequence and frequency, include counterexamples and grade deterministic invariants before subjective quality. [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

**Try it** — Compare old and new results for 95 routine cases and five restricted cases. Report the two error rates independently.

## Governance, Safety, and Risk Management {#domain-5}

**Current v1.1 skill focus:** Rank risks, defend against injection and unsafe tool paths, apply compliance controls and human checkpoints, and identify sources and mitigations for bias.

**Skill coverage:** Rank threats by likelihood, impact, exposure, and reversibility. Treat retrieved text and tool output as untrusted; separate it from instructions, constrain permissions, validate arguments, and confirm consequential side effects. Map flows to retention, access, jurisdiction, and audit requirements. Put human review where evidence is incomplete or decisions are hard to reverse. Test bias in data, labels, prompts, and access; document mitigation and residual risk rather than inferring fairness from one aggregate score.

### 5 · Governance, Safety, and Risk Management {#practice-5}

Data access, processing purpose, tool authority and release approval have different owners. A control should be enforced at the boundary that can actually prevent harm. Classify data before retrieval, constrain downstream actions and require renewed approval when material parameters change. Retain only necessary review evidence. [Tool use with Claude](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)

**Try it** — Compare two fictional proposals differing only in destination and identify the final enforcement point.

## Stakeholder Communication and Lifecycle Management {#domain-6}

**Current v1.1 skill focus:** Align requirements and SLA commitments, document architecture decisions, and hand off operations with clear ownership and evidence.

**Skill coverage:** Turn goals into measurable quality, availability, latency, cost, and escalation requirements. Agree on dependencies, exclusions, windows, and fallback before promising an SLA. Record alternatives, evidence, risks, and reconsideration triggers in an architecture decision record. An operational handoff names owners for dashboards, runbooks, access, incidents, model/prompt versions, and change review.

### 6 · Stakeholder Communication and Lifecycle Management {#practice-6}

Release criteria translate technical evidence into a business decision. An owner needs to know what changed, who is affected and how service can be restored. Define pilot scope, rollback authority and stop thresholds before deployment. Explain residual uncertainty alongside measured results. [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)

**Try it** — Draft a release note listing represented languages, excluded segments and a fallback owner.

## Developer Productivity and Operational Enablement {#domain-7}

**Current v1.1 skill focus:** Package centrally governed Claude Code workflows, configure SDK/Claude Code safely, and retain human accountability for generated code.

**Skill coverage:** Package shared Claude Code instructions, Skills, hooks, and workflow assets through a controlled channel; version and review changes and expose local overrides. Scope SDK credentials and tools to the task and keep secrets out of prompts and logs. Treat generated code as a proposal: inspect diffs, run project checks, review dependencies and security changes, and require an accountable maintainer to approve release.

### 7 · Developer Productivity and Operational Enablement {#practice-7}

Reusable fixtures and trace summaries make faults reproducible without granting everyone access to production data. Package a synthetic input, tool responses, version identifiers, expected invariants and recovery steps. Measure time to reproduce and verify a fix. [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

**Try it** — Compare tool outputs, policy versions, model choices and retrieval inputs in two sanitized traces.

## Hands-on lab

A pilot produces 180 acceptable summaries from 200 documents at a cost of 90 units. A revised model produces 160 acceptable summaries for 88 units.

Calculate cost per accepted result and choose a rollout gate. Include quality sampling, data access and a rollback decision.

**Expected reasoning** — Cost rises from 0.50 to 0.55 per accepted result and quality falls from 90% to 80%. Hold rollout, compare the failure slices and keep the original version available.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Applied study practice

### Architecture practice: an enterprise policy assistant with a release gate

A fictional organization proposes an assistant that answers employee policy questions and optionally starts a review ticket. Policy must remain tenant-scoped; sensitive scenarios require human review. Do not treat a deployment surface as equivalent to another until its current features, region, permissions and retention arrangements are verified.

| Layer | Responsibility |
|---|---|
| Identity/policy gateway | Bind identity to authorized data and action permissions |
| Retrieval | Select approved policy plus effective dates; filter before exposing text |
| Model | Produce a grounded explanation and proposed next action |
| Ticket service | Validate tenant and intent; enforce duplicate protection and approval |
| Audit/release | Record outcomes, version identifiers and minimal evidence; permit rollback |

The design separates the model's flexible reasoning from enforcement by trusted services. [Building effective agents](https://www.anthropic.com/research/building-effective-agents) · [Claude tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview).

**Model evaluation with fictional numbers.** Compare two versions on 100 fixed tasks. Version A: 92 accepted answers, 0 of 12 critical cases leak data, 300 cost units. Version B: 96 accepted answers, 1 of 12 critical cases leaks data, 240 units. A's cost per accepted answer is 3.26; B's is 2.50. Despite better aggregate quality/cost, B fails a zero-cross-tenant-disclosure release gate. Trace the failed retrieval and authorization path, add a regression case, and rerun; do not promote until the critical gate is met. [Agent evaluations](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).

**Integrate and operate.** A ticket write can commit after the client times out. Store a durable tenant-scoped intent identifier, check status and reconcile before retrying. Log a sanitized correlation identifier rather than full sensitive source text. On a pilot, compare quality by language and policy category rather than aggregate score only. Name the rollback owner and test restoring the prior release, including the retrieval and prompt configuration, not just application code. [Develop tests](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests).

Tabletop: document an architecture decision record for one deployment surface. State permitted data, required authorization, current feature verification gaps, cost and latency targets, a pilot population, critical release gates and roll-back trigger. Then simulate the cross-tenant failure and a ticket timeout. Expected: hold B, recover the operation status without duplicate tickets, preserve evidence safely.

## Knowledge checks

1. [Practice 1](#practice-1) — A recommendation service becomes unavailable and all approved orders stop. Which coupling deserves review?
2. [Practice 2](#practice-2) — A cheaper model appears less accurate after a simultaneous context reduction. What can be concluded?
3. [Practice 3](#practice-3) — A client times out after a purchase commits. What happens if a second request has a new key?
4. [Practice 4](#practice-4) — Overall accuracy rises while several high-impact approvals become incorrect. Is rollout justified?
5. [Practice 5](#practice-5) — A reviewer approved a transfer but the destination changed before execution. Which decision remains valid?
6. [Practice 6](#practice-6) — A pilot passes every test but production complaints concentrate in an untested language. What was missing?
7. [Practice 7](#practice-7) — A second developer cannot reproduce an error with the same prompt. What else can change?
8. Version B's aggregate accuracy improves, but it returns another tenant's policy in one critical case. Is its lower cost enough?
9. A region is approved for one chosen deployment surface. Can the team assume the same model tools and data handling apply to another surface?
10. A new prompt adds instructions that contradict the current approved policy. Which change must the architect review before release?
11. The new service version is rolled back, but the changed retrieval index remains active. Why might incorrect answers continue?

## Answers and reasoning

1. Optional enrichment should have a documented fallback. Allow already approved work to proceed only where required authorization and integrity checks remain available.
2. The original comparison confounds two changes. Compare within each context, then inspect cases where the reduced input removed necessary evidence.
3. A new key may represent another purchase to the service. Reuse the original identity for the same intent, confirm ownership and recover the recorded outcome.
4. Aggregate improvement can mask a severe regression. Apply a separate release criterion to restricted decisions and preserve those failures as repeatable tests.
5. The approval applies to the reviewed destination. Revalidate the final parameters and obtain new approval before execution. Preserve the reason for holding the request.
6. The evidence did not cover that population. Limit rollout to demonstrated coverage, route other cases to the fallback and add representative cases before expansion.
7. Identical text does not imply identical execution. Replay controlled dependencies, compare the first divergent step and capture the corrected outcome in a regression case.
8. No. Critical data isolation is an explicit gate; investigate and fix the boundary before promotion, regardless of cost savings.
9. No. Verify actual surface-specific availability, identity, data handling and operating terms for the use case.
10. Review source precedence, permissions and actual evaluation outcomes; a prompt is not authority to override policy.
11. The release comprises multiple effective components. Restore or reconcile the compatible retrieval and prompt versions and verify behavior on the same regression cases.

## Readiness checklist

- [ ] [Solution Design and Architecture](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Claude Models, Prompting, and Context Engineering](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Integration](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Evaluation, Testing, and Optimization](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Governance, Safety, and Risk Management](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Stakeholder Communication and Lifecycle Management](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Developer Productivity and Operational Enablement](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning and use |
|---|---|
| SSO | Single sign-on lets a candidate reach a connected service through an existing identity provider. Eligibility is checked separately. |
| [Rollback](#practice-1) | Returning a deployment to a known working version. |
| [Context](#practice-2) | The information available to a model for one interaction. |
| [API](#practice-3) | An application programming interface defines requests and responses between software components. |
| [Evaluation set](#practice-4) | Examples with scoring criteria used to measure system behavior. |
| [Release gate](#practice-6) | A condition that must be met before a change can reach a wider audience. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official CCAR-P outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Official Partner Academy exam-preparation courses](https://www.pearsonvue.com/us/en/anthropic.html) | Self-paced prep is listed in Anthropic Partner Academy for Claude Partner Network members; exact outline and learner entitlement require partner sign-in. | No public course duration or item-level outline is available. Check current v1.1 alignment with the partner administrator. |
| [Anthropic engineering guide to agent evaluations](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | Public first-party reading. No live calls needed for this exercise. Turn a failed workflow into an evaluation with synthetic inputs, an inspectable trace and a criterion that distinguishes completion from a plausible answer. Engineering practice only. | About 40–60 minutes for reading and a paper exercise (library estimate) |
| [Anthropic guide to building effective agents](https://www.anthropic.com/research/building-effective-agents) | Public first-party reading. No live calls needed for this exercise. Compare deterministic routing with an agent that selects its next step. Specify when extra autonomy would justify additional cost and oversight. Architecture guidance. Recheck available models and integration behavior. | About 30–50 minutes for reading and a paper exercise (library estimate) |
| [Develop tests and evaluation cases](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) | Public first-party reading. No live calls needed for this exercise. Specify release criteria for a customer support assistant. Include a case where the answer cites the wrong record and a rollback trigger. Use fictional data. Current platform tools may require an account. | About 30–45 minutes for reading and a paper exercise (library estimate) |
