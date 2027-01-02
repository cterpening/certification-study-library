---
exam_code: SC-401
vendor_id: microsoft
official_blueprint: https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-401
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: source-validated
last_verified: 2026-10-28
upcoming_change_status: none-announced
upcoming_change_checked: 2026-10-28
---

# SC-401 Administering Information Security in Microsoft 365 Study Guide

[November 20 source check and study resources](../docs/research/2026-11-20-microsoft-refresh-group-04.md#sc-401)

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** The October 28, 2026 team refresh reconciles the complete guide and detailed objectives with current public exam, product and learning evidence. See the [October group report](../docs/research/2026-10-28-microsoft-refresh-group-02.md#sc-401) and [sources-and-objectives record](../docs/SOURCE-VALIDATION.md#sc-401-coverage-record). Source conflicts and unexecuted exercises remain explicit. This is not human review or live product validation. The [official blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-401) is authoritative.

**Current baseline:** Skills measured as of October 28, 2026.<br>
**Exam state:** Active; the credential page lists no retirement date.<br>
**Blueprint reconciliation (October 28, 2026):** The October 28, 2026 English outline is the accepted current scope. The revision distinguishes labels for Teams/Groups/SharePoint containers from labels for Power BI items. An earlier review treated the credential page’s October 14 metadata update as a conflicting scope date. The current credential page does not make a separate October 14 effective-scope announcement; the study-guide heading states October 28. Keep page-update metadata and objective-effective dates distinct. No new weighting is inferred. Historical objective bytes and dated reviews are preserved. Recheck localized appointment timing separately.<br>
**Practice Assessment:** Use the [Practice Assessment on AI Skills Navigator](https://learn.microsoft.com/en-us/credentials/certifications/information-security-administrator/) through the credential page. Microsoft no longer updates the legacy Learn assessments.<br>
**Official source:** [SC-401 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-401)

## How to use this guide

SC-401 tests operational data protection, not the ability to recognize portal names. For each requirement, identify the data, classifier, control, location, user or device experience, evidence, exception path, and recovery action. Practice proving both a match and a safe nonmatch; a policy that blocks everything is as poorly designed as one that detects nothing.

Use this chain throughout the guide:

```text
data and business requirement
  -> classifier, label, user/device, location, and risk context
  -> preventive or detective policy and precedence
  -> simulation, rollout, exception, and user experience
  -> alert, audit, investigation, retention, and recovery evidence
```

Read Sections 1–3, work all three integrated scenarios, complete or tabletop the nine labs, and answer the 42 original checks. Use a disposable Microsoft 365 developer or lab tenant with synthetic data. Purview, Microsoft 365 E5, Defender for Cloud Apps, Defender for Endpoint, OCR, Audit Premium, Insider Risk Management, forensic evidence, and AI security capabilities can require specific licenses, billing, roles, supported clients, and tenant configuration. Verify those prerequisites before a lab and remove test policies afterward.

> **About related items:** A `Related item:` callout adds prerequisite, operational, architectural, or adjacent context that makes the current topic easier to understand. It is useful supporting knowledge, not a claim that the item appears verbatim in the published exam objectives.

## Objective map

The certification is intermediate. Microsoft expects familiarity with Microsoft 365 services, PowerShell, Microsoft Entra, Microsoft Defender XDR, and Microsoft Defender for Cloud Apps. The [credential page](https://learn.microsoft.com/en-us/credentials/certifications/information-security-administrator/) lists a 100-minute exam and annual renewal.

| Official domain | Weight | Operating question |
|---|---:|---|
| Implement information protection | 30–35% | How is sensitive data discovered, classified, labeled, encrypted, and protected across cloud, endpoint, on-premises, and email boundaries? |
| Implement data loss prevention and retention | 30–35% | How are risky actions controlled while required content is retained, disposed of, found, and recovered? |
| Manage risks, alerts, and activities | 30–35% | How are insider and AI-related data risks detected, investigated, evidenced, and reduced without bypassing privacy or due process? |

### Published objective-to-guide map

| Published objective area | Primary coverage | Practice evidence |
|---|---|---|
| Requirements, sensitive information types, fingerprinting, EDM, classifiers, explorers, and OCR | Section 1 | Scenarios 1 and 3; Labs 1–2 |
| Sensitivity-label roles, items, containers, protection, publishing, auto-labeling, and Defender for Cloud Apps | Section 1 | All scenarios; Labs 2–3 |
| Information Protection client/scanner, file operations, Message Encryption, and Advanced Message Encryption | Section 1 | Scenario 1; Labs 3–4 |
| DLP design, roles, policies, Adaptive Protection, precedence, and Cloud Apps file policies | Section 2 | All scenarios; Lab 5 |
| Endpoint prerequisites, advanced rules, settings, just-in-time protection, and activity monitoring | Section 2 | Scenarios 2–3; Lab 6 |
| Retention labels/policies, adaptive scopes, auto-apply, precedence, Policy lookup, disposition, and recovery | Section 2 | Scenarios 1–2; Lab 7 |
| Insider Risk roles, connectors, Defender integration, settings, indicators, templates, policies, forensic evidence, risk levels, alerts, cases, and notices | Section 3 | Scenario 2; Lab 8 |
| Audit licensing/search/retention, Activity explorer, DLP/insider/XDR/Cloud Apps alerts, and eDiscovery | Section 3 | All scenarios; Labs 5 and 8 |
| Purview and workload controls for AI plus DSPM prerequisites, roles, policies, and monitoring | Section 3 | Scenario 3; Labs 2, 5, and 8 |

## 1. Implement information protection

### Translate a business requirement into a classifier

Begin with an inventory: data owner, business purpose, locations, formats, jurisdictions, minimum detection quality, protection action, retention requirement, permitted sharing, exceptions, and evidence. “Find personal data” is incomplete until the team defines which records, acceptable false positives and false negatives, where detection must work, and what happens on a match.

Choose the smallest appropriate classifier:

| Classifier | Strong fit | Design and test concerns |
|---|---|---|
| Built-in sensitive information type (SIT) | Common regulated identifiers with maintained patterns and validation | regional variants, confidence, proximity, supporting evidence, false positives |
| Custom pattern-based SIT | Organization-specific structured identifiers | regex, keyword lists/dictionaries, primary/supporting elements, proximity and confidence |
| Document fingerprint | Completed instances of a standard form or template | representative blank form, text variability, threshold and template versioning |
| Exact Data Match (EDM) SIT | Exact or near-exact values from an authoritative data table | schema, primary/supporting fields, normalization, salted hashes, refresh and access to source data |
| Trainable classifier | Semantic category best learned from positive and negative examples | representative examples, privacy, training/testing split, retraining and match feedback |
| OCR-assisted classification | Sensitive text embedded in supported images and scanned content | supported locations/types/languages, billing, latency, image quality and client behavior |

A custom SIT pattern combines a primary element with optional supporting evidence inside a proximity window and assigns a confidence. Tight evidence raises precision but may lower recall. Test known positive, negative, malformed, localized, boundary, duplicate, and image samples. Record the classifier version and expected result so an update can be regression-tested.

Document fingerprinting learns the structure of a form; it is not an image hash and does not mean only byte-identical documents match. EDM uses an uploaded schema and hashed data so organization-specific values can be found more precisely than generic pattern matching. Its “near-exact” behavior refers to configured normalization such as case or ignored delimiters; do not interpret it as unrestricted fuzzy or semantic matching. Protect the source dataset, choose primary fields that are sufficiently unique, normalize consistently, monitor upload status, and retest after source or schema changes. Microsoft's [EDM overview](https://learn.microsoft.com/en-us/purview/sit-learn-about-exact-data-match-based-sits) and [document-fingerprinting guide](https://learn.microsoft.com/en-us/purview/sit-document-fingerprinting) document the different matching models.

[Trainable classifiers](https://learn.microsoft.com/en-us/purview/trainable-classifiers-learn-about) recognize categories such as business or behavioral content using examples. Use only appropriately governed examples; validate on content the model did not train on and review matched items before using the classifier for irreversible action. OCR extends supported classifiers into supported image content and can add pay-as-you-go and location/client dependencies. **VERIFY CURRENT** against the [OCR documentation](https://learn.microsoft.com/en-us/purview/ocr-learn-about).

[Data Explorer](https://learn.microsoft.com/en-us/purview/data-classification-data-explorer) shows classified/labeled items as well as summaries. Distinguish permission to list items from permission to view their contents; privileged content viewing can override ordinary local file permissions. Content Explorer also supports privileged inspection; Activity Explorer records actions and events. Treat a content snapshot and an activity history as different evidence. Scope roles narrowly, account for indexing latency, and never treat an empty dashboard as proof that sensitive data does not exist.

> **Related item:** Precision is the share of matches that are correct; recall is the share of relevant content that the classifier found. A narrow classifier can look accurate while silently missing most sensitive data. Use a labeled test corpus to measure both.

### Worked example — Measure missed records as well as noisy matches

A synthetic test set contains 100 genuinely sensitive records. The classifier finds 80 of them and also flags 10 harmless records: 80 true positives, 20 false negatives and 10 false positives. Precision is `80 / (80 + 10) = 88.9%`; recall is `80 / (80 + 20) = 80%`. Review the 20 misses before tightening a rule simply to reduce alert volume. Repeat the same labeled test set after changing confidence, proximity or normalization.

### Design and operate sensitivity labels

A label communicates classification and can enforce protection. Define a simple taxonomy from business language, with an owner, examples, handling expectations, scope, protection settings, and review date. Separate labels for items (files/emails), containers (Teams, Microsoft 365 Groups, SharePoint sites), meetings/chats where supported, and data assets where supported; a similarly named label does not necessarily apply the same controls everywhere.

Item-label settings can include encryption, access restrictions, expiry/offline access, content marking, and user permissions. Container labels govern supported container settings such as privacy, external sharing, unmanaged-device access, or authentication context; they do not automatically label or encrypt every file already in the container. Power BI label propagation and enforcement also depend on supported paths and tenant settings; the worked example below separates labeling from access control. **VERIFY CURRENT** in the [sensitivity-label documentation](https://learn.microsoft.com/en-us/purview/sensitivity-labels).

Publishing policies determine who sees which labels and can configure defaults, mandatory labeling, downgrade justification, email inheritance, and other supported user experiences. Label priority and policy priority matter. Deploy to a pilot group, verify Office, web, mobile, email, SharePoint, Teams, and Power BI behavior as applicable, then widen scope. Give service desks a decision tree for protected content, external recipients, label mismatch, and lost access.

For auto-labeling, start in simulation, inspect matched and unmatched items, tune classifiers and scope, then enable. Client-side recommendations or automatic application and service-side auto-label policies have different execution locations, supported conditions, timing, and licensing. Record when protection becomes effective and how existing content is handled.

Microsoft Defender for Cloud Apps can inspect supported cloud-app files and apply governance actions or sensitivity labels. Confirm connector, app, file, ownership, label, encryption, and API limitations. A Cloud Apps file policy complements Purview label and DLP controls; it does not make every third-party SaaS action equivalent to a Microsoft 365 workload.

**VERIFY CURRENT.** The [file-policy migration guidance](https://learn.microsoft.com/en-us/defender-cloud-apps/migrate-file-policies-to-purview) dates retirement of Defender for Cloud Apps DLP file policies by workload. DLP file policies for SharePoint and OneDrive retire January 6, 2027. Those for non-Microsoft workloads retire April 30, 2027. Inventory policies by workload before choosing a target control.

> **Related item:** Labels and DLP answer different questions. A label describes and may protect an item; DLP evaluates content, context, location, identity, device, and attempted action. Use both when classification must travel with data and risky movement must be controlled.

#### Worked delegation — author, read and apply

**Original example — proposed; service/tenant execution not performed.**

For a pilot, create a Purview role group containing Sensitivity Label Administrator for the policy author and another containing Sensitivity Label Reader for a read-only reviewer. Test authoring and denied modification in separate sessions. These administrative permissions configure labels and publishing policies; they are not prerequisites for ordinary users to apply labels made available in their supported apps. A reviewer who reads label definitions does not thereby gain permission to view every labeled file.

Where administrative units are used, confirm the administrator's permitted units and the publishing-policy scope separately. Publishing an engineer label to one unit should not silently become a tenant-wide rollout. **VERIFY CURRENT:** supported role groups, administrative-unit behavior and tenant label scheme.

**Question:** Must every employee applying a sensitivity label receive Sensitivity Label Administrator?

**Answer:** No. Administrative authoring permission and end-user label availability/application are different boundaries.

[Get started with sensitivity labels](https://learn.microsoft.com/en-us/purview/get-started-with-sensitivity-labels)

### Worked example — A Power BI label is not an access-removal operation

A report receives a Confidential label. An existing workspace viewer can still open it: assigning the label alone did not remove that viewer. In the service, protected labels can restrict changing or removing the label; content access requires examining item/workspace permissions and any separately configured protection policies. In Power BI Desktop, a protected PBIX file has a different encryption and usage-rights boundary.

Check who may apply labels, tenant enablement, licensing and edit rights in the [Power BI labeling guide](https://learn.microsoft.com/en-us/power-bi/enterprise/service-security-apply-data-sensitivity-labels), then compare the [protected-label behavior](https://learn.microsoft.com/en-us/fabric/governance/protected-sensitivity-labels). Test the exact export format and recipient: a successful protected PBIX test does not establish identical protection for every exported file.

### Protect Windows, on-premises repositories, and email

The Microsoft Purview Information Protection client integrates labeling into supported Windows and Office experiences and provides file-management capabilities. Plan supported application versions, authentication, policy publishing, scanner needs, coexistence with legacy Azure Information Protection components, deployment/update method, logging, and rollback. Test interactive, automated, offline, and external-recipient behavior.

The Information Protection scanner extends discovery, classification, labeling, and supported DLP enforcement into on-premises file shares and SharePoint repositories. Design the scanner cluster, service identity, content-scan job, repositories, database, network access, policies, file-type handling, discovery/enforcement mode, schedules, logs, and remediation. Begin in discovery, establish the false-positive and access-denied baselines, then enable actions. A scanner that cannot read a repository does not prove that it contains no sensitive data.

Message Encryption protects supported mail using rights-management and transport/policy integration. Design who can decrypt, whether forwarding/printing/copying is allowed, external-recipient authentication, branding, transport rules, label integration, revocation, expiry, and journaling/eDiscovery needs. Advanced Message Encryption adds supported expiry/revocation and branding capabilities under qualifying licensing; verify which messages and recipient experiences support each action. Encryption controls use after delivery but does not correct a message sent to the wrong authorized recipient.

> **Related item:** Encryption, DLP, retention, and eDiscovery can all apply to one message. Test the full lifecycle—send, external access, forward attempt, audit, search, hold/retention, revoke, expire, and recover—instead of validating each feature alone.

#### Worked file operation — label and verify an allowed recipient

**Original example — proposed; service/tenant execution not performed.**

On a supported disposable Windows client with the current Information Protection client, publish a synthetic label to the test user and select a harmless file in File Explorer. Use the Information Protection file labeler to apply that label and its configured protection. Reinspect the label, open the file using an explicitly permitted identity, and test a different identity with no grant. Record file type, label, protection and recipient outcome separately; a visible label name alone does not establish encryption.

Use the viewer for supported protected-file viewing and the PowerShell module for approved bulk operations. The scanner is a repository workflow. These components have different purposes, and the client is not an Office add-in. **VERIFY CURRENT:** architecture support and file-type behavior; ARM64 supports viewer/file labeler but not scanner/PowerShell in current guidance. Remove disposable protected files and test grants after the exercise.

**Question:** Does successful File Explorer labeling prove every recipient can open the file?

**Answer:** No. Check the applied protection and recipient identity, rights, client/file support and actual allowed/denied result.

[Extend sensitivity labeling on Windows](https://learn.microsoft.com/en-us/purview/information-protection-client)

## 2. Implement data loss prevention and retention

### Build DLP from the attempted action backward

Define the protected data, locations, users/groups, devices, applications, actions, severity, user guidance, business-justification path, incident evidence, responders, and exceptions. Purview DLP spans supported Exchange, SharePoint, OneDrive, Teams, endpoint, Power BI, Fabric, and other locations; conditions and actions vary by location. Confirm current support rather than assuming that a rule copied between locations behaves identically.

A DLP policy contains scoped rules with conditions, exceptions, actions, user notifications, policy tips, incident reports, alerts, and mode. Policy priority, rule priority, stopping behavior, and the most restrictive applicable outcome can all affect a transaction. When results surprise you, capture the content/classifier, location, identity, device, matching rules, priority, mode, action, and audit event. Use simulation first, tune, notify with policy tips, then restrict in stages.

Role separation matters: policy authors, investigators, content viewers, and global administrators do not need identical access. Use Purview role groups and administrative units where supported, document emergency access, and test the exact persona.

Adaptive Protection connects Insider Risk Management risk levels to preventive controls such as DLP and supported Conditional Access actions. Risk levels are not the same as alert severity. Define the insider-risk policy, user scope, thresholds, risk-level duration, DLP rule behavior, privacy controls, exception/appeal, and evidence. A dynamic block without a human workflow can disrupt legitimate high-volume work.

Defender for Cloud Apps file policies can inspect files in connected applications and apply supported governance, including DLP inspection. Validate API connector coverage, scan scope, existing-file behavior, quarantine/governance action, ownership, alert routing, and remediation. **VERIFY CURRENT** because supported apps and actions change.

**Migration exercise.** For a policy spanning SharePoint and OneDrive, identify the DLP or auto-labeling destination and compare each resulting location policy with the original. The tool supports both policy types for these locations in commercial Production environments. Review unsupported actions, test notifications, coverage of existing files and enforcement status. A successful creation result alone cannot justify disabling the original.

> **Related item:** A policy tip is a control interaction, not proof of prevention. Capture whether the user saw it, could override it, supplied justification, completed the action, and produced an alert.

### Implement and monitor Endpoint DLP

**Practice check.** Just-in-time Endpoint DLP can protect a monitored file while its policy evaluation is pending. Deploy the intended Endpoint DLP policies first, then evaluate whether pending actions should be blocked. The documented device list includes Windows 10, Windows 11, and the three most recent macOS versions. [Get started with Endpoint DLP Just-in-time protection | Microsoft Learn](https://learn.microsoft.com/en-us/purview/endpoint-dlp-get-started-jit)

Endpoint DLP requires eligible licensing, supported operating systems, device onboarding, connectivity, and supported browser/client extensions for some activities. Establish device groups, printer and removable-media groups, service domains, network-share groups, unallowed apps, browser restrictions, and evidence before advanced rules. The [Endpoint DLP overview](https://learn.microsoft.com/en-us/purview/endpoint-dlp-learn-about) is the current capability boundary.

Advanced endpoint rules can evaluate activities such as copy to removable media or network share, print, clipboard, RDP, Bluetooth, and upload to restricted cloud/service domains, subject to platform support. Configure audit, warn, block with override, or block according to risk. Include file path, application, browser, domain, device/user group, classifier/label, and exclusion logic. Test supported and unsupported clients: a browser extension or onboarded-device dependency can create a blind spot that a portal policy alone does not reveal.

Just-in-time (JIT) protection handles supported egress while classification completes. JIT scope determines the initial block/audit behavior. The **fallback action** instead determines what happens if classification fails. An Allow fallback does not disable initial JIT blocking. Allow at least an hour for JIT settings, including disablement, to reach clients. Check current platform/client prerequisites in the [JIT deployment guide](https://learn.microsoft.com/en-us/purview/endpoint-dlp-get-started-jit).

**Confirmed — VERIFY CURRENT (October 28, 2026):** [FTP/SFTP transfer protection](https://learn.microsoft.com/en-us/purview/endpoint-dlp-ftp-sftp-short) is now available for onboarded, managed Windows devices. Scope the DLP policy to Devices, select the FTP/SFTP activity and pilot Audit only before enforcement. Block, Block with override and Allow are documented actions. Inspect Activity Explorer’s transfer event with user, device, file, policy and outcome; do not infer macOS or unmanaged-device coverage. Optional full-file evidence saves a content copy and needs a separate access/retention decision.

**Proposed practice extension — not executed:** Lab 6: add a benign synthetic file transfer to an authorized test FTP/SFTP destination on a disposable managed Windows device, first audit then approved block/override; otherwise tabletop expected event. Record unsupported clients and do not enable full-file collection merely for the exercise.

**Answer checkpoint:** Does selecting Devices prove all FTP/SFTP transfers from any platform are covered? No; verify managed Windows onboarding, scope, rule and actual Activity Explorer outcome.

### Worked example — Initial protection and failure fallback

An in-scope user uploads a newly created candidate file. JIT can pause that action even with an Allow fallback. If classification subsequently fails, that fallback permits the action; a Block fallback would prevent it. Record both the initial event and final outcome. A JIT-only path exclusion skips JIT evaluation while ordinary Endpoint DLP can still apply; a global Endpoint DLP path exclusion removes that broader classification/protection. Do not use the latter merely to tune temporary JIT friction.

Use Activity Explorer, DLP alerts, device timeline, audit records, and local/client evidence to answer: what activity occurred, on which data, under which rule, from which app/device, what action was taken, whether override occurred, and whether the event reached the response workflow. Tune using real false-positive and false-negative evidence, not only alert volume.

### Design retention and recovery deliberately

Retention is not backup. A retention policy applies one set of retain/delete settings to supported locations. A retention label applies settings at item or record level and can support event-based retention, disposition review, proof of disposition, and regulatory records depending on configuration and licensing. Use a policy for broad location-level coverage; use labels when content needs differentiated, item-level lifecycle behavior.

Define the trigger, duration, start-of-retention event, retain/delete action, immutable or record behavior, disposition reviewer, conflict rule, exception, deletion path, recovery requirement, and legal/eDiscovery relationship. Static scopes enumerate users/sites/groups; adaptive scopes use attributes and queries to update membership. Validate scope membership and delay before assuming content is covered.

Publishing makes labels available for manual/application use; auto-apply finds qualifying content using supported conditions. Both are asynchronous. Retention-policy and label precedence resolves conflicting settings, generally favoring retention over deletion and longer retention over shorter retention in applicable conflicts, with explicit label behavior significant. Do not rely on a slogan: use Policy lookup for the item/location and confirm Microsoft's current rules.

### Worked example — Compare retention end dates

Assume a document was created January 1, 2020 and last modified January 1, 2025. One policy retains it for seven years from creation, ending January 1, 2027; another retains it for five years from modification, ending January 1, 2030. The second obligation ends later despite its smaller year count. With no other hold, retention or priority-cleanup exception, preserve it through the later retention end; then evaluate applicable deletion rules. An explicit delete label does not generally cancel a continuing retention obligation. Use the [retention flowchart](https://learn.microsoft.com/en-us/purview/retention-flowchart) and verify the actual start event.

**Related current capability — priority cleanup:** The [permanent-deletion preview](https://learn.microsoft.com/en-us/purview/priority-cleanup-permanent-deletion), introduced August 24, 2026, is an exceptional governed workflow that can override holds/retention and bypass recycle bins. It does not erase copies already added to eDiscovery review sets. Treat required simulation, approval and separation of duties as essential boundaries. Tabletop this exception; the ordinary retention example above does not authorize a destructive cleanup.

Recovery depends on workload and retention state. Retained Exchange, SharePoint, or OneDrive content can be preserved in hidden recovery locations while users no longer see it. Know the supported restore/search route, permissions, time window, version behavior, and what happens after permanent deletion or retention expiry. Run a timed delete-and-recover test and preserve the evidence.

> **Related item:** A legal hold responds to a matter; a retention schedule enforces ordinary lifecycle. They can coexist, but neither substitutes for a tested backup/restore design or a documented disposition decision.

## 3. Manage risks, alerts, and activities

### Operate Insider Risk Management with privacy controls

Insider Risk Management combines signals, policy templates, analytics, alerts, cases, and response workflows. It does not establish intent or guilt. Create the program with legal, HR, privacy, security, compliance, and workforce stakeholders; define purpose, scope, minimization, pseudonymization, separation of duties, notice, access logging, evidence retention, escalation, and appeal.

Choose a template from the risk scenario and available trigger. Configure users/groups, triggering events, indicators, sequences, thresholds, priority content/users, exclusions, detection window, and alert volume. Connect supported HR, physical-security, healthcare, or other data only when lawful, necessary, secured, and monitored. Defender for Endpoint integration adds supported device signals; verify onboarding, licensing, data flow, and privacy.

Use analytics to estimate activity and tune policy before full activation. An alert aggregates potentially risky activity; a case is an investigator-controlled record for triage and action. Validate identity reveal permissions, activity context, false positives, linked evidence, case notes, escalation, and closure. Notice templates enable a governed user communication workflow but do not replace an organization's HR/legal process.

Forensic evidence can capture visual evidence from selected endpoint activity. Treat it as highly sensitive surveillance data. Require explicit authorization, narrow scope, role separation, secure reviewer access, retention, audit, employee/privacy review, and tested disablement. Never enable it merely to complete a lab in a real workforce tenant.

Adaptive Protection maps configured insider-risk evidence to Minor, Moderate, or Elevated risk levels, which supported preventive controls can consume. Define expiration and reset behavior, policy actions, monitoring, and a recovery/escalation path. Microsoft's [Adaptive Protection documentation](https://learn.microsoft.com/en-us/purview/insider-risk-management-adaptive-protection) distinguishes risk levels from alert severity.

> **Related item:** The same activity may be a DLP event, an insider-risk indicator, an Audit event, and a Defender XDR alert. Correlate by user, device, item, time, policy, and action; duplicate records are not four independent incidents.

### Investigate alerts and activity with the correct evidence plane

| Evidence or workflow | Best use | Important boundary |
|---|---|---|
| Purview Audit | Search who did what, where, and when across supported Microsoft 365 and AI activity | event availability, license, audit retention, workload schema and search time |
| Activity Explorer | Analyze classification, label, DLP, endpoint, and supported AI events | visibility depends on role, event ingestion, filter, and retention |
| DLP alert | Triage a policy match and attempted action | alert aggregation/severity differs from raw events and policy tips |
| Insider-risk alert/case | Investigate user-centric risk indicators under privacy workflow | activity is a signal, not a conclusion; identity visibility is controlled |
| Defender XDR incident/alert | Correlate supported Purview signals with security incidents | not every Purview event becomes an XDR alert |
| Defender for Cloud Apps alert | Respond to connected-app file-policy and governance activity | API/app/action coverage differs from Microsoft 365 workloads |
| eDiscovery search | Find and preserve/export matter-relevant content under a case | case role, custodian/source, query, hold, review, export and audit requirements |

Audit Standard and Audit Premium differ in supported retention, investigation capabilities, and licensing. Assign eligible user licenses for Premium features, configure audit-retention policies by workload/user/record type/priority and duration, then test that a known event is searchable. Audit retention is not content retention.

Check the license of the **user who generated the event**, not only the investigator. Under [audit-retention rules](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies), custom policies can take precedence over the default and even shorten it; a lower policy-priority number wins among matching custom policies. Retention is assigned at ingestion, so later license or policy changes do not extend previously committed records. Plan the required evidence window before the incident.

Begin an investigation with an incident question and time range. Preserve alert and policy versions, user/device/item identifiers, workload, correlation IDs, raw audit events, actions, override/justification, and chain of custody. Search broadly enough to find related activity but minimize exposed data. Do not change or rerun the policy before preserving transient evidence.

Use eDiscovery for a governed content search: create/use the correct case, assign minimal roles, identify custodians and noncustodial sources, construct and validate the query, estimate/test results, preserve through holds when authorized, review/export securely, and audit every action. The current [eDiscovery overview](https://learn.microsoft.com/en-us/purview/ediscovery) is authoritative because portal and feature boundaries change.

### Protect data used by AI services

Microsoft 365 Copilot user-grounded retrieval can surface content the user can already access, so oversharing, stale access, broad links, weak labels, missing DLP, and poor retention become AI-readiness risks. For an agent or connected tool, trace its effective identity, connection and source grants instead of assuming every operation uses that same user context. Reduce the reachable data first through permissions, access governance, SharePoint controls, labels, DLP, retention, audit, and eDiscovery; then validate prompts, responses, citations, plugins/connectors, agents, and sharing with test identities.

Purview controls can classify and label files/emails, apply DLP to supported Microsoft 365 and endpoint interactions, detect risky AI-site use, preserve/search AI activity, and provide investigation signals. Workload controls in SharePoint, Teams, Exchange, OneDrive, Power Platform, Copilot Studio, and agent administration govern what can be reached or shared. Confirm the exact workload and license: “protected by Purview” is not a universal statement across every model, prompt, agent, connector, browser, or third-party AI service.

Microsoft's current documentation distinguishes the newer [Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about) experience from DSPM and DSPM for AI **classic**. The current October 2026 objective still says “DSPM for AI.” **VERIFY CURRENT** portal names, roles, prerequisites, default policies, supported AI applications/agents, assessments, and reports before practicing.

For DSPM, establish Purview permissions, classification/labels, audit/activity collection, relevant DLP and insider-risk foundations, supported workload onboarding, and optional Security Copilot prerequisites. Separate Data Security Viewer and administrative duties where supported. Review discovered sensitive data, oversharing, risky AI interaction, policy coverage, recommendations, assessments, alerts, and remediation; validate a recommendation before automating it.

For third-party generative AI accessed from endpoints, supported Endpoint DLP and browser controls can audit, warn, or block sensitive prompts/uploads. Test browser, domain, unmanaged application, copy/paste, file upload, label/classifier, override, and event flow. A blocked website in one browser is not proof that native clients, APIs, personal devices, or unsanctioned proxies are controlled.

**September 2026 network protection:** The [Purview release notes](https://learn.microsoft.com/en-us/purview/whats-new) announce network data security with Entra Global Secure Access as generally available. This is another enforcement route alongside Endpoint DLP. The [network data security documentation](https://learn.microsoft.com/en-us/purview/dlp-network-data-security-learn) distinguishes asynchronous collection from inline DLP evaluation. Verify the integrated provider, protocols, app entries and activity support; B2B guest users are excluded. Current inline limits are 4 MB for text and 3 MB for files. Initial policy distribution/data can take up to 24 hours and audit/activity visibility up to 30 minutes after a request. A missing immediate event is not proof of either allowance or prevention. Other providers can have different preview, licensing and billing requirements.

> **Related item:** AI data security needs both an access question (“could this user or agent retrieve the item?”) and a use question (“could the item be pasted, uploaded, summarized, shared, or retained here?”). Permissions address the first; workload, Purview, endpoint, and AI governance controls address the second.

## Integrated scenarios

### Scenario 1 — Product designs across cloud, file shares, and email

Create a label taxonomy for product designs, a custom SIT/fingerprint for the standard design form, and an on-premises scanner discovery job. Publish labels to engineers, simulate auto-labeling, and encrypt external email to approved suppliers. Add DLP and retention without breaking approved collaboration. Prove positive/negative classification, label/container behavior, supplier access, scanner failures, audit, search, disposition, and recovery.

### Scenario 2 — Departing employee and high-volume downloads

An authorized HR signal triggers an insider-risk policy and Defender for Endpoint contributes device activity. Tune indicators and thresholds, protect priority content, map risk levels to staged DLP actions, and configure Endpoint DLP for removable media, print, browser upload, and network share. Preserve privacy and forensic-evidence approvals. Investigate the alert/case across Purview, XDR, Audit, and eDiscovery, then document closure and access to evidence.

### Scenario 3 — Generative AI rollout with sensitive client records

Inventory client data and overshared sites, implement EDM plus labels, simulate service and Endpoint DLP, and establish current DSPM prerequisites/roles. Test Microsoft 365 Copilot/agent access with least-privileged personas and a supported third-party AI site through managed browsers. Monitor prompts/uploads and alerts, validate remediation, preserve required AI activity, and prove that an unsupported client remains a documented gap rather than a hidden assumption.

## Hands-on labs

### Lab 1 — Classification regression corpus

Create synthetic positive, negative, boundary, localized, and malformed examples for a built-in and custom SIT, fingerprint, EDM design, classifier design, and OCR sample. **Evidence:** expected-versus-actual matrix, precision/recall notes, version, and tuning decision.

### Lab 2 — Explorer and AI data inventory

Seed synthetic labeled and unlabeled content, wait for indexing, and compare Data Explorer, Content Explorer, Activity Explorer, and current DSPM visibility using restricted personas. **Evidence:** coverage/latency map, permissions, blind spots, and remediation backlog.

### Lab 3 — Label and container rollout

Build item and container labels, protection/content marking, publishing, defaults, downgrade justification, and simulated auto-labeling. Test Office, SharePoint/Teams, Power BI or documented equivalent, external users, and Cloud Apps where licensed. **Evidence:** allow/deny/use matrix and rollback.

### Lab 4 — Scanner and encrypted mail

Design or deploy a scanner against synthetic file shares in discovery then enforcement mode. Configure a test encryption rule/label and external recipient flow. **Evidence:** repository access failures, match/action logs, recipient operations, expiry/revocation behavior, and teardown.

### Lab 5 — Unified DLP policy

Implement the same data requirement across Exchange, SharePoint/OneDrive, Teams, and one Cloud Apps or documented location. Start in simulation, tune precedence, add tips/override/alerts, then enforce one test cohort. **Evidence:** policy/rule trace for allowed, warned, overridden, and blocked actions.

### Lab 6 — Endpoint DLP control matrix

Onboard a disposable device and test removable media, print, clipboard, network share, RDP, restricted-service-domain upload, supported browsers/extensions, and just-in-time protection. **Evidence:** client action, event, alert, exception, unsupported path, and recovery.

### Lab 7 — Retention, precedence, and recovery

Apply broad retention plus a published or auto-applied label to synthetic Exchange and SharePoint/OneDrive content. Delete items, use Policy lookup, search/recover retained content, and tabletop disposition. **Evidence:** effective-policy reasoning, timestamps, restore result, and authorization record.

### Lab 8 — Insider and AI incident tabletop

Model an authorized insider-risk signal and synthetic AI exfiltration event. Trace alert, risk level, DLP action, Audit, Activity Explorer, XDR/Cloud Apps where supported, eDiscovery, notice/escalation, and current DSPM recommendation. **Evidence:** timeline, role/privacy controls, source records, decision, containment, and closure.

### Lab 9 — Prove the control boundary

Use synthetic records to reproduce the classification arithmetic, label a test Power BI item without changing permissions, and predict JIT initial/fallback outcomes. Tabletop the two retention end dates and an audit event ingested before a policy change. For a network DLP design, record the effective identity, supported activity, file/text size, expected result and observation delay. **Evidence:** positive/negative case matrix, predicted versus observed outcome, source/version, and a separate “not executed” entry for each unavailable tenant capability. Do not execute priority cleanup.

## Knowledge checks

1. **Built-in versus custom SIT?** Use maintained common detection versus organization-specific pattern/evidence logic.
2. **Fingerprint versus EDM?** Form-structure similarity versus reference-table values with configured normalization; EDM “near-exact” is not unrestricted semantic matching.
3. **Why supporting evidence?** It raises contextual confidence and reduces generic-pattern false positives.
4. **Why measure recall?** High precision can hide sensitive examples the classifier never finds.
5. **Trainable-classifier risk?** Unrepresentative examples create unreliable semantic matches; govern data and test independently.
6. **What does OCR change?** It exposes supported image text to classification, with location, format, billing, and quality dependencies.
7. **Does Data Explorer show only aggregate counts?** No; it also shows classified/labeled items. Listing and content viewing require distinct permissions; Activity Explorer supplies event history.
8. **Item versus container label?** File/email protection versus supported site/team/group settings; one does not imply the other.
9. **Publishing versus auto-label policy?** Expose labels/user defaults versus service-side detection and application.
10. **Why simulate auto-labeling?** Inspect match quality, scope, and impact before protection is applied at scale.
11. **Scanner discovery first?** Establish access, coverage, unsupported files, and false positives before changing content.
12. **Encryption versus DLP?** Control authorized use of protected content versus decide whether an attempted data action is permitted.
13. **DLP policy versus rule priority?** Policies and rules both participate in evaluation; inspect the actual matching path and resulting restriction.
14. **What is a DLP override?** A permitted user continuation with justification and evidence—not an absence of policy.
15. **Adaptive Protection input?** Insider Risk Management-derived user risk levels, distinct from alert severity.
16. **Why test Cloud Apps separately?** Connected-app API, file, action, and governance coverage differs by service.
17. **Endpoint DLP prerequisite?** Eligible license, supported/onboarded device, connectivity, and required browser/client support.
18. **Does Allow fallback turn off JIT blocking?** No; scope controls initial JIT behavior, while fallback controls egress when classification fails.
19. **Retention policy versus label?** Broad location-level lifecycle versus differentiated item-level lifecycle and record/disposition capabilities.
20. **Static versus adaptive scope?** Explicit membership versus query/attribute-driven membership that updates over time.
21. **Does retention equal backup?** No; retained content and independent point-in-time recovery solve different problems.
22. **Why Policy lookup?** Determine effective retention for an item/location instead of guessing from configured policies.
23. **Alert versus insider-risk case?** Detection aggregation versus investigator-managed evidence and action record.
24. **Does a risk alert prove intent?** No; it is a signal requiring privacy-aware investigation and context.
25. **Forensic-evidence prerequisite?** Explicit legal/privacy authorization, narrow scope, strong roles, retention, and audit.
26. **Audit retention versus content retention?** How long activity records remain searchable versus how long content is preserved.
27. **Activity Explorer versus Audit?** Focused data-protection activity analysis versus broader searchable workload activity evidence.
28. **Purview alert in XDR?** A supported correlated security signal; not every Purview event becomes an XDR incident.
29. **Why preserve policy version?** Investigation depends on the conditions, scope, priority, and actions active when the event occurred.
30. **eDiscovery search prerequisite?** Authorized case/roles, sources/custodians, tested query, handling plan, and audit.
31. **Primary Copilot data risk?** Existing oversharing or excessive access can make more data discoverable to authorized users.
32. **Does one Purview policy cover every AI service?** No; coverage varies by workload, endpoint, browser, app, connector, and license.
33. **Current DSPM versus classic?** Microsoft now documents a newer DSPM and separately names older DSPM/DSPM for AI classic experiences.
34. **DSPM recommendation versus remediation?** A posture finding/proposed action versus a validated, authorized control change.
35. **Why test unmanaged AI paths?** Managed-browser success does not prove native app, API, personal device, or proxy coverage.
36. **Best end-to-end evidence?** Requirement, classifier result, effective policy, user/device action, event/alert, investigation, recovery, and exception record.

37. **80 true matches, 10 false matches, 20 misses: precision and recall?** About 88.9% precision and 80% recall; report both.
38. **Does a Confidential Power BI label revoke an existing viewer?** Not by label assignment alone; evaluate workspace/item access and separately configured protection policies.
39. **Is a JIT exclusion the same as a global Endpoint DLP path exclusion?** No; the JIT exclusion can leave ordinary Endpoint DLP classification and protection active.
40. **Seven years from 2020 or five years from 2025: which ends later?** Five from 2025 ends in 2030; compare end dates, not just configured durations.
41. **Does today’s longer audit-retention policy extend yesterday’s ingested record?** No; the existing record retains the lifetime assigned at ingestion.
42. **Does the new network integration protect every user and upload?** No; check identity, supported provider/activity/protocol, content-size limits and app coverage; B2B guests are excluded.

## Final readiness checklist

- [ ] I can map every October 28, 2026 subobjective to a section, lab, and current first-party source.
- [ ] I can select and test built-in/custom SIT, fingerprint, EDM, trainable classifier, and OCR without conflating them.
- [ ] I can distinguish item/container labels, protection, publishing, auto-labeling, and Cloud Apps application.
- [ ] I can design scanner and encrypted-mail workflows with licensing, identity, evidence, failure, and recovery.
- [ ] I can trace DLP rule/policy precedence and user experience across cloud and endpoint locations.
- [ ] I can explain retention policy/label, static/adaptive scope, precedence, Policy lookup, disposition, and recovery.
- [ ] I can operate Insider Risk Management with privacy, connectors, endpoint signals, forensic-evidence governance, risk levels, alerts, cases, and notices.
- [ ] I can choose Audit, Activity Explorer, DLP/insider/XDR/Cloud Apps alerts, or eDiscovery for a specific investigation question.
- [ ] I can secure Microsoft and third-party AI use and distinguish current DSPM from classic experiences.
- [ ] I have completed the official assessment and independently researched every uncertain answer.
- [ ] I can distinguish JIT scope from failure fallback, compute retention end dates, and verify Power BI and network enforcement boundaries.
- [ ] I distinguished credential-page update metadata from the current October 28 objective-effective date, and rechecked licenses, portals and **VERIFY CURRENT** items before the exam.

---

All knowledge checks and scenarios above are original study material, not recalled exam content. Product and exam names belong to their respective owners.

## Choose between recognizing a form and recognizing a record

### Define what a positive match should mean

A benefits team wants to identify two kinds of material. One policy concerns copies of its standard enrollment form. Another concerns references to actual enrollment records, including references in ordinary email. A form can be blank, and an email can contain a valid record without using the form.

Document fingerprinting uses the distinctive text pattern of a standard template. Exact data match (EDM) compares candidate elements with a prepared reference dataset. For this exercise, define a fictional record with an enrollment identifier and a supporting branch code. Require both fields together under the chosen confidence and proximity conditions.

| Synthetic sample | Form pattern expected | Record match expected |
|---|---|---|
| Blank standard form | Yes | No |
| Plain email containing the matching pair | No | Yes |
| Standard form containing the matching pair | Yes | Yes |
| Unrelated memo with a made-up identifier | No | No |

### Test the boundary cases

On paper, change only the branch code in the email so that it no longer matches the reference record. Under the exercise rule the record match should disappear. Then restore the matching pair and move it into an unrelated memo. The record should still qualify if the required proximity is preserved.

If a result differs, inspect the EDM schema, primary element, supporting evidence and proximity. For the form, check whether the expected distinctive text survives in the submitted file. **VERIFY CURRENT** for supported formats, matching configuration and licensing. Keep real personnel data out of practice materials.

**Should a form match alone prove that a real employee record was disclosed?** No. A blank template can carry the identifying text. Establish whether the protected information is the form itself, an actual record or both before deciding how a policy should respond.

**Sources for this exercise** · [Learn about exact data match based sensitive information types](https://learn.microsoft.com/en-us/purview/sit-learn-about-exact-data-match-based-sits) · [Document fingerprinting](https://learn.microsoft.com/en-us/purview/sit-document-fingerprinting)

## Key terms and phrases

**Implement information protection**

| Term or phrase | Meaning |
|---|---|
| [Sensitive information type](#translate-a-business-requirement-into-a-classifier) | A classifier that uses evidence such as patterns, keywords and proximity to identify a particular type of sensitive data. |
| [Exact data match (EDM)](#translate-a-business-requirement-into-a-classifier) | A classifier that compares candidate sensitive data with a prepared reference dataset under configured matching rules. |
| [Trainable classifier](#translate-a-business-requirement-into-a-classifier) | A classifier trained with examples to recognize a category of content by its characteristics. |
| [Confidence level](#translate-a-business-requirement-into-a-classifier) | A classifier's evidence threshold reflecting how strongly a candidate match indicates the intended information type. |
| [Sensitivity label](#design-and-operate-sensitivity-labels) | A classification an organization applies to content or a supported container, with protection settings appropriate to the target. |
| [Label policy](#design-and-operate-sensitivity-labels) | A policy that publishes selected sensitivity labels and related settings to a defined audience. |
| [Default label](#design-and-operate-sensitivity-labels) | A classification assigned by default under the configured publishing or workload rules. |
| [Mandatory labeling](#design-and-operate-sensitivity-labels) | A policy requiring supported items to receive a sensitivity label before certain actions are completed. |
| [Content marking](#design-and-operate-sensitivity-labels) | A visible label-related marking such as a header, footer or watermark indicating classification. |
| [Encryption](#design-and-operate-sensitivity-labels) | Protection that controls access to content through cryptographic keys and granted rights. |
| [Label priority](#design-and-operate-sensitivity-labels) | The ordering of sensitivity labels used when evaluating classification changes and applicable labeling behavior. |
| [Effective access](#worked-example-a-power-bi-label-is-not-an-access-removal-operation) | The permissions a caller actually has to the content through applicable sharing, item and protection controls. |
| [Repository scanner](#protect-windows-on-premises-repositories-and-email) | A scanner used to discover or label supported content in configured on-premises repositories. |

**Implement data loss prevention and retention**

| Term or phrase | Meaning |
|---|---|
| [Data loss prevention (DLP)](#build-dlp-from-the-attempted-action-backward) | A policy mechanism that detects sensitive information and controls specified actions involving it. |
| [DLP rule condition](#build-dlp-from-the-attempted-action-backward) | The combination of content, context and activity criteria used to decide whether a DLP rule matches. |
| [Policy tip](#build-dlp-from-the-attempted-action-backward) | A user-facing explanation supplied by a policy when an action matches configured protection conditions. |
| [Override](#build-dlp-from-the-attempted-action-backward) | An authorized exception to a control that can require justification and leave an audit record. |
| [Simulation](#build-dlp-from-the-attempted-action-backward) | Evaluating what policy rules would match before enabling enforcement. |
| [DLP policy scope](#build-dlp-from-the-attempted-action-backward) | The users, groups, locations or workloads selected for a policy's rules and enforcement. |
| [Endpoint DLP](#implement-and-monitor-endpoint-dlp) | DLP enforcement and monitoring on onboarded devices for actions such as copying protected content to removable media. |
| [Device onboarding](#implement-and-monitor-endpoint-dlp) | Connecting eligible endpoints to the management and telemetry services required for endpoint controls. |
| [Endpoint group](#implement-and-monitor-endpoint-dlp) | A defined set of devices used to scope applicable policy or measurement. |
| [Device activity](#implement-and-monitor-endpoint-dlp) | An observed endpoint operation such as printing or copying a file to removable media that can qualify for Endpoint DLP evaluation. |
| [Retention policy](#design-retention-and-recovery-deliberately) | Rules applied across a location or set of locations to retain or delete content on a defined timeline. |
| [Retention label](#design-retention-and-recovery-deliberately) | A retention setting applied to an item, allowing its lifecycle and, where configured, record status to be managed individually. |
| [Disposition review](#design-retention-and-recovery-deliberately) | A decision process for eligible retained items at the end of their retention period. |
| [Record declaration](#design-retention-and-recovery-deliberately) | Classifying an item as a record under lifecycle controls governing changes, retention and disposition. |
| [Event-based retention](#design-retention-and-recovery-deliberately) | Starting an item's retention period from a specified business event, such as contract termination. |
| [Retention trigger](#design-retention-and-recovery-deliberately) | The configured event or property from which the retention clock is calculated. |
| [eDiscovery](#design-retention-and-recovery-deliberately) | A process for finding, preserving and reviewing information needed for a legal or investigative matter. |
| [Preservation hold](#design-retention-and-recovery-deliberately) | A directive to preserve applicable content for legal or investigative purposes even if normal lifecycle handling would dispose of it. |

**Manage risks, alerts, and activities**

| Term or phrase | Meaning |
|---|---|
| [Insider risk indicator](#operate-insider-risk-management-with-privacy-controls) | An observed activity that contributes to a risk assessment and requires context before conclusions about a person are drawn. |
| [Risk policy](#operate-insider-risk-management-with-privacy-controls) | The configuration defining the activities, indicators and users evaluated for a particular insider-risk scenario. |
| [Pseudonymization](#operate-insider-risk-management-with-privacy-controls) | Masking user identity during initial investigation so names are revealed only under the authorized procedure. |
| [Risk alert](#operate-insider-risk-management-with-privacy-controls) | A notification that configured indicators merit review, requiring investigation before any conclusion about intent. |
| [Case](#operate-insider-risk-management-with-privacy-controls) | A controlled investigation record for collecting evidence and assessing related activity. |
| [Risk indicator threshold](#operate-insider-risk-management-with-privacy-controls) | The configured level of observed activity required for a policy to consider a particular behavior significant. |
| [Data Security Posture Management for AI](#protect-data-used-by-ai-services) | A Purview capability used to investigate how AI use interacts with sensitive data and where controls may need improvement. |
| [Oversharing](#protect-data-used-by-ai-services) | Granting broader access to information than its owners intend, allowing already-authorized users or their tools to discover it. |
| [Data security posture](#protect-data-used-by-ai-services) | The observed pattern of sensitive data, access and use that helps prioritize protective action. |
| [Network DLP](#protect-data-used-by-ai-services) | Evaluation of supported data transfers through an integrated network enforcement point. |
| [AI interaction record](#protect-data-used-by-ai-services) | Evidence of supported AI activity, such as a prompt or response event, retained and accessible under the applicable workload and policy. |

## Places to learn

**Exam-preparation series (Microsoft Learn; checked January 2, 2027).** [Preparing for the SC-401 Exam](https://www.youtube.com/playlist?list=PLPeFHERPlUUU) is a free public playlist: 1 listed video, about **52m** at normal speed. Short official exam-preparation overview; not a full course. Compare with the current official exam blueprint and documentation; listed runtime excludes additional practice. Metadata and episode titles checked, not watched or labs executed.

**Official Microsoft Learn video course (checked January 2, 2027).** [SC-401 — Protect sensitive information with Microsoft Purview in the AI era](https://www.youtube.com/playlist?list=PLahhVEj9XNTfJjEN8nVgE812xSWKXny7q) is a free, public playlist from Microsoft Learn. 16 videos including the preview, about **8h 32m** at normal speed (sum of displayed runtimes; labs and note-taking add time). Purview information protection, DLP, retention, insider risk, audit, and data protection for AI. The preview still uses an older course title; verify the current blueprint, licensing and Purview behavior. Metadata and episode titles were checked; videos and labs were not watched or executed, and complete current-objective coverage is not established.

**Suggested practice.** Use a document lifecycle to compare label scope with policy scope and identify a separate recovery requirement. About 20–40 minutes to read the selected sections and produce the suggested comparison or checklist (editorial estimate; full path duration was not verified). [Implement and manage Microsoft 365 retention and recovery](https://learn.microsoft.com/en-us/training/paths/purview-implement-retention/)

This is a curated starting set, **not a complete list** and not a recommendation to consume everything. Pick the formats that work for you, map them to the October 28, 2026 blueprint, and spend substantial time in a safe tenant. Durations are provider-listed runtimes where public; lab and reading times are planning estimates and access can change.

### October 28 learning route and evidence task

Use the [current four-day Microsoft course, Protect sensitive information with Microsoft Purview in the AI era](https://learn.microsoft.com/en-us/training/courses/sc-401t00), as the primary route. Its six selected path outlines now list **27 modules (9/5/2/5/2/4)**; fresh runtimes were not exposed, so the earlier 20h45 is historical metadata. Complete classification, protection, DLP and retention before the [four-module AI path](https://learn.microsoft.com/en-us/training/paths/purview-protect-ai/), whose prerequisites expect that foundation. John Christopher’s [optional SC-401 course](https://www.udemy.com/course/sc-400-course-microsoft-information-protection-administrator/) now lists **8h27, 91 lectures, 12 sections and an October 2026 update**; that supersedes its earlier February/8h26 listing, without verifying paid lessons or simulations.

**Original worksheet (about 35–50 minutes, editorial estimate):** For a synthetic document used by an employee, external collaborator and AI workflow, create separate rows for classification, resource permission, protected action, retention and investigation. Record the attempted operation, expected allow/deny/preserve result, role, policy version, evidence source and unavailable capability.

**Answer checkpoint:** A label, a blocked action, retained content and an audit event answer different questions. Missing evidence must stay a gap; completing a course or browser simulation does not establish that all workload routes were tested.

| Resource | Access | Estimated time | Best use / freshness note |
|---|---|---:|---|
| [Official SC-401 blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/sc-401) | Free | 30–45 min | Authoritative objective and change-log checklist; current October 28, 2026 outline. |
| Six official SC-401 Learn paths: [Information Protection](https://learn.microsoft.com/en-us/training/paths/purview-implement-information-protection/), [DLP](https://learn.microsoft.com/en-us/training/paths/purview-implement-manage-dlp/), [retention](https://learn.microsoft.com/en-us/training/paths/purview-implement-retention/), [Insider Risk](https://learn.microsoft.com/en-us/training/paths/purview-implement-insider-risk-management/), [Audit/search](https://learn.microsoft.com/en-us/training/paths/purview-audit-search/), and [AI](https://learn.microsoft.com/en-us/training/paths/purview-protect-ai/) | Free | Historical 20h45; current 27 modules without exposed runtime; allow an estimated 28–40h with exercises | Best current first-party sequence; repeat weak modules rather than racing the XP total. |
| [SC-401T00-A official course](https://learn.microsoft.com/en-us/training/courses/sc-401t00) | Paid instructor-led / free self-study links | 4 days | Structured current course and lab discussion; delivery varies by training partner. |
| [Practice Assessment on AI Skills Navigator](https://learn.microsoft.com/en-us/credentials/certifications/information-security-administrator/) and exam sandbox | Sign in for practice | 45–75 min estimated per attempt plus review | Research each missed concept in current documentation. |
| Official [Exam Readiness Zone videos](https://learn.microsoft.com/en-us/shows/exam-readiness-zone/?terms=SC-401) | Free | About 1–2h; verify playlist | Orientation and blueprint review; confirm that each video reflects the current October 2026 outline. |
| [John Christopher SC-401 course](https://www.udemy.com/course/sc-400-course-microsoft-information-protection-administrator/) | Paid | 8h27 listed video; allow an estimated 14–20h with exercises | Public listing now updated October 2026, 91 lectures/12 sections; paid lessons/simulations and current-objective completeness unverified. |
| [John Christopher SC-401 overview on YouTube](https://www.youtube.com/watch?v=CqYs-KtJoeQ) | Free | About 20 min; verify current runtime | Course orientation/sample teaching, not a complete July 2026 study path. This is not John Savill; no current Savill SC-401 end-to-end course was independently verified. |
| [MeasureUp SC-401 practice test](https://www.measureup.com/microsoft-sc-401-practice-test.html) | Paid; demo available | 146 questions; allow 6–10h across attempts/review | Independent assessment released September 2025; its listed objectives mostly match, but reconcile current October 2026 changes and verify explanations. |
| [Microsoft Partner Skilling Hub](https://www.skilling-hub.com/en-US) | Microsoft partner login required | Schedule-dependent; allow the listed start/end time plus labs | Search SC-401, Purview, information security, and security workshops after sign-in; public pages did not expose a stable SC-401 listing or duration. |
| Microsoft Purview [documentation hub](https://learn.microsoft.com/en-us/purview/) | Free | Ongoing reference; 8–15h focused reading | Use for current prerequisites, supported locations, roles, licensing, limits, and portal changes. |

No current exam-specific Pluralsight, O'Reilly, or Whizlabs learning page with sufficiently stable public metadata was independently verified on September 1, 2026. That is a discovery gap, not a claim that those libraries contain no relevant Purview content. Search them by the exact exam code and compare the publication/update date and syllabus against all three current domains before purchasing.

### Qualified blog reading — Turn an oversharing finding into evidence

[From Oversharing to Enforcement](https://techcommunity.microsoft.com/blog/microsoft-purview-blog/from-oversharing-to-enforcement-a-practical-guide-to-ai-data-security-with-micro/4513727), **George Smyrlis, Microsoft Purview Blog, April 23, 2026**. Allow 20–30 minutes for the article and an original exercise: select one synthetic overshared site, assign a data owner, propose one permission correction and one supported DLP control, then specify positive and negative verification cases and audit evidence.

The discover, remediate, prevent and monitor sequence is useful for Scenario 3. Recheck preview, tenant, role and workload support in current DSPM/network documentation. Broad article claims about automated remediation or complete auditing do not prove that every agent, third-party app or route is covered. The public article was reviewed; its tenant workflow was not executed.
