---
exam_code: C_THR84
vendor_id: sap
official_blueprint: https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-recruiting-candidate-experience
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: scheduled
upcoming_change_checked: 2026-12-24
---

# C_THR84 SAP Certified - SAP SuccessFactors Recruiting: Candidate Experience (C_THR84) Limited Study Companion

> **Independent AI-assisted resource — Published draft.** SAP is authoritative for the credential, current objectives, exam version, access and booking. This guide is **review required** because the public page does not disclose detailed exam tasks for every topic. Examples below are original learning exercises, not exam questions.

**Scope boundary — VERIFY CURRENT.** The issuer page exposes the credential identity, role context, and recommended Learning Journey, but no detailed public objective list. This is a role-based learning companion, not a complete exam blueprint. [Open the official SAP credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-recruiting-candidate-experience).

**Access and prerequisites — VERIFY CURRENT.** SAP says on the [credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-recruiting-candidate-experience) that only registered SAP partner consultants receive provisioning rights after certification. This is a solution-access restriction, not an exam eligibility condition. The same issuer page says the next version is expected around mid-June 2027; this is a future forecast, not an effective exam change. Recheck the issuer page before relying on these details.

**Issuer-reported assessment format (page checked December 31, 2026):** No topic map; Scenario Based, 2h, 60%. These details can change; verify the current issuer page before booking.

## Public role evidence

| Evidence visible on the issuer page | What this guide can support |
| --- | --- |
| Credential title and role description for **SAP Certified - SAP SuccessFactors Recruiting: Candidate Experience** | A starting study path for the named product/role; this is not an official objective map. |
| Recommended SAP Learning Journey | A preparation resource to inspect for modules and hands-on opportunities; its presence does not prove complete exam coverage. |

> **About related items:** adjacent SAP credentials and product concepts are included only as context. Related knowledge is not evidence that SAP tests it.

## Study notes

### Follow the candidate-facing journey

