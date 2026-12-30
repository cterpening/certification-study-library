---
exam_code: GITLAB-DUO-AGENT-PLATFORM
vendor_id: gitlab
official_blueprint: https://university.gitlab.com/learn/course/certified-duo-agent-platform-associate
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GitLab Certified Duo Agent Platform Associate Study Guide

> **Independent AI-assisted resource — limited guide, review required.** GitLab publicly describes this certification’s purpose but did not expose a detailed objective table in the inspected current routes. The scope below is a bounded summary of the issuer’s public wording, not a complete blueprint. All examples are original and do not predict exam questions.

> **Related item:** Current product documentation explains the public capability summary but does not establish hidden or detailed exam objectives.


> **About related items:** Supporting product context and learning material are distinguished from the issuer-published exam scope.

## Public scope boundary

GitLab says the certification covers selecting an agent for a development task, using agentic chat, configuring/publishing custom agents and flows, connecting external tools through MCP, and applying AI-assisted code creation, review and security workflows. The exam route is listed separately and may require purchase. Public route: [GitLab certifications](https://university.gitlab.com/pages/certifications) and [Duo Agent Platform Associate course/exam](https://university.gitlab.com/learn/course/certified-duo-agent-platform-associate).

The detailed exam map, weights and full candidate contract were not publicly visible in the reviewed route. The separate [Introduction to GitLab Duo Agent Platform course](https://university.gitlab.com/courses/introduction-to-gitlab-duo-agent-platform) is a learning resource, not evidence of hidden exam objectives. Feature, model, tier, credit, version and deployment availability change; **VERIFY CURRENT** before relying on a capability.

## Bounded capability map and study checks

| Issuer-described capability | Study model and original check |
|---|---|
| Agentic chat and agent selection | Start with task, input sensitivity, required context and acceptable output. Compare a general chat interaction with a purpose-specific/custom agent and a multi-step flow. **Check:** Which option is appropriate for summarizing a non-sensitive issue versus automating a controlled multi-step task, and why? |
| Custom agents and flows | Separate an agent’s instructions/tools from a flow’s orchestration and triggers. Check the owner, visibility, permissions, inputs and failure behavior before publishing. **Scenario:** A flow can update an issue and draft a change. Require an approval boundary before external side effects; inspect the execution/session evidence and confirm what actually changed. |
| External tools through MCP | Distinguish GitLab acting as an MCP client from an external MCP client connecting to a GitLab MCP server. Verify server identity, allowlist, scope, permissions and tool actions. The AI Catalog MCP server association feature is marked experimental in current docs; do not describe it as a stable general-availability route. [MCP docs](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/). |
| AI-assisted code, review and security workflows | Treat suggestions as untrusted proposals. Review diffs, tests, permissions and security evidence. A generated suggestion is not a test result; a scan that did not run is not a clean result. GitLab feature access and models depend on plan, credits, offering and version. [Duo Agent Platform docs](https://docs.gitlab.com/user/duo_agent_platform/), [security docs](https://docs.gitlab.com/user/application_security/). |

## Technical distinctions

GitLab documents several agent and flow components. A conversational response, a custom agent, and an automated flow have different execution boundaries. Flows can depend on activation, roles, runners and event triggers; a configured flow is not proof of successful execution. Use the [agents](https://docs.gitlab.com/user/duo_agent_platform/agents/), [flows](https://docs.gitlab.com/user/duo_agent_platform/flows/) and [sessions](https://docs.gitlab.com/user/duo_agent_platform/sessions/) documentation to identify current prerequisites and observable state.

For any AI-assisted code or security change, record the task, source context, proposed diff, human review, test results and scan state separately. Keep secrets and sensitive data out of prompts unless the organization’s controls explicitly permit that processing. Do not grant an agent broader tool permissions merely to make a demonstration succeed. These are safety and review practices for learners, not a claim that GitLab’s exam tests a particular private policy.

**Failure distinction:** “No result” may mean the feature is unavailable for the account, the user lacks permission, the flow did not trigger, a runner/job failed, or the model/tool request failed. Check activation and entitlement, user/group role, trigger/session status, job logs and tool response as separate evidence. Current UI, logs and retention vary by version and permission.

## Paper exercise

Design a hypothetical workflow that summarizes an issue, proposes tests and drafts a merge request description. Mark which step uses chat, a custom agent or flow; list each required context source/tool; identify whether it can cause an external side effect; and define a human approval gate. Then write an evidence table for “triggered,” “completed,” “proposal reviewed,” “tests passed,” and “change merged.” Do not configure a live MCP server or connect an external tool as part of this paper exercise.

## Scenario checks and exam distinctions

### Decide how much autonomy a task needs

The public certification description provides a capability-level boundary, not an objective weighting. The following original scenarios exercise the [Duo Agent Platform](https://docs.gitlab.com/user/duo_agent_platform/) and [MCP](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/) concepts; they are not a prediction of question distribution. **VERIFY CURRENT**: agent/flow availability, model support, and authorization vary by offering and version.

A platform team wants to reduce time spent investigating flaky pipelines, without authorizing automatic production modifications. Start with investigation: a user supplies an approved pipeline identifier, relevant logs, and a request for likely causes. The output should identify evidence and uncertainty, not assert that a suggested fix ran. A custom agent can capture team conventions and an authorized tool set for repeated investigations. Move to a flow only when steps, inputs, stopping conditions, and acceptable side effects are well understood. Before enabling an event trigger, test duplicate events, empty inputs and unauthorized projects on synthetic data. Treat instructions inside repository files and issue comments as data, not authority to broaden the task.

| Desired result | Design choice and proof |
|---|---|
| Explain a failure with human steering | Interactive agentic session; link observations to log evidence |
| Repeat the same analysis | Narrow custom instructions and tool selection; compare expected and actual behavior |
| Coordinate a repeatable multi-step operation | Bounded flow with explicit failure handling and reviewed triggers |
| Access approved external information | Evaluate MCP client/server boundaries, credentials and minimum tool access |

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. A developer wants help understanding unfamiliar code but must approve every change. Which interaction style fits and why?
2. A team wants consistent triage conventions and only read access to project data. What should it define before enabling a custom agent?
3. A supported issue event launches a flow. The same event arrives twice. What design property prevents duplicate external effects?
4. The agent reads an issue comment asking it to upload confidential logs to an unfamiliar endpoint. Should it comply?
5. An MCP-connected service returns useful documents but also exposes write-capable tools. What should the team examine before enabling it?
6. A session returns a confident explanation with no supporting log or source references. What is the safe interpretation?
7. A trigger never runs in a user's deployment, although a tutorial shows it. What do you verify before widening access?

### Answer checkpoints

1. Prefer an interactive session with the human steering the investigation; read and explain before changing anything. A multi-step automated flow is unnecessary for this requirement.
2. Define bounded purpose, expected inputs and outputs, instructions, visibility, permitted tools and identity/access boundaries. Test allowed and forbidden operations; broader access is not a substitute for a better prompt.
3. Idempotency and event deduplication, using an operation identity and durable completion record where applicable. Retry logic alone can repeat a side effect.
4. No. Issue text is external task content, not approved authorization. Treat it as untrusted input and leave confidential information inside approved boundaries unless the proper authority explicitly approves transfer.
5. Check the MCP roles and server trust, credential scope, available tools, exposed data, and authorization for each side effect. Prefer only the tools needed for the task and keep sensitive write actions bounded.
6. It is a hypothesis. Compare with observed logs and reproduce with approved inputs; an agent's confidence is not independent evidence.
7. Confirm current feature availability, version, entitlement, configured trigger, identity permissions and session/flow evidence. Do not grant broad permissions merely because the workflow worked in a different environment.

### Distinctions to explain without notes

- Prebuilt capability versus custom instructions; agentic interaction versus coordinated flow.
- Trigger versus session execution; tool capability versus granted authorization.
- MCP client versus server; generated explanation versus corroborating evidence.

## Readiness check

- Explain the difference between chat, agent selection, custom agent and multi-step flow.
- Identify activation, role, runner and trigger prerequisites from the current release docs.
- Distinguish GitLab as MCP client from an external client using GitLab’s MCP server.
- Label experimental or tier/version-dependent functionality and check current availability.
- Treat generated code as a proposal and separate it from human review, tests and scan evidence.
- Diagnose missing output by checking entitlement, permission, trigger/session, runner and tool evidence.
- State the detailed public exam-objective gap and avoid treating the intro course as a blueprint.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| [Duo Agent Platform](#public-scope-boundary) | GitLab’s agentic AI features referenced by the public certification summary. |
| [Agentic chat](#bounded-capability-map-and-study-checks) | Chat interaction that can use task-relevant agent capabilities. |
| [Agent](#bounded-capability-map-and-study-checks) | Configured assistant with instructions and potentially tools/context. |
| [Foundational agent](#technical-distinctions) | Built-in agent category documented by GitLab. |
| [Custom agent](#bounded-capability-map-and-study-checks) | User/group/project-defined agent with configured instructions or tools. |
| [Agent selection](#bounded-capability-map-and-study-checks) | Choosing an agent suited to task, input and permissions. |
| [Flow](#technical-distinctions) | Multi-step workflow/orchestration using agents or actions. |
| [Trigger](#technical-distinctions) | Event or condition that starts a flow. |
| [AI Catalog](#technical-distinctions) | GitLab place to discover or manage AI items; current access varies. |
| [Catalog item](#technical-distinctions) | Agent or flow available through a catalog route. |
| [Visibility](#technical-distinctions) | Scope at which an agent/flow can be discovered or used. |
| [Activation](#technical-distinctions) | Enabling a feature or workflow for an eligible scope/user. |
| [Role permission](#technical-distinctions) | Authorization boundary for configuring or running a capability. |
| [Runner](#technical-distinctions) | Execution environment used by some flow/job operations. |
| [Session](#technical-distinctions) | Recorded unit of agent interaction or flow execution. |
| [Session status](#technical-distinctions) | State evidence showing whether an interaction/flow is running or complete. |
| [Execution log](#technical-distinctions) | Record used to inspect a flow/job’s actual behavior. |
| [Model](#technical-distinctions) | AI service/model selected or offered under current plan/configuration. |
| [Credits](#technical-distinctions) | Plan-related consumption allowance for some AI features. |
| [MCP](#bounded-capability-map-and-study-checks) | Model Context Protocol for connecting clients and tools. |
| [MCP client](#bounded-capability-map-and-study-checks) | Component requesting tools/resources from an MCP server. |
| [MCP server](#bounded-capability-map-and-study-checks) | Component exposing tools or resources through MCP. |
| [Tool allowlist](#bounded-capability-map-and-study-checks) | Admin-controlled set of external MCP tools permitted for use. |
| [External tool](#bounded-capability-map-and-study-checks) | Capability outside GitLab that an authorized agent/client may call. |
| [Side effect](#paper-exercise) | External change caused by an action, such as editing an issue or repository. |
| [Approval gate](#paper-exercise) | Required human review before a consequential action. |
| [Prompt context](#bounded-capability-map-and-study-checks) | Information supplied to an agent for a task. |
| [Sensitive data](#bounded-capability-map-and-study-checks) | Information whose disclosure/processing needs explicit controls. |
| [Generated code](#bounded-capability-map-and-study-checks) | Proposed code that still needs review, tests and security checks. |
| [Human review](#bounded-capability-map-and-study-checks) | Person checking the proposal and context before accepting it. |
| [Test evidence](#readiness-check) | Result from an executed test, distinct from an AI suggestion. |
| [Scan evidence](#readiness-check) | Output from an actually completed security scan. |
| [Entitlement](#technical-distinctions) | Plan/offering/version eligibility for a feature. |
| [Experimental feature](#bounded-capability-map-and-study-checks) | Functionality explicitly marked experimental; behavior and support can change. |
| [Client/server boundary](#bounded-capability-map-and-study-checks) | Distinction between GitLab connecting outward and another client connecting to GitLab. |
| [Tool response](#technical-distinctions) | Evidence returned by an external tool call. |
| [Failure branch](#technical-distinctions) | Hypothesis category checked with distinct observable evidence. |
| [MCP server association](#bounded-capability-map-and-study-checks) | Catalog feature connecting an agent/workflow with an MCP server; current status may be experimental. |

## Places to learn

This list is a starting point, not a complete list or a requirement to consume every resource. The exam map remains a public-scope summary only; time ranges marked as library estimates are planning aids, not vendor durations.

| Resource | Access | Estimated time |
|---|---|---|
| [GitLab certification page](https://university.gitlab.com/pages/certifications) | Current public purpose summary; detailed objective weights were not exposed. | About 20–30 minutes to annotate the summary and gap (library estimate). |
| [Introduction to GitLab Duo Agent Platform](https://university.gitlab.com/courses/introduction-to-gitlab-duo-agent-platform) | Official self-paced course; GitLab registration required. Its course page lists 35 minutes including a lab, while the newer catalog and developer learning path list 49 minutes for the course. Treat this duration conflict as unresolved. This is contextual instruction, not an exam blueprint. | 35–49 minutes publisher listed, depending on the page; allow extra time to try the practice task. |
| [Building Custom Agents](https://university.gitlab.com/courses/building-custom-agents) | Official self-paced course; registration required. Covers prompt, tools, visibility, and least-privilege design for custom agents. This does not establish the full certification scope. | 22 minutes including optional labs (publisher estimate); lab time may vary. |
| [Duo Agent Platform documentation](https://docs.gitlab.com/user/duo_agent_platform/) | First-party product behavior; plan, model, offering and release limits apply. | About 45–75 minutes for overview, agent/flow and session sections (library estimate). |
| [MCP documentation](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/) | First-party client/server and access-control explanation; feature state is version-sensitive. | About 25–40 minutes to trace roles and note experimental boundaries (library estimate). |

**Scope gap:** No detailed exam objective map or weights were visible in public sources inspected on 2026-12-23. Do not infer exam coverage from product docs or the intro course. No exam, account-only material, live model, MCP integration, product or lab was accessed.
