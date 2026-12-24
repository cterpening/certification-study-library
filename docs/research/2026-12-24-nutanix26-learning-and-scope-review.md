# Nutanix December 26 learning and scope review

Checked December 24, 2026. This batch covers NCA, NCM-MCI, NCP-AI, NCP-BC, NCP-CI-AWS, NCP-CI-AZURE and NCP-CN. The three detailed research packets are in `.maintenance/december-learning/nutanix26-{exam,technical,learning}-research.md`.

## Findings and changes

- NCA: added official Nutanix Hybrid Cloud Fundamentals (NHCF), 16 hours self-paced or two days instructor-led. Preserved the 14h35 Nutanix University duration discrepancy. Added NCA Exam Prep as legacy 6.10-only material, explicitly not represented as aligned to the guide's 7.5 scope.
- NCM-MCI: replaced the mis-targeted NMCID architect course association with AAPM, which Nutanix explicitly relates to NCM-MCI (20 hours self-paced or four days instructor-led with labs/voucher). General availability and live-lab scenario count remain unverified.
- NCP-AI: added NAIA (12 hours, NAI 2.3) as related training, not complete 7.5 coverage, and NAI 2.8 model-import docs as product context only. The official beta announcement said registration filled/closed; standard 7.5 availability remains unconfirmed, so lifecycle status is availability-unverified.
- NCP-BC: added NBCA (16 hours self-paced) as the issuer-related course. Preserved the badge image's “Database Automation” text as a provider metadata defect because the page title and body identify NCP-BC.
- NCP-CI-AWS: retained NC2A-AWS (16 hours); current 6.10 blueprint recommends it while course audience text still says 6.7. That inconsistency is visible.
- NCP-CI-AZURE: retained NC2A-Azure (16 hours) as adjacent platform training. Course text references 6.7; current 6.10 exact alignment was not established.
- NCP-CN: retained NKPA (24 hours self-paced or three-day instructor-led) and refreshed product context from NKP 2.17 to NKP 2.18. Narrowed an unsupported broad detach/delete behavior statement to require checking the target release's lifecycle documentation.

No specific current Nutanix O'Reilly course was substantiated. The Pluralsight Nutanix path found in research consists of 2019–2021 updates and was not added as current exam preparation. No course lessons, paid content, product tenant, live lab, or exam were accessed or executed. Course page reachability is not technical verification.

## Source updates

Added accepted source records for NHCF, legacy NCA Exam Prep, NAIA, NAI 2.8 model-import documentation, and NBCA. Updated AAPM, NC2-AWS, NC2-Azure, NKPA and NKP 2.18 records and their learning-resource crosswalk. Scoped source-health run on ten affected sources: 10 OK, 0 blocked, 0 broken; two metadata fingerprints changed. Health is reachability/metadata evidence only.

## Validation and review state

Guides and lifecycle/catalog records remain `review-required` (NCP-AI availability is `availability-unverified`). No human review or live product/lab execution is claimed. Repository validation initially identified generated certification lifecycle output as stale; it was regenerated. Validation completed: repository validation passed; unit suite passed (319 tests, 4 skipped; UTF-8 mode required by this Windows host); site preparation reported 759 guides, 765 credential entries and 8,108 registered sources; strict MkDocs build completed; generated-site validation passed.

A separate fresh-context AI reviewer read all seven complete guides at exact hashes and reported all ten rubric checks passed per guide. The reviewer initially called NCA 6.10 in its summary, then confirmed this was a summary typo: the guide and review target are NCA 7.5, while 6.10 applies only to the legacy optional exam-prep resource. The reviewer verified the correction and retained the pass assessment. Reviewer did not execute product labs. This is AI review, not human or community review.
