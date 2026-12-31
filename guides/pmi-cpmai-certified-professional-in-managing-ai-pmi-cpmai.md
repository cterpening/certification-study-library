---
exam_code: PMI-CPMAI
vendor_id: pmi
official_blueprint: https://www.pmi.org/certifications/ai-project-management-cpmai
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-24
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-24
---

# Certified Professional in Managing AI (PMI-CPMAI) Study Guide

> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** PMI is authoritative.

**Route:** PMI’s current page says no experience is required and includes its 21-hour exam-prep course in the credential bundle. Verify current bundle and route before purchase.

**Assessment:** PMI’s current page lists 120 questions and 160 minutes, and identifies Arabic, Brazilian Portuguese, Simplified and Traditional Chinese, English, French, German, Japanese, Korean and Latin American Spanish. The ECO itself is labeled the 2025 PMI-CPMAI Examination Content Outline. Do not confuse this credential with the retired CPMAI v7 exam/product; verify current appointment terms.

**Objective map:** Current public PMI domains and weights are recorded below. PMI’s current Exam Content Outline controls detailed tasks and exact requirements; this guide does not claim full task-by-task coverage.

**Source and version:** The domain labels and weights follow the [2025 PMI-CPMAI Examination Content Outline](https://www.pmi.org/-/media/pmi/documents/public/pdf/certifications/pmicpmai-exam-content-outline2025-updated.pdf?rev=a88ceeb705ca45e4abb89b26c3a3cb1d). This current PMI credential is distinct from the older retired CPMAI v7 exam.

## Objective map

| Published domain | Weight | Study focus |
|---|---:|---|
| [Business understanding](#topic-1) | 20% | Frame AI business questions, value, feasibility, scope, stakeholders and project justification. |
| [Data understanding](#topic-2) | 15% | Assess data sources, quality, access, representativeness and readiness for the intended use. |
| [Data preparation](#topic-3) | 13% | Prepare, transform and govern data for model development while protecting privacy and integrity. |
| [Model development](#topic-4) | 13% | Select and develop suitable ML approaches and evaluate models against business and technical requirements. |
| [Model evaluation](#topic-5) | 18% | Evaluate model performance, limitations, risks and alignment with business outcomes. |
| [Operationalization](#topic-6) | 21% | Plan deployment, monitoring, integration, governance and lifecycle improvement. |

## Topic 1: Business understanding — 20%

Start from a decision or outcome that needs improvement. Compare AI with simpler alternatives and state assumptions behind expected return.

**Worked scenario and failure mode:** A team proposes a chatbot. Identify the service outcome, baseline, data and human fallback before funding a proof of concept.

**Practice:** Define the business question, baseline, simpler alternatives and proof-of-concept criteria.

## Topic 2: Data understanding — 15%

Data must fit the problem and deployment context. Check provenance, missingness, bias, rights and whether labels represent the outcome.

**Worked scenario and failure mode:** A model dataset excludes weekend users. Test subgroup performance and revise collection before treating results as general.

**Practice:** Check data provenance, missingness and subgroup representation before accepting feasibility.

## Topic 3: Data preparation — 13%

Preparation decisions affect leakage, bias and reproducibility. Keep transformations traceable and separate training, validation and test data appropriately.

**Worked scenario and failure mode:** Duplicate customer records appear across splits. Deduplicate and rebuild the split before evaluating performance.

**Practice:** Explain how to prevent leakage and preserve training/evaluation separation.

## Topic 4: Model development — 13%

Choose model complexity based on risk, data and required performance. Distinguish prediction as a task from inference as applying a trained model and document trade-offs.

**Worked scenario and failure mode:** A complex model improves a benchmark slightly but is hard to explain in a high-impact decision. Compare simpler models and escalation controls.

**Practice:** Choose a model approach and state the prediction task and inference-stage distinction relevant to the case.

## Topic 5: Model evaluation — 18%

Use task-appropriate metrics and representative holdout data. Review technical performance alongside cost, fairness, safety and user effects.

**Worked scenario and failure mode:** Accuracy is high because one class dominates. Compare precision/recall and subgroup outcomes before approval.

**Practice:** Select metrics and subgroup checks appropriate to business and safety context.

## Topic 6: Operationalization — 21%

A model can degrade as inputs and context change. Define ownership, monitoring, rollback, incident response and retraining criteria before launch.

**Worked scenario and failure mode:** Input distribution shifts after a policy change. Detect drift, route uncertain cases to humans and validate a replacement before deployment.

**Practice:** Name deployment owner, drift trigger, human fallback and rollback condition.

> **About related items:** Examples are original and do not add undisclosed objectives.

### Worked decision: launch with data and risk controls

A support team proposes an AI classifier to route customer cases. Define service outcome and baseline, confirm permitted data use and representative coverage, and agree a human fallback for low-confidence or high-impact cases. On holdout data compare class-specific precision/recall and subgroup results, not accuracy alone. After launch monitor input and outcome drift, incidents and overrides; define rollback and retraining authority in advance.

**Check:** What evidence would stop deployment even if aggregate accuracy exceeds target?

## Applied learning and worked examples

### Business and data readiness before selecting a model
Start with the decision to improve, present process, agreed value, constraints and simpler alternatives. A fictional support classifier should route requests accurately, not merely create compelling demos. Define baseline handling effort, acceptable errors, privacy/security, latency, cost, human override and approval. Review data access rights, collection conditions, provenance, missing values, label agreement, representation of affected cohorts and deployment drift. Separate training, validation and held-out data; split by relevant customer/time/entity to avoid duplicated information crossing boundaries. Fit transformations using training data, maintain lineage and protect restricted information.

### Model development and evaluation
Compare deterministic rules with a learned model and choose complexity proportionate to the problem and risk. Training learns parameters; inference applies a trained model to inputs. Prediction is a task/output, not a separate stage from inference. For a synthetic evaluation, 100 true urgent cases are among 1,000. The model predicts urgent on 90: 80 correct, 10 false alarms and 20 missed urgent cases. Precision 80/90≈88.9%; recall 80/100=80%; accuracy is (80+890)/1000=97%. Accuracy conceals missed high-impact cases. Review error costs, subgroup performance, representative held-out tests, human escalation, robustness and operational constraints. Choose thresholds around actual outcome and risk, not benchmark prestige.

### Worked value and operationalization
A pilot handles 1,000 requests; baseline 8 minutes per request, new workflow 6 minutes including human review. Modeled reduction 2,000 minutes or 33.3 staff-hours, not automatically cash. At assumed $40/h labor value, illustrative released capacity worth $1,333; if the incremental costs for that period are $500, modeled net benefit $833 if capacity is actually used at that value. State assumptions, costs, volume, quality and uncertainty. Set production owner, model/feature/data versions, monitoring, service/quality indicators, drift and incident triggers, rollback and approval. Monitor actual outcomes; retrain/release only after validated evidence. Agentic actions require scoped tools, explicit authorization and controlled human review. No live system or real financial decision used.

## Readiness check

Choose a scenario and explain the domain, evidence, assumption, decision and follow-up measure. State one alternative explanation and how you would test it.

## Scenario checks and exam distinctions

Original scenarios, not actual exam questions. Calculations and situations are fictional.

### Knowledge checks

1. What should be defined before selecting an AI model?
2. How can duplicate entities across data splits mislead?
3. 80 true positives and 10 false positives: precision?
4. 100 actual urgent cases, 80 caught: recall?
5. Why can 97% accuracy be misleading?
6. 1,000 requests save two minutes each: time released?
7. What distinguishes training, inference and prediction?
8. What should a deployment plan include beyond model performance?

### Answer checkpoints

1. Business outcome, baseline, alternatives, constraints, data feasibility, success criteria and accountable owner.
2. Leakage makes held-out metrics overly optimistic; group/time-split and deduplicate appropriately.
3. 80/90≈88.9%.
4. 80%: 20 missed.
5. Class imbalance hides missed high-impact urgent cases; use appropriate error and cohort measures.
6. 2,000 minutes or about 33.3 hours under the assumptions.
7. Training learns parameters; inference applies the trained model; prediction is one kind of output/task.
8. Version, integration, owner, monitoring, drift/incident triggers, controls, fallback, approval and recovery.

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [Business question](#topic-1) | Decision or outcome the proposed AI work is intended to improve. |
| [Baseline](#topic-1) | Current measured result used to compare an intervention. |
| [Value hypothesis](#topic-1) | Testable expectation that AI work will improve an outcome. |
| [Feasibility](#topic-1) | Whether data, people, technology and constraints support the use case. |
| [AI use case](#topic-1) | Bounded application of AI connected to a business need and user context. |
| [Alternative solution](#topic-1) | Non-AI or simpler option compared with an AI proposal. |
| [Data quality](#topic-2) | Fitness of data for its intended purpose and operating context. |
| [Missingness](#topic-2) | Absence of expected values that may distort analysis or model behavior. |
| [Representativeness](#topic-2) | How well data reflects populations and conditions of intended use. |
| [Bias](#topic-2) | Systematic difference that can skew data, model outcomes or decisions. |
| [Label](#topic-2) | Recorded target or outcome used to train or evaluate a model. |
| [Data rights](#topic-2) | Permissions and constraints on collection, access, use and retention. |
| [Training set](#topic-3) | Data used to fit model parameters. |
| [Validation set](#topic-3) | Data used to compare model choices during development. |
| [Feature engineering](#topic-3) | Transforming input data into representations used by a model. |
| [Model complexity](#topic-4) | Capacity to represent patterns, with consequences for fit and explanation. |
| [Prediction](#topic-4) | Estimate of an unknown or future outcome from input data. |
| [Inference](#topic-4) | Using a trained model to produce an output for new input. |
| [Accuracy](#topic-5) | Share of correct predictions, which can mislead on imbalanced classes. |
| [Precision](#topic-5) | Share of predicted positives that are actually positive. |
| [Recall](#topic-5) | Share of actual positives correctly identified by the model. |
| [Subgroup evaluation](#topic-5) | Performance review across relevant populations, not only in aggregate. |
| [Operationalization](#topic-6) | Integrating a model into a supported process with ownership and controls. |
| [Deployment](#topic-6) | Making a validated model available in an operating environment. |
| [Human fallback](#topic-6) | Route to a qualified person when automation is uncertain or unsuitable. |
| [Input drift](#topic-6) | Change in input distribution that may affect model behavior. |
| [Concept drift](#topic-6) | Change in the relationship between inputs and outcomes over time. |
| [Rollback](#topic-6) | Controlled return to a prior or manual process if a model is unsafe or ineffective. |
| [Retraining trigger](#topic-6) | Evidence threshold used to consider updating a deployed model. |
| [Data provenance](#topic-2) | Origin and history of data used in an AI system. |
| [Data leakage](#topic-3) | Information crossing a boundary that contaminates evaluation. |
| [Drift](#topic-6) | Change that can degrade model performance after deployment. |
| [Holdout set](#topic-5) | Data reserved for evaluating model performance. |
| [Model monitoring](#topic-6) | Observation of performance and risk after deployment. |

| [Data split](#topic-3) | Separation of data used for model fitting, model selection and final evaluation. |

## Places to learn

This is a curated starting point, not a complete list. This credential and its course are distinct from the retired CPMAI v7 exam route.

| Resource | Access | Estimated time |
|---|---|---|
| [PMI-CPMAI Exam Prep Course and 2025 ECO](https://www.pmi.org/certifications/ai-project-management-cpmai) | PMI’s paid self-paced 21-hour course; PMI says course completion is required to sit for the exam. The course uses six methodology phases, case studies and scenario exercises. Bundle/access terms can change. | 21 hours, PMI-stated. |
| [PMI-CPMAI Practice Exam](https://www.pmi.org/shop/tb/p-/elearning/pmi-certified-professional-in-managing-ai-pmi-cpmai-practice-exam/el201) | Separate paid PMI self-paced resource; PMI lists three hours, explanations and ECO alignment. Complements but does not replace the prep course. | 3 hours, PMI-stated. |

No exact O’Reilly, Pluralsight or Sander van Vugt PMI-CPMAI course was found. Generic AI project courses do not establish coverage of PMI’s methodology.

**VERIFY CURRENT** course requirement, bundle, exam scheduling window and access terms directly with PMI.
