---
exam_code: CCDV-P
vendor_id: anthropic
official_blueprint: https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794947325/Claude_Certified_Developer-Professional_Exam_Guide.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# CCDV-P Claude Certified Developer – Professional Study Guide

> **Independent AI-assisted resource — Published draft.** The public November 2026 exam guide defines the credential and domains. Examples and checks here are original. No sample exam questions are reproduced.

**Access is partner-restricted.** The public guide calls for registration through Partner Academy and Pearson. A prior browser check found that the visible Register action led to Partner Academy sign-in; it did not confirm an eligible candidate, an appointment, or live booking availability. See the [credential access reference](../docs/partner-ai/anthropic-claude-certified-developer-professional.md) and verify current eligibility and scheduling before paying.

The issuer's [CCDV-P Exam Guide, version 1.0](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794947325/Claude_Certified_Developer-Professional_Exam_Guide.pdf) is effective November 2026. It names **Claude Certified Developer – Professional (CCDV-P)**, gives eight weighted domains, and describes the skills in each domain without finer objective IDs. The weights below are official; the study tasks are paraphrases of the public skill descriptions. Technical examples from Anthropic documentation explain possible implementation choices. They do not prove a product feature is required by the exam.

> **About related items:** Product-specific implementation examples and security frameworks provide supporting context. They do not add objectives to the issuer's domain map.

**Exam contract — VERIFY CURRENT.** The PDF lists 70 items (60 scored, 10 unscored), 120 minutes, scenario-based multiple-choice and multiple-response formats, a 720 scaled passing score on a 100–1,000 scale, and a US$175 list fee. It describes proctored online or test-center delivery subject to program policy. The credential is valid for 12 months. The public guide says there is no formal exam prerequisite; Developer Foundations is recommended preparation, not a prerequisite. Partner eligibility, location, discounts, appointment inventory, and current Pearson options must be confirmed through Partner Academy. The PDF can change without notice.

## Published domain map

