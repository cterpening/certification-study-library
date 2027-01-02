---
exam_code: DP-600
vendor_id: microsoft
official_blueprint: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-600
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: source-validated
last_verified: 2026-10-28
upcoming_change_status: none-announced
upcoming_change_checked: 2026-10-28
---

# DP-600 Implementing Analytics Solutions Using Microsoft Fabric Study Guide

[November 20 source check and study resources](../docs/research/2026-11-20-microsoft-refresh-group-06.md#dp-600)

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The October 28, 2026 team refresh reconciles the complete guide and detailed objectives with current public exam, product and learning evidence. See the [October group report](../docs/research/2026-10-28-microsoft-refresh-group-01.md#dp-600) and the [sources-and-objectives record](../docs/SOURCE-VALIDATION.md#dp-600-coverage-record). Known source conflicts and unexecuted exercises remain explicit. This is not human review or live product validation. The [official blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-600) is authoritative.

**Current baseline:** Skills measured as of October 19, 2026<br>
**Blueprint reconciliation (October 28, 2026):** The October 19 English outline is now accepted. The revision capitalizes Visual query editor differently; domain weights and the other extracted objectives are unchanged. Earlier July bytes and dated reviews remain archived. No later revision is announced on the checked official page.<br>
**Official source:** [DP-600 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-600)
**Practice routing — VERIFY CURRENT (October 28, 2026):** The [credential page](https://learn.microsoft.com/en-us/credentials/certifications/fabric-analytics-engineer-associate/) routes Practice Assessment to AI Skills Navigator with sign-in. No assessment was launched or its question content inspected. Recheck the vendor launch route before relying on an older direct link below; a practice result does not establish coverage of another exam code.<br>

## How to use this guide

DP-600 tests the contract between an analytical source, a governed Fabric item and a semantic model consumed by people or AI. For every design, trace:

1. business grain, freshness, history, security and latency requirements;
2. lakehouse, warehouse, eventhouse, shortcut/OneLake integration and semantic-model choices;
3. ingestion/access, transformation, dimensional model and quality rules;
4. workspace/item/data-layer access and governance metadata;
5. storage mode, relationships, DAX, refresh/fallback and performance;
6. version control, deployment, lineage/impact analysis and rollback;
7. SQL, KQL, DAX or visual-query evidence that proves correctness.

> **About related items:** A `Related item:` callout adds prerequisite, operational, architectural, or adjacent context that makes the current topic easier to understand. It is useful supporting knowledge, not a claim that the item appears verbatim in the published exam objectives.

Work the ten labs or tabletop unavailable capabilities, and answer all 44 original checks. No Fabric tenant or Power BI engine lab was executed during this review.

## Objective map

| Published domain | Weight | Central question |
|---|---:|---|
| Maintain a data analytics solution | 25–30% | Is the solution securely governed, reusable and deployable without breaking downstream consumers? |
| Prepare data | 45–50% | Is data in the right store, grain, shape and quality for repeatable analysis? |
| Implement and manage semantic models | 25–30% | Does the model express trusted business meaning with correct security, scale and performance? |

---

## 1. Maintain a data analytics solution

### Security and governance layers

Fabric authorization is layered. Workspace roles grant broad collaborative capability; item permissions can share a specific artifact; data-plane controls restrict rows, columns, objects or files. Always grant at the lowest layer that satisfies the task and test through the same endpoint the consumer uses.

| Layer | Typical control | Question to prove |
|---|---|---|
| Workspace | Admin, Member, Contributor, Viewer | Can this person create/manage all workspace content or only consume it? |
| Item | Read, share/build or item-specific permission | Can the person discover/use this exact lakehouse, warehouse, eventhouse or semantic model? |
| SQL/data store | SQL granular permissions, RLS, CLS/OLS, masking | Which schemas, objects, rows and columns can this identity query? |
| OneLake/file | OneLake security roles or file/folder access under current capabilities | Can a non-SQL/Spark/OneLake path bypass the intended restriction? |
| Semantic model | Build, RLS, OLS | Can the consumer create reports and see only allowed business data? |

[Secure and govern analytics data](https://learn.microsoft.com/en-us/training/paths/secure-govern-analytics-data/) emphasizes that workspace/item access and data-store security complement one another. A Viewer plus semantic-model RLS is common for report consumers; a workspace Contributor can have broader data access than RLS testing suggests. Validate `View as` and a real restricted test identity, Direct Lake/DirectQuery behavior and downstream export/build routes.

Row-level security filters rows. Column-level or object-level security hides columns/tables/metadata. Dynamic data masking changes displayed values but is not equivalent to denying access. File-level controls govern direct OneLake/file access. Choose the control at the actual exposure path, not from its name.

Apply sensitivity labels to supported items to communicate and enforce information-protection behavior under configured policies. Endorsement signals trust: promoted is owner/community recommendation; certified requires the organization's certification process; master-data endorsement identifies authoritative reusable data under current Fabric behavior. Endorsement does not grant permission or prove technical quality. Document owner, definition, lineage, freshness and support SLA.

> **Related item:** A semantic model can correctly enforce RLS while a user with direct lakehouse or warehouse access reads the underlying rows. Secure every path, including SQL, OneLake, Spark, XMLA, Analyze in Excel and export where applicable.

### Worked example — A narrow OneLake role does not remove a broad grant

**Practice check.** When a Direct Lake connection has both SSO and a fixed identity, identify the operation being authorized. Queries check the current user while refresh framing and transcoding use the fixed identity. With SSO disabled the fixed identity determines source access at query time too. [Integrate Direct Lake Security - Microsoft Fabric | Microsoft Learn](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-security-integration)

A manager belongs to an East-only role but also qualifies for the lakehouse's `DefaultReader` role through `ReadAll`. The narrow role does not cancel the broader grant. [OneLake roles](https://learn.microsoft.com/en-us/fabric/onelake/security/data-access-control-model) grant access; they are not deny rules. Inspect direct, group and virtual membership before changing a role. Follow the [role-management guidance](https://learn.microsoft.com/en-us/fabric/onelake/security/create-manage-roles) to remove the unwanted broad access, then retest as the manager. Workspace Admin, Member and Contributor access is broader still.

The [secured-data engine matrix](https://learn.microsoft.com/en-us/fabric/onelake/security/read-secured-data) also matters: supported engines filter rows/columns, while an unauthorized external engine can be blocked when it cannot safely filter. Direct Lake must use OneLake mode for this path; the SQL endpoint needs user-identity access mode. Eventhouse's listed RLS-only integration and authorized third-party engine support have separate preview boundaries.

For [Direct Lake security](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-security-integration), distinguish SSO from a fixed connection identity and model-owner permissions needed for framing. Model rules do not secure direct source access. OneLake OLS can restrict data while a user with model Build permission still discovers model schema names; protect sensitive metadata with model OLS and appropriate metadata/Git access.

### Analytics development lifecycle

Configure supported Git integration at the workspace and map the correct branch/directory. Treat the workspace as a deployable environment, not the only copy. Define branch strategy, ownership, secrets/connections/parameters, conflict handling and synchronization direction. Review unsupported-item and serialization limitations before assuming a complete workspace round trip.

A Power BI Desktop project (`.pbip`) decomposes report and semantic-model definitions into source-control-friendly files. Store text definitions, not credentials or local caches. Use deterministic formatting, small changes and validation. A `.pbit` template packages report/model structure without data for reuse; `.pbids` describes a data-source connection experience; a shared semantic model centralizes measures/security/business meaning for thin reports. They solve different reuse problems.

Deployment pipelines move supported Fabric/Power BI items across stages. Configure stage workspaces, deployment rules/bindings/parameters and approval/testing. A successful deployment proves artifact movement, not data correctness. The current [Fabric CI/CD guidance](https://learn.microsoft.com/en-us/fabric/cicd/cicd-overview) adds variable-library value sets and API/tooling choices; check supported item types and provider-specific service-principal support rather than assuming every portal feature has identical automation support. Validate connections, credentials, refresh, permissions, semantic-model queries and downstream reports after promotion.

Use lineage view and impact analysis before changing or deleting lakehouses, warehouses, dataflows, semantic models or shared fields/measures. Automated lineage can be incomplete for external or dynamically referenced consumers, so combine it with ownership/usage records. Classify changes as additive, compatible or breaking and keep rollback artifacts.

The XMLA endpoint allows supported external tools and APIs to inspect/deploy/manage semantic models under workspace capacity and permission requirements. Use read-only versus read/write modes appropriately, service principals/managed identities where supported, transactions and backups/versioned metadata. Test processing and queries after deployment.

> **Related item:** Git synchronization, deployment pipelines and XMLA deployment are three lifecycle mechanisms. Decide which owns each artifact so two automation paths do not overwrite the same production model.

---

## 2. Prepare data

### Choose and connect to the data store

[Explore Fabric analytics data stores](https://learn.microsoft.com/en-us/training/paths/explore-analytics-data-stores/) frames OneLake as the tenant-wide logical data lake. Choose the item from workload rather than team title:

| Store | Strong fit | Query/processing strengths |
|---|---|---|
| Lakehouse | Delta/Parquet data, Spark engineering plus SQL analytics | Open-file lake patterns, notebooks, shortcuts and SQL read access |
| Warehouse | Governed relational analytics and dimensional models | Supported transactional T-SQL for relational analytics |
| Eventhouse | High-volume time/event/telemetry and Real-Time Intelligence | KQL ingestion, exploration and near-real-time analysis |
| Semantic model | Curated business metrics/relationships/security for BI and AI | DAX and report/agent consumption; Import, DirectQuery, Direct Lake or composite choices |

Create connections with the correct authentication, gateway and privacy/credential boundary. Prefer managed organizational connections and least privilege. Record owner, source, credential rotation, network/gateway, refresh, data classification and support responsibility.

OneLake catalog supports discovery across governed Fabric data. Real-Time hub focuses streaming/event sources. A OneLake shortcut references data without making another managed copy; validate source availability, security propagation, supported format/location and lifecycle. OneLake integration can expose applicable Eventhouse data or semantic-model storage paths without indiscriminate duplication. **VERIFY CURRENT:** shortcut, mirroring, OneLake integration and catalog names/capabilities evolve rapidly.

Choose ingest/copy when you need an owned snapshot, transformation boundary, independent retention/performance or source isolation. Choose access/shortcut when freshness, minimized duplication and shared ownership outweigh source dependency. Record data movement, egress, residency, deletion and schema-change behavior.

### OneLake integration has a source-specific freshness contract

[Eventhouse availability](https://learn.microsoft.com/en-us/fabric/real-time-intelligence/event-house-onelake-availability) writes a Delta representation asynchronously. Database enablement covers new tables; explicitly include existing tables when historic backfill is required. Default batching can delay visibility up to three hours or until suitably sized files form. The documented target is configurable from five minutes to three hours, with a small-file tradeoff. Monitor actual mirroring latency. KQL retention also governs the OneLake representation; disabling availability soft-deletes that representation. This is not an independent backup or proof of immediate report freshness.

[Semantic-model OneLake integration](https://learn.microsoft.com/en-us/fabric/enterprise/powerbi/onelake-integration-overview) exports supported Import tables after refresh. It does not export measures, DirectQuery/hybrid tables or calculation-group tables. Exported data retains the last successful refresh state. Current access rules differ when model RLS/OLS exists: write users can access exports, while Read+Build also permits access when no such roles exist. Do not assume a consumer receives a personalized, RLS-filtered Delta copy.

### Transform to an analytical contract

[Design and transform analytics data](https://learn.microsoft.com/en-us/training/paths/design-transform-analytics-data/) covers Dataflows Gen2/Power Query, Spark notebooks and T-SQL. Select by source, scale, team skill, required libraries, transaction semantics and operations:

- Dataflows Gen2 provide low-code Power Query transformations and destinations; preserve query folding when it pushes work efficiently to the source.
- notebooks use Spark SQL/PySpark for distributed transformation and Delta-table operations; partition/file sizing and idempotency matter.
- T-SQL provides views, functions, stored procedures and set-based warehouse transformations.
- visual query tools support interactive selection/filter/aggregation and can expose generated logic for review.

Define the target grain before joining. A fact row describes a business event/snapshot at one grain; dimensions describe analysis context. Use surrogate keys when source/business keys are unstable or history requires them. Conformed dimensions enable comparable measures across facts. Handle late-arriving facts/dimensions and slowly changing attributes deliberately.

Star schemas favor understandable one-to-many filter paths. Denormalization reduces runtime joins but duplicates data and creates update responsibility. Aggregations precompute a higher grain for speed; retain detail or drill-through strategy. Views encapsulate reusable query logic; stored procedures coordinate multi-step parameterized transformations; functions return reusable computations under engine limitations.

Data-quality order matters:

1. profile distribution, uniqueness, nulls, type and referential integrity;
2. normalize types/time zones/codes and retain raw evidence;
3. define duplicate business key and survivorship rule;
4. join with known cardinality and inspect unmatched/exploding rows;
5. impute, reject or flag missing values with business approval;
6. aggregate only after detail grain is correct;
7. reconcile counts, totals and exceptions to source controls.

An accidental many-to-many join can produce valid-looking but inflated totals. Prove row counts and key uniqueness before and after every merge. Make transformation reruns idempotent and partition-aware; avoid many tiny Delta files and unbounded full-table rewrites.

### Worked example — A declared key does not repair duplicate dimensions

Two fact rows for customer 42 contain sales of 100 and 40. The dimension accidentally has two matching customer-42 rows. A naive join produces four rows and a sales total of 280 instead of 140. In [Fabric Warehouse constraints](https://learn.microsoft.com/en-us/fabric/data-warehouse/table-constraints), primary, unique and foreign keys use `NOT ENFORCED`; declaring a key does not reject the bad data. Validate uniqueness and orphan rows in the load, and use a date-effective match when two dimension rows intentionally represent history. Reconcile totals before publishing measures.

### Query and analyze with the right language

SQL is natural for relational/set-based warehouse and SQL-endpoint analysis. KQL is natural for event/time-series exploration in Eventhouse. DAX evaluates semantic-model measures in filter/row context. The visual query editor builds supported transformations/queries interactively. Know how equivalent select/filter/group operations differ, but do not treat the languages as interchangeable.

For SQL, practice joins, CTEs, window functions, grouping, null semantics, views and stored procedures. For KQL, practice `where`, `project`, `extend`, `summarize`, time windows and joins. For DAX, practice measures with variables, `CALCULATE`, iterators, table filters, time/context transitions, window and information functions. Validate totals and filter context, not just a sample row.

> **Related item:** Power Query/M shapes data before model evaluation; DAX calculates over the semantic model at query/refresh time depending on object type. A transformation and a measure can return the same sample result but have different refresh, storage and security behavior.

#### Worked example — one fixture across four query routes

Use this original four-row fixture independently in the chosen store and semantic model. These are expected arithmetic results, not observed Fabric or DAX outputs.

| Region | Quantity | UnitPrice | Status |
|---|---:|---:|---|
| East | 2 | 10 | Posted |
| East | 3 | 10 | Draft |
| West | 4 | 5 | Posted |
| West | 1 | 10 | Posted |

In [Dataflow Gen2](https://learn.microsoft.com/en-us/fabric/data-factory/tutorial-end-to-end-dataflow), add a typed Revenue custom column with `[Quantity] * [UnitPrice]`. Merge a two-row RegionOwner lookup with unique Region keys; retain unmatched regions for review. Verify that four input rows still produce four enriched rows. A duplicate lookup key can multiply revenue before any aggregate runs.

For the [Visual query editor](https://learn.microsoft.com/en-us/fabric/data-warehouse/tutorial-visual-query), load the prepared table, select Region/Revenue/Status, filter Status to Posted, and group by Region with Sum of Revenue. Inspect the generated SQL and the actual result instead of assuming the canvas preview covers the full data.

```sql
SELECT Region, SUM(Quantity * UnitPrice) AS Revenue
FROM dbo.StudySales
WHERE Status = 'Posted'
GROUP BY Region
ORDER BY Region;
```

```kusto
StudySales
| where Status == "Posted"
| extend Revenue = Quantity * UnitPrice
| summarize Revenue = sum(Revenue) by Region
| order by Region asc
```

For a semantic model containing the same StudySales table, this proposed [DAX summary query](https://learn.microsoft.com/en-us/dax/summarizecolumns-function-dax) applies the filter inside the grouping expression:

```dax
EVALUATE
SUMMARIZECOLUMNS(
    StudySales[Region],
    FILTER(StudySales, StudySales[Status] = "Posted"),
    "Revenue", SUMX(StudySales, StudySales[Quantity] * StudySales[UnitPrice])
)
ORDER BY StudySales[Region]
```

All four routes should produce **East = 20, West = 30** for these inputs. The Draft row adds 30 if accidentally included; dropping the West/1/10 row produces 20 rather than 30 there. SQL-store freshness, KQL ingestion and semantic-model framing/permissions remain separate. Python and SQLite arithmetic checks were performed locally for the fixture; no Fabric, KQL, DAX, visual-editor or Power Query engine was executed.

**Question:** Why can adding a duplicate lookup row change totals?

**Answer:** A nonunique merge can multiply fact rows before grouping; reconcile cardinality and grain, not just fluent chart labels.

[Primary reference 1](https://learn.microsoft.com/en-us/fabric/data-warehouse/visual-query-editor) · [Primary reference 2](https://learn.microsoft.com/en-us/kusto/query/summarize-operator?view=microsoft-fabric) · [Primary reference 3](https://learn.microsoft.com/en-us/dax/calculate-function-dax) · [Primary reference 4](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-group-by-transact-sql?view=sql-server-ver17)

---

## 3. Implement and manage semantic models

### Model design and storage mode

Start with a star schema and measures, not report visuals. Define fact grain, additive/semi-additive/nonadditive measures, conformed dimensions, date role-playing, unknown members and business definitions. Hide technical keys and default summarize behavior where appropriate.

Relationships need correct cardinality, active direction and filter propagation. Favor single-direction dimension-to-fact. Use an inactive relationship plus `USERELATIONSHIP` for alternate roles where appropriate. Under the [active/inactive relationship guidance](https://learn.microsoft.com/en-us/power-bi/guidance/relationships-active-inactive), RLS only propagates through active relationships; a measure using `USERELATIONSHIP` does not activate an inactive security path. Duplicate role-playing dimensions with active relationships when simultaneous filtering or the security design requires it. A bridge table resolves many-to-many business relationships at an explicit grain; bidirectional filtering can solve a specific requirement but increases ambiguity and performance/security risk.

| Storage mode | Data behavior | Use when |
|---|---|---|
| Import | Compressed model copy refreshed on schedule/on demand | Fast interactive queries and manageable freshness/model size |
| DirectQuery | Queries source at interaction time | Source-controlled freshness/size with acceptable source latency/concurrency |
| Direct Lake | Reads OneLake Delta data through the Fabric semantic engine | Fabric-resident data with low-copy, high-performance goals and supported design |
| Composite | Combines storage modes/sources | Requirements genuinely need mixed behavior and relationship constraints are understood |

Large semantic model storage format supports models beyond ordinary limits and XMLA/write scenarios under capacity configuration. Incremental refresh partitions historical versus refresh-window data and can add real-time behavior where supported; define date parameters, policy, detect-data-change logic and initial-load strategy.

The two Direct Lake variants have different execution contracts. Use the [current development guidance](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-develop) to identify the model type and supported sources, rather than inferring it from a report name.

| Variant | Query behavior | Design consequence |
|---|---|---|
| Direct Lake on OneLake | Runs its Direct Lake tables without DirectQuery fallback | Use supported Delta sources and OneLake security; separately configured Import/DirectQuery tables in a composite model are not fallback. |
| Direct Lake on SQL analytics endpoint | `Automatic` can fall back; `DirectLakeOnly` errors when Direct Lake cannot serve the query; `DirectQueryOnly` forces SQL | Inspect views, SQL security and guardrails. A working report can conceal a slower execution route. |

### Worked example — A source write is not a completed model refresh

Automatic updates are disabled during a coordinated load. The model was framed at 08:00; a source table changes at 08:05. A Direct Lake query at 08:06 can still reflect the 08:00 frame. Finish the related table loads, validate their business consistency, then refresh and check the new frame before releasing consumers. Automatic table updates alone do not establish an atomic business batch across multiple tables.

The [Direct Lake execution guide](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-how-it-works) separates framing from loading columns into memory. For SQL-mode diagnostics, inspect actual fallback evidence, including `TABLETRAITS()` and its fallback information, instead of assuming that the configured name proves the execution mode.

For Import incremental refresh, use the [configuration procedure](https://learn.microsoft.com/en-us/power-bi/connect-data/incremental-refresh-configure): include equality on only one of `RangeStart` and `RangeEnd` to avoid overlapping partitions. The first service refresh loads the historical store window. Change detection does not detect hard-deleted rows; plan a supported soft-delete or partition-reprocessing approach. See the [refresh overview](https://learn.microsoft.com/en-us/power-bi/connect-data/incremental-refresh-overview) for supported real-time/hybrid behavior.

**Confirmed — VERIFY CURRENT (October 28, 2026).** [Direct Lake automatic updates](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-how-it-works) can suspend after a nonrecoverable refresh failure. Repair the cause and complete a successful on-demand refresh to resume them. Repeatedly refreshing the report page does not demonstrate that semantic-model framing resumed.

**Proposed practice extension — not executed:** Add a synthetic incident: Delta commits continue after 08:05, reports query successfully, and model automatic updates are suspended. Record source commit, last successful frame, refresh error, repair and successful on-demand refresh. For SQL-endpoint Direct Lake, inspect fallback separately because fallback queries can see newer source data than the retained frame.

**Answer checkpoint:** Why might one successful report query conceal stale Direct Lake data? Query execution, framing and automatic-update health are different evidence.

### DAX and reusable calculation design

Prefer explicit measures. Use variables to make logic readable and avoid repeated expression evaluation. Understand row context, filter context and context transition. Iterators evaluate an expression per table row; table-filter functions shape the filter set; window functions operate over ordered partitions; information functions expose state/type/context.

Test measures at detail, subtotal, grand total, no-data, multi-select and restricted-user contexts. Avoid ordinary stored Import calculated columns for logic that should respond to report filters. Reduce high-cardinality text and unnecessary calculated objects.

Calculation groups centralize repeated calculation transformations such as time intelligence; precedence matters when groups interact. Dynamic format strings change presentation without converting numeric results to text. Field parameters let report consumers switch dimensions/measures through a generated model construct; secure underlying objects because hiding a field parameter option is not object security.

### Worked example — A percentage total must be recalculated

Product A earns profit 10 on sales 100; product B earns 90 on sales 300. Their margins are 10% and 30%. Averaging those percentages gives 20%, but the combined margin is `(10 + 90) / (100 + 300) = 25%`. A measure such as `DIVIDE([Profit], [Sales])` evaluates the ratio in the total's filter context. Test detail, total, zero denominator, multi-select and RLS contexts. Use a dynamic format string to display a percentage while preserving its numeric value.

### Security and performance at enterprise scale

Semantic-model RLS filters rows by role; dynamic RLS maps the signed-in user/group to security data. OLS hides model objects. Test role membership, effective identity, workspace permissions, Direct Lake/DirectQuery behavior and build/export paths. Keep security tables and relationships simple enough to audit.

[Design and manage semantic models](https://learn.microsoft.com/en-us/training/paths/design-manage-semantic-models-fabric/) combines Performance Analyzer, DAX/model tuning and lifecycle. Diagnose by layer:

1. Performance Analyzer separates visual rendering, DAX query and other delay;
2. DAX Studio/server timings/current tools expose storage-engine versus formula-engine work;
3. query plans and source telemetry show DirectQuery/SQL/KQL bottlenecks;
4. capacity metrics show throttling/concurrency/refresh contention;
5. model metadata shows cardinality, relationships, partitions and unused objects.

Improve report visuals by reducing unnecessary visuals/interactions and high-cardinality results. Improve the model through star schema, fewer columns/rows, correct data types, reduced cardinality, efficient relationships and aggregations. Improve DAX by filtering columns rather than whole tables when appropriate, reusing variables, avoiding expensive iterators at broad grains and preserving storage-engine execution. Tune the proven bottleneck; moving to a larger capacity can mask a bad model.

**September 2026 performance change:** The [Fabric release notes](https://learn.microsoft.com/en-us/fabric/fundamentals/whats-new) announce generally available [result-set caching](https://learn.microsoft.com/en-us/fabric/data-warehouse/result-set-caching), enabled by default on Warehouse and Lakehouse SQL endpoints. It is opportunistic, not a guarantee for every SELECT. Security features such as RLS/DDM, cross-item queries and other conditions can disqualify a query. Compare identical workload and identity with and without cache; `queryinsights.exec_requests_history.result_cache_hit` distinguishes a hit (`2`), creation (`1`) and ineligibility (`0`). A fast warm run is not evidence that the underlying query was optimized.

**Related connection change:** [ADBC migration guidance](https://learn.microsoft.com/en-us/power-query/transition-to-adbc) applies to listed embedded-driver connectors, not every use of the generic ODBC connector. Test a cloud connection separately from gateway-routed refresh: the tenant/workspace switch does not automatically change the gateway driver. Compare types, totals, credentials and timing before promotion. **VERIFY CURRENT.** Microsoft plans to phase in the ADBC default from January 2027. Subject to readiness, Microsoft plans to begin removing affected ODBC drivers from the service in early Q1 2027 and stop bundling them with Desktop and gateway releases in late Q2 2027. A gateway with the drivers installed can defer migration temporarily. Verify the effective driver on each route.

### AI-ready analytics data

The current official course adds [AI-ready analytics data](https://learn.microsoft.com/en-us/training/paths/prepare-ai-ready-analytics-data/). AI consumers need a governed gold layer, unambiguous names/descriptions, curated measures, synonyms/linguistic context, stable relationships, provenance, freshness and security. Test natural-language questions against expected queries/results and adversarial ambiguity.

Fabric IQ ontology items express business concepts/relationships across governed sources and can support data agents/Graph experiences under current availability. An ontology is not a replacement for accurate source grain, semantic-model measures or permissions. Bind only approved data, assign owners and evaluate generated answers. **VERIFY CURRENT:** Fabric IQ, Graph, ontology and data-agent availability/licensing.

---

## Integrated scenarios

### Scenario 1: Governed sales model for regional managers

Land/source sales and dimension data, build a star at order-line grain, reconcile totals, and publish a shared semantic model. Grant consumers minimal workspace/item access, implement region RLS and test a real manager plus an unauthorized user. Add labels/endorsement, lineage and owner. Deploy through dev/test/prod and prove report totals and denial after promotion.

### Scenario 2: Near-real-time operations analytics

Ingest telemetry to Eventhouse and discover it in Real-Time hub; use KQL for time-window anomaly analysis and OneLake integration where supported. Combine governed reference data only at a defined grain. Choose Direct Lake/DirectQuery/import behavior based on freshness and supported source. Validate latency, late events, security and capacity under concurrent dashboard load.

### Scenario 3: Slow executive semantic model

Use Performance Analyzer to identify the slow visual/DAX query, then inspect model cardinality, relationships and engine timings. Replace a broad bidirectional relationship or expensive iterator only when evidence supports it; add aggregation or tune Direct Lake/source behavior. Retest same filters, concurrency and RLS user, then deploy with rollback and impact analysis.

---

## Hands-on labs

### Lab 1 — Security-path matrix

Create a workspace, lakehouse/warehouse and semantic model. Assign workspace/item/data/RLS controls to test identities and query through multiple endpoints. **Evidence:** allowed/denied matrix and effective permissions.

### Lab 2 — Git and deployment lifecycle

Create a PBIP, connect a workspace to version control, deploy stages and make a controlled breaking change. **Evidence:** diff, impact analysis, validation and rollback.

### Lab 3 — Store and access decision

Model one batch, one relational and one streaming requirement across lakehouse, warehouse and eventhouse; implement a shortcut or OneLake integration. **Evidence:** decision record and freshness/security test.

### Lab 4 — Dimensional transformation

Build fact/dimensions with Dataflow Gen2, notebook or T-SQL. Handle duplicate/null/late data and a slowly changing dimension. **Evidence:** reconciliation and rerun/idempotency result.

### Lab 5 — SQL, KQL and DAX comparison

Answer the same filter/aggregate business question in each applicable language. **Evidence:** query, result and explanation of evaluation context.

### Lab 6 — Semantic model and DAX

Create relationships/bridge, measures with variables/iterators, calculation group, dynamic format and field parameter. **Evidence:** detail/total/filter tests.

### Lab 7 — Direct Lake and refresh

Configure both Direct Lake variants and observe refresh/framing plus SQL-mode fallback or OneLake-mode failure behavior; compare with Import/DirectQuery and configure incremental refresh in a separate Import model. **Evidence:** storage/freshness/performance table.

### Lab 8 — Performance and AI readiness

Diagnose a slow visual/model, tune it, then add metadata/curated measures and evaluate representative natural-language questions. **Evidence:** before/after timings and answer-quality rubric.

### Lab 9 — Grain, permissions and refresh proof

Reproduce the duplicate-dimension and percentage examples with synthetic data, and inventory a restricted user's broad and narrow OneLake grants. Design a coordinated source-load/framing test and an incremental partition-boundary/hard-delete test. **Evidence:** expected versus actual totals, effective role membership, endpoint, frame/version, source rows and refresh plan. Tabletop unavailable capabilities.

### Lab 10 — Diagnose the path behind a fast or stale report

Compare KQL ingestion, Eventhouse OneLake availability, model framing and report-query timestamps. For a Warehouse query, record result-cache eligibility and cold/warm timing under the same identity. Pilot an in-scope ADBC cloud connection and compare it with the gateway path. **Evidence:** source-to-report latency, cache state, driver path, data-type/total checks and rollback configuration. Mark each unexecuted tenant test explicitly.

## Knowledge checks

1. **Workspace role versus item permission?** Broad workspace collaboration versus access to a specific Fabric item.
2. **RLS versus OLS/CLS?** Restrict rows versus hide model/database objects or columns.
3. **Masking versus denial?** Masking changes presentation; permission prevents access.
4. **Why secure every endpoint?** Semantic-model RLS does not automatically govern direct SQL/OneLake/Spark access.
5. **Sensitivity label purpose?** Classify/protect supported content under policy; it does not grant access.
6. **Endorsement purpose?** Signal promoted/certified/master trust, not authorize or guarantee correctness.
7. **PBIP value?** Source-control-friendly project representation of report/model artifacts.
8. **PBIT versus PBIDS?** Reusable report/model template versus data-source connection description.
9. **Deployment success proves correctness?** No; validate bindings, refresh, permissions, queries and consumers.
10. **Why impact analysis?** Identify downstream assets/owners before a breaking source/model change.
11. **XMLA endpoint purpose?** External semantic-model inspection, deployment and management under supported mode/permissions.
12. **Lakehouse fit?** Delta/open-file and Spark plus SQL analytics patterns.
13. **Warehouse fit?** Relational dimensional analytics and T-SQL transformation/query.
14. **Eventhouse fit?** High-volume event/time-series ingestion and KQL analysis.
15. **Shortcut versus copy?** Reference source data versus own another stored snapshot.
16. **OneLake catalog versus Real-Time hub?** Governed data discovery versus streaming/event discovery/operations.
17. **Transformation grain first?** Joins/keys/aggregates are unsafe until each target row's meaning is explicit.
18. **Why reconcile every join?** Many-to-many expansion can silently inflate valid-looking totals.
19. **Query folding value?** Push supported transformation work to a capable source.
20. **Idempotent pipeline?** Rerun produces the intended state without duplicate/corrupt results.
21. **SQL versus KQL versus DAX?** Relational sets, event/time-series pipelines and semantic-model evaluation.
22. **Import tradeoff?** Fast compressed queries but refresh copy/freshness/capacity management.
23. **DirectQuery tradeoff?** Source freshness/control but source latency/concurrency and query limitations.
24. **Direct Lake promise and risk?** Low-copy Fabric performance with mode/fallback/framing/security constraints.
25. **Composite model risk?** Mixed storage/source relationships create semantic and performance complexity.
26. **Why star schema?** Clear grain and one-to-many filter propagation improve correctness/usability/performance.
27. **Bridge-table purpose?** Express a genuine many-to-many business relationship at a controlled grain.
28. **Why avoid broad bidirectional filters?** Ambiguous paths, slower queries and harder security reasoning.
29. **Measure versus ordinary Import calculated column?** Query-context calculation versus stored row-by-row refresh calculation. Other storage modes and user-context columns can evaluate at query time; check Expression Context and feature support.
30. **Calculation group purpose?** Reuse calculation transformations across measures with controlled precedence.
31. **Dynamic format string advantage?** Retains numeric data type while changing display.
32. **Incremental refresh purpose?** Refresh a policy-defined recent partition window while retaining history.
33. **Performance Analyzer first value?** Separates visual, DAX/query and other delay.
34. **Capacity upgrade first fix?** No; identify model/query/source/visual bottleneck first.
35. **What makes data AI-ready?** Governed grain, curated measures, meaning/metadata, provenance, freshness, security and evaluated questions.
36. **What proves a release?** Versioned artifact plus deployment, data/refresh/security/query/downstream tests and rollback.

37. **Does East-only membership override DefaultReader?** No; remove unintended broader grants and retest effective access.
38. **Does a Warehouse primary key prevent duplicate customer keys?** Not when declared `NOT ENFORCED`; validate integrity in the load.
39. **Can Direct Lake on OneLake fall back to SQL?** No; separately configured DirectQuery tables in a composite model are a different mechanism.
40. **Does a new Delta commit guarantee the report sees it immediately?** No; inspect the source-to-OneLake path, model framing and report execution.
41. **Average 10% and 30% margins or recompute from totals?** Recompute: with sales 100 and 300 and profit 10 and 90, the total is 25%.
42. **Does USERELATIONSHIP activate an inactive RLS path?** No; RLS propagates through active relationships.
43. **Does incremental change detection discover hard deletes?** No; plan soft-delete handling or deliberate partition reprocessing.
44. **Does an ADBC tenant setting prove a gateway refresh used ADBC?** No; validate the gateway and cloud execution paths separately.

## Final readiness checklist

- I can select lakehouse, warehouse, eventhouse, shortcut/OneLake integration and semantic-model modes from requirements.
- I can transform at an explicit grain, reconcile quality and query correctly with SQL, KQL and DAX.
- I can layer workspace, item, row/column/object/file and semantic-model controls and prove every access path.
- I can model star schemas, relationships, bridges, DAX and reusable calculations without ambiguous filters.
- I can configure and explain Import, DirectQuery, Direct Lake, composite, large-model and incremental-refresh behavior.
- I can diagnose visual, DAX, engine, source and capacity performance with evidence.
- I can version, deploy, inspect impact, validate, govern and roll back analytics assets.
- I can prepare governed semantics for AI without treating an ontology or generated answer as proof of correctness.
- I can explain additive OneLake grants, unenforced Warehouse keys, model framing, cache evidence and the cloud/gateway driver distinction.

## Test a Direct Lake report through two access paths

### Explain a result that appears to contradict row security

A regional analyst sees 24 East orders in a report. A query submitted directly to a SQL analytics endpoint returns 100 orders, including West. The intended policy allows East only. Both queries can succeed if the model applies a regional filter while the analyst has broader independent permissions on the endpoint.

Draw two paths. For the report, record the viewer’s semantic model permissions, role and the effective identity used to read the underlying data. For the endpoint, record the querying identity and the endpoint grants. Model row-level security applies to queries through the model. It does not automatically rewrite an independent SQL query.

### Design a test that distinguishes the paths

Use a synthetic 100-row fixture. Test with a viewer identity, not a workspace administrator. First verify 24 East rows through the model and deny access to a known West order. Then test the separately authorized endpoint in the same identity context.

**Expected result for a report-only design.** The viewer sees only East through the model and cannot independently query the endpoint. With a fixed connection identity, verify that it can read the required data and that report consumers have no unintended direct grants. If direct querying is required, design and verify equivalent source-layer restrictions for each allowed engine.

**Failure signal.** A correct report total plus an exposed West row through another route is an access defect. Refreshing the model cannot fix that grant.

**Sources for this exercise** · [Direct Lake security integration](https://learn.microsoft.com/en-us/fabric/fundamentals/direct-lake-security-integration)

## Key terms and phrases

**Maintain a data analytics solution**

| Term or phrase | Meaning |
|---|---|
| [Workspace role](#security-and-governance-layers) | A bundle of permissions determining what a user or group can do within a Fabric workspace. |
| [Item permission](#security-and-governance-layers) | A permission granted on a particular Fabric item that works alongside workspace and other applicable access controls. |
| [Object-level security (OLS)](#security-and-governance-layers) | Restrictions that hide specified model tables or columns from a role rather than filtering their rows. |
| [OneLake](#security-and-governance-layers) | Fabric's shared organizational data lake that supplies storage for supported analytics items. |
| [Effective permission](#worked-example-a-narrow-onelake-role-does-not-remove-a-broad-grant) | The access a principal actually receives after relevant workspace, item, model and storage permissions are evaluated. |
| [Deployment pipeline](#analytics-development-lifecycle) | A repeatable process for promoting a solution and its target configuration through environments. |
| [Git integration](#analytics-development-lifecycle) | Connecting supported workspace item definitions to a repository for version control and coordinated change. |
| [Endorsement](#analytics-development-lifecycle) | A signal attached to an analytical item to help consumers identify promoted or certified content under organizational governance. |

**Prepare data**

| Term or phrase | Meaning |
|---|---|
| [Lakehouse](#choose-and-connect-to-the-data-store) | A Fabric item for storing files and tables in OneLake and working with them through supported compute engines. |
| [Warehouse](#choose-and-connect-to-the-data-store) | A relational analytics store aimed at structured tables and SQL-based data loading and querying. |
| [SQL analytics endpoint](#choose-and-connect-to-the-data-store) | A SQL query surface over supported lakehouse table data, with capabilities distinct from a warehouse. |
| [Eventhouse](#choose-and-connect-to-the-data-store) | A Fabric environment for ingesting and querying event-oriented and time-series data using KQL. |
| [Semantic model](#choose-and-connect-to-the-data-store) | A governed analytical layer defining metrics, relationships and access rules for reports and other consumers. |
| [OneLake shortcut](#onelake-integration-has-a-source-specific-freshness-contract) | A reference that makes data at another location accessible through OneLake without a separate copy managed by the shortcut. |
| [Mirroring](#onelake-integration-has-a-source-specific-freshness-contract) | Maintaining an analytical replica of source data by applying source changes to the destination. |
| [Grain](#transform-to-an-analytical-contract) | What one row represents, such as one sales order line. It determines which aggregations are meaningful. |
| [Normalization](#transform-to-an-analytical-contract) | Organizing related facts in separate tables to limit repetition and inconsistent updates. |
| [Fact table](#transform-to-an-analytical-contract) | A table recording measurements or events at a declared grain, linked to descriptive dimensions. |
| [Dimension table](#transform-to-an-analytical-contract) | A table describing business entities, such as customers or dates, used for filtering and grouping facts. |
| [Surrogate key](#transform-to-an-analytical-contract) | A generated identifier used to distinguish dimension rows independently of a changing business identifier. |
| [Slowly changing dimension (SCD)](#transform-to-an-analytical-contract) | A way to handle changes in descriptive attributes, such as overwriting a customer address or retaining dated versions. |
| [Factless fact table](#transform-to-an-analytical-contract) | A table recording the occurrence of a relationship or event without requiring a numeric measurement. |
| [T-SQL](#query-and-analyze-with-the-right-language) | Microsoft's SQL dialect used for relational queries, transformations and supported database operations. |
| [Kusto Query Language (KQL)](#query-and-analyze-with-the-right-language) | A tabular language for filtering and aggregating event or telemetry records. |
| [DAX](#query-and-analyze-with-the-right-language) | Data Analysis Expressions, the formula language used for semantic-model calculations. |

**Implement and manage semantic models**

| Term or phrase | Meaning |
|---|---|
| [Direct Lake](#model-design-and-storage-mode) | A semantic-model storage mode that reads supported table data in OneLake without a conventional import copy. |
| [DirectQuery](#model-design-and-storage-mode) | A storage mode in which report interactions send queries through to the underlying source. |
| [Star schema](#model-design-and-storage-mode) | A model with fact tables for events or measurements connected to dimension tables used for filtering and grouping. |
| [Calculated column](#model-design-and-storage-mode) | A value computed for each row and stored in the model, often used to classify or group data. |
| [Import mode](#model-design-and-storage-mode) | Loading a copy of source data into the model so report queries run against stored model data. |
| [Composite model](#model-design-and-storage-mode) | A semantic model combining more than one source group or supported storage mode. |
| [Cardinality](#model-design-and-storage-mode) | The relationship multiplicity between model columns, such as one customer record to many sales records. |
| [Cross-filter direction](#model-design-and-storage-mode) | The direction in which a relationship allows filters to propagate between tables. |
| [Many-to-many relationship](#model-design-and-storage-mode) | A model relationship in which both sides can contain repeated keys and filter behavior must be designed deliberately. |
| [Bridge table](#model-design-and-storage-mode) | A table recording associations between entities, often used to resolve a many-to-many analytical relationship. |
| [Framing](#worked-example-a-source-write-is-not-a-completed-model-refresh) | In Direct Lake, establishing the set of table versions the model should use for subsequent queries. |
| [Measure](#dax-and-reusable-calculation-design) | A Data Analysis Expressions (DAX) calculation evaluated in the report's current filter context. One sales measure can return the store total on a filtered page and the company total across stores. |
| [Filter context](#dax-and-reusable-calculation-design) | The filters active for a DAX calculation, coming from report selections, model relationships or expressions. |
| [Row context](#dax-and-reusable-calculation-design) | The current model row used while evaluating an expression, such as a calculated column or iterator. |
| [Calculation group](#dax-and-reusable-calculation-design) | A set of reusable calculation items that can apply common transformations to selected measures. |
| [Iterator](#dax-and-reusable-calculation-design) | A DAX function that evaluates an expression for successive rows of a table before combining results. |
| [Context transition](#dax-and-reusable-calculation-design) | The conversion of row context into filter context in the applicable DAX calculation. |
| [Nonadditive measure](#worked-example-a-percentage-total-must-be-recalculated) | A result such as margin percentage that must be recalculated from its components at each total level. |
| [Row-level security (RLS)](#security-and-performance-at-enterprise-scale) | Rules that filter which rows a given reader may see when querying a model. |
| [Incremental refresh](#security-and-performance-at-enterprise-scale) | A model refresh strategy that processes selected time partitions instead of reloading all historical data. |
| [Partition](#security-and-performance-at-enterprise-scale) | A separately managed segment of model data that can be processed or refreshed under a defined policy. |
| [AI data schema](#ai-ready-analytics-data) | A curated selection of model objects and descriptions intended to guide AI-assisted analysis toward relevant business meaning. |

## Places to learn

**Exam-preparation series (Microsoft Learn; checked January 2, 2027).** [Preparing for the DP-600 Exam](https://www.youtube.com/playlist?list=PLf0qzNH-mTlk) is a free public playlist: 3 listed videos, about **46m** at normal speed. Short official exam-preparation overview; not a full course. Compare with the current official exam blueprint and documentation; listed runtime excludes additional practice. Metadata and episode titles checked, not watched or labs executed.

**Supplemental course (Microsoft Learn; checked January 2, 2027).** [DP-3029: Work smarter with Copilot in Microsoft Fabric](https://www.youtube.com/playlist?list=PLahhVEj9XNTejiHtEfe2g8lq9fnrP7jwN) is a free public playlist: 9 listed videos, about **2h 13m** at normal speed. Fabric Copilot scenarios for Power BI, warehouse, and engineering; check tenant capacity and licensing. Course code differs from the certification; use only for related objectives. Compare with the current official exam blueprint and documentation; listed runtime excludes additional practice. Metadata and episode titles checked, not watched or labs executed.

**Official Microsoft Learn video course (checked January 2, 2027).** [DP-600 — Implement analytics solutions using Microsoft Fabric](https://www.youtube.com/playlist?list=PLahhVEj9XNTeEjJRYvYa3qJx9iS2RA2dT) is a free, public playlist from Microsoft Learn. 22 videos including the preview, about **8h 50m** at normal speed (sum of displayed runtimes; labs and note-taking add time). OneLake, storage choices, transformations, semantic model design and security, AI preparation and Fabric governance. Verify the current blueprint, Fabric licensing and tenant-specific feature availability. Metadata and episode titles were checked; videos and labs were not watched or executed, and complete current-objective coverage is not established.

**Suggested practice.** Build an access matrix for the two users before comparing what each can see at workspace, item and data level. About 45 minutes for the exercise (publisher estimate); provisioning or setup can add time. [Secure data access in Microsoft Fabric](https://microsoftlearning.github.io/mslearn-fabric/Instructions/Labs/19-secure-data-access.html)

### October 28 learning route and evidence task

For focused practice, use [Secure data access in Microsoft Fabric](https://microsoftlearning.github.io/mslearn-fabric/Instructions/Labs/19-secure-data-access.html) (**45 published minutes**) and [Prepare a semantic model for AI](https://microsoftlearning.github.io/mslearn-fabric/Instructions/Labs/30-prepare-model-ai.html) (**30 published minutes**). The security exercise assumes two personas and paid/trial capacity; the AI exercise explicitly requires paid capacity and excludes trial Copilot. **VERIFY CURRENT:** licensing, Desktop prerequisites, Q&A/AI dependencies and UI before execution. Heini Ilmarinen and Stephanie Bruno’s [April 23 Reactor orientation](https://developer.microsoft.com/en-us/reactor/events/26973/) has a one-hour agenda; its recording was not watched and predates the October blueprint. Choose it only if a PL-300-to-DP-600 learning map helps.

**Original comparison sheet (about 30–45 minutes beyond the published lab estimates, editorial estimate):** For a permission test and an AI-answer test, record actor, endpoint, source/model version, expected rows or measure, observed result and evidence status. A one-account walkthrough must mark the second-persona denial untested. For AI, use at least one ambiguous business term and one question the model cannot answer.

**Answer checkpoint:** Schema simplification and model approval improve discoverability/context; they do not by themselves prove access isolation or answer correctness. Retain a separately observed result for each.

This is a curated starting point, **not a complete list**, and it is not meant to be consumed in full. Choose one primary route, build a Fabric solution, and add only resources that close measured gaps. Reconcile every older source with the October 19, 2026 blueprint, especially Direct Lake on OneLake versus SQL analytics endpoint, OneLake security, Real-Time hub, AI-ready data, Fabric IQ and current endorsement/lifecycle behavior.

The September 1 review recorded five official paths: [analytics data stores](https://learn.microsoft.com/en-us/training/paths/explore-analytics-data-stores/) (4h34), [transform analytics data](https://learn.microsoft.com/en-us/training/paths/design-transform-analytics-data/) (5h14), [semantic models](https://learn.microsoft.com/en-us/training/paths/design-manage-semantic-models-fabric/) (6h21), [AI-ready analytics data](https://learn.microsoft.com/en-us/training/paths/prepare-ai-ready-analytics-data/) (3h50), and [security/governance](https://learn.microsoft.com/en-us/training/paths/secure-govern-analytics-data/) (3h21), totaling **23 hours 20 minutes**. September 27 checks verified the public path/module pages, but those pages did not expose a fresh total; treat these runtimes as historical planning metadata.

| Resource | Access | Estimated time |
|---|---|---:|
| [Official DP-600 blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-600) and [credential page](https://learn.microsoft.com/en-us/credentials/certifications/fabric-analytics-engineer-associate/) | Public | 1–2 hours initially; 15 minutes per recheck |
| Five official paths from [DP-600T00](https://learn.microsoft.com/en-us/training/courses/dp-600t00) | Public | 21 module entries, 23 hours 18 minutes in the December 20 Learn catalog; allow 45–75 hours with exercises/notes |
| DP-600T00 instructor-led course | Paid/partner delivery | 4 days listed |
| [Microsoft DP-600 Practice Assessment](https://learn.microsoft.com/en-us/credentials/certifications/fabric-analytics-engineer-associate/practice/assessment?assessment-type=practice&assessmentId=90&practice-assessment-type=certification) | Legacy Learn assessment, no longer updated. Use the credential page for signed-in practice. | 45–75 minutes per attempt plus source review |
| [Pluralsight DP-600 path](https://www.pluralsight.com/paths/implementing-analytics-solutions-using-microsoft-fabric-dp-600) | Paid | 7 hours / 5 courses plus practice exam; 2024 content, supplement July 2026 |
| [O'Reilly DP-600 Study Guide](https://www.oreilly.com/library/view/microsoft-fabric-analytics/9798341634800/) by Brian Bønk and Valerie Junk | Paid | 10 hours 23 minutes / 390 pages; February 2026, reconcile July changes |
| [Microsoft Press Exam Ref DP-600 on O'Reilly](https://www.oreilly.com/library/view/exam-ref-dp-600/9780135336014/) | Paid | 9 hours 22 minutes / 337 pages; August 2024, use update chapter and supplement July 2026 |
| [Microsoft Reactor](https://www.youtube.com/@MicrosoftReactor), [Microsoft Mechanics](https://www.youtube.com/@MSFTMechanics), and [Microsoft Fabric](https://www.youtube.com/@MicrosoftFabric) | Public | 3–12 hours selectively by current objective gap |
| [Partner Skilling Hub](https://www.skilling-hub.com/en-US) | Partner-restricted | Schedule dependent; use published start/end times after sign-in |

No exact current Whizlabs or MeasureUp DP-600 product was independently verified in this review. Start with Microsoft's free assessment and source-explained questions; reject any provider claiming recalled live exam content.

### Qualified blog readings

- [Deep dive into Direct Lake on OneLake](https://community.fabric.microsoft.com/blog/fbc_pbiupdatesblog/deep-dive-into-direct-lake-on-onelake-and-creating-direct-lake-semantic-models-i/5174203), **DataZoe, Microsoft Power BI Updates Blog, April 21, 2025**. Allow 20–30 minutes. Useful for separating live service-model editing from report editing and comparing Direct Lake variants. Its initial-preview, shortcut, security and web-authoring restrictions are dated; use current development/security documentation above. The available public article text was reviewed through web search; direct automated retrieval of the migrated page was blocked. Exercise: record the model object, report object, source binding and tested rollback before a migration.
- [Role-playing dimensions revisited](https://blog.crossjoin.co.uk/2026/04/05/role-playing-dimensions-in-fabric-direct-lake-semantic-models-revisited/), **Chris Webb, April 5, 2026**. Allow 10–15 minutes plus a design exercise comparing sender/recipient dimensions with two active relationships. The author acknowledged a web-editor bug in the April 9 discussion. Treat the TMDL workaround as version-specific investigation material, not a verified deployment recipe; prefer the supported relationship design and test both Desktop and the service. The public article/discussion was read; screenshots, model edits and tenant behavior were not independently validated.
