---
exam_code: SPLUNK-ITSI-ADMIN
vendor_id: splunk
official_blueprint: https://www.splunk.com/en_us/training/certification-track/splunk-itsi-certified-admin.html
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# SPLUNK-ITSI-ADMIN Splunk IT Service Intelligence Certified Admin (Legacy) Study Guide

> **Independent AI-assisted resource — Published draft.** The [Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

**Legacy edition.** Legacy effective January 1, 2026. Undated outline inspected December 21, 2026. [Track and exam details](https://www.splunk.com/en_us/training/certification-track/splunk-itsi-certified-admin.html) · [Issuer FAQ](https://www.splunk.com/en_us/pdfs/training/splunk-certification-changes.pdf). Monitoring covers the track page. Compare the linked PDF separately for changes to the weighted topics.

**Preparation** — Professional level. No prerequisite exams.

**VERIFY CURRENT.** 53 multiple-choice questions, 60 minutes including three minutes for the agreement. Pearson VUE. The issuer says legacy exams remain available but content is frozen. Verify current booking and any release-specific behavior. The public test blueprint carries a conflicting footer. Use original study scenarios and verify the intended ITSI version. [Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. The weights below come from the [Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [Service health as a model](#domain-1) | 5% | 3 |
| [Designing glass tables](#domain-2) | 5% | 4 |
| [Notables and episodes](#domain-3) | 10% | 5 |
| [Deep-dive timelines](#domain-4) | 10% | 5 |
| [Deployment and input readiness](#domain-5) | 10% | 6 |
| [Requirements and entities](#domain-6) | 5% | 2 |
| [Auditing and reusing searches](#domain-7) | 5% | 2 |
| [Implementing a service](#domain-8) | 5% | 1 |
| [Thresholds over time](#domain-9) | 5% | 2 |
| [Entity imports and modules](#domain-10) | 5% | 3 |
| [Templates and dependencies](#domain-11) | 5% | 2 |
| [Interpreting anomalies](#domain-12) | 5% | 2 |
| [Correlation and retention](#domain-13) | 5% | 3 |
| [Aggregation policies](#domain-14) | 5% | 2 |
| [Service teams and scope](#domain-15) | 5% | 2 |
| [Maintenance and recovery](#domain-16) | 10% | 4 |

## Service health as a model {#domain-1}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 1.1–1.3 · Service health as a model {#practice-1}

IT Service Intelligence (ITSI) connects operating measurements to services. A key performance indicator (KPI) represents a measurable aspect of service behavior. Choose a user-facing outcome before selecting a service health view or investigating individual components. [Splunk IT Service Intelligence Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Draw checkout, its database and payment dependencies. Add one user-visible KPI and one supporting KPI.

## Designing glass tables {#domain-2}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 2.1–2.4 · Designing glass tables {#practice-2}

A glass table shows service relationships and health in a visual layout. Its value depends on labeling, data bindings and audience. Bind each status indicator to a named service or KPI and give it units, a time scope and an owner. [Splunk ITSI glass table editor](https://help.splunk.com/en/splunk-it-service-intelligence/splunk-it-service-intelligence/visualize-and-assess-service-health/4.19/glass-tables/overview-of-the-glass-table-editor-in-itsi)

**Try it** — Sketch two regional tiles and use deliberately different sample values for each region.

## Notables and episodes {#domain-3}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 3.1–3.5 · Notables and episodes {#practice-3}

A notable event represents a condition worth reviewing. Related events can form an episode that analysts investigate and assign. A multi-KPI alert can combine symptoms. Prepare a filtered view for the team that owns checkout incidents while retaining access to the broader queue. [ITSI episode review 4.21](https://help.splunk.com/en/splunk-it-service-intelligence/splunk-it-service-intelligence/detect-and-act-on-notable-events/4.21/episode-review/overview-of-episode-review-in-itsi)

**Try it** — Compare an open episode with a filtered list by status, service and owner and record which events each includes.

## Deep-dive timelines {#domain-4}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 4.1–4.5 · Deep-dive timelines {#practice-4}

A deep dive aligns measurements in parallel swim lanes. Aggregate behavior may hide one slow entity. Start from a default view and add a custom lane for the suspected dependency with the same time range. [ITSI deep dives 4.18](https://help.splunk.com/en/splunk-it-service-intelligence/splunk-it-service-intelligence/visualize-and-assess-service-health/4.18/deep-dives/overview-of-deep-dives-in-itsi)

**Try it** — Align five-minute service latency and database values and overlay an individual entity’s measurements.

## Deployment and input readiness {#domain-5}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 5.1–5.6 · Deployment and input readiness {#practice-5}

Installation requires compatible platform components, sufficient search resources and usable source data. Hardware sizing depends on the release and workload. Inventory expected search frequency, retention, data volume and topology before consulting release-specific sizing guidance. [Splunk IT Service Intelligence Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

Draw search, indexing and collection components for a pilot and a distributed service. Estimate concurrent KPI searches and input volume before comparing hardware guidance. Plan package installation, permissions and post-install checks. Trace one custom latency reading from a file or collector to a searchable numeric field with timestamp and entity alias.

**Try it** — Map one sample record from ingestion through timestamp extraction, entity matching, base search and KPI aggregation.

## Requirements and entities {#domain-6}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 6.1–6.2 · Requirements and entities {#practice-6}

A service represents an outcome. Entities identify the components supporting it and may have several source-specific aliases. Ask the service owner what counts as a failed transaction and which sites the service covers. [Splunk IT Service Intelligence Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Build a three-row entity inventory with a canonical identifier and observed aliases.

## Auditing and reusing searches {#domain-7}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 7.1–7.2 · Auditing and reusing searches {#practice-7}

A data audit establishes whether required fields, timestamps and coverage support a proposed KPI. A base search can supply common measurements. Reuse a base search only when its population and time grain suit the derived KPIs. [Splunk IT Service Intelligence Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Combine 9 successes from 10 requests with 50 successes from 100 requests.

## Implementing a service {#domain-8}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 8.1 · Implementing a service {#practice-8}

A design becomes operational when entity membership, measurement definitions and ownership correspond to real data. Implement a small service first and compare its KPI results to independently counted sample inputs. [Splunk IT Service Intelligence Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Specify the service boundary and calculate a sample availability result with and without the unrelated source.

## Thresholds over time {#domain-9}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 9.1–9.2 · Thresholds over time {#practice-9}

A static threshold represents a fixed boundary. Adaptive thresholds respond to historical patterns. Time policies let expectations vary by schedule. Retain a contractual maximum even if a recurring peak is statistically normal. [Splunk IT Service Intelligence Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Compare daytime and overnight values against both the agreed service target and the historical baseline.

## Entity imports and modules {#domain-10}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 10.1–10.3 · Entity imports and modules {#practice-10}

An import maps source identifiers to entities. A module packages reusable knowledge that expects particular data and fields. Test a small import and compare the module’s assumed identifiers with those supplied by the site. [Splunk IT Service Intelligence Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Compare unique identifiers before import, after normalization and in KPI search results.

## Templates and dependencies {#domain-11}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 11.1–11.2 · Templates and dependencies {#practice-11}

Templates reuse common service definitions. Dependencies represent relationships between services whose behavior may affect each other. Standardize common KPIs while keeping regional ownership and unique dependencies explicit. [Splunk IT Service Intelligence Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Draw three services sharing one template and only two depending on a billing service.

## Interpreting anomalies {#domain-12}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 12.1–12.2 · Interpreting anomalies {#practice-12}

An unusual value is evidence of deviation from a comparison baseline. It may represent a genuine incident, planned activity or poor input quality. Check available history and data consistency before enabling detection for a KPI. [ITSI KPI anomaly detection 5.0](https://help.splunk.com/en/splunk-it-service-intelligence/splunk-it-service-intelligence/visualize-and-assess-service-health/5.0/kpi-alerting/apply-anomaly-detection-to-a-kpi-in-itsi)

**Try it** — Compare pre-release behavior with the first post-release interval and annotate any missing samples.

## Correlation and retention {#domain-13}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 13.1–13.3 · Correlation and retention {#practice-13}

A correlation search creates reviewable events from selected conditions. A multi-KPI condition combines signals and needs a clear timing rule. Specify how close in time elevated errors and latency must occur and how long their evidence should remain available. [Splunk IT Service Intelligence Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Compare outcomes for five-minute and one-hour windows using a synthetic event list.

## Aggregation policies {#domain-14}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 14.1–14.2 · Aggregation policies {#practice-14}

An aggregation policy decides which observations belong together. Automated grouping needs evaluation against known examples. Group related service events without combining separate customers or unrelated maintenance windows. [Splunk IT Service Intelligence Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Compare an explicit service-and-site grouping with the proposed smart grouping for four labeled examples.

## Service teams and scope {#domain-15}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 15.1–15.2 · Service teams and scope {#practice-15}

Access control combines user capabilities with the service scope appropriate to a team. Separate shared read access from service configuration ownership. [Splunk IT Service Intelligence Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

**Try it** — Create a matrix of viewer, regional editor and administrator permissions using fictional identities.

## Maintenance and recovery {#domain-16}

[Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

### 16.1–16.4 · Maintenance and recovery {#practice-16}

Backup, maintenance scheduling, module changes and diagnosis require separate evidence. A maintenance period can change how an operational signal is interpreted. Validate a recovery plan in an isolated copy and compare module versions before and after the change. [Splunk IT Service Intelligence Certified Admin (Legacy) legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf)

**Unconfirmed — validation needed.** The outline establishes scope only. Compare your prediction below with the matching release documentation or an isolated training instance.

For a custom module, inventory reusable searches and entity aliases, document dependencies and test import on an isolated compatible instance. Keep the module version and a known-good export so a failed update can be reversed.

**Try it** — Prepare a checklist for restored objects, maintenance windows, source freshness, custom module dependencies and an expected test signal.

## Hands-on lab

A checkout service depends on a payment service. In a ten-minute window, one of four hosts reports a response time of 2,000 ms and the others each report 100 ms. A proposed alert uses the unweighted mean and a threshold of 600 ms.

Calculate the mean, compare the maximum with the threshold and sketch a service dependency view. Decide how to handle a host whose next measurement is missing.

**Expected reasoning** — The mean of 575 ms hides the slow host. Use a per-entity check for isolated degradation and a separate service indicator for customer impact. Treat missing samples as an evidence gap and check data freshness before crediting recovery.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Knowledge checks

1. [Practice 1](#practice-1) — The server is online but customers cannot submit orders. What does the service model lack?
2. [Practice 2](#practice-2) — A copied tile displays the wrong region. What should be verified?
3. [Practice 3](#practice-3) — A recurring event has disappeared from one view. Has it been resolved?
4. [Practice 4](#practice-4) — Two charts appear to peak together but use different sampling intervals. What can be inferred?
5. [Practice 5](#practice-5) — A custom source is indexed but no service KPI appears. What could be missing?
6. [Practice 6](#practice-6) — The same host appears under short and fully qualified names. How should this affect the model?
7. [Practice 7](#practice-7) — Two sites show different overall rates after their percentages are averaged. Why?
8. [Practice 8](#practice-8) — A high-volume source outside the intended region changes reported availability. What should be corrected?
9. [Practice 9](#practice-9) — A nightly job generates daily warnings. Should the threshold simply be raised?
10. [Practice 10](#practice-10) — The module reports fewer hosts than the inventory. Where should investigation begin?
11. [Practice 11](#practice-11) — A template change affects more services than expected. What should have been inspected?
12. [Practice 12](#practice-12) — A new workload generates anomaly events immediately after a release. Does this establish a fault?
13. [Practice 13](#practice-13) — Two signals occur an hour apart but trigger a single incident. Why?
14. [Practice 14](#practice-14) — One large episode contains two independent faults. What is the corrective check?
15. [Practice 15](#practice-15) — A regional analyst can change a different team’s service. What should be inspected?
16. [Practice 16](#practice-16) — A service looks quiet after maintenance but new KPI data is absent. What should be checked?

## Answers and reasoning

1. Host availability omits the transaction outcome. Compare completion rate with dependency health to find what changed.
2. Inspect the underlying binding as well as the label. Changing display text alone may preserve the original data source.
3. A filter can hide relevant events. Inspect episode details and recorded disposition before concluding that work is complete.
4. Normalize intervals and time zones before comparing onset. A leading signal supports a hypothesis but does not prove causation.
5. Check each transformation and its permissions. Installation success says little about whether custom data matches service inputs.
6. Map verified aliases to a single entity. Keep similarly named hosts separate when their identifiers differ.
7. The combined result is 59 out of 110, about 53.6 percent. The unweighted mean of site rates is 70 percent and answers a different question.
8. Correct membership or search scope before tuning severity thresholds. Recalculate the expected value using the approved population.
9. Separate planned activity from actual service impact. Adjust a time policy only if the service commitment allows it.
10. Check for missing aliases, duplicate names and filters before attributing the difference to capacity.
11. Enumerate linked services before changing the template. A shared definition and a runtime dependency are different relationships.
12. Check changed demand, missing measurements and customer impact. Reassess the baseline after confirming the new behavior is legitimate.
13. The longer window may combine unrelated symptoms. Choose an interval that reflects the operational question and preserve the underlying records for review.
14. Count both incorrect merges and missed matches. A smaller queue alone does not demonstrate useful grouping.
15. Check effective roles and team membership. Test permitted and prohibited actions for each service before accepting the configuration.
16. Confirm collection, search scheduling and service membership independently. Verify an expected measurement before declaring recovery.

## Readiness checklist

- [ ] [Service health as a model](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Designing glass tables](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Notables and episodes](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Deep-dive timelines](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Deployment and input readiness](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Requirements and entities](#domain-6) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Auditing and reusing searches](#domain-7) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Implementing a service](#domain-8) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Thresholds over time](#domain-9) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Entity imports and modules](#domain-10) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Templates and dependencies](#domain-11) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Interpreting anomalies](#domain-12) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Correlation and retention](#domain-13) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Aggregation policies](#domain-14) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Service teams and scope](#domain-15) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [Maintenance and recovery](#domain-16) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| Service | A monitored business or technical capability. |
| Entity | A specific component identified by one or more aliases. |
| KPI | A measured value used to assess a service. |
| Glass table | A visual layout connecting indicators to their operational context. |
| Episode | A collection of related notable events investigated together. |
| Maintenance window | A planned period during which expected service changes need separate treatment. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Legacy exam blueprint](https://www.splunk.com/en_us/pdfs/training/splunk-test-blueprint-itsi-admin.pdf) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [Create a single service in ITSI](https://help.splunk.com/en/splunk-it-service-intelligence/splunk-it-service-intelligence/visualize-and-assess-service-health/5.0/create-services/create-a-single-service-in-itsi) | Public Splunk Help. Product access and suitable permissions required for hands-on work. Plan the owning team, write and read permissions, entity rules and KPI sources. Compare starting from scratch with reusing an existing configuration. ITSI 5.0. Confirm role and module availability in the target environment. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Creating key performance indicators in ITSI](https://help.splunk.com/en/splunk-it-service-intelligence/splunk-it-service-intelligence/visualize-and-assess-service-health/4.21/create-kpis/overview-of-creating-kpis-in-itsi) | Public Splunk Help. Product access and suitable permissions required for hands-on work. Choose a source search, entity split, aggregation interval and unit for response time. Allow for indexing delay before comparing the result with severity thresholds. ITSI 4.21. Verify scheduling, time zone and threshold options for the installed release. | About 25–45 minutes for selected reading and a paper exercise (library estimate) |
| [Investigate business service degradation](https://help.splunk.com/en/splunk-it-service-intelligence/splunk-it-service-intelligence/visualize-and-assess-service-health/4.19/create-services/monitor-business-service-degradation-and-identify-the-root-cause) | Public Splunk Help. Product access and suitable permissions required for hands-on work. Compare two KPI importance settings and predict how they affect service health. Use the Service Analyzer example to trace a change to an individual entity through a deep dive. ITSI 4.19 walkthrough. A coincident spike alone cannot prove causation. | About 30–45 minutes for selected reading and a paper exercise (library estimate) |
