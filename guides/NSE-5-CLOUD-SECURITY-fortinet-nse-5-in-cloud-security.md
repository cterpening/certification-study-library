---
exam_code: NSE-5-CLOUD-SECURITY
vendor_id: fortinet
official_blueprint: https://training.fortinet.com/local/staticpage/view.php?page=nse_5_cloud_security
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: source-validated
last_verified: 2026-10-28
upcoming_change_status: scheduled
upcoming_change_checked: 2026-10-28
---

# Fortinet NSE 5 in Cloud Security Study Guide

> **Independent AI-assisted resource — SOURCES + CURRENT PATH REQUIREMENTS CHECKED; HUMAN REVIEW PENDING.** Fortinet's live track page, FortiWeb 8.0 and FortiAppSec Cloud 26 exam pages, course library, release notices, and public product documentation were rechecked October 28, 2026. The [track page](https://training.fortinet.com/local/staticpage/view.php?page=nse_5_cloud_security) and chosen exam page are authoritative.

**Current baseline:** This is a certification track, not one exam. Hold active NSE 4 FortiOS and pass **one** eligible proctored NSE 5 Cloud Security exam within two years. FortiWeb 8.0 Administrator and FortiAppSec Cloud 26 Administrator are currently available routes.<br>
**Route contracts:** FortiWeb 8.0: 35–40 questions, 75 minutes, English/Japanese, deployment/configuration 25–35%, web application and API security including botnet mitigation 30–40%, delivery and additional configuration 10–20%, compliance and troubleshooting 15–25%. FortiAppSec Cloud 26 (product baseline 26.2): 30–40 questions, 65 minutes, English, with Platform architecture/deployment 10–20%, Web application/API protection 30–40%, Bot protection/traffic management 30–40%, Monitoring/analytics 10–20%.<br>
**Credential contract:** The credential is active for two years from completion of the latest requirement. NSE 4 must be active; verify retake, renewal, and exam-reuse rules on the live page before booking.<br>
**Upcoming change:** FortiADC Administrator remains marked “Coming Soon” on its live exam page, despite the track page's Q3 2026 forecast. Do not treat the forecast or course as proof of exam availability. FortiAppSec Cloud 26 released August 27, 2026; recheck its route and product version before booking.<br>
**Integrity:** Choose one route and use its exact blueprint. Do not merge route topics into a fictional weighted exam or use recalled questions.

> **September 17, 2026 contract check:** Current official exam and track pages were inspected; the exam times and prerequisite statements above reflect that check. Historical objective snapshots and full technical-review dates remain unchanged. See the [exam validation report](../docs/research/2026-09-17-exam-validation.md).

## How to use this guide

Choose FortiWeb for customer-managed appliance/VM WAF and delivery operations, or FortiAppSec Cloud for SaaS WAAP, API, bot, GSLB, and analytics. Verify lab access before committing. For every protected application, trace client, DNS, network, TLS, service/VIP, policy, backend pool, security decision, log, health check, response, and bypass path.

> **About related items:** A `Related item:` callout adds operational, architecture, development, or governance context. It supports reliable application security but is not claimed as extra official exam scope.

## Route selector

