# Knowledge-check rollout — December 30, 2026

## Scope and method

Owner requested the AB-100 question-first, click-to-reveal pattern for Azure/Microsoft, GitHub, AWS and Google Cloud, with other vendors adopting it during their regular refresh. Base commit: `8ba6458479cab5f439c3e2b41aced3f7eef54a1e`. This is a presentation and targeted learning-content update, not a full curriculum or exam-lifecycle rebaseline, live tenant test, independent fresh-context review, or human review. Review dates, official objective snapshots and catalog/source records remain unchanged.

The initial renderer conservatively recognizes exact numbered separate lists/keys, explicit inline answers, bold prompts with explanations, labeled three-column question/answer tables, and the numbered GH-300 scenario format. The two compact Google numbered lists were checked for consecutive, exactly matching numbers. Unknown/mismatched material is preserved unchanged. Current 84 guides each yield consecutive 1…N controls. The other 675 guide-copy functions were compared with the base implementation and produced exactly the same Markdown. Existing AB-100 renderer remains unchanged. Other transformed guides preserve their original heading text/anchors and the complete glossary and learning-resource tail.

## Targeted additions

77 guides had usable authored question-and-answer material already. Six GitHub guides and AB-330 needed more: 34 original worked explanations for existing prompts (GH-100 6, GH-200 8, GH-500 8, GH-600 12) and 28 new question-and-explanation pairs (GH-700 8, GH-900 12, AB-330 8). These rely on the guides’ existing public objectives and linked authoritative sources. No exam recall, external paid practice questions, or client material was used. New examples do not assert undisclosed exam frequency or update previously recorded lifecycle dates.

Current official objective pages were opened for [GH-100](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-100), [GH-200](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-200), [GH-500](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-500), [GH-600](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-600), [GH-700](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-700), [GH-900](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-900), and [AB-330](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-330). Official product references used for the bounded addition include GitHub's documentation on [team sync](https://docs.github.com/en/enterprise-cloud@latest/admin/managing-iam/using-saml-for-enterprise-iam/managing-team-synchronization-for-organizations-in-your-enterprise), [rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets), [runner access](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/manage-access), [events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows), [workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax), [reusable workflows](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows), [attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations), [dependency review](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/about-dependency-review), [SARIF](https://docs.github.com/en/code-security/code-scanning/integrating-with-code-scanning/sarif-support-for-code-scanning), [security campaigns](https://docs.github.com/en/code-security/securing-your-organization/fixing-security-alerts-at-scale/about-security-campaigns), [custom agents](https://docs.github.com/en/copilot/reference/custom-agents-configuration), [hooks](https://docs.github.com/en/copilot/reference/hooks-reference), [projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects), [workflows](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflows), Microsoft's [purchase orders](https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-overview), [location directives](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/control-warehouse-location-directives), [quality orders](https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/quality-orders), [delivery dates](https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/calculate-delivery-dates-using-ctp), [firming](https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/planned-order-firming) and [production lifecycle](https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview). Dated volatile claims already in the guides remain subject to the existing evidence and future refresh queue; no wholesale source refresh claimed.

The readiness checks are learning aids, not evidence that a candidate is ready or the guides are complete. The shorter-guide depth backlog and revised rotation are separate decisions; do not equate one answer control with substantive improvement.

## Initial coverage

| Vendor | Guides | Show-answer controls |
|---|---:|---:|
| aws | 16 | 597 |
| github | 7 | 70 |
| google-cloud | 8 | 386 |
| microsoft | 53 | 2150 |
| **Total** | **84** | **3,203** |

| Guide | Controls |
|---|---:|
| AIB-C01 | 40 |
| AIF-C01 | 35 |
| AIP-C01 | 42 |
| ANS-C01 | 42 |
| CLF-C02 | 30 |
| DEA-C01 | 40 |
| DOP-C02 | 42 |
| DVA-C02 | 40 |
| DVA-C03 | 12 |
| MLA-C01 | 40 |
| MLA-C02 | 42 |
| SAA-C03 | 42 |
| SAP-C02 | 42 |
| SAP-C03 | 21 |
| SCS-C03 | 42 |
| SOA-C03 | 45 |
| GH-100 | 6 |
| GH-200 | 8 |
| GH-300 | 16 |
| GH-500 | 8 |
| GH-600 | 12 |
| GH-700 | 8 |
| GH-900 | 12 |
| GOOGLE-ASSOCIATE-CLOUD-ENGINEER | 50 |
| GOOGLE-CLOUD-DIGITAL-LEADER | 44 |
| GOOGLE-GENERATIVE-AI-LEADER | 48 |
| GOOGLE-PROFESSIONAL-AGENTIC-ARCHITECT | 52 |
| GOOGLE-PROFESSIONAL-CLOUD-ARCHITECT | 48 |
| GOOGLE-PROFESSIONAL-CLOUD-SECURITY-ENGINEER | 48 |
| GOOGLE-PROFESSIONAL-DATA-ENGINEER | 48 |
| GOOGLE-PROFESSIONAL-MACHINE-LEARNING-ENGINEER | 48 |
| AB-100 | 34 |
| AB-210 | 44 |
| AB-250 | 48 |
| AB-330 | 8 |
| AB-400 | 8 |
| AB-410 | 48 |
| AB-620 | 48 |
| AB-650 | 48 |
| AB-730 | 48 |
| AB-731 | 48 |
| AB-900 | 18 |
| AI-103 | 16 |
| AI-200 | 50 |
| AI-300 | 48 |
| AI-500 | 44 |
| AI-901 | 36 |
| AZ-104 | 48 |
| AZ-120 | 48 |
| AZ-140 | 48 |
| AZ-305 | 48 |
| AZ-400 | 48 |
| AZ-401 | 31 |
| AZ-700 | 48 |
| AZ-800 | 29 |
| AZ-801 | 30 |
| AZ-802 | 34 |
| AZ-900 | 30 |
| DP-300 | 36 |
| DP-420 | 36 |
| DP-600 | 44 |
| DP-700 | 44 |
| DP-750 | 44 |
| DP-800 | 44 |
| DP-900 | 30 |
| MB-230 | 48 |
| MB-310 | 48 |
| MB-330 | 44 |
| MB-500 | 48 |
| MB-800 | 48 |
| MB-820 | 48 |
| MD-102 | 47 |
| MS-102 | 44 |
| MS-700 | 44 |
| MS-721 | 48 |
| PL-300 | 44 |
| PL-400 | 44 |
| PL-900 | 37 |
| SC-100 | 44 |
| SC-200 | 44 |
| SC-300 | 48 |
| SC-401 | 42 |
| SC-500 | 48 |
| SC-900 | 18 |

Verification includes unit and strict static-site checks, complete generated copy comparison for untouched vendors, consecutive question/answer pairing checks, original-heading retention and preservation of untouched guide sections. Full guide-source validation and human validation are not inferred from a passing build.
