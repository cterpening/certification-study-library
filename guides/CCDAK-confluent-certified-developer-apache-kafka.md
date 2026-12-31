---
exam_code: CCDAK
vendor_id: confluent
official_blueprint: https://training.confluent.io/learn/courses/1102/confluent-certified-developer-for-apache-kafka-r
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# Confluent Certified Developer for Apache Kafka (CCDAK) Study Guide

> **Independent AI-assisted resource — Published draft.** Confluent is authoritative for the current credential, exam scope, and terms. The public task list was not readable in this review, so this is a bounded learning guide rather than a claim of complete exam coverage.

**Scope and exam detail gap — VERIFY CURRENT.** Confluent’s current certification page describes this credential as developing, deploying and maintaining real-time streaming applications using Kafka APIs and platform capabilities. The page lists a shared 90-minute proctored exam and two-year certification validity. It does not publish this credential’s question count, passing score, task list or weights. Training is recommended, not required. Check the candidate portal for current purchase and delivery terms; do not infer an exam start window from unavailable SCORM material.

> **About related items:** Supporting references explain concepts in the public developer role but do not turn it into a complete exam blueprint.
> **Related item:** Kafka partitioning, consumer groups and offsets provide implementation context for the selected themes; see the [current consumer client reference](https://docs.confluent.io/platform/current/clients/consumer.html) for release-specific behavior, not hidden exam scope.

## Available scope evidence

The saved issuer description supports a broad developer capability across Kafka API use, deployment, and maintenance. It does not expose objective weights or task names. The exercises below focus on event contracts, consumer rollout, and consumer progress because the existing public Confluent learning resources support those topics. They do not claim to cover every exam task.

| Selected learning theme | Study focus |
|---|---|
| [Event contracts](#event-contracts) | Partition keys, record meaning, and ordering boundaries. |
| [Consumer rollout](#consumer-rollout) | Consumer groups, committed offsets, retries, and repeatable effects. |
| [Consumer progress](#consumer-progress) | Offset lag, throughput, per-partition signals, and timestamp evidence. |

## Exam contract — VERIFY CURRENT

The current Confluent certification page gives a shared 90-minute proctored exam duration and two-year certification validity. It does not provide a code-specific pass score, question count or complete objective map. The official exam-preparation lesson is free; its detailed SCORM content was not readable in this public review. Confirm current purchase, start and delivery terms in Confluent’s candidate portal before enrolling.

## Selected study themes

### Event contracts

A producer writes records to a topic. Ordering is local to a partition, so related events need a consistent placement strategy when order matters. Choose a stable business key and define how consumers interpret the record value and event identifier.

Sketch two customer histories across two partitions. Mark which event pairs must remain ordered and which can be processed independently. Two readers disagree about one global sequence across partitions. Which guarantee did the design assume?

**Check your answer:** Partition order does not create a global order across partitions. Keep dependent records together where required and define how late arrivals are handled.

### Consumer rollout

A consumer group distributes partition ownership among members. A committed offset records where processing should continue for that group. Preserve the intended group identity through a rollout and coordinate commits with completed work.

On paper, process record 42, record the last committed position, and interrupt before updating it. An application finishes a side effect and stops before committing its next offset. What can happen at restart?

**Check your answer:** The record may be delivered again. Make the effect safe to repeat or record a durable operation identifier and reconcile duplicates. Review the [current consumer client reference](https://docs.confluent.io/platform/current/clients/consumer.html) for the client and platform release in use.

### Consumer progress

Offset lag measures how far a consumer position trails the partition end. It is distinct from event age. Inspect progress per partition before changing capacity; one slow partition can be hidden by an average. Confluent's [consumer lag monitoring guidance](https://docs.confluent.io/platform/current/monitor/monitor-consumer-lag.html) describes platform signals; use timestamps to estimate age separately.

Compute the offset gap and compare it with timestamps on sample records. The log-end offset (next position) is 1,200 and the group has committed 950. Is the delay 250 seconds?

**Check your answer:** The gap is 250 offset positions. Time delay needs timestamp evidence. Check whether consumption is gaining on incoming work. **VERIFY CURRENT:** monitoring views and client behavior vary by release.

## Readiness check

Explain which records must remain ordered, what a committed offset means for recovery, how to handle repeated side effects, and why an offset gap is not a time measurement. Use a sandbox and synthetic records for any executable practice. These are selected Kafka exercises, not a verified exam blueprint.

## Applied streaming design walkthrough

> **Scope boundary (December 31, 2026):** The public [issuer role summary](https://www.confluent.io/certification/) describes developing and maintaining real-time streaming applications; the complete SCORM preparation lesson remains inaccessible in the public view. These examples reinforce the role, not undisclosed exam tasks.

**Consumer groups and parallelism.** In one classic group consuming a four-partition topic, each partition is assigned to only one active consumer in the group at a time. Four consumers could each own one partition; a fifth can be idle. A second group has independent progress and can read the same records. Rebalance behavior depends on the client/protocol version; planned rollouts should verify partition ownership, processing and offset behavior rather than assume uninterrupted work. [Consumer reference](https://docs.confluent.io/platform/current/clients/consumer.html) **VERIFY CURRENT:** consumer configurations and protocol differences.

**Idempotent processing and recovery.** Imagine an order consumer that records a durable business transaction. It processes order 41 then crashes before committing the next offset. On restart, order 41 can be delivered again. A durable deduplication key in the destination application may make the effect repeatable; simply committing earlier can instead lose work if processing later fails. For Kafka-to-Kafka pipelines, supported transactional processing is a distinct design option; do not claim that enabling producer idempotence guarantees exactly-once side effects in an unrelated external system. Match the recovery strategy to the full system, not the broker alone.

**Lag and capacity.** Approximate offset lag with the log-end offset minus committed next offset. With end 1,200 and committed 950, the offset gap is 250 positions. Not all offset positions necessarily correspond to extant records (compaction or transactional filtering may affect the relationship). Age requires event timestamps. Use per-partition progress and rate measurements: if source write rate is 300 records/second and processing rate is 500 records/second, a backlog of 12,000 records can drain in about 60 seconds at these constant rates, assuming no other bottlenecks. See [consumer lag monitoring](https://docs.confluent.io/platform/current/monitor/monitor-consumer-lag.html).

## Scenario checks and exam distinctions

### Knowledge checks

1. A four-partition topic has five healthy consumers in a single classic consumer group. Is the fifth consumer guaranteed independent useful throughput?
2. Two apps need to independently receive the same stream. Should they share a consumer group?
3. A consumer commits progress before the external database update succeeds and then crashes. What can go wrong?
4. An order is applied successfully but the consumer crashes before committing its offset. What safeguard is appropriate?
5. A 12,000-record backlog is being consumed at 500 records/second while new records arrive at 300 records/second. Estimate catch-up time if these rates remain constant.
6. A team enables producer idempotence. Does this automatically make arbitrary external payment or database side effects exactly once?

### Answer checkpoints

1. No. Within a classic group, one active consumer owns a partition; the fifth may be idle. Review actual ownership and processing before adding consumers.
2. Normally use separate groups because a single group divides assignments while separate group identities maintain independent progress.
3. Processing can be skipped after recovery because committed progress advanced before durable work was completed. Coordinate recovery and commit strategy.
4. Make the business effect idempotent or use a durable deduplication/reconciliation design keyed by operation or event identity. A repeat delivery is possible.
5. Net drain is `500 − 300 = 200 records/second`; `12000 ÷ 200 = 60 seconds`, assuming constant rates, no filtering complications and no new bottleneck.
6. No. Producer idempotence addresses supported Kafka producer retry semantics; externally visible effects require their own suitable transaction or idempotency design.

### Readiness checklist

- Trace business key, partition ownership, offset and recovery.
- Explain delivery and processing separately from external side effects.
- Compute backlog direction and distinguish offset position from time.

## Key terms and phrases

### Terms: Consumer rollout

| Term | Meaning in this guide |
|---|---|
| [Acknowledgment](#consumer-rollout) | Evidence that a record or operation reached a defined processing state. |
| [At-least-once delivery](#consumer-rollout) | A delivery model where a record can be processed more than once. |
| [Commit](#consumer-rollout) | Recording consumer progress so a group can resume from a known position. |
| [Consumer](#consumer-rollout) | An application that reads records from Kafka topics. |
| [Consumer group](#consumer-rollout) | Consumers that coordinate partition ownership under one group identity. |
| [Consumer rollout](#consumer-rollout) | A controlled change to the application or members of a consumer group. |
| [Duplicate effect](#consumer-rollout) | A repeated externally visible action caused by retry or record redelivery. |
| [Idempotency](#consumer-rollout) | Property that repeating an operation does not apply its effect twice. |
| [Partition assignment](#consumer-rollout) | Allocation of partitions to members of a consumer group. |
| [Redelivery](#consumer-rollout) | Delivery of a record again after incomplete progress or retry. |
| [Retry](#consumer-rollout) | Another attempt to process an operation after a failure. |
| [Side effect](#consumer-rollout) | A change outside the consumer's local processing state, such as a payment. |
| [Group identity](#consumer-rollout) | Identifier determining which consumers share assignments and committed progress. |

### Terms: Event contracts

| Term | Meaning in this guide |
|---|---|
| [Business key](#event-contracts) | A stable identifier used to associate related events. |
| [Event contract](#event-contracts) | Agreed meaning and structure of an event record between producers and consumers. |
| [Event identifier](#event-contracts) | Value used to identify or reconcile an individual event. |
| [Key](#event-contracts) | Record field used to associate or partition related events. |
| [Late arrival](#event-contracts) | An event received after a later event or expected time has already been observed. |
| [Ordering](#event-contracts) | Sequence guarantee within a partition, not a global order across partitions. |
| [Partition](#event-contracts) | A subdivision of a topic that stores an ordered sequence of records. |
| [Producer](#event-contracts) | An application that writes records to Kafka. |
| [Record](#event-contracts) | A keyed or unkeyed value written to a Kafka topic. |
| [Schema](#event-contracts) | A defined structure and interpretation for record values. |
| [Topic](#event-contracts) | A named stream of records divided into partitions. |
| [Real-time stream](#event-contracts) | A flow of events made available for ongoing processing. |

### Terms: Consumer progress

| Term | Meaning in this guide |
|---|---|
| [Consumer lag](#consumer-progress) | Difference between a consumer's progress and the partition end position. |
| [Consumer position](#consumer-progress) | Offset at which a consumer is currently reading or will next read. |
| [Event time](#consumer-progress) | Timestamp associated with when an event was created or observed. |
| [Log-end offset](#consumer-progress) | Next offset position at the end of a partition log. |
| [Offset](#consumer-progress) | Position identifying a record within one topic partition. |
| [Offset gap](#consumer-progress) | Difference in positions between a consumer and the partition end. |
| [Timestamp evidence](#consumer-progress) | Record-time information used to estimate age rather than only offset distance. |
| [Throughput](#consumer-progress) | Records or bytes processed during a stated interval. |
| [Watermark](#consumer-progress) | A progress signal used in some stream-processing contexts to reason about event time. |
| [Consumer capacity](#consumer-progress) | Ability to process incoming work at the rate needed to keep up. |
| [Partition end](#consumer-progress) | Current next position after the last available record in one partition. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource. The current issuer scope and contract remain **VERIFY CURRENT**.

| Resource | Access | Estimated time |
|---|---|---:|
| [CCDAK training and certification listing](https://training.confluent.io/learn/courses/1102/confluent-certified-developer-for-apache-kafka-r) | Official exam listing; do not treat its role summary as a detailed blueprint. | 10–20 minutes to check current assessment terms (library estimate). |
| [Confluent Certified Developer Exam Preparation Guide](https://training.confluent.io/learn/courses/1072/confluent-certified-developer-exam-preparation-guide) | Free e-learning; visible description covers program/exam logistics and timing. SCORM lesson is not readable publicly; no detailed objective map is exposed. | No public runtime stated. |
| [Send a first event to Apache Kafka](https://developer.confluent.io/courses/apache-kafka/get-started-hands-on/) | Public tutorial; practice requires Confluent Cloud access and CLI, with possible charges. | 20–35 minutes for selected reading and a paper exercise (library estimate). |
| [Apache Kafka consumer exercise](https://developer.confluent.io/courses/apache-kafka/exercise-kafka-consumers/) | Public lesson; practice needs Python 3 and the course Kafka environment, which may incur cloud charges. | 30–45 minutes for selected reading and a paper exercise (library estimate). |
| [Kafka consumer client reference](https://docs.confluent.io/platform/current/clients/consumer.html) | Public documentation; check the client and platform versions before adapting configuration. | 25–40 minutes for selected reading and a paper exercise (library estimate). |
| [Monitor consumer lag](https://docs.confluent.io/platform/current/monitor/monitor-consumer-lag.html) | Public documentation; metrics and dashboards vary by platform and release. | 20–30 minutes for selected reading and a paper exercise (library estimate). |
