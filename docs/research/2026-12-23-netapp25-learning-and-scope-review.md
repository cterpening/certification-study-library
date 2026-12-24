# NetApp December packet 25 learning and scope review

Checked December 23, 2026. Scope: NS0-177, NS0-185, NS0-194, NS0-305, NS0-404, NS0-516, NS0-522, NS0-529, NS0-594 and NS0-604. No exam, authenticated learner area, paid course interior, product, tenant or lab was accessed.

## Learning resources added

- **NS0-177:** Added NetApp's one-hour FlexPod Fundamentals course as optional product background. Its public listing does not map it to the design blueprint.
- **NS0-185:** Added Universal AFF and FAS Installation (300 minutes) for preparation, cabling and handoff. This is relevant role learning, not a complete NS0-185 course.
- **NS0-194:** Added the exact-code issuer practice assessment. Public metadata did not expose runtime, item count, detailed coverage or access conditions.
- **NS0-305:** Added the issuer's Hybrid Cloud Administrator learning path as optional skills learning. The path's exam entry says NS0-NCHC-AD rather than NS0-305; no equivalence is claimed.
- **NS0-516:** Added the exact-code practice assessment and one-hour E-Series Fundamentals course. The practice page's detailed metadata is not public; Fundamentals is introductory, not complete implementation preparation.
- **NS0-522:** Added the exact-code practice page (public shell showed an offline message) and NetApp's two-day ONTAP SAN Implementation and Administration course as optional technical learning. The course description does not assert exact NS0-522 alignment. Oo2's third-party course title says NS0-519 while its body says NS0-522, so it was not presented as an exact-code match.
- **NS0-529:** Added one-hour ONTAP Data Protection Fundamentals and the two-day ONTAP Data Protection Administration course, each bounded as partial role/domain learning rather than complete exam preparation. The latter's public listing is updated for ONTAP 9.16.1; the latest schedule found had passed. Updated the Trident Protect requirements reference to the default 26.10 documentation page, directly opened on December 23.
- **NS0-404, NS0-594 and NS0-604:** No new course was represented as an exact current match. The public materials retain unresolved code or course-to-exam gaps.

Targeted searches did not find a current exact-code O'Reilly match for these ten credentials. The separate Sander van Vugt catalog pass found no match for this NetApp set. It records Sander's CKA course only as optional CKA-level administration foundation for CKNE; the current Linux Foundation and CompTIA offerings did not match the December entries checked. See `docs/research/2026-12-23-sander-van-vugt-learning-pass.md`.

## Credential and technical boundaries

The current NetApp INSIGHT 2026 roster lists all ten credentials, but public pages do not provide exam weights, length or retirement dates. Preserve the issuer conflicts: NS0-194 versus its ONTAP-specific page relationship; NS0-593 versus NS0-594 in policy text; NS0-521/528 versus NS0-522/529 in renewal references; NS0-305 versus NS0-NCHC-AD on the learning path; and the old NS0-304 prerequisite reference for NS0-404. No code aliases or transitions are inferred.

Technical research found the guide's product statements adequately bounded. Keep provider, platform, release, model, topology, host and support-matrix limits visible; in particular, distinguish FlexPod supported from validated configurations, and keep NetApp Console-managed CVO actions distinct from provider-console changes. The current 26.06 Trident Protect requirements page supports versioned product context only, not an exam baseline.

## Source health and review limits

One scoped automated source-health run checked ten new resources and the refreshed Trident Protect requirements source: 5 returned normally, 6 were blocked by HTTP 403, 0 were broken, 0 were changed and 0 were stale on the final run. NetApp's public catalog and course pages were manually opened during the learning research; automated 403 results remain blocked rather than broken. Reachability does not verify course completion or exact exam coverage.

Repository validation passed. `prepare_site.py` generated 759 guides, 765 credential entries and 8,097 registered sources. Strict MkDocs build and generated-site validation passed after the final Trident 26.10 link correction.

An independent fresh-context rubric review did not complete: the available reviewers could not inspect the complete ten-guide/evidence bundle and explicitly reported the review as blocked. The limitation and current hashes are recorded in `.maintenance/december-learning/netapp25-fresh-review-serial.md`. No independent review pass, human review, exam access, course completion, product test or lab execution is claimed. All guides remain `review-required`.

## Evidence sources

- [NetApp INSIGHT 2026 certification roster](https://www.netapp.com/insight/certification/)
- [FlexPod Fundamentals](https://www.netapp.com/support-and-training/netapp-learning-services/course-catalog/course/?courseId=STRHW-WBM-FPFUND)
- [Universal AFF and FAS Installation](https://www.netapp.com/support-and-training/netapp-learning-services/course-catalog/course/?courseId=STRHW-WBT-FASUNIINS)
- [NS0-194 practice assessment](https://learningcenter.netapp.com/content/public/production/extra/certification/NS0-194-PRACTICE/story.html)
- [Hybrid Cloud Administrator learning path](https://www.netapp.com/support-and-training/netapp-learning-services/learning-paths/hybrid-cloud-administrator/)
- [NS0-516 practice assessment](https://learningcenter.netapp.com/content/public/production/extra/certification/NS0-516-PRACTICE/story.html)
- [E-Series Fundamentals](https://www.netapp.com/support-and-training/netapp-learning-services/course-catalog/course/?STRHW-WBM-ESERFUND=)
- [NS0-522 practice assessment](https://learningcenter.netapp.com/content/public/production/extra/certification/NS0-522-PRACTICE/story.html)
- [ONTAP SAN Implementation and Administration course description](https://learningcenter.netapp.com/content/public/production/course_descriptions/STRSW-ILT-SANIA_CourseDescription.pdf)
- [ONTAP Data Protection Fundamentals](https://www.netapp.com/support-and-training/netapp-learning-services/course-catalog/course/?courseId=STRSW-WBT-DPFUND)
- [ONTAP Data Protection Administration](https://www.netapp.com/support-and-training/netapp-learning-services/course-catalog/course/?courseId=STRSW-ILT-DATAPROT-REV07)
- [Trident Protect 26.10 requirements](https://docs.netapp.com/us-en/trident/trident-protect/trident-protect-requirements.html)
- `.maintenance/december-learning/netapp25-exam-research.md`, `netapp25-technical-research.md`, `netapp25-learning-research.md`, and `netapp25-source-health.md` (dated public-source research and automated reachability output).
