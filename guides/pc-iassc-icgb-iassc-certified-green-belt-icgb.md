---
exam_code: PC-IASSC-ICGB
vendor_id: peoplecert
official_blueprint: https://www.peoplecert.org/browse-certifications/Lean-Six-Sigma/IASSC-Lean-Six-Sigma-43/peoplecert-lean-six-sigma-iassc-certified-green-belt-icgb-3117
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# IASSC Certified Green Belt (ICGB) Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** PeopleCert is authoritative.

**Public assessment summary (VERIFY CURRENT):** 100 multiple-choice questions / 180 minutes / 70% pass; closed book, with issuer-provided embedded formula/table reference only. No formal entry/training requirement; accredited study is recommended. The syllabus lists three-year validity. Verify languages and current candidate terms.

**Public scope recheck (December 31, 2026):** The January 2026 English syllabus was readable. Its broad learning objectives (section 3) mention full/fractional factorial experiments; the detailed syllabus and weighted Improve map (sections 5–6) list regression and solution development without a separate DOE section. Retain this issuer discrepancy and verify current scope; the Black Belt detailed syllabus explicitly covers DOE. See the [January 2026 issuer syllabus](https://www.peoplecert.org/-/media/folders-reorganized/pdfs/syllabus/iassc_lss_green_belt_syllabus_en_v1_1.pdf). The following study-topic map is an explanatory grouping, not a separate weighting scheme or complete treatment of all detailed syllabus topics. Use the linked sections for full coverage, including the specific statistical and control methods.

## Public topic map

### Published phase weights

| Phase | Weight |
|---|---:|
| Define | 19% |
| Measure | 32% |
| Analyze | 22% |
| Improve | 8% |
| Control | 19% |



| Issuer topic | Study focus |
|---|---|
| [Topic 1](#topic-1) | Define |
| [Topic 2](#topic-2) | Measure |
| [Topic 3](#topic-3) | Analyze |
| [Topic 4](#topic-4) | Improve |
| [Topic 5](#topic-5) | Control |
| [Topic 6](#topic-6) | Statistics, hypothesis testing and capability |
| [Topic 7](#topic-7) | Measurement systems, regression and process mapping |
| [Topic 8](#topic-8) | SPC and waste control |

## Topic 1: Define

State the customer-relevant problem, scope, sponsor, process owner and constraints. Do not make a proposed solution the problem statement.

**Worked scenario and failure mode:** The request says “install a scanner.” Establish the customer-impacting error and baseline before approving a solution.

## Topic 2: Measure

Create consistent operational definitions and collection rules, then check the measurement system and baseline.

**Worked scenario and failure mode:** Two shifts count late orders differently. Agree the event boundary and rebaseline from comparable records.

## Topic 3: Analyze

Use process knowledge to identify candidate causes, then test them with data. Association alone does not demonstrate causation.

**Worked scenario and failure mode:** Defects cluster on a machine that handles harder jobs. Stratify by product and verify measurement before assigning cause.

## Topic 4: Improve

Select countermeasures for verified causes and test at bounded scale with predicted effects, quality checks and rollback conditions.

**Worked scenario and failure mode:** A layout change cuts walking but delays supply. Include replenishment and quality measures in pilot criteria.

## Topic 5: Control

Transfer gains to the process owner with measures, triggers, response actions and escalation. Confirm results after project support ends.

**Worked scenario and failure mode:** A supplier change shifts a process measure. Contain affected work and investigate with the owner before normal release.

## Topic 6: Statistics, hypothesis testing and capability

Check assumptions and sampling before applying a test. Capability compares process behavior with a defined requirement and is meaningful only when the process is stable.

**Worked scenario and failure mode:** A capability result looks strong despite a recent shift in the process. Investigate stability before relying on the summary index.

## Topic 7: Measurement systems, regression and process mapping

A measurement-system study checks whether observed differences reflect the process or the measurement method. Regression can examine relationships; process maps expose handoffs and rework.

**Worked scenario and failure mode:** Two inspectors disagree on defect classification. Standardize the method and test agreement before fitting a model to the recorded data.

## Topic 8: SPC and waste control

Use time-ordered charts to distinguish signals from common variation. Pair control with Lean observations of waiting, handoffs and rework.

**Worked scenario and failure mode:** A stable average masks recurring long waits. Plot the data over time and inspect queue stages before choosing a countermeasure.

> **About related items:** Examples add context for learning and do not claim additional issuer objectives.

## Readiness check

Choose a scenario and identify the baseline, decision owner, evidence, uncertainty, response and follow-up measure. Explain one alternative cause and how you would test it.


## Applied learning and worked example

An invoice team handles 120 invoices, with 15 requiring one or more corrections, totaling 21 individual defects across three predefined possible defect types per invoice. FTY=105/120=87.5%; DPU=21/120=0.175; DPMO=21/(120 x 3) x 1,000,000=58,333 (rounded). Do not use 15 defective invoices as the numerator for defects per opportunity. Measure the same representative invoices independently with two reviewers and compare their consistency before trying to explain errors. A Pareto chart of defect categories can prioritize investigation, but frequency is not severity or evidence of cause. For a separate stable normal dimension with limits 19/21, mean 20.2 and sigma 0.2, Cp=2/(6 x 0.2)=1.67 and Cpk=min(0.8/0.6,1.2/0.6)=1.33. Analyze compare rates by comparable case mix and sampling; Improve use a modeled relationship and bounded workflow pilot, check residuals and evaluate customer-relevant outcomes rather than guessing causality. Control name chart, interval, trigger and role. Scope note: the January 2026 Green Belt syllabus's Improve section covers regression and solution development, not the separate Black Belt factorial DOE section.

## Scenario checks and exam distinctions

Original learning questions, not real or recalled exam items.

1. An invoice group has 50 items, 5 with defects, 8 distinct defects total and 4 defined defect opportunities each. What are first-pass yield and DPMO?

    **Answer:** FTY = 45/50 = 90%. DPMO = 8/(50 x 4) x 1,000,000 = 40,000; defective-invoice rate is 10%, not DPMO.

2. Two reviewers repeatedly give different defect categories to the same invoice. Should you proceed straight to root-cause analysis?

    **Answer:** No. Clarify the operational definitions, study categorical agreement across reviewers and repeat observations, then improve the measurement system before analyzing differences.

3. A time plot shows a sudden process shift despite a good calculated capability index. Which evidence comes first?

    **Answer:** Assess process stability and determine what changed before interpreting capability. A volatile process may not be represented by its historical mean and spread.

4. A site has twice the correction rate but receives more complex invoices. What would you compare?

    **Answer:** Stratify by invoice type, verify consistent measurement and compare suitable groups; a confounded site-level difference is not sufficient to identify a cause.

5. A residual plot curves upward even though a linear regression's average error looks low. What could it imply?

    **Answer:** The linear form or included predictors may be inadequate, or assumptions may fail. Review model form and residual diagnostics before using predictions to select a process change.

6. What is the practical difference between a confidence interval for a mean response and a prediction interval for a new individual response?

    **Answer:** The former estimates uncertainty about the expected response at chosen predictor values; the latter adds individual residual variability and is generally wider under the same model assumptions.

7. A reviewer records proportion unacceptable invoices daily, with variable sample counts. What SPC chart matches that metric?

    **Answer:** A p-chart under appropriate assumptions, because the data are proportions of classified units; use each day's inspected count when interpreting limits.

8. A pilot reduces errors but raises late approvals. What must be checked before permanent rollout?

    **Answer:** Measure both quality and completion time against agreed goals, verify the pilot population is representative, decide whether the trade-off is acceptable, and document control triggers, owner and rollback criteria.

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
| DPU | Defects per unit, which may exceed one. |
| DPMO | Defects per million defined opportunities. |
| FTY | Proportion of units passing first time without rework. |
| residual | Observed response minus model prediction. |
| control limit | Process-data signal threshold, distinct from a customer specification. |

## Places to learn

This is a curated starting point, not a complete list.

| Resource | Access | Estimated time |
|---|---|---|
| [Official PeopleCert credential page](https://www.peoplecert.org/browse-certifications/Lean-Six-Sigma/IASSC-Lean-Six-Sigma-43/peoplecert-lean-six-sigma-iassc-certified-green-belt-icgb-3117) | Public summary; voucher and partner training may be paid. | 10–15 minutes to inspect, not study time. |
| [IASSC Lean Six Sigma Body of Knowledge](https://orders.iassc.org/lean-six-sigma-body-of-knowledge/) | Official publications distinguish Black, Green and Yellow Belt topic sets, including DMAIC and supporting methods. Purchase/access may be required. It is a topic reference, not a course or a substitute for current issuer terms. | About 1–2 hours to review the relevant Green Belt sections (library estimate; not course runtime). |
| [ASQ DMAIC overview](https://asq.org/quality-resources/dmaic) | Public supplementary resource, not an IASSC syllabus. | 20–40 minutes. |
| [Lean Enterprise Institute introduction](https://www.lean.org/the-lean-post/articles/getting-started-with-lean/) | Public supplementary Lean resource, not exam preparation. | 10–20 minutes. |

**VERIFY CURRENT** syllabus, assessment, languages, eligibility and renewal details directly with PeopleCert.
