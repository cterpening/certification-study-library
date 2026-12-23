---
exam_code: JN0-664
vendor_id: juniper
official_blueprint: https://networking-training.hpe.com/content/user_activity_info.aspx?id=14336
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# JN0-664 Juniper Networks Service Provider Routing and Switching, Professional (JNCIP-SP) Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The current HPE Juniper Networking [exam page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14336) is authoritative for this exam’s code and public objectives. The page exposes a registration route, but candidate-region availability was not tested. No lab or product behavior was validated.

**Exam contract:** The issuer identifies exam code **JN0-664**, requires **JNCIS-SP**, and lists software baseline **Junos OS 22.3**. Use the exact exam page for current format, duration, language and registration; do not assume a visible route means a local appointment is available.

> **About related items:** Neighboring levels and tracks are useful background but do not extend this exam’s published objectives. Check the exact prerequisite stated above.

## Objective map

| Official objective domain | Public objective outline |
|---|---|
| OSPF | Describe the concepts, operation, or functionality of OSPFv2 and OSPFv3: OSPF area types and operations Link-state advertisement (LSA) flooding through an OSPF multi-area network Designated router/backup designated router operation Shortest-path-first (SPF) algorithm Metrics, including external metric types Summarize and restrict routes Virtual links OSPFv2 vs. OSPFv3 Given a scenario, demonstrate knowledge of how to configure or monitor single-area or multi-area OSPF: Implement OSPF routing policy |
| IS-IS | Describe the concepts, operation, or functionality of IS-IS: IS-IS areas/levels and operations Label-switched path (LSP) flooding through an IS-IS multi- area network Designated intermediate system (DIS) operation SPF algorithm Metrics, including wide metrics Route summarization and route leaking Given a scenario, demonstrate knowledge of how to configure or monitor single-area or multi-area IS-IS: Implement IS-IS routing policy |
| BGP | Describe the concepts, operation, or functionality of BGP: BGP route selection process Next-hop resolution BGP attributes—concept and operation BGP communities Regular expressions Multipath Multihop Load balancing Advanced BGP options BGP route damping BGP flowspec Multiprotocol BGP Describe the concepts, operation, or functionality of BGP scaling mechanisms: Route reflection Given a scenario, demonstrate knowledge of how to configure or monitor BGP: Implement BGP routing policy |
| Class of Service (CoS) | Describe the concepts, operation, or functionality of Junos OS CoS: CoS processing on Junos OS devices CoS header fields Forwarding classes Classification Packet loss priority Policers Schedulers Drop profiles Rewrite rules Given a scenario, demonstrate knowledge of how to configure or monitor CoS. |
| IP Multicast | Describe the concepts, operation, or functionality of IP multicast: Components of IP multicast, including multicast addressing IP multicast traffic flow Any-source multicast (ASM) versus source-specific multicast (SSM) Reverse path forwarding (RPF)—concept and operation Internet Group Management Protocol (IGMP) Physical Interface Module (PIM) dense mode and sparse mode Rendezvous point (RP)—concept, operation, discovery, election Source-specific multicast (SSM)—requirements, benefits, address ranges Anycast rendezvous point (RP) Given a scenario, demonstrate knowledge of how to configure or monitor IGMP, PIM dense mode, or PIM sparse mode (including SSM): Implement IP multicast routing policy |
| Layer 3 VPNs | Describe the concepts, operation, or functionality of Layer 3 VPNs: Traffic flow—control and data planes Full mesh versus hub-and-spoke topology VPN-IPv4 addressing Route distinguishers Route targets Route distribution Site of origin Sham links Virtual routing and forwarding (VRF) table-label Next-generation multicast virtual private networks (MVPNs) Flow of control and data traffic in a MVPN Layer 3 VPN scaling IPv6 Layer 3 VPNs Layer 3 VPN Internet access options Given a scenario, demonstrate knowledge of how to configure or monitor the components of Layer 3 VPNs. Describe Junos OS support for carrier-of-carriers or inter-provider VPN models. |
| Layer 2 VPNs | Describe the concepts, operation, or functionality of BGP Layer 2 VPNs: Traffic flow—control and data planes Forwarding tables Connection mapping Layer 2 VPN network layer reachability information (NLRI) Route distinguishers Route targets Layer 2 VPN scaling Describe the concepts, operation, or functionality of LDP Layer 2 circuits: Traffic flow—control and data planes Virtual circuit label Autodiscovery (AD) Layer 2 interworking Describe the concepts, operation, or functionality of virtual private LAN service (VPLS): Traffic flow—control and data planes BGP VPLS label distribution LDP VPLS label distribution Route targets VPLS multihoming Site IDs Describe the concepts, operation, or functionality of EVPN: Traffic flow—control and data planes Media access control (MAC) learning and distribution Ethernet VPN (EVPN) multihoming BGP EVPN label distribution Given a scenario, demonstrate knowledge of how to configure, monitor, or troubleshoot Layer 2 VPNs: BGP Layer 2 VPNs LDP Layer 2 circuits EVPNs VPLS |

## How to study this map

For each objective domain, identify the required outcome, separate conceptual understanding from configuration or troubleshooting decisions, list observable evidence, and explain what would invalidate a proposed response. Product command syntax and feature support must be checked for the exact Junos/Apstra release and hardware family listed by the issuer. The map is an objective outline, not a validated configuration guide.

## Original paper exercise

A multi-area provider network needs traffic engineering, multicast, L2/L3 VPN and EVPN service changes. Build a service map linking routing protocols, CoS, multicast and VPN control/data planes; flag what needs a current release check.

**Answer check:** A good response links every objective domain to a decision or verification step, names assumptions and dependencies, and includes a safe stop or escalation condition. It does not treat a study scenario as a product test or reconstructed exam question.

## Known evidence gaps

The current issuer page identifies software baseline **Junos OS 22.3**; that exam baseline is not necessarily the newest product release. No conflicting current code was found in the examined current issuer page. Recheck the page and exam code before scheduling. Recommended training is described in HPE’s current curriculum, but course availability, price, language and access terms can change. No device, paid course, lab or exam appointment was accessed.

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
| [Official exam and objective page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14336) | Public HPE Juniper Networking issuer page with exam details and objectives. | About 20–40 minutes to annotate this map (library estimate). |
| [HPE Juniper Networking certification curriculum](https://learningportal.juniper.net/juniper/resources/documents/learning-paths/certification-paths-by-credential.pdf) | Public current curriculum lists pathway courses and durations; information is subject to change. | Official course durations total 11 days; course format, price and access can change. |
| [Recommended learning resources](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14336) | The issuer page names: Advanced Junos Service Provider Routing, Junos Layer 2 VPNs and Junos Layer 3 VPNs; the HPE curriculum lists 5 days, 3 days and 3 days respectively. | Course availability and delivery are volatile; verify the current page. |
| [Juniper TechLibrary](https://www.juniper.net/documentation/) | Official product documentation; select exact platform and release. It does not validate a command in your environment. | About 30–60 minutes to locate and annotate one relevant reference (library estimate). |
