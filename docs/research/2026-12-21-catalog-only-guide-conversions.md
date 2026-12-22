# Catalog-only guide conversions

**Checked:** December 21, 2026. This bounded pass converted six entries with useful public or indexed scope into guide drafts. It did not perform a whole-vendor catalog census, product execution, human review, or comprehensive link refresh.

## Completed conversions

| Guide | Scope evidence | Remaining limits |
|---|---|---|
| [PMP](../../guides/PMP-pmi-project-management-professional.md) | Current 2026 PMI outline: People 33%, Process 41%, Business Environment 26%; 26 tasks; current exam contract. | The retained text capture does not contain the 26 task headings. The guide labels its 26 practice prompts as original and grouped by domain, not as a one-to-one objective map. Review required. |
| [LCAE](../../guides/LCAE-langchain-certified-agent-engineer.md) | Current LangChain Academy page: issuer code LCAE and four equally weighted domains. | Course completion, booking, and volatile contract details require recheck. The old library key remains an alias. |
| [NetApp Certified Data Administrator, ONTAP](../../guides/NS0-165-netapp-certified-data-administrator-ontap.md) | A fresh December 21 page-reader capture exposes eight unweighted domains and all current topic bullets, plus six to twelve months of recommended ONTAP experience. | Automated source health returned HTTP 403, so access observations conflict. The page does not publish the code, objective version or full contract. NS0-165 comes from a separate NetApp INSIGHT 2026 exam table. Review required. |
| [Dell PowerStore 5.x Deploy](../../guides/D-PSTE-DY-00-dell-powerstore-5-deploy.md) | Existing indexed issuer copy lists four weighted domains: 14%, 42%, 32%, and 12%. | Dell Learning was inaccessible on December 21, 2026. Current availability, outline, code, eligibility, and delivery need direct confirmation. Lifecycle status is availability unverified. Review required. |
| [Cloudflare Application Security Associate](../../guides/CLOUDFLARE-APPSEC-ASSOCIATE-cloudflare-application-security-associate.md) | Existing issuer-derived summary gives two broad capabilities; registered Cloudflare WAF documentation supports selected application-security practice. | The current certification page returned a JavaScript shell. No detailed outline, code, weights, delivery, or current availability was readable. Selected themes are not complete exam coverage. Lifecycle status is availability unverified. Review required. |
| [Confluent CCDAK](../../guides/CCDAK-confluent-certified-developer-apache-kafka.md) | Existing issuer-derived summary supports broad Kafka API development, deployment, and maintenance; registered Confluent learning and product documentation supports three bounded practice themes. | The exam listing returned no readable syllabus, current contract, or availability confirmation. The themes do not claim complete exam coverage. Lifecycle status is availability unverified. Review required. |

## Remaining catalog-only entries

These are the five seed entries that still do not have guide rows. They are not unfinished guide drafts: each stays in its reference or announcement state until the issuer evidence below is available.

