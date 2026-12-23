---
exam_code: GAIPT
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/offensive-ai-penetration-tester-gaipt
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: unverified
upcoming_change_checked: 2026-12-23
---

# GAIPT GIAC AI Penetration Tester Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC credential page](https://www.giac.org/certifications/offensive-ai-penetration-tester-gaipt) defines the public identity and objective scope. Checked 2026-12-23. Examples are original and synthetic, not recalled exam items.

**Announced/presale:** GIAC currently labels this credential Presale and says exam-format details are coming soon. Public objectives support this limited learning guide, but registration, objective version, format, timing, scoring and candidate procedures remain unconfirmed. A related SANS course does not prove the exam is bookable. **VERIFY CURRENT.**

## Objective map

The current public page lists 7 unweighted outcomes. The list follows issuer wording and order.

| Public outcome | Evidence to learn |
|---|---|
| [AI Architectural Complexity](#ai-architectural-complexity) | AI attack foundations include model, prompt, data, tool and service behavior. |
| [Alignment Issues](#alignment-issues) | Direct input attacks place adversarial content in the user's prompt; defenses separate instructions from data, constrain tools and validate outputs. |
| [Direct Input Attacks](#direct-input-attacks) | Indirect input attacks arrive through retrieved pages, files or other context. |
| [Foundations of Attack Techniques](#foundations-of-attack-techniques) | Infrastructure assessment considers model service, runtime, dependencies, secrets and isolation. |
| [Indirect Input Attacks](#indirect-input-attacks) | Reconnaissance identifies an authorized system's exposed components and trust boundaries. |
| [Infrastructure Attacks](#infrastructure-attacks) | Alignment issues concern mismatch between intended and observed behavior, policy, user context and safety constraints. |
| [Reconnaissance and Evasion in AI Systems](#reconnaissance-and-evasion-in-ai-systems) | Agents, orchestration and MCP servers create delegated trust and multi-step data flows. |

## Study model and scope boundaries

Analyze AI system boundaries from a defensive assessment perspective: model, API, retrieval data, agent, orchestration, infrastructure, identity and trust. Explain injection and fingerprinting conceptually; practice only on local intentionally vulnerable systems. Presale status means no format or booking is established.

Use [OWASP’s LLM application risks](https://genai.owasp.org/llm-top-10/) and [MITRE ATLAS](https://atlas.mitre.org/) for defensive vocabulary. The public GAIPT page remains the objective source; no external test target or real model should be used.

## Safe synthesis lab

Use a local intentionally vulnerable toy app with synthetic data and inert test strings. Record scope, model/version, trust boundary and remediation; disable egress and tools. No public probes, real data or evasion actions.

**Failure check** — State what was not observed, what can change the conclusion, and which authorization, privacy or safety condition means stop.

## AI Architectural Complexity {#ai-architectural-complexity}

AI attack foundations include model, prompt, data, tool and service behavior. Understand the path and defensive control at a high level; no payload or real target is needed. [Related technical reference](https://atlas.mitre.org/). GIAC's [public outcome statement](https://www.giac.org/certifications/offensive-ai-penetration-tester-gaipt) defines scope.
**Try it** — Diagram a local toy system's components and state which boundary an assessment would review.

**Failure check** — Do not promote a tool example, course lab, model behavior or one provider default into an issuer requirement unless the current objective says so.

## Alignment Issues {#alignment-issues}

Direct input attacks place adversarial content in the user's prompt; defenses separate instructions from data, constrain tools and validate outputs. A refusal test is not a security proof. [Related technical reference](https://genai.owasp.org/llm-top-10/). GIAC's [public outcome statement](https://www.giac.org/certifications/offensive-ai-penetration-tester-gaipt) defines scope.
**Try it** — Use an inert local test string in a deliberately vulnerable toy app and record whether a policy boundary changed.

**Failure check** — Do not promote a tool example, course lab, model behavior or one provider default into an issuer requirement unless the current objective says so.

## Direct Input Attacks {#direct-input-attacks}

Indirect input attacks arrive through retrieved pages, files or other context. Source authorization, sanitization, provenance and output review reduce risk but require testing. [Related technical reference](https://genai.owasp.org/llm-top-10/). GIAC's [public outcome statement](https://www.giac.org/certifications/offensive-ai-penetration-tester-gaipt) defines scope.
**Try it** — Add a harmless instruction-like phrase to a local synthetic document and trace how retrieval and citations handle it.

**Failure check** — Do not promote a tool example, course lab, model behavior or one provider default into an issuer requirement unless the current objective says so.

## Foundations of Attack Techniques {#foundations-of-attack-techniques}

Infrastructure assessment considers model service, runtime, dependencies, secrets and isolation. Fingerprinting produces hypotheses; shared error behavior rarely proves a specific model or version. [Related technical reference](https://atlas.mitre.org/). GIAC's [public outcome statement](https://www.giac.org/certifications/offensive-ai-penetration-tester-gaipt) defines scope.
**Try it** — Compare fictional response headers and latency observations and list at least two possible explanations.

**Failure check** — Do not promote a tool example, course lab, model behavior or one provider default into an issuer requirement unless the current objective says so.

## Indirect Input Attacks {#indirect-input-attacks}

Reconnaissance identifies an authorized system's exposed components and trust boundaries. Evasion concepts should be studied through defensive detection and controlled tests, not public service probing. [Related technical reference](https://www.nist.gov/itl/ai-risk-management-framework). GIAC's [public outcome statement](https://www.giac.org/certifications/offensive-ai-penetration-tester-gaipt) defines scope.
**Try it** — Review an owner-provided architecture inventory and identify one unknown endpoint without sending probes.

**Failure check** — Do not promote a tool example, course lab, model behavior or one provider default into an issuer requirement unless the current objective says so.

## Infrastructure Attacks {#infrastructure-attacks}

Alignment issues concern mismatch between intended and observed behavior, policy, user context and safety constraints. A single compliant answer does not establish robust alignment. [Related technical reference](https://www.nist.gov/itl/ai-risk-management-framework). GIAC's [public outcome statement](https://www.giac.org/certifications/offensive-ai-penetration-tester-gaipt) defines scope.
**Try it** — Compare synthetic expected and observed responses across a small test matrix and state coverage limits.

**Failure check** — Do not promote a tool example, course lab, model behavior or one provider default into an issuer requirement unless the current objective says so.

## Reconnaissance and Evasion in AI Systems {#reconnaissance-and-evasion-in-ai-systems}

Agents, orchestration and MCP servers create delegated trust and multi-step data flows. Review identity, tool scope, context isolation, consent, logging and failure recovery at each handoff. [Related technical reference](https://genai.owasp.org/llm-top-10/). GIAC's [public outcome statement](https://www.giac.org/certifications/offensive-ai-penetration-tester-gaipt) defines scope.
**Try it** — Map a local no-op agent flow and mark where credentials, retrieved text and tool permissions cross boundaries.

**Failure check** — Do not promote a tool example, course lab, model behavior or one provider default into an issuer requirement unless the current objective says so.

## Hands-on practice boundary

Use a local intentionally vulnerable toy app with synthetic data and inert test strings. Record scope, model/version, trust boundary and remediation; disable egress and tools. No public probes, real data or evasion actions.

No course lab, product, tenant, device, candidate account or GIAC exam was accessed. All scenarios are synthetic.

## Knowledge checks

1. What evidence directly supports your decision, and what alternative explanation fits?
2. Which user, asset, data, version or time range was not observed?
3. What authorization, privacy, scope or safety condition would make you stop?

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|---|
| [AI Architectural Complexity](#ai-architectural-complexity) | Explain the mechanism, make a bounded decision, identify evidence and its limits, and practice safely. This is an issuer outcome heading; see its linked teaching section. |
| [Alignment Issues](#alignment-issues) | Explain the mechanism, make a bounded decision, identify evidence and its limits, and practice safely. This is an issuer outcome heading; see its linked teaching section. |
| [Direct Input Attacks](#direct-input-attacks) | Explain the mechanism, make a bounded decision, identify evidence and its limits, and practice safely. This is an issuer outcome heading; see its linked teaching section. |
| [Foundations of Attack Techniques](#foundations-of-attack-techniques) | Explain the mechanism, make a bounded decision, identify evidence and its limits, and practice safely. This is an issuer outcome heading; see its linked teaching section. |
| [Indirect Input Attacks](#indirect-input-attacks) | Explain the mechanism, make a bounded decision, identify evidence and its limits, and practice safely. This is an issuer outcome heading; see its linked teaching section. |
| [Infrastructure Attacks](#infrastructure-attacks) | Explain the mechanism, make a bounded decision, identify evidence and its limits, and practice safely. This is an issuer outcome heading; see its linked teaching section. |
| [Reconnaissance and Evasion in AI Systems](#reconnaissance-and-evasion-in-ai-systems) | Explain the mechanism, make a bounded decision, identify evidence and its limits, and practice safely. This is an issuer outcome heading; see its linked teaching section. |
| [Asset](#ai-architectural-complexity) | A system, service, identity, dataset or other item whose value or exposure matters. |
| [Assumption](#alignment-issues) | A condition taken as true for a decision; record it so it can be checked. |
| [Audit trail](#direct-input-attacks) | A time-ordered record of actions, access and changes that supports later review. |
| [Boundary](#foundations-of-attack-techniques) | A point where data, identity, responsibility or authority is separated. |
| [Confidence](#indirect-input-attacks) | How strongly the available evidence supports a claim, with uncertainty stated. |
| [Control](#infrastructure-attacks) | A technical, administrative or physical measure intended to reduce a defined risk. |
| [Data provenance](#reconnaissance-and-evasion-in-ai-systems) | Where data came from, when it was collected and how it was transformed. |
| [Evidence](#ai-architectural-complexity) | An observation with source, context and limits that supports or challenges a claim. |
| [Failure mode](#alignment-issues) | A way a process, control, tool or inference can produce an unsafe or incorrect result. |
| [False positive](#direct-input-attacks) | A signal or finding that appears to match a condition but does not confirm it. |
| [False negative](#foundations-of-attack-techniques) | A relevant condition that is present but not surfaced by a signal or check. |
| [Governance](#indirect-input-attacks) | Accountability, decision rights and oversight for a defined activity. |
| [Human review](#infrastructure-attacks) | A person checks evidence, context and consequences before an important decision. |
| [Impact](#reconnaissance-and-evasion-in-ai-systems) | The consequence that could follow if a condition occurs or persists. |
| [Indicator](#ai-architectural-complexity) | An observable value or event that may support an investigation but needs context. |
| [Least privilege](#alignment-issues) | Grant only the authority required for a defined task and duration. |
| [Limit](#direct-input-attacks) | A stated condition that narrows what an observation or conclusion can establish. |
| [Measure](#foundations-of-attack-techniques) | A defined value with a numerator, denominator or collection method and a decision use. |
| [Mitigation](#indirect-input-attacks) | An action intended to reduce likelihood, impact or exposure. |
| [Model](#infrastructure-attacks) | A simplified representation or learned function whose assumptions and errors matter. |
| [Monitoring](#reconnaissance-and-evasion-in-ai-systems) | Repeated observation and review against a defined purpose and threshold. |
| [Policy](#ai-architectural-complexity) | An approved rule that states required behavior, responsibility and exceptions. |
| [Prerequisite](#alignment-issues) | A condition required before an activity; audience language alone does not establish one. |
| [Risk](#direct-input-attacks) | The effect of uncertainty on objectives, described with assumptions and context. |
| [Scope](#foundations-of-attack-techniques) | The systems, people, actions, data and time included or excluded from work. |
| [Scenario](#indirect-input-attacks) | A bounded hypothetical case used to reason without affecting real systems or people. |
| [Safeguard](#infrastructure-attacks) | A control selected to address a stated risk and evaluated with evidence. |
| [Signal](#reconnaissance-and-evasion-in-ai-systems) | A data point or event that may warrant attention but is not itself a conclusion. |

## Places to learn

This curated starting point is not a complete list. Training is optional; it does not determine GIAC scope or eligibility. Verify current price, access, prerequisites and versions with the provider.

| Resource | Access | Estimated time |
|---|---|---|
| [GIAC GAIPT credential page](https://www.giac.org/certifications/offensive-ai-penetration-tester-gaipt) | Public identity and objective source; attempt detail may be account-specific. | about 20–40 minutes to map outcomes and record questions (library estimate). |
| [SEC536: Adversarial AI — Penetration Testing AI Systems](https://www.sans.org/cyber-security-courses/adversarial-ai) | Paid course currently listed; 3 days/18 hours, 15 labs, intermediate. HTTP APIs and web security are expected; AI/ML helps but is not required. GIAC remains Presale. **VERIFY CURRENT.** | 3 instructor-led days or 18 self-paced hours (listed course duration; verify current). |
| [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) | Public taxonomy; not permission or a complete test plan. | about 20–40 minutes for current list (estimate). |
| [MITRE ATLAS](https://atlas.mitre.org/) | Public AI threat vocabulary; verify current entries. | about 20–40 minutes for relevant pages (estimate). |
| [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) | Public governance/risk context for authorized assessment. | about 20–40 minutes for selected functions (estimate). |

## Review limitations

Public objective names do not reveal every task or implementation detail. This is a limited learning map, not a vendor document or assurance of exam coverage. Products, platforms, frameworks, models, courses and exam details change; verify with authoritative sources. No technical execution or lab result is claimed.

> **About related items:** Supporting product, framework and secure-practice concepts provide learning context; they do not add objectives beyond the public GIAC map.
