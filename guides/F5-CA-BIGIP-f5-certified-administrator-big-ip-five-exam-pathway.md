---
exam_code: F5-CA-BIGIP
vendor_id: f5
official_blueprint: https://support.education.f5.com/hc/en-us/articles/37607208476059-What-is-the-F5-Certified-Administrator-BIG-IP-F5-CA-BIG-IP-certification
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# F5-CA-BIGIP F5 Certified Administrator, BIG-IP (five-exam pathway) Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official F5-CA-BIGIP scope](https://support.education.f5.com/hc/en-us/articles/37607208476059-What-is-the-F5-Certified-Administrator-BIG-IP-F5-CA-BIG-IP-certification) is authoritative. This review uses the public edition available on December 21, 2026. Examples and checks are original practice.

Plan for five separate exams. Each section represents one component, with its own booking and assessment. [Access and preparation notes](../docs/references/f5.md)

**Preparation** — Passing all five F5CAB component exams is required.

**VERIFY CURRENT.** Each component is 30 minutes and 25 to 30 items. The five exams replace the prior 101 and 201 route. The overview describes version-independent skills. [Official F5-CA-BIGIP scope](https://support.education.f5.com/hc/en-us/articles/37607208476059-What-is-the-F5-Certified-Administrator-BIG-IP-F5-CA-BIG-IP-certification)

> **About related items:** Supporting concepts help you work through an example. They do not add objectives to the official outline.

## Objective map

Study the decision in each section, predict the failure and then use the worked check to test your reasoning. For published weights see the [Official F5-CA-BIGIP scope](https://support.education.f5.com/hc/en-us/articles/37607208476059-What-is-the-F5-Certified-Administrator-BIG-IP-F5-CA-BIG-IP-certification). A dash means no weight was available. The practice numbering is local to this guide.

| Domain | Published weight | Topics |
|---|---|---|
| [F5CAB1 - Install, Initial Configuration, and Upgrade](#domain-1) | — | 1 |
| [F5CAB2 - Data Plane Concepts](#domain-2) | — | 1 |
| [F5CAB3 - Data Plane Configuration](#domain-3) | — | 1 |
| [F5CAB4 - Control Plane Administration](#domain-4) | — | 1 |
| [F5CAB5 - Support and Troubleshooting](#domain-5) | — | 1 |

## F5CAB1 - Install, Initial Configuration, and Upgrade {#domain-1}

[Official F5-CA-BIGIP scope](https://support.education.f5.com/hc/en-us/articles/37607208476059-What-is-the-F5-Certified-Administrator-BIG-IP-F5-CA-BIG-IP-certification)

### 1 · Management readiness {#practice-1}

Initial management access, a recoverable configuration and a supported software path are prerequisites for controlled maintenance. Verify release compatibility, backup availability and a recovery plan before an upgrade. [F5 Certified Administrator, BIG-IP (five-exam pathway) official scope](https://support.education.f5.com/hc/en-us/articles/37607208476059-What-is-the-F5-Certified-Administrator-BIG-IP-F5-CA-BIG-IP-certification)

**Unconfirmed — validation needed.** Verify this exercise against the release you use.

**Try it** — Create separate acceptance criteria for management, configuration and a client transaction.

## F5CAB2 - Data Plane Concepts {#domain-2}

[Official F5-CA-BIGIP scope](https://support.education.f5.com/hc/en-us/articles/37607208476059-What-is-the-F5-Certified-Administrator-BIG-IP-F5-CA-BIG-IP-certification)

### 2 · Traffic objects {#practice-2}

A virtual server accepts matching client traffic. Its pool identifies candidate backend services, each represented by an address and service port. Trace client-facing and server-facing connections separately. [BIG-IP lab — Networking, pools and virtual servers](https://clouddocs.f5.com/training/community/adc/html/class7/modules/module01.html)

**Try it** — Draw a client, listener, pool and two member endpoints with their ports.

## F5CAB3 - Data Plane Configuration {#domain-3}

[Official F5-CA-BIGIP scope](https://support.education.f5.com/hc/en-us/articles/37607208476059-What-is-the-F5-Certified-Administrator-BIG-IP-F5-CA-BIG-IP-certification)

### 3 · Pool selection {#practice-3}

A pool distributes eligible connections among available members. Existing connections or persistence can affect observed distribution. Use independent connections and check eligibility before evaluating a balancing method. [BIG-IP lab — Configure virtual servers and pools](https://clouddocs.f5.com/training/community/adc/html/class1/module1/lab1.html)

**Try it** — Predict the results of new connections versus requests reused on one established connection.

## F5CAB4 - Control Plane Administration {#domain-4}

[Official F5-CA-BIGIP scope](https://support.education.f5.com/hc/en-us/articles/37607208476059-What-is-the-F5-Certified-Administrator-BIG-IP-F5-CA-BIG-IP-certification)

### 4 · Administrative scope {#practice-4}

Administrative authority governs configuration changes. In a device group, synchronization scope also affects where shared changes appear. Identify the responsible administrator, configuration scope and intended peers before a change. [F5 Certified Administrator, BIG-IP (five-exam pathway) official scope](https://support.education.f5.com/hc/en-us/articles/37607208476059-What-is-the-F5-Certified-Administrator-BIG-IP-F5-CA-BIG-IP-certification)

**Unconfirmed — validation needed.** Verify this exercise against the release you use.

**Try it** — Classify a mock change as local or shared and record expected peer state.

## F5CAB5 - Support and Troubleshooting {#domain-5}

[Official F5-CA-BIGIP scope](https://support.education.f5.com/hc/en-us/articles/37607208476059-What-is-the-F5-Certified-Administrator-BIG-IP-F5-CA-BIG-IP-certification)

### 5 · Service diagnosis {#practice-5}

A support timeline should connect the user symptom to the matching virtual server, pool and member health observations. Compare the failing path with a successful one and preserve time-aligned evidence. [BIG-IP lab — Networking, pools and virtual servers](https://clouddocs.f5.com/training/community/adc/html/class7/modules/module01.html)

**Try it** — Prepare a sanitized incident summary with affected listener, recent change, pool state and test result.

## Hands-on lab

A synthetic application has two pool members. Both accept connections but one serves a maintenance page instead of the expected response.

Sketch a client request, a virtual server, pool selection and an application-level check. Predict the result for a successful connection with incorrect content.

**Expected reasoning** — A connection check can succeed without a usable application. Define a safe application response check and verify the intended endpoint. Record false-positive risk and an approved recovery path.

This is a tabletop exercise. No live deployment, account access or paid service was tested. Use synthetic data and record observations separately from predictions.

## Applied study decisions

**Scope check, December 31, 2026:** The issuer pathway still lists five separate exams. The following paper walkthroughs apply the named domains; consult each component exam link for its current objectives and version-specific operations.

**Data plane versus control plane.** Draw a request from client to virtual server, then to an eligible pool member. For a synthetic web application, compare the intended VIP/listener, pool members, monitor and destination. A working administrative login does not prove that the traffic path is ready; conversely, a traffic service may still answer while management access is impaired. Separate the two surfaces before troubleshooting.

Use the [public virtual server and pool lab](https://clouddocs.f5.com/training/community/adc/html/class1/module1/lab1.html) as teaching context only; its old lab environment is not a guarantee of current availability. **VERIFY CURRENT:** platform interface, supported software images, modules, licensing and documented upgrade sequence. For an upgrade, record usable backup, version compatibility, health checks and rollback before touching a lab system.

## Scenario checks and exam distinctions

### Knowledge checks

1. [Practice 1](#practice-1) — Why could management login succeed after an upgrade while application checks fail?
2. [Practice 2](#practice-2) — Why can a client reach the virtual address while requests still fail?
3. [Practice 3](#practice-3) — Why could several requests reach the same member under round robin?
4. [Practice 4](#practice-4) — Why might a saved change appear on one device only?
5. [Practice 5](#practice-5) — Why might one application fail while another on the same appliance stays healthy?
6. A new VIP is reachable but every backend is unavailable. What should the first service investigation distinguish?
7. A maintenance engineer can monitor service health but must not change security profiles. How should their access be scoped?
8. A protocol health monitor succeeds but the application returns an error. What is a more meaningful validation?
9. Before an upgrade, a backup exists but compatibility and rollback have not been checked. Is the change ready?
10. A traffic incident makes the GUI slow; ordinary application requests still work. What is the immediate diagnostic distinction?

### Answers and reasoning

1. Management access tests a different path. Check configuration loading and service availability against the pre-change baseline.
2. Listener reachability leaves member health and backend routing untested. Check the selected pool and its available services.
3. Multiple requests can reuse one connection or follow persistence. Check connection boundaries and member availability.
4. The object might be local or synchronization incomplete. Confirm device group membership and synchronization status before assuming a fault.
5. The applications may reference different pools or service ports. Isolate the first differing object and verify its state.
6. Virtual-server listener from pool membership, monitor results, and server-side connectivity; a listening VIP is not successful application delivery.
7. Give only the authorized role and necessary administrative scope; verify allowed reads and denied writes. This is control-plane authorization, not data-plane policy.
8. A test of the actual expected application response plus backend logs, using supported monitor settings.
9. No. Confirm version path, dependent module/traffic availability, restore procedure, tested acceptance criteria and approved change window.
10. Determine whether management-plane responsiveness or the service traffic path is impaired; compare scoped evidence rather than restarting a healthy service indiscriminately.

## Readiness checklist

- [ ] [F5CAB1 - Install, Initial Configuration, and Upgrade](#domain-1) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [F5CAB2 - Data Plane Concepts](#domain-2) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [F5CAB3 - Data Plane Configuration](#domain-3) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [F5CAB4 - Control Plane Administration](#domain-4) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.
- [ ] [F5CAB5 - Support and Troubleshooting](#domain-5) — explain one decision, predict a failure and justify the check that distinguishes it from another cause.

## Key terms and phrases

| Concept | Meaning in context |
|---|---|
| [Management readiness](#practice-1) | A baseline records the expected configuration and release. |
| [Traffic objects](#practice-2) | A virtual server provides the client-facing service endpoint. |
| [Pool selection](#practice-3) | A pool groups service destinations. |
| [Administrative scope](#practice-4) | The control plane manages decisions and configuration. |
| [Service diagnosis](#practice-5) | A diagnostic timeline links symptoms with changes. |

## Places to learn

This curated starting point is not a complete list. Choose one resource to fill a gap. You do not need to consume every resource. **VERIFY CURRENT** versions, access and timing.

| Resource | Access | Estimated time |
|---|---|---|
| [Official F5-CA-BIGIP scope](https://support.education.f5.com/hc/en-us/articles/37607208476059-What-is-the-F5-Certified-Administrator-BIG-IP-F5-CA-BIG-IP-certification) | Public issuer page. Match your edition first. | About 20–40 minutes to mark unfamiliar topics (library estimate). |
| [F5 Certified! BIG-IP Administrator Accelerator](https://education.f5.com/courses/1241) | Paid self-directed F5 training; portal login required. Five core lessons include hands-on labs and map to F5CAB1–F5CAB5. Completing it earns the F5 Accredited Administrator badge, not the full five-exam F5-CA-BIGIP certification. | 19 hours 19 minutes, F5 course listing (another official overview rounds to 19 hours). |
| [BIG-IP lab — Networking, pools and virtual servers](https://clouddocs.f5.com/training/community/adc/html/class7/modules/module01.html) | Public documentation. Hands-on work requires an authorized environment. Draw the VLANs and services that connect clients to a backend pool. Distinguish client-facing addresses from individual pool members. Community lab instructions assume a prepared topology. Confirm release and environment access. | About 45–75 minutes for reading and a paper exercise (library estimate) |
| [BIG-IP lab — Configure virtual servers and pools](https://clouddocs.f5.com/training/community/adc/html/class1/module1/lab1.html) | Public documentation. Hands-on work requires an authorized environment. Follow the web application example and predict how a round-robin pool distributes independent requests. Describe what would change if a member became unavailable. Historical lab references an instructor-provided environment. It does not establish current access or full coverage of all five exams. | About 40–60 minutes for reading and a paper exercise (library estimate) |
