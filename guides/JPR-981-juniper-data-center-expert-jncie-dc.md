---
exam_code: JPR-981
vendor_id: juniper
official_blueprint: https://learningportal.juniper.net/juniper/user_activity_schedule_info.aspx?activity=11411&id=185459
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# JPR-981 Juniper Data Center Expert (JNCIE-DC) Lab Preparation Guide

> **Independent AI-assisted resource — limited and dated lab-preparation guide, review required.** The available official objective flyer is dated February 2022 and lists vQFX 21.3, vSRX 20.2, vMX 20.4 and Apstra 4.0.2. HPE's October 2026 pathway still lists JNCIE-DC, but no newer JPR-981 blueprint or live lab image matrix was found. Do not treat this guide as a current simulator recipe.

**Exam contract:** JPR-981; prerequisite JNCIP-DC; six-hour hands-on lab, English, delivered by Juniper Networks. The official flyer spans Apstra-managed fabric, controllerless EVPN/VXLAN/DCI, security, CoS and management/monitoring. Confirm current registration and lab availability directly with the issuer.

> **About related items:** JNCIP-DC is the listed prerequisite. Other data-center credentials provide context, but they do not extend this lab’s published scope.

## Dated objective map

| Official domain | Published lab scope in the February 2022 flyer |
|---|---|
| Layer 3 Underlay | Build/troubleshoot IP fabric, filter advertised routes, use available links |
| Controllerless Overlay | BGP-signaled EVPN-VXLAN, homed endpoints, L2/L3 tenants, inter-tenant routing and multicast |
| Apstra-Managed Overlay | EBGP EVPN-VXLAN, multihoming, L3 tenants and inter-tenant routing under Apstra management |
| Data Center Interconnect | EVPN Type 2/5 between Apstra and controllerless fabrics, VXLAN stitching and unmanaged peer VNI identification |
| Security | Protect infrastructure/edge, restrict protocols/networks, monitor excessive traffic and spanning tree |
| Class of Service | Configure/troubleshoot server-facing leaf CoS |
| Management | Apstra tags/probes/anomalies/configlets; BFD; time/logging; streaming telemetry and SNMP |

## Prepare from outcomes, not remembered lab order

Begin by converting each requirement into a topology statement and a measurable result. Mark whether it is an underlay, overlay, DCI, security, CoS or management concern. Keep the dated platform version beside each practice task so that you do not mistake an older command or UI flow for a current recommendation.

For a fabric, document leaf/spine roles, underlay reachability, overlay endpoints and the failure domain of each link/device. The dated flyer separates controllerless and Apstra-managed overlay tasks; keep their control and configuration ownership distinct. For DCI, identify which EVPN route types or segments cross the boundary, what is isolated and what happens on failure. Validate route and MAC learning separately from physical connectivity.

**Failure mode:** Testing only that BGP sessions are established. A control session can be healthy while the expected EVPN route, next hop, VNI or forwarding behavior is absent.

## Apstra and controllerless patterns

Apstra-managed operation adds intent, rendered configuration and device state. The 2022 flyer specifically calls out route advertisement policy, custom tags, limiting configuration changes to Apstra, and using available links. Compare desired design, generated configuration and observed device/fabric state as separate artifacts. Before changing the design, identify whether the cause is incorrect intent, unsupported device/version, failed deployment or drift.

