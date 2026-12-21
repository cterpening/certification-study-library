---
exam_code: ACP-220
vendor_id: atlassian
official_blueprint: https://community.atlassian.com/learning/certifications/confluence-admin-certification
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# ACP-220 Confluence Administration for Cloud Study Guide

> **Independent AI-assisted resource — Published draft.** The issuer controls assessment content and delivery. All practice is original.

> **About related items:** Callouts with the `Related item:` prefix provide context beyond the published objective map. They do not add an exam objective.

**VERIFY CURRENT.** Proctored online, 180 minutes, 61 questions, 41 correct to pass. Valid 24 months. The Confluence Administration for Cloud certification is for Confluence admins who want to prove their expertise.

**Scope limits.** Formal prerequisites not verified.

**Weight note.** The issuer’s rounded percentages total 99%. Values below are unchanged.

## Published topic map

| Domain | Published weight | Published subobjectives |
|---|---:|---:|
| [Access and permissions](#domain-1) | 21% | 4 |
| [Site configuration](#domain-2) | 13% | 3 |
| [Security and data management](#domain-3) | 11% | 2 |
| [Look and feel](#domain-4) | 8% | 2 |
| [Space setup and general settings](#domain-5) | 15% | 3 |
| [Content administration](#domain-6) | 13% | 2 |
| [Automation rules](#domain-7) | 11% | 3 |
| [Monitor Confluence site performance](#domain-8) | 7% | 2 |

**Scope note.** Published issuer figures add to 99%; the source does not explain the difference. The displayed weights are preserved without normalization.

**Detailed issuer outline:** [Open the dated exam topics PDF](https://assets.ctfassets.net/xkfunaz6zr9g/2Cli2MYrFDSsLDNG5VsZi0/c81e75cd5951f2c895745ce2a4103676/CandL-ACP-220_Confluence_Administration_for_Cloud_Exam_Topics-030625-165125.pdf)

## Access and permissions {#domain-1}

[Published access and permissions domain](<https://community.atlassian.com/learning/certifications/confluence-admin-certification>) · **21%**

### Published subobjectives

- 1.1 Choose app-admin escalation and manage space admins.
- 1.2 Configure anonymous/site access and evaluate guest or licensed-user access paths.
- 1.3 Grant space access, public links, page/content rights, export/admin rights, copied/default permissions, and self-recovery.
- 1.4 Troubleshoot inherited page restrictions, moved content, macros, restored defaults, user settings, admin key, and additive direct/group permissions.

### Study model

Confluence access is layered. Global permissions control site-wide capabilities; space permissions determine what people may do in a space; page restrictions narrow view/edit access and can be inherited through a page tree. Direct user and group permissions can combine, so inspect all grant sources. When content is moved or restored, recheck its parent, location, and inherited restrictions. A guest, anonymous visitor, licensed user, and app administrator have different access models. **VERIFY CURRENT:** anonymous links, guest allowances, admin key, and account limits depend on current plan and site configuration. [Confluence's permissions model](https://support.atlassian.com/confluence-cloud/docs/what-are-confluence-cloud-permissions-and-restrictions).

### Apply and check

**Scenario:** A user can open a page directly but cannot see it through an included excerpt on another page. Check permissions on the source and destination pages, parent restrictions, and the user's groups before changing space-wide access.

**Knowledge check:** Why can a child page be inaccessible even when the user has space access?

**Reasoning:** A page restriction can narrow inherited space access, and parent restrictions or multiple group grants can change the effective result.

## Site configuration {#domain-2}

[Published site configuration domain](<https://community.atlassian.com/learning/certifications/confluence-admin-certification>) · **13%**

### Published subobjectives

- 2.1 Set landing page/company hub, date/time formats, attachment limits, and global language.
- 2.2 Configure recommendation email, sending domain, shortcut links, and user notification controls.
- 2.3 Choose blueprints or templates; create global/space templates, variables, labels, and manage blueprints; use the Create from Template macro to standardize page creation.

### Study model

Site defaults define the starting experience, but individual spaces and users can have additional settings. A blueprint is a set containing one or more templates, and a template is a reusable content structure that can create one or multiple pages. Administrators can enable or disable global blueprints and create custom templates for a site or space. Users have separate display-language and notification preferences. [Atlassian explains the template distinction and administrator controls](https://support.atlassian.com/confluence-cloud/docs/administer-global-templates/) and [user settings](https://support.atlassian.com/confluence-cloud/docs/edit-your-user-settings/). Its [configuration index](https://support.atlassian.com/confluence-cloud/docs/configure-confluence-cloud/) links the current settings for [default language](https://support.atlassian.com/confluence-cloud/docs/choose-a-default-language/), [date and time formats](https://support.atlassian.com/confluence-cloud/docs/configure-time-and-date-formats/), [email sender domain](https://support.atlassian.com/confluence-cloud/docs/customize-the-email-domain-sending-confluence-emails/), and [attachment uploads](https://support.atlassian.com/confluence-cloud/docs/upload-a-file/). **VERIFY CURRENT:** available language, attachment limits, email behavior, and exact menu locations in the live site.

The Create from Template macro places a button on a page or live doc and opens a new page using a chosen blueprint or custom template. Use it when contributors need a repeatable creation path from an existing page. [Atlassian documents the macro and its template, page type, title, and space parameters](https://support.atlassian.com/confluence-cloud/docs/insert-the-create-from-template-macro/).

### Apply and check

**Scenario:** A team wants a standard project brief created from a page button without adding a global creation option. Create an eligible custom template, add a Create from Template macro, then verify the selected template, destination space, and generated title.

**Knowledge check:** How does a blueprint differ from a template?

**Reasoning:** A blueprint packages one or more templates; a template supplies reusable page content and may create one or multiple pages. Administrators can manage global blueprints and author custom templates. The macro can use an eligible blueprint or custom template.

## Security and data management {#domain-3}

[Published security and data management domain](<https://community.atlassian.com/learning/certifications/confluence-admin-certification>) · **11%**

### Published subobjectives

- 3.1 Control search-engine visibility, default/new-space permissions, public links, analytics access, and global permissions for creating spaces and managing personal spaces.
- 3.2 Find macro use and space activity/size; import/export, back up, archive, delete, and restore data; configure app links and the app navigator.

### Study model

Security settings govern discovery and access; data-management tasks govern lifecycle and portability. Check public-link and anonymous-access settings independently from search-engine visibility. Global permissions control capabilities such as creating spaces and managing a personal space, while default space permissions shape access for new spaces; [Atlassian documents these controls separately](https://support.atlassian.com/confluence-cloud/docs/manage-global-permissions/). Jira and Confluence apps deployed in the same cloud site connect through app links; links across sites may require manual setup. Check the current OAuth and connection requirements before adding a link. [Atlassian describes cloud app links](https://support.atlassian.com/migration/docs/integrate-your-atlassian-products-after-the-migration/) and [AppLinks configuration and authentication](https://support.atlassian.com/jira-cloud-administration/docs/use-applinks-to-link-to-atlassian-products/). The application navigator can include a link to Confluence home when a space overview is used as the landing page. [Atlassian documents landing-page and app-switcher controls](https://support.atlassian.com/confluence-cloud/docs/configure-the-site-homepage/). **VERIFY CURRENT:** navigation labels, cross-site link behavior, OAuth options, and plan-specific availability. Before retiring an app or macro, inventory where it is used and identify overlapping capabilities. Atlassian's [site backup documentation](https://support.atlassian.com/confluence-cloud/docs/create-a-site-backup) states that backups include pages and selected user/group settings, not the full user/group settings set; cloud recovery backups are not a rollback mechanism. Treat an export as a separate operation, and compare the [documented export scope](https://support.atlassian.com/confluence-cloud/docs/export-content-to-word-pdf-html-and-xml) with the planned recovery. The [content deletion and restore guide](https://support.atlassian.com/confluence-cloud/docs/delete-restore-or-purge-a-page/) covers location and inherited-permission effects. **VERIFY CURRENT:** backup contents, supported export formats, and retention/restore scope before a recovery plan.

### Apply and check

**Scenario:** A site backup restores pages but a linked app navigator entry is missing. Compare the backup's documented scope with separately configured application links and navigator settings before concluding the restore is corrupt.

**Knowledge check:** Why should a page backup not be assumed to restore every site setting?

**Reasoning:** Content backup scope and global configuration scope can differ. Verify which entities the current backup supports and record separate settings.

## Look and feel {#domain-4}

[Published look and feel domain](<https://community.atlassian.com/learning/certifications/confluence-admin-certification>) · **8%**

### Published subobjectives

- 4.1 Standardize navigation, logo, colors, themes, headers/footers, PDF exports, and announcements.
- 4.2 Customize space templates, featured/promoted categories, themes, layout, and PDF export.

### Study model

Global appearance is inherited by spaces unless a space-level customization overrides it. Choose a small set of site-wide brand elements, then document where a local override is intentional. Standardized PDF exports and announcements should be reviewed in the rendered result because output and navigation can differ from the editor. [Atlassian documents global and space-level look-and-feel settings](https://support.atlassian.com/confluence-cloud/docs/change-the-look-and-feel-of-confluence-cloud/). **VERIFY CURRENT:** theme capabilities, supported customization, and available template categories in the live edition.

### Apply and check

**Scenario:** A space does not show the current site color scheme. Check whether a local theme or space customization overrides the global setting before changing the site branding again.

**Knowledge check:** Where should you look first when one space ignores a global appearance change?

**Reasoning:** Inspect its space-level theme and customizations, since local appearance may override inherited global settings.

## Space setup and general settings {#domain-5}

[Published space setup and general settings domain](<https://community.atlassian.com/learning/certifications/confluence-admin-certification>) · **15%**

### Published subobjectives

- 5.1 Select a space template, visibility, permissions, name, icon, and key at creation.
- 5.2 Manage description/home page/categories, admins, content status, avatars, suggestions, features, and content-manager actions.
- 5.3 Export data; move pages and troubleshoot changed permissions; use include-page/excerpt patterns when appropriate.

### Study model

Create a space from the intended template and decide visibility and permissions before adding content. Its key and ownership are operational identifiers; confirm naming and audience before publishing. Atlassian's [space creation guide](https://support.atlassian.com/confluence-cloud/docs/create-a-space/) documents name, icon, key, and permission choices; the [space overview guide](https://support.atlassian.com/confluence-cloud/docs/set-up-your-space-homepage/) covers its home page. The [Content Manager guide](https://support.atlassian.com/confluence-cloud/docs/manage-your-content-tree/) documents archive, delete, ownership, status, and automation actions, with plan-dependent availability. When moving a page between spaces, compare source and destination permissions and parent relationships. **VERIFY CURRENT:** available space features, content-manager plan requirements, and conversion options before a migration.

### Apply and check

**Scenario:** A team plans to move a page tree between restricted spaces. Inventory affected descendants, included pages, and user groups, then test the move and verify access from both spaces before completing the migration.

**Knowledge check:** What must be rechecked after moving a page across spaces?

**Reasoning:** Its destination parent, inherited restrictions, space permissions, and any embedded content references.

## Content administration {#domain-6}

[Published content administration domain](<https://community.atlassian.com/learning/certifications/confluence-admin-certification>) · **13%**

### Published subobjectives

- 6.1 Restore and organize page trees, reorder content, inspect attachments/labels, and handle page ownership.
- 6.2 Archive, delete, and purge content; trace incoming links/children/macros; find hidden, archived, restricted, and undefined-link content.

### Study model

Page-tree structure affects navigation and can also affect inherited permissions. Archiving hides content from normal navigation/search while preserving a recovery path; deleting sends content to trash, with permanent removal after purge. Restoring deleted content may return it to the space root and lose inherited permission/location context, so check both after recovery. Before deletion, inspect children, incoming links, and macros. [Atlassian documents the restore behavior and link impact](https://support.atlassian.com/confluence-cloud/docs/delete-restore-or-purge-a-page/).

### Apply and check

**Scenario:** A restored page is visible in the space but no longer appears in the old sidebar branch and some users can now view it. Re-establish the intended location and restrictions after confirming the page and parent permissions.

**Knowledge check:** What two changes can occur when a deleted page is restored?

**Reasoning:** It can return at the space root and lose inherited permissions, so location and access must be deliberately restored.

## Automation rules {#domain-7}

[Published automation rules domain](<https://community.atlassian.com/learning/certifications/confluence-admin-certification>) · **11%**

### Published subobjectives

- 7.1 Recommend flows for child-page creation and labelled content workflows.
- 7.2 Import/export rules, create smart buttons, and configure triggers, conditions, actions, and branches.
- 7.3 Scope rules by space/site, troubleshoot audit logs, ownership and actor permissions, and monitor usage and trends.

### Study model

An automation flow is a sequence of trigger, conditions, and actions executed by an actor. A global rule and a space rule have different audiences and blast radius. Use a narrow test space, one positive case, and one no-match case before enabling a rule more broadly; inspect actor permissions and the execution record. Published automation examples in the exam outline may change, so treat named AI or notification examples as scope evidence from the dated blueprint, not as an assurance that the feature is available on every plan. [Confluence automation concepts](https://support.atlassian.com/confluence-cloud/docs/what-is-confluence-automation/).

### Apply and check

**Scenario:** A rule is enabled globally but creates pages in a space where it should not run. Check rule scope, actor permissions, matched conditions, and audit records before disabling unrelated space flows.

**Knowledge check:** Why test both a matching and nonmatching page?

**Reasoning:** The matching case checks the intended action; the nonmatching case detects overbroad conditions and unintended content changes.

## Monitor Confluence site performance {#domain-8}

[Published monitor confluence site performance domain](<https://community.atlassian.com/learning/certifications/confluence-admin-certification>) · **7%**

### Published subobjectives

- 8.1 Use Mission Control and analytics to inspect views, spaces/content/search spikes, guest access, inactive owners, and search terms.
- 8.2 Filter the audit log by date, keyword, user, event, or change and set retention.

### Study model

Performance monitoring combines usage signals with change history. A spike in searches or content views can reflect a launch, a broken navigation path, or a real access issue; compare it with the affected population and time window before intervening. Analytics describe use, while the audit log records selected administrative events. It does not necessarily record all content edits, so use page history for those. **VERIFY CURRENT:** Mission Control availability and audit retention options. [The audit log guide](https://support.atlassian.com/confluence-cloud/docs/view-the-audit-log/) documents event filters and retention controls.

### Apply and check

**Scenario:** A page-view spike follows a space permission change. Compare analytics by time and audience, then search the audit log for permission events and inspect content history if the question concerns edits.

**Knowledge check:** Can the audit log prove that page text was edited?

**Reasoning:** Not necessarily. The audit log covers selected configuration and administrative events; content edits are checked in page version history.

**Related item:** Information lifecycle and recovery planning sit beside Confluence administration. A content restore does not automatically restore its prior location or inherited access, so verify both after recovery.

## Integrated practice

Use the domain scenarios as a single change review. Write the actor, target object, access boundary, expected result, failure signal, and evidence needed to reverse or escalate the change. This is a paper exercise; no paid site, exam booking, or live product configuration was tested.

## Readiness checklist

- [ ] [Explain access and permissions](#domain-1) using the published subobjectives and one failure case.
- [ ] [Explain site configuration](#domain-2) using the published subobjectives and one failure case.
- [ ] [Explain security and data management](#domain-3) using the published subobjectives and one failure case.
- [ ] [Explain look and feel](#domain-4) using the published subobjectives and one failure case.
- [ ] [Explain space setup and general settings](#domain-5) using the published subobjectives and one failure case.
- [ ] [Explain content administration](#domain-6) using the published subobjectives and one failure case.
- [ ] [Explain automation rules](#domain-7) using the published subobjectives and one failure case.
- [ ] [Explain monitor confluence site performance](#domain-8) using the published subobjectives and one failure case.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Global permission](#domain-1) | Site-wide capability granted to an account or group. |
| [Space permission](#domain-1) | Permission to use or administer a particular space. |
| [Page restriction](#domain-1) | Page-level rule that narrows who can view or edit content. |
| [Inherited restriction](#domain-1) | Restriction passed from a parent page in the content tree. |
| [Anonymous access](#domain-1) | Access available without signing in; verify where it is enabled. |
| [Guest](#domain-1) | Limited-access account associated with a designated space. |
| [Public link](#domain-1) | Link that can expose selected content beyond normal authenticated access. |
| [Admin key](#domain-1) | Administrative access mechanism with plan restrictions; verify current behavior. |
| [Add pages permission](#domain-1) | Space permission related to creating or editing page content. |
| [Additive grants](#domain-1) | Effective access may combine direct and group permissions. |
| [App admin](#domain-1) | Confluence administrator who can manage app settings and access. |
| [Landing page](#domain-2) | Default page or hub displayed for the site. |
| [Company hub](#domain-2) | Centralized company information entry point. |
| [Blueprint](#domain-2) | Creation path that can bundle one or more templates. |
| [Template](#domain-2) | Reusable page content structure. |
| [Template variable](#domain-2) | Prompt or value used when creating from a template. |
| [Global blueprint](#domain-2) | Creation blueprint enabled at site scope. |
| [Attachment limit](#domain-2) | Configured constraint on file upload size/count. |
| [Notification preference](#domain-2) | Setting affecting a user's update messages. |
| [Search-engine visibility](#domain-3) | Whether external search tools can index public content. |
| [Default space permission](#domain-3) | Permission baseline used when creating spaces. |
| [Macro](#domain-3) | Page component that embeds or transforms content. |
| [Space report](#domain-3) | Usage or size summary for one space. |
| [Backup scope](#domain-3) | Data entities that the backup process includes. |
| [Space export](#domain-3) | Portable representation of space content. |
| [Application link](#domain-3) | Configured connection between Atlassian apps. |
| [Application navigator](#domain-3) | UI for opening available Atlassian apps. |
| [Global theme](#domain-4) | Appearance settings inherited across a site. |
| [Space theme](#domain-4) | Appearance override for an individual space. |
| [PDF export format](#domain-4) | Layout used when converting pages to PDF. |
| [Header and footer](#domain-4) | Site-level branded areas around content. |
| [Promoted template](#domain-4) | Template surfaced prominently in the creation browser. |
| [Space key](#domain-5) | Short identifier used in a space address and references. |
| [Content status](#domain-5) | Lifecycle label describing page or content state. |
| [Content manager](#domain-5) | Interface for selected content lifecycle operations. |
| [Page tree](#domain-5) | Parent-child hierarchy used to organize pages. |
| [Archive](#domain-5) | Hide content from normal use while retaining it for recovery. |
| [Trash](#domain-6) | Temporary holding area for deleted content before purge. |
| [Purge](#domain-6) | Permanent removal from trash. |
| [Undefined link](#domain-6) | Link target that no longer resolves to a page. |
| [Include page macro](#domain-6) | Macro that displays another page's content. |
| [Excerpt macro](#domain-6) | Reusable portion of a page embedded elsewhere. |
| [Attachment label](#domain-6) | Tag used to organize and filter attachments. |
| [Automation actor](#domain-7) | Identity whose permissions are used by a rule. |
| [Automation branch](#domain-7) | Rule path applied to related pages or content. |
| [Audit log](#domain-7) | Record of selected administrative events and changes. |
| [Flow scope](#domain-7) | Spaces or site where an automation can act. |
| [Mission Control](#domain-8) | Usage/administration view named by the exam outline. |
| [Content analytics](#domain-8) | Signals about views, searches, and use of content. |
| [Inactive owner](#domain-8) | Page owner account that is no longer actively managed. |
| [Audit retention](#domain-8) | Configured duration for keeping audit records. |
| [Page history](#domain-8) | Version record for edits to page content. |

**Curated starting point.** The resources below are selected entry points, not a complete list and not a requirement to consume every item. Match their scope to the objectives above.

## Places to learn

| Resource | Access | Estimated time |
|---|---|---:|
| [Issuer assessment listing](https://community.atlassian.com/learning/certifications/confluence-admin-certification) | Match the title and edition. Confirm delivery directly. | About 5–10 minutes to confirm title and edition (library estimate) |
| [Confluence Cloud permission structure](https://support.atlassian.com/confluence-cloud/docs/what-are-confluence-cloud-permissions-and-restrictions) | Public vendor documentation. Practice requires an authorized environment. Trace access from global permissions through a space to a restricted page. Check plan and space settings | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Confluence Cloud global permissions](https://support.atlassian.com/confluence-cloud/docs/manage-global-permissions/) | Public vendor documentation. Practice requires an authorized environment. Compare permission to create spaces with permission to administer existing spaces. Plan and admin role affect available settings | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
