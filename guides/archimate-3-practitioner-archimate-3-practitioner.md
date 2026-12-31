---
exam_code: ARCHIMATE-3-PRACTITIONER
vendor_id: open-group
official_blueprint: https://help.opengroup.org/hc/en-us/articles/32115890396562-ArchiMate-Certification-Exam-Q-As
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# ArchiMate 3 Practitioner Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The Open Group issuer pages are authoritative; verify current syllabus, exam plan and eligibility before booking.

**Route:** Separate practitioner assessment; Part 2 is open-book and references the ArchiMate 3.2 Specification.

**Scope limit:** This guide maps public summary areas only. It does not claim a complete weighted syllabus. Use the current conformance requirements for exact objective wording.

## Objective map

| Public topic area | Study focus |
|---|---|
| [Modeling language in practice](#topic-1) | Apply ArchiMate elements and relationships to communicate a stakeholder concern. |
| [Viewpoints and concerns](#topic-2) | Choose a viewpoint that addresses a stakeholder concern while excluding distracting detail. |
| [Cross-layer relationships](#topic-3) | Model traceable relationships among business, application and technology behavior/structure. |
| [Scenario interpretation](#topic-4) | Review a model for semantic consistency, ambiguity and missing dependencies. |

## Topic 1: Modeling language in practice

Apply ArchiMate elements and relationships to communicate a stakeholder concern.

**Worked exercise:** Apply this topic to a fictional organization. State the goal, assumptions, evidence, one trade-off and a testable next step. Label any design choice that is your own example rather than issuer wording.

## Topic 2: Viewpoints and concerns

Choose a viewpoint that addresses a stakeholder concern while excluding distracting detail.

**Worked exercise:** Apply this topic to a fictional organization. State the goal, assumptions, evidence, one trade-off and a testable next step. Label any design choice that is your own example rather than issuer wording.

## Topic 3: Cross-layer relationships

Model traceable relationships among business, application and technology behavior/structure.

**Worked exercise:** Apply this topic to a fictional organization. State the goal, assumptions, evidence, one trade-off and a testable next step. Label any design choice that is your own example rather than issuer wording.

## Topic 4: Scenario interpretation

Review a model for semantic consistency, ambiguity and missing dependencies.

**Worked exercise:** Apply this topic to a fictional organization. State the goal, assumptions, evidence, one trade-off and a testable next step. Label any design choice that is your own example rather than issuer wording.

> **Related item:** The issuer program pages provide current route and candidate context; they do not expand the public scope map.

> **About related items:** A related item supplies useful context and does not expand the public objective map.

## Readiness check

**Scenario:** A transformation proposal lists a target state but no baseline, stakeholder decision or evidence. What should be added?

**Answer checkpoint:** Establish the current state and stakeholder concern, map the relevant architecture or risk concepts, make assumptions explicit, identify decision ownership and define evidence that would show whether the change achieved its goal.

## Applied learning and worked examples

### Choose a model that answers a real concern

Suppose an organization wants to modernize employee onboarding. A sponsor asks why the change matters; model motivations such as a driver (slow onboarding), goal (faster reliable access), outcome (staff can begin work on time) and requirements (approved identity and traceability). A capability describes what the organization needs to be able to do; a process describes how work is performed. Keep a service (behavior made available to a consumer) distinct from the actor or component that performs it. Show only what is needed by the stakeholder. A viewpoint for executive investment decisions differs from a technical dependency view. A viewpoint guides the selection of elements and relationships; a view is the actual representation.

### Worked cross-layer reasoning example

In a fictional architecture, a business onboarding process uses a business-facing identity service supported by application services; an application component implements application behavior and uses data objects representing request and approval records; a technology service supports that application. At the technology level a node or system software can represent infrastructure that hosts deployed artifacts. Draw a conceptual map linking which services are provided, which behavior is performed, and which dependencies matter; then consult the specification's relationship rules before choosing precise notation or direction. Do not treat a generic data arrow as an allowed relationship: a service-dependency, realization, assignment, access and flow convey different semantics. Verify legal connectors in the current specification rather than inventing a diagram syntax or transitive rule.

### Migration and model validation

Represent current and proposed stable architecture states as plateaus, differences as gaps, and planned work packages with their deliverables to explain the transition. A gap describes a difference; a work package describes effort to change the architecture, not a stable state. Trace requirements through affected domains and validate the model against the decision being made. When two views disagree, inspect shared model elements, relationship semantics, scope and version rather than fixing only one picture. Use language customization consistently and document meaning without implying that custom labels override the metamodel. These fictional exercises are conceptual interpretation practice; the official [practitioner competency map](https://help.opengroup.org/hc/en-us/articles/32127767621906-Competency-to-Role-Mapping-ArchiMate-3-Practitioner) and current 3.2 Specification govern exact notation and permitted relationships.

## Scenario checks and exam distinctions

Original study scenarios, not actual exam items. Any numerical examples are fictional.

### Knowledge checks

1. A stakeholder asks why onboarding is changing. Which elements help?
2. How does a capability differ from a process?
3. What distinguishes a viewpoint from a view?
4. Which layers help trace the onboarding service to underlying infrastructure?
5. Why not use a generic arrow for every dependency?
6. How do a data object and a deployed artifact differ?
7. How do plateaus, gaps and work packages differ?
8. Two views contradict each other. What should the practitioner do?

### Answer checkpoints

1. Motivational elements such as driver, goal, outcome and requirement show why and what must be achieved.
2. Capability describes an ability; process describes behavior or a sequence of work.
3. Viewpoint provides selection/construction guidance for concerns; view is the resulting representation.
4. Business, Application and Technology; map service and behavior dependencies using permitted relationships.
5. Relationships carry distinct semantics and direction; consult the metamodel and permitted relationships.
6. A data object models data used in application behavior; an artifact is a concrete piece of data used or produced in deployment/development contexts.
7. Plateaus represent stable architecture states; gaps identify differences; work packages represent change effort.
8. Reconcile elements, semantics, scope and version against stakeholder needs and the underlying model.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| Driver | Factor motivating change. |
| Outcome | Result relevant to stakeholder goals. |
| Viewpoint | Guidance for a view addressing concerns. |
| View | Actual representation of model information. |
| Plateau | Relatively stable architectural state. |
| Gap | Difference between architectural states. |
| Work package | Bounded set of transformation activities. |
| Metamodel | Rules defining modeling concepts and relationships. |
| baseline | Current state used for comparison. |
| capability | An ability an organization needs to achieve an outcome. |
| concern | A stakeholder interest that shapes what an architecture view should show. |
| evidence | An observable record that supports or challenges a claim. |
| governance | Responsibilities and decisions used to direct and oversee change. |
| model | A purposeful representation of selected system concepts and relationships. |
| risk | Uncertain effect on objectives, including likelihood and consequence. |
| stakeholder | Person or group that makes or is affected by an architecture or risk decision. |
| trade-off | A decision balancing competing objectives and constraints. |
| value stream | Activities that create and deliver an outcome. |

## Places to learn

This is a curated starting point, not a complete list.

- [Open Group certification overview](https://help.opengroup.org/hc/en-us/articles/32115890396562-ArchiMate-Certification-Exam-Q-As) — identity and public scope. **About 10–15 minutes** to review; details vary by credential.
- [Practitioner competency map](https://help.opengroup.org/hc/en-us/articles/32127767621906-Competency-to-Role-Mapping-ArchiMate-3-Practitioner) — supplemental public competency descriptions for modeling practice.
- [Open Group exam-based certifications](https://help.opengroup.org/hc/en-us/categories/32236278835986-Knowledge-Based-Certification-Exam-Based) — current candidate routes and program context. **About 10 minutes**; recheck current availability.
- Use the issuer’s current conformance requirements or referenced standard for precise topic wording. Some standards and accredited course materials may require purchase; this guide does not reproduce protected content.

**VERIFY CURRENT** syllabus version, exam plan, prerequisite, languages and delivery details before registering.
