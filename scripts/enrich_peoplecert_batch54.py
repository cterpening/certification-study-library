from pathlib import Path
import re

root=Path(__file__).resolve().parents[1]
detail={
'LIB-PC-AIOPS-FOUNDATION-V11':[
'AIOps combines operational data and analytic methods to support monitoring and response decisions. Start with an operational problem and a human decision, then test whether data and analysis improve that decision.',
'An organizational AIOps design needs data ownership, service context, operator workflow and escalation responsibility. A model without those connections can produce alerts that nobody can safely act on.',
'Operational data can be high-volume and heterogeneous, but scale does not guarantee useful evidence. Check timestamps, missing events, identity joins, retention, access and representativeness before analysis.',
'A machine-learning workflow separates examples, features, training, evaluation and inference. Compare a learned approach with a simple baseline and examine false positives, false negatives and drift before trusting results.',
'Define each operations metric with its unit, population, interval and decision use. A change in alert volume can come from a new detector or instrumentation change rather than a change in service health.',
'Choose a use case with a bounded workflow, such as grouping duplicate alerts for human triage. Define who confirms the recommendation and what outcome would count as useful before automating action.',
'Impact evaluation needs a baseline, an outcome measure and a review period. Consider workload changes and alternative explanations; observed association alone does not establish that AIOps caused an improvement. NIST AI RMF is supplementary governance context, not an AIOps implementation standard.',
'Roll out data and model changes in stages, log recommendations, collect operator feedback and define rollback triggers. Keep consequential remediation behind explicit authorization until evidence supports a safer level of automation.'
],
'LIB-PC-CONTINUOUS-TESTING-FOUNDATION':[
'Continuous testing organizes timely evidence about change risk across delivery. It does not require every test to run at every stage; choose checks by expected risk, feedback value and execution cost.',
'A test engineering culture treats failures as shared information. Keep ownership for diagnosis clear, make failures actionable and distinguish a product defect from a flaky test or unstable environment.',
'Choose frameworks and tools for the layer and behavior being checked, the team skills available and the cost of maintenance. A tool name alone does not establish coverage or test quality.',
'Use a portfolio of checks: unit or component tests can give focused feedback, while service, interface, security and performance checks answer different questions. State the limits of each check and why it belongs in the strategy.',
'Test analysis should connect intent, inputs, environment, result and defect context. Track flaky behavior separately so unreliable tests do not hide real regressions or waste investigation time.',
'Automate deterministic and repeatable checks where the saved feedback time exceeds maintenance cost. Isolate data and dependencies, report useful failure context and review changes to the tests themselves.',
'A test plan names risks, scope, environments, data, dependencies, responsibilities and exit conditions. Revisit it when architecture or delivery assumptions change rather than treating the initial plan as permanent.'
],
'LIB-PC-DEVOPS-FOUNDATION':[
'The Three Ways are lenses for improving flow: understand the whole system, shorten feedback cycles and create continual learning. Trace work through queues and handoffs to see where local optimization harms overall delivery.',
'Organization design affects how quickly teams can coordinate and learn. Make decision rights and service ownership visible; no single team structure is correct for every dependency and workload.',
'Lean, Agile, ITSM, SRE and VSM overlap with DevOps in some concerns but serve different purposes. Compare their goals and operating assumptions before combining practices.',
'CALMS groups cultural, automation, lean, measurement and sharing concerns. Treat them as connected prompts: automating a slow handoff can merely move a bottleneck if the flow is not examined.',
'Translate principles into a small experiment with an observable outcome. DORA delivery measures can help discuss delivery performance, but they do not rank individual productivity or explain causality on their own.'
],
'LIB-PC-DEVOPS-LEADER':[
'Transformational leadership connects purpose, participation and change. Explain the desired outcome, listen for constraints and adjust the approach when evidence or affected teams challenge the plan.',
'Becoming a DevOps organization is a change in how work, responsibility and feedback operate. Define a target capability and a practical transition step rather than assuming a reorganization alone creates DevOps.',
'Energy and momentum come from credible progress and learning. Pick a bounded experiment, make its result visible and decide what to continue, adapt or stop at a review point.',
'Measure to improve means using operational and delivery signals to find system constraints and evaluate a change. Avoid turning a proxy into a target that encourages gaming or individual ranking.',
'Measure to learn combines data with questions, context and follow-up. A metric shows what was observed under a definition; it does not by itself identify the cause or the correct intervention.',
'Socialize a vision by making the purpose, audience impact and next steps clear. Invite feedback and record where stakeholders disagree so the change plan can respond to evidence.',
'Organization models are comparison tools. Evaluate interactions, dependencies, cognitive load and ownership in the current context; a named model is not a guarantee of a desired outcome.',
'Unlearning means noticing a habit that creates delay, fear or blame and testing a safer alternative with the people affected. Review the consequences rather than assuming intention equals impact.'
],
'LIB-PC-DEVSECOPS-FOUNDATION':[
'DevSecOps brings security work into delivery and operations while keeping risk decisions and escalation explicit. Integration does not mean that every responsibility belongs to one team.',
'Governance translates obligations into accountable controls and evidence. Risk statements should name an asset, threat or uncertainty, impact and owner; audit evidence must be traceable to the control it supports.',
'Map developers, security, operations, risk and audit to the decisions they make and the information they need. Clear ownership prevents an automated check from becoming an unowned pass/fail signal.',
'Start with one workflow and a known risk. Record the current control and evidence, choose a small improvement, and agree who can approve an exception and when it expires.',
'NIST SSDF 1.1 provides high-level secure development practices, not a complete pipeline recipe. Map a practice to a project risk and verify how the chosen control is implemented in the actual toolchain.',
'Continuous compliance links change, control execution and retained evidence. A scan result alone does not prove absence of vulnerabilities or compliance; false negatives, scope and exception handling still matter.'
],
'LIB-PC-DEVSECOPS-PRACTITIONER-V11':[
'The syllabus assigns basics 10 percent. Use the section to connect DevSecOps concepts to a delivery lifecycle, security responsibility and the organization of feedback.',
'Metrics carry 12.5 percent. Define numerator, denominator, time window and the decision a security or delivery measure informs; avoid optimizing a proxy while risk moves elsewhere.',
'Architecture and planning carry 12.5 percent. Trace trust boundaries, dependencies, data flows and ownership from the planned change through operation, then identify assumptions requiring validation.',
'Infrastructure carries 12.5 percent. Review an infrastructure change for access scope, repeatability, drift and evidence of intended state; the suitable control depends on the platform and threat model.',
'Pipeline carries 12.5 percent. Follow a code change through build, artifact, approval and deployment. At each boundary ask which control runs, what evidence persists and who can handle an exception.',
'Observing outcomes carries 15 percent. Review post-change reliability and security signals together with coverage gaps, privacy constraints and the owner of any response.',
'Practical Third-Way applications carry 15 percent. Use shared feedback and learning to improve security flow while preserving safe controls; do not normalize bypasses as a substitute for fixing slow checks.',
'Future topics carry 10 percent. Separate current supported practice from emerging or speculative ideas, and state the evidence needed before a concept can guide production decisions. NIST SSDF is a high-level reference, not the complete syllabus.'
],
'LIB-PC-OBSERVABILITY-FOUNDATION-V11':[
'Observability asks what a system output can reveal about internal behavior and where evidence is missing. Instrumentation is useful only when signals can answer a real diagnostic question.',
'Telemetry includes emitted measurements and records used to understand a system. Choose attributes and collection scope carefully: high-cardinality fields, sensitive values and excessive volume have operational costs.',
'Resilience concerns how a service behaves and recovers when components or dependencies fail. Use stated recovery goals and observed dependency behavior instead of relying on a general claim of robustness.',
'Metrics summarize measurements, logs record events and traces connect work across request paths. They complement one another but have different aggregation, context and sampling limitations.',
'OpenTelemetry provides vendor-neutral APIs, SDKs and collector components for telemetry. Its documentation includes multiple signals and profiles; the PeopleCert blueprint’s simplified metrics/logs/traces framing is course scope, not a universal taxonomy.',
'Full-stack investigation follows symptoms across application and infrastructure boundaries. Preserve trace or correlation context where available, and test which layers are actually instrumented.',
'Network and container observability depend on platform permissions, collection methods and workload design. Confirm the available signals and overhead in the target environment rather than assuming a feature is universal.',
'AI-curated grouping or summaries should be treated as hypotheses. Retain links to underlying evidence, measure missed and noisy results, and require human review for consequential actions.',
'Time, topology, traces and telemetry (4Ts) is the blueprint’s organizing phrase. Use it to connect when an issue occurred, which components relate and what signals exist; do not present it as an industry-standard set of pillars.'
],
'LIB-PC-SRE-FOUNDATION':[
'Site Reliability Engineering applies engineering methods to service operations and reliability trade-offs. Google’s books are useful examples, but their particular policies are not universal defaults.',
'An SLI is a defined measurement of service behavior; an SLO is a target for that measurement over a stated window. Name the event population, good-event definition, exclusions and window.',
'An error budget is the amount of unreliability allowed by a selected SLO and time window. A team’s release or incident policy is an organizational decision, not an automatic universal rule.',
'Toil is repetitive operational work that provides limited enduring value. Measure its source and cost before automating, then check whether the automation is reliable and maintainable.',
'Monitoring should reveal meaningful symptoms and help responders choose an action. Alerts need clear ownership and a response path; dashboards without actionable interpretation do not prevent incidents.',
'Chaos engineering tests a failure hypothesis through controlled experiments. Bound the blast radius, define steady-state measures and stop conditions, and use an authorized environment.',
'Incident response coordinates roles, mitigation, communication and evidence during service impact. Practice handoffs and decision authority so responders can act without waiting for ambiguous ownership.',
'A postmortem records impact, timeline, contributing conditions and follow-up actions. It should support learning without reducing a complex event to one person or one simplistic cause.',
'SRE adoption depends on service risk, team capability and local operating constraints. Begin with a measurable practice and review its effect before broad rollout; do not copy Google targets as defaults.'
],
'LIB-PC-SRE-PRACTITIONER':[
'Distributed systems can fail partially: a dependency may be slow, unavailable or inconsistent while other components continue. Trace end-to-end behavior and identify retry, timeout and capacity assumptions.',
'Connect SLI event definitions to SLO targets and an error-budget policy. Make windows, denominators and decisions explicit; otherwise two teams may interpret the same service result differently.',
'Secure and resilient design considers trust boundaries, dependency failures, recovery paths and access controls together. Validate the design against current system evidence and a threat model.',
'Observability-driven development uses telemetry and test feedback to inform design and operation. Control sensitive data and overhead, and ensure an emitted signal has an owner and diagnostic purpose.',
'A platform can provide reusable interfaces and paved paths, while service teams retain responsibility for their service outcomes. Map platform boundaries to the value stream and team interactions.',
'Generative AI automation can produce incorrect or unsafe recommendations. Limit permissions, evaluate outputs, keep source context and require human approval for consequential incident actions.',
'AIOps and DataOps depend on data lineage, quality and ownership. Monitor drift and downstream effects; data integration does not make a model reliable by itself.',
'Proactive incident signals are prompts for investigation, not guarantees of prediction. Define what the signal means, how it is verified and who escalates when it appears.'
],
'LIB-PC-VSM-FOUNDATION-V2':[
'Assess the current state by mapping a work item from demand to customer outcome. Mark queues, wait, rework and handoffs, then check the map with people who perform the work.',
'Lean, DORA and SPACE frame different aspects of flow and work. Keep each metric’s purpose and population explicit; DORA delivery measures do not validate every SPACE or VSM claim.',
'A value stream follows value delivery; chains and networks describe connected streams and dependencies. Choose a boundary that answers the improvement question instead of drawing every system at once.',
'Team topologies and role descriptions help reason about ownership and interaction. Compare possible arrangements against dependencies and feedback needs; a model does not guarantee better flow.',
'Flow mapping captures work states, handoffs, queues and elapsed time. Flow engineering then explores possible changes; validate both the current map and proposed mechanism with the people doing the work.',
'Joining toolchain data requires stable identifiers, clear semantics, lineage and access rules. Missing events or mismatched identities can bias a flow measure and misrepresent where work waits.',
'Inspect empirically by comparing observations with a baseline and a stated hypothesis. Note sampling gaps and alternative explanations before attributing a change to an intervention.',
'Capability matrices and simulations can structure discussion and explore assumptions. Treat outputs as decision aids, not precise predictions of a real organization’s future.'
]}

