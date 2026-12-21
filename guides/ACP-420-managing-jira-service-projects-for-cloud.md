---
exam_code: ACP-420
vendor_id: atlassian
official_blueprint: https://community.atlassian.com/learning/certifications/managing-jira-service-projects-for-cloud
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# ACP-420 Managing Jira Service Projects for Cloud Study Guide

> **Independent AI-assisted resource — Published draft.** The issuer controls assessment content and delivery. All practice is original.

> **About related items:** Callouts with the `Related item:` prefix provide context beyond the published objective map. They do not add an exam objective.

**VERIFY CURRENT.** Proctored online, 180 minutes, 75 questions, 50 correct to pass. Valid 24 months. The Managing Jira Service Projects for Cloud Certification is for Jira Service Management project admins who want to prove their expertise in configuring company-managed service projects.

**Scope limits.** Formal prerequisites not verified.

## Published topic map

| Domain | Published weight | Published subobjectives |
|---|---:|---:|
| [Distinguish among users, project roles, and permissions](#domain-1) | 16% | 5 |
| [Configure agent facing features](#domain-2) | 19% | 4 |
| [Utilize specialized capabilities for adding context to tickets](#domain-3) | 9% | 3 |
| [Configure customer facing features](#domain-4) | 21% | 4 |
| [Configure the customer portal and notifications](#domain-5) | 12% | 3 |
| [Manage the knowledge base](#domain-6) | 5% | 2 |
| [Configure reporting](#domain-7) | 7% | 2 |
| [Manage automation rules](#domain-8) | 11% | 3 |

**Scope note.** Use the dated public outline and verify the edition shown for your appointment.

**Detailed issuer outline:** [Open the dated exam topics PDF](https://assets.ctfassets.net/xkfunaz6zr9g/4hdJr7OSlHjFPefoR6LWvz/fc2dfb84f7e68bbc4f1648ad440a64a6/acp-420-managing-service-projects-for-cloud.pdf)

## Distinguish among users, project roles, and permissions {#domain-1}

[Published distinguish among users, project roles, and permissions domain](<https://community.atlassian.com/learning/certifications/managing-jira-service-projects-for-cloud>) · **16%**

### Published subobjectives

- 01.01 Define customer, stakeholder, reporter, organization, request participant, agent, assignee, collaborator, watcher, project admin, Jira admin, and org admin roles.
- Distinguish product access, global, project, customer, and knowledge-base permissions.
- 01.02 Manage customer signup, anonymous access, sharing, customer fields, and organizations.
- 01.03 Add/remove agents and collaborators; set project lead/default assignee and assignment methods.
- Use issue-level security and troubleshoot access across all permission layers.

### Study model

A requester, customer, reporter, agent, assignee, collaborator, watcher, and administrator can be different people. Trace each actor's work rather than treating all participants as agents. Access can depend on product access, global permissions, the service project's permission scheme, customer permissions, and issue-level security; a knowledge-base connection adds its own viewing/editing boundary. For assignment, compare manual choice, project default, component lead, request-form value, and automation. Diagnose an access report with the exact person, request, action, and channel. [Jira Service Management's feature overview](https://support.atlassian.com/jira-service-management-cloud/docs/get-to-know-the-main-jira-service-management-features/) introduces the service roles and request flow.

### Apply and check

**Scenario:** A customer sees the portal but not a request shared with their organization. Check the request's customer-sharing setting and issue-level security as well as the customer's project access.

**Knowledge check:** Why can an agent's access differ from a customer's access to the same request?

**Reasoning:** They use different roles and permission paths. Check product access, project permissions, customer permissions, and issue-level security for the specific actor.

## Configure agent facing features {#domain-2}

[Published configure agent facing features domain](<https://community.atlassian.com/learning/certifications/managing-jira-service-projects-for-cloud>) · **19%**

### Published subobjectives

- 02.01 Create, order, filter, and troubleshoot queues with JQL and SLA functions.
- 02.02 Configure SLA goals, calendars, start/pause/stop conditions, and diagnose results.
- 02.03 Enable suitable features such as board, calendar, request/incident/problem/change/review types, and coordinate alerts/chat.
- 02.04 Configure on-call schedules, rotations, routing, escalation, and alert policies.

### Study model

Queues organize the agent's work; their filter and ordering do not grant the agent permission to see a request. An SLA is a measurement with start, pause, and stop conditions plus goals and a working calendar. Validate it with sample request timelines before using its report. For on-call response, a **schedule** defines who covers a period and its **rotations** define participants, shift length, frequency, timezone, and start/end; inspect the schedule preview for gaps or overlaps. A **routing rule** evaluates alert conditions in order and uses the first match to choose a schedule, escalation policy, or no recipient. Routing directly to a schedule notifies its on-call people when the alert is created but does not escalate an unacknowledged alert. An **escalation policy** instead defines ordered responders and time/state conditions for follow-up; decide whether it stops on acknowledgement/closure or repeats. An **alert policy** filters incoming alerts and can change their content, priority, or responders as they are created. Global alert policies precede team policies, and each set is evaluated top-down. These mechanisms solve different stages: alert policy modifies an alert, routing selects the notification path, schedule determines current coverage, and escalation defines follow-up. **VERIFY CURRENT:** plan limits and admin roles vary. Atlassian's [on-call schedule guide](https://support.atlassian.com/jira-service-management-cloud/docs/how-do-on-call-schedules-work-in-operations/), [routing-rule guide](https://support.atlassian.com/jira-service-management-cloud/docs/what-are-routing-rules), [escalation policy guide](https://support.atlassian.com/jira-service-management-cloud/docs/what-are-escalation-policies/), and [alert policy guide](https://support.atlassian.com/jira-service-management-cloud/docs/what-are-alert-policies/) describe these controls. The documented Free and Standard plans are limited to one custom routing rule; verify current plan and site entitlements.

For 02.03, use the Features page to enable only the work categories the service process needs; use the Feature lab to inspect eligible ideas before relying on them in a project. Service requests, incidents, problems, changes, and post-incident reviews organize request types differently. Incidents expose an incident timeline, alerts, and on-call functions; changes can be scheduled on a change calendar. Before disabling a category, check its assigned request types: they can become unassigned and category-specific content may no longer appear, even though the underlying content is retained. The outline names a board as a visibility feature, but the captured current documentation confirms the Features page and change calendar without explaining a board control. Verify whether the target tenant has a separate board feature or setting before relying on one. **VERIFY CURRENT:** category and feature availability depends on the service template, plan, and rollout. See Atlassian's [work-category overview](https://support.atlassian.com/jira-service-management-cloud/docs/how-categories-work-in-it-service-management-projects/) and [project-settings sidebar guide](https://support.atlassian.com/jira-service-management-cloud/docs/get-to-know-the-project-settings-sidebar/).

Coordinate response in a connected Slack, Microsoft Teams, or Zoom workflow when responders need a shared channel or meeting. Connecting a tenant/workspace and allowing the integration to act require the corresponding admin roles and external permissions; incident chat actions are not available just because an incident category is enabled. Alert priority and incident priority are related but distinct. The priority map has a default mapping, can be changed by a Jira administrator in global incident settings, and affects service projects using incident management; an alert and its incident can also have different priorities. Do not assume the service tier automatically sets incident priority. See the [incident chat and video guide](https://support.atlassian.com/jira-service-management-cloud/docs/use-chat-and-video-tools-to-resolve-incidents-as-a-team/) and [alert-priority guide](https://support.atlassian.com/jira-service-management-cloud/docs/what-are-alert-priorities/).

### Apply and check

**Scenario:** A request is missing from an agent queue while its SLA is running. Test the queue JQL against that request, inspect status and assignee conditions, then verify the agent's permissions independently. For an after-hours high-priority alert, draft a weekday/weekend rotation and inspect its preview; order a matching routing rule; choose whether to route directly to the schedule or to an escalation policy; and add an alert policy that changes priority or responders for the matching alert. Check the no-acknowledgement path and whether global policy order overrides a team policy. Then enable incident and change work categories for a service team that needs incident timelines and change scheduling, coordinate responders in an authorized Teams chat, and verify the alert-to-incident priority map. Check which request types and views could be affected if a category is later disabled.

**Knowledge check:** What does an SLA clock pause condition change? How do routing to a schedule, an escalation policy, and an alert policy differ? What can change when a work category is disabled, and does an alert priority always equal its incident priority?

**Reasoning:** An SLA pause condition changes which elapsed periods count toward the goal; validate it with a timeline, especially customer-wait periods. Routing chooses the notification destination, a schedule supplies the current on-call assignment, an escalation policy defines timed follow-up, and an alert policy changes a matching alert's properties during creation. Direct schedule routing does not itself escalate an unacknowledged alert. Disabling a category can unassign its request types and hide category-specific features while retaining underlying content. Alert and incident priorities can differ, and the shared mapping is administrator controlled.

## Utilize specialized capabilities for adding context to tickets {#domain-3}

[Published utilize specialized capabilities for adding context to tickets domain](<https://community.atlassian.com/learning/certifications/managing-jira-service-projects-for-cloud>) · **9%**

### Published subobjectives

- 03.01 Use, but do not configure, Assets schemas, object types, objects, and attributes; reference fields in forms, queues, and request types.
- 03.02 Enable and use Services, service relationships, tiers, owners, approvers, responders, stakeholders, and service-related fields.
- 03.03 Enable Products and Entitlements, associate them with customers/organizations, and use entitlement fields to constrain requests.

### Study model

Assets adds structured context about configuration items and their attributes; the exam outline says to use these objects rather than configure schemas. Services connect a request or incident to a service, its tier, owners, and dependencies. Products and entitlements provide customer access context and may be used to limit which customers can submit a request. These are separate models: an asset object, a service relationship, and a customer entitlement answer different questions. **VERIFY CURRENT:** Atlassian's current feature overview reports plan and product changes, while the exam outline remains the scope source. [Assets overview](https://support.atlassian.com/jira-service-management-cloud/docs/get-started-with-assets-in-jira-service-management/index.html) and [Services configuration](https://support.atlassian.com/jira-service-management-cloud/docs/configure-services-settings-permissions-and-references/).

### Apply and check

**Scenario:** A ticket reports an outage for a tier-one service and a customer asks for a replacement product. Link the affected service for incident impact and inspect the customer's entitlement for product eligibility; do not substitute one field for the other.

**Knowledge check:** Which context does an entitlement field add to a request?

**Reasoning:** It identifies the customer's product or service entitlement. It is distinct from the affected service or asset involved in the ticket.

## Configure customer facing features {#domain-4}

[Published configure customer facing features domain](<https://community.atlassian.com/learning/certifications/managing-jira-service-projects-for-cloud>) · **21%**

### Published subobjectives

- 04.01 Create request types, associate work types, organize portal groups, configure fields and visibility, and restrict request access.
- 04.02 Build forms with sections, conditional logic, linked fields, translations, request-type attachment, share links, and save/edit preferences.
- 04.03 Configure email request accounts, request types, allow/block lists, or disable email intake.
- 04.04 Configure customer-visible workflow status and approval steps/approvers.

### Study model

Keep the customer-facing request type separate from its underlying work type and agent screen. In the company-managed project, a request type determines the portal group, customer-visible name/description/icon, request fields and order, defaults/hidden fields, customer restrictions, and visible workflow status; check field configuration and agent layout separately. Forms can be built from a blank layout or template, use sections and conditional logic, link form fields to Jira fields, and be translated. Attach the form to a request type or use a shareable form link. After submission, choose whether customers can reopen it for edits, whether each resubmission saves a PDF, whether to lock edits to admins, and whether to recommend the form to agents. **VERIFY CURRENT:** choice fields linked to Jira fields or data connections currently cannot be translated, and form controls/labels can change. See the [company-managed request-type guide](https://support.atlassian.com/jira-service-management-cloud/docs/create-request-types-in-company-managed-projects/), [form settings](https://support.atlassian.com/jira-service-management-cloud/docs/about-form-settings/), [translations](https://support.atlassian.com/jira-service-management-cloud/docs/add-translations-to-a-form/), and [attaching a form to a request type](https://support.atlassian.com/jira-service-management-cloud/docs/add-a-form-to-the-portal-form-for-a-request-type/).

Email intake is another configuration path: connect one or more custom accounts, choose the request type used for messages, maintain allowlists/blocklists, and disable the channel if it should not accept requests. Trace the configured account and its request-type mapping separately from the puller/processor/database-cleaner flow; a successful email connection does not prove customer permission or correct request classification. Customer-visible status and approval steps belong to the request workflow. A preset approver list provides controlled routing; allowing customers to choose approvers is a separate policy choice. Explain what the requester sees while waiting and which transitions leave the request in an approvable state. See [email accounts](https://support.atlassian.com/jira-service-management-cloud/docs/connect-multiple-email-addresses-to-your-service-project/), the [allowlist](https://support.atlassian.com/jira-service-management-cloud/docs/manage-your-allowlist/) and [blocklist](https://support.atlassian.com/jira-service-management-cloud/docs/manage-your-blocklist/), [turning off email requests](https://support.atlassian.com/jira-service-management-cloud/docs/disable-all-email-request-to-the-email-channel/), and [approval setup](https://support.atlassian.com/jira-service-management-cloud/docs/set-up-approvals/).

### Apply and check

**Scenario:** Configure a company-managed access request. Put its request type in the correct portal group, restrict it to the intended customers, hide an internal field, set customer-facing wording/defaults, and verify the agent layout against the work type and screen scheme. Add a translated form with a conditional section and linked Jira field; choose its edit, PDF, and lock preferences and verify the translation limitation. Configure an approval step with either preset or customer-selected approvers, then check portal-visible status transitions. Finally, connect the intended email account and verify its request type, allow/block lists, and disable path.

**Knowledge check:** Which settings control whether a field is required, visible to the customer, and visible to the agent? What happens when a translated form choice is linked to a Jira field, and how do preset approvers differ from customer-selected approvers?

**Reasoning:** Field configuration, request-type presentation, and the agent work-item layout are separate. Inspect the linked work type and both views. Atlassian documents that choice fields linked to Jira fields or data connections cannot currently be translated. A preset list is controlled by the project configuration; customer selection delegates the choice within the enabled workflow and permission rules.

## Configure the customer portal and notifications {#domain-5}

[Published configure the customer portal and notifications domain](<https://community.atlassian.com/learning/certifications/managing-jira-service-projects-for-cloud>) · **12%**

### Published subobjectives

- 05.01 Brand the portal and widget; configure announcements and agent announcement rights; organize portal groups and external help links; manage default/additional agent and customer languages and translations for the portal, request types, customer notifications, and email templates.
- 05.02 Configure virtual-agent request type, intents, standard flows, knowledge-backed responses, and conversation analysis.
- 05.03 Identify configurable customer-notification events, enable or disable each event, edit notification subjects and content, distinguish customer from internal notifications, troubleshoot notification delivery, and create shared canned responses.

### Study model

For 05.01, separate the service portal from its embeddable widget and the help center that can contain several portals. A space admin can set the portal name, introduction, and logo; a widget is configured separately with a default request type, behavior, appearance, and messages, then embedded on a web page. The widget needs an open portal, and a required request-type field that the widget cannot render can prevent the widget from working. Portal groups organize request types for customers; external links point to supporting resources. Removing a request type from every group hides it from the portal even though it remains in the project. **VERIFY CURRENT:** help-center generation and plan affect layout controls. Announcements are documented for Legacy help centers, where admins can add them and allow agents to add portal announcements; Modern help centers do not support announcements. Check the correct mode before planning communications. See [portal branding](https://support.atlassian.com/jira-service-management-cloud/docs/brand-your-portal/), [widget setup](https://support.atlassian.com/jira-service-management-cloud/docs/embed-a-widget-onto-a-web-page/), [announcements and agent access](https://support.atlassian.com/jira-service-management-cloud/docs/add-announcements-to-your-portal-or-help-center/), the [Modern help-center differences](https://support.atlassian.com/jira-service-management-cloud/docs/whats-different-in-the-modern-help-center/), [external help links](https://support.atlassian.com/jira-service-management-cloud/docs/add-links-to-external-resources-in-your-portal/), and [portal groups](https://support.atlassian.com/jira-service-management-cloud/docs/organize-request-types-into-portal-groups/).

Keep agent interface language separate from service-content translation. A signed-in Jira user, including an agent, can change their individual Jira application language in personal settings; that user preference does not translate portal or request content and is not a project-admin setting. Separately, review the default and additional service-space/customer languages before publishing portal text. Additional languages need translations and must be enabled for the intended audience; language support includes the portal, request types, customer notifications, email templates, and help-center content, with limits that vary by content and project mode. Check the translated subject, field labels, and request instructions together so a customer does not receive a translated email that points to untranslated portal content. See Atlassian's [Jira personal settings](https://support.atlassian.com/jira-service-management-cloud/docs/manage-your-jira-personal-settings/), [language support](https://support.atlassian.com/jira-service-management-cloud/docs/what-is-language-support/), [adding a portal language](https://support.atlassian.com/jira-service-management-cloud/docs/why-change-the-customer-portal-default-language-to-match-the-customers/), and [custom-content translations](https://support.atlassian.com/jira-service-management-cloud/docs/review-or-update-translations-for-custom-content/).

For 05.02, set the virtual service agent's default request type and create intents for recognizable questions or requests. Preserve Greet, Match intent, Escalate, Resolve, and Auto-close in the exam objective map, but verify the actual flow controls on the target site: Atlassian says only some standard flows can be edited or configured, and the edit feature is rolling out. The current edit article demonstrates changing a Greet message or turning Greet off by blanking it, and configuring Offer options to display one to three choices. It does not establish editable text controls for every exam-named flow on every site. AI answers use a linked knowledge base to answer from articles; check article permissions, source quality, and handoff when an answer is not useful. Review past conversations by date and filters, inspect matched intents and outcomes, and use that evidence to improve the intent, flow, or article. The current Conversations page covers portal, help center, and Slack data; verify supported channels and admin visibility before interpreting an incomplete sample. See [virtual-agent concepts](https://support.atlassian.com/jira-service-management-cloud/docs/about-the-virtual-agent/), [standard flows](https://support.atlassian.com/jira-service-management-cloud/docs/about-standard-flows/), [editing a standard flow](https://support.atlassian.com/jira-service-management-cloud/docs/edit-a-standard-flow/), [default request type](https://support.atlassian.com/jira-service-management-cloud/docs/set-or-change-the-virtual-agent-default-request-type/), [AI answers](https://support.atlassian.com/jira-service-management-cloud/docs/activate-or-deactivate-ai-answers-in-the-virtual-agent/), and [conversation data](https://support.atlassian.com/jira-service-management-cloud/docs/use-conversation-data-to-improve-your-virtual-agents-performance). **VERIFY CURRENT:** tenant rollout, entitlement, and the controls available for each flow.

For 05.03, identify an event such as **Request created** or **Public comment added**, check the intended recipients, and test whether the event is enabled. Company-managed admins can select a customer notification and toggle that event's Enable setting while editing its recipients and message; team-managed admins can untick Enable for the selected event and edit its recipients/content. These event controls differ from the template/style controls for the subject line. In company-managed projects, subject editing is under notification templates; team-managed projects have a separate template editor. Keep the work-item key in the subject so request emails stay in one conversation. Customer-notification template editing has plan/offer restrictions, so confirm the tenant can use the control before relying on it. Compare customer event settings with internal notifications: customer messages follow request/customer roles and visibility, while internal notices follow service-team notification rules. Troubleshoot one event at a time: check event state, recipient role, whether the update was public/customer-visible, and relevant request access; a sent email does not prove the customer can open the request. Shared canned responses are configured by a space admin and can be reused by agents; check that the response is appropriate for a public reply or an internal note. See [company-managed notification content and event controls](https://support.atlassian.com/jira-service-management-cloud/docs/edit-the-content-of-your-customer-notifications/), [team-managed event controls](https://support.atlassian.com/jira-service-management-cloud/docs/edit-a-customer-notification-in-next-gen/), [company-managed subject templates](https://support.atlassian.com/jira-service-management-cloud/docs/change-the-look-and-feel-of-customer-notifications/), [team-managed subject templates](https://support.atlassian.com/jira-service-management-cloud/docs/customize-customer-notifications-in-next-gen-service-desks/), the [customer/internal notification overview](https://support.atlassian.com/jira-service-management-cloud/docs/what-notifications-do-my-customers-and-service-desk-team-receive/), [team-managed internal notification settings](https://support.atlassian.com/jira-service-management-cloud/docs/customize-internal-notifications-in-team-managed-projects/), and [shared canned responses](https://support.atlassian.com/jira-service-management-cloud/docs/create-a-canned-response/). Atlassian's [notification troubleshooting checklist](https://support.atlassian.com/jira/kb/customer-notifications-wont-trigger-in-jira-service-management-cloud/) documents events such as Customer invited, Request created, Public comment added or edited, Request resolved or reopened, Participant added, Organization added, Approval required, and customer-visible status changed. Treat these as documented examples, not an exhaustive event inventory shared by all project modes. **VERIFY CURRENT:** notification templates, project-mode controls, language options, plans, and service UI change. The virtual service agent is unavailable in Atlassian Government. [Portal use](https://support.atlassian.com/jira-service-management-cloud/docs/use-the-virtual-agent-in-your-portal/) covers the separate virtual-agent channel.

### Apply and check

**Scenario:** Design a password-reset portal with a clear name, introduction, request group, external help link, and one additional customer language. Decide whether its help center is Legacy or Modern before adding an announcement; if an embedded widget is also needed, select a compatible request type and check required fields and article access. Set the virtual-agent request type and test an unclear intent, a knowledge answer, and escalation; verify which standard-flow controls are available in the target tenant. Then enable the Request created event, check its customer recipients, and edit its subject while retaining the work-item key. Compare that event with a Public comment added event and an agent's internal notice. If an email arrives but the customer cannot open the request, inspect request role, public visibility, portal access, and event settings separately. Draft a shared canned response and choose whether it belongs in a public reply or internal note.

**Knowledge check:** Which portal controls belong to the service space, widget, and help center, and why must an announcement be checked against Legacy versus Modern help-center behavior? If a customer does not receive an enabled event notice or cannot open the request after receiving one, what should you check? Who can create a shared canned response?

**Reasoning:** The widget, service portal, and help-center editor have separate settings, and Modern help centers do not provide the Legacy announcement feature. Check the specific event, its enabled state, recipient role, public/customer-visible update, and request permissions independently; email delivery and request authorization are separate. A space admin creates a shared response. For the virtual agent, inspect request type, matched intent, AI-answer/flow outcome, escalation, and unresolved conversations; conversation counts cover only the documented channels and time range.

## Manage the knowledge base {#domain-6}

[Published manage the knowledge base domain](<https://community.atlassian.com/learning/certifications/managing-jira-service-projects-for-cloud>) · **5%**

### Published subobjectives

- 06.01 Connect or disconnect Confluence spaces and configure knowledge-base viewing/editing permissions.
- 06.02 Create and organize articles, set request-type suggestions, and constrain suggestions by labels.

### Study model

A service knowledge base connects Confluence spaces to a service project, but service-space and Confluence permissions remain separate. Administrators can choose who can view linked articles; request-form suggestions can be narrowed by labels and are shown while customers fill out a matching form. A suggestion does not grant access. Validate the article as both an agent and a customer. [Knowledge-base permissions](https://support.atlassian.com/jira-service-management-cloud/docs/manage-permissions-for-your-knowledge-base/) and [request-form article suggestions](https://support.atlassian.com/jira-service-management-cloud/docs/set-up-article-suggestions-in-request-forms/) document these controls. **VERIFY CURRENT:** cross-site knowledge-base behavior and plan-specific access.

### Apply and check

**Scenario:** An article is suggested to a customer, but opening it returns an access error. Check the Confluence space link and article/space view permission, then check whether the request-type label rule matched.

**Knowledge check:** What two checks explain a suggested article that cannot be opened?

**Reasoning:** Check whether the connected space and article permissions allow that customer to view it, separately from suggestion rules.

## Configure reporting {#domain-7}

[Published configure reporting domain](<https://community.atlassian.com/learning/certifications/managing-jira-service-projects-for-cloud>) · **7%**

### Published subobjectives

- 07.01 Write/share JQL filters using JSM functions and use AI assistance only as a query aid.
- 07.02 Configure custom report series and dashboards/gadgets; interpret SLA, customer-satisfaction, and knowledge-base reports.

### Study model

A report is only as meaningful as its population and time window. Build and test the JQL filter first, record who can use it, then select a report series for the decision. Custom reports support series and filters, including JQL in company-managed spaces; the available setup differs for team-managed spaces. Interpret SLA trends with calendar and goal configuration, customer-satisfaction results with response coverage, and knowledge-base reports with article access. Treat AI-assisted query writing as a draft and inspect fields, operators, and permissions before saving. **VERIFY CURRENT:** report names and available gadgets in the live site. See the [company-managed report guide](https://support.atlassian.com/jira-service-management-cloud/docs/create-a-new-custom-report/) and [team-managed report guide](https://support.atlassian.com/jira-service-management-cloud/docs/create-a-custom-report-in-team-managed-service-project/).

### Apply and check

**Scenario:** A chart shows improving SLA performance after a calendar edit. Compare the exact filter, time period, SLA goal, and pause conditions before treating it as a service improvement.

**Knowledge check:** Why must an SLA report be interpreted with its calendar and conditions?

**Reasoning:** The metric's numerator and elapsed time depend on the configured start, pause, stop, goal, and working calendar.

## Manage automation rules {#domain-8}

[Published manage automation rules domain](<https://community.atlassian.com/learning/certifications/managing-jira-service-projects-for-cloud>) · **11%**

### Published subobjectives

- 08.01 Choose automation for repetitive field, assignment, notification, SLA, and Assets updates.
- 08.02 Configure templates/custom rules, trigger-condition-action-branch flow, JSM-specific components, smart values, labels, and enablement.
- 08.03 Scope rules to one or many projects and troubleshoot audit logs, ownership, service status, scale, and performance.

### Study model

Choose automation when an event-driven, repeatable action is more useful than a fixed notification event or a one-time bulk change. For an SLA warning, use the SLA-threshold trigger before or at breach and add conditions for the target service or priority; a notification or priority change can then follow. For a ticket that changes state, check whether a JSM trigger or native notification already meets the requirement before adding a second message. To update Assets, distinguish an Assets-field edit from an object edit: a work-item Assets field action changes the attribute values represented by that field; direct **Edit object** requires a global flow, an object in focus, and an AQL branch. Match each value to the attribute's type and inspect the specific audit run. **VERIFY CURRENT:** available actions and flow scope depend on the Jira Automation experience and permissions. See Atlassian's [trigger](https://support.atlassian.com/cloud-automation/docs/jira-automation-triggers/) and [action](https://support.atlassian.com/cloud-automation/docs/jira-automation-actions/) references.

Build and review a rule as trigger → conditions → actions/branches. Useful JSM components include approval completed/required, SLA threshold breached, form submitted, object created/updated/deleted, affected-service and form-attached conditions, AQL, and actions such as add a customer, create an incident/request, approve or decline, attach/copy a form, or edit an Assets field/object. Use smart values only after checking the source field and target type. Templates and Atlassian Intelligence can draft a rule, but inspect the generated scope, actor, conditions, and actions before enabling it. A separate rule can transition an open request to Resolved when its condition and workflow permit; verify the configured trigger and resulting state rather than assuming a template does this. The documented [post-resolution auto-close template](https://support.atlassian.com/jira-service-management-cloud/docs/auto-close-resolved-service-requests/) instead uses a “Time to close after resolution” SLA and transitions an already Resolved request to Closed after the SLA breaches; it is not automatic resolution, and the template is in legacy automation. **VERIFY CURRENT:** template presence and automation UI vary.

Troubleshoot scope, ownership, execution identity, and outcome separately. A rule scoped to multiple projects (called spaces in newer Jira UI) can match more work and needs suitable permissions across that scope; the creator is normally the owner and receives execution-error notices, while the actor is the identity used for actions. Confirm draft/enabled/disabled state, then inspect the audit log and add a Log action when a branch or smart value needs evidence. Check the Atlassian Service Management status page for platform availability, then use Performance Insights for rule execution count, average/total duration, outcomes, loops, and throttling; open the individual run to diagnose its exact error. Reduce overly broad JQL, huge branches, or excessive schedules when service limits are involved. **VERIFY CURRENT:** plan-specific limits and the availability of diagnostics can change. See Atlassian's [rule details](https://support.atlassian.com/cloud-automation/docs/what-are-rule-details-in-atlassian-automation/), [automation service limits](https://support.atlassian.com/cloud-automation/docs/automation-service-limits), [Performance Insights](https://support.atlassian.com/cloud-automation/docs/view-performance-insights-for-automation-rules/), and [service status](https://jira-service-management.status.atlassian.com/), alongside the [audit-log guide](https://support.atlassian.com/cloud-automation/docs/what-is-the-automation-audit-log/).

### Apply and check

**Scenario:** A service request reaches a waiting state, an SLA threshold is near breach, and its linked asset needs to reflect a later status change. Decide whether a rule or native customer notification is appropriate; design an SLA-threshold notice with a condition; then update the Assets object only through an object-focused global flow with an AQL branch and a correctly typed value. For a resolved request, decide whether a time-to-close SLA should drive its later transition to Closed. Explain whether the rule belongs to one project or several, choose an owner and actor, test no-match/error cases, inspect the log, and use Performance Insights plus the service status page to distinguish an individual rule issue from platform availability or scale pressure.

**Knowledge check:** What does a successful rule run fail to prove? Which scope, owner, actor, audit, service-status, and Performance Insights checks help diagnose a delayed or failed rule?

**Reasoning:** A success label does not by itself prove the correct object matched or every intended action changed the expected business state. Check the AQL result, typed value, actor permissions, and resulting data. Rule scope affects the match population; ownership controls who receives error notices; an audit entry diagnoses one run; the service status page covers platform components; Performance Insights summarizes volume, duration, and outcomes. These are different evidence sources.

**Related item:** Incident and change-management practice provides service context. The configuration exercise still needs independent checks for requester access, agent work, customer communication, and recovery evidence.

## Integrated practice

Use the domain scenarios as a single change review. Write the actor, target object, access boundary, expected result, failure signal, and evidence needed to reverse or escalate the change. This is a paper exercise; no paid site, exam booking, or live product configuration was tested.

## Readiness checklist

- [ ] [Explain distinguish among users, project roles, and permissions](#domain-1) using the published subobjectives and one failure case.
- [ ] [Explain configure agent facing features](#domain-2) using the published subobjectives and one failure case.
- [ ] [Explain utilize specialized capabilities for adding context to tickets](#domain-3) using the published subobjectives and one failure case.
- [ ] [Explain configure customer facing features](#domain-4) using the published subobjectives and one failure case.
- [ ] [Explain configure the customer portal and notifications](#domain-5) using the published subobjectives and one failure case.
- [ ] [Explain manage the knowledge base](#domain-6) using the published subobjectives and one failure case.
- [ ] [Explain configure reporting](#domain-7) using the published subobjectives and one failure case.
- [ ] [Explain manage automation rules](#domain-8) using the published subobjectives and one failure case.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Customer](#domain-1) | External requester who submits or follows a service request. |
| [Stakeholder](#domain-1) | Person who needs incident or request information without necessarily acting as agent. |
| [Reporter](#domain-1) | Account recorded as submitting a work item. |
| [Organization](#domain-1) | Customer grouping that can affect request sharing. |
| [Request participant](#domain-1) | Customer-side person included on a request. |
| [Agent](#domain-1) | Licensed service-team member who works requests. |
| [Assignee](#domain-1) | Person currently responsible for a work item. |
| [Collaborator](#domain-1) | Internal participant who contributes to a request. |
| [Watcher](#domain-1) | Person subscribed to updates on an issue. |
| [Product access](#domain-1) | Permission to use Jira Service Management. |
| [Permission scheme](#domain-1) | Rules defining project actions for roles and users. |
| [Issue-level security](#domain-1) | Additional restriction on who can see a work item. |
| [Queue](#domain-2) | Agent work view selected by a query and configuration. |
| [JQL](#domain-2) | Jira Query Language used to select work items. |
| [SLA](#domain-2) | Service-level measure with goal, conditions, and calendar. |
| [SLA start](#domain-2) | Event that begins a measured interval. |
| [SLA pause](#domain-2) | Condition under which elapsed time stops counting. |
| [SLA stop](#domain-2) | Event that ends a measured interval. |
| [On-call schedule](#domain-2) | Rotation indicating who is currently assigned to respond. |
| [Rotation](#domain-2) | Repeating sequence of on-call shifts with participants and timing. |
| [Routing rule](#domain-2) | Ordered condition that selects an alert notification path. |
| [Escalation policy](#domain-2) | Ordered responder steps and conditions for alert follow-up. |
| [Alert policy](#domain-2) | Rule that filters and modifies an alert as it is created. |
| [Work category](#domain-2) | Service request grouping that exposes category-specific views and features. |
| [Alert priority](#domain-2) | Severity level for alert notification and response behavior. |
| [Feature toggle](#domain-2) | Setting that enables or disables a capability for a service project. |
| [Assets schema](#domain-3) | Container for structured asset data. |
| [Object type](#domain-3) | Definition of a class of Assets objects. |
| [Object](#domain-3) | A recorded asset or configuration item. |
| [Attribute](#domain-3) | A property stored on an Assets object. |
| [Service](#domain-3) | Operational service represented in the service context. |
| [Service tier](#domain-3) | Relative criticality assigned to a service. |
| [Affected service](#domain-3) | Service associated with an incident or change. |
| [Product](#domain-3) | Product or service a customer may be entitled to use. |
| [Entitlement](#domain-3) | Customer's right to a product or service. |
| [Request type](#domain-4) | Customer-facing intake option associated with work configuration. |
| [Work type](#domain-4) | Underlying category/configuration for a request work item. |
| [Portal group](#domain-4) | Customer-facing grouping of request types. |
| [Form](#domain-4) | Structured intake or work checklist that can include logic. |
| [Conditional logic](#domain-4) | Rule that changes which form fields appear. |
| [Email request](#domain-4) | Request submitted through a connected email channel. |
| [Approval step](#domain-4) | Workflow stage requiring a designated approval. |
| [Help center](#domain-5) | Customer entry point that can contain service portals; Legacy and Modern generations expose different features. |
| [Portal announcement](#domain-5) | Notice for a portal or Legacy help center; Modern help centers do not support announcements. |
| [Portal widget](#domain-5) | Embedded request or virtual-agent experience configured separately from a portal page. |
| [External resource](#domain-5) | Link from a service portal to supporting content outside the request forms. |
| [Additional language](#domain-5) | Customer or agent language that must be translated and enabled before use. |
| [Virtual agent intent](#domain-5) | Recognizable problem or request the virtual agent handles. |
| [Customer notification](#domain-5) | Event-driven message sent to a customer role involved in a request. |
| [Internal notification](#domain-5) | Message intended for service-team participants. |
| [Notification event](#domain-5) | Request event that can trigger a configured customer message. |
| [Canned response](#domain-5) | Reusable message that can be shared with the agents in a service space. |
| [Knowledge-base connection](#domain-6) | Link between service project and Confluence space. |
| [Article suggestion](#domain-6) | Knowledge content presented for a request type. |
| [Content permission](#domain-6) | Rule controlling article or space visibility. |
| [Report series](#domain-7) | Configured measures used in a JSM report. |
| [Customer satisfaction](#domain-7) | Feedback measure collected from customers. |
| [Dashboard gadget](#domain-7) | Component presenting a query or report. |
| [Automation trigger](#domain-8) | Event that starts a rule. |
| [Automation condition](#domain-8) | Test that determines whether a rule continues. |
| [Automation action](#domain-8) | Operation performed by a rule. |
| [Branch rule](#domain-8) | Rule path applied to related work or objects. |
| [AQL](#domain-8) | Assets Query Language used to find Assets objects. |
| [Audit log](#domain-8) | Record used to inspect rule execution and changes. |
| [Smart value](#domain-8) | Dynamic data referenced by an automation rule. |

**Curated starting point.** The resources below are selected entry points, not a complete list and not a requirement to consume every item. Match their scope to the objectives above.

## Places to learn

| Resource | Access | Estimated time |
|---|---|---:|
| [Issuer assessment listing](https://community.atlassian.com/learning/certifications/managing-jira-service-projects-for-cloud) | Match the title and edition. Confirm delivery directly. | About 5–10 minutes to confirm title and edition (library estimate) |
| [Jira Service Management Cloud — Create a new queue](https://support.atlassian.com/jira-service-management-cloud/docs/create-a-new-queue/) | Public vendor documentation. Practice requires an authorized environment. Design a queue for unresolved requests in one service category. Test its criteria on paper against a resolved request and one from another category. A queue organizes agent work. Review access permissions separately | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Service Management Cloud — Request types and work types](https://support.atlassian.com/jira-service-management-cloud/docs/whats-the-difference-between-request-types-and-issue-types) | Public vendor documentation. Practice requires an authorized environment. Map two customer-facing requests to their underlying work types. Identify which settings would be shared if both used the same work type. Check whether the example matches a team-managed or company-managed service space | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Service Management Cloud — On-call schedules and rotations](https://support.atlassian.com/jira-service-management-cloud/docs/how-do-on-call-schedules-work-in-operations/) | Public vendor documentation. Sketch a time-zone-aware weekday rotation and weekend coverage. Use the schedule preview in an authorized environment; access to global schedules requires an appropriate admin role. | About 25–40 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Service Management Cloud — Routing rules and escalation policies](https://support.atlassian.com/jira-service-management-cloud/docs/what-are-routing-rules) | Public vendor documentation. Compare direct schedule routing with an escalation policy for an unacknowledged high-priority alert. Check first-match order, alert state conditions, plan limits, and team permissions. | About 25–40 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Service Management Cloud — Alert policies](https://support.atlassian.com/jira-service-management-cloud/docs/what-are-alert-policies/) | Public vendor documentation. Draft a filter that changes the priority or responder for matching alerts. Compare global and team policy order and verify current plan/admin availability. | About 20–30 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Service Management Cloud — Work categories](https://support.atlassian.com/jira-service-management-cloud/docs/how-categories-work-in-it-service-management-projects/) | Public vendor documentation. Map request types to categories and identify which incident, change, or review features become available. Check request types before turning a category off. | About 20–30 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Service Management Cloud — Incident chat, video, and alert priorities](https://support.atlassian.com/jira-service-management-cloud/docs/use-chat-and-video-tools-to-resolve-incidents-as-a-team/) | Public vendor documentation. Trace an incident from alert to responder chat and compare the alert/incident priority mapping. Check tenant connection, permissions, and current plan. | About 25–40 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Service Management Cloud — Request types and forms](https://support.atlassian.com/jira-service-management-cloud/docs/create-request-types-in-company-managed-projects/) | Public vendor documentation. Map customer-facing request types to work types, fields, and attached forms. Compare form settings and translation limits in the [form settings](https://support.atlassian.com/jira-service-management-cloud/docs/about-form-settings/) and [translation](https://support.atlassian.com/jira-service-management-cloud/docs/add-translations-to-a-form/) guides. Company-managed steps may not transfer to team-managed projects. | About 30–45 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Service Management Cloud — Add a form to a request portal](https://support.atlassian.com/jira-service-management-cloud/docs/add-a-form-to-the-portal-form-for-a-request-type/) | Public vendor documentation. Decide which questions belong on the request type and which belong in a form; trace a linked Jira field and a conditional form section. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Service Management Cloud — Approvals](https://support.atlassian.com/jira-service-management-cloud/docs/set-up-approvals/) | Public vendor documentation. Sketch approval steps, approvers, and approve/decline outcomes; distinguish preset approvers from customer-selected approvers and confirm workflow conditions. | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Service Management Cloud — Email requests](https://support.atlassian.com/jira-service-management-cloud/docs/connect-multiple-email-addresses-to-your-service-project/) | Public vendor documentation. Trace an inbound email through project address, request type, sender policy, and request permissions. Review [allowlist](https://support.atlassian.com/jira-service-management-cloud/docs/manage-your-allowlist/), [blocklist](https://support.atlassian.com/jira-service-management-cloud/docs/manage-your-blocklist/), and [disable email requests](https://support.atlassian.com/jira-service-management-cloud/docs/disable-all-email-request-to-the-email-channel/) controls separately. | About 25–40 minutes for selected reading and a paper exercise (library estimate) |
| [Jira Service Management Cloud — Virtual agent](https://support.atlassian.com/jira-service-management-cloud/docs/about-the-virtual-agent/) | Public vendor documentation. Review [standard flows](https://support.atlassian.com/jira-service-management-cloud/docs/about-standard-flows/), [default request type](https://support.atlassian.com/jira-service-management-cloud/docs/set-or-change-the-virtual-agent-default-request-type/), [AI answers](https://support.atlassian.com/jira-service-management-cloud/docs/activate-or-deactivate-ai-answers-in-the-virtual-agent/), and [conversation analysis](https://support.atlassian.com/jira-service-management-cloud/docs/use-conversation-data-to-improve-your-virtual-agents-performance). Check channel and plan limitations. | About 30–45 minutes for selected reading and a paper exercise (library estimate) |
| [Atlassian Learning — Managing Jira Service Projects for Cloud certification prep](https://community.atlassian.com/learning/course/managing-jira-service-projects-for-cloud-certification-prep-resources) | Public course outline lists eight 15-minute domain lessons. Start with the 15-minute portal/notification lesson, then follow the linked support docs below; an Atlassian account may be required to enroll, and the landing page does not establish full task coverage. | 2 hours published course time; Domain 5 lesson about 15 minutes |
| [Jira Service Management Cloud — Portal, groups, external links, and announcements](https://support.atlassian.com/jira-service-management-cloud/docs/brand-your-portal/) | Public vendor documentation. Compare [Legacy announcements](https://support.atlassian.com/jira-service-management-cloud/docs/add-announcements-to-your-portal-or-help-center/) with [Modern help-center behavior](https://support.atlassian.com/jira-service-management-cloud/docs/whats-different-in-the-modern-help-center/); sketch a portal using [request groups](https://support.atlassian.com/jira-service-management-cloud/docs/organize-request-types-into-portal-groups/) and [external links](https://support.atlassian.com/jira-service-management-cloud/docs/add-links-to-external-resources-in-your-portal/). | About 30–45 minutes for selected reading and a Legacy/Modern comparison worksheet (library estimate) |
| [Jira Service Management Cloud — Widget setup](https://support.atlassian.com/jira-service-management-cloud/docs/embed-a-widget-onto-a-web-page/) | Public vendor documentation. Choose a default request type, compare basic and virtual-agent behavior, and check required fields and article permissions before embedding. The widget is a separate website embed. | About 20–30 minutes for reading and a configuration checklist; embedding needs an authorized portal and control of the target page (library estimate) |
| [Jira Service Management Cloud — Languages and translations](https://support.atlassian.com/jira-service-management-cloud/docs/what-is-language-support/) | Public vendor documentation. Inventory the [default and additional languages](https://support.atlassian.com/jira-service-management-cloud/docs/why-change-the-customer-portal-default-language-to-match-the-customers/) and check translation coverage for portal, request types, notifications, email templates, and help-center text using the [custom-content translation guide](https://support.atlassian.com/jira-service-management-cloud/docs/review-or-update-translations-for-custom-content/). | About 25–40 minutes for selected reading and a language/surface checklist (library estimate) |
| [Jira Service Management Cloud — Customer notifications and shared responses](https://support.atlassian.com/jira-service-management-cloud/docs/edit-the-content-of-your-customer-notifications/) | Public vendor documentation. Map an event to recipients and subject/body settings, compare [customer and internal notifications](https://support.atlassian.com/jira-service-management-cloud/docs/what-notifications-do-my-customers-and-service-desk-team-receive/), check [team-managed internal settings](https://support.atlassian.com/jira-service-management-cloud/docs/customize-internal-notifications-in-team-managed-projects/), then draft a [shared canned response](https://support.atlassian.com/jira-service-management-cloud/docs/create-a-canned-response/). | About 30–45 minutes for selected reading and a paper exercise. Editing may require a space admin and an eligible plan; verify tenant settings (library estimate) |
| [Atlassian Automation — Triggers, actions, and rule details](https://support.atlassian.com/cloud-automation/docs/jira-automation-triggers/) | Public vendor documentation. Draft an SLA-triggered rule with an Assets update. Compare an [Assets-field action](https://support.atlassian.com/cloud-automation/docs/jira-automation-actions/) with [rule details](https://support.atlassian.com/cloud-automation/docs/what-are-rule-details-in-atlassian-automation/), [service limits](https://support.atlassian.com/cloud-automation/docs/automation-service-limits), and [Performance Insights](https://support.atlassian.com/cloud-automation/docs/view-performance-insights-for-automation-rules/). | About 30–45 minutes for selected reading and a paper exercise (library estimate) |
