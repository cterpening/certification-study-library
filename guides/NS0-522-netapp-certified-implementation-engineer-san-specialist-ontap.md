---
exam_code: NS0-522
vendor_id: netapp
official_blueprint: https://www.netapp.com/support-and-training/netapp-learning-services/certifications/implementation-engineer-san-specialist/
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# NetApp Certified Implementation Engineer SAN Specialist, ONTAP Study Guide

> **Independent AI-assisted resource.** NetApp’s certification page defines this ONTAP SAN exam and requires the NetApp Certified Data Administrator credential first. The guide gives a conceptual implementation map; it does not prescribe storage changes or assert host compatibility.

## Credential and requirements

NetApp recommends six to twelve months implementing ONTAP SAN and advanced SAN knowledge. The page requires the NetApp Certified Data Administrator (NCDA) certification and exposes Register Now. Verify the current code and booking contract in CertMetrics. Keep ONTAP SAN distinct from E-Series/SANtricity exams and procedures.

> **About related items:** Change review and rollback planning are adjacent implementation practices that help apply the four published SAN domains safely.

## Published objective map

| Issuer domain | Published topic groups |
|---|---|
| ONTAP SAN solution assessment | Inventory/prerequisites, configuration tools, design against requirements and physical/environmental considerations. |
| ONTAP SAN Concepts | Data protection, controller, switch/host, and storage-space concepts. |
| ONTAP SAN implementation and configuration | Cluster/node and SVM setup, FCP/NVMe/iSCSI, host/switch, data protection and capacity management. |
| ONTAP SAN implementation testing and troubleshooting | Testing, troubleshooting and data migration. |

The issuer page does not publish weights.

## Study decisions

### Assess and design before provisioning

