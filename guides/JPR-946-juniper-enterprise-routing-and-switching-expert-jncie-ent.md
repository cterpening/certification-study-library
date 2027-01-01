---
exam_code: JPR-946
vendor_id: juniper
official_blueprint: https://networking-training.hpe.com/content/user_activity_info.aspx?id=14357
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# JPR-946 Juniper Networks Enterprise Routing and Switching, Expert (JNCIE-ENT) Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The current HPE Juniper Networking [exam page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14357) is authoritative for this exam’s code and public objectives. The page exposes a registration route, but candidate-region availability was not tested. No lab or product behavior was validated.

**Exam contract:** The issuer identifies exam code **JPR-946**, requires **JNCIP-ENT**, and lists software baseline **vEX/vSRX 25.2R1; vMX 23.2R2**. Use the exact exam page for current format, duration, language and registration; do not assume a visible route means a local appointment is available.

> **About related items:** Neighboring levels and tracks are useful background but do not extend this exam’s published objectives. Check the exact prerequisite stated above.

## Objective map

| Official objective domain | Public objective outline |
|---|---|
| System Management and Monitoring | In an Enterprise network that comprises multiple enterprise devices deployed in multiple buildings, a successful candidate will: Configure, modify, and troubleshoot basic Junos system features including user accounts, authentication methods, configuration archival, and system logging. Create, modify, and validate stateless control plane protection based on specific restrictions while ensuring that additional traffic is handled appropriately. Deploy, modify, and troubleshoot OP, event, and commit scripts to achieve precise behaviors. Implement and modify configurations required to secure streaming telemetry data based on specific requirements and expected behaviors. Create, modify, and validate SNMP configurations to ensure communication and traps are sent based on specific events and activity. Configure and validate aggregated Ethernet interfaces. |
| Layer 2 Switching and Features | In an Enterprise network that comprises multiple enterprise devices deployed in multiple buildings, a successful candidate will: Configure, modify, and validate Ethernet Layer 2 interfaces to ensure proper handling of tagged and untagged traffic. Deploy, modify, and troubleshoot Layer 2 loop prevention using a spanning tree protocol given a set of behavioral requirements. Deploy and validate Layer 2 security features including BPDU protection, DHCP security, MAC limiting, as well as 802.1x authentication methods and behaviors. |
| Layer 3 Switching and Features | In an Enterprise network that comprises multiple enterprise devices deployed in multiple buildings, a successful candidate will: Create, modify, and troubleshoot various OSPF configurations and adjacencies. Create, modify, and troubleshoot various BGP configurations and adjacencies. Create, modify, and troubleshoot numerous routing policies to ensure that the proper routes are received, selected, and advertised between peers. Implement and modify configurations required to enable Internet access using NAT using an SRX Series device. Deploy and optimize multicast communication in various scenarios including EVPN environments. Implement and optimize multicast traffic delivery based on various PIM deployment scenarios including RP strategies and IGMP Snooping. |
| EVPN and Services | In an Enterprise network that comprises multiple enterprise devices deployed in multiple buildings, a successful candidate will: Configure, verify, and troubleshoot EVPN and VXLAN to establish communication between buildings given specific requirements. Configure, verify and troubleshoot a VLAN-aware or VLAN-based EVPN using the MAC-VRF instance type to provide Layer 2 connectivity between multiple buildings. Deploy, modify, and troubleshoot CRB or ERB EVPN-VXLAN topologies based on network requirements. Implement and validate ECMP load balancing and multihoming. |
| Class of Service (CoS) | In an Enterprise network that comprises multiple enterprise devices deployed in multiple buildings, a successful candidate will: Classify, prioritize, and modify traffic based on specific requirements to ensure consistent handling throughout the network. |

## How to study this map

For each objective domain, identify the required outcome, separate conceptual understanding from configuration or troubleshooting decisions, list observable evidence, and explain what would invalidate a proposed response. Product command syntax and feature support must be checked for the exact Junos/Apstra release and hardware family listed by the issuer. The map is an objective outline, not a validated configuration guide.

## Original paper exercise

A six-hour enterprise lab scenario spans system management, L2 controls, OSPF/BGP/NAT/multicast, EVPN services and CoS. Draft an objective-to-validation sequence and dependency map; do not attempt to recreate exam tasks.

