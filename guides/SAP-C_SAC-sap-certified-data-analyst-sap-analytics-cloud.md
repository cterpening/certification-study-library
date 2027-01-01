---
exam_code: C_SAC
vendor_id: sap
official_blueprint: https://learning.sap.com/certifications/sap-certified-associate-data-analyst-sap-analytics-cloud-1
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# C_SAC SAP Certified - Data Analyst - SAP Analytics Cloud (C_SAC) Limited Study Companion

> **Independent AI-assisted resource — Published draft.** SAP is authoritative for the credential, current objectives, exam version, access and booking. This guide is **review required** because the public page does not disclose detailed exam tasks for every topic. Examples below are original learning exercises, not exam questions.

**Scope boundary — VERIFY CURRENT.** The issuer page exposes the credential identity, role context, and recommended Learning Journey, but no detailed public objective list. This is a role-based learning companion, not a complete exam blueprint. [Open the official SAP credential page](https://learning.sap.com/certifications/sap-certified-associate-data-analyst-sap-analytics-cloud-1).

**Access and prerequisites — VERIFY CURRENT.** No formal prerequisite was visible in the public page text reviewed. Confirm current eligibility, account requirements, and attempt access with SAP.

**Issuer-reported assessment format (page checked December 24, 2026):** No topic map; Scenario Based, 2h, 60%. These details can change; verify the current issuer page before booking.

## Current public scope check (2026-12-23)

SAP Analytics Cloud Data Analyst profile. Contract: 60%, one scenario-based assessment, 2 hours. “Exploring SAP Analytics Cloud” is recommended beginner preparation, not a formal prerequisite. No detailed public task map. No objective revision date was displayed. SAP Learning Hub and SAP Universal ID apply to exam attempts; appointment availability was not independently verified. Learning journeys and product documentation are preparation context, not exam task maps. [Official credential page](https://learning.sap.com/certifications/sap-certified-associate-data-analyst-sap-analytics-cloud-1)

## Public role evidence

| Evidence visible on the issuer page | What this guide can support |
| --- | --- |
| Credential title and role description for **SAP Certified - Data Analyst - SAP Analytics Cloud** | A starting study path for the named product/role; this is not an official objective map. |
| Recommended SAP Learning Journey | A preparation resource to inspect for modules and hands-on opportunities; its presence does not prove complete exam coverage. |

> **About related items:** adjacent SAP credentials and product concepts are included only as context. Related knowledge is not evidence that SAP tests it.

## Study notes

### Product and role foundations

Start with the official page's role description for **SAP Certified - Data Analyst - SAP Analytics Cloud**. Build a one-page role model: who uses the product, what work the role performs, what decisions it owns, and what evidence shows the work is complete. Keep every item traceable to a page or learning module.

### Learning Journey map

Open the recommended Learning Journey from the official page. Record its module titles, sequence, access requirements, and any hands-on system availability. Treat the journey as recommended preparation; where it does not state that a module is an exam objective, label it as preparation context.

### Product evidence and change boundaries

For each product concept you study, identify the applicable release, edition, role permissions, and current official documentation page. Separate a documented behavior from a study hypothesis. If the issuer has not published a detailed objective, do not turn a broad product description into a claim about exam coverage.

## Original practice scenario

Choose one workflow named by the issuer's role description or topic list. In a disposable learning environment or on paper:

1. State the goal and which role owns the decision.
2. List the information and permissions required before the work starts.
3. Describe the expected result and the evidence you would inspect to confirm it.
4. Name one failure mode and the official documentation page you would use to troubleshoot it.
5. Mark any detail that depends on product release, tenant configuration, or partner access as **VERIFY CURRENT**.

**Checkpoint:** A good answer distinguishes the public exam topic/role statement from product behavior learned in technical documentation. It does not infer hidden assessment tasks.

## Readiness check

1. What exact role or topic labels does SAP currently show for this credential?
2. Does SAP publish detailed tasks or weights on the page? If it does not, what scope boundary must stay visible?
3. Which Learning Journey is recommended, and what access or hands-on environment does it require?
4. Which claims in your notes depend on the current release, edition, or partner provisioning?

**Answer check:** Use the issuer page for credential identity and visible scope. Use the linked Learning Journey as preparation. Use current product documentation for behavior. Leave unavailable details explicitly unknown.


## Applied learning and worked examples

**Public scope recheck (December 31, 2026):** The exact current [SAP credential page](https://learning.sap.com/certifications/sap-certified-associate-data-analyst-sap-analytics-cloud-1) and linked public learning journey were readable. SAP directs candidates to a Learning Hub subscription with exam attempts, Universal ID and a secondary email; this is exam-access guidance, not a claim that every learning prerequisite is a mandatory exam prerequisite. Signed-in booking, attempts, entitlement and hands-on environment were not verified.

Choose a model to match the task. A read-only analytical use case should present and explain observed values; entering forecast adjustments requires a supported planning model and appropriate permissions. A story presents data drawn from the model. Before charting, define the measure, grouping dimensions, time period, source freshness, unit/currency, aggregation behavior, and active filters. [Modeling options](https://learning.sap.com/courses/sap-analytics-cloud/reviewing-modeling-options_db9c1bde-3614-4dc1-b218-0992373ea972).

Worked example: a fictional sales team reported January actual revenue of $72,000 against plan $80,000. February actual is $100,000 against plan $96,000. January difference is −$8,000 (−10% of plan); February difference +$4,000 (about +4.17%). For both months together: ($172,000 − $176,000)/$176,000 = −2.27%. Do not average the two monthly percentages; weight by the denominator when combining periods. A story should clearly display plan, actual, variance, period, and units with explicit filters. If plan is zero, percentage variance is undefined, not zero.

For a forecast exercise, preserve actuals; prepare a separate proposed version, test totals and ownership, get approval and publish through the authorized process. Distinguish draft/private changes from officially shared plan data. After approval, a modeler may use data locking to control changes to relevant planning slices. [Versions](https://learning.sap.com/courses/performing-manual-planning-with-sap-analytics-cloud/managing-versions_fe088b2d-c658-4911-a854-6cb55427eefe) and [data locking](https://learning.sap.com/courses/performing-manual-planning-with-sap-analytics-cloud/controlling-data-access-with-data-locking_c0e87a67-309e-4dc8-99dd-7a9664543e8b). Actual features and permissions depend on the supported model, edition and tenant.

## Scenario checks and exam distinctions

Original learning questions, not real or recalled exam items. These support the public role/learning map and do not imply hidden exam scope.

1. A manager needs reporting only, not input or changes. Which model/use-case distinction matters before building a story?

    **Answer:** Separate read-only analytics from a planning model and the authorization required to change data.

2. January actual is $72,000 and plan $80,000. What is actual-minus-plan percentage variance?

    **Answer:** ($72,000 − $80,000)/$80,000 × 100 = −10%.

3. Why does averaging monthly percentage variances produce misleading combined-period variance when plans have different sizes?

    **Answer:** Each denominator differs; combine actual and plan values first, calculate variance against combined plan.

4. How should the story display percentage variance when the denominator (plan) is zero?

    **Answer:** Mark the percentage undefined or not applicable; retain the absolute variance.

5. An analyst sees a different total after filtering one region. What should be checked before reporting a discrepancy?

    **Answer:** Active model/story/page filters, aggregation/grain, date and measure definition, and whether the comparison intended the same region.

6. A planner has changed a draft version. Does the finance team necessarily see approved/public numbers?

    **Answer:** No; verify the version/share/publication state and approver-approved result.

7. Why might a planning version's approved period be locked?

    **Answer:** To protect completed planning data from unintended edits within the intended scope; actual locks/rights depend on configuration.

8. What separates the model from the story that uses it?

    **Answer:** The model defines data/semantics used for analysis or planning; the story presents and interacts with that data.

## Key terms and phrases

| Term | Meaning in this guide |
| --- | --- |
| Official credential page | SAP's current public page used here for identity and visible scope; it does not establish booking. |
| Learning Journey | SAP's recommended preparation path linked from the credential page; it may not equal the exam outline. |
| Published topic | A topic label visible on the issuer page. It does not reveal every task or expected answer. |
| Topic weight | The issuer's published percentage range, when present. A missing weight is not zero weight. |
| Role description | A summary of the work associated with a credential; it is not necessarily a list of measured objectives. |
| System-based assessment | The format label shown on some SAP credential pages; exact tools and task details must be rechecked with SAP. |
| Scenario-based assessment | The format label shown on some SAP credential pages; the page does not reveal the live assessment scenario. |
| Provisioning | Access to configure or deliver a solution; SAP may restrict it separately from earning a credential. |
| Prerequisite | An issuer-stated condition for taking an exam or receiving access; distinguish it from recommended experience. |
| Review required | The guide is published with an evidence or scope gap and has not passed the source-validation gate. |

## Places to learn

- [Becoming a Certified Data Analyst in SAP Analytics Cloud](https://learning.sap.com/learning-journeys/becoming-a-certified-data-analyst-in-sap-analytics-cloud) — SAP’s recommended journey; no total duration displayed. Covers navigation, stories, data analysis and planning. **About 2–8 hours** to inspect selected modules; planning estimate only.
- [Exploring SAP Analytics Cloud](https://learning.sap.com/courses/exploring-sap-analytics-cloud) — beginner, 8 units, provider-listed 5h 40m. SAP says it builds foundational knowledge relevant to passing C_SAC. Covers navigation, data sources/connections, modeling, stories, planning, augmented analytics and collaboration. Useful foundation; public page does not provide a detailed exam-to-unit map.
- [SAP Learning certification support](https://learning.sap.com/helpcenter/certification-support/certification-program) — **about 10–20 minutes** to review program-level registration/access guidance; estimate based on the short support page.

This is a curated starting point, not a complete list of preparation resources.

**Review status:** Review required. No exam booking, paid enrollment, partner provisioning, or product lab was performed. Recheck the official page and add a detailed objective map if SAP publishes one.
