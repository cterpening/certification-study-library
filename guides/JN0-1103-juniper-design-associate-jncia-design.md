---
exam_code: JN0-1103
vendor_id: juniper
official_blueprint: https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# JN0-1103 Juniper Design Associate (JNCIA-Design) Study Guide

> **Independent AI-assisted resource — limited guide, review required.** HPE's [current Design Associate exam page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353) defines the objective map. This guide helps structure requirements and trade-offs; it does not prescribe a universal architecture, capacity, SKU or production design. No customer design or lab was performed.

**Exam contract:** JN0-1103; no prerequisite; Pearson VUE; 90 minutes, 65 multiple-choice questions, English. JN0-1103 replaced JN0-1102 in October 2023. The HPE framework places Design Associate in an additional-course category, while its current exam overview still exposes objectives and exam registration. Confirm current regional availability.

> **About related items:** Prerequisites and neighboring credentials provide context, but they do not extend this exam’s published objective scope.

## Objective map

| Official domain | Published scope |
|---|---|
| Customer Network Design Requirements | Lifecycle, proposal boundaries, greenfield/brownfield, top-down design, capacity and product roles |
| Securing the Network | General, data-center and campus-WAN security, zero trust and SASE |
| Network Management or Reliability | Resilience, link/device redundancy, ESI LAG, SRX redundancy, virtual chassis, automation and management strategy |
| Campus and Branch LAN Design | Modular wired LAN, subnet/VLAN, access control, EVPN-VXLAN, oversubscription, WLAN requirements/RF/coverage |
| Campus and Branch WAN Design | Connectivity, performance, VPN, HA, SD-WAN devices, assurance and intersite connectivity |
| Data Center Network Design | Traffic patterns, fabric architecture, IP fabric, spine/leaf, underlay/overlay, routing and scale |

## Start with requirements and boundaries

A design begins with business outcomes, constraints and ownership—not a product list. Capture user/device populations, application flows, locations, availability targets, security boundaries, growth assumptions, environmental limits and migration windows. Separate known facts from assumptions. A proposal should state what is included, excluded and dependent on customer-provided information.

For greenfield work, the design has more freedom but fewer operational baselines. For brownfield work, inventory current topology, failure history, configurations and contracts before choosing a migration path. Capacity planning must show workload, busy-hour assumptions, growth horizon and headroom; a number without a denominator or time window is not a capacity model.

**Decision example:** If wireless coverage is poor only in a high-density room, distinguish coverage from capacity and interference. Collect RF and client-density requirements before adding APs or increasing transmit power.

**Failure mode:** Picking a platform because it supports a feature while ignoring scale, environment, operations or migration constraints.

## Security, reliability and management

Security design spans identity, segmentation, enforcement and monitoring. Zero trust is a design principle that requires explicit access decisions; SASE is a service architecture, not a single control. Map where identity is evaluated, where traffic is inspected and what happens when an upstream service is unavailable. Product capability claims need current product and entitlement evidence.

Reliability begins with failure domains. Link redundancy does not cover device, power, control-plane or site failure. Compare campus redundancy, ESI LAG, virtual chassis and SRX HA against the failures they address. Management design should separate production and management traffic where appropriate, preserve configuration backups and provide a safe remote console path. Automation can reduce repeatable toil but adds identity, change-control and rollback requirements.

**Safe check:** Build a failure matrix with component, dependent service, expected failover, detection signal and recovery action. Review it with the stated availability target before selecting a topology.

## Campus and branch LAN/WAN

Modular campus designs organize access, aggregation and core functions while balancing simplicity, scale and failure isolation. VLAN/subnet boundaries, access control and EVPN-VXLAN choices should follow traffic and operational requirements. Oversubscription is a ratio between offered downstream capacity and upstream capacity; state which links and traffic assumptions form the numerator and denominator.

Wireless design requires business and technical requirements, device types, RF modeling, coverage patterns, co-channel contention, secondary coverage and possible location use. A floor plan and AP count alone do not prove coverage or capacity; validate with a site survey or authorized design method.

WAN choices compare connectivity, performance, VPN, HA and SD-WAN behavior. Active/active and active/passive designs have different traffic and failover assumptions. An assurance model must define what is measured and what action follows degraded performance. For intersite connectivity, document underlay reachability, overlay/security intent and failure behavior independently.

## Data center and IP fabric

Data-center design starts with traffic patterns, workload placement, east-west/west-east demands, environmental constraints and growth. Spine/leaf is one IP-fabric approach; underlay routing provides reachability while overlays can provide tenant segmentation. Choose protocols and scaling dimensions based on requirements and operational skill, not a memorized topology.

Capacity and scale estimates should include port speeds, oversubscription, failure headroom, route/MAC scale, latency and growth. Validate product-specific limits against current datasheets and design guidance. This guide does not prescribe a Juniper SKU or numeric scale target.

**Readiness checks:** Turn an ambiguous request into measurable requirements; identify assumptions and proposal boundaries; map security and failure domains; compare campus LAN/WLAN/WAN options; calculate a clearly defined oversubscription ratio; and sketch an IP-fabric underlay/overlay with a testable failure case.


## Applied learning and practical examples

### Worked design: campus refresh and a constrained WAN

