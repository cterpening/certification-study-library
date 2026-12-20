# AB-900 audio study guide

> Independent AI-assisted resource — AI-GENERATED DRAFT; HUMAN REVIEW PENDING.

The [official blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-900) is authoritative.

Scope: This audio study guide follows the three AB-900 domains in order. It teaches representative decisions about Microsoft 365 services, data protection and administering Copilot and agents. The written guide has additional objectives, settings and practice tasks.

Baseline: Skills measured as of October 14, 2026. Recorded blueprint check: 2026-10-28.

This is a production script, not an assertion that audio has been generated or listened to.

[Companion study guide, practice questions and visual aids](<../../../study-packs/ab-900-audio-study-guide/study-guide.md>)

[Full source study guide](<../../../../guides/AB-900-microsoft-365-copilot-agent-administration-fundamentals.md>)

## Introduction

**Host:** Welcome to the AB-900 audio study guide. We'll work through selected objectives from the written guide. Both voices are synthetic. This independent, AI-assisted guide is awaiting human review.

## Microsoft 365 services, identities and access

**Host:** Chapter 1. Microsoft 365 services, identities and access. A new employee can read project email but can't open the project plan in Teams. We'll use that difference to follow her access all the way to the document. Start with the tenant, the organization's own Microsoft 365 environment. Microsoft Entra ID is its directory. Her user account identifies her there.

**Learner:** Where does her license come in? The organization has a subscription, and an administrator assigns her an eligible license directly or through a group. That turns on the service plans she needs. I can check that assignment and the organization's verified domains in the Microsoft 365 admin center. I still need to find who shared the plan with her.

**Host:** Start with where the work lives. Exchange Online handles her mailbox. A distribution group can deliver every project announcement to her inbox. A team organizes conversations into channels. The files in a standard channel live in a document library on the team's SharePoint site. A private channel has its own membership and its own site. Reading a message is a poor test of whether she can open its attachment or link.

**Learner:** So if she needs one document, I check her effective permission on that document. Site visitors normally have read access, members can edit, and owners have full control. Giving her owner rights to solve a reading problem would also let her change who else can get in. I'd ask the document owner which readers were intended.

**Host:** Before SharePoint can make that decision, she signs in. Authentication establishes who she is. Authorization determines what that identity can do. Single sign-on lets several services rely on a trusted sign-in. Conditional Access evaluates signals such as the device and sign-in risk and can require multifactor authentication. An authenticator on her phone might be how she supplies that extra proof. Entra keeps sign-in logs for attempts to access an application. Its directory audit logs record changes to objects such as groups and their members.

**Learner:** That's Zero Trust in practice. Verify each access request using the available evidence, grant the least privilege the work requires, and plan for a compromised account. Privileged Identity Management can let a support engineer activate an eligible administrator role for a limited time. Identity Secure Score shows how closely current settings follow Microsoft's recommendations. Use it to pick a useful change, then check who actually received that protection. For software, an app registration defines the application and an enterprise application represents it in a particular tenant. I'd check the permission granted to that instance before approving its use.

**Host:** Try choosing an investigation record. Yesterday the employee couldn't sign in at all. Today she signs in successfully, but a security group that gave her access has lost a member. Which Microsoft Entra log would you check for each event? Take a moment.

**Learner:** For yesterday, the sign-in log. I'd find her attempt by user, application and time, then inspect the authentication and Conditional Access results. For today's group change, the directory audit log can show who changed which group. If suspicious email and device alerts also appear, Microsoft Defender XDR groups related alerts into an incident. The letters stand for extended detection and response. Now we know how she reaches a file. Next we'll look at what happens when Copilot finds it for her.

## Protecting the information Copilot can find

**Host:** Chapter 2. Protecting the information Copilot can find. Microsoft Graph connects work information such as documents, messages and meetings with the people who can access it. When Microsoft 365 Copilot grounds an answer in work content, it retrieves relevant information under the signed-in person's permissions and uses that context to compose a response. A citation gives you a source to check. You still need to judge whether it supports the conclusion.

**Learner:** Suppose someone asks about the next hiring round and the answer cites a salary workbook. I'd ask which workbook, who owns it, and whether this employee can open it directly. An old project group may still have read access. A search that took minutes yesterday now takes a sentence. The company's existing sharing decision suddenly becomes visible.

