---
exam_code: JN0-750
vendor_id: juniper
official_blueprint: https://networking-training.hpe.com/content/user_activity_info.aspx?id=14361
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# JN0-750 Juniper Networks Mist AI, Professional (JNCIP-MistAI) Study Guide

> **Independent AI-assisted resource — limited guide, review required.** HPE Juniper Networking's [current exam page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14361) is authoritative for this credential's code, prerequisite and published objectives. Its registration link does not establish a seat in a candidate's region. This maps the public objective table and gives a study framework; it does not claim complete technical depth or tested product behavior.

**Exam contract:** Current issuer code **JN0-750**. Prerequisite: **JNCIS-MistAI-Wireless or JNCIS-MistAI-Wired**. HPE lists Pearson VUE delivery, 90 minutes and 65 multiple-choice questions on the current activity page. The page does not publish a synchronized cloud/product software baseline. Recheck exact terms and appointment availability before scheduling.

> **About related items:** The Mist AI track has neighboring wireless, wired and professional credentials. Use only the prerequisite above; related tracks do not extend this exam's published scope.

## Objective map

| Official objective domain | Public objective outline |
|---|---|
| Juniper Mist Distributed Enterprise Networks Solutions | Describe the concepts or functionalities of Juniper Mist distributed enterprise networks: Wired Assurance Wireless Assurance Access Assurance Routing Assurance Marvis VNA for Data Center (Apstra) WAN Edge and SD-WAN |
| Juniper Mist Automation Strategies | Describe the concepts or functionalities for using Python with Juniper Mist: Libraries Tools Supported data structures (JSON, YAML, Jinja2) Describe the concepts or functionalities of using REST APIs with Juniper Mist: Tools Integration API endpoints Call structure requirements Describe the concepts or functionalities of Juniper Mist Webhooks: Available features Use cases Demonstrate knowledge of deploying automation strategies with Juniper Mist: Using Python Using REST APIs Using Webhooks |
| Juniper Mist Security Solutions | Describe the concepts or functionalities of using security with Juniper Mist: Access Assurance 802.1X RADIUS WAN edge SSR security features Wireless security features Juniper Mist policies (WxLAN, Application, Access Assurance) Alerts Demonstrate knowledge of configuring or monitoring Juniper Mist security solutions. |
| Automating Day 1 Operations | Describe the components of automating Day 1 operations: Order of operation considerations Juniper Mist configuration objects (for example, device profiles, templates, WLANs, policies) Demonstrate knowledge of creating or deploying automation of Day 1 operations. |
| Automating Day 2 Operations | Describe the concepts or functionalities of automating Day 2 operations: Tools Insights Evaluating SLEs Analyzing data and statistics Demonstrate knowledge of creating or deploying automation of Day 2 operations. |

## Distributed enterprise services and boundaries

