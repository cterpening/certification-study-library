---
exam_code: DVA-C03
vendor_id: aws
official_blueprint: https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# DVA-C03 AWS Certified Developer - Associate Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official DVA-C03 outline](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

**Preparation** — AWS describes at least one year developing and maintaining AWS applications.

**VERIFY CURRENT.** 50 scored and 15 unscored questions. Overall scaled passing score of 720. [AWS scheduled this edition](https://aws.amazon.com/blogs/training-and-certification/register-now-updated-developer-associate-and-solutions-architect-professional-exams/) for 2026-12-01. Verify the exam code, language and regional availability when booking. [Official DVA-C03 outline](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html)

**Edition change.** The AWS introduction still describes the transition in the future tense. It gives November 30, 2026 as the last day for DVA-C02. Confirm the language and exam code on your appointment.

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. The weights below come from the [Official DVA-C03 outline](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Development with AWS Services](#domain-1) | 30% | 3 |
| [Security](#domain-2) | 26% | 3 |
| [Testing and Deployment](#domain-3) | 22% | 3 |
| [Troubleshooting and Optimization](#domain-4) | 22% | 3 |

## Development with AWS Services {#domain-1}

[Domain objectives and skills](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03-domain1.html)

### 1.1 · Application contracts and retries {#practice-1}

An API can acknowledge accepted work before processing finishes. A queued worker can deserialize versioned events and call an AWS SDK or managed AI service separately from the client request. A stream preserves a sequence within its ordering scope while an event router selects interested consumers. Use a synchronous contract for immediate validation and a durable request ID for deferred work. Review generated code for bounded retries, schema validation and side effects. [AWS SQS standard queue delivery](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html)

**Try it** — Replay the same serialized event twice, including one optional unknown field. Count distinct shipment IDs.

### 1.2 · Lambda invocation boundaries {#practice-2}

An execution role grants permissions while subnet routes and security groups establish connectivity. Event source mappings poll sources such as SQS. Asynchronous invocation destinations concern a different delivery path. Configure the runtime, handler, layers and environment for the artifact. Tune memory and timeout against observed duration and limit concurrency to protect the database. [Handling errors for an SQS event source](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html)

**Try it** — Use a synthetic mixed batch and record failed message identifiers. Compare the function timeout with queue visibility and inspect redrive settings.

### 1.3 · Keys, consistency and lifecycle {#practice-3}

S3 fits object access, relational systems support joins and DynamoDB supports key-oriented requests. A cache reduces repeated reads at the cost of another freshness boundary. Expiration policy and deletion timing are separate concerns. For tenant order histories, choose a suitably distributed partition key and time-oriented sort key. Use an index for a second access pattern and a query over the relevant key range instead of repeatedly scanning the table. [Amazon DynamoDB developer guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html)

**Try it** — Compare the cache, index and a supported strongly consistent table read for the same key. Mark the read time and expiration field.

## Security {#domain-2}

[Domain objectives and skills](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03-domain2.html)

### 2.1 · Federation and delegated authority {#practice-4}

Federation authenticates a caller while IAM policies determine permitted operations. Assuming a role supplies temporary credentials with which an SDK can sign requests. A presigned URL delegates a particular request to its holder for a bounded period. Use a workload role for repeated service calls and a narrowly scoped URL for a single object transfer. Evaluate caller permission, role trust, resource policy and explicit denies separately. [Policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)

**Try it** — Draw a timeline of issue time, requested expiry and the signing session end, without displaying the URL or credentials.

### 2.2 · Protection across data boundaries {#practice-5}

TLS protects the connection. Server-side encryption protects stored content after receipt, while client-side encryption transforms data before transfer. Access to a stored object and permission to use its encryption key can be evaluated separately. Use managed certificates where supported, isolate development SSH keys and retrieve runtime secrets through scoped identities. Minimize sensitive fields before creating logs, even if storage is encrypted. [AWS Key Management Service concepts](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html)

**Try it** — Compare object read authorization, the selected key and effective decrypt permissions on synthetic test objects. Record only non-sensitive IDs.

### 2.3 · AI trust boundaries {#practice-6}

Permission to invoke a model does not grant authority to act on arbitrary output. Content controls evaluate input and output while the application enforces user identity, data scope and tool authorization. Send only required fields, evaluate filtered responses before downstream use and authorize each tool call against the requesting user. Log decision codes and redacted identifiers. [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html)

**Try it** — Use fabricated customer data and a mock tool. Verify an out-of-scope request is denied before retrieval and the rejected payload is absent from logs.

## Testing and Deployment {#domain-3}

[Domain objectives and skills](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03-domain3.html)

### 3.1 · Reproducible application artifacts {#practice-7}

A repository revision identifies source. Locked dependencies, runtime, build inputs and packaging determine the deployed artifact. Stage-specific configuration can change without rebuilding identical application code. Package compatible dependencies or pin a container image digest. Keep credentials external and bind environment-specific endpoint references to the correct API Gateway stage. [What is AWS SAM?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html)

**Try it** — Compare digests, dependency versions, stage mappings and configuration references without printing secret values.

### 3.2 · Testing event contracts {#practice-8}

Unit tests isolate logic while an integration test exercises actual configuration, permissions and event shape. A mock API is valuable for repeatable errors but reflects assumptions built into the mock. Use a separate test environment with known fixtures. Review AI-generated cases for independent expected results, then add malformed, duplicated and partially successful events. [AWS Lambda best practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html)

**Try it** — Construct one realistic event envelope and one invalid body. Verify parsing, status code and safe error output, then remove fixtures.

### 3.3 · Controlled release and recovery {#practice-9}

A delivery pipeline orchestrates source, build, evidence and release stages. Infrastructure templates define target resources, while Lambda versions or container image digests identify application revisions. Package a compatible Lambda archive or image, promote a tested revision, and use limited traffic exposure with alarm-driven rollback and manual stop criteria. Review AI-generated template changes against the proposed resource diff. [What is AWS CloudFormation?](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)

**Try it** — Simulate a mixed-version period using sample records written by each version. Read them with both releases.

## Troubleshooting and Optimization {#domain-4}

[Domain objectives and skills](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03-domain4.html)

### 4.1 · Root cause reconstruction {#practice-10}

Metrics locate a change in error rate, traces attribute delay to a dependency and logs describe the failure. Deployment events establish which revision and configuration actually became active. Correlate request ID, stage, timestamp and version. Treat AI-generated explanations as hypotheses and test them against the earliest failed operation. [What is Amazon CloudWatch?](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)

**Try it** — Compare one healthy trace with one slow trace and query logs for retries around the longest dependency span.

### 4.2 · Observable service behavior {#practice-11}

Structured logs explain individual outcomes. Metrics aggregate counts and durations, and traces connect operations across boundaries. An alarm evaluates a particular time series over an interval. Emit request and failure counts with stable service and stage dimensions. Put request IDs in logs and traces. Route sustained error-rate alarms to an owner. [CloudWatch alarms](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Alarms.html)

**Try it** — Use five failed requests among 100 attempts. Verify the 5 percent rate, stage dimensions, evaluation window, missing-data behavior and notification target.

### 4.3 · Performance under load {#practice-12}

Concurrency limits simultaneous work, batching changes per-request overhead and caching trades origin traffic for potential staleness. Faster compute cannot remove a downstream capacity ceiling. Compare memory configurations with the same workload. Evaluate queue age, throttling, cache hit rate and tail latency before accepting an AI tuning proposal. [AWS Lambda best practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html)

**Try it** — Measure completions per second, retries and database saturation at both concurrency levels under identical input.

## Hands-on lab

A worker receives payment event E7 twice. It completed the first database write but timed out before acknowledgement. A new release also adds an optional field.

Trace both deliveries through parsing, the conditional write and notification. Compare an invocation identifier with the order identifier. Sketch logs that show a retry without storing private payment details.

**Expected reasoning** — A stable business key lets the second invocation detect the first write. Independent notifications need their own deduplication or an outbox. Replaying an old event and a newer envelope demonstrates compatibility separately from duplicate handling.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — A worker finishes an order but loses its acknowledgement. Why does a second shipment appear?
2. [Practice 2](#practice-2) — One invalid SQS record causes healthy orders in the batch to run again. Why did an asynchronous failure destination not isolate it?
3. [Practice 3](#practice-3) — A customer sees an old order state immediately after a successful write. Why can bypassing the cache still leave a stale result?
4. [Practice 4](#practice-4) — A download URL has a stated lifetime of one hour but stops working after twenty minutes. What else can expire?
5. [Practice 5](#practice-5) — A role can list objects but reading a particular encrypted object fails. Does this establish that its key is unavailable?
6. [Practice 6](#practice-6) — An acceptable model response proposes reading another customer's record. Why can content checks pass?
7. [Practice 7](#practice-7) — The same commit behaves differently in test and production. Which comparison should precede a code change?
8. [Practice 8](#practice-8) — A handler passes tests with a direct JSON object but fails through API Gateway. What could the test omit?
9. [Practice 9](#practice-9) — A release rolls back successfully but the old application cannot read newly written records. What did rollback miss?
10. [Practice 10](#practice-10) — Latency rises after a release but handler compute time stays flat. Where would you look next?
11. [Practice 11](#practice-11) — Users report failures but the alarm stays healthy. How can a real failure escape detection?
12. [Practice 12](#practice-12) — Doubling worker concurrency reduces queue depth briefly but increases completion time. Why?

## Answers and reasoning

1. The broker can redeliver a completed message. Make the effect idempotent using the same business key at the shipment boundary. A new invocation ID cannot identify a duplicate order.
2. This invocation comes through an event source mapping. Enable supported partial batch responses and return only failed identifiers for a standard queue. Use queue redrive for repeated failures and retain idempotency.
3. A global secondary index can lag a completed write. Where read-after-write is required, choose a compatible table read or return the committed result. Filter expired records when immediate logical expiry matters.
4. An earlier signing-session expiry can end access. Confirm the effective principal and resource restrictions before issuing a fresh URL with the needed lifetime.
5. Listing establishes neither object-read nor decrypt access. Check the failed operation and key policy evidence before changing the narrow permission that is missing.
6. The response may satisfy content policy while violating record ownership. The tool must enforce tenant membership independently of the model and reject the request.
7. A commit alone cannot identify the built bytes or target integration. Reconcile the artifact first, then check whether the production stage invokes the intended backend.
8. The integration may supply the body as encoded or serialized content inside a wrapper. Validate the real integration contract before changing business logic.
9. Traffic rollback changes running code and routing. Persistent data may already use a new format. Introduce backward-compatible schema changes before shifting traffic and retire old fields later.
10. A downstream call or queue delay can dominate elapsed time. Compare dependency timings with deployment output and verify the suspected change using a controlled replay.
11. The alarm may watch another stage or use an aggregation that hides the spike. Confirm the selected series and evaluation state before investigating delivery to the notification channel.
12. More workers can overwhelm a constrained dependency. Cap concurrency, test smaller bursts or appropriate batching, and compare successful throughput rather than invocation count.

## Readiness checklist

- [ ] [Development with AWS Services](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Security](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Testing and Deployment](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Troubleshooting and Optimization](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning and use |
|---|---|
| [Application contracts and retries](#practice-1) | An API can acknowledge accepted work before processing finishes. A queued worker can deserialize versioned events and call an AWS SDK or managed AI service separately from the client request. A stream preserves a sequence within its ordering scope while an event router selects interested consumers. |
| [Lambda invocation boundaries](#practice-2) | An execution role grants permissions while subnet routes and security groups establish connectivity. Event source mappings poll sources such as SQS. Asynchronous invocation destinations concern a different delivery path. |
| [Keys, consistency and lifecycle](#practice-3) | S3 fits object access, relational systems support joins and DynamoDB supports key-oriented requests. A cache reduces repeated reads at the cost of another freshness boundary. Expiration policy and deletion timing are separate concerns. |
| [Federation and delegated authority](#practice-4) | Federation authenticates a caller while IAM policies determine permitted operations. Assuming a role supplies temporary credentials with which an SDK can sign requests. A presigned URL delegates a particular request to its holder for a bounded period. |
| [Protection across data boundaries](#practice-5) | TLS protects the connection. Server-side encryption protects stored content after receipt, while client-side encryption transforms data before transfer. Access to a stored object and permission to use its encryption key can be evaluated separately. |
| [AI trust boundaries](#practice-6) | Permission to invoke a model does not grant authority to act on arbitrary output. Content controls evaluate input and output while the application enforces user identity, data scope and tool authorization. |
| [Reproducible application artifacts](#practice-7) | A repository revision identifies source. Locked dependencies, runtime, build inputs and packaging determine the deployed artifact. Stage-specific configuration can change without rebuilding identical application code. |
| [Testing event contracts](#practice-8) | Unit tests isolate logic while an integration test exercises actual configuration, permissions and event shape. A mock API is valuable for repeatable errors but reflects assumptions built into the mock. |
| [Controlled release and recovery](#practice-9) | A delivery pipeline orchestrates source, build, evidence and release stages. Infrastructure templates define target resources, while Lambda versions or container image digests identify application revisions. |
| [Root cause reconstruction](#practice-10) | Metrics locate a change in error rate, traces attribute delay to a dependency and logs describe the failure. Deployment events establish which revision and configuration actually became active. |
| [Observable service behavior](#practice-11) | Structured logs explain individual outcomes. Metrics aggregate counts and durations, and traces connect operations across boundaries. An alarm evaluates a particular time series over an interval. |
| [Performance under load](#practice-12) | Concurrency limits simultaneous work, batching changes per-request overhead and caching trades origin traffic for potential staleness. Faster compute cannot remove a downstream capacity ceiling. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official DVA-C03 outline](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-03/developer-associate-03.html) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [AWS Skill Builder DVA-C03 Exam Prep Plan](https://skillbuilder.aws/category/exam-prep/developer-associate-DVA-C03) | Official current-version plan; some elements require a paid Skill Builder subscription. Check item-level access before planning. | About 17 hours in public catalog metadata; confirm the current plan total and selected course availability. |
| [DVA-C03 Official Practice Question Set](https://skillbuilder.aws/category/exam-prep/developer-associate-DVA-C03) | Free AWS-authored 20-question set; sign-in may be required. Use it to find gaps, not as instruction. | About 20–40 minutes to attempt and review (library estimate based on 20 questions). |
| [Pluralsight AWS Certified Developer Associate DVA-C03 path](https://www.pluralsight.com/paths/aws-certified-developer-associate-dva-c03) | Paid individual/business access or trial. Public path lists five current-domain video courses and three labs; paid content was not inspected. | About 5–8 hours (library estimate: three publisher-listed one-hour labs plus 2–5 hours for selected videos; no aggregate video duration is published). |
| [Tutorials Dojo developer video course](https://portal.tutorialsdojo.com/courses/aws-certified-developer-associate-video-course/) | Paid video course. Its public listing has named DVA-C03 but the source catalog still retains a DVA-C02 mapping. Confirm the edition before purchase; paid lessons were not inspected. | About 2–4 hours for selected development and deployment lessons plus notes (library estimate). |
| [AWS Lambda and SQS error handling](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html) | Free public documentation Draw the retry scope when one record fails and compare with partial batch responses. One integration example. Verify current handler and event source configuration. | About 30–60 minutes to read and trace two batch outcomes (library estimate) |
