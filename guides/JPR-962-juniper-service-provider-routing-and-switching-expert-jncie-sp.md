---
exam_code: JPR-962
vendor_id: juniper
official_blueprint: https://networking-training.hpe.com/content/user_activity_info.aspx?id=14337
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# JPR-962 Juniper Networks Service Provider Routing and Switching, Expert (JNCIE-SP) Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The current HPE Juniper Networking [exam page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14337) is authoritative for this exam’s code and public objectives. The page exposes a registration route, but candidate-region availability was not tested. No lab or product behavior was validated.

**Exam contract:** The issuer identifies exam code **JPR-962**, requires **JNCIP-SP**, and lists software baseline **Not specified on current overview**. Use the exact exam page for current format, duration, language and registration; do not assume a visible route means a local appointment is available.

> **About related items:** Neighboring levels and tracks are useful background but do not extend this exam’s published objectives. Check the exact prerequisite stated above.

## Objective map

| Official objective domain | Public objective outline |
|---|---|
| System Management and Monitoring | In a network that comprises a service provider network and multiple customer sites, a successful candidate will: Create, modify, and validate stateless control plane protection based on specific restrictions while ensuring that additional traffic is handled appropriately. Deploy, modify, and troubleshoot OP, event, and commit scripts to achieve precise behaviors. Implement and modify configurations to secure streaming telemetry data based on specific requirements and expected behaviors. Modify and validate SNMPv3 configurations to ensure communication and encryption is applied based on expected behavior. Implement and modify IPv4 and IPv6 traffic sampling. Configure local and remote system logging. |
| Core Technologies | In a network that comprises a service provider network and multiple customer sites, a successful candidate will: Create, modify, and troubleshoot various IS-IS configurations and adjacencies. Create, modify, and troubleshoot numerous routing policies to ensure that the proper routes are received and advertised between peers. Deploy BFD to detect failures. Create, modify, and troubleshoot various BGP configurations and adjacencies. Secure BGP sessions using advanced authentication methods. Use RIB groups to share routes between routing tables. Create, modify, and troubleshoot RSVP-signaled label-switched paths. Deploy and validate RSVP-signaled label-switched path protection. Create, modify, and troubleshoot LDP-signaled label-switched paths in a mixed core environment. Modify and troubleshoot administrative groups for label-switched paths. Create, modify, and troubleshoot various segment routing over MPLS configurations and settings. Implement LDP and segment routing domain interconnection. Classify, prioritize, and modify traffic based on specific requirements to ensure consistent handling throughout the network. |
| Edge Services | In a network that comprises a service provider network and multiple customer sites, a successful candidate will: Configure and modify interprovider VPN solutions being used in the service provider network. Ensure that remote CE devices can communicate with peer sites using various PE-to-CE routing protocols. Configure, verify, and troubleshoot a hub-and-spoke Layer 3 VPN. Configure, verify and troubleshoot Internet access for Layer 3 VPNs. Filter VPN routes that are received by PE devices. Configure, verify, and troubleshoot a BGP-signaled VPLS to provide Layer 2 connectivity between multiple customer sites. Configure, verify, and troubleshoot an LDP-signaled VPLS to provide Layer 2 connectivity between multiple customer sites. Configure, verify, and troubleshoot a VLAN-aware EVPN to provide Layer 2 connectivity between multiple customer sites. Configure, verify, and troubleshoot a VLAN-based EVPN to provide Layer 2 connectivity between multiple customer sites. Use a policer to limit broadcast, unknown unicast, and multicast traffic. Implement various MAC learning security features. |

## How to study this map

For each objective domain, identify the required outcome, separate conceptual understanding from configuration or troubleshooting decisions, list observable evidence, and explain what would invalidate a proposed response. Product command syntax and feature support must be checked for the exact Junos/Apstra release and hardware family listed by the issuer. The map is an objective outline, not a validated configuration guide.

## Original paper exercise

For a provider lab-style design, order evidence checks across system management, IS-IS/BGP/MPLS/segment routing, L2/L3 VPNs, VPLS/EVPN, multicast, CoS and edge policies. This is a paper map, not a lab result.

**Answer check:** A good response links every objective domain to a decision or verification step, names assumptions and dependencies, and includes a safe stop or escalation condition. It does not treat a study scenario as a product test or reconstructed exam question.

