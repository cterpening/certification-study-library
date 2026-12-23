---
exam_code: D-PDC-DY-23
vendor_id: dell
official_blueprint: https://learning.dell.com/content/dell/en-us/home/certification-overview/available-exams.html?exam=D-PDC-DY-23
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-22
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-22
---

# D-PDC-DY-23 Dell PowerSwitch Data Center Deploy Study Guide

> **Independent AI-assisted resource — limited guide, review required.** Dell’s current [exam listing and weighted topics](https://learning.dell.com/content/dell/en-us/home/certification-overview/available-exams.html?exam=D-PDC-DY-23) are authoritative for scope. This guide maps the directly retrieved public table and offers original paper practice. It does not establish regional bookability or verify product behavior in a lab.

> **About related items:** Adjacent Dell credentials and related product knowledge can help interpret an objective but do not add to this exam’s published scope.

**Candidate context:** The page currently identifies **PowerSwitch Data Center Deploy** and exposes a voucher/scheduling workflow. Availability remains **VERIFY CURRENT**. The exam and product-version boundary matters; consult exact model/release documentation before acting.

## Objective map

| Official domain | Weight | Published objective topics |
|---|---:|---|
| Network Overview | 5% | Identify the main components within the Data Center portfolio; Review common Data Center networking topologies |
| FHRP | 10% | Identify VRRP components; Outline VRRP operation and behavior; Configure and verify the operation of VRRP in OS10 |
| Link Redundancy | 20% | Describe the components that makeup a VLT configuration; Configure and verify the operation of VLT in OS10; Outline the components of UFD; Configure and verify the operation of UFD in OS10 |
| IP Routing | 20% | Describe the components of OSPF; Review the operation and behavior OSPF; Configure and verify a single area of OSPF topology; Outline the main components in BGP; Configure and verify the operation of BGP; Describe Policy-Based Routing (PBR) basic operations; Configure and verify the operation of PBR |
| Security | 10% | Configure and verify ACLs in OS10; Outline the components of AAA security; Configure and verify the operation of AAA Security in OS10 |
| Data Center Technologies | 30% | Describe the operation and use case for VRF; Configure and verify the operation of VRF in OS10; Outline the basic operation of QoS; Review traffic identification, marking and prioritization in QoS; Configure and verify the operation of QoS in OS10; Outline the basic operation of IP Multicast; Configure and verify IGMP and PIM protocols; Configure and verify the operation of Multicast in OS10; Outline the operation of NTP, PTP, and Synch-E; Configure and verify the operation of Network timing protocols |
| Network Automation | 5% | Describe the rationale for network automation; Examine the components within Smart Fabric Services and OMNI; Configure and verify operation of SFS and OMNI |

## Study method

For each domain, explain the decision the candidate must make, list the evidence required, compare at least two valid options, and identify a failure condition. Keep product-release facts separate from the exam wording. Verify compatibility, commands, licensing, interfaces and procedures in the current Dell documentation for the exact model and software release.

## Original paper exercise

A data-center fabric change affects VLT, routing, VRFs, QoS, multicast and time synchronization. Build a dependency and rollback review using OS10 versioned references. Identify what needs peer review before a configuration change.

**Answer check:** A sound response names assumptions, evidence, dependencies, validation criteria and rollback/escalation conditions. Do not claim operational readiness from a paper exercise. Respect change control and service authorization.

## Known evidence gaps

The official page and objective table were retrieved directly on December 22, 2026. The page’s scheduling workflow does not prove that this exam is bookable in every region. Dell’s [2023 official exam description](https://learning.dell.com/content/dam/dell-emc/documents/en-us/D-PDC-DY-23-Deploy_Datacenter_Exam.pdf) names recommended training. Current availability, duration and version alignment were not verified; do not treat an older recommendation as current enrollment evidence. Technical documentation is an index, not objective-by-objective proof or lab validation. No Dell system, account-only course, exam appointment or product lab was accessed. This is not an operational runbook.

## Key terms

| Term | Meaning in the published scope |
|---|---|
| Objective domain | Dell’s weighted category for the public exam outline. |
| Version boundary | The specific exam/product baseline that must be checked before applying technical details. |
| Verification evidence | Current model-, release- and change-specific information that supports a decision. |

## Readiness checklist

- [ ] Explain the decision and evidence expected for every published objective domain.
- [ ] Separate assumptions from verified requirements and identify failure conditions.
- [ ] Find current first-party documentation for the exact model and software version before using product procedures.
- [ ] Recheck exam identity, version, eligibility, language, voucher and scheduling with Dell.

## Places to learn

This curated list is not a complete list of learning resources. Verify course access and product versions before use.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam listing and objective table](https://learning.dell.com/content/dell/en-us/home/certification-overview/available-exams.html?exam=D-PDC-DY-23) | Public issuer scope baseline. | About 20–40 minutes to annotate the map (library estimate). |
| [Dell SmartFabric OS10 manuals](https://www.dell.com/support/product-details/en-gb/product/smartfabric-os10-emp-partner/resources/manuals) | Official documentation index. Select the exact hardware and software release; an index does not validate a procedure. | About 30–60 minutes to locate one release-matched objective reference (library estimate; no lab time). |
| Recommended training | Dell’s [2023 official exam description](https://learning.dell.com/content/dam/dell-emc/documents/en-us/D-PDC-DY-23-Deploy_Datacenter_Exam.pdf) names recommended training. Current availability, duration and version alignment were not verified; do not treat an older recommendation as current enrollment evidence. | About 20–60 minutes to inspect the public references (library estimate); actual course runtime unknown. |
