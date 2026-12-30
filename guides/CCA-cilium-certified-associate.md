---
exam_code: CCA
vendor_id: linux-foundation
official_blueprint: https://training.linuxfoundation.org/certification/cilium-certified-associate-cca/
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# CCA Cilium Certified Associate Study Guide

> **Independent AI-assisted resource — REVIEW REQUIRED; HUMAN REVIEW PENDING.** This limited first guide is based on the public objective map captured 2026-12-23. Explanatory depth, full objective-to-source validation and product labs still need work. The [official Linux Foundation exam page](https://training.linuxfoundation.org/certification/cilium-certified-associate-cca/) is authoritative.

**Official objective baseline:** 2026-12-23; 8 weighted domains, total 100%<br>
**Official delivery snapshot:** This exam is an online, proctored, multiple-choice exam.; Certification Valid for 2 Years; Duration of Exam 90 minutes<br>
**VERIFY CURRENT:** Recheck the live version, eligibility, format, date, price, availability and blueprint before scheduling.

## How to use this limited guide

> **About related items:** A `Related item:` callout explains prerequisite, operational or adjacent concepts that help make an objective easier to understand. It is supporting context, not a claim that the topic is an exam objective.

Use the published domain map to plan study. For each competency, write a plain-language explanation, locate current authoritative documentation, and record observable evidence. Add a lab only when the official objectives and current documentation support a safe, reversible exercise. This guide remains **review-required** because it does not yet explain every competency in depth or establish that every claim and exercise has been verified.

## Published objective map

| Official domain | Weight | Guide section |
|---|---:|---|
| Architecture | 20% | [Domain 1](#domain-1) |
| Network Policy | 18% | [Domain 2](#domain-2) |
| Service Mesh | 16% | [Domain 3](#domain-3) |
| Network Observability | 10% | [Domain 4](#domain-4) |
| Installation and Configuration | 10% | [Domain 5](#domain-5) |
| Cluster Mesh | 10% | [Domain 6](#domain-6) |
| eBPF | 10% | [Domain 7](#domain-7) |
| BGP and External Networking | 6% | [Domain 8](#domain-8) |

## Domain study prompts

### Domain 1

**Architecture — 20%**

**Published competencies:**
- Understand the Role of Cilium in Kubernetes Environments
- Cilium Architecture
- IP Address Management (IPAM) with Cilium
- Cilium Component Roles
- Datapath Models

**Study task:** Use an original scenario involving Understand the Role of Cilium in Kubernetes Environments; Cilium Architecture; IP Address Management (IPAM) with Cilium. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Architecture*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 2

**Network Policy — 18%**

**Published competencies:**
- Interpret Cilium Network Polices and Intent
- Understand Cilium's Identity-based Network Security Model
- Policy Enforcement Modes
- Policy Rule Structure
- Kubernetes Network Policies versus Cilium Network Policies

**Study task:** Use an original scenario involving Interpret Cilium Network Polices and Intent; Understand Cilium's Identity-based Network Security Model; Policy Enforcement Modes. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Network Policy*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 3

**Service Mesh — 16%**

**Published competencies:**
- Know How to use Ingress or Gateway API for Ingress Routing
- Service Mesh Use Cases
- Understand the Benefits of Gateway API over Ingress
- Encrypting Traffic in Transit with Cilium
- Sidecar-based versus Sidecarless Architectures

**Study task:** Use an original scenario involving Know How to use Ingress or Gateway API for Ingress Routing; Service Mesh Use Cases; Understand the Benefits of Gateway API over Ingress. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Service Mesh*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 4

**Network Observability — 10%**

**Published competencies:**
- Understand the Observability Capabilities of Hubble
- Enabling Layer 7 Protocol Visibility
- Know How to Use Hubble from the Command Line or the Hubble UI

**Study task:** Use an original scenario involving Understand the Observability Capabilities of Hubble; Enabling Layer 7 Protocol Visibility; Know How to Use Hubble from the Command Line or the Hubble UI. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Network Observability*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 5

**Installation and Configuration — 10%**

**Published competencies:**
- Know How to Use Cilium CLI to Query and Modify the Configuration
- Using Cilium CLI to Install Cilium, Run Connectivity Tests, and Monitor its Status

**Study task:** Use an original scenario involving Know How to Use Cilium CLI to Query and Modify the Configuration; Using Cilium CLI to Install Cilium, Run Connectivity Tests, and Monitor its Status. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Installation and Configuration*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 6

**Cluster Mesh — 10%**

**Published competencies:**
- Understand the Benefits of Cluster Mesh for Multi-cluster Connectivity
- Achieve Service Discovery and Load Balancing Across Clusters with Cluster Mesh

**Study task:** Use an original scenario involving Understand the Benefits of Cluster Mesh for Multi-cluster Connectivity; Achieve Service Discovery and Load Balancing Across Clusters with Cluster Mesh. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Cluster Mesh*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 7

**eBPF — 10%**

**Published competencies:**
- Understand the Role of eBPF in Cilium
- eBPF Key Benefits
- eBPF-based Platforms versus IPtables-based Platforms

**Study task:** Use an original scenario involving Understand the Role of eBPF in Cilium; eBPF Key Benefits; eBPF-based Platforms versus IPtables-based Platforms. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *eBPF*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 8

**BGP and External Networking — 6%**

**Published competencies:**
- Egress Connectivity Requirements
- Understand Options to Connect Cilium-managed Clusters with External Networks

**Study task:** Use an original scenario involving Egress Connectivity Requirements; Understand Options to Connect Cilium-managed Clusters with External Networks. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *BGP and External Networking*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

## Known gaps and next work

This first pass preserves the issuer objective map and points to official references. It does not yet provide complete technical explanations, objective-specific comparisons, comprehensive failure/recovery examples, detailed lab instructions or guide-wide claim validation. Learning links are starting points only. Keep the **review-required** status until those gaps and the source gate are addressed.

## Readiness checklist

- [ ] I can explain each published domain and competency in my own words.
- [ ] I can support material technical claims with current authoritative sources.
- [ ] I practiced safely where the objective requires hands-on work; I used no dumps or recalled questions.
- [ ] I checked every **VERIFY CURRENT** item against current official sources.
- [ ] I reviewed the live exam contract before scheduling.

## Applied architecture and failure modes

Cilium uses eBPF-backed network enforcement and visibility; Hubble is the observability layer built around Cilium's data-plane information. Start with the [Cilium/Hubble introduction](https://docs.cilium.io/en/stable/overview/intro/) and verify feature details for the deployed version. For a shop with frontend, checkout API and database, derive network identity from intended workload labels instead of manually maintaining changing Pod IP allowlists.

| Requirement | Choose or inspect | Evidence |
|---|---|---|
| Workload microsegmentation | identity-based network policy with explicit allowed peers and ports | normal frontend→API flow and denied frontend→DB flow |
| Observe a failed call | inspect Hubble flows and protocol-specific data where enabled | source/destination identities, timestamps, forwarding/drop verdict and reason |
| Shared external entry point | ingress or Gateway API using a supported configuration | controller/route status, backend readiness, actual request |
| Enforce L7 HTTP rules | supported L7 proxy/policy; distinguish it from L3/L4 | path/method-specific permitted/denied requests where enabled |
| Multicluster service | Cluster Mesh discovery/connectivity and compatible configuration | remote endpoints and behavior when one cluster is unavailable |
| Advertise reachable prefixes | BGP configuration with external peers where appropriate | session state, advertisements and routes; still check data-plane forwarding |

### Tabletop: deny a network path without breaking DNS

In an isolated fixture, sketch three labeled workloads, the DNS dependency and two clients. Intended traffic is frontend→API TCP 443, API→database TCP 5432, no direct frontend→database. Describe Cilium identity selection and predict Hubble evidence for allowed and dropped requests. Include DNS access if the workload needs names and a negative test for unrelated peers. If the desired flow drops, verify identities, relevant policies, port and DNS before changing rules. Repeat tests after a scoped adjustment. **VERIFY CURRENT:** check version, enabled dataplane/mesh features, CLI syntax and Hubble availability first. Not executed.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice prompts added December 30, 2026. They are not recalled exam questions.

1. Why prefer workload identity over fixed Pod IPs in Cilium's policy model?
2. Which Cilium-related component is suited to observing a dropped network flow?
3. A policy allows TCP 443. Does that alone distinguish specific HTTP methods and paths?
4. A route object is configured for ingress. Which additional evidence proves useful routing?
5. What distinct role does eBPF play in the Cilium design?
6. Why does a successful BGP peering session not prove application traffic succeeds?
7. Two clusters share a service; which capability is aimed at inter-cluster connectivity and service discovery?
8. A new workload cannot resolve service names after isolation changes. What should you examine before allowing all traffic?

### Answer checkpoints

1. Identities follow workload attributes, allowing policy to survive changes in individual addresses. Verify labels and identity assignments.
2. Hubble provides distributed flow visibility, including relevant policy verdicts and protocol observations where enabled. Check timestamps and endpoints.
3. No. Port-level rules are L4; path and method require supported L7 processing and policy configuration.
4. Accepted/programmed route status, ready backend and a working client request, plus negative tests.
5. eBPF provides programmable kernel mechanisms used for networking/security and visibility. It is not itself a policy language or an external routing protocol.
6. BGP communicates routes; forwarding, firewall decisions, Service selection and readiness remain distinct. Verify installed routes and end-to-end traffic.
7. Cluster Mesh. Validate cross-cluster connectivity, identity and discovery prerequisites and failure behavior.
8. Inspect DNS permissions and flows, resolver destinations and expected names; grant only required dependencies instead of abandoning isolation.

### Distinctions to retain

- Agent/data plane enforces; Hubble observes; neither proves business success without application evidence.
- L3/L4 decisions use network identity/address and transport/port; L7 can evaluate protocol details where supported.
- BGP advertisement and actual forwarding are separate; multicluster discovery requires more than a single reachable IP.

Readiness evidence: annotate the six decisions and practice supported CLI/status/flow inspection on disposable infrastructure before relying on the guide as full preparation.

## Key terms and phrases

| Term or phrase | Objective section |
|---|---|
| Understand the Role of Cilium in Kubernetes Environments | [Domain 1](#domain-1) |
| Cilium Architecture | [Domain 1](#domain-1) |
| IP Address Management (IPAM) with Cilium | [Domain 1](#domain-1) |
| Cilium Component Roles | [Domain 1](#domain-1) |
| Datapath Models | [Domain 1](#domain-1) |
| Interpret Cilium Network Polices and Intent | [Domain 2](#domain-2) |
| Understand Cilium's Identity-based Network Security Model | [Domain 2](#domain-2) |
| Policy Enforcement Modes | [Domain 2](#domain-2) |
| Policy Rule Structure | [Domain 2](#domain-2) |
| Kubernetes Network Policies versus Cilium Network Policies | [Domain 2](#domain-2) |
| Know How to use Ingress or Gateway API for Ingress Routing | [Domain 3](#domain-3) |
| Service Mesh Use Cases | [Domain 3](#domain-3) |
| Understand the Benefits of Gateway API over Ingress | [Domain 3](#domain-3) |
| Encrypting Traffic in Transit with Cilium | [Domain 3](#domain-3) |
| Sidecar-based versus Sidecarless Architectures | [Domain 3](#domain-3) |
| Understand the Observability Capabilities of Hubble | [Domain 4](#domain-4) |
| Enabling Layer 7 Protocol Visibility | [Domain 4](#domain-4) |
| Know How to Use Hubble from the Command Line or the Hubble UI | [Domain 4](#domain-4) |
| Know How to Use Cilium CLI to Query and Modify the Configuration | [Domain 5](#domain-5) |
| Using Cilium CLI to Install Cilium, Run Connectivity Tests, and Monitor its Status | [Domain 5](#domain-5) |
| Understand the Benefits of Cluster Mesh for Multi-cluster Connectivity | [Domain 6](#domain-6) |
| Achieve Service Discovery and Load Balancing Across Clusters with Cluster Mesh | [Domain 6](#domain-6) |
| Understand the Role of eBPF in Cilium | [Domain 7](#domain-7) |
| eBPF Key Benefits | [Domain 7](#domain-7) |
| eBPF-based Platforms versus IPtables-based Platforms | [Domain 7](#domain-7) |
| Egress Connectivity Requirements | [Domain 8](#domain-8) |
| Understand Options to Connect Cilium-managed Clusters with External Networks | [Domain 8](#domain-8) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. Choose references that fit your gaps; reading, note-taking, lab setup and review add time beyond the estimates below.

| Resource | Access | Estimated time | Best use and caveat |
|---|---|---:|---|
| [Cilium introduction](https://docs.cilium.io/en/stable/overview/intro/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [Hubble observability](https://docs.cilium.io/en/stable/observability/hubble/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [Introduction to Cilium (LFS146)](https://training.linuxfoundation.org/training/introduction-to-cilium-lfs146/) | Free/public | About 26 hours (publisher estimate) | Free course with labs. It covers Cilium but does not claim complete CCA preparation; check kernel, cluster and CNI prerequisites. |
| [Official exam objectives](https://training.linuxfoundation.org/certification/cilium-certified-associate-cca/) | Public | About 1–2 hours to map (library estimate) | Defines the exam scope baseline; it is not a complete course. |
| [CNCF public curriculum index](https://github.com/cncf/curriculum/blob/main/README.md) | Public | About 1–2 hours to locate and map (library estimate) | Objective aid, not a tutorial; use the current Linux Foundation exam page if details differ. |

Use the central [learning resources catalog](../docs/LEARNING-RESOURCES.md) for shared routes. This page has no **Sources + objectives checked** or community-review status.
