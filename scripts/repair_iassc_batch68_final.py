"""Rebuild Batch 68 guide bodies from public PeopleCert topic summaries."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]

GUIDES = {
    "PC-IASSC-LEAN-EXPERT": ("IASSC Lean Expert", [
        ("Enterprise Lean strategy", "Translate a few strategic priorities into outcomes, owners, measures and review cycles. Check that local targets do not shift cost or delay elsewhere.", "A fulfillment target rises while inventory doubles. Compare end-to-end lead time and working capital before funding more local output."),
        ("Advanced process architecture", "Map value and information flow, then locate constraints and changeover losses. Kanban, SMED, Heijunka and flow design need demand and capacity evidence.", "A faster press increases work waiting for inspection. Test changeover and inspection capacity together across the value stream."),
        ("KPI and OEE performance measurement", "OEE combines availability, performance and quality. Define each component and loss code consistently, then use the result to select a focused improvement.", "OEE falls on one shift. Check product mix, downtime coding and reject definitions before attributing it to operator performance."),
        ("Change leadership and stakeholder management", "Sustainable adoption requires affected people to understand the purpose, have a feedback route and know who can decide exceptions.", "A standard is rejected on night shift. Observe the work there, validate constraints with staff and adjust the rollout."),
        ("DMAIC, risk analysis and root cause", "DMAIC moves from a bounded problem and baseline to tested causes, countermeasures and control. Risk analysis prioritizes uncertainty that could undermine outcomes.", "A team proposes automation before measuring errors. Define the defect and baseline, then assess data and safety risks."),
        ("JIT, pull, TPM and visual controls", "Pull and JIT replenish from consumption; TPM and visual controls expose abnormalities. Set replenishment and response ownership explicitly.", "Kanban bins empty during supplier shutdown. Recalculate signals using lead-time variation and document exception ownership."),
        ("Coaching and capability building", "Coaching develops practitioners who can observe, test countermeasures and learn rather than making an expert the permanent decision bottleneck.", "A team escalates every small deviation. Coach it to state evidence and a stop condition while retaining escalation for safety."),
    ]),
    "PC-IASSC-LEAN-LEADER": ("IASSC Lean Leader", [
        ("Lean strategy deployment", "Translate goals into outcome measures, process owners and regular reviews. Check that local targets reinforce system purpose.", "A unit saves money by postponing maintenance. Pair savings with reliability and risk evidence before accepting the result."),
        ("Improvement-team leadership and statistical wording gap", "A leader gives the team a clear problem, roles and evidence plan. PeopleCert places hypothesis testing, regression and experimental design under this heading; intended classification is unclear.", "Two teams report different defect rates. Align definitions and sampling first; select an appropriate statistical comparison only after checking data assumptions."),
        ("Advanced process analysis", "Value stream mapping traces work and information; bottleneck analysis identifies the system constraint; SMED separates setup tasks that can move outside downtime.", "A setup reduction moves the queue to packaging. Compare capacity and setup tasks across all steps before scaling."),
        ("Performance governance and KPIs", "Governance makes measures, owners, thresholds and response authority explicit. Combine leading indicators with lagging outcome measures.", "A KPI is green while complaints rise. Check whether it represents the customer outcome and whether segment failures are hidden."),
        ("Pull, JIT, Kanban and workload leveling", "Kanban and JIT coordinate replenishment with demand; workload leveling smooths variation only where capacity permits.", "A leveled schedule misses urgent orders. Define an exception path and review assumptions about mix and lead time."),
        ("Stakeholder alignment and change", "Identify who is affected, who decides and which constraints are mandatory. Separate legal or safety requirements from preferences.", "A site cannot follow a shared process because of a compliance rule. Verify it with the control owner and document a compliant variation."),
    ]),
    "PC-IASSC-LEAN-PRACTITIONER": ("IASSC Lean Practitioner", [
        ("Identify process waste and inefficiency", "Observe work from the customer perspective. Waiting, handoffs, defects and excess movement are candidates for investigation, not proof that a step is unnecessary.", "A form is entered twice. Trace the downstream control served by the second entry before removing it."),
        ("5S and visual management", "5S makes needed items easy to locate and inspect; visual management shows expected conditions and abnormalities. Assign upkeep and response.", "A shared cart is often missing tools. Set locations, assign replenishment and track missing-tool events."),
        ("Process flow and bottlenecks", "Measure queue time separately from work time, compare demand and capacity, and look for the constraint. Relieving one bottleneck may move it.", "Intake clears faster but old cases accumulate. Measure aging by stage before adding intake capacity."),
        ("Root cause analysis and PDCA", "Root-cause analysis organizes hypotheses for testing. PDCA makes a prediction, runs a bounded change and uses results to adapt or scale.", "A reminder seems to reduce missed appointments. Compare similar periods and check cancellations before assigning cause."),
        ("SMART goals, KPIs and monitoring", "Define each KPI’s population, numerator, denominator and time window. Pair speed with quality or customer outcomes to expose trade-offs.", "Throughput rises while backlog grows. Check incoming volume, completion criteria and aging work before declaring success."),
    ]),
    "PC-IASSC-ICBB": ("IASSC Certified Black Belt (ICBB)", [
        ("Strategic DMAIC leadership", "Define customer impact, scope and baseline before selecting tools. Phase reviews should test whether evidence is sufficient to proceed.", "A charter promises fewer defects but does not define a defect. Agree the operational definition and baseline before analysis."),
        ("Hypothesis tests, regression and experimental design", "Select methods based on variable type, sampling and assumptions. Tests assess evidence under a model; regression examines relationships; experiments can test controlled factors.", "Staffing correlates with delays, but peak demand raises both. Include demand as a factor and validate on another period."),
        ("Process mapping, FMEA and capability", "A map exposes steps and handoffs; FMEA prioritizes potential failure modes; capability compares stable process behavior with requirements.", "A high-severity failure has a low occurrence score based on scant data. Mark uncertainty and gather evidence rather than trusting a precise-looking rank."),
        ("SPC, control charts and control plans", "Choose a control chart that fits the data and sampling plan. A signal prompts investigation; reacting to common variation can make a process less stable.", "A manager adjusts output after each small weekly movement. Establish signal rules and a response owner before changing the process."),
        ("Lean integration and waste reduction", "Use Lean tools to address verified causes. Mistake-proofing prevents or detects a defined error; Kanban coordinates replenishment. Check effects across variants.", "A fixture blocks one error but slows another product. Pilot across the mix and measure quality, ergonomics and flow."),
        ("Change and stakeholder leadership", "Involve affected roles in designing countermeasures, clarify decision rights and check adoption alongside process outcomes.", "A control plan is ignored after project close. Assign an operational owner and rehearse the response before handoff."),
    ]),
    "PC-IASSC-ICGB": ("IASSC Certified Green Belt (ICGB)", [
        ("Define", "State the customer-relevant problem, scope, sponsor, process owner and constraints. Do not make a proposed solution the problem statement.", "The request says “install a scanner.” Establish the customer-impacting error and baseline before approving a solution."),
        ("Measure", "Create consistent operational definitions and collection rules, then check the measurement system and baseline.", "Two shifts count late orders differently. Agree the event boundary and rebaseline from comparable records."),
        ("Analyze", "Use process knowledge to identify candidate causes, then test them with data. Association alone does not demonstrate causation.", "Defects cluster on a machine that handles harder jobs. Stratify by product and verify measurement before assigning cause."),
        ("Improve", "Select countermeasures for verified causes and test at bounded scale with predicted effects, quality checks and rollback conditions.", "A layout change cuts walking but delays supply. Include replenishment and quality measures in pilot criteria."),
        ("Control", "Transfer gains to the process owner with measures, triggers, response actions and escalation. Confirm results after project support ends.", "A supplier change shifts a process measure. Contain affected work and investigate with the owner before normal release."),
        ("Statistics, hypothesis testing and capability", "Check assumptions and sampling before applying a test. Capability compares process behavior with a defined requirement and is meaningful only when the process is stable.", "A capability result looks strong despite a recent shift in the process. Investigate stability before relying on the summary index."),
        ("Measurement systems, regression and process mapping", "A measurement-system study checks whether observed differences reflect the process or the measurement method. Regression can examine relationships; process maps expose handoffs and rework.", "Two inspectors disagree on defect classification. Standardize the method and test agreement before fitting a model to the recorded data."),
        ("SPC and waste control", "Use time-ordered charts to distinguish signals from common variation. Pair control with Lean observations of waiting, handoffs and rework.", "A stable average masks recurring long waits. Plot the data over time and inspect queue stages before choosing a countermeasure."),
    ]),
    "PC-IASSC-ICYB": ("IASSC Certified Yellow Belt (ICYB)", [
        ("Basics of Six Sigma", "Six Sigma uses evidence to understand and reduce process variation. Start with customer impact and a consistent measure before selecting tools.", "Average wait is low but a few cases take days. Inspect the distribution and process path instead of relying on the mean."),
        ("Lean Enterprise", "Lean considers value and flow across the organization, not just one work cell. Trace handoffs and avoid shifting delay to another team.", "One team clears its queue by sending incomplete work downstream. Measure rework and total lead time across the handoff."),
        ("Define", "State the problem, customer impact and process boundary. A proposed tool is not itself a problem statement.", "“Buy a new form system” is requested. Find the error or delay affecting the customer before choosing a solution."),
        ("Measure", "Collect comparable observations using clear definitions, units and time windows. Ask whether the measurement method is consistent.", "Shifts count late orders differently. Agree the event boundary before comparing their results."),
        ("Control", "Support an operational response plan that names a measure, trigger, owner and escalation route.", "A chart shows an unusual shift. Notify the process owner and follow the agreed containment steps."),
        ("Current page: all DMAIC phases", "The current product summary describes participation across all DMAIC phases. The linked v1.0 June 2021 syllabus instead lists Define, Measure and Control as main-topic phases; exact current scope remains unresolved.", "A learner is asked to support an Improve activity. Follow the project lead’s approved task and evidence plan rather than infer independent change authority."),
        ("SIPOC, fishbone and process mapping", "SIPOC frames suppliers, inputs, process, outputs and customers; maps detail steps; a fishbone organizes hypotheses that still need testing.", "The team blames training for errors. Map handoffs and inspect examples before choosing a cause."),
        ("Basic statistics and measurement", "Check units, sample size, source and time window. Averages can hide spread, subgroups and trends important to customers.", "Monthly average is flat while one segment worsens. Split by segment and inspect the distribution."),
        ("5S, Kanban, mistake-proofing and quality response", "These controls support reliability when the expected state and response to an abnormality are clear. The issuer syllabus is dated 2021 and may not be the current version.", "A material signal is ignored because no one owns replenishment. Assign ownership and escalation before relying on the board."),
    ]),
}

for code, (title, topics) in GUIDES.items():
    exam = next(x for x in json.loads((ROOT / "config/exams.json").read_text(encoding="utf-8"))["exams"] if x["code"] == code)
    path = ROOT / exam["guide_path"]
    old = path.read_text(encoding="utf-8")
    front = old.split("---", 2)[1]
    url = re.search(r"(?m)^official_blueprint: (.+)$", front).group(1)
    assess_match = re.search(r"(?m)^\*\*Public assessment summary[^*]*:\*\* (.+)$", old)
    assessment = assess_match.group(1) if assess_match else "See current PeopleCert page; VERIFY CURRENT."
    limit = "The public topic list is incomplete and is not a complete weighted blueprint. Verify current scope and candidate terms directly with PeopleCert."
    if code == "PC-IASSC-ICYB":
        limit += " The linked syllabus is version 1.0, June 2021 and labels Define, Measure and Control as main-topic phases; the current page describes participation across all DMAIC. Underlying Body of Knowledge material is in accredited courseware, and latest-version status is unresolved."
    if code == "PC-IASSC-ICGB":
        limit += " The linked detailed issuer syllabus is version 1.0, June 2021; whether it is the latest version is unresolved."
    if code == "PC-IASSC-ICBB":
        limit += " No current detailed Black Belt syllabus was captured. The Green Belt PDF is not used as this credential’s blueprint."
    if code == "PC-IASSC-LEAN-LEADER":
        limit += " The issuer groups hypothesis testing, regression and experimental design under improvement-team leadership; the intended classification is unclear."
    out = f"---{front}---\n\n# {title} Study Guide\n\n> **Independent AI-assisted resource — HUMAN REVIEW PENDING.** PeopleCert is authoritative.\n\n**Public assessment summary (VERIFY CURRENT):** {assessment}\n\n**Scope limitation:** {limit}\n\n## Public topic map\n\n| Issuer topic | Study focus |\n|---|---|\n"
    for i, (topic, teaching, scenario) in enumerate(topics, 1):
        out += f"| [Topic {i}](#topic-{i}) | {topic} |\n"
    for i, (topic, teaching, scenario) in enumerate(topics, 1):
        out += f"\n## Topic {i}: {topic}\n\n{teaching}\n\n**Worked scenario and failure mode:** {scenario}\n\n**Practice:** State what evidence you would collect, one assumption to test, and what result would change your action.\n"
    out += "\n> **About related items:** Examples add context for learning and do not claim additional issuer objectives.\n\n## Readiness check\n\nChoose a scenario and identify the baseline, decision owner, evidence, uncertainty, response and follow-up measure. Explain one alternative cause and how you would test it.\n\n## Key terms and phrases\n\n| Term | Meaning |\n|---|---|\n"
    glossary = [
        ("baseline", "Reference measure used for comparison."),
        ("countermeasure", "Tested action intended to address a supported cause."),
        ("process owner", "Person accountable for process performance and response."),
        ("variation", "Differences among observed process results."),
        ("control plan", "Measure, trigger, owner and response used to sustain results."),
        ("OEE", "Availability, performance and quality factors combined to describe equipment effectiveness."),
        ("SMED", "Approach to reducing equipment setup time."),
        ("DMAIC", "Define, Measure, Analyze, Improve and Control improvement cycle."),
        ("FMEA", "Structured review and prioritization of potential failure modes and effects."),
        ("Kanban", "Visual signal used to authorize replenishment or work."),
        ("PDCA", "Plan, Do, Check, Act improvement cycle."),
        ("SIPOC", "Suppliers, inputs, process, outputs and customers framing tool."),
        ("regression", "Method for examining relationships between variables."),
        ("capability", "Comparison of stable process behavior with defined requirements."),
        ("control chart", "Time-ordered measure with rules for identifying unusual signals."),
    ]
    for term, meaning in glossary:
        out += f"| {term} | {meaning} |\n"
    out += f"\n## Places to learn\n\nThis is a curated starting point, not a complete list.\n\n| Resource | Access | Estimated time |\n|---|---|---|\n| [Official PeopleCert credential page]({url}) | Public summary; voucher and partner training may be paid. | 10–15 minutes to inspect, not study time. |\n| [ASQ DMAIC overview](https://asq.org/quality-resources/dmaic) | Public supplementary resource, not an IASSC syllabus. | 20–40 minutes. |\n| [Lean Enterprise Institute introduction](https://www.lean.org/the-lean-post/articles/getting-started-with-lean/) | Public supplementary Lean resource, not exam preparation. | 10–20 minutes. |\n\n**VERIFY CURRENT** syllabus, assessment, languages, eligibility and renewal details directly with PeopleCert.\n"
    path.write_text(out, encoding="utf-8")

print("Rebuilt six Batch 68 IASSC guides with topic-specific instruction and scenarios.")
