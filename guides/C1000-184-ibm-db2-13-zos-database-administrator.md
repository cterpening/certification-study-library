---
exam_code: C1000-184
vendor_id: ibm
official_blueprint: https://www.ibm.com/training/credentials/getExam/C1000-184
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: source-validated
last_verified: 2026-10-28
upcoming_change_status: none-announced
upcoming_change_checked: 2026-10-28
---

# C1000-184 IBM Db2 13 for z/OS Database Administrator Associate Study Guide

> **Independent AI-assisted resource — SOURCES + OBJECTIVES CHECKED; HUMAN REVIEW PENDING.** This guide maps the latest reviewed IBM credential and exam evidence as of October 28, 2026. It is unofficial and may contain errors. The [official C1000-184 exam record](https://www.ibm.com/training/credentials/getExam/C1000-184) is authoritative; its dynamic page could not be read in this review, so the existing accepted contract has not been changed.

**Assessment contract:** 60 questions; 44 required to pass; 90 minutes.<br>
**Product baseline:** Db2 13 for z/OS.<br>
**Current status:** Live; no replacement or withdrawal notice appeared when checked.

## How to use this guide

Study each database change through object design, authority, SQL/application behavior, concurrency, logging/recovery, utilities, catalog evidence, access path, monitoring, and rollback. Use a sanctioned training subsystem or simulations; never experiment on production z/OS.

> **About related items:** A `Related item:` callout adds mainframe operations or database-design context. It is supporting knowledge, not a claim that its wording appears in the official objectives.

## Objective map

| Official domain | Weight | Central question |
|---|---:|---|
| Planning | 12% | How do subsystem settings, address spaces, migration, and data sharing shape operation? |
| Operations | 20% | Can the subsystem connect, start, stop, log, recover, and run utilities safely? |
| Security | 5% | Are privileges granted through the intended authorization hierarchy? |
| Database Design | 20% | Do relational objects, types, keys, and relationships support integrity and access? |
| Application Development | 21% | How do DML, routines, triggers, static/dynamic SQL, and BIND affect execution? |
| Data Concurrency | 12% | Do locking, isolation, and units of work balance integrity and availability? |
| Performance | 10% | Can EXPLAIN, statistics, traces, and reports support an access-path decision? |

## 1. Planning

Subsystem parameters (zparms) control operational behavior and require change ownership, dependency review, activation method, and rollback. Identify major Db2 address spaces and their purposes conceptually: system services, database services, IRLM lock management, distributed access, and stored-procedure/user-managed work. Diagnose by function rather than memorizing names alone.

Migration uses supported modes and Db2 continuous delivery introduces function through maintenance and activation levels. Separate code maintenance from function activation and application compatibility. Data sharing coordinates members over shared data with coupling-facility structures and group-level recovery/concurrency implications; plan member resilience, workload routing, catalog/directory, logs, and retained evidence.

## 2. Operations

Connections may be local or distributed; verify identity, location/alias, protocol, package/plan, authorization, and application compatibility. Distinguish Db2 commands, DSN subcommands, SQL, and z/OS commands by control plane and context.

Understand normal startup phases and dependencies, controlled shutdown, restart, and outstanding recovery. Logging supports rollback, restart, recovery, and audit needs. Recovery design ties image copies, logs, catalog information, utilities, recovery points, object dependencies, and tested procedures to RTO/RPO.

Utilities perform copy, recover, reorganize, load/unload, run statistics, check, repair, and related maintenance. Choose based on goal, object state, availability, concurrency, restartability, resources, and post-utility actions. Read utility control/output and verify object status. The catalog/directory describe definitions, packages, privileges, statistics, and internal structures; query documented catalog interfaces rather than altering internal data.

> **Related item:** A successful utility return code does not alone prove service recovery. Verify object status, data reconciliation, applications, replicas/data-sharing members, and follow-up statistics or copies.

## 3. Security

Use DCL `GRANT` and `REVOKE` with primary/secondary authorization IDs, roles, trusted contexts, ownership, administrative/system authorities, object privileges, and package/plan execution concepts. Apply least privilege and group/role-based administration where appropriate. Trace both privilege source and downstream dependency before revocation.

## 4. Database design

Relational design uses tables, columns, rows, keys, constraints, indexes, views, aliases/synonyms, databases, table spaces, and storage attributes. Select data types for domain, precision, scale, encoding, length, time, nullability, and application compatibility. Primary/unique keys enforce uniqueness; foreign keys describe referential relationships; checks enforce predicates.

Normalize to reduce anomalies, then denormalize only for measured needs with integrity ownership. DDL creation and alteration have dependency, availability, package, recovery, and utility implications. Define table-space/index organization from access, volume, growth, partitioning, maintenance, and recovery requirements.

## 5. Application development

DML retrieves and changes data through `SELECT`, `INSERT`, `UPDATE`, `DELETE`, and `MERGE` patterns. Validate predicates, null logic, join cardinality, transaction boundaries, host-variable types, error/SQLCODE handling, and affected row counts. Stored procedures encapsulate callable work, UDFs add reusable functions, and triggers respond to data events; all introduce authority, determinism/side-effect, dependency, and performance considerations.

Static SQL is prepared into packages and controlled through program preparation/BIND options; dynamic SQL is prepared at runtime. Understand precompile/compile-link/bind concepts, DBRMs/packages/plans/collections at a high level, versioning, rebind, invalidation, and application compatibility. Validate SQL execution with syntax/prepare, test data, EXPLAIN, runtime evidence, and transaction outcome.

## 6. Concurrency

Locks protect resources at granularities and modes that determine compatibility. Contention can produce waits, timeouts, or deadlocks. Isolation levels trade consistency guarantees against concurrency; choose from business correctness, not speed alone. Commit releases eligible resources and ends a unit of work; rollback reverses uncommitted changes. Keep units of work bounded and handle retry only when operations are safe/idempotent.

## 7. Performance

EXPLAIN records optimizer access-path information; statistics describe data distribution/cardinality; traces and reports show runtime behavior. An access path may use indexes, scans, join methods/order, sort, or parallelism. Diagnose from workload and elapsed/CPU/I/O/lock evidence. Refresh appropriate statistics and compare the same workload before and after a controlled change; do not force a path from one anecdote.

**Related item: Db2 13 function level 509 (April 2026).** IBM describes updates including utility-history SHRLEVEL recording and synchronous-read I/O counters in real-time statistics. Function level is distinct from installed code/PTFs: confirm code, catalog, activated function level, APPLCOMPAT, and IBM/third-party tool compatibility before using a newer capability. The [IBM function-level note](https://www.ibm.com/docs/en/db2-for-zos/13.0.0?topic=levels-function-level-509) was indexed but blocked to direct opening in this review; use it and the [Db2 tools compatibility matrix](https://www.ibm.com/support/pages/node/6583559) for a current environment check. This is a dated product example, not an exam-version change.

## Integrated practice scenarios

1. **Online table change:** Assess DDL/dependencies, authority, package effects, utilities, concurrency, recovery, statistics, access path, and rollback.
2. **Slow distributed query:** Validate connection/package, SQL predicates/types, catalog statistics, EXPLAIN, runtime traces, locks, and measured remediation.
3. **Recovery exercise:** Define failure point and objectives, choose copies/logs/utilities, recover dependencies in order, and prove data/application availability.

## Hands-on labs

1. Draw address-space, connection, log, catalog/directory, and data-sharing roles for a training subsystem.
2. Build a startup/shutdown/restart checklist and map staged status messages to responsible components.
3. Plan and simulate COPY/REORG/RUNSTATS/RECOVER choices for objects with availability constraints.
4. Create related tables with appropriate types, keys, constraints, indexes, and sample integrity failures.
5. Grant and revoke controlled privileges through users/roles and trace effective authority.
6. Write DML, a routine/trigger design, and static-versus-dynamic execution notes with error handling.
7. Reproduce a lock wait/deadlock in a disposable lab or simulation; compare isolation and commit choices.
8. Capture EXPLAIN/statistics/runtime evidence for a query, change one factor, and compare the same workload.

## Applied scenario and distinctions

### Diagnose transaction and performance behavior on z/OS

A fictional billing workload has a transaction modifying two related rows. Another session attempts to read or update them while the first is still open, and waits unexpectedly. The DBA must reason about logical units of work, lock modes, isolation, commit intervals, access paths and subsystem evidence before selecting an intervention. Review IBM's registered [Introduction to Db2 for z/OS 13](https://www.ibm.com/docs/en/SSEPEK_13.0.0/pdf/db2z_13_introbook.pdf), particularly concurrency and transaction recovery. Do not equate a Db2 LUW feature or command with its z/OS counterpart without explicit verification.

For an independent performance example, a report that previously finished in 2 seconds now averages 8 seconds despite similar input. Compare the actual statement, package/bind context, statistics, access path, wait/lock information and workload characteristics before changing indexes or rebind settings. A longer response could arise from contention, extra work or resource delay rather than a poor access path alone.

| Operational concern | Evidence to inspect |
|---|---|
| Long update transaction blocks peers | Unit of work, held locks, waiters, commit interval and bind/isolation settings |
| Access path appears changed | EXPLAIN, statistics and relevant package/statement identity |
| Changed object cannot serve workload | Catalog/object state, operation history and authorization |
| Recovery requested | Image-copy/log chain and approved recovery point, followed by validation |

### Distinctions to explain without notes

- Statement success versus committed unit of work; lock wait versus deadlock.
- Static SQL package/bind versus SQL runtime behavior; EXPLAIN versus observed end-to-end time.
- DDL definition versus DML changes versus privileges; image copy versus recovered and validated object.

## Original readiness checks

1. Why control zparm changes?
2. IRLM purpose?
3. Continuous-delivery distinction?
4. Data-sharing concern?
5. Db2 command versus SQL?
6. What supports point recovery?
7. Utility-selection factors?
8. Why not update catalog internals?
9. Privilege versus authority?
10. Foreign-key purpose?
11. Why choose exact data types?
12. DDL dependency risk?
13. Static versus dynamic SQL?
14. BIND purpose?
15. Trigger risk?
16. Unit of work?
17. Timeout versus deadlock?
18. Isolation tradeoff?
19. EXPLAIN versus trace?
20. What proves a tuning improvement?
21. A transaction updates row A and then row B; its business invariant requires both changes or neither. What should the commit boundary represent?
22. A query waits for another application's lock. Why is a longer timeout not automatically a fix?
23. An administrator wants to grant a reporting account SELECT access without authority to modify the table. What should be granted and tested?
24. A static SQL package appears to have a different access path after changes. What evidence should be examined before a blind rebind?
25. Two transactions each hold a resource the other requests. What distinguishes this from an ordinary lock wait?
26. An image copy was created yesterday and logs are retained through this morning. Why must recoverability still be demonstrated?
27. A batch job commits every row individually, but the business operation consists of a group of related changes. Why might that be unsafe?

### Answer guide

1. They affect subsystem-wide behavior and activation/rollback.
2. Db2 lock management.
3. Maintenance/code level versus activated function/application compatibility.
4. Shared locking/cache/recovery/member coordination.
5. Subsystem control versus relational data/object operation.
6. Image copies, logs, metadata, utilities, and tested sequence.
7. Goal, state, availability, concurrency, resources, restartability, and follow-up.
8. It is unsupported and risks subsystem integrity.
9. Object action permission versus broader administrative capability.
10. Enforce/describe referential integrity.
11. Integrity, precision, storage, comparison, index, and application behavior.
12. Objects, packages, availability, utilities, and recovery may be affected.
13. Bound package execution versus runtime preparation.
14. Create/control packages and execution options.
15. Hidden side effects, recursion, authority, dependencies, and performance.
16. Work bounded by commit or rollback.
17. Wait exceeds limit versus cyclic wait victim detection.
18. Consistency guarantees versus concurrency.
19. Optimizer access-path record versus runtime event evidence.
20. Repeated comparable workload shows desired gain without integrity/availability regression.
21. The logical unit of work should preserve the business invariant atomically. Commit both together after successful completion or roll back the appropriate unit; individual SQL statement success does not imply complete work.
22. Greater wait duration may only disguise contention and worsen user response. Identify the holder, affected resources, duration, access paths and commit policy; improve the proven condition with authorized change.
23. Grant only the required SELECT authority through the intended authorization model/object, then verify read access succeeds and update/delete or unrelated access remains denied. Do not grant broad administrative rights for a report.
24. Confirm the exact statement/package, bind options, EXPLAIN evidence, statistics and observed runtime/wait changes. Test the intended rebind or statistics change with a recoverable plan; neither automatically improves a query.
25. A deadlock involves a cycle of incompatible waits; an ordinary waiter may progress when a holder completes. Use diagnostics and application recovery/retry policy to handle failures while preserving transaction integrity.
26. The recovery chain, object state, accessibility, procedures and restoration timing must work together. Test the required point and application behavior; possession of a backup and logs alone does not prove a successful restore.
27. Partial commits can leave externally visible incomplete business state after a crash. Define a coherent unit of work and balance transaction duration against locking and recoverability without breaking the invariant.

## Readiness checklist

- I can connect planning, operations, design, SQL, locking, and performance decisions.
- I select utilities from availability and recovery requirements.
- I understand static/dynamic SQL and package/BIND consequences.
- I diagnose access paths with statistics and runtime evidence.
- I can complete 60 mixed questions in 90 minutes from an administrator's model.

## Key terms and phrases

**Planning**

| Term or phrase | Meaning |
|---|---|
| [Subsystem parameter (zparm)](#1-planning) | A configuration setting controlling part of Db2 subsystem behavior, with its own scope and activation requirements. |
| [Function level](#1-planning) | An activated level of Db2 capabilities. Installing supporting maintenance and activating a capability are distinct steps. |
| [Address space](#1-planning) | A z/OS execution and memory boundary used by Db2 components for distinct responsibilities. |
| [Application compatibility](#1-planning) | The level controlling SQL behavior or features available to an application independently of installed maintenance alone. |
| [Data sharing](#1-planning) | Multiple Db2 members coordinating access to shared data, with group-wide dependencies affecting availability and locking. |

**Operations**

| Term or phrase | Meaning |
|---|---|
| [Utility](#2-operations) | A Db2 maintenance operation such as loading, reorganizing or checking objects, with availability implications during execution. |
| [Authorization ID](#2-operations) | An identity Db2 uses when evaluating privileges for an operation. |

**Security**

| Term or phrase | Meaning |
|---|---|
| [Role](#3-security) | A named grouping of privileges used to assign related access consistently. |
| [Data control language (DCL)](#3-security) | The SQL statements that manage access. GRANT can authorize a user or role to read a table, while REVOKE removes the specified grant. |
| [Object privilege](#3-security) | Permission to perform a particular operation on a database object. Trace the source of SELECT permission on a table before deciding which grant to revoke. |

**Database design**

| Term or phrase | Meaning |
|---|---|
| [Foreign key](#4-database-design) | A constraint that ties referencing values to a key in a related table and enforces the specified relationship. |
| [Data type](#4-database-design) | The representation and operations a field supports. For example, a text identifier with leading zeros may lose meaning if converted to an integer. |
| [Predicate](#4-database-design) | A condition used to decide which records match a query or qualify for a transformation. |
| [View](#4-database-design) | A named query through which consumers see data in a defined shape. A conventional logical view reads its inputs when queried. |
| [Constraint](#4-database-design) | A stated rule for acceptable records or relationships. Whether a particular constraint is enforced depends on the database and object type. |
| [Index](#4-database-design) | An auxiliary structure organizing keys for faster lookup or ordered access, with a corresponding cost for maintenance and storage. |
| [Table space](#4-database-design) | A logical unit for organizing database storage and managing allocation or administration boundaries. |
| [Index scan](#4-database-design) | An access path using an index to find qualifying data, potentially avoiding a full scan depending on predicates and ordering. |

**Application development**

| Term or phrase | Meaning |
|---|---|
| [Stored procedure](#5-application-development) | A callable database routine that encapsulates a sequence of work executed under its configured authority. |
| [Cardinality](#5-application-development) | The number of members in the set being considered, such as distinct values of a field or rows in a query result. |
| [Null value](#5-application-development) | A marker for a missing or unknown value. Count and comparison operations may treat it differently from a supplied zero. |
| [Join](#5-application-development) | Combining records from multiple inputs according to a matching condition. A repeated key can yield more rows than either input leads you to expect. |
| [Transaction](#5-application-development) | A group of database operations whose changes are committed together or discarded together within the guarantees of the database. |
| [Package](#5-application-development) | A Db2 object containing bound SQL access information used when an application runs its statements. |
| [Host variable](#5-application-development) | An application variable used to supply SQL input or receive database output, requiring compatible types and null handling. |
| [Trigger](#5-application-development) | Database logic invoked automatically in response to defined changes on a table or other supported event. |

**Concurrency**

| Term or phrase | Meaning |
|---|---|
| [Isolation level](#6-concurrency) | The consistency rules a unit of work uses when reading data that other transactions may change. |
| [Deadlock](#6-concurrency) | A cycle in which transactions wait on locks held by each other, requiring Db2 to break the cycle. |
| [Idempotence](#6-concurrency) | Repeatedly applying the same logical input leaves the same intended state as applying it once, which makes retry and replay safer. |
| [Commit](#6-concurrency) | Completing a transaction so its changes become durable under the database’s configured guarantees. |
| [Lock contention](#6-concurrency) | Transactions waiting for incompatible access to a resource, potentially leading to timeouts or deadlocks. |
| [Timeout](#6-concurrency) | Ending a wait after the configured interval when a requested resource remains unavailable. |

**Performance**

| Term or phrase | Meaning |
|---|---|
| [Access path](#7-performance) | The optimizer’s chosen way to retrieve and combine data, including scans, indexes and join methods. |
| [EXPLAIN](#7-performance) | A facility for recording optimizer access-path information so an administrator can inspect a planned query strategy. |
| [Execution statistics](#7-performance) | Measurements describing workload execution or data characteristics, interpreted alongside the access plan and observation interval. |

**Original readiness checks**

| Term or phrase | Meaning |
|---|---|
| [Rollback](#answer-guide) | Returning to an earlier state after a failed change. For a database transaction, this discards eligible uncommitted work. |
| [Schema object](#answer-guide) | A named object belonging to a schema, such as a table, view or index. |

## Places to learn

This is a selective learning path, not a complete list of Db2 for z/OS resources.

| Resource | Access | Estimated time |
|---|---|---:|
| [Official C1000-184 exam record](https://www.ibm.com/training/credentials/getExam/C1000-184) | Public | **25 minutes** for contract and objectives |
| [IBM Db2 13 for z/OS documentation](https://www.ibm.com/docs/en/db2-for-zos/13.0.0) | Public; automation may be blocked | **28–44 hours** for selected administration topics |
| [Introduction to Db2 for z/OS PDF](https://www.ibm.com/docs/en/SSEPEK_13.0.0/pdf/db2z_13_introbook.pdf) | Direct PDF access returned HTTP 403 during the November check. An authorized Db2 for z/OS subsystem and ID are needed for practice. | Selected DB2I/SPUFI modules; no vendor duration stated | Two-module SQL/utility tutorial; use a sanctioned training subsystem, not production |
| [Db2 13 Basic Database Administration (CV845G)](https://www.ibm.com/training/search?query=CV845G) | IBM instructor-led course listing; paid enrollment may apply | Three days in the current class listing; detailed syllabus not available here | Search by course code CV845G; course outline was not exposed |
| [Db2 13 for z/OS Introduction to System Administration (CV854G)](https://www.ibm.com/training/course/db2-for-zos-13-introduction-to-system-administration-CV854G) | Paid, instructor-led | **24 hours** | Subsystem operations, authority, catalog, logs, utilities, monitoring and recovery; higher experience prerequisites; course description read, labs not inspected |
| Eight labs in this guide | Authorized z/OS training environment or simulation | **24–40 hours** plus one timed review |