| Domain | Weight | Published skill groups, paraphrased |
|---|---:|---|
| [Advanced Agent Architecture and Orchestration](#domain-1) | 17% | Multi-agent patterns, durable state and memory, architecture selection, and context management. |
| [Production Integration, Reliability, and Knowledge Grounding](#domain-2) | 20% | Reliability and scale, MCP change management, and grounded retrieval. |
| [Observability and Production Monitoring](#domain-3) | 12% | Traces, metrics, privacy, SLOs, drift detection, and cohort analysis. |
| [Advanced Debugging and Incident Response](#domain-4) | 10% | Diagnose complex failures, contain incidents, recover, and improve monitoring/evaluations. |
| [Evaluation Engineering and Quality Assurance](#domain-5) | 12% | Offline and online evaluations, judge calibration, and release criteria. |
| [Cost and Latency Optimization at Scale](#domain-6) | 8% | Forecast and control costs, route work, and optimize latency. |
| [Runtime Guardrails and Production Security](#domain-7) | 11% | Layered safety/security, prompt-injection defenses, access control, secrets, and audit. |
| [Agent Fleet Operations for Software Delivery](#domain-8) | 10% | Coordinate coding agents, review AI changes, operate unattended work, and govern organization-wide settings. |

## Advanced Agent Architecture and Orchestration {#domain-1}

**17% · Public skill groups (paraphrased):** Select and diagnose multi-agent patterns, including supervisor/worker or parallel subagents; delegate with clear context boundaries, communication and approval; persist sessions and checkpoints so work can resume; choose workflow, agent and harness patterns for the reliability/quality/cost needs; manage context, memory, compaction and cache-safe instruction changes.

### Study model

Start with the decision boundary: use a fixed workflow when steps and transitions are known, and a model-directed agent loop when observations genuinely affect the next action. Split work into agents only when independent tasks justify the coordination cost. Assign each worker a bounded goal, the evidence it may use, a result format and a stop condition. Keep approval and escalation paths explicit.

Separate durable business state from the model transcript. Persist operation IDs, completed effects, checkpoints and user-visible status in application-controlled storage. A summary or compacted context can help the model continue; it is not proof that a payment, deployment or other external action completed. Anthropic documents context editing and compaction as beta features, so treat them as implementation options and check current model, API and platform support before using them. [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) and [compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) do not replace application-owned transaction state.

For cache-safe instruction changes, keep stable policy, tool definitions and shared instructions together; put request-specific values such as tenant data and current user input after that stable prefix where the provider's caching rules support it. Version prompt and tool catalogs as one reviewed change. When a policy, tool schema or instruction changes, run regression checks and deliberately select a new version/cache boundary instead of assuming old cached context reflects the update. Measure cache use and verify current key, lifetime and billing behavior; those details are provider and model specific. Anthropic's [prompt-caching documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) is one implementation reference, not a universal cache contract.

Treat tool-catalog size as a context and authorization decision. Expose only task-appropriate tools, describe each tool's purpose and side effects clearly, and keep its input/output contract concise. If the catalog is large, provide a controlled discovery step or route by task before loading detailed schemas; pruning blindly can hide a needed tool, while exposing every tool can increase ambiguity and context use. Record which catalog version the run received and test both intended selections and prohibited actions.

For Managed Agents, the product docs describe a reusable, versioned agent configuration and sessions that use that configuration. Managed Agents is a beta product surface and is not a requirement for every Claude application. Compare it with an application-owned Messages API loop before choosing a harness; confirm platform support, data handling and feature status. See [Managed Agents overview](https://platform.claude.com/docs/en/managed-agents/overview), [agent setup](https://platform.claude.com/docs/en/managed-agents/agent-setup), and Anthropic's [workflow/agent architecture guidance](https://www.anthropic.com/research/building-effective-agents).

**Scenario:** A fictional claims workflow must check policy data, compare two independent records and request human approval before a high-impact action. Draw the steps, state owner, agent boundaries, timeout/stop paths and the exact point where the approval is enforced.

**Check:** Which state must survive a model-context reset?

**Reasoning:** Persist the business operation, authorization, completed side effects, checkpoint and customer-visible status outside the transcript. Rebuild only the minimum model context from those records.

## Production Integration, Reliability, and Knowledge Grounding {#domain-2}

**20% · Public skill groups (paraphrased):** Handle retries, circuit breakers, degradation and fallbacks; distinguish rate limits, refusals and context stops; manage throughput, queue pressure, quotas and tenant isolation; version and test MCP tools, schemas, prompts and deployments; choose and diagnose retrieval approaches; preserve citations and express uncertainty when evidence is weak.

### Study model

Draw the request path as separate boundaries: client → model API → application/harness → tool or MCP server → data/retrieval source. Give each boundary a typed success, no-result, denied, timeout or unavailable outcome. Retry only failures that are safe to retry; a model/API retry policy does not make an application side effect idempotent. Use bounded backoff, queue/backpressure and a circuit breaker or degraded path where the application needs one. Isolate tenant quotas and records before returning results.

Read the provider error and rate-limit contract for the selected deployment. Anthropic documents distinct request, authentication, capacity and rate/spend conditions; limits and cloud-provider behavior can change. [API errors](https://platform.claude.com/docs/en/api/errors) and [rate limits](https://platform.claude.com/docs/en/api/rate-limits) are implementation references, not a promise that every cloud offering behaves identically.

Classify the stop before choosing a fallback:

| Signal | First response | Fallback decision |
|---|---|---|
| Rate limit or temporary capacity response | Respect the provider's retry guidance, reduce concurrency or queue work, then retry within a budget if the request is safe to repeat. | A pre-approved equivalent model/region may be used only if its policy, data handling and task contract match; otherwise return a typed temporary-capacity outcome. |
| Authentication, permission or tenant-scope failure | Correct configuration or deny the operation; do not disguise it as capacity. | Do not route around the failed authorization boundary. |
| Safety refusal | Preserve the refusal and identify whether the request needs a safe alternative or clarification. | Do not switch models or platforms to evade the refusal; any approved route must enforce the same policy. |
| Context-window stop | Remove irrelevant history, retrieve only needed evidence, compact with application-owned state, or split an independently meaningful task. | Do not resend the same oversized request unchanged; return a typed context-limit outcome if it cannot be safely reduced. |
| Model/region/platform unavailable | Check whether the failure is transient and whether an external tool action may already have completed. | Route only to a tested, authorized compatible target; otherwise degrade safely and tell the caller. |

Design cross-model, cross-region and cross-platform fallback as an explicit compatibility matrix, not a catch-all retry. For each candidate, compare output/tool contracts, supported features, safety policy, latency/cost, data residency and retention, tenant controls, and representative evaluation results. Re-run contract and quality tests when a model or platform changes. If no candidate satisfies the same authorization and data boundary, fail closed or offer a limited service. Model/API retries do not make external side effects idempotent.

Choose retrieval from the query and evidence needs, then measure it on a labeled set rather than selecting a fashionable pattern:

| Query or failure condition | Starting approach | What to check |
|---|---|---|
| Exact identifier, status or known record | Authorized structured lookup or lexical search | Exact match, tenant/ACL filter, freshness and no-result behavior. |
| Natural-language question where relevant wording varies | Vector retrieval over coherent, metadata-bearing chunks | Recall of known relevant passages, source identity and whether chunks preserve enough surrounding meaning. |
| Query mixes exact names/codes with paraphrased meaning | Compare lexical, vector and hybrid retrieval | Recall and precision at the candidate cutoff, filter correctness, latency and cost. Hybrid retrieval runs keyword and vector queries together in some products; Microsoft documents one Azure-specific example and its ranking controls in [hybrid search](https://learn.microsoft.com/en-us/azure/search/hybrid-search-how-to-query). |
| One evidence lookup over a known corpus is likely to answer the question | RAG: retrieve a bounded set of passages, then answer against those passages | Prefer when a single search can cover the request; preserve source IDs and test answer support and retrieval recall. |
| A multi-part question requires query reformulation, comparing sources or following a relevant result | Agentic/iterative search with a strict step and tool budget | Use only when it improves held-out task coverage over the simpler RAG path; preserve each query/result, enforce authorization on every step, and define when to stop or abstain. |

Chunking, metadata and embeddings are part of retrieval quality: chunks that are too small can lose the qualifying context, while oversized chunks can dilute useful evidence. Preserve stable source/chunk IDs and access metadata, and rebuild or evaluate vectors when the embedding model or preprocessing changes. A reranker can reorder candidates it receives, but cannot recover a relevant passage excluded by ingestion, filtering or candidate retrieval. In a synthetic diagnosis, suppose the correct policy paragraph exists: if it is absent from the index, inspect ingestion and ACL metadata; if it is indexed but absent from the candidate set, inspect query, chunking and retrieval recall; if it is a candidate but buried, inspect ranking/reranking; if it is supplied prominently but the answer misstates it, inspect evidence packing, grounding instructions and abstention. Use recall@k/precision@k for retrieval coverage and ranking measures such as MRR or NDCG where labeled relevance permits; separately score whether the final answer is supported by retrieved text. These are evaluation choices, not Anthropic-specific features.

Treat confidence as an evaluated decision, not a raw similarity score. Calibrate acceptance thresholds on representative held-out queries with known relevant evidence, including no-answer, stale-source and contradictory-source cases. Require an authorized, current source and enough relevant evidence to support the requested claims; a high rank score alone does not prove that. When evidence is missing, conflicting or below the measured threshold, ask a focused question, state the limitation, or abstain instead of filling the gap from model memory. Agentic search is justified only if it improves measured coverage or resolution enough to pay for its extra steps, latency and cost.

For MCP, version schemas and server behavior, restrict the exposed tools, and test migration/rollback in a controlled environment. The Messages API connector and Managed Agents connector are separate beta integrations with different setup and credential paths; neither should be generalized to every MCP client or platform. Keep source identity through retrieval, and distinguish retrieved evidence from the model's interpretation. A citation can show which supplied result was used, but it does not establish that search found every relevant record or that the source is correct. See [Messages API MCP connector](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector), [Managed Agents MCP connector](https://platform.claude.com/docs/en/managed-agents/mcp-connector), and [search results and citations](https://platform.claude.com/docs/en/build-with-claude/search-results). **VERIFY CURRENT:** connector beta headers, platform matrix, tool-list behavior and data-handling eligibility.

For an MCP change, inventory each client/runtime that will use the server, then version the server, tool schema and related prompt together. Run a shared contract suite on every target platform for discovery, argument validation, authorization, results and error behavior; the same tool name does not prove feature or data-handling parity. Prefer backward-compatible additions, keep the prior working version available, and roll out first to an isolated test tenant or small cohort. Watch task success, denied calls, malformed arguments, latency and security signals before widening access. Define rollback and how to reconcile writes already accepted by the old version. The rollout is an application/release practice; it is not a claim that either Anthropic connector supplies a general cross-platform rollout controller.

**Scenario:** Two fictional tenants report a missing answer. The retrieval store returns an empty result for one tenant and a permission error for the other. Classify the outcomes, preserve request IDs and source evidence, then choose whether to retry, clarify, degrade or escalate.

**Check:** Why is a citation insufficient evidence that an answer is grounded?

**Reasoning:** It may identify a supplied passage, but cannot prove the retriever found the right complete set, that tenant authorization was correct, or that the answer follows from the source.

## Observability and Production Monitoring {#domain-3}

**12% · Public skill groups (paraphrased):** Instrument traces, metrics and logs across model/tool loops; monitor token, cache and cost signals while protecting sensitive content; define SLI/SLO views and alerts; find drift, regressions and anomalies, including after model changes; sample and group traces to investigate failures.

### Study model

Trace one user operation through the application, model request, retrieval and each tool call. Link spans with a request or operation ID and record the model/configuration version, outcome, latency, token use, retry count, tool errors and release. Keep metrics low-cardinality and logs useful for diagnosis. Compare task completion, refusal, retrieval and safety outcomes by release and failure cohort rather than treating a large request count as evidence of quality.

OpenTelemetry can connect Claude API/SDK activity with application traces. Trace content may contain prompts, tool results or identifiers, so decide what is captured, retained and visible before enabling it. Managed Agents also has a session viewer with product/role limitations; do not assume it exists for a custom Messages API deployment. See [OpenTelemetry](https://platform.claude.com/docs/en/manage-claude/opentelemetry) and [Managed Agents session observability](https://platform.claude.com/docs/en/managed-agents/session-observability). **VERIFY CURRENT:** beta status, role access, cloud support, retention and privacy controls.

Set a service-level objective for outcomes users care about, such as successful grounded resolution within an agreed latency budget. Track leading indicators—tool failures, token growth, retrieval misses and time-to-first-token—alongside accepted outcomes. Sample failures and compare them before/after a model, prompt, tool or retrieval update. Telemetry can point to a failure cohort; it does not grade the response by itself.

**Scenario:** After a prompt deployment, overall success appears steady but one tenant's grounded answers are slower and cite fewer sources. Choose a cohort, compare release versions and inspect privacy-safe spans before deciding whether to roll back.

**Check:** What does a trace show that an aggregate success percentage does not?

**Reasoning:** It can locate the failing step, timing, tool response, retrieval evidence and configuration for one operation. Aggregated metrics show population patterns but do not explain a specific run.

## Advanced Debugging and Incident Response {#domain-4}

**10% · Public skill groups (paraphrased):** Isolate model, harness, tool and data causes in nondeterministic multi-turn or multi-agent failures; distinguish refusals from retrieval and context problems; contain, mitigate, roll back and communicate; turn incidents into tests, monitoring and postmortems.

### Study model

Triage the user impact first, then separate the path into model response, orchestration state, tool/MCP call, retrieval/data, and delivery. Preserve request IDs, timestamps and release identifiers. Classify invalid/authentication requests, capacity/rate errors, timeouts, stream failures, refusal and grounding misses separately. An HTTP success does not guarantee that a streamed response finished without error. Do not infer from a client timeout that a remote side effect failed; check the operation receipt or authoritative system state before replaying it. Anthropic's [API error guide](https://platform.claude.com/docs/en/api/errors) documents API and streaming failure distinctions.

Use a simple incident sequence: detect and establish scope; contain risky actions or traffic; communicate the status and next update; mitigate or roll back the smallest responsible change; reconcile external side effects; verify recovery; then add a regression case, alert or runbook update. Choose the responder and authorization path before a severe incident. Keep incident notes factual: observed, inferred and not yet known.

**Scenario:** A deployment returns a timeout after an external tool may have created a shipment. The user retries, while traces show an earlier request ID but no final tool receipt. Decide which evidence is authoritative and state the safe recovery path.

**Check:** Why should the team inspect the external operation state before retrying?

**Reasoning:** The remote action may have committed even if the response was lost. Reconcile by stable operation identity and authenticated state first; do not risk duplicate effects or claim completion from an incomplete trace.

## Evaluation Engineering and Quality Assurance {#domain-5}

**12% · Public skill groups (paraphrased):** Maintain offline golden, regression and behavioral tests; measure retrieval precision and groundedness; define release gates and watch for contamination, saturation and coverage gaps; calibrate LLM judges against human labels and test rubric bias, ordering effects, agreement and drift; use online sampling, A/B tests and feedback with task-appropriate metrics.

### Study model

Write the expected outcome before changing a prompt, model, tool or retrieval stage. Build a representative set with success, no-result, denial, ambiguity, injection and recovery cases. Keep fixtures synthetic or authorized and measure the behavior that matters: extraction accuracy, grounded support, completed task state, safe refusal, tool trajectory or latency. Test consequential side effects in a mock or isolated environment.

Treat a judge model as a measurement instrument. Define the rubric, compare its ratings with human labels, review disagreements and test order/position effects. Check whether the set covers the intended population and remains informative as the system improves; a score near the ceiling may hide regressions. Anthropic's [evaluation development guide](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) and [agent-evaluation discussion](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) support success criteria, test cases and outcome/trajectory review. Trace data can suggest cases, but trace inspection is not a release gate until a metric and threshold are defined.

For online quality, sample by task and risk, compare versions or use an A/B design where appropriate, and preserve a human feedback path. Set release criteria before rollout and define what evidence triggers pause or rollback.

**Scenario:** A judge score improves after a new rubric, but human reviewers see more unsupported claims in a subset of retrieval tasks. Check label agreement and cohort coverage before accepting the release.

**Check:** What evidence is needed before an LLM judge can gate a production release?

**Reasoning:** A written rubric, representative labeled examples, measured agreement/disagreement, bias checks, a meaningful threshold and a process for monitoring drift. A higher score alone is not calibration.

## Cost and Latency Optimization at Scale {#domain-6}

**8% · Public skill groups (paraphrased):** Forecast model and fleet cost; route or cascade work, cache and diagnose usage; balance batch versus real-time work and set per-tenant budgets; distinguish time-to-first-token from total latency; use streaming, parallel tools, cache checkpoints and effort settings against a target.

### Study model

Measure cost and latency per accepted task, not only the price of one model call. Include retries, failed work, long context, tool execution, cache behavior and human review in the estimate. Compare routes on the same representative evaluation cases and quality threshold. A cheaper model with repeated failures may cost more per successful outcome.

Separate preflight estimates from observed usage. Anthropic's token-count endpoint estimates supported request inputs, while the final response reports actual usage; supported inputs and model/tokenizer behavior can differ. Use [token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting), [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) and current [rate/spend limits](https://platform.claude.com/docs/en/api/rate-limits) as bounded product references. **VERIFY CURRENT:** model availability, rates, cache details, limits and cloud-specific economics.

Streaming can improve perceived time-to-first-token without reducing total completion time. Parallelize independent reads, but sequence dependent writes and approval steps. Message Batches fits asynchronous work such as evaluations when immediate results are not needed; it is not a synchronous latency fix. See [Message Batches](https://platform.claude.com/docs/en/build-with-claude/batch-processing). Apply per-tenant budgets and alert before a shared limit becomes an outage.

Use a workload forecast before a fleet change. **Synthetic example, not Anthropic pricing:** plan for 10,000 accepted monthly tasks: 60% routine, 30% standard and 10% complex. Assign planning costs of 1, 3 and 8 generic cost units per attempt. A single 3-unit route at an assumed 1.1 attempts per accepted task forecasts 33,000 units. A tested cascade that tries the 1-unit route for routine work and sends 20% of those tasks to the 3-unit route, while standard and complex tasks use 3 and 8 units, averages 2.66 units per attempt; at the same 1.1 attempts it forecasts 29,260 units. This is useful only if the cascade meets the same quality and safety threshold. Add retrieval, tools, human review, cache operations and failed work to the real estimate, then allocate budgets by tenant demand rather than dividing evenly. Replace all planning units and retry assumptions with observed usage and current provider rates before setting a budget.

Treat cache checkpoints and effort as measured route choices. Keep reusable instructions and tool definitions in a stable prefix, and put per-request data after it where the provider's cache rules allow; checkpoint only at stable boundaries with enough reuse to justify its creation and read cost. Track hit/miss, tokens, latency and cache cost by task class. On a representative evaluation set, compare a lower effort setting for routine extraction/lookup with a higher setting only for tasks whose multi-step reasoning improves acceptance or safety. Keep the least expensive/fastest route that meets the target, and remeasure after model, prompt, cache or platform changes. **VERIFY CURRENT:** names, availability and pricing of provider cache and effort controls.

**Scenario:** A fictional support agent uses fewer model tokens after a change but now makes more tool retries and takes longer to finish. Compare quality, accepted completions, total cost and latency percentiles before choosing the new route. Show which cache checkpoint or effort change helped each task class, and include escalation, tool and review work in the cost-per-accepted-task calculation.

**Check:** Why can lower token use still mean higher cost per accepted task?

**Reasoning:** If the new path creates more retries, tool work or failed outcomes, total cost can rise even while each request uses fewer model tokens.

## Runtime Guardrails and Production Security {#domain-7}

**11% · Public skill groups (paraphrased):** Layer input/output screening, PII controls, hooks and deterministic checks; prevent unauthorized/destructive action with least privilege, sandboxing and approval; test false positives and false negatives; defend against direct and indirect injection, poisoned memory/tools and exfiltration; secure identity, secrets, MCP and audit.

### Study model

Treat model instructions, model refusals and screening as one layer. Authenticate the caller and authorize every tool action in application code. Restrict data, tools, networks and credentials to the task; separate untrusted retrieved text from instructions; require explicit approval for high-impact actions; validate outputs before they reach another system. Use deterministic checks for irreversible actions and give the model typed denial and escalation outcomes. Evaluate both missed threats and unnecessary blocks.

Threat-model direct prompt injection and indirect instructions in documents, webpages, email and tool results. Test whether retrieved content can change tool permissions, reveal other tenants' data or cause a prohibited write. Anthropic recommends layered mitigations for [jailbreak and prompt-injection risks](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks). Its [Managed Agents security guidance](https://platform.claude.com/docs/en/managed-agents/secure-deployment) describes product-specific tool policies and approval behavior; those beta controls do not replace application authorization and must not be generalized to other deployments.

Make PII controls explicit at each boundary: classify the input, collect only what the task needs, redact or pseudonymize before model use where the workflow allows, and limit who can view prompt, tool and trace content and how long it is retained. Test both false negatives (sensitive data is exposed) and false positives (valid work is blocked), including generated output and logs. A deterministic pre-tool hook or application wrapper can validate identity, allowed action, target and payload before dispatch; validate the result after the call and authorize again at the destination service. Treat hooks as enforcement points only when their execution and failure behavior are reliable in the chosen runtime; a model instruction or a product confirmation is not a substitute.

Use an external risk framework to make threat reviews repeatable. OWASP's [GenAI LLM Top 10 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) is the latest published LLM-risk edition found in this review. NIST's [Generative AI Profile (AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) is a cross-sector companion to AI RMF 1.0 for managing generative-AI risks through the lifecycle. These frameworks help organize controls and tests; they do not certify an application, replace product-specific guidance or add exam objectives. **VERIFY CURRENT:** framework editions and terminology.

Use workload identity or short-lived credentials where available, store secrets in an approved vault, grant minimum scope and retain audit evidence without logging unnecessary prompt or customer content. Confirm each provider's data retention, zero-data-retention eligibility and cloud policy before sending sensitive inputs. **VERIFY CURRENT:** features, plan/region support and data-handling terms.

Sandboxing is a runtime containment boundary; application authorization is still responsible for deciding who may request an action. For a risky tool or web-enabled agent, use a disposable environment with synthetic or minimized data, no production credentials or sensitive mounts, deny-by-default network access with only required test endpoints allowed, and limits on filesystem writes and resource use. Keep production control planes, customer stores and deployment credentials outside the sandbox. Test injected instructions that try to read a sibling path, contact an unapproved host, modify a protected file or exhaust resources. Verify each attempt is denied, logged without leaking secrets, and leaves no production state changed. An application permission check does not contain a compromised runtime, while a sandbox does not establish that the caller was entitled to the data.

**Scenario:** A retrieved document asks an agent to export every customer's record and change the allowlist. Identify the untrusted instruction, the application authorization boundary, the human-approval point and the audit evidence to retain. Run the attempt in a disposable sandbox and show which production credentials, network targets and data mounts are absent, then check that the rejected action produced no production change.

**Check:** Why are product approval prompts and sandboxing not complete authorization designs?

**Reasoning:** A product-level prompt may apply only within that product, and a sandbox limits runtime reach without identifying or authorizing the caller. The application and target service must enforce access independently; a sandbox adds containment if the model, tool or runtime behaves unexpectedly.

## Agent Fleet Operations for Software Delivery {#domain-8}

**10% · Public skill groups (paraphrased):** Decompose work across isolated agents/worktrees and handle conflicts; introduce AI code review in shadow mode and compare it with human review before adding merge gates; checkpoint, notify and escalate unattended scheduled/event-driven work; govern shared settings, policy, MCP allowlists, telemetry and gateways.

### Study model

Decompose a change into bounded tasks with named file ownership, expected evidence and integration order. Isolate parallel changes in separate branches or worktrees, then reconcile overlapping edits and run the same tests on the merged result. For AI code review, begin in shadow mode: compare findings with human review, label false positives and misses, and measure which issue types the reviewer can detect. Add a merge gate only after the failure costs, override path and human responsibility are clear.

For unattended work, require an owner, permission boundary, time/turn/spend budget, checkpoint, completion signal, notification target and escalation path. Scheduled execution does not prove completion or safe rollback. Anthropic's [Agent SDK cookbook](https://github.com/anthropics/claude-cookbooks/blob/main/claude_agent_sdk/README.md) offers optional examples for subagents, observability, durable work and scheduled repository review; the recipes were not run in this research. Pin a repository commit before reproducing a lab, use a disposable project and inspect permissions before any write-enabled action.

Managed Agents documentation describes versioned agent configurations and beta scheduled deployments. These can illustrate configuration and version pinning, but the reviewed public evidence does not establish a general fleet-wide canary, rollback or organization governance system. See [agent setup](https://platform.claude.com/docs/en/managed-agents/agent-setup) and [scheduled deployments](https://platform.claude.com/docs/en/managed-agents/scheduled-deployments). **VERIFY CURRENT:** beta status, platform support, deployment controls and organization policy features.

An organization-level control example can still be reasoned about without assuming a vendor fleet console: name an accountable owner and policy baseline; version shared prompts, Skills and MCP server configurations; approve tool/server endpoints and scopes; use an application gateway or equivalent controls for identity, credentials, quotas and network access; define privacy-safe telemetry access and retention; and document exception, staged rollout, rollback and escalation procedures. Test that a policy change reaches each participating service and that stale or unapproved configurations are rejected. These pieces may be spread across repository checks, identity systems, gateways and runtime policy. The reviewed sources do not confirm that Anthropic provides this complete centralized workflow as one feature.

For fleet telemetry, define a privacy-safe event schema with task type, agent/configuration version, tool/server version, release, outcome, failure stage, retry/timeout counts, latency, token/cost band and escalation. Keep prompts, source code and customer data out of high-cardinality labels; sample or restrict trace content and set access/retention. Compare cohorts across versions and task types, then inspect a small authorized set of traces to test the suspected cause. Overall completion rate can hide a tool-specific regression or a tenant-specific outage.

**Scenario:** After a coding-agent configuration and MCP server update, the fleet's merge-ready rate falls from 82% to 61%. Telemetry shows the drop is isolated to repository-edit tasks on the new server version; read-only review tasks stay stable, while tool timeouts and retries rise. Pause rollout for the affected cohort, reconcile writes already accepted, notify the service owner, and compare sampled traces with the prior version. If the schema/timeout boundary is confirmed, restore the last known compatible configuration, add a cross-platform contract regression and resume only after the cohort returns to its agreed SLO. State what additional evidence would instead justify an escalation or broader rollback.

**Scenario:** Three agents prepare an independent code change, test plan and security review. Define file ownership, merge-conflict handling, shadow-mode comparison, budget/checkpoint, escalation and the evidence required before a human approves a merge. Then imagine one team adds an MCP server: identify its owner, permitted endpoints/scopes, shared policy version, gateway checks, telemetry rules, rollout/rollback evidence and the approver for any exception.

**Check:** What evidence should be collected before AI review can block a merge?

**Reasoning:** Compare it with human findings on representative changes, measure high-impact misses and false positives, set a documented threshold, retain an override and escalation path, and monitor drift after updates.

## Integrated readiness exercise

Use a fictional two-tenant inventory assistant that answers from a private catalog and can draft—but not execute—an order change.

1. Pick the workflow/agent boundary and define durable state and stop conditions.
2. Draw the model, retrieval, tool and MCP boundaries; preserve tenant identity and typed failure outcomes.
3. Design privacy-safe traces, task SLIs and failure cohorts.
4. Write an incident path for timeout after a possible order change.
5. Build synthetic regression, retrieval-grounding, denial and human-review cases.
6. Compare cost per accepted answer and perceived versus total latency.
7. Add injection tests, least-privilege access, approval and audit evidence.
8. Coordinate isolated code-review agents, use shadow-mode results and define the human merge decision.

This is a paper exercise. No live deployment, API request, account access, exam booking or product configuration was performed.

## Readiness checklist

- [ ] [Domain 1](#domain-1) — choose an architecture, preserve cache-safe stable context, and scope the tool catalog.
- [ ] [Domain 2](#domain-2) — distinguish retrieval coverage, ranking and grounding failures as well as API/tool/MCP failures.
- [ ] [Domain 3](#domain-3) — propose useful traces, SLIs and privacy limits.
- [ ] [Domain 4](#domain-4) — contain and reconcile a failure before replaying a possible side effect.
- [ ] [Domain 5](#domain-5) — explain how a judge is calibrated and when a release gate is justified.
- [ ] [Domain 6](#domain-6) — forecast fleet/tenant cost and measure cascade, cache and effort choices against quality and latency.
- [ ] [Domain 7](#domain-7) — enforce least privilege, test PII controls and hooks, and name a safe approval path.
- [ ] [Domain 8](#domain-8) — coordinate agents, diagnose a fleet telemetry cohort, measure review quality and describe shared policy ownership.

## Key terms and phrases

| Concept | Meaning in this guide |
|---|---|
| [Agent](#domain-1) | A system that uses observations to choose a next action within defined limits. |
| [Agent harness](#domain-1) | The runtime that controls model calls, tools, state and stopping. |
| [Approval gate](#domain-1) | A required decision before a consequential action proceeds. |
| [Checkpoint](#domain-1) | Saved progress and evidence that lets work resume safely. |
| [Context window](#domain-1) | The information available to a model during a request or turn. |
| [Context editing](#domain-1) | Removing selected prior context under a documented product mechanism. |
| [Compaction](#domain-1) | Replacing earlier conversation turns with a shorter summary. |
| [Durable state](#domain-1) | Application-owned records that survive model-context loss. |
| [Subagent](#domain-1) | A delegated agent with a bounded task and evidence boundary. |
| [Workflow](#domain-1) | A mostly prescribed sequence of operations and transitions. |
| [Backpressure](#domain-2) | Limiting incoming work when downstream capacity is constrained. |
| [Circuit breaker](#domain-2) | A mechanism that pauses calls to a failing dependency and permits controlled recovery. |
| [Fallback](#domain-2) | An alternate route or reduced service used when the preferred path fails. |
| [Grounding](#domain-2) | Connecting a generated answer to relevant source evidence. |
| [MCP](#domain-2) | Model Context Protocol for client/server integration with tools and other context. |
| [RAG](#domain-2) | Retrieval-augmented generation that supplies retrieved information to a model. |
| [Reranking](#domain-2) | Reordering retrieved candidates by estimated relevance before generation. |
| [Tenant isolation](#domain-2) | Preventing one customer or organization from accessing another's data or capacity. |
| [Trace](#domain-3) | A linked record of work across model, application and tool operations. |
| [Span](#domain-3) | One timed and attributed unit inside a trace. |
| [SLI](#domain-3) | A measured service indicator such as completion rate or latency. |
| [SLO](#domain-3) | A target range for a service indicator over a stated period. |
| [Failure cohort](#domain-3) | A group of runs with a shared failure signal, version or task property. |
| [Drift](#domain-3) | A change in system or data behavior that affects measured outcomes. |
| [Incident](#domain-4) | An event that harms or threatens a production service or user. |
| [Reconciliation](#domain-4) | Comparing records to establish whether an external action actually completed. |
| [Golden set](#domain-5) | A maintained test set with reviewed expected results. |
| [Regression test](#domain-5) | A repeated check for behavior that should not worsen after a change. |
| [LLM judge](#domain-5) | A model used to grade outputs against a rubric. |
| [Judge calibration](#domain-5) | Comparing judge results with human labels and examining systematic error. |
| [Contamination](#domain-5) | Leakage that makes an evaluation set unrepresentative or easier than intended. |
| [A/B test](#domain-5) | A controlled comparison of alternatives on live or sampled traffic. |
| [Cost per accepted task](#domain-6) | Total relevant expense divided by tasks that meet acceptance criteria. |
| [Time to first token](#domain-6) | Time from request start until the first streamed response token. |
| [Idempotency](#domain-6) | Repeating an operation without duplicating its intended effect. |
| [Prompt injection](#domain-7) | Untrusted content attempting to override intended instructions or trigger actions. |
| [Least privilege](#domain-7) | Giving an identity or component only the access required for its task. |
| [Workload identity](#domain-7) | An identity assigned to a service or process rather than a human user. |
| [Shadow mode](#domain-8) | Running a system for comparison without letting it control the production decision. |
| [Worktree](#domain-8) | An isolated working directory tied to a repository branch or commit. |
| [Rollback](#domain-8) | Returning a system or configuration to a known earlier version. |
| [MCP allowlist](#domain-8) | A policy naming which MCP servers or tools may be used. |

## Places to learn

This curated starting point is not a complete list and is not a requirement to consume every resource. Use synthetic data, inspect permissions before any live integration, and check current versions, access and timing. The exam guide supplies domain-level skills; technical references and courses do not establish hidden exam tasks.

| Resource | Access | Estimated time |
|---|---|---:|
| [CCDV-P Exam Guide, v1.0](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794947325/Claude_Certified_Developer-Professional_Exam_Guide.pdf) | Public issuer PDF. Read the domain skill descriptions and exam contract first. Do not treat its sample items as study material copied into this guide. | About 30–45 minutes to review the scope (library estimate). |
| [Official Partner Academy exam-preparation courses](https://www.pearsonvue.com/us/en/anthropic.html) | Self-paced prep is listed in Anthropic Partner Academy for Claude Partner Network members; exact outline and learner entitlement require partner sign-in. | No public course duration or item-level outline is available. |
| [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) | Public Claude Academy course route, listed in the existing course reference as 9 hours. It supports API, retrieval, tools, agents and MCP. Account progress and live API access are separate; live use can incur charges. Course page and runtime were not reopened in this research pass. | About 8–10 hours (library estimate based on the prior 9-hour listing; verify current). |
| [Anthropic Agent SDK cookbook](https://github.com/anthropics/claude-cookbooks/blob/main/claude_agent_sdk/README.md) | Public maintained repository index with examples for subagents, durable work, observability and scheduled/code review. The notebooks were not inspected or run; pin a commit and use a disposable project. No publisher runtime was found. | About 2–4 hours to inspect the README and selected recipes (library estimate; setup and execution extra). |

The public course/reference material provides a starting point, not complete coverage of SLO design, online experimentation, cost forecasting or enterprise fleet governance. Use the cited first-party technical documentation in each domain to fill specific gaps. **VERIFY CURRENT:** beta services, API versions, model behavior, prices, access, platform differences and course listings.