**Host:** Have the owner confirm the intended audience. Check the site's membership, the document's own grants and its sharing links. Remove the unintended grant, then test with someone who should retain access and someone who should lose it. SharePoint data access governance reports can help find other sites with similarly broad access. If the site has restricted access control, this employee also needs membership in an allowed group as well as ordinary permission on the content. For a hiring decision, have a person check whether the evidence is relevant and fair before anyone acts on the answer.

**Learner:** What does Microsoft Purview add? It can classify information, for example by detecting identifier patterns in a payroll file. A sensitivity label such as Confidential can carry configured protections, including encryption. A retention rule has a different job. It can preserve that workbook for a specified period. The company might need both protections on the same file. Purview also gives us two ways to investigate. Data Explorer shows a snapshot of classified items. Activity Explorer records supported events involving those items over time.

**Host:** Now consider the attempted external share. A data loss prevention policy, often called DLP, can recognize a sensitive-data match and respond according to its rule. One rule might notify the user. Another might block the share. When a rule raises an alert, check the item, the recipient or destination, the rule that matched, and the action actually taken. That tells you whether you need to investigate a disclosure or a prevented attempt.

**Learner:** Which Purview tool would help me find where classified workbooks are today? Which would show supported events, like a label being applied yesterday? Say the two jobs in your own words and take a moment.

**Host:** Data Explorer gives you a snapshot of classified or labeled items, within the data and locations it covers. Being able to list an item and being allowed to inspect its contents require distinct permissions. Activity Explorer shows events over time. For an authorized investigation, eDiscovery can search for matching email and files. A legal hold is a separate preservation decision.

**Learner:** For a wider review, Compliance Manager tracks improvement actions. Insider Risk Management brings potentially risky activity together for authorized reviewers. Communication Compliance flags messages that match configured policies for a reviewer. Data Security Posture Management in Purview helps administrators investigate risk around sensitive data and the use of artificial intelligence. Each starts with a different question. For our workbook, first fix who can read it, then choose how to protect its use and check the evidence.

## Administering Copilot and agents

**Host:** Chapter 3. Administering Copilot and agents. Microsoft 365 Copilot can help a person draft a message or summarize a meeting they can access. An agent specializes that assistance for a purpose. Suppose operations asks for help with travel expenses. Choosing the right capability starts with what the person expects back.

**Learner:** If they want a briefing on changes to travel rules across several sources, Researcher can work through that question and cite its evidence. If they have a spreadsheet of reimbursements and want to find unusually expensive trips, Analyst can explore the numbers. If they want every new starter to ask the same questions about our travel policy, a custom agent grounded in our approved handbook fits.

**Host:** Next work out who can use it and who pays. A paid Microsoft 365 Copilot license gives an eligible assigned user a set of features. With pay-as-you-go, supported use, such as eligible use of SharePoint agents, can generate metered charges through a billing policy linked to an Azure subscription. Check the current terms, the audience covered by the policy and which service is connected before estimating a rollout. The billing policy lets finance set a budget that notifies someone when spending reaches a threshold. Controlling further use takes a separate action.

**Learner:** The finance team gets an email saying we have reached the budget set on that billing policy. Does that mean people have stopped generating charges? Take a moment.

**Host:** Usage can continue. The budget sends notifications. Check actual spending and the billing policy's scope, then decide who should keep using the metered service. A license or a billing policy explains eligibility. The travel handbook still has its own permissions. Test the experience as a typical employee whose access matches the intended audience.

**Learner:** To build that travel agent, I'd give Agent Builder a defined purpose, instructions about citing the policy and a carefully chosen knowledge source. I'd keep the first version private. I'd ask it about a covered expense, a trip the handbook says nothing about, and a document a test employee cannot read. Before publishing, I'd want the accountable owner to see the answers and sources.

**Host:** Exactly. When reviewing a request for broader deployment, check the intended users, data, tools and permissions. Answering a reimbursement question and submitting a payment require different authority. The payment system must authorize the action. For supported agents, the Microsoft 365 admin center helps review requests and manage the audience and inventory. The Power Platform admin center also helps administrators manage Copilot Studio agents in their authoring environments.

