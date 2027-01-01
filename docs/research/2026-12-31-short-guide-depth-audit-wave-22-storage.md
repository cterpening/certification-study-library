# December 31, 2026 — storage depth refresh

Eight short guides expanded with 64 original checks, including four FAIS replacements. No live product, lab, booked exam or formal scope-gate promotion.

## D-VXR-OE-02

Evidence: issuer-indexed [exact exam page](https://learning.dell.com/content/dell/en-us/home/certification-overview/available-exams.html?exam=D-VXR-OE-02) search result exposes the 30/34/36 map; direct open still fails, so this is indexed evidence rather than a successful direct-body recheck. Existing guide already matches. Directly opened [Dell VxRail health-check KB](https://www.dell.com/support/kbdoc/en-us/000196062/dell-emc-vxrail-vxrm-health-check-fails-for-sys-vm-check-test): VxRail Manager/VxVerify can identify service-VM catalog issues pre-upgrade and warns to investigate failures. No remediation commands proposed. Do not change exam/version/date claims or treat -01 training package as -02.

## NS0-015

Evidence opened: [INSIGHT 2026 list](https://www.netapp.com/insight/certification/) lists NS0-015; [detail page](https://www.netapp.com/support-and-training/netapp-learning-services/certifications/metrocluster-specialist/) explicitly still says NS0-014 and NCDA prerequisite; [current MetroCluster documentation](https://docs.netapp.com/us-en/ontap-metrocluster/) distinguishes FC, IP, stretch, Mediator for MetroCluster IP, maintenance, transitions and recovery. The old code is also indexed on NetApp program policies; no evidence resolves the conflict. Keep existing **Unconfirmed — validation needed** for exact NS0-015 map and prerequisite version. This is role learning, not newly verified exam scope.

## NS0-077

Evidence opened: [INSIGHT 2026 list](https://www.netapp.com/insight/certification/) names NS0-077; [StorageGRID Administration course description](https://learningcenter.netapp.com/content/public/production/course_descriptions/STRSW-ILT-SGWSADM_CourseDescription.pdf) dated June 1 2026, three-day ILT updated to StorageGRID 12.0, includes administration, tenant/role controls, ILM, gateways, S3, monitoring, maintenance and integrations. [Current 12.1 ILM product documentation](https://docs.netapp.com/us-en/storagegrid/primer/using-information-lifecycle-management.html) explains ordered matching of rules, one or more active policies, replicas or erasure-coded copies, interim placement, and separate metadata storage. This is not an objective map; no weights or exact exam logistics publicly verified.

## CRP

Directly opened [CRP exact official objective map](https://support.everpuredata.com/r/certifications/crp-exam-objectives-and-commonly-referenced-documentation-1): published 37% local protection, 38% off-system protection, 25% tools/planning. Covers snapshot protection, consistency, controls, groups, replication including ActiveCluster/ActiveDR, Kubernetes and resilience services, feature compatibility and assessments. Existing guide map matches. Current linked objective pages may reference newer technical docs than exam's latest-question product version, so no release/version or booking status upgrade.

## FAIS

Material discovery: Directly opened current [academy listing](https://customeracademy.purestorage.com/student/activity/2164533-certification-fais) and exact [official objective page](https://support.everpuredata.com/r/certifications/exam-objectives-and-commonly-referenced-documentation-for-the-flasharray-implementation-specialist-certification) via Everpure's public certification index. Guide currently incorrectly says weights unavailable. Update objective table and textual caveat, preferably keep original canonical catalog URL unchanged pending formal source-gate review and add the exact public map inline as targeted evidence. The issuer map:
- Pre-installation/upgrade 27%: site readiness, configuration/environment prerequisites and customer-supplied installation data (1.01–1.03).
- Installation 27%: hardware/software deployment, racking and cables, decommission/redeployment readiness (2.01–2.05).
- Upgrade 28%: hardware/software upgrades and validating a consolidation workplan including data evacuation (3.01–3.03).
- Post-installation/upgrade 18%: outcome verification, product/interface walkthrough and fault diagnosis (4.01–4.03).
Academy listing says no prerequisite; broad preparation route/access is not mandatory training. Avoid exposing specific service entitlement or internal procedures. Do not rewrite formal scope dates/source gate merely because current table was found. Replace old generic framing and old Q/answer split only if opt-in parser supports existing structure.

## MGS

Direct open initially failed, then exact [current official map](https://support.everpuredata.com/r/certifications/mgs-exam-objectives-and-commonly-referenced-documentation) opened via public issuer link. It confirms block/file/object/virtualization, troubleshooting, networking, virtualization and discovery/pilot/wave methodology. 33/23/15/13/15 as previously recorded; sum 99%, do not normalize. Third-party materials may require accounts. Current booking/edition not tested.

## PAE

Directly opened [current official PAE map](https://support.everpuredata.com/r/certifications/exam-objectives-and-commonly-referenced-documentation-for-platform-architect-expert-study-guide): 37% analysis, 45% design, 18% configuration. Public coverage includes measured workload and network, data-center physical sizing, container/cloud fit, integration, resilience and observability. Existing weights match; no new exam edition claims.

## PEP

Exact [current official PEP map](https://support.everpuredata.com/r/certifications/exam-objectives-and-resources-for-portworx-enterprise-professional-certification) opened through public issuer link following inaccessible direct open. Existing 27/17/43/13 domains remain. Also opened [current StorageClass reference](https://docs.portworx.com/portworx-enterprise/reference/storageclass) and [storage pool concepts](https://docs.portworx.com/portworx-enterprise/concepts/storage-pools). These may be newer than guide's published exam-version boundary 3.4.0; use release-specific references before operational use. Priority selection is best effort, reclaim controls lifecycle, replica factor and failure-domain distribution are distinct.
