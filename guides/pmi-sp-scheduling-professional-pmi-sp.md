---
exam_code: PMI-SP
vendor_id: pmi
official_blueprint: https://www.pmi.org/certifications/scheduling-sp
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# Scheduling Professional (PMI-SP) Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** PMI is authoritative.

**Route:** PMI lists three routes: secondary degree plus 40 months scheduling experience in five years and 40 education hours; four-year degree plus 24 months and 30 hours; or GAC degree plus 12 months and 30 hours. Verify exact current criteria with PMI.

**Assessment:** 170 multiple-choice questions, 210 minutes; current page indicates 20 pretest and 150 scored items. English currently listed; VERIFY CURRENT.

**Objective map:** Current public PMI domains and weights are recorded below. PMI’s current Exam Content Outline controls detailed tasks and exact requirements; this guide does not claim full task-by-task coverage.

**Source and version:** PMI’s current [PMI-SP page](https://www.pmi.org/certifications/scheduling-sp) links the [official PMI-SP Examination Content Outline](https://www.pmi.org/-/media/pmi/documents/public/pdf/certifications/scheduling-professional-exam-outline.pdf). The linked document is copyright-dated 2012; its five domains and weights match PMI’s current page. The outline’s continued currency is not independently dated by PMI, so this guide limits its map to those matching public domains and weights.

## Objective map

| Published domain | Weight | Study focus |
|---|---:|---|
| [Schedule Strategy](#topic-1) | 14% | Select schedule approach, governance, tools, metrics and controls for context. |
| [Schedule Planning and Development](#topic-2) | 31% | Define activities, logic, resources, durations, calendars and a schedule baseline. |
| [Schedule Monitoring and Controlling](#topic-3) | 35% | Update actuals, analyze variance and forecasts, assess changes and recommend corrective action. |
| [Schedule Closeout](#topic-4) | 6% | Close schedule records and capture performance evidence and lessons. |
| [Stakeholder Communications Management](#topic-5) | 14% | Communicate schedule information, decisions, risks and forecasts to stakeholders. |

## Topic 1: Schedule Strategy — 14%

A schedule strategy states how work will be modeled, updated, analyzed and governed. Choose detail that supports decisions without creating false certainty.

**Worked scenario and failure mode:** A short project gets a highly detailed network no one maintains. Right-size the model and define update ownership.

**Practice:** State schedule assumptions, update cadence, governance and the decision supported by the model.

## Topic 2: Schedule Planning and Development — 31%

Build a network from deliverables and dependencies, validate calendars and assumptions, then calculate and review the forecast before approval.

**Worked scenario and failure mode:** A milestone has no predecessor or owner. Trace required work and interfaces before using the date as a commitment.

**Practice:** Trace a milestone to predecessor logic, calendar assumptions and acceptance evidence.

## Topic 3: Schedule Monitoring and Controlling — 35%

Compare progress with a valid baseline and current forecast. Explain critical-path movement and uncertainty instead of hiding variance through unapproved edits.

**Worked scenario and failure mode:** A supplier delay moves the critical path. Reforecast, compare recovery options and route baseline change through governance.

**Practice:** Reforecast after a critical-path delay without silently changing the baseline.

## Topic 4: Schedule Closeout — 6%

Closeout reconciles planned and actual dates, documents unresolved commitments and retains a usable record for organizational learning.

**Worked scenario and failure mode:** A project closes with open vendor work. Assign ownership and dates for residual commitments before archiving the schedule.

**Practice:** List residual commitments and who owns the schedule record at closeout.

## Topic 5: Stakeholder Communications Management — 14%

A useful schedule communication gives the audience status, forecast, uncertainty, decision needed and next review point.

**Worked scenario and failure mode:** Executives receive a green milestone despite a narrow float. Explain the exposure and ask for the needed decision explicitly.

**Practice:** Communicate forecast, float exposure and the decision needed to the right audience.

> **About related items:** Examples are original and do not add undisclosed objectives.

### Worked case: forecast and control a schedule

A critical-path baseline is 40 workdays. After 20 elapsed days, remaining critical-path work is forecast at 25 days, making the current estimate 45 days, five later than baseline. Validate progress and remaining-duration assumptions with owners; inspect near-critical paths, calendars, constraints and approved changes. Recovery that adds resources can increase cost or handoff risk. Report forecast, variance, cause, decision and next review date together.

**Check:** What evidence could show this variance is a status-data problem rather than a genuine delay?

## Applied learning and worked examples

### Develop a schedule from logic and constraints
Start from approved scope and decompose work into activities, dependencies, roles, calendars and durations. An activity consumes time; milestone marks an event with zero duration. A finish-to-start relationship requires predecessor completion before successor starts subject to lag/calendars; start-to-start and finish-to-finish can model other real logic. Avoid assigning dates to hide missing dependencies. Critical path is the longest modeled dependency path defining earliest completion under assumptions; near-critical paths can become critical. Resource leveling addresses availability constraints and may extend the forecast. Keep the approved baseline separate from updated current/forecast dates.

### Worked forward/backward example
Fictional network: A = 3 days, then B = 5 days and C = 2 days in parallel; D = 4 days requires both B and C; E = 1 day after D. With day-zero start, no lags or resource constraints, paths A-B-D-E = 13 days and A-C-D-E = 10 days. Earliest A 0–3; B 3–8; C 3–5; D 8–12; E 12–13. Latest C finish 8, start 6, giving total float 3 days; free float also 3 days because D's earliest start is 8. A/B/D/E have zero float. If B takes 2 extra days, model completion becomes day 15; an approved deadline remains unchanged unless formally revised. If a resource constraint appears, recompute rather than assume original critical path.

### Monitor, compress and close
Use a status date to record actual starts/finishes and remaining duration; forecast from valid current logic. Fast tracking overlaps work and introduces coordination/rework risk; crashing adds resources/cost where useful, not all work can be shortened. For illustrative earned value PV $50,000, EV $40,000, AC $45,000: SV=-$10,000 in budget units, SPI=0.80, CV=-$5,000, CPI≈0.889. SPI is not exactly 20% calendar delay. Examine critical/near-critical paths, resource/calendar constraints and uncertainty; communicate forecast, baseline variance, assumptions and corrective options. Close with accepted final schedule, actual durations, changes and lessons. No production schedule or contract decision used.

## Readiness check

Choose a scenario and explain the domain, evidence, assumption, decision and follow-up measure. State one alternative explanation and how you would test it.

## Scenario checks and exam distinctions

Original scenarios, not actual exam items. Calculations are illustrative.

### Knowledge checks

1. A3, B5/C2 parallel, D4 after both, E1. Critical path and duration?
2. What are earliest start/finish of C?
3. What is C's total/free float?
4. B takes 2 more days; new forecast and baseline?
5. PV 50k, EV 40k, AC 45k: SV and SPI?
6. CV and CPI in same example?
7. How do crashing and fast tracking differ?
8. What should a schedule closeout capture?

### Answer checkpoints

1. A-B-D-E, 13 days with stated assumptions.
2. Day 3–5. D cannot start until day 8.
3. 3 days each in this simplified network; latest C start 6, D earliest start 8.
4. Forecast 15 days; approved baseline remains unless changed through governance.
5. SV=-$10,000, SPI=0.8; SV is budget units, not calendar days.
6. CV=-$5,000, CPI=40/45≈0.889.
7. Crashing adds suitable resources/cost; fast tracking overlaps work, potentially increasing rework risk.
8. Final accepted records, actual durations and changes, performance evidence and lessons.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Schedule strategy](#topic-1) | Approach, assumptions, roles and controls used to manage a schedule. |
| [Schedule management plan](#topic-1) | Methods for creating, updating, analyzing and controlling the schedule. |
| [Work breakdown structure (WBS)](#topic-2) | Decomposition of scope into manageable deliverables or work packages. |
| [Activity](#topic-2) | Schedulable unit of work with duration and relationships. |
| [Milestone](#topic-2) | Zero-duration marker for an important event or decision point. |
| [Predecessor](#topic-2) | Activity or event that logically comes before another item. |
| [Successor](#topic-2) | Activity or event whose timing depends on an earlier item. |
| [Schedule network](#topic-2) | Representation of activities and their logical relationships. |
| [Critical path](#topic-2) | Longest-duration path through logic that determines earliest finish. |
| [Near-critical path](#topic-2) | Path with little float that may become critical after small changes. |
| [Total float](#topic-2) | Time an activity can move without delaying the defined project finish. |
| [Free float](#topic-2) | Time an activity can move without delaying its immediate successor. |
| [Schedule baseline](#topic-2) | Approved schedule model used as a comparison reference. |
| [Status date](#topic-3) | Cutoff for recording actual progress and calculating an update. |
| [Actual start](#topic-3) | Recorded date when an activity actually began. |
| [Remaining duration](#topic-3) | Current estimate of work time still needed to complete an activity. |
| [Estimate at completion](#topic-3) | Forecast finish based on progress and remaining work. |
| [Schedule variance](#topic-3) | Difference between planned and observed or forecast performance. |
| [Schedule performance index (SPI)](#topic-3) | Earned value divided by planned value; context and data quality matter. |
| [Resource leveling](#topic-2) | Adjusting schedule dates to address resource availability constraints. |
| [Schedule compression](#topic-3) | Seeking shorter duration through changed resources or overlapping work. |
| [Crashing](#topic-3) | Adding resources or cost to shorten duration, subject to risk. |
| [Fast tracking](#topic-3) | Overlapping sequential work, which increases coordination risk. |
| [Schedule risk analysis](#topic-3) | Assessment of uncertainty in dates, durations and completion forecasts. |
| [Calendar assumption](#topic-2) | Working-time rule that affects activity dates and available duration. |
| [Constraint](#topic-3) | Date, resource, contract or logic limit on scheduling options. |
| [Change control](#topic-3) | Governed review of proposed changes to an approved baseline. |
| [Forecast](#topic-3) | Estimate of future dates based on status, remaining work and assumptions. |
| [Schedule closeout](#topic-4) | Finalization, performance assessment and archival of schedule records. |
| [Schedule logic](#topic-2) | Precedence relationships that describe work sequence. |
| [Float](#topic-2) | Time an activity can move without affecting a defined date. |
| [Baseline](#topic-2) | Approved schedule used for comparison. |

| [Update cadence](#topic-1) | Agreed frequency for recording progress and issuing a schedule forecast. |
| [Recovery option](#topic-3) | Proposed action to reduce a forecast delay, evaluated for cost and risk. |
| [Critical-path movement](#topic-3) | Change in the path driving the forecast finish after progress or logic changes. |

## Places to learn

This is a curated starting point, not a complete list. Course access and outline currency need direct confirmation.

| Resource | Access | Estimated time |
|---|---|---|
| [PMI-SP Exam Preparation, Florida Atlantic University](https://www.fau.edu/business/programs/executive-education/project-management/pmi-sp-schedule-professional-exam-prep/) | Paid online self-paced course with a three-month completion window; FAU lists current-ECO references, assignments, practice exams and instructor support. | 30 hours/PDUs, provider-stated. |
| [PMI Practice Standard for Scheduling, Third Edition](https://www.pmi.org/standards/scheduling-third-edition) | Official supplemental reference; the 2019 third edition is useful for scheduling methods but is PMBOK 6-era and does not replace the ECO. | About 30–45 minutes to inspect the public summary/contents (library estimate). |
| [PMI-SP credential page and linked ECO](https://www.pmi.org/certifications/scheduling-sp) | Official current domains and exam information; linked outline appears dated 2012, so its revision currency is unclear. | About 15 minutes to inspect page and linked outline. |

No exact Pluralsight PMI-SP path or Sander van Vugt match was found. Avoid older five-day provider courses explicitly based on PMBOK 6 unless the provider confirms current ECO alignment.

**VERIFY CURRENT** ECO, course availability, enrollment dates, assessment and regional terms directly with PMI and FAU.