**Current-product conceptual references (Apstra 6.1; not evidence of JPR-981 exam implementation):** the current [anomaly documentation](https://www.juniper.net/documentation/us/en/software/apstra6.1/apstra-user-guide/topics/concept/anomalies-blueprint.html) describes blueprint intent, probes and deviations; the current [configlet guidance](https://www.juniper.net/documentation/us/en/software/apstra6.1/apstra-user-guide/topics/concept/configlets-design.html) warns that incorrectly scoped configlets can affect a design. The dated flyer identifies Apstra 4.0.2. No claim is made here that these current pages describe that exam image, its UI, deployment behavior or lab tasks beyond concepts named in the dated map.

Controllerless EVPN/VXLAN still depends on a consistent underlay, overlay control plane and device capabilities. Map each VNI/segment to its intended endpoints and route policy. **Current-product conceptual references only:** current Junos documentation describes [EVPN Type 5 stitching](https://www.juniper.net/documentation/us/en/software/junos/evpn/topics/task/configure-seamless-type5-stitching.html), while Apstra 6.1's [integrated DCI guide](https://www.juniper.net/documentation/us/en/software/apstra6.1/apstra-user-guide/topics/topic-map/integrated-dci.html) gives one release/model-specific example. The exam's Type 2/5 stitching and unmanaged peer VNI identification remain supported only by the dated February 2022 objective flyer; these modern references do not confirm the old lab's specific configuration, image or compatibility. For multihoming, examine Ethernet segment identity, designated-forwarder behavior and split-horizon assumptions in current product documentation without projecting them onto the exam stack.

**Decision example:** When two leaves can ping one another but a tenant segment is missing at one site, compare underlay route reachability, EVPN route advertisement/import and local VNI/bridge-domain mapping rather than rebuilding the whole fabric.

## Security, CoS and management

Security objectives should be translated into explicit trust boundaries and allowed flows. The dated scope includes access restriction, excessive-traffic logging and spanning-tree observation. Place enforcement where traffic crosses and retain management access during changes. CoS requires a chain from classification through forwarding class/queue to scheduler and observed traffic; a marking alone does not prove bandwidth or delay goals were met.

Management tasks include tags/probes and anomaly triggers, configlets, BFD link-failure detection, NTP, local/remote syslog, streaming telemetry on custom ports and SNMP. For every signal, identify what is monitored, threshold/condition, destination and response. During timed exercises, keep a ledger of requirements completed, evidence collected and unresolved dependencies. Never hide a failed check by broadening a policy or relaxing a class map.

**Safe check:** In an authorized lab that matches the intended versions, run one positive and one negative test for each service. Record topology, version, command/output and expected result. If your lab stack differs from the 2022 flyer, record the differences instead of claiming equivalence.

**Readiness checks — use the 2022 scope only:**

- A tenant is reachable in one fabric but not across the DCI. What evidence separates an underlay reachability fault from a missing EVPN route, VNI stitching problem or tenant import/export mismatch? A strong answer names the route and forwarding evidence to compare at each boundary.
- Apstra reports a deployed fabric while a leaf differs from the intended design. What artifacts do you compare before making a change? A strong answer distinguishes intent, rendered configuration, device state and deployment/drift evidence.
- A server-facing leaf marks traffic but the observed service misses its target. Which CoS stages and measurements do you inspect? A strong answer follows classification, forwarding class/queue, scheduler and observed traffic rather than treating the marking as proof of service.
- A link alarm fires but the fabric remains reachable. How do you distinguish BFD detection from end-to-end service health? A strong answer compares the monitored adjacency with route, endpoint and application evidence.

These are original study prompts, not recalled lab tasks. The answer cues name evidence categories from the dated flyer; they do not establish current commands or simulator behavior.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| [Apstra](https://www.juniper.net/documentation/product/us/en/apstra/) | Intent-based data-center fabric management platform. |
| [Layer 3 underlay](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html) | Routed fabric substrate and routing-policy boundary. |
| [Underlay](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html) | Routed foundation for fabric endpoint reachability. |
| [EVPN](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html) | BGP control plane used for Ethernet VPN services. |
| [VXLAN](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html) | Overlay encapsulation that carries tenant segments. |
| [VNI](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html) | VXLAN identifier for an overlay segment. |
| [DCI](https://www.juniper.net/content/dam/www/assets/flyers/us/en/data-center-expert-jncie-dc.pdf) | Data-center interconnect design between fabric/site domains. |
| [Ethernet segment](https://www.juniper.net/documentation/us/en/software/junos/evpn/topics/concept/evpn-multihoming-overview.html) | Shared attachment used by multihomed EVPN endpoints. |
| [Designated forwarder](https://www.juniper.net/documentation/us/en/software/junos/evpn/topics/concept/evpn-multihoming-overview.html) | Node selected to forward specific multihomed traffic. |
| [CoS](https://www.juniper.net/documentation/us/en/software/junos/cos/topics/concept/cos-overview.html) | Classification, queuing and scheduling treatment for traffic. |
| [Fabric intent](https://www.juniper.net/documentation/product/us/en/apstra/) | Desired fabric model against which deployment/state can be compared. |
| [Drift](https://www.juniper.net/documentation/product/us/en/apstra/) | Difference between intended and observed configuration/state. |
| [BFD](https://www.juniper.net/documentation/us/en/software/junos/bfd/topics/topic-map/bfd.html) | Bidirectional failure detection named for leaf/external link monitoring. |
| [Configlet](https://www.juniper.net/documentation/product/us/en/apstra/) | Apstra configuration construct named in the dated objective map. |
| [Route target](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html) | Policy attribute controlling route import/export scope. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to use every item.

| Resource | Access | Estimated time |
|---|---|---|
| [Official JPR-981 flyer](https://www.juniper.net/content/dam/www/assets/flyers/us/en/data-center-expert-jncie-dc.pdf) | Free public PDF; dated February 2022 | About 30–45 minutes |
| [JNCIE-DC Self-Study Bundle](https://learningportal.juniper.net/juniper/user_activity_info.aspx?id=EDU-JUN-WBT-SSB-JNCIE-DC) | Official listing; purchase terms apply; described as blueprint-based with lab access; regional terms vary | Issuer listing notes one-year lab access and reservations; prep time not specified |
| [Apstra documentation](https://www.juniper.net/documentation/product/us/en/apstra/) | Free public documentation | About 3–5 hours for selected fabric topics |
| [Junos EVPN-VXLAN documentation](https://www.juniper.net/documentation/us/en/software/junos/evpn-vxlan/index.html) | Free public documentation | About 3–5 hours for selected topics |
| [HPE Juniper certification path](https://networking-training.hpe.com/content/resources/documents/learning-paths/certification-paths-by-credential.pdf#page=18) | Public pathway document; October 2026 edition | About 20–30 minutes |

**Scope gap:** Objective detail and virtual stack are over four years old. Current live exam tooling, hardware/software versions, Apstra behavior and lab availability remain unverified. Use this as a dated study organizer only; no current lab equivalence, exam seat or full review is claimed.