## Known evidence gaps

The current issuer overview does not specify an exact software baseline; do not substitute the newest release or a neighboring lab’s baseline. No conflicting current code was found in the examined current issuer page. Recheck the page and exam code before scheduling. Recommended training is described in HPE’s current curriculum, but course availability, price, language and access terms can change. No device, paid course, lab or exam appointment was accessed.

## Applied learning and worked example

**Public scope recheck (December 31, 2026):** Current issuer overview confirms six-hour English practical assessment, JNCIP-SP prerequisite. Public regional schedule showed remote-proctored sessions; exact software baseline and actual booking remain unverified. Sources: [HPE exam booking information](https://networking-training.hpe.com/content/user_activity_info.aspx?id=11414), [MPLS overview](https://networkingdocs.hpe.com/documentation/us/en/software/junos/mpls/topics/topic-map/mpls-overview.html), [LDP overview](https://networkingdocs.hpe.com/documentation/us/en/software/junos/mpls/topics/topic-map/ldp-overview.html), [BFD failure detection](https://networkingdocs.hpe.com/documentation/us/en/software/junos/high-availability/topics/topic-map/bfd.html), [VRF route separation](https://networkingdocs.hpe.com/documentation/us/en/software/junos/vpn-l3/topics/topic-map/l3-vpns-routes-vrf-tables.html), [Routing instances](https://networkingdocs.hpe.com/documentation/us/en/software/junos/vpn-l3/topics/topic-map/l3-vpns-routing-instances.html), [basic MPLS L3 VPN example](https://networkingdocs.hpe.com/documentation/us/en/software/junos/vpn-l3/topics/example/mpls-vpn-layer3.html), [MAC-VRF overview](https://www.juniper.net/documentation/us/en/software/junos/evpn/topics/concept/mac-vrf-routing-instance-overview.html), [EVPN types guide](https://www.juniper.net/documentation/us/en/software/junos/evpn/evpn.pdf#page=72), [Commit protection](https://networkingdocs.hpe.com/documentation/us/en/software/junos/cli/topics/topic-map/junos-configuration-commit.html), [control-plane filter rationale](https://networkingdocs.hpe.com/documentation/us/en/software/jvd/jvd-3-stage-datacenterdesign-with-juniper-apstra/junos_os_configuration_overview.html), [BGP troubleshooting](https://networkingdocs.hpe.com/documentation/us/en/software/junos/bgp/topics/topic-map/troubleshooting-bgp-sessions.html), [CoS concept](https://networkingdocs.hpe.com/documentation/us/en/software/junos/cos-security-devices/topics/concept/cos-security-understanding.html).

In an authorized fictional lab, a provider carries two customers whose branches use overlapping private address ranges. Draw provider core (P), provider edge (PE), customer edge (CE), and per-customer routing instances, with synthetic links and intended route permissions. First validate management, logging, BFD/IS-IS and BGP reachability; note that a physical link may remain up while a downstream path fails. Build an MPLS LSP evidence map from ingress to egress rather than confuse label exchange with IP reachability. Compare LDP following existing routing reachability, RSVP-signaled traffic engineering and segment-routing intent; for a mixed edge/core network document exact interworking point and confirm tested platform/version before lab configuration. Examine consistent route export/import, distinct RD for overlapping prefixes and intentional route targets to keep customer membership isolated. For a hub/spoke service, define which spokes may reach each other through the hub and an explicit no-direct-route test. Test customer traffic forwarding both directions, including expected service under simulated link failure, and verify no cross-VPN leakage. For L2 services compare VPLS and EVPN signaling models; check VLAN/MAC reachability, BUM policing and intended bridge isolation separately. Verify class mapping and queue behavior under congestion, secure telemetry and confirm independent local and remote logs. Where the public objective states several protocols but not version, use version-matched references and never pass a paper analysis off as real JNCIE experience.

## Scenario checks and exam distinctions

Original learning questions, not real or recalled exam items.

1. An IS-IS adjacency's interface remains Up while the downstream path has failed. What role does BFD play?

    **Answer:** When configured and supported, BFD detects path liveness failures and informs a routing client faster than relying solely on interface state or protocol timeouts. It does not itself choose the replacement route; verify failover separately.

2. Core PE loopbacks are IP-reachable, yet a customer service requiring MPLS fails. Which boundary do you check next?

    **Answer:** Validate expected LSP and label state across the intended ingress/egress paths, then the VPN route and label-to-service context. IP reachability alone is not proof of transported customer forwarding.

3. In a migration, old edge routers support LDP but not segment routing. What distinguishes coexistence from a feature assumption?

    **Answer:** Document the interoperable transport edge and verify platform/release support for the chosen mechanism (e.g., documented LDP tunneling across an SR-TE core). Confirm label and forwarding behavior at that boundary in a controlled lab; do not assume a flag upgrades the legacy router.

4. Two different customers advertise 10.0.0.0/24. Can changing a route target alone make their VPN NLRIs unique?

    **Answer:** No. The route distinguisher differentiates otherwise identical VPN prefixes; route targets and associated policies govern which routing instances import/export routes. Test isolation and allowed communication.

5. A hub-and-spoke VPN has imported spoke A routes into spoke B directly when policy says inter-spoke communication must flow through the hub. What should you inspect?

    **Answer:** Inspect export/import targets and route policy for both spokes and the hub, expected forwarding path and negative direct-connectivity test. Don't remove all filters to restore connectivity.

6. An EVPN L2 service loses broadcast delivery but has a valid MAC learning entry for one host. Why are these distinct observations?

    **Answer:** Known endpoint reachability and BUM distribution use different forwarding state. Verify VLAN/instance membership, expected remote replication paths, BUM policing and endpoint isolation; a learned MAC alone doesn't prove the flood path.

7. Forwarding recovered after a link failure, but some latency-sensitive customer traffic now violates targets. Which evidence is missing?

    **Answer:** Queue mappings, link capacity, shaping/scheduling and measured delay/loss during failover/contended conditions; a recovered control-plane adjacency is not equivalent to restored service performance.

8. Remote telemetry stopped after management hardening while routes remained healthy. How do you verify the fix?

    **Answer:** Check expected authenticated/encrypted management session, authorized control-plane policy and collector/network reachability; confirm actual delivery at collector and local fallback logs. Preserve intended denied traffic rather than broadly permit access.

## Key terms

| Term | Study use |
|---|---|
| Objective domain | Issuer-defined grouping of required knowledge or performance. |
| Exam baseline | Software/platform version named by the issuer for this exam. |
| Observable evidence | A documented result, state or diagnostic that can support a decision. |
| Route distinguisher | Separates otherwise identical VPN route identities. |
| Route target | Policy attribute used for VPN import/export membership. |
| MPLS label | Forwarding identifier for a label-switched path/service. |
| LSP | Label-switched path with distinct control-plane/forwarding evidence. |
| RPF | Source-reachability-based expected upstream path check. |
| BUM traffic | Broadcast, unknown-unicast and multicast traffic; requires deliberate replication control. |

## Readiness checklist

- [ ] Explain the published concepts and identify what evidence would confirm their behavior.
- [ ] Identify version, platform, prerequisite and access assumptions before applying a procedure.
- [ ] Distinguish paper reasoning from an authorized, version-matched lab result.
- [ ] Recheck current exam identity, code, format, software baseline, prerequisite and booking route.

## Places to learn

This curated starting list is not a complete list of learning resources. Verify course access, price and current versions before use.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam and objective page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14337) | Public HPE Juniper Networking issuer page with exam details and objectives. | About 20–40 minutes to annotate this map (library estimate). |
| [HPE Juniper Networking certification curriculum](https://learningportal.juniper.net/juniper/resources/documents/learning-paths/certification-paths-by-credential.pdf) | Public current curriculum lists pathway courses and durations; information is subject to change. | Bundle terms and current lab scheduling require HPE portal verification. |
| [Recommended learning resources](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14337) | The issuer page names: JNCIE-SP Self-Study Bundle; HPE lists it On-Demand. The six-hour practical exam page describes multiple vMX routers and protocols, policies, VPNs, multicast and CoS. | Course availability and delivery are volatile; verify the current page. |
| [Juniper TechLibrary](https://www.juniper.net/documentation/) | Official product documentation; select exact platform and release. It does not validate a command in your environment. | About 30–60 minutes to locate and annotate one relevant reference (library estimate). |
