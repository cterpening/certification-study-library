---
exam_code: HFCP
vendor_id: linux-foundation
official_blueprint: https://training.linuxfoundation.org/certification/hyperledger-fabric-certified-practitioner-hfcp/
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# HFCP Hyperledger Fabric Certified Practitioner Study Guide

> **Independent AI-assisted resource — REVIEW REQUIRED; HUMAN REVIEW PENDING.** This limited first guide is based on the public objective map captured 2026-12-23. Explanatory depth, full objective-to-source validation and product labs still need work. The [official Linux Foundation exam page](https://training.linuxfoundation.org/certification/hyperledger-fabric-certified-practitioner-hfcp/) is authoritative.

**Official objective baseline:** 2026-12-23; 4 weighted domains, total 100%<br>
**Official delivery snapshot:** This exam is an online, proctored, multiple-choice test.; The exam is based on Fabric v2.5; Duration of Exam 90 Minutes; Certification Valid for 2 Years<br>
**VERIFY CURRENT:** Recheck the live version, eligibility, format, date, price, availability and blueprint before scheduling.

## How to use this limited guide

> **About related items:** A `Related item:` callout explains prerequisite, operational or adjacent concepts that help make an objective easier to understand. It is supporting context, not a claim that the topic is an exam objective.

Use the published domain map to plan study. For each competency, write a plain-language explanation, locate current authoritative documentation, and record observable evidence. Add a lab only when the official objectives and current documentation support a safe, reversible exercise. This guide remains **review-required** because it does not yet explain every competency in depth or establish that every claim and exercise has been verified.

## Published objective map

| Official domain | Weight | Guide section |
|---|---:|---|
| Fundamentals of Blockchain | 16% | [Domain 1](#domain-1) |
| Hyperledger Fabric Networks | 36% | [Domain 2](#domain-2) |
| Smart Contracts | 24% | [Domain 3](#domain-3) |
| Client Applications | 24% | [Domain 4](#domain-4) |

## Domain study prompts

### Domain 1

**Fundamentals of Blockchain — 16%**

**Published competencies:**
- Distributed Ledgers
- Smart Contracts
- Consensus
- Hyperledger Fabric Model
- Business Benefits

**Study task:** Use an original scenario involving Distributed Ledgers; Smart Contracts; Consensus. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Fundamentals of Blockchain*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 2

**Hyperledger Fabric Networks — 36%**

**Published competencies:**
- Network Structure
- Transaction Flow
- Ordering Service
- Peers and World State Storage
- Network Creation
- Membership Service Providers
- Maintenance and Operation
- Channel-related Operations
- Design and Deployment of Production Networks

**Study task:** Use an original scenario involving Network Structure; Transaction Flow; Ordering Service. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Hyperledger Fabric Networks*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 3

**Smart Contracts — 24%**

**Published competencies:**
- Design and Implementation
- Chaincode Lifecycle
- Reading and Modifying the Ledger State
- Executing Queries on the Ledger
- Private Data and Private Data Collections
- State-based Endorsement Policies

**Study task:** Use an original scenario involving Design and Implementation; Chaincode Lifecycle; Reading and Modifying the Ledger State. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Smart Contracts*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 4

**Client Applications — 24%**

**Published competencies:**
- Gateway Model
- Peer Gateway Service
- Smart Contract Invocation
- Chaincode and Block Eventing
- Offline Signing

**Study task:** Use an original scenario involving Gateway Model; Peer Gateway Service; Smart Contract Invocation. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Client Applications*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

## Known gaps and next work

This first pass preserves the issuer objective map and points to official references. It does not yet provide complete technical explanations, objective-specific comparisons, comprehensive failure/recovery examples, detailed lab instructions or guide-wide claim validation. Learning links are starting points only. Keep the **review-required** status until those gaps and the source gate are addressed.

## Readiness checklist

- [ ] I can explain each published domain and competency in my own words.
- [ ] I can support material technical claims with current authoritative sources.
- [ ] I practiced safely where the objective requires hands-on work; I used no dumps or recalled questions.
- [ ] I checked every **VERIFY CURRENT** item against current official sources.
- [ ] I reviewed the live exam contract before scheduling.

## Applied permissioned ledger and transaction decisions

Use [Hyperledger Fabric documentation](https://hyperledger-fabric.readthedocs.io/en/latest/) to design a fictional supplier delivery ledger shared by buyer and supplier organizations.

| Requirement | Fabric concept | Evidence |
|---|---|---|
| Authenticate participants | identities, certificates and membership configuration | intended membership and permitted requests |
| Keep shared transaction history | channel and ledger | authorized participant view, block and world-state evidence |
| Apply business rules | chaincode/smart contract | deterministic simulated results and required endorsement |
| Agree transaction order | ordering service | ordered block; ordering alone is not validity |
| Check changes before commit | peer validation including endorsement and version conflicts | transaction validation status and resulting world state |
| Initiate client operation | gateway/client application | proposal, transaction ID and commit status |

### Tabletop: conflicting delivery updates

Two authorized apps read the same asset state and propose separate updates. Both may simulate successfully, but only one can commit a conflicting state change if validation detects stale read versions. Record proposal endorsement, ordering, validation and resulting state distinctly. Add a requirement for buyer and supplier approval: outline endorsement policy and test missing versus sufficient endorsements; do not assume an orderer executes business logic. Decide which business data should be shared or withheld based on channel/private-data policy and application access requirements.

**VERIFY CURRENT:** network configuration, chaincode lifecycle and client APIs are release-specific. No transactions were executed.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. What distinguishes permissioned membership from arbitrary participation?
2. What does an endorsing peer do compared with an ordering service?
3. If a transaction reaches an ordered block, has its state update necessarily succeeded?
4. Two updates simulate against the same prior asset version. Why might the later transaction be invalid?
5. What does world state represent versus block history?
6. Why is a client submission acknowledgement insufficient to tell a supplier its delivery update succeeded?
7. What should an endorsement test demonstrate for two required organizations?
8. Does a shared channel mean every business field must be disclosed to every participant?

### Answer checkpoints

1. Membership configuration establishes trusted identities and authorization rules; permission depends on policy, not mere network reachability.
2. Endorsers simulate and endorse results under policy; orderers establish transaction order and produce blocks.
3. No. Peer validation decides whether an ordered transaction may change world state. Inspect commit validity.
4. A conflicting committed update can invalidate the later simulation's read versions, depending on the conflict; inspect validation status.
5. World state supplies current key/value state, while ledger history records transactions and validation history.
6. Submission and successful commit are distinct. Track transaction ID and validation/commit status before reporting success.
7. Failure when required endorsement is missing and acceptance when all necessary policy conditions are satisfied, plus resulting state evidence.
8. No. Design channel membership, private-data sharing and app authorization for intended disclosure boundaries.

### Distinctions to retain

- Identity, endorsement, ordering and validation are distinct.
- A committed block is not proof that every enclosed transaction changed state.
- World state, ledger history and application confirmation answer different questions.

Readiness evidence: narrate the transaction path and identify the evidence for one policy failure and one conflict.

## Key terms and phrases

| Term or phrase | Objective section |
|---|---|
| Distributed Ledgers | [Domain 1](#domain-1) |
| Smart Contracts | [Domain 1](#domain-1) |
| Consensus | [Domain 1](#domain-1) |
| Hyperledger Fabric Model | [Domain 1](#domain-1) |
| Business Benefits | [Domain 1](#domain-1) |
| Network Structure | [Domain 2](#domain-2) |
| Transaction Flow | [Domain 2](#domain-2) |
| Ordering Service | [Domain 2](#domain-2) |
| Peers and World State Storage | [Domain 2](#domain-2) |
| Network Creation | [Domain 2](#domain-2) |
| Membership Service Providers | [Domain 2](#domain-2) |
| Maintenance and Operation | [Domain 2](#domain-2) |
| Channel-related Operations | [Domain 2](#domain-2) |
| Design and Deployment of Production Networks | [Domain 2](#domain-2) |
| Design and Implementation | [Domain 3](#domain-3) |
| Chaincode Lifecycle | [Domain 3](#domain-3) |
| Reading and Modifying the Ledger State | [Domain 3](#domain-3) |
| Executing Queries on the Ledger | [Domain 3](#domain-3) |
| Private Data and Private Data Collections | [Domain 3](#domain-3) |
| State-based Endorsement Policies | [Domain 3](#domain-3) |
| Gateway Model | [Domain 4](#domain-4) |
| Peer Gateway Service | [Domain 4](#domain-4) |
| Smart Contract Invocation | [Domain 4](#domain-4) |
| Chaincode and Block Eventing | [Domain 4](#domain-4) |
| Offline Signing | [Domain 4](#domain-4) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. Choose references that fit your gaps; reading, note-taking, lab setup and review add time beyond the estimates below.

| Resource | Access | Estimated time | Best use and caveat |
|---|---|---:|---|
| [Hyperledger Fabric documentation](https://hyperledger-fabric.readthedocs.io/en/latest/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [Official exam objectives](https://training.linuxfoundation.org/certification/hyperledger-fabric-certified-practitioner-hfcp/) | Public | About 1–2 hours to map (library estimate) | Defines the exam scope baseline; it is not a complete course. |

Use the central [learning resources catalog](../docs/LEARNING-RESOURCES.md) for shared routes. This page has no **Sources + objectives checked** or community-review status.
