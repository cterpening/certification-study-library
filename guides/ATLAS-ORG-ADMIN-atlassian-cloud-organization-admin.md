---
exam_code: ATLAS-ORG-ADMIN
vendor_id: atlassian
official_blueprint: https://community.atlassian.com/learning/certifications/atlassian-cloud-organization-admin
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# ATLAS-ORG-ADMIN Atlassian Cloud Organization Admin Study Guide

> **Independent AI-assisted resource — Published draft.** The issuer controls assessment content and delivery. All practice is original.

> **About related items:** Callouts with the `Related item:` prefix provide context beyond the published objective map. They do not add an exam objective.

**VERIFY CURRENT.** Proctored online, 90 minutes, 45 questions, 33 correct to pass. Valid 24 months. The Atlassian Cloud Organization Admin certification exam is for Atlassian organization admins who want to prove they have the skills to configure and manage Atlassian Cloud sites and products to support their organization.

**Scope limits.** Formal prerequisites not verified. Detailed IDs and assessment code unconfirmed. The captured issuer listing publishes four domains and weights but no detailed subobjective list; the study prompts below are library-authored interpretations, not vendor-published subobjectives.

**Lookup key.** The issuer page does not publish a short exam code. ATLAS-ORG-ADMIN is this library’s lookup key.

## Published topic map

