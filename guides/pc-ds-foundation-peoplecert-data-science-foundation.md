---
exam_code: PC-DS-FOUNDATION
vendor_id: peoplecert
official_blueprint: https://www.peoplecert.org/browse-certifications/Data-Science/PeopleCert-Data-Science-53/peoplecert-data-science-foundation-3566
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# PeopleCert Data Science Foundation Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** This internal library key is not an issuer exam code.

**Scope limit:** Data science basics; R and Python fundamentals; data management; statistics and probability; machine learning and AI; visualization; governance, ethics, privacy and protection.

**Route:** No formal prerequisite in issuer summary.

**Assessment:** 40 MCQ, 60 minutes, closed book, 70%, English (verify current page).

This is a limited guide based on the public issuer summary. It does not claim a complete weighted syllabus. Confirm current terms and obtain the official learner materials before relying on exact exam coverage.

> **About related items:** Examples and technical context below are independently written to teach the public summary. They do not add undisclosed issuer objectives.

## Objective map

| Issuer summary area | Guide focus |
|---|---|
| [Frame a data-science question](#topic-1) | A useful analysis begins with a decision and a measurable question, not a preferred algorithm. Define the population, unit of analysis, time window, outcome and constraints. Ask whether the available data can represent the question and whether the decision is descriptive, predictive or prescriptive. |
| [Data, programming and management](#topic-2) | R and Python are tools for inspecting, transforming and analyzing data; neither choice guarantees a valid result. Track source, schema, missingness, units, joins and transformations. A reproducible workflow records inputs and steps so a second analyst can understand how the dataset was created. |
| [Statistics, probability and machine learning](#topic-3) | Statistics helps summarize variation and reason from samples; probability describes uncertainty under stated assumptions. Supervised learning uses examples with target labels, while unsupervised learning looks for structure without a target. Reinforcement learning studies actions and feedback in an environment. These categories answer different questions. |
| [Visualization, AI and responsible data use](#topic-4) | A visualization should make comparison and uncertainty legible without hiding the denominator or relevant population. AI/ML output needs context, monitoring and human responsibility appropriate to the decision. Governance includes privacy, access, retention, quality, ethics and protection; it is part of the lifecycle, not an afterthought. |

## Topic 1: Frame a data-science question

A useful analysis begins with a decision and a measurable question, not a preferred algorithm. Define the population, unit of analysis, time window, outcome and constraints. Ask whether the available data can represent the question and whether the decision is descriptive, predictive or prescriptive.

**Worked example and failure mode:** A retailer asks which customers will leave next month. Clarify what “leave” means, the prediction date, eligible customers and how the prediction changes an intervention. If labels arrive after the decision date, the model may leak future information.

Practice: rewrite a vague request as a measurable question and name two data limitations.

## Topic 2: Data, programming and management

R and Python are tools for inspecting, transforming and analyzing data; neither choice guarantees a valid result. Track source, schema, missingness, units, joins and transformations. A reproducible workflow records inputs and steps so a second analyst can understand how the dataset was created.

**Worked example and failure mode:** When monthly sales are joined to customer records, verify key uniqueness and date grain first. A many-to-many join can duplicate revenue while producing plausible-looking totals. Compare row counts and an independently computed control total before modeling.

Practice: describe a data lineage from source to analysis and include one integrity check.

## Topic 3: Statistics, probability and machine learning

Statistics helps summarize variation and reason from samples; probability describes uncertainty under stated assumptions. Supervised learning uses examples with target labels, while unsupervised learning looks for structure without a target. Reinforcement learning studies actions and feedback in an environment. These categories answer different questions.

**Worked example and failure mode:** A small experiment shows a higher conversion rate after a change. Report sample sizes and uncertainty, check whether groups were comparable and avoid claiming causation from a simple before/after chart. A classifier’s accuracy can hide poor performance on a rare but important class.

Practice: match one question to a method family and state what evidence would invalidate the result.

## Topic 4: Visualization, AI and responsible data use

A visualization should make comparison and uncertainty legible without hiding the denominator or relevant population. AI/ML output needs context, monitoring and human responsibility appropriate to the decision. Governance includes privacy, access, retention, quality, ethics and protection; it is part of the lifecycle, not an afterthought.

**Worked example and failure mode:** A risk score is displayed to staff. Explain what the score means, which data are used, who can see it, how errors can be challenged and when it is reviewed. A polished chart or model score does not establish fairness or fitness.

Practice: annotate a proposed chart with population, time period, denominator and uncertainty.

## Worked lifecycle: predict late deliveries

A fictional distributor wants to predict which orders will arrive late so it can notify customers. Define “late” against the promised date and set the prediction time before delivery. Exclude fields only known after that point; otherwise, target leakage makes offline results unrealistically strong.

Inspect order-level grain, missing promised dates, duplicate identifiers and seasonal coverage. Split training and evaluation data by time so future orders do not leak into past examples. Compare a simple baseline with a supervised classifier, then review precision/recall in light of the cost of missed delays versus unnecessary notifications.

A high overall accuracy can hide poor detection during peak season. Show the denominator, class balance, uncertainty and segment behavior. Use a visualization that includes time period and sample size. Restrict access to personal data, document retention and allow a human to correct an erroneous notification.

**Scope boundary:** This is an original teaching example spanning data, statistics, supervised learning, visualization and governance named in the public summary. It does not assert an issuer-required algorithm or metric.

## Readiness check

**Scenario:** Use the worked example above. Which evidence supports the recommendation, what important limitation remains, and who owns the next decision?

**Answer checkpoint:** Separate observation from assumption; name the relevant scope boundary, compare the likely trade-off, identify the authorized owner, and state a review or fallback condition.


## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [issuer summary](#topic-1) | Published description from the credential owner, which may be shorter than its full syllabus. |
| [edition boundary](#topic-1) | Version-specific limit that prevents transferring claims from another edition. |
| [evidence](#topic-1) | Information used to support a decision, with source and limits stated. |
| [assumption](#topic-1) | A condition accepted for analysis that still needs confirmation. |
| [trade-off](#topic-1) | A choice balancing competing goals or constraints. |
| [review condition](#topic-1) | A stated signal or date that triggers reassessment. |
| [stakeholder](#topic-1) | Person or group that makes or is affected by a decision. |
| [decision owner](#topic-1) | Person authorized to make or approve the relevant choice. |
| [scope](#topic-1) | What a decision or guide covers, with exclusions made visible. |
| [risk](#topic-1) | Uncertainty that could affect an objective. |
| [outcome](#topic-2) | Observed effect relevant to a stated goal. |
| [baseline](#topic-2) | Measured starting point used for comparison. |
| [feedback](#topic-2) | Information from an action or result that may change the next decision. |
| [governance](#topic-2) | Responsibilities and decisions used to direct and oversee work. |
| [tailoring](#topic-2) | Adapting an approach to context while preserving its purpose. |
| [dependency](#topic-2) | Relationship that can affect timing, value or risk. |
| [acceptance](#topic-2) | Condition used to decide whether work or a result is acceptable. |
| [quality](#topic-2) | Degree to which an outcome meets defined needs. |
| [uncertainty](#topic-2) | What remains unknown or variable in the current evidence. |
| [measure](#topic-3) | Defined observation used to answer a question. |
| [denominator](#topic-3) | Bottom part of a ratio that specifies what is counted. |
| [population](#topic-3) | People, items or events to which a conclusion is intended to apply. |
| [data lineage](#topic-3) | Record of where data came from and how it changed. |
| [privacy](#topic-3) | Handling information in a way that respects purpose and access boundaries. |
| [authorization](#topic-3) | Permission or right to perform an action or use information. |
| [escalation](#topic-3) | Passing work or a decision to an authorized person or team. |
| [service owner](#topic-3) | Person or team accountable for a service outcome. |
| [operational constraint](#topic-3) | Condition that limits a feasible choice. |
| [scenario](#topic-4) | Fictional or observed situation used to reason through a decision. |
| [verification](#topic-4) | Checking a claim or result against relevant evidence. |
| [failure mode](#topic-4) | Way an approach can produce an unsafe or misleading result. |
| [monitoring](#topic-4) | Repeated observation used to detect change or trigger action. |
| [communication](#topic-4) | Exchange of information suited to its audience and decision. |
| [capacity](#topic-4) | Available ability to handle demand over a time period. |
| [forecast](#topic-4) | Expectation based on data and stated assumptions. |
| [recovery](#topic-4) | Ability to restore a service or data to an agreed state. |
| [responsibility](#topic-4) | Accountability for actions and their consequences. |

## Places to learn

This is a curated starting point, not a complete list.

| Resource | Access | Estimated time |
|---|---|---|
| [Official PeopleCert credential page](https://www.peoplecert.org/browse-certifications/Data-Science/PeopleCert-Data-Science-53/peoplecert-data-science-foundation-3566) | Public current identity and scope summary. | About 10–15 minutes to review the page; estimate is based on page length, not study time. |
| Current official learner guide or authorized training route | Paid or access controlled; use for full syllabus and edition terminology. | About 10–15 minutes to inspect package details, based on the public product page, not course runtime. |

No third-party course or lab was validated for this limited guide.

**VERIFY CURRENT** title, edition, prerequisites, assessment format, training route, languages and regional availability directly with PeopleCert.