**Learner:** What happens once the agent is in use? I'd track who uses Copilot with the adoption reports, then sample whether employees actually get the right policy answer. People can save and share useful prompts, and where supported can schedule a prompt to run again. Sharing the text of a prompt leaves the recipient's own data permissions in place. If a weekly digest is obsolete, check and remove its schedule. When retiring the agent, remove access to it and separately review any handbook permissions granted during rollout. That brings us back to the first chapter. Identify who is asking, what they can reach, and which record shows what happened.

## Next steps

**Host:** When you're ready to practice, pick a question from the companion and explain your answer aloud. The transcript links to the written guide and the official exam objectives.

## Show notes

These registered sources are pinned through the study package's input fingerprints.

- **Microsoft 365 services, identities and access** — [Microsoft 365 admin center - Overview - Microsoft 365 admin | Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-365/admin/admin-overview/admin-center-overview), [Assign or unassign licenses for users in the Microsoft 365 admin center - Microsoft 365 admin | Microsoft Learn](https://learn.microsoft.com/en-us/entra/fundamentals/license-users-groups), [Understanding permission levels in SharePoint - SharePoint in Microsoft 365 | Microsoft Learn](https://learn.microsoft.com/en-us/sharepoint/understanding-permission-levels), [Troubleshoot sign-in problems with Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/troubleshoot-conditional-access), [Learn about the audit logs in Microsoft Entra ID - Microsoft Entra ID | Microsoft Learn](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-audit-logs), [Apps & service principals in Microsoft Entra ID - Microsoft identity platform | Microsoft Learn](https://learn.microsoft.com/en-us/entra/identity-platform/app-objects-and-service-principals), [What is Microsoft Defender XDR?](https://learn.microsoft.com/en-us/defender-xdr/microsoft-365-defender), [What is the Identity Secure Score?](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-identity-secure-score). Guide sections: Tenant, subscriptions, users, and groups; Exchange Online, SharePoint, and Teams; Zero Trust and authorization; Sign-in troubleshooting; App registrations, Enterprise applications and consent; 3. Threat protection in Microsoft 365.
- **Protecting the information Copilot can find** — [Microsoft Copilot data protection architecture](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-architecture-data-protection-auditing), [Microsoft Purview Data Explorer](https://learn.microsoft.com/en-us/purview/data-classification-data-explorer), [Learn about data loss prevention](https://learn.microsoft.com/en-us/purview/dlp-learn-about-dlp), [Get started with the DLP Alerts dashboard | Microsoft Learn](https://learn.microsoft.com/en-us/purview/dlp-alerts-dashboard-get-started), [Learn about eDiscovery features and components | Microsoft Learn](https://learn.microsoft.com/en-us/purview/edisc-features-components), [Learn about Microsoft Purview Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about), [SharePoint data access governance reports](https://learn.microsoft.com/en-us/sharepoint/data-access-governance-reports), [Microsoft Purview Compliance Manager](https://learn.microsoft.com/en-us/purview/compliance-manager), [Restrict SharePoint site access with groups](https://learn.microsoft.com/en-us/sharepoint/restricted-access-control). Guide sections: Discover and classify data; Data Loss Prevention; Triage a DLP alert; Retention, records, and investigations; Data Security Posture Management for AI; Grounding and data access; Responsible AI and security; Oversharing controls.
- **Administering Copilot and agents** — [What is Microsoft Copilot?](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-overview), [Microsoft Copilot Researcher agent FAQ](https://learn.microsoft.com/en-us/microsoft-365/copilot/faq-researcher), [Set up Microsoft Copilot pay-as-you-go services](https://learn.microsoft.com/en-us/microsoft-365/copilot/pay-as-you-go/setup), [Microsoft 365 Copilot reports for IT admins](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-reports-for-admins), [Manage scheduled prompts for Microsoft Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/scheduled-prompts), [Build agents with Agent Builder in Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-build-agents), [Share and manage Agent Builder agents](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-share-manage-agents), [Manage agent requests in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-requests), [Agent overview in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-365-overview). Guide sections: Licensing and consumption; Assign entitlement and verify the next gate; Copilot capabilities and feature control; Agent lifecycle; Agent tools and actions.