common={
'scope boundary':'The stated limits of the system, workflow or role being analyzed.',
'baseline':'A measured starting point used to compare later observations.',
'evidence':'An observable result or record that supports or challenges a claim.',
'assumption':'A condition treated as true for analysis that still may need validation.',
'trade-off':'A choice that improves one concern while accepting a cost or risk elsewhere.',
'feedback loop':'A path that returns results to the people or process able to act on them.',
'failure mode':'A condition that causes a component, test or decision to behave incorrectly.',
'measurement':'A defined observation with units, population and time context.',
'review cadence':'The planned interval or trigger for checking a decision or outcome.',
'rollback':'A controlled way to reverse or contain a change when criteria are not met.',
'risk':'An uncertain event or condition with a possible effect on an objective.',
'stakeholder':'A person or group that makes, performs or is affected by a decision.',
'workflow':'The ordered work and handoffs that move an input toward an outcome.',
'service':'A capability delivered to a user or dependent system with an expected behavior.',
'decision':'A choice made against stated goals, constraints and available evidence.',
'validation':'A check that an assumption, implementation or result meets stated criteria.',
'data quality':'How well data is fit for its purpose, including completeness and correctness.',
'operational context':'The environment, workload, dependencies and responsibilities surrounding work.',
'uncertainty':'A limit on what is known about a claim, condition or future result.',
'version':'A named edition or release whose behavior or scope may differ from others.',
'outcome':'An observed effect relevant to a stated goal.',
'constraint':'A limit on available choices, such as time, access, risk or capacity.',
'signal':'An observation that may indicate a condition and needs contextual interpretation.',
'control':'A measure intended to reduce risk or provide evidence that a requirement is met.',
'exception':'An approved deviation from a normal rule, with owner and review conditions.',
'ownership':'Accountability for decisions, operation and follow-up.',
'reliability':'The degree to which a service behaves as required over a stated context.',
'security':'Protection of systems and information against stated threats and misuse.',
'automation':'A repeatable action performed by software under defined conditions and controls.',
'governance':'The responsibilities and processes used to direct and oversee decisions.',
'continuous improvement':'Repeatedly using evidence to test and refine how work is performed.'}

