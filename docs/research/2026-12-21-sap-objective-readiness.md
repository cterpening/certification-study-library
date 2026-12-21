# SAP ten-exam objective and learning readiness — December 21, 2026

## Purpose and method

This batch follows the 104-row SAP directory intake. Three research passes inspected the local directory/feed first, then opened the ten exact official credential pages sequentially, selected official product documentation, and selected SAP Learning resources. Each direct credential URL was requested once; where accessible, the login-gated “Go to exam” route was followed once. The team did not repeat the SAP directory or catalog-download requests in this batch. Login-gated booking details were not inspected.

The local directory snapshot is dated December 20, 2026. The public credential pages are mutable and generally provide no objective revision date. Product docs and training establish preparation evidence, not the exam contract. Learning record suffixes such as `_2601`, `_2610`, and `_2611` are not treated as objective dates.

## Batch disposition

| Issuer code | Guide status | Best public exam evidence | Remaining limit |
|---|---|---|---|
| `C_ABAPX` | Provisional guide; review required | Local directory code/title; direct SAP credential URL attempted once but unreadable. SAP Clean Core learning and ABAP Cloud/RAP documentation provide product preparation. | No readable credential page, learning-feed credential row, objectives, exam contract, prerequisites, or booking state. Scope blocker remains. Clean Core course duration conflicts: opened page 7 hr 58 min/5 units vs SAP search index 4 hr 53 min/6 units. |
| `C_LIXAI` | Published draft | Official page identity and broad AI-native LeanIX description; scenario-based, 2h, 60%, languages vary. | No task-level weights or revision date. Booking route login-gated. Learning Journey requires LeanIX foundation and APM working knowledge. |
| `C_TFG51` | Published draft | Official page identity and broad contingent-workforce role description; scenario-based, 2h, 60%, languages vary. | No task-level objectives or revision date. Fieldglass flow varies by customer configuration. Learning Journey lists Support Accreditation; not confirmed as exam eligibility. |
| `C_TFG61` | Published draft | Official page identity and broad Services Procurement role description; scenario-based, 2h, 60%, languages vary. | No task-level objectives or revision date. Keep SOW flow separate from contingent hiring. Learning Journey lists Support Accreditation; not confirmed as exam eligibility. |
| `C_ABAPD` | Beta guide; review required | Official page explicitly says beta and publishes three objective groups: Using ABAP and Building Data Models (61%); Designing Effective Object-Oriented Code (21–30%); Applying Basic Techniques and Concepts (11–20%). Practical/system-based, 3h, 67%, English. | No beta end date, launch schedule, replacement, revision date, or booking availability. Feed mentions Joule for Developers, but current Joule behavior was not reviewed in product docs. |
| `C_CPE` | Published draft | Official page publishes Data Modeling and Data Initialization (41–50%) and Service Exposure and Deployment (41–50%); system-based, 3h, 100%, English. | No objective revision date; 100% threshold is unusual and should be reconfirmed in current booking details. SAP Learning Hub subscription and Universal ID route; booking login-gated. |
| `C_SIGBT` | Published draft | Official broad description names Signavio, LeanIX, Cloud ALM, Tricentis; scenario-based, 2h, 50%, languages vary. | No weighted objectives or revision date. SAP integration docs explicitly say Signavio tasks do not sync to Cloud ALM activities. Tricentis detailed mechanics were not reviewed. |
| `C_C4H32` | Published draft | Official page publishes six groups with ranges; system-based, 3h, 60%, English. Title says Business User; About text says Business Analyst. | No objective revision date; `C_C4H32_2611` is not date evidence. Technical docs found are Commerce Cloud 2211, not the local feed label 2611. Current UI workflows need a newer source. |
| `C_CR125` | Published draft | Official identity and broad Concur Request configuration scope; scenario-based, 2h, 60%, languages vary. | No task-level objectives or revision date. Request configuration source is version 2026_09; optional Authorized Approval example is 2026_12 and not universal exam scope. |
| `C_CE325` | Published draft | Official identity and broad Concur Expense configuration scope; scenario-based, 2h, 60%, languages vary. | No task-level objectives or revision date. Expense procedures are versioned 2026_10/2026_12. Distinguish course prerequisites, partner authorization, and exam requirements. |