| Catalog entry | Current treatment | Evidence needed before a certification guide is appropriate |
|---|---|---|
| [GitLab Certified Fundamentals Associate](../references/gitlab.md) | Provider reference. The direct course page returned a JavaScript shell; retained evidence does not resolve the award-name and course-versus-exam conflict with Git Associate or preserve a detailed syllabus. `gitlab-fundamentals` is a library key, not an exam code. | Issuer clarification of the award and a readable course outcome list or exam objective baseline. |
| [OpenAI AI Foundations](../partner-ai/openai-ai-foundations.md) | Invite-only certification reference with a clearly marked independent learning map. No stable public objectives, assessment format, or score contract was found. | A durable issuer assessment page with objectives or scope plus enough assessment and lifecycle detail to monitor. Authorized course instructions may support a private learner's preparation but do not establish public scope. |
| [OpenAI Applied AI Foundations pilot](../partner-ai/openai-applied-ai-foundations-pilot.md) | Pilot credential reference. The issued badge establishes a credential title, but current enrollment, assessment scope, scoring, and renewal remain unverified. Academy courses are separate learning awards. | Current first-party pilot availability and a credential-specific objective and assessment contract. |
| [Grok Forward Deployed Engineer accreditation](../partner-ai/spacexsi-grok-fde.md) | Partner accreditation reference. A public partner announcement establishes the program, but not an exam code, public syllabus, assessment terms, or individual booking path. `SPACEXSI-FDE` is a library key. | Public curriculum or assessment scope and a clear enrollment/eligibility route, or partner evidence that can be cited without exposing restricted material. |
| [Microsoft Outlook (Microsoft 365 Apps), MO-410](../ROADMAP.md#library-wide-publication-status) | Announced item. Microsoft lists it as coming soon; no MO-410 outline, beta, delivery date, or booking route is recorded. | Official MO-410 objectives and launch or registration details. |

## Source and review handling

The official pages used for the six scope decisions were:

- PMP current 2026 outline: <https://www.pmi.org/-/media/pmi/documents/public/pdf/certifications/pmp/pmp-examination-content-outline.pdf?rev=b8e1618215b74dfc926f5b406567f072>
- LangChain Academy LCAE page: <https://academy.langchain.com/pages/certifications-lcae>
- NetApp ONTAP certification page: <https://www.netapp.com/support-and-training/netapp-learning-services/certifications/ontap-data-administration/>
- Dell D-PSTE-DY-00 listing: <https://learning.dell.com/content/dell/en-us/home/certification-overview/available-exams.html?exam=D-PSTE-DY-00>
- Cloudflare certification page: <https://learn.cloudflare.com/pages/certifications>
- Confluent CCDAK listing: <https://training.confluent.io/learn/courses/1102/confluent-certified-developer-for-apache-kafka-r>

Technical learning links already present in the old reference pages were carried forward with their version and access caveats. They were not reopened during the conversion to limit repeat traffic. Their source-health status is not established by this report. No source-validated review was recorded; no human review or live lab was performed.

The later read-only fresh-context audit found unregistered supplemental links, a NetApp source-type/code mapping conflict, unsupported active lifecycle labels for Cloudflare, CCDAK, and Dell, and key-term tables that were not grouped by topic. The repair added exact-URL source records and sequential source-health baselines, changed those three lifecycle states to **availability unverified**, separated NetApp domain-page evidence from the provisional INSIGHT code source, removed an unsupported Cloudflare score-based rule claim, added citations beside technical claims, and grouped each guide's terms into short topic tables. The automated health check returned 403 for five URLs; they are recorded as blocked rather than treated as broken. An independent AI recheck remains separate from source validation and is not human review or product execution.

A subsequent bounded citation pass added first-party Dell file/import, LangSmith evaluation, and NetApp S3/performance sources and placed the PMI outline beside its domain, contract, and eligibility claims. A fresh read-only audit confirmed that the current LangSmith observability page defines runs, traces, and threads; the guide and source note now record those definitions while leaving UI-specific timing details provisional. The audit also confirmed that the current NetApp page publishes all eight domain topic lists; the guide and objective snapshot now preserve those bullets while leaving the code and exam contract provisional. Broader PowerStore protection/migration, LangSmith grounding, and ONTAP security/recovery details remain explicitly provisional where the captured documentation does not support them. Cloudflare and Confluent source bodies were not retained; their material-claim support remains blocked rather than inferred from HTTP status. GitLab Fundamentals is now marked availability unverified because the direct course page did not resolve the award type or current route.

## Source-validation gate follow-up

The source-validation ledger now records the current evidence gate for all six converted guides. LCAE passes against its four equally weighted captured domains and the exact registered, cited first-party pages; its retrieval-grounding rubric remains explicitly original practice, and the receipt does not claim human review or product execution. Cloudflare Application Security Associate, CCDAK, Dell PowerStore, NetApp ONTAP Data Administrator, and PMP remain **blocked** for the scope, code, task-heading, access, or claim-support gaps described above. Their source-health counts are retained as reachability/access evidence only. No review status or human-review state was advanced. This follow-up records the gate result; it does not close the independent audit findings or claim complete task-level exam coverage.

## Portfolio result

The seed inventory now contains 409 entries. Six entries from this conversion packet moved from reference-only to guide drafts. The library has 301 published guide rows, 107 credential references, and one announcement awaiting a usable outline; SAP's 103 additional catalog-only seeds are included in the reference count. The five non-SAP entries remaining from this conversion packet have explicit promotion evidence in the table above. The six new guide rows have dated objective snapshots and remain drafts or review-required until their specific evidence gaps are resolved.
