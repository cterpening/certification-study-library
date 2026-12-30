---
exam_code: AB-400
vendor_id: microsoft
official_blueprint: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-400
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: source-validated
last_verified: 2026-12-20
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-20
---

# AB-400 Extending Microsoft Power Platform Solutions with Code and AI Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** Microsoft’s [official blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-400) is authoritative. Sources and objectives checked December 20, 2026. The exercises are original proposals. Expected results are provided for self-checking. No live product lab was performed.

**Current scope.** The [AB-400 guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-400) was updated November 20, 2026 and provides no separately dated effective heading. Use this outline for the [Power Platform Developer Associate award](https://learn.microsoft.com/en-us/credentials/certifications/power-platform-developer-associate/). PL-400 is its [retired predecessor](../docs/CERTIFICATION-LIFECYCLE.md). **VERIFY CURRENT** before booking. Microsoft lists English, 100 minutes, Pearson VUE and a 12-month renewal frequency for the award. Check the live language and accommodations for your appointment.

## How to use this guide

A field technician submits a warranty claim. The dispatcher wants a clear form, a reliable credit limit, an AI summary of service history and a single replacement order in an external warehouse. A user can also create claims by API. Decide where each rule belongs before choosing components.

For a first pass, sketch the request from click to warehouse confirmation. Then trace what happens when a user loses access, a component is deployed to test, or the warehouse accepts a request but its response is lost. Work in a disposable environment with synthetic records, no production connectors and no real orders. Expect to use JavaScript or TypeScript, C#, Dataverse, OAuth, cloud flows and solution tooling. These are preparation skills. Consult the credential page for formal eligibility.

> **About related items:** A related item adds practical context beyond the explicit tasks. Use it to understand the example. Only Microsoft defines the exam scope.

## Objective map

| [Microsoft domain](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-400) | Skills to demonstrate | Evidence |
|---|---|---|
| Build Microsoft Power Platform solutions, 15–20% | Choose architecture, components and ALM | Decision log and clean import |
| Extend the user experience, 25–30% | Model-driven events, PCF, code app development and operation | Trace UI state, permissions and performance |
| Extend Microsoft Power Platform, 35–40% | Plug-ins, APIs, Functions, flows, workflows and custom agents | Show transaction, identity and failure boundaries |
| Develop integrations, 10–15% | Events, data synchronization and custom connectors | Replay a delivery without a second order |

## Build Microsoft Power Platform solutions

### Decide which component owns each decision

| Request | Starting choice | Test the boundary |
|---|---|---|
| Capture a serial number and show a warning | Standard column and form rule, then scripting for richer interactions | Can a direct API request bypass the warning? |
| Enforce an approved credit limit | Deterministic server validation in the [Dataverse pipeline](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/event-framework) | Test two channels and a stale client |
| Display an equipment record owned elsewhere | Evaluate a virtual table for live external rows or a connector for operations | Test provider capabilities, availability and authorization |
| Keep transactional claims and high-volume device observations | Start with a standard table for claims. Evaluate elastic storage for observations with a distinct retention and access pattern | Confirm feature and transaction requirements before choosing the table type |
| Draft a summary and suggest next steps | Ground a model in permitted service records | Compare two runs and inspect citations. A suggestion cannot set the credit limit |
| Send a replacement order | A durable request, asynchronous consumer and business key | Replay the same message after a timeout |

Use the [architecture objectives](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-400) as a checklist. First try existing capability. Add a reusable PCF control for a specialized input, a web resource for client logic, a generative page for a tailored page experience or a code app when the team needs control of the whole interface. For a conversation, consider an interactive agent. For an embedded result supplied through a tool, evaluate an MCP app widget and confirm host support. Compare Copilot Studio for managed authoring and workflows with Foundry when a code team needs to own orchestration, tools and evaluation.

Draw the caller for each arrow. Authentication establishes a principal. Authorization decides whether that principal can read this claim or invoke the action. Check environment access, security role privileges, business unit depth, team membership and row sharing. Then inspect Managed Environment settings and connector data policies. Sharing a row cannot repair a prohibited connector pairing. A maker who sees all cases is a weak test for a field technician.

### Deliver a solution across environments

Package the table, app, custom API, plug-in assembly and registered steps with dependencies. Keep the warehouse endpoint in an [environment variable](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/use-environment-variables) and use a connection reference for the authenticated connection. Validate both after import. Keep secrets out of client bundles and exported settings.

Use a development solution, source control and repeatable builds. In [Power Platform pipelines](https://learn.microsoft.com/en-us/power-platform/alm/platform-host-pipelines), verify host, stages, target access and approval ownership. Personal pipelines cannot be extended. For [governed extensions](https://learn.microsoft.com/en-us/power-platform/alm/extend-pipelines), use a custom host. On a delegated stage, a preapproval step can check target connection settings. Completing it still leaves the authorized approval outstanding. Test timeout handling and record which identity performs deployment. If a team owns Azure DevOps CI/CD, use [Power Platform Build Tools](https://learn.microsoft.com/en-us/power-platform/alm/devops-build-tools) to automate export, unpack, checks, packaging and import. Promote the same tested artifact. A successful import does not prove a step fires or a connector points to test.

**Failure drill.** A label appears unchanged after upgrade. Inspect component dependencies and [solution layers](https://learn.microsoft.com/en-us/power-platform/alm/solution-layers-alm) before republishing. Determine the effective value and whether a local customization or component merge explains it. Back up changes before considering removal. Test with a non-maker account, retain the prior artifact and plan data recovery separately.

## Extend the user experience

### Model-driven forms and commands

Use the [Client API](https://learn.microsoft.com/en-us/power-apps/developer/model-driven-apps/clientapi/reference). Register a named handler on the form or attach it in code with a clear removal strategy. Avoid double registration. Pass execution context, obtain form context and read the relevant attribute. For example, this original form handler assumes a numeric column named cr_amount and a configured event that passes execution context.

```javascript
function checkClaim(context) {
  const form = context.getFormContext()
  const amount = form.getAttribute("cr_amount")?.getValue()
  const id = "claim.amount"
  if (amount != null && amount < 0) {
    form.ui.setFormNotification("Review the negative credit.", "WARNING", id)
  } else {
    form.ui.clearFormNotification(id)
  }
}
```

Register on load and amount change. Test null, negative and corrected values. A stable notification ID lets the handler remove its own message. For related rows, query only needed columns via Xrm.WebApi and check that the selection is still current when the promise resolves. Use a command formula in Power Fx for a supported simple action, or JavaScript for richer navigation and confirmation dialogs. Always recheck authorization and amount at the server.

### Reusable controls

A [PCF standard control](https://learn.microsoft.com/en-us/power-apps/developer/component-framework/reference/control) declares input or bound properties and required features in its manifest. Initialize the container and listeners in init. Render current values, dataset changes and dimensions in updateView. On a user edit call notifyOutputChanged, then expose the bound value through getOutputs. Remove listeners and timers in destroy. Avoid notifying on every render or you may create a feedback loop.

Package the component in a solution, import it and bind it to a compatible field. For a barcode reader, check Device capability in the target host, offer manual entry and use the supported utility and Web API surfaces for lookup and retrieval. Test denied permission, missing metadata, a narrow screen and a slow lookup. **VERIFY CURRENT** for host support.

### Build and operate a code app

1. Configure the target environment and [Dataverse connection](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/connect-to-dataverse). Inspect table metadata for logical names, types and required columns. Generate the data service and request a small projected page. Show an explicit empty state and a separate permission error.
2. Use a [function or action](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/add-dataverse-action-function) according to the operation contract. Separate a read-only eligibility estimate from submission that creates an order. Inspect the generated parameter and return types after a schema change.
3. Use a [solution-aware instant flow with a Power Apps trigger](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/add-flows) for the documented code app flow path. A scheduled flow will not meet this contract. For [Copilot Studio](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/connect-to-copilot-studio), configure the connector, connection identifier and generated service. Verify the target agent before opening a conversation.
4. Bind target-specific settings, package and share the app. [Solution transport](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/alm) requires Dataverse. Check app access separately from each user's table and connection permissions.
5. Use browser network traces and Monitor to distinguish repeated queries from a blocked origin. Check [Content Security Policy](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/content-security-policy) in reporting and enforcement modes. Custom directive values are appended to defaults. Inspect the effective policy before broadening it. Keep secrets and claim details out of Application Insights. Compare request count, transferred bytes and latency before and after paging or deferring a secondary panel.

### Monitor a slow start

**VERIFY CURRENT.** As an environment or tenant administrator, choose a Managed Environment and target app in [Monitor alerts](https://learn.microsoft.com/en-us/power-platform/admin/monitoring/alerts). Select the startup metric, threshold and notification recipients. Establish a normal startup time first. A start-screen measure alone cannot explain a later slow claim lookup.

Initialize [Application Insights](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/how-to/set-up-azure-app-insights) in the code app and check for a synthetic lookup event in Azure. If telemetry is missing, inspect the browser's CSP connect-src policy and inspect Monitor for startup failures. An app that fails before initialization cannot send that event. Compare a failed start with a successful start followed by a slow request.

## Extend Microsoft Power Platform

### Execute a transaction once

Register a step for an appropriate message and table with the [Plug-in Registration Tool](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/register-plug-in). Filtering attributes reduce unrelated updates. A field being present in the request does not establish that its value changed. A partial Update target may omit fields. Use a supported pre-image with just the necessary columns and distinguish an absent attribute from an explicit clear.

| Stage | Claim example | Failure to avoid |
|---|---|---|
| PreValidation | Reject an invalid request early | Assuming it is always outside an existing transaction |
| PreOperation | Set a derived value on the incoming target | Calling Update on the same row just to set that value |
| Synchronous PostOperation | Use the resulting identifier for related transactional work | Waiting on a slow external service while locks are held |
| Asynchronous PostOperation | Start a follow-up after successful processing | Assuming a downstream error can roll back the original save |

Read the [event framework](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/event-framework) and [transaction guidance](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/scalable-customization-design/database-transactions) together. Inspect message, stage, target, images, initiating user, effective user and correlation ID through the execution context. Use an Organization service with the intended identity. Limit queries, trace decisions without personal data and include the assembly and each required step in transport. Inspect registration, image alias and run-as setting when a test import behaves differently.

Model ApproveClaim as a [custom API](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/custom-api) with typed inputs, a result, an appropriate binding and a privilege requirement. Associate its implementation plug-in and define when other steps may extend it. Separate that command from a business event announcing an approval. A listener should observe the approved result without repeating the command. For outbound Azure access, [managed identity for plug-ins](https://learn.microsoft.com/en-us/power-platform/admin/set-up-managed-identity) requires federation configuration and resource authorization. **VERIFY CURRENT** certificate, subject and version guidance before deployment.

### APIs, concurrency and background work

Choose the Web API for HTTP clients, Organization service requests for .NET logic and the [Dataverse Python SDK](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/sdk-python/overview) for a supported Python workload. A read-only SQL query path cannot replace a write operation. For OAuth failures check tenant, audience, client and expiration before changing roles. For a valid token with insufficient access check application user, operation privilege and record scope. Never log the bearer token.

For two dispatchers updating version 7, make the write conditional on the version read. If the first advances the row, the second must reread and reconcile. Retrying the stale payload defeats the concurrency check. For a throttled request respect [Retry-After](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/api-limits), cap attempts and avoid synchronized retries. For bulk work project columns, page results, bound concurrency and preserve per-item failures. Use a transaction for changes that must succeed together. A large transaction lengthens lock holding.

**VERIFY CURRENT.** [Background operations](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/background-operations) are documented as preview. Save the returned reference and inspect terminal status. An accepted request is still pending until completion is known. For long processing outside the request, use a queue-triggered Azure Function to process a claim and a timer-triggered Function to reconcile overdue requests. Map the managed identity to the environment's application user and grant only required operations. Prove the identity can read one permitted record and cannot approve another team's claim.

### Flows and workflows

Filter a trigger to relevant changes. A flow that writes its own trigger field needs a guard such as an explicit state transition. With a missing optional comment, a flow expression such as `coalesce(triggerBody()?['comment'], 'No comment')` handles null. Test an empty string separately. Group actions into scopes, configure failure and timeout paths, and distinguish a transient timeout from a rejected business rule. Log a correlation ID and route uncertain outcomes to reconciliation.

Use a [child flow](https://learn.microsoft.com/en-us/power-automate/create-child-flows) in the solution for repeated logic. Define manual trigger inputs, configure connections and return an explicit outcome to the parent. For a service principal connection verify Dataverse application user roles separately from the owner of the flow. A Copilot Studio workflow can call deterministic actions. Require a recorded decision for any effect that needs approval, even if the agent paraphrases the request.

### Agent access and evidence

An agent suggests a replacement by combining a case note with a policy. Start with an identity that can see the case but lacks access to the policy. Expected behavior is to explain what evidence is missing and request authorized help. A plausible answer without the restricted document is a failed grounding test.

- Inspect [Dataverse MCP](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/data-platform-mcp) tool descriptions and separate schema search from record search. Expose the minimum read capabilities. Do not assume an entire endpoint is read-only. For a custom MCP server define input schemas, caller checks and output limits.
- For [Business Applications in Work IQ](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/business-applications-work-iq), distinguish [audience and environment settings](https://learn.microsoft.com/en-us/power-platform/admin/business-applications-work-iq/manage-ai-experience-access) from the user's Dataverse permissions. Test a permitted and a denied row. The [Foundry Work IQ route](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/work-iq) for Microsoft 365 context does not itself establish access to a Dataverse row. **VERIFY CURRENT.** Microsoft recommends the generally available MCP integration for new agents. The built-in Work IQ tool using the A2A endpoint is a separate preview path.
- When a custom agent connects to Copilot Studio, inspect conversation ownership, authentication, tool scope and timeout behavior. **VERIFY CURRENT.** The [Copilot Studio client library](https://learn.microsoft.com/en-us/microsoft-365/agents-sdk/integrate-with-mcs) documents support for agents built with the standard harness. Confirm harness compatibility before treating a connection failure as an OAuth fault.

## Develop integrations

### Events and external delivery

For a remote HTTP receiver compare a [webhook](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-webhooks) with [Azure Service Bus integration](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/azure-integration). A webhook supports synchronous or asynchronous registration. The Service Bus path is asynchronous. A queue suits buffered commands with competing workers. Evaluate Event Hubs for an event stream with consumers maintaining offsets. Decide how failed messages will be detected and reprocessed.

Register the endpoint and message step with the registration tool for declarative publishing. For custom publishing logic use IServiceEndpointNotificationService from the plug-in context with the registered endpoint reference. Inspect the message shape before enabling a listener. Send only the required fields. Use one correlation ID for diagnosis and a separate stable business key to prevent duplicate fulfillment.

### Synchronize records

Enable [change tracking](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-change-tracking-synchronize-data-external-systems) on a supported table, complete the initial pages, apply changes including deletions and persist the delta link after durable processing. An expired tracking position calls for controlled resynchronization. Advancing the checkpoint before writes finish can lose work.

Use an alternate key such as warehouse plus external order number to identify a record across systems. [UpsertRequest](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-upsert-insert-update-record) can resolve an existing row or create it. Replay a saved event and verify one row. An update can still trigger another side effect. Record fulfillment against a unique request ID and reconcile warehouse status before retrying an ambiguous timeout.

### Wrap an external API

Start with an Azure Function that accepts a synthetic shipment reference and returns a status. Import a supported definition from an Azure service, a file or an authorized repository. The [custom connector import instructions](https://learn.microsoft.com/en-us/connectors/custom-connectors/define-openapi-definition) require OpenAPI 2.0 for this route. **VERIFY CURRENT** before using a 3.x description. Describe operation IDs, parameters, response schemas and errors. Configure authentication and test a denied caller before a successful one.

Extend the description with meaningful display names and required fields. Use a policy template for a simple header or path change. Use [custom connector code](https://learn.microsoft.com/en-us/connectors/custom-connectors/write-code) for a payload transformation beyond a template. Code takes precedence over the codeless definition. Test malformed JSON, a missing required ID and a replayed request. Preserve failure status instead of converting a warehouse error into an empty success.

## Hands-on practice

1. **Two entry points.** Register synchronous validation for Create and Update to reject negative amounts independently of the upper credit limit. Submit a negative amount through the form and through an authorized test API client. Expect a warning on the form only. Expect the server to reject both submissions. Check that no fulfillment record was written.
2. **Move the app.** Deploy into a disposable environment with a different endpoint. Test the connection reference and environment value separately. Record the solution version, active layer, effective caller and one correlated trace.
3. **Lose a response.** Simulate the warehouse accepting request R7 and dropping its reply. Reconcile using R7. Repeat with a newly generated ID and explain the duplicate risk. Expect one durable receipt for R7.
4. **Restrict the assistant.** Repeat a synthetic question under two identities. Record returned source IDs, omitted content and whether an action was attempted. Check that direct API access enforces the same authorization.
5. **Clean up.** Disable test triggers, drain mock messages, remove temporary permissions and delete the disposable resources. Check for billable services and retained logs.

## Knowledge checks

1. **Where should a credit limit be enforced?** On the server for all entry points. The form can warn earlier.
2. **Why does a control render stale data?** It may have read a dataset only in init. Inspect updateView inputs and refresh logic.
3. **Why does an imported app still call development?** Inspect effective environment values and the actual connection binding.
4. **Which request merits a delayed retry?** Throttling with a retry interval. A stale version requires reconciliation.
5. **Which agent permission proves it may approve a claim?** Reading the case proves no such permission. Check the invoked operation under the effective identity.
6. **Why can an upsert create two shipments?** Row identity alone cannot prevent a downstream action from firing twice.
7. **What breaks if the delta link is stored early?** A restart may skip unapplied changes.
8. **Why can an imported connector silently change behavior?** Custom code takes precedence. Compare the deployed implementation with the operation contract.

## Readiness checklist

- [ ] Defend a component choice, name its caller and identify the authoritative record.
- [ ] Trace a model-driven event, a PCF change and a code app deployment.
- [ ] Identify the transaction, failure path, retry limit and correlation evidence.
- [ ] Demonstrate a denied agent request and a replay-safe integration.
- [ ] Recheck product support and the current AB-400 outline before scheduling.

## Recover a synchronization job after a partial commit

### Separate the record key from the checkpoint

A warehouse copies changes from one Dataverse orders table into a second environment. Both use standard tables. The source supports change tracking. The destination has an active alternate key consisting of warehouse code and external order number. A saved mapping connects each source row ID to its destination key.

The source returns two pages of changes since checkpoint C0. The first updates order 17 at North and creates order 17 at South. The second reports a deletion for source row D9, previously mapped to North order 21. A final delta link represents the new position C1. These labels stand for opaque service links. The client stores the returned link without constructing its own token.

### Simulate the interruption

Use a worksheet with a destination table, an applied-change log and a checkpoint cell. Start with North 17 and North 21. Assume no concurrent changes for this exercise.

1. Apply page one by upserting each row with its complete alternate key. Set the desired state directly. Stop the worker before it records progress.
2. Restart from C0 and replay the saved page as a test fixture. North 17 and South 17 must remain separate. Confirm that a repeated write cannot issue a second shipping notification. Use a distinct durable event ID for that effect.
3. On page two, resolve D9 through the mapping and mark North 21 inactive under this exercise’s retention policy. If no mapping exists, record an exception for reconciliation. Never infer a warehouse from the order number alone.
4. Save C1 only after all changes have durable outcomes. Treat an unresolved exception as a stop in this design.

**Expected result.** Two active rows share the number 17, one per warehouse. North 21 remains as an inactive row. Replaying the batch leaves the same business state and one notification per authorized event.

### Diagnose two failures

A missing South row suggests a key that omitted the warehouse. A still-active North 21 after restart suggests a checkpoint advanced before the deletion was handled. Inspect the applied-change log before replaying.

**What changes if the destination returns HTTP 429?** Honor the Web API response’s Retry-After interval and retain the unfinished position. A throttled write is not evidence that the destination committed. Bound retries and reconcile ambiguous outcomes before repeating external effects. A successful upsert alone cannot prove exactly-once delivery of notifications.

**Sources for this exercise** · [Dataverse change tracking](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-change-tracking-synchronize-data-external-systems) · [Dataverse Upsert behavior](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-upsert-insert-update-record) · [Dataverse service protection API limits](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/api-limits)

## Key terms and phrases

**Build Microsoft Power Platform solutions**

| Term or phrase | Meaning |
|---|---|
| [Deterministic rule](#build-microsoft-power-platform-solutions) | Same inputs and rule version produce the same decision. |
| [Virtual table](#build-microsoft-power-platform-solutions) | Representation of records held by an external provider. |
| [Elastic table](#build-microsoft-power-platform-solutions) | Dataverse storage option to evaluate for high-volume workloads. |
| [Security role](#build-microsoft-power-platform-solutions) | Collection of privileges with defined access levels. |
| [Business unit](#build-microsoft-power-platform-solutions) | Organizational boundary relevant to privilege scope. |
| [Solution layer](#build-microsoft-power-platform-solutions) | Contribution to the effective definition of a component. |
| [Connection reference](#build-microsoft-power-platform-solutions) | Solution component identifying a connection binding. |
| [Environment variable](#build-microsoft-power-platform-solutions) | Named configuration whose value can differ by deployment. |
| [ALM](#build-microsoft-power-platform-solutions) | Managing development, packaging, promotion and maintenance. |

**Extend the user experience**

| Term or phrase | Meaning |
|---|---|
| [Form context](#extend-the-user-experience) | Client object representing the current form or item. |
| [Event handler](#extend-the-user-experience) | Function invoked when a registered event occurs. |
| [Manifest](#extend-the-user-experience) | Declaration of a component's properties and features. |
| [Bound property](#extend-the-user-experience) | Value a control reads and can return to its host. |
| [PCF](#extend-the-user-experience) | Power Apps component framework for reusable code controls. |
| [Code app](#extend-the-user-experience) | Developer-authored app using Power Platform services. |
| [CSP](#extend-the-user-experience) | Browser policy governing permitted content sources. |
| [Metadata](#extend-the-user-experience) | Description of tables, columns and operations. |
| [Telemetry](#extend-the-user-experience) | Operational signals such as request latency and errors. |

**Extend Microsoft Power Platform**

| Term or phrase | Meaning |
|---|---|
| [Plug-in](#extend-microsoft-power-platform) | Code registered to execute for a Dataverse message. |
| [Step](#extend-microsoft-power-platform) | Binding between an event, stage and registered handler. |
| [Image](#extend-microsoft-power-platform) | Selected column values captured around an operation. |
| [Target](#extend-microsoft-power-platform) | Input to a message, often a partial row for Update. |
| [Custom API](#extend-microsoft-power-platform) | Named business operation exposed through Dataverse. |
| [Managed identity](#extend-microsoft-power-platform) | Azure-managed principal used to obtain tokens. |
| [Throttling](#extend-microsoft-power-platform) | Temporary limitation of client activity. |
| [Optimistic concurrency](#extend-microsoft-power-platform) | Prevent a stale write by checking a version. |
| [Child flow](#extend-microsoft-power-platform) | Reusable flow invoked by a parent with agreed inputs. |
| [Grounding](#extend-microsoft-power-platform) | Supporting an answer with retrieved evidence. |
| [MCP](#extend-microsoft-power-platform) | Protocol exposing tools and resources to compatible clients. |
| [Harness](#extend-microsoft-power-platform) | Agent runtime that determines supported behaviors and integrations. |

**Develop integrations**

| Term or phrase | Meaning |
|---|---|
| [Webhook](#develop-integrations) | HTTP endpoint receiving an event notification. |
| [Service endpoint](#develop-integrations) | Registered destination for integration messages. |
| [Delta link](#develop-integrations) | Opaque reference for fetching subsequent changes. |
| [Alternate key](#develop-integrations) | Business columns used to identify a unique row. |
| [Upsert](#develop-integrations) | Create or update according to record identity. |
| [Idempotency](#develop-integrations) | Repetition leaves the intended business effect unchanged. |
| [Correlation ID](#develop-integrations) | Identifier connecting observations across services. |
| [Connector](#develop-integrations) | Typed interface to operations of an external service. |
| [Policy template](#develop-integrations) | Configured transformation applied during connector execution. |

## Places to learn

This is a curated starting point and not a complete list. Pick the resources that address your gaps. The [shared learning catalog](../docs/LEARNING-RESOURCES.md) offers more options. Allow extra time for notes, labs and independent practice. Access and durations are **VERIFY CURRENT**.

| Resource | Access | Estimated time | Best use and caveat |
|---|---|---|---|
| [Official AB-400 course](https://learn.microsoft.com/en-us/training/courses/ab-400t00) | Public outline, instructor fees may apply | 3 days listed | Broad guided practice. Verify delivery and tenant requirements. |
| [Dataverse in code apps](https://learn.microsoft.com/en-us/training/modules/build-dataverse-code-apps/) | Public Learn module | 31 min listed | Work through generated services. Practice needs an environment. |
| [Integrate custom agents](https://learn.microsoft.com/en-us/training/modules/integrate-custom-agents-power-platform/) | Public Learn module | 28 min listed | Assumes programming and API familiarity. Azure usage may cost extra. |
| [Register a plug-in](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/register-plug-in) | Public documentation | 30–60 min reading estimate | Follow registration and image selection. Budget separate time for a sandbox. |
| [Change tracking walkthrough](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-change-tracking-synchronize-data-external-systems) | Public documentation | 25–45 min reading estimate | Follow the delta sequence and add your own interrupted-run test. |
