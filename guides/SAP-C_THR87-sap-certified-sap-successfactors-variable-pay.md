---
exam_code: C_THR87
vendor_id: sap
official_blueprint: https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-variable-pay
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: scheduled
upcoming_change_checked: 2026-12-24
---

# C_THR87 SAP Certified - SAP SuccessFactors Variable Pay (C_THR87) Limited Study Companion

> **Independent AI-assisted resource — Published draft.** SAP is authoritative for the credential, current objectives, exam version, access and booking. This guide is **review required** because the public page does not disclose detailed exam tasks for every topic. Examples below are original learning exercises, not exam questions.

**Scope boundary — VERIFY CURRENT.** The issuer page exposes the credential identity, role context, and recommended Learning Journey, but no detailed public objective list. This is a role-based learning companion, not a complete exam blueprint. [Open the official SAP credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-variable-pay).

**Access and prerequisites — VERIFY CURRENT (December 31, 2026 public-page recheck).** The [official credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-variable-pay) directs candidates to a Learning Hub subscription covering exam attempts, SAP Universal ID with a secondary email, and a check of the available attempts. Training prerequisites belong to the indicated journey or course; they are not automatically mandatory exam prerequisites. Signed-in exam booking, account entitlements and practice-system access were not verified. SAP also reserves solution Provisioning for certified registered SAP partner consultants; certification alone does not confer Provisioning, and this solution-access boundary is distinct from exam access. SAP forecasts the next exam version around mid-June 2027; this is not an effective exam change today.

**Issuer-reported assessment format (page checked December 31, 2026):** No detailed topics; Scenario Based, 2h, 60%. These details can change; verify the current issuer page before booking.

## Public role evidence

| Evidence visible on the issuer page | What this guide can support |
| --- | --- |
| Credential title and role description for **SAP Certified - SAP SuccessFactors Variable Pay** | A starting study path for the named product/role; this is not an official objective map. |
| Recommended SAP Learning Journey | A preparation resource to inspect for modules and hands-on opportunities; its presence does not prove complete exam coverage. |

> **About related items:** adjacent SAP credentials and product concepts are included only as context. Related knowledge is not evidence that SAP tests it.

## Study notes

### Assemble a variable-pay plan

Use synthetic employee data to define the eligible population, plan period, effective-dated employee assignment history, bonus targets, weighted goal components and approval evidence. Distinguish a missing record from a valid exclusion. The applicable plan determines whether and how goals, proration, modifiers and caps affect the award. The Variable Pay Academy/journey are preparation resources, not an exam map; THR80 is a course prerequisite only.

### Reconcile and protect the result

Check incomplete or overlapping eligible periods, goal inputs, date changes, plan exceptions and approved payout results. Reconcile eligible assignment targets and calculated awards against their authoritative evidence, and protect compensation information with role-appropriate access. Product-specific calculations and authorized practice access require current first-party verification.

## Original practice scenario

Use a fictional annual bonus plan with two employees, separate eligibility and assignment records, component weights, target amounts and an approved payout factor. Include one mid-period assignment change and one missing history record. Decide what to hold, identify the review evidence and reconcile the result to the approved plan. Keep policy/product configuration **VERIFY CURRENT** and never use actual compensation records.

**Checkpoint:** A good answer distinguishes the public exam topic/role statement from product behavior learned in technical documentation. It does not infer hidden assessment tasks.

## Readiness check

1. What exact role or topic labels does SAP currently show for this credential?
2. Does SAP publish detailed tasks or weights on the page? If it does not, what scope boundary must stay visible?
3. Which Learning Journey is recommended, and what access or hands-on environment does it require?
4. Which claims in your notes depend on the current release, edition, or partner provisioning?

**Answer check:** Use the issuer page for credential identity and visible scope. Use the linked Learning Journey as preparation. Use current product documentation for behavior. Leave unavailable details explicitly unknown.


## Applied learning and worked examples

**Public scope recheck (December 31, 2026):** The [exact SAP credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-variable-pay) and its linked official Learning Journey were readable. The current page describes several AI-guided roleplay languages and English-only recorded video; verify available delivery in the candidate account. No detailed weighted public exam map was shown; the applied learning below supports role preparation only. Formal guide review date and source gate remain unchanged.

SAP Variable Pay preparation centers on short-term incentive plan logic and employee history. A consultant should separate the employee's eligibility and dates from the selected bonus plan and goal outcomes; otherwise a correct formula may operate on the wrong population or target. A compensation increase and a periodic variable incentive are different outputs. [Official bonus-plan lesson](https://learning.sap.com/courses/sap-successfactors-variable-pay-academy/understanding-bonus-plans-and-business-goals_c83750c9-2c49-439b-ae80-0d6708e10ef4) is supplementary preparation, not a detailed exam objective list.

