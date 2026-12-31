---
exam_code: F5-CTP
vendor_id: f5
official_blueprint: https://education.f5.com/exams/pre-sales-fundamentals-202
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# F5 Certified Technical Professional in Sales — limited study guide

> **Independent AI-assisted resource — review required.** F5 controls credential identity, objectives, version, prerequisites and booking. Read the linked blueprint as the authoritative objective source. This guide does not claim to reproduce every objective.

> **About related items:** Product concepts and component credentials support the visible credential scope; they do not add objectives to F5’s blueprint.

## Current public credential check (2026-12-23)

**Assessment:** Exam 202; 90 minutes; English; onsite proctored; scaled pass score 245; USD $180. **VERIFY CURRENT** contract and booking details before scheduling; a schedule/pay route is visible, but no appointment was selected.

**Public scope:** Sales-focused solution alignment: discover client/application needs, match F5 recommendations to constraints, and explain F5 products to a technical audience. This is not a BIG-IP administration credential.

**Prerequisites and lifecycle:** The current F5 exam page does not surface a prerequisite, while the linked official 202 blueprint calls 202 the second exam and lists 101 Application Delivery Fundamentals first. Treat the route as unresolved and verify the complete live checklist with F5 before booking. Do not assume 202 alone is the entire certification path.

No appointment, product, lab or exam was accessed.

## Objective and pathway map

The official blueprint path is linked above. Its sections/examples define measured objectives; no weights are inferred here.

