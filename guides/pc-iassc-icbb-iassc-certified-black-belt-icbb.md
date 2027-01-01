---
exam_code: PC-IASSC-ICBB
vendor_id: peoplecert
official_blueprint: https://www.peoplecert.org/browse-certifications/Lean-Six-Sigma/IASSC-Lean-Six-Sigma-43/peoplecert-lean-six-sigma-iassc-certified-black-belt-icbb-3119
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# IASSC Certified Black Belt (ICBB) Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** PeopleCert is authoritative.

**Public assessment summary (VERIFY CURRENT):** 150 multiple-choice questions / 240 minutes / 70% pass; closed book, with issuer-provided embedded formula/table reference only. No formal entry/training requirement; accredited study is recommended. The syllabus lists three-year validity. Verify languages and current candidate terms.

**Public scope recheck (December 31, 2026):** The issuer links a January 2026 English syllabus with explicit phase weighting; follow the current candidate terms. No accredited course materials or actual exam content accessed. See the [January 2026 issuer syllabus](https://www.peoplecert.org/-/media/folders-reorganized/pdfs/syllabus/iassc_lss_black_belt_syllabus_en_v1_1.pdf). The following study-topic map is an explanatory grouping, not a separate weighting scheme or complete treatment of all detailed syllabus topics. Use the linked sections for full coverage, including the specific statistical and control methods.

## Public topic map

### Published phase weights

| Phase | Weight |
|---|---:|
| Define | 13% |
| Measure | 21% |
| Analyze | 27% |
| Improve | 17% |
| Control | 22% |



| Issuer topic | Study focus |
|---|---|
| [Topic 1](#topic-1) | Strategic DMAIC leadership |
| [Topic 2](#topic-2) | Hypothesis tests, regression and experimental design |
| [Topic 3](#topic-3) | Process mapping, FMEA and capability |
| [Topic 4](#topic-4) | SPC, control charts and control plans |
| [Topic 5](#topic-5) | Lean integration and waste reduction |
| [Topic 6](#topic-6) | Change and stakeholder leadership |

## Topic 1: Strategic DMAIC leadership

Define customer impact, scope and baseline before selecting tools. Phase reviews should test whether evidence is sufficient to proceed.

**Worked scenario and failure mode:** A charter promises fewer defects but does not define a defect. Agree the operational definition and baseline before analysis.

## Topic 2: Hypothesis tests, regression and experimental design

Select methods based on variable type, sampling and assumptions. Tests assess evidence under a model; regression examines relationships; experiments can test controlled factors.

**Worked scenario and failure mode:** Staffing correlates with delays, but peak demand raises both. Include demand as a factor and validate on another period.

## Topic 3: Process mapping, FMEA and capability

A map exposes steps and handoffs; FMEA prioritizes potential failure modes; capability compares stable process behavior with requirements.

**Worked scenario and failure mode:** A high-severity failure has a low occurrence score based on scant data. Mark uncertainty and gather evidence rather than trusting a precise-looking rank.

## Topic 4: SPC, control charts and control plans

Choose a control chart that fits the data and sampling plan. A signal prompts investigation; reacting to common variation can make a process less stable.

**Worked scenario and failure mode:** A manager adjusts output after each small weekly movement. Establish signal rules and a response owner before changing the process.

## Topic 5: Lean integration and waste reduction

Use Lean tools to address verified causes. Mistake-proofing prevents or detects a defined error; Kanban coordinates replenishment. Check effects across variants.

**Worked scenario and failure mode:** A fixture blocks one error but slows another product. Pilot across the mix and measure quality, ergonomics and flow.

## Topic 6: Change and stakeholder leadership

Involve affected roles in designing countermeasures, clarify decision rights and check adoption alongside process outcomes.

**Worked scenario and failure mode:** A control plan is ignored after project close. Assign an operational owner and rehearse the response before handoff.

> **About related items:** Examples add context for learning and do not claim additional issuer objectives.

## Readiness check

Choose a scenario and identify the baseline, decision owner, evidence, uncertainty, response and follow-up measure. Explain one alternative cause and how you would test it.


## Applied learning and worked example

A repair business reports 18 failed repairs among 200 jobs. Its customer-defined critical-to-quality (CTQ) requirement is successful completion at first visit. Define includes a bounded charter, customer voice, operational defect definition, sponsor and baseline; record repeat visits' actual cost instead of counting customer inconvenience as cash automatically. Measure validates failure coding before comparing sites and checks process stability. In a separate synthetic stable, approximately normal measured dimension, limits are 98 and 102 mm, mean 100.5 mm and sigma 0.5 mm: Cp=(102-98)/(6 x 0.5)=1.33, Cpk=min((102-100.5)/(3 x 0.5),(100.5-98)/(3 x 0.5))=1.0. This illustrates spread versus off-centering; do not extrapolate defect rates to nonnormal or unstable populations. Analyze asks which factors survive a proper comparison after accounting for case mix; reject a simplistic inference from correlation. Improve: a randomized pilot compares two settings each of two approved, benign factors; four treatment combinations (2^2), plus replication if needed, allow a test of factor interaction. Fractional designs trade runs for confounding and require attention to resolution/aliasing; don't treat them as equivalent to a full design. Control names metric, collection frequency, chart type, trigger and response owner. Use p-chart for proportion failed in variable-sized comparable daily job groups; don't use specification limits as control limits. Recheck quality, burden and customer response.

## Scenario checks and exam distinctions

Original learning questions, not real or recalled exam items.

1. A sponsor funds an automated repair scheduler. The team has not confirmed how many repeat visits occurred. What belongs in Define before solution selection?

    **Answer:** A customer-facing CTQ, operational defect definition, baseline evidence, process boundary, owner and measurable goal. A requested technology is a candidate solution, not a proven root cause.

2. Two technicians measure the same repaired part twice. How would you separate measurement variation from actual part variation?

    **Answer:** Gauge R&R using representative parts, operators and repeats; assess variation within operator/repeated measurements versus between operators, and separately check bias against a reference before relying on process comparisons.

3. For a stable approximately normal process with USL 12, LSL 8, mean 11 and sigma 0.5, calculate Cp and Cpk.

    **Answer:** Cp = 4/3 = 1.33. Cpk = min((12-11)/1.5,(11-8)/1.5) = 0.67 (rounded). Spread alone appears adequate relative to centering, but the mean is close to one limit.

4. A test rejects a no-difference null hypothesis with a small p-value. Can the lead conclude the intervention has a commercially important effect?

    **Answer:** Not from that alone. Review estimated effect size, uncertainty, assumptions and operating/cost implications. Statistical evidence against a null does not define business importance.

5. A regression model fits past data well but systematically underpredicts heavy-load conditions. What should the team do?

    **Answer:** Inspect residuals vs fitted values and load or other predictors; investigate model form and assumptions, validate on representative held-out conditions, and avoid extrapolating blindly.

6. A safe two-level full-factorial experiment has three factors. How many distinct setting combinations exist before replication?

    **Answer:** 2^3 = 8. Replication adds observations; randomize runs where practical and consider constraints, interaction effects and error estimation. Fractional designs reduce runs but introduce aliasing.

7. Daily numbers inspected vary between 50 and 250. Which chart type fits the fraction of units classified defective?

    **Answer:** A p-chart, using each group's denominator and corresponding limits under its assumptions, rather than a fixed-size count chart. Defective units are distinct from the number of separate defects.

8. A process drifts after handoff. The project manager asks why the team should not just narrow the specification to trigger earlier warnings.

    **Answer:** Specification limits reflect requirements; control limits estimate process behavior. Define an appropriate signal/response plan and investigate the process change, rather than reinterpreting customer requirements as statistical limits.

## Key terms and phrases

| Term | Meaning |
|---|---|
| baseline | Reference measure used for comparison. |
| countermeasure | Tested action intended to address a supported cause. |
| process owner | Person accountable for process performance and response. |
| variation | Differences among observed process results. |
| control plan | Measure, trigger, owner and response used to sustain results. |
| OEE | Availability, performance and quality factors combined to describe equipment effectiveness. |
| SMED | Approach to reducing equipment setup time. |
| DMAIC | Define, Measure, Analyze, Improve and Control improvement cycle. |
| FMEA | Structured review and prioritization of potential failure modes and effects. |
| Kanban | Visual signal used to authorize replenishment or work. |
| PDCA | Plan, Do, Check, Act improvement cycle. |
| SIPOC | Suppliers, inputs, process, outputs and customers framing tool. |
| regression | Method for examining relationships between variables. |
| capability | Comparison of stable process behavior with defined requirements. |
| control chart | Time-ordered measure with rules for identifying unusual signals. |
| CTQ | Critical-to-quality requirement made measurable. |
| Cp | Potential capability based on process spread relative to specifications. |
| Cpk | Capability adjusted for process centering relative to specification limits. |
| interaction | Effect of one factor changes with another factor level. |
| confounding | Effects cannot be separately identified in a particular design. |
| gauge R&R | Study of repeatability and reproducibility of measurement. |

## Places to learn

This is a curated starting point, not a complete list.

| Resource | Access | Estimated time |
|---|---|---|
| [Official PeopleCert credential page](https://www.peoplecert.org/browse-certifications/Lean-Six-Sigma/IASSC-Lean-Six-Sigma-43/peoplecert-lean-six-sigma-iassc-certified-black-belt-icbb-3119) | Public summary; voucher and partner training may be paid. | 10–15 minutes to inspect, not study time. |
| [IASSC Lean Six Sigma Body of Knowledge](https://orders.iassc.org/lean-six-sigma-body-of-knowledge/) | Official publications distinguish Black, Green and Yellow Belt topic sets, including DMAIC and supporting methods. Purchase/access may be required. It is a topic reference, not a course or a substitute for current issuer terms. | About 1–2 hours to review the relevant Black Belt sections (library estimate; not course runtime). |
| [ASQ DMAIC overview](https://asq.org/quality-resources/dmaic) | Public supplementary resource, not an IASSC syllabus. | 20–40 minutes. |
| [Lean Enterprise Institute introduction](https://www.lean.org/the-lean-post/articles/getting-started-with-lean/) | Public supplementary Lean resource, not exam preparation. | 10–20 minutes. |

**VERIFY CURRENT** syllabus, assessment, languages, eligibility and renewal details directly with PeopleCert.