**Answer check:** A good response links every objective domain to a decision or verification step, names assumptions and dependencies, and includes a safe stop or escalation condition. It does not treat a study scenario as a product test or reconstructed exam question.

## Known evidence gaps

The current issuer page identifies software baseline **vEX/vSRX 25.2R1; vMX 23.2R2**; that exam baseline is not necessarily the newest product release. No conflicting current code was found in the examined current issuer page. Recheck the page and exam code before scheduling. Recommended training is described in HPE’s current curriculum, but course availability, price, language and access terms can change. No device, paid course, lab or exam appointment was accessed.

## Applied learning and worked example

**Public scope recheck (December 31, 2026):** The current issuer overview confirms six-hour English practical assessment and JNCIP-ENT prerequisite, with vEX/vSRX 25.2R1 and vMX 23.2R2. The issuer public lab schedule displayed remote-proctored regional sessions; actual candidate booking and availability not established. Sources: [Current HPE lab registration information](https://networking-training.hpe.com/content/user_activity_info.aspx?id=EDU-JUN-CERT-EXAM-JNCIE-ENT), [Junos commit and rollback](https://networkingdocs.hpe.com/documentation/us/en/software/junos/cli/topics/topic-map/junos-configuration-commit.html), [HPE validated design, control-plane filter and storm control rationale](https://networkingdocs.hpe.com/documentation/us/en/software/jvd/jvd-3-stage-datacenterdesign-with-juniper-apstra/junos_os_configuration_overview.html), [MAC-VRF overview](https://www.juniper.net/documentation/us/en/software/junos/evpn/topics/concept/mac-vrf-routing-instance-overview.html), [OSPF monitoring](https://networkingdocs.hpe.com/documentation/us/en/software/junos/ospf/topics/topic-map/verifying-and-monitoring-ospf-configuration.html), [BGP troubleshooting](https://networkingdocs.hpe.com/documentation/us/en/software/junos/bgp/topics/topic-map/troubleshooting-bgp-sessions.html), [PIM sparse mode](https://networkingdocs.hpe.com/documentation/us/en/software/junos/multicast/topics/topic-map/mcast-pim-sparse-mode.html), [MSTP](https://networkingdocs.hpe.com/documentation/us/en/software/junos/stp-l2/topics/topic-map/spanning-tree-configuring-mstp.html), [CoS concepts](https://networkingdocs.hpe.com/documentation/us/en/software/junos/cos-security-devices/topics/concept/cos-security-understanding.html), [BGP EVPN route types guide](https://www.juniper.net/documentation/us/en/software/junos/evpn/evpn.pdf#page=72).

Practical rehearsal in an authorized isolated topology: two campus buildings, independent access segments, redundant uplinks, routing underlay and one synthetic EVPN application segment. Instead of memorizing command order, write an acceptance table: requirement, dependency, expected control plane, expected forwarding, negative test, rollback. Start with management reachability, config backup and authenticated management; apply a reversible control-plane change and verify authorized access and intended deny behavior before confirming. Verify aggregated Ethernet member state and frame tagging/untagging; prove loop prevention and intended access-edge security with valid/invalid endpoints, never disable safety on a real network. Build underlay adjacency and reachability; then examine BGP received/active/advertised routes and policy; if SRX NAT is needed, include a return path/service test. For EVPN identify which segment belongs to which tenant/VLAN/VNI and expected MAC/IP reachability, then test intended L2 communication and isolation across buildings. Decide whether routing is centralized or occurs at edge based on the network requirements; compare route/IRB behavior, failure domains and path selection. Test failure and recovery in the lab as separate stages: remove one redundant path, capture convergence and traffic loss, restore it, check that isolation still holds. Check multicast membership and RPF along the path. For CoS generate authorized synthetic congestion and compare queues, loss and jitter to a baseline. Capture expected and actual output per device. A successful commit is not the acceptance test. Practice with version-matched official docs; no lab results asserted.

## Scenario checks and exam distinctions

Original learning questions, not real or recalled exam items.

1. You're rehearsing a change to a remote management filter. What makes a confirmed commit useful?

    **Answer:** It creates a bounded rollback window if the change is broken. First keep a management recovery path, validate candidate config, verify approved management and protocol reachability, then confirm only after evidence passes.

2. An aggregate is up but one physical member is not actually forwarding. Which evidence demonstrates resilience?

    **Answer:** Aggregate and per-member operational state, intended link aggregation partner/membership and actual traffic during an isolated member failure/recovery. A working aggregate alone is insufficient.

3. An endpoint behind an edge switch is allowed by tagging but appears on the wrong VLAN; the network uses intended loop prevention and Layer 2 security. Which checks come before rebuilding EVPN?

    **Answer:** Check physical port mode, VLAN membership and tag translation if relevant, STP forwarding and endpoint authentication/security policy. Verify local correct admission before testing the overlay.

4. OSPF neighbors are Full, but remote prefixes are missing from a BGP neighbor's advertised routes. What do you compare?

    **Answer:** Expected local and remote prefixes, next-hop resolution, route eligibility and export policy results; separately inspect what is learned, selected and advertised.

5. A branch user's translated Internet traffic reaches an external synthetic service but return traffic fails. What is the acceptance criterion?

    **Answer:** Correct intended NAT/security-policy match and bidirectional forwarding with a verified translated/return path, while unintended traffic stays blocked. Configuration presence is not proof.

6. For several VLANs needing separate bridge tables in one EVPN instance, when is VLAN-aware MAC-VRF a reasonable choice?

    **Answer:** Where supported, VLAN-aware service can represent multiple VLANs with distinct bridge domains. Verify VLAN/VNI mappings, route-target membership, endpoint isolation and exact platform syntax; a single VLAN-based instance serves a different organization.

7. Two multihomed leaf paths are visible in the routing database. Is ECMP proven?

    **Answer:** No. Check installed forwarding next hops and their usability; observe authorized traffic distribution and failover in the lab. A control-plane entry and a working ECMP forwarding set are different.

8. Voice and bulk traffic meet targets with no contention, but fail with traffic added. What must change in the practice plan?

    **Answer:** Add controlled contention and measure queues, drops, delay/jitter and policy consistency along the path, compare against baseline, and check the egress scheduler and shaping assumptions before declaring success.

## Key terms

| Term | Study use |
|---|---|
| Objective domain | Issuer-defined grouping of required knowledge or performance. |
| Exam baseline | Software/platform version named by the issuer for this exam. |
| Observable evidence | A documented result, state or diagnostic that can support a decision. |
| Confirmed commit | Supported rollback safety mechanism if not confirmed within its configured window. |
| Underlay | Transport connectivity supporting the overlay. |
| IRB | Routed interface linking a bridged domain to layer-three routing. |
| EVPN route type | Control-plane advertisement with distinct purpose; endpoint reachability is not BUM membership. |
| Failure domain | Resources that share a possible disruption. |
| Acceptance test | Observable requirement-related evidence, not just a successful commit. |

## Readiness checklist

- [ ] Explain the published concepts and identify what evidence would confirm their behavior.
- [ ] Identify version, platform, prerequisite and access assumptions before applying a procedure.
- [ ] Distinguish paper reasoning from an authorized, version-matched lab result.
- [ ] Recheck current exam identity, code, format, software baseline, prerequisite and booking route.

## Places to learn

This curated starting list is not a complete list of learning resources. Verify course access, price and current versions before use.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam and objective page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14357) | Public HPE Juniper Networking issuer page with exam details and objectives. | About 20–40 minutes to annotate this map (library estimate). |
| [HPE Juniper Networking certification curriculum](https://learningportal.juniper.net/juniper/resources/documents/learning-paths/certification-paths-by-credential.pdf) | Public current curriculum lists pathway courses and durations; information is subject to change. | Bundle duration/availability varies; do not equate its listed sessions with personal study time. |
| [Recommended learning resources](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14357) | The issuer page names: JNCIE-ENT Certification Self-Study Bundle; HPE lists it On-Demand. Public bundle terms include lab/eBook content; current access terms must be rechecked. | Course availability and delivery are volatile; verify the current page. |
| [Juniper TechLibrary](https://www.juniper.net/documentation/) | Official product documentation; select exact platform and release. It does not validate a command in your environment. | About 30–60 minutes to locate and annotate one relevant reference (library estimate). |
