from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
specs={
'lib-pc-devsecops-foundation-devsecops-foundation.md':(
'LIB-PC-DEVSECOPS-FOUNDATION',
['Cyber Threat Landscape','Responsive DevSecOps Model','DevSecOps Stakeholders','Realizing DevSecOps Outcomes','Pipelines and Continuous Compliance','DevSecOps Practices','Getting Started','Learning Using Outcomes'],
[
'Threat tactics, techniques and procedures describe patterns used in attacks. Threat modeling names assets, trust boundaries, likely abuse and countermeasures before a change is deployed; a framework list alone is not a complete threat model.',
'A responsive DevSecOps model makes security adaptive and auditable by connecting security specialists, product teams and business units. Integrated checks and observable measures can shorten feedback, but automated results still need an owner and a way to handle false positives.',
'Stakeholders include delivery, security, operations, risk and business participants. Make decision rights and information handoffs clear so people affected by a risk can contribute evidence and expertise.',
'Realizing outcomes means incorporating security into value-stream work with empowered teams, earlier feedback and ongoing cross-skilling. Explain how a chosen practice affects both risk and flow rather than assuming shift-left is automatically effective.',
'Pipeline checks can find known weaknesses and produce evidence at change boundaries. Record which artifact was checked, what the tool can miss and who can approve an exception; scanning does not prove software is vulnerability-free.',
'Security practices span people, process, technology and governance. NIST SSDF 1.1 is a high-level secure-development reference, not a complete implementation plan; map a practice to a named risk and validate the actual control.',
'Map the current value stream to find security work, waits and bottlenecks, then design a target state with owners and evidence. Include access, secrets, artifacts, encryption, monitoring and incident learning as context-specific concerns.',
'Learning programmes use feedback to improve security capability as requirements change. Choose a learning method for the audience and risk, then check whether participants can apply the practice in their workflow.'
],
'A security check blocks a change and the team calls it a false positive. Establish the finding and affected artifact, identify the risk owner, record evidence and an expiring approved exception if needed, then repair or tune the check. Do not turn silent bypasses into normal practice.',
'A strong answer identifies threat context, affected stakeholders, control evidence and decision ownership, then chooses a safe feedback loop. The public blueprint provides eight components; it does not publish hidden weights or a complete task list.'
),
'lib-pc-sre-foundation-sre-foundation.md':(
'LIB-PC-SRE-FOUNDATION',
['SRE Principles and Practices','Service Level Objectives and Error Budgets','Reducing Toil','Monitoring and Service Level Indicators','SRE Tools and Automation','Anti-Fragility and Learning from Failure','Organizational Impact of SRE','SRE, Other Frameworks, The Future'],
[
'SRE combines engineering methods, operational working practices and organizational alignment to improve service reliability. Google’s examples are useful supplementary cases, not universal policies.',
'An SLI measures service behavior for a defined event population; an SLO sets a target and time window for that indicator. An error budget expresses tolerated unreliability under that selected objective and supports a local policy decision.',
'Toil is repetitive operational work with limited enduring value. Identify its sources and cost, then compare automation with the risk and maintenance it introduces.',
'Monitoring collects signals to detect symptoms and support diagnosis. Define each SLI, its event population and exclusions; an alert should have an owner and an actionable response path.',
'SRE tools and automation can reduce repetitive work and improve repeatability. Pick automation for a stated workflow, inspect failure handling and security boundaries, and keep the result observable.',
'Learning from failure means testing a bounded hypothesis and adapting the system after an incident or experiment. Chaos work requires authorization, a small blast radius, steady-state measures and stop conditions.',
'SRE adoption changes responsibilities, incident practices and collaboration across an organization. Assess service risk, team capability and local constraints before choosing an adoption path.',
'Compare SRE with DevOps, Agile, ITSM, VSM and platform engineering by purpose and assumptions. Treat future spinoffs as neighboring concepts, not synonyms or guaranteed exam extensions.'
],
'A service is within its SLO, but most of the error budget has been consumed. Verify the SLI population and window, interpret the remaining budget, and apply the organization’s stated change policy. The metric informs a decision but does not impose a universal release rule.',
'A strong answer defines an SLI/SLO boundary, explains toil or failure learning, and names a local owner and evidence source. Google SRE examples are supplementary; the issuer’s public headings are the guide’s limited scope.'
)}
for filename,(code,topics,bodies,scenario,answer) in specs.items():
    path=root/'guides'/filename
    text=path.read_text(encoding='utf-8')
    before=text.split('## Objective map',1)[0]
    after=text.split('## Places to learn',1)[1]
    outline=['## Objective map','','| Public topic heading | Study task |','|---|---|']
    for i,(topic,body) in enumerate(zip(topics,bodies),1):
        outline.append(f'| [{topic}](#topic-{i}) | {body.split(". ",1)[0]}. |')
    outline += ['', '**Scope limit:** these are the public PeopleCert skill/blueprint headings. No undisclosed objectives or weights are inferred.','']
    for i,(topic,body) in enumerate(zip(topics,bodies),1):
        outline += [f'## Topic {i}: {topic}','','[PeopleCert public topic scope](https://www.peoplecert.org/browse-certifications/devops/DevOps-13/'+('devsecops-foundation-3778' if code=='LIB-PC-DEVSECOPS-FOUNDATION' else 'sre-foundation-3782')+') provides the heading; the explanation below is independent study guidance. '+body,'']
    outline += ['## Applied practice','','Use a fictional, non-sensitive scenario. State a baseline and assumptions, choose a bounded action, define success evidence and identify a safe review or rollback condition. Do not modify production systems as part of this exercise.','',f'> **Related item:** [Supplementary reference]('+('https://csrc.nist.gov/pubs/sp/800/218/final' if code=='LIB-PC-DEVSECOPS-FOUNDATION' else 'https://sre.google/workbook/table-of-contents/')+') adds context but does not define PeopleCert exam scope.','', '> **About related items:** A related item supplies useful context and does not expand the public objective map.','', '## Readiness check','','**Scenario:** '+scenario,'','**Answer checkpoint:** '+answer,'', '## Key terms and phrases','','| Term | Context |','|---|---|']
    common={'scope boundary':'The stated limits of the system, workflow or role being analyzed.','baseline':'A measured starting point used to compare later observations.','evidence':'An observable result or record that supports or challenges a claim.','assumption':'A condition accepted for analysis that may still need validation.','trade-off':'A choice that improves one concern while accepting a cost or risk elsewhere.','feedback loop':'A path that returns results to people able to act on them.','failure mode':'A condition that causes a component, test or decision to behave incorrectly.','measurement':'A defined observation with units, population and time context.','review cadence':'A planned interval or trigger for checking a decision or outcome.','rollback':'A controlled way to reverse or contain a change when criteria are not met.','risk':'An uncertain event or condition with possible effect on an objective.','stakeholder':'A person or group that makes, performs or is affected by a decision.','workflow':'Ordered work and handoffs that move an input toward an outcome.','service':'A capability delivered to a user or dependent system with expected behavior.','decision':'A choice made against stated goals, constraints and available evidence.','validation':'A check that an assumption, implementation or result meets stated criteria.','data quality':'How well data is fit for its purpose, including completeness and correctness.','operational context':'The environment, workload, dependencies and responsibilities surrounding work.','uncertainty':'A limit on what is known about a claim, condition or future result.','version':'A named edition or release whose behavior or scope may differ.','outcome':'An observed effect relevant to a stated goal.','constraint':'A limit on available choices such as time, access, risk or capacity.','signal':'An observation that may indicate a condition and needs context.','control':'A measure intended to reduce risk or show a requirement is met.','exception':'An approved deviation with an owner and review conditions.','ownership':'Accountability for decisions, operation and follow-up.','reliability':'The degree to which a service behaves as required in a stated context.','security':'Protection of systems and information against stated threats and misuse.','automation':'A repeatable software action under defined conditions and controls.','governance':'Responsibilities and processes used to direct and oversee decisions.','continuous improvement':'Repeated use of evidence to test and refine how work is done.'}
    for topic,body in zip(topics,bodies): common[topic]=body.split('. ',1)[0]+'.'
    for term,definition in common.items(): outline.append('| '+term+' | '+definition+' |')
    new=before+'\n'.join(outline)+'\n\n## Places to learn'+after
    path.write_text(new,encoding='utf-8')
