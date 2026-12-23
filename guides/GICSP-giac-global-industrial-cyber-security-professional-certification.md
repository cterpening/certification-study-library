---
exam_code: GICSP
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/global-industrial-cyber-security-professional-gicsp
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GICSP Global Industrial Cyber Security Professional Certification Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC credential page](https://www.giac.org/certifications/global-industrial-cyber-security-professional-gicsp) defines the public objective headings. Checked 2026-12-23. This limited guide does not claim to replace the current candidate-account exam version or a complete technical course. Examples are original and synthetic.

> **About related items:** Technical references and examples explain supporting concepts. They do not add objectives to GIAC's published map.

GIAC currently displays this as a Practitioner credential with Register now and Renew. Public page details can differ from an activated attempt; verify the version and requirements in the candidate portal. The issuer states that course associations are preparation recommendations, not exam eligibility rules.

## Objective map

The current public page lists **11 unweighted headings**. The official headings and order are retained below; issuer descriptions and weights are not inferred.

| Public objective | Study focus |
|---|---|
| [Hardening & Protecting Endpoints](#hardening-protecting-endpoints) | Teach endpoint protection as lifecycle coordination across inventory, vendor support, configuration baselines, patch evaluation, compensating controls and recovery. |
| [ICS Components & Architecture](#ics-components-architecture) | Explain Purdue levels as a reference model for discussing functions and conduits, not a universal mandatory topology. |
| [ICS Network Communications and Protection](#ics-network-communications-and-protection) | Separate ordinary TCP/IP services from industrial protocols and distinguish communication purpose, direction, endpoints and process dependency. |
| [ICS Overview & Concepts](#ics-overview-concepts) | Distinguish IT systems that primarily process information from OT systems that monitor or affect physical processes, while noting that modern environments integrate both. |
| [ICS Program & Policy Development](#ics-program-policy-development) | Build a program around governance, asset ownership, risk decisions, approved changes, access, incident coordination and periodic review. |
| [Intelligence Gathering & Threat Modeling](#intelligence-gathering-threat-modeling) | Construct a threat model from process consequence, assets, trust boundaries, access paths, threat sources and assumptions. |
| [PERA Level 0 & 1 Technology Overview and Compromise](#pera-level-0-1-technology-overview-and-compromise) | Use the issuer's level 0/1 labels to distinguish physical process measurement/actuation and basic control functions in its reference framing. |
| [PERA Level 2 & 3 Technology Overview and Compromise](#pera-level-2-3-technology-overview-and-compromise) | Discuss supervisory and operations layers using the issuer's PERA wording, then compare how data, administrative access and dependencies cross boundaries. |
| [Protocols, Communications, & Compromises](#protocols-communications-compromises) | Focus on how communication architecture, protocol behavior, trust, authentication, cryptography and monitoring interact. |
| [Risk Based Disaster Recovery & Incident Response](#risk-based-disaster-recovery-incident-response) | Connect risk to recovery priorities, dependencies, safety and response coordination. |
| [Wireless Technologies & Compromises](#wireless-technologies-compromises) | Explain that wireless links add radio, credential, configuration and coverage considerations to a system boundary; identify ownership and monitoring limits. |

## Public exam information

The credential page displays 82 questions, 3 hours, 71% for versions released on or after 2018-11-19; CyberLive listed. It also currently shows Register now and Renew. GIAC directs candidates to their account for attempt-specific versions, objective sets, format and passing point. This public snapshot is dated 2026-12-23.

## Study model and scope boundary

For industrial and critical infrastructure, technical security decisions sit inside safety, reliability, engineering and governance constraints. Purdue-style layers, NERC terminology and detection frameworks are useful only within the scope stated by their sources. Do not generalize a mock scenario into facility advice or a compliance finding. NIST SP 800-82 Rev. 3 is the final OT guidance referenced here; Rev. 4 was still draft in the research packet.

## Hardening & Protecting Endpoints {#hardening-protecting-endpoints}

**Study focus.** Teach endpoint protection as lifecycle coordination across inventory, vendor support, configuration baselines, patch evaluation, compensating controls and recovery. In OT, a patch that is routine in IT can affect vendor support, deterministic timing or process safety; require engineering review and a tested maintenance window rather than blanket advice. [NIST SP 800-82r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final), [CISA practices](https://www.cisa.gov/ics/Recommended-Practices).

**Practice.** classify fictional workstation/control-server records by owner, criticality, support status and evidence needed before a proposed patch; do not change a device.

## ICS Components & Architecture {#ics-components-architecture}

**Study focus.** Explain Purdue levels as a reference model for discussing functions and conduits, not a universal mandatory topology. Use zones and conduits to reason about trust boundaries, data flows, dependencies and monitoring placement; validate the drawing with process and engineering owners. [NIST SP 800-82r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final), [CISA practices](https://www.cisa.gov/ics/Recommended-Practices).

**Practice.** annotate a fictional Purdue-style diagram with asset ownership, required flows, safety boundary and unknowns; label it conceptual.

## ICS Network Communications and Protection {#ics-network-communications-and-protection}

**Study focus.** Separate ordinary TCP/IP services from industrial protocols and distinguish communication purpose, direction, endpoints and process dependency. Explain segmentation and monitoring as context-dependent controls; do not infer encryption, authentication or safe filtering from a protocol name alone. [NIST SP 800-82r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final).

**Practice.** inspect a sanitized, read-only PCAP and record endpoints, timing, protocol fields and what the capture cannot establish; no replay or active traffic generation.

## ICS Overview & Concepts {#ics-overview-concepts}

**Study focus.** Distinguish IT systems that primarily process information from OT systems that monitor or affect physical processes, while noting that modern environments integrate both. Identify process owner, operator, engineering, IT/security and safety responsibilities before proposing a control. [NIST SP 800-82r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final).

**Practice.** assign roles to a fictional process-change scenario and identify which safety or operational decision is outside the security analyst's authority.

## ICS Program & Policy Development {#ics-program-policy-development}

**Study focus.** Build a program around governance, asset ownership, risk decisions, approved changes, access, incident coordination and periodic review. Policies should assign responsibilities and exception paths; CISA's defense-in-depth approach is a planning reference, not a ready-made policy for every site. [NIST SP 800-82r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final), [CISA defense in depth](https://www.cisa.gov/sites/default/files/recommended_practices/NCCIC_ICS-CERT_Defense_in_Depth_2016_S508C.pdf).

**Practice.** draft a one-page fictional policy matrix naming owner, approval, evidence and review trigger for remote access and emergency changes.

## Intelligence Gathering & Threat Modeling {#intelligence-gathering-threat-modeling}

**Study focus.** Construct a threat model from process consequence, assets, trust boundaries, access paths, threat sources and assumptions. Use intelligence to develop and prioritize hypotheses, not as proof that a particular facility is compromised or that a generic attack path exists. [NIST SP 800-82r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final), [CISA practices](https://www.cisa.gov/ics/Recommended-Practices).

**Practice.** model a fictional water-treatment process boundary using a supplied asset list; state assumptions and the evidence needed to validate each path.

## PERA Level 0 & 1 Technology Overview and Compromise {#pera-level-0-1-technology-overview-and-compromise}

**Study focus.** Use the issuer's level 0/1 labels to distinguish physical process measurement/actuation and basic control functions in its reference framing. Explain potential consequences and defensive visibility at a conceptual level; do not provide attack procedures or imply every vendor maps components identically. [NIST SP 800-82r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final).

**Practice.** map fictional sensors, actuators and controllers to process consequences and passive evidence sources; no live device access.

## PERA Level 2 & 3 Technology Overview and Compromise {#pera-level-2-3-technology-overview-and-compromise}

**Study focus.** Discuss supervisory and operations layers using the issuer's PERA wording, then compare how data, administrative access and dependencies cross boundaries. Treat the level labels as a model aid; actual architecture and equipment roles must be verified with the system owner. [NIST SP 800-82r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final).

**Practice.** annotate a fictional operations diagram with historian, supervisory server, user access and upstream dependency; mark unknown trust paths.

## Protocols, Communications, & Compromises {#protocols-communications-compromises}

**Study focus.** Focus on how communication architecture, protocol behavior, trust, authentication, cryptography and monitoring interact. This is related to the separate network-communications outcome, but here emphasize analyzing a communication path and possible compromise evidence rather than enumerating protocol families. [NIST SP 800-82r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final).

**Practice.** compare two fictional flows using a protocol/endpoint/owner table; list what a passive capture can and cannot prove about authentication or confidentiality.

## Risk Based Disaster Recovery & Incident Response {#risk-based-disaster-recovery-incident-response}

**Study focus.** Connect risk to recovery priorities, dependencies, safety and response coordination. Recovery planning should identify trusted restoration evidence, responsible owners and safe decision gates; do not invent recovery-time targets for a real facility. [NIST SP 800-82r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final), [CISA practices](https://www.cisa.gov/ics/Recommended-Practices).

**Practice.** conduct a fictional tabletop where a historian and one operator workstation are unavailable; order information-gathering and decision steps without performing containment.

## Wireless Technologies & Compromises {#wireless-technologies-compromises}

**Study focus.** Explain that wireless links add radio, credential, configuration and coverage considerations to a system boundary; identify ownership and monitoring limits. Select controls only after site-specific engineering assessment, since radio changes and testing can affect operations. [NIST SP 800-82r3](https://csrc.nist.gov/pubs/sp/800/82/r3/final), [CISA practices](https://www.cisa.gov/ics/Recommended-Practices).

**Practice.** review a fictional wireless asset register and map assumed links, owners and passive evidence gaps; no RF transmission or scanning.

## Hands-on practice boundary

No exam, paid course, customer account, lab tenant, industrial system or third-party target was accessed for this guide. The proposed activities are not execution results. Stop when scope, authorization, safety, privacy or cost controls are unclear.

## Knowledge checks

1. What evidence would support your conclusion, and what important source or time range is missing?
2. Which assumption could change the result across versions, providers, architectures or operating contexts?
3. What authorization, safety or privacy condition requires you to stop?

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [endpoint](#hardening-protecting-endpoints) | a host or device with a security boundary |
| [compensating control](#hardening-protecting-endpoints) | a separate measure used to reduce risk when a preferred control cannot safely be applied |
| [maintenance window](#hardening-protecting-endpoints) | an approved period for planned change, not evidence that a change is safe. |
| [Purdue reference model](#ics-components-architecture) | a layered model for organizing industrial functions |
| [zone](#ics-components-architecture) | a grouping of assets with a shared security/operational context |
| [conduit](#ics-components-architecture) | a controlled communication path between zones. |
| [industrial protocol](#ics-network-communications-and-protection) | a protocol used to exchange control/telemetry data |
| [segmentation](#ics-network-communications-and-protection) | limiting communication between network areas |
| [PCAP](#ics-network-communications-and-protection) | a recorded packet capture that only shows traffic within its collection scope. |
| [OT](#ics-overview-concepts) | programmable systems/devices that monitor or change the physical environment |
| [ICS](#ics-overview-concepts) | industrial systems used to supervise or control processes |
| [process owner](#ics-overview-concepts) | accountable role for the service/process outcome, defined by the organization. |
| [governance](#ics-program-policy-development) | accountability and decision structure |
| [exception](#ics-program-policy-development) | a documented, time-bounded deviation with owner and risk treatment |
| [defense in depth](#ics-program-policy-development) | layered controls that avoid reliance on one safeguard. |
| [threat model](#intelligence-gathering-threat-modeling) | a structured view of assets, threats, weaknesses and controls |
| [attack surface](#intelligence-gathering-threat-modeling) | reachable interfaces and paths where an adverse event may occur |
| [assumption](#intelligence-gathering-threat-modeling) | an unverified premise that should be tracked explicitly. |
| [sensor](#pera-level-0-1-technology-overview-and-compromise) | component that measures a process variable |
| [actuator](#pera-level-0-1-technology-overview-and-compromise) | component that changes a physical state |
| [PLC](#pera-level-0-1-technology-overview-and-compromise) | programmable logic controller used for industrial automation. |
| [HMI](#pera-level-2-3-technology-overview-and-compromise) | interface through which an operator observes/interacts with a process |
| [SCADA](#pera-level-2-3-technology-overview-and-compromise) | supervisory control and data acquisition system |
| [historian](#pera-level-2-3-technology-overview-and-compromise) | repository for process/historical telemetry, with collection scope depending on deployment. |
| [confidentiality](#protocols-communications-compromises) | limiting disclosure |
| [integrity](#protocols-communications-compromises) | protection against unauthorized or undetected modification |
| [availability](#protocols-communications-compromises) | timely access to a required service or capability. |
| [recovery objective](#risk-based-disaster-recovery-incident-response) | a planning target for restoration, set by the organization |
| [containment](#risk-based-disaster-recovery-incident-response) | limiting an incident's effects, subject to process-safety approval in OT |
| [tabletop](#risk-based-disaster-recovery-incident-response) | discussion exercise using a scenario without touching production systems. |
| [wireless link](#wireless-technologies-compromises) | communication using radio rather than a wired medium |
| [coverage](#wireless-technologies-compromises) | area/reach in which a wireless service can be received |
| [passive monitoring](#wireless-technologies-compromises) | observation that does not intentionally transmit or alter the system. |
| [safety case](#study-model-and-scope-boundary) | Documented reasoning and evidence that a system is acceptably safe for its intended use. |
| [engineering review](#study-model-and-scope-boundary) | Assessment by responsible technical/process owners before a proposed operational change. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource.

- **ICS410: ICS/OT Cybersecurity for Practitioners** — **about 36 hours**. This is SANS’s published duration estimate; self-paced access and instructor-led schedules vary. It is the official affiliated preparation course, not an exam prerequisite; check current course scope, delivery, access, fees and version at [SANS](https://www.sans.org/cyber-security-courses/ics-ot-cybersecurity-for-practitioners).
- **Technical reference:** [https://csrc.nist.gov/pubs/sp/800/82/r3/final](https://csrc.nist.gov/pubs/sp/800/82/r3/final) — supports selected concepts and does not define GIAC exam coverage.
- **Technical reference:** [https://www.cisa.gov/ics/Recommended-Practices](https://www.cisa.gov/ics/Recommended-Practices) — supports selected concepts and does not define GIAC exam coverage.
- **Technical reference:** [https://attack.mitre.org/](https://attack.mitre.org/) — supports selected concepts and does not define GIAC exam coverage.

**VERIFY CURRENT** — objective versions, thresholds, service behavior, standards, course access and related product details can change.
