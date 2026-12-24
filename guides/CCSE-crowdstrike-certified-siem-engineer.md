---
exam_code: CCSE
vendor_id: crowdstrike
official_blueprint: https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccse-certification-exam-guide.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# CrowdStrike Certified SIEM Engineer Study Guide

> **Independent AI-assisted resource.** CrowdStrike’s individual exam guide is authoritative. This limited guide records the dated issuer guide’s current objective headings and ranges below. It does not provide full technical depth for every objective or guarantee tenant access; no objective weights are published.

**Scope and version.** The February 2026 issuer guide’s five headings and objective-number ranges are recorded below. **VERIFY CURRENT** the linked guide version, Pearson delivery, voucher, age/experience terms and three-year validity before booking. The program FAQ says training is not a mandatory prerequisite; role-specific experience advice can vary.

## Exam essentials

The [current program page](https://www.crowdstrike.com/en-us/crowdstrike-university/crowdstrike-falcon-certification-program/) and [CrowdStrike University FAQ](https://www.crowdstrike.com/en-us/crowdstrike-university/faq/) describe the 60-question, 90-minute proctored exam format, Pearson OnVUE or test-center scheduling, and three-year credential validity. Verify the individual guide for code-specific experience advice and the current appointment terms. **VERIFY CURRENT** these details before purchase.

> **About related items:** These broader security and platform concepts explain role context; they do not add exam objectives.

## Objective map — February 2026 issuer guide

| Published objective | Coverage in this limited guide |
|---|---|
| User Management (1.1–1.2) | Roles/permissions and custom roles; verify current tenant controls before changes. |
| Data Ingestion (2.1–2.8) | Data/source types, connectors, collector sizing/deployment, fleet management and ingestion troubleshooting. |
| Parsing (3.1–3.9) | CPS normalization, log formats, tests, parser cloning/customization, AI-generated parsers and error monitoring. |
| Content Creation (4.1–4.8) | Lookups, dashboards, CQL query design/optimization, correlation rules and detection-type distinctions. |
| Automation and Integration (5.1–5.3) | Fusion workflows, API tokens and FalconPy integration, subject to current permissions and product docs. |

These are the current issuer headings and numbered ranges from the February 2026 PDF. CrowdStrike publishes no domain weights in that guide. Parser behavior, connector support, collector sizing and permissions are version- and tenant-dependent.

## Study decisions

### User management and access

**Topic model.** Access design starts with named owners and least privilege. Separate people, service accounts and automation identities; grant only the actions required for a defined integration. Record secret ownership, rotation, scope and audit signals. Role names and permissions differ by tenant, product release and purchased modules.

**Evidence:** The [issuer guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccse-certification-exam-guide.pdf) is the exam scope source. **VERIFY CURRENT** tenant roles, modules and permissions.


### Ingestion and connectors

**Topic model.** For a new source, record owner, event schema, transport, expected volume, credentials, retention, supported region and health checks. Treat connector availability and limits as source-specific. Validate with synthetic events and a controlled test before sending production telemetry; never embed real keys in study notes or sample files.

**Evidence:** The official [Next-Gen SIEM overview](https://developer.crowdstrike.com/ngsiem/overview/) gives public engineering context; source availability and ingestion limits need current tenant and source-specific verification.


### Parsing and normalization

**Topic model.** Parsing and normalization are separate from source truth. Compare raw and parsed records, preserve fields that cannot be mapped confidently, and document schema/version. CrowdStrike Parsing Standard (CPS) pages are versioned; verify the version used by the target tenant. A normalized field can help cross-source searches but may hide important source-specific nuance if mapping is careless.

**Evidence:** Use the versioned [CrowdStrike Parsing Standard](https://developer.crowdstrike.com/docs/ng-siem/cps-standard/) and [CPS version list](https://developer.crowdstrike.com/ngsiem/cps/versions/) as public references. **VERIFY CURRENT** which version the tenant supports.


### Content, automation and integration

**Topic model.** Content and automation require tests for expected matches, benign matches, missing data and failure. A rule that detects is not automatically safe to remediate. Review trigger scope, identity permissions, retries, rate or volume limits, audit events and a rollback path; keep response actions disabled until an authorized owner approves.

**Evidence:** The [issuer guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccse-certification-exam-guide.pdf) is the scope authority; these are safe engineering checks, not instructions for a particular tenant workflow.

## Worked synthetic scenario

Use only this fictional payload: `{"event_type":"login","user":"demo","status":"blocked"}`. Preserve the raw record, map values only to documented equivalents, and leave ambiguous fields unmapped. Test a malformed event and name the health signal that would expose the failure. Do not change source meaning to force a normalized match.

## Independent practice

Use fictional records only. No live tenant, customer data, endpoint action or cloud resource is needed.

1. Map a fictional JSON event to a documented field schema; keep unmapped fields and explain each transformation.
2. Design a source onboarding plan with synthetic event checks, health alerts, retention assumptions and owner sign-off.
3. Review an automation proposal and identify the permissions, failure modes and reversible test needed before production use.
4. Draft a handoff note that separates observed evidence, inference, uncertainty, owner and next authorized check.

## Key terms and phrases

| Term | Meaning | See the study section |
|---|---|---|
| Telemetry | Events and measurements produced by sensors or integrated data sources. | [User management and access](#user-management-and-access) |
| Event | A recorded observation with fields such as time, source and entity. | [User management and access](#user-management-and-access) |
| Detection | A product-generated signal that needs analysis; not proof of intent. | [User management and access](#user-management-and-access) |
| Alert | A notification or queue item surfaced for analyst attention. | [User management and access](#user-management-and-access) |
| Host | A computing system represented in a security workflow. | [User management and access](#user-management-and-access) |
| Endpoint | A device or workload that may produce security telemetry. | [User management and access](#user-management-and-access) |
| Sensor | A component that collects or reports endpoint data. | [User management and access](#user-management-and-access) |
| Process | A running program instance with attributes and relationships. | [User management and access](#user-management-and-access) |
| Process lineage | Parent/child process relationships used to understand execution. | [User management and access](#user-management-and-access) |
| Identity | A human or workload principal and its associated attributes. | [Ingestion and connectors](#ingestion-and-connectors) |
| Indicator | A value or behavior used to recognize or investigate activity. | [Ingestion and connectors](#ingestion-and-connectors) |
| IOC | Indicator of compromise; requires context and validation. | [Ingestion and connectors](#ingestion-and-connectors) |
| Hypothesis | A testable explanation that guides evidence collection. | [Ingestion and connectors](#ingestion-and-connectors) |
| Evidence | Observed records supporting or weakening a conclusion. | [Ingestion and connectors](#ingestion-and-connectors) |
| Timestamp | A time value whose zone and source must be known. | [Ingestion and connectors](#ingestion-and-connectors) |
| Scope | The entities, data and period included in a review. | [Ingestion and connectors](#ingestion-and-connectors) |
| Triage | Initial prioritization and evidence review. | [Ingestion and connectors](#ingestion-and-connectors) |
| Investigation | A structured process for testing explanations against records. | [Ingestion and connectors](#ingestion-and-connectors) |
| False positive | Benign activity incorrectly treated as suspicious or malicious. | [Parsing and normalization](#parsing-and-normalization) |
| False negative | Relevant activity not surfaced by a detection or search. | [Parsing and normalization](#parsing-and-normalization) |
| Confidence | How strongly the available evidence supports a finding. | [Parsing and normalization](#parsing-and-normalization) |
| ATT&CK tactic | A behavioral objective category in MITRE ATT&CK. | [Parsing and normalization](#parsing-and-normalization) |
| ATT&CK technique | A behavior description in MITRE ATT&CK; not actor attribution. | [Parsing and normalization](#parsing-and-normalization) |
| Escalation | Routing a case to an authorized owner for further action. | [Parsing and normalization](#parsing-and-normalization) |
| Audit trail | Recorded evidence of review, ownership and actions. | [Parsing and normalization](#parsing-and-normalization) |
| Connector | Integration component that moves source data or actions. | [Parsing and normalization](#parsing-and-normalization) |
| Collector | Component or service that receives or forwards events. | [Parsing and normalization](#parsing-and-normalization) |
| Event payload | Structured content sent by a source. | [Content, automation and integration](#content-automation-and-integration) |
| HEC | HTTP Event Collector; verify current platform support and configuration. | [Content, automation and integration](#content-automation-and-integration) |
| CPS version | Version of the CrowdStrike Parsing Standard used for field mapping. | [Content, automation and integration](#content-automation-and-integration) |
| Parser template | Starting mapping logic for a source format. | [Content, automation and integration](#content-automation-and-integration) |
| Field mapping | Assignment from a raw field to a normalized field. | [Content, automation and integration](#content-automation-and-integration) |
| Data quality | Completeness and consistency of parsed events. | [Content, automation and integration](#content-automation-and-integration) |
| Ingest health | Signals that show whether source data is arriving as expected. | [Content, automation and integration](#content-automation-and-integration) |
| Automation | Workflow that performs steps; action scope must be authorized. | [Content, automation and integration](#content-automation-and-integration) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. The exam guide is the scope source; the supplements do not fill an unavailable objective map.

| Resource | Access | Estimated time |
|---|---|---|
| [Official CCSE exam guide](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/ccse-certification-exam-guide.pdf) — CrowdStrike issuer PDF (February 2026) | Public. Current objective headings/ranges are recorded above; no weights are published. | About 30–60 minutes for a first pass (planning estimate; no publisher duration exposed). |
| [Falcon Certification Program](https://www.crowdstrike.com/en-us/crowdstrike-university/crowdstrike-falcon-certification-program/) and [FAQ](https://www.crowdstrike.com/en-us/crowdstrike-university/faq/) — CrowdStrike pages checked December 22, 2026 | Public. Credential status, registration and training terms; no technical how-to. | About 10–15 minutes (planning estimate). |
| [Falcon Next-Gen SIEM developer overview](https://developer.crowdstrike.com/ngsiem/overview/) | public technical concepts; tenant permissions and plans vary. | About 15–30 minutes for selected sections (estimate; no publisher duration exposed). |
| [CrowdStrike Parsing Standard](https://developer.crowdstrike.com/docs/ng-siem/cps-standard/) | public versioned parser reference; verify target version. | About 15–30 minutes for selected sections (estimate; no publisher duration exposed). |
| [CPS version reference](https://developer.crowdstrike.com/ngsiem/cps/versions/) | version list; not exam scope. | About 15–30 minutes for selected sections (estimate; no publisher duration exposed). |

| [SIEM 200 — Administering and Optimizing Falcon Next-Gen SIEM](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) | CrowdStrike University access; instructor-led enrollment requires eligible training credits or subscription. | 1 day / 8 hours (publisher estimate) | Role-based access, connectors, collectors, parser management and troubleshooting. |
| [SIEM 210 — Onboarding and Managing Data Sources in Falcon Next-Gen SIEM](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) | CrowdStrike University access; instructor-led enrollment requires eligible training credits or subscription. | 1 day / 8 hours (publisher estimate) | Data onboarding, connectors, CPS parsing and monitoring. |
| [SIEM 220 — Building Detection Rules and Dashboards in Falcon Next-Gen SIEM](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) | CrowdStrike University access; instructor-led enrollment requires eligible training credits or subscription. | 1 day / 8 hours (publisher estimate) | Correlation rules and dashboards; pair with the current exam map. |
| [CQL 201 — Designing and Optimizing CQL Queries](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) | CrowdStrike University access; check current prerequisites and availability. | 1 day / 8 hours (publisher estimate) | Optional query optimization depth; not the full CCSE route. |

The September 2026 [CrowdStrike University Training Catalog](https://www.crowdstrike.com/content/dam/crowdstrike/marketing/en-us/documents/pdfs/crowdstrike-university/CSU-Training-Catalog.pdf) lists these course hours. **VERIFY CURRENT** account entitlement, training-credit terms and schedule; the courses supplement the exam guide and do not establish complete technical coverage.
## Review state

This guide is **review-required**. It does not include exam questions or claim complete technical coverage. The February 2026 PDF headings and objective-number ranges were extracted, but each objective has not received full technical treatment and claim-by-claim validation. No Falcon tenant or lab was accessed. CrowdStrike and Pearson remain authoritative for credential terms; current tenant documentation is authoritative for product behavior.

