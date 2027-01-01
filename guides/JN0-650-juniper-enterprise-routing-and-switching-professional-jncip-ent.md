---
exam_code: JN0-650
vendor_id: juniper
official_blueprint: https://networking-training.hpe.com/content/user_activity_info.aspx?id=14356
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# JN0-650 Juniper Networks Enterprise Routing and Switching, Professional (JNCIP-ENT) Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The current HPE Juniper Networking [exam page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14356) is authoritative for this exam’s code and public objectives. The page exposes a registration route, but candidate-region availability was not tested. No lab or product behavior was validated.

**Exam contract:** The issuer identifies exam code **JN0-650**, requires **JNCIS-ENT**, and lists software baseline **Junos OS v25.2**. Use the exact exam page for current format, duration, language and registration; do not assume a visible route means a local appointment is available.

> **About related items:** Neighboring levels and tracks are useful background but do not extend this exam’s published objectives. Check the exact prerequisite stated above.

## Objective map

| Official objective domain | Public objective outline |
|---|---|
| Interior Gateway Protocols (IGPs) | Describe the concepts, operation, or functionality of IGPs OSPFv2 OSPFv3 Routing Policy Given a scenario, demonstrate knowledge of how to configure, troubleshoot, or monitor IGPs |
| BGP | Describe the concepts, operation, or functionality of BGP BGP route selection process Next hop resolution BGP attributes: concept and operation BGP communities Load balancing - multipath, multihop, forwarding table Network Layer Reachability Information (NLRI) families—inet, inet6 Advanced BGP options Given a scenario, demonstrate knowledge of how to configure, troubleshoot, or monitor BGP Implement BGP routing policy |
| IP Multicast | Describe the concepts, operation, or functionality of IP multicast Components of IP multicast, including multicast addressing IP multicast traffic flow Any-source multicast (ASM) vs. source-specific multicast (SSM) Reverse Path Forwarding (RPF)—concept and operation Internet Group Management Protocol (IGMP), IGMP snooping Protocol Independent Multicast (PIM) sparse-mode Rendezvous point (RP)—concept, operation, discovery, election Anycast RP Multicast Source Discovery Protocol (MSDP) Routing policy and scoping Given a scenario, demonstrate knowledge of how to configure, troubleshoot, or monitor IP multicast IGMP, PIM-SM (including SSM) Implement IP multicast routing policy |
| Ethernet Switching and Spanning Tree | Describe the concepts, operation or functionality of advanced Ethernet switching Filter-based VLANs Private VLANs Dynamic VLAN registration using MVRP Tunnel Layer 2 traffic through Ethernet networks Layer 2 tunneling using Q-in-Q and L2PT Given a scenario, demonstrate knowledge of how to configure, troubleshoot, or monitor advanced Ethernet switching Filter-based VLANs Dynamic VLAN registration using MVRP Tunnel Layer 2 traffic through Ethernet networks Layer 2 tunneling using Q-in-Q and L2PT Describe the concepts, operation, or functionality of advanced spanning tree protocols, including MSTP or VSTP. Given a scenario, demonstrate knowledge of how to configure, troubleshoot, or monitor MSTP or VSTP. |
| Layer 2 Authentication and Access Control | Describe the operation of various Layer 2 authentication or access control features Authentication process flow 802.1x - concepts and functionality MAC RADIUS Captive portal Server fail fallback Guest VLAN Considerations when using multiple authentication/access control methods Given a scenario, demonstrate how to configure, troubleshoot, or monitor Layer 2 authentication or access control. |
| IP Telephony Features | Describe the concepts, operation or functionality of features that facilitate IP telephony deployments Power over Ethernet (PoE) LLDP and LLDP-MED Voice VLAN Given a scenario, demonstrate how to configure, troubleshoot, or monitor features used to support IP telephony deployments. |
| Class of service (CoS) | Describe the concepts, operation, or functionality of Junos CoS for Layer 2/3 networks CoS processing on Junos devices CoS header fields Forwarding classes Classification Packet loss priority Policers Schedulers Drop profiles Shaping Rewrite rules Given a scenario, demonstrate knowledge of how to configure, troubleshoot, or monitor CoS for Layer 2 or 3 networks. |
| EVPN | Describe the concepts, operation, or functionality of Junos EVPN Route types (e.g., Type 1, 2 3) VXLAN Multi-homing (e.g., active route types) Given a scenario, demonstrate knowledge of how to configure, troubleshoot, or monitor EVPN. |

