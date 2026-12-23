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

## Key terms

| Term | Study use |
|---|---|
| Objective domain | Issuer-defined grouping of required knowledge or performance. |
| Exam baseline | Software/platform version named by the issuer for this exam. |
| Observable evidence | A documented result, state or diagnostic that can support a decision. |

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