The Professional objectives span Wired Assurance, Wireless Assurance, Access Assurance, Routing Assurance, Marvis VNA for Apstra data centers, and WAN Edge/SD-WAN. The [Marvis VNA overview](https://www.juniper.net/documentation/us/en/software/mist/mist-aiops/topics/concept/marvis-vna.html) describes Actions, Minis, the conversational assistant and client visibility; the features and data available still depend on service and subscription scope. Think of these as cooperating service domains with separate devices, telemetry, entitlement and failure boundaries. A client symptom can cross several domains: wireless association may succeed, the wired switch may be healthy, and the WAN edge may still degrade the application path. The [WAN Assurance overview](https://www.juniper.net/documentation/us/en/software/mist/mist-wan/topics/concept/mist-wan-overview.html) describes SRX, Session Smart Router and cloud edge options; it does not mean all have identical telemetry or workflows.

**Decision example:** For a user whose Wi-Fi connection works but whose cloud application is slow, scope the path from client/AP through switch and WAN edge. Compare the wireless, wired and WAN SLEs and identify where the client’s experience first diverges. Do not attribute a WAN symptom to Marvis or to the AP solely because it is visible in the same portal.

**Failure mode:** A shared dashboard can make different products look like one homogeneous service. Device support, cloud region, license, telemetry, security controls and operational owner can differ by domain.

**Safe check:** Draw the client-to-application path, then label the device, subscription and evidence source at every boundary. In a read-only tenant, compare one client-minute or test flow across available service views; no cross-domain telemetry was inspected for this guide.

## Automation strategy: Python, REST APIs and webhooks

Mist APIs use HTTP methods and JSON payloads. The current [REST overview](https://www.juniper.net/documentation/us/en/software/mist/automation-integration/topics/concept/restful-api-overview.html) maps common CRUD ideas to POST/GET/PUT/DELETE and describes API call parts: regional host, version, scope, scope ID, object and object ID. Read that structure before composing an automation task. The page also warns that PUT can replace nested structures, so a seemingly small update can have wider effects than expected.

Mist API endpoints vary by region. Determine the host from the organization’s portal and use the matching endpoint from the [regional endpoint table](https://www.juniper.net/documentation/us/en/software/mist/automation-integration/topics/topic-map/api-endpoint-url-global-regions.html); a hard-coded Global 01 host can fail or target the wrong environment for another tenant. The [Mist API Reference usage guide](https://www.juniper.net/documentation/us/en/software/mist/automation-integration/topics/task/use-mist-api-reference.html) describes authentication and region selection. It requires credentials for live calls; this guide did not use a token or make an API request.

Webhooks are event push; APIs are request/response or polling. The [webhook overview](https://www.juniper.net/documentation/us/en/software/mist/automation-integration/topics/concept/mist-webhooks-overview.html) says webhook coverage is limited to alerts, key events or location, while API calls can retrieve data and change configuration. Use an API for an explicit read/update workflow and a webhook for supported event notification, then add reconciliation if missed or delayed events matter. Verify current event catalog and delivery status.

**Decision example:** A Day 2 report that runs hourly may use a scoped GET and pagination; an urgent supported alarm may arrive by webhook. Store the event identifier and timestamp, then fetch authoritative current object state before taking action. Treat the event as a trigger, not complete state.

**Failure mode:** Treating a webhook as a complete event stream can miss unsupported event classes. Treating a webhook payload as current object state can also use stale or partial data. A wrong regional API host, over-privileged token, or stale endpoint can fail or expose the wrong scope.

**Safe check:** Start with read-only requests in an approved lab tenant, verify region and least-privilege permissions, record request/response schema, and test retries/idempotency. Do not put secrets in a guide, commit a token, or run a POST/PUT/DELETE without an approved change and rollback plan.

## Security solutions and policy decisions

Access Assurance authenticates users or devices and applies policy decisions. The current [authentication-methods guide](https://www.juniper.net/documentation/us/en/software/mist/mist-access/topics/topic-map/access-assurance-authentication-methods.html) distinguishes 802.1X EAP methods from non-802.1X options such as MAB and MPSK. In 802.1X, a supplicant presents identity, a switch/AP acts as authenticator, and an authentication service evaluates credentials/certificates and returns a result. The current [authentication policy guide](https://www.juniper.net/documentation/us/en/software/mist/mist-access/topics/topic-map/access-assurance-auth-policy.html) describes matching conditions and allow/deny actions that can assign network attributes such as VLAN or role.

Other security objectives refer to WAN-edge and wireless security, WxLAN/application/access policies and alerts. Keep the control layers distinct: identity determines who or what is asking; policy conditions select a rule; the resulting action constrains access; WLAN/WAN/firewall mechanisms enforce traffic behavior. Confirm the exact supported integration, license, RADIUS/IdP and device roles for the target environment.

**Decision example:** For a BYOD device, select an approved method and policy that authenticates the user/device and returns a restricted role/VLAN. For an employee laptop, compare certificate-based 802.1X and identity-provider conditions. A RADIUS Access-Accept alone does not prove that the intended access policy was assigned or enforced.

**Failure mode:** A broad match rule, default role or fallback VLAN can grant more access than intended. Another common error is diagnosing “authentication succeeded” while the returned VLAN/role, WLAN policy or WAN security rule blocks the application.

**Safe check:** In a test environment, evaluate representative allow and deny cases, inspect authentication response, assigned labels/attributes, effective VLAN/role and downstream rule. Verify logs and alerts without using production identities. No policy was executed or tenant was accessed here.

## Automating Day 1 operations

Day 1 automation turns approved design intent into repeatable objects and configuration. A safe workflow separates desired state, target scope and execution: validate the organization/site/device identity; render or inspect the proposed payload; check required fields and privilege; apply in a small canary scope; then compare effective configuration and service evidence. Python can orchestrate calls; JSON carries object data, YAML may express human-edited input, and Jinja2 can render templates. These tools do not validate that a generated configuration is correct for a particular model or cloud release.

**Decision example:** Before a site rollout, compare the rendered object for two sites where one variable differs. If the payload unintentionally includes another site's policy or overwrites an array, stop and reduce scope. The API overview specifically warns that update semantics can replace structured values ([REST overview](https://www.juniper.net/documentation/us/en/software/mist/automation-integration/topics/concept/restful-api-overview.html)).

**Failure mode:** A syntactically valid JSON payload can still target the wrong organization, site, device or field. A successful HTTP response confirms acceptance at the API layer, not successful client service or safe policy behavior.

**Safe check:** In an authorized lab, compare desired and observed state after one non-production change. Include a dry-run or diff, timeout/retry behavior, audit record, rollback method and an independent service check. Do not claim these steps were executed.

## Automating Day 2 operations and analysis

Day 2 work uses operational evidence to detect, explain and safely respond to change. Join SLE trends, client/device events, Marvis Actions, API reads and supported webhooks by scope and time. Marvis Query Language can structure searches for event/device evidence; it does not automatically prove causality. A symptom that correlates with a change is a lead to test, not proof that the change caused it.

**Decision example:** When an access-policy alert follows a deployment, compare its time and affected scope with authentication responses, assigned role/VLAN, wired/wireless SLE changes and the application path. If impact spans multiple sites, check shared policy or identity dependencies before rolling back a site-local port template.

**Failure mode:** Aggregating unrelated events or stale snapshots can create a false root cause. Webhook delay, event coverage, pagination, timezone mismatch and missing tenant permissions can all produce an incomplete view.

**Safe check:** In a read-only lab, collect one event and one current object read, record timestamps and correlation identifiers, then verify whether they refer to the same tenant/site/device and configuration revision. Only execute remediation through a documented and approved change process.

## Original planning exercise

An enterprise team plans Day 1 deployment and Day 2 operations across wired, wireless, access, routing assurance and WAN Edge, then proposes Python automation and event-driven webhooks. Draw trust boundaries, identify API/authentication and entitlement checks, distinguish push events from polling, and list evidence needed before automating a change.

**Answer check:** Tie each proposed check to a published domain, state dependencies and uncertainty, and name a safe escalation or stop condition. Do not claim a lab result or reproduce a live exam item.

## Known evidence gaps

The current HPE activity page was directly fetched and its objective table captured. HPE October 2026 pathway lists the Professional credential and either specialist prerequisite. API endpoints, payloads, permissions, rate limits, webhook events, cloud subscriptions and integrations are volatile; use the current endpoint reference and do not call examples tested. Advanced Campus Fabric course is marked In Planning and is not treated as available. The official Automating Juniper Mist AI Enterprise course outline lists five days; the outline does not confirm a current enrollment route or price. No API or Mist tenant was used.

## Key terms and phrases

| Term | Study use |
|---|---|
| [Mist service boundary](#distributed-enterprise-services-and-boundaries) | Boundary among cloud service, device, telemetry, entitlement and failure scope. |
| [Wired Assurance](#distributed-enterprise-services-and-boundaries) | Cloud-managed campus switch onboarding, configuration and operations. |
| [Wireless Assurance](#distributed-enterprise-services-and-boundaries) | WLAN configuration and client-experience operations. |
| [Access Assurance](#security-solutions-and-policy-decisions) | Identity and access policy service for users/devices. |
| [Routing Assurance](#distributed-enterprise-services-and-boundaries) | Routing observability and operations named in the objective map. |
| [Marvis VNA](#distributed-enterprise-services-and-boundaries) | Marvis virtual network assistant; interpret it within its product/data sources. |
| [WAN Edge](#distributed-enterprise-services-and-boundaries) | Boundary device/service for enterprise traffic leaving a site. |
| [SD-WAN](#distributed-enterprise-services-and-boundaries) | Software-defined WAN path and policy management. |
| [Day 1](#automating-day-1-operations) | Repeatable deployment/configuration work. |
| [Day 2](#automating-day-2-operations-and-analysis) | Ongoing monitoring, troubleshooting and controlled response. |
| [Python](#automation-strategy-python-rest-apis-and-webhooks) | General-purpose language used to orchestrate automation. |
| [JSON](#automation-strategy-python-rest-apis-and-webhooks) | Structured data format used in Mist API payloads. |
| [YAML](#automation-strategy-python-rest-apis-and-webhooks) | Human-readable structured input often used with automation. |
| [Jinja2](#automation-strategy-python-rest-apis-and-webhooks) | Template engine that can render configuration/data from variables. |
| [REST](#automation-strategy-python-rest-apis-and-webhooks) | Stateless request/response architecture used by Mist APIs. |
| [HTTP method](#automation-strategy-python-rest-apis-and-webhooks) | Operation indicator such as GET or PUT in an API call. |
| [GET](#automation-strategy-python-rest-apis-and-webhooks) | Read/list request; check scope and pagination. |
| [POST](#automation-strategy-python-rest-apis-and-webhooks) | Create operation in the documented CRUD mapping. |
| [PUT](#automation-strategy-python-rest-apis-and-webhooks) | Update operation; structured values may be replaced. |
| [DELETE](#automation-strategy-python-rest-apis-and-webhooks) | Remove operation; require explicit approval and rollback consideration. |
| [API endpoint](#automation-strategy-python-rest-apis-and-webhooks) | Region-specific host plus function path. |
| [Scope ID](#automation-strategy-python-rest-apis-and-webhooks) | Organization/site or other identifier that bounds an API operation. |
| [API token](#automation-strategy-python-rest-apis-and-webhooks) | Credential used for API access; secure it as a secret. |
| [Least privilege](#automation-strategy-python-rest-apis-and-webhooks) | Grant only the permissions needed for the automation task. |
| [Webhook](#automation-strategy-python-rest-apis-and-webhooks) | Supported event pushed to a configured destination. |
| [Polling](#automation-strategy-python-rest-apis-and-webhooks) | Client repeatedly requests state/event data through an API. |
| [Idempotency](#automating-day-1-operations) | Repeating a safe operation does not create unintended duplicate effects. |
| [Supplicant](#security-solutions-and-policy-decisions) | User/device component requesting network authentication. |
| [Authenticator](#security-solutions-and-policy-decisions) | AP/switch component mediating network access authentication. |
| [RADIUS](#security-solutions-and-policy-decisions) | Authentication/authorization protocol/service used in network access. |
| [802.1X](#security-solutions-and-policy-decisions) | Port-based network access control framework. |
| [EAP-TLS](#security-solutions-and-policy-decisions) | 802.1X method using certificate-based TLS authentication. |
| [MAB](#security-solutions-and-policy-decisions) | MAC Authentication Bypass; non-802.1X device authentication method. |
| [MPSK](#security-solutions-and-policy-decisions) | Multi Pre-Shared Key access method for WLAN clients. |
| [WxLAN](#security-solutions-and-policy-decisions) | Wireless policy framework named in the objectives. |
| [Role/VLAN assignment](#security-solutions-and-policy-decisions) | Network attributes returned or applied after a policy decision. |
| [Authentication policy](#security-solutions-and-policy-decisions) | Conditions and actions that determine access and attributes. |
| [SLE](#automating-day-2-operations-and-analysis) | Service Level Expectation, interpreted with its scope/window/classifier. |
| [Event correlation](#automating-day-2-operations-and-analysis) | Relating observations by tenant, resource, timestamp and context. |
| [Change canary](#automating-day-1-operations) | Small initial rollout scope used to observe a proposed change. |

## Readiness checklist

- [ ] Explain each published domain and connect its terms to a current issuer or product source.
- [ ] Identify the correct prerequisite, exam code, format and registration route from the exact page.
- [ ] Record platform, release, cloud region, subscription and permissions assumptions for volatile workflows.
- [ ] Separate documentation-backed expectations from behavior that still needs an authorized tenant or lab.
- [ ] Recheck objective and resource freshness before scheduling.

## Places to learn

This is not a complete list of learning resources; these bounded starting points do not guarantee complete exam coverage. HPE's October 2026 curriculum lists the associated course path; course access, price and scheduling may change.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14361) | Public issuer page with code, prerequisite, logistics and detailed objective table. Annotate each domain and mark volatile terms to recheck. | About 20–40 minutes to annotate the objective map (library estimate). |
| [Juniper Mist APIs overview](https://www.juniper.net/documentation/us/en/software/mist/api/http/guides/overview/mist-apis/) | API architecture and REST/JSON overview; read specific endpoint docs before automation. | About 30–60 minutes to locate and annotate one relevant passage (library estimate). |
| [Juniper Mist API reference](https://www.juniper.net/documentation/us/en/software/mist/automation-integration/topics/task/use-mist-api-reference.html) | Guidance for region/authenticated reference use; it is not evidence that calls were executed. | About 30–60 minutes to locate and annotate one relevant passage (library estimate). |
| [Juniper Mist webhooks overview](https://www.juniper.net/documentation/us/en/software/mist/automation-integration/topics/concept/mist-webhooks-overview.html) | Push versus pull and the current documented event coverage boundary. | About 30–60 minutes to locate and annotate one relevant passage (library estimate). |
| [Automating Juniper Mist AI Enterprise course description](https://learningportal.juniper.net/juniper/resources/documents/course_descriptions/datasheets/Automating%20Juniper%20Mist%20AI%20Enterprise%20%28AJMA%29.pdf) | Five-day course outline for Mist APIs, Python/JupyterLab, JSON/YAML/Jinja2 and webhooks; enrollment/price not established by the outline. | About 30–60 minutes to locate and annotate one relevant passage (library estimate). |
| [HPE Juniper Networking Certification Curriculum (October 2026)](https://learningportal.juniper.net/juniper/resources/documents/learning-paths/certification-paths-by-credential.pdf) | Professional pathway and course map; Advanced Campus Fabric is marked In Planning. | About 30–60 minutes to locate and annotate one relevant passage (library estimate). |
| [RESTful API overview](https://www.juniper.net/documentation/us/en/software/mist/automation-integration/topics/concept/restful-api-overview.html) | Request structure, CRUD methods, payload semantics and API limit/authentication notes. | About 25–40 minutes to inspect one read-only endpoint structure. |
| [API endpoints by region](https://www.juniper.net/documentation/us/en/software/mist/automation-integration/topics/topic-map/api-endpoint-url-global-regions.html) | Match the API host to the tenant’s region. | About 10 minutes to identify the right host and verify it against current portal/docs. |
| [Use the Mist API Reference](https://www.juniper.net/documentation/us/en/software/mist/automation-integration/topics/task/use-mist-api-reference.html) | Authenticated call workflow and region selection; sample responses can be read without authentication. | About 15–25 minutes to review; do not use live credentials in a shared environment. |
| [Webhooks overview](https://www.juniper.net/documentation/us/en/software/mist/automation-integration/topics/concept/mist-webhooks-overview.html) | Push versus API polling and documented webhook coverage limits. | About 15–25 minutes to diagram event-to-reconciliation flow. |
| [Access Assurance authentication methods](https://www.juniper.net/documentation/us/en/software/mist/mist-access/topics/topic-map/access-assurance-authentication-methods.html) | Compares 802.1X and non-802.1X choices including EAP-TLS, MAB and MPSK. | About 20–30 minutes to compare the listed method families. |
| [Access Assurance authentication policy](https://www.juniper.net/documentation/us/en/software/mist/mist-access/topics/topic-map/access-assurance-auth-policy.html) | Conditions, labels, allow/deny actions and assigned attributes. | About 20–30 minutes to map one test identity to an outcome. |
| [Mist WAN Assurance overview](https://www.juniper.net/documentation/us/en/software/mist/mist-wan/topics/concept/mist-wan-overview.html) | WAN Edge boundary and supported service/device options. | About 20–30 minutes to map the site-to-WAN path. |
| [Marvis Query Language](https://www.juniper.net/documentation/us/en/software/mist/mist-aiops/topics/concept/marvis-query-language-overview.html) | Query structure for scoping events and affected resources. | About 20–30 minutes to review query structure; tenant use needs access. |

**Recommended course named by the issuer:** Automating Juniper Mist AI Enterprise; Advanced Campus Fabric with Juniper Mist AI is marked In Planning. Confirm the live listing, prerequisites and access terms before enrolling.
