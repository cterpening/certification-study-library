---
exam_code: 1Z0-171
vendor_id: oracle
official_blueprint: https://mylearn.oracle.com/ou/learning-path/earn-the-oracle-ai-database-sql-associate-credential/140075
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: source-validated
last_verified: 2026-10-28
upcoming_change_status: none-announced
upcoming_change_checked: 2026-10-28
---

# 1Z0-171 Oracle AI Database SQL Associate Study Guide

> **Independent AI-assisted resource — SOURCES + OBJECTIVES CHECKED; HUMAN REVIEW PENDING.** This guide maps Oracle University's current public learning-path scope checked October 28, 2026. It is unofficial and may contain errors. The [official Oracle AI Database SQL Associate learning path](https://mylearn.oracle.com/ou/learning-path/earn-the-oracle-ai-database-sql-associate-credential/140075) is authoritative.

**Assessment contract exposed by the current path:** Oracle AI Database SQL Associate, exam 1Z0-171, 120 minutes.<br>
**Published scope:** relational and Oracle AI Database architecture; retrieval, filtering, and sorting; functions and aggregation; joins, subqueries, set operators, and hierarchical queries; tables, views, indexes, sequences, constraints, DML, transactions, multitable inserts, `MERGE`, and flashback queries; users, privileges, and roles; SQL Developer and SQL*Plus; selected 26ai SQL enhancements.<br>
**Source boundary:** no weights, question count, or passing score are published on the public path. **VERIFY CURRENT** in MyLearn before scheduling.

## How to use this guide

Run every statement against disposable sample schemas. Before execution, predict row count, column names/types, null behavior, duplicate behavior, sort order, changed data, transaction state, privilege requirement, and likely error. Then prove the prediction with a minimal query.

> **About related items:** A `Related item:` callout adds practical SQL engineering context. It is supporting knowledge, not a claim that its wording appears in Oracle's published scope.

## Objective map

| Oracle-published skill group | SQL proof |
|---|---|
| SQL fundamentals | Correct projection, filtering, sorting, expressions, and substitution behavior |
| Data transformation and functions | Correct single-row, numeric, text, date, conversion, conditional, and JSON results |
| Data aggregation and analysis | Correct grouping, filtering of groups, and subtotal semantics |
| Definition and manipulation | Correct objects, constraints, DML, and transaction boundaries |
| Advanced queries | Correct joins, subqueries, set operations, hierarchy, flashback, and merge behavior |
| Security and access control | Minimum user, system, object, role, and schema privileges |
| AI Database enhancements | Version-aware use of published 26ai SQL additions |

## 1. Relational model and SELECT processing

Tables represent relations through columns, rows, keys, and constraints. Oracle architecture separates database files from the instance that manages them; SQL operates through sessions and transactions. Use aliases to make intent clear.

Reason about logical query processing: source and joins, row filtering, grouping, group filtering, projection, duplicate handling, and ordering. Only `ORDER BY` guarantees presentation order. `NULL` means unknown or inapplicable, so comparisons use three-valued logic and `IS NULL` rather than `= NULL`.

## 2. Expressions, functions, and conversion

Character, numeric, date/time, conversion, and conditional functions operate per row unless aggregated. Distinguish data type from display format. Prefer explicit conversion with a format model when input is not guaranteed by the session environment.

Know concatenation, arithmetic, precedence, `CASE`, `DECODE`, `NVL`-family behavior, and null propagation. Date arithmetic, time zones, and implicit conversions can make a query depend on session settings.

## 3. Aggregation and analytical summaries

Aggregate functions reduce rows; grouping defines each reduction set. Nonaggregated selected expressions must align with the grouping rules. `WHERE` filters before grouping; `HAVING` filters groups afterward. Understand how nulls and empty inputs affect each aggregate.

`ROLLUP`, `CUBE`, and `GROUPING SETS` generate different subtotal combinations. Use grouping metadata to distinguish an aggregated null from a null stored in the data.

## 4. Joins, subqueries, and set operators

Choose inner or outer joins from preservation requirements, then write complete predicates. Cross joins may be intentional but accidental many-to-many multiplication is a common error. Self joins apply roles to repeated table references.

