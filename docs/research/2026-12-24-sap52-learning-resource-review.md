# December learning-resource review — SAP packet 52

**Reviewed:** 2026-12-24
**Scope:** SAP-TS4CO (Management Accounting) and SAP-TS4FI (Financial Accounting).

## Findings and changes

Rechecked both current SAP credential pages and their published weighted groups; current guide claims match. Added four SAP Learning courses for TS4CO covering cost center/internal order, product costing, cost objects, and profitability analysis. Added two SAP Learning courses for TS4FI covering core and additional FI configuration, plus one paid 2022 Apress/O’Reilly FI configuration book. Course runtime, unit count, level, prerequisites, and topic fit are recorded where publicly listed. SAP course prerequisites are separated from exam eligibility. The older TS4F01/02 academy was not promoted as current preparation because its listing is tied to S/4HANA 2023.

Bounded provider searches found no close current Pluralsight match and rejected older ECC-era FI/CO books. The O’Reilly 2022 FI book is marked supplementary, paid, release-aged, and not validated against the current weighted exam map. Current official SAP Learning courses remain broader learning resources, not exam-map replacements. No objective baselines were changed. Both guides remain `review-required`.

The guides and shared learning index now reflect the added courses and book. The two official credential and upcoming-change check dates and guide front matter were updated to 2026-12-24.

## Sources and limitations

Seven added-resource health checks returned 6 OK, 1 O’Reilly HTTP 403/inconclusive, and 0 broken. Public metadata and course summaries were inspected; no enrollment, paid book text, SAP tenant, or lab was accessed. Technical research found no high-confidence corrections and retained release/configuration boundaries.

Research evidence: `.maintenance/december-learning/sap52-exam-research.md`, `sap52-technical-research.md`, and `sap52-learning-research.md`. Fresh-context AI review passed; its exact LF-normalized guide hashes match the current TS4CO and TS4FI guides. Receipt: `.maintenance/december-learning/sap52-review.md`. The reviewer did not independently recompute the two objective status JSON hashes; no changes were made to objective/status snapshot bytes. No human review or live product execution is claimed.

## Validation

Sequential validation completed 2026-12-24:

- `python -m unittest discover -s tests -v` — 319 passed, 4 skipped.
- `python scripts/validate_repository.py` — passed.
- `python scripts/prepare_site.py` — prepared 759 guides, 765 credential entries, and 8,416 registered sources.
- `python -m mkdocs build --strict --config-file .site-build/mkdocs.yml` — passed (47.03 seconds).
- `python scripts/validate_site.py` — passed.
- `git diff --check` — passed.