Model the path from career-site discovery through application submission, candidate communications and status updates. Track what the candidate sees, what information is required, which consent or privacy notice applies, and where a hand-off to recruiter workflow occurs. The [Candidate Experience Academy](https://learning.sap.com/courses/sap-successfactors-recruiting-candidate-experience-academy) and [configuration journey](https://learning.sap.com/learning-journeys/configuring-sap-successfactors-recruiting-candidate-experience) are learning resources, not exam objectives.

### Check access and integration boundaries

Identify which system owns candidate data and which hand-off populates recruiter-side records. Treat SmartRecruiters integration and current feature availability as **VERIFY CURRENT**; do not assume a combined feature is enabled in every tenant or region. Keep candidate data synthetic in exercises.

## Original practice scenario

Use synthetic candidate Kai. Trace a job search, application submission, confirmation message and candidate status view. Add a missing required field and a communication that was not delivered. Identify what the candidate can see, which team owns each correction and what evidence verifies the recruiter received the application. Keep the candidate-facing workflow distinct from recruiter actions and avoid claiming unverified SmartRecruiters integration behavior.

**Checkpoint:** A good answer distinguishes the public exam topic/role statement from product behavior learned in technical documentation. It does not infer hidden assessment tasks.

## Readiness check

1. What exact role or topic labels does SAP currently show for this credential?
2. Does SAP publish detailed tasks or weights on the page? If it does not, what scope boundary must stay visible?
3. Which Learning Journey is recommended, and what access or hands-on environment does it require?
4. Which claims in your notes depend on the current release, edition, or partner provisioning?

**Answer check:** Use the issuer page for credential identity and visible scope. Use the linked Learning Journey as preparation. Use current product documentation for behavior. Leave unavailable details explicitly unknown.


## Applied learning and worked example

**Public scope recheck (December 31, 2026):** The [exact SAP credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-recruiting-candidate-experience) and [official learning journey](https://learning.sap.com/learning-journeys/configuring-sap-successfactors-recruiting-candidate-experience) were readable. 2h, 60%, scenario-based; no weighted groups. Partner-only provisioning and mid-June 2027 forecast remain visible. The Academy lists 17h17m/10 units, THR80 as a course prerequisite, and distinct SuccessFactors Recruiting and SmartRecruiters career-site integration learning paths. This does not verify any particular tenant's integration capability. The issuer currently directs learners to have a Learning Hub subscription that includes exam attempts, available attempts, and a Universal ID that has a secondary email. This is candidate-account/attempt guidance, not proof of booking, required paid training, or implementation/provisioning access. Course prerequisites apply to their respective learning resources. No live candidate-account, tenant, permissions, features, or exam task verification was performed.

Supplementary official learning resources: [Candidate Experience Academy](https://learning.sap.com/courses/sap-successfactors-recruiting-candidate-experience-academy); [Career Site Builder connection to SmartRecruiters](https://learning.sap.com/courses/sap-successfactors-recruiting-candidate-experience-academy/preparing-and-connecting-career-site-builder-to-smartrecruiters_e8b5312b-8606-45b0-8ae1-6941e33304a0). These support preparation, not a task-level blueprint.

A fictional organization advertises one job through a career page. Model anonymous search → job listing → candidate-facing application route → successful submission/confirmation → recruiter-side record, with a candidate contact channel and privacy notice. Conduct tests using two fictional traffic channels. Channel A has 120 site visits and 12 submitted applications; channel B has 60 visits and 9 submissions (toy counts, periods matched). Calculate submission/visit rates to compare funnel friction, not hiring quality. Check mobile readability, valid link/locale, required field errors, application handoff identity, consent and confirmation. Configure the correct integration for the actual authorized platform: the public course discusses both SuccessFactors Recruiting and SmartRecruiters, but one tenant's integration setup or feature entitlements are not established. No actual candidate record or production career website changed.

## Scenario checks and exam distinctions

Original learning questions with worked answer checks, not real or recalled exam items. These examples support the visible public role or topic-group scope and do not predict detailed assessment tasks.

1. Channel A has 120 visits and 12 completed applications; B has 60 and 9. Which has higher toy visit-to-submission rate?

    **Answer:** B: 9/60 = 15%; A: 12/120 = 10%. Neither proves candidate quality or causation. Check denominator definition, period and attribution first.

2. Job listings load correctly on desktop but mobile candidates leave during application entry. What should be tested?

    **Answer:** Mobile rendering, accessibility, network-dependent steps, required fields and error messages, and application submission/confirmation flow with test identities.

3. The site presents a successful submission but recruiter system contains no associated application. What is the next validation?

    **Answer:** Verify target integration, candidate/application identifiers and transfer status, using authorized logs and a synthetic test; do not equate web confirmation with recruiter-side persistence.

4. A candidate's CRM engagement is recorded, but no application was submitted. How should it be classified in source reporting?

    **Answer:** Treat relationship engagement and submitted application as distinct events. Avoid counting CRM interest as an application; apply documented metric definitions.

5. An acquisition-source report labels many submissions "unknown." What investigation is appropriate?

    **Answer:** Reconcile the approved attribution configuration and identifiers across source link, landing page, submission and report; inspect missing mappings rather than assigning invented sources.

6. A career site's consent text differs from the target application process. Can the team ignore that if the handoff works?

    **Answer:** No. Obtain review of intended consent and privacy handling across systems, then use approved copy and test that the authorized flow preserves it.

7. An academy includes a SmartRecruiters integration unit. Does that show this specific tenant can connect immediately?

    **Answer:** No. The course lists that preparation area; verify the tenant's platform, supported release, required configuration, entitlement and approved test before claiming availability.

8. A learner preparing for Candidate Experience focuses solely on recruiter interview approvals. What's the study distinction?

    **Answer:** Recruiter approval is adjacent context; this credential's public learning includes career-site, candidate engagement and source reporting. Study the candidate-facing flow and verified handoff while keeping recruiter authority separate.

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
| Career Site Builder | career-site design/configuration capability. |
| candidate journey | discovery, application and status experience. |
| mobile accessibility | usability on varied device and access conditions. |
| candidate CRM | approved candidate relationship/engagement process. |
| handoff | transfer from candidate route to recruiter application record. |
| source reporting | attribution of acquisition channel. |
| submission rate | defined submitted applications / visits. |
| consent | documented permitted data processing under applicable policy. |

## Places to learn

- [SAP recommended Learning Journey: Configuring SAP SuccessFactors Recruiting: Candidate Experience](https://learning.sap.com/learning-journeys/configuring-sap-successfactors-recruiting-candidate-experience) — **about 10–15 minutes** to inspect the public journey map; this is a page-review estimate, not an SAP-published journey runtime.
- [SAP SuccessFactors Recruiting: Candidate Experience Academy](https://learning.sap.com/courses/sap-successfactors-recruiting-candidate-experience-academy) — **17 hours 17 minutes / 10 units**. THR80 Platform Introduction Academy is a course prerequisite, not an exam prerequisite. Covers Career Site Builder, integrations, candidate engagement and source reporting.
- [Innovative SAP SuccessFactors Recruiting: A Guide to Creating Custom Integration and Automation](https://www.oreilly.com/library/view/innovative-sap-successfactors/9781484274255/) — **7 hours 5 minutes** / 369 pages; optional, older (2021) integration/automation background. It is not a current exam-prep map; validate product details in SAP documentation. Full access may require an O’Reilly subscription.
- [Official SAP credential page](https://learning.sap.com/certifications/sap-certified-associate-sap-successfactors-recruiting-candidate-experience) — **about 10–15 minutes** to verify the current visible scope, version/access notes and assessment contract; estimate based on the short public page, not a course runtime.

This is a curated starting point, not a complete list of preparation resources. Academy/journey prerequisites are training sequence conditions, not exam eligibility rules unless SAP explicitly says otherwise. Course content is not evidence of hidden exam tasks.

**Review status:** Review required. No exam booking, paid enrollment, partner provisioning, or product lab was performed. Recheck the official page and add a detailed objective map if SAP publishes one.
