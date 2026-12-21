# CCDV-P public guide and study-guide refresh · December 21, 2026

## Credential and objective evidence

Anthropic's public [Claude Certified Developer – Professional Exam Guide v1.0](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794947325/Claude_Certified_Developer-Professional_Exam_Guide.pdf) is effective November 2026. It confirms exam code **CCDV-P**, eight weighted domains, exam details and no formal exam prerequisite. It recommends Developer Foundations as preparation without requiring that credential. The public guide provides domain-level skill descriptions but no finer objective IDs. `data/objective-captures/2026-12-21/CCDV-P-exam-guide-v1.txt` stores the exact domain titles and weights plus paraphrased skills; sample items are omitted. The official-scope pointer is `data/objective-snapshots/ccdv-p-official-objectives.txt`.

Weights recorded: architecture/orchestration 17%; production integration/reliability/grounding 20%; observability 12%; debugging/incident response 10%; evaluation engineering 12%; cost/latency 8%; runtime guardrails/security 11%; agent-fleet software delivery 10%.

## Access and booking

The public PDF says registration proceeds through Partner Academy and Pearson. A prior browser check saw the public certification page and a Register action redirect to Partner Academy single sign-on. That did not test candidate eligibility, select an appointment or complete a booking. On December 21, the public web reader returned an internal access error for the certification page and FAQ. `data/source-health.json` preserves those as reader-access blocks, not evidence that the issuer pages are unavailable. The existing December 20 FAQ summary mentions age, supported-location and partner-work-email limits; those terms were not independently rechecked.

The guide reports 70 items (60 scored, 10 unscored), 120 minutes, a 720 scaled pass score on a 1,000-point range, proctored online or test-center delivery subject to program policy, US$175 list fee, and 12-month validity. It describes renewal, retake and lapse rules. Personal eligibility, partner discounts, country availability, Pearson inventory, and current appointment options remain **VERIFY CURRENT**. No exam appointment or payment occurred.

## Technical and learning-resource scope

The study guide maps the eight published domains to original tasks, scenarios and readiness checks. First-party technical examples are bounded by product documentation: context editing, compaction, the two MCP connectors, Managed Agents, its session viewer and scheduled deployments are marked beta or platform-specific where applicable. API rate limits, models, pricing, cache behavior, data handling and platform support are volatile. Citations explain implementation practice but do not add exam scope.

The Domain 7 guidance also points to the OWASP GenAI LLM Top 10 2026 and NIST AI 600-1 Generative AI Profile as risk-review frameworks, not application certifications or vendor control guarantees. OWASP's 2026 release supersedes the older 2025 list as the latest edition found on December 21, 2026.

The technical research also found no public evidence of a complete general fleet canary/rollback lifecycle or comprehensive enterprise governance workflow. The guide makes those gaps explicit. The optional Agent SDK cookbook README was inspected, but its notebooks were not run or inspected. The existing Claude API Academy course record was reused as a suggestion; its page/runtime were not re-opened in this research pass and are marked for current confirmation.

## Repository changes

The new `guides/CCDV-P-claude-certified-developer-professional.md` is an AI-assisted draft. The former library placeholder key was replaced by the issuer's code in `config/certification-seeds.json`; the exam and guide were added to `config/exams.json`; the public weighted guide, registration page, technical documentation and bounded learning resource were registered in the source and health catalogs; the standalone access reference and partner comparison were updated; and the backlog item was closed with the booking limitation retained. `CERTIFICATIONS.txt` is regenerated from its seed source.

## Review boundary

No gated Partner Academy course or objective was accessed. No sample exam items were reproduced. No API calls, product console, cloud service, lab, exam session, payment or Pearson appointment were used. Fresh-context Rubric 2 reviews bound the guide to its current content hash and the public objective snapshots. The repairs added explicit failure/fallback and MCP rollout decisions, a retrieval/abstention model, a sandbox containment example, a synthetic fleet cost forecast, cache/effort tuning guidance, and a telemetry-based coding-agent fleet incident. The CCDV-P inventory note was also corrected to list the published code.

The latest full-guide review found one low-severity evidence-manifest omission: the guide cites Anthropic's scheduled-deployments page but the operation manifest did not list its registered source ID. The ID was added, then a fresh-context read-only citation audit confirmed that all 26 distinct guide URLs have exact catalog matches and each citation ID appears once in the manifest with a health record. The full review and focused check are evidence of AI review only. The guide remains an AI-generated draft and is not source-validated, human reviewed or vendor approved. Link health and independent AI review do not establish live product behavior.