The [JNCIA-Design outline](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353) connects requirements to security, reliability, campus, WAN and data center. Build a requirement trace from business outcome to technical constraint, measurable acceptance and owner. In a hypothetical branch, 24 access ports at 1 Gbit/s share two 10 Gbit/s uplinks. Simple offered-port capacity ratio is 24:20 or 1.2:1 under both links, and 24:10 or 2.4:1 with one surviving. This is not measured throughput or proof that all flows distribute evenly. Document busy-hour traffic, path capacity, failure and growth.

In wireless design, signal coverage, client density, interference, roaming and application latency are distinct. A dense classroom with strong signal can be overloaded. Collect client counts, channel utilization and workload patterns before proposing extra APs. WAN design considers site transport, secure access, local internet dependencies and application performance. A tunnel can encrypt traffic but does not by itself demonstrate availability or latency.

Map management/user planes independently. Identity controls, segmentation, policy enforcement and monitoring answer different requirements. Dual uplinks can share the same switch or power source. For a data center, confirm underlay routing and overlay reachability independently using the [EVPN-VXLAN documentation](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html). A brownfield change must preserve existing application flows, identity dependencies and rollback. A greenfield estimate may need testing because there is no measured baseline.

### Paper lab

A customer needs a campus refresh for 500 staff, guests and telephony. Draw two candidate designs, state busy-hour and failure assumptions, identify each dependency and expected denial path, specify management access and rollout/rollback. Do not claim performance without a site survey and measurements; **VERIFY CURRENT** exact support and licensing.

## Scenario checks and exam distinctions

Original study questions, not recalled exam items.

### Knowledge checks

1. 24 one-Gbit access ports share two 10-Gbit uplinks. What are normal and single-link ratios?
2. Two links terminate on the same switch. Which fault remains shared?
3. Strong Wi-Fi signal but poor performance in a crowded classroom: first measure?
4. Greenfield site has no traffic history. What must the proposal distinguish?
5. Brownfield upgrade must keep network authentication. Which change artifacts matter?
6. An encrypted VPN is connected. Does that establish latency and availability?
7. Why cannot a healthy EVPN route compensate for unreachable VTEPs?
8. Why not treat a preferred SKU as the customer requirement?

### Answer checkpoints

1. 1.2:1 and 2.4:1 respectively, an offered-capacity model rather than measured app throughput.
2. The upstream switch, its power/control path and other shared dependencies.
3. Concurrency, channel utilization/interference, application demand and RF observations. Distinguish capacity from coverage.
4. Estimated workload and growth assumptions versus actual measured facts, along with acceptance tests.
5. Current dependencies, service mappings, staged change, owner, rollback and verification.
6. No. Validate transport metrics, failure behavior and application response separately.
7. The underlay must carry the overlay traffic; verify transport and MTU.
8. Translate needs into measurable outcomes, then validate capability, scale, support and operational cost.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| [Greenfield](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353) | New design without an existing deployment baseline. |
| [Brownfield](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353) | Design or migration constrained by installed systems. |
| [Top-down design](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353) | Begin with business/application requirements and derive technology needs. |
| [Zero trust](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353) | Explicitly evaluate access rather than trusting network location alone. |
| [SASE](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353) | Secure access service edge architecture combining network/security services. |
| [ESI LAG](https://www.juniper.net/documentation/us/en/software/junos/evpn/topics/concept/evpn-multihoming-overview.html) | EVPN multihoming pattern for a shared Ethernet segment. |
| [Virtual chassis](https://www.juniper.net/documentation/us/en/software/junos/virtual-chassis/topics/concept/virtual-chassis-overview.html) | Multi-device campus operation model with platform constraints. |
| [Oversubscription](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353) | Defined ratio comparing offered downstream and upstream capacity. |
| [Co-channel contention](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353) | Airtime competition among radios sharing a channel. |
| [Active/active HA](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353) | Both paths/nodes carry traffic under a stated distribution model. |
| [Underlay](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html) | Routed foundation that provides reachability for a fabric. |
| [Overlay](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html) | Logical network built over underlay transport. |
| [Spine/leaf](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353) | Fabric topology with leaf access and spine interconnection roles. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to use every item.

| Resource | Access | Estimated time |
|---|---|---|
| [Official JN0-1103 objectives](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14353) | Free public page | About 25–40 minutes |
| [Juniper Networks Design Fundamentals On-Demand](https://learningportal.juniper.net/juniper/user_activity_info.aspx?id=13728) | Paid listing; 3 days, labs and 365-day access advertised; verify regional terms | 3 days as listed |
| [Juniper Design Fundamentals course outline](https://learningportal.juniper.net/juniper/resources/documents/course_descriptions/datasheets/Juniper%20Networks%20Design%20Fundamentals%20%28JNDF%29.pdf) | Public course description | About 30–60 minutes |
| [Junos EVPN-VXLAN documentation](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html) | Free public technical docs | About 2–4 hours for selected design concepts |
| [Juniper certification curriculum](https://learningportal.juniper.net/juniper/resources/documents/learning-paths/certification-paths-by-credential.pdf#page=24) | Public curriculum map | About 20–30 minutes |

**Scope gap:** The public objectives enumerate design considerations but do not publish universal sizing values, required architectures or product selections. Real designs need current requirements, validated vendor limits, site data and qualified review. No architecture has been tested or endorsed.
