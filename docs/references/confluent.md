# Confluent Certified Developer for Apache Kafka

**Confluent** · Credential or exam identifier **CCDAK** · December 20, 2026

> **Independent AI-assisted reference** · Public evidence checked. **VERIFY CURRENT** access, eligibility and exam version with the issuer. Official terms take precedence.

## Access and scope

The training portal lists 90 minutes. Starting the exam workflow opens a 48-hour completion window.

Develop, deploy and maintain applications that use Kafka APIs for real-time streaming.

## Practice scenario

Sketch an order stream. Choose a partition key, then trace the effect of a consumer retry on an invoice total.

Related study for comparison — [DP-700 · Implementing Data Engineering Solutions Using Microsoft Fabric](../../guides/DP-700-implementing-data-engineering-solutions-microsoft-fabric.md). This is optional background. The practice scenario is independent of the issuer’s assessment.

## What to recheck

Confirm identity, purchase validity and the start window before selecting Start Learning Now.

**Evidence confidence** · High for public credential identity. Individual eligibility and booking untested. This reference covers selected topics only. No enrollment or lab was performed.

## Official sources

- [Credential listing or guide · training.confluent.io](<https://training.confluent.io/learn/courses/1102/confluent-certified-developer-for-apache-kafka-r>)
- [Program and registration information · www.confluent.io](<https://www.confluent.io/certification/>)

## Study plan by topic

These are independent study themes. The listing relies on JavaScript and the detailed question allocation could not be verified.

For developers and solution architects. Match the training portal name to government ID before scheduling. Proctored, 90 minutes. Complete within 12 months after purchase. Selecting Start Learning Now starts a 48-hour window. Select Start Learning Now only when ready and verify the remaining purchase period.

[Issuer information](https://training.confluent.io/learn/courses/1102/confluent-certified-developer-for-apache-kafka-r)

### Event contracts

A producer writes records to a topic. Ordering is local to a partition, so related events need a consistent placement strategy when their order matters. Choose a stable business key and define how consumers interpret the record value and event identifier.

Sketch two customer histories on two partitions. Mark which event pairs must remain in order and which can be processed independently. Two readers disagree on the global sequence of events across partitions. Which guarantee did the design assume?

**Check your answer** — Partition order does not establish a single global order. Keep dependent records together where required and define how to handle late arrivals. [Supporting material](https://developer.confluent.io/courses/apache-kafka/get-started-hands-on/)

### Consumer rollout

A consumer group distributes partition ownership among its members. A committed offset records where processing should continue for that group. Preserve the intended group identity through a rollout and coordinate offset commits with completed work.

On paper process record 42, record the last committed position and interrupt the sequence before updating it. An application finishes a side effect and stops before committing its next offset. What can happen on restart?

**Check your answer** — The record may be delivered again. Make the effect safe to repeat or record a durable operation identifier and reconcile duplicates. [Supporting material](https://docs.confluent.io/platform/current/clients/consumer.html)

### Consumer progress

Offset lag measures how far a consumer position trails the partition end. It is distinct from the age of an event. Inspect progress per partition before changing capacity. One slow partition can be hidden by an average.

Compute the offset gap and compare it with timestamps on a sample of waiting records. The log-end offset (next position) is 1,200 and the group has committed 950. Is the delay 250 seconds?

**Check your answer** — The gap is 250 offset positions. Time delay requires timestamp evidence. Check whether consumption is gaining on incoming work. [Supporting material](https://docs.confluent.io/platform/current/monitor/monitor-consumer-lag.html)

### Suggested reading

- [Send a first event to Apache Kafka](https://developer.confluent.io/courses/apache-kafka/get-started-hands-on/) — Trace a sample event from a producer to a topic and back to a reader. Record which topic and payload confirm the round trip. Public tutorial. Practice requires Confluent Cloud access and the CLI. Charges may apply. About 20–35 minutes for selected reading and a paper exercise (library estimate). Cloud console and CLI examples cover the event flow. Client application code requires further study.

- [Apache Kafka consumer exercise](https://developer.confluent.io/courses/apache-kafka/exercise-kafka-consumers/) — Trace the consumer configuration, group identifier and subscription for a test topic. Predict which messages a new group can read under its offset policy. Public lesson. Practice requires Python 3, pip and access to the course Kafka environment. Cloud charges may apply. About 30–45 minutes for selected reading and a paper exercise (library estimate). The exercise uses Python. Check the corresponding client APIs when studying Java.