| Published domain | Published weight | Library study prompts |
|---|---:|---|
| [Atlassian organizations](#domain-1) | 25% | Administrative boundaries and role ownership |
| [App & site management](#domain-2) | 25% | Product access and scope of changes |
| [User management & access control](#domain-3) | 34% | Identity, claims, groups, and access traces |
| [Atlassian Guard & advanced administration](#domain-4) | 16% | Separate security policy from app authorization |

**Scope note.** Use the dated public outline and verify the edition shown for your appointment.

## Atlassian organizations {#domain-1}

[Published atlassian organizations domain](<https://community.atlassian.com/learning/certifications/atlassian-cloud-organization-admin>) · **25%**

### Library study prompts

- Separate organization administration from app administration and identify the right owner for a requested change.
- Compare centralized user management with an app's own administrative settings.
- Plan how organizations, sites, and apps relate before assigning access.

### Study model

An organization is the administrative boundary for Atlassian Cloud. A site hosts one or more apps, and app access is granted inside that structure. A person who administers an app may not be able to change organization-level identity settings; an organization administrator may not automatically have every app-specific permission. Start a request by identifying the affected object, then select the least broad role that can complete it. Atlassian's role guide distinguishes organization, user access, and app administration, but exact capabilities vary with the account model and current product. [Review the current administrator role definitions](https://support.atlassian.com/user-management/docs/what-are-the-different-types-of-admin-roles/).

### Apply and check

**Scenario:** A product admin is asked to claim a company email domain and also change one app's project settings. Assign the identity change to an authorized organization or user access administrator, and the project change to the app's appropriate admin. Verify both independently.

**Knowledge check:** Why should one admin role not be assumed to cover both requests?

**Reasoning:** The tasks cross different control boundaries. Role names and effective permissions must be checked for each organization, site, and app.

## App & site management {#domain-2}

[Published app & site management domain](<https://community.atlassian.com/learning/certifications/atlassian-cloud-organization-admin>) · **25%**

### Library study prompts

- Connect the organization, sites, apps, and product access in a proposed administration change.
- Distinguish app administration from site and organization administration.
- Check the impact and ownership of a change before it is applied across sites.

### Study model

Treat an organization as the outer administrative boundary, sites as hosting and identity contexts, and apps as separately permissioned services. A request to configure a Jira setting is not the same as a request to change site access or organization policy. Record which site and app are in scope, the current administrator role, and whether the change is local or centrally managed. The official role guide is a starting point; use the live Atlassian admin interface to confirm current assignment paths and scope before changing access. [Atlassian's role overview](https://support.atlassian.com/user-management/docs/what-are-the-different-types-of-admin-roles/).

### Apply and check

**Scenario:** A group can sign in but members cannot open a newly added app. Compare product access, app membership, and app-specific permissions instead of broadening organization roles.

**Knowledge check:** A person can sign in to a site but cannot use one app. Which boundary should be checked first?

**Reasoning:** Check that the person has access to that product and the required app-level permission. Site sign-in alone does not establish app authorization.

## User management & access control {#domain-3}

[Published user management & access control domain](<https://community.atlassian.com/learning/certifications/atlassian-cloud-organization-admin>) · **34%**

### Library study prompts

- Verify a domain and distinguish domain verification from account claiming.
- Manage users and groups while checking product access and application permissions separately.
- Trace an access failure through organization, site, product, group, and app boundaries.
- Identify when automatic account management or another administrator is responsible.

### Study model

Domain verification proves control of a domain. It does not by itself explain which accounts have been claimed or what each account can do. A useful access trace follows the identity from the verified domain and managed-account state through group membership and product access to the app permission that protects the requested resource. When access is missing, capture the user, site, app, group, and exact denied action. Avoid using a broad role as a diagnostic shortcut. [Atlassian's domain-management guide](https://support.atlassian.com/user-management/docs/verify-a-domain-to-manage-accounts/) explains verification and account management; confirm the current manual or automatic claim behavior for the organization.

### Apply and check

**Scenario:** A verified domain exists, but one employee's account still appears unmanaged and cannot enter Jira. Check the account's exact domain, claim status, product access, and Jira permission in that order; do not infer that verification claimed every account.

**Knowledge check:** What does domain verification establish, and what does it not establish?

**Reasoning:** It establishes control of the domain. It does not prove that every matching account was claimed, licensed, or granted access to a particular app or resource.

## Atlassian Guard & advanced administration {#domain-4}

[Published atlassian guard & advanced administration domain](<https://community.atlassian.com/learning/certifications/atlassian-cloud-organization-admin>) · **16%**

### Library study prompts

- Recognize the published scope for Atlassian Guard and advanced organization controls.
- Separate identity and security policy from app permissions and user workflow configuration.
- Confirm current plan, rollout, and organization eligibility before relying on a named control.

### Study model

The issuer names Atlassian Guard and advanced administration as a distinct exam domain, but its public outline does not enumerate every control or establish current plan availability. Use a layered model: identity and organization controls govern who can authenticate or be centrally managed; app roles and permissions govern what that identity can do in a product. **VERIFY CURRENT:** check the live Guard documentation, plan entitlement, rollout state, and administrator role before promising a specific security feature. This guide does not claim a particular Guard control is included in every plan.

### Apply and check

**Scenario:** A security request asks for a centralized policy and a Jira project permission change. Document the identity/security objective and the app resource separately, then route each to the correct administrator and confirm the current subscription entitlement.

**Knowledge check:** Why can a Guard policy change fail to grant access to a Jira project?

**Reasoning:** Identity and security controls do not replace app or project authorization. Confirm both the user's identity state and the project permission path.

**Related item:** Identity lifecycle is adjacent to this exam's administration tasks. Keep account creation, authentication, and app authorization as separate checks when diagnosing an access request.

## Integrated practice

Use the domain scenarios as a single change review. Write the actor, target object, access boundary, expected result, failure signal, and evidence needed to reverse or escalate the change. This is a paper exercise; no paid site, exam booking, or live product configuration was tested.

## Readiness checklist

- [ ] [Explain atlassian organizations](#domain-1) using the published subobjectives and one failure case.
- [ ] [Explain app & site management](#domain-2) using the published subobjectives and one failure case.
- [ ] [Explain user management & access control](#domain-3) using the published subobjectives and one failure case.
- [ ] [Explain atlassian guard & advanced administration](#domain-4) using the published subobjectives and one failure case.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Organization](#domain-1) | Outer administrative boundary for Atlassian Cloud; confirm which sites it contains. |
| [Site](#domain-2) | Cloud hosting context containing product apps and site-level administration. |
| [App](#domain-2) | A product such as Jira or Confluence with its own access and configuration. |
| [Organization administrator](#domain-1) | Role for organization-wide administration; verify its current abilities. |
| [User access administrator](#domain-3) | Role involved in managing user access; exact scope depends on current setup. |
| [App administrator](#domain-2) | Administrator for one app's configuration and permissions. |
| [Centralized management](#domain-3) | Identity administration managed at organization level. |
| [Original user management](#domain-3) | User administration handled through an app or earlier management model. |
| [Product access](#domain-3) | Whether an account can use a product app. |
| [App permission](#domain-3) | Authorization for an action or resource inside an app. |
| [Domain verification](#domain-1) | Proof that the organization controls a domain. |
| [Domain claim](#domain-3) | Bringing matching accounts under organization management; check claim state. |
| [Managed account](#domain-3) | An account subject to organization-controlled account settings. |
| [Unmanaged account](#domain-3) | An account not yet centrally managed by the organization. |
| [Group](#domain-3) | A set of accounts that may be used in access assignments. |
| [Authentication](#domain-3) | The process used to establish a user's identity. |
| [Authorization](#domain-3) | The decision about what an authenticated account may do. |
| [Least privilege](#domain-3) | Grant only the role and access needed for a task. |
| [Access trace](#domain-3) | Stepwise check from account identity to the denied resource. |
| [Guard](#domain-4) | Atlassian's security and access product family; check current scope and plan. |
| [Security policy](#domain-4) | Organization control whose availability and effect need current confirmation. |
| [Account lifecycle](#domain-3) | Creation, management, suspension, and removal of account access. |
| [Site membership](#domain-3) | A user's relationship to a specific site. |
| [App membership](#domain-3) | A user's access relationship to a product within a site. |
| [Admin boundary](#domain-1) | The object or layer over which an administrator can make changes. |
| [Role assignment](#domain-3) | Association of a person or group with an administrative role. |
| [Provisioning](#domain-3) | Creating or updating account and access state from an identity source. |
| [Audit evidence](#domain-4) | Recorded details used to establish what changed and by whom. |
| [Plan entitlement](#domain-4) | Feature access determined by the current subscription plan. |
| [Rollout state](#domain-4) | Whether a feature is available to a particular tenant or organization. |
| [Identity control](#domain-3) | A rule governing authentication or account management. |
| [Product control](#domain-2) | A rule governing access or configuration in one application. |
| [Admin request](#domain-1) | A change request that should name target, owner, and expected access effect. |
| [Access failure](#domain-3) | A denied action that should be diagnosed at its exact permission boundary. |
| [Verification evidence](#domain-4) | Current evidence that a role or setting has the expected effect. |

**Curated starting point.** The resources below are selected entry points, not a complete list and not a requirement to consume every item. Match their scope to the objectives above.

## Places to learn

| Resource | Access | Estimated time |
|---|---|---:|
| [Issuer assessment listing](https://community.atlassian.com/learning/certifications/atlassian-cloud-organization-admin) | Match the title and edition. Confirm delivery directly. | About 5–10 minutes to confirm title and edition (library estimate) |
| [Atlassian Cloud admin roles](https://support.atlassian.com/user-management/docs/what-are-the-different-types-of-admin-roles/) | Public vendor documentation. Practice requires an authorized environment. Assign responsibility for a directory change, site access and an app setting. Identify which task needs an organization administrator. Administration and app access are distinct. Check the user management model in use | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
| [Organization admin abilities for cloud apps](https://support.atlassian.com/organization-administration/docs/organization-admin-abilities-for-cloud-products/) | Public vendor documentation. Practice requires an authorized environment. Compare an organization administrator with a Jira administrator for a proposed change. Record which permissions apply across the organization and which belong to one app. Scope depends on the app and the roles assigned to the account | About 20–35 minutes for selected reading and a paper exercise (library estimate) |
