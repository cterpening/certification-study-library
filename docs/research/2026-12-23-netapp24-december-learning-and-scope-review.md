# NetApp December packet 24 learning and scope review

Checked December 23, 2026. Scope: NS0-005, NS0-015, NS0-077, NS0-165, and NS0-176. The batch combines current issuer/credential research, technical documentation review, and public learning-resource research. No exam booking, paid course interior, customer environment, NetApp system, or lab was accessed.

## Verified learning-resource findings

- **NS0-005:** NetApp’s [Hybrid Cloud Generalist learning path](https://www.netapp.com/support-and-training/netapp-learning-services/learning-paths/hybrid-cloud-generalist/) is an official, no-cost product-learning route across ONTAP, E-Series, StorageGRID, and BlueXP. It names **NS0-NCTSP** as its current certification exam, not NS0-005. The guide lists it as optional background and states the code mismatch; it is not represented as NS0-005 preparation. An older issuer video page remains conflicted because its body describes SAN implementation preparation.
- **NS0-015:** Current INSIGHT/Pearson listings and an issuer-hosted practice page identify NS0-015. NetApp’s [MetroCluster Specialist program page](https://www.netapp.com/support-and-training/netapp-learning-services/certifications/metrocluster-specialist/) still labels the required exam NS0-014 and publishes a five-domain task map. The code/objective alignment is unresolved, so the existing guide keeps that conflict visible and does not promote MetroCluster material as verified NS0-015 preparation.
- **NS0-077:** The [StorageGRID Administration learning path](https://www.netapp.com/support-and-training/netapp-learning-services/learning-paths/storagegrid-administration/) provides official product-role learning: Introduction (10 minutes), Fundamentals (1 hour), Administration (3 days/36 training units), and troubleshooting options. The current [Administration course](https://www.netapp.com/support-and-training/netapp-learning-services/course-catalog/course/?courseId=STRSW-ILT-SGWSADM) is updated for StorageGRID 12.0. Separate [Fundamentals](https://www.netapp.com/support-and-training/netapp-learning-services/course-catalog/course/?courseId=STRSW-WBT-SGWSFUND) and [Introduction](https://www.netapp.com/support-and-training/netapp-learning-services/course-catalog/course/?courseId=STRSW-WBM-INTSG) courses are listed as free, web-based learning (one hour and ten minutes respectively). These are useful product/role resources, not a confirmed NS0-077 exam blueprint: no public NS0-077 objective map was found.
- **NS0-165:** Current issuer roster/Pearson listing confirms the code; NetApp Community response supports its replacement of NS0-164 and an ONTAP 9.18.1 baseline. The public program page has eight unweighted areas but does not state its version/code. No current third-party route with dependable exact-code scope was verified. Keep objective/version uncertainty visible. The technical pass clarified that the cited SVM dashboard begins at ONTAP 9.19.1 and needs suitable administrator permissions.
- **NS0-176:** Current issuer/Pearson roster and [official practice assessment](https://learningcenter.netapp.com/content/public/production/extra/certification/NS0-176-PRACTICE/story.html) use the exact code. The practice listing has no reliable public runtime; it is added as a bounded readiness aid. [FlexPod Fundamentals](https://www.netapp.com/support-and-training/netapp-learning-services/course-catalog/course/?courseId=STRHW-WBM-FPFUND) is only optional broad product learning: the public course listing does not map it to NS0-176. The official certification page title/body identify implementation and administration, although its introduction says Design Specialist; the guide retains that conflict.

No sufficiently current, inspectable O’Reilly, Pluralsight, or other third-party exact-code resources were verified for these five credentials. Paid recall-question products and stale/versionless courses were not promoted.

## Technical research

The technical research found no material conflict in the five guide sections. It confirmed that MetroCluster protocol/transition support depends on topology, ONTAP version, platform, and host compatibility; StorageGRID upgrade paths and recovery packages are release-sensitive; FlexPod supported configurations are not the same as validated CVDs. Those boundaries remain labeled as product context, not inferred exam objectives. The NS0-165 dashboard release and permission requirement was added beside its citation. No product/lab execution is claimed.

## Source health and review state

The six newly registered learning/background sources were checked in one scoped run: 1 returned normally, 5 returned automated HTTP 403, and 0 were broken. Those five were manually verified against current public vendor pages during learning research; the automated blocks are recorded as blocked, not broken. The review report is a best-effort public-source result and does not claim uninterrupted access to NetApp Learning Center or authenticated course content.

The fresh-context review matched all five guide hashes and passed with notes. It confirmed that the optional/background route labels and credential-code conflicts remain clear. The reviewer noted that listing FlexPod Fundamentals under an NS0-176 source association could look stronger than intended downstream; the source catalog notes and guide state it is broad optional context with no verified NS0-176 mapping. Guides retain their existing review state. Source reachability is not technical validation, course completion, exam access, or human review.

## Primary evidence

- [NetApp INSIGHT 2026 certification roster](https://www.netapp.com/insight/certification/)
- [Pearson VUE NetApp exam finder](https://wsr.pearsonvue.com/testtaker/registration/SelectExamPage/NETAPP)
- [MetroCluster FC/IP configuration comparison](https://docs.netapp.com/us-en/ontap-metrocluster/install-ip/concept_considerations_differences.html)
- [MetroCluster FC software configuration](https://docs.netapp.com/us-en/ontap-metrocluster/install-fc/concept_configure_the_mcc_software_in_ontap.html)
- [MetroCluster transition requirements](https://docs.netapp.com/us-en/ontap-metrocluster/transition/concept_requirements_for_fc_to_ip_transition_mcc.html)
- [StorageGRID upgrade path](https://docs.netapp.com/us-en/storagegrid/upgrade/verifying-installed-version-of-storagegrid.html)
- [StorageGRID upgrade workflow](https://docs.netapp.com/us-en/storagegrid/upgrade/performing-upgrade.html)
- [ONTAP System Manager SVM dashboard](https://docs.netapp.com/us-en/ontap/task-svm-admin-dashboard-sm.html)
- [ONTAP SVM creation and release details](https://docs.netapp.com/us-en/ontap/networking/create_svms.html)
- [FlexPod supported versus validated configurations](https://docs.netapp.com/us-en/flexpod/fp-def/dc-tech-spec_supported_versus_validated_flexpod_configurations.html)
- [NetApp Community NS0-165/NS0-164 transition response](https://community.netapp.com/community/discussion/comment/466155)
