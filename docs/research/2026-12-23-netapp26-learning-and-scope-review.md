# NetApp December packet 26 learning and scope review

Checked December 23, 2026. Scope: NS0-701, NS0-901 and NS0-950. Public issuer and training pages were reviewed; no account-specific course content, paid videos, exam appointment, product, cloud tenant or lab was accessed.

## Learning resources added

- **NS0-701:** Added NetApp's Cloud and Storage Services Engineer learning path as optional role training. Its courses range from a one-hour BlueXP Fundamentals WBT to one- and two-day classes. The path's exam entry says NS0-NCCSSE while the issuer credential page and current roster say NS0-701; no equivalence is claimed. Account, paid-unit and schedule conditions are visible in the guide.
- **NS0-901:** Added NetApp AI Fundamentals (60 minutes) and the advanced AI Infrastructure skills path as bounded product learning. Added Sander van Vugt's *AI On-Prem Deployment*, listed by O'Reilly at 4h 50m. Its public outline covers GenAI/LLM concepts, Linux and GPU/CPU inference, inference servers, RAG and Kubernetes labs. It is complementary infrastructure practice, not NetApp-specific or complete NS0-901 preparation. Course and labs were not accessed.
- **NS0-950:** Added the issuer's exam-preparation video page, which advertises practice questions, test tips and guidance; runtime and detailed agenda are not public. Existing official fundamentals and cyber-resilience path listings remain limited to relevant product skills, not full exam coverage.

Sander van Vugt's catalog did not show an exact NS0-701 or NS0-950 course. His AI On-Prem Deployment course is a useful adjacent NS0-901 resource. The source and course-fit evidence is also summarized in `docs/research/2026-12-23-sander-van-vugt-learning-pass.md` and `.maintenance/december-learning/netapp26-learning-research.md`.

## Scope and technical review

NetApp's current 2026 roster and credential pages identify all three codes and offer registration routes. NS0-701 publishes five unweighted domains and describes 12 months' field experience; its listed Cloud Manager product name is older than broader NetApp product naming, so the issuer wording remains the objective source and product identity must be rechecked in current docs. NS0-901 publishes five weighted domains (15/27/18/18/22); a dated manual scope transcription covering its nested topics was added at `data/objective-snapshots/ns0-901-official-objectives.txt`. It records that no raw HTML byte hash was captured and must be checked against the live issuer page before acceptance. NS0-950 publishes eight weighted domains totaling 100%, 90 minutes and 60 questions subject to change, and a $250 fee. Its apparent issuer labels/typos (“SMV:DR,” “AIM”) were preserved rather than silently normalized. No retirement dates or announced replacements were found.

Technical research found guide claims generally well bounded. Added one NS0-950 clarification: NetApp's current MAV documentation says Multi-Admin Verification is unavailable with Cloud Volumes ONTAP. Product-specific version and platform caveats remain in place.

## Source health and review state

The final scoped source-health run checked six new learning resources: one returned normally, five were blocked by automated HTTP 403, none were broken, changed or stale. Public pages for the blocked NetApp listings were read during the learning research, and O'Reilly's AI On-Prem listing was also read directly; blocked automated results remain blocked, not broken. Reachability is not course completion or proof of full exam coverage.

All guides remain `review-required`. A fresh rubric-2 review of NS0-701 passed all ten checks. The first NS0-901 review found shallow teaching and no snapshot; the guide was expanded across every published nested topic, and a dated manual objective summary was added. A second fresh review verified the objective groups against the live issuer page and passed all ten checks. The NS0-950 review flagged missing time guidance for its issuer video; the public-page reading estimate was added, and the reviewer confirmed that repair while noting that the original ten-check review remains hash-bound to the prior guide version. Repository validation, resource-catalog synchronization, final source health, strict MkDocs build and generated-site validation all passed after the final edits. No human review, exam access, course completion or product/lab execution is claimed.

## Evidence sources

- [NetApp INSIGHT 2026 certification roster](https://www.netapp.com/insight/certification/)
- [NS0-701 issuer page](https://www.netapp.com/support-and-training/netapp-learning-services/certifications/certified-professional/)
- [Cloud and Storage Services Engineer learning path](https://www.netapp.com/support-and-training/netapp-learning-services/learning-paths/cloud-storage-services-engineer/)
- [NS0-901 issuer page](https://www.netapp.com/support-and-training/netapp-learning-services/certifications/ai-expert/)
- [NetApp AI Fundamentals](https://www.netapp.com/support-and-training/netapp-learning-services/course-catalog/course/?courseId=STRSW-WBM-AIFUND)
- [AI Infrastructure skills path](https://www.netapp.com/support-and-training/netapp-learning-services/learning-paths/ai-infrastructure/)
- [Sander van Vugt AI On-Prem Deployment on O'Reilly](https://www.oreilly.com/videos/ai-on-prem-deployment/9780135894217/)
- [Sander van Vugt AI On-Prem course page](https://www.sandervanvugt.com/course/ai-on-prem-deployment-video-course/)
- [NS0-950 issuer page](https://www.netapp.com/support-and-training/netapp-learning-services/certifications/certified-cyber-resiliency/)
- [NS0-950 exam-preparation video](https://www.netapp.com/video/CRjRqc9Iu1w/netapp-certified-cyber-resiliency-expert/)
- [ONTAP MAV documentation](https://docs.netapp.com/us-en/ontap/multi-admin-verify/index.html)
- `.maintenance/december-learning/netapp26-exam-research.md`, `netapp26-technical-research.md`, `netapp26-learning-research.md`, and `netapp26-source-health.md`.
