---
exam_code: ELASTIC-CERTIFIED-ENGINEER
vendor_id: elastic
official_blueprint: https://www.elastic.co/training/elastic-certified-engineer-exam
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# ELASTIC-CERTIFIED-ENGINEER Elastic Certified Engineer Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official ELASTIC-CERTIFIED-ENGINEER scope](https://www.elastic.co/training/elastic-certified-engineer-exam) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

Six areas and 23 task checks follow the exam page. Verify the release and try each exercise in a disposable training cluster. [Access and preparation notes](../docs/references/elastic.md)

**Preparation** — Experience deploying Elasticsearch is intended. The Elasticsearch Engineer course and self-paced plan are suggested options.

**VERIFY CURRENT.** Timed, proctored three-hour practical exam in English on Elasticsearch clusters. Practice with Elastic documentation. Verify target version and remote environment in the FAQ before scheduling. [Official ELASTIC-CERTIFIED-ENGINEER scope](https://www.elastic.co/training/elastic-certified-engineer-exam)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. For published weights see the [Official ELASTIC-CERTIFIED-ENGINEER scope](https://www.elastic.co/training/elastic-certified-engineer-exam). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Task checks |
|---|---|---|
| [Elasticsearch Architecture](#domain-1) | — | 2 |
| [Data Management](#domain-2) | — | 5 |
| [Data Ingestion & Processing](#domain-3) | — | 6 |
| [Searching Data](#domain-4) | — | 6 |
| [Cluster Management](#domain-5) | — | 2 |
| [Security & Access Control](#domain-6) | — | 2 |

## Elasticsearch Architecture {#domain-1}

[Official ELASTIC-CERTIFIED-ENGINEER scope](https://www.elastic.co/training/elastic-certified-engineer-exam)

### 1 · Shard placement {#practice-1}

A shard holds a portion of an index. Replicas hold additional copies for availability and read capacity. Separate primary data size from total storage and check whether node roles and placement constraints allow all copies to be assigned. [Elasticsearch distributed architecture](https://www.elastic.co/docs/deploy-manage/distributed-architecture)

**Try it** — Sketch two eligible data nodes. Keep each primary separate from its matching replica and reserve room for operational overhead.

**Additional practice** — These independent checks follow the published topic order.

- [ ] **1.1** — Trace a log entry from a shipper to a dashboard. Identify the node role that runs pipeline processors and the role that stores shards.
- [ ] **1.2** — Sketch a single-node index with one replica. Explain why both copies of the same shard cannot be assigned until a second eligible node exists.

## Data Management {#domain-2}

[Official ELASTIC-CERTIFIED-ENGINEER scope](https://www.elastic.co/training/elastic-certified-engineer-exam)

### 2 · Index design {#practice-2}

Mappings determine how fields are interpreted. A template can apply a consistent design when new matching indices are created. Use a keyword field for a literal identifier, text for prose and a date field for event time. Check a new index before switching an alias. [Elasticsearch explicit mapping](https://www.elastic.co/docs/manage-data/data-store/mapping/explicit-mapping)

**Try it** — Compare the mapping of an older index with a newly created test index. Plan how retained data should move.

**Additional practice** — These independent checks follow the published topic order.

- [ ] **2.1** — Design an index for purchase events. Inspect its settings before loading data because changing the primary shard count later requires a different operation.
- [ ] **2.2** — Match new fields ending in _id to keyword. Index a fresh customer_id and inspect its mapping. A preexisting field would not test the template.
- [ ] **2.3** — Sketch a rollover and retention policy for daily logs. Use the lifecycle explanation to identify the unmet condition if the write index stays in place.
- [ ] **2.4** — Simulate the winning template for logs-class-demo. Confirm it enables a data stream and that sample records include a valid @timestamp.
- [ ] **2.5** — Point a read alias at two generations and designate one write index. Verify a new document lands in the designated generation.

## Data Ingestion & Processing {#domain-3}

[Official ELASTIC-CERTIFIED-ENGINEER scope](https://www.elastic.co/training/elastic-certified-engineer-exam)

### 3 · Ingestion and validation {#practice-3}

An ingest pipeline applies processors to incoming documents before indexing. A successful transformation still needs to match the destination field types. Test normal, missing and malformed fields before adopting a pipeline for a data stream or migration. [Elasticsearch ingest pipelines](https://www.elastic.co/docs/manage-data/ingest/transform-enrich/ingest-pipelines)

**Try it** — Sketch three inputs, the expected processor output and the destination mapping. Mark whether each should be indexed or handled as a failure.

**Additional practice** — These independent checks follow the published topic order.

- [ ] **3.1** — Compare importing a historical file with collecting a growing log. Choose a continuous collector for the latter and explain how it tracks progress.
- [ ] **3.2** — Map an order containing several product and price pairs. Use nested objects if a query must match both values within the same line item.
- [ ] **3.3** — Index a product code with leading zeros, a description and a quantity. Preserve exact codes, analyze prose and keep quantities numeric for sums.
- [ ] **3.4** — Compare backfilling a derived field with the Update By Query API and copying documents with the Reindex API to change a field type. Use a newly mapped destination for the type change and verify counts before switching readers.
- [ ] **3.5** — Simulate a pipeline with one valid timestamp and one malformed value. Check the parsed output and how the rejected record is identified.
- [ ] **3.6** — In Streams, preview a processor against two log formats. Compare the resulting field names and types before relying on them in a dashboard.

## Searching Data {#domain-4}

[Official ELASTIC-CERTIFIED-ENGINEER scope](https://www.elastic.co/training/elastic-certified-engineer-exam)

### 4 · Retrieval and analysis {#practice-4}

Text matching, exact filters and semantic retrieval answer different questions. Aggregations summarize the selected records. Define the eligible documents before evaluating ranking or comparing a metric across buckets. [Quickstart for vector and full-text search](https://www.elastic.co/docs/solutions/search/get-started/quickstarts)

**Try it** — Make five sample documents with dates and descriptions. Apply a validity rule and compare a phrase search with a meaning-based search over the survivors.

**Additional practice** — These independent checks follow the published topic order.

- [ ] **4.1** — Compare a phrase search for blue sky with a query requiring both words. A record containing sky blue distinguishes order from mere presence.
- [ ] **4.2** — Require a text match and restrict results to open orders. Check that the status filter affects eligibility without adding to the relevance score.
- [ ] **4.3** — Bucket orders by region and compute average value per bucket. Check one average manually using the records with a value in that region.
- [ ] **4.4** — Write an ES|QL pipeline that filters failed requests before counting by service. Reversing those steps loses the individual status field after grouping.
- [ ] **4.5** — Compare a paraphrased question with an exact product code lookup. Check whether semantic retrieval finds the paraphrase and an exact field preserves the code.
- [ ] **4.6** — Query a local index and a remote index with matching names. Include a cluster qualifier and inspect cluster-level results for skipped sources.

## Cluster Management {#domain-5}

[Official ELASTIC-CERTIFIED-ENGINEER scope](https://www.elastic.co/training/elastic-certified-engineer-exam)

### 5 · Cluster health {#practice-5}

A yellow cluster has allocated primaries but lacks at least one replica. A red cluster has an unassigned primary. Identify affected indices and explain allocation constraints before scheduling maintenance or relying on a remote cluster. [Elasticsearch cluster health status](https://www.elastic.co/docs/api/doc/elasticsearch/operation/operation-cluster-health)

**Try it** — Draw the possible placements of a primary and its replica on one eligible node, then add another.

**Additional practice** — These independent checks follow the published topic order.

- [ ] **5.1** — For a yellow cluster, inspect unassigned replicas and allocation explanations. Red would indicate at least one unavailable primary.
- [ ] **5.2** — Compare remote connectivity with replication progress. A connected remote can still have a follower whose checkpoint trails its leader.

## Security & Access Control {#domain-6}

[Official ELASTIC-CERTIFIED-ENGINEER scope](https://www.elastic.co/training/elastic-certified-engineer-exam)

### 6 · Role design {#practice-6}

Cluster privileges and access to a particular index serve different purposes. A role should reflect the actual operations a person or service needs. Define a read-only reporting role against an explicit dataset and review all other grants to the same account. [Elastic user roles](https://www.elastic.co/docs/deploy-manage/users-roles/cluster-or-deployment-auth/user-roles)

**Try it** — Create a matrix of two roles and three operations. Compare their combined grants with the intended reporting duties.

**Additional practice** — These independent checks follow the published topic order.

- [ ] **6.1** — Design a reporting role for one index family. Verify sample reads succeed while writes and reads outside that family remain denied.
- [ ] **6.2** — Review a staging checklist for client and node connections. Verify encrypted transport and trusted certificate identities separately from user permissions.

## Hands-on lab

A training index contains three fictional orders with amounts 10, 12 and 15. The first two are paid. The third is pending.

Plan an explicit numeric mapping for amount and an exact-value status field. Predict the sum for paid orders and compare it with the total after an accidental duplicate of the second order.

**Expected reasoning** — The correct sum is 22. A duplicate raises it to 34. Check document identifiers and ingest acknowledgments before adjusting a query. Use stable order identifiers to test replay behavior.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — An index has four 10 GB primaries and one replica per primary. How much data must be placed?
2. [Practice 2](#practice-2) — A new template was added but old documents still have the wrong field type. Why?
3. [Practice 3](#practice-3) — A processor produces a date string that the destination rejects. What remains to be checked?
4. [Practice 4](#practice-4) — A search for return policies ranks relevant material but includes expired documents. What criterion was missing?
5. [Practice 5](#practice-5) — A single eligible data node serves searches but the cluster is yellow with one replica requested. Why?
6. [Practice 6](#practice-6) — A reader role is correct but a test account can modify records. Which assumption needs testing?

## Answers and reasoning

1. Four primaries hold 40 GB. Their replicas add 40 GB for 80 GB before overhead. Check capacity per eligible node as well as the total.
2. A template change does not rewrite existing data. Create the desired mapping and validate a reindexed sample before changing the read target.
3. Compare the actual output with the date formats accepted by the mapped field. Validate both the processor and the destination.
4. Make the validity rule a hard filter. Judge relevance within eligible results and verify the denominator used for each aggregation.
5. The two copies cannot occupy the same node. Another eligible node may permit placement if capacity and allocation rules also allow it.
6. Additional roles can grant broader rights. Review every assigned role and the target index pattern before concluding the reader role failed.

## Readiness checklist

- [ ] [Elasticsearch Architecture](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Data Management](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Data Ingestion & Processing](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Searching Data](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Cluster Management](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Security & Access Control](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning in context |
|---|---|
| [Shard placement](#practice-1) | A shard stores part of an index. |
| [Index design](#practice-2) | A mapping defines field types and how values are indexed. |
| [Ingestion and validation](#practice-3) | An ingest pipeline applies processors before indexing. |
| [Retrieval and analysis](#practice-4) | A query specifies matching documents. An aggregation summarizes a set of documents. |
| [Cluster health](#practice-5) | A replica provides an additional copy of a primary shard. |
| [Role design](#practice-6) | A role groups privileges for an approved function. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official ELASTIC-CERTIFIED-ENGINEER scope](https://www.elastic.co/training/elastic-certified-engineer-exam) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Elasticsearch Engineer](https://www.elastic.co/training/elasticsearch-engineer) | Elastic's recommended course and linked self-paced plan. Account and paid enrollment/subscription or scheduled delivery may be required. Check the current version and plan access. | **Duration conflict:** the course page lists 24 hours/four days; Elastic's current training FAQ says the updated version is 32 hours/four days. Confirm the enrolled course edition with Elastic. |
| [Quickstart for vector and full-text search](https://www.elastic.co/docs/solutions/search/get-started/quickstarts) | Public tutorial. A hosted project may require an account and incur charges. Compare the results of a sample query using full-text and vector search. Explain when an exact term matters more than semantic similarity. The tutorial includes broader search features. Confirm availability in the target release. | Under 10 minutes after setup (provider) |
| [Elasticsearch explicit mapping](https://www.elastic.co/docs/manage-data/data-store/mapping/explicit-mapping) | Public documentation. Hands-on work requires an authorized environment. Choose field types for a timestamp, a description and an identifier. Predict how dynamic mapping might differ and identify how to inspect the actual definitions. Check syntax against the Elasticsearch release used for practice. | About 25–40 minutes for selected reading and a paper exercise (library estimate) |
