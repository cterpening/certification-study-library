---
exam_code: ARCHIMATE-3-FOUNDATION
vendor_id: open-group
official_blueprint: https://help.opengroup.org/hc/en-us/articles/32127602186002-ArchiMate-3-Foundation-Certification-Overview
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# ArchiMate 3 Foundation Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The Open Group issuer pages are authoritative; verify current syllabus, exam plan and eligibility before booking.

**Route:** ArchiMate 3.2 notation/terminology; Foundation is separate from Practitioner. Self-study or accredited course routes.

**Scope limit:** This guide maps public summary areas only. It does not claim a complete weighted syllabus. Use the current conformance requirements for exact objective wording.

## Objective map

| Public topic area | Study focus |
|---|---|
| [Language structure](#topic-1) | Recognize the language structure, layers, aspects and relationships in the ArchiMate 3.2 specification. |
| [Core concepts](#topic-2) | Distinguish elements, relationships, viewpoints and model purpose. |
| [Notation and semantics](#topic-3) | Read notation and explain the meaning of a small model without treating diagram proximity as a relationship. |
| [Model interpretation](#topic-4) | Trace a simple change across business, application and technology concepts using consistent semantics. |

## Topic 1: Language structure

Recognize the language structure, layers, aspects and relationships in the ArchiMate 3.2 specification.

### Read the layer and aspect
A business actor or role is an active structure at the business layer; a business process represents behavior; a business object represents passive informational structure. At the application layer, application components, functions/services and data objects describe different parts of the same story. At the technology layer, nodes or system software are infrastructure concepts rather than the business outcome. Choose the modeling concept that matches the intended meaning, not the icon that looks familiar. Verify validity against the current language specification.

## Topic 2: Core concepts

Distinguish elements, relationships, viewpoints and model purpose.

### Separate elements, relationships and views
A model records architecture concepts and explicit relationships. A view presents a selected portion of a model for stakeholder concerns; a viewpoint describes conventions for constructing and interpreting a view. A finance stakeholder may need capability cost and dependencies; infrastructure teams may need deployment and technology dependencies. Different views can draw from the same model without asserting conflicting facts.

## Topic 3: Notation and semantics

Read notation and explain the meaning of a small model without treating diagram proximity as a relationship.

### Worked example: customer portal
A fictional organization handles requests through a business process supported by an application service. A component realizes an application function/service at an appropriate abstraction; a data object is used by application behavior. Show explicitly what serves what and who performs the behavior. A serving relationship describes functionality provided to another concept; a flow describes transfer, triggering expresses temporal/causal precedence, and access describes reading/writing passive structure. Do not interpret mere diagram proximity as a relationship. Check allowed element endpoints and direction in ArchiMate 3.2 before treating a visual as conformant.

## Topic 4: Model interpretation

Trace a simple change across business, application and technology concepts using consistent semantics.

### Model interpretation: change impact
Replace the old portal component in a proposed target architecture. Identify the business service consumers, underlying data and technology dependencies, requirements and transition work. A model can include motivation/strategy and implementation/migration concepts alongside core layers. Use a gap/transition view for delivery rather than flooding a business view with infrastructure detail. Evidence: a trace from requirement to service and dependency, with explicit unknowns. No official diagram or test item was copied.

> **Related item:** The issuer program pages provide current route and candidate context; they do not expand the public scope map.

> **About related items:** A related item supplies useful context and does not expand the public objective map.

## Readiness check

**Scenario:** A transformation proposal lists a target state but no baseline, stakeholder decision or evidence. What should be added?

**Answer checkpoint:** Establish the current state and stakeholder concern, map the relevant architecture or risk concepts, make assumptions explicit, identify decision ownership and define evidence that would show whether the change achieved its goal.

## Scenario checks and exam distinctions

Original learning scenarios, not actual exam items.

### Knowledge checks

1. An order process needs a customer record. Which aspect describes the record?
2. A support team asks whether an app serves a business process. Does placing icons side by side establish this?
3. What is the distinction between viewpoint and view?
4. Which relationship describes transfer, and which is suited to sequence/causality?
5. An application component and business actor are both active concepts. Are they interchangeable?
6. A service is provided by implementation behavior. Which idea connects concrete implementation to abstraction?
7. Why can two views show different elements without contradicting each other?
8. An app is retired. What should a change-impact model trace?

### Answer checkpoints

1. Passive structure; the process is behavior and the record is accessed.
2. No. Use an explicit valid relationship, direction and documented semantics.
3. A viewpoint sets conventions for stakeholder concerns; a view is the resulting representation.
4. Flow represents transfer; triggering describes temporal or causal precedence.
5. No. They are in distinct layers and convey different roles.
6. Realization, with permitted endpoints and semantics checked in the specification.
7. They select concerns from a consistent underlying model; omission is not disagreement.
8. Supported business/service behavior, dependent components, data and technology, plus requirements and migration boundaries.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| Active structure | An element that can perform behavior. |
| Behavior | Activity, function, process or service represented in a model. |
| Passive structure | Information or other object acted upon or accessed. |
| Viewpoint | Conventions addressing selected stakeholder concerns. |
| View | Representation selected for a set of concerns. |
| Serving | Relationship indicating provision of functionality. |
| Flow | Transfer relationship representing what moves between elements. |
| Triggering | Temporal or causal precedence. |
| Access | Relationship to passive structure, e.g. read or write. |
| Realization | More concrete element realizing a more abstract concept. |
| Layer | Business, application or technology abstraction context. |

## Places to learn

This is a curated starting point, not a complete list.

- [Open Group certification overview](https://help.opengroup.org/hc/en-us/articles/32127602186002-ArchiMate-3-Foundation-Certification-Overview) — identity and public scope. **About 10–15 minutes** to review; details vary by credential.
- [Open Group exam-based certifications](https://help.opengroup.org/hc/en-us/categories/32236278835986-Knowledge-Based-Certification-Exam-Based) — current candidate routes and program context. **About 10 minutes**; recheck current availability.
- Use the issuer’s current conformance requirements or referenced standard for precise topic wording. Some standards and accredited course materials may require purchase; this guide does not reproduce protected content.

**VERIFY CURRENT** syllabus version, exam plan, prerequisite, languages and delivery details before registering.