Single-row, multiple-row, correlated, and scalar subqueries have different cardinality rules. `EXISTS` asks whether a match exists; `IN` and `NOT IN` require careful null reasoning. Set operators align column counts and compatible types; their duplicate and ordering behavior differs.

## 5. Objects, constraints, and transactions

Create and alter tables with appropriate types, defaults, identity behavior, and constraints. Primary, unique, foreign, check, and not-null constraints protect different invariants. Indexes can support access and uniqueness but create storage and DML cost. Views expose stored queries; sequences generate independent values; synonyms provide alternate names.

`INSERT`, `UPDATE`, `DELETE`, and `MERGE` change data. Multitable inserts route rows to multiple targets. `COMMIT` makes transaction changes durable; `ROLLBACK` reverses uncommitted work; savepoints provide partial rollback markers. Understand statement atomicity and the effect of DDL on transaction boundaries.

## 6. Advanced retrieval and flashback

Hierarchical queries traverse parent/child relationships and need start, connection, ordering, and cycle reasoning. Correlated subqueries evaluate with outer-row context. Flashback query syntax reads eligible earlier committed versions subject to undo retention and privilege; it is not a replacement for backup.

Use SQL Developer or SQL*Plus intentionally: statement terminators, script execution, substitution variables, formatting, and transaction behavior differ by client context.

## 7. Security and 26ai features

System privileges allow classes of actions; object privileges authorize operations on particular objects; roles group grants. Distinguish users and schemas, direct grants and role grants, ownership, grant options, and revocation effects. Apply least privilege and avoid practicing as a broadly privileged account.

The current path highlights `SELECT` without `FROM`, SQL `BOOLEAN`, enhanced `DEFAULT ON NULL`, and JSON-related use. **VERIFY CURRENT** syntax and database compatibility before assuming a feature exists in an older environment.

> **Related item:** A syntactically correct query can still be wrong if its join cardinality, null assumptions, time zone, or transaction boundary does not match the business requirement.

## Integrated practice scenarios

1. **Sales analysis:** Join customers/orders/items, handle missing dimensions, create monthly summaries with subtotals, and prove row counts.
2. **Schema release:** Create constrained tables, views, indexes, and sequences; load with multitable inserts/`MERGE`; test rollback and invalid rows.
3. **Delegated reporting:** Create a minimum reporting role, expose a view, test direct/role grants, and audit a denied change attempt.

## Current product context — separate from exam objectives

> **Related item:** Oracle’s October 20, 2026 Oracle AI Database 26ai New Features guide includes SQL additions such as `GROUP BY ALL`, direct joins in `UPDATE`/`DELETE`, and `INSERT INTO SET` syntax. Confirm the server release update and compatibility settings before using them. They are examples of current product evolution, not a claim that each appears on the associate exam.

## Hands-on labs

1. Write 30 small queries predicting types, nulls, row counts, and sort order before execution.
2. Test text, number, date/time, conversion, conditional, and JSON expressions under changed session settings.
3. Build `GROUP BY`, `HAVING`, `ROLLUP`, `CUBE`, and `GROUPING SETS` reports from the same data.
4. Prove inner, outer, self, semi/anti-style, and accidental many-to-many join behavior.
5. Compare scalar, correlated, `EXISTS`, `IN`, and null-affected `NOT IN` subqueries.
6. Create a constrained schema and test each constraint, index, view, sequence, and transaction boundary.
7. Use `MERGE`, a multitable insert, a hierarchy, and an eligible flashback query in a disposable database.
8. Create least-privilege users/roles and test allowed and denied access in SQL Developer and SQL*Plus.

## Applied scenario and distinctions

### Predict result rows before writing a query

A small fictional library stores members (member ID), loans (loan ID, member ID, fee), and book titles. Members 1, 2 and 3 exist; member 1 has fees 10 and 20, member 2 has one loan with a NULL fee, and member 3 has no loans. Before selecting a function or join, state the intended output grain: one row per loan, one per member, or one overall result. Use [Oracle SQL Language Reference](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/index.html) to confirm syntax and 26ai behavior.

For one row per member with loan counts, start from members and left-join loans on their member IDs. Group by member ID; count the non-null loan ID, not every joined row. COUNT(*) would count the unmatched placeholder for member 3, and COUNT(fee) would omit the actual loan with a NULL fee. SUM ignores null fees, and returns NULL for groups with no non-null values. If the business explicitly defines missing fees as zero in a report, COALESCE can present that result; preserve the underlying missing-value distinction in the data.

