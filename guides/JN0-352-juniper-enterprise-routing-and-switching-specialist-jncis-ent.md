---
exam_code: JN0-352
vendor_id: juniper
official_blueprint: https://networking-training.hpe.com/content/user_activity_info.aspx?id=14355
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# JN0-352 Juniper Networks Enterprise Routing and Switching, Specialist (JNCIS-ENT) Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The current HPE Juniper Networking [exam page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14355) is authoritative for this exam’s code and public objectives. The page exposes a registration route, but candidate-region availability was not tested. No lab or product behavior was validated.

**Exam contract:** The issuer identifies exam code **JN0-352**, requires **JNCIA-Junos**, and lists software baseline **Junos 23.1**. Use the exact exam page for current format, duration, language and registration; do not assume a visible route means a local appointment is available.

> **About related items:** Neighboring levels and tracks are useful background but do not extend this exam’s published objectives. Check the exact prerequisite stated above.

## Objective map

| Official objective domain | Public objective outline |
|---|---|
| Layer 2 Switching or VLANs | Identify the concepts, operations, or functionalities of Layer 2 switching for the Junos OS: Bridging components Frame processing Describe the concepts, benefits, or functionalities of VLANs: Ports Tagging Native VLANs and voice VLANs Inter-VLAN routing Demonstrate knowledge how to configure, monitor, or troubleshoot Layer 2 switching or VLANs: Interfaces and ports VLANs Inter-VLAN routing |
| Spanning Tree | Describe the concepts, benefits, operations, or functionalities of the Spanning Tree Protocol (STP): STP and Rapid Spanning Tree Protocol (RSTP) concepts Port roles and states Bridge Protocol Data Units (BPDUs) Convergence and reconvergence Demonstrate knowledge how to configure, monitor, or troubleshoot Spanning Tree: STP RSTP |
| Layer 2 Security | Identify the concepts, benefits, or operations of various Layer 2 protection or security features: BPDU, loop or root protection Port security, including MAC limiting, DHCP snooping, Dynamic ARP inspection (DAI) or IP source guard MACsec Storm control Identify the concepts, benefits, or operations of Layer 2 firewall filters: Filter types Processing order Match criteria and actions Demonstrate knowledge how to configure, monitor, or troubleshoot Layer 2 security: Protection Port security Storm control Firewall filter configuration and application |
| Protocol Independent Routing | Identify the concepts, operations, or functionalities of various protocol-independent routing components: Static, aggregate, and generated routes Martian addresses Routing instances, including routing information base (RIB) groups Load balancing Filter-based forwarding Demonstrate knowledge how to configure, monitor, or troubleshoot various protocol-independent routing components: Static, aggregate, and generated routes Load balancing Filter-based forwarding |
| OSPF | Describe the concepts, operations, or functionalities of OSPF: Link-state database OSPF packet types Router ID Adjacencies and neighbors Designated router (DR) and backup designated router (BDR) OSPF area and router types Realms Link-state advertisement (LSA) packet types Demonstrate knowledge how to configure, monitor, or troubleshoot OSPF: Areas, interfaces, and neighbors Additional basic options Routing policy application Troubleshooting tools (ping, traceroute, traceoptions, show commands, logging) |
| IS-IS | Describe the concepts, operations, or functionalities of IS-IS: Link-state database IS-IS Protocol Data Units (PDUs) Type, length, and values (TLVs) Adjacencies and neighbors Levels and areas Designated intermediate system (DIS) Metrics Demonstrate knowledge of how to configure, monitor, or troubleshoot IS-IS: Levels, interfaces, and adjacencies Additional basic options Routing policy application Troubleshooting tools (ping, traceroute, traceoptions, show commands, logging) |
| BGP | Describe the concepts, operations, or functionalities of BGP: BGP basic operation BGP message types Attributes Route/path selection process Internal and external BGP (IBGP and EBGP) functionality and interaction Demonstrate knowledge of how to configure, monitor, or troubleshoot BGP: Groups and peers Additional basic options Routing policy application Troubleshooting tools (ping, traceroute, traceoptions, show commands, logging) |
| Tunnels | Identify the concepts, requirements, or functionalities of IP tunneling: Tunneling applications and considerations Generic Routing Encapsulation (GRE) IP-IP Demonstrate knowledge of how to configure, monitor, or troubleshoot IP tunnels: GRE IP-IP Troubleshooting tools (ping, traceroute, traceoptions, show commands, logging) |
| High Availability | Identify the concepts, benefits, applications, or requirements for high availability in a Junos OS environment: Link aggregation groups (LAG) Redundant trunk groups (RTG) Virtual chassis Graceful restart Graceful Routing Engine switchover (GRES) Nonstop active routing (NSR) Nonstop bridging (NSB) Bidirectional Forwarding Detection (BFD) Virtual Router Redundancy Protocol (VRRP) Unified In-Service Software Upgrade (ISSU) Demonstrate knowledge of how to configure, monitor, or troubleshoot high availability components: LAG and RTG Virtual chassis Graceful restart, GRES, NSB, and NSR VRRP ISSU Troubleshooting tools (traceoptions, show commands, logging) |

## How to study this map

For each objective domain, identify the required outcome, separate conceptual understanding from configuration or troubleshooting decisions, list observable evidence, and explain what would invalidate a proposed response. Product command syntax and feature support must be checked for the exact Junos/Apstra release and hardware family listed by the issuer. The map is an objective outline, not a validated configuration guide.

## Original paper exercise

For a multi-building enterprise, investigate a VLAN/EVPN incident that overlaps with an OSPF/BGP change and a CoS complaint. Build an evidence matrix for Layer 2, spanning tree, security, routing, BGP, tunnels and HA; identify rollback gates.

**Answer check:** A good response links every objective domain to a decision or verification step, names assumptions and dependencies, and includes a safe stop or escalation condition. It does not treat a study scenario as a product test or reconstructed exam question.

## Known evidence gaps

The current issuer page identifies software baseline **Junos 23.1**; that exam baseline is not necessarily the newest product release. HPE’s separate 2026 Technical Certification Exams PDF lists JN0-351 for JNCIS-ENT; the current exam-specific HPE activity page and its detailed exam flyer state JN0-352. This guide follows the exam-specific page and preserves the conflicting catalog document for recheck. Recommended training is described in HPE’s current curriculum, but course availability, price, language and access terms can change. No device, paid course, lab or exam appointment was accessed.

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
| [Official exam and objective page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14355) | Public HPE Juniper Networking issuer page with exam details and objectives. | About 20–40 minutes to annotate this map (library estimate). |
| [HPE Juniper Networking certification curriculum](https://learningportal.juniper.net/juniper/resources/documents/learning-paths/certification-paths-by-credential.pdf) | Public current curriculum lists pathway courses and durations; information is subject to change. | 2-day and 3-day On-Demand courses; current price/access can change. |
| [Recommended learning resources](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14355) | The issuer page names: Junos Enterprise Switching (2 days) and Junos Intermediate Routing (3 days); HPE curriculum says these are On-Demand. | Course availability and delivery are volatile; verify the current page. |
| [Juniper TechLibrary](https://www.juniper.net/documentation/) | Official product documentation; select exact platform and release. It does not validate a command in your environment. | About 30–60 minutes to locate and annotate one relevant reference (library estimate). |
