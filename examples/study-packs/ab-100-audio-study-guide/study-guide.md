# AB-100 — Agentic AI Business Solutions Architect: visual study pack

> **Independent AI-assisted resource — AI-GENERATED DRAFT; HUMAN REVIEW PENDING. Structural checks do not establish factual accuracy or renew source review. The official exam blueprint is authoritative.**

[Official exam blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-100)

[Full library guide](https://github.com/cterpening/certification-study-library/blob/main/guides/AB-100-agentic-ai-business-solutions-architect.md) (current repository version; this package's exact source hash is recorded in manifest.json).

**Accepted objective baseline:** Skills measured as of November 16, 2026

**Blueprint last checked in the catalog:** 2026-11-20. This build performs no live source refresh.

**Scope:** Start with twelve key terms. Each teaching section explains its concepts, then applies them to a service case after a spoken worked-example cue. The closing chapter reviews the guide’s distinctions, revisits the pilot and asks you to recall the opening terms. The written guide includes the detailed references, additional scenarios and hands-on exercises for the November 16, 2026 English objectives.

**VERIFY CURRENT:** Recheck volatile product details and unresolved limitations in the source guide. A matching file hash does not establish current technical accuracy.

## Key terms and phrases

Learn twelve terms for how work runs, what evidence is allowed, who can authorize a change, and how to judge value or readiness. The final chapter asks you to recall the same terms.

**Supporting sources:** [AB-100 Agentic AI Business Solutions Architect study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-100), [Agent design canvas framework](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/agent-design-canvas-framework), [Add SharePoint as a knowledge source](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-sharepoint), [Measure agent business value and impact](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/agent-business-value-measure-impact), [Automate testing and deployment of agents using pipelines in Power Platform](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/kit-automate-test-deploy)

**Published objectives:**

- Assess the use of agents in task automation, data analytics, and decision-making
- Review data for grounding, including accuracy, relevance, timeliness, cleanliness, and availability
- Create an ROI analysis for the proposed AI solution for a business process
- Recommend the process and metrics to test agents

**Source-guide sections:** Key terms and phrases; Distinctions to explain without notes; Worked check: consumption versus useful outcomes; Turn evaluation into a release gate

![Trace an authorized action to its outcome](visuals/key-terms-and-phrases.svg)

**Diagram in words:** Orchestrator — Propose an action → Approval gate; Approval gate — Submit an approved request → System of record

**Remember:**

- A workflow defines steps. Autonomy level describes how much an agent can decide. An orchestrator coordinates the next step.
- Grounding data supplies evidence. Security trimming restricts retrieval by permission. Runtime identity is the account that actually makes a request.
- A system of record owns the authoritative state. An approval gate binds a human decision to a proposed action. Idempotency means repeating the same operation leaves the same business result.
- Cost per useful outcome divides cost by accepted outcomes. Return on investment divides net benefit by cost. A release gate determines whether a candidate version can be promoted.

**Try it:** Which gate records a person’s decision on a proposed action? Which gate checks a version against its promotion criteria?

**Answer and reasoning:** An approval gate binds the decision to the action and its parameters. A release gate checks the evidence for promoting a particular version.

## Choosing work and setting limits on autonomy

Choose which work needs language judgment, which steps follow a rule, and which decisions a person owns. Define a baseline and an acceptance rule before selecting a platform.

**Supporting sources:** [AB-100 Agentic AI Business Solutions Architect study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-100), [Agentic AI Business Solutions Architect Expert](https://learn.microsoft.com/en-us/credentials/certifications/agentic-ai-business-solutions-architect/), [Agent design canvas framework](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/agent-design-canvas-framework), [Measure agent business value and impact](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/agent-business-value-measure-impact)

**Published objectives:**

- Assess the use of agents in task automation, data analytics, and decision-making
- Define the solution rules and constraints when building AI components with Copilot Studio, Microsoft Foundry and Microsoft Foundry Tools
- Design task agents
- Design autonomous agents

**Source-guide sections:** 1. Think like an agentic business solutions architect; Classify the work before assigning autonomy; Use an architecture decision record

![Plan a case handoff](visuals/plan-business-value.svg)

**Diagram in words:** Verified case handoff — Define the information needed → Applicable, permitted evidence; Applicable, permitted evidence — Measure quality and value → Pilot and cost comparison

**Remember:**

- Define a successful handoff with the people who receive it. Measure preparation time and corrections in the existing process.
- Give the agent a bounded task, permitted tools, a stopping condition and an escalation owner. Record the reason for each material design choice.
- Choosing whether work starts on request or on an event is separate from choosing which actions the agent may take.

**Try it:** Rosa wants a summary, a follow-up task and a refund. Which parts can the first version perform?

**Answer and reasoning:** Draft the summary from permitted evidence. Show Rosa the exact follow-up and let the workflow create it after approval and a permission check. Send any refund decision to the existing human process.

## Grounding, applicability and access

Check whether retrieved evidence applies to the decision and whether the actual caller may access it. Use provenance to trace an answer to its approved source.

**Supporting sources:** [AB-100 Agentic AI Business Solutions Architect study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-100), [Add SharePoint as a knowledge source](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-sharepoint), [Agent design canvas framework](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/agent-design-canvas-framework)

**Published objectives:**

- Review data for grounding, including accuracy, relevance, timeliness, cleanliness, and availability
- Organize business solution data to be available for other AI systems
- Determine the use of generative AI and knowledge sources in agents built with Copilot Studio
- Design data processing for AI models and grounding

**Source-guide sections:** 2. Analyze requirements and grounding data; Evaluate grounding data; Separate applicable knowledge from permitted knowledge; Exercise 14: Applicable and authorized grounding

![Can this policy support the handoff?](visuals/grounding-and-access.svg)

**Diagram in words:** Case facts — Match product, market and date → Applicable policy revision; Applicable policy revision — Check the caller’s access → Permitted evidence; Permitted evidence — Cite the evidence used → Supported answer

**Remember:**

- Grounding supplies evidence at answer time. The case owner and the policy owner may maintain different records with different permissions.
- Version and label reusable knowledge with its owner, market, product and effective dates. Preserve the access rules and test them under the runtime identity that will use the source.
- Test retrieval under different identities. A plausible answer alone cannot identify the document revision used.

**Try it:** The policy owner's test inventory includes a current commercial policy that only the contracts team can read. Rosa's search returns only a current home-use policy. The pump is commercial. What can support her warranty answer?

**Answer and reasoning:** Neither policy supports the answer for Rosa. Ask for an approved source or route the case to the policy owner. Test both the wrong-product and denied-access cases before enabling the answer.

## Adoption, prompts and model choices

Give teams a safe way to reuse a prompt, and use a measured failure to choose between improving the prompt, retrieving better evidence and changing the model.

**Supporting sources:** [Cloud Adoption Framework for AI](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/), [Establish an AI Center of Excellence](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai/center-of-excellence), [Copilot Studio prompt library](https://learn.microsoft.com/en-us/microsoft-copilot-studio/prompt-library), [Microsoft Foundry Models overview](https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview), [Model router for Microsoft Foundry concepts - Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-router)

**Published objectives:**

- Implement the AI adoption process from the Cloud Adoption Framework for Azure
- Design the strategy for building AI and agents in business solutions
- Provide guidelines for creating a prompt library
- Provide prompt engineering guidelines and techniques for AI-powered business solutions
- Include the elements of the Microsoft AI Center of Excellence
- Determine when custom AI models should be created
- Develop the use cases for customized small language models for the solution
- Implement a model router to intelligently route requests to the most suitable model

**Source-guide sections:** 3. Design the enterprise AI strategy; Govern a prompt library; Decide when a customized small language model fits; Use model routing deliberately

![Decide what to change](visuals/adoption-prompts-and-models.svg)

**Diagram in words:** Observed mistake — Inspect the case and source → Evidence or behavior?; Evidence or behavior? — Choose the layer to fix → Smallest targeted change; Smallest targeted change — Compare with the baseline → Held-out cases

**Remember:**

- A Center of Excellence can provide common environments, evaluation cases and governance. The local team owns the process and its business outcome.
- Give a prompt template a version, owner, example inputs, expected output and failure behavior. Keep a held-out test set when comparing revisions.
- Constrain the eligible models before routing. A smaller or customized model earns its place on independently evaluated examples of its intended task.

**Try it:** The assistant gives the old refund policy in beautifully consistent prose. Would you first change the prompt, tune the model or inspect retrieval?

**Answer and reasoning:** Inspect the policy revision used for the answer and whether retrieval admitted an expired article. Refresh and test the approved source. Tune a model only for a measured behavior problem with suitable training and independent evaluation data.

## Cost per useful outcome and return on investment

Choose a denominator, account for review effort and calculate the return over a consistent period. Apply the measures to two pilot periods after defining them.

**Supporting sources:** [Measure agent business value and impact](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/agent-business-value-measure-impact), [Agents for Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview), [AB-100 Agentic AI Business Solutions Architect study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-100)

**Published objectives:**

- Select ROI criteria for AI-powered business solutions, including the total cost of ownership
- Create an ROI analysis for the proposed AI solution for a business process
- Analyze whether to build, buy, or extend AI components for business solutions
- Determine when to build custom agents or extend Microsoft 365 Copilot
- Develop the use cases for prebuilt agents in the solution

**Source-guide sections:** 4. Evaluate cost, value, and build/buy/extend choices; Worked ROI check with synthetic assumptions; Worked check: consumption versus useful outcomes; Build, buy, or extend

![Measure an outcome the team can use](visuals/cost-per-accepted-handoff.svg)

**Diagram in words:** Total pilot consumption — Pair the same period and workload → Verified accepted handoffs; Verified accepted handoffs — Divide credits by outcomes → Credits per accepted handoff; Credits per accepted handoff — Compare value and full cost → Business decision

**Remember:**

- Count an outcome once, after its correction window closes. Include resources spent on failed attempts in the cost.
- Calculate return as benefits less costs, divided by costs over the same period. Test how the answer changes when review takes longer or less time is saved.
- Compare prebuilt, purchased, extended and custom solutions against the same hard constraints, outcomes and ongoing support costs.

**Try it:** The second pilot consumes 7,200 credits and yields 480 accepted cases. The first used 6,000 credits for 300 accepted cases. Which was more efficient and what else matters?

**Answer and reasoning:** Credits per accepted case fell from 20 to 15, a quarter less. Match comparable case types and periods, check review and support costs, and verify that the recovered time creates business value.

## Channels, orchestration and systems of record

Separate the channel, orchestrator and system of record. Choose where language interpretation belongs, what can follow a fixed sequence and which system must confirm that an action took effect.

**Supporting sources:** [AB-100 Agentic AI Business Solutions Architect study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-100), [Components of an agent architecture](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/architecture/components-of-agent-architecture), [Design AI agents for business solutions](https://learn.microsoft.com/en-us/training/modules/design-ai-agents-business-solutions/), [Use agent tools to extend, automate, and enhance agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/agent-tools), [Agents for Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview), [Foundry Agent Service overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview), [What are Foundry Tools? - Foundry Tools](https://learn.microsoft.com/en-us/azure/ai-services/what-are-ai-services), [Event triggers overview - Microsoft Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about), [AI agent orchestration patterns](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns)

**Published objectives:**

- Design task agents
- Design autonomous agents
- Design prompt and response agents
- Propose Microsoft Foundry Tools for a given requirement
- Design topics for Copilot Studio, including fallback
- Determine when to use standard natural language processing, conversational language understanding, or generative AI orchestration in Copilot Studio
- Design agents and agent flows with Copilot Studio
- Design prompt actions in Copilot Studio
- Design AI solutions by using custom models in Microsoft Foundry
- Optimize solution design by using agents in Microsoft 365, including Teams and SharePoint

**Source-guide sections:** 5. Design agents and choose the Microsoft platform; Decompose a cross-platform solution by responsibility; Natural-language approach selection; Match a Foundry capability to the input and result; Choose orchestration by dependency and decision ownership

![Follow an authorized action across systems](visuals/design-agents-and-actions.svg)

**Diagram in words:** Request channel — Read with permission → Permitted evidence; Permitted evidence — Propose the exact change → Authorized reviewer; Authorized reviewer — Validate and write → System of record

**Remember:**

- A prompt-and-response agent returns an answer to an input. A task agent pursues a bounded request. An event-triggered agent can start without a person present, so review its acting identity, limits and stopping rules.
- A topic is an authored conversation with planned steps and a fallback. Conversational language understanding identifies intent and extracts named details. Generative orchestration can select among approved steps.
- Choose a platform and a specialized tool according to the experience, input, output and degree of runtime control required. Validate results with representative cases.
- Run dependent steps in order. Run independent checks together only when the workflow defines how to handle missing and conflicting results.
- VERIFY CURRENT. For a standard-harness Copilot Studio agent, Microsoft's event-trigger documentation specifies the maker's connection credentials.

**Try it:** Rosa approved a follow-up task, but the case system timed out after receiving the write. What would justify telling her the task exists?

**Answer and reasoning:** Look up the original operation in Dynamics using the same stable identifier. If it shows a task, report its record identifier. If the result is unknown, keep the draft and escalate. A retry requires duplicate prevention.

## Connect tools and give reviewers control

Choose how to expose a tool, delegate work to another agent and supervise a proposed action. Trace the caller’s identity through the interface to the service that can change the record.

**Supporting sources:** [Agents for Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview), [Use agent tools to extend, automate, and enhance agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/agent-tools), [Connect your agent to an existing Model Context Protocol (MCP) server - Microsoft Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent), [AI agent orchestration patterns](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns), [Automate web and desktop apps with computer use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use), [Administer computer use - Microsoft Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/administer-computer-use), [Use external tools with code-first generative pages](https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/generative-page-external-tools), [Supervise agents in model-driven apps with agent feed - Power Apps](https://learn.microsoft.com/en-us/power-apps/user/supervise-agents-with-agent-feed), [Design AI agents for business solutions](https://learn.microsoft.com/en-us/training/modules/design-ai-agents-business-solutions/)

**Published objectives:**

- Design agents in Microsoft 365 Copilot
- Design agent extensibility in Copilot Studio
- Design agent extensibility with Model Context Protocol in Copilot Studio
- Design agents to automate tasks in apps and websites by using Computer Use in Copilot Studio
- Design agent behaviors in Copilot Studio, including reasoning and voice mode
- Design a business process to include AI components in a Power Apps canvas app
- Propose code-first generative pages and the use of an agent feed for apps
- Design a multi-agent solution by using platforms such as Microsoft 365 Copilot, Copilot Studio, and Microsoft Foundry

**Source-guide sections:** 6. Design extensibility and open-protocol boundaries; Model Context Protocol and Agent2Agent; Worked decision: connector or MCP?; Computer use, reasoning, and voice; Connect Power Apps and business processes; Propose code-first generative pages and an agent feed

![Follow a tool call and a specialist handoff](visuals/connect-tools-and-supervise-agents.svg)

**Diagram in words:** Calling agent — Select a permitted operation → Approved tools; Approved tools — Validate before writing → Receiving service; Calling agent — Pass a bounded task → Specialist agent

**Remember:**

- A connector exposes selected service operations. Model Context Protocol supports tool discovery and invocation. Agent2Agent supports delegating a task across agents. Document calling identities, allowed operations and who owns the result.
- Use computer interaction for a bounded gap when a supported interface cannot do the job. Define where the session can go, how to stop it, and how to handle ambiguous screen state.
- A canvas app can give the reviewer structured inputs and confirmation. A code-first generative page needs the same code review and server-side controls as other application code.
- VERIFY CURRENT. The documented agent-feed preview uses tasks from supervised agents through the Power Apps MCP server. Agent Task table access can expose feed items. A completed informational review is insufficient evidence of pre-action approval.

**Try it:** An approved MCP server starts advertising a refund tool. The helper is authorized to create a follow-up task only. What protects the refund transaction?

**Answer and reasoning:** Restrict the exposed capabilities and enforce the permitted operations in the target service under the helper's actual identity. Test that an attempted refund is denied and that an authorized, approved follow-up task still succeeds.

## Business applications, procedures and operational data

Trace a service request across application boundaries. Distinguish the host that receives the conversation, the owner of a business record and the sources for procedural guidance and current operational data.

**Supporting sources:** [AB-100 Agentic AI Business Solutions Architect study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-100), [Design AI agents for business solutions](https://learn.microsoft.com/en-us/training/modules/design-ai-agents-business-solutions/), [Orchestrate configuration for prebuilt agents and apps](https://learn.microsoft.com/en-us/training/modules/orchestrate-configuration-prebuilt-agents-apps/), [Add finance and operations knowledge to an agent](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/copilot/tutorial-agent-knowledge), [Generative help and guidance in finance and operations apps](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/fin-ops/copilot/copilot-generative-help), [Agents for Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agents-overview), [Microsoft Power Platform Well-Architected](https://learn.microsoft.com/en-us/power-platform/well-architected/), [Add SharePoint as a knowledge source](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-sharepoint)

**Published objectives:**

- Design business terms for Copilot in Dynamics 365 apps for customer experience and service
- Design customizations of Copilot in Dynamics 365 apps for customer experience and service
- Design connectors for Copilot in Dynamics 365 Sales
- Design agents for integration with Dynamics 365 Contact Center channels
- Apply the Microsoft Power Platform Well-Architected Framework to intelligent application workloads
- Orchestrate AI features in Dynamics 365 apps for finance and supply chain
- Orchestrate AI features in Dynamics 365 apps for customer experience and service
- Propose Microsoft 365 agents for business scenarios
- Orchestrate the configuration of Microsoft 365 Copilot for Sales and Microsoft 365 Copilot for Service
- Propose Microsoft Power Platform AI features, including AI hub
- Design interoperability of the finance and operations agent chats to use additional knowledge sources
- Recommend the process of adding knowledge sources to in-app help and guidance for Dynamics 365 Finance or Dynamics 365 Supply Chain Management apps
- Design data processing for AI models and grounding
- Design AI solutions that use multiple Dynamics 365 apps

**Source-guide sections:** 7. Orchestrate Dynamics 365, Microsoft 365, and Power Platform capabilities; Customer experience, service, sales, and Contact Center; Orchestrate prebuilt agents and app experiences; Add finance and operations knowledge safely; Match a Foundry capability to the input and result

![Connect a request to two kinds of evidence](visuals/orchestrate-service-sales-and-stock.svg)

**Diagram in words:** Business request — Find applicable guidance → Procedural guidance; Business request — Check authorized records → Operational data; Procedural guidance — Explain allowed next steps → Verified response; Operational data — Report confirmed state → Verified response

**Remember:**

- A channel and its workstream route the conversation to a person. Preserve authenticated context and the case identifier through handoff, and minimize sensitive content.
- Use governed business terms and product-native service capabilities first. Give a Sales connector narrowly defined operations, an appropriate identity and record-level access.
- A virtual table points to eligible live operational data. A synchronized table needs a defined refresh schedule and owner. In-app process help answers procedural questions from curated documentation.
- Use Power Platform Well-Architected questions about reliability, security, operations, performance and user experience to test the whole process across application boundaries.
- VERIFY CURRENT. Check supported finance and operations tables, in-app help sources, agent capabilities and contact-center channels in the target environment.

**Try it:** A current procedure permits replacements, yesterday's inventory export shows two pumps, and the live source is unavailable. What can Rosa's assistant tell the customer?

**Answer and reasoning:** It can explain the documented process and date of the last stock observation. Current availability is unknown. Escalate to inventory staff or create an approved follow-up task. Only the authorized inventory process can confirm a reservation.

## Testing, monitoring and release gates

Follow one test from the prompt through the business record. Use the evidence to decide whether to release and where to investigate when performance falls.

**Supporting sources:** [About agent evaluation in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-intro), [Design a testing strategy for your agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/sec-gov-phase4), [Automate testing and deployment of agents using pipelines in Power Platform](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/kit-automate-test-deploy), [Analyze agents using Agent Review Tool in Copilot Agent Kit](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/kit-agent-review-tool)

**Published objectives:**

- Recommend the process and tools required for monitoring agents
- Analyze backlog and user feedback of AI and agent usage
- Apply AI-based tools to analyze and identify issues and perform tuning
- Monitor agent performance and metrics
- Interpret telemetry data for performance and model tuning
- Recommend the process and metrics to test agents
- Create validation criteria of custom AI models
- Validate effective Copilot prompt best practices
- Design end-to-end test scenarios of AI solutions that use multiple Dynamics 365 apps
- Build the strategy for creating test cases by using Copilot

**Source-guide sections:** 8. Monitor, test, and tune AI-powered business solutions; Worked review: follow a finding to a test

![Turn a test requirement into a release decision](visuals/deploy-and-verify.svg)

**Diagram in words:** Required case — Choose the expected evidence → Expected behavior; Expected behavior — Run as the intended caller → Observed path and outcome; Observed path and outcome — Apply the agreed rule → Release decision

**Remember:**

- A prompt test assesses one model interaction. An end-to-end test follows the caller, approved action, and resulting business record across applications.
- Choose expected results before running tests. Keep critical access checks, missing results, and uncommon high-impact cases visible in the release decision.
- Use monitoring and feedback to locate the failing step before changing the prompt, model, or data.

**Try it:** All 39 completed tests passed, but 40 were required. The missing test checks another team's restricted record. What do you tell the release owner?

**Answer and reasoning:** The completed-test pass rate is 100 percent and execution coverage is 97.5 percent. Hold promotion. Find out why the restricted-access test did not run, correct the cause, then verify the required denial on the same candidate under the intended identity.

## Deployment and recovery

Separate what travels in the release from what must be set up in each environment. Rehearse recovery of both the assistant and business records it changed.

**Supporting sources:** [Establish an Application Lifecycle Management (ALM) strategy](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/alm), [Agent development lifecycle in Microsoft Foundry - Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/development-lifecycle), [Migrate from Agent Applications to the new Microsoft Foundry agent model - Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/migrate-agent-applications), [Create and manage Copilot Studio solutions](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-solutions-overview), [Add finance and operations knowledge to an agent](https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/copilot/tutorial-agent-knowledge)

**Published objectives:**

- Design the ALM process for data used in AI models and agents
- Design the ALM process for Copilot Studio agents, connectors, and actions
- Design the ALM process for Microsoft Foundry Agents Service
- Design the ALM process for custom AI models
- Design the ALM process for AI in Dynamics 365 apps for finance and supply chain
- Design the ALM process for AI in Dynamics 365 apps for customer experience and service

**Source-guide sections:** 9. Design ALM and environment strategy; Worked promotion: what moves and what must be rebound

![Promote a candidate and check the destination](visuals/promote-and-recover.svg)

**Diagram in words:** Versioned package — Bind in the target environment → Target connections and settings; Target connections and settings — Exercise real access paths → Allowed and denied records; Allowed and denied records — Check results before expanding → Limited rollout

**Remember:**

- A release names the candidate and external dependencies. Knowledge, tuning data and deployment settings each need a version, owner and recovery plan.
- A connection reference points to a target connection. An environment variable holds a deployment setting. Store secret material under separate access controls.
- Validate both an allowed record and a denied record with the target identity. A restored agent version leaves earlier business transactions in place.

**Try it:** The new assistant greets Rosa correctly in test, then reports stock from a development warehouse. How can you prove a correction reached the right environment?

**Answer and reasoning:** Correct the target connection and warehouse context. Query a synthetic stock record unique to the target and check that a restricted record stays inaccessible under the intended identity. Record the settings, results and candidate version before widening rollout.

## Permissions, approvals and audit evidence

Trace who may read, propose, approve and act. Make the people and controls accountable for each decision visible in a case review.

**Supporting sources:** [Security and governance - Microsoft Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-and-governance), [Configure data policies for agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention), [Responsible AI Transparency Report 2026](https://www.microsoft.com/en-us/corporate-responsibility/topics/responsible-ai/reports/transparency-report/), [Add SharePoint as a knowledge source](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-sharepoint)

**Published objectives:**

- Design security for agents
- Design governance for agents
- Design model security
- Analyze solution and AI vulnerabilities and mitigations, including prompt manipulation
- Review solution for adherence to responsible AI principles
- Validate data residency and movement compliance
- Design access controls on grounding data and model tuning
- Design audit trails for changes to models and data

**Source-guide sections:** 10. Design responsible AI, security, governance, risk, and compliance; Design human intervention as a real control; Validate residency and data movement

![Bind one approval to the permitted write](visuals/govern-reads-and-writes.svg)

**Diagram in words:** Current case and proposed task — Present exact terms to reviewer → Named reviewer's decision; Named reviewer's decision — Check freshness and scope → Rechecked values and permission; Rechecked values and permission — Apply and record one approved write → Case record and audit evidence

**Remember:**

- Check access at the data source and enforce write authority in the receiving application. Safety filters assess content and do not establish permissions.
- Tie approval to one operation, the proposed values, the case version, the reviewer and an expiry. Recheck material changes before execution.
- Document where data moves and who can access it. Protect model settings, tuning data, decision records and telemetry throughout their lifecycles.

**Try it:** Rosa approved a follow-up for pump A. The customer changes the case to pump B before the tool writes. May the assistant reuse the first approval?

**Answer and reasoning:** Pause, re-read the current case and present the revised proposal for approval. Record which case version and values the decision covers. The case service must still validate the caller and enforce one effect for the approved operation.

## Distinctions to explain without notes

Explain the guide’s thirteen distinctions aloud, apply the cost calculation in the service-case workshop, then recall the key terms from the opening.

**Supporting sources:** [Components of an agent architecture](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/architecture/components-of-agent-architecture), [Connect your agent to an existing Model Context Protocol (MCP) server - Microsoft Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent), [Measure agent business value and impact](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/agent-business-value-measure-impact), [Establish an Application Lifecycle Management (ALM) strategy](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/alm), [Security and governance - Microsoft Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-and-governance)

**Published objectives:**

- Assess the use of agents in task automation, data analytics, and decision-making
- Analyze whether to build, buy, or extend AI components for business solutions
- Interpret telemetry data for performance and model tuning
- Recommend the process and metrics to test agents
- Design audit trails for changes to models and data

**Source-guide sections:** 11. Architecture exercises; Exercise 13: Service-case release workshop; 12. Scenario checks and exam distinctions; Distinctions to explain without notes; Key terms and phrases

![Turn the case into a decision you can defend](visuals/distinctions-without-notes.svg)

**Diagram in words:** Process requirement — Name the owner and boundary → Architecture choice; Architecture choice — Decide what proves success → Observable outcome; Observable outcome — Recalculate and revisit the choice → Changed assumption

**Remember:**

- Name who initiates the task, who chooses the steps and what each system can do. Compare the options in the language of the case.
- Explain what signals establish model quality, business value, live health, evaluation results and accountability.
- Recalculate efficiency when accepted outcomes change, then explain which cost, permission or recovery evidence would change your recommendation.

**Try it:** Only 240 of 600 attempted cases meet the acceptance rule after seven days. The team used 7,200 credits. How does that compare with 20 credits per accepted case and a 60 percent acceptance rate in the earlier pilot?

**Answer and reasoning:** The new pilot uses 30 credits per accepted case and accepts 40 percent of attempts. Both measures worsen. Inspect comparable case mix, human correction effort and evidence of realized benefit before you decide whether or how to expand.

## Places to learn

The linked source guide and registered references are a curated starting point, not a complete list or a requirement to consume everything. This focused pack does not replace the complete guide or official objectives.