| Route | Status | Best fit | Authoritative scope |
|---|---|---|---|
| FortiWeb 8.0 Administrator | Available | Appliance/VM WAF deployment, delivery, policy, API/bot controls, HA, troubleshooting | [Exam page](https://training.fortinet.com/local/staticpage/view.php?page=fortiweb_administrator_exam) |
| FortiAppSec Cloud 26 Administrator | Available | SaaS WAAP, DNS onboarding, API schema, advanced bot, GSLB, analytics | [Exam page](https://training.fortinet.com/local/staticpage/view.php?page=fortiappsec_cloud_administrator_exam) |
| FortiADC Administrator | Track forecast says Q3 2026; live page still says “Coming Soon” on December 20 | ADC/load-balancing operations | [Exam placeholder](https://training.fortinet.com/local/staticpage/view.php?page=fortiadc_administrator_exam); wait for published contract |

## 1. Common application-security foundations

Inventory application owners, domains/DNS, client populations, environments, business criticality, data/API sensitivity, authentication, certificates/keys, origin servers, load balancers/CDNs, cloud/network paths, expected methods/content/types/rates, dependencies, logs, compliance needs, and maintenance windows. Establish a normal traffic baseline before enforcing anomaly controls.

Understand reverse-proxy traffic: client connects to a protected endpoint, TLS may terminate, policy inspects HTTP/API behavior, a healthy origin is selected, and a separate server connection completes. Transparent and out-of-path patterns have different routing, addressing, and failure implications. Prevent direct-to-origin bypass using network and origin controls, not DNS obscurity.

Apply least-privilege administration, MFA/federation, protected API credentials and TLS private keys, accurate time, secure management, configuration backup, audit logs, staged changes, and recovery. Separate platform administration, security policy, application ownership, and investigation duties.

**Related item: shared responsibility.** A SaaS WAAP provider operates the platform, but the customer still owns DNS, origins, identities, application/API design, data, policy, exceptions, and validation.

## 2. FortiWeb 8.0 route

### Deploy and configure

Select deployment mode from topology, preservation of client IP, TLS, HA, throughput/latency, routing, and failure behavior. Configure protected server objects, pools, virtual servers/services, policies, health checks, certificates, and allowed network paths. Test fail-open/fail-closed expectations and prevent uninspected origin access.

TLS offloading moves cryptographic work and key custody to FortiWeb. Validate certificate name/chain, protocol/cipher policy, client-to-WAF and WAF-to-origin encryption, mutual TLS where needed, renewal, revocation, HSM/secret protection, and expiry alerts. HA needs synchronized configuration, state expectations, monitored paths, capacity, management, and upstream/downstream failover tests.

### Protect web applications and APIs

Combine signatures, protocol constraints, parameter/data validation, anomaly or machine-learning models, file/upload controls, URL/method restrictions, cookie/session protections, client-side controls, API discovery/schema enforcement, and bot mitigation based on the application. Train/tune models with representative clean traffic and a governed promotion process; poisoning or incomplete baselines can create bypass or false positives.

**Version-specific API visibility:** FortiWeb 8.0 adds zombie-API tagging for APIs with no observed traffic for seven consecutive days, with evaluation every ten minutes; 8.0.3 also adds API discovery/protection and token-related enhancements. Treat these as version-specific investigation signals, not proof that an API is unused or an exam objective. Confirm current settings and behavior in the [FortiWeb 8.0.5 new-features guide](https://docs.fortinet.com/document/fortiweb/8.0.5/administration-guide/819488/new-features) before acting.

API security needs inventory and owner, base paths, methods, authentication, schema, content types, size/rate, sensitive fields, version, and lifecycle. Discovery finds observed traffic, not dormant or bypassed APIs. Validate OpenAPI or other schema against deployed behavior and fix applications where possible rather than accumulating exceptions.

### Deliver, monitor, and troubleshoot

Application delivery can include load balancing, persistence, rewriting, caching, compression, health checks, and acceleration. Know when persistence and caching expose personal data or stale authorization. DoS protections need normal-rate baselines, source/NAT awareness, capacity, upstream dependencies, thresholds, alerting, and emergency bypass.

Trace failure in order: DNS, network/VIP, TLS, policy match, security action, routing, pool/member health, origin TLS, application response, rewrite/persistence/cache, and return path. Correlate traffic, attack, event, audit, health, and system/resource logs. Web vulnerability scanning is evidence to validate and remediate, not permission to scan third parties.

## 3. FortiAppSec Cloud 26 route

### Platform architecture and onboarding (10–20%)

Map FortiAppSec Cloud's SaaS service edge, tenant/region, application, DNS A/CNAME change, anycast or current routing, origin, certificates, administration, licensing (sales/FortiFlex/marketplace), logs, Security Fabric integration, and support boundary. Restrict direct-to-IP/origin traffic after validating all legitimate dependencies and emergency paths.

Plan staged DNS cutover with TTL reduction, certificate readiness, origin allowlists, health baseline, canary application, monitoring, rollback, and later TTL restoration. Test IPv4/IPv6, aliases, apex behavior, failover, cached records, certificate renewal, and application callbacks/webhooks.

### Web application and API protection (30–40%)

Implement DDoS and WAF rules for known attacks, protocol anomalies, file protection, learned behavior, APIs, and client-side/browser threats. Use OpenAPI, JSON, and XML schema validation only after confirming correct version and optional/nullable/content-type behavior. Machine learning is a decision aid with training, confidence, drift, override, and monitoring—not infallible truth.

Content Security Policy can constrain browser resource execution and reporting; injected collectors and client-side protections affect page behavior, privacy, compatibility, and consent. Roll out with report/monitor evidence and a tested disable path.

### Bot protection and traffic management (30–40%)

Distinguish known good automation, unwanted commodity bots, and sophisticated automation by identity, behavior, reputation, challenge, and business outcome. Behavioral and biometric-like attributes plus deep learning can improve detection but can affect privacy, accessibility, shared/NAT users, automation, and false positives. Define allowlisted bots by cryptographic or independently verifiable identity where possible—not user-agent text alone.

GSLB uses DNS and distributed health/selection to direct clients among application endpoints. Understand sites/servers, virtual mappings, health checks and synthetic tests, TTL/caching, EDNS and ECS privacy/accuracy, anycast, failover, and Security Fabric integration. DNS answer does not guarantee application/TLS readiness.

### Monitoring and analytics (10–20%)

Correlate request, client, application, rule/model, action, origin, response, bot/API/WAF/DDoS context, and timestamp. Use threat analytics to triage alert, enrich context, validate impact, and choose response. Treat FortiAI output as a hypothesis: inspect supporting events, scope, confidence, missing data, and current documentation before action.

Export logs to FortiAnalyzer or FortiSIEM using least privilege, protected transport, normalized time, retention, health monitoring, and known test events. Dashboards and widgets need a decision, denominator, freshness, drill-down, and owner.

**Related item: application fix loop.** Connect every confirmed WAF/API finding to source owner, reproducible request, safe evidence, code/config fix, regression test, redeployment, and narrowed/removal of virtual patch.

## 4. FortiADC route readiness

The current course covers Layer 4/7 server load balancing, link load balancing, GSLB, HA, firewall policies, advanced routing, WAF/adaptive learning, DDoS, and IPS. Use it for skills, but do not claim these are final exam objectives until Fortinet publishes the standalone exam page and eligibility.

**Related item: course is not contract.** A library entry, training SKU, or old transition mapping cannot establish a current exam's version, availability, count, time, language, or assessed tasks.

## Integrated scenarios

### Internet storefront migration

Inventory domains, API, origins, sessions, certificates, payment/data boundaries, expected traffic, bots, and logging. Pilot FortiWeb or FortiAppSec, block origin bypass, tune policy, test checkout/login/upload, fail an origin, roll back DNS, and retain sanitized evidence.

### API abuse investigation

Correlate client/identity, method/path, schema, rate, bot signals, WAF/API rule, backend response, data accessed, and related sessions. Contain with narrow rate/auth/schema or bot controls, preserve evidence, notify the owner, fix source behavior, and regression-test legitimate clients.

### Regional application outage

Trace authoritative DNS/GSLB answer, TTL/cache/ECS, synthetic and real health, certificate, service edge, policy, origin pool, network, application dependency, and return response. Remove only the failed destination, verify capacity elsewhere, and test stable recovery.

## Hands-on labs

1. Build a synthetic application inventory and data-flow diagram with direct-origin bypass analysis.
2. In an authorized lab, deploy reverse proxy/server pool/policy, validate TLS both legs, and prove client IP and logs.
3. Configure HA or model it from current docs; test member, link, health, upstream, and management failures.
4. Apply signatures/protocol/schema/file controls to harmless intentionally vulnerable test traffic; tune a false positive and expire the exception.
5. Discover a synthetic API, compare observed endpoints with an OpenAPI inventory, enforce a safe schema test, and fix drift.
6. Baseline automation and test good, commodity, and scripted bot behavior without targeting third parties.
7. Stage a FortiAppSec DNS cutover with short TTL, origin restriction, monitoring, rollback, and TTL restoration.
8. Configure or model GSLB health and failover; distinguish DNS, TLS, application, and cached-answer failure.
9. Forward synthetic events to FortiAnalyzer/SIEM, reconcile a dashboard to raw requests, and detect pipeline silence.
10. Troubleshoot DNS, network, TLS, policy, security action, member health, origin, and application faults one at a time.

## Original readiness checks

1. What exact combination earns NSE 5 Cloud Security?
2. Must a candidate pass every Cloud Security route exam?
3. Which routes were available September 2, 2026?
4. Why is FortiADC not yet a firm exam baseline?
5. What belongs in an application-security inventory?
6. Why must direct-origin access be controlled?
7. How do reverse-proxy and transparent patterns differ?
8. What must TLS offload design protect?
9. Which failure tests make HA meaningful?
10. How should a learned security model be promoted?
11. Why does API discovery not equal API inventory?
12. What makes schema enforcement safe?
13. Which delivery features can affect security state?
14. How should DoS thresholds be set?
15. What is the FortiWeb troubleshooting order?
16. What authorization boundary applies to vulnerability scanning?
17. What does the FortiAppSec shared-responsibility model leave to the customer?
18. What belongs in a safe DNS cutover?
19. Why must A/CNAME and apex behavior be understood?
20. How do known-attack and anomaly controls complement each other?
21. What risks accompany a browser collector or CSP change?
22. How do good and bad bots differ operationally?
23. Why is user-agent text inadequate bot identity?
24. Which privacy issues affect behavioral bot detection?
25. What does GSLB decide?
26. Why can a healthy DNS endpoint still fail?
27. What do EDNS Client Subnet and anycast affect?
28. How should FortiAI output be used?
29. What proves log forwarding works?
30. What makes a dashboard actionable?
31. What closes a WAF finding responsibly?
32. Why are route versions not interchangeable?
33. How should an exception be governed?
34. What makes a lab safe and reproducible?
35. What must be rechecked before booking?

## Answers and reasoning

1. Active NSE 4 FortiOS plus one eligible proctored NSE 5 Cloud Security exam within two years.
2. No. The current track requires one listed route exam.
3. FortiWeb 8.0 Administrator and FortiAppSec Cloud 26 Administrator.
4. Its track forecast has passed, but the live exam page still says “Coming Soon”; a course/SKU is not availability proof.
5. Owner/domain, clients, data/API, auth, certs, origin, DNS/network, normal methods/content/rates, dependencies, logs, compliance, and recovery.
6. Attackers can bypass the inspection endpoint by reaching the origin address directly.
7. Reverse proxy terminates and creates separate client/server flows; transparent designs preserve a different network path and failure model.
8. Private keys, certificate chain/name/expiry, both TLS legs, protocols/ciphers, mTLS, renewal/revocation, access, and audit.
9. Member/service, monitored link, upstream/downstream, configuration/state sync, capacity, management, application session, and recovery.
10. Representative clean training, attack/negative tests, measured false positives, peer approval, canary/monitor stage, enforce, drift monitoring, rollback.
11. It sees only observed, routed traffic; dormant, undocumented, alternate-host, internal, or bypassed APIs may be absent.
12. Current correct schema/version, representative clients, monitor/canary, optional/content rules, owner, error evidence, exception, and rollback.
13. Persistence, rewrite, cache, compression, offload, and health routing can change identity, authorization, confidentiality, or stale-content behavior.
14. From normal and peak baselines, NAT/source patterns, business bursts, capacity/upstream limits, monitor stage, alert, exception, and emergency response.
15. DNS, network/VIP, TLS, policy match, security action, route, pool/member health, origin TLS/app, rewrite/cache/persistence, return path.
16. Scan only assets explicitly owned or authorized, within approved scope/window/rate/data handling and stop conditions.
17. DNS, origins, identities, applications/APIs, data, policies, exceptions, integrations, monitoring, and validation.
18. Inventory/dependencies, TTL plan, certificates, origin allowlist, canary, health/log baseline, monitoring, rollback, cache allowance, and restored TTL.
19. Record types, providers, alias flattening, IPv4/IPv6, caching, and root-domain constraints can alter reachability and rollback.
20. Known controls match established patterns; anomaly controls address deviations/unknowns but need training and tuning.
21. Page breakage, privacy/consent, performance, third-party scripts, CSP compatibility, data collection, accessibility, and rollback.
22. By authorized purpose/owner and verified identity plus behavior; harmfulness depends on business action, rate, data, and policy.
23. Any client can copy it; use verified origin, cryptographic identity, controlled credentials, and behavior where available.
24. Fingerprinting, collection/retention, consent, bias/accessibility, shared devices/NAT, jurisdiction, and protected evidence.
25. Which application endpoint DNS returns using health, policy, location/topology, and current platform behavior.
26. TLS, network, application dependencies, authentication, capacity, or cached stale answers can fail after health passes.
27. ECS can influence geographic answer using client-network data; anycast routes clients to a shared address via network topology.
28. As a hypothesis/enrichment; validate source events, scope, confidence, limitations, and proposed action before change.
29. A known event arrives at the expected destination with correct source/time/fields, within freshness SLA, with alerting on silence and failure tests.
30. Audience/decision, denominator, threshold, owner, freshness/missing data, raw drill-down, and validated action path.
31. Confirm/reproduce safely, route to owner, fix code/config, test, deploy, rescan, and remove/narrow virtual patch.
32. Products, features, UI, tasks, question/time contract, and published scope differ; use only the booked route's page.
33. Narrow scope, reason/risk, owner/approval, compensating control, monitoring, expiry, and restoration test.
34. Authorized target, synthetic data/traffic, exact version/config, expected/negative tests, captured evidence, rollback, and cleanup.
35. Active NSE 4, route eligibility/status/version, blueprint, contract/language, delivery/price, retake, validity, and renewal.

## Key terms and phrases
These terms span several electives. Use the linked sections to find the ones that apply to your chosen exam.

**Common application-security foundations**

| Term or phrase | Meaning |
|---|---|
| [Origin server](#1-common-application-security-foundations) | The backend server that supplies the application response behind a protective proxy or delivery service. |
| [Reverse proxy](#1-common-application-security-foundations) | A system that receives requests on an application's behalf and opens a separate connection to an origin. |
| [Authentication](#1-common-application-security-foundations) | The check that establishes who a user or device is. Authorization determines what that identity may do next. |
| [Federation](#1-common-application-security-foundations) | An arrangement that lets one security domain rely on identity information issued by another, under agreed trust and validation rules. |
| [Least privilege](#1-common-application-security-foundations) | Giving an identity only the permissions needed for its task, for as long as it needs them. |
| [Multifactor authentication (MFA)](#1-common-application-security-foundations) | Authentication using factors from two or more categories. A password and a second password both use the same knowledge factor. |
| [Traffic baseline](#1-common-application-security-foundations) | A measured range of ordinary service traffic used to distinguish a material change from expected demand. |

**FortiWeb 8.0 route**

| Term or phrase | Meaning |
|---|---|
| [Deployment mode](#deploy-and-configure) | How a security service is positioned relative to the traffic it observes or controls. Inline and out-of-path placement offer different enforcement options. |
| [Encryption](#deploy-and-configure) | A reversible transformation that protects readable data using a key. Someone with the appropriate key can recover the original. |
| [Fail closed](#deploy-and-configure) | A failure behavior in which access is denied or traffic stops when the enforcing component cannot make the required decision. |
| [Fail open](#deploy-and-configure) | A failure behavior in which traffic can continue when a protective component is unavailable. It trades enforcement assurance for service continuity. |
| [Failover](#deploy-and-configure) | Transfer of service to another HA member after a failure. Some sessions may need to reconnect. |
| [Health check](#deploy-and-configure) | A defined test of reachability or service behavior used to decide whether a path or backend remains eligible. A TCP response may test less than an application transaction. |
| [High availability (HA)](#deploy-and-configure) | A deployment that lets a peer take over when a device fails. The peer still needs working network paths and a valid configuration. |
| [Web application firewall (WAF)](#protect-web-applications-and-apis) | A control that inspects web requests and responses and applies application-specific rules. |
| [False positive](#protect-web-applications-and-apis) | An alert that classifies benign activity as a target condition. Repeated benign alerts can distort operational priorities. |
| [Schema](#protect-web-applications-and-apis) | A definition of expected data structure, field types and constraints. A syntactically valid payload may still fail schema or business validation. |
| [Authorization](#deliver-monitor-and-troubleshoot) | Determining whether a given identity may perform a specific action on the particular resource requested. |
| [Load balancer](#deliver-monitor-and-troubleshoot) | A component that sends eligible requests or connections to selected backends using health and distribution policy. |
| [Server pool](#deliver-monitor-and-troubleshoot) | A set of backends eligible to receive traffic for a virtual service after applying health checks, capacity and selection policy. |
| [Session persistence](#deliver-monitor-and-troubleshoot) | A load-balancing choice that keeps related requests assigned to the same backend when the application needs continuity. |
| [Source NAT (SNAT)](#deliver-monitor-and-troubleshoot) | Rewriting the source address of a packet, commonly so internal hosts can use a shared external address. |
| [Vulnerability](#deliver-monitor-and-troubleshoot) | A weakness that can expose an asset to harm. Risk also depends on who or what could act on it and the consequences. |

**FortiAppSec Cloud 26 route**

| Term or phrase | Meaning |
|---|---|
| [Anycast](#platform-architecture-and-onboarding-1020) | Addressing in which multiple locations advertise the same address and routing delivers a packet to one reachable instance. |
| [Fortinet Security Fabric](#platform-architecture-and-onboarding-1020) | Fortinet’s framework for integrating products so they can exchange context and coordinate visibility or policy-driven actions. |
| [Region](#platform-architecture-and-onboarding-1020) | A provider-defined geographical area containing cloud infrastructure. An application’s recovery design must account for dependencies in the selected region. |
| [Rollback](#platform-architecture-and-onboarding-1020) | Returning a change to a known acceptable state when results do not meet defined conditions. A valid rollback also accounts for data changed in the meantime. |
| [Tenant](#platform-architecture-and-onboarding-1020) | An administrative or customer boundary in a shared service. Data, identities, configurations and actions must stay within the intended tenant. |
| [Webhook](#platform-architecture-and-onboarding-1020) | An event-driven message sent to a configured receiver. Retries or repeated delivery mean a consumer must recognize duplicate actions. |
| [Schema validation](#web-application-and-api-protection-3040) | Checking an API message against its expected structure, field types and allowed values. |
| [Content Security Policy (CSP)](#web-application-and-api-protection-3040) | Instructions from a web application that constrain which resources the browser may load or execute. |
| [OpenAPI](#web-application-and-api-protection-3040) | A machine-readable description of an HTTP API’s paths, operations and schemas, useful for checking that observed requests match the published contract. |
| [JavaScript Object Notation (JSON)](#web-application-and-api-protection-3040) | A text representation for structured data using objects, arrays, numbers, strings, booleans and null. Field names and types matter to consuming software. |
| [Bot management](#bot-protection-and-traffic-management-3040) | The process of distinguishing legitimate automated clients from unwanted automation and applying a suitable response. |
| [Global server load balancing (GSLB)](#bot-protection-and-traffic-management-3040) | Selection among application sites through DNS using criteria such as health or location. |
| [DNS time to live (TTL)](#bot-protection-and-traffic-management-3040) | The period for which a resolver may cache an answer. It affects how quickly clients see a changed site selection. |
| [Network address translation (NAT)](#bot-protection-and-traffic-management-3040) | Rewriting source or destination addressing as traffic crosses a boundary. The translation and the permission to pass traffic are distinct decisions. |
| [Bot protection](#bot-protection-and-traffic-management-3040) | Distinguishing authorized automated clients from unwanted automated activity and applying a response appropriate to the application. |
| [Enrichment](#monitoring-and-analytics-1020) | Adding context, such as asset criticality or previous sightings, to an indicator or event so an analyst can interpret it. |
| [FortiAnalyzer](#monitoring-and-analytics-1020) | A platform for collecting and analyzing supported Fortinet telemetry, including searching logs, generating reports and handling security events. |
| [FortiSIEM](#monitoring-and-analytics-1020) | A platform that collects and correlates events across infrastructure and security products to help identify and investigate incidents. |
| [Log retention](#monitoring-and-analytics-1020) | The period for which records remain available for an investigation or other defined purpose. Missing results outside that period cannot establish inactivity. |
| [Timestamp](#monitoring-and-analytics-1020) | A recorded time associated with an event. Distinguish source event time from collection or indexing time when building a timeline. |
| [Triage](#monitoring-and-analytics-1020) | The first assessment of urgency, reliability, affected scope and next action for an alert or case. |

**Worked examples and practice**

| Term or phrase | Meaning |
|---|---|
| [Containment](#api-abuse-investigation) | Limiting the scope or ongoing effects of an incident, such as isolating the affected device under an approved response plan. |
| [Evidence preservation](#api-abuse-investigation) | Maintaining the integrity and provenance of information needed for investigation, including original timestamps, collection method and access history. |
| [Authoritative DNS](#regional-application-outage) | The service that publishes the records for a DNS zone. A recursive resolver may hold an older cached copy until its TTL expires. |

## Places to learn

This is a selective starting set, not a complete list and not a prescription to consume everything. Choose one available route, then pick only resources that close its measured gaps. Times are publisher-listed or planning estimates.

| Resource | Access | Estimated time | Best use |
|---|---|---:|---|
| [NSE 5 Cloud Security track](https://training.fortinet.com/local/staticpage/view.php?page=nse_5_cloud_security) | Public | 20–30 min | Current prerequisite, eligible routes, validity, and renewal |
| [FortiWeb 8.0 exam page](https://training.fortinet.com/local/staticpage/view.php?page=fortiweb_administrator_exam) | Public | 30–45 min | Canonical FortiWeb route contract and topics |
| [FortiWeb 8.0 course](https://training.fortinet.com/local/staticpage/view.php?page=library_fortiweb-administrator) | Free account; labs/ILT may cost | 17–25 hr estimate | Official deployment, WAF/API/bot, delivery, HA, and troubleshooting preparation |
| [FortiWeb 8.0 documentation](https://docs.fortinet.com/product/fortiweb/8.0) | Public | 20–40 hr selected | Administration, WAF concepts, CLI, and troubleshooting |
| [FortiAppSec Cloud 26 exam page](https://training.fortinet.com/local/staticpage/view.php?page=fortiappsec_cloud_administrator_exam) | Public | 45–60 min suggested reading (65-minute exam) | Canonical weighted route contract and tasks |
| [FortiAppSec Cloud 26 course](https://training.fortinet.com/local/staticpage/view.php?page=library_fortiappsec-cloud-administrator) | Free account; labs may vary | Fortinet estimates 5 hr (4 hr lecture and 1 hr lab demonstration) | Official SaaS architecture, WAAP/API, bot, GSLB, and analytics instruction |
| [FortiAppSec Cloud documentation](https://docs.fortinet.com/product/fortiappsec-cloud) | Public; tenant features may require access | 15–30 hr selected | Current user behavior, integrations, and operations |
| [FortiADC 7.6 course](https://training.fortinet.com/local/staticpage/view.php?page=library_fortiadc-administrator) | Free account; labs/ILT may cost | 17 hr lecture+lab listed | Skills preview only until the standalone NSE 5 exam contract is live |
| [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) and [API Security Top 10](https://owasp.org/projects/api-security-project) | Public | 12–25 hr selected | Vendor-neutral web/API risk and authorized test context |
| [Fortinet exam release notices](https://helpdesk.training.fortinet.com/support/solutions/articles/73000659982-nse-exam-release-notices-new-and-discontinued-exams) | Public | 15–20 min | Recent releases and retirements |
| [Fortinet YouTube](https://www.youtube.com/@Fortinet) | Free/YouTube | 4–10 hr selected | Official application-security demonstrations; verify product/version |
| Authorized FortiWeb or FortiAppSec tenant/partner lab | Gated/paid entitlement | 30–60 hr for one route | Highest-value deployment, tuning, failure, evidence, rollback, and cleanup practice |

## Final preparation

- Verify active NSE 4, choose one current route, and annotate only that route's official page.
- Repeat deployment, protection, delivery, analytics, troubleshooting, failure, and rollback labs at the booked product version.
- Check FortiADC's release status rather than inferring it from training availability.
- Use official sample questions only and reject real/recalled-question claims.
