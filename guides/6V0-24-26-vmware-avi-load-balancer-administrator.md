---
exam_code: 6V0-24-26
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Professional - Avi Load Balancer Administrator Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide) is authoritative. This guide covers the November 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — 6V0-24.26 · **Library key** — 6V0-24-26

**Preparation and eligibility** — The candidate profile recommends at least three months of hands-on Avi experience. Confirm formal attainment requirements with Broadcom.

**VERIFY CURRENT.** Proctored through Pearson VUE. 60 items, 90 minutes and a 70% passing score using a scaled method. The guide points to 32.1 documentation for the 32.x exam. Its closing page includes an unrelated Architect heading. The cover and credential details identify Avi. Section weights are not stated. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide) to check the wording of each section. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Section 1 · Application delivery](#topic-1)

- [Section 2 · Controller design](#topic-2)

- [Section 3 · Service Engine placement](#topic-3)

- [Section 4 · Cloud integration](#topic-4)

- [Section 5 · Pool selection](#topic-5)

- [Section 6 · Service analytics](#topic-6)

- [Section 7 · Global balancing](#topic-7)

- [Section 8 · Kubernetes integration](#topic-8)

- [Section 9 · TLS boundaries](#topic-9)

- [Section 10 · Application and API safeguards](#topic-10)

- [Section 11 · Upgrade planning](#topic-11)

- [Section 12 · Avi automation](#topic-12)

## Decisions and failure modes

### 1 · Application delivery {#topic-1}

A virtual endpoint represents a service backed by multiple servers. Separate client-facing requirements from backend membership.

**Failure clue** — A reachable endpoint may have no healthy servers.

**Try it** — Sketch listener, pool and server dependencies.

[Scope · Section 1](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide)

### 2 · Controller design {#topic-2}

Controllers coordinate configuration and platform management. Size management capacity against expected scale and licensed features.

**Failure clue** — Adding traffic capacity may not resolve management pressure.

**Try it** — Document controller availability and licensing assumptions.

[Scope · Section 2](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide)

### 3 · Service Engine placement {#topic-3}

Service Engines process application traffic while groups govern placement and scaling. Plan capacity and failure isolation together.

**Failure clue** — Additional engines cannot correct missing network attachment.

**Try it** — Map each engine to client and server networks.

[Scope · Section 3](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide)

### 4 · Cloud integration {#topic-4}

A cloud integration connects Avi to infrastructure inventory and provisioning. Validate VCF compatibility, credentials and network scope.

**Failure clue** — Insufficient permissions can allow discovery but block deployment.

**Try it** — Compare discovered resources with required provisioning rights.

[Scope · Section 4](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide)

### 5 · Pool selection {#topic-5}

Health checks determine backend eligibility while persistence influences repeat selection. Choose a monitor that tests useful application behavior.

**Failure clue** — A port check may miss application errors.

**Try it** — Compare routing for a returning client after backend failure.

[Scope · Section 5](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide)

### 6 · Service analytics {#topic-6}

Client, engine and backend timings help localize delay. Use matching windows and request context.

**Failure clue** — Sampled data may conceal rare failures.

**Try it** — Compare application latency with server response time.

[Scope · Section 6](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide)

### 7 · Global balancing {#topic-7}

GSLB directs clients toward eligible sites through name resolution. Design site health and DNS caching around recovery needs.

**Failure clue** — Cached responses delay redirection.

**Try it** — Explain when a new lookup should select a surviving site.

[Scope · Section 7](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide)

### 8 · Kubernetes integration {#topic-8}

Cluster resources describe desired exposure while Avi provides application delivery. Check the supported integration for the VKS version.

**Failure clue** — A published address can lack ready endpoints.

**Try it** — Trace a service from cluster declaration to pool membership.

[Scope · Section 8](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide)

### 9 · TLS boundaries {#topic-9}

Client termination and backend encryption protect separate connections. Choose re-encryption when both legs require confidentiality.

**Failure clue** — A valid frontend certificate says nothing about backend trust.

**Try it** — Document certificate names and trust owners per connection.

[Scope · Section 9](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide)

### 10 · Application and API safeguards {#topic-10}

WAF policies inspect application requests while reputation, bot and denial-of-service controls address other risks. Review legitimate request patterns before enforcing rules.

**Failure clue** — A broad rule can disrupt valid API calls.

**Try it** — Classify benign synthetic requests against an approved policy.

[Scope · Section 10](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide)

### 11 · Upgrade planning {#topic-11}

Controllers, engines and integrations form a version-dependent system. Confirm backup recovery and supported sequencing before maintenance.

**Failure clue** — An incompatible integration can fail after an otherwise successful upgrade.

**Try it** — Define service health and rollback criteria.

[Scope · Section 11](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide)

### 12 · Avi automation {#topic-12}

APIs, SDKs and automation frameworks manage desired configuration. Read current state before applying a scoped change.

**Failure clue** — Repeated creation can leave duplicate objects.

**Try it** — Review a second dry run for unintended differences.

[Scope · Section 12](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

### Operationalizing VMware Avi Load Balancer with VCF 9.1

Trace controller deployment in VCF Operations, Supervisor registration and the service engine group template through to a VKS cluster using Avi Kubernetes Operator. Separate the cluster integration check from the application exposure check. An installed controller alone does not show that an ingress routes traffic. [Operationalizing VMware Avi Load Balancer with VCF 9.1](https://blogs.vmware.com/load-balancing/2026/07/14/operationalizing-avi-with-vcf-9-1/)

**Scope** — VCF 9.1 workflow published July 2026. Confirm VKS compatibility, entitlements and Avi version before assuming automatic setup.

### Avi Load Balancer API — GET pool by UUID

The pool response distinguishes health monitor references, the load balancing algorithm and an application persistence profile. Identify these independently in a read-only configuration sample. Monitor configuration does not show live backend availability. Check the requested API version before comparing responses across controllers. [Avi Load Balancer API — GET pool by UUID](https://developer.broadcom.com/xapis/vmware-avi-load-balancer/latest/api/pool/uuid/get/)

**Scope** — The latest API schema can change. Verify the X-Avi-Version header and appliance build.

### The Avi Controller · A Modern Approach to Load Balancing

Avi centralizes management in the Controller and distributes service processing across Service Engines. Separate a management symptom such as missing inventory from a data path symptom such as a stalled client request. Identify where to collect evidence before deciding whether capacity needs to change. [The Avi Controller · A Modern Approach to Load Balancing](https://blogs.vmware.com/load-balancing/2019/12/18/the-avi-controller-a-modern-approach-to-load-balancing/)

**Scope** — 2019 conceptual background only. Do not use this article for current sizing, feature limits, versions or licensing.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Planning exercise

Design a control test before the investigation. Which evidence would you preserve for the next operator?

### Worked investigation

A virtual service serves two pools. The main pool has two healthy members while the reporting pool marks both down. Clients reach the front end and complete TLS. Only the reporting path returns errors.

1. Map each URL to the applicable rule and pool. Compare the reporting probe host header, path, port and response with a synthetic request. Model a wrong path and an expired server certificate separately.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose one reversible change. Predict what will improve, then explain how to restore and verify the original state.

**Expected reasoning** — Successful client TLS establishes only the front end. A wrong probe can remove both otherwise usable members. A back-end trust failure persists after fixing the path. Verify a healthy monitor and an end-to-end request for each pool.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

1. A controller is reachable but clients see no service. What else must be healthy?
2. The monitor uses a default host name but the application expects a named host. What symptom follows?
3. Clients trust the public certificate. Why could a back-end handshake still fail?

## Answers and reasoning

1. Check placement on Service Engines, front-end reachability and pool health. Management access alone does not validate the data path.
2. A functioning application can return an unexpected response and be marked down. Compare the monitor with the approved host and path before changing thresholds.
3. The service-to-server connection has its own peer name, trust chain and certificate lifetime. Verify them independently.

## Readiness checklist

- [ ] Explain [Application delivery](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Controller design](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Service Engine placement](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Cloud integration](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Pool selection](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Service analytics](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Global balancing](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Kubernetes integration](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [TLS boundaries](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Application and API safeguards](#topic-10) and defend your choice using the evidence in the example.
- [ ] Explain [Upgrade planning](#topic-11) and defend your choice using the evidence in the example.
- [ ] Explain [Avi automation](#topic-12) and defend your choice using the evidence in the example.

## Scenario checks and exam distinctions

**Scope check, December 31, 2026:** The official PDF still identifies the November 2026 VMware Avi Load Balancer 32.x Administrator outline. These are original, synthetic discussion exercises keyed to the visible objectives, not actual exam items. No hands-on validation or exact version-specific configuration was performed in this pass.

### Knowledge checks

1. **1 · Application delivery:** Client DNS resolves to the intended virtual IP, but all backends are marked down. What layer is suspect?
2. **2 · Controller:** A traffic capacity issue prompts a proposal for more controller nodes. Is this the same as adding forwarding capacity?
3. **3 · Service Engines:** New Service Engines are healthy but cannot reach a server subnet. What should you inspect?
4. **4 · Cloud integration:** Cloud inventory discovery works, but the controller cannot provision an engine. What might differ?
5. **5 · Health:** A TCP port monitor passes, but HTTP requests return application errors. What would be a stronger signal?
6. **6 · Analytics:** Client latency and backend service time diverge. What should troubleshooting distinguish?
7. **7 · GSLB:** A site has healthy local pool members but the global policy stops sending new clients there. What distinction matters?
8. **8 · Kubernetes:** Ingress resources exist but clients cannot reach a Kubernetes service. What should be checked?
9. **9 · TLS:** A virtual service terminates client TLS and separately connects to upstream servers. Why assess the two connections?
10. **10 · Application security:** A request is blocked by a web application firewall while the backend remains healthy. Is this an outage of the pool?
11. **11 · Upgrade:** Controller and Service Engine upgrades are proposed during a busy period. What should a plan contain?
12. **12 · Automation:** An automation script needs to inspect a known pool before adjusting its desired state. What is a safe API pattern?

### Answer checkpoints

1. The virtual service is reachable at one layer but pool/backend availability, health-monitor behavior and network path must be checked; DNS success alone says nothing about backend health.
2. No. Separate controller management/orchestration from Service Engine traffic processing. Use current sizing/licensing guidance for each plane.
3. Service Engine group placement, relevant attachments/routes and the return path before adding more engines.
4. Read/list rights versus write/provisioning rights and required cloud connectivity or configuration; verify the exact supported integration.
5. An appropriate application-level monitor reflecting the intended application health, alongside backend logs and metrics; do not make arbitrary health checks too strict.
6. Client/network path, load balancer processing and backend behavior, using scoped metrics and logs. Review metric availability and analytics settings for the deployed version.
7. Global site/health/DNS policy and local pool health are distinct decisions. Check GSLB service and global site selection evidence, not just one local pool.
8. The relevant integration/controller status, resource mappings, selected endpoints, virtual service and network path. Resource existence is not evidence of successful traffic handling.
9. Client-facing certificate/trust and upstream encryption/trust are independently configured boundaries; verify both against policy and supported profiles.
10. Not necessarily. Examine the protection policy, request evidence and logs, and make a narrowly reviewed adjustment only when justified.
11. Approved version/compatibility checks, backups and recovery, traffic and management availability requirements, supported upgrade order and verification at each stage.
12. Use an authorized read such as documented GET pool by UUID, compare the actual and desired state, validate versions and required ownership, then perform only an approved change.

### Distinctions to explain without notes

| Concept | Do not confuse with |
|---|---|
| Controller orchestration | Service Engine forwarding capacity |
| Local health | Global DNS/site routing policy |
| Client TLS | Upstream/server TLS |
| Successful resource GET | Authorization to mutate or deploy |

Revisit the original [official blueprint](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide) and the cited study resources for the precise objective and version.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Application delivery](#topic-1) | A virtual endpoint represents a service backed by multiple servers. |
| [Controller design](#topic-2) | Controllers coordinate configuration and platform management. |
| [Service Engine placement](#topic-3) | Service Engines process application traffic while groups govern placement and scaling. |
| [Cloud integration](#topic-4) | A cloud integration connects Avi to infrastructure inventory and provisioning. |
| [Pool selection](#topic-5) | Health checks determine backend eligibility while persistence influences repeat selection. |
| [Service analytics](#topic-6) | Client, engine and backend timings help localize delay. |
| [Global balancing](#topic-7) | GSLB directs clients toward eligible sites through name resolution. |
| [Kubernetes integration](#topic-8) | Cluster resources describe desired exposure while Avi provides application delivery. |
| [TLS boundaries](#topic-9) | Client termination and backend encryption protect separate connections. |
| [Application and API safeguards](#topic-10) | WAF policies inspect application requests while reputation, bot and denial-of-service controls address other risks. |
| [Upgrade planning](#topic-11) | Controllers, engines and integrations form a version-dependent system. |
| [Avi automation](#topic-12) | APIs, SDKs and automation frameworks manage desired configuration. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vmw-avi-load-balancer-administrator-exam-guide) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [Application delivery with Avi · HOL-2740-03](https://blogs.vmware.com/security/2026/10/mastering-cybersecurity-with-vmware-vdefend-and-avi-via-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Trace a client request through a virtual service to a healthy server. Compare this local choice with the site selection in the separate HOL-2740-04 GSLB exercise. October 2026 VMware security lab guide. The exercise title does not establish the exact 32.x release. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
| [VKS ingress and security · HOL-2740-01](https://blogs.vmware.com/security/2026/10/mastering-cybersecurity-with-vmware-vdefend-and-avi-via-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Compare the application endpoint with the workload protection boundary. Explain which team would investigate missing ingress versus a policy discrepancy. Supplementary integration example. The October 2026 guide uses a more specific title than the September crosswalk. Confirm the current catalog description. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
