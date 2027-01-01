---
exam_code: C_THR85
vendor_id: sap
official_blueprint: https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-succession-management
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: scheduled
upcoming_change_checked: 2026-12-24
---

# C_THR85 SAP Certified - SAP SuccessFactors Succession Management (C_THR85) Limited Study Companion

> **Independent AI-assisted resource — Published draft.** SAP is authoritative for the credential, current objectives, exam version, access and booking. This guide is **review required** because the public page gives weighted topic groups but not detailed exam tasks. Examples below are original learning exercises, not exam questions.

**Scope boundary — VERIFY CURRENT.** SAP's current public page lists four weighted topic groups but does not publish detailed task statements. Use the groups and weights below as the visible exam map; use product learning as preparation, not a source for hidden tasks. [Open the official SAP credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-succession-management).

**Access and prerequisites — VERIFY CURRENT.** SAP says on the [credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-succession-management) that provisioning rights for this solution are limited to registered SAP partner consultants. This is an access/provisioning restriction, not a general learner prerequisite. The same issuer page says the next version is expected around mid-June 2027; this is a future expectation, not an effective exam change. Recheck the issuer page before relying on either statement.

**Issuer-reported assessment format (page checked December 31, 2026):** System Based, 3h, 58%. These details can change; verify the current issuer page before booking.

## Public weighted topic map

| Published topic group | Weight | Study focus |
| --- | ---: | --- |
| Configure Nomination Settings and Permissions | 21–30% | Separate who may nominate, who can configure, and who can view talent details. |
| Use the People Profile and Talent Search | 11–20% | Compare documented role requirements with permitted profile evidence and search criteria. |
| Configure Talent Pools | 11–20% | Explain a pool's purpose, membership criteria, access and how nominations relate to it. |
| Configure the Succession Org Chart | 41–50% | Give this largest public group the most study time; reason about role/position structure, succession visibility and nomination review. |

These are the issuer's published topic labels and weights, not a detailed task list. The Academy and configuration journey remain preparation resources, not additional evidence of exam scope.

> **About related items:** adjacent SAP credentials and product concepts are included only as context. Related knowledge is not evidence that SAP tests it.

## Study notes

### Build a privacy-aware succession review

Use synthetic talent data to define nomination permissions, an eligible talent pool, readiness evidence and a target role/position match. Separate a manager's nomination from an administrator's configuration rights and identify who can see sensitive talent details. SAP Help distinguishes Talent Pool object permissions from nomination permissions; a nomination also depends on relevant pool-view/object permission and target-population configuration. See SAP's [object-level permissions](https://help.sap.com/docs/successfactors-succession-and-development/implementing-and-managing-succession/setting-object-level-permissions?locale=en-US) and [talent-pool nomination permissions](https://help.sap.com/docs/successfactors-succession-and-development/implementing-and-managing-succession/managing-talent-pool-nomination-permissions). **VERIFY CURRENT** against the tenant release and role configuration; no tenant was tested.

### Use the People Profile and Talent Search

For a synthetic target role, state the search criteria before looking at candidate records. Compare the profile evidence available to the authorized role with the target requirements, then record what is missing instead of treating a search result as a readiness decision. Confirm current search fields and access rules in SAP documentation.

### Configure Talent Pools

Describe why a pool exists, its membership criteria and who can view or maintain it. Check how nomination permission interacts with pool visibility and target population; do not treat these as one permission switch. Keep the pool example synthetic and verify the live configuration before relying on exact behavior.

### Configure the Succession Org Chart

Use a small synthetic organization chart to explain where succession information is shown and how a reader would verify that the intended role, candidate and evidence are associated. Review who may see each detail and where the displayed relationship could be stale. Keep product-specific display and setup behavior **VERIFY CURRENT**.

### Review fit and readiness

Compare a synthetic candidate's documented competencies and experience with target-role requirements. Record evidence and a development gap; do not treat a readiness label as proof without a defined criterion. Verify current privacy, access and product behavior against official materials.

## Original practice scenario

Create a synthetic succession plan for one critical role with two potential successors. Define who may nominate, which talent attributes are relevant, what evidence supports readiness, and which roles may view the information. Add a duplicate nomination and a stale readiness assessment. Assign an owner to resolve each and state what approved record should appear in the succession view. Use no real employee data.

**Checkpoint:** A good answer distinguishes the public exam topic/role statement from product behavior learned in technical documentation. It does not infer hidden assessment tasks.

## Readiness check

1. What four weighted topic groups and ranges does SAP currently show for this credential?
2. Does SAP publish detailed tasks under those groups? If not, what scope boundary must stay visible?
3. Which Learning Journey is recommended, and what access or hands-on environment does it require?
4. Which claims in your notes depend on the current release, edition, or partner provisioning?

**Answer check:** Use the issuer page for credential identity and visible scope. Use the linked Learning Journey as preparation. Use current product documentation for behavior. Leave unavailable details explicitly unknown.


## Applied learning and worked example

