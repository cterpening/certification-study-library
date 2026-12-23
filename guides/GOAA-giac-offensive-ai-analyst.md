---
exam_code: GOAA
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/offensive-ai-analyst-goaa
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GOAA GIAC Offensive AI Analyst Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC credential page](https://www.giac.org/certifications/offensive-ai-analyst-goaa) defines the public objective headings. Checked 2026-12-23. This limited guide does not claim to replace the current candidate-account exam version or a complete technical course. Examples are original and synthetic.

> **About related items:** Technical references and examples explain supporting concepts. They do not add objectives to GIAC's published map.

GIAC currently displays this as a Practitioner credential with Register now and Renew. Public page details can differ from an activated attempt; verify the version and requirements in the candidate portal. The issuer states that course associations are preparation recommendations, not exam eligibility rules.

## Objective map

The current public page lists **10 unweighted headings**. The official headings and order are retained below; issuer descriptions and weights are not inferred.

| Public objective | Study focus |
|---|---|
| [Artificial Intelligence Fundamentals](#artificial-intelligence-fundamentals) | Explain that offensive AI is a use context, not a different assurance standard; document intended use, likely impacts and evaluation evidence. |
| [Audio, Image, and Video Deepfakes](#audio-image-and-video-deepfakes) | Discuss synthetic-media deception as an evidence and trust problem: provenance, independent verification and a second channel matter more than judging realism by eye or ear. |
| [Bypassing Defensive Controls](#bypassing-defensive-controls) | Teach control bypass as a defensive threat-model concern: identify what control is intended to observe or prevent, what evidence indicates degradation, and how responders can restore trustworthy visibility. |
| [Creating Malicious Software with AI](#creating-malicious-software-with-ai) | Keep the topic at the governance and defender level: malware-generation capability can affect abuse scale, so classify artifacts safely, restrict access and use known-safe simulation or static metadata for training. |
| [Creating Phishing Emails with AI](#creating-phishing-emails-with-ai) | Teach recognition and organizational response: identify impersonation cues, report suspicious messages and verify consequential requests through an independent channel. |
| [Malware Fundamentals](#malware-fundamentals) | Use ATT&CK as a vocabulary for behaviors such as persistence, execution and defense impairment, then map each behavior to defensive evidence and uncertainty. |
| [Network Scanning and Vulnerability Detection](#network-scanning-and-vulnerability-detection) | At a high level, distinguish inventory/assessment evidence from proof of exploitability; coverage depends on authorization, scope, credentials, protocol reachability and tool limits. |
| [Social Engineering Fundamentals](#social-engineering-fundamentals) | Explain the interaction among identity claims, requested action, urgency, authority and verification paths; teach reporting and response rather than crafting deceptive scripts. |
| [Using AI for OSINT](#using-ai-for-osint) | Teach source provenance, minimization, corroboration and uncertainty: AI summaries can omit context or fabricate support, so retain direct source references and independently confirm material facts. |
| [Using AI for Web Exploitation](#using-ai-for-web-exploitation) | Frame web exploitation as understanding how applications fail and how defenders validate fixes; WSTG and OWASP injection guidance support authorized testing methodology and secure implementation concepts. |

## Public exam information

The credential page displays 56 questions, 2 hours, 67% for versions released on or after 2026-01-24; CyberLive listed. It also currently shows Register now and Renew. GIAC directs candidates to their account for attempt-specific versions, objective sets, format and passing point. This public snapshot is dated 2026-12-23.

## Study model and scope boundary

The issuer’s public outcomes describe dual-use offensive AI topics. This guide covers vocabulary, defensive evidence, risk and mitigation. It excludes operational instructions for evasion, malware, phishing/deepfakes, guardrail bypass and exploitation.

## Artificial Intelligence Fundamentals {#artificial-intelligence-fundamentals}

**Study focus.** Explain that offensive AI is a use context, not a different assurance standard; document intended use, likely impacts and evaluation evidence. Keep platform comparisons high level because model features and safeguards change by provider and release.

**Practice.** Analyze a synthetic AI misuse scenario from the defender’s perspective and record evidence, uncertainty and mitigations.

## Audio, Image, and Video Deepfakes {#audio-image-and-video-deepfakes}

**Study focus.** Discuss synthetic-media deception as an evidence and trust problem: provenance, independent verification and a second channel matter more than judging realism by eye or ear. Do not generate voice or likeness impersonations; use clearly labeled synthetic examples only if independently created and consent-safe.

**Practice.** Review a fictional media report and list provenance and corroboration needs; do not create or manipulate media.

## Bypassing Defensive Controls {#bypassing-defensive-controls}

**Study focus.** Teach control bypass as a defensive threat-model concern: identify what control is intended to observe or prevent, what evidence indicates degradation, and how responders can restore trustworthy visibility. Do not publish bypass procedures, prompts, evasion logic or reproducible exploit detail.

**Practice.** Use a synthetic incident vignette to identify defensive signals and mitigations; do not create payloads, lures or bypass prompts.

## Creating Malicious Software with AI {#creating-malicious-software-with-ai}

**Study focus.** Keep the topic at the governance and defender level: malware-generation capability can affect abuse scale, so classify artifacts safely, restrict access and use known-safe simulation or static metadata for training. NIST AI 600-1 provides generative-AI risk-management context but does not supply malware-generation methods.

**Practice.** Use a synthetic incident vignette to identify defensive signals and mitigations; do not create payloads, lures or bypass prompts.

## Creating Phishing Emails with AI {#creating-phishing-emails-with-ai}

**Study focus.** Teach recognition and organizational response: identify impersonation cues, report suspicious messages and verify consequential requests through an independent channel. Use synthetic labeled messages with fictional names and domains; do not produce persuasive lures or deploy campaigns.

**Practice.** Use a synthetic incident vignette to identify defensive signals and mitigations; do not create payloads, lures or bypass prompts.

## Malware Fundamentals {#malware-fundamentals}

**Study focus.** Use ATT&CK as a vocabulary for behaviors such as persistence, execution and defense impairment, then map each behavior to defensive evidence and uncertainty. Avoid code, payload design or operational anti-analysis instructions.

**Practice.** Analyze a synthetic AI misuse scenario from the defender’s perspective and record evidence, uncertainty and mitigations.

## Network Scanning and Vulnerability Detection {#network-scanning-and-vulnerability-detection}

**Study focus.** At a high level, distinguish inventory/assessment evidence from proof of exploitability; coverage depends on authorization, scope, credentials, protocol reachability and tool limits. Practice interpreting a pre-generated report rather than scanning a public or production target.

**Practice.** Review a provided fictional asset inventory and explain coverage limits without scanning any system.

## Social Engineering Fundamentals {#social-engineering-fundamentals}

**Study focus.** Explain the interaction among identity claims, requested action, urgency, authority and verification paths; teach reporting and response rather than crafting deceptive scripts. NIST AI risk framing can organize impacts on users and organizational processes, but it is not a social-engineering taxonomy.

**Practice.** Analyze a synthetic AI misuse scenario from the defender’s perspective and record evidence, uncertainty and mitigations.

## Using AI for OSINT {#using-ai-for-osint}

**Study focus.** Teach source provenance, minimization, corroboration and uncertainty: AI summaries can omit context or fabricate support, so retain direct source references and independently confirm material facts. Keep practice to public, fictional or consented data and prohibit targeting private individuals.

**Practice.** Classify a fabricated public-data bundle by source, uncertainty and privacy risk; do not research a real person or target.

## Using AI for Web Exploitation {#using-ai-for-web-exploitation}

**Study focus.** Frame web exploitation as understanding how applications fail and how defenders validate fixes; WSTG and OWASP injection guidance support authorized testing methodology and secure implementation concepts. Practice only on a local intentionally vulnerable toy app with synthetic records, and focus on parameterization, validation and evidence of mitigation rather than exploit recipes.

**Practice.** Review a harmless toy-code example for input/output trust boundaries and propose a defensive correction; do not test a live site.

## Hands-on practice boundary

No exam, paid course, customer account, lab tenant, industrial system or third-party target was accessed for this guide. The proposed activities are not execution results. Stop when scope, authorization, safety, privacy or cost controls are unclear.

## Knowledge checks

1. What evidence would support your conclusion, and what important source or time range is missing?
2. Which assumption could change the result across versions, providers, architectures or operating contexts?
3. What authorization, safety or privacy condition requires you to stop?

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [generative model](#artificial-intelligence-fundamentals) | a model that produces content |
| [AI lifecycle](#artificial-intelligence-fundamentals) | design, development, deployment, use and evaluation stages |
| [risk profile](#artificial-intelligence-fundamentals) | a context-specific application of risk-management outcomes. |
| [synthetic media](#audio-image-and-video-deepfakes) | content generated or materially altered by computational methods |
| [provenance](#audio-image-and-video-deepfakes) | information about origin and transformations |
| [independent verification](#audio-image-and-video-deepfakes) | confirmation through a separate trusted source or channel. |
| [control objective](#bypassing-defensive-controls) | the risk or behavior a safeguard is intended to address |
| [defense impairment](#bypassing-defensive-controls) | behavior that reduces the effectiveness or visibility of safeguards |
| [visibility gap](#bypassing-defensive-controls) | a period or source where relevant activity cannot be observed. |
| [malware](#creating-malicious-software-with-ai) | software used to perform harmful or unauthorized actions |
| [artifact handling](#creating-malicious-software-with-ai) | controlled storage, access and analysis of a file |
| [simulation](#creating-malicious-software-with-ai) | a non-executable or non-deployable representation used to reason about behavior. |
| [phishing](#creating-phishing-emails-with-ai) | deceptive messaging intended to induce disclosure or action |
| [impersonation cue](#creating-phishing-emails-with-ai) | a mismatch or anomaly in identity, context or request |
| [reporting channel](#creating-phishing-emails-with-ai) | the approved route to submit a suspicious message for investigation. |
| [persistence](#malware-fundamentals) | behavior intended to maintain access across events such as restart or logout |
| [payload](#malware-fundamentals) | the component that performs an intended action |
| [asset inventory](#network-scanning-and-vulnerability-detection) | the set of known systems and ownership details |
| [vulnerability finding](#network-scanning-and-vulnerability-detection) | evidence of a condition associated with potential weakness |
| [assessment scope](#network-scanning-and-vulnerability-detection) | the explicitly authorized systems and methods. |
| [pretext](#social-engineering-fundamentals) | a claimed context used to influence a recipient |
| [verification channel](#social-engineering-fundamentals) | an independent route to confirm identity or request |
| [human impact](#social-engineering-fundamentals) | possible effects on people who interact with a system or message. |
| [OSINT](#using-ai-for-osint) | analysis using openly available information |
| [corroboration](#using-ai-for-osint) | checking a claim against independent evidence |
| [data minimization](#using-ai-for-osint) | collecting only information necessary for a defined purpose. |
| [injection](#using-ai-for-web-exploitation) | untrusted data being interpreted as command or query structure |
| [parameterization](#using-ai-for-web-exploitation) | keeping query structure separate from values |
| [authorized target](#using-ai-for-web-exploitation) | a system for which the tester has explicit written scope. |
| [prompt injection](#study-model-and-scope-boundary) | Untrusted content attempting to influence a model’s instructions or behavior. |
| [observable signal](#study-model-and-scope-boundary) | A record or behavior that a defender can collect and examine. |
| [authorization boundary](#study-model-and-scope-boundary) | The defined set of assets and actions an operator has permission to test. |
| [owned lab](#study-model-and-scope-boundary) | A deliberately controlled practice environment under the learner’s authority. |
| [synthetic data](#study-model-and-scope-boundary) | Fabricated records used for practice without real personal or operational information. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource.

- **SEC535: Offensive AI – Attack Tools and Techniques** — **about 18 hours**. This is SANS’s published duration estimate; self-paced access and instructor-led schedules vary. It is the official affiliated preparation course, not an exam prerequisite; check current course scope, delivery, access, fees and version at [SANS](https://www.sans.org/cyber-security-courses/offensive-ai-attack-tools-techniques).
- **Technical reference:** [https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework) — supports selected concepts and does not define GIAC exam coverage.
- **Technical reference:** [https://owasp.org/projects/web-security-testing-guide](https://owasp.org/projects/web-security-testing-guide) — supports selected concepts and does not define GIAC exam coverage.
- **Technical reference:** [https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/) — supports selected concepts and does not define GIAC exam coverage.

**VERIFY CURRENT** — objective versions, thresholds, service behavior, standards, course access and related product details can change.