for code, sections in detail.items():
    path=next(root.glob('guides/'+code.lower()+'-*.md'))
    text=path.read_text(encoding='utf-8')
    for i,body in enumerate(sections,1):
        pattern=r'(## Topic '+str(i)+r':[^\n]*\n\n).*?(?=\n## (?:Topic |Applied practice))'
        text,n=re.subn(pattern,lambda m:m.group(1)+body+'\n',text,count=1,flags=re.S)
        if n!=1: raise SystemExit(f'Could not replace topic {i} in {path}')
    for term,definition in common.items():
        text=text.replace('| '+term+' | Use the linked topic section to explain the term in this credential context; check implementation details against current authoritative sources. |','| '+term+' | '+definition+' |')
    for i,body in enumerate(sections,1):
        heading=text.split('## Topic '+str(i)+': ',1)[1].splitlines()[0]
        term=heading
        explanation=body.split('. ',1)[0].rstrip('.')+'.'
        text=text.replace('| '+term+' | Use the linked topic section to explain the term in this credential context; check implementation details against current authoritative sources. |','| '+term+' | '+explanation+' |')
        old='| ['+term+'](#topic-'+str(i)+') | Explain the concept, apply it to a bounded scenario, and identify evidence and limitations. |'
        text=text.replace(old,'| ['+term+'](#topic-'+str(i)+') | '+explanation+' |')
    marker='## Key terms and phrases'
    qa={
    'LIB-PC-AIOPS-FOUNDATION-V11':('A triage team has many duplicate alerts, but rare high-impact incidents are sometimes missed. How would you assess an AIOps grouping proposal before enabling remediation?','Define current duplicate volume and missed-incident baseline, test recommendations on representative historical or synthetic data, inspect false negatives and operator corrections, and keep remediation behind human approval until the measured risk is acceptable.'),
    'LIB-PC-CONTINUOUS-TESTING-FOUNDATION':('A pipeline is slow and includes flaky UI tests. How would you redesign feedback without losing coverage of important risks?','Classify the risk each test covers, stabilize or quarantine unreliable tests with clear ownership, put fast deterministic checks near change, and retain slower integration or UI evidence where it adds distinct value. Compare feedback delay and escaped defects.'),
    'LIB-PC-DEVOPS-FOUNDATION':('Deployment automation increased, but changes still wait in an approval queue. Which DevOps lenses would you use to investigate?','Map end-to-end flow and queue time, ask what risk the approval controls, shorten feedback and learn from a bounded change. Automation alone may have moved the bottleneck; discuss the evidence and avoid optimizing an isolated team.'),
    'LIB-PC-DEVOPS-LEADER':('A transformation dashboard shows faster delivery while frontline teams report more rework. What should a leader do next?','Treat both signals as evidence, check definitions and affected groups, identify rework sources, and run a small change with a review point. Do not declare success from one proxy or use the measures to rank individuals.'),
    'LIB-PC-DEVSECOPS-FOUNDATION':('A pipeline security check blocks a release and the team calls it a false positive. What should happen before an exception?','Confirm the finding and scope, identify the risk owner, record evidence and compensating control, require authorized approval with expiry, and route the false-positive rule for correction. Do not normalize silent bypasses.'),
    'LIB-PC-DEVSECOPS-PRACTITIONER-V11':('A dependency finding appears late in a release pipeline. Trace the decision across architecture, infrastructure, pipeline and outcome observation.','Identify affected artifact and exposure, map owners and evidence at each boundary, use risk-based containment and a recorded exception if needed, and verify the deployed outcome. The public v1.1 syllabus weights outcomes at 15%; it does not specify a universal tool or response.'),
    'LIB-PC-OBSERVABILITY-FOUNDATION-V11':('After a deployment, latency rises for one request path. Which signals could help connect the symptom to a component?','Use a latency metric to establish scope and time, a trace to follow the request path, and logs for contextual events. Check sampling, timestamps and instrumentation gaps before inferring a cause; signals complement rather than replace one another.'),
    'LIB-PC-SRE-FOUNDATION':('A service is within its SLO but has consumed most of its error budget. What should the team consider?','Verify the SLI population, SLO window and budget calculation, then apply the organization policy to risk and planned change. The budget quantifies the selected objective; it does not impose one universal release rule.'),
    'LIB-PC-SRE-PRACTITIONER':('A dependency timeout coincides with an AI-generated remediation suggestion. How should an SRE practitioner proceed?','Check the trace and dependency signals, validate the suggested action against service and security constraints, and keep authorization with an accountable responder. Record the hypothesis and outcome; do not assume generated advice is reliable.'),
    'LIB-PC-VSM-FOUNDATION-V2':('A value stream map shows little hands-on work but a long idea-to-customer lead time. What is a useful next step?','Validate the states and wait intervals with people doing the work, inspect handoffs and missing data, and test one bottleneck hypothesis against a baseline. A simulation can structure assumptions but does not predict the exact result.')}
    question,answer=qa[code]
    readiness='''## Readiness check

**Scenario:** '''+question+'''

Write down the system boundary, assumptions, owner, evidence needed and a safe next action. Then compare with this original reasoning checkpoint.

**Answer checkpoint:** '''+answer+''' The public outline does not establish hidden objective details or weighting beyond explicitly printed syllabus percentages. Do not infer them.

'''
    text=re.sub(r'## Readiness check\n\n.*?(?=## Key terms and phrases)', '', text, count=1, flags=re.S)
    text=text.replace(marker,readiness+marker)
    text=text.replace('**About 1–2 hours** to review with the outline.','**About 20–40 minutes** to review page and outline.')
    text=text.replace('**About 30–60 minutes** to read and annotate.','**About 20–40 minutes** to read and annotate.')
    path.write_text(text,encoding='utf-8')
