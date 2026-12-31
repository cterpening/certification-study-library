---
exam_code: ARUBA-ACP-DC
vendor_id: aruba
official_blueprint: https://certification-learning.hpe.com/tr/datasheet/certification/ACP-DC?version=4
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# Aruba Certified Professional, Data Center Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The issuer credential description and the dated written-exam sheet below establish the scope considered here. This is not a complete current credential, release-note or hands-on practical review. The HPE pathway code identifies the credential listing; it is not asserted to be a single exam code unless HPE states that explicitly.

**Public role and skill scope:** Design, deploy, manage secure, scalable, resilient and high-performing Aruba data center networks; low-level design; installation/configuration; troubleshooting, maintenance, optimization and monitoring.

**Freshness and assessment boundary:** Typical-candidate material lists 3+ years of implementation or support experience; treat that as candidate guidance, not a formal prerequisite. The Implementing Data Center Networks course footnote recommends ACP-CA or ACP-S (or equivalent knowledge) before enrollment; that is course guidance, not an exam prerequisite. The October 2026 HPE pathway lists the course as five days and eLearning. Current enrollment access, regional availability and seats were not checked. Course scope remains separate from exam scope.

> **About related items:** Product documentation below is supporting context. It does not add tasks to HPE’s public credential description.

## Study guide

### Related item: data-center fabric roles

A leaf-spine fabric separates server-facing access from the spine backbone and may use a routed underlay with an overlay for workload connectivity. Dual paths do not remove the need to define link, switch and upstream failure behavior. HPE’s validated guide lists platform families and design patterns for its dated reference architecture.

**Worked decision:** Map a small server deployment to leaf, spine, border and external connectivity roles. Identify which traffic remains inside the fabric, where external routes enter, and what evidence is needed to verify dual-homed server connectivity. Check hardware and release compatibility in current HPE sources before applying this context.

