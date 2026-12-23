---
exam_code: F5-CTS-LTM
vendor_id: f5
official_blueprint: https://education.f5.com/exams/big-ip-ltm-specialist-architect-setup-and-deploy-301a
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# F5 Certified Technology Specialist, BIG-IP LTM — limited study guide

> **Independent AI-assisted resource — review required.** F5 controls credential identity, objectives, version, prerequisites and booking. Read the linked blueprint as the authoritative objective source. This guide does not claim to reproduce every objective.

> **About related items:** Product concepts and component credentials support the visible credential scope; they do not add objectives to F5’s blueprint.

## Current public credential check (2026-12-23)

**Assessment:** The former standard route listed 301a followed by 301b; each public page lists 90 minutes, English, test-center proctored, scaled score 245, USD $180. F5 also published a six-component beta series with a March 10–July 31, 2026 window. No consulted source confirms scored replacement launch or 301 retirement. Page visibility does not establish current availability.

**Public scope:** The standard route covers LTM application architecture/setup/deploy (301a) and maintenance/troubleshooting (301b). The public LTM blueprints are older and version-qualified; follow current F5 for exact route and objectives.

**Prerequisites and lifecycle:** The former path required 301a before 301b and listed F5-CA BIG-IP as a 301a prerequisite. Track pages also identify CTS LTM as a CSE Cloud/Security prerequisite. The active production route is unresolved; verify the current route/checklist directly with F5 before planning or booking.

No appointment, product, lab or exam was accessed.

## Objective and pathway map

The official blueprint path is linked above. Its sections/examples define measured objectives; no weights are inferred here.

| Public scope area | Guide section | Study boundary |
|---|---|---|
| 301a: architecture, setup and deployment | [301a: architecture, setup and deployment](#ltm-301a) | Use the versioned blueprint for virtual servers, profiles, pool/member behavior, traffic flows and device setup decisions. |
| 301b: maintenance and troubleshooting | [301b: maintenance and troubleshooting](#ltm-301b) | Use the linked current issuer blueprint/page for supported maintenance and fault-isolation objectives. |
| Lifecycle gate | [Lifecycle gate](#lifecycle-gate) | Keep the 2026 beta and standard routes distinct; current scored production route remains unresolved. |

## Study notes

### 301a: architecture, setup and deployment {#ltm-301a}

The retained 301a blueprint is a historical reference for virtual servers, profiles, pools/members and traffic flow. Sketch client destination → virtual server → selected pool member → response path, then explain what each object controls and what evidence would reveal a failure. Because the objective baseline is old, do not present its version details as today’s scored scope.

### 301b: maintenance and troubleshooting {#ltm-301b}

The former 301b path covered maintenance and fault isolation. A diagnostic record should identify the failing layer (listener, profile, pool selection, member health, network path or application), capture status/log evidence, and change one variable at a time. Exact commands and menus require current release documentation; surviving public listing does not confirm current 301b availability.

### Lifecycle gate

Do not merge the expired 2026 six-component beta with the former 301a/301b route. Check for a dated retirement, replacement or production announcement before treating either as current. Until then, this is historical context and a scope-gap record, not a booking-ready exam guide.

## Original practice scenario

Given a fictional application, draw client-to-virtual-server-to-pool flow. Use a failure tree to separate listener reachability, profile mismatch, monitor/member health and persistence behavior. Label every configuration step with the specific release source needed.

Record your reasoning, assumptions and evidence before consulting the explanation in the current F5 blueprint. This scenario is original; it is not an F5 exam item or lab reproduction.

## Key terms and phrases

| Term | Meaning |
|---|---|
| LTM | Local Traffic Manager, BIG-IP’s local application traffic management capability. |
| virtual server | The BIG-IP listener/service object that receives client traffic and applies attached behavior. |
| pool | A group of backend destinations eligible to serve traffic through a virtual server. |
| pool member | A specific backend address/service within a pool. |
| node | A host-level object representing a backend address that can be referenced by pool members. |
| health monitor | A probe or observation used to mark a pool member available or unavailable. |
| profile | A BIG-IP object that applies protocol or service behavior to a virtual server. |
| SNAT | Source Network Address Translation, which changes source addressing to support return routing or masking. |
| persistence | A mechanism that keeps related client requests associated with a chosen backend according to a key. |
| load-balancing method | The rule used to choose an eligible pool member, such as a round-robin or least-connections method. |
| traffic flow | The sequence of ingress, virtual-server processing, pool selection and response routing. |
| management plane | Interfaces and processes used to configure and administer BIG-IP. |
| data plane | Components that process production packets and connections. |
| VLAN | A logical layer-2 network segment used to connect BIG-IP interfaces and devices. |
| self IP | An address assigned to a BIG-IP VLAN for local communication and routing functions. |
| route domain | BIG-IP routing context that can isolate overlapping address spaces. |
| high availability | Redundant design intended to preserve service through defined failures. |
| failover | Moving active service responsibility to a standby system after a condition is detected. |
| iRule | F5’s event-driven scripting mechanism for traffic processing; release and safety review are essential. |
| application template | A guided deployment construct that can create related configuration objects. |
| AVR | Application Visibility and Reporting, a BIG-IP analytics capability; availability varies by license/release. |
| 301a | Former exam for LTM architecture, setup and deployment; current availability is unconfirmed. |
| 301b | Former exam for LTM maintenance and troubleshooting; current availability is unconfirmed. |
| F5-CA BIG-IP | F5 Certified Administrator, BIG-IP; it was listed as a former 301a prerequisite. |
| beta exam | A time-limited assessment trial; the identified LTM component beta window has elapsed. |
| production exam | A scored public assessment; current replacement route has not been confirmed here. |
| prerequisite | An issuer-defined credential/condition required before a route step; verify current status. |
| scaled score | Vendor-transformed reported score, not a raw percentage correct. |
| release baseline | The specific BIG-IP version whose behavior and exam objectives are being discussed. |
| configuration backup | A recoverable saved configuration taken before a change. |
| troubleshooting | Isolating a fault by layer using observations and changing one variable at a time. |

<!-- # Places to learn -->

## Places to learn

This curated list is not a complete list of preparation resources.

- [301a blueprint](https://techdocs.f5.com/dam/f5/kb/global/solutions/k29900360/Exam301a_BluePrint.pdf) and [301b issuer page](https://education.f5.com/certification/big-ip-ltm-specialist-maintain-and-troubleshoot-301b) — **about 2–4 hours** to review the version-labeled objectives (library estimate; no current course duration verified).
- [LTM beta blueprint](https://support.education.f5.com/hc/en-us/articles/47143630730267-F5-Certified-Technology-Specialist-BIG-IP-LTM-BETA-Blueprint) — historical evidence only; beta window elapsed.

**VERIFY CURRENT** product releases, component prerequisites, course access and exam scheduling with F5 before relying on volatile details.

**Review status:** review-required. No F5 portal purchase, paid enrollment, product, lab, practice test or exam appointment was accessed.
