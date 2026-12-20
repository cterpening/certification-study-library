# AB-900 — Microsoft 365 Copilot and Agent Administration Fundamentals: visual study pack

> **Independent AI-assisted resource — AI-GENERATED DRAFT; HUMAN REVIEW PENDING. Structural checks do not establish factual accuracy or renew source review. The official exam blueprint is authoritative.**

[Official exam blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-900)

[Full library guide](https://github.com/cterpening/certification-study-library/blob/main/guides/AB-900-microsoft-365-copilot-agent-administration-fundamentals.md) (current repository version; this package's exact source hash is recorded in manifest.json).

**Accepted objective baseline:** Skills measured as of October 14, 2026

**Blueprint last checked in the catalog:** 2026-10-28. This build performs no live source refresh.

**Scope:** This audio study guide follows the three AB-900 domains in order. It teaches representative decisions about Microsoft 365 services, data protection and administering Copilot and agents. The written guide has additional objectives, settings and practice tasks.

**VERIFY CURRENT:** Recheck volatile product details and unresolved limitations in the source guide. A matching file hash does not establish current technical accuracy.

## Microsoft 365 services, identities and access

Follow an employee from a license assignment through sign-in to a project file. Locate the service, the permission and the record that explains a failure.

**Supporting sources:** [Microsoft 365 admin center - Overview - Microsoft 365 admin \| Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-365/admin/admin-overview/admin-center-overview), [Assign or unassign licenses for users in the Microsoft 365 admin center - Microsoft 365 admin \| Microsoft Learn](https://learn.microsoft.com/en-us/entra/fundamentals/license-users-groups), [Understanding permission levels in SharePoint - SharePoint in Microsoft 365 \| Microsoft Learn](https://learn.microsoft.com/en-us/sharepoint/understanding-permission-levels), [Troubleshoot sign-in problems with Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/troubleshoot-conditional-access), [Learn about the audit logs in Microsoft Entra ID - Microsoft Entra ID \| Microsoft Learn](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-audit-logs), [Apps & service principals in Microsoft Entra ID - Microsoft identity platform \| Microsoft Learn](https://learn.microsoft.com/en-us/entra/identity-platform/app-objects-and-service-principals), [What is Microsoft Defender XDR?](https://learn.microsoft.com/en-us/defender-xdr/microsoft-365-defender), [What is the Identity Secure Score?](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-identity-secure-score)

**Published objectives:**

- Identify the core objects of Microsoft 365 services
- Explain how license types assigned to users and groups affect access to Microsoft 365 features
- Understand the Microsoft 365 security principles
- Identify the core security features of Microsoft 365 services
- Identify the appropriate tools to troubleshoot common sign-in issues (multifactor authentication \[MFA\], conditional access, and risky sign-ins)
- Use the appropriate tools to review audit logs for user and admin activity
- Understand features and capabilities of Microsoft Defender XDR
- Interpret Identity Secure Score in Microsoft Entra ID

**Source-guide sections:** Tenant, subscriptions, users, and groups; Exchange Online, SharePoint, and Teams; Zero Trust and authorization; Sign-in troubleshooting; App registrations, Enterprise applications and consent; 3. Threat protection in Microsoft 365

![How an employee reaches a project file](visuals/microsoft-365-services-and-access.svg)

**Diagram in words:** Assigned license and service plan — User signs in to the eligible service → Microsoft Entra sign-in; Microsoft Entra sign-in — Workload checks effective file permission → SharePoint file

**Remember:**

- A license enables eligible service features. Workload permissions determine which resources the user can use.
- Exchange Online handles mail, Teams organizes conversations and SharePoint stores channel files. Check permissions on the actual file or site.
- Microsoft Entra sign-in logs show authentication and Conditional Access results. Directory audit logs show changes to objects and settings.
- Microsoft Defender XDR groups related threat detections into incidents so responders can investigate the affected identities, devices and messages.

**Try it:** An employee receives project email and signs in, but cannot read a file in a private channel. What would you inspect?

**Answer and reasoning:** Check membership of the private channel and effective access to its SharePoint site and file. Distribution group membership explains the mail. If the sign-in itself failed, inspect the matching Entra sign-in event first.

## Protecting the information Copilot can find

Trace a Copilot citation to the underlying SharePoint permissions, then choose Purview controls for protection, risky sharing, retention and investigation.

**Supporting sources:** [Microsoft Copilot data protection architecture](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-architecture-data-protection-auditing), [Microsoft Purview Data Explorer](https://learn.microsoft.com/en-us/purview/data-classification-data-explorer), [Learn about data loss prevention](https://learn.microsoft.com/en-us/purview/dlp-learn-about-dlp), [Get started with the DLP Alerts dashboard \| Microsoft Learn](https://learn.microsoft.com/en-us/purview/dlp-alerts-dashboard-get-started), [Learn about eDiscovery features and components \| Microsoft Learn](https://learn.microsoft.com/en-us/purview/edisc-features-components), [Learn about Microsoft Purview Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about), [SharePoint data access governance reports](https://learn.microsoft.com/en-us/sharepoint/data-access-governance-reports), [Microsoft Purview Compliance Manager](https://learn.microsoft.com/en-us/purview/compliance-manager), [Restrict SharePoint site access with groups](https://learn.microsoft.com/en-us/sharepoint/restricted-access-control)

**Published objectives:**

- Understand Microsoft Purview
- Identify the use cases for sensitivity labels in Microsoft Purview
- Understand retention
- Understand how Microsoft Graph influences Copilot responses
- Identify data protection and governance risks for Microsoft 365 and Copilot
- Identify and respond to alerts generated by Microsoft Purview DLP
- Identify and monitor oversharing in SharePoint in Microsoft 365
- Understand responsible AI principles

**Source-guide sections:** Discover and classify data; Data Loss Prevention; Triage a DLP alert; Retention, records, and investigations; Data Security Posture Management for AI; Grounding and data access; Responsible AI and security; Oversharing controls

![Investigating a surprising citation](visuals/protect-data-used-by-copilot.svg)

**Diagram in words:** Copilot cites a workbook — Trace the cited document → Source file, links and groups; Source file, links and groups — Correct grants with the owner → Retest intended audience

**Remember:**

- Grounding uses relevant content the signed-in person is permitted to access to support an answer. Review the actual citation and the source permissions.
- Sensitivity labels can apply protection such as encryption. Data loss prevention rules can respond to sensitive sharing. Retention governs the content lifecycle.
- Data Explorer gives a snapshot of classified or labeled items. Activity Explorer records supported events over time. A DLP alert needs investigation of the rule and its outcome.
- SharePoint data access governance reports can help find potential oversharing. Confirm the audience with the owner and test effective rights after a correction.

**Try it:** A Copilot answer cites a hiring spreadsheet for someone outside the hiring team. The document also has a retention requirement. Which controls would you inspect?

**Answer and reasoning:** Check effective access on the cited file, sharing links and group membership with the owner. Correct the broad grant and test a representative user's access. Review retention separately to ensure the spreadsheet remains preserved for the required period.

## Administering Copilot and agents

Compare a general Copilot task with a purpose-built agent, follow entitlement and metered charges, and take a private agent from a test to an owned, monitored service.

**Supporting sources:** [What is Microsoft Copilot?](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-overview), [Microsoft Copilot Researcher agent FAQ](https://learn.microsoft.com/en-us/microsoft-365/copilot/faq-researcher), [Set up Microsoft Copilot pay-as-you-go services](https://learn.microsoft.com/en-us/microsoft-365/copilot/pay-as-you-go/setup), [Microsoft 365 Copilot reports for IT admins](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-reports-for-admins), [Manage scheduled prompts for Microsoft Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/scheduled-prompts), [Build agents with Agent Builder in Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-build-agents), [Share and manage Agent Builder agents](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-share-manage-agents), [Manage agent requests in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-requests), [Agent overview in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-365-overview)

**Published objectives:**

- Understand features and capabilities of Copilot and agents
- Compare Copilot monthly license model to pay-as-you-go, including SharePoint
- Identify use cases for Researcher
- Identify use cases for Analyst
- Identify use cases for custom agents
- Perform basic administrative tasks for Copilot
- Manage prompts, including saving, sharing, scheduling, and deleting
- Perform basic administrative tasks for agents
- Understand approval process for agents

**Source-guide sections:** Licensing and consumption; Assign entitlement and verify the next gate; Copilot capabilities and feature control; Agent lifecycle; Agent tools and actions

![Taking an internal agent through its lifecycle](visuals/administer-copilot-and-agents.svg)

**Diagram in words:** Define purpose and owner — Choose knowledge and instructions → Test a private version; Test a private version — Bring test evidence → Review audience and permissions; Review audience and permissions — Release to the intended group → Monitor use and retire access

**Remember:**

- Use the product capability suited to the question. Researcher can investigate sources, Analyst can explore numerical data, and a custom agent can answer from approved team knowledge.
- User licensing and pay-as-you-go billing use different models. An optional budget on a Copilot pay-as-you-go billing policy sends notifications while usage may continue.
- Test a private agent with representative identities, review what it can read and do, and identify an owner before broad deployment.
- Separate the agent's audience from access to its source files and tools. During retirement, inspect each grant that was made separately.

**Try it:** A team plans to share a successful onboarding agent with more offices. Which checks belong before release and after retirement?

**Answer and reasoning:** Check the intended audience, approved sources, tool permissions, test results, cost and owner before release. After retirement verify the agent's availability and separately review source-file and tool permissions that former users might retain.

## Places to learn

The linked source guide and registered references are a curated starting point, not a complete list or a requirement to consume everything. This focused pack does not replace the complete guide or official objectives.
