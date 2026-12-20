---
exam_code: DATABRICKS-DATA-ENGINEER-ASSOCIATE
vendor_id: databricks
official_blueprint: https://www.databricks.com/learn/certification/data-engineer-associate
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: source-validated
last_verified: 2026-10-28
upcoming_change_status: none-announced
upcoming_change_checked: 2026-10-28
---

# Databricks Certified Data Engineer Associate Study Guide

> **Independent AI-assisted resource — SOURCES + OBJECTIVES CHECKED; HUMAN REVIEW PENDING.** Objective coverage, citations, volatility labels, links, and exam-integrity compliance were reviewed on October 28, 2026 against all 33 detailed PDF objectives and seven weighted domains. This is not a guarantee that the guide is error-free or current after that date. See the [sources-and-objectives record](../docs/SOURCE-VALIDATION.md#databricks-data-engineer-associate-coverage-record). The [official certification page](https://www.databricks.com/learn/certification/data-engineer-associate) and its linked exam guide are authoritative.

**Library identifier:** `DATABRICKS-DATA-ENGINEER-ASSOCIATE`; Databricks does not publish a short exam code on the official page checked.<br>
**Current baseline:** Detailed official exam guide effective May 4, 2026, with 33 objective bullets; live weighted coverage page and linked PDF checked September 28, 2026.<br>
**Upcoming blueprint change:** None announced as of September 28, 2026. Databricks asks candidates to recheck the official exam guide close to the appointment.<br>
**Lifecycle status:** Active; valid for two years, with the currently live exam required for recertification.<br>
**Assessment:** 45 scored multiple-choice questions, 90 minutes, USD 200, no test aids, online or test-center delivery; English, Japanese, Brazilian Portuguese, and Korean were listed.<br>
**Prerequisite:** None required. The official PDF recommends related training and six months of hands-on Databricks experience. SQL, basic Python/PySpark, ETL, cloud storage, and identity knowledge make the labs more useful.<br>
**Code convention:** The official page says SQL is used where possible and Python otherwise.

**VERIFY CURRENT — governance wording:** The PDF's Domain 7 includes `DENY`, but the [SQL DENY reference](https://docs.databricks.com/aws/en/sql/language-manual/security-deny) limits that statement to `hive_metastore`. A separate [Unity Catalog ABAC DENY beta](https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/deny-policies) supports `MANAGE_ACCESS_CONTROL`, not general `DENY SELECT`. Preserve the objective and distinguish these mechanisms; the library will recheck the unclear exam scope October 5. See the [review evidence](../docs/research/2026-09-28-databricks-data-engineer-associate-deep-review.md).

## Living-guide watch — October 28, 2026

**Current platform context:** Use the official May 4, 2026 Associate exam-guide version. October Databricks releases add up to five independent Lakeflow Jobs triggers in beta, allow pipeline run-as identity to be an account group, and make Lakeflow pipeline system tables generally available. These updates support orchestration, identity and monitoring practice; they do not independently change the published exam objectives. See the [current certification page](https://www.databricks.com/learn/certification/data-engineer-associate) and [October release notes](https://docs.databricks.com/aws/en/release-notes/product/2026/october).

## How to use this guide

Treat the seven percentages as a study-budget signal, not a promise about an individual form. Start with ingestion and transformation, which together account for 43%, then prove that the result can be orchestrated, deployed, diagnosed, optimized, and governed.

```text
source contract -> ingestion state -> bronze evidence -> validated silver
-> consumer-shaped gold -> job/pipeline trigger -> monitored run
-> least-privilege access -> repeatable bundle deployment -> recovery proof
```

For every exercise, retain the input schema, target name, checkpoint or ingestion state, code revision, run ID, principal, grants, data-quality result, row counts, failure evidence, and cleanup. Product names, release states, runtime requirements, pricing, and serverless availability change rapidly; recheck the cited documentation in the cloud where you practice.

> **About related items:** A `Related item:` callout adds prerequisite, architectural, migration, security, operational, or adjacent context that makes the objective easier to understand. It is useful supporting knowledge, not a claim that the item appears verbatim in Databricks' published exam objectives.

## Objective map

| Published domain | Weight | What you must be able to decide or do |
|---|---:|---|
| Databricks Intelligence Platform | 6% | Relate architecture, Delta Lake, Unity Catalog, and compute characteristics to a workload. |
| Data Ingestion and Loading | 21% | Select and implement batch, streaming, incremental, connector, file, and client-driven ingestion. |
| Data Transformation and Modeling | 22% | Clean, join, reshape, aggregate, validate, tune, and publish silver/gold objects. |
| Working with Lakeflow Jobs | 16% | Build task graphs, control flow, triggers, retry behavior, and operational evidence. |
| Implementing CI/CD | 10% | Use Git folders during development and Declarative Automation Bundles for repeatable environment-aware delivery. |
| Troubleshooting, Monitoring, and Optimization | 10% | Move from run history and Spark evidence to a measured correction. |
| Governance and Security | 15% | Choose object lifecycle and apply least-privilege and fine-grained Unity Catalog controls. |

---

## 1. Databricks Intelligence Platform (6%)

### Keep the planes and responsibilities separate

- The **control plane** hosts Databricks-managed services such as the workspace experience and orchestration control. The **compute plane** executes the workload. Exact networking and customer-managed boundaries differ by cloud and compute type.
- **Delta Lake** is the table/storage layer that adds a transaction log, ACID behavior, schema controls, history, and scalable batch/stream processing over cloud object storage.
- **Unity Catalog** is the governance layer for identities, the `catalog.schema.object` namespace, discovery, permissions, lineage, auditing, managed/external data, connections, functions, models, and other governed assets.
- The workspace is a collaboration and operations boundary, not the complete governance hierarchy. A catalog can be bound to workspaces; data privileges and workspace permissions solve different problems.

Start with the current [Databricks platform documentation](https://docs.databricks.com/aws/en/introduction/) and [Unity Catalog overview](https://docs.databricks.com/aws/en/data-governance/unity-catalog/). Be able to trace a notebook query from user or workload identity through compute, Unity Catalog authorization, the table transaction log, and cloud storage.

### Select compute from requirements

| Requirement | Likely starting point | Verify before choosing |
|---|---|---|
| Interactive SQL and BI concurrency | SQL warehouse, often serverless where available | startup, concurrency, channel, auto-stop, data-source/network support, cost |
| Scheduled ETL task graph | serverless jobs or job compute | language/library needs, run isolation, startup, policy, identity, supported features |
| Interactive Python/SQL development | notebook compute | sharing/access mode, idle termination, policy, runtime and library compatibility |
| Declarative incremental pipeline | Lakeflow Spark Declarative Pipelines compute | serverless/classic eligibility, update mode, source and feature support |
| Specialized runtime or unsupported serverless dependency | governed classic compute | access mode, runtime, node family, library and network requirements |

Serverless reduces infrastructure decisions, but does not remove data, identity, dependency, cost, or observability decisions. Classic compute exposes more configuration and therefore more ways to create an unsupported or expensive design. Evaluate runtime support, CPU/memory, autoscaling, Photon eligibility, startup, isolation, library compatibility, network reachability, and the DBU plus cloud-infrastructure cost model.

> **Related item:** An autoscaling cluster cannot split one oversized partition or move driver-only work to executors. Compute selection follows the execution plan and bottleneck; it does not substitute for inspecting them.

---

## 2. Data Ingestion and Loading (21%)

### Choose by source behavior and ownership

| Mechanism | Strong fit | State and failure questions |
|---|---|---|
| `COPY INTO` | idempotent incremental file loading for straightforward batch arrivals | Which files were previously loaded? What schema/format options and validation mode apply? |
| Auto Loader (`cloudFiles`) | scalable incremental file discovery and streaming ingestion | Where are checkpoint and schema state? How are new/type-changing fields handled? Can arrivals be out of order? |
| Lakeflow Connect managed connector | supported database, SaaS, file, or streaming source where Databricks should manage more ingestion plumbing | connector release state, gateway/staging/connection, CDC semantics, schedule, destination, schema evolution |
| Standard/community/partner connector | broader source support or more customization | maintenance owner, secrets, offset/replay behavior, compatibility and support boundary |
| JDBC/ODBC/REST client in a notebook/job | bounded custom extraction or API integration | pagination/watermark, rate limit, retry, duplicate prevention, secret handling, landing versus direct table write |
| local upload/UI | tiny ad hoc learning or exploration | size, reproducibility, provenance, security; not a production ingestion strategy |

The official objectives explicitly include batch, streaming, incremental, local files, Lakeflow Connect standard and managed connectors, `COPY INTO`, Auto Loader, and JDBC/ODBC/REST clients. Use the current [Lakeflow Connect concepts](https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/) because connectors have different release states and architectures.

### Implement file ingestion deliberately

`COPY INTO target FROM source FILEFORMAT = ...` tracks previously loaded files and is a simple choice for repeatable incremental batch loads. Already loaded files are skipped even if their contents later change. A forced reload can create duplicate business records; file tracking is not deduplication by order or customer key. Understand target existence, source access, validation, schema and format options, and how a forced reload differs from normal idempotent behavior. Review the [COPY INTO reference](https://docs.databricks.com/aws/en/sql/language-manual/delta-copy-into).

Auto Loader exposes the `cloudFiles` Structured Streaming source. Its state is not just the target table: checkpoint and schema locations are operational assets. The [Auto Loader overview](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/) describes directory listing and file-notification modes; current guidance recommends managed file events for most suitable workloads. File notification improves discovery scale but does not guarantee arrival order.

```python
raw = (
    spark.readStream.format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("cloudFiles.schemaLocation", schema_path)
    .option("rescuedDataColumn", "_rescued_data")
    .load(source_path)
)
```

Schema inference guesses a starting contract; schema evolution decides what happens when input changes; enforcement and rescue prevent silent corruption. Make an explicit choice among failing, adding columns, rescuing unexpected fields, quarantining bad records, or controlled type widening. Never equate “the stream ran” with “the data is acceptable.” Compare expected versus actual schema, parse errors, rescued-data rates, duplicates, missing keys, freshness, and source-to-target counts. Use current [schema-evolution guidance](https://docs.databricks.com/aws/en/data-engineering/schema-evolution).

### Separate discovery, triggering and schema recovery

Directory listing and file events describe **how files are discovered**, not whether the query is finite or continuously running. An AvailableNow trigger can drain currently available input through a bounded streaming run. Each independent query needs its own durable checkpoint; deleting or sharing checkpoints changes recovery assumptions.

The [Auto Loader schema reference](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/schema) documents an operational surprise: `addNewColumns` updates schema state, then stops the stream when it encounters a new field. A restart uses the evolved schema. Plan a supported restart and compatible target-table evolution; retrying cannot repair every type mismatch or missing permission. `rescue` instead captures unexpected fields without adding them to the schema. When an explicit schema is supplied, the default evolution behavior differs; choose it deliberately.

The read snippet above does not start ingestion. A real lab also needs a configured streaming write, checkpoint, trigger and target, plus source/schema/target permissions. Verify persisted target rows and progress after restart; constructing a DataFrame is not proof of a completed load.

### Land semi-structured and unstructured data safely

- Parse nested JSON into typed structs; select nested fields, use `explode` for arrays only when the intended output grain is clear, and preserve the raw payload or source pointer for replay.
- Do not infer a production schema from a tiny or unrepresentative sample.
- Record source file, ingestion timestamp, batch/run ID, and source business key where appropriate.
- Separate transport success from semantic quality. A valid JSON object can still violate the business contract.
- Use a Unity Catalog volume for governed non-tabular files where file semantics are required; use a table for queryable records.

> **Related item:** Exactly-once processing is an end-to-end property. A checkpoint can prevent a streaming engine from reprocessing known offsets, but an API retry, changed source file, non-idempotent side effect, or lost target transaction can still duplicate or omit business effects.

---

## 3. Data Transformation and Modeling (22%)

### Make bronze, silver, and gold responsibilities testable

- **Bronze** preserves source fidelity, provenance, and replayability. Avoid destructive cleansing that makes source reconciliation impossible.
- **Silver** applies types, keys, deduplication, normalization, quality rules, reference joins, late-data handling, and quarantine. “Clean” must be expressed as tests.
- **Gold** serves a consumer grain and contract: dimensional facts/dimensions, aggregates, features, or another product-specific model.

Medallion names are a useful pattern, not mandatory object types. A silver table without an owner, contract, quality result, and recovery path is not trustworthy merely because it is named `silver`.

### Transform in SQL and PySpark

Be fluent with equivalent operations: select/alias/cast, `withColumn`, filter, null handling, conditional logic, strings/dates, nested-field access, `explode`, grouping, `count`, approximate distinct counts, averages and descriptive summaries. Know why transformations are lazy and actions trigger execution.

For joins, reason about output grain before syntax:

| Operation | Main risk or decision |
|---|---|
| inner join | unmatched rows disappear; prove whether that is intended |
| left join | right-side duplication can multiply the left grain; unmatched values become null |
| cross join | Cartesian growth; use only with a bounded intentional design |
| broadcast join | avoid large shuffle for a genuinely small relation; measure and respect threshold/memory |
| union | SQL `UNION` deduplicates; PySpark `DataFrame.union` preserves duplicates and aligns by position. Choose name-aware alignment when required |
| deduplication | define duplicate key and winner ordering; `distinct` is not a business survivorship rule |

The [PySpark union reference](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.union.html) confirms that DataFrame union does not remove duplicate rows. `unionByName` addresses column alignment; business-key survivorship is still a separate rule.

The following **batch** example selects the latest event before validating its amount. Assume timestamp/sequence metadata is typed and each `(order_id, source_updated_at, source_sequence)` tuple is unique; detect ambiguous ties first.

```python
from pyspark.sql import functions as F, Window

metadata_ok = (
    F.col("order_id").isNotNull()
    & F.col("source_updated_at").isNotNull()
    & F.col("source_sequence").isNotNull()
)
missing_metadata = bronze.filter(~metadata_ok)
w = Window.partitionBy("order_id").orderBy(
    F.col("source_updated_at").desc(), F.col("source_sequence").desc()
)
latest = (
    bronze.filter(metadata_ok)
    .withColumn("winner", F.row_number().over(w))
    .filter(F.col("winner") == 1)
    .drop("winner")
)
checked = latest.withColumn(
    "amount_value", F.expr("try_cast(amount AS DECIMAL(18,2))")
)
amount_ok = F.col("amount_value").isNotNull() & (F.col("amount_value") >= 0)
silver = checked.filter(amount_ok)
quarantine = checked.filter(~amount_ok)
```

Keep the original `amount` alongside the parsed value for diagnosis. The [TRY_CAST reference](https://docs.databricks.com/aws/en/sql/language-manual/functions/try_cast) explains malformed/overflow handling for supported conversions. An ordinary cast under ANSI behavior can fail the query; null substitution must be intentional. If a latest event is invalid, quarantine it rather than silently reviving an older valid value. Negative amounts are rejected here as an explicit exercise rule; a real returns model may allow them.

This batch window is not a streaming deduplication recipe: a streaming workload needs supported state, watermark, late-data and update semantics. Reconcile source rows, missing metadata, superseded versions, accepted latest records and quarantined latest records separately.

Validate row count, key uniqueness, null/type rules, accepted ranges, referential integrity, aggregation reconciliation, and rejected-record behavior. Test empty inputs, duplicate keys, malformed nested data, late arrivals, missing reference rows, and a rerun.

### Publish the right object

- A **table** persists data and supports independent lifecycle and reuse.
- A **view** stores a query and computes on read; use for an interface or security/logic layer where read-time work is acceptable.
- A **materialized view** persists derived results and refreshes them through managed pipeline behavior; use when repeated computation and acceptable freshness justify it.
- A **streaming table** incrementally processes streaming input and retains pipeline state.

Choose from latency, refresh, cost, write/read semantics, lineage, ownership, and recovery—not from the object name alone.

### Tune only after locating the bottleneck

Inspect the plan and Spark UI. A large shuffle may suggest better filtering before a join, different join order, valid broadcast, key repartitioning, or skew treatment. Spill may require less per-partition state, better partition sizing, or more memory. A slow driver may indicate excessive `collect`, result materialization, task scheduling, or metadata work.

Know the intent of `spark.sql.shuffle.partitions`, `spark.default.parallelism`, executor/driver memory, and `spark.sql.autoBroadcastJoinThreshold`, but avoid memorizing universal values. Change one hypothesis at a time and remeasure duration, throughput, shuffle read/write, spill, task distribution, failure rate, and cost.

Current Databricks guidance favors [liquid clustering](https://docs.databricks.com/aws/en/delta/clustering) and [predictive optimization](https://docs.databricks.com/aws/en/optimizations/predictive-optimization) for suitable Unity Catalog managed tables. Clustering improves data skipping/layout; it does not repair a bad join, tiny-file-producing application, missing filter, or incorrect model.

> **Related item:** Partition count is both parallelism and per-task-size control. Too few partitions create long/large tasks; too many create scheduler and file overhead. The right value comes from measured data size, operators, skew, compute, and target file behavior.

---

## 4. Working with Lakeflow Jobs (16%)

A Lakeflow Job is an orchestration definition; a task is a unit of work; a trigger decides when a run starts. The current [Lakeflow Jobs overview](https://docs.databricks.com/aws/en/jobs) covers time- and event-based triggers and the job/task/trigger model.

### Build a graph with explicit contracts

- Use notebook, Python/script, SQL, pipeline, dashboard, dbt, JAR, or other supported task types according to the workload—not one giant notebook.
- Declare dependencies so independent tasks can run in parallel and dependent tasks cannot race.
- Pass small control values between tasks; persist substantive datasets in governed storage.
- Assign a stable run-as service principal for production and grant only what the graph needs.
- Define parameters, timeout, retry, notification, concurrency, and compute behavior.

Control flow includes retry policies, `Run if` dependency outcomes, if/else branching, and for-each loops. Retries suit transient failures only when the task is idempotent or compensating. A permanent schema or permission error should fail clearly. Cleanup/notification tasks may need `All done` or failure-specific conditions. Review [job control flow](https://docs.databricks.com/aws/en/jobs/control-flow).

[Run-if semantics](https://docs.databricks.com/aws/en/jobs/run-if) matter after branching. Excluded dependencies are treated differently from failures, and if **all** dependencies are excluded, the downstream task is also excluded regardless of its run-if condition. Thus `All done` is not an unconditional finally block. Give required cleanup an appropriate dependency path and test success, failure and all-excluded branches. Keep publication behind a real quality gate.

### Select a trigger from the freshness contract

- A schedule is simple for predictable periodic processing but may poll when no data changed.
- A file-arrival trigger reduces idle runs for file-driven work; account for arrival batching and event limitations.
- A table-update trigger aligns downstream work with upstream table change; verify supported tables and update semantics.
- Continuous mode suits a continuously operating workload, with different retry/cost behavior.
- A manual/API trigger fits externally coordinated or operator-approved execution.

Separate **event observed**, **run started**, **data complete**, and **consumer published** timestamps. A successful scheduled run can still publish stale or incomplete data.

> **Related item:** Orchestration retry and streaming checkpoint recovery operate at different layers. Restarting a job task should reuse or intentionally replace the correct checkpoint and must not create two writers for the same state or target.

---

## 5. Implementing CI/CD (10%)

### Use Git folders for development, bundles for delivery

Databricks Git folders (formerly Repos) support interactive source-control work: clone, branch, edit, commit, pull, push, and collaborate through the remote provider. Current guidance says Git folders are for interactive development; production CI/CD should use versioned artifacts and workload identity with [Declarative Automation Bundles](https://docs.databricks.com/aws/en/dev-tools/bundles/) (formerly Databricks Asset Bundles).

A bundle normally contains source plus a `databricks.yml` graph of jobs, pipelines, artifacts, variables, permissions, and targets. Understand:

```text
source + tests + bundle config
-> validate
-> build immutable/versioned artifact
-> deploy as non-human identity to dev target
-> integration test
-> approve/promote same revision to production target
-> observe, reconcile, and roll forward/back by policy
```

- `databricks bundle validate` resolves and checks configuration for a target.
- `databricks bundle deploy` creates or updates declared workspace resources.
- `databricks bundle run` invokes a deployed resource for testing or operation.
- Variables and target overrides hold environment differences; they should not fork business logic.
- State and resource identity prevent every deployment from becoming a disconnected duplicate.

Keep secrets out of Git and bundle files. Authenticate CI with an approved workload identity, constrain its workspace and Unity Catalog permissions, and protect the production branch/environment. Test code, configuration, permissions, resource references, and a real run. See [CI/CD on Databricks](https://docs.databricks.com/aws/en/dev-tools/ci-cd/).

> **Related item:** A pull request proves that a change was reviewed; it does not prove that the deployed artifact came from that commit. Retain commit SHA, artifact version, bundle target, deployment identity, deployment output, resource IDs, and post-deploy test evidence.

---

## 6. Troubleshooting, Monitoring, and Optimization (10%)

### Triage from outside inward

1. Confirm the intended job, parameters, trigger, run-as principal, code revision, target environment, and input freshness.
2. Use run history and the task graph to locate the first failed, blocked, skipped, retried, or unusually slow task.
3. Read the specific error and distinguish startup, library, authentication/authorization, input/schema, application, resource, or downstream-service failure.
4. For Spark execution, inspect the job/stage DAG, task-time distribution, shuffle read/write, spill, skew, failed tasks, executor loss, and driver/executor memory.
5. Compare with a known-good run and the change history.
6. Apply the smallest evidence-supported correction, rerun safely, reconcile outputs, and document prevention.

Do not increase memory reflexively. Driver OOM often comes from `collect`, large result display, broadcast materialization, or metadata/listing. Executor OOM may arise from oversized/skewed partitions or state. A long stage with one straggler suggests skew; uniformly slow tasks suggest I/O, CPU, serialization, or insufficient parallelism. High shuffle and spill point to operator/partition/join choices.

Use the [Spark UI guide](https://docs.databricks.com/aws/en/optimizations/spark-ui-guide/) to connect symptoms to stages and tasks. For jobs, preserve run duration, queue/startup, task attempts, output, notifications, and repair history. Monitor application correctness as well as infrastructure: row counts, duplicates, rejected records, freshness, latency, throughput, target version, and consumer SLO.

Optimization has a before/after contract. Record workload, data version/volume, compute, runtime, plan, duration, cost proxy, shuffle/spill, file count/size, and correctness result. Liquid clustering and predictive optimization are table-layout/maintenance tools; they do not eliminate workload-level measurement.

> **Related item:** A green job is an orchestration result, not a data-quality result. A production run can succeed after reading zero files, filtering every row, writing duplicates, or publishing the wrong partition unless those conditions are asserted.

---

## 7. Governance and Security (15%)

### Choose managed versus external lifecycle

| Asset | Databricks/Unity Catalog role | Drop/lifecycle implication |
|---|---|---|
| managed table or volume | governs metadata and underlying data lifecycle at managed storage | dropping removes governed object and data according to platform behavior |
| external table or volume | governs an explicitly registered external path while another owner retains file lifecycle | dropping registration does not normally delete underlying files |

External does not mean ungoverned. Avoid overlapping paths, bypass access through raw cloud credentials, and unclear ownership. Prefer the three-level namespace and stable owner groups.

### Convert lifecycle deliberately

Domain 7 also asks about conversion. Current [managed-conversion guidance](https://docs.databricks.com/aws/en/tables/convert-to-managed) documents `ALTER TABLE ... SET MANAGED` for an eligible external Delta table, preserving supported metadata and history. An external table uses neither `MOVE` nor `COPY`; those options belong to foreign-table conversion. Confirm source type, ownership, runtime/serverless requirements, clients, storage capacity and dependencies first.

**VERIFY CURRENT:** External-table rollback with `UNSET MANAGED` is a bounded rollback of a prior conversion, currently documented within 14 days. It is not a universal command to turn any managed table into an external table. Do not simulate conversion with an unchecked drop/recreate or assume copied data preserves permissions/history. Add conversion and rollback checks to Lab 8 only in a disposable supported environment.

### Apply privilege hierarchy and separation of duties

Unity Catalog authorization combines ownership and privileges on securables. A reader commonly needs `USE CATALOG`, `USE SCHEMA`, and `SELECT`; writers need the appropriate modification and traversal privileges; creators need the relevant `CREATE` privilege on a parent. Exact privileges depend on the object and action, so use the current [privileges reference](https://docs.databricks.com/aws/en/data-governance/unity-catalog/manage-privileges/privileges).

```sql
GRANT USE CATALOG ON CATALOG prod_sales TO `grp_sales_readers`;
GRANT USE SCHEMA ON SCHEMA prod_sales.gold TO `grp_sales_readers`;
GRANT SELECT ON TABLE prod_sales.gold.daily_revenue TO `grp_sales_readers`;
```

Grant to account groups and service principals, not individuals. Assign ownership to durable groups. `REVOKE` removes a grant at its origin; it does not create an overriding denial of access inherited from another grant or group. Inspect the complete privilege path. The PDF's `DENY` wording remains an unresolved scope issue: legacy SQL `DENY` and the current limited ABAC DENY beta are different mechanisms. Do not issue a legacy `DENY SELECT` statement against a Unity Catalog object. Validate with a positive test and a negative test from the actual user or workload identity.

### Select the fine-grained control

- A **dynamic view** can join, reshape, filter, or mask through query logic and is useful as a curated interface.
- A table **row filter** returns whether each row is visible; a **column mask** returns the visible value for a column. These are table-specific controls.
- **ABAC** attaches centrally managed policies to governed tags and is recommended by current Databricks guidance for consistent controls across many tables.

The [Unity Catalog access-control overview](https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/) explains how privileges, ABAC, table controls, and workspace bindings complement one another. Current [row-filter and column-mask guidance](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/) includes runtime, operation, sharing, API, time-travel, clone, and performance limitations. Treat ABAC and fine-grained controls as volatile: verify runtime support and restrictions before relying on them.

Separate policy author, tag steward, data owner, platform admin, and workload identity where risk requires it. Protect policy UDFs and governed tags, log administrative changes, and test direct table access, view access, each persona, null/unexpected values, and write paths.

> **Related item:** Fine-grained controls do not protect a copy exported to an ungoverned location. Combine least privilege, storage isolation, egress controls, lineage/audit, retention, and downstream handling with row/column policy.

---

## Integrated scenarios

### Scenario 1: governed incremental orders

Files arrive out of order in cloud storage and occasionally add a field. Use an external volume and Auto Loader with a durable checkpoint and schema location. Preserve bronze provenance and rescued data. In silver, cast types, reject missing keys, deduplicate by order ID plus source update time, and reconcile accepted/rejected counts. Publish a gold daily aggregate. Orchestrate quality and publish tasks so gold cannot run after a failed validation. Grant the ETL principal write access and analysts read access only to gold. A valid answer connects file discovery, schema evolution, replay, business deduplication, task dependencies, grants, and evidence.

### Scenario 2: reusable multi-environment pipeline

Develop code in a Git folder on a feature branch. Package the transformation, tests, job, permissions, and target variables in a Declarative Automation Bundle. CI validates and tests, builds a versioned artifact, deploys to development using workload identity, runs integration/replay/negative-access tests, then promotes the same revision to production after approval. Do not put secrets or environment-specific business logic in Git. Retain commit, artifact, deploy and run evidence.

### Scenario 3: slow and unsafe consumer table

A job is green but late; one Spark task runs much longer, the target has duplicates, and analysts can see sensitive columns. Stop treating this as one “performance” issue. Use the Spark UI to prove skew, define a deterministic duplicate winner, revalidate the consumer grain, then measure a join/repartition correction. Apply least-privilege gold access plus a suitable mask or ABAC policy, including negative tests and runtime checks. Reconcile correctness before claiming the optimization succeeded.

## Worked engineering decisions and useful reading

These original cases are study exercises, not copies of vendor sample questions.

1. **Recover a new-column stop:** Auto Loader saves an evolved schema and fails after discovering `promotion_code`. Retain checkpoint/schema state, verify the target accepts the new column and use the supported restart path. Deleting the checkpoint to make the error disappear can create replay problems.
2. **Avoid stale fallback:** Order 2 has an older valid amount and a newer malformed amount. Rank all eligible events first, then quarantine the invalid latest record. Filtering invalid values before ranking would present obsolete data as current.
3. **Trace an unexpected reader:** A direct table grant was revoked, but an account group still has catalog-level SELECT. Inspect inherited/group grants and remove access at the intended source. A local revoke is not a deny override; use the appropriate data-control design.
4. **Prove a cleanup branch:** An if/else branch excludes every parent of an `All done` task. That task is also excluded. Redesign dependencies if cleanup must run for both branches and test the graph, including the no-data path.

The March 24, 2026 [Auto Loader file-events article](https://community.databricks.com/t5/technical-blog/auto-loader-with-file-events-simplified-file-discovery-at-scale/ba-p/151203), by Databricks employee Murali Talluri, is useful for a 20–30-minute discovery-architecture worksheet. Trace storage events through the managed service/cache to independent stream checkpoints. Compare notification-resource ownership and permissions with classic notification mode.

Corroborate the design with the [current file-events reference](https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/file-events-explained): first runs, migration and long inactivity can require directory listing. Managed events do not mean listing disappears or imply that a file-arrival job trigger has the same role as ingestion state. The article was readable through web retrieval; no cloud notifications or migration were executed here.

## Diagnostic questions with answers

1. **Does file-level idempotence prevent duplicate business events?** No. Two different files can carry the same order; forced reload can also repeat records.
2. **Why can adding a column stop Auto Loader?** In add-new-columns mode it records the evolved schema before failing; recovery includes a supported restart and compatible target schema.
3. **Are file notifications a streaming trigger?** They discover arrivals. The trigger controls execution cadence or a bounded run; checkpoint state controls progress.
4. **Why rank before rejecting a bad latest amount?** Otherwise an older valid version can silently replace the current invalid event. Quarantine makes the defect visible.
5. **Is one timestamp enough for deterministic deduplication?** Only if it uniquely orders each key; otherwise add a meaningful unique tie-breaker or reject ambiguity.
6. **Does DataFrame union behave like SQL UNION?** It preserves duplicates and aligns by position; SQL UNION removes duplicate result rows.
7. **Does All done always execute cleanup?** No. All-excluded dependencies exclude the task too; verify the actual branch graph.
8. **Does bundle validation prove a deployed job works?** No. It checks configuration, while permissions, dependencies and output correctness need deployment/run evidence.
9. **Can revoking one SELECT remove all read access?** No. Other direct, inherited or group grants may remain.
10. **Is UNSET MANAGED a universal reverse conversion?** No. Current documentation describes a limited rollback path for a supported prior conversion.

## Hands-on labs

**Execution boundary, September 28:** Twelve local Python reference-model assertions checked the declared latest-event/quarantine policy, including 25 input permutations. Both Python examples parsed successfully. This was not Spark or Databricks execution, and it does not test casting compatibility, streaming state, permissions or service behavior. All eight service labs remain proposed.

1. **Platform and compute:** Run the same bounded SQL/DataFrame workload on two eligible compute options. Record startup, duration, execution evidence, isolation, supported features, and cost considerations; justify the choice.
2. **`COPY INTO`:** Load a small file set twice, prove normal idempotent behavior, add one file, validate the increment, and test a malformed-record path.
3. **Auto Loader:** Ingest JSON with checkpoint/schema state, add a column and a malformed record, inspect rescued/quarantined data, restart, and prove no accidental duplicate business effects.
4. **Silver and gold:** Parse nested JSON, explode one array at a defined grain, join a reference table, deduplicate deterministically, validate quality, and publish one table plus one view or materialized view with a written rationale.
5. **Lakeflow Job:** Build a DAG with parallel preparation, conditional validation, publish, and failure notification/cleanup. Test retryable and permanent failures and inspect run history.
6. **Bundle delivery:** Put a job and its code into a bundle with development/production targets. Validate and deploy to a safe environment, run a smoke test, and record resource identity and revision.
7. **Evidence-led tuning:** Introduce a skewed join, locate the straggler/shuffle in Spark UI, make one supported correction, and compare correctness, duration, shuffle/spill, and task distribution.
8. **Unity Catalog security:** Create managed and external test assets, grant through groups, test `GRANT`/`REVOKE`, add a row filter or column mask where supported, perform positive/negative tests, then clean up without deleting unintended external data.

## Readiness checklist

- [ ] I can trace identity, compute, Unity Catalog, Delta Lake, and cloud storage for a query.
- [ ] I can choose compute from workload, runtime, library, isolation, startup, and cost needs.
- [ ] I can distinguish `COPY INTO`, Auto Loader, Lakeflow Connect, client extraction, and local upload.
- [ ] I can explain where ingestion/checkpoint/schema state lives and how it is recovered.
- [ ] I can handle schema inference, enforcement, evolution, rescue, and malformed records deliberately.
- [ ] I can design for out-of-order, duplicate, late, missing, and replayed input.
- [ ] I can parse nested JSON and define output grain before exploding arrays.
- [ ] I can explain bronze, silver, and gold responsibilities as contracts.
- [ ] I can implement casts, null handling, filters, columns, aggregations, and summaries in PySpark/SQL.
- [ ] I can predict inner, left, cross, broadcast, and union consequences.
- [ ] I can write a deterministic business deduplication rule.
- [ ] I can validate counts, keys, types, ranges, references, freshness, and rejected rows.
- [ ] I can choose table, view, materialized view, or streaming table from lifecycle and latency.
- [ ] I can explain lazy evaluation and locate the action that starts execution.
- [ ] I can interpret shuffle partitions, parallelism, broadcast threshold, and memory settings as hypotheses.
- [ ] I can distinguish liquid clustering/predictive optimization from query-plan correction.
- [ ] I can model a Lakeflow Job as jobs, tasks, dependencies, and triggers.
- [ ] I can choose schedule, file-arrival, table-update, continuous, or external triggering.
- [ ] I can design retry, conditional branch, loop, cleanup, timeout, and notification behavior.
- [ ] I can distinguish a successful run from complete and correct published data.
- [ ] I can use Git folders for interactive source-control collaboration.
- [ ] I can describe bundle source, variables, targets, resources, artifacts, permissions, and state.
- [ ] I can validate, deploy, and run a bundle with a non-human CI identity.
- [ ] I can prove the deployed revision rather than infer it from a merged branch.
- [ ] I can use job history to locate the first failed or delayed task.
- [ ] I can classify startup, dependency, identity, data, application, resource, and downstream failure.
- [ ] I can use Spark UI to identify skew, shuffle, spill, executor loss, and driver pressure.
- [ ] I can measure an optimization without sacrificing correctness.
- [ ] I can distinguish managed and external data lifecycle.
- [ ] I can apply catalog/schema/object traversal and action privileges through groups.
- [ ] I can distinguish workspace/resource permission from data permission.
- [ ] I can choose a dynamic view, table filter/mask, or ABAC policy.
- [ ] I can state why fine-grained-control runtime and operation limitations must be rechecked.
- [ ] I can run positive and negative authorization tests as the real principal.
- [ ] I can solve the three integrated scenarios without relying on product-name recognition alone.
- [ ] I will recheck the live page and linked official PDF shortly before the exam.

## Final review routine

1. Reopen the official page and its linked PDF; compare title, weights, effective date, question/language/delivery details, and any change notice with this page.
2. Mark every detailed PDF bullet `explain`, `implement`, `diagnose`, or `recheck`; close only the marked gaps.
3. Complete at least one ingestion-to-gold build, one bundle deployment, one Spark diagnosis, and one negative-permission test from a fresh environment.
4. Take one ethical assessment, classify misses by objective and decision error, and return to documentation/labs.
5. Stop collecting resources when you can explain the mechanism, choose among alternatives, implement safely, and prove the result.

## Key terms and phrases

**Databricks Intelligence Platform**

| Term or phrase | Meaning |
|---|---|
| [Control plane](#keep-the-planes-and-responsibilities-separate) | The platform services that coordinate management and orchestration. Compute resources execute the data-processing workload. |
| [Data lineage](#keep-the-planes-and-responsibilities-separate) | The chain of sources and transformations that produced a dataset or model input, useful for explaining a result or assessing change impact. |
| [Transaction](#keep-the-planes-and-responsibilities-separate) | A group of database operations whose changes are committed together or discarded together within the guarantees of the database. |
| [Unity Catalog](#keep-the-planes-and-responsibilities-separate) | Databricks’ governance layer for organizing data and AI assets and managing permissions, lineage and discoverability across supported workloads. |
| [Delta table](#keep-the-planes-and-responsibilities-separate) | A table backed by data files and a transaction log that records committed versions and supports consistent reads. |
| [Photon](#select-compute-from-requirements) | A Databricks execution engine that accelerates eligible compute operations. Inspect the actual plan and workload to assess the effect. |
| [SQL warehouse](#select-compute-from-requirements) | Compute serving SQL queries for clients, notebooks or dashboards. Its sizing and concurrency affect waits and execution. |

**Data Ingestion and Loading**

| Term or phrase | Meaning |
|---|---|
| [Incremental processing](#choose-by-source-behavior-and-ownership) | Processing newly arrived or changed records relative to remembered progress instead of recomputing the full dataset. |
| [Watermark](#choose-by-source-behavior-and-ownership) | An event-time progress threshold used by a streaming design to decide how long to retain certain state or accept late records. |
| [Offset](#choose-by-source-behavior-and-ownership) | A source position used to track progress through an ordered input, such as the last processed position within one partition. |
| [Change data capture (CDC)](#choose-by-source-behavior-and-ownership) | Capturing inserts, updates and deletes so downstream consumers can apply changes rather than reload the entire source. |
| [Idempotence](#choose-by-source-behavior-and-ownership) | Repeatedly applying the same logical input leaves the same intended state as applying it once, which makes retry and replay safer. |
| [Auto Loader](#implement-file-ingestion-deliberately) | A Databricks ingestion mechanism that discovers new files in cloud storage and processes them incrementally. |
| [Schema evolution](#implement-file-ingestion-deliberately) | Handling changes to data structure over time, such as an added column, while preserving explicit compatibility rules for consumers. |
| [Checkpoint](#separate-discovery-triggering-and-schema-recovery) | Durable progress and state that let a streaming query resume after interruption. |
| [Schema](#separate-discovery-triggering-and-schema-recovery) | The declared structure and types expected for stored data. Compare producer and consumer expectations before accepting a changed field. |

**Data Transformation and Modeling**

| Term or phrase | Meaning |
|---|---|
| [Medallion architecture](#make-bronze-silver-and-gold-responsibilities-testable) | A sequence in which bronze keeps source-level data, silver cleans and reconciles records, and gold publishes data for particular uses. |
| [Aggregation](#make-bronze-silver-and-gold-responsibilities-testable) | Combining a group of records into a summary such as count, sum or average, at a declared grouping level. |
| [Quarantine](#make-bronze-silver-and-gold-responsibilities-testable) | Retaining rejected records and rejection reasons separately so they can be investigated without contaminating trusted outputs. |
| [Null value](#transform-in-sql-and-pyspark) | A marker for a missing or unknown value. Count and comparison operations may treat it differently from a supplied zero. |
| [Join](#transform-in-sql-and-pyspark) | Combining records from multiple inputs according to a matching condition. A repeated key can yield more rows than either input leads you to expect. |
| [Inner join](#transform-in-sql-and-pyspark) | A join retaining only pairs of rows satisfying its matching condition. |
| [Left outer join](#transform-in-sql-and-pyspark) | A join preserving each left-hand row. A missing right-hand match yields nulls in the right-side result columns. |
| [Deduplication](#transform-in-sql-and-pyspark) | Recognizing repeated representations of the same event or business entity under a defined key and selection rule. |
| [Reconciliation](#transform-in-sql-and-pyspark) | Comparing source and target results for the same scope, such as record counts and amounts in a given business day. |
| [Broadcast join](#transform-in-sql-and-pyspark) | A join that distributes the smaller side to participating workers to reduce movement of the larger side, subject to memory fit. |
| [Streaming table](#publish-the-right-object) | A maintained table that applies incremental processing to arriving records and retains the resulting data for readers. |
| [Materialized view](#publish-the-right-object) | A view with stored query results maintained by refresh, trading refresh and storage work for faster access to results. |
| [Clustering](#tune-only-after-locating-the-bottleneck) | Organizing related data together according to chosen columns or expressions so selective reads can skip more unrelated storage. |
| [Managed table](#tune-only-after-locating-the-bottleneck) | A table for which the platform manages both the metadata and the lifecycle of its underlying data. |
| [Liquid clustering](#tune-only-after-locating-the-bottleneck) | A Delta table layout technique organizing files around chosen keys to reduce scanning for relevant filters. |

**Working with Lakeflow Jobs**

| Term or phrase | Meaning |
|---|---|
| [Task dependency](#build-a-graph-with-explicit-contracts) | A link in a job’s execution graph that constrains when one task can run relative to another. |
| [Service principal](#build-a-graph-with-explicit-contracts) | A nonhuman identity that can own or run scheduled jobs, applications or deployment workflows under explicitly granted permissions. |
| [Job trigger](#select-a-trigger-from-the-freshness-contract) | The event or schedule that starts a job. The trigger says when work begins, while dependencies decide execution order. |

**Implementing CI/CD**

| Term or phrase | Meaning |
|---|---|
| [Bundle](#use-git-folders-for-development-bundles-for-delivery) | A version-controlled description of project files and Databricks resources deployed together into a target environment. |
| [Git folder](#use-git-folders-for-development-bundles-for-delivery) | A workspace folder linked to a Git repository for interactive development. A successful pull updates the working copy but does not approve a production release. |
| [Bundle target](#use-git-folders-for-development-bundles-for-delivery) | A named environment configuration for deploying a bundle. The same job definition can use different workspace settings in development and production. |

**Troubleshooting, Monitoring, and Optimization**

| Term or phrase | Meaning |
|---|---|
| [Data freshness](#triage-from-outside-inward) | The age or lag of data visible to a consumer relative to the agreed source time or publication expectation. |
| [Data skew](#triage-from-outside-inward) | An unequal distribution of records or workload across keys or partitions that can produce an overloaded partition or long-running tasks. |
| [Task graph](#triage-from-outside-inward) | A directed graph of work units and prerequisite relationships, used to plan what can run after an upstream result. |

**Governance and Security**

| Term or phrase | Meaning |
|---|---|
| [External table](#choose-managed-versus-external-lifecycle) | A registered table over externally managed storage, requiring separate attention to the object grants and storage location. |
| [Volume](#choose-managed-versus-external-lifecycle) | A Unity Catalog object providing governed file access for non-tabular data, such as source documents or model artifacts. |
| [Row filter](#select-the-fine-grained-control) | A rule that determines which rows a query may return for a given user or context. |
| [Fine-grained access control](#select-the-fine-grained-control) | Restricting access to part of a table. A row filter can restrict which regions a user sees, while a column mask can hide sensitive values. |
| [Column mask](#select-the-fine-grained-control) | A rule that changes the value visible in a column according to policy or user context while leaving the source value intact. |
| [Time travel](#select-the-fine-grained-control) | Reading a retained earlier table version or timestamp, useful for reproducing a report or comparing changes. |

**Diagnostic questions with answers**

| Term or phrase | Meaning |
|---|---|
| [Rollback](#diagnostic-questions-with-answers) | Returning to an earlier state after a failed change. For a database transaction, this discards eligible uncommitted work. |

## Places to learn

This is not a complete list and is not meant to be consumed in full. Pick one primary explanation route, use the official objectives as the gap list, build the labs, and add a practice source only for diagnosis. Times below are provider-listed where the page exposes them; otherwise they are clearly labeled planning estimates. Commercial content can lag the May 2026 blueprint, especially where it still says Repos, Delta Live Tables, or Asset Bundles without the current Git folders, Lakeflow Spark Declarative Pipelines, or Declarative Automation Bundles names.

| Resource | Access | Estimated time |
|---|---|---:|
| [Official certification page](https://www.databricks.com/learn/certification/data-engineer-associate) and [May 4, 2026 exam guide](https://www.databricks.com/sites/default/files/2026-05/databricks-certified-data-engineer-associate-exam-guide-may-2026-000.pdf) | Public | 1–2 hr to map objectives and recheck details |
| Six self-paced courses named in the official PDF through [Databricks Academy](https://customer-academy.databricks.com/) | Free account or customer/partner Academy entitlement; catalog visibility varies | 18–30 hr planning estimate including labs; vendor does not expose a stable public total |
| [Databricks Data Engineering learning paths](https://community.databricks.com/t5/learning-paths/ct-p/databricks-learning-paths) | Free public learning-path catalog; course and lab entitlements vary | Select courses by objective; confirm current Academy access and duration |
| [Databricks Free Edition](https://www.databricks.com/learn/free-edition) plus the eight labs in this guide | Free account; product limits apply | 12–24 hr |
| [Databricks documentation](https://docs.databricks.com/aws/en/introduction/) | Public; select only objective gaps | 8–20 hr selected reading and implementation |
| [Databricks Certified Data Engineer Associate Study Guide](https://www.oreilly.com/library/view/databricks-certified-data/9781098166823/) by Derar Alhussein | O’Reilly subscription or purchase; February 2025 baseline | Previously recorded 9 hr 49 min provider estimate, not reverified because access was blocked; allow 15–25 hr with labs and May 2026 gap check |
| [O’Reilly Databricks Data Engineer Associate Certification Prep in 2 Weeks](https://www.oreilly.com/live-events/databricks-data-engineer-associate-certification-prep-in-2-weeks/0636920093415/) | O’Reilly subscription/live-event availability | 16 hr provider duration across four sessions; verify current dates and start/end times |
| [Pluralsight certification path](https://www.pluralsight.com/paths/databricks-certified-data-engineer-associate) | Subscription; public path listing | 3 courses, 3 hours and a practice exam are listed. Compare the public course outline with the seven exam domains before selecting lessons |
| [Udemy preparation course by Derar Alhussein](https://www.udemy.com/course/databricks-certified-data-engineer-associate/) | Paid; updated August 2026 for May 2026 version | Previously recorded 6 hr 4 min video; access blocked on September 28, so runtime/update metadata needs confirmation; allow 12–20 hr with exercises |
| [LinkedIn Learning Data Engineer Associate Cert Prep](https://www.linkedin.com/learning/databricks-certified-data-engineer-associate-cert-prep-49701013) | Subscription, released August 17, 2026 | 5h 1m. Compare the course outline with the official exam guide to select review topics. |
| [Whizlabs certification training and practice](https://www.whizlabs.com/databricks-certified-data-engineer-associate/) | Paid; verify current blueprint, question count, labs, and displayed durations after sign-in | 6–15 hr library planning estimate; current public retrieval returned no usable course detail, so verify syllabus and runtime |
| Official sample questions inside the exam-guide PDF | Public; original vendor examples | 30–60 min plus remediation; do not memorize or redistribute |
| [Databricks YouTube channel](https://www.youtube.com/@Databricks) | Public; select current product sessions | 2–6 hr selected viewing, then reproduce the demonstrations |

No exact current MeasureUp product was independently verified. Avoid products claiming real, leaked, recalled, or guaranteed exam questions. Practice should test reasoning against documentation and hands-on behavior, not reproduce protected exam content.
