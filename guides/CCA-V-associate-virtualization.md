---
exam_code: CCA-V
vendor_id: citrix
official_blueprint: https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# Citrix Certified Associate – Virtualization Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf) is authoritative. This guide covers the September 15, 2025 edition. The exercises use illustrative data and have not been run in a live environment.

**Credential or exam identifier** — CCA-V · **Library key** — CCA-V

**Preparation and eligibility** — None, replaces retired 1Y0-204.

**VERIFY CURRENT.** Citrix Virtual Apps and Desktops Administration. Published item range and scoring guidance — 60-65, 62%. The guide supplies module names without percentage weights. The cited product releases can differ from the training edition. Check menus and support against your build. Confirm registration against the [Official exam guide](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf) to check the wording of each module. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Module 1 · Site](#topic-1)

- [Module 2 · Machine catalog](#topic-2)

- [Module 3 · Enumeration](#topic-3)

- [Module 4 · Delegated administration](#topic-4)

- [Module 5 · Monitoring](#topic-5)

- [Module 6 · Diagnostic bundle](#topic-6)

- [Module 7 · Session printer](#topic-7)

- [Module 8 · Broker inventory](#topic-8)

- [Module 9 · Resource location](#topic-9)

## Decisions and failure modes

### 1 · Site {#topic-1}

Treat a site as the brokering boundary. Draw the Delivery Controllers, site database, StoreFront servers and workers in separate failure domains. A Virtual Delivery Agent (VDA) on each worker must register before the broker can assign it. Two Controllers dependent on one unavailable network still share a failure.

**Check** — Plan a redundant site deployment. A new image boots but offers no sessions. What do you compare?

[Scope · Module 1](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf)

### 2 · Machine catalog {#topic-2}

Group comparable machines by image and provisioning method in a catalog. A delivery group gives people access to selected resources. Put a pilot update on a small set of machines and prove one authorized user can open the correct application before expanding the group.

**Check** — Publish workloads to appropriate users. Why can a healthy machine be invisible to a user?

[Scope · Module 2](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf)

### 3 · Enumeration {#topic-3}

Workspace connects to a store. StoreFront obtains a list of available resources. Selecting one starts a separate brokering and session connection sequence. Split a failure at the last confirmed step. A cached icon is weak evidence of current availability.

**Check** — Distinguish enumeration from launch access failures. Two users see the same icon. Only external access fails. Where next?

[Scope · Module 3](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf)

### 4 · Delegated administration {#topic-4}

Separate who can run an application from who can change its delivery settings. Give a help desk operator a limited administrative role and scope. In a test plan include a permitted read, a denied edit and a resource outside that scope.

**Check** — Choose administration and connection protections. What evidence demonstrates that a role is narrow enough?

[Scope · Module 4](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf)

### 5 · Monitoring {#topic-5}

Record typical registration counts, launch failures and logon phase times during comparable shifts. A single morning average hides slow users. In Director, compare one affected session with one from the same delivery group and time period.

**Check** — Baseline site and session health. Three of 60 attempts fail. What is the failure rate?

[Scope · Module 5](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf)

### 6 · Diagnostic bundle {#topic-6}

Director helps locate the failing session and phase. Scout gathers diagnostic information for deeper analysis. Start with the timestamp, resource and affected machines. Collect only necessary records and redact private session details before sharing.

**Check** — Use Director and Scout to isolate session failures. When is a diagnostic collection more useful than another screenshot?

[Scope · Module 6](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf)

### 7 · Session printer {#topic-7}

An auto-created printer follows the client printer mapping. A session printer can be assigned through policy, for example by office. Compare users on one endpoint and the same user on two endpoints. Record the policy result, driver and default printer separately.

**Check** — Compare auto-created and session printers. A traveling user receives the wrong office queue. What should you check?

[Scope · Module 7](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf)

### 8 · Broker inventory {#topic-8}

Use the supported PowerShell SDK in a read-only lab to list broker machines and group them by registration and delivery group. Compare the selected site, delegated scope and timestamp with Studio. Keep the original export before filtering.

**Check** — Inspect and administer resources in PowerShell. Why might the console show more rows than the script?

[Scope · Module 8](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf)

### 9 · Resource location {#topic-9}

In a Citrix-managed deployment, Cloud Connectors link a resource location with cloud services. Track which dependencies stay local, including identity and workers. Test a second connector path independently before moving a pilot group.

**Check** — Plan Cloud Connector resilience and migration. Does a healthy cloud dashboard prove an application launches?

[Scope · Module 9](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

### Technical overview · CVAD 2607 LTSR

StoreFront returns the entitled resources through Workspace. On selection the Controller brokers an appropriate VDA, then the client establishes a session with that VDA. A machine catalog groups managed machines. A delivery group controls which resources users may access. Compare a missing application with a visible application that fails to launch. Start with assignment and enumeration for the first, then broker registration, capacity and the actual session route for the second. Machine Creation Services creates copies from a master image, while Provisioning streams a vDisk and can support physical devices. [Technical overview · CVAD 2607 LTSR](https://docs.citrix.com/us/en/citrix-virtual-apps-desktops/2607-ltsr/technical-overview.html)

**Scope** — Direct internal path. External access can involve a Gateway.

### VDA registration · CVAD 2607 LTSR

The Virtual Delivery Agent needs to locate a Controller and trust its identity. ListOfDDCs identifies candidates. ListOfSIDs concerns trust. For one newly cloned machine that fails to register, compare discovery sources and the resolved Controller identity with a working machine before changing delivery group membership. [VDA registration · CVAD 2607 LTSR](https://docs.citrix.com/us/en/citrix-virtual-apps-desktops/2607-ltsr/manage-deployment/vda-registration.html)

**Scope** — Check installed version and policy precedence. Avoid speculative registry changes.

### Local Host Cache · CVAD 2607 LTSR

A secondary broker can broker from a synchronized local copy during a site database outage. If an import fails, a prior successful configuration may still be available. In a log exercise, connect Config Sync event 505 to the timestamp of the last successful import and predict why a newly published application might be missing. A different elected broker may trigger VDA re-registration. [Local Host Cache · CVAD 2607 LTSR](https://docs.citrix.com/us/en/citrix-virtual-apps-desktops/2607-ltsr/manage-deployment/local-host-cache.html)

**Scope** — Do not assume every feature remains available or exercise failover on a production site.

### vDisks · Citrix Provisioning 2507.1 LTSR

Private Image gives a single target read/write access. Standard Image serves multiple targets and separates their writes through cache. In a pilot using device RAM with disk overflow, record target disk headroom and write growth. Per-target changes need not indicate that the shared base image has changed. [vDisks · Citrix Provisioning 2507.1 LTSR](https://docs.citrix.com/us/en/provisioning/2507-1-ltsr/manage/managing-vdisks.html)

**Scope** — Cache persistence varies by mode. Check the chosen cache location and provisioning release.

### Integrating with Citrix products · Gateway

Gateway can front the StoreFront interface and authenticate users, or provide only HDX routing. Draw both paths. A successful sign-in to a directly accessed store does not verify the route used for a remote session. [Integrating with Citrix products · Gateway](https://docs.netscaler.com/us/en/netscaler-gateway/current-release/integrate-citrix-gateway-with-citrix-products.html)

**Scope** — Distinguish appliance and cloud deployments.

### Diagnose user logon issues · Director 2507 LTSR

Compare the slow session with the same user’s successful baseline. If Profile Load increased but brokering stayed flat, inspect the profile before scaling Controllers. Phases can overlap and additional processing can occur, so adding phase durations does not reconstruct wall-clock logon time. [Diagnose user logon issues · Director 2507 LTSR](https://docs.citrix.com/us/en/citrix-virtual-apps-desktops/2507-ltsr/director/troubleshoot-deployments/user-issues/user-logon.html)

**Scope** — Match the VDA and Director versions before comparing available measurements.

### Stream user profiles · Profile Management 2507 LTSR

Profile streaming defers fetching eligible files until access. Compare sign-in time and time to first document open on a fresh test machine. Faster sign-in can coexist with a slower first open. Review exclusions and prefetch behavior before attributing the difference to the network. [Stream user profiles · Profile Management 2507 LTSR](https://docs.citrix.com/us/en/profile-management/2507-ltsr/configure/stream-profiles.html)

**Scope** — Preserve required default exclusions. Verify concurrent-session behavior with the selected configuration.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Worked investigation

A payroll icon disappears for Bea. Alex sees it but cannot launch. Of four machines only two are registered and both have reached capacity. Bea is absent from the assigned group.

1. Create a table with identity, enumeration result, machine eligibility and remaining capacity. Mark the first failed step for each person. Then add Bea to the simulated group without changing capacity.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Reverse the simulated change and show which observations return to baseline.

**Expected reasoning** — Bea should now see the resource but fail at the same later boundary as Alex. Recovering one worker could permit a launch but cannot fix an entitlement. Demonstrate both outcomes independently.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

Answer the questions from the modules again without looking at the worked examples.

1. A new image boots but offers no sessions. What do you compare?
2. Why can a healthy machine be invisible to a user?
3. Two users see the same icon. Only external access fails. Where next?
4. What evidence demonstrates that a role is narrow enough?
5. Three of 60 attempts fail. What is the failure rate?
6. When is a diagnostic collection more useful than another screenshot?
7. A traveling user receives the wrong office queue. What should you check?
8. Why might the console show more rows than the script?
9. Does a healthy cloud dashboard prove an application launches?

## Answers and reasoning

1. Compare its Controller discovery settings, time, name resolution and registration events with a working worker before adding capacity.
2. The machine may exist in a catalog without an appropriate delivery group assignment or application entitlement.
3. Compare a fresh internal launch with the external route. Check the Gateway path and ticket service before modifying the shared image.
4. An allowed session lookup and denied configuration change with the same identity, plus a second check outside its assigned scope.
5. Five percent of attempts. Do not call it five percent of people unless each person made exactly one attempt.
6. When a reproducible registration failure spans several services and you need their events on one timeline.
7. Check which location rule applied and whether the queue was mapped locally or assigned by policy before replacing a driver.
8. An identity, scope, site or query limit may differ. Reconcile the unfiltered totals before interpreting the missing machines as failures.
9. No. A user still depends on local registration, application availability and a working session route.

## Readiness checklist

- [ ] Explain [Site](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Machine catalog](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Enumeration](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Delegated administration](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Monitoring](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Diagnostic bundle](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Session printer](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Broker inventory](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Resource location](#topic-9) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Site](#topic-1) | The administration boundary for a deployment, including its Controllers, machine catalogs and delivery groups. |
| [Machine catalog](#topic-2) | Machines grouped for management by common properties such as provisioning method. |
| [Enumeration](#topic-3) | The step that lists resources available to a user before any session is launched. |
| [Delegated administration](#topic-4) | An administrative role defines permitted operations and a scope limits which objects the operator can manage. |
| [Monitoring](#topic-5) | Tracking measurements and failures over time against a comparable baseline. |
| [Diagnostic bundle](#topic-6) | A set of logs and configuration evidence collected for a particular incident, for example with Scout. |
| [Session printer](#topic-7) | A printer mapped at session start by an assignment policy, such as a queue for the current office. |
| [Broker inventory](#topic-8) | The machines, assignments and registration states visible to a particular operator in the selected site. |
| [Resource location](#topic-9) | The site or cloud network containing the workers and their local dependencies. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

The exam guide recommends CVAD-201, 2402 LTSR, 5 days. Confirm the actual syllabus before booking.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://www.citrix.com/content/dam/citrix61/en_us/documents/exam-prep-guides/citrix-certified-associate-virtualization-cca-v-exam-prep-guide_updated.pdf) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [CVAD-201: Citrix Virtual Apps and Desktops Administration (2402 LTSR)](https://store.globalknowledge.net/course-overviews/be/cvad-201_2402%20ltsr_.pdf) | Paid instructor-led/virtual instructor-led class through authorized providers. The exam guide names CVAD-201; confirm 2402 LTSR, current schedule, labs and price before booking. | 5 days, provider-listed; includes labs. |
| [Citrix customer access FAQ for Pluralsight](https://www.citrix.com/content/dam/eds-citrix/documents/faq-for-pluralsight-customer-access.pdf) | Public PDF Check the company invitation process and locate the appropriate academy. A current subscription and eligible company address may be needed. Verify entitlement before budgeting. | About 5–10 minutes for access and course lists (library estimate) |
| [Citrix Administrator Academy — deploying and provisioning](https://www.pluralsight.com/paths/citrix-administrator-academy) | Older supplementary Pluralsight content. Current access may require subscription or Citrix entitlement. The exam guide names CVAD-201 2402 LTSR as the current direct course route; these 2023–24 modules may use earlier interfaces and are not a version-current replacement. | 1 h 17 min + 3 h 15 min video (provider; exercises excluded). |
