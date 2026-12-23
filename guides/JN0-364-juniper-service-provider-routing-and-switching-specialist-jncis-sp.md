---
exam_code: JN0-364
vendor_id: juniper
official_blueprint: https://networking-training.hpe.com/content/user_activity_info.aspx?id=14325
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# JN0-364 Juniper Networks Service Provider Routing and Switching, Specialist (JNCIS-SP) Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The current HPE Juniper Networking [exam page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14325) is authoritative for this exam’s code and public objectives. The page exposes a registration route, but candidate-region availability was not tested. No lab or product behavior was validated.

**Exam contract:** The issuer identifies exam code **JN0-364**, requires **JNCIA-Junos**, and lists software baseline **Junos OS 25.2**. Use the exact exam page for current format, duration, language and registration; do not assume a visible route means a local appointment is available.

> **About related items:** Neighboring levels and tracks are useful background but do not extend this exam’s published objectives. Check the exact prerequisite stated above.

## Objective map

| Official objective domain | Public objective outline |
|---|---|
| Protocol-Independent Routing | Identify the concepts, operation, or functionality of various protocol-independent routing components: Static, aggregate, and generated routes Martian addresses Routing instances, including routing information base (RIB) (also known as routing table) group Load balancing Filter-based forwarding Demonstrate knowledge of how to configure, monitor, or troubleshoot various protocol-independent routing components: Static, aggregate, and generated routes Load balancing Filter-based forwarding |
| Open Shortest Path First (OSPF) | Identify the concepts, operation, or functionality of OSPF: Link-state database OSPF packet types Router ID Adjacencies and neighbors Designated router and backup designated router OSPF area and router types Link-state advertisement (LSA) packet type Demonstrate knowledge of how to configure, monitor, or troubleshoot OSPF: Interfaces and neighbor Routing policy application Troubleshooting tools |
| Intermediate System to Intermediate System (IS-IS) | Identify the concepts, operation, or functionality of IS-IS: Link-state database IS-IS protocol data units (PDUs) Type, length, values (TLVs) Adjacencies and neighbors Levels and areas Designated intermediate system (DIS) Metrics Demonstrate knowledge of how to configure, monitor, or troubleshoot IS-IS: Interfaces and adjacencies Routing policy application Troubleshooting tools |
| Border Gateway Protocol (BGP) | Identify the concepts, operation, or functionality of BGP: BGP basic operation BGP message types Attributes Route/path selection process Internal and external BGP (IBGP and EBGP) functionality and interaction Demonstrate knowledge of how to configure, monitor, or troubleshoot BGP: Groups and peers Additional basic options Routing policy application |
| Layer 2 Bridging or VLANs | Identify the concepts, operation, or functionality of Layer 2 bridging for the Junos OS: Service provider switching platforms Bridging elements and terminology Frame processing Virtual Switches Provider bridging (Q-in-Q tunneling) Identify the concepts, benefits, or functionality of VLANs: Port modes Tagging Integrated Routing and Bridging (IRB)/li> Demonstrate knowledge of how to configure, monitor, or troubleshoot Layer 2 bridging or VLANs: Interfaces and ports VLANs IRB Provider bridging |
| Spanning-Tree Protocols | Identify the concepts, benefits, operation, or functionality of Spanning Tree Protocol and its variants: Spanning Tree Protocol (STP), Rapid Spanning Tree Protocol (RSTP), Multiple Spanning Tree Protocol (MSTP), and VLAN Spanning Tree Protocol (VSTP) concepts Port roles and states Bridge Protocol Data Units (BPDUs) Convergence and reconvergence Spanning-tree security Demonstrate knowledge of how to configure, monitor, or troubleshoot STP and its variants: Spanning-tree protocols (STP, RSTP, MSTP, VSTP) BPDU, loop and root protection |
| Multiprotocol Label Switching (MPLS) | Identify the concepts, operation, or functionality of MPLS CoS processing on Junos devices: MPLS terminology MPLS packet header End-to-end packet flow and forwarding Labels and the label information base MPLS and routing tables RSVP LDP Segment routing with MPLS Demonstrate knowledge of how to configure, monitor, or troubleshoot MPLS: MPLS forwarding RSVP-signaled LDP-signaled Label-Switched Paths (LSPs) Shortest path segment-routing LSPs |
| IPv6 | Identify the concepts, operation, or functionality of IPv6: Static routes Dynamic routing - OSPFv3, IS-IS, BGP IPv6 over IPv4 tunneling Demonstrate knowledge of how to configure, monitor, or troubleshooting IPv6. |
| Tunnels | Identify the concepts, requirements, or functionality of IP tunneling: Tunneling applications and considerations Generic routing encapsulation (GRE) Demonstrate knowledge of how to configure, monitor, or troubleshoot IP tunnels: GRE |
| High Availability | Identify the concepts, benefits, applications, or requirements of high availability: Link aggregation groups (LAGs) Graceful restart (GR) Graceful Routing Engine switchover (GRES) Nonstop bridging (NSB) Nonstop active routing (NSR) Bidirectional Forwarding Detection (BFD) Virtual Router Redundancy Protocol (VRRP) Demonstrate knowledge of how to configure, monitor, or troubleshoot high availability components: Link aggregation groups (LAG) GR, GRES, NSB, and NSR Bidirectional Forwarding Detection (BFD) VRRP |

## How to study this map

For each objective domain, identify the required outcome, separate conceptual understanding from configuration or troubleshooting decisions, list observable evidence, and explain what would invalidate a proposed response. Product command syntax and feature support must be checked for the exact Junos/Apstra release and hardware family listed by the issuer. The map is an objective outline, not a validated configuration guide.

## Original paper exercise

A provider edge incident affects OSPF/IS-IS reachability, MPLS forwarding, IPv6 tunnels and high availability. Separate control-plane evidence from service impact and make a staged triage worksheet.

**Answer check:** A good response links every objective domain to a decision or verification step, names assumptions and dependencies, and includes a safe stop or escalation condition. It does not treat a study scenario as a product test or reconstructed exam question.

## Known evidence gaps

The current issuer page identifies software baseline **Junos OS 25.2**; that exam baseline is not necessarily the newest product release. No conflicting current code was found in the examined current issuer page. Recheck the page and exam code before scheduling. Recommended training is described in HPE’s current curriculum, but course availability, price, language and access terms can change. No device, paid course, lab or exam appointment was accessed.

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
| [Official exam and objective page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14325) | Public HPE Juniper Networking issuer page with exam details and objectives. | About 20–40 minutes to annotate this map (library estimate). |
| [HPE Juniper Networking certification curriculum](https://learningportal.juniper.net/juniper/resources/documents/learning-paths/certification-paths-by-credential.pdf) | Public current curriculum lists pathway courses and durations; information is subject to change. | Official course durations are listed separately; verify registration, price and access. |
| [Recommended learning resources](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14325) | The issuer page names: Junos Intermediate Routing (3 days), Junos Service Provider Switching (2 days), Junos MPLS Fundamentals (3 days); current curriculum marks these On-Demand. | Course availability and delivery are volatile; verify the current page. |
| [Juniper TechLibrary](https://www.juniper.net/documentation/) | Official product documentation; select exact platform and release. It does not validate a command in your environment. | About 30–60 minutes to locate and annotate one relevant reference (library estimate). |
