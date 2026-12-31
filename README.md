# Certification Study Library

[Listen and practice by certification](https://cterpening.github.io/certification-study-library/case-lessons/) · [Start with DP-900](https://cterpening.github.io/certification-study-library/case-lessons/dp-900/)

AI generates the lessons, narration, visuals and practice questions from public information. The goal is to help you understand a concept and apply it to a new situation. This is not an exam dump. We exclude recalled and leaked exam questions. Use the official exam guide for current requirements.

An independent, AI-assisted library of certification study guides grounded in official objectives where issuers publish them, and bounded public evidence where they do not. The collection covers cloud platforms, security, infrastructure, data, programming and enterprise applications. Each guide provides original explanations, practical exercises, source citations, readiness checks, and links to public learning resources.

The project was created by [Chris Terpening](https://www.linkedin.com/in/christopherterpening/), an Azure-focused infrastructure architect and engineer who works as a consultant. He began by developing study guides for certifications he had already earned, then repeated that process and expanded it with AI assistance. The goal is to keep the library useful, update it roughly monthly when possible, and add more material as time permits and AI capabilities improve.

The [November 23, 2026 refresh](docs/research/2026-11-23-library-refresh.md) covers 240 certification records across 26 providers, with sources and review status for each.

**Website:** [Browse the searchable study library](https://cterpening.github.io/certification-study-library/) · [Exam vouchers and discounts](docs/VOUCHER-OPPORTUNITIES.md) (dated, source-linked offers and eligibility caveats)

**December 23, 2026** — The library tracks 765 certification inventory entries and 759 published study guides across 54 providers. The generated site includes 8,035 registered public sources, and reports 460 of 759 published guide blueprints monitored. A source-backed review of provider-path gaps has dispositioned the remaining 26 unmapped rows; see the dated [catalog gap-fill audit](docs/research/2026-12-22-catalog-gap-fill-audit.md) for evidence and held entries. [Explore provider research](docs/references/README.md), [compare AI credentials](docs/partner-ai/README.md), see [recent changes](CHANGELOG.md) or review the [recurring maintenance process](docs/AUTOMATION.md#complete-recurring-maintenance-review).

> **AI disclosure:** Every study guide is generated or substantially developed with AI from registered public sources. The sources-and-objectives gate is also AI-assisted. Chris reviews guides for the certification he is studying at a given time rather than reviewing every certification in the library. A guide has complete human review only when it is explicitly labeled **Community reviewed**.

> **Independent project:** This repository is not affiliated with, sponsored by, or endorsed by AWS, GitHub, Microsoft, HashiCorp, Databricks, IBM, or any listed certification or training provider.

> **Use the official blueprint:** Guides may contain errors or become outdated. The current official vendor exam guide is always authoritative. Recheck every item marked **VERIFY CURRENT** before relying on it.

## How the library stays current

1. **Detect:** GitHub Actions compares official exam blueprints with reviewed snapshots. It keeps future changes separate from what's active now.
2. **Triage:** The monitor saves candidate differences and opens a GitHub issue. It lists sources it couldn't check separately. An unchecked exam does not count as unchanged.
3. **Verify and review:** A maintainer checks the official sources before accepting a new snapshot or editing a guide. Substantial edits get a separate AI review against the evidence, followed by repository and site validation. A scan does not edit guides, open a pull request, or merge changes.

**A real example:** In November, [one failed source check prevented the monitor from opening a review issue](https://github.com/cterpening/certification-study-library/issues/30). [The fix](https://github.com/cterpening/certification-study-library/pull/35) separated evidence delivery from run status. The next [scheduled run still reported a failure](https://github.com/cterpening/certification-study-library/actions/runs/48188247691), but it [queued 14 candidate differences and named three exams it could not check](https://github.com/cterpening/certification-study-library/issues/36). The candidates were still awaiting review, not published as accepted changes.

See [Automation and maintenance](docs/AUTOMATION.md) for the schedules, reviewer roles, and validation steps.

## What this library is

The [study production process](docs/STUDY-PRODUCTION.md) turns the existing guides
into focused study companions, visual aids, and recall cards. A separate process
prepares two-host podcasts, with episode length and parts determined by the content.
Listen to a chaptered audio study guide for AZ-900, AB-900 or AB-100. The podcast
library also has short practice scenarios for AZ-900 and DP-900. Each recording
includes a transcript. [Audio study guides and practice scenarios](examples/podcasts/README.md)
Start with the [AZ-900 visual companion](examples/study-packs/az-900-governance/study-guide.md)
and its [two-host transcript](examples/podcasts/az-900-governance/part-01/transcript.md).
The second pilot is [DP-900 data decisions](examples/study-packs/dp-900-data-decisions/study-guide.md).
Try its [data-freshness infographic exercise](examples/visual-exercises/dp-900-data-freshness/README.md), with separate practice and study sheets.
Browse the [study/practice diagram gallery](examples/visual-exercises/README.md) for the AZ-900 scope map and DP-900 SQL comparison.
The [visual asset catalog](docs/VISUAL-ASSETS.md) provides original Azure icons for AZ-900 and DP-900 diagrams.
The [GenFM pilot guide](docs/GENFM-PILOT.md) includes account setup and ready-to-upload source files.

Try the [runnable learning labs](docs/LAB-VALIDATION.md) for starter files, deliberate failure cases, recorded local results, and practitioner review checklists.

People learn in different ways. This project does not prescribe one learning path or claim that one resource is best for everyone. It provides several ways to approach the same published objective:

- concise notes for review;
- deeper explanations and distinctions;
- practical examples and independent labs;
- readiness checklists and original scenario questions;
- links to official documentation and legitimate public resources.

Quality here means that material is current enough to be useful, traceable to public sources, clear about uncertainty, aligned with the published objectives, and respectful of exam integrity.

## What this library is not

This is not an exam dump or a reconstruction of live exam content. The repository does not accept recalled questions, leaked items, VCE files, scraped question banks, paid-course reproductions, confidential training, or employer and customer material. See the [content and exam-integrity policy](docs/CONTENT-POLICY.md).

## GitHub certification seed

| Exam | Guide | Canonical blueprint | Review state |
|---|---|---|---|
| GH-900 | [GitHub Foundations](guides/GH-900-github-foundations.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-900) | Sources/objectives checked; human review pending |
| GH-300 | [GitHub Copilot](guides/GH-300-github-copilot.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-300) | October 28 detailed review; CLI exclusion source conflict remains |
| GH-200 | [GitHub Actions](guides/GH-200-github-actions.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-200) | Sources/objectives checked; human review pending |
| GH-100 | [GitHub Enterprise Administrator](guides/GH-100-github-enterprise-administration.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-100) | Sources/objectives checked; human review pending |
| GH-500 | [GitHub Advanced Security](guides/GH-500-github-advanced-security.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/gh-500) | Sources/objectives checked; human review pending |

These guides are the seed content brought forward from the earlier `CertificationNotes` prototype. All five now have dated [sources-and-objectives records](docs/SOURCE-VALIDATION.md); a separate human contributor review is still required before any guide becomes community reviewed.

## Microsoft certification expansion

| Exam | Guide | Canonical blueprint | Review state |
|---|---|---|---|
| AI-103 | [Developing AI Apps and Agents on Azure](guides/AI-103-developing-ai-apps-and-agents-on-azure.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103) | October 28 sources/objectives checked; human/cloud execution pending |
| AI-200 | [Developing AI Cloud Solutions on Azure](guides/AI-200-developing-ai-cloud-solutions-on-azure.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-200) | October 7 objectives reconciled; [November 20 source check](docs/research/2026-11-20-microsoft-refresh-group-02.md#ai-200) documents the canonical weight, October 7 summary discrepancy, and Managed Redis caveat |
| AI-300 | [Operationalizing Machine Learning and Generative AI Solutions](guides/AI-300-operationalizing-machine-learning-generative-ai-solutions.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-300) | October 28 sources/objectives checked; human review pending |
| AI-500 | [Designing and Implementing Multi-Agent AI Solutions](guides/AI-500-designing-implementing-multi-agent-ai-solutions.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-500) | October 28 sources/objectives checked; human review pending |
| AB-100 | [Agentic AI Business Solutions Architect](guides/AB-100-agentic-ai-business-solutions-architect.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-100) | July and future-November objectives mapped; prerequisite/source blockers remain |
| AB-620 | [Designing and Building Integrated AI Agent Solutions in Copilot Studio](guides/AB-620-designing-building-integrated-ai-agent-solutions.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-620) | October 28 sources/objectives checked; human review pending |
| AZ-900 | [Microsoft Azure Fundamentals](guides/AZ-900-microsoft-azure-fundamentals.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-900) | October 28 sources/objectives checked; human review pending |
| AZ-104 | [Microsoft Azure Administrator](guides/AZ-104-microsoft-azure-administrator.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-104) | October 28 sources/objectives checked; human review pending |
| AZ-120 | [Planning and Administering Microsoft Azure for SAP Workloads](guides/AZ-120-planning-administering-azure-sap-workloads.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-120) | October 28 detailed refresh; documented source gaps remain; human review pending |
| AZ-140 | [Configuring and Operating Microsoft Azure Virtual Desktop](guides/AZ-140-configuring-operating-azure-virtual-desktop.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-140) | October 28 sources/objectives checked; human review pending |
| AZ-305 | [Designing Microsoft Azure Infrastructure Solutions](guides/AZ-305-designing-microsoft-azure-infrastructure-solutions.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-305) | October 28 sources/objectives checked; human review pending |
| AZ-400 | [Designing and Implementing Microsoft DevOps Solutions](guides/AZ-400-designing-implementing-microsoft-devops-solutions.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-400) | October 28 sources/objectives checked; human review pending |
| AZ-700 | [Designing and Implementing Microsoft Azure Networking Solutions](guides/AZ-700-designing-implementing-azure-networking-solutions.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-700) | October 28 sources/objectives checked; human review pending |
| AZ-800 | [Administering Windows Server Hybrid Core Infrastructure](guides/AZ-800-administering-windows-server-hybrid-core-infrastructure.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-800) | Retired September 30, 2026; archived; use AZ-802; historical technical gaps remain |
| AZ-801 | [Configuring Windows Server Hybrid Advanced Services](guides/AZ-801-configuring-windows-server-hybrid-advanced-services.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-801) | Retired September 30, 2026; archived; use AZ-802 |
| AZ-802 | [Administering Windows Server](guides/AZ-802-administering-windows-server.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/az-802) | October 28 detailed refresh; documented source gaps remain; human review pending |
| DP-300 | [Administering Microsoft Azure SQL Solutions](guides/DP-300-administering-microsoft-azure-sql-solutions.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-300) | October 28 sources/objectives checked; human review pending |
| DP-420 | [Building AI Applications with Azure Cosmos DB](guides/DP-420-designing-and-implementing-cloud-native-applications-using-microsoft-azure-cosmos-db.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-420) | October 28 sources/objectives checked; human review pending |
| DP-600 | [Implementing Analytics Solutions Using Microsoft Fabric](guides/DP-600-implementing-analytics-solutions-microsoft-fabric.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-600) | October 28 sources/objectives checked; human review pending |
| DP-700 | [Implementing Data Engineering Solutions Using Microsoft Fabric](guides/DP-700-implementing-data-engineering-solutions-microsoft-fabric.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-700) | October 28 sources/objectives checked; human review pending |
| DP-750 | [Implementing Data Engineering Solutions Using Azure Databricks](guides/DP-750-implementing-data-engineering-solutions-using-azure-databricks.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-750) | October 28 sources/objectives checked; human review pending |
| DP-800 | [Developing AI-Enabled Database Solutions](guides/DP-800-developing-ai-enabled-database-solutions.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-800) | October 28 detailed refresh; documented source conflicts remain; human review pending |
| DP-900 | [Microsoft Azure Data Fundamentals](guides/DP-900-microsoft-azure-data-fundamentals.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/dp-900) | October 28 sources/objectives checked; human review pending |
| AB-410 | [Building Intelligent Applications](guides/AB-410-building-intelligent-applications.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-410) | October 28 detailed refresh; documented source gaps remain; human review pending |
| AB-210 | [Accelerating Sales Pipelines with AI in Dynamics 365](guides/AB-210-accelerating-sales-pipelines-ai-dynamics-365.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-210) | October 28 detailed refresh; documented source conflicts remain; human review pending |
| AB-250 | [Transforming Contact Center Experiences with AI in Dynamics 365](guides/AB-250-transforming-contact-center-experiences-ai-dynamics-365.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-250) | October 28 detailed refresh; documented source conflicts remain; human review pending |
| MB-230 | [Microsoft Dynamics 365 Customer Service Functional Consultant](guides/MB-230-microsoft-dynamics-365-customer-service-functional-consultant.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/mb-230) | October 28 detailed refresh; documented source conflicts remain; human review pending |
| MB-310 | [Microsoft Dynamics 365 Finance Functional Consultant](guides/MB-310-microsoft-dynamics-365-finance-functional-consultant.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/mb-310) | October 28 sources/objectives checked; human review pending |
| MB-330 | [Microsoft Dynamics 365 Supply Chain Management Functional Consultant](guides/MB-330-microsoft-dynamics-365-supply-chain-management-functional-consultant.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/mb-330) | October 28 sources/objectives checked; human review pending |
| MB-500 | [Microsoft Dynamics 365 Finance and Operations Apps Developer](guides/MB-500-microsoft-dynamics-365-finance-operations-apps-developer.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/mb-500) | October 28 sources/objectives checked; human review pending |
| MB-800 | [Microsoft Dynamics 365 Business Central Functional Consultant](guides/MB-800-microsoft-dynamics-365-business-central-functional-consultant.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/mb-800) | October 28 sources/objectives checked; human review pending |
| MB-820 | [Microsoft Dynamics 365 Business Central Developer](guides/MB-820-microsoft-dynamics-365-business-central-developer.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/mb-820) | October 28 sources/objectives checked; human review pending |
| AB-730 | [AI Business Professional](guides/AB-730-ai-business-professional.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-730) | October 20 objectives reconciled; source conflicts remain; human review pending |
| AB-731 | [AI Transformation Leader](guides/AB-731-ai-transformation-leader.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-731) | October 28 sources/objectives checked; human review pending |
| PL-300 | [Microsoft Power BI Data Analyst](guides/PL-300-microsoft-power-bi-data-analyst.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/pl-300) | October 28 sources/objectives checked; human review pending |
| PL-400 | [Microsoft Power Platform Developer](guides/PL-400-microsoft-power-platform-developer.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/pl-400) | October 28 sources/objectives checked; human review pending; existing appointments through October 30 |
| PL-900 | [Microsoft Power Platform Fundamentals](guides/PL-900-microsoft-power-platform-fundamentals.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/pl-900) | October 28 sources/objectives checked; human review pending |
| SC-900 | [Microsoft Security, Compliance, and Identity Fundamentals](guides/SC-900-microsoft-security-compliance-identity-fundamentals.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-900) | October 28 detailed refresh; documented source conflicts remain; human review pending |
| SC-100 | [Microsoft Cybersecurity Architect](guides/SC-100-microsoft-cybersecurity-architect.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-100) | October 28 detailed refresh; documented source conflicts remain; human review pending |
| SC-200 | [Microsoft Security Operations Analyst](guides/SC-200-microsoft-security-operations-analyst.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-200) | October 28 detailed refresh; documented source conflicts remain; human review pending |
| SC-300 | [Microsoft Identity and Access Administrator](guides/SC-300-microsoft-identity-access-administrator.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-300) | October 28 detailed refresh; documented source conflicts remain; human review pending |
| SC-401 | [Administering Information Security in Microsoft 365](guides/SC-401-administering-information-security-microsoft-365.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-401) | October 28 sources/objectives checked; human review pending |
| SC-500 | [Microsoft Cloud and AI Security Engineer](guides/SC-500-microsoft-cloud-ai-security-engineer.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-500) | October 28 detailed refresh; documented source conflicts remain; human review pending |
| MS-102 | [Microsoft 365 Administrator](guides/MS-102-microsoft-365-administrator.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ms-102) | October 28 detailed refresh; documented source conflicts remain; human review pending; retires November 30 |
| MD-102 | [Managing and Securing Microsoft 365 Endpoints by Using Intune](guides/MD-102-managing-securing-microsoft-365-endpoints-intune.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/md-102) | October 28 detailed refresh; documented source conflicts remain; human review pending |
| MS-700 | [Managing Microsoft Teams](guides/MS-700-managing-microsoft-teams.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ms-700) | October 28 detailed refresh; documented source conflicts remain; human review pending |
| MS-721 | [Collaboration Communications Systems Engineer](guides/MS-721-collaboration-communications-systems-engineer.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ms-721) | October 28 sources/objectives checked; human review pending |
| AB-650 | [Microsoft 365 and AI Services Administrator Associate](guides/AB-650-ai-services-administrator-associate.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-650) | October 28 detailed refresh; documented source conflicts remain; human review pending |
| AB-900 | [Microsoft 365 Copilot and Agent Administration Fundamentals](guides/AB-900-microsoft-365-copilot-agent-administration-fundamentals.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-900) | October 14 objectives and sources checked; human/product execution pending |
| AI-901 | [Microsoft Azure AI Fundamentals](guides/AI-901-microsoft-azure-ai-fundamentals.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-901) | October 28 sources/objectives checked; human review pending |

These are substantial AI-assisted guides, not finished certification products. Source/objective checks are dated evidence; guides affected by the October refresh are explicitly marked for reconciliation. Practitioner and community review remain open. AI-900 is not included because Microsoft retired it on June 30, 2026; AI-901 is its active successor.

The [October 28 Microsoft refresh](docs/research/2026-10-28-microsoft-refresh.md) records the 55-guide monitoring scope, applied lifecycle/source repairs and remaining objective reconciliations. Monitoring and targeted repairs do not renew complete deep reviews.

## Microsoft Office Specialist expansion

| Exam | Guide | Canonical blueprint | Review state |
|---|---|---|---|
| MO-110 | [Word Associate (Microsoft 365 Apps)](guides/MO-110-microsoft-word-microsoft-365-apps.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/mos-word-associate-m365-apps/) | October 28 sources/objectives checked; human review pending |
| MO-210 | [Excel Associate (Microsoft 365 Apps)](guides/MO-210-microsoft-excel-microsoft-365-apps.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/mos-excel-associate-m365-apps/) | October 28 sources/objectives checked; human review pending |
| MO-310 | [PowerPoint Associate (Microsoft 365 Apps)](guides/MO-310-microsoft-powerpoint-microsoft-365-apps.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/mos-powerpoint-associate-m365-apps/) | October 28 sources/objectives checked; human review pending |
| MO-111 | [Word Expert (Microsoft 365 Apps)](guides/MO-111-microsoft-word-expert-microsoft-365-apps.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/mos-word-expert-m365-apps/) | October 28 detailed refresh; documented source gaps remain; human review pending |
| MO-211 | [Excel Expert (Microsoft 365 Apps)](guides/MO-211-microsoft-excel-expert.md) | [Microsoft Learn](https://learn.microsoft.com/en-us/credentials/certifications/mos-excel-expert-m365-apps/) | October 28 sources/objectives checked; human review pending |

These five Microsoft 365 Apps Word, Excel and PowerPoint guides completed detailed reviews on September 28, 2026. Each maps its official PDF tasks to instruction, worked examples, proposed desktop labs and answered checks. Office application execution and independent human review remain pending. Older Office versions and job-specific credentials are separate inventory decisions. See the [Microsoft review tracker](docs/MICROSOFT-REVIEW-STATUS.md) for all 55 guides and unresolved source blockers.

## IBM certification expansion

| Exam | Guide | Canonical blueprint | Review state |
|---|---|---|---|
| C1000-206 | [Artificial Intelligence Fundamentals v1 Associate](guides/C1000-206-ibm-artificial-intelligence-associate.md) | [IBM Training](https://www.ibm.com/training/credentials/getExam/C1000-206) | Sources/objectives checked; human review pending |
| C1000-185 | [watsonx Generative AI Engineer Associate](guides/C1000-185-ibm-watsonx-generative-ai-engineer.md) | [IBM Training](https://www.ibm.com/training/credentials/getExam/C1000-185) | Sources/objectives checked; human review pending |
| C1000-175 | [QRadar SIEM V7.5 Associate](guides/C1000-175-ibm-security-qradar-siem-associate.md) | [IBM Training](https://www.ibm.com/training/credentials/getExam/C1000-175) | Sources/objectives checked; human review pending |
| C1000-156 | [QRadar SIEM V7.5 Administrator](guides/C1000-156-ibm-security-qradar-siem-administrator.md) | [IBM Training](https://www.ibm.com/training/credentials/getExam/C1000-156) | Sources/objectives checked; human review pending |
| C1000-197 | [Guardium Data Protection v12.x Administrator](guides/C1000-197-ibm-guardium-data-protection-administrator.md) | [IBM Training](https://www.ibm.com/training/credentials/getExam/C1000-197) | Sources/objectives checked; human review pending |
| C1000-184 | [Db2 13 for z/OS Database Administrator Associate](guides/C1000-184-ibm-db2-13-zos-database-administrator.md) | [IBM Training](https://www.ibm.com/training/credentials/getExam/C1000-184) | Sources/objectives checked; human review pending |
| C3000-006 | [IBM Bob v2 Developer Associate](guides/C3000-006-ibm-bob-v2-developer-associate.md) | [IBM Training](https://www.ibm.com/training/credentials/getExam/C3000-006) | Sources/objectives checked; marketplace workflow unverified; product labs and human review pending |

IBM's public machine-readable exam records provide the status, assessment contract, weighted domains, and subobjectives used by this seven-guide selection. The first six guides cover enterprise AI, security, and data. IBM Bob v2 was added on October 28, 2026 with all 52 objectives mapped, official preparation links, product documentation, and eight proposed labs. Its general marketplace workflow remains unverified, as explicitly noted in IBM's own preparation PDF. See the [Bob intake and evidence record](docs/research/2026-10-28-ibm-bob-certification-intake.md). IBM's broader product catalog and composite PLUS credentials remain future work.

## Oracle certification expansion

| Exam | Guide | Canonical blueprint | Review state |
|---|---|---|---|
| 1Z0-830 | [Oracle Certified Professional: Java SE 21 Developer](guides/1Z0-830-oracle-java-se-21-developer-professional.md) | [Oracle University](https://learn.oracle.com/ols/learning-path/become-a-java-se-21-developer/117252/138845) | Sources/objectives checked; human review pending |
| 1Z0-1085-26 | [OCI Foundations Associate](guides/1Z0-1085-26-oracle-cloud-infrastructure-foundations-associate.md) | [Oracle MyLearn](https://mylearn.oracle.com/ou/learning-path/-become-an-oci-foundations-associate-2026/163541) | Sources/objectives checked; human review pending |
| 1Z0-1072-26 | [OCI Architect Associate](guides/1Z0-1072-26-oracle-cloud-infrastructure-architect-associate.md) | [Oracle MyLearn](https://mylearn.oracle.com/ou/learning-path/become-an-oci-architect-associate-2026/162234) | Sources/objectives checked; human review pending |
| 1Z0-997-26 | [OCI Architect Professional](guides/1Z0-997-26-oracle-cloud-infrastructure-architect-professional.md) | [Oracle MyLearn](https://mylearn.oracle.com/ou/learning-path/become-an-oci-architect-professional-2026/163270) | Sources/objectives checked; human review pending |
| 1Z0-1084-26 | [OCI Developer Professional](guides/1Z0-1084-26-oracle-cloud-infrastructure-developer-professional.md) | [Oracle MyLearn](https://mylearn.oracle.com/ou/learning-path/become-an-oci-developer-professional-2026/162926) | Sources/objectives checked; human review pending |
| 1Z0-1109-26 | [OCI DevOps Professional](guides/1Z0-1109-26-oracle-cloud-infrastructure-devops-professional.md) | [Oracle MyLearn](https://mylearn.oracle.com/ou/learning-path/become-an-oci-devops-professional-2026/162852) | Sources/objectives checked; human review pending |
| 1Z0-1124-26 | [OCI Networking Professional](guides/1Z0-1124-26-oracle-cloud-infrastructure-networking-professional.md) | [Oracle MyLearn](https://mylearn.oracle.com/ou/learning-path/become-an-oracle-cloud-infrastructure-networking-professional-2026/163340) | Sources/objectives checked; human review pending; path contains a stale 2025 sentence |
| 1Z0-1067-26 | [OCI Cloud Operations Professional](guides/1Z0-1067-26-oracle-cloud-infrastructure-cloud-operations-professional.md) | [Oracle MyLearn](https://mylearn.oracle.com/ou/learning-path/become-an-oci-cloud-operations-professional-2026/163390) | Sources/objectives checked; human review pending |
| 1Z0-1104-26 | [OCI Security Professional](guides/1Z0-1104-26-oracle-cloud-infrastructure-security-professional.md) | [Oracle MyLearn](https://mylearn.oracle.com/ou/learning-path/become-a-cloud-security-professional-2026/163254) | Sources/objectives checked; human review pending |
| 1Z0-1111-26 | [OCI Observability Professional](guides/1Z0-1111-26-oracle-cloud-infrastructure-observability-professional.md) | [Oracle MyLearn](https://mylearn.oracle.com/ou/learning-path/become-an-oracle-cloud-infrastructure-observability-professional-2026/162237) | Sources/objectives checked; human review pending |
| 1Z0-171 | [Oracle AI Database SQL Associate](guides/1Z0-171-oracle-ai-database-sql-associate.md) | [Oracle MyLearn](https://mylearn.oracle.com/ou/learning-path/earn-the-oracle-ai-database-sql-associate-credential/140075) | Sources/objectives checked; human review pending |
| 1Z0-182 | [Oracle AI Database Administration Associate](guides/1Z0-182-oracle-ai-database-administration-associate.md) | [Oracle MyLearn](https://mylearn.oracle.com/ou/learning-path/earn-the-oracle-ai-database-administration-associate-credential/140076) | Sources/objectives checked; human review pending |

The twelve-guide Oracle set now includes Java SE 21, the six-guide OCI/Database core, and a five-guide advanced OCI wave spanning professional architecture, development, DevOps, networking, and observability. The live MyLearn paths expose the exact exam identity, duration, and public capability groups; the guides deliberately do not invent unpublished weights, question counts, or passing scores. Superseded 2025 OCI paths carrying September 30, 2026 archival notices were excluded. The current Networking path's isolated 2025 sentence remains a visible provider inconsistency. Oracle's remaining database, AI, multicloud, MySQL, applications, hardware, and older Java catalogs remain future breadth.

## HashiCorp certification pilot

| Exam | Guide | Canonical blueprint | Review state |
|---|---|---|---|
| Terraform Associate (004) | [HashiCorp Certified: Terraform Associate (004)](guides/TERRAFORM-ASSOCIATE-004-hashicorp-terraform-associate.md) | [HashiCorp Developer](https://developer.hashicorp.com/certifications/infrastructure-automation) | Sources/objectives checked; human review pending |
| Terraform Advanced | [Terraform Authoring and Operations Advanced](guides/TERRAFORM-AUTHORING-OPERATIONS-PROFESSIONAL-hashicorp-terraform-professional.md) | [HashiCorp Developer](https://developer.hashicorp.com/terraform/tutorials/pro-cert/adv-review) | Sources/objectives checked; human review pending |
| Vault Associate (003) | [HashiCorp Certified: Vault Associate (003)](guides/VAULT-ASSOCIATE-003-hashicorp-vault-associate.md) | [HashiCorp Developer](https://developer.hashicorp.com/vault/tutorials/associate-cert-003/associate-review-003) | Sources/objectives checked; human review pending |
| Vault Operations Professional | [HashiCorp Certified: Vault Operations Professional](guides/VAULT-OPERATIONS-PROFESSIONAL-hashicorp-vault-operations-professional.md) | [HashiCorp Developer](https://developer.hashicorp.com/vault/tutorials/ops-pro-cert/ops-pro-review) | Sources/objectives checked; human review pending |

Terraform Associate proves the vendor-neutral catalog, website, objective monitor, unweighted-domain presentation, and sources-and-objectives gate against a blueprint platform other than Microsoft Learn. The guide targets Terraform 1.12 and includes the official 004 additions: lifecycle/dependency decisions, custom conditions, ephemeral and write-only data handling, and expanded HCP Terraform coverage. The three additional guides extend the model to a performance-based Terraform credential, a versioned Vault associate blueprint, and an Enterprise-aware Vault operations lab exam. All four now have dated validation records; complete independent human review remains pending.

## Databricks certification expansion

| Exam | Guide | Canonical blueprint | Review state |
|---|---|---|---|
| Associate Developer for Apache Spark | [Databricks Certified Associate Developer for Apache Spark](guides/DATABRICKS-ASSOCIATE-DEVELOPER-APACHE-SPARK-databricks-associate-developer-apache-spark.md) | [Databricks](https://www.databricks.com/learn/certification/apache-spark-developer-associate) | Sources/objectives checked; human review pending |
| Data Analyst Associate | [Databricks Certified Data Analyst Associate](guides/DATABRICKS-DATA-ANALYST-ASSOCIATE-databricks-data-analyst-associate.md) | [Databricks](https://www.databricks.com/learn/certification/data-analyst-associate) | Sources/objectives checked; human review pending |
| Data Engineer Associate | [Databricks Certified Data Engineer Associate](guides/DATABRICKS-DATA-ENGINEER-ASSOCIATE-databricks-data-engineer-associate.md) | [Databricks](https://www.databricks.com/learn/certification/data-engineer-associate) | Sources/objectives checked; human review pending |
| Data Engineer Professional | [Databricks Certified Data Engineer Professional](guides/DATABRICKS-DATA-ENGINEER-PROFESSIONAL-databricks-data-engineer-professional.md) | [Databricks](https://www.databricks.com/learn/certification/data-engineer-professional) | Sources/objectives checked; human review pending |
| Generative AI Engineer Associate | [Databricks Certified Generative AI Engineer Associate](guides/DATABRICKS-GENERATIVE-AI-ENGINEER-ASSOCIATE-databricks-generative-ai-engineer-associate.md) | [Databricks](https://www.databricks.com/learn/certification/genai-engineer-associate) | Sources/objectives checked; human review pending |
| Machine Learning Associate | [Databricks Certified Machine Learning Associate](guides/DATABRICKS-MACHINE-LEARNING-ASSOCIATE-databricks-machine-learning-associate.md) | [Databricks](https://www.databricks.com/learn/certification/machine-learning-associate) | Sources/objectives checked; human review pending |
| Machine Learning Professional | [Databricks Certified Machine Learning Professional](guides/DATABRICKS-MACHINE-LEARNING-PROFESSIONAL-databricks-machine-learning-professional.md) | [Databricks](https://www.databricks.com/learn/certification/machine-learning-professional) | Sources/objectives checked; human review pending |

The uppercase Databricks identifiers are stable library/query identifiers, not claimed vendor-issued short exam codes. All seven current Databricks certifications are published. The set exercises alternate weighted headings, associate and professional depth, dated ML blueprints requiring current-name translation, a fast-moving agent/MCP/application blueprint, and the current Spark replacement scope. Each guide retains the linked detailed PDF as a dated baseline.

## AWS certification expansion

| Level | Guide | Official blueprint | Review state |
|---|---|---|---|
| Foundational | [AWS Certified AI Practitioner](guides/AIF-C01-aws-certified-ai-practitioner.md) | [AWS AIF-C01](https://docs.aws.amazon.com/aws-certification/latest/ai-practitioner-01/ai-practitioner-01.html) | Sources/objectives checked; human review pending |
| Foundational | [AWS Certified Cloud Practitioner](guides/CLF-C02-aws-certified-cloud-practitioner.md) | [AWS CLF-C02](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.html) | Sources/objectives checked; human review pending |
| Intermediate / business | [AWS Certified AI Business Strategist](guides/AIB-C01-aws-certified-ai-business-strategist.md) | [AWS AIB-C01 beta](https://docs.aws.amazon.com/aws-certification/latest/ai-business-strategist-01/ai-business-strategist-01.html) | Sources/objectives checked; beta and human review pending |
| Associate | [AWS Certified CloudOps Engineer - Associate](guides/SOA-C03-aws-certified-cloudops-engineer-associate.md) | [AWS SOA-C03](https://docs.aws.amazon.com/aws-certification/latest/sysops-administrator-associate-03/sysops-administrator-associate-03.html) | Sources/objectives checked; human review pending |
| Associate | [AWS Certified Data Engineer - Associate](guides/DEA-C01-aws-certified-data-engineer-associate.md) | [AWS DEA-C01](https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01.html) | Sources/objectives checked; human review pending; December 2025 v1.1 baseline |
| Associate | [AWS Certified Developer - Associate](guides/DVA-C02-aws-certified-developer-associate.md) | [AWS DVA-C02](https://docs.aws.amazon.com/aws-certification/latest/developer-associate-02/developer-associate-02.html) | Sources/objectives checked; human review pending; scored domains separated from emerging pretest topics |
| Associate | [AWS Certified Machine Learning Engineer - Associate](guides/MLA-C01-aws-certified-machine-learning-engineer-associate.md) | [AWS MLA-C01](https://d1.awsstatic.com/training-and-certification/docs-machine-learning-engineer-associate/AWS-Certified-Machine-Learning-Engineer-Associate_Exam-Guide.pdf) | Historical English PDF. Confirm language and availability with AWS. Prefer MLA-C02 for new study. |
| Associate | [AWS Certified Machine Learning Engineer - Associate (beta)](guides/MLA-C02-aws-certified-machine-learning-engineer-associate.md) | [AWS MLA-C02](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.html) | Sources/objectives checked; beta and human review pending; scheduled as ME1-C02 beginning September 29 |
| Associate | [AWS Certified Solutions Architect - Associate](guides/SAA-C03-aws-certified-solutions-architect-associate.md) | [AWS SAA-C03](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.html) | Sources/objectives checked; human review pending |
| Professional | [AWS Certified DevOps Engineer - Professional](guides/DOP-C02-aws-certified-devops-engineer-professional.md) | [AWS DOP-C02](https://docs.aws.amazon.com/aws-certification/latest/devops-engineer-professional-02/devops-engineer-professional-02.html) | Sources/objectives checked; human review pending |
| Professional | [AWS Certified Generative AI Developer - Professional](guides/AIP-C01-aws-certified-generative-ai-developer-professional.md) | [AWS AIP-C01](https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01.html) | Sources/objectives checked; human review pending; current standard scope after the earlier beta |
| Professional | [AWS Certified Solutions Architect - Professional](guides/SAP-C02-aws-certified-solutions-architect-professional.md) | [AWS SAP-C02](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-02/solutions-architect-professional-02.html) | Sources/objectives checked; human review pending; emerging AI topics separated as unscored pretest scope |
| Specialty | [AWS Certified Advanced Networking - Specialty](guides/ANS-C01-aws-certified-advanced-networking-specialty.md) | [AWS ANS-C01](https://docs.aws.amazon.com/aws-certification/latest/advanced-networking-specialty-01/advanced-networking-specialty-01.html) | Sources/objectives checked; human review pending; retires December 31, 2026 with no replacement announced |
| Specialty | [AWS Certified Security - Specialty](guides/SCS-C03-aws-certified-security-specialty.md) | [AWS SCS-C03](https://docs.aws.amazon.com/aws-certification/latest/security-specialty-03/security-specialty-03.html) | Sources/objectives checked; human review pending; current C03 baseline with explicit C02 transition checklist |

CLF-C02 establishes the AWS provider pattern: current weighted objectives, service-category decisions, shared-responsibility boundaries, scenario reasoning, safe labs, original knowledge checks, and learning choices with time estimates. AIF-C01 adds the March 26, 2026 agentic-AI and MCP revision boundary. AIB-C01 captures the initial September 1 business-strategy beta blueprint and makes its September 29 delivery transition and immature training catalog visible. SOA-C03 adds an operations-first pattern spanning diagnosis, safe remediation, recovery, automation, access, and network-path evidence while preserving its substantial SOA-C02 transition boundary. DEA-C01 adds data-contract, replay, store/model, quality, operational, and governance depth against the December 2025 version 1.1 scope. DVA-C02 adds code-to-runtime-to-release reasoning and clearly separates its four scored domains from AWS's current unscored emerging-topic list. MLA-C01 covers the traditional-ML/MLOps lifecycle for candidates finishing the retiring version; MLA-C02 expands it into foundation models, RAG, GenAI evaluation, agents and LLMOps with an explicit launch-day catalog boundary. SAA-C03 adds end-to-end architecture tradeoff reasoning across security, resilience, performance, and cost. DOP-C02 adds build-once promotion, multi-account desired state, evidence-driven reliability/response, and continuous compliance. AIP-C01 adds production GenAI reasoning across governed data and retrieval, models/prompts, agents/tools, safety, operations and evaluation while making its post-beta AgentCore-era refresh explicit. SAP-C02 raises the architecture lens to enterprise multi-account, hybrid/global, migration, modernization and continuous-improvement decisions, with scored and emerging-pretest scope kept distinct. ANS-C01 adds packet-path depth across BGP/hybrid routing, DNS, global ingress, service insertion, observability and network security while preserving its December retirement warning. SCS-C03 completes the dated AWS set with evidence-driven detection and response, identity/KMS policy reasoning, infrastructure/data controls, governance, and a precise C02-to-C03 gap boundary.

## Red Hat certification expansion

| Level | Guide | Official objectives | Review state |
|---|---|---|---|
| Foundational administrator | [Red Hat Certified System Administrator](guides/EX200-red-hat-certified-system-administrator.md) | [Red Hat EX200](https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam) | Sources/objectives checked; human review pending; current RHEL 10 performance baseline |
| Intermediate platform administrator | [Red Hat Certified System Administrator in OpenShift](guides/EX280-red-hat-certified-system-administrator-openshift.md) | [Red Hat EX280](https://www.redhat.com/en/services/training/red-hat-certified-openshift-administrator-exam) | Sources/objectives checked; human review pending; public page currently mixes 4.22 and 4.18, so assigned version is binding |
| Intermediate automation | [Red Hat Certified Advanced System Administrator in Ansible](guides/EX294-red-hat-certified-advanced-system-administrator-ansible.md) | [Red Hat EX294](https://www.redhat.com/en/services/training/ex294-red-hat-certified-engineer-rhce-exam-red-hat-enterprise-linux) | Sources/objectives checked; human review pending; verify purchasable product version against current AU294 baseline |
| Expert AI developer | [Red Hat Certified Developer in AI](guides/EX267-red-hat-certified-developer-in-ai.md) | [Red Hat EX267](https://www.redhat.com/en/services/training/ex267-red-hat-certified-developer-in-ai) | Sources/objectives checked; human review pending; OpenShift AI 3.3 on OpenShift 4.20 performance baseline |
| Expert cloud-native developer | [Red Hat Certified Specialist in Cloud-native Development](guides/EX378-red-hat-certified-specialist-cloud-native-development.md) | [Red Hat EX378](https://www.redhat.com/en/services/training/ex378-red-hat-certified-specialist-in-cloud-native-developer-exam) | Sources/objectives checked; human review pending; Red Hat Build of Quarkus 3.8 coding baseline |

EX200 establishes the Red Hat provider pattern: unweighted public task groups, performance evidence rather than question recall, safe break/fix labs, local-documentation fluency, and a mandatory runtime → persistent configuration → reboot → revalidation loop. EX280 applies the same evidence discipline to OpenShift reconciliation, declarative workloads, multi-tenancy, networking, Operators and application security while preserving its mixed-version warning. EX294 extends the pattern to reproducible fresh-host automation. EX267 follows one governed OpenShift AI 3.3 lifecycle from workbench and data through pipelines, registry, serving, evaluation, monitoring and bounded AI applications. EX378 applies the pattern to one coherent Quarkus 3.8 microservice spanning persistence, security, resilience, messaging, contracts and observability.

## CompTIA certification expansion

| Level | Guide | Official objectives | Review state |
|---|---|---|---|
| Beginner IT support, Core 1 | [CompTIA A+ Core 1](guides/220-1201-comptia-a-plus-core-1.md) | [CompTIA A+ Core 1 V15](https://www.comptia.org/en-us/certifications/a/core-1-v15/) | Sources/objectives checked; human review pending; same-version rule and estimated-2028 lifecycle watch |
| Beginner IT support, Core 2 | [CompTIA A+ Core 2](guides/220-1202-comptia-a-plus-core-2.md) | [CompTIA A+ Core 2 V15](https://www.comptia.org/en-us/certifications/a/core-2-v15/) | Sources/objectives checked; human review pending; same-version rule and estimated-2028 lifecycle watch |
| Beginner technology foundations | [CompTIA Tech+](guides/FC0-U71-comptia-tech-plus.md) | [CompTIA Tech+ V6](https://www.comptia.org/en-us/certifications/tech/) | Sources/objectives checked; human review pending; FC0-U71 with explicit no-expiration/FC0-U71-CE five-year distinction |
| Intermediate cloud operations | [CompTIA Cloud+](guides/CV0-004-comptia-cloud-plus.md) | [CompTIA Cloud+ V4](https://www.comptia.org/en-us/certifications/cloud/) | Sources/objectives checked; human review pending; estimated-2027 lifecycle watch with no exact retirement date |
| Intermediate networking | [CompTIA Network+](guides/N10-009-comptia-network-plus.md) | [CompTIA Network+ V9](https://www.comptia.org/en-us/certifications/network/) | Sources/objectives checked; human review pending; estimated-2027 lifecycle watch with no exact retirement date |
| Intermediate security | [CompTIA Security+](guides/SY0-701-comptia-security-plus.md) | [CompTIA Security+ V7](https://www.comptia.org/en-us/certifications/security/) | Sources/objectives checked; human review pending; urgent estimated-2026 lifecycle watch with no exact retirement date or confirmed replacement |
| Intermediate Linux administration | [CompTIA Linux+](guides/XK0-006-comptia-linux-plus.md) | [CompTIA Linux+ V8](https://www.comptia.org/en-us/certifications/linux/) | Sources/objectives checked; human review pending; estimated-2028 lifecycle watch |

FC0-U71 establishes the CompTIA pattern: preserve published domain weights and delivery details, connect broad vendor-neutral concepts through real devices and small scenarios, emphasize safe troubleshooting and hands-on evidence, use original checks rather than recalled items, and make edition/lifecycle boundaries visible. 220-1201 applies that pattern to safe hardware/mobile service, packet paths, SOHO networks, printers, virtualization, compatibility, and controlled fault isolation. 220-1202 completes A+ with multi-OS administration, layered endpoint security, evidence-preserving software repair, recovery, change, privacy, scripting, and professional remote support. CV0-004 maps requirements through provider-neutral architecture, IaC deployment, observable operations, layered security, DevOps delivery and evidence-led cloud troubleshooting. N10-009 follows the packet end to end through media, switching, routing, services, policy, monitoring and recovery, then diagnoses each boundary with correlated evidence. SY0-701 connects assets, threats, vulnerabilities and business impact to layered controls, trustworthy detection/response evidence, recovery and accountable governance. XK0-006 translates that discipline into cross-distribution Linux administration, automation, hardening and break/fix evidence that survives reboot or recreation.

## Linux Foundation and CNCF certification expansion

| Level | Guide | Official objectives | Review state |
|---|---|---|---|
| Beginner IT foundations | [Linux Foundation Certified IT Associate](guides/LFCA-linux-foundation-certified-it-associate.md) | [Linux Foundation LFCA](https://training.linuxfoundation.org/certification/certified-it-associate/) | Sources/objectives checked; human review pending; September 16, 2025 baseline and retired LFCA-JP boundary |
| Intermediate system administration | [Linux Foundation Certified System Administrator](guides/LFCS-linux-foundation-certified-system-administrator.md) | [Linux Foundation LFCS](https://training.linuxfoundation.org/certification/linux-foundation-certified-sysadmin-lfcs/) | Sources/objectives checked; human review pending; distribution-independent, two-hour performance exam |
| Intermediate Kubernetes administration | [Certified Kubernetes Administrator](guides/CKA-certified-kubernetes-administrator.md) | [Linux Foundation/CNCF CKA](https://training.linuxfoundation.org/certification/certified-kubernetes-administrator-cka/) | Sources/objectives checked; human review pending; Kubernetes v1.35, two-hour performance exam with quarterly version watch |
| Intermediate Kubernetes application development | [Certified Kubernetes Application Developer](guides/CKAD-certified-kubernetes-application-developer.md) | [Linux Foundation/CNCF CKAD](https://training.linuxfoundation.org/certification/certified-kubernetes-application-developer-ckad/) | Sources/objectives checked; human review pending; Kubernetes v1.35, two-hour performance exam with quarterly version watch |
| Expert Kubernetes security | [Certified Kubernetes Security Specialist](guides/CKS-certified-kubernetes-security-specialist.md) | [Linux Foundation/CNCF CKS](https://training.linuxfoundation.org/certification/certified-kubernetes-security-specialist/) | Sources/objectives checked; human review pending; v1.35 live-page weights, previously passed CKA prerequisite, and CNCF page/PDF discrepancy watch |

LFCA establishes the Linux Foundation provider pattern: preserve the public weighted domain map and exact assessment mode, make the effective objective date visible, connect concepts through safe labs and original checks, and distinguish a knowledge-based foundation exam from the performance-based administrator and Kubernetes exams that follow. LFCS applies that pattern to a distribution-independent, two-hour terminal exam with an inspect → change → verify → reboot/recreate discipline across operations, networking, storage, services and identity. CKA extends it to a version-pinned Kubernetes performance assessment, organizing administration around resource ownership, reconciliation, packet and storage paths, safe lifecycle work, and evidence-led troubleshooting. CKAD follows the same live-cluster standard from an application developer's perspective: image and workload contracts, release composition, probes/debugging, least privilege, and complete Service-to-Ingress behavior. CKS completes the first-wave family with defensive depth from verified cluster setup and host policy through microservice isolation, artifact chain of custody, runtime detection, investigation and recovery.

## Source and review principles

1. The official vendor blueprint defines exam scope.
2. Official product documentation is preferred for technical behavior.
3. Material factual claims should be traceable to a registered or directly linked source.
4. AI-generated interpretation must remain distinguishable from source fact.
5. Pricing, UI, models, limits, availability, preview behavior, retention, and similar volatile details are **VERIFY CURRENT** topics.
6. Third-party training may be cataloged and evaluated, but not copied.
7. Blueprint changes create review work; automation does not silently rewrite study advice.

The full source hierarchy and citation expectations are in [Source and citation quality](docs/SOURCE-QUALITY.md).

## Review states

| State | Meaning |
|---|---|
| AI-generated draft | Generated or assembled with AI assistance from public sources; full review is incomplete |
| Sources + objectives checked — human review pending | The dated objective, citation, volatility, link, and integrity gate passed; this is not an independent human endorsement |
| Community reviewed | A contributor has reviewed the complete guide |
| Review required | A canonical source changed after the last review |
| Retired | The vendor retired or replaced the credential |

Independent AI audits are tracked separately from these publication states. A fresh-context agent scrutinizes complete guides in bounded, read-only batches, records per-check evidence and actionable findings against an exact blueprint hash, and cannot confer community-reviewed status. See [Independent AI guide audits](docs/AI-AUDIT.md).

## Automated blueprint monitoring

The scheduled objective monitor:

1. Downloads each configured official objective page.
2. Selects the provider's registered objective adapter and extracts a normalized objective section.
3. Records the published baseline labels and explicit future-update or retirement announcements.
4. Compares both records with the reviewed snapshots in `data/objective-snapshots`.
5. Saves a report and candidate diff, and opens a review issue when it detects differences.
6. Reports unchecked sources separately. The monitor does not edit guides, accept snapshots, or open or merge pull requests.

See [Automation and maintenance](docs/AUTOMATION.md).

## Repository layout

```text
.
├── .github/workflows/          # Validation and objective monitoring
├── CERTIFICATIONS.txt          # Generated query seeds for enrichment scripts
├── adapters/                   # Vendor-specific discovery-adapter design
├── config/certification-seeds.json # Broader source-backed research inventory
├── config/exams.json           # Published-guide exam registry
├── data/                       # Source/vendor registries and objective snapshots
├── docs/                       # Project, policy, source, and operating guidance
├── generator/                  # Generation design and future implementation
├── guides/                     # Public certification study guides
├── schemas/                    # Vendor-neutral catalog schemas
├── scripts/                    # Monitoring and repository validation
├── templates/                  # New-guide templates
└── tests/                      # Monitor and validation tests
```

## Local validation

Repository checks use the Python standard library:

```bash
python -m unittest discover -s tests -v
python scripts/validate_repository.py
```

`config/certification-seeds.json` is the canonical research inventory.
`config/exams.json` is deliberately narrower: an entry there means the library
has a complete published guide and its review metadata. See [Certification
inventory](docs/CERTIFICATION-INVENTORY.md) for the scope rules and vendor
catalog sources.

`CERTIFICATIONS.txt` is generated from the research inventory as a minimal
tab-separated input for downstream Python enrichment scripts. Its columns are
`vendor_id`, `exam_code`, `title`, and `aliases`. The first three keep their
original order; `aliases` contains a JSON list of alternate names, or `[]`.
Update consumers that unpack exactly three columns. The script can use
the canonical JSON when it also needs official URLs, lifecycle state, catalog
source, or verification date. Read the text export with Python's standard `csv`
module:

```python
import csv
import json

with open("CERTIFICATIONS.txt", encoding="utf-8", newline="") as source:
    for certification in csv.DictReader(source, delimiter="\t"):
        identity = (certification["vendor_id"], certification["exam_code"])
        names = [certification["title"],
                 *json.loads(certification.get("aliases") or "[]")]
        for name in dict.fromkeys(names):
            query = " ".join((*identity, name))
            # Query the LMS with each name; reconcile matches under identity.
            # Record course versions: an old name can match outdated content.
```

After changing `config/certification-seeds.json`, regenerate the input with:

```bash
python scripts/generate_certification_list.py
```

Repository validation fails when the generated input is missing or stale. Do not
add enrichment results to this file; store them in the downstream system or a
separate generated artifact.

See [Certification lifecycle and name history](docs/CERTIFICATION-LIFECYCLE.md)
for recorded updates, announced next updates, retirements, replacements and
initial release dates where confirmed. Unknown or conflicting information stays
visible for the next review pass.

As verified on August 31, 2026, the inventory includes all 24 certifications in
Microsoft Learn's official Azure product facet plus AZ-802 and SC-100, which the
facet misses. That is 27 exam rows for 26 Azure-scope credentials because Windows
Server Hybrid Administrator requires AZ-800 and AZ-801. The inventory also
includes all four certifications in HashiCorp's current catalog. AI-500 remains beta; AZ-802 is active as checked September 27, 2026. Existing published AB-100 and PL-900 guides remain
in the seed file even though those certifications are outside the Azure facet.

## Website preview

The searchable website is generated from the exam and collection catalogs plus an explicit publication allowlist. The homepage supports browsing by provider or by overlapping editorial focus area. Every guide listing groups certifications into beginner/foundational, intermediate/associate/specialty, and expert/professional levels, then sorts naturally by exam code. These levels are editorial wayfinding aids rather than vendor-issued designations. The canonical guides remain in `guides/`; `.site-build/` and `site/` are disposable generated output.

```bash
python -m pip install -r requirements-site.txt
python scripts/prepare_site.py
python -m mkdocs serve --config-file .site-build/mkdocs.yml
```

For a production-equivalent check:

```bash
python scripts/prepare_site.py
python -m mkdocs build --strict --config-file .site-build/mkdocs.yml
python scripts/validate_site.py
```

Successful pushes to `main` deploy the validated site to [GitHub Pages](https://cterpening.github.io/certification-study-library/) through the dedicated Pages workflow. See [Publishing](docs/PUBLISHING.md) for the build, deployment, and repository-setting details.

## Suggesting a learning source

Add an unevaluated course, repository, playlist, book, or documentation page to `data/source-candidates.json`. The candidate inbox requires only the exact URL, a short reason, and any likely exam mappings. Accepted resources are promoted to the evaluated master catalog in `data/sources.json`; they do not become trusted merely by being submitted.

See [Adding a source for review](docs/SOURCE-INTAKE.md) for the entry format and review lifecycle.

Approved sources are checked weekly for reachability, redirects, page-title and canonical-URL changes, duration signals, and stale review dates. Findings create review work; the automation never silently rewrites guides or source metadata.

An independent [official-source freshness workflow](docs/SOURCE-FRESHNESS.md)
handles the complementary problem: discovering new first-party documentation,
release notes, lifecycle notices, and credential pages that are not in the catalog
yet. Its evidence is review-gated through the candidate inbox.

## Public and work repositories

This public repository is intended to remain the authoritative public-source-safe project. Publicly accessible material is not necessarily in the legal public domain, so the library cites and links to external sources rather than republishing them. A work environment can synchronize the repository and combine it with a separate private overlay. Internal links, licensed training, employer guidance, and proprietary examples must never be merged into this public history.

See [Updating the work mirror](docs/WORK-MIRROR.md) for the separation model.

## Project documentation

- [About this project](docs/ABOUT.md)
- [Changelog](CHANGELOG.md)
- [Project brief](docs/PROJECT-BRIEF.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Content and exam-integrity policy](docs/CONTENT-POLICY.md)
- [Source and citation quality](docs/SOURCE-QUALITY.md)
- [Source-validation records](docs/SOURCE-VALIDATION.md)
- [Independent AI guide audits](docs/AI-AUDIT.md)
- [Official-source freshness scans](docs/SOURCE-FRESHNESS.md)
- [Adding a source for review](docs/SOURCE-INTAKE.md)
- [Guide depth and related-item standard](docs/GUIDE-QUALITY-STANDARD.md)
- [Places to learn](docs/LEARNING-RESOURCES.md)
- [Roadmap](docs/ROADMAP.md)
- [Guide backlog](docs/BACKLOG.md)
- [Automation and maintenance](docs/AUTOMATION.md)
- [Accessibility statement and test evidence](docs/ACCESSIBILITY.md)
- [Publishing](docs/PUBLISHING.md)
- [Updating the work mirror](docs/WORK-MIRROR.md)
- [Third-party notices](THIRD-PARTY-NOTICES.md)

## License

Original repository content is provided under the [Creative Commons Attribution 4.0 International License](LICENSE). Vendor names, product names, trademarks, and linked external material remain the property of their respective owners.
