---
exam_code: SAP-LIXAI
vendor_id: sap
official_blueprint: https://learning.sap.com/certifications/sap-certified-ai-native-enterprise-architecture-consultant-sap-leanix
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# SAP-LIXAI SAP Certified – AI-Native Enterprise Architecture Consultant – SAP LeanIX (C_LIXAI) Study Guide

## Current public scope check (2026-12-23)

AI in enterprise architecture with LeanIX: EA Assistant, MCP/external agents, agentic workflows, AI Governance Extension, and SAP AI Agent Hub. No weighted objective map/date. Contract: 60%, scenario-based, 2 hours. SAP Go to exam required login, so appointment availability and regional seats were not verified. No objective revision date was displayed. Learning journeys are preparation resources, not exam blueprints. [Official credential page](https://learning.sap.com/certifications/sap-certified-ai-native-enterprise-architecture-consultant-sap-leanix)


> **Independent AI-assisted resource — Published draft.** The official page identifies C_LIXAI and describes AI in enterprise architecture with SAP LeanIX, but it publishes no weighted task list or objective revision date. The sections below organize the page's broad description and current LeanIX product evidence. They are a best-effort study path, not a complete exam blueprint.

> **About related items:** Supporting concepts provide context for the stated role or published topics. They do not add objectives to an official outline.


**VERIFY CURRENT — assessment contract.** SAP describes one scenario-based assessment activity, two hours, and a 60% pass score. Language options vary by format. SAP directs candidates to a Learning Hub subscription and SAP Universal ID; the login-gated booking page did not expose scheduling details. [Official C_LIXAI page](https://learning.sap.com/certifications/sap-certified-ai-native-enterprise-architecture-consultant-sap-leanix)

## Public scope map

SAP's About text references activating, applying, and governing AI in enterprise architecture, including the Enterprise Architecture Assistant, LeanIX MCP Server/agentic workflows, AI Governance Extension, and SAP AI Agent Hub. The page does not give weights, task descriptions, or a date. Treat each topic as a public scope cue, not a measurable subobjective list.

| Public topic cue | Study decision |
|---|---|
| AI in enterprise architecture | Identify which architecture data and decisions an AI feature is meant to support. |
| Enterprise Architecture Assistant | Check workspace availability, permissions, and the source context behind a suggestion. |
| LeanIX MCP Server and agents | Limit tool access and verify what each selected tool can read or change. |
| AI Governance Extension | Distinguish the current extension from legacy setup instructions. |
| SAP AI Agent Hub | Keep implementation details unconfirmed until its current product guide is checked. |

## AI in architecture work

LeanIX documentation describes AI-assisted inventory building, architecture guidance, natural-language search, content generation, and assistant workflows. Availability depends on subscription, workspace, permissions, and acceptance of SAP AI terms. A learner should state the architecture question first, then check what data the feature can see and how a person validates the result. [AI Features](https://help.sap.com/docs/LEANIX/72d375467c1e4dcb872dfa2998b6328d/ai-features-overview?locale=en-US&state=PRODUCTION&version=CLOUD) · [AI in SAP LeanIX](https://help.sap.com/docs/LEANIX/72d375467c1e4dcb872dfa2998b6328d/275883ff7a441014a68cc7ad6ac0f3b4.html?locale=en-US&q=ai+ethics&state=PRODUCTION&version=CLOUD)

**VERIFY CURRENT.** Feature availability depends on the workspace and subscription. The docs also note a limited Early Adopter Care status for Joule with LeanIX; do not present it as generally available.

## MCP and permission boundaries

The LeanIX MCP Server exposes selected APIs as tools for external AI clients. Administrators can configure authentication, disable the server, and apply workspace, role, and tool permissions. MCP access does not expand actions a role cannot already perform in the UI. [MCP Server](https://help.sap.com/docs/leanix/ea/mcp-server?ai=true&locale=en-US) · [Connecting to the MCP Server](https://help.sap.com/docs/leanix/ea/connecting-to-mcp-server?lang=en&locale=en-US) · [MCP Server Permissions](https://help.sap.com/docs/LEANIX/72d375467c1e4dcb872dfa2998b6328d/bbad8c66a1814f7185482a62a3bd11c3.html?locale=en-US&q=mcp&state=PRODUCTION&version=CLOUD)

For a proposed agent, write down its client identity, enabled toolset, role, read/write scope, and an example action that must be denied. Verify those settings in the current workspace. Never treat a connected MCP client as an unrestricted administrator.

## AI governance and architecture records

The current AI Governance Extension combines the prior AI Governance and Adoption and AI Agent extensions and adds entities. SAP states that the legacy AI Agent Extension has not been available for activation since May 11, 2026; older workspaces are directed toward the new extension. **VERIFY CURRENT:** review the latest LeanIX guide before planning activation or migration. [AI Governance Extension](https://help.sap.com/docs/LEANIX/72d375467c1e4dcb872dfa2998b6328d/013fa5f3de564dbd921c922813bbe43d.html?locale=en-US&q=ai+ethics&state=PRODUCTION&version=CLOUD) · [AI Agent Extension (Legacy)](https://help.sap.com/docs/LEANIX/72d375467c1e4dcb872dfa2998b6328d/ai-agent-extension-to-meta-model?locale=en-US&state=PRODUCTION&version=CLOUD)

**Coverage gap — SAP AI Agent Hub.** The credential page names SAP AI Agent Hub, but its detailed product guide was not readable in this research pass. This guide therefore does not teach Hub setup, integrations, governance, or lifecycle behavior. Keep those claims open until a current first-party product source can be reviewed; do not treat the name in the public credential description as substantive preparation.

## Knowledge checks

1. What should be checked before relying on an AI-generated architecture suggestion?
2. Why does MCP connectivity not imply unrestricted access?
3. Which permission layers should an administrator review for an MCP tool?
4. What caveat applies to Joule with LeanIX in the reviewed documentation?
5. What changed for new AI Agent Extension activation according to the current LeanIX docs?
6. Can the published page establish a weight for each topic cue?

## Answers and readiness

1. Check workspace feature availability, data context, subscription/terms, role permissions, and an independently verifiable result.
2. Tool access is bounded by authentication and existing workspace/user permissions; MCP does not grant capabilities beyond the user's UI rights.
3. Workspace, role, and tool permissions, plus administrator-controlled authentication and enablement.
4. The reviewed page identifies an Early Adopter Care limitation; verify the current state in the learner's workspace.
5. The legacy extension has not been available for activation since May 11, 2026; SAP points older workspaces to the AI Governance Extension.
6. No. SAP lists broad About topics but no task-level weighting or revision date.

- [ ] I can relate AI features to a specific enterprise-architecture question and inspect the context behind a result.
- [ ] I can restrict an MCP client to required tools and verify a denied action.
- [ ] I can distinguish the current AI Governance Extension from the legacy extension.
- [ ] I can identify AI Agent Hub claims that need a current product guide.

## Key terms and phrases

| Term | Meaning |
|---|---|
| [Enterprise Architecture Assistant](#ai-in-architecture-work) | A LeanIX AI feature named on the credential page and product docs. |
| [MCP](#mcp-and-permission-boundaries) | Model Context Protocol, used here to expose selected APIs as tools to an external AI client. |
| [Toolset](#mcp-and-permission-boundaries) | The selected operations exposed to an MCP client. |
| [Workspace](#ai-in-architecture-work) | The LeanIX environment where features, data, and permissions are configured. |
| [Role permission](#mcp-and-permission-boundaries) | A user's existing authorization boundary in the workspace. |
| [AI Governance Extension](#ai-governance-and-architecture-records) | Current LeanIX extension that incorporates earlier AI-governance/agent extensions. |
| [Legacy AI Agent Extension](#ai-governance-and-architecture-records) | Extension the docs say is no longer available for new activation. |
| [SAP AI Agent Hub](#ai-governance-and-architecture-records) | A topic named by the credential page whose detailed product guide was not checked. |
| [Early Adopter Care](#ai-in-architecture-work) | The rollout limitation noted for Joule with LeanIX in the reviewed page. |

## Places to learn

This curated starting point is not a complete list. The learning journey is preparation material, not proof of full exam coverage. **VERIFY CURRENT** feature availability and tenant access.

| Resource | Access | Estimated time |
|---|---|---|
| [Official C_LIXAI page](https://learning.sap.com/certifications/sap-certified-ai-native-enterprise-architecture-consultant-sap-leanix) | Public identity, broad About scope, and assessment contract; no weighted outline. | About 20–40 minutes (library estimate to map scope and access questions). |
| [Mastering AI-Native Enterprise Architecture with SAP LeanIX](https://learning.sap.com/learning-journeys/mastering-ai-native-enterprise-architecture-with-sap-leanix) | Product/role learning path covering assistant, MCP, governance, Hub, and AI landscape. Prerequisite: LeanIX foundation journey and working LeanIX APM knowledge. Tenant access is separate. | About 8–12 hours (library estimate for the journey and notes; provider total not published). |
| [SAP LeanIX AI Features](https://help.sap.com/docs/LEANIX/72d375467c1e4dcb872dfa2998b6328d/ai-features-overview?locale=en-US&state=PRODUCTION&version=CLOUD) | Current LeanIX CLOUD product overview; availability depends on workspace and subscription. | About 1–2 hours (library estimate for selected feature and access sections). |
| [LeanIX MCP Server permissions](https://help.sap.com/docs/LEANIX/72d375467c1e4dcb872dfa2998b6328d/bbad8c66a1814f7185482a62a3bd11c3.html?locale=en-US&q=mcp&state=PRODUCTION&version=CLOUD) | Permission boundary and tool access reference. | About 30–60 minutes (library estimate for a permission matrix). |
| [Driving Agentic Enterprise Architecture Leveraging the SAP LeanIX MCP Server](https://learning.sap.com/courses/driving-agentic-enterprise-architecture-leveraging-the-sap-leanix-mcp-server) | SAP course, intermediate, 3 units. Covers MCP architecture/tools, connecting an AI assistant, creating an AI skill, and agentic EA workflows. Course prerequisites include the LeanIX foundation course and basic fact-sheet/APM familiarity; hands-on work requires an assistant and LeanIX MCP instance with OAuth or API-key setup. This supports the public role description, not a weighted exam map. | 57 minutes (provider). |
| [Stay Certified – AI-Native Enterprise Architecture Consultant – SAP LeanIX](https://learning.sap.com/courses/ai-native-enterprise-architecture-consultant-sap-leanix) | Renewal course only; requires already holding C_LIXAI and is not initial certification preparation. | 2 hours 4 minutes / 5 units (provider). |