| Requirement | SQL approach to explain |
|---|---|
| Include all members, even without loans | LEFT OUTER JOIN starting from members |
| Restrict groups by aggregated values | HAVING, after grouping |
| Preserve duplicates across two compatible result sets | UNION ALL, rather than UNION |
| Enforce a unique business relationship | Appropriate constraint, not just a query filter |

### Distinctions to explain without notes

- Output grain versus source-table grain; null value versus absent row versus zero.
- WHERE row filter versus HAVING group filter; COUNT(*) versus COUNT(expression).
- UNION versus UNION ALL; transaction rollback versus compensating committed transaction; permissions versus query behavior.

## Original readiness checks

1. Database versus instance?
2. What guarantees order?
3. Why does `= NULL` fail?
4. `WHERE` versus `HAVING`?
5. Aggregate null behavior?
6. Why use explicit conversion?
7. `CASE` versus `DECODE` portability?
8. Inner versus outer join?
9. Accidental Cartesian symptom?
10. Scalar-subquery cardinality?
11. `EXISTS` question?
12. `NOT IN` null risk?
13. Set-operator alignment?
14. `UNION` versus `UNION ALL`?
15. Primary versus unique constraint?
16. Foreign-key purpose?
17. Index tradeoff?
18. View versus table?
19. Sequence property?
20. Commit versus savepoint?
21. DDL transaction concern?
22. `MERGE` purpose?
23. Flashback query dependency?
24. System versus object privilege?
25. Role benefit?
26. Which 26ai features are named?
27. What remains unpublished?
28. What proves readiness?
29. Using the sample, what loan counts should the grouped result return for member IDs 1, 2 and 3 when counting the loan ID?
30. Why would COUNT(*) produce a misleading loan count for member 3 after a left join?
31. How can a WHERE condition on the optional loans table accidentally exclude members who have no loans?
32. To retain only members with more than one loan after aggregation, what filter stage is appropriate?
33. A small query must combine duplicates intentionally from two similar datasets. Which set operator preserves them?
34. An operator updates a fee incorrectly and detects it before committing. Which transaction action is appropriate, and why is a compensating UPDATE unnecessary here?
35. A query includes a scalar subquery that may return several rows for one member. What problem must be resolved before assuming a valid result?
36. An administrator wants to permit analysts to read a report without granting unrestricted access to underlying data. What design can help separate these permissions?

### Answer guide

1. Persistent files/logical structures versus memory/processes managing them.
2. Explicit `ORDER BY`.
3. Comparison is unknown; use `IS NULL`.
4. Filter rows before grouping versus groups after aggregation.
5. Most ignore nulls; count variants and empty sets differ.
6. Avoid session-dependent implicit behavior.
7. Standard flexible expression versus Oracle-specific compatibility function.
8. Return matches only versus preserve one/both sides.
9. Unexpected row multiplication.
10. At most one row.
11. Whether any matching row exists.
12. A null can make the predicate unknown.
13. Same number and compatible types by position.
14. Deduplicate versus retain duplicates.
15. One identifying key/not-null versus alternative uniqueness semantics.
16. Enforce referenced relationship.
17. Faster access/constraint support versus storage and DML maintenance.
18. Stored query interface versus stored rows.
19. Independent value generator with possible gaps.
20. End transaction versus partial rollback marker.
21. Implicit commit boundaries.
22. Conditional insert/update from a source.
23. Available undo/history and privilege.
24. Class of action versus action on a specific object.
25. Reusable managed grant set.
26. `SELECT` without `FROM`, `BOOLEAN`, enhanced `DEFAULT ON NULL`, and JSON use.
27. Weights, count, and score.
28. Correct pre-execution reasoning and repeatable SQL results under changed data/null/session conditions.
29. Member 1 has 2, member 2 has 1, member 3 has 0. Count a non-null unique loan identifier to represent actual matches.
30. The outer join preserves the member row with nulls for absent loan columns. COUNT(*) counts that resulting row even though there is no loan.
31. A WHERE predicate such as loan.fee > 0 rejects the null-extended row because the condition is not true. Place an appropriate optional-side match criterion in the ON clause when the requirement is to retain all members; distinguish that from a genuine requirement to exclude them.
32. HAVING COUNT(loan_id) > 1, because this predicate evaluates the grouped aggregate rather than individual input rows.
33. UNION ALL, assuming compatible column counts and types. UNION eliminates duplicates and therefore changes the multiset result.
34. Roll back the uncommitted change (or roll back to an appropriate savepoint). The change is not yet committed; issuing another update instead can introduce additional errors.
35. A scalar subquery must produce at most one row. Correlate by a unique relationship, aggregate according to the actual requirement, or intentionally use a multirow construct; do not hide a cardinality error by arbitrarily selecting any row.
36. Define a controlled view that exposes only permitted fields/rows as appropriate, grant access to the view through scoped privilege or role, and test both allowed and denied queries. Do not grant all underlying table privileges by default.

