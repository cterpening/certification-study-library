# Anthropic December certification learning and scope review

Checked December 23, 2026. Scope: CCAO-F, CCAR-F, CCAR-P, CCDV-F, and CCDV-P. Public issuer, provider catalog, and first-party learning pages were reviewed. No gated Partner Academy course, paid course/book interior, exam, booking flow, or lab was accessed.

## Learning-resource findings

Pearson VUE's [Anthropic certification program page](https://www.pearsonvue.com/us/en/anthropic.html) lists self-paced exam preparation in Anthropic Partner Academy for Claude Partner Network members. Individual course outlines, duration, and entitlements are gated. The five guides now identify this restricted route with those limits.

The O'Reilly [CCAR-F crash course](https://www.oreilly.com/live-events/claude-certified-architect-foundations-exam-prep-a-two-hour-crash-course/0642572438319/) names CCAR-F and the current five-domain map; publisher-listed time is two hours. Schedule/replay and membership must be checked. The [Architect Study Guide](https://www.oreilly.com/library/view/the-claude-certified/9781808828133/) is listed as a November 2026, 516-page book with a 13-hour reading estimate. Its public description includes CCAR-F and CCAR-P sections. These are supplementary; the issuer blueprint remains scope authority. O'Reilly access returned HTTP 403 to automated health checking, so listing metadata was manually checked and this is recorded as blocked, not broken.

The exact-code O'Reilly CCAO-F crash course explicitly points to July v1.0 and its seven-domain outline, which conflicts with the current v1.1 map. The CCAR-P course likewise points to v1.0. Neither is promoted as current preparation. The CCDV-F course has no visible version confirmation; it remains a candidate pending alignment evidence. No exact-code public third-party CCDV-P course was verified. General Claude courses were not represented as certification prep absent an exact mapping.

## Official scope changes

Current CCAO-F, CCAR-P and CCDV-F PDFs are v1.1 effective December 7, 2026. The objective snapshots for [CCAO-F](../../data/objective-snapshots/ccao-f-official-objectives.txt), [CCAR-P](../../data/objective-snapshots/ccar-p-official-objectives.txt) and [CCDV-F](../../data/objective-snapshots/ccdv-f-official-objectives.txt) list the official PDF URLs and summarize the domain skills. Guide maps, current blueprint links and manually captured text snapshots were updated; previous snapshot bytes were preserved in `data/objective-snapshots/archive/`.

The repository's `check_official_study_guides.py` reports `Unknown exam guide format` for these Claude PDFs. Therefore the new snapshot text is a coordinator's manual transcription/paraphrase of published domains, weights and skill areas, not automated extraction and not a byte-for-byte PDF capture. The snapshot states this limitation. A separate review must confirm the maps and visible guide teaching against the official PDFs before treating the content update as complete.

## Review state and limitations

The first fresh-context review matched all five guide hashes but failed CCAO-F, CCAR-P and CCDV-F because changed weights alone did not demonstrate current skill coverage. It passed CCAR-F and CCDV-P with notes, including a request to replace uninformative `1` placeholders in the CCAR-F Topics column. Coordinator changes added explicit skill-coverage teaching to the three v1.1 guides and descriptive CCAR-F map topics. The second fresh-context review matched all five normalized guide hashes and passed with notes. It relied on the current comparison report and did not independently reopen the official PDFs. The guide-level receipts were not added to `data/reviews.json` because that catalog also asserts independent source and link health evidence that this reviewer did not collect. This AI review does not represent human review.

All guides remain `ai-generated-draft`; no human review, exam access, or live product/lab execution is claimed. Repository validation passed after the first objective/resource changes. Automated source health returned 6 OK, 1 blocked and 0 broken on the Anthropic source set; a rerun had 0 changed entries. The blocked O'Reilly listing and gated Partner Academy content remain access limitations.

## Primary evidence

- [CCAO-F v1.1 exam guide, effective December 7, 2026](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946609/Claude_Certified_Associate_-_Foundations_Exam_Guide_Updated_Dec_7.pdf)
- [CCAR-P v1.1 exam guide, effective December 7, 2026](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946420/Claude_Certified_Architect_-_Professional_Exam_Guide_Updated_Dec_7.pdf)
- [CCDV-F v1.1 exam guide, effective December 7, 2026](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf)
- [CCAR-F v1.1 exam guide, November 2026](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf)
- [CCDV-P issuer exam guide](https://anthropic-partners.skilljar.com/claude-certified-developer-professional-certification)
- [Pearson VUE Anthropic certification program](https://www.pearsonvue.com/us/en/anthropic.html)
- [Anthropic Partner Network announcement](https://www.anthropic.com/news/claude-partner-network)
- O'Reilly credential-specific listings and book linked above; public metadata only.
