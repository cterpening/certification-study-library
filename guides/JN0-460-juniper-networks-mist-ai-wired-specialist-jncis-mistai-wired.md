---
exam_code: JN0-460
vendor_id: juniper
official_blueprint: https://networking-training.hpe.com/content/user_activity_info.aspx?id=14360
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# JN0-460 Juniper Networks Mist AI Wired, Specialist (JNCIS-MistAI-Wired) Study Guide

> **Independent AI-assisted resource — limited guide, review required.** HPE Juniper Networking's [current exam page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14360) is authoritative for this credential's code, prerequisite and published objectives. Its registration link does not establish a seat in a candidate's region. This maps the public objective table and gives a study framework; it does not claim complete technical depth or tested product behavior.

**Exam contract:** Current issuer code **JN0-460**. Prerequisite: **JNCIA-MistAI**. HPE lists Pearson VUE delivery, 90 minutes and 65 multiple-choice questions on the current activity page. The page does not publish a synchronized cloud/product software baseline. Recheck exact terms and appointment availability before scheduling.

> **About related items:** The Mist AI track has neighboring wireless, wired and professional credentials. Use only the prerequisite above; related tracks do not extend this exam's published scope.

## Objective map

| Official objective domain | Public objective outline |
|---|---|
| Wired Assurance Fundamentals | Identify the concepts or functionality of Wired Assurance fundamentals. Solutions Supported devices Features and components MistAI accounts Subscriptions |
| Wired Assurance Provisioning or Deployment | Identify the concepts of the provisioning or deploying wired assurance. Provisioning process Provisioning options Deployment options Configuration options Templates Supported architectures Site variables Describe how to provision or deploy wired assurance. |
| Wired Assurance Management or Operations | Identify the concepts or functionality of wired assurance management or operations. Managing switches Port profiles Dynamic port configuration Service level expectations Client insights APIs Describe how to manage or operate devices using MistAI wired assurance. |
| Campus Fabric Architecture | Identify the concepts of Campus Fabric Architectures EVPN multihoming Campus Fabric Core-Distribution Campus Fabric IP Clos GPB and Micro segmentation CRB versus ERB Scaling requirements Describe how to deploy Campus Fabric Architectures. |
| Campus EVPN-VXLAN | Identify the concepts or functionality of VXLAN Layer 2 tunneling Data and control plane operations VTEP functions VXLAN gateways Identify the concepts or functionality of EVPN Multipath Route types Ethernet Segment Identifiers Route distinguishers Route targets Policies Data and control plane operations MAC learning |

## Wired Assurance fundamentals

Wired Assurance is a cloud service for onboarding, configuring and monitoring supported campus switches. It adds experience signals such as SLEs to traditional interface and device health. A switch being reachable is useful, but it does not prove that an endpoint received the intended network, that its service is available, or that a client-facing port is configured correctly. Confirm supported model, software, subscription and site scope in the current [Wired Assurance overview](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/topics/concept/wired-assurance-overview.html).

**Decision example:** For a printer reported offline, first distinguish a switch or link problem from endpoint authentication, VLAN assignment, DHCP or application reachability. A green switch status is not enough to close the incident.

**Failure mode:** “Mist-managed” does not mean every EX, QFX or CX feature is supported by every release or service tier. Check the model-specific supported-hardware matrix before planning a configuration or assurance feature.

**Safe check:** In a read-only portal or lab, select one endpoint and trace switch, port, profile, VLAN, address assignment and service result. Record the model and Junos version. No switch was accessed for this guide.

## Provisioning and deployment