The ten guide drafts are in `guides/SAP-*.md`. C_ABAPX and beta C_ABAPD are review-required because identity/scope or beta evidence is blocked. A fresh-context AI review also found material coverage gaps in C_ABAPD, C_LIXAI, C_TFG51, C_TFG61, and C_C4H32; those guides now state the missing areas explicitly and are marked review-required. C_SIGBT's Tricentis omission has been repaired with current public product documentation; its exam mapping remains unconfirmed and the guide stays review-required pending a fresh repair check. C_CPE, C_CR125, and C_CE325 passed the semantic review. No guide is promoted to source-validated or community-reviewed.

## Independent AI review and dispositions

A separate fresh-context AI reviewer read all ten complete guides, objective/status snapshots, exam rows, seed rows, registered citations, and available source-health records using the repository's ten-check rubric. This was an independent semantic pass, not a formal audit-ledger entry: the new guides have no current `data/reviews.json` source-validation records. It was not human/community review or live product execution. The review found three guides without semantic findings (C_CPE, C_CR125, C_CE325), one blocked scope case (C_ABAPX), and six medium objective-coverage findings (C_ABAPD, C_LIXAI, C_TFG51, C_TFG61, C_C4H32, C_SIGBT), plus a low evidence-status consistency finding for C_ABAPX.

Disposition after repair:

- **C_ABAPX / F1:** the directory seed records `availability-unverified`, and the exam/guide now use `upcoming_change_status: unverified` because the credential page could not be read. The scope blocker remains open.
- **C_ABAPD / F2:** object-oriented design and basic techniques are now explicitly labeled incomplete, with the unsupported task-level details left open instead of represented by a generic scenario.
- **C_LIXAI / F3:** SAP AI Agent Hub is now an explicit coverage gap; no setup, integration, or lifecycle behavior is inferred from its name.
- **C_TFG51 and C_TFG61 / F4–F5:** analytics/integration sections now state that decision prompts are not substantive Fieldglass workflow coverage; detailed official evidence is still needed.
- **C_C4H32 / F6:** order/support, B2B, and Essential Foundation gaps are called out; conceptual prompts are not presented as complete topic treatment. Current Commerce workflow evidence remains limited to 2211 documentation against a 2611-labeled feed row.
- **C_SIGBT / F7:** two directly reviewed Tricentis first-party pages now support a bounded Cloud ALM integration example. The guide says this is product preparation and not a confirmed exam task; full exam-depth mapping remains unavailable because SAP publishes no detailed objectives.

The five objective-coverage findings F2–F6 remain open and their guides are in `review-required`. A technical researcher then opened ten newly identified first-party SAP Help pages once each; every response returned only the generic portal header and zero readable article lines. The behavior in search-index excerpts was not accepted as evidence, so no substantive claims were added. F7's Tricentis repair was independently verified; C_SIGBT remains `review-required` pending the source-validation gate. F1's low metadata concern is resolved with `unverified`; C_ABAPX remains review-required with its scope blocker open. The reviewer also identified a trailing `Official sources` section in C_C4H32; its links are now in the final learning table. The C_CPE source list was consolidated into its final learning table as well. All SAP guides now end with `Places to learn`. Source-health `ok` results only show reachability and metadata capture; they do not validate claims.

## Additional source-access gaps from the repair review

A fresh semantic review identified potentially useful first-party Help pages for five existing guide gaps. Their canonical URLs were tried once on December 21, 2026, with at least three seconds between requests. Each opened to the generic `SAP Help Portal | SAP Online Help` header and returned zero readable lines. No article title, version, update date, technical behavior, access condition, or failure mode was available in the reader. Search-index text remains a discovery lead, not accepted product evidence; these URLs are not yet registered as approved sources.

