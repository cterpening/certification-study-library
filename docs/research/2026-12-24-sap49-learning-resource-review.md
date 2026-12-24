# SAP packet 49 learning-resource review

Checked: December 24, 2026

Scope: SAP-BCEPR (C_BCEPR), SAP-BCSBN (C_BCSBN), SAP-BCSBS (C_BCSBS), SAP-BCSSS (C_BCSSS), SAP-BDCDA (C_BDCDA), SAP-C4H32 (C_C4H32), SAP-CE325 (C_CE325), SAP-CPE (C_CPE), SAP-CR125 (C_CR125), and SAP-JSD (C_JSD). Research handoffs and exact opened URLs are in `.maintenance/december-learning/sap49-exam-research.md`, `sap49-learning-research.md`, and `sap49-technical-research.md`. Search was bounded and public-facing; no authenticated exam booking, paid course interior, customer tenant, or live lab was used.

## Learning changes

- **BCEPR:** Added SAP Cloud Onboarding for SAP Cloud ERP Private (2h46m/4 units) as adjacent context. The positioning journey redirected to sign-in, so the course is not presented as a replacement.
- **BCSBN:** Added Positioning SAP Supply Chain Management Solutions (search-indexed as 1h54m/2 units, intermediate). Its public page redirected to sign-in; the runtime is visibly unconfirmed.
- **BCSBS:** Added Positioning Autonomous Enterprise (28m/1 unit) and Stay Certified A_BCSBS_2610 (30 minutes, 12-month validity), both labeled renewal-only.
- **BCSSS:** Added Positioning SAP Sustainability Solutions (3h40m/4 units, intermediate; course prerequisite Positioning SAP Business Suite) and a separate 27m/3-unit renewal course.
- **BDCDA:** Added Becoming an SAP Data Architect (3h07m/4 units, beginner) and two optional, narrower O’Reilly/Apress books: *Modernizing SAP Business Warehouse* (January 2026, 262 pages/4h55m) and *Databricks Handbook for SAP Business Data Cloud* (November 2026, 251 pages/5h35m). Full-text access was not tested. The introductory BDC lesson durations are not represented as a provider course runtime.
- **C4H32:** Added Understanding the Purpose of SAP Commerce Cloud, its Components and User Roles (2h55m/8 units, beginner, aimed at business users and consultants). Existing guide scope remains explicitly Commerce 2211/version-bound where appropriate.
- **CE325:** Clarified the primary course (3h30m/9 units; CE0001 prerequisite), secondary configuration course (11h06m/20 units; primary course prerequisite), journey prerequisites, and customer/edition feature access. Course prerequisites are not exam eligibility.
- **CPE:** Clarified the 7h40m course’s recommended technical background and required learning sequence. Added *Event-Driven SAP* as broad optional context only; it is not SAP CAP course-level preparation.
- **CR125:** Preserved the English 4h53m/14-unit administrator course, CR0000 as a course prerequisite, Professional Edition scope, and tenant configuration boundary.
- **JSD:** Added the Introducing Joule Studio course collection and setup context. Lesson runtime is unknown; selected agents affect extension points. The lesson deep link returned 404 in automated checking, so the guide and catalog use the current SAP parent course page and expose that limitation. The Classic Edition tutorial remains labeled as legacy/edition-specific.

No exact third-party course match was substantiated for most of the positioning, Concur, Commerce Cloud, CAP, or Joule Studio credentials. Those bounded negative findings do not establish that no such course exists. Course and journey topics do not fill undisclosed exam objectives.

## Source health and review

The scoped run checked 13 added source records: 10 OK, 3 blocked by O’Reilly HTTP 403 responses, 0 broken, 0 changed, and 0 stale. The three blocked book listings were manually inspected through their public metadata/search results where available; full access was not tested. Reachability is not technical verification.

Three fresh-context AI reviewers checked the current guide hashes, catalog records, shared learning index and current diff. SAP-BCEPR, SAP-BCSBN, SAP-BCSBS and SAP-BCSSS passed with a non-blocking note about the nested resource-notes heading. SAP-BDCDA, SAP-C4H32 and SAP-CE325 passed with no material findings. SAP-CPE and SAP-CR125 passed; the SAP-JSD URL follow-up passed after the parent-page correction. Review receipts are `.maintenance/december-learning/sap49-review-a.md`, `sap49-review-b.md`, and `sap49-review-c.md`. These are AI reviews, not human review or live product/lab execution. All ten guides remain `review-required`.

## Validation

Sequential checks passed: `python -m unittest discover -s tests -v` (319 tests, 4 skipped), `python scripts/validate_repository.py`, `python scripts/prepare_site.py` (759 guides, 765 credential entries, 8,385 registered sources), `python -m mkdocs build --strict --config-file .site-build/mkdocs.yml`, and `python scripts/validate_site.py`. The strict build printed the existing Material for MkDocs migration warning; it completed successfully.
