---
exam_code: NPX
vendor_id: nutanix
official_blueprint: https://www.nutanix.com/support-services/training-certification/certifications/nutanix-platform-expert
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# Nutanix Platform Expert Study Guide

> **Independent AI-assisted resource — limited guide, review required.** The issuer page defines the credential and published scope. This resource uses original study prompts; it does not claim human review, exam prediction or live product validation.

> **About related items:** Product release, compatibility, implementation and operational details help explain the stated domains, but do not add to exam scope.

**Candidate context:** The issuer lists NCP-MCI, NCM-MCI and NCX-MCI prerequisites and expects broad multi-stack expertise. Confirm current application requirements directly with the program. Confirm exact eligibility, version and booking terms in the issuer's current exam route.

**Status and version boundary:** This is an application and design-review/defense program. Public pages do not expose the full current acceptance rubric or private candidate instructions. Do not infer weighting or panel scoring. The public source was reviewed 2026-12-23. Product versions and exam labels are separate axes. **VERIFY CURRENT** before using a procedure, support assertion, cloud region/SKU or schedule.

## Objective map

| Published domain | Public issuer tasks |
|---|---|
| Application and Design Review | Prepare a candidate-authored application; the issuer describes panel design presentation, Q&A, hands-on and design exercises. |
| Conceptual/Logical Design | Address scale, resilience, performance, control plane, protection/recovery, security/compliance, VM design, **virtual networking design**, and third-party integrations. |
| Web-scale technologies and operating models | Explain how relevant web-scale technologies and operating models affect consultation, operational readiness and the proposed design. |
| Physical Design and Consultation | Justify sizing, platform, storage, networking, management and datacenter infrastructure; show discovery, risk, assumptions, operations readiness and migration reasoning. |

The table follows the public issuer page or EBG. This limited guide does not claim hidden scoring criteria or coverage beyond that map.

## Study approach

For every task, make a one-page evidence card: the scenario; required assumptions; decision; dependencies; observable success evidence; failure signal; and current source/version. Compare alternatives only when the issuer task calls for it. Keep the exam domain and the product explanation separate. The exercises below are paper-based; no Nutanix product, cloud tenant, exam or lab was accessed.

## Domain study checks

### Application and design review

The public process describes a candidate-authored application followed by panel design review. Build a portfolio narrative from a real authorized design: business context, your role, requirements, decisions, constraints and outcomes. Do not copy customer-sensitive data or assume public pages expose all acceptance criteria.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Conceptual/logical design

Show how scale, resilience, performance, control plane, data protection/recovery, security/compliance, VM design, virtual networking design and third-party integration meet requirements. Connect each design decision to evidence and trade-off; avoid treating a component list as architecture. Keep logical segmentation, routing, policy and failure boundaries visible, then verify the selected implementation against current support documentation.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.

### Physical design and consultation

Trace sizing, platform, storage, networking, management and datacenter needs to the logical design. Include discovery, risks, assumptions, operational readiness, relevant web-scale operating practices and migration transition. Official candidate materials and mentor feedback govern the application and defense; this guide does not recreate a private rubric.

**Try it:** State the result you expect, one dependency that could fail, and how you would confirm the outcome using current product documentation.
## Applied review exercise

Use a fictional portfolio case: a company is consolidating two environments while keeping an independently operated service online. Write measurable requirements, identify an assumption and risk owner, sketch logical virtual networks and trust boundaries, then trace a requirement through platform, storage, network and operations decisions. State a failure domain, migration rollback trigger and success evidence. Describe a web-scale operating practice only where it changes design or operations; do not predict panel scoring.

## Technical context

