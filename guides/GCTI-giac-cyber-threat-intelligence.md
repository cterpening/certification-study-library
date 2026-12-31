---
exam_code: GCTI
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/cyber-threat-intelligence-gcti
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GIAC Cyber Threat Intelligence Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC credential page](https://www.giac.org/certifications/cyber-threat-intelligence-gcti) is authoritative for public objectives. GIAC controls candidate-specific attempt terms. This bounded guide was prepared from public sources on 2026-12-23; scenarios are original, not recalled exam questions.

**December 31 scope check:** The public GIAC listing was readable (public listing: 82 questions, three hours, 71% for stated version); these are published examples of version-dependent terms, not a guarantee for every attempt. No objective weights are inferred. Verify exact version, format and score in the GIAC account. SANS preparation is optional and does not grant the GIAC credential.

> **About related items:** Product or evidence context helps apply a public scope cluster but does not add objectives beyond the official GIAC page.

## Objective map

| Public scope cluster | Study action |
|---|---|
| [Requirements and intelligence levels](#requirements-and-intelligence-levels) | Explain the evidence, decision and limitation using an original example. |
| [Analysis and confidence](#analysis-and-confidence) | Explain the evidence, decision and limitation using an original example. |
| [Campaign and attribution](#campaign-and-attribution) | Explain the evidence, decision and limitation using an original example. |
| [Collection, storage and pivoting](#collection-storage-and-pivoting) | Explain the evidence, decision and limitation using an original example. |
| [Malware as source](#malware-as-source) | Explain the evidence, decision and limitation using an original example. |
| [Sharing and reporting](#sharing-and-reporting) | Explain the evidence, decision and limitation using an original example. |

Weights were not available in the public map reviewed. These clusters are a bounded study map, not a claim that every attempt detail is public.

## Requirements and intelligence levels {#requirements-and-intelligence-levels}

[Official objective source](https://www.giac.org/certifications/cyber-threat-intelligence-gcti)

Strategic, operational and tactical products serve different decisions. Start from the consumer and identify evidence that could change the decision.

**Try it** — Write one fictional intelligence requirement and derive three products without repeating detail.

**Failure check** — State one evidence limitation and avoid presenting a course example as an issuer requirement.

## Analysis and confidence {#analysis-and-confidence}

[Official objective source](https://www.giac.org/certifications/cyber-threat-intelligence-gcti)

Separate source reliability, information credibility and analytic confidence. Test alternatives and source dependencies.

**Try it** — Assess synthetic reports, trace shared origins and state calibrated confidence.

**Failure check** — State one evidence limitation and avoid presenting a course example as an issuer requirement.

## Campaign and attribution {#campaign-and-attribution}

[Official objective source](https://www.giac.org/certifications/cyber-threat-intelligence-gcti)

Kill chain and Diamond Model are lenses, not proof of identity. Attribution needs evidence, competing explanations and explicit uncertainty.

**Try it** — Map a fictional intrusion to both models and label observed versus inferred relationships.

**Failure check** — State one evidence limitation and avoid presenting a course example as an issuer requirement.

## Collection, storage and pivoting {#collection-storage-and-pivoting}

[Official objective source](https://www.giac.org/certifications/cyber-threat-intelligence-gcti)

Feeds, domains, certificates and internal logs can seed collection, but indicators decay and infrastructure is shared. Preserve context and times.

**Try it** — Build a synthetic indicator graph and identify a false-pivot risk.

**Failure check** — State one evidence limitation and avoid presenting a course example as an issuer requirement.

## Malware as source {#malware-as-source}

[Official objective source](https://www.giac.org/certifications/cyber-threat-intelligence-gcti)

Malware may reveal capabilities but safe analysis needs isolation and authorization. A hash or label alone does not establish campaign or intent.

**Try it** — Design an isolated analysis plan naming metadata, behavior questions and stop conditions.

**Failure check** — State one evidence limitation and avoid presenting a course example as an issuer requirement.

## Sharing and reporting {#sharing-and-reporting}

[Official objective source](https://www.giac.org/certifications/cyber-threat-intelligence-gcti)

State audience, confidence, handling and actionable recommendation. TLP does not authorize disclosure of regulated or personal data.

**Try it** — Draft a fictional brief with evidence, uncertainty, recipient action and sharing marking.

**Failure check** — State one evidence limitation and avoid presenting a course example as an issuer requirement.

## Hands-on lab

Use a synthetic dataset or isolated system you are authorized to inspect. Define scope and authority, record versions and provenance, preserve original evidence, test a competing explanation, and separate observations from inferences. No customer data, live product, paid course lab, candidate account or exam was accessed for this guide.

## Applied learning and worked examples

### Requirements, collection and confidence
Begin with an intelligence requirement tied to an authorized defensive decision: for example, whether current logs suggest exposure relevant to an approved service. Strategic reporting explains organizational risk and options; operational reporting supports incident or campaign context; tactical reporting supplies validated technical indicators and their limits. Collection plans identify relevant sources, legality/access, data owners, refresh timing, provenance and handling rules. An indicator from a vendor feed and a local confirmed observation have different evidentiary weight. A source may be credible while a particular claim is unverified; track both separately.

### Fictional analysis and attribution
Two public-style reports mention the same illustrative identifier, but both cite one original account. They are not independent corroboration. A shared network address or infrastructure provider can relate unrelated activities; a relationship is a lead, not attribution. Build a small evidence table: observation, origin/time, relationship, confidence and plausible alternatives. Use the issuer-described analytical models to organize observed events and possible links, not invent missing stages. An authorized analyst can compare already available defensive evidence and benign context; no target scanning or malware execution is needed for this exercise. Distinguish confidence in underlying activity from confidence in actor attribution.

### Intelligence sharing and feedback
Before distributing a finding, validate relevance, currency, affected assets and permissible audience. Redact personal or sensitive data as needed; follow approved classification/sharing policies. Report what is confirmed, why it matters to recipients, uncertainty, what would change assessment, and appropriate defensive action. A detection rule or block based on weak indicators can cause false positives; require validation and proportional escalation. Reassess indicators when their ownership or relevance changes. Measure decision usefulness, timeliness and correction rate rather than report count. No operational malware analysis, adversary instructions, live targets or restricted sources used.

## Scenario checks and exam distinctions

Original defensive study scenarios, not actual exam items. In your reasoning identify the observation, alternative explanation, missing source, authorized evidence check and confidence.

### Knowledge checks

1. What should an intelligence requirement specify?
2. Two reports cite the same original source. Is that independent confirmation?
3. Why is a shared address weak actor attribution by itself?
4. How do source reliability and claim confidence differ?
5. What is the distinction between tactical and strategic reporting?
6. What should be attached to a proposed indicator-driven control?
7. What should a relationship in a link graph represent?
8. What is a useful intelligence quality measure?

### Answer checkpoints

1. Decision, stakeholder, scope, timeliness and evidence needed.
2. No; track shared provenance and seek independent evidence.
3. Infrastructure can be shared or reassigned; multiple unrelated activities can produce the same indicator.
4. Source history/credibility versus evidence strength for the particular assertion.
5. Technical defensive indicators/context versus organizational risk, choices and impact.
6. Time/scope, confidence, validation, expected impact and authorized review to manage false positives.
7. An observed or inferred connection with provenance and confidence clearly marked.
8. Decision relevance, validated timeliness, errors/corrections and follow-through, not publication volume.

## Readiness checklist
- [ ] I can explain **Requirements and intelligence levels** with an original scenario, evidence boundary and safe next step.
- [ ] I can explain **Analysis and confidence** with an original scenario, evidence boundary and safe next step.
- [ ] I can explain **Campaign and attribution** with an original scenario, evidence boundary and safe next step.
- [ ] I can explain **Collection, storage and pivoting** with an original scenario, evidence boundary and safe next step.
- [ ] I can explain **Malware as source** with an original scenario, evidence boundary and safe next step.
- [ ] I can explain **Sharing and reporting** with an original scenario, evidence boundary and safe next step.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Requirements and intelligence levels](#objective-map) | A public objective cluster; use the issuer page for exact wording. |
| [Analysis and confidence](#objective-map) | A public objective cluster; use the issuer page for exact wording. |
| [Campaign and attribution](#objective-map) | A public objective cluster; use the issuer page for exact wording. |
| [Collection, storage and pivoting](#objective-map) | A public objective cluster; use the issuer page for exact wording. |
| [Malware as source](#objective-map) | A public objective cluster; use the issuer page for exact wording. |
| [Sharing and reporting](#objective-map) | A public objective cluster; use the issuer page for exact wording. |
| [Evidence provenance](#objective-map) | Where an observation came from and how it was collected. |
| [Confidence](#objective-map) | How strongly evidence supports a statement, separate from source reliability. |
| [Collection gap](#objective-map) | A source, population or time range not covered by available evidence. |
| [Baseline](#objective-map) | A defined comparison period or environment. |
| [Validation](#objective-map) | A safe check that distinguishes competing explanations. |
| [Authorization](#objective-map) | Explicit permission and scope for an investigation or test. |
| [Version context](#objective-map) | Dated exam, platform, artifact, tool or document context. |
| [Reproducibility](#objective-map) | Enough method and context for another authorized analyst to repeat reasoning. |
| [False positive](#objective-map) | A match that does not represent the condition it claims to signal. |
| [Retention](#objective-map) | How long a source keeps records and what may be lost. |
| [Time normalization](#objective-map) | Converting timestamps while preserving original time and timezone. |
| [Chain of custody](#objective-map) | A record of evidence handling, transfer and responsibility. |
| [Integrity check](#objective-map) | Whether data changed since a reference point; not proof of completeness. |
| [Alternative hypothesis](#objective-map) | A competing explanation consistent with current evidence. |
| [Telemetry coverage](#objective-map) | Systems, fields, intervals and event types actually collected. |
| [Observation](#objective-map) | A recorded event or artifact, distinct from interpretation. |
| [Inference](#objective-map) | An explanation drawn from observations. |
| [Source independence](#objective-map) | Whether accounts rely on separate evidence or repeat one claim. |
| [Artifact](#objective-map) | A record that may help answer a question, subject to context and limits. |
| [Triage](#objective-map) | A bounded rapid assessment used to choose deeper investigation. |
| [Preservation](#objective-map) | Protecting evidence and recording method, context and integrity. |
| [Indicator](#objective-map) | A time-sensitive observable that may support a hypothesis. |
| [Attribution](#objective-map) | An evidence-based assessment with alternatives and confidence. |
| [Pivot](#objective-map) | A controlled transition to related evidence for a testable question. |
| [Hunt hypothesis](#objective-map) | A falsifiable question with evidence sources and expected observations. |
| [Correlation](#objective-map) | A relationship depending on identifiers, time accuracy and source semantics. |
| [Validation gap](#objective-map) | A missing test or source preventing a stronger conclusion. |
| [Legal authority](#objective-map) | Permission boundary for collecting or analyzing data. |
| [Tool version](#objective-map) | The release used to produce an observation. |
| [System boundary](#objective-map) | The host, service or data set included in an analysis. |
| [Missing data](#objective-map) | A known absence or unavailable source, not evidence of non-occurrence. |
| [Reporting audience](#objective-map) | The decision maker and context for a finding. |
| [Method record](#objective-map) | Documented steps and settings used to produce evidence. |
| [Confidence level](#objective-map) | A calibrated expression of uncertainty. |
| [Coverage limit](#objective-map) | The population, time or source not observed. |

## Places to learn

This curated starting point is not a complete list. Confirm current access, course version, duration and price with the provider. SANS training is not a GIAC exam prerequisite unless GIAC states otherwise for the candidate attempt.

| Resource | Access | Estimated time |
|---|---|---|
| [GIAC GCTI official page](https://www.giac.org/certifications/cyber-threat-intelligence-gcti) | Public issuer source; account may be needed for candidate-specific details. | about 20–40 minutes to record scope and recheck details (library estimate). |
| [FOR578: Cyber Threat Intelligence](https://www.sans.org/cyber-security-courses/cyber-threat-intelligence) | Paid preparation; not proof of complete coverage. | about 1–2 hours for public syllabus review (library estimate); full course time or access duration is unconfirmed and must be checked with SANS. |
| [CISA Cybersecurity Advisories](https://www.cisa.gov/news-events/cybersecurity-advisories) | Public technical/standards reference; supports context, not exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [MITRE ATT&CK](https://attack.mitre.org/) | Public technical/standards reference; supports context, not exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [FIRST TLP 2.0](https://www.first.org/tlp/) | Public technical/standards reference; supports context, not exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [STIX 2.1](https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html) | Public technical/standards reference; supports context, not exam scope. | about 15–30 minutes for a targeted section (library estimate). |
| [GIAC Certification Attempts guidance](https://exams.giac.org/pages/attempts) | Public guidance; confirm the exact attempt in your account. | about 10–20 minutes (library estimate). |

## Review limitations

Tool behavior, OS artifacts, telemetry and standards vary by version. Follow current cited documentation and record the version. No product or lab execution is claimed. This guide remains review-required pending full objective-level review.
