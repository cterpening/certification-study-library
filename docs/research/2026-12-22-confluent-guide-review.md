# Confluent limited-guide review — December 22, 2026

## Scope and disposition

This is a read-only editorial review of the current CCAAK and CCAC guides, their catalog records and registered evidence. It is not a full rubric-2 objective audit: the issuer's detailed objective maps are inside SCORM lessons whose contents were not exposed, so no complete official-objective snapshot could be captured. Both guides remain `review-required` and state the scope limitation prominently.

| Exam | Guide | SHA-256 of complete guide text | Editorial review |
|---|---|---|---|
| CCAAK | [Confluent Certified Administrator for Apache Kafka](../../guides/CCAAK-confluent-certified-administrator-apache-kafka.md) | `9e0f78d9bbc3300625b96f657685ab8f19aa752ab9d0717bfe94a34802706c88` | Fresh-context review: no material editorial finding. Limited role scope is clearly separated from unknown exam objectives. |
| CCAC | [Confluent Cloud Certified Operator](../../guides/CCAC-confluent-cloud-certified-operator.md) | `9fb15460c38cf2436e501367eb02c3c8c372b30d8a91c59cc328a6275645658a` | Fresh-context review: no material editorial finding. Limited role scope is clearly separated from unknown exam objectives. |

The review confirmed that credential identity, role scope, exam terms and product behavior are cited to the appropriate issuer or product sources; changing terms and entitlements are marked for current verification; practice uses synthetic examples; and the guides do not claim full coverage, live product execution or human review. A prior fresh-context read raised two low-severity editorial findings: nearby citations for exam terms and a weak learning-time estimate. The citations were added and the unsupported estimate was removed before the current hashes were reviewed. Same-context review and repository validation also passed; independent review is recorded accurately as a fresh-context editorial check, not as human review.

## Evidence checked

- [Confluent certification catalog](https://www.confluent.io/certification/) — current credential identity and public role descriptions.
- [CCAAK preparation course](https://training.confluent.io/learn/courses/1071/confluent-certified-administrator-exam-preparation-guide) and [exam product](https://training.confluent.io/learn/courses/1032/confluent-certified-administrator-for-apache-kafka-r).
- [CCAC preparation course](https://training.confluent.io/learn/courses/1159/confluent-cloud-certified-operator-exam-preparation-guide) and [exam product](https://training.confluent.io/learn/courses/1103/confluent-cloud-certified-operator).
- Registered Confluent Kafka, Platform and Cloud product-documentation sources for the technical study themes.
- The exam-preparation landing pages identify SCORM delivery but do not provide the objective body. Objective groups, task wording and weights remain unknown.

## Validation and remaining work

- Targeted source-health check for the three new issuer sources: 3 reachable, 0 blocked, 0 broken. Reachability does not validate claim support or hidden objectives.
- `python scripts/validate_repository.py`: passed.
- `python -m mkdocs build --strict --config-file .site-build/mkdocs.yml`: passed.
- `python scripts/validate_site.py`: passed.
- `python -X utf8 -m unittest discover -s tests -v`: 317 tests passed, 4 skipped. Plain Windows-default mode encountered a CP1252 read error on pre-existing UTF-8 punctuation in `config/exams.json`; UTF-8 mode completed successfully.
- No human review, course enrollment, SCORM inspection or live Confluent lab execution was performed.

To complete objective verification later, inspect each official free SCORM exam-preparation lesson through the issuer learning portal, capture its exact current objective text, and then re-map and review the guides against those captured objectives.
