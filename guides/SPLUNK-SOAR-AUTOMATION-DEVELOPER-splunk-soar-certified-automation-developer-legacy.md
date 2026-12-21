---
exam_code: SPLUNK-SOAR-AUTOMATION-DEVELOPER
vendor_id: splunk
official_blueprint: https://www.splunk.com/en_us/training/certification-track/splunk-soar-certified-automation-developer.html
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# SPLUNK-SOAR-AUTOMATION-DEVELOPER Splunk SOAR Certified Automation Developer (Legacy) Study Guide

> **Independent AI-assisted resource — Published draft.** The [Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

**Legacy edition.** Legacy effective January 1, 2026. Undated outline inspected December 21, 2026. [Track and exam details](https://www.splunk.com/en_us/training/certification-track/splunk-soar-certified-automation-developer.html) · [Issuer FAQ](https://www.splunk.com/en_us/pdfs/training/splunk-certification-changes.pdf). Monitoring covers the track page. Compare the linked PDF separately for changes to the weighted topics.

**Preparation** — Professional level. No prerequisite exams.

**VERIFY CURRENT.** 45 multiple-choice questions, 60 minutes including three minutes for the agreement. Pearson VUE. The issuer says legacy exams remain available but content is frozen. Verify current booking and any release-specific behavior. Formerly Splunk Phantom Certified Admin. Current cloud playbook documentation may differ from historical names and workflows. [Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. The weights below come from the [Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Deployment boundaries](#domain-1) | 5% | 5 |
| [User and role planning](#domain-2) | 5% | 3 |
| [Integration building blocks](#domain-3) | 5% | 5 |
| [Analyst workload](#domain-4) | 5% | 4 |
| [Investigation evidence](#domain-5) | 10% | 4 |
| [Cases and workbooks](#domain-6) | 5% | 3 |
| [Controlled customization](#domain-7) | 5% | 5 |
| [Maintenance signals](#domain-8) | 5% | 3 |
| [Playbook design](#domain-9) | 5% | 4 |
| [Visual workflow testing](#domain-10) | 5% | 3 |
| [Branches and joins](#domain-11) | 5% | 4 |
| [Output and data access](#domain-12) | 5% | 4 |
| [Reusable playbooks](#domain-13) | 5% | 3 |
| [List-based routing](#domain-14) | 5% | 3 |
| [Search externalization](#domain-15) | 5% | 5 |
| [Splunk integration directions](#domain-16) | 10% | 4 |
| [Custom code boundaries](#domain-17) | 5% | 3 |
| [Read-only data access](#domain-18) | 5% | 3 |

## Deployment boundaries {#domain-1}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 1.1–1.5 · Deployment boundaries {#practice-1}

Security orchestration, automation and response (SOAR) combines incoming events with workflow logic and integrations. Cloud and self-managed installations have different administrative boundaries. Check the applicable release documentation, licensing and upgrade responsibilities before using community guidance. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Draw the event intake, automation service, integration endpoints and administrator responsibilities for each delivery model.

## User and role planning {#domain-2}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 2.1–2.3 · User and role planning {#practice-2}

Authentication establishes identity. Application roles express what the identified user can do. Separate analyst review from integration administration and configuration changes. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Create a fictional access matrix for an analyst, developer and administrator.

## Integration building blocks {#domain-3}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 3.1–3.5 · Integration building blocks {#practice-3}

An app supplies capabilities, an asset represents a configured connection and an ingestion asset supplies events. Labels and service-level agreements help organize processing. Map each intake source to an owner, label, response target and approved playbook. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Draw the mapping from one fictional source through ingestion, label assignment and playbook selection.

## Analyst workload {#domain-4}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 4.1–4.4 · Analyst workload {#practice-4}

The queue organizes work by event. Search and saved filters select subsets, while an indicator view provides context across related records. Use an unfiltered count as a control before relying on a team-specific view. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Apply status and owner filters independently to six synthetic events.

## Investigation evidence {#domain-5}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 5.1–5.4 · Investigation evidence {#practice-5}

An investigation ties event context to action results, workflow runs and related files. An individual action answers a narrower question than a complete playbook. Use only mock, read-only actions in a disposable exercise and compare results with the originating event. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Trace one synthetic event to an action result, playbook decision and supporting file reference.

## Cases and workbooks {#domain-6}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 6.1–6.3 · Cases and workbooks {#practice-6}

A case coordinates related records while a workbook describes the tasks required to investigate them. Evidence should retain its source and context. Assign an owner and completion criterion to each required workbook task. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Prepare a fictional case with two records, three tasks and a reason for marking one item as evidence.

## Controlled customization {#domain-7}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 7.1–7.5 · Controlled customization {#practice-7}

Severity expresses impact, status expresses workflow progress and custom fields carry additional context. Common Event Format (CEF) fields and container fields apply at different levels. Define field scope and allowed values before changing a shared workbook or status list. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Compare an old and new synthetic record with existing filter rules and workbook conditions.

## Maintenance signals {#domain-8}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 8.1–8.3 · Maintenance signals {#practice-8}

A report summarizes past activity. A system health view shows current status while detailed logs help explain individual failures. Compare report intervals and processing timestamps before assuming a workload decline. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Align sample event creation, intake, processing and report generation times.

## Playbook design {#domain-9}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 9.1–9.4 · Playbook design {#practice-9}

A useful workflow has a defined trigger, necessary information, decisions and permitted actions. The legacy blueprint references I2A2 as a design method. Identify the analyst decision and available app actions before automating a repetitive enrichment task. [SOAR Cloud playbook guidance](https://help.splunk.com/en/splunk-soar/soar-cloud/develop-apps/build-playbooks/introduction-to-splunk-soar-playbooks/use-playbooks-to-automate-analyst-workflows-in-splunk-soar-cloud)

Make an I2A2 planning worksheet. Identify the event that starts the workflow, list the information available and map the decisions and allowed actions. Include an approval point, a failure exit and a completion signal. Compare the worksheet with the terminology taught for your edition.

**Try it** — Map existing fields and missing evidence to a proposed lookup and a human review step.

## Visual workflow testing {#domain-10}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 10.1–10.3 · Visual workflow testing {#practice-10}

The visual editor represents the sequence and dependencies of playbook blocks. Each action needs a known input and an observable output. Begin with an isolated copy, mock data and a harmless output such as a draft note. [SOAR Cloud playbook guidance](https://help.splunk.com/en/splunk-soar/soar-cloud/develop-apps/build-playbooks/introduction-to-splunk-soar-playbooks/use-playbooks-to-automate-analyst-workflows-in-splunk-soar-cloud)

**Try it** — Walk through valid, empty and failed lookup results and record which blocks should execute.

## Branches and joins {#domain-11}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 11.1–11.4 · Branches and joins {#practice-11}

A decision chooses a path, a filter selects records and a join coordinates preceding paths. A user prompt adds a dependency on a response. Define whether work needs all inputs or whether one completed path is sufficient. [SOAR Cloud playbook guidance](https://help.splunk.com/en/splunk-soar/soar-cloud/develop-apps/build-playbooks/introduction-to-splunk-soar-playbooks/use-playbooks-to-automate-analyst-workflows-in-splunk-soar-cloud)

**Try it** — Draw two mutually exclusive outcomes followed by a join and a manual review step.

## Output and data access {#domain-12}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 12.1–12.4 · Output and data access {#practice-12}

A datapath identifies a value inside structured results. Formatting turns selected values into a readable message while a utility step may update a container. Validate field names, data types and record counts before constructing the note. [SOAR Cloud playbook guidance](https://help.splunk.com/en/splunk-soar/soar-cloud/develop-apps/build-playbooks/introduction-to-splunk-soar-playbooks/use-playbooks-to-automate-analyst-workflows-in-splunk-soar-cloud)

**Try it** — Compare mock results with one nested owner, several owners and no owner.

## Reusable playbooks {#domain-13}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 13.1–13.3 · Reusable playbooks {#practice-13}

A parent delegates a bounded task to a child through an input and output contract. Pass only required fields and document how missing results return to the caller. [SOAR Cloud playbook guidance](https://help.splunk.com/en/splunk-soar/soar-cloud/develop-apps/build-playbooks/introduction-to-splunk-soar-playbooks/use-playbooks-to-automate-analyst-workflows-in-splunk-soar-cloud)

**Try it** — Prepare sample input, expected output and an error result for a reusable owner lookup.

## List-based routing {#domain-14}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 14.1–14.3 · List-based routing {#practice-14}

A custom list provides maintained reference values. A filter compares incoming data against the selected list and directs processing. Assign list ownership and an explicit fallback for unknown values. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Compare the expected route for a known team, an unknown team and an entry with extra whitespace.

## Search externalization {#domain-15}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 15.1–15.5 · Search externalization {#practice-15}

External search moves query work to a Splunk deployment. Existing records may require separate indexing before they appear in historical reports. Validate both ends of the integration and verify the historical Phantom Reporting terminology against the installed release. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Compare counts for two time intervals and check the scope of an approved historical reindex plan.

## Splunk integration directions {#domain-16}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 16.1–16.4 · Splunk integration directions {#practice-16}

Exporting an Enterprise Security notable to SOAR and querying Splunk from a playbook are distinct integration directions. Document the export app, receiving mapping and separate read-only query permissions for the returning lookup. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

Draw two installation boundaries. Put the Splunk App for SOAR Export on the sending Splunk side and map a synthetic ES notable to an incoming case. Put the Splunk connector on the SOAR side and define a limited read-only connection for enrichment. Test the two directions separately with mock results and record which owner would troubleshoot each failure.

**Try it** — Use a fictional event ID to trace an export and a separate mock search response.

## Custom code boundaries {#domain-17}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 17.1–17.3 · Custom code boundaries {#practice-17}

A reusable function can accept explicit inputs and return predictable results. Global initialization has wider scope and is harder to isolate. Prefer a small function for formatting or normalization and keep shared setup minimal. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Evaluate a pure normalization function twice with different synthetic data and compare reversed input order.

## Read-only data access {#domain-18}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

### 18.1–18.3 · Read-only data access {#practice-18}

A REST interface exposes structured records to authorized clients. Filter expressions, including the legacy guide’s Django-style queries, determine which records match. Specify permitted fields, expected result count and pagination before creating an external reporting view. [Splunk SOAR Certified Automation Developer (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Use two local response fixtures with a continuation marker and one repeated record ID.

## Hands-on lab

A synthetic case has two artifacts referencing the same ticket. An initial ticket update times out and a second run starts before the first result arrives.

Draw the input mapping and decision branches. Use a mock ticket store on paper. Record what happens for a missing identifier, a duplicate identifier and a timeout. Do not connect a live action.

**Expected reasoning** — Route missing identifiers to manual review. Key the requested change by case and ticket, record the pending operation and reconcile its status before retrying. The second run should find one pending or completed update. Preserve both run identifiers for diagnosis.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — Why is an installation option from an older discussion absent in the current console?
2. [Practice 2](#practice-2) — A reviewer signs in but cannot view the expected queue. Is authentication failing?
3. [Practice 3](#practice-3) — A newly ingested event never reaches its expected workflow. Where is the first comparison?
4. [Practice 4](#practice-4) — Two analysts see different open counts. Which count is reliable?
5. [Practice 5](#practice-5) — A run reports completion but the required information is missing. What does completion establish?
6. [Practice 6](#practice-6) — A checklist is complete but nobody can reproduce the conclusion. What is absent?
7. [Practice 7](#practice-7) — A report drops records after a severity label change. How should the change be checked?
8. [Practice 8](#practice-8) — An empty report coincides with ingestion delays. What can it establish?
9. [Practice 9](#practice-9) — Why does an automated route repeatedly request information that the event already contains?
10. [Practice 10](#practice-10) — The successful branch works but missing data stops processing. What test was omitted?
11. [Practice 11](#practice-11) — A workflow waits for a branch that was deliberately skipped. What assumption failed?
12. [Practice 12](#practice-12) — A formatted message contains a blank owner although a lookup succeeded. What should be inspected?
13. [Practice 13](#practice-13) — The child succeeds but the parent uses an older field name. What needs repair?
14. [Practice 14](#practice-14) — A newly created support team receives no work. Why?
15. [Practice 15](#practice-15) — Recent records appear but older cases do not. What does the time boundary suggest?
16. [Practice 16](#practice-16) — An event arrives but its enrichment query fails. Why does delivery not establish query access?
17. [Practice 17](#practice-17) — A second record inherits state from the previous one. What design assumption should be checked?
18. [Practice 18](#practice-18) — A report includes only the first batch of matching records. What should be checked?

## Answers and reasoning

1. Match the edition, deployment type and version. Verify entitlement and permissions before treating a historical option as available.
2. Sign-in succeeded. Compare assigned roles, object scope and permissions against the intended review duties.
3. Compare the actual label with the workflow’s expected input and confirm the playbook is enabled for that scope.
4. Both counts may be valid for different populations. Compare scopes and timestamps before inferring missing data.
5. Completion alone does not establish useful output. Inspect per-action status, returned fields and evidence association.
6. Preserve the supporting item, its origin and the decision it supports. A completed task by itself is insufficient evidence.
7. Locate references to the previous value and plan a compatible mapping. Ensure the field is read at the intended object level.
8. A report can be empty because data arrived after its cutoff. Verify ingestion health and rerun the comparison using a complete interval.
9. Reuse trusted existing inputs and request only missing information. Validate field presence before introducing another action.
10. Define explicit no-data and error paths. Confirm the expected outcome and verify no unintended action runs.
11. The join expects incompatible execution paths. Match its completion rule to reachable paths and define a safe timeout outcome.
12. Check the selected path and result cardinality. Provide an explicit fallback and avoid clearing an existing field on an empty result.
13. Version the contract and test caller expectations against the actual returned fields. A successful child execution cannot validate the caller.
14. Check normalization and list freshness. Keep unmatched records visible to a reviewer instead of silently dropping them.
15. New forwarding can work without historical coverage. Compare permissions and time ranges before deciding whether to reindex.
16. The inbound route proves one connection only. Check the query-side asset, read scope and field mapping independently.
17. Look for shared mutable state. Allocate per-record data within the function and assert that output does not depend on execution order.
18. Follow the documented pagination contract, account for duplicate IDs and compare the final unique count with the expected population.

## Readiness checklist

- [ ] [Deployment boundaries](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [User and role planning](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Integration building blocks](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Analyst workload](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Investigation evidence](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Cases and workbooks](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Controlled customization](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Maintenance signals](#domain-8) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Playbook design](#domain-9) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Visual workflow testing](#domain-10) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Branches and joins](#domain-11) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Output and data access](#domain-12) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Reusable playbooks](#domain-13) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [List-based routing](#domain-14) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Search externalization](#domain-15) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Splunk integration directions](#domain-16) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Custom code boundaries](#domain-17) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Read-only data access](#domain-18) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| Container | The record grouping related observations and investigation work. |
| Artifact | An individual item of event data attached to a container. |
| Asset | A configured integration endpoint and its connection settings. |
| Playbook | A workflow coordinating decisions and actions on case data. |
| Workbook | A structured set of tasks guiding the handling of a case. |
| Join | A point where separate execution paths meet under defined conditions. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-soar-automation-developer.pdf) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [SOAR Cloud playbook introduction](https://help.splunk.com/en/splunk-soar/soar-cloud/develop-apps/build-playbooks/introduction-to-splunk-soar-playbooks/use-playbooks-to-automate-analyst-workflows-in-splunk-soar-cloud) | Public Splunk Help. Product access and suitable permissions required for hands-on work. Sketch a read-only enrichment flow using synthetic inputs. Identify the decision, approval boundary and handling of an empty response. Cloud terminology and integration options can differ from an on-premises legacy deployment. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Using Data Preview in the SOAR playbook editor](https://help.splunk.com/en/splunk-soar/soar-on-premises/build-playbooks/8.7.0/use-the-playbook-editor-to-create-and-view-playbooks-to-automate-analyst-workflows/use-data-preview-to-build-test-and-edit-splunk-soar-on-premises-playbooks) | Public Splunk Help. Product access and suitable permissions required for hands-on work. Choose a fictional event and map one input field to a downstream decision. Compare a missing value with an explicit negative response. On-premises 8.7.0. Check Enterprise Security pairing and playbook type before relying on preview inputs. | About 25–40 minutes for selected reading and a paper exercise (library estimate) |
| [Debug playbooks in Splunk SOAR](https://help.splunk.com/en/splunk-soar/soar-on-premises/build-playbooks/6.2.2/manage-playbooks-and-playbook-settings/debug-playbooks-in-splunk-soar-on-premises) | Public Splunk Help. Product access and suitable permissions required for hands-on work. Use synthetic event and artifact records to compare a full run with a new-artifact scope. Trace a timestamped input through the expected block outputs. On-premises 6.2.2. Debugging executes the playbook. Use only inert test actions in an authorized sandbox and exclude secrets from logs. | About 25–45 minutes for selected reading and a paper exercise (library estimate) |
