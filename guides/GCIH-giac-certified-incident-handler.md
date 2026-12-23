---
exam_code: GCIH
vendor_id: giac
official_blueprint: https://www.giac.org/certifications/certified-incident-handler-gcih
content_basis: public-sources-only
generation_method: AI-assisted synthesis
authority: unofficial
review_status: review-required
last_verified: 2026-12-23
upcoming_change_status: none-announced
upcoming_change_checked: 2026-12-23
---

# GCIH GIAC Certified Incident Handler Study Guide

> **Independent AI-assisted resource — review required.** The [official GIAC credential page](https://www.giac.org/certifications/certified-incident-handler-gcih) defines the public objective headings. Checked 2026-12-23. This limited guide does not claim to replace the current candidate-account exam version or a complete technical course. Examples are original and synthetic.

> **About related items:** Technical references and examples explain supporting concepts. They do not add objectives to GIAC's published map.

GIAC currently displays this as a Practitioner credential with Register now and Renew. Public page details can differ from an activated attempt; verify the version and requirements in the candidate portal. The issuer states that course associations are preparation recommendations, not exam eligibility rules.

## Objective map

The current public page lists **15 unweighted headings**. The official headings and order are retained below; issuer descriptions and weights are not inferred.

| Public objective | Study focus |
|---|---|
| [Attacking Passwords](#attacking-passwords) | Teach password attacks from the verifier’s defensive perspective: online guessing is constrained by rate limits, while offline recovery risk depends strongly on how verification secrets are stored. |
| [Detecting Evasive and Post-Exploitation Techniques](#detecting-evasive-and-post-exploitation-techniques) | Map behavioral hypotheses to likely telemetry and gaps, then separate “not observed” from “did not occur.” ATT&CK supports consistent behavior labels, but technique presence in a knowledge base does not prove attribution or local occurrence. |
| [Detecting Exploitation and Covert Communications Tools](#detecting-exploitation-and-covert-communications-tools) | Teach analysts to correlate host, process, network and authentication records, assess time coverage, and retain alternative explanations. |
| [Endpoint Attack and Pivoting](#endpoint-attack-and-pivoting) | Model endpoints as evidence sources and trust boundaries: isolate what a host log, identity record and network record can each support. |
| [Exploiting Insecure Web Application References](#exploiting-insecure-web-application-references) | Teach the defensive root issue as direct object access without a server-side authorization decision for the requested object. |
| [Incident Response and Cyber Investigation](#incident-response-and-cyber-investigation) | Use NIST SP 800-61 Rev. 3 as a current response-management baseline, distinguish its guidance from older SP 800-86 forensic process material, and record evidence provenance and uncertainty. |
| [Integrating LLMs with Offensive Operations](#integrating-llms-with-offensive-operations) | Apply AI risk framing to user input, retrieved data, generated output and tool/action paths; model safeguards and provider behavior vary and need validation. |
| [Malware and AI Assisted Investigations](#malware-and-ai-assisted-investigations) | Teach a safe triage record: provenance, hash, observed metadata, source, time and tool/version; do not execute unknown files as a learning exercise. |
| [Network and Log Investigations](#network-and-log-investigations) | Build a timeline from normalized timestamps and clearly identify source, timezone, collection method and missing intervals. |
| [Scanning and Mapping](#scanning-and-mapping) | Discuss asset/service discovery as authorized inventory work and interpret findings according to vantage point and coverage. |
| [Securing Credentials and Data in the Cloud](#securing-credentials-and-data-in-the-cloud) | Separate identity compromise, authorization failure and data exposure; check which provider event classes are logged and what controls restrict access. |
| [SMB Security](#smb-security) | Teach SMB from a protocol/service defense perspective: inventory required shares and endpoints, constrain network reachability, and review signing/encryption capabilities by Windows release. |
| [Understanding Passwords](#understanding-passwords) | Distinguish stored password verifiers, rate-limited online authentication and offline hash exposure. |
| [Web Application API Attacks](#web-application-api-attacks) | Teach API abuse as a gap between a request and the authorization/validation applied by the server; OWASP API Security Top 10 2023 offers named risk categories. |
| [Web Application Injection Attacks](#web-application-injection-attacks) | Explain the boundary between untrusted data and an interpreter; OWASP recommends safe APIs and parameterized interfaces where available, plus validation and context-specific output handling. |

## Public exam information

The credential page displays 106 questions, 4 hours, 69% for versions released on or after 2025-05-10; CyberLive listed. It also currently shows Register now and Renew. GIAC directs candidates to their account for attempt-specific versions, objective sets, format and passing point. This public snapshot is dated 2026-12-23.

## Study model and scope boundary

Use the objective heading as the scope boundary. Product behavior and tool interfaces change; verify current first-party documentation and preserve the version, environment and evidence behind each conclusion.

## Attacking Passwords {#attacking-passwords}

**Study focus.** Teach password attacks from the verifier’s defensive perspective: online guessing is constrained by rate limits, while offline recovery risk depends strongly on how verification secrets are stored. Use NIST SP 800-63B Rev. 4 for current verifier controls and distinguish online from offline evidence; do not provide cracking commands or real hash exercises.

**Practice.** Review a fictional authentication policy and synthetic verifier metadata; do not test or collect real credentials.

## Detecting Evasive and Post-Exploitation Techniques {#detecting-evasive-and-post-exploitation-techniques}

**Study focus.** Map behavioral hypotheses to likely telemetry and gaps, then separate “not observed” from “did not occur.” ATT&CK supports consistent behavior labels, but technique presence in a knowledge base does not prove attribution or local occurrence.

**Practice.** Build a timeline from synthetic records, separate observation from inference and propose reversible containment for review.

## Detecting Exploitation and Covert Communications Tools {#detecting-exploitation-and-covert-communications-tools}

**Study focus.** Teach analysts to correlate host, process, network and authentication records, assess time coverage, and retain alternative explanations. A tool name or network connection alone is insufficient to establish malicious intent.

**Practice.** Build a timeline from synthetic records, separate observation from inference and propose reversible containment for review.

## Endpoint Attack and Pivoting {#endpoint-attack-and-pivoting}

**Study focus.** Model endpoints as evidence sources and trust boundaries: isolate what a host log, identity record and network record can each support. ATT&CK’s lateral-movement vocabulary can help organize hypotheses but should not substitute for locally collected evidence.

**Practice.** Build a timeline from synthetic records, separate observation from inference and propose reversible containment for review.

## Exploiting Insecure Web Application References {#exploiting-insecure-web-application-references}

**Study focus.** Teach the defensive root issue as direct object access without a server-side authorization decision for the requested object. OWASP API1:2023 distinguishes object-level authorization from function-level authorization; use synthetic identifiers and avoid real endpoint testing.

**Practice.** Review a local toy-code or synthetic request trace and explain the defensive authorization/validation check; send no real requests.

## Incident Response and Cyber Investigation {#incident-response-and-cyber-investigation}

**Study focus.** Use NIST SP 800-61 Rev. 3 as the current response-management baseline and SP 800-86 as older forensic process guidance; preserve the date and source of every observation. Do not teach a named GIAC process as if NIST mandates it, and do not turn a tabletop into an assertion of legal admissibility.

**Practice.** Build a timeline from synthetic records, separate observation from inference and propose reversible containment for review.

## Integrating LLMs with Offensive Operations {#integrating-llms-with-offensive-operations}

**Study focus.** Teach model-assisted operations as a risk and trust-boundary problem: distinguish user input, retrieved data, generated output and any tool/action path. Apply NIST AI RMF and the GenAI profile for lifecycle risk framing; provider behavior and policies vary, and neither source validates a particular model’s safeguards.

**Practice.** Build a timeline from synthetic records, separate observation from inference and propose reversible containment for review.

## Malware and AI Assisted Investigations {#malware-and-ai-assisted-investigations}

**Study focus.** Teach a safe triage record: provenance, hash, observed metadata, source, time and tool/version; do not execute unknown files as a learning exercise. NIST SP 800-86 offers data-source and forensic process framing but is older and explicitly not a complete investigation manual.

**Practice.** Build a timeline from synthetic records, separate observation from inference and propose reversible containment for review.

## Network and Log Investigations {#network-and-log-investigations}

**Study focus.** Build a timeline from normalized timestamps and clearly identify source, timezone, collection method and missing intervals. NIST SP 800-61 Rev. 3 connects investigation to incident response and recovery; network or log records are partial observations, not a complete narrative.

**Practice.** Build a timeline from synthetic records, separate observation from inference and propose reversible containment for review.

## Scanning and Mapping {#scanning-and-mapping}

**Study focus.** Discuss asset/service discovery as authorized inventory work and interpret findings according to vantage point and coverage. ATT&CK discovery terms describe behavior categories; a scan result can miss assets or report a potential condition without proving exploitation.

**Practice.** Interpret a supplied fictional scan report, listing vantage point and coverage gaps; do not run a scan.

## Securing Credentials and Data in the Cloud {#securing-credentials-and-data-in-the-cloud}

**Study focus.** Separate identity compromise, authorization failure and data exposure; check which provider event classes are logged and what controls restrict access. AWS CloudTrail Event history is limited to regional management events and does not establish data-plane coverage.

**Practice.** Compare a synthetic cloud event bundle with documented source coverage and identify missing data classes.

## SMB Security {#smb-security}

**Study focus.** Teach SMB from a protocol/service defense perspective: inventory required shares and endpoints, constrain network reachability, and review signing/encryption capabilities by Windows release. Microsoft’s hardening details are platform-specific and volatile; do not generalize them to non-Microsoft implementations.

**Practice.** Inspect a fictional SMB configuration summary for exposure and hardening questions; do not connect to a real share.

## Understanding Passwords {#understanding-passwords}

**Study focus.** Distinguish stored password verifiers, rate-limited online authentication and offline hash exposure. NIST SP 800-63B Rev. 4 supports salted, costly hashing and blocklist/rate-limit practices, but exam scope does not set a product’s exact configuration.

**Practice.** Review a fictional authentication policy and synthetic verifier metadata; do not test or collect real credentials.

## Web Application API Attacks {#web-application-api-attacks}

**Study focus.** Teach API abuse as a gap between a request and the authorization/validation applied by the server; OWASP API Security Top 10 2023 offers named risk categories. Practice reviewing a fictional request/decision trace, not interacting with a public API.

**Practice.** Review a local toy-code or synthetic request trace and explain the defensive authorization/validation check; send no real requests.

## Web Application Injection Attacks {#web-application-injection-attacks}

**Study focus.** Explain the boundary between untrusted data and an interpreter; OWASP recommends safe APIs and parameterized interfaces where available, plus validation and context-specific output handling. Do not use payloads against real systems; a local code-review example can show structure/value separation.

**Practice.** Review a local toy-code or synthetic request trace and explain the defensive authorization/validation check; send no real requests.

## Hands-on practice boundary

No exam, paid course, customer account, lab tenant, industrial system or third-party target was accessed for this guide. The proposed activities are not execution results. Stop when scope, authorization, safety, privacy or cost controls are unclear.

## Knowledge checks

1. What evidence would support your conclusion, and what important source or time range is missing?
2. Which assumption could change the result across versions, providers, architectures or operating contexts?
3. What authorization, safety or privacy condition requires you to stop?

## Key terms and phrases

| Term | Meaning in this guide |
|---|---|
| [verifier](#attacking-passwords) | system that checks a subscriber’s authenticator |
| [salt](#attacking-passwords) | per-secret value included in password hashing |
| [rate limit](#attacking-passwords) | bound on repeated failed attempts. |
| [post-exploitation](#detecting-evasive-and-post-exploitation-techniques) | activity after initial access |
| [persistence](#detecting-evasive-and-post-exploitation-techniques) | actions intended to retain access |
| [telemetry gap](#detecting-evasive-and-post-exploitation-techniques) | missing or incomplete observations. |
| [covert channel](#detecting-exploitation-and-covert-communications-tools) | communication hidden within or alongside ordinary system activity |
| [correlation](#detecting-exploitation-and-covert-communications-tools) | relating records by time, identity or system |
| [alternative explanation](#detecting-exploitation-and-covert-communications-tools) | a plausible benign or different cause for observed evidence. |
| [endpoint](#endpoint-attack-and-pivoting) | a user or workload device producing local evidence |
| [pivoting](#endpoint-attack-and-pivoting) | using one access point to reach another system |
| [lateral movement](#endpoint-attack-and-pivoting) | behavior to move between systems in an environment. |
| [object-level authorization](#exploiting-insecure-web-application-references) | checking access to a particular record or resource |
| [function-level authorization](#exploiting-insecure-web-application-references) | checking permission to invoke an operation |
| [object identifier](#exploiting-insecure-web-application-references) | a value selecting a resource for an API or application request. |
| [incident response](#incident-response-and-cyber-investigation) | coordinated preparation, detection, response and recovery activity |
| [evidence preservation](#incident-response-and-cyber-investigation) | protecting records and documenting handling |
| [chain of custody](#incident-response-and-cyber-investigation) | a record of who controlled evidence and when. |
| [prompt injection](#integrating-llms-with-offensive-operations) | untrusted content that attempts to influence model instructions or behavior |
| [retrieval source](#integrating-llms-with-offensive-operations) | external content supplied to a model for context |
| [tool boundary](#integrating-llms-with-offensive-operations) | the interface where generated output may request an external operation. |
| [static triage](#malware-and-ai-assisted-investigations) | initial analysis without executing a sample |
| [hash](#malware-and-ai-assisted-investigations) | a digest used to identify whether bytes match |
| [provenance](#malware-and-ai-assisted-investigations) | where evidence came from and how it was obtained. |
| [event source](#network-and-log-investigations) | system that emitted a record |
| [time normalization](#network-and-log-investigations) | representing timestamps consistently for comparison |
| [timeline](#network-and-log-investigations) | ordered evidence observations with provenance. |
| [service](#scanning-and-mapping) | network-accessible function exposed by a system |
| [vantage point](#scanning-and-mapping) | location and permissions from which observations were collected |
| [coverage](#scanning-and-mapping) | the assets and event classes included in an assessment. |
| [identity](#securing-credentials-and-data-in-the-cloud) | a principal represented to a system |
| [authorization](#securing-credentials-and-data-in-the-cloud) | deciding what an authenticated principal may do |
| [data event](#securing-credentials-and-data-in-the-cloud) | an operation on a resource that is distinct from many management events. |
| [SMB](#smb-security) | Server Message Block, a protocol used for file sharing and related Windows services |
| [signing](#smb-security) | message integrity protection |
| [segmentation](#smb-security) | restricting which systems can communicate. |
| [password verifier](#understanding-passwords) | stored representation used to check a submitted password |
| [offline attack](#understanding-passwords) | guesses tested against obtained verifier data without online rate limits |
| [blocklist](#understanding-passwords) | set of known weak or compromised secrets rejected by a verifier. |
| [API](#web-application-api-attacks) | interface through which software requests functionality or data |
| [broken object-level authorization](#web-application-api-attacks) | failure to verify permission for a specific resource |
| [request validation](#web-application-api-attacks) | checking that input and requested operation meet application rules. |
| [interpreter](#web-application-injection-attacks) | component that treats input as instructions or query structure |
| [parameterized query](#web-application-injection-attacks) | query where data values are bound separately from query syntax |
| [output encoding](#web-application-injection-attacks) | representing data safely for its destination context. |
| [false positive](#study-model-and-scope-boundary) | An alert or detection that appears suspicious but is not supported as the target behavior after review. |
| [telemetry coverage](#study-model-and-scope-boundary) | The event types, systems and time ranges represented by available records. |
| [containment trade-off](#study-model-and-scope-boundary) | A decision balancing harm reduction against availability, evidence and recovery needs. |
| [hypothesis](#study-model-and-scope-boundary) | A testable explanation that must be compared with observed evidence and alternatives. |

## Places to learn

This is a curated starting point, not a complete list or a requirement to consume every resource.

- **SEC504: Hacker Tools, Techniques, and Incident Handling** — **about 38 hours**. This is SANS’s published duration estimate; self-paced access and instructor-led schedules vary. It is the official affiliated preparation course, not an exam prerequisite; check current course scope, delivery, access, fees and version at [SANS](https://www.sans.org/cyber-security-courses/hacker-techniques-incident-handling).
- **Technical reference:** [https://csrc.nist.gov/pubs/sp/800/61/r3/final](https://csrc.nist.gov/pubs/sp/800/61/r3/final) — supports selected concepts and does not define GIAC exam coverage.
- **Technical reference:** [https://attack.mitre.org/](https://attack.mitre.org/) — supports selected concepts and does not define GIAC exam coverage.

**VERIFY CURRENT** — objective versions, thresholds, service behavior, standards, course access and related product details can change.
