---
exam_code: SAP-TFG61
vendor_id: sap
official_blueprint: https://learning.sap.com/certifications/sap-certified-associate-sap-fieldglass-services-procurement
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# SAP-TFG61 SAP Certified – Administrator – SAP Fieldglass Services Procurement (C_TFG61) Study Guide

## Current public scope check (2026-12-31)

Fieldglass services procurement configuration, administration, analytics, integration, workflow understanding, and mentored project work. Keep separate from contingent workforce. No weighted objective map/date. Contract: 60%, scenario-based, 2 hours. SAP Go to exam required login, so appointment availability and regional seats were not verified. No objective revision date was displayed. Learning journeys are preparation resources, not exam blueprints. [Official credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-fieldglass-services-procurement)


> **Independent AI-assisted resource — Published draft.** SAP's page describes configuration, administration, analytics, and integration for Services Procurement, but publishes no weighted objective list or objective revision date. This guide is an evidence-bounded preparation path, not a complete task-level blueprint.

> **About related items:** Supporting concepts provide context for the stated role or published topics. They do not add objectives to an official outline.


**VERIFY CURRENT — assessment and access.** SAP lists one scenario-based activity, two hours, and a 60% pass score; languages vary by format. SAP describes a Learning Hub subscription with exam attempts and SAP Universal ID. The booking detail was login-gated. The learning journey lists SAP Support Accreditation; this is not confirmed as an exam prerequisite. [Official C_TFG61 page](https://learning.sap.com/certifications/sap-certified-associate-sap-fieldglass-services-procurement)

**Public evidence follow-up (2026-12-31):** The [current SAP credential](https://learning.sap.com/certifications/sap-certified-associate-sap-fieldglass-services-procurement) and [exact issuer-linked Fieldglass Services Procurement learning journey](https://learning.sap.com/learning-journeys/discovering-sap-fieldglass-services-procurement-1) were opened. SAP lists one two-hour scenario-based assessment activity, 60% passing score, and a Learning Hub subscription including exam attempts with SAP Universal ID and a secondary email. Roleplay language choices vary; the public recorded-video option lists English. No public weighted or task-level map or objective revision date was exposed, and actual account access and booking were not verified. The journey addresses SOW and SOW-worker configuration, management and service evaluation. SAP Support Accreditation is a learning-path prerequisite only.

## Public scope cues

The issuer page describes configuring, administering, analyzing, and integrating SAP Fieldglass Services Procurement, including practical work with the services-procurement workflow. Detailed weighted objectives are not public on the page.

| Study area | Evidence to reason about |
|---|---|
| Services workflow | SOW scope, supplier, terms, worker roles, time or milestones, and approval boundaries. |
| Configuration | Required types/templates and permissions that make an SOW manageable. |
| Analytics and evaluation | The question, period, population, and evidence behind a services measure. |
| Integration | The systems and ownership boundary involved in a particular handoff. |

## Statements of Work and services

SAP distinguishes statements of work from individual contingent job postings. An SOW captures a buyer-supplier contract for a larger ongoing project; payments can be based on timesheets or events/milestones. SAP's Services Administration guide says SOW types and templates are required, while other objects may be optional, and role permissions also need configuration. [Statements of Work](https://help.sap.com/docs/SAP_Fieldglass/83ee364ad6f849fc82ad6e5dd1bef38a/28598019c7e644a2aa0bd1e04166ab81.html) · [Services Administration](https://help.sap.com/doc/55b32d6558c84a758cb6e6ec21c79a75/Cloud/en-US/SAP_FG_Services_Administration.pdf#page=17)

Supplier setup matters: a supplier must be enabled for Services and associated with classifications to appear in SOW selection/bids; SOW worker roles are required when using SOW workers. Verify the current tenant's configuration and role assignments before proposing changes. [Supplier Setup](https://help.sap.com/docs/SAP_Fieldglass/0f195fe2466b492198877c424b615c18/9dca3f2c23934799944798c97fa2ad9f.html)

## Keep the workflow boundary clear

For C_TFG61, start with a services outcome and decide whether payment evidence comes from time or milestones. Do not merge SOW administration objects with the contingent job posting/work-order sequence. The two certifications are separate even though a local SAP course record groups both Fieldglass codes.

**Bounded coverage — analytics and integration.** SAP's public [Fieldglass reporting and analytics](https://learning.sap.com/courses/introducing-sap-fieldglass/introducing-sap-fieldglass-analytics_a053328a-e62f-4c2c-927c-d088ba8e360f), [report schedules and permissions](https://learning.sap.com/courses/streamlining-fieldglass-program-setup-and-ongoing-administration-with-configuration-manager/configuring-report-schedules-sftp-and-email-delivery_a39d9619-a8ba-4701-bdda-454138066457), [Connecting Systems](https://learning.sap.com/courses/exploring-sap-fieldglass-administration/connecting-systems_b02955c2-ad58-4292-a68f-97f19fb0384d) and [file transfer options](https://learning.sap.com/courses/using-sap-fieldglass-integrations-configuration-manager/choosing-the-right-file-transfer-method-in-sap-fieldglass_f92b28cf-fac6-4e2f-8007-6e768d6226a8) lessons support reporting scope/filters and permissions, connector formatting, periodic batch and event-based transfers, and transfer-method choices. These are product-preparation topics, not a weighted examination outline. Exact report schemas, connector schemas, company configuration, permissions and enabled modules remain unverified; use the current tenant-specific references before implementation.

## Practice scenario

A fictional buyer contracts a supplier to deliver a six-month data migration. Define the SOW scope, supplier eligibility, worker role needs, payment evidence, and approval owner. Compare a timesheet-based milestone with an event-based milestone. Name the records needed to confirm service delivery and identify which steps are customer-specific.

No Fieldglass tenant was accessed and no SOW was created.

## Applied learning — model SOW characteristics and approved delivery

A hypothetical service buyer contracts for imaging 200 test computers. Proposed service terms are: a $4,000 milestone payable upon accepted delivery of an image-validation report; a $500 recurring monthly service charge; a $15 per computer fee; and a weekly status meeting that must be tracked but has no price. The items illustrate four different SOW characteristics. [SAP's Characteristics lesson](https://learning.sap.com/courses/procuring-services-using-sap-fieldglass/adding-characteristics_b7c41afe-7774-4cff-b2da-9c1660d68a3e) identifies milestone events, schedules, fees and management events. Do not mistake a zero-cost management task for a chargeable service deliverable.

Suppose the report has been accepted, one month of service authorized, and 120 of 200 computers accepted under the synthetic fee term. The payable amount for those authorized items is $4,000 + $500 + 120 × $15 = $6,300 before other terms or tax; it does not include the other 80 computers. Decide the eligible supplier and SOW template/type, responsible reviewer, acceptance record and authorization for each characteristic. If payment occurs through time/expenses for separate SOW workers, identify their own approved evidence and avoid counting the same effort twice.

For a synthetic monthly report, reconcile approved service amounts to the invoiced and receiving-AP totals, with consistent period and SOW ID. A reported approved characteristic isn't proof of AP payment. [Services workflow](https://learning.sap.com/courses/introducing-sap-fieldglass/introducing-the-services-workflow_dd869e29-9b3f-464e-8589-5ca567cefaeb) notes automatic invoice creation depends on buyer configuration; other flows may require supplier invoice creation. [Analytics](https://learning.sap.com/courses/introducing-sap-fieldglass/introducing-sap-fieldglass-analytics_a053328a-e62f-4c2c-927c-d088ba8e360f) and [connector overview](https://learning.sap.com/courses/exploring-sap-fieldglass-administration/connecting-systems_b02955c2-ad58-4292-a68f-97f19fb0384d) support a role-level measure and handoff discussion. Tenant-specific invoice configuration, permissions, tax, connector schemas and AP posting untested.

**Role-specific terms to recall:** statement of work, SOW template, SOW characteristic, event, schedule, fee, management event, SOW worker, acceptance evidence, approved versus invoiced.

## Scenario checks and exam distinctions

The first eight questions are new, original study exercises based on the public role and product-learning context, not SAP assessment items. Previously authored role-specific checks follow where applicable.

1. Which SOW characteristic category best models the invented $4,000 one-time deliverable payment?
    **Answer:** An Event (milestone that generates cost when completed); acceptance/approval conditions are customer-specific.

2. What distinguishes the $500 monthly charge from a $15 per-computer term?
    **Answer:** A Schedule is timing-based; a Fee is calculated per accepted unit under its agreement.

3. Which category suits the tracked weekly status meeting with no charge?
    **Answer:** A Management Event, for activity tracking without payment.

4. Calculate the approved payable amount with one accepted report, one approved monthly charge and 120 accepted computers.
    **Answer:** $6,300 before tax and other contractual terms.

5. Why should 80 incomplete computers be omitted from the example's current approved amount?
    **Answer:** This fee requires accepted units, not forecast or contracted total.

6. A chargeable milestone is marked approved but not visible in AP. What evidence must be examined before asserting payment failed?
    **Answer:** Confirm whether the invoice was produced/manual submission required, identify SOW/invoice references, connector transfer and receiving AP acceptance; distinguish posting and payment state.

7. How is an SOW service report different from a contingent active-worker headcount report?
    **Answer:** The SOW report measures services/deliverables/spend; worker headcount needs separate population and status definitions.

8. If auto-invoicing is not enabled, does an approved characteristic imply an invoice was automatically generated?
    **Answer:** No; vendor learning documents supplier manual invoice handling in that configured alternative. Verify actual workflow.

9. What separates an SOW workflow from contingent hiring?
    **Answer:** An SOW defines a services engagement and its terms; contingent hiring sources a temporary worker through a posting and work order.

10. Which setup types does the Services Administration reference say are required for SOW creation?
    **Answer:** SOW types and templates; other objects may be optional, with permissions also configured.

11. Why check supplier classification and Services enablement?
    **Answer:** They affect whether a supplier can be selected for SOWs and bids.

12. What are two documented payment bases for SOWs?
    **Answer:** Timesheets and events/payment milestones.

13. Does the public page provide weighted analytics objectives?
    **Answer:** No; it only gives a broad scope description.

## Readiness

- [ ] I can distinguish SOW and contingent worker flows.
- [ ] I can identify supplier and SOW configuration prerequisites from current documentation.
- [ ] I can compare time-based and milestone-based payment evidence.
- [ ] I can mark analytics and integration areas as broad role cues where detailed objectives are absent.

## Key terms and phrases

| Term | Meaning |
|---|---|
| [Services Procurement](#statements-of-work-and-services) | Fieldglass workflow for contracted services. |
| [Statement of Work](#statements-of-work-and-services) | Buyer-supplier contract for a defined services engagement. |
| [SOW type](#statements-of-work-and-services) | A required configuration element for SOW creation in the cited guide. |
| [SOW template](#statements-of-work-and-services) | A required template element for SOW creation in the cited guide. |
| [Supplier classification](#statements-of-work-and-services) | Setup associating a supplier with categories selectable for SOWs and bids. |
| [SOW worker role](#statements-of-work-and-services) | Required when using workers associated with an SOW. |
| [Timesheet](#statements-of-work-and-services) | One possible basis for SOW payment. |
| [Milestone](#statements-of-work-and-services) | An event/payment point that can define SOW payment evidence. |
| [Support Accreditation](#public-scope-cues) | Learning-journey prerequisite, not confirmed exam eligibility. |

## Places to learn

This curated starting point is not a complete list and does not prove exam coverage. Verify current configuration and access.

| Resource | Access | Estimated time |
|---|---|---|
| [Official C_TFG61 page](https://learning.sap.com/certifications/sap-certified-associate-sap-fieldglass-services-procurement) | Issuer identity and broad scope; no weighted task outline. | About 20–40 minutes (library estimate). |
| [Discovering SAP Fieldglass Services Procurement](https://learning.sap.com/learning-journeys/discovering-sap-fieldglass-services-procurement-1) | Exact product-area journey covering SOWs and SOW workers. SAP Support Accreditation is listed; tenant access is separate. | About 4–8 hours (library estimate; provider total not published). |
| [SAP Fieldglass Statements of Work](https://help.sap.com/docs/SAP_Fieldglass/83ee364ad6f849fc82ad6e5dd1bef38a/28598019c7e644a2aa0bd1e04166ab81.html) | Official SOW product reference for workflow concepts. | About 30–60 minutes (library estimate for a workflow map). |
| [Procuring Services Using SAP Fieldglass](https://learning.sap.com/courses/procuring-services-using-sap-fieldglass) | SAP Learning public summary: 3h 6m, 6 units, intermediate. Covers SOW creation, suppliers/templates, clauses, milestones/fees/roles, approvals, onboarding, time/expense, invoicing, and closeout. Basic Fieldglass knowledge and Introducing SAP Fieldglass are course prerequisites, not confirmed exam eligibility. | 3h 6m (provider). |
| [Maintaining the Services Module in SAP Fieldglass](https://learning.sap.com/courses/maintaining-the-services-module-in-sap-fieldglass) | SAP Learning public summary: 3h 17m, 5 units, intermediate. Covers SOW templates/types, supplier classifications, clause and approval libraries, worker roles, fees/events, invoice adjustments, bids, and consolidated invoices. Course prerequisites are separate from exam eligibility. | 3h 17m (provider). |