The [official technical documentation](https://portal.nutanix.com/page/documents/solutions/details?targetId=NVD-2174-Hybrid-Cloud-6-5-Mid-Market-Design%3ANVD-2174-Hybrid-Cloud-6-5-Mid-Market-Design) supports one product-context area; it does not establish the exam map. Release, licensing, topology, provider region and integrations can change. **VERIFY CURRENT** against the relevant support matrix and release notes. Official NMCID course is a public design-learning route, not proof of NPX acceptance criteria. Schedule/pricing are regional/on-request.

## Scenario checks and exam distinctions

### Rehearse a cross-stack architectural defense

Use a fictional design portfolio for a hospital-like enterprise with no real customer data. Requirements: consolidate infrastructure, preserve application availability during a single host loss, recover the service from a site loss in four hours, and keep sensitive records within approved jurisdictions. The [NPX program page](https://www.nutanix.com/support-services/training-certification/certifications/nutanix-platform-expert) evaluates conceptual/logical and physical designs plus consultation; the [NMCID course](https://www.nutanix.com/support-services/training-certification/training/nutanix-multicloud-infrastructure-design) is relevant preparation. This exercise is not a substitute for private candidate instructions, mentorship or the required design defense.

Put each business need in a decision trace with a measurable acceptance test, a rejected alternative, material risk and identified owner. For physical sizing, suppose four equal nodes provide 80 units of usable compute capacity each and the design needs peak demand of 225 units. A single node loss leaves 240 units, or only 15 units of margin before overhead or further constraints. Two simultaneous losses leave 160 units; the design is not proven for that failure. Storage, memory placement, network and power independence still need separate validation. Do not imply capacity units correspond to a specific supported product SKU.

| Requirement | Defensible proof |
|---|---|
| Single host loss | Surviving resource and placement analysis, controlled recovery test |
| Site recovery | Independent target, data consistency, application dependencies, timed exercise |
| Regulatory boundary | Data location/access inventory and approved retention/transfer design |
| Operational readiness | Runbooks, escalation roles, skills gaps, maintenance and upgrade rehearsal |

### Knowledge checks

Original independently authored practice checks added December 30, 2026; no recalled exam questions.

1. The hypothetical four-node design above loses one node. How much usable compute remains, and what is its margin above the stated peak?
2. Does that number alone prove availability of all virtual machines on failover?
3. The business says the platform must be secure. How do you turn this into traceable design input?
4. The same proposed physical facility serves both purportedly independent sites. Which assumption threatens the design?
5. The client prefers one technology but a third-party integration is not supported for it. What should the architect present?
6. A competing architecture costs less in hardware but requires twice the staffing and additional migration downtime. How should you defend the trade-off?
7. A migration pilot works for one application, but the destination's identity and backup services are not fully available. Is broader cutover justified?

### Answer checkpoints

1. Three × 80 = 240 units remain; 240 − 225 = 15 units of theoretical margin. It is a conditional calculation, not an overall availability guarantee.
2. No. Actual workload placement, reservations, failure-domain compatibility, storage availability, network capacity and control-plane dependencies must also meet the requirement under loss.
3. Gather specific controls, scope, regulatory constraints and owners; express measurable allowed/denied access, approved residency, encryption/retention requirements and evidence. Avoid inferring compliance from feature presence.
4. A common facility/power/network dependency can invalidate independence. Map physical fault domains and test the failure scenario or document the residual risk and seek an explicit decision.
5. Document the requirement, compatibility evidence, risks and supported alternatives. Explain how each fits the design and operating model; do not silently assume unsupported interoperability.
6. Compare total over a declared period including operations, licensing, energy, migration, training and recovery implications; state uncertainty and quantify costs that can be measured. Lower capital cost alone does not establish lower TCO.
7. No. Validate dependency and recovery readiness, target provisioning, migration and rollback criteria across representative workload types before authorizing broader transition.

### Distinctions to explain without notes

- Requirement versus assumption versus constraint; architecture decision versus implementation preference.
- Logical topology versus physical failure domain; aggregate capacity versus feasible placement.
- Capital cost versus lifetime cost; pilot success versus portfolio-wide operational readiness.

## Key terms and phrases

| Term | Meaning here |
|---|---|
| Published domain | Issuer-named scope area; task wording in the official page/EBG is controlling. |
| Success evidence | Observable state showing the intended result, not merely that a request was accepted. |
| Failure domain | A component or dependency whose loss can affect the workload or recovery path. |
| Compatibility matrix | Current supported combination of software, hardware, provider and configuration. |
| Release boundary | Exam or product version context; the two labels do not imply a shared version number. |
| **VERIFY CURRENT** | A detail that may vary by release, region, account, configuration or issuer delivery route. |
| Scope gap | Public details that are not exposed or not fully represented in this limited guide. |

## Places to learn

This curated list is a starting point, not a complete list or a requirement to use every resource. Confirm access, release and regional availability before planning.

| Resource | Access | Estimated time |
|---|---|---|
| [Official NPX page](https://www.nutanix.com/support-services/training-certification/certifications/nutanix-platform-expert) | Public issuer scope and exam/program route. Some booking details may need sign-in. | About 30–45 minutes (library estimate) to annotate its current scope and terms. |
| [Official product documentation](https://portal.nutanix.com/page/documents/solutions/details?targetId=NVD-2174-Hybrid-Cloud-6-5-Mid-Market-Design%3ANVD-2174-Hybrid-Cloud-6-5-Mid-Market-Design) | First-party product context; version and access may vary. It is not a blueprint. | About 30–60 minutes (library estimate) to read the relevant topic and record dependencies. |
| [Official learning resource](https://www.nutanix.com/support-services/training-certification/training/nutanix-multicloud-infrastructure-design) | Official NMCID course is a public design-learning route, not proof of NPX acceptance criteria. Schedule/pricing are regional/on-request. | About 20–40 minutes (library estimate) to review public course outline and access notes; course runtime is not counted here. |

**Scope gap:** This is a limited review-required guide. Public pages do not expose private candidate materials or prove readiness, current regional appointment capacity, or complete product-version alignment. No recalled or live exam questions are used.
