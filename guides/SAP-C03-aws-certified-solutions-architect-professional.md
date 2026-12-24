---
exam_code: SAP-C03
vendor_id: aws
official_blueprint: https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# SAP-C03 AWS Certified Solutions Architect - Professional Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official SAP-C03 outline](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

**Preparation** — AWS describes at least two years designing and implementing AWS cloud solutions.

**VERIFY CURRENT.** 65 scored and 10 unscored questions. Overall scaled passing score of 750. [AWS scheduled this edition](https://aws.amazon.com/blogs/training-and-certification/register-now-updated-developer-associate-and-solutions-architect-professional-exams/) for 2026-11-17. Verify the exam code, language and regional availability when booking. [Official SAP-C03 outline](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. The weights below come from the [Official SAP-C03 outline](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Architecture Design and Implementation Built for the Cloud](#domain-1) | 25% | 5 |
| [Security, Compliance, and Governance](#domain-2) | 25% | 5 |
| [Cost-Optimized Architecture Design](#domain-3) | 15% | 4 |
| [Resilience, Migration, and Business Continuity](#domain-4) | 15% | 3 |
| [Operational Excellence and Automation](#domain-5) | 20% | 4 |

## Architecture Design and Implementation Built for the Cloud {#domain-1}

[Domain objectives and skills](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain1.html)

### 1.1 · Distributed order processing {#practice-1}

Separate the request path from durable order processing. Put tenant-scoped state outside replaceable workers. A transactional outbox records business state and the intent to publish together. A router can forward events across accounts while independent queues isolate consumers and a partitioned stream feeds analytics. Use ordered groups where sequence matters, durable orchestration for compensation and WebSockets for progress. Compare API Gateway with load-balanced containers behind an edge cache. Bound concurrency, observe service dependencies and track scanned image digests through rollout. [Transactional outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

**Try it** — Trace one tenant and order ID through storage, forwarding, worker scaling and payment. Replay a previously acknowledged event.

### 1.2 · Retrieval and inference {#practice-2}

Retrieval-augmented generation separates document ingestion and indexing from query-time retrieval and generation. An agent can also invoke authorized tools. Model accuracy, retrieval quality and external actions need separate evaluation. Use online inference when the caller must wait and batch processing for scheduled scoring. Limit retrieved documents by entitlement, attach provenance and define bounded tool permissions. [Amazon Bedrock Knowledge Bases](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html)

**Try it** — Use a known question and compare the source revision, indexed chunks, retrieved references and final answer.

### 1.3 · Hybrid dependencies {#practice-3}

A hybrid service depends on connectivity, name resolution, data ownership and placement. Two circuits sharing a single location can share the same failure. Data synchronization has a different recovery timeline from network failover. Provide diverse paths, define DNS forwarding direction and decide which side owns writes during disruption. Keep latency-sensitive processing near equipment and modernize a legacy interface through an adapter or asynchronous queue. [AWS Well-Architected Reliability Pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html)

**Try it** — Draw a lookup, a data request and a synchronization checkpoint. Mark each dependency that survives loss of one location.

### 1.4 · Network boundaries and routing {#practice-4}

A multi-account network must assign address space, separate routing domains and define inspection paths. Global steering selects a regional endpoint while subnet routes determine local forwarding. IPv4 and IPv6 routes and controls require independent review. Compare a transit hub for shared connectivity with private service exposure for a narrow dependency. Plan nonoverlapping ranges, symmetric inspection paths and a staged dual-stack rollout. [What is Amazon VPC?](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html)

**Try it** — Trace both address families from a representative client through the regional front door, inspection layer and return route.

### 1.5 · Storage by access pattern {#practice-5}

Separate operational writes from analytic scans. A stream can support immediate events while batch compaction writes durable lake objects. A catalog exposes structure and governed sharing. Relational constraints, key-based access and file or block semantics lead to different stores. Identify the authoritative copy and consistency requirement for each operation. Use a read replica or cache for tolerant readers and partition analytics by common filters. Check cross-account catalog and underlying data access together. [Choosing an AWS database service](https://docs.aws.amazon.com/decision-guides/latest/databases-on-aws-how-to-choose/databases-on-aws-how-to-choose.html)

**Try it** — Trace an inventory update through primary, replica, cache and analytics. Define a maximum tolerable delay for each consumer.

## Security, Compliance, and Governance {#domain-2}

[Domain objectives and skills](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain2.html)

### 2.1 · Identity across accounts {#practice-6}

Workforce federation, customer sign-in and workload identities represent different trust relationships. A role trust policy controls assumption. Permissions on the resulting session constrain service calls, and organization and resource restrictions can reduce access further. Use centrally managed federation for people and short-lived workload credentials for hybrid applications. Scope cross-account trust and resource access to intended identities and review external access separately. [Policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)

**Try it** — Trace the identity before and after assumption, requested action, resource ARN and applicable policies.

### 2.2 · Key custody and transport {#practice-7}

Encryption at rest and certificate-protected transport cover separate boundaries. Customer-managed keys expose administrative choices over ownership and use. Dedicated hardware may be appropriate when control requirements exceed a managed integration. Map each data flow to a key owner, allowed users, recovery procedure and certificate renewal owner. For post-quantum readiness, inventory dependencies and validate vendor-supported migration paths with compatible clients. [AWS Key Management Service concepts](https://docs.aws.amazon.com/kms/latest/developerguide/overview.html)

**Try it** — List each key needed for restore and trace recovery-role access to it. Separately review endpoint certificate trust after failover.

### 2.3 · Organization controls {#practice-8}

An organizational unit groups accounts for common guardrails. Service control policies constrain covered principals while resource control policies constrain covered resources for supported services. Neither supplies the underlying grant. Design logging and management accounts, delegated operations, shared resources and scoped exceptions. Add configuration checks, vulnerability reports and phased patching to detect and remediate drift. [Organizations resource control policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html)

**Try it** — Build an evaluation table showing the share, local role, resource permissions and applicable organization restrictions.

### 2.4 · Residency and audit evidence {#practice-9}

A residency decision covers primary data, replicas, logs, backups and derived processing. A compliance claim needs evidence of the control, its operating period and responsible owner. Combine approved locations, retention controls and protected audit storage with periodic evidence collection. Record customer and provider responsibilities and the residual risk for exceptions. [AWS shared responsibility model](https://docs.aws.amazon.com/whitepapers/latest/aws-risk-and-compliance/shared-responsibility-model.html)

**Try it** — Inventory exports, cross-account reports, monitoring payloads and disaster recovery locations for one synthetic transaction.

### 2.5 · Responsible AI and delegated action {#practice-10}

Content safeguards, retrieval entitlements and action authorization are distinct controls. Human oversight matters most where a wrong action has a material or irreversible consequence. Apply input and output screening, restrict tool scope and require a reviewer to approve the specific proposed action and parameters. Preserve a redacted decision history. [AWS Well-Architected Responsible AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/responsible-ai-lens/responsible-ai-lens.html)

**Try it** — Compare a mock approval with the final customer, amount and currency. Change one field and verify the workflow requests a new decision.

## Cost-Optimized Architecture Design {#domain-3}

[Domain objectives and skills](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain3.html)

### 3.1 · Pricing and workload shape {#practice-11}

Separate predictable baseline consumption, variable demand and interruptible work. A commitment trades flexibility for potential savings on matching use. AI inference adds model choice, input size, output size and idle endpoint capacity to the comparison. Rightsize before committing. Compare baseline coverage with on-demand bursts and use interruptible capacity for work that can resume. Compare AI alternatives at the same measured quality and latency. [AWS Well-Architected Cost Optimization Pillar](https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/welcome.html)

**Try it** — Plot eligible hourly use for busy and quiet weeks. Calculate cost per completed transaction for both periods.

### 3.2 · Data transfer economics {#practice-12}

A request may cross zones, regions, gateways and inspection services before reaching its origin. Each leg may have different charging units. Repeated retrieval and replication can dominate the initial write volume. Compare edge caching, local processing, private endpoints and shared egress using actual bytes and fixed costs. Replicate selected datasets according to recovery and residency needs. Place inference near approved inputs where practical. [AWS Well-Architected Cost Optimization Pillar](https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/welcome.html)

**Try it** — Draw the round trip for 10,000 jobs each reading 20 MB remotely and returning 1 MB. Calculate each direction separately.

### 3.3 · Accountable consumption {#practice-13}

Allocation ties usage to owners through accounts, activated billing tags and agreed rules for shared services. Showback reports attributed cost while chargeback assigns the expense. A budget tests planned spend and anomaly detection highlights unexpected patterns. Set required tags where supported, reconcile detailed billing exports and allocate residual shared charges by a documented driver. Assign each alert to an owner. [AWS Budgets cost-management behavior](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html)

**Try it** — Partition an example bill into directly attributed, shared and unallocated costs. Compare report windows and treatment of credits.

### 3.4 · Lifecycle cost controls {#practice-14}

Storage cost depends on retained volume, access frequency, retrieval, provisioned performance and recovery needs. Database capacity and observability retention follow different demand curves. Compare measured IOPS and throughput with provisioned capacity. Use lifecycle rules or intelligent tiering where access patterns justify them, choose database capacity by utilization and retain essential audit evidence separately from verbose telemetry. [Choosing an AWS storage service](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-storage-service.html)

**Try it** — Compare monthly storage savings with retrieval requests, restored copies, minimum-duration charges and recovery delay.

## Resilience, Migration, and Business Continuity {#domain-4}

[Domain objectives and skills](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain4.html)

### 4.1 · Migration waves {#practice-15}

Discovery establishes a dependency graph spanning applications, identity, data stores and operational jobs. A wave should preserve a working business process during cutover. Rehosting moves existing software, replatforming changes its operating platform and refactoring changes its structure. Start with a representative low-risk dependency group. For a legacy mainframe, isolate one interface, validate the data conversion and plan ongoing synchronization with a clear source of truth. [AWS Cloud Adoption Framework](https://docs.aws.amazon.com/whitepapers/latest/overview-aws-cloud-adoption-framework/welcome.html)

**Try it** — Map one business day including scheduled jobs, file transfers and database writes. Define cutover checks and the point beyond which reversal requires data reconciliation.

### 4.2 · Recovery objectives and topology {#practice-16}

Recovery time objective bounds tolerated interruption. Recovery point objective bounds tolerated data loss. Backup and restore, pilot light, warm standby and multi-site designs retain increasing amounts of ready infrastructure with different operational costs. Choose the least complex design that passes measured recovery tests. Include replication lag, traffic steering, service quotas and container cluster dependencies such as registry images, configuration and persistent data. [Disaster recovery options in the cloud](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html)

**Try it** — Time detection, promotion, routing, application validation and safe write resumption. Check the last recovered transaction independently.

### 4.3 · Continuity under failure {#practice-17}

Redundancy supports availability during infrastructure loss. Isolated recovery points protect against mistakes that may spread through replication. Central backup policy can coordinate coverage across accounts. Choose independent recovery access and retention controls, verify backup coverage and use bounded failure exercises with explicit abort thresholds. Test self-healing and data recovery separately. [What is AWS Backup?](https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html)

**Try it** — In a disposable fixture, select a recovery point before a simulated deletion, restore separately and compare records against expected totals.

## Operational Excellence and Automation {#domain-5}

[Domain objectives and skills](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03-domain5.html)

### 5.1 · Repeatable infrastructure changes {#practice-18}

Declarative templates express desired resources while imperative steps specify operations in sequence. Policies can reject unsafe proposals before deployment. Drift detection compares managed state with recorded intent. Use reusable templates with account and region parameters, runtime secret references and staged rollout. Give imperative steps explicit retry and rollback behavior. [What is AWS CloudFormation?](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)

**Try it** — Compare template revision, parameter values, effective resources and separately managed dependencies for two target accounts.

### 5.2 · Artifact promotion and release gates {#practice-19}

A pipeline connects versioned source, tests, security checks, signed artifacts and target deployment roles. A model release also needs representative evaluation data and acceptable output criteria. Promote a verified immutable artifact across accounts and regions. Evaluate application and model changes on a fixed dataset, expose a small traffic share and provide a reversible routing step. [Evaluate Bedrock models and RAG](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation.html)

**Try it** — Compare the model identifier, prompt revision, retrieval corpus, regional settings and evaluation inputs alongside the application digest.

### 5.3 · User-centered observability {#practice-20}

Metrics quantify service behavior, structured logs provide context and traces follow individual work across boundaries. Standard instrumentation and consistent account identifiers support central analysis. An SLO expresses an observable user outcome over a defined interval. Combine synthetic probes with real-user signals and cross-account log aggregation. For AI workloads track quality, drift, tool failures and inference latency separately from HTTP success. [What is Amazon CloudWatch?](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)

**Try it** — For 1,000 requests with 990 HTTP successes and 920 verified task completions, calculate both rates and compare them with a 95 percent task target.

### 5.4 · Bounded operational automation {#practice-21}

Health checks inform recovery actions. Scaling adjusts capacity to demand while remediation corrects an unhealthy state. A runbook needs preconditions, limited action scope, verification and escalation. Use scheduled capacity for predictable peaks and measured demand for unexpected work. Limit simultaneous replacements, require approval for high-impact changes and stop repeated unsuccessful actions. [AWS Systems Manager Automation](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-automation.html)

**Try it** — Model a common downstream failure across three workers. Identify when automation should stop replacing nodes and notify the dependency owner.

## Hands-on lab

A retailer has a 40-minute restore target and a five-minute data-loss limit. Detection takes 6 minutes, identity recovery takes 9, database promotion takes 20 and traffic validation takes 8. Replication lag reaches 7 minutes.

Draw the critical path and identify phases safe to overlap. Compare the plan with a warm standby and record who approves its recurring cost. Add an identity outage to the rehearsal.

**Expected reasoning** — Sequential recovery takes 43 minutes. Overlapping independent identity recovery and promotion would bring it to 34, but only if promotion does not need the failed identity service. A seven-minute lag independently misses the data-loss target. Measure both objectives in a rehearsal.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — A regional relay publishes twice after a restart. Why did the outbox fail to guarantee one payment?
2. [Practice 2](#practice-2) — A newly corrected policy appears in storage but generated answers still cite its predecessor. Which layer should be checked first?
3. [Practice 3](#practice-3) — The alternate route becomes active but applications using names still fail. What dependency may share the original failure boundary?
4. [Practice 4](#practice-4) — Only dual-stack clients fail after publication of a new address record. Why can the regional health check stay green?
5. [Practice 5](#practice-5) — A new replica improves product browsing but buyers occasionally see obsolete stock. Where must the final decision occur?
6. [Practice 6](#practice-6) — A federated engineer assumes a role successfully but cannot read a shared object. Did federation fail?
7. [Practice 7](#practice-7) — A backup in a recovery account is visible but the restore fails. Which dependency could still tie it to the source account?
8. [Practice 8](#practice-8) — A shared resource is advertised to an account but an authorized user is denied. Why does sharing not settle the access decision?
9. [Practice 9](#practice-9) — The database stays in the approved region but a residency review fails. What was missing from the diagram?
10. [Practice 10](#practice-10) — A reviewed refund request is changed after approval. Why should execution stop?
11. [Practice 11](#practice-11) — A team buys commitments after a seasonal peak and its unit cost rises. What assumption failed?
12. [Practice 12](#practice-12) — Each of 10,000 jobs moves 20 MB in and 1 MB out. A lower-cost compute region increases the monthly bill. Which quantity should be measured?
13. [Practice 13](#practice-13) — Teams report lower totals than the consolidated bill even though every VM is tagged. Why?
14. [Practice 14](#practice-14) — An archive transition reduces storage charges but raises total cost. What changed?
15. [Practice 15](#practice-15) — An application passes web tests after migration but overnight reconciliation fails. Which discovery evidence was missing?
16. [Practice 16](#practice-16) — A standby starts in six minutes but misses a ten-minute recovery objective. How can both statements be true?
17. [Practice 17](#practice-17) — Both regional replicas are online after accidental deletion but the data is missing. What recovery path remains?
18. [Practice 18](#practice-18) — A stack update completes but one account still behaves differently. What can drift detection miss?
19. [Practice 19](#practice-19) — The artifact digest is unchanged but model responses regress in a second region. What else belongs in release evidence?
20. [Practice 20](#practice-20) — Of 1,000 requests, 990 had successful HTTP responses and 920 completed the task. The task target was 95%. Why did the availability alarm stay quiet?
21. [Practice 21](#practice-21) — An automated replacement loop removes healthy workers during a database outage. What control was missing?

## Answers and reasoning

1. The outbox addresses the write and publish gap. A repeated publish remains possible. Reuse an idempotency key at the payment boundary, persist the outcome and check tenant authorization on subsequent lookups.
2. Verify ingestion and synchronization first. If retrieval still returns the previous revision, changing model parameters will not fix the source. If retrieval is current, inspect context selection and generation separately.
3. A surviving IP route cannot reach an unavailable resolver. Check forwarding endpoints, resolver reachability and cached answers independently, then verify replication backlog before reopening writes.
4. The health check may exercise only IPv4. Validate IPv6 listener availability, routes and security rules separately before expanding the rollout. Keep a tested DNS recovery plan.
5. Use the authoritative write path for reservation with a conditional or transactional update. A stale replica may be acceptable for browsing but cannot independently guarantee inventory availability.
6. Successful assumption establishes the session. Check effective session permissions, organization constraints, resource policy and any key permission separately. Resolve the first specific missing grant or denial.
7. Storage access alone does not authorize decryption. Verify the actual key protecting the copy, its status, region and required key permissions. Demonstrate recovery using approved independent access.
8. Sharing defines a relationship. Effective access still depends on the resource type and relevant controls. Inspect inherited restrictions on both sides and correct the narrow conflicting condition.
9. A secondary copy or processing path can cross the boundary. Trace the actual destination of each artifact and compare it against the documented requirement before changing the primary database.
10. The reviewer approved a particular transaction. Revalidate identity and authorization at execution, bind approval to the reviewed parameters and expire superseded decisions.
11. The peak was treated as steady utilization. Recalculate expected usage after scaling and rightsizing, include unused commitment and compare a smaller commitment over representative demand.
12. The design moves 200 GB of inputs and 10 GB of outputs in decimal units before protocol overhead. Price applicable legs separately and compare processing nearer the data, including endpoint and replication charges.
13. A VM tag cannot identify every networking, support or shared platform expense. Reconcile untaggable services and activation dates before allocating the residual. Publish assumptions with the report.
14. Frequent access can eliminate savings and miss recovery deadlines. Keep the active working set in an appropriate tier and retest the policy against observed reads and restore times.
15. The web test missed a batch dependency. Include its scheduler, credentials, transfer path and reconciliation totals in the wave or explicitly maintain a tested bridge to the original system.
16. Startup measures only one stage. If detection takes three minutes and validation takes four more in sequence, the full interval reaches thirteen minutes. Shorten the slow stages and test failback too.
17. Replication may reproduce the deletion. Recover from a protected earlier copy, reconcile legitimate later updates and validate integrity before routing users to recovered data.
18. The same template can resolve to different inputs. Check overrides, region-specific references and unmanaged properties before deciding whether remediation should restore the resource or change the template.
19. The digest identifies the packaged application only. Capture external dependencies in the release manifest, rerun the quality gate and revert the changed dependency if it breached the threshold.
20. Transport success is 99 percent while verified completion is 92 percent. Alert on the intended outcome and examine retrieval quality and agent tool spans to isolate the gap.
21. A shared dependency failure was interpreted as individual worker failure. Separate readiness from process health, bound replacement concurrency and escalate when independent replacements do not improve the service signal.

## Readiness checklist

- [ ] [Architecture Design and Implementation Built for the Cloud](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Security, Compliance, and Governance](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Cost-Optimized Architecture Design](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Resilience, Migration, and Business Continuity](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Operational Excellence and Automation](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning and use |
|---|---|
| [Distributed order processing](#practice-1) | Separate the request path from durable order processing. Put tenant-scoped state outside replaceable workers. A transactional outbox records business state and the intent to publish together. A router can forward events across accounts while independent queues isolate consumers and a partitioned stream feeds analytics. |
| [Retrieval and inference](#practice-2) | Retrieval-augmented generation separates document ingestion and indexing from query-time retrieval and generation. An agent can also invoke authorized tools. Model accuracy, retrieval quality and external actions need separate evaluation. |
| [Hybrid dependencies](#practice-3) | A hybrid service depends on connectivity, name resolution, data ownership and placement. Two circuits sharing a single location can share the same failure. Data synchronization has a different recovery timeline from network failover. |
| [Network boundaries and routing](#practice-4) | A multi-account network must assign address space, separate routing domains and define inspection paths. Global steering selects a regional endpoint while subnet routes determine local forwarding. IPv4 and IPv6 routes and controls require independent review. |
| [Storage by access pattern](#practice-5) | Separate operational writes from analytic scans. A stream can support immediate events while batch compaction writes durable lake objects. A catalog exposes structure and governed sharing. Relational constraints, key-based access and file or block semantics lead to different stores. |
| [Identity across accounts](#practice-6) | Workforce federation, customer sign-in and workload identities represent different trust relationships. A role trust policy controls assumption. Permissions on the resulting session constrain service calls, and organization and resource restrictions can reduce access further. |
| [Key custody and transport](#practice-7) | Encryption at rest and certificate-protected transport cover separate boundaries. Customer-managed keys expose administrative choices over ownership and use. Dedicated hardware may be appropriate when control requirements exceed a managed integration. |
| [Organization controls](#practice-8) | An organizational unit groups accounts for common guardrails. Service control policies constrain covered principals while resource control policies constrain covered resources for supported services. Neither supplies the underlying grant. |
| [Residency and audit evidence](#practice-9) | A residency decision covers primary data, replicas, logs, backups and derived processing. A compliance claim needs evidence of the control, its operating period and responsible owner. |
| [Responsible AI and delegated action](#practice-10) | Content safeguards, retrieval entitlements and action authorization are distinct controls. Human oversight matters most where a wrong action has a material or irreversible consequence. |
| [Pricing and workload shape](#practice-11) | Separate predictable baseline consumption, variable demand and interruptible work. A commitment trades flexibility for potential savings on matching use. AI inference adds model choice, input size, output size and idle endpoint capacity to the comparison. |
| [Data transfer economics](#practice-12) | A request may cross zones, regions, gateways and inspection services before reaching its origin. Each leg may have different charging units. Repeated retrieval and replication can dominate the initial write volume. |
| [Accountable consumption](#practice-13) | Allocation ties usage to owners through accounts, activated billing tags and agreed rules for shared services. Showback reports attributed cost while chargeback assigns the expense. A budget tests planned spend and anomaly detection highlights unexpected patterns. |
| [Lifecycle cost controls](#practice-14) | Storage cost depends on retained volume, access frequency, retrieval, provisioned performance and recovery needs. Database capacity and observability retention follow different demand curves. |
| [Migration waves](#practice-15) | Discovery establishes a dependency graph spanning applications, identity, data stores and operational jobs. A wave should preserve a working business process during cutover. Rehosting moves existing software, replatforming changes its operating platform and refactoring changes its structure. |
| [Recovery objectives and topology](#practice-16) | Recovery time objective bounds tolerated interruption. Recovery point objective bounds tolerated data loss. Backup and restore, pilot light, warm standby and multi-site designs retain increasing amounts of ready infrastructure with different operational costs. |
| [Continuity under failure](#practice-17) | Redundancy supports availability during infrastructure loss. Isolated recovery points protect against mistakes that may spread through replication. Central backup policy can coordinate coverage across accounts. |
| [Repeatable infrastructure changes](#practice-18) | Declarative templates express desired resources while imperative steps specify operations in sequence. Policies can reject unsafe proposals before deployment. Drift detection compares managed state with recorded intent. |
| [Artifact promotion and release gates](#practice-19) | A pipeline connects versioned source, tests, security checks, signed artifacts and target deployment roles. A model release also needs representative evaluation data and acceptable output criteria. |
| [User-centered observability](#practice-20) | Metrics quantify service behavior, structured logs provide context and traces follow individual work across boundaries. Standard instrumentation and consistent account identifiers support central analysis. An SLO expresses an observable user outcome over a defined interval. |
| [Bounded operational automation](#practice-21) | Health checks inform recovery actions. Scaling adjusts capacity to demand while remediation corrects an unhealthy state. A runbook needs preconditions, limited action scope, verification and escalation. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official SAP-C03 outline](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-03/solutions-architect-professional-03.html) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [AWS Skill Builder SAP-C03 Exam Prep Plan](https://skillbuilder.aws/category/exam-prep/solutions-architect-professional-SAP-C03) | Official current-version plan; some elements require a paid Skill Builder subscription. Check item-level access before planning. | About 16 hours in public catalog metadata; confirm the current plan total and selected course availability. |
| [SAP-C03 Official Practice Question Set](https://skillbuilder.aws/category/exam-prep/solutions-architect-professional-SAP-C03) | Free AWS-authored 20-question set; sign-in may be required. Use it to identify gaps, not as canonical instruction. | About 20–40 minutes to attempt and review (library estimate based on 20 questions). |
| [Tutorials Dojo SAP-C03 video course](https://portal.tutorialsdojo.com/courses/aws-certified-solutions-architect-professional-sap-c03-video-course/) | Paid video course. Its earlier public metadata names SAP-C03; paid coverage and current runtime were not independently verified. | About 3–5 hours for selected design lessons and a practice diagram (library estimate). |
| [Neal Davis AWS Certified Solutions Architect Professional SAP-C03](https://www.udemy.com/course/aws-certified-solutions-architect-professional-training/) | Paid Udemy course; public listing stated a December 2026 update. Suitable AWS account/sandbox is needed for hands-on work; check current course and account terms. | 22 hours 18 minutes of listed video. One introductory lesson still names SAP-C02 and the older domain structure; use the current AWS guide for scope and skip or verify that lesson. |
| [AWS Well-Architected reliability pillar](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/welcome.html) | Free public documentation Document a failure domain, recovery target and validation method for a migration. Architecture guidance alone cannot establish exam coverage. | About 1–2 hours for selected reliability guidance and a recovery plan (library estimate) |
| [AWS Well-Architected cost optimization pillar](https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/welcome.html) | Free public documentation Compare allocation, utilization and total cost for two deployment options. Use current region-specific rates for calculations. | About 1–2 hours for selected guidance and a comparison table (library estimate) |