Record the host OS, adapter, protocol, switch/fabric, ONTAP platform/release, capacity and recovery needs. Validate each combination in NetApp’s [Interoperability Matrix Tool (IMT)](https://imt.netapp.com/). Design path redundancy and access scope before provisioning. The guide does not treat any example as a supported configuration without IMT confirmation.

### Understand host-to-storage relationships

For FC, follow host initiator WWPNs through fabric zoning and ONTAP target interfaces. For iSCSI, trace initiator IQNs and IP connectivity. NVMe namespaces and host support differ from SCSI LUNs. NetApp documents host multipathing and its ALUA/ANA behavior in the [ONTAP SAN configuration guide](https://docs.netapp.com/us-en/ontap/san-config/index.html) and [multipathing reference](https://docs.netapp.com/us-en/ontap/san-config/host-support-multipathing-concept.html). Missing or incorrect multipath can create availability or data-integrity risk. **VERIFY CURRENT** supported protocols and host configurations against exact release documentation and IMT.

### Test and troubleshoot safely

Separate zoning, host discovery, initiator mapping, path health and application access. A visible LUN does not prove all paths are redundant. A migration plan needs rollback, validation and data-protection checks. Never alter zoning, map LUNs or rescan production hosts as a study exercise.

**Related item:** A change in one layer can affect every host sharing a fabric or storage virtual machine. Scope reviews and peer approval are part of safe implementation, even when not called out as a separate exam domain.

## Practice scenario

Design a fictional two-fabric ONTAP SAN for two Linux hosts with distinct workload owners. Show the host initiators, supported adapter/OS lookup, SVM, LUN/igroup mapping and expected multipath view. List the exact compatibility checks still required in IMT. Use only a diagram and fictional identifiers; perform no zoning or storage changes.

## Applied study decisions

**Public scope recheck, December 31, 2026:** The issuer still publishes assessment, SAN concepts, implementation/configuration, and testing/troubleshooting scopes, with NCDA required. Confirm the exact scheduling record and compatibility independently. [Issuer scope](https://www.netapp.com/support-and-training/netapp-learning-services/certifications/implementation-engineer-san-specialist/). The following original synthetic exercises are learning aids, not actual exam questions or evidence of a newly validated full guide.

**Separate visibility, permission and path redundancy.** In a synthetic dual-fabric FC design, each host initiator must have an appropriate supported physical path to target interfaces, permitted fabric zoning, correct storage mapping, and host multipath configuration. Map the initiator/target identifiers and storage recipient. For iSCSI use the appropriate IP path and initiator identifier; for NVMe use supported namespace and subsystem concepts rather than blindly reusing SCSI LUN assumptions. The [ONTAP SAN configuration reference](https://docs.netapp.com/us-en/ontap/san-config/index.html) and [host multipathing reference](https://docs.netapp.com/us-en/ontap/san-config/host-support-multipathing-concept.html) explain the release-specific behaviors.

**Acceptance test.** Verify authorized discovery, expected paths, permitted workload access, controlled loss of a path and recovery evidence, then validate data integrity. Do not perform fabric disruption or host rescans on a production system. **VERIFY CURRENT** host OS, adapters, firmware, protocol and deployed ONTAP release in the compatibility matrix.

## Scenario checks and exam distinctions

### Knowledge checks

1. A host sees a LUN but only one fabric path is presented. Is redundancy acceptance complete?
2. A host can reach a target but cannot see the correct LUN. Which other boundary is needed?
3. A team is replacing FC with iSCSI. Can it copy WWPN zoning to the IP design unchanged?
4. A design uses a new adapter not verified with the ONTAP and OS release. What should gate implementation?
5. A planned migration has valid target connectivity but no verified recoverable copy or rollback. Is it ready?
6. An NVMe design is described solely with mapped SCSI LUNs. What needs reconsideration?

### Answer checkpoints

1. No. Verify intended initiator/target connectivity, zoning, mapping, and host multipath state for all required supported paths.
2. Check target/storage configuration and the authorized mapping between the initiator identity and the LUN; connectivity alone is insufficient.
3. No. The transport, connectivity/identity and supported host configuration differ. Use current protocol-specific guidance and IMT.
4. Match the exact model, firmware, driver, OS and storage release in the interoperability evidence; resolve deviations first.
5. No. Define protection, application/data-consistency validation, change window and rollback before migration.
6. The chosen protocol and supported storage constructs; verify NVMe subsystem/namespace, host attachment, multipath and target requirements.

### Readiness checklist

- Identify the applicable objective, product and version boundary.
- Separate configuration intent from observed behavior and test both expected success and expected denial/failure.
- For a live task, use exact current product documentation and an approved disposable environment.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| SAN | Block-storage network connecting hosts to storage targets. |
| FCP | Fibre Channel Protocol used for SCSI block access. |
| iSCSI | SCSI access carried over IP networks. |
| NVMe/FC | NVMe protocol carried over Fibre Channel. |
| SVM | Logical ONTAP storage server providing data services. |
| LUN | Logical block device presented to a host. |
| Namespace | NVMe block-addressable storage construct. |
| Initiator | Host-side identity that requests storage access. |
| WWPN | World Wide Port Name identifying an FC port. |
| IQN | iSCSI Qualified Name identifying an iSCSI node. |
| Zoning | FC fabric control of which initiator/target ports can communicate. |
| igroup | ONTAP group of host initiator identities used for LUN access. |
| Multipathing | Host handling of multiple storage paths for availability/performance. |
| ALUA | Asymmetric Logical Unit Access path-state behavior. |
| IMT | NetApp Interoperability Matrix Tool for supported configurations. |
| HA pair | ONTAP nodes configured for high availability. |
| SLM | Selective LUN Map limits optimized paths for a LUN. |
| Failover | Transition to an alternate available path/node after a failure. |
| Data migration | Controlled movement of data between supported locations. |
| Rollback | Planned return to a known prior state after a failed change. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource. Use the exam page for scope and current ONTAP/host docs for supported procedures.

| Resource | Access | Estimated time |
|---|---|---|
| [Implementation Engineer SAN Specialist, ONTAP exam page](https://www.netapp.com/support-and-training/netapp-learning-services/certifications/implementation-engineer-san-specialist/) | Public objectives, NCDA prerequisite and registration link. | About 20–30 minutes (library estimate). |
| [Official NS0-522 practice assessment](https://learningcenter.netapp.com/content/public/production/extra/certification/NS0-522-PRACTICE/story.html) | Exact-code issuer assessment page; its public shell showed an offline message, so access and detailed scope remain unverified. | Runtime not publicly stated. |
| [ONTAP SAN Implementation and Administration](https://learningcenter.netapp.com/content/public/production/course_descriptions/STRSW-ILT-SANIA_CourseDescription.pdf) | Official 2-day instructor-led course with guided exercises. Useful technical learning, but the public description does not claim exact NS0-522 alignment; check current schedule and account eligibility. | 2 days (provider listing). |
| [Learn about ONTAP SAN configuration](https://docs.netapp.com/us-en/ontap/san-config/index.html) | Public overview; compatibility depends on ONTAP/platform/host configuration. | About 30–45 minutes for selected topics (library estimate). |
| [ONTAP support for SAN host multipathing](https://docs.netapp.com/us-en/ontap/san-config/host-support-multipathing-concept.html) | Public technical reference; validate the exact host/ONTAP combination in IMT. | About 15–25 minutes (library estimate). |

## Review state

This guide is **review-required**. It maps all four current issuer domains, but does not validate a real host, fabric or ONTAP configuration. The exam page and current NetApp interoperability/product documentation are authoritative. No live SAN changes or lab were performed.
