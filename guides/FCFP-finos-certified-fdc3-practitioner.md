---
exam_code: FCFP
vendor_id: linux-foundation
official_blueprint: https://training.linuxfoundation.org/certification/finos-certified-fdc3-practitioner/
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# FCFP FINOS Certified FDC3 Practitioner Study Guide

> **Independent AI-assisted resource — REVIEW REQUIRED; HUMAN REVIEW PENDING.** This limited first guide is based on the public objective map captured 2026-12-23. Explanatory depth, full objective-to-source validation and product labs still need work. The [official Linux Foundation exam page](https://training.linuxfoundation.org/certification/finos-certified-fdc3-practitioner/) is authoritative.

**Official objective baseline:** 2026-12-23; 5 weighted domains, total 100%<br>
**Official delivery snapshot:** This exam is an online, proctored, multiple-choice exam.; Certification Valid for 2 Years; Duration of Exam 90 minutes<br>
**VERIFY CURRENT:** Recheck the live version, eligibility, format, date, price, availability and blueprint before scheduling.

## How to use this limited guide

> **About related items:** A `Related item:` callout explains prerequisite, operational or adjacent concepts that help make an objective easier to understand. It is supporting context, not a claim that the topic is an exam objective.

Use the published domain map to plan study. For each competency, write a plain-language explanation, locate current authoritative documentation, and record observable evidence. Add a lab only when the official objectives and current documentation support a safe, reversible exercise. This guide remains **review-required** because it does not yet explain every competency in depth or establish that every claim and exercise has been verified.

## Published objective map

| Official domain | Weight | Guide section |
|---|---:|---|
| Fundamentals | 20% | [Domain 1](#domain-1) |
| FDC3 Components | 20% | [Domain 2](#domain-2) |
| FDC3 Standard API | 34% | [Domain 3](#domain-3) |
| Security | 10% | [Domain 4](#domain-4) |
| Interoperability Design | 16% | [Domain 5](#domain-5) |

## Domain study prompts

### Domain 1

**Fundamentals — 20%**

**Published competencies:**
- FDC3 and the Fintech Open Source Foundation (FINOS)
- The FDC3 Charter
- FDC3 Personas
- Compliance and Conformance Testing
- Publishing Your Application

**Study task:** Use an original scenario involving FDC3 and the Fintech Open Source Foundation (FINOS); The FDC3 Charter; FDC3 Personas. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Fundamentals*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 2

**FDC3 Components — 20%**

**Published competencies:**
- Desktop Agents
- Context Data
- Standard Contexts
- Intents
- Apps, App Directory, Records, and Endpoints

**Study task:** Use an original scenario involving Desktop Agents; Context Data; Standard Contexts. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *FDC3 Components*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 3

**FDC3 Standard API — 34%**

**Published competencies:**
- Channels
- Finding and Raising Intents
- Results
- Opening Apps
- Metadata
- Error Handling
- API Access
- App Instances

**Study task:** Use an original scenario involving Channels; Finding and Raising Intents; Results. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *FDC3 Standard API*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 4

**Security — 10%**

**Published competencies:**
- Trust Between Components
- 3rd Party App Directories
- Data Loss Prevention

**Study task:** Use an original scenario involving Trust Between Components; 3rd Party App Directories; Data Loss Prevention. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Security*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

### Domain 5

**Interoperability Design — 16%**

**Published competencies:**
- Use Case Scenarios for FDC3
- Good Interop Design Theory
- Unsupported Use Cases

**Study task:** Use an original scenario involving Use Case Scenarios for FDC3; Good Interop Design Theory; Unsupported Use Cases. Explain the terms, relevant inputs or decision, evidence to inspect, and one likely failure mode. Confirm product-specific behavior in current official docs and mark unresolved details **VERIFY CURRENT**.

**Readiness check:** Can you explain the competencies in *Interoperability Design*, distinguish a suitable approach from a neighboring one, and name evidence that would show it worked? For a performance exam, practice only in an authorized disposable environment. This guide did not execute a lab.

## Known gaps and next work

This first pass preserves the issuer objective map and points to official references. It does not yet provide complete technical explanations, objective-specific comparisons, comprehensive failure/recovery examples, detailed lab instructions or guide-wide claim validation. Learning links are starting points only. Keep the **review-required** status until those gaps and the source gate are addressed.

## Readiness checklist

- [ ] I can explain each published domain and competency in my own words.
- [ ] I can support material technical claims with current authoritative sources.
- [ ] I practiced safely where the objective requires hands-on work; I used no dumps or recalled questions.
- [ ] I checked every **VERIFY CURRENT** item against current official sources.
- [ ] I reviewed the live exam contract before scheduling.

## Applied interoperability decisions

Use [FDC3 documentation](https://fdc3.finos.org/) to design fictitious financial workstation apps for research, pricing and portfolio monitoring. The goal is interoperable workflows, not shared administrative privileges.

| Requirement | FDC3 concept | Verification |
|---|---|---|
| Discover compatible application | App directory metadata and desktop agent capabilities | advertised application identity and supported intents |
| Share selected instrument | Structured context with agreed type and documented identifiers | receivers parse identical instrument meaning |
| Update listeners on shared workspace | Channel association and context broadcast | intended app receives context while unrelated group does not |
| Ask another app to open a specific view | Raise an intent with appropriate context | compatible handler and observed operation result |
| Start app | Desktop-agent open capability with appropriate identity/context | launched app and where supported its received context |
| Protect user or client data | Limit context to needed fields and enforce app authorization | no unexpected sensitive payload or unauthorized action |

### Tabletop: research to instrument view

Draw a research app, pricing viewer and portfolio app. A fictional instrument selection is represented by an approved instrument identifier and type. The research app broadcasts that context on its channel; describe which subscribed apps should respond. Then choose an intent operation to explicitly open the instrument view and specify behavior when multiple handlers or no handlers are available. Remove confidential client identifiers from any shared context that does not need them. Test with an unknown instrument type and a receiver that lacks the intended capability; report unsupported behavior explicitly rather than silently guessing.

**VERIFY CURRENT:** API versions, channel rules, app directories, resolver behavior and desktop-agent support vary by implementation. This tabletop was not executed.

## Scenario checks and exam distinctions

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. What problem does FDC3 seek to address in a multi-app financial desktop?
2. How does a context object differ from an intent?
3. Which mechanism shares selection state with subscribed apps?
4. An app receives a valid context but cannot display it. Which interoperability detail is missing?
5. Why isn't a compatible intent handler proof the action is authorized?
6. Two apps could resolve the same intent. What should govern the actual choice?
7. Why should a context broadcast exclude private account information unless necessary and approved?
8. What evidence demonstrates interoperability beyond successful API invocation?

### Answer checkpoints

1. Standardized cross-application workflows and data exchange without custom point-to-point integrations for every pair.
2. Context represents structured information, while intent expresses a requested action with optional relevant context.
3. Channel-based broadcast and context listeners as supported by the desktop agent.
4. Semantic agreement and compatible context type/identifier handling; check advertised capability and supported schema.
5. Handler capability describes what it can do, not which user or record is authorized; enforce application and organizational policy.
6. Supported intent resolution behavior and applicable user/application selection; handle no-handler or multiple-handler outcomes explicitly.
7. Subscribers may not need or be entitled to private data. Minimize payload, verify recipients and apply appropriate permissions.
8. Correct handler resolution, received context, successful rendering/action and negative tests for unsupported or unauthorized behavior.

### Distinctions to retain

- Data context versus requested intent; channel membership versus application permissions.
- Desktop agent mediates interactions; apps own their business logic.
- Successful message delivery versus correct business outcome.

Readiness evidence: explain the fixture and predict behavior for valid, unsupported and disallowed context/intent requests.

## Key terms and phrases

| Term or phrase | Objective section |
|---|---|
| FDC3 and the Fintech Open Source Foundation (FINOS) | [Domain 1](#domain-1) |
| The FDC3 Charter | [Domain 1](#domain-1) |
| FDC3 Personas | [Domain 1](#domain-1) |
| Compliance and Conformance Testing | [Domain 1](#domain-1) |
| Publishing Your Application | [Domain 1](#domain-1) |
| Desktop Agents | [Domain 2](#domain-2) |
| Context Data | [Domain 2](#domain-2) |
| Standard Contexts | [Domain 2](#domain-2) |
| Intents | [Domain 2](#domain-2) |
| Apps, App Directory, Records, and Endpoints | [Domain 2](#domain-2) |
| Channels | [Domain 3](#domain-3) |
| Finding and Raising Intents | [Domain 3](#domain-3) |
| Results | [Domain 3](#domain-3) |
| Opening Apps | [Domain 3](#domain-3) |
| Metadata | [Domain 3](#domain-3) |
| Error Handling | [Domain 3](#domain-3) |
| API Access | [Domain 3](#domain-3) |
| App Instances | [Domain 3](#domain-3) |
| Trust Between Components | [Domain 4](#domain-4) |
| 3rd Party App Directories | [Domain 4](#domain-4) |
| Data Loss Prevention | [Domain 4](#domain-4) |
| Use Case Scenarios for FDC3 | [Domain 5](#domain-5) |
| Good Interop Design Theory | [Domain 5](#domain-5) |
| Unsupported Use Cases | [Domain 5](#domain-5) |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume everything. Choose references that fit your gaps; reading, note-taking, lab setup and review add time beyond the estimates below.

| Resource | Access | Estimated time | Best use and caveat |
|---|---|---:|---|
| [FDC3 documentation](https://fdc3.finos.org/) | Public | No publisher duration stated | Official technical reference; select relevant mapped pages. Product versions and feature maturity can change. |
| [Official exam objectives](https://training.linuxfoundation.org/certification/finos-certified-fdc3-practitioner/) | Public | About 1–2 hours to map (library estimate) | Defines the exam scope baseline; it is not a complete course. |

Use the central [learning resources catalog](../docs/LEARNING-RESOURCES.md) for shared routes. This page has no **Sources + objectives checked** or community-review status.