| Public scope area | Guide section | Study boundary |
|---|---|---|
| Discovery | [Discover customer requirements](#discover-customer-requirements) | Research and qualify the opportunity; establish customer and application needs. |
| Education | [Map requirements to a solution](#map-requirements-to-a-solution) | Explain capabilities, gather demo evidence and discuss architecture for technical and nontechnical audiences. |
| Proposal | [Communicate solution value](#communicate-solution-value) | Capture business/technical requirements, ROI, sizing and responses to technical or competitive questions. |
| Supporting the close | [Blueprint boundary](#blueprint-boundary) | Explain HA sizing, licensing and bill-of-material line items within the actual blueprint boundary. |

## Study notes

### Discover customer requirements

Start with the outcome and its evidence: for example, “reduce failed transactions” needs a baseline, target, measurement window and owner. Then separate hard constraints (supported platforms, residency, budget ceiling) from preferences. Ask about traffic shape, failure tolerance, security boundaries, current architecture and who will operate the result. A discovery note should distinguish customer-stated facts from assumptions; a product recommendation made before this separation is difficult to validate.

### Map requirements to a solution

Use a traceable chain: requirement → capability → component or service → dependency → evidence. Compare viable options against the same criteria. For availability, state the failure domain and recovery behavior; for capacity, state the measured workload and headroom; for security, state where inspection occurs and who owns policy. Do not use a feature name as proof of fit. **VERIFY CURRENT** product availability, licensing and sizing in current F5 documentation before making a real proposal.

### Communicate solution value

Explain the choice in two layers: first the customer outcome and measurable benefit, then the technical mechanism and its operational cost. For each claim, state the evidence needed to validate it (benchmark, failover exercise, policy test, or supported configuration review). Show the tradeoff and an alternative so a technical audience can challenge the assumptions. A credible proposal labels estimates as estimates and identifies who will confirm them.

### Blueprint boundary

The public 202 blueprint groups work into discovery, education, proposal and supporting the close. Use its numbered objectives as the checklist: customer research and opportunity qualification; explain capabilities and value; establish technical and business requirements; and support sizing, licensing and bill-of-material reasoning. Those are sales-engineering tasks, not a license to infer undisclosed exam questions. The same blueprint names 101 as the first exam, which conflicts with the current exam-page summary; preserve that conflict until F5 clarifies it.

## Original practice scenario

A fictional customer needs resilient application delivery but has a fixed budget and a team new to F5. Produce a one-page requirement summary, map two candidate approaches to the needs, list assumptions, and explain why one is the better fit. Mark every version-specific product statement for current-source verification.

Record your reasoning, assumptions and evidence before consulting the explanation in the current F5 blueprint. This scenario is original; it is not an F5 exam item or lab reproduction.

## Applied study decisions

**Scope check, December 31, 2026:** The [202 exam catalog](https://education.f5.com/exams/pre-sales-fundamentals-202) supports pre-sales requirements and solution discussions. The linked historical blueprint PDF returned a 404 on December 31, so the full objective map remains unconfirmed.

**Discovery-to-acceptance exercise.** A business says it wants a secure, fast application and predictable availability. Before designing, ask what user journeys matter, what constitutes success, expected demand, required data boundaries, outage tolerance and constraints. Choose the relevant application delivery, access or security control only after mapping the problem to measurable requirements. A demo should test the stated outcome with synthetic data, not simply show a product menu.

Document assumptions, costs and exclusions with the customer. A budget or service tier should be treated as a commercial constraint, not a technical guarantee. **VERIFY CURRENT:** exact exam scope and product terms; the [issuer study-guide FAQ](https://support.education.f5.com/hc/en-us/articles/4408928161051-Where-can-I-find-study-guides-for-F5-certification) is the next official route for the unavailable historical blueprint.

## Scenario checks and exam distinctions

### Knowledge checks

1. A customer asks for a faster app but provides no service target. What should you obtain first?
2. Two solutions fit the same functional requirement but differ in operational complexity. How do you communicate value?
3. A demonstration passes with one synthetic transaction but a key dependency was not tested. Is this an acceptance result?
4. A stakeholder treats a product subscription as a guarantee of compliance. What distinction matters?
5. A proposed design assumes an integration that has not been confirmed for the selected version. What should be done before commitment?
6. The public blueprint returns 404. Can practice questions claim official task weights?

### Answer checkpoints

1. A measurable user outcome, representative workload, current performance baseline, acceptable threshold and constraints.
2. Compare costs, operational ownership, resilience, risks, limitations and measurable outcomes, not marketing labels.
3. No. Disclose the untested scope and define further tests and criteria.
4. Entitlement provides available capabilities; conformance depends on configuration, scope, organizational controls and verification.
5. Mark the capability as verify-current, confirm official documentation and test in an authorized environment, or propose a supported alternative.
6. No. The issuer role summary bounds learning; record the missing official objective evidence and seek a current authorized source.

### Readiness checklist

- Explain each decision in terms of the stated requirement, observable evidence, and least-risk next check.
- Practice in an authorized disposable environment or use the paper exercise; do not claim live configuration results.
- Recheck the issuer and deployed product version before applying a concrete procedure.

## Key terms and phrases

| Term | Meaning |
|---|---|
| discovery | Structured questions used to establish customer goals, constraints, current state and decision criteria before solution selection. |
| business requirement | A desired business result, such as reducing transaction failures, with an owner and a measurable target. |
| technical requirement | A testable system condition derived from a business need, such as a response-time target under a stated workload. |
| solution fit | Evidence that a proposed capability meets the requirement within the customer’s constraints. |
| tradeoff | A cost or limitation accepted to improve another criterion, such as added inspection latency for stronger visibility. |
| assumption | An unconfirmed premise that could change the design if it proves false. |
| constraint | A fixed boundary such as a budget ceiling, supported platform, deadline or data-residency rule. |
| risk | An uncertain event or condition that could harm the intended outcome, with likelihood and impact to evaluate. |
| value proposition | A reasoned link between a customer outcome and the expected benefit of a proposed capability. |
| technical audience | Stakeholders who need architecture, dependency, security and operational evidence to judge feasibility. |
| application delivery | The set of network and application functions that make an application reachable, responsive and resilient. |
| high availability | Design and operating measures intended to keep service available through defined failures. |
| scalability | The ability to handle a defined increase in workload while meeting agreed service measures. |
| security requirement | A testable protection or assurance need, including the asset, threat boundary and acceptable residual risk. |
| architecture option | A candidate arrangement of components and dependencies evaluated against the same requirements. |
| proof point | Observable evidence, such as a benchmark or failover result, that supports a proposal claim. |
| customer outcome | A result the customer values and can measure, rather than a product feature by itself. |
| scope boundary | The line between the public 202 objectives and adjacent product or sales knowledge. |

<!-- # Places to learn -->

## Places to learn

This curated list is not a complete list of preparation resources.

- [Pre-Sales Fundamentals 202 blueprint](https://techdocs.f5.com/dam/f5/kb/global/solutions/K29900360.html/202_-_Pre-Sales_Fundamentals.pdf) — **about 30–60 minutes** to read and turn the blueprint into a customer-needs matrix (library estimate; no aligned study-course duration was found).
- [F5 Support: where to find study guides](https://support.education.f5.com/hc/en-us/articles/4408928161051-Where-can-I-find-study-guides-for-F5-certification) — **about 10–20 minutes** (library estimate). F5 recommends blueprint-first study and practical experience.

**VERIFY CURRENT** product releases, component prerequisites, course access and exam scheduling with F5 before relying on volatile details.

**Review status:** review-required. No F5 portal purchase, paid enrollment, product, lab, practice test or exam appointment was accessed.