Original annual plan: a fictional employee has a target annual bonus of $8,000 for their first half-year assignment and $12,000 for their second; assume exactly half the eligible period in each, an illustrative additive 60% business/40% individual split for both, 110% business attainment and 90% individual attainment, and no caps, modifiers or currency differences. The combined attainment is (0.60 × 1.10) + (0.40 × 0.90) = 1.02. Eligible base targets are $4,000 + $6,000 = $10,000; expected illustrative award is $10,200. Contrast a second employee whose assignment history is missing. Hold that record for review, rather than treating the missing target as a true zero or extending the last known assignment blindly. No universal product proration, formula, cap or rounding behavior is asserted; confirm the actual configured plan.

Reconcile the final approved payout by employee and assignment against eligible records, goal inputs, plan configuration, exceptions and output. Test a mid-cycle transfer and cross-region restricted administrator using synthetic data; sensitive employee compensation must not leak across permission boundaries. [SAP advanced functionality lesson](https://learning.sap.com/courses/sap-successfactors-variable-pay-academy/configuring-advanced-features-and-functionalities_ac3c2d96-2e8c-4769-b424-f2aea5aa1d51) supports the distinction between calculation levels and administrator populations. No tenant or provisioning tested.

## Scenario checks and exam distinctions

Original learning questions, not real or recalled exam items. These support the known public role or topic map and do not imply hidden exam scope.

1. Why can a mathematically correct weighted bonus produce a wrong employee payout?

    **Answer:** The employee population, assignment dates, goal inputs, bonus target or selected plan may be wrong despite correct arithmetic.

2. For the fictional $8,000/$12,000 equally split plan and 102% combined attainment, what is the expected award before other modifiers?

    **Answer:** $10,200: $4,000 + $6,000 = $10,000 eligible target, times 1.02.

3. How should an employee with missing assignment history be handled?

    **Answer:** Withhold the affected calculation from approval, obtain authorized source history, validate dates and recalculate.

4. What evidence distinguishes a mid-year transfer's eligible periods from a duplicate history record?

    **Answer:** Stable employee identity, effective start/end dates, assignment IDs, valid plan eligibility, and a check for overlapping or missing periods.

5. Why should a consultant confirm additive/multiplicative formulas before reconciling an award?

    **Answer:** Their components combine differently; the same scores and weights need not produce the same final award.

6. If a configured maximum is lower than the preliminary calculation, what must the reviewer validate?

    **Answer:** Check the authoritative plan's applicable cap, formula order, currency, rounding and authorization for any exception.

7. Can a regional compensation administrator need global employee payout access simply because all regions share a template?

    **Answer:** No. Scope access to the responsibilities and population required and test that unauthorized regional data is excluded.

8. Does Variable Pay Academy's THR80 prerequisite grant provisioning or prove exam eligibility?

    **Answer:** No; course sequence, exam-attempt entitlement and partner-only provisioning are separate checks.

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
| Bonus target | Eligible incentive base under the configured plan; distinct from final award. |
| Effective-dated assignment history | Employee assignment and eligibility context for the relevant part of the incentive period. |
| Weighted goal | Component whose achievement contributes according to its configured weight and formula. |
| Proration | Adjusting the eligible incentive target for elapsed eligible time or assignments under plan rules. |
| Payout factor | A plan-defined multiplier or component reflecting goal achievement. |
| Cap | A plan-defined maximum; inspect its applicable calculation level and sequence. |

## Places to learn

- [SAP recommended Learning Journey: Configuring SAP SuccessFactors Variable Pay](https://learning.sap.com/learning-journeys/configuring-sap-successfactors-variable-pay) — **about 10–15 minutes** to inspect the public journey map; this is a page-review estimate, not an SAP-published journey runtime.
- [SAP SuccessFactors Variable Pay Academy](https://learning.sap.com/courses/sap-successfactors-variable-pay-academy) — **5 hours 7 minutes / 7 units**. THR80 Platform Introduction Academy is a course prerequisite, not an exam prerequisite. Covers bonus plans/forms, employee data, advanced features and Employee Central integration. Keep Variable Pay's periodic incentive goals and employee-history inputs distinct from C_THR86 Compensation and the sales incentive management role of C_THR70.
- [Official SAP credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-variable-pay) — **about 10–15 minutes** to verify the current visible scope, version/access notes and assessment contract; estimate based on the short public page, not a course runtime.

This is a curated starting point, not a complete list of preparation resources. Academy/journey prerequisites are training sequence conditions, not exam eligibility rules unless SAP explicitly says otherwise. Course content is not evidence of hidden exam tasks.

**Review status:** Review required. No exam booking, paid enrollment, partner provisioning, or product lab was performed. Recheck the official page and add a detailed objective map if SAP publishes one.
