# Guide depth and related-item standard

This project measures guide quality by useful objective coverage, not by forcing every guide to the same word count. A mature guide should help a learner recognize a concept, explain it, distinguish it from nearby concepts, apply it, troubleshoot it, and decide when it is appropriate.

## Objective treatment

For each published objective, include the elements that materially improve learning:

1. **Plain-language explanation** — what the product, feature, or decision means.
2. **Mental model** — how the parts relate and where the control or data boundary sits.
3. **Decision guidance** — when to choose one option instead of another.
4. **Example** — configuration, command, scenario, architecture, or workflow.
5. **Failure mode** — a common misconception, security risk, or troubleshooting clue.
6. **Hands-on check** — something the learner can configure, inspect, or explain.
7. **Current source** — the official blueprint for scope; current first-party product
   documentation for behavior when available; otherwise evaluated, cited supplementary evidence
   with an adjacent confidence label and validation gap.

Not every objective needs all seven in equal depth. High-weight, operationally risky, or easily confused topics deserve more treatment than straightforward vocabulary.

Non-vendor sources are welcome when they improve explanation, distribution coverage, operational
realism, or reproducibility. They must be attributed and evaluated under `docs/SOURCE-QUALITY.md`.
They do not define what an exam covers. When first-party behavior cannot be confirmed, label the
passage **Corroborated — verify current** or **Unconfirmed — validation needed**, state what is
missing, and give a safe way to test it. Never turn uncertain material into a production-ready
instruction or an unlabeled fact.

## Related items

Use the exact prefix below when adjacent knowledge makes an objective easier to understand or apply:

> **Related item:** Explain the related prerequisite, operational concern, architecture pattern, or neighboring product concept and why it matters here.

A related item is deliberately outside the strict wording of the objective or is broader than the exam requires. It must be relevant, concise enough not to displace the published objective, and supported by an appropriate source. It must not be presented as a prediction about undisclosed exam content.

Good related items include:

- a prerequisite that explains why a feature behaves as it does;
- an operational consequence such as incident response, cost, or observability;
- a neighboring control that is commonly confused with the objective;
- a later certification or job-role topic that gives the current concept context.

Poor related items include unrelated trivia, provider marketing, remembered exam content, and speculative claims that something is likely to appear on the exam.

## Study-depth entry points

Long guides must preserve their depth without requiring every learner to follow the same route. The generated guide-start panel exposes three choices:

- **Exam essentials** for the objective map, key distinctions, and readiness checklist;
- **Deep understanding** for explanations, decisions, failure modes, and related items; and
- **Hands-on labs** for practice that produces inspectable evidence.

Where an exact exam voucher or discounted exam offer is supported by current
public sponsor terms, the generated guide shows a dated **Exam vouchers and
discounts** notice before Start here. Maintain the central
[voucher directory](VOUCHER-OPPORTUNITIES.md) and its explicitly scoped
`config/voucher-notices.json` mapping together, rather than duplicating
promotional text in the authored teaching guide. Distinguish public and
restricted eligibility, claim and exam deadlines, and unverified stock. Remove
closed offers on refresh. This is an editorial notice and does not imply that
the exam objectives or guide were reviewed.

These are navigation aids, not separate review states. Within a guide, use `Related item:` for adjacent supporting knowledge. Use an explicit **Beyond the exam** label only when material is useful professional depth but is neither a published objective nor necessary foundation.

## Heading structure

Give each guide a level-two **Key terms and phrases** section immediately before **Places to learn**. Work through the published domains and their teaching sections when choosing terms. Include the concepts, product features, mechanisms and measurements a learner will encounter across the guide. Around 35–60 entries suits many guides. Broader outlines may need more. Organize entries in short tables by topic and keep closely related concepts together so readers can compare them.

Link each term to the passage that teaches it. Explain its meaning in this certification's context and expand unfamiliar acronyms. Use a short example for a decision or behavior. For a quantity, a calculation with units and a clear denominator can supply the definition. For elective paths, supporting knowledge or unpublished objectives, preserve the scope stated in the teaching passage.

Every guide has exactly one level-one heading for its title. Major guide parts use level-two headings, with level three and level four reserved for nested topics. The website limits the visible right-side table of contents to major level-two sections; search and in-page headings still expose the full detail.

## Current dates and upcoming changes

Make the first screen a clear statement of what is current, not a chronological
maintenance history. Use the **latest verified blueprint check** in the guide
start panel; show the applicable exam outline's effective date when known and
a confirmed upcoming change with its effective date and concise impact. Distinguish
an issuer's page-update date from an exam-effective date. If there is a later
partial content or source correction, label its scope rather than suggesting
the entire guide was revalidated.