Separate Day Zero (onboarding/provisioning), Day One (configuration/deployment) and Day Two (monitoring/operations). The official course outline explains greenfield onboarding and zero-touch provisioning as distinct from adopting an existing brownfield device; both still depend on correct inventory, site assignment, reachability and supported firmware ([wired course outline](https://learningportal.juniper.net/juniper/user_activity_info.aspx?id=12970)).

Templates help keep repeated configurations consistent. The [template-based configuration guide](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/topics/concept/wired-config-overview.html) describes an inheritance hierarchy: broad organization/template values can be specialized at narrower site/device scope. Site variables allow one reusable template to resolve different per-site values. Before deployment, identify the source of truth and which narrower setting overrides a broader one.

**Decision example:** A common access-switch template is appropriate across many sites, but local VLANs and uplink values may vary. Use explicit site variables for intended differences instead of copying the template and allowing uncontrolled drift.

**Failure mode:** Two overlapping configuration layers can silently override the value an operator expects. A change that works on one switch may not be safe across every model or site using that template.

**Safe check:** In a lab, compare the template’s intended values with effective device configuration for one representative device per model/site class. Review the change preview and rollback path before applying it. Do not paste generated configuration into production from this guide.

## Switch management, port profiles and operations

Port profiles represent recurring endpoint roles, such as AP, phone, camera or workstation. Static port assignment selects the intended profile directly. Dynamic port profiling evaluates configured device properties (for example LLDP name/description, RADIUS username/filter ID or MAC) and assigns a matching profile when a client connects ([switch configuration options](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/topics/topic-map/switch-config-options.html)). Dynamic rules reduce repetitive port work but make the match order and fallback behavior part of the security boundary.

**Decision example:** A shared conference-room port may need a dynamic rule when approved device types change. A fixed printer port may be easier to audit with a static profile. If several rules can match, test representative identifiers and define a safe unmatched-device policy.

SLEs, alerts, switch insights and events add operational context. Correlate these with port state, client identity, authentication results and recent configuration changes. Mist APIs can provide automation or reporting, but exact endpoint, role and region must be checked in the current references.

**Failure mode:** A dynamic profile can place an unexpected endpoint into a more permissive network when the matching attributes are broad or spoofable. The profile is a network access decision and should be reviewed with security owners.

**Safe check:** In an isolated lab, test one expected and one unknown device fingerprint against the profile rules and record resulting VLAN/role. For operations, compare alert/event time with the configuration-change record rather than changing a profile based on one aggregate SLE.

## Campus fabric architecture choices

Campus Fabric options include EVPN multihoming, core-distribution and IP Clos. They differ in where Layer 3 gateways and routing functions sit, how devices attach and how traffic crosses the fabric. In Mist IP Clos, the access layer hosts integrated routing and bridging interfaces and uses shared anycast gateway addressing; the documented design describes VXLAN L2 gateway function at access. Mist’s core-distribution design has CRB and ERB variants with different gateway placement. These are architecture choices, not interchangeable names ([IP Clos configuration](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/topics/task/campus-fabric-ip-clos-configuration.html), [core-distribution configuration](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/topics/task/campus-fabric-core-distribution-configuration.html)).

**Decision example:** If most traffic is east-west and the access layer needs anycast L3 gateways, compare an IP Clos or ERB design with the actual hardware and scale. If network services require routing protocols on the IRB, the current validated design points to CRB; confirm exact current constraints and topology before selecting it. Traffic direction is one design input, not the only one.

**Failure mode:** A topology label alone says little about actual forwarding. Gateway placement, service blocks, supported switch roles, routing requirements and operational ownership all affect the result.

**Safe check:** Draw the underlay links, BGP peers, overlay/VXLAN endpoints, gateway location, VLAN/VRF boundary and external service path. Compare this diagram to the exact Mist topology selected in the lab before deploying devices.

## EVPN-VXLAN, multihoming and segmentation

EVPN supplies a control-plane method for distributing Ethernet reachability, while VXLAN carries Layer 2 segments across an IP fabric. VTEPs terminate VXLAN tunnels; a gateway can bridge or route traffic between segments. Route types communicate different reachability or multihoming information. A route distinguisher makes an advertised route unique in the control plane; route targets govern which routing instances import/export it. These identifiers are not interchangeable.

For multihoming, an Ethernet Segment Identifier (ESI) identifies a shared Ethernet segment attached to multiple provider-edge devices. EVPN signaling lets those devices discover the segment and coordinate forwarding/redundancy. An ESI-LAG can provide redundant links, but correct behavior depends on matching configuration, supported design, control-plane state and device release ([EVPN multihoming overview](https://www.juniper.net/documentation/us/en/software/junos/evpn/topics/concept/evpn-bgp-multihoming-overview.html)).

Group-Based Policy uses group tags to express access policy independently of endpoint location. Mist’s [GBP guide](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/mist-aiops/topics/topic-map/group-based-policies.html) describes static or RADIUS-derived tags and policy enforcement over supported fabric designs. This is useful for microsegmentation, but only when tag assignment, policy, encapsulation and switch support agree. The [GBP recommendations](https://www.juniper.net/documentation/us/en/software/jvd/jvd-campus-fabric-ipclos-microsegmentation-vxlan-gbp/recommendations.html) document a Junos 24.2R2+ condition for synchronizing internal L2/L3 GBP tag tables; verify later guidance before relying on it.

**Decision example:** For two access blocks that must serve the same endpoint group, trace the group tag from identity/port assignment into the policy and then through the VXLAN path. If the tag is absent or mismatched, traffic can fail even when BGP peers and tunnels are up.

**Failure mode:** “EVPN is established” does not prove correct MAC/IP reachability, gateway behavior or security policy. Inspect the route type, ESI/ESI-LAG state, VTEP reachability, VLAN/VRF mapping and tag/policy outcome.

**Safe check:** In an isolated, version-matched fabric lab, verify one intended same-segment and one denied cross-segment flow, then inspect control-plane and data-plane evidence. Do not claim these checks ran here.

## Original planning exercise

A campus fabric expansion adds a site and new access switches while client connectivity and microsegmentation policies change. Create a design-review checklist across Wired Assurance, provisioning, port profiles, site variables, Campus Fabric and EVPN-VXLAN. State the model, Junos and cloud-version checks required before deployment.

**Answer check:** Tie each proposed check to a published domain, state dependencies and uncertainty, and name a safe escalation or stop condition. Do not claim a lab result or reproduce a live exam item.

## Known evidence gaps

The objective page does not set a synchronized cloud or Junos baseline. Exact switch support, templates, APIs, entitlements and feature rollout depend on model, software and cloud conditions. Current GBP guidance states Junos 24.2R2+ is required for synchronization of L2/L3 internal GBP tag tables; confirm whether newer guidance supersedes it. The official course listing identifies a four-day instructor-led course with labs and eBook; price and access terms were not confirmed. No tenant, switch, API, enrollment or lab was accessed.

## Key terms and phrases

| Term | Study use |
|---|---|
| [Wired Assurance](#wired-assurance-fundamentals) | Cloud service for switch onboarding, configuration, monitoring and troubleshooting. |
| [Day Zero](#provisioning-and-deployment) | Device onboarding and initial provisioning stage. |
| [Day One](#provisioning-and-deployment) | Deployment and configuration stage. |
| [Day Two](#switch-management-port-profiles-and-operations) | Monitoring, troubleshooting and ongoing operations. |
| [Greenfield](#provisioning-and-deployment) | New device/site onboarding path. |
| [Brownfield](#provisioning-and-deployment) | Adoption of an already deployed switch into management. |
| [ZTP](#provisioning-and-deployment) | Zero-touch provisioning; automated initial setup after prerequisites are met. |
| [Organization template](#provisioning-and-deployment) | Broad reusable configuration layer. |
| [Site variable](#provisioning-and-deployment) | Variable whose value can differ by site while reusing a template. |
| [Device variable](#provisioning-and-deployment) | Variable scoped to a particular switch, where supported. |
| [Port profile](#switch-management-port-profiles-and-operations) | Reusable interface configuration for a device role. |
| [Static port profile](#switch-management-port-profiles-and-operations) | Profile assigned directly to a selected switch port. |
| [Dynamic port profile](#switch-management-port-profiles-and-operations) | Profile selected from configured device properties. |
| [LLDP](#switch-management-port-profiles-and-operations) | Link Layer Discovery Protocol; can supply a dynamic-profile match property. |
| [RADIUS attribute](#switch-management-port-profiles-and-operations) | Authentication response data that may inform identity or profile rules. |
| [SLE](#switch-management-port-profiles-and-operations) | Service Level Expectation; a defined service/user-experience measure. |
| [EVPN](#evpn-vxlan-multihoming-and-segmentation) | Ethernet VPN; control-plane signaling for Ethernet reachability. |
| [VXLAN](#evpn-vxlan-multihoming-and-segmentation) | Virtual Extensible LAN; overlay encapsulation across an IP network. |
| [VTEP](#evpn-vxlan-multihoming-and-segmentation) | VXLAN Tunnel Endpoint; encapsulates or decapsulates overlay traffic. |
| [Underlay](#campus-fabric-architecture-choices) | Routed transport network between fabric devices. |
| [Overlay](#campus-fabric-architecture-choices) | Logical network carried over the underlay. |
| [IP Clos](#campus-fabric-architecture-choices) | Campus fabric topology with Layer 3 integrated gateways at access in the described Mist model. |
| [CRB](#campus-fabric-architecture-choices) | Centralized routing and bridging; Layer 3 gateway function at core in the described variant. |
| [ERB](#campus-fabric-architecture-choices) | Edge-routed bridging; Layer 3 gateway function at distribution in the described variant. |
| [Anycast gateway](#campus-fabric-architecture-choices) | Shared gateway address used by participating devices in a subnet. |
| [VRF](#campus-fabric-architecture-choices) | Virtual Routing and Forwarding instance; separates routing tables. |
| [ESI](#evpn-vxlan-multihoming-and-segmentation) | Ethernet Segment Identifier used for an EVPN multihomed Ethernet segment. |
| [ESI-LAG](#evpn-vxlan-multihoming-and-segmentation) | Link aggregation design using EVPN Ethernet-segment signaling. |
| [RD](#evpn-vxlan-multihoming-and-segmentation) | Route distinguisher; makes VPN routes unique in the control plane. |
| [RT](#evpn-vxlan-multihoming-and-segmentation) | Route target; controls route import/export membership. |
| [EVPN route type](#evpn-vxlan-multihoming-and-segmentation) | Category of EVPN route that describes a reachability or service function. |
| [GBP](#evpn-vxlan-multihoming-and-segmentation) | Group-Based Policy; group-tag-driven access policy. |
| [SGT](#evpn-vxlan-multihoming-and-segmentation) | Scalable Group Tag; identity/group label used by GBP policy. |
| [Microsegmentation](#evpn-vxlan-multihoming-and-segmentation) | Smaller policy-defined access boundaries between endpoint groups. |
| [Multihoming](#evpn-vxlan-multihoming-and-segmentation) | Connecting an Ethernet segment to more than one EVPN device for redundancy. |

## Readiness checklist

- [ ] Explain each published domain and connect its terms to a current issuer or product source.
- [ ] Identify the correct prerequisite, exam code, format and registration route from the exact page.
- [ ] Record platform, release, cloud region, subscription and permissions assumptions for volatile workflows.
- [ ] Separate documentation-backed expectations from behavior that still needs an authorized tenant or lab.
- [ ] Recheck objective and resource freshness before scheduling.

## Places to learn

This is not a complete list of learning resources; these bounded starting points do not guarantee complete exam coverage. HPE's October 2026 curriculum lists the associated course path; course access, price and scheduling may change.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam page](https://networking-training.hpe.com/content/user_activity_info.aspx?id=14360) | Public issuer page with code, prerequisite, logistics and detailed objective table. Annotate each domain and mark volatile terms to recheck. | About 20–40 minutes to annotate the objective map (library estimate). |
| [Juniper Mist Wired Assurance documentation](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/index.html) | Product guide for onboarding, config, operations and troubleshooting. | About 30–60 minutes to locate and annotate one relevant passage (library estimate). |
| [Juniper Mist Wired Assurance overview](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/topics/concept/wired-assurance-overview.html) | Service boundaries, supported device families and operational purpose. | About 30–60 minutes to locate and annotate one relevant passage (library estimate). |
| [Juniper Mist IP Clos campus fabric configuration](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/topics/task/campus-fabric-ip-clos-configuration.html) | Architecture and IP Clos specifics, including access-layer gateway and EVPN loop conditions. | About 30–60 minutes to locate and annotate one relevant passage (library estimate). |
| [Juniper campus fabric GBP recommendations](https://www.juniper.net/documentation/us/en/software/jvd/jvd-campus-fabric-ipclos-microsegmentation-vxlan-gbp/recommendations.html) | Version-sensitive GBP preconditions; cited Junos 24.2R2+ tag-sync condition needs current recheck. | About 30–60 minutes to locate and annotate one relevant passage (library estimate). |
| [Juniper Mist APIs overview](https://www.juniper.net/documentation/us/en/software/mist/api/http/guides/overview/mist-apis/) | API architecture background for wired workflows; not an endpoint list. | About 30–60 minutes to locate and annotate one relevant passage (library estimate). |
| [Deploying and Managing Juniper Wired Networks for Campus and Branch with Mist AI](https://learningportal.juniper.net/juniper/user_activity_info.aspx?id=12970) | Four-day instructor-led course listing with lab and eBook; price/availability are volatile. | About 30–60 minutes to locate and annotate one relevant passage (library estimate). |
| [HPE Juniper Networking Certification Curriculum (October 2026)](https://learningportal.juniper.net/juniper/resources/documents/learning-paths/certification-paths-by-credential.pdf) | Pathway/course list; the as-of date and change warning are explicit. | About 30–60 minutes to locate and annotate one relevant passage (library estimate). |
| [Template-based switch configuration](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/topics/concept/wired-config-overview.html) | Explains config hierarchy, template reuse and site/device variables. | About 20–30 minutes to diagram one inherited setting. |
| [Switch configuration and dynamic port profiles](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/topics/topic-map/switch-config-options.html) | Match properties include LLDP, RADIUS and MAC; selection behavior must be bounded. | About 20–30 minutes to trace a sample profile rule. |
| [Campus Fabric Core-Distribution](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/topics/task/campus-fabric-core-distribution-configuration.html) | Official CRB/ERB topology guidance and gateway placement; check topology-specific prerequisites. | About 30–45 minutes to compare design options. |
| [Junos EVPN multihoming overview](https://www.juniper.net/documentation/us/en/software/junos/evpn/topics/concept/evpn-bgp-multihoming-overview.html) | Defines Ethernet segments, ESI and EVPN discovery/forwarding concepts. | About 30–45 minutes to annotate ESI, EVI and route roles. |
| [Mist Group-Based Policies](https://www.juniper.net/documentation/us/en/software/mist/mist-wired/mist-aiops/topics/topic-map/group-based-policies.html) | Group tags and policy match behavior; model and Junos support vary. | About 20–30 minutes to trace a tag-to-policy example. |

**Recommended course named by the issuer:** Deploying and Managing Juniper Wired Networks for Campus and Branch with Mist AI. Confirm the live listing, prerequisites and access terms before enrolling.