## Readiness checklist

- I predict query and transaction results before running SQL.
- I test duplicate, null, empty, invalid, denied, and rollback paths.
- I create schema objects and privileges without relying on administrator shortcuts.
- I can explain version-sensitive 26ai syntax and verify compatibility.

## Key terms and phrases

**Relational model and SELECT processing**

| Term or phrase | Meaning |
|---|---|
| [NULL](#1-relational-model-and-select-processing) | A marker for a missing or unknown value. An ordinary equality comparison with NULL evaluates to unknown. |
| [Projection](#1-relational-model-and-select-processing) | Selecting the fields or calculated expressions to return from a query. Fewer output fields can reduce data transfer. |
| [ORDER BY](#1-relational-model-and-select-processing) | The clause specifying result presentation order. Without it, callers should not rely on an observed row sequence. |
| [DISTINCT](#1-relational-model-and-select-processing) | An operation removing duplicate selected row values from a query result. |

**Expressions, functions, and conversion**

| Term or phrase | Meaning |
|---|---|
| [Format model](#2-expressions-functions-and-conversion) | A pattern that tells Oracle how to parse a text representation of a date or number, or how to display a typed value. |
| [Data type](#2-expressions-functions-and-conversion) | The representation and operations a field supports. For example, a text identifier with leading zeros may lose meaning if converted to an integer. |
| [Implicit conversion](#2-expressions-functions-and-conversion) | A type conversion performed automatically by the database, which can depend on settings and make queries less predictable. |

**Aggregation and analytical summaries**

| Term or phrase | Meaning |
|---|---|
| [Aggregate function](#3-aggregation-and-analytical-summaries) | A calculation over a group of rows that returns one result for that group, such as a sum or count. |
| [HAVING clause](#3-aggregation-and-analytical-summaries) | A filter applied to grouped results. After grouping orders by customer, `HAVING COUNT(*) >= 3` keeps customers with at least three orders. |
| [Aggregation](#3-aggregation-and-analytical-summaries) | Combining a group of records into a summary such as count, sum or average, at a declared grouping level. |
| [WHERE clause](#3-aggregation-and-analytical-summaries) | The condition applied to individual rows before grouping, useful for excluding inputs before aggregation. |
| [ROLLUP](#3-aggregation-and-analytical-summaries) | A grouping operation that produces progressively broader subtotals along an ordered grouping list. |
| [CUBE](#3-aggregation-and-analytical-summaries) | A grouping operation producing subtotal combinations across the chosen grouping dimensions. |
| [GROUPING SETS](#3-aggregation-and-analytical-summaries) | An explicit specification of the grouping combinations whose aggregates the query should return. |

**Joins, subqueries, and set operators**

| Term or phrase | Meaning |
|---|---|
| [Outer join](#4-joins-subqueries-and-set-operators) | A join that also retains unmatched rows from the designated side, filling in NULL for columns from the missing match. |
| [Correlated subquery](#4-joins-subqueries-and-set-operators) | A nested query that refers to a value from an outer query and whose result depends on that outer context. |
| [Predicate](#4-joins-subqueries-and-set-operators) | A condition used to decide which records match a query or qualify for a transformation. |
| [Cardinality](#4-joins-subqueries-and-set-operators) | The number of members in the set being considered, such as distinct values of a field or rows in a query result. |
| [Join](#4-joins-subqueries-and-set-operators) | Combining records from multiple inputs according to a matching condition. A repeated key can yield more rows than either input leads you to expect. |
| [Self join](#4-joins-subqueries-and-set-operators) | Using the same table in two query roles, such as relating employees to their managers. |
| [Cross join](#4-joins-subqueries-and-set-operators) | Combining every row of one input with every row of the other. Two rows matched to three by a cross join produce six. |
| [EXISTS](#4-joins-subqueries-and-set-operators) | A condition that tests whether a subquery returns at least one qualifying row. |
| [Set operator](#4-joins-subqueries-and-set-operators) | An operation combining compatible query results according to rules such as union, intersection or difference. |

**Objects, constraints, and transactions**

| Term or phrase | Meaning |
|---|---|
| [Savepoint](#5-objects-constraints-and-transactions) | A named position within a transaction to which uncommitted changes can be partially rolled back. |
| [View](#5-objects-constraints-and-transactions) | A named query through which consumers see data in a defined shape. A conventional logical view reads its inputs when queried. |
| [Constraint](#5-objects-constraints-and-transactions) | A stated rule for acceptable records or relationships. Whether a particular constraint is enforced depends on the database and object type. |
| [Index](#5-objects-constraints-and-transactions) | An auxiliary structure organizing keys for faster lookup or ordered access, with a corresponding cost for maintenance and storage. |
| [Transaction](#5-objects-constraints-and-transactions) | A group of database operations whose changes are committed together or discarded together within the guarantees of the database. |
| [Rollback](#5-objects-constraints-and-transactions) | Returning to an earlier state after a failed change. For a database transaction, this discards eligible uncommitted work. |
| [Commit](#5-objects-constraints-and-transactions) | Completing a transaction so its changes become durable under the database’s configured guarantees. |
| [MERGE](#5-objects-constraints-and-transactions) | An operation combining source and target matching with configured actions such as updating matches or inserting missing rows. |
| [Check constraint](#5-objects-constraints-and-transactions) | A condition declared on a table to restrict acceptable data under the database’s constraint rules. |

**Advanced retrieval and flashback**

| Term or phrase | Meaning |
|---|---|
| [Flashback query](#6-advanced-retrieval-and-flashback) | A query of an eligible earlier version of data, subject to the database’s available history and permissions. |
| [Data retention](#6-advanced-retrieval-and-flashback) | How long data or recoverable history is kept before removal under an explicit operational or governance policy. |
| [Hierarchical query](#6-advanced-retrieval-and-flashback) | A query traversing parent-child relationships from a starting set, with explicit handling of direction and possible cycles. |

**Security and 26ai features**

| Term or phrase | Meaning |
|---|---|
| [Oracle schema](#7-security-and-26ai-features) | The collection of database objects owned by a database user. Qualifying a table name with its schema identifies which owner’s table a query references. |
| [System privilege](#7-security-and-26ai-features) | A grant authorizing a class of database actions, such as creating eligible objects within its scope. |
| [Role](#7-security-and-26ai-features) | A named grouping of privileges used to assign related access consistently. |
| [Schema object](#7-security-and-26ai-features) | A named object belonging to a schema, such as a table, view or index. |

**Original readiness checks**

| Term or phrase | Meaning |
|---|---|
| [Foreign key](#original-readiness-checks) | A field or combination of fields referencing a key in a related table, expressing how rows between the tables correspond. |
| [Scalar subquery](#original-readiness-checks) | A subquery used as a single value, subject to its row and column cardinality rules. |
| [Deduplication](#answer-guide) | Recognizing repeated representations of the same event or business entity under a defined key and selection rule. |

**Worked examples and practice**

| Term or phrase | Meaning |
|---|---|
| [Grouping key](#hands-on-labs) | A field or expression that determines which records contribute to the same aggregate result. |

## Places to learn

This is a selective learning path, not a complete list of Oracle SQL resources.

| Resource | Access | Estimated time |
|---|---|---:|
| [Official Oracle AI Database SQL Associate learning path](https://mylearn.oracle.com/ou/learning-path/earn-the-oracle-ai-database-sql-associate-credential/140075) | Oracle account/subscription may be required | **20+ hours** as published by Oracle University |
| [Oracle AI Database 26 SQL Language Reference](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/index.html) | Public | **12–20 hours** targeted reference work |
| Eight labs in this guide | Disposable Oracle AI Database schema | **28–40 hours** plus timed SQL drills |
