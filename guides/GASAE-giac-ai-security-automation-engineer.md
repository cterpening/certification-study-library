---
exam_code: GASAE
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/ai-security-automation-engineer-gasae
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GASAE GIAC AI Security Automation Engineer Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC credential page](https://www.giac.org/certifications/ai-security-automation-engineer-gasae) defines the public objective headings. Checked 2026-12-23. This limited guide does not claim to replace the current candidate-account exam version or a complete technical course. Examples are original and synthetic.

> **About related items:** Technical references and examples explain supporting concepts. They do not add objectives to GIAC's published map.

GIAC currently displays this as a Practitioner credential with Register now and Renew. Public page details can differ from an activated attempt; verify the version and requirements in the candidate portal. The issuer states that course associations are preparation recommendations, not exam eligibility rules.

## Objective map

The current public page lists **10 unweighted headings**. The official headings and order are retained below; issuer descriptions and weights are not inferred.

| Public objective | Study focus |
|---|---|
| [Adversary Emulation Fundamentals](#adversary-emulation-fundamentals) | Teach emulation as a bounded model of behaviors and hypotheses, not a tool recipe: ATT&CK tactics describe adversary goals, while techniques describe ways those goals may be pursued. |
| [Artificial Intelligence Fundamentals](#artificial-intelligence-fundamentals) | Explain that offensive AI is a use context, not a different assurance standard; document intended use, likely impacts and evaluation evidence. |
| [Automating Offensive Workflows](#automating-offensive-workflows) | Teach the workflow as authorized orchestration with explicit scope, controlled inputs, bounded actions and evidence capture; make the stop condition and human approval point visible. |
| [Automating Workflows](#automating-workflows) | Teach repeatability and failure handling: define inputs, permissions, expected output, audit record and rollback before automation is allowed to change state. |
| [AWS Cloud Security and Incident Response Automation](#aws-cloud-security-and-incident-response-automation) | Use AWS examples to map identity, logs, response ownership and recovery, while naming the specific service and event scope. |
| [Azure Cloud Security and Incident Response Automation](#azure-cloud-security-and-incident-response-automation) | Teach cloud automation as policy plus permissions, monitoring, response and documented recovery; link every service claim to the Azure feature/version in use. |
| [Defensive Security Automation](#defensive-security-automation) | Separate enrichment and recommendation from containment or remediation: an automated result should state evidence, confidence limits and who can authorize a side effect. |
| [Security Automation Fundamentals](#security-automation-fundamentals) | Have learners define the problem and measurable acceptance evidence before choosing automation; consider error handling, access boundaries, auditability and recovery as design inputs. |
| [Security Orchestration Automation and Response](#security-orchestration-automation-and-response) | Explain that orchestration connects alert sources and responder actions, while response authority, evidence quality and rollback remain organizational decisions. |
| [Using Automation and AI for Detection Engineering and Incident Response](#using-automation-and-ai-for-detection-engineering-and-incident-response) | Teach detection work as a hypothesis over specified data sources, time bounds and expected signals; validate the hypothesis on known synthetic cases and record false negatives/coverage gaps. |

## Public exam information

The credential page displays 82 questions, 3 hours, 70% for versions released on or after 2026-04-10; CyberLive listed. It also currently shows Register now and Renew. GIAC directs candidates to their account for attempt-specific versions, objective sets, format and passing point. This public snapshot is dated 2026-12-23.

## Study model and scope boundary

Use the objective heading as the scope boundary. Product behavior and tool interfaces change; verify current first-party documentation and preserve the version, environment and evidence behind each conclusion.

## Adversary Emulation Fundamentals {#adversary-emulation-fundamentals}

**Study focus.** Teach emulation as a bounded model of behaviors and hypotheses, not a tool recipe: ATT&CK tactics describe adversary goals, while techniques describe ways those goals may be pursued. A behavior mapping can organize defensive validation but cannot establish that a real incident used that behavior.

**Practice.** Map a fictional, authorized exercise request to scope, stop conditions and defensive observations without running tools.

## Artificial Intelligence Fundamentals {#artificial-intelligence-fundamentals}

**Study focus.** Explain that offensive AI is a use context, not a different assurance standard; document intended use, likely impacts and evaluation evidence. Keep platform comparisons high level because model features and safeguards change by provider and release.

**Practice.** Classify fabricated model recommendations as supported, unsupported or unverified against supplied synthetic evidence.

## Automating Offensive Workflows {#automating-offensive-workflows}

**Study focus.** Teach the workflow as authorized orchestration with explicit scope, controlled inputs, bounded actions and evidence capture; make the stop condition and human approval point visible. Use MITRE behavior labels for planning defensive observation, not as a claim that a particular chain will work against a target.

**Practice.** Map a fictional, authorized exercise request to scope, stop conditions and defensive observations without running tools.

## Automating Workflows {#automating-workflows}

**Study focus.** Teach repeatability and failure handling: define inputs, permissions, expected output, audit record and rollback before automation is allowed to change state. NIST SP 800-61 Rev. 3 supports preparing, detecting, responding and recovering as organization-wide risk work, but does not prescribe a particular scripting or IaC tool.

**Practice.** Define a synthetic workflow’s inputs, permissions, success evidence, error path and rollback before selecting a tool.

## AWS Cloud Security and Incident Response Automation {#aws-cloud-security-and-incident-response-automation}

**Study focus.** Use AWS examples to map identity, logs, response ownership and recovery, while naming the specific service and event scope. CloudTrail Event history is a bounded, regional console view and is not a complete audit trail; consult [AWS CloudTrail Event history documentation](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html) for its scope and limitations.

**Practice.** Inspect a synthetic CloudTrail event set, identify absent event classes and route a mock alert to a no-op response branch.

## Azure Cloud Security and Incident Response Automation {#azure-cloud-security-and-incident-response-automation}

**Study focus.** Teach cloud automation as policy plus permissions, monitoring, response and documented recovery; link every service claim to the Azure feature/version in use. Microsoft’s Sentinel transition date is operationally significant, but portal navigation is not a durable objective fact and should carry a date/version label.

**Practice.** Annotate a fictional Azure response workflow with service/version assumptions, approval points and a recorded rollback decision.

## Defensive Security Automation {#defensive-security-automation}

**Study focus.** Separate enrichment and recommendation from containment or remediation: an automated result should state evidence, confidence limits and who can authorize a side effect. Use a no-op response path in training so a learner can inspect decision logic without touching real systems.

**Practice.** Define a synthetic workflow’s inputs, permissions, success evidence, error path and rollback before selecting a tool.

## Security Automation Fundamentals {#security-automation-fundamentals}

**Study focus.** Have learners define the problem and measurable acceptance evidence before choosing automation; consider error handling, access boundaries, auditability and recovery as design inputs. NIST AI RMF’s Govern/Map/Measure/Manage functions can structure AI-assisted workflow risk review, but they are not a software delivery checklist.

**Practice.** Define a synthetic workflow’s inputs, permissions, success evidence, error path and rollback before selecting a tool.

## Security Orchestration Automation and Response {#security-orchestration-automation-and-response}

**Study focus.** Explain that orchestration connects alert sources and responder actions, while response authority, evidence quality and rollback remain organizational decisions. Evaluate the workflow with synthetic alerts and a human decision record; do not imply that an orchestration product makes a response correct.

**Practice.** Sketch an alert-to-enrichment-to-review workflow with one no-op action and a human approval record.

## Using Automation and AI for Detection Engineering and Incident Response {#using-automation-and-ai-for-detection-engineering-and-incident-response}

**Study focus.** Teach detection work as a hypothesis over specified data sources, time bounds and expected signals; validate the hypothesis on known synthetic cases and record false negatives/coverage gaps. AI-generated triage or response text must be checked against source evidence before a person takes action.

**Practice.** Classify fabricated model recommendations as supported, unsupported or unverified against supplied synthetic evidence.

## Hands-on practice boundary

No exam, paid course, customer account, lab tenant, industrial system or third-party target was accessed for this guide. The proposed activities are not execution results. Stop when scope, authorization, safety, privacy or cost controls are unclear.

## Knowledge checks

1. What evidence would support your conclusion, and what important source or time range is missing?
2. Which assumption could change the result across versions, providers, architectures or operating contexts?
3. What authorization, safety or privacy condition requires you to stop?

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [tactic](#adversary-emulation-fundamentals) | the “why” or goal behind an action |
| [technique](#adversary-emulation-fundamentals) | a behavior category that can support a tactic |
| [emulation](#adversary-emulation-fundamentals) | controlled modeling for testing or training, scoped to explicit authorization. |
| [generative model](#artificial-intelligence-fundamentals) | a model that produces content |
| [AI lifecycle](#artificial-intelligence-fundamentals) | design, development, deployment, use and evaluation stages |
| [risk profile](#artificial-intelligence-fundamentals) | a context-specific application of risk-management outcomes. |
| [orchestration](#automating-offensive-workflows) | coordinating multiple steps or systems in a defined workflow |
| [scope](#automating-offensive-workflows) | authorized assets and actions |
| [stop condition](#automating-offensive-workflows) | event or uncertainty that suspends execution. |
| [idempotency](#automating-workflows) | repeating an operation yields the same intended state |
| [approval gate](#automating-workflows) | an explicit decision point before a consequential action |
| [rollback](#automating-workflows) | restoring a prior known state after an error or authorized change. |
| [control-plane event](#aws-cloud-security-and-incident-response-automation) | an administrative/API action on cloud resources |
| [data event](#aws-cloud-security-and-incident-response-automation) | an operation on a resource such as an object or function |
| [event history](#aws-cloud-security-and-incident-response-automation) | CloudTrail’s bounded console view, not proof all relevant activity was logged. |
| [security benchmark](#azure-cloud-security-and-incident-response-automation) | provider-specific control guidance |
| [telemetry](#azure-cloud-security-and-incident-response-automation) | emitted records or signals used for observation |
| [portal transition](#azure-cloud-security-and-incident-response-automation) | a dated change in where a service is supported or managed. |
| [enrichment](#defensive-security-automation) | adding context to an event to support triage |
| [side effect](#defensive-security-automation) | a workflow action that changes an account, host or service |
| [no-op](#defensive-security-automation) | a test action that records intent without changing a real system. |
| [acceptance evidence](#security-automation-fundamentals) | records showing an agreed condition was met |
| [least privilege](#security-automation-fundamentals) | limiting an identity to permissions needed for its role |
| [risk treatment](#security-automation-fundamentals) | selecting and tracking actions for assessed risk. |
| [playbook](#security-orchestration-automation-and-response) | a documented sequence of response steps |
| [integration](#security-orchestration-automation-and-response) | a connection between services that exchanges data or requests |
| [human approval](#security-orchestration-automation-and-response) | a recorded authorization decision for an action. |
| [detection hypothesis](#using-automation-and-ai-for-detection-engineering-and-incident-response) | a claim about observable evidence expected from behavior |
| [coverage gap](#using-automation-and-ai-for-detection-engineering-and-incident-response) | a relevant source or event class not available to the analysis |
| [false negative](#using-automation-and-ai-for-detection-engineering-and-incident-response) | an event of interest not identified by a detector. |
| [audit trail](#study-model-and-scope-boundary) | A time-ordered record of inputs, decisions, actors and outcomes within stated collection coverage. |
| [synthetic fixture](#study-model-and-scope-boundary) | A fabricated input set that supports practice without exposing real systems or people. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource.

- **SEC598: AI and Security Automation for Red, Blue, and Purple Teams** — **about 36 hours**. This is SANS’s published duration estimate; self-paced access and instructor-led schedules vary. It is the official affiliated preparation course, not an exam prerequisite; check current course scope, delivery, access, fees and version at [SANS](https://www.sans.org/cyber-security-courses/ai-security-automation).
- **Technical reference:** [https://csrc.nist.gov/pubs/sp/800/61/r3/final](https://csrc.nist.gov/pubs/sp/800/61/r3/final) — supports selected concepts and does not define GIAC exam coverage.
- **Technical reference:** [https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework) — supports selected concepts and does not define GIAC exam coverage.
- **Technical reference:** [https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/security.html](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/security.html) — supports selected concepts and does not define GIAC exam coverage.
- **Technical reference:** [https://learn.microsoft.com/en-us/security/benchmark/azure/overview](https://learn.microsoft.com/en-us/security/benchmark/azure/overview) — supports selected concepts and does not define GIAC exam coverage.

**VERIFY CURRENT** — objective versions, thresholds, service behavior, standards, course access and related product details can change.
