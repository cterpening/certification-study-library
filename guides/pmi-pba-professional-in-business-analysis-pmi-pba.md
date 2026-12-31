---
exam_code: PMI-PBA
vendor_id: pmi
official_blueprint: https://www.pmi.org/certifications/business-analysis-pba
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# Professional in Business Analysis (PMI-PBA) Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** PMI is authoritative.

**Route:** PMI currently lists a secondary-degree route with 60 months of business-analysis experience and 35 contact hours, and a bachelor’s route with 36 months and 35 hours; it also describes a GAC route. Verify all current alternatives on PMI’s application page.

**Assessment:** PMI’s [current credential page](https://www.pmi.org/certifications/business-analysis-pba) lists 200 questions and 240 minutes, with English and Chinese currently shown. The five weights below follow PMI’s public summary; the linked ECO bears a 2013 copyright date, and the page does not establish whether that document has been superseded. Treat the current page as the source for format and weights, and verify the outline before relying on task-level coverage.

**Objective map:** Current public PMI domains and weights are recorded below. PMI’s current Exam Content Outline controls detailed tasks and exact requirements; this guide does not claim full task-by-task coverage.

**Source and version:** PMI’s public page lists these five domains and weights. Its linked [PMI-PBA ECO](https://www.pmi.org/-/media/pmi/documents/public/pdf/certifications/professional-business-analysis-exam-content-outline.pdf?rev=2c506a91b5fa49a8a50e2f75fbc8a137) is copyright-dated 2013 in the captured document; whether this is the latest outline is unresolved. Check the [current PBA page](https://www.pmi.org/certifications/business-analysis-pba).

## Objective map

| Published domain | Weight | Study focus |
|---|---:|---|
| [Needs Assessment](#topic-1) | 18% | Define the business need, assess current state and recommend a solution approach. |
| [Planning](#topic-2) | 22% | Plan business-analysis work, stakeholder engagement, elicitation and requirements traceability. |
| [Analysis](#topic-3) | 35% | Elicit, analyze, model, verify and validate requirements and solution options. |
| [Traceability and Monitoring](#topic-4) | 15% | Maintain requirement links and monitor changes, coverage and solution progress. |
| [Evaluation](#topic-5) | 10% | Evaluate solution performance and recommend actions to realize value or address gaps. |

## Topic 1: Needs Assessment — 18%

A need describes a performance gap or opportunity, not a requested feature. Establish evidence, constraints and desired outcome before proposing options.

**Worked scenario and failure mode:** A sponsor asks for an app. Measure the current service problem and compare process, training and software options.

**Practice:** State the business need, current-state evidence and measurable desired outcome.

## Topic 2: Planning — 22%

The analysis plan states scope, methods, decision roles and how requirements will be validated and managed.

**Worked scenario and failure mode:** Users work across three time zones. Select interviews and asynchronous review that reach each group and record approval authority.

**Practice:** Choose elicitation methods for two stakeholder groups and say how requirements will be approved.

## Topic 3: Analysis — 35%

Separate stakeholder statements from testable requirements. Model rules, data and process behavior; resolve conflicts against need and constraints.

**Worked scenario and failure mode:** Two stakeholders request opposite approval rules. Model both cases and get the authorized owner to resolve the policy.

**Practice:** Turn conflicting requests into a testable requirement and validation example.

## Topic 4: Traceability and Monitoring — 15%

Trace each requirement to its source, design/test evidence and outcome. Impact analysis supports controlled change rather than silent scope drift.

**Worked scenario and failure mode:** A regulation changes mid-project. Trace affected requirements and tests before updating the release plan.

**Practice:** Trace one changed need to affected requirements, tests and release decisions.

## Topic 5: Evaluation — 10%

Evaluation compares observed results with success measures and identifies causes of gaps, limitations and further action.

**Worked scenario and failure mode:** A launched feature is used but support calls rise. Compare intended benefit and actual behavior before deciding to retain or revise it.

**Practice:** Compare observed results with success criteria and recommend an action.

> **About related items:** Examples are original and do not add undisclosed objectives.

### Worked case: trace an eligibility problem

A customer cannot complete checkout on mobile. Separate the business need (reduce abandoned purchases) from a proposed feature. Baseline abandonment by device and step; interview affected users and support; model the journey; compare form simplification with a payment-provider change. Link a measurable requirement to the need and acceptance evidence, then test with representative users. A conversion gain accompanied by worse fraud or accessibility outcomes does not meet the whole need.

**Check:** Trace a requirement from business need through acceptance evidence and name a stakeholder who can reject the measure.

## Applied learning and worked examples

### Needs assessment, planning and analysis
A sponsor asks for a new portal to reduce support calls. Separate the requested solution from the underlying need: users cannot find request status, generating repeated contacts. Establish current process/time, affected stakeholders and constraints; compare clearer status messages, process changes and a portal. A business case evaluates anticipated outcomes, feasibility, cost, risk and alternatives. Plan elicitation through interviews, observation, workshops and document review, including users who may be overlooked. Record assumptions, authority, validation and scope. A functional requirement describes behavior; a nonfunctional requirement is a measurable quality/constraint such as 95% of eligible status requests responding within two seconds under a defined workload.

### Worked traceability and change
A fictional requirement R-01 derives from need N-01: a customer can see the status of their own request. Record source stakeholder, rationale, access constraint, acceptance test T-01, implementation and actual result. R-02 requires an authorized agent to provide an update without exposing internal notes. If stakeholders request sharing status across departments, assess data access, affected requirements, tests, process, cost and risk before approved change. Requirements verification checks clarity and conformance; validation checks whether the proposed requirement addresses the user's need. A prototype may test navigation and accessibility before committing to development. Use consistent requirement IDs and evidence; do not treat a traceability matrix as proof all requirements are correct.

### Evaluation and actual benefit
Baseline 500 status inquiries per month take 6 minutes each. After a pilot there are 350 inquiries at the same mean time: a modeled 900 minutes or 15 hours/month of released capacity. Confirm comparable volume, service quality and adoption, including people unable to use the portal; fewer inquiries could result from abandonment. If 12 of 20 observed customers resolve their goal, report 60% for that cohort, not general satisfaction. Recommend improvement of onboarding or communication based on evidence. Define outcome measure, owner, timeframe and review conditions. No actual user records, product or test work used.

## Readiness check

Choose a scenario and explain the domain, evidence, assumption, decision and follow-up measure. State one alternative explanation and how you would test it.

## Scenario checks and exam distinctions

Original scenarios, not actual exam items. Calculations are illustrative.

### Knowledge checks

1. A stakeholder requests a dashboard. What should the analyst establish first?
2. Give a functional vs nonfunctional requirement example.
3. What connects a requirement to its origin, implementation and test?
4. What differs between verification and validation?
5. A scope change affects access across departments. What precedes implementation?
6. 500 to 350 monthly inquiries at 6 minutes each: modeled released time?
7. 12 of 20 observed customers resolve their goal. What can be claimed?
8. A solution delivered the feature but inquiries persist. What next?

### Answer checkpoints

1. The need, baseline outcome, affected stakeholders and alternatives, not assume a dashboard is the solution.
2. Authorized user views own status versus a defined latency, availability or accessibility condition.
3. Requirements traceability, with consistent IDs and evidence.
4. Conformance to specified requirements versus whether they meet the actual need.
5. Impact and privacy/security assessment, stakeholder decision, approval, updated traceability and tests.
6. 150×6=900 minutes or 15 hours/month under comparable assumptions.
7. 60% attainment for that sample; not a complete population or satisfaction measure.
8. Evaluate actual user outcomes, adoption, barriers and alternative explanations, then propose improvement.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Current state](#topic-1) | Evidence describing how a process or organization works now. |
| [Future state](#topic-1) | Intended condition after a change addresses the business need. |
| [Problem statement](#topic-1) | Concise description of a gap and its affected outcomes. |
| [Stakeholder](#topic-2) | Person or group with a need, interest, decision right or impact. |
| [Elicitation](#topic-2) | Methods to discover information from people, documents and observed work. |
| [Interview](#topic-2) | Focused conversation used to learn needs, constraints and context. |
| [Workshop](#topic-2) | Facilitated group session for shared discovery or decision-making. |
| [Observation](#topic-2) | Review of work as performed to discover steps and exceptions. |
| [Functional requirement](#topic-3) | Behavior or capability a solution is expected to provide. |
| [Nonfunctional requirement](#topic-3) | Quality, constraint or operating condition on a solution. |
| [Assumption](#topic-3) | Proposition treated as true for analysis but still needing confirmation. |
| [Constraint](#topic-3) | Restriction that limits solution or delivery options. |
| [Acceptance criteria](#topic-3) | Observable conditions used to determine whether a requirement is met. |
| [Verification](#topic-3) | Check that a requirement or solution conforms to specified conditions. |
| [Validation](#topic-3) | Evidence that the requirement or solution addresses the actual need. |
| [Requirement lifecycle](#topic-4) | States and decisions through which a requirement is managed. |
| [Prioritization](#topic-3) | Ordering requirements by value, risk, urgency and constraint. |
| [Impact analysis](#topic-4) | Assessment of consequences when a requirement or solution changes. |
| [Change control](#topic-4) | Defined review and decision process for proposed changes. |
| [Prototype](#topic-3) | Representation used to explore or test a possible solution. |
| [Process model](#topic-3) | Structured view of work steps, actors and decisions. |
| [Data model](#topic-3) | Representation of data concepts and relationships relevant to a solution. |
| [Option analysis](#topic-3) | Comparison of feasible ways to address a business need. |
| [Business case](#topic-1) | Reasoned description of expected value, cost, risk and alternatives. |
| [Solution evaluation](#topic-5) | Assessment of actual solution performance against intended outcomes. |
| [Performance measure](#topic-5) | Defined indicator used to observe solution results. |
| [Value realization](#topic-5) | Benefits actually achieved from a solution or change. |
| [Recommendation](#topic-5) | Proposed action supported by analysis of options and evidence. |
| [Accessibility outcome](#topic-5) | Evidence that intended users can use the proposed solution. |
| [Business need](#topic-1) | Problem or opportunity motivating change. |
| [Requirement](#topic-3) | Testable condition or capability needed by a stakeholder or solution. |
| [Traceability](#topic-4) | Links among need, requirements, solution and verification evidence. |
| [Evaluation criterion](#topic-5) | Measure used to judge observed solution performance. |

| [User journey](#topic-3) | Ordered steps and touchpoints a person follows to achieve an outcome. |
| [Baseline abandonment](#topic-5) | Observed checkout drop-off used to compare a proposed solution. |

## Places to learn

This is a curated starting point, not a complete list. The currently linked PMI ECO has a 2013 copyright date, so current domain alignment remains unresolved.

| Resource | Access | Estimated time |
|---|---|---|
| [Business Analysis for Project Teams (PMI-PBA), Pluralsight](https://www.pluralsight.com/paths/business-analysis-pmi-pba) | Paid subscription/trial path with three courses. Pluralsight says it aligns with PMI’s Standard for Business Analysis and may satisfy part, not all, of the 35 education hours. It does not establish complete coverage of a current ECO. | 6h 22m total, provider metadata; course dates 2024–2025. |
| [PMI-PBA Exam Prep, IIL in PMI CCRS](https://ccrs.pmi.org/search/course/572591) | Provider live course listed in PMI CCRS; catalog states 35 contact hours, tutorial, quizzes and scenarios. Verify provider dates and current ECO alignment; a catalog listing is not PMI-authored training. | 35 contact hours, provider listing. |
| [PMI-PBA credential page and linked ECO](https://www.pmi.org/certifications/business-analysis-pba) | Official current exam/eligibility page; the downloadable outline’s 2013 copyright date leaves version currency unresolved. | About 15 minutes to inspect the public page and date caveat. |

No exact current O’Reilly PMI-PBA course was found. **VERIFY CURRENT** ECO version and provider course alignment directly with PMI and the provider; neither course resolves the public-outline date gap.