The issuer role summary and written-exam sheet below establish the scope considered here. This related product context is not an exam objective. Source: [Data-center fabric design](https://www.arubanetworks.com/techdocs/VSG/docs/040-dc-design/Media/PDF/Aruba_VSG_Data-Center-Design.pdf#page=7). **VERIFY CURRENT** platform family, release, topology, entitlements and interoperability.

## Dated written-exam scope and applied learning

**December 31 scope check:** HPE7-A05 (April 2026, revision 6; 75 questions, two hours, 65% published passing score). Existing candidate-experience and course-recommendation distinctions remain. Source: [HPE written exam preparation sheet](https://certification-learning.hpe.com/tr/datasheet/exam/HPE7-A05#page=1). Written scope: low-level design 14%, install 13%, configure 23%, troubleshoot 15%, monitoring 12%, maintenance/optimization 12%, integration 11%.

### Low-level design, staging and implementation
Use the approved HLD to define interfaces, addressing, routing, VNIs/VRFs if relevant, cable/optics, MTU, host attachments, security boundaries and management paths. Validate bill of materials against physical environment, power, firmware and interoperability. Stage configuration and recovery access before installing, compare discovered hardware to intended design, and record configuration baseline. Underlay L3 reachability and MTU are prerequisites for overlay packet delivery; control-plane reachability is not proof that encapsulated data passes. A separate out-of-band path enables diagnostic access when data-plane forwarding fails.

### Troubleshoot, monitor and integrate
In a fictional fabric, a host can ping its local gateway but an application in another rack times out. Confirm server NIC/VLAN configuration, gateway and tenant routing, overlay endpoint reachability, MTU, relevant policies and upstream dependencies. If small packets work and large fail, investigate path MTU and encapsulation overhead rather than jumping to a routing redesign. For a redundant host link, distinguish link bundle health from independent switch, power and peer failure; test in a planned window with authorized rollback. Monitor interface utilization, drops/errors, forwarding/routing health, resources and actual application outcome. Compare baseline across equivalent periods; shared storage/hypervisor/backup traffic can create congestion. Validate maintenance release compatibility and lifecycle, preserve configuration backup, change approval and acceptance. No exact commands, live test, model feature guarantees or practical execution claimed.

## Readiness check

- Map a small fabric to leaf, spine, border and external-router roles and trace east-west versus north-south traffic.
- For a dual-homed server, identify the switch/link failure cases and the server-side evidence needed to show traffic continuity.
- List topology, platform and release assumptions behind a proposed fabric and identify the current compatibility source.
- Define a post-install acceptance check for management reachability, server connectivity and external route exchange.

## Scenario checks and exam distinctions

Original scenarios, not actual exam items.

### Knowledge checks

1. What belongs in low-level design beyond topology?
2. Underlay pings work but overlay packets fail. What should be examined?
3. Small packets work while larger packets fail. What hypothesis fits?
4. What is out-of-band management for?
5. Why does healthy link bundling not establish resilient service?
6. What should an acceptance test demonstrate?
7. A firmware update is proposed. What do you verify?
8. Why include storage and hypervisors in integration validation?

### Answer checkpoints

1. Actual interface/address/policy settings, media, MTU, management, dependencies and validated BOM.
2. Overlay endpoint/route/tenant state, encapsulation path MTU, policy, and end-to-end dataplane.
3. Path MTU or encapsulation overhead; verify measurements before changing settings.
4. Separate operational access useful when production forwarding fails.
5. Shared switch/power, peer state, gateway, routes or service dependencies may still fail.
6. Required host connectivity, policies, external routing, monitoring and planned resilience with evidence.
7. Release compatibility, redundancy/control behavior, backups, approval/rollback and post-change acceptance.
8. They have workload-specific network, availability and latency dependencies; switch health alone is insufficient.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Leaf switch](#related-item-data-center-fabric-roles) | A fabric switch that provides server or service attachment and connects toward the spine layer; exact capabilities depend on platform and design. |
| [Spine switch](#related-item-data-center-fabric-roles) | A fabric backbone node that interconnects leaf and border-leaf devices; its role and scale depend on the selected topology. |
| [Border leaf](#related-item-data-center-fabric-roles) | A fabric edge that connects internal fabric resources to external networks and may enforce defined routing or policy boundaries. |
| [East-west traffic](#related-item-data-center-fabric-roles) | Traffic exchanged between services inside a data center, distinct from traffic entering or leaving through an external boundary. |
| [Underlay](#related-item-data-center-fabric-roles) | The routed transport network that provides reachability between fabric nodes. |
| [Overlay](#related-item-data-center-fabric-roles) | A logical network built over the underlay to provide tenant or workload connectivity and segmentation. |
| [Host uplink bundling](#related-item-data-center-fabric-roles) | A multi-link host attachment method used for throughput and resilience; the server and switch configuration must agree. |
| [Out-of-band management](#related-item-data-center-fabric-roles) | A management path separated from production data traffic, used to reach and operate infrastructure devices. |

## Places to learn

This is a curated starting point, not a complete list of worthwhile learning resources. The course facts below come from the HPE October 2026 pathway PDF and need rechecking before enrollment. They are not exam objective evidence.

| Resource | Access | Estimated time |
|---|---|---|
| [HPE Aruba certification path by credential](https://networking-training.hpe.com/content/resources/documents/learning-paths/certification-paths-by-credential.pdf) | Public pathway metadata; Implementing Data Center Networks is listed for this credential. Account, regional access and seats were not checked. | HPE lists 5 days and eLearning; verify current availability. |
| [HPE Aruba Networking documentation](https://www.arubanetworks.com/techdocs/) | Public documentation portal; select the exact product family and release. | About 45–90 minutes to locate role-relevant documents and compare them with the exact platform/release (library estimate). |
| [Data-center fabric design](https://www.arubanetworks.com/techdocs/VSG/docs/040-dc-design/Media/PDF/Aruba_VSG_Data-Center-Design.pdf#page=7) | Related product/design context only; its version boundary and non-blueprint role are stated above. | About 30–60 minutes to annotate the relevant concepts (library estimate). |
| [HPE credential description](https://certification-learning.hpe.com/tr/datasheet/certification/ACP-DC?version=4) | Issuer role/skill summary; detailed objective map may not be exposed. | About 20–30 minutes to annotate the stated scope (library estimate). |

**Unresolved gap:** This scoped update adds a dated written-exam domain summary, not a complete current objective-by-objective or practical-exam review. Verify current registration, release notes, recommended courses and any practical requirements with HPE. No equipment, lab performance or commands were tested.