**Public scope recheck (December 31, 2026):** The [exact SAP credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-succession-management) and [official learning journey](https://learning.sap.com/learning-journeys/configuring-sap-successfactors-succession-management) were readable. 3h, 58%, system-based, English; the four published weighted groups in the guide were reconfirmed. Academy lists 10h17m/11 units and THR80 as a course prerequisite. Registered-partner provisioning and mid-June 2027 forecast remain visible. Course units do not establish task-level exam coverage. The issuer currently directs learners to have a Learning Hub subscription that includes exam attempts, available attempts, and a Universal ID that has a secondary email. This is candidate-account/attempt guidance, not proof of booking, required paid training, or implementation/provisioning access. Course prerequisites apply to their respective learning resources. No live candidate-account, tenant, permissions, features, or exam task verification was performed.

Supplementary official learning resources: [Succession Management Academy](https://learning.sap.com/courses/sap-successfactors-succession-management-academy). These support preparation, not a task-level blueprint.

A fictional succession review covers two critical positions: P-100 operations lead, P-200 technical lead. Define objective role requirements and readiness criteria before search; for P-100 person A has documented acting-lead experience and an evidence review due next quarter; person B has required qualifications but no acting-lead evidence. Record each nomination separately from talent-pool membership. A manager may nominate people in their assigned population but cannot see neighboring teams' private talent notes; the administrator maintains approved configuration under distinct authority. Check candidate role and position IDs in the succession chart (large published group); test stale data, an incorrect reporting link, unauthorized viewers and a vacant position. Reconcile chart, nomination records and People Profile evidence rather than using display alone. Use documented criteria and human decisions, not an automatic judgment. The official academy supports role/position nomination methods, People Profile, Talent Search, pools and chart context. Exact permission/nomination behavior is tenant- and release-dependent.

## Scenario checks and exam distinctions

Original learning questions with worked answer checks, not real or recalled exam items. These examples support the visible public role or topic-group scope and do not predict detailed assessment tasks.

1. A manager can access the general talent-pool list but cannot nominate target person A. Does view permission prove nomination authority?

    **Answer:** No. Pool/object access, nomination action and target population controls can differ. Investigate current documented permission behavior rather than granting broad admin rights.

2. Person A is in a "future executives" pool. Does membership alone make them ready for operations lead P-100?

    **Answer:** No. Membership is distinct from a position-specific nomination and documented match to role/readiness criteria.

3. A candidate shows a high readiness value but the supporting assessment is out of date. What should the reviewer do?

    **Answer:** Request a current, authorized evidence review against the documented role criteria. Do not treat the stale label as conclusive or make an automated employment decision.

4. A succession chart visual links the wrong position and candidate compared with approved records. What should be verified first?

    **Answer:** Expected position and person identifiers, nomination relationship, chart hierarchy/source and freshness, and role visibility before changing any model.

5. A recruiter wants to use Talent Search for an unrelated employment project. What boundary matters?

    **Answer:** Authorized business purpose and target population access. Match the permitted data and role; no use of sensitive talent data outside approved policy.

6. Two chart viewers see different candidate details. Is that automatically a chart defect?

    **Answer:** No. Differences may reflect intended permission scope; test authorized views independently and verify configured permissions.

7. The issuer gives the Succession Org Chart 41–50%. How should a learner prioritize practice?

    **Answer:** Give chart/position and display evidence substantial time while covering nomination/permissions, profile/search and pools; the range cannot reveal exact questions or guarantee an individual task.

8. A team believes the candidate demo chart proves all role-based access is correct. What evidence is missing?

    **Answer:** Positive and negative access tests with clear expected view/action, approved target population, matching source records and relevant data scope; a single admin view is insufficient.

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
| Nomination | A documented proposal for a potential successor, handled under current role permissions and privacy controls. |
| Talent pool | A grouping used for succession planning; verify current product behavior and data visibility before relying on it. |
| Readiness evidence | The documented criteria and information supporting a succession-planning judgment; avoid treating a label alone as proof. |
| Succession view | A view of roles and potential successors whose access must be limited to authorized users. |
| target population | employees within a role's authorized scope. |
| readiness | evidence-based assessment against role criteria. |
| People Profile | role-permitted employee information. |
| Talent Search | capability for finding candidates according to criteria. |
| position model | structure connecting roles/positions and relationships. |
| Succession Org Chart | structured position/succession view subject to permissions. |

## Places to learn

- [SAP recommended Learning Journey: Configuring SAP SuccessFactors Succession Management](https://learning.sap.com/learning-journeys/configuring-sap-successfactors-succession-management) — **about 10–15 minutes** to inspect the public journey map; this is a page-review estimate, not an SAP-published journey runtime.
- [SAP SuccessFactors Succession Management Academy](https://learning.sap.com/courses/sap-successfactors-succession-management-academy) — **10 hours 17 minutes / 11 units**. THR80 Platform Introduction Academy is a course prerequisite, not an exam prerequisite. The Academy is relevant succession-management preparation; the available course description does not establish a unit-by-unit match to SAP's four weighted groups. Course coverage does not define exam tasks.
- [SAP SuccessFactors Talent: Volume 2 — Succession and Development](https://www.oreilly.com/library/view/sap-successfactors-talent/9781484269954/html/510611_1_En_2_Chapter.xhtml) — **8 hours 49 minutes** / 436 pages; optional, broad 2021 context for succession/career development, not a current UI guide or exam map. Full text requires O’Reilly membership.
- [Official SAP credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-succession-management) — **about 10–15 minutes** to verify the current visible scope, version/access notes and assessment contract; estimate based on the short public page, not a course runtime.

This is a curated starting point, not a complete list of preparation resources. Academy/journey prerequisites are training sequence conditions, not exam eligibility rules unless SAP explicitly says otherwise. Course content is not evidence of hidden exam tasks.

**Review status:** Review required. No exam booking, paid enrollment, partner provisioning, or product lab was performed. Recheck the official page and add a detailed objective map if SAP publishes one.
