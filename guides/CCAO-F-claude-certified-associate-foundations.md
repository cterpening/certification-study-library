---
exam_code: CCAO-F
vendor_id: anthropic
official_blueprint: https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# CCAO-F Claude Certified Associate – Foundations Study Guide

> **Independent AI-assisted resource — Published draft.** The current [CCAO-F Exam Guide v1.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf), effective December 7, 2026, is authoritative. The map and skill coverage below follow its six published domains. Examples and checks are original practice.

**Partner access required.** [Partner FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications) · [Registration](https://anthropic-partners.skilljar.com/claude-certified-associate-foundations-certification) · [Additional practice and access details](../docs/partner-ai/anthropic-claude-certified-associate-foundations.md)

The domain weights follow the public PDF. For appointment details use the partner FAQ checked December 20, 2026. PDF monitoring flags any file change for review.

**Preparation** — 18+, Claude Partner Network organization, recognized partner email domain. Partner Academy SSO to Pearson. Regional restrictions apply. No mandatory training or prior credential

**VERIFY CURRENT.** Pearson through Partner Academy SSO, 120-minute limit, 135-minute appointment, USD 99, scaled pass 720 of 100–1,000. Current v1.1 guide lists 70 items (60 scored and 10 unscored). Exam booking was not tested. Use the current Pearson/Partner Academy policy for scheduling and access. The credential does not count toward partner standing. [Official CCAO-F outline v1.1](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict a failure, and use the worked check to test your reasoning. The weights below come from the current [CCAO-F v1.1 outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf). The practice numbering is local to this guide; the troubleshooting exercise is supporting material, not a separate exam domain.

| Domain | Published weight | Topics |
|---|---|---|
| [Task Definition and Prompting](#domain-1) | 15% | Translate intent to constraints; decompose and sequence work; diagnose prompt failures. |
| [Output Evaluation and Quality Control](#domain-2) | 20% | Evaluate fitness; verify unsupported claims; scale review; adapt format. |
| [Capability, Model, and Context Selection](#domain-3) | 15% | Choose product capability, model/effort, context and memory strategy. |
| [Workflow Design and Integration](#domain-4) | 18% | Design end-to-end delivery; allocate delegation; make repeatability and limits clear. |
| [Configuration and Knowledge Management](#domain-5) | 15% | Configure Projects/connectors, persistent instructions and maintained knowledge. |
| [Responsible Use, Data Protection, and Governance](#domain-6) | 17% | Assess fit, minimize data, apply policy and retain accountable decisions. |

## Task Definition and Prompting {#domain-1}

**Current v1.1 skill focus:** Translate a business objective into a constrained prompt, decompose work into sequenced steps with checkpoints, and diagnose missing context, unclear instructions, or a mismatched strategy.

**Skill coverage:** Start with the outcome and audience, then specify evidence, format, constraints, and what must remain unknown. For larger work, split intake, analysis, drafting, and review into ordered steps; name the information each step receives and the condition for moving forward. When a response underperforms, classify the cause as missing evidence, ambiguous instruction, excessive scope, or the wrong capability before revising one factor. Compare the revised answer against the original acceptance criteria, not only against a preferred style.

### 1 · Task Definition and Prompting {#practice-1}

A task brief should specify who needs the result, which evidence to use and which decisions remain with a person. For a weekly status note, provide the approved project log and request three fields per risk plus an explicit unknown marker. [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompt-templates-and-variables)

**Try it** — Give the model one risk with no owner and one with two conflicting owners.

## Output Evaluation and Quality Control {#domain-2}

**Current v1.1 skill focus:** Judge accuracy, completeness, relevance, and fitness; verify unsupported claims; choose review or escalation depth by consequence; adapt the result to its intended format.

**Skill coverage:** Check each material claim against its source and separately score factual accuracy, completeness, relevance, and usefulness for the named audience. Mark evidence gaps instead of filling them with plausible language. Choose a lightweight spot check for low-consequence drafts and independent source-by-source review or a qualified human escalation when an error could affect money, rights, safety, or compliance. Convert the same verified findings into the required format without allowing a shorter format to hide caveats or uncertainty.

### 2 · Output Evaluation and Quality Control {#practice-2}

Correct structure and persuasive language can hide incorrect attribution. Validate each consequential claim independently. Create a checklist for amounts, dates, obligations and exceptions, then compare each against the governing source. [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)

**Try it** — Compare a fictional policy publication date with its effective date and its submission cutoff.

## Capability, Model, and Context Selection {#domain-3}

**Current v1.1 skill focus:** Select among Claude capabilities and model/effort options, then choose a context or memory strategy that fits the task's quality, speed, and cost needs.

**Skill coverage:** Match a one-off conversation, reusable Project, connected workflow, or application integration to the task's repetition, data boundary, and automation needs. Compare model and effort choices using quality, latency, and cost on representative cases; use a smaller/faster choice only when it meets the acceptance criteria. Keep durable rules separate from task-specific facts, and decide what belongs in the current context, a maintained source, or memory. Recheck that a remembered preference is still current before treating it as evidence.

### 3 · Capability, Model, and Context Selection {#practice-3}

A one-time explanation, repeated document analysis and a task embedded in another system have different operational needs. Compare a direct conversation, a maintained project and an application integration using the same examples, access requirements and response-time target. [AI Capabilities and Limitations](https://academy.claude.com/courses/ai-capabilities-and-limitations)

**Try it** — Time three examples from intake through approval and record factual corrections.

## Workflow Design and Integration {#domain-4}

**Current v1.1 skill focus:** Design end-to-end deliverable flows, keep human and Claude responsibilities clear, build repeatable team workflows, and communicate realistic capabilities and limitations.

**Skill coverage:** Draw the flow from intake through evidence collection, generation, review, approval, and delivery. Assign each step to a person, Claude, or a deterministic system, with an explicit handoff and stop condition. Use delegation only when tasks can be separated and recombined with their evidence intact; keep ambiguous or consequential decisions with an accountable reviewer. Turn a successful one-off into a repeatable workflow with versioned instructions and an audit trail, and tell stakeholders which inputs, integrations, and human checks it still depends on.

### 4 · Workflow Design and Integration {#practice-4}

A repeatable process separates preparation, review and release. Each handoff needs an owner and a visible completion signal. Use fixed steps for routine formatting and route contradictory records to a person before issuing a customer response. [Building effective agents](https://www.anthropic.com/research/building-effective-agents)

**Try it** — Trace a fictional request through draft, approval, delivery and repeated approval.

## Configuration and Knowledge Management {#domain-5}

**Current v1.1 skill focus:** Configure Projects and connectors, maintain persistent instructions and knowledge sources, and diagnose configuration drift or degradation over time.

**Skill coverage:** Put stable role guidance in persistent instructions and changing facts in owned knowledge sources. Grant connectors the minimum needed scope, identify which source is authoritative, and preserve dates and provenance in retrieved material. When results degrade, inspect instruction precedence, stale or duplicated knowledge, connector permissions, and changes in the task before rewriting the prompt. Maintain a small set of reference questions and rerun them after a source or configuration change to detect regressions.

### 5 · Configuration and Knowledge Management {#practice-5}

Reusable instructions describe how to work while shared documents supply facts that can expire independently. Track document owner, effective date, intended audience and replacement history. Keep a reference question for every policy change. [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompt-templates-and-variables)

**Try it** — Compare a new project brief with the old template, attached evidence and expected answer.

## Responsible Use, Data Protection, and Governance {#domain-6}

**Current v1.1 skill focus:** Assess whether Claude is appropriate for a use case, handle sensitive information safely, and apply policy, ethics, and diligence while retaining human accountability.

**Skill coverage:** Consider consequence, reversibility, affected people, available evidence, and a viable non-Claude process before accepting a use case. Use approved environments, minimize or de-identify inputs, confirm retention and sharing rules, and avoid exposing credentials or restricted records to unapproved tools. Check applicable policy, consent, fairness, and disclosure needs; record who reviews and owns the final decision. If data classification or authorization is unclear, pause transfer and ask the responsible owner rather than infer permission.

### 6 · Responsible Use, Data Protection, and Governance {#practice-6}

Permission to read information does not automatically authorize submitting it to another system. Rare details can identify a person even without a name. Use approved workspaces, minimize input and check recipients before sharing. Ask the data owner about uncertain classifications. [AI Fluency: Framework & Foundations](https://academy.claude.com/courses/ai-fluency-framework-foundations)

**Try it** — Review a fictional record containing a unique office, role and start date.

## Supporting troubleshooting and iteration practice {#supporting-troubleshooting}

This exercise supports prompt diagnosis and quality control; it is not an additional v1.1 exam domain.

### Supporting troubleshooting exercise {#practice-7}

Separate errors in the source, instructions and response. Changing one factor at a time helps identify a repeatable cause. Keep a successful example and one failed example fixed while comparing two versions of a brief. [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)

**Try it** — Score both prompt versions on the original case and five varied control cases.

## Hands-on lab

A team wants to publish a summary of three fictional meeting notes. One decision is tentative and two names are similar.

Write a prompt separating decisions, owners and open questions. Add one row without an owner. Compare the output with a hand-written key.

**Expected reasoning** — Leave the missing owner unassigned and cite the note supporting each decision. A polished sentence that turns a proposal into a commitment fails the check.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Applied study practice

### Business productivity practice: build a reusable evidence-backed workflow

A fictional team uses Claude to prepare a monthly service review. The approved service log shows: 42 requests resolved this month; target 50; 6 unresolved; three requests lack an assigned owner. Do not ask the model to infer missing owners or count the unresolved requests as completed.

| Decision | Example |
|---|---|
| Delegate | Draft a narrative; a team lead decides final ownership and commitments |
| Describe | Use only this month's log; report resolved/target, open items and unknown owners; show the source |
| Discern | Check 42/50 = 84% of target, and keep unresolved requests separate |
| Diligence | Confirm permission to use the log and review the approved draft before sharing |

These are original interpretations of the four AI Fluency practices, not the official course assessment. [AI Fluency framework](https://academy.claude.com/courses/ai-fluency-framework-foundations).

**Choose the capability.** A single note comparison can use a conversation; a project with approved recurring reference material can help reuse instructions. A persistent source needs an identified owner and replacement date. A connector can make retrieval convenient but its access and content still require review. For structured calculations, use a trusted calculation method and reconcile the input numbers before relying on the result. [AI capabilities and limitations](https://academy.claude.com/courses/ai-capabilities-and-limitations).

**Maintain the workflow.** Use a short brief with audience, sources, units, period, required fields, unknown-handling and review gate. Label source and effective date, test a known case after a policy change, and do not distribute a draft automatically. If you encounter personal data, use fictional replacements for training and only approved organizational workspaces for real records.

Tabletop: write the brief for this service review and a checklist. Evaluate three draft claims: “84% of target,” “all requests have an owner,” “six open items.” Expected: accept the first and third with evidence, reject the second as false, and leave missing owners explicitly unresolved. [Evaluation guidance](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests).

## Knowledge checks

1. [Practice 1](#practice-1) — A summary invents owners for unresolved risks. Which instruction needs attention?
2. [Practice 2](#practice-2) — A memo uses the correct date but calls it a submission deadline. How could this be wrong?
3. [Practice 3](#practice-3) — A faster model reduces drafting time but increases total review time. Which metric matters?
4. [Practice 4](#practice-4) — A draft is sent twice when an approval is resubmitted. Where should the workflow check state?
5. [Practice 5](#practice-5) — A new conversation cites the former expense limit. Which inputs need inspection?
6. [Practice 6](#practice-6) — A redacted staffing example still identifies an employee. Why?
7. [Practice 7](#practice-7) — A revised prompt fixes one request but makes several earlier requests worse. What was missed?
8. A staff summary lists 42 completed requests against a target of 50. What does 84% represent and what cannot be concluded?
9. Your reusable brief conflicts with a newer governing policy. Which record takes precedence?
10. A model drafts a credible customer message containing a promise the team did not authorize. Should the draft be sent?
11. A project log contains personal identifiers unnecessary for a training demo. What should you use?
12. An updated brief shortens drafting time but increases reviewer corrections. How should effectiveness be measured?

## Answers and reasoning

1. Ask for the source beside each assignment and require missing or conflicting values to be shown separately. Resolve them before distribution.
2. A copied value can have the wrong meaning. Record the exact event associated with each date and withhold a deadline the policy never specifies.
3. Choose by end-to-end time and accepted quality. A shorter first response may merely transfer effort to the reviewer.
4. The delivery step should recognize an existing receipt for the approved version. A revised draft needs a distinct approval.
5. A stale figure may be embedded in the instructions as well as the document. Remove obsolete copies and rerun the reference question with the current source.
6. The combination can single someone out. Generalize unnecessary fields or substitute invented data and review the result again.
7. The revision may fit one example too narrowly. Retain regression cases and require improvement across the intended range before replacing the standard brief.
8. It is 84% of the stated completion target, not necessarily the resolution rate or service-level compliance. Those require different denominators and definitions.
9. Verify the authoritative current policy and update or retire the conflicting reusable instruction; retest the known case.
10. No. Remove or obtain authorization for the promise, review claims against sources and approve the actual version to be sent.
11. Use synthetic records or a minimized, authorized data set. Do not assume stripping names eliminates identification risk.
12. Compare total time to an accepted deliverable and quality of output using the same representative cases.

## Readiness checklist

- [ ] [Task Definition and Prompting](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Output Evaluation and Quality Control](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Capability, Model, and Context Selection](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Workflow Design and Integration](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Configuration and Knowledge Management](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Responsible Use, Data Protection, and Governance](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning and use |
|---|---|
| SSO | Single sign-on lets a candidate reach a connected service through an existing identity provider. Eligibility is checked separately. |
| [Prompt](#practice-1) | The instructions, context and constraints supplied for a task. |
| [Acceptance criterion](#practice-2) | An observable condition the answer must satisfy. |
| [Knowledge source](#practice-5) | A document or dataset used as evidence for an answer. |
| [Data minimization](#practice-6) | Providing only the information needed for the approved purpose. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official CCAO-F outline](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Official Partner Academy exam-preparation courses](https://www.pearsonvue.com/us/en/anthropic.html) | Self-paced prep is listed in Anthropic Partner Academy for Claude Partner Network members; exact outline and learner entitlement require partner sign-in. | No public course duration or item-level outline is available. Check current v1.1 alignment with the partner administrator. |
| [AI Fluency framework and foundations](https://academy.claude.com/courses/ai-fluency-framework-foundations) | Public Claude Academy course. Account for progress. Use the 4D framework to decide which parts of a weekly report to delegate and who verifies the data. Course completion does not establish partner eligibility. | 4 hours (Academy estimate) |
| [Prompt templates and variables](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompt-templates-and-variables) | Public first-party reading. No live calls needed for this exercise. Compare two reports generated from the same template with different fictional source records. Flag any statement unsupported by that record. The API examples illustrate reusable prompts. Product interfaces may differ. | About 25–40 minutes for reading and a paper exercise (library estimate) |
