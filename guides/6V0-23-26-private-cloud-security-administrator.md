---
exam_code: 6V0-23-26
vendor_id: vmware
official_blueprint: https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: ai-generated-draft
last_verified: 2026-12-21
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-21
---

# VMware Certified Professional - Private Cloud Security Administrator Study Guide

> **Independent AI-assisted resource — Published draft.** The [Official exam guide](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator) is authoritative. This guide covers the October 30, 2026 edition. The exercises use illustrative data and have not been run in a live environment.

**Issuer identifier** — 6V0-23.26 · **Library key** — 6V0-23-26

**Preparation and eligibility** — The candidate profile calls for experience securing VCF with distributed and gateway controls and threat prevention. Confirm formal attainment requirements with Broadcom.

**VERIFY CURRENT.** Proctored through Pearson VUE. 75 items, 90 minutes and a 70% passing score using a scaled method. Use the published focus values as planning guidance. They do not predict exact question counts. Confirm registration against the [Official exam guide](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator) before paying.

> **About related items:** These notes explain nearby concepts. They do not add exam requirements.

## Objective map

Use the [Official exam guide](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator) to check the wording of each topic. The examples below are independent practice. Start with the decision you find hardest to explain.

- [Topic 1 · Private cloud security design (2%)](#topic-1)

- [Topic 2 · Lateral risk (3%)](#topic-2)

- [Topic 3 · Distributed architecture (4%)](#topic-3)

- [Topic 4 · Entitlement planning (4%)](#topic-4)

- [Topic 5 · Distributed firewall settings (6%)](#topic-5)

- [Topic 6 · Lateral protection (11%)](#topic-6)

- [Topic 7 · Security Services Platform (6%)](#topic-7)

- [Topic 8 · Segmentation planning (9%)](#topic-8)

- [Topic 9 · Management domain safeguards (3%)](#topic-9)

- [Topic 10 · Identity and application context (7%)](#topic-10)

- [Topic 11 · Gateway filtering (4%)](#topic-11)

- [Topic 12 · Bare metal coverage (4%)](#topic-12)

- [Topic 13 · Container protection (5%)](#topic-13)

- [Topic 14 · Intrusion detection and prevention (7%)](#topic-14)

- [Topic 15 · Malware safeguards (5%)](#topic-15)

- [Topic 16 · Network traffic analysis (3%)](#topic-16)

- [Topic 17 · Detection and response (2%)](#topic-17)

- [Topic 18 · Policy automation (3%)](#topic-18)

- [Topic 19 · Security troubleshooting (3%)](#topic-19)

- [Topic 20 · Federated policy (4%)](#topic-20)

- [Topic 21 · Software-defined protection (1%)](#topic-21)

- [Topic 22 · Private cloud operations (1%)](#topic-22)

- [Topic 23 · Layered threat analysis (1%)](#topic-23)

- [Topic 24 · Changing threats (2%)](#topic-24)

## Decisions and failure modes

### 1 · Private cloud security design (2%) {#topic-1}

Workload and management traffic cross different trust boundaries. Map sensitive flows before defining controls.

**Failure clue** — A perimeter-only model overlooks internal traffic.

**Try it** — Mark enforcement points on a service diagram.

[Scope · Topic 1](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 2 · Lateral risk (3%) {#topic-2}

Compromised identities can put adjacent workloads at risk. Limit communication to approved application dependencies.

**Failure clue** — Shared accounts complicate incident attribution.

**Try it** — Identify unnecessary dependencies in a fictional service map.

[Scope · Topic 2](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 3 · Distributed architecture (4%) {#topic-3}

Distributed enforcement places controls close to protected workloads. Separate centralized policy definition from local enforcement.

**Failure clue** — A saved policy may lack effective coverage.

**Try it** — Compare intended scope with realized protection.

[Scope · Topic 3](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 4 · Entitlement planning (4%) {#topic-4}

vDefend editions and core-based licensing affect available features. Reconcile protected inventory with current terms.

**Failure clue** — Counting VMs alone misses core-based obligations.

**Try it** — Build a host and entitlement worksheet.

[Scope · Topic 4](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 5 · Distributed firewall settings (6%) {#topic-5}

Scope and ordering influence which rules apply. Review group membership before changing defaults.

**Failure clue** — Stale membership excludes intended workloads.

**Try it** — Compare effective rules for two sample members.

[Scope · Topic 5](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 6 · Lateral protection (11%) {#topic-6}

Policy should express approved communication between workload groups. Allow only identified application dependencies and validate in stages.

**Failure clue** — An overly wide source group expands access.

**Try it** — Build positive and negative checks for a fictional three-tier service.

[Scope · Topic 6](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 7 · Security Services Platform (6%) {#topic-7}

SSP provides supporting data and analytics infrastructure. Plan capacity, connectivity and service health together.

**Failure clue** — Missing data can resemble a quiet environment.

**Try it** — Compare event freshness with platform health.

[Scope · Topic 7](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 8 · Segmentation planning (9%) {#topic-8}

Observed dependencies inform proposed application boundaries. Review recommendations with service owners over representative periods.

**Failure clue** — Short observations miss scheduled jobs.

**Try it** — Reconcile a proposed rule with documented business needs.

[Scope · Topic 8](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 9 · Management domain safeguards (3%) {#topic-9}

Administrative infrastructure has critical identity and recovery dependencies. Preserve verified management paths during staged changes.

**Failure clue** — Overly broad isolation can block recovery.

**Try it** — Identify essential DNS, time and backup dependencies.

[Scope · Topic 9](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 10 · Identity and application context (7%) {#topic-10}

Identity-aware rules distinguish users while application context distinguishes traffic. Use validated identity mappings for shared environments.

**Failure clue** — Stale mappings misattribute sessions.

**Try it** — Compare role requirements for two fictional users.

[Scope · Topic 10](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 11 · Gateway filtering (4%) {#topic-11}

Gateway policies govern traffic crossing the relevant boundary. Place controls where the intended traffic actually travels.

**Failure clue** — Local workload traffic may never reach the gateway.

**Try it** — Trace one internal and one external request.

[Scope · Topic 11](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 12 · Bare metal coverage (4%) {#topic-12}

Supported agents extend policy to physical systems. Verify OS compatibility and rollout ownership.

**Failure clue** — An unhealthy agent creates a coverage gap.

**Try it** — Compare server inventory with agent health.

[Scope · Topic 12](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 13 · Container protection (5%) {#topic-13}

Workload identity must survive rescheduling and address changes. Use supported application grouping rather than short-lived addresses.

**Failure clue** — Recreated replicas can lose assumed coverage.

**Try it** — Compare intended protection before and after a hypothetical rollout.

[Scope · Topic 13](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 14 · Intrusion detection and prevention (7%) {#topic-14}

Detection reports suspicious behavior while prevention can intervene. Evaluate false positives before enabling blocking.

**Failure clue** — An untested policy can interrupt legitimate applications.

**Try it** — Review a benign sample alert and escalation criteria.

[Scope · Topic 14](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 15 · Malware safeguards (5%) {#topic-15}

File-related security signals complement network controls. Coordinate response ownership and recovery plans.

**Failure clue** — An isolated alert cannot establish total impact.

**Try it** — Walk through an approved synthetic incident record.

[Scope · Topic 15](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 16 · Network traffic analysis (3%) {#topic-16}

Traffic patterns provide context for unusual communication. Compare deviations with normal operating periods.

**Failure clue** — Scheduled transfers can appear anomalous.

**Try it** — Annotate a sample flow timeline with planned activity.

[Scope · Topic 16](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 17 · Detection and response (2%) {#topic-17}

NDR relates multiple signals into an incident hypothesis. Correlate affected assets, identities and time before escalation.

**Failure clue** — Duplicate events inflate apparent impact.

**Try it** — Build a timeline from fictional alerts.

[Scope · Topic 17](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 18 · Policy automation (3%) {#topic-18}

Automated changes should make intended and actual state converge. Review a proposed difference and obtain approval before deployment.

**Failure clue** — Unscoped updates affect unrelated groups.

**Try it** — Verify a repeated dry run proposes no additional changes.

[Scope · Topic 18](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 19 · Security troubleshooting (3%) {#topic-19}

A policy change must reach the intended enforcement point. Compare group membership, effective rules and event times.

**Failure clue** — Missing logs do not establish permission.

**Try it** — Locate the first mismatch in a fictional policy record.

[Scope · Topic 19](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 20 · Federated policy (4%) {#topic-20}

Global Manager coordinates policy across participating locations in NSX Federation. Each site has a Local Manager. For site registration, verify the cluster virtual IP or its fully qualified domain name. An individual node can answer management requests while location registration fails. [Broadcom registration example](https://knowledge.broadcom.com/external/article/401580/nsxt-federation-deployment-unable-to-add.html)

Global policy spans sites through NSX Federation. Separate global intent from site-specific dependencies.

**Failure clue** — Disconnected sites can retain outdated state.

**Try it** — Compare global scope with local realization.

[Scope · Topic 20](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 21 · Software-defined protection (1%) {#topic-21}

Policy can follow workload identity independently of physical placement. Classify assets before grouping them.

**Failure clue** — Physical location may not reflect sensitivity.

**Try it** — Explain the classification of two example services.

[Scope · Topic 21](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 22 · Private cloud operations (1%) {#topic-22}

Shared infrastructure creates responsibilities across teams. Assign owners for configuration, updates and incident response.

**Failure clue** — Unowned exceptions can persist indefinitely.

**Try it** — Set an expiry and review owner for an exception.

[Scope · Topic 22](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 23 · Layered threat analysis (1%) {#topic-23}

Different detection methods contribute independent evidence. Combine observations when a single signal is ambiguous.

**Failure clue** — A known pattern alone may lack context.

**Try it** — Name corroborating evidence for a sample alert.

[Scope · Topic 23](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

### 24 · Changing threats (2%) {#topic-24}

Risk priorities evolve with the environment and current advisories. Update defensive assumptions using dated, trusted reports.

**Failure clue** — Old incident patterns can misdirect investment.

**Try it** — Document a review date and recovery exercise.

[Scope · Topic 24](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator)

## Applied examples and technical evidence

**VERIFY CURRENT.** Compare the documentation release with the target environment. Treat the examples as proposed checks and confirm behavior in a disposable system.

### Accelerating Microsegmentation Adoption with Security Segmentation Assessment

Segmentation assessment distinguishes infrastructure services, environment boundaries and application policy coverage. Group application members, record communication needs, and include dependencies like DNS and time synchronization. Compare a rule inventory with flow coverage. A named group alone does not demonstrate that traffic uses a specific protective rule. [Accelerating Microsegmentation Adoption with Security Segmentation Assessment](https://blogs.vmware.com/security/2025/06/accelerating-micro-segmentation.html)

**Scope** — Vendor feature overview, June 2025. A score describes the observed period. Include infrequent jobs when choosing representative traffic.

### NSX REST API · SecurityPolicy schema

Evaluation category governs relative policy order. Scope identifies where policy applies. Before approving a policy change, compare its proposed scope and connectivity preference with the intended protection boundary. Record the default behavior separately from named exceptions. [NSX REST API · SecurityPolicy schema](https://developer.broadcom.com/xapis/nsx-t-data-center-rest-api/latest/schemas_SecurityPolicy.html)

**Scope** — Read-only schema review. Confirm the target API version and actual realized policy before inferring enforcement.

### Self-service Security with vDefend and VCF Automation

Provider guardrails and project-level self-service operate at different scopes. Map a proposed application rule to the relevant organization, project and VPC. Verify the permissions of the requesting identity and compare the expected application identity with the log context. [Self-service Security with vDefend and VCF Automation](https://blogs.vmware.com/security/2026/11/self-service-security-with-vdefend-and-vcf-automation.html)

**Scope** — VCF Automation 9.1 example. Check feature support and licensing on the selected build.

## Hands-on lab

Use a worksheet and fictional identifiers. No production changes or credentials are needed. Keep predicted and observed results in separate columns.

### Planning exercise

Design a control test before the investigation. Which evidence would you preserve for the next operator?

### Worked investigation

A payroll service has a web tier, an application tier and a datastore. A desktop group needs the web endpoint only. A planned policy change affects three groups with overlapping membership.

1. Make an allow and deny matrix for the required connections. Compare the intended policy with effective group membership and observed flows. Include a permitted health probe and a denied direct desktop-to-data flow.
2. Record the first failed assumption, an alternative explanation and one result that would change your conclusion.
3. Propose one reversible change. Predict what will improve, then explain how to restore and verify the original state.

**Expected reasoning** — Group overlap can widen access despite a plausible rule name. Check membership and evaluation order. Match the allowed and denied observations to policy logs before rollout. Revert the pilot if a required health check fails.

> **Related item:** A test of one component leaves other dependencies untested. Keep the initial observations with the result so another operator can repeat your comparison.

## Knowledge checks

1. A rule permits the correct server names but one workload is denied. What do you inspect?
2. Does a week without observed traffic justify removing a dependency?
3. The global policy was saved. What confirms coverage at both sites?

## Answers and reasoning

1. Confirm dynamic group membership at the affected location and match the actual source and destination against the realized rules.
2. No. The sample may miss month-end or recovery activity. Compare service owner records with a representative observation window.
3. Compare intended location scope and local realization with a permitted and a denied synthetic transaction in each location.

## Readiness checklist

- [ ] Explain [Private cloud security design (2%)](#topic-1) and defend your choice using the evidence in the example.
- [ ] Explain [Lateral risk (3%)](#topic-2) and defend your choice using the evidence in the example.
- [ ] Explain [Distributed architecture (4%)](#topic-3) and defend your choice using the evidence in the example.
- [ ] Explain [Entitlement planning (4%)](#topic-4) and defend your choice using the evidence in the example.
- [ ] Explain [Distributed firewall settings (6%)](#topic-5) and defend your choice using the evidence in the example.
- [ ] Explain [Lateral protection (11%)](#topic-6) and defend your choice using the evidence in the example.
- [ ] Explain [Security Services Platform (6%)](#topic-7) and defend your choice using the evidence in the example.
- [ ] Explain [Segmentation planning (9%)](#topic-8) and defend your choice using the evidence in the example.
- [ ] Explain [Management domain safeguards (3%)](#topic-9) and defend your choice using the evidence in the example.
- [ ] Explain [Identity and application context (7%)](#topic-10) and defend your choice using the evidence in the example.
- [ ] Explain [Gateway filtering (4%)](#topic-11) and defend your choice using the evidence in the example.
- [ ] Explain [Bare metal coverage (4%)](#topic-12) and defend your choice using the evidence in the example.
- [ ] Explain [Container protection (5%)](#topic-13) and defend your choice using the evidence in the example.
- [ ] Explain [Intrusion detection and prevention (7%)](#topic-14) and defend your choice using the evidence in the example.
- [ ] Explain [Malware safeguards (5%)](#topic-15) and defend your choice using the evidence in the example.
- [ ] Explain [Network traffic analysis (3%)](#topic-16) and defend your choice using the evidence in the example.
- [ ] Explain [Detection and response (2%)](#topic-17) and defend your choice using the evidence in the example.
- [ ] Explain [Policy automation (3%)](#topic-18) and defend your choice using the evidence in the example.
- [ ] Explain [Security troubleshooting (3%)](#topic-19) and defend your choice using the evidence in the example.
- [ ] Explain [Federated policy (4%)](#topic-20) and defend your choice using the evidence in the example.
- [ ] Explain [Software-defined protection (1%)](#topic-21) and defend your choice using the evidence in the example.
- [ ] Explain [Private cloud operations (1%)](#topic-22) and defend your choice using the evidence in the example.
- [ ] Explain [Layered threat analysis (1%)](#topic-23) and defend your choice using the evidence in the example.
- [ ] Explain [Changing threats (2%)](#topic-24) and defend your choice using the evidence in the example.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Private cloud security design (2%)](#topic-1) | Workload and management traffic cross different trust boundaries. |
| [Lateral risk (3%)](#topic-2) | Compromised identities can put adjacent workloads at risk. |
| [Distributed architecture (4%)](#topic-3) | Distributed enforcement places controls close to protected workloads. |
| [Entitlement planning (4%)](#topic-4) | vDefend editions and core-based licensing affect available features. |
| [Distributed firewall settings (6%)](#topic-5) | Scope and ordering influence which rules apply. |
| [Lateral protection (11%)](#topic-6) | Policy should express approved communication between workload groups. |
| [Security Services Platform (6%)](#topic-7) | SSP provides supporting data and analytics infrastructure. |
| [Segmentation planning (9%)](#topic-8) | Observed dependencies inform proposed application boundaries. |
| [Management domain safeguards (3%)](#topic-9) | Administrative infrastructure has critical identity and recovery dependencies. |
| [Identity and application context (7%)](#topic-10) | Identity-aware rules distinguish users while application context distinguishes traffic. |
| [Gateway filtering (4%)](#topic-11) | Gateway policies govern traffic crossing the relevant boundary. |
| [Bare metal coverage (4%)](#topic-12) | Supported agents extend policy to physical systems. |
| [Container protection (5%)](#topic-13) | Workload identity must survive rescheduling and address changes. |
| [Intrusion detection and prevention (7%)](#topic-14) | Detection reports suspicious behavior while prevention can intervene. |
| [Malware safeguards (5%)](#topic-15) | File-related security signals complement network controls. |
| [Network traffic analysis (3%)](#topic-16) | Traffic patterns provide context for unusual communication. |
| [Detection and response (2%)](#topic-17) | NDR relates multiple signals into an incident hypothesis. |
| [Policy automation (3%)](#topic-18) | Automated changes should make intended and actual state converge. |
| [Security troubleshooting (3%)](#topic-19) | A policy change must reach the intended enforcement point. |
| [Federated policy (4%)](#topic-20) | Global policy spans sites through NSX Federation. |
| [Software-defined protection (1%)](#topic-21) | Policy can follow workload identity independently of physical placement. |
| [Private cloud operations (1%)](#topic-22) | Shared infrastructure creates responsibilities across teams. |
| [Layered threat analysis (1%)](#topic-23) | Different detection methods contribute independent evidence. |
| [Changing threats (2%)](#topic-24) | Risk priorities evolve with the environment and current advisories. |

## Places to learn

This curated starting point is not a complete list. Choose one resource for a weak objective. You do not need to complete every course. **VERIFY CURRENT** access, version and duration.

| Resource | Access | Estimated time |
|---|---|---|
| [Official exam guide](https://docs.broadcom.com/doc/vmware-vdefend-lateral-security-and-advanced-threat-prevention-9-x-administrator) | Public PDF. Compare each mapped topic with the issuer wording. | About 20–35 minutes for a first pass and gap list (library estimate). |
| [vDefend security journey · HOL-2770-01](https://blogs.vmware.com/security/2026/10/mastering-cybersecurity-with-vmware-vdefend-and-avi-via-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Use the guided defensive scenario to distinguish firewall policy decisions from threat alerts. Check the expected workload scope and evidence for each decision. October 2026 VMware security lab guide. Confirm product build and permissions before starting. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
| [VKS ingress and security · HOL-2740-01](https://blogs.vmware.com/security/2026/10/mastering-cybersecurity-with-vmware-vdefend-and-avi-via-hands-on-labs.html) | Public VMware article with links to guided labs. Check registration and current catalog access. Compare the application endpoint with the workload protection boundary. Explain which team would investigate missing ingress versus a policy discrepancy. Supplementary integration example. The October 2026 guide uses a more specific title than the September crosswalk. Confirm the current catalog description. | About 45–90 minutes for one selected exercise and a brief write-up (library estimate) |