## How to study this map

For each objective domain, identify the required outcome, separate conceptual understanding from configuration or troubleshooting decisions, list observable evidence, and explain what would invalidate a proposed response. Product command syntax and feature support must be checked for the exact Junos/Apstra release and hardware family listed by the issuer. The map is an objective outline, not a validated configuration guide.

## Original paper exercise

A dual-stack enterprise must add multicast, EVPN multihoming and 802.1X while preserving QoS. Map each risk to IGP/BGP, multicast, switching, CoS and EVPN evidence before planning a change.

**Answer check:** A good response links every objective domain to a decision or verification step, names assumptions and dependencies, and includes a safe stop or escalation condition. It does not treat a study scenario as a product test or reconstructed exam question.

## Known evidence gaps

The current issuer page identifies software baseline **Junos OS v25.2**; that exam baseline is not necessarily the newest product release. No conflicting current code was found in the examined current issuer page. Recheck the page and exam code before scheduling. Recommended training is described in HPE’s current curriculum, but course availability, price, language and access terms can change. No device, paid course, lab or exam appointment was accessed.

## Applied learning and worked example

**Public scope recheck (December 31, 2026):** Current issuer overview confirms 65 multiple-choice questions, 90 minutes, English, Pearson VUE; no published weights. Version/platform applicability is issuer-specific. Sources: [OSPF monitoring](https://networkingdocs.hpe.com/documentation/us/en/software/junos/ospf/topics/topic-map/verifying-and-monitoring-ospf-configuration.html), [BGP troubleshooting](https://networkingdocs.hpe.com/documentation/us/en/software/junos/bgp/topics/topic-map/troubleshooting-bgp-sessions.html), [PIM sparse mode](https://networkingdocs.hpe.com/documentation/us/en/software/junos/multicast/topics/topic-map/mcast-pim-sparse-mode.html), [MSTP](https://networkingdocs.hpe.com/documentation/us/en/software/junos/stp-l2/topics/topic-map/spanning-tree-configuring-mstp.html), [Server fail fallback](https://networkingdocs.hpe.com/documentation/us/en/software/junos/user-access/topics/topic-map/server-fail-fallback.html), [LLDP/LLDP-MED](https://networkingdocs.hpe.com/documentation/us/en/software/junos/user-access/topics/topic-map/device-discovery-using-lldp-lldp-med.html), [CoS overview (security devices; concept only, not universal hardware support)](https://networkingdocs.hpe.com/documentation/us/en/software/junos/cos-security-devices/topics/concept/cos-security-understanding.html), [EVPN route type discussion, public guide page 72](https://www.juniper.net/documentation/us/en/software/junos/evpn/evpn.pdf#page=72).

A university's two fictional buildings connect through redundant L3 links. It needs campus IPv4/IPv6 reachability, a local wired voice network, a multicast lecture distribution group, and an EVPN extension for one service. Draw the underlay first and annotate OSPF link/cost and IPv4/IPv6 address-family intent; make sure endpoint loopbacks resolve before relying on BGP. Add an export/import policy matrix listing intended prefixes, community tags, which peer should receive them and a negative test for an unintended prefix. Use a paper data sample where the BGP session remains Established but a prefix is hidden; resolve the next hop and policy before comparing attributes. For multicast, identify receiver membership, source path/RP for ASM, and the incoming interface expected by RPF; test for delivery only on interested ports, not just a successful ping. Keep the 802.1X normal-success, credentials-rejected, no-response, and RADIUS-unavailable cases separate; do not bypass policy just to restore service. For voice, inspect physical power, discovery and tagged voice admission separately. For congestion, label markings, forwarding classes, egress queues, desired loss/jitter and exceptions; a rate cap is not a scheduling guarantee. For EVPN, record endpoint MAC/IP announcement, BUM replication membership and multihoming segment state before simulating a redundant link loss; if the expected route types or tenant isolation are wrong, stop and correct in authorized lab. This is configuration/troubleshooting reasoning for a written exam, not claimed platform testing.

## Scenario checks and exam distinctions

Original learning questions, not real or recalled exam items.

1. A point-to-point OSPF link is operational but neither router has a Full adjacency. What is the first evidence to compare?

    **Answer:** Inspect each endpoint's OSPF-enabled interface, area, address-family context and neighbor state; compare settings before changing route policy. Physical link up alone does not establish the routing adjacency.

2. An iBGP session is Established and a prefix is received but hidden. Why isn't a higher local preference the first fix?

    **Answer:** Verify next-hop reachability and import policy first. An unusable path does not become forwardable merely because a preference attribute is higher.

3. A multicast receiver has joined and the source is active, but packets arrive on the wrong incoming interface relative to the routing path to the source. Which evidence matters?

    **Answer:** Inspect the RPF route and expected upstream interface, PIM state and receiver membership. Don't mistake membership by itself for a valid upstream forwarding tree.

4. Two MSTP switches configured with the same region name disagree on which VLAN belongs to an instance. Is matching the name sufficient?

    **Answer:** No; revision and VLAN-to-instance mapping must also match. Compare these before reasoning about intra-region paths; verify loop-free forwarding for each intended VLAN.

5. A wired supplicant's credentials are rejected while another device reports RADIUS unreachable. Should the same fallback always apply?

    **Answer:** No. Denied credentials and unavailable authentication service are distinct states. Use the explicitly authorized reject and server-fail policies; restricted fallback must not grant broader access than approved.

6. A desk telephone powers up but its voice traffic lands on the data network. Where should troubleshooting focus?

    **Answer:** PoE only establishes power. Verify LLDP-MED network policy, voice VLAN configuration and tag handling, with handset compatibility and authentication context.

7. A voice flow classified correctly has excessive jitter only when the egress link is congested. Which layer of CoS needs inspection?

    **Answer:** Verify the queue mapping, scheduler service, congestion and downstream link capacity. Classification identifies traffic, not a guarantee that the queue gets timely service.

8. After an EVPN multihoming change, unicast endpoint advertisements remain visible but BUM traffic fails across two sites. Which route/state distinction is helpful?

    **Answer:** Check Type 3 multicast/BUM participant reachability and forwarding plus Type 1 multihoming Ethernet-segment state; Type 2 MAC/IP endpoint reachability alone does not prove the BUM path works.

## Key terms

| Term | Study use |
|---|---|
| Objective domain | Issuer-defined grouping of required knowledge or performance. |
| Exam baseline | Software/platform version named by the issuer for this exam. |
| Observable evidence | A documented result, state or diagnostic that can support a decision. |
| IGP | Interior gateway protocol that supplies routing within a domain. |
| BGP next hop | Forwarding address that must resolve for a path to be usable. |
| RPF | Reverse path forwarding check, separate from receiver membership. |
| MSTP | Tree instances organized by VLAN mapping and region rules. |
| EVPN | BGP-distributed Ethernet VPN reachability and service control plane. |
| CoS | Traffic classification, queues and scheduling for forwarding behavior. |

## Readiness checklist

- [ ] Explain the published concepts and identify what evidence would confirm their behavior.
- [ ] Identify version, platform, prerequisite and access assumptions before applying a procedure.
- [ ] Distinguish paper reasoning from an authorized, version-matched lab result.
- [ ] Recheck current exam identity, code, format, software baseline, prerequisite and booking route.

## Places to learn

This curated starting list is not a complete list of learning resources. Verify course access, price and current versions before use.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam and objective page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14356) | Public HPE Juniper Networking issuer page with exam details and objectives. | About 20–40 minutes to annotate this map (library estimate). |
| [HPE Juniper Networking certification curriculum](https://learningportal.juniper.net/juniper/resources/documents/learning-paths/certification-paths-by-credential.pdf) | Public current curriculum lists pathway courses and durations; information is subject to change. | Official course durations total 7 days; checkout, access and price can change. |
| [Recommended learning resources](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14356) | The issuer page names: Advanced Junos Enterprise Routing (5 days) and Advanced Junos Enterprise Switching (2 days); current curriculum lists both On-Demand. | Course availability and delivery are volatile; verify the current page. |
| [Juniper TechLibrary](https://www.juniper.net/documentation/) | Official product documentation; select exact platform and release. It does not validate a command in your environment. | About 30–60 minutes to locate and annotate one relevant reference (library estimate). |
