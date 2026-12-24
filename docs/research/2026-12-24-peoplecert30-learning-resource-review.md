# PeopleCert December batch 30 learning-resource review

Checked December 24, 2026. Scope: LIB-PC-AIOPS-FOUNDATION-V11, LIB-PC-CONTINUOUS-TESTING-FOUNDATION, LIB-PC-DEVOPS-FOUNDATION, LIB-PC-DEVOPS-LEADER, LIB-PC-DEVSECOPS-FOUNDATION, LIB-PC-DEVSECOPS-PRACTITIONER-V11, LIB-PC-OBSERVABILITY-FOUNDATION-V11, LIB-PC-SRE-FOUNDATION, LIB-PC-SRE-PRACTITIONER and LIB-PC-VSM-FOUNDATION-V2. Research-only findings are in `.maintenance/december-learning/pcbatch30-{exam,technical,learning}.md`.

## Resource decisions and changes

- **AIOps Foundation v1.1:** current PeopleCert page and public blueprint remain the best exact route, alongside the existing NIST AI RMF supplemental reference. A course-description page surfaced 16 hours and practical exercises, but version alignment to v1.1 was not established; its old runtime was not carried into the guide.
- **Continuous Testing Foundation:** replaced a duplicate PeopleCert page mislabeled as supplemental context with Martin Fowler's *Deployment Pipeline* article. It explains pipeline stages and fast feedback, is free, and is explicitly labeled general context rather than exam prep or a current tool manual.
- **DevOps Foundation:** added the current PeopleCert course description v3.6.1 (July 2026), with course runtime/access not inferred from the public file; also added ILX Group's named PeopleCert-accredited two-day course, with schedule and edition checks at enrollment.
- **DevOps Leader:** retained the current PeopleCert identity/blueprint route and DORA metrics as supplemental context. A broad uCertify bundle did not establish exact current Leader edition/objective alignment; no new course was promoted.
- **DevSecOps Foundation:** added the free OWASP DevSecOps Guideline as living community guidance for secure delivery pipelines. It is not PeopleCert exam prep; implementation details need current version checks.
- **DevSecOps Practitioner v1.1:** added the official PeopleCert course description and Global Knowledge's named instructor-led course. The public sources do not establish full v1.1 mapping or runtime; provider schedule/access and edition need confirmation.
- **Observability Foundation v1.1:** narrowed the generic OpenTelemetry docs pointer to zero-code instrumentation and added Prometheus Getting Started. Both are free project documentation for specific telemetry topics, not complete exam coverage; language/tool versions vary.
- **SRE Foundation:** added Prometheus First Steps and the metrics-based alerting tutorial as tool-specific practical supplements to the existing Google SRE Workbook. They do not replace the SRE method or SLO curriculum.
- **SRE Practitioner:** added OpenTelemetry instrumentation concepts and Prometheus' metric/alert design guidance. These cover selected operational topics, not the whole Practitioner syllabus.
- **VSM Foundation v2:** retained the current Version 2 issuer blueprint and DORA metrics. No exact current third-party course was substantiated; generic VSM books or software tutorials were not represented as exam prep.

Public searches covered O'Reilly, Pluralsight, A Cloud Guru, Udemy, named training providers, PeopleCert and technical project documentation. This was bounded discovery, not proof that no other resource exists. No dumps or remembered exam questions were used. Course access, paid content, product tenants and labs were not exercised.

Scoped source-health check covered 12 accepted new sources: 12 reachable, 0 blocked, 0 broken, no metadata changes. Reachability is not technical verification.

## Validation and review state

Affected guides remain `review-required`. Repository validation and the full unit suite passed (319 tests, 4 skipped). Scoped source health passed 12/12. The strict MkDocs build completed with the repository’s existing unlisted-page warnings; generated-site validation passed.

A separate fresh-context AI reviewer read all seven guides at the supplied exact hashes. The review found the newly added learning links and their scope/access/time caveats generally appropriate. It also found broader pre-existing limits in these intentionally limited topic outlines: objective treatment is brief, several key-term tables use repeated generic vocabulary and lack links to teaching passages, and the DevSecOps claims need stronger adjacent evidence. The reviewer's check binding each guide to a canonical objective-snapshot hash was blocked because this batch has no exact snapshot files for these local PeopleCert guide IDs. These content-depth and snapshot-binding findings remain open; no full guide-quality pass is claimed. The guides stay review-required, and a follow-up depth/evidence pass is still needed. No human/community review or live product/lab execution is claimed.