| Guide | First-party pages tried once | Current disposition |
|---|---|---|
| C_ABAPD | [ABAP Objects — Object Orientation](https://help.sap.com/docs/abap-cloud/abap-keyword/abap-objects-object-orientation); [ABAP Exception Handling](https://help.sap.com/docs/abap-cloud/abap-keywords-standard-abap/abenabap_exceptions.html) | Keep object-oriented design and basic language techniques visibly incomplete. Retry only when article bodies can be reviewed; do not infer beta exam tasks from product documentation. |
| C_LIXAI | [SAP AI Agent Hub](https://help.sap.com/docs/LEANIX/72d375467c1e4dcb872dfa2998b6328d/ai-agent-hub?locale=en-US&state=PRODUCTION&version=CLOUD); [Observe and Analyze](https://help.sap.com/docs/LEANIX/72d375467c1e4dcb872dfa2998b6328d/1fdc1df35d414cd6bf2ed15ec8a164f4.html?locale=en-US&q=ai+ethics&state=PRODUCTION&version=CLOUD) | Keep Hub behavior as an explicit scope cue without substantive product claims until readable evidence establishes availability, workflow, and conditions. |
| C_TFG51 and C_TFG61 | [Fieldglass Analytics Overview](https://help.sap.com/docs/SAP_Fieldglass/4a33e4e38b414e8a8f5ce370dea2b603/34c6b9020d924685ad651af51cc48a65.html); [Fieldglass Connector Library](https://help.sap.com/docs/SAP_Fieldglass/121ea19333a5469c95824a333187c005/de446f74158b4f09be8766e3673fee2c.html); [Services Procurement with SAP Ariba Material POs](https://help.sap.com/docs/SAP_FIELDGLASS_INTEGRATION/ce64fd359a2248a08e04b92fdf5b6cce/7d0def5147b241eb9cfaa1de81aeed63.html) | Keep reporting and integration as documented coverage gaps. Do not infer connector behavior, report permissions, or exam scope from page paths or search excerpts. |
| C_C4H32 | [Order Management Integration Features](https://help.sap.com/docs/SAP_COMMERCE_INTEGRATIONS/47ad58c1a27447949aad8addbee46fca/ee05d85a69594ea49bd85c5ca637b984.html); [Customer Service](https://help.sap.com/docs/SAP_COMMERCE_COMPOSABLE_STOREFRONT/6c7b98dbe68f4a508cac17a207182f4c/7ecc65667bf34f19a2d4917fc18642f7.html); [B2B user roles](https://help.sap.com/docs/SAP_COMMERCE_COMPOSABLE_STOREFRONT/d1ca9a1517f847a5b57b4e08400807c1/21f67311643240c29f88ee781227289b.html) | Keep order/support and B2B guidance at the conceptual level until the 2211 article bodies are readable. Do not generalize these candidates to the local 2611 feed label. Essential Foundation still has no published subtopics. |

These attempts were read-only and did not change any guide dates or source-validation status. The next useful step is to retry a selected URL only when a reader or alternate public vendor interface can expose its article body, then register and health-check it before adding bounded preparation content.

## Product evidence retained

- **ABAP Cloud / RAP:** released APIs, explicit extension points, on-stack versus side-by-side boundaries, CDS business-object modeling and RAP service exposure. Do not interpret Clean Core as permission to use arbitrary APIs. C_ABAPD Joule details and C_ABAPX exam coverage remain open.
- **LeanIX AI:** workspace/subscription-dependent AI features; MCP toolsets, authentication, administrator disablement, and workspace/role/tool permissions. MCP does not expand the caller's existing UI rights. The current AI Governance Extension combines earlier extensions; the legacy AI Agent Extension has not been available for activation since May 11, 2026. SAP AI Agent Hub details were not reviewed.
- **Fieldglass:** contingent hiring uses job postings, supplier candidates, hiring, work orders, acceptance, activation, and registration; customer configuration can vary. Services Procurement uses SOW types/templates, suppliers/classifications, worker roles, and timesheet or milestone/event payment. These workflows are separate. Analytics/integration coverage remains thin.
- **CAP:** official current rolling docs cover CDS, Node.js and Java SDKs, authorization, and Cloud Foundry deployment. SAP's official course is 7 hr 40 min/8 units and lists Managing Clean Core for S/4HANA Cloud and Getting Started with CAP as prerequisites. The local feed incorrectly labels its product area “SAP Custom Domain service”; the direct C_CPE page and CAP documentation support the guide's CAP model. Course and assessment coverage are distinct.
- **Commerce Cloud:** public learning journey covers product/web content, B2B fundamentals, Backoffice, search, promotions, and coupons. Product docs are 2211; current UI claims must not be inferred for a 2611 feed label. Preserve Business User title / Business Analyst About wording.
- **Transformation:** Signavio process design, LeanIX architecture context, and Cloud ALM implementation responsibilities. Current integration docs say process flows can align to Cloud ALM solution processes/flows but Signavio tasks do not synchronize to Cloud ALM activities. Tricentis product docs describe the Cloud ALM process-model and test-case integration; exam-task mapping is unconfirmed.
- **Concur Request/Expense:** keep product procedures separate. Request's versioned configuration sequence is statuses if needed, workflow copy/edit, then policy assignment. Expense docs describe forms, fields, access rights, and a possible Request allocation copy-down when both products are used. Feature pages do not by themselves establish a full blueprint.

## Source and learning resource details

The exact URL/source entries and individual last-checked dates are in `data/sources.json`. Principal official resources opened in this packet:

- C_ABAPX: <https://learning.sap.com/courses/practicing-clean-core-extensibility-for-sap-s-4hana-cloud?source=text-Global-Sapcommunity-prdteng-BTP> and <https://help.sap.com/docs/ABAP_Cloud/49f2f38ba2bd4f1cb8e0fd76d5a5f0d7/96b5eb63ee9d4bd18bbd4ba496e45e7f.html?locale=en-US&state=PRODUCTION&version=latest>
- C_LIXAI: <https://learning.sap.com/learning-journeys/mastering-ai-native-enterprise-architecture-with-sap-leanix> and the LeanIX AI/MCP/governance guides in `data/sources.json`.
- C_TFG51: <https://learning.sap.com/learning-journeys/discovering-sap-fieldglass-contingent-workforce-management-1>
- C_TFG61: <https://learning.sap.com/learning-journeys/discovering-sap-fieldglass-services-procurement-1>
- C_ABAPD: <https://learning.sap.com/learning-journeys/acquiring-core-abap-skills?listPosition=1&searchId=6206bac9-1825-4086-8b45-d5eb8fb4d4af>
- C_CPE: <https://learning.sap.com/courses/develop-extensions-with-sap-cloud-application-programming-model>
- C_SIGBT: <https://learning.sap.com/learning-journeys/exploring-business-and-solution-transformation-tools-and-methodology?trk=public_profile_certification-title>
- C_SIGBT Tricentis product docs: <https://docs.tricentis.com/sap-ect-cloud/en-us/content/admin_guide/manage_integrations.htm> and <https://docs.tricentis.com/sap-ect-cloud/en-us/content/admin_guide/sap_cloud_alm_integration.htm>
- C_C4H32: <https://learning.sap.com/learning-journeys/configuring-sap-commerce-cloud>
- C_CR125: <https://learning.sap.com/learning-journeys/becoming-a-certified-configuration-administrator-in-concur-request-professional-edition>
- C_CE325: <https://learning.sap.com/learning-journeys/becoming-a-certified-configuration-consultant-in-concur-expense-professional-edition>

Provider durations, prerequisites, product-version labels, and limitations are recorded next to each source or in the corresponding guide. Learning-path completion does not prove exam readiness or access to a practice tenant.

## First-packet follow-up

1. Revisit the C_ABAPX credential route when SAP exposes readable official details; resolve the course duration conflict using a learner-visible page if available.
2. Recheck C_ABAPD beta registration and current booking availability before treating it as schedulable. Obtain current official Joule-for-Developers product documentation before expanding that section.
3. Obtain a task-level SAP objective list for LIXAI, Fieldglass, SIGBT, and Concur credentials where one exists behind the public page or in logged-in SAP Learning. Keep the public broad-description boundary if no outline is published.
4. Obtain current Commerce Cloud product docs matching the credential's active product line before adding UI instructions.
5. Continue the remaining SAP directory entries in research packets of no more than ten; prioritize direct public outline availability and distinct product/role coverage. Do not revisit the SAP directory or download endpoint in every packet.

## Second pass: Ariba and Business Network

On December 21, six additional exact SAP credential pages were opened once each, sequentially, followed by one recommended SAP Learning Journey per credential. The SAP directory was not revisited, booking/login pages were not opened, and no search snippets were used as evidence. A one-worker source-health check then captured all 12 registered page URLs as `ok`/200; this is reachability only.

| Code | Public assessment contract | Public journey topics | Limit |
|---|---|---|---|
| `C_ARCIG` | One scenario activity, 2 hours, 60%; languages vary by format | Managed-gateway configuration and transaction-document setup; the journey lists prerequisites in procurement, finance, ABAP, Ariba, and Business Network | Public About text mentions integrating Ariba apps and other systems; no task list/weights. Journey prerequisites are not exam eligibility. |
| `C_ARCON` | One scenario activity, 2 hours, 65%; languages vary by format | Contract workspaces, task approval, authoring, system setup | Public role description calls it entry-level; no task list/weights. |
| `C_ARP2P` | One scenario activity, 2 hours, 60%; languages vary by format | Components/architecture, configuration, implementation, integration, governance, catalogs, workflows, deployment | No task list/weights; journey unit outline was not visible. |
| `C_ARSCC` | One scenario activity, 2 hours, 60%; languages vary by format | Configuration and administration of Business Network Supply Chain base modules | No task list/weights or formal exam prerequisite was visible. |
| `C_ARSOR` | One scenario activity, 2 hours, 60%; languages vary by format | Events/projects, pricing strategies/formats, analysis, reporting, awards | No task list/weights; “Prerequisites: None” applies to the journey. |
| `C_ARSUM` | One scenario activity, 2 hours, 60%; languages vary by format | Supplier information/lifecycle, performance, risk, reporting, setup, administration | No task list/weights; “Prerequisites: None” applies to the journey. |

These six catalog-only entries now have bounded guide drafts because their public learning journeys provide usable preparation data. None is represented as fully mapped to an official exam objective list. All six are `review-required` until task-level objectives or stronger accessible scope evidence is available. The collection `SAP Ariba and Business Network` groups the six related implementation roles; the wider SAP collection now includes all 17 guide keys. The other 87 of 104 dated directory entries remain catalog-only for later evidence-led passes.

The 12 credential/journey source records and observations are in `data/sources.json` and `data/source-health.json`; exact URLs are linked in the six guides. The journey pages' public unit outlines and provider runtimes were not visible in this pass, so each estimate covers the public summary and a study-map exercise rather than a provider course duration. A separate read-only learning-resource QA matched all six titles, URLs, public scope summaries, access labels, and estimate qualifiers. It prompted the C_ARCIG correction that its listed prerequisites apply to the learning journey, not exam eligibility; the guide, exam row, and source note now preserve that distinction.

## Next pass

1. Retry the ten candidate Help pages for C_ABAPD, C_LIXAI, Fieldglass, and C_C4H32 only when a public reader can expose their article bodies; do not add product claims from search snippets.
2. Revisit the C_ABAPX credential page and C_ABAPD beta booking route when public evidence changes; do not infer availability from the dated directory.
3. Continue through the remaining 87 SAP directory entries in coherent packets of no more than ten, preferring credentials with accessible learning and task-level data.
