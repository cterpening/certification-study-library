---
exam_code: SPLUNK-ES-ADMIN
vendor_id: splunk
official_blueprint: https://www.splunk.com/en_us/training/certification-track/splunk-es-certified-admin.html
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# SPLUNK-ES-ADMIN Splunk Enterprise Security Certified Admin (Legacy) Study Guide

> **Independent AI-assisted resource — Published draft.** The [Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

**Legacy edition.** Legacy effective January 1, 2026. Undated outline inspected December 21, 2026. [Track and exam details](https://www.splunk.com/en_us/training/certification-track/splunk-es-certified-admin.html) · [Issuer FAQ](https://www.splunk.com/en_us/pdfs/training/splunk-certification-changes.pdf). Monitoring covers the track page. Compare the linked PDF separately for changes to the weighted topics.

**Preparation** — Professional level. No prerequisite exams.

**VERIFY CURRENT.** 48 multiple-choice questions, 60 minutes including three minutes for the agreement. Pearson VUE. The issuer says legacy exams remain available but content is frozen. Verify current booking and any release-specific behavior. Current ES documentation uses findings and detections. Keep legacy notables and correlation searches distinct. [Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. The weights below come from the [Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Security operations context](#domain-1) | 5% | 1 |
| [From posture to investigation](#domain-2) | 10% | 4 |
| [Intelligence context](#domain-3) | 5% | 1 |
| [Risk evidence and presentation](#domain-4) | 10% | 7 |
| [Data placement and deployment](#domain-5) | 10% | 4 |
| [Search head readiness](#domain-6) | 15% | 4 |
| [Input validation](#domain-7) | 10% | 2 |
| [Custom source onboarding](#domain-8) | 5% | 2 |
| [Scheduling and sensitivity](#domain-9) | 10% | 2 |
| [Correlation change control](#domain-10) | 10% | 3 |
| [Identity enrichment](#domain-11) | 5% | 2 |
| [Intelligence lifecycle](#domain-12) | 5% | 2 |

## Security operations context {#domain-1}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

### 1.1 · Security operations context {#practice-1}

Enterprise Security (ES) organizes data into operational views and reviewable work. Raw records, related observations and assigned investigations represent different levels of evidence. Separate collection ownership from the analyst responsible for disposition. [Splunk Enterprise Security Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Sketch two hours of normal volume followed by a missing feed and record the evidence available at each stage.

## From posture to investigation {#domain-2}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

### 2.1–2.4 · From posture to investigation {#practice-2}

A posture overview summarizes activity. Incident Review gives a place to examine individual notable events, document ownership and relate evidence to an investigation. Assign a reviewer before grouping two reports of the same issue. [Splunk Enterprise Security Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Sort four fictional notables by time, affected service and ownership and create one investigation timeline.

## Intelligence context {#domain-3}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

### 3.1 · Intelligence context {#practice-3}

An intelligence source supplies context that can support or challenge a conclusion. Its age, scope and confidence affect how much weight to give it. Check the observation date and the source’s purpose before adding a match to a case. [Splunk Enterprise Security Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Record provenance and publication time for two fictional reports containing the same origin reference.

## Risk evidence and presentation {#domain-4}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

### 4.1–4.7 · Risk evidence and presentation {#practice-4}

Risk rules attach observations to objects. An incident rule can evaluate the accumulated evidence for review. Annotations, forensic dashboards and glass tables explain context to different audiences. Use a restricted investigation view for detailed evidence and a service-level view for managers. Check navigation and access separately. [Review risk-based findings — ES 8.7](https://help.splunk.com/en/splunk-enterprise-security-8/administer/8.7/risk-based-alerting/review-risk-based-findings-in-splunk-enterprise-security)

**Try it** — List originating records, object names, rule identifiers and time windows. Flag repeated evidence before interpreting the aggregate.

## Data placement and deployment {#domain-5}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

### 5.1–5.4 · Data placement and deployment {#practice-5}

Collection, index storage and search management have separate capacity and access needs. Data models provide a common way to describe inputs. Plan where records are retained and which search roles may use them before selecting the deployment layout. [Splunk Enterprise Security Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

Sketch a single-instance pilot beside a distributed installation with separate indexing and search tiers. For each, record which tier receives events, where search knowledge lives, which indexes are visible and how to check data-model coverage.

**Try it** — Write a deployment checklist mapping one input to its index, expected fields, model and reader role.

## Search head readiness {#domain-6}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

### 6.1–6.4 · Search head readiness {#practice-6}

Installing the application on a search head is one step in a broader readiness process that includes environment compatibility, role assignment and post-install validation. Compare supported versions and preserve a recovery plan before the installation window. [Splunk Enterprise Security Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

Before installation, verify compatibility, licensing and the supported deployment procedure for your topology. Record the authorized package source, installation account and rollback point. After installation compare administrator and analyst access, inspect scheduled searches and verify that a known synthetic event is visible.

**Try it** — Design a post-install test using one administrative identity and one fictional reviewer with minimal privileges.

## Input validation {#domain-7}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

### 7.1–7.2 · Input validation {#practice-7}

Technology add-ons interpret supported formats and expose fields needed by downstream content. Select an add-on for the actual source format and test event time, field names and values against a small known sample. [Splunk Enterprise Security Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Compare source timestamps, parsed time zones, arrival time and the dashboard window for three sample records.

## Custom source onboarding {#domain-8}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

### 8.1–8.2 · Custom source onboarding {#practice-8}

A custom add-on packages the input and field decisions that make an unfamiliar format usable repeatedly. Define an input contract and test samples before implementing it with Add-on Builder. [Splunk Enterprise Security Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Create two synthetic rows with different format versions and one malformed row. Specify the expected fields and rejection behavior.

## Scheduling and sensitivity {#domain-9}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

### 9.1–9.2 · Scheduling and sensitivity {#practice-9}

A schedule controls when a correlation runs. The search window controls which records it examines. Sensitivity changes which results qualify. Account for expected ingestion delay before adjusting alert thresholds. [ES 8.5 create event-based detections](https://help.splunk.com/en/splunk-enterprise-security-8/administer/8.5/detections/create-event-based-detections-in-splunk-enterprise-security)

**Try it** — Draw overlapping sample windows with event and arrival times, then list records examined more than once.

## Correlation change control {#domain-10}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

### 10.1–10.3 · Correlation change control {#practice-10}

A correlation search defines what qualifies for review. A response action determines what happens next. Exporting the definition may leave environmental dependencies unresolved. Validate results against labeled synthetic cases before enabling a notification or other response. [ES 8.5 create event-based detections](https://help.splunk.com/en/splunk-enterprise-security-8/administer/8.5/detections/create-event-based-detections-in-splunk-enterprise-security)

**Try it** — Create a migration checklist for referenced lookups, roles, schedules, response settings and a harmless test destination.

## Identity enrichment {#domain-11}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

### 11.1–11.2 · Identity enrichment {#practice-11}

Lookups connect event identifiers to contextual information such as account ownership. Correct joins depend on unique and normalized keys. Use a stable identity key and document how aliases are resolved. [Splunk Enterprise Security Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

List asset and identity lookups separately. Compare a host alias against the asset mapping and a user alias against the identity mapping. Flag duplicate keys and stale records before relying on enrichment.

**Try it** — Match sample accounts to a reference list using display names first and unique identifiers second.

## Intelligence lifecycle {#domain-12}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

### 12.1–12.2 · Intelligence lifecycle {#practice-12}

A maintained intelligence source needs provenance and freshness controls. User activity adds a separate view of what actually happened. Record an expiration decision for stale context and retain the activity timeline for review. [Splunk Enterprise Security Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Compare a synthetic feed’s collection date, validity period and observation time with a user activity record.

## Hands-on lab

An operations desk expects a record every minute from each of two sources. The dashboard shows no new notables after 09:05. Source A sent records up to 09:15 and B stopped at 09:04.

Build a two-row freshness table for 09:15. Mark which observations are safe to report, then write the next check for the collector owner and the analyst.

**Expected reasoning** — B is eleven minutes behind. Check its ingestion path before drawing a conclusion about coverage. For A, verify that recent records match the expected fields and time window before investigating the search schedule. Preserve the original timeline for handoff.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — Does an empty incident queue establish healthy collection?
2. [Practice 2](#practice-2) — Two analysts act on the same report while another waits unassigned. What was missed?
3. [Practice 3](#practice-3) — Two feeds repeat one observation. Is that independent corroboration?
4. [Practice 4](#practice-4) — Why might two reports of one observation raise the apparent risk?
5. [Practice 5](#practice-5) — Why can an ordinary search find records while a model-backed panel is empty?
6. [Practice 6](#practice-6) — An administrator can load ES but a reviewer cannot use the expected content. Where should diagnosis start?
7. [Practice 7](#practice-7) — The input rate matches expectations but a dashboard lags by hours. Why?
8. [Practice 8](#practice-8) — A sender adds an optional field and older records disappear. What should be tested?
9. [Practice 9](#practice-9) — Why might a five-minute schedule miss a record that arrives seven minutes late?
10. [Practice 10](#practice-10) — An imported search runs but its notification is missing. What should be compared?
11. [Practice 11](#practice-11) — Two people share the same display name. Which person should receive the event?
12. [Practice 12](#practice-12) — A historical match appears beside recent activity. Is the historical label still reliable?

## Answers and reasoning

1. No. A feed can stop before the analysis stage. Check input freshness and expected coverage separately.
2. A shared timeline should retain source references, a disposition and one accountable owner for each item, including duplicates.
3. They share an origin. Keep both references but seek distinct evidence before increasing confidence.
4. Repeated processing or overlapping rules can count one observation more than once. Trace the source IDs before adjusting the review threshold.
5. An indexed record may lack required fields, meet no dataset constraint or reside outside the panel’s search permissions. Test each boundary.
6. Compare app access, search permissions and required data access. Grant only the documented capabilities for the review task.
7. A timestamp conversion error can move records outside the reporting period. Verify time handling before changing the dashboard.
8. The parser may assume every row has the new field. Validate both supported versions and record malformed rows separately.
9. The record can arrive after its event time has fallen outside the active window. Allow for delay and define duplicate handling together.
10. Compare the target environment’s dependencies and permissions. A successful import alone cannot establish delivery.
11. The name alone is ambiguous. Leave the event unresolved until a stable identifier supports the mapping.
12. Verify that the observation fell within the indicator’s valid period and seek supporting evidence before attributing the activity.

## Readiness checklist

- [ ] [Security operations context](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [From posture to investigation](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Intelligence context](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Risk evidence and presentation](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Data placement and deployment](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Search head readiness](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Input validation](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Custom source onboarding](#domain-8) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Scheduling and sensitivity](#domain-9) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Correlation change control](#domain-10) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Identity enrichment](#domain-11) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Intelligence lifecycle](#domain-12) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| Notable event | A record raised for analyst attention by a detection in the legacy workflow. |
| Data model | A named structure for querying related datasets through a shared set of fields. |
| Risk object | The user or system to which a risk observation is attributed. |
| Lookup | A mapping that adds context to a matching field value. |
| Search head | The component that coordinates searches and presents results. |
| Correlation search | A search that looks for conditions warranting a review or response. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-es-admin.pdf) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Splunk Common Information Model overview](https://help.splunk.com/en/splunk-cloud-platform/common-information-model/5.3/introduction/overview-of-the-splunk-common-information-model) | Public Splunk Help. Product access and suitable permissions required for hands-on work. Explain how normalized names let several sources populate the same data model. Draw a mapping from two fictional authentication events to common fields. Cloud CIM 5.3 reference. Confirm the add-on and data model versions before applying mappings. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Enterprise Security compatibility and regional availability](https://help.splunk.com/en/splunk-enterprise-security-8/release-notes-and-resources/8.6/splunk-enterprise-security-release-notes/compatibility-and-regional-availability) | Public Splunk Help. Product access and suitable permissions required for hands-on work. Draft an installation precheck listing deployment type, installed versions, region and paired services. Verify each combination in the appropriate release matrix. ES 8.6 reference. A compatible example does not establish support for a legacy deployment. | About 15–25 minutes for selected reading and a paper exercise (library estimate) |
| [Reviewing risk-based findings in ES](https://help.splunk.com/en/splunk-enterprise-security-8/administer/8.7/risk-based-alerting/review-risk-based-findings-in-splunk-enterprise-security) | Public Splunk Help. Product access and suitable permissions required for hands-on work. Trace a fictional entity from contributing observations to a review decision. Identify which evidence the administrator would need before changing a threshold. ES 8.7 terminology may differ from the legacy risk and notable event workflow. | About 25–45 minutes for selected reading and a paper exercise (library estimate) |
| [Creating event-based detections](https://help.splunk.com/en/splunk-enterprise-security-8/administer/8.5/detections/create-event-based-detections-in-splunk-enterprise-security) | Public Splunk Help. Product access and suitable permissions required for hands-on work. Use a synthetic login report to document the expected fields, evaluation window, schedule and intended finding. Explain how a late event might alter the result. ES 8.5 terminology. Translate the design to the legacy correlation search objective without assuming identical controls. | About 25–40 minutes for selected reading and a paper exercise (library estimate) |
