# Unpublished certification inventory verification — December 22, 2026

This pass checked the 55 certification inventory rows that did not have a matching
published guide, along with the separate SpaceXSI partner accreditation. It used
the current seed inventory and exact issuer URLs. The repository-wide monthly
certification maintenance workflow completed on December 22. Direct page checks
are evidence of the page contents observed on this date, not of enrollment or
booking. The objective monitor reported 50 new SAP entries as not checked because
this run began before their guide records were added; no objective baseline or
review date was advanced for them. A targeted source-health pass checked all 50
new SAP issuer pages: 50 reachable, zero blocked, broken, or changed.

## Findings

| Inventory group | Checked | Evidence and disposition |
| --- | ---: | --- |
| SAP (`C_BRSOM` through `P_SAPEA`, listed below) | 50 of 51 detail pages opened | SAP identifies each credential and usually shows assessment format and a recommended Learning Journey. Some pages expose weighted exam topics; many give only role descriptions and preparation paths. C_SIGVT's direct page was inaccessible to the reader. Published 50 bounded SAP guides marked review-required, each limited to visible public role/topic evidence and labeled where detailed objectives are absent. C_SIGVT remains inventory-only after an access error. |
| OpenAI AI Foundations | Official course and announcement pages opened | Described as a pilot course that awards a certificate/badge. No exam blueprint was found. Keep it as a learning reference, not an exam guide. |
| OpenAI Applied AI Foundations Pilot | Badge/issuer evidence checked | A pilot credential is indicated, but a public objective map and preparation contract were not found. Keep it as a reference pending issuer scope evidence. |
| GitLab Certified Fundamentals Associate | Official course URL checked | The direct page renders as a JavaScript shell in the available reader. Search-indexed text is not enough to verify scope, access, or assessment details. Keep the row available as a reference and recheck the issuer page directly. |
| Microsoft Office MO-410 | Official Microsoft listing and backlog evidence checked | Announced/coming soon; no usable public skills outline was found. Retain announced inventory-only status. |

SAP credentials checked: C_BRSOM, C_BRU2C, C_BW4H, C_C4H22, C_C4H27,
C_C4H47, C_C4H56, C_C4H62, C_C4H63, C_C4HCX, C_CI325, C_CPI, C_CT325,
C_DBADM, C_FIOAD, C_FIORD, C_FSM, C_HAMOD, C_HCMP, C_HRHPC, C_IBP,
C_IEE2E, C_INISR, C_MDG, C_SAC, C_SCMES, C_SEC, C_SIGDA, C_SIGPM,
C_SIGVT, C_STC, C_TB120, C_TFG20, C_THR104, C_THR70, C_THR81, C_THR82,
C_THR83, C_THR84, C_THR85, C_THR86, C_THR87, C_THR88, C_THR92, C_THR94,
C_THR95, C_THR97, C_WME, E_BW4HE, P_C4H34, and P_SAPEA.

The strongest SAP exceptions are C_CT325, whose official title includes
“legacy” but whose current retirement/booking state was not established;
C_C4H62 and C_C4H63, whose URL slugs contain “developer” while the page and
directory titles identify implementation-consultant credentials; P_C4H34,
whose issuer page states a three-year practical-experience requirement and
links to customer/partner-gated product documentation; and SAP SuccessFactors
entries whose pages restrict provisioning rights to registered SAP partners.
Several SuccessFactors detail pages announce a next version around mid-June
2027. These are volatile facts and require rechecking before a learner books.

## Sources opened

- SAP credential detail pages are the exact `official_url` values in
  `config/certification-seeds.json` for the SAP codes listed above. Fifty were
  readable; C_SIGVT returned an access error in the reader.
- SAP's [certification program](https://learning.sap.com/helpcenter/certification-support/certification-program),
  [practical exam guidance](https://learning.sap.com/helpcenter/certification-support/certification-practical-exam),
  and [practical exam preparation](https://learning.sap.com/helpcenter/certification-support/practical-exam-preparation)
  explain that exam formats coexist and the individual credential page is the
  current source for exam format and recommended preparation.
- OpenAI Academy's [AI Foundations course](https://academy.openai.com/public/courses/ai-foundations-dnq5w)
  and OpenAI's [course announcement](https://openai.com/index/academy-courses-applying-ai-at-work/)
  describe course completion credentials, not a public exam blueprint.
- The GitLab University [Fundamentals Associate course page](https://university.gitlab.com/courses/gitlab-certified-fundamentals-associate)
  did not expose its body to the direct reader; indexed snippets were not treated
  as verified issuer evidence.
- Microsoft's [Microsoft 365 Apps certification listing](https://learn.microsoft.com/en-us/credentials/certifications/microsoft-office-specialist-expert-m365-apps/)
  and the [guide backlog](../BACKLOG.md) leave MO-410 announced with no usable
  public outline.

## Limits and next steps

This is a source and identity check, not a complete semantic audit of all 55 entries. Five fresh-context read-only packets reviewed the 50 new SAP drafts; findings and unresolved limits are recorded in `.maintenance/refresh-2026-12-22/sap-guide-review-packet-01.md` through `sap-guide-review-packet-05.md`. This was not human review or a complete hash-bound AI audit.
SAP Learning Journeys are preparation resources and do not automatically define
the complete exam objective map. The 50 new review-required guides teach publicly supported
role and product concepts while stating that gap; it must not imply complete
blueprint coverage where the issuer has not published detailed objectives.
No access-restricted training was opened, no paid enrollment was used, and no
product lab was executed. The full maintenance run separately reports objective,
discovery, and source-health findings; automated matches and reachability do not
advance guide review dates.
