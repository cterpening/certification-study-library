---
exam_code: SAP-CR125
vendor_id: sap
official_blueprint: https://learning.sap.com/certifications/sap-certified-configuration-administrator-concur-request-professional-edition
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# SAP-CR125 SAP Certified – Configuration Administrator – Concur Request Professional Edition (C_CR125) Study Guide

## Current public scope check (2026-12-31)

Configure and manage Concur Request Professional Edition. No weighted objective map/date. Contract: 60%, scenario-based, 2 hours. Page permission and partner delivery statements are operational caveats, not exam prerequisites. SAP Go to exam required login, so appointment availability and regional seats were not verified. No objective revision date was displayed. Learning journeys are preparation resources, not exam blueprints. [Official credential page](https://learning.sap.com/certifications/sap-certified-configuration-administrator-concur-request-professional-edition)


> **Independent AI-assisted resource — Published draft.** SAP's page identifies configuring and managing Concur Request Professional Edition but provides no weighted topic list or objective revision date. The guide uses documented Request configuration examples and marks product procedures by release. It does not claim a complete blueprint.

> **About related items:** Supporting concepts provide context for the stated role or published topics. They do not add objectives to an official outline.


**VERIFY CURRENT — exam and access.** SAP lists one scenario-based assessment activity, two hours, and a 60% pass score; language varies by format. SAP describes a Learning Hub subscription with exam attempts and SAP Universal ID. The booking route was login-gated. Partner delivery authorization and post-certification site permissions are separate from stated exam prerequisites. [Official C_CR125 page](https://learning.sap.com/certifications/sap-certified-configuration-administrator-concur-request-professional-edition)

**Public evidence follow-up (2026-12-31):** The [current SAP credential](https://learning.sap.com/certifications/sap-certified-configuration-administrator-concur-request-professional-edition) and [exact issuer-linked Request Professional learning journey](https://learning.sap.com/learning-journeys/becoming-a-certified-configuration-administrator-in-concur-request-professional-edition) were opened. SAP lists one two-hour scenario-based assessment activity, 60% passing score, and a Learning Hub subscription including exam attempts with SAP Universal ID and a secondary email. Roleplay language choices vary; the public recorded-video option lists English. No public weighted or task-level map or objective revision date was exposed, and actual account access and booking were not verified. The recommended journey covers creating, managing and approving requests, including travel segments, expected expenses and approval workflows. It recommends the Expense consultant journey and lists Support Accreditation for learning preparation; these are not established formal exam eligibility requirements.

## Public scope and administration boundary

The official About description covers configuring and managing Concur Request Professional Edition as a project-team contributor. It does not publish task-level objectives. The [directly linked Request Professional journey](https://learning.sap.com/learning-journeys/becoming-a-certified-configuration-administrator-in-concur-request-professional-edition) describes request creation, management and approval. The Expense consultant journey and Support Accreditation provide preparation context, not an established exam prerequisite or blueprint.

SAP's Request Professional Edition administration reference describes a workflow configuration sequence: create approval statuses if needed, copy a workflow, modify steps/rules, and assign the workflow to a policy. That procedure is versioned (`2026_09` in the captured page). Use it as an example and confirm the current release before executing. [Configuration Steps](https://help.sap.com/docs/concur-request/concur-request-professional-edition-administration-guides/configuration-steps-3241f1596f341014879cefa2448390e3)

### Separate exam scope from authorization

After certification, candidates may request unrestricted Request Configuration Administrator permission. The organization must have Concur Request enabled, and additional permissions may need separate authorization. This is a post-certification product permission statement, not a published exam prerequisite. SAP partner project-delivery authorization involves its partner program and is distinct from the assessment contract. [Official C_CR125 page](https://learning.sap.com/certifications/sap-certified-configuration-administrator-concur-request-professional-edition)

## Workflow reasoning

When reviewing a Request configuration scenario, name the policy, workflow, step/rule, approval status, and expected decision. Check whether the workflow is assigned to the policy. If a request routes incorrectly, compare the intended policy with the assigned workflow and the conditions before changing permissions.

SAP also documents an Authorized Approval feature with optional minimum/maximum exception levels. That page supports a feature example only; it does not establish that this feature is required for C_CR125 or every customer. [Activate Authorized Approval](https://help.sap.com/docs/CONCUR_REQUEST/a98100c3e5e044c4918c6bcbde8bc424/a84a13e38c444b5c88e20324e829146a.html)

## Practice scenario

A fictional company wants requests above a set amount to reach a second approver. Write a policy, the workflow that should be assigned, the rule boundary, and one allowed and one denied outcome. Treat Authorized Approval as an optional product feature to investigate, not as a required design. Record the version of each administration reference used.

No Concur tenant was accessed and no live approval workflow was configured.

## Applied learning — authorization of estimates rather than approval of actual charges

A fictional department requests pre-authorization for a conference trip: airfare $420, hotel $350 and registration $180 = $950 estimated. The company allows travel segments and expected non-travel expenses within its travel-request policy; for a separate non-travel authorization request, only expected expenses are needed. Its locally invented rule routes estimates greater than $800 to a second approval. The policy must be connected to the intended workflow and relevant forms, segment choices and expected expense types. [SAP's Request policy lesson](https://learning.sap.com/courses/integrating-concur-request-with-concur-expense-professional-configuration/working-with-request-policies_bbc68584-3099-4553-b382-4e2729b139af) describes those configuration areas. [SAP's Request policy example](https://learning.sap.com/courses/integrating-concur-request-with-concur-expense-professional-configuration/configuring-request-policies_ffa6e820-8613-4b2c-97fb-2cbf6fdb9932) illustrates distinct request types.

Check that $950 follows the intended approval path, that $800 exactly is treated according to the fictional greater-than rule, and that a non-travel purchase never exposes an inappropriate travel-segment form. If an integrated Expense report ultimately contains $1,020 of actual expense, the $70 difference requires review against the configured company rules; the previous $950 request is neither a receipt nor automatic approval of $1,020. Compare policy association, actual workflow evidence and permitted integration behavior before correcting routing. Use synthetic data and do not open a live request or modify approvals.

**Role-specific terms to recall:** Request policy, travel segment, expected expense, authorization request, estimate, actual expense, assigned workflow, approval status, threshold, integration.

## Scenario checks and exam distinctions

The first eight questions are new, original study exercises based on the public role and product-learning context, not SAP assessment items. Previously authored role-specific checks follow where applicable.

1. What is the estimated total from $420 airfare, $350 lodging and $180 registration?
    **Answer:** $950.

2. Under the fictional greater-than $800 rule, which approval path should $950 take?
    **Answer:** It should follow the configured extra approval because $950 is higher than $800.

3. How should the exact $800 case be treated in this specific rule example?
    **Answer:** Exactly $800 does not meet the provided greater-than condition; verify the implemented condition actually matches this rule.

4. A non-travel office-supply request incorrectly displays airfare entry. What would you review first?
    **Answer:** Review the Request type, policy's segment/expense choices and applicable forms rather than changing the user's permission broadly.

5. The workflow exists and its threshold is correct, but new requests never reach the second approver. What dependency may be wrong?
    **Answer:** Check the request's actual policy-to-workflow assignment and any approval condition or routing owner.

6. Actual expense is $1,020 and the approved estimate $950. Does Request approval establish the final amount is payable?
    **Answer:** No. The difference is $70 and the actual expense needs its own required validation/approval according to current company policy and integration.

7. Why compare the relevant expected-expense type with its entry form and policy?
    **Answer:** The type establishes the business category; the form captures appropriate data and depends on configuration and permitted context.

8. Is the recommended Expense learning journey proof of an exam prerequisite for C_CR125?
    **Answer:** No. The issuer-linked journey describes that preparation recommendation; it does not establish mandatory assessment eligibility.

9. What is the documented high-level configuration sequence?
    **Answer:** Create statuses if needed, copy a workflow, update steps/rules, then assign it to a policy.

10. Why confirm workflow assignment after editing steps?
    **Answer:** The policy must use the intended workflow for the change to affect its requests.

11. Is Authorized Approval a known exam objective?
    **Answer:** No; it is a documented feature example, but no public task-level objective list is available.

12. Are unrestricted Request admin permissions an exam prerequisite?
    **Answer:** No such prerequisite was stated; the page describes permission requests after certification.

13. Can Concur Expense configuration procedures be substituted?
    **Answer:** No. Request and Expense have separate product administration references and scopes.

## Readiness checklist

- [ ] I can trace a Request policy to its assigned workflow and approval rules.
- [ ] I can explain a route failure using configuration evidence rather than changing roles blindly.
- [ ] I can distinguish exam eligibility, partner delivery authorization, and post-certification permissions.
- [ ] I verify the version of Request Professional Edition admin guidance before using procedures.

## Key terms and phrases

| Term | Meaning |
|---|---|
| [Concur Request](#public-scope-and-administration-boundary) | SAP Concur product for request configuration and management. |
| [Policy](#workflow-reasoning) | Configuration object to which a Request workflow is assigned. |
| [Workflow](#workflow-reasoning) | Ordered approval process with steps and rules. |
| [Approval status](#workflow-reasoning) | A state used by the workflow; create one when the scenario requires it. |
| [Rule](#workflow-reasoning) | A condition that helps determine the next workflow action. |
| [Authorized Approval](#workflow-reasoning) | Documented Request feature; not established as universal or required exam scope. |
| [Configuration Administrator permission](#separate-exam-scope-from-authorization) | Post-certification site permission that may be requested under stated conditions. |
| [Support Accreditation](#separate-exam-scope-from-authorization) | Partner learning requirement that must not be confused with an exam prerequisite. |
| [Versioned guide](#public-scope-and-administration-boundary) | Admin documentation tied to a release such as 2026_09. |

## Places to learn

This curated starting point is not a complete list. Confirm current tenant roles and admin-guide version.

| Resource | Access | Estimated time |
|---|---|---|
| [Official C_CR125 page](https://learning.sap.com/certifications/sap-certified-configuration-administrator-concur-request-professional-edition) | Credential identity, assessment contract, and permission notes; no weighted objectives. | About 20–40 minutes (library estimate). |
| [Becoming a Certified Configuration Administrator in Concur Request Professional Edition](https://learning.sap.com/learning-journeys/becoming-a-certified-configuration-administrator-in-concur-request-professional-edition) | Product-role journey; lists Getting Started with Support from SAP (Support Accreditation). | About 6–10 hours (library estimate; journey total not published). |
| [Getting Started with Concur Request for Administrators](https://learning.sap.com/courses/getting-started-with-concur-request-professional-for-administrators) | Exact admin course, provider duration 4 hr 53 min/14 units; prerequisite CR0000 for business users. Actual configuration access is separate. | 4 hr 53 min (provider). |
| [Request configuration steps](https://help.sap.com/docs/concur-request/concur-request-professional-edition-administration-guides/configuration-steps-3241f1596f341014879cefa2448390e3) | Versioned 2026_09 procedure example, not a full blueprint. | About 30–60 minutes (library estimate to map a workflow). |



### Additional course and renewal notes

- **Course prerequisite:** CR0000 business-user training is a prerequisite for the Request administrator course, not necessarily exam eligibility. The guide uses the English course page; a separate German `-de` variant also appears in search. Keep Professional Edition and tenant configuration boundaries explicit.