During the normal refresh, consolidate redundant older date callouts at the
top of the guide. Link to the dated evidence or historical review record; keep
local date-specific caveats that materially affect coverage, product behavior,
prerequisites or exam eligibility. Do not erase historical evidence or alter
verified dates simply because the site rebuilt or a different section changed.
Advance a check date only when the corresponding source and scope were
actually checked.

For the initial Microsoft, Microsoft Office and GitHub presentation cleanup,
`config/guide-intro-cleanup.json` records exact reviewed introduction hashes,
the earlier source paragraphs that belong in a closed review-history note,
and the current outline/transition paragraphs to promote. The published copy
keeps the authoritative scope, upcoming effective dates, current cautions,
retirement status and original historical evidence accessible. Authored
teaching guides and their last-verified dates are untouched. If an introduction
changes on a later refresh, the builder conservatively falls back to its
authored wording; re-evaluate or remove its cleanup record after verifying the
new introduction. Do not blindly regenerate a hash to accept a changed scope
or move a newly announced effective date into historical notes. Other vendors
adopt the standard during their normal refreshes.

## Scenario checks and exam distinctions

Use the AB-100 pattern as the standard when creating or substantively refreshing a guide. Near the end of the teaching material, before **Key terms and phrases** and **Places to learn**, add **Scenario checks and exam distinctions** when there is enough verified content. Within that section, use **Knowledge checks**, worked **Answer checkpoints**, a distinctions table when meaningful, and a readiness checklist. Existing guides may preserve their numbered headings and anchors; this is a study experience standard, not a forced renumbering.

- Write original questions that test choices, dependencies, troubleshooting, calculations, or application of published objectives. Never use recalled/actual exam questions, exam dumps, copied commercial practice items, or unsupported predictions.
- Provide a one-to-one, consecutively numbered worked explanation for each question, including why a close alternative is weaker when that matters. State assumptions and units for calculations; do not invent missing facts. Keep source citations in the teaching passage and verify current claims against the official objectives and applicable first-party docs.
- A short guide is not automatically weak, but a question count or reading-time target does not establish coverage. Where public scope or teaching depth is missing, record the gap and improve the substantive material first. Do not manufacture questions or claim a complete blueprint when information is unavailable.
- Prefer a simple numbered Markdown question list and an adjacent answer key with exactly matching numbers (or explicit `**Answer:**` per numbered question). If using a table, label the columns `#`, `Question`, and `Answer and reasoning`. Keep prompts and their answer explanations independently readable; avoid duplicate numbering or answers interleaved with unrelated text.
- On the published site, show the question first and its answer immediately underneath in a closed, native **Show answer** disclosure; learners should not have to scroll to a separate answer list. The source Markdown keeps the authored content. Preserve legacy question/answer headings and deep links. For difficult layouts, keep the original material visible until the pairing can be verified rather than guessing.
- The initial rollout covers Microsoft (including Azure), GitHub, AWS and Google Cloud. During other vendors’ normal reviewed refreshes, use the same format and opt in the specific exam code in `scripts/knowledge_checks.py` (`OPT_IN_EXAMS`); do not enable an entire unreviewed vendor. Check the generated page, paired numbering, answer text and unaffected anchors. Keep existing content/source review dates and status unless a separate reviewed evidence process warrants changing them.

## Depth review

Before calling a guide rebaselined, verify that:

- every published domain and subdomain has visible coverage;
- major distinctions have examples or decision tables;
- labs exercise the highest-value workflows instead of only asking the learner to click through a UI;
- knowledge checks are independently written and test reasoning;
- volatile behavior is marked **VERIFY CURRENT**;
- `Related item:` callouts are clearly distinguished from blueprint coverage;
- the final public section remains `Places to learn` for a consistent reading and publishing experience;
- that section says it is a curated starting point, not a complete list or a requirement to consume every resource.
- each listed learning resource includes a transparent consumption-time estimate; use the published duration or agenda when available, otherwise give an `about` range and state the estimate's basis.

For Microsoft and GitHub resource refreshes, check the [official Microsoft Learn course video directory](https://learn.microsoft.com/en-us/training/course-videos-on-shows) and the exact Microsoft Learn channel playlists when available. Verify the owner, course code, listed episode count and displayed runtimes; add the free direct link to the matching guide and synchronize the shared learning catalog. Label other course codes as supplemental rather than as new certification exams. Metadata and lesson titles establish resource fit, not full current-objective coverage or technical verification.
