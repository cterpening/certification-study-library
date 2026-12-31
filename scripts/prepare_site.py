#!/usr/bin/env python3
"""Prepare an allowlisted MkDocs source tree from the repository catalogs."""

from __future__ import annotations

from collections import defaultdict
from datetime import date
from html import escape
import json
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import urlencode

from case_lesson import stage_case, write_index
from build_guide_diagram import build_diagram, guide_lines
from study_material import exam_context
from knowledge_checks import OPT_IN_EXAMS, PRIORITY_VENDORS, render_knowledge_checks
from voucher_notices import load_notices, render_notices
from guide_intro_cleanup import VENDORS as CLEANUP_VENDORS, clean_intro, load_cleanup


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_BUILD_DIR = ROOT / ".site-build"

# Course resources appear alongside a provider's credentials, outside inventory counts.
COURSE_PAGES = {
    "openai": (
        ("OpenAI Academy pathways", "openai-academy", "Public · ChatGPT account required"),
        ("ChatGPT Foundations for Teachers", "openai-teachers", "Public · Coursera enrollment required"),
    ),
    "anthropic": (
        ("Claude Academy", "claude-academy", "Public · Sign in to track progress"),
    ),
}

# Library-authored companions are not issuer courses or certifications.
STUDY_COMPANION_PAGES = {
    "openai": (
        ("OpenAI Academy workplace practice", "openai-academy-workplace-companion"),
        ("OpenAI Academy Codex practice", "openai-academy-codex-companion"),
        ("OpenAI Academy API practice", "openai-academy-api-companion"),
    ),
}

PUBLIC_DOCUMENTS = (
    "docs/research/2026-11-24-key-terms.md",
    "docs/research/2026-11-24-key-terms-evidence.json",
    "docs/research/2026-11-24-key-terms-depth-evidence.json",
    "docs/research/2026-11-20-microsoft-beta-certifications.md",
    "docs/research/2026-11-20-microsoft-beta-certifications-evidence.json",
    "docs/research/2026-11-20-microsoft-refresh.md",
    "docs/research/2026-11-20-microsoft-refresh-group-01.md",
    "docs/research/2026-11-20-microsoft-refresh-group-02.md",
    "docs/research/2026-11-20-microsoft-refresh-group-03.md",
    "docs/research/2026-11-20-microsoft-refresh-group-04.md",
    "docs/research/2026-11-20-microsoft-refresh-group-05.md",
    "docs/research/2026-11-20-microsoft-refresh-group-06.md",
    "docs/research/2026-11-20-microsoft-refresh-evidence.json",
    "docs/research/2026-11-10-practice-first-review.md",
    "docs/research/2026-11-10-diagram-expansion.md",
    "docs/research/2026-12-21-catalog-only-guide-conversions.md",
    "docs/research/2026-12-21-provider-paths-reconciliation.md",
    "docs/research/2026-12-22-catalog-gap-fill-audit.md",
    "docs/research/2026-12-22-confluent-guide-review.md",
    "docs/research/2026-12-21-sap-catalog-census.md",
    "docs/research/2026-12-21-sap-objective-readiness.md",
    "docs/research/2026-12-22-unpublished-certification-verification.md",
    "examples/visual-exercises/README.md",
    "examples/visual-exercises/az-900-governance-scope/README.md",
    "examples/visual-exercises/az-900-governance-scope/brief.md",
    "examples/visual-exercises/az-900-governance-scope/study.svg",
    "examples/visual-exercises/az-900-governance-scope/practice.svg",
    "examples/visual-exercises/az-900-governance-scope/manifest.json",
    "examples/visual-exercises/dp-900-sql-choices/README.md",
    "examples/visual-exercises/dp-900-sql-choices/brief.md",
    "examples/visual-exercises/dp-900-sql-choices/study.svg",
    "examples/visual-exercises/dp-900-sql-choices/practice.svg",
    "examples/visual-exercises/dp-900-sql-choices/manifest.json",
    "examples/study-packs/dp-900-data-decisions/units.json",
    "data/objective-snapshots/dp-900-official-objectives.txt",
    "docs/VISUAL-ASSETS.md",
    "website/assets/study-icons/manifest.json",
    "website/assets/study-icons/notices/Microsoft_Terms_of_Use.pdf",
    "website/assets/study-icons/notices/Azure_Icons_FAQ.pdf",
    "website/assets/study-icons/assets/azure-sql-database.svg",
    "website/assets/study-icons/assets/azure-sql-managed-instance.svg",
    "website/assets/study-icons/assets/sql-server-on-azure-vm.svg",
    "website/assets/study-icons/assets/azure-cosmos-db.svg",
    "website/assets/study-icons/assets/azure-storage-account.svg",
    "website/assets/study-icons/assets/azure-files.svg",
    "website/assets/study-icons/assets/azure-block-blob.svg",
    "website/assets/study-icons/assets/azure-data-factory.svg",
    "website/assets/study-icons/assets/azure-virtual-machine.svg",
    "website/assets/study-icons/assets/azure-virtual-network.svg",
    "website/assets/study-icons/assets/azure-resource-group.svg",
    "website/assets/study-icons/assets/azure-policy.svg",
    "website/assets/study-icons/assets/azure-cost-management.svg",
    "website/assets/study-icons/assets/azure-resource-tag.svg",
    "docs/templates/VISUAL-STUDY-BRIEF.md",
    "examples/visual-exercises/dp-900-data-freshness/README.md",
    "examples/visual-exercises/dp-900-data-freshness/brief.md",
    "examples/visual-exercises/dp-900-data-freshness/review.md",
    "examples/visual-exercises/dp-900-data-freshness/study.svg",
    "examples/visual-exercises/dp-900-data-freshness/practice.svg",
    "docs/GENFM-PILOT.md",
    "examples/podcasts/README.md",
    "examples/podcasts/az-900-audio-study-guide/part-01/az-900-audio-study-guide.mp3",
    "examples/podcasts/az-900-audio-study-guide/part-01/transcript.md",
    "examples/study-packs/az-900-audio-study-guide/study-guide.md",
    "examples/study-packs/az-900-audio-study-guide/visuals/cloud-concepts.svg",
    "examples/study-packs/az-900-audio-study-guide/visuals/architecture-and-connectivity.svg",
    "examples/study-packs/az-900-audio-study-guide/visuals/storage-and-identity.svg",
    "examples/study-packs/az-900-audio-study-guide/visuals/management-and-governance.svg",
    "examples/podcasts/ab-900-audio-study-guide/part-01/ab-900-audio-study-guide.mp3",
    "examples/podcasts/ab-900-audio-study-guide/part-01/transcript.md",
    "examples/study-packs/ab-900-audio-study-guide/study-guide.md",
    "examples/study-packs/ab-900-audio-study-guide/visuals/microsoft-365-services-and-access.svg",
    "examples/study-packs/ab-900-audio-study-guide/visuals/protect-data-used-by-copilot.svg",
    "examples/study-packs/ab-900-audio-study-guide/visuals/administer-copilot-and-agents.svg",
    "examples/podcasts/ab-100-audio-study-guide/part-01/ab-100-audio-study-guide.mp3",
    "examples/podcasts/ab-100-audio-study-guide/part-01/transcript.md",
    "examples/study-packs/ab-100-audio-study-guide/study-guide.md",
    "examples/study-packs/ab-100-audio-study-guide/visuals/key-terms-and-phrases.svg",
    "examples/study-packs/ab-100-audio-study-guide/visuals/plan-business-value.svg",
    "examples/study-packs/ab-100-audio-study-guide/visuals/grounding-and-access.svg",
    "examples/study-packs/ab-100-audio-study-guide/visuals/adoption-prompts-and-models.svg",
    "examples/study-packs/ab-100-audio-study-guide/visuals/cost-per-accepted-handoff.svg",
    "examples/study-packs/ab-100-audio-study-guide/visuals/design-agents-and-actions.svg",
    "examples/study-packs/ab-100-audio-study-guide/visuals/connect-tools-and-supervise-agents.svg",
    "examples/study-packs/ab-100-audio-study-guide/visuals/orchestrate-service-sales-and-stock.svg",
    "examples/study-packs/ab-100-audio-study-guide/visuals/deploy-and-verify.svg",
    "examples/study-packs/ab-100-audio-study-guide/visuals/promote-and-recover.svg",
    "examples/study-packs/ab-100-audio-study-guide/visuals/govern-reads-and-writes.svg",
    "examples/study-packs/ab-100-audio-study-guide/visuals/distinctions-without-notes.svg",
    "examples/podcasts/az-900-governance/part-01/episode.mp3",
    "examples/podcasts/dp-900-data-decisions/part-01/episode.mp3",
    "examples/podcasts/az-900-cloud-decisions/part-01/episode.mp3",
    "examples/podcasts/az-900-cloud-decisions/part-02/episode.mp3",
    "examples/podcasts/dp-900-data-in-motion/part-01/episode.mp3",
    "examples/podcasts/dp-900-data-in-motion/part-02/episode.mp3",
    "examples/podcasts/az-900-cloud-decisions/part-01/transcript.md",
    "examples/podcasts/az-900-cloud-decisions/part-02/transcript.md",
    "examples/podcasts/dp-900-data-in-motion/part-01/transcript.md",
    "examples/podcasts/dp-900-data-in-motion/part-02/transcript.md",
    "examples/study-packs/az-900-cloud-decisions/study-guide.md",
    "examples/study-packs/az-900-cloud-decisions/visuals/keep-the-booking-desk-open.svg",
    "examples/study-packs/az-900-cloud-decisions/visuals/who-patches-the-ticket-counter.svg",
    "examples/study-packs/dp-900-data-in-motion/study-guide.md",
    "examples/study-packs/dp-900-data-in-motion/visuals/count-the-gate.svg",
    "examples/study-packs/dp-900-data-in-motion/visuals/orders-and-tickets.svg",
    "examples/study-packs/dp-900-data-decisions/study-guide.md",
    "examples/study-packs/dp-900-data-decisions/visuals/data-shapes-and-workloads.svg",
    "examples/study-packs/dp-900-data-decisions/visuals/relational-management.svg",
    "examples/study-packs/dp-900-data-decisions/visuals/nonrelational-access.svg",
    "examples/study-packs/dp-900-data-decisions/visuals/analytics-to-insight.svg",
    "examples/podcasts/dp-900-data-decisions/part-01/transcript.md",
    "examples/genfm/az-900-governance/source.txt",
    "examples/genfm/az-900-governance/instructions.txt",
    "examples/genfm/dp-900-data-decisions/source.txt",
    "examples/genfm/dp-900-data-decisions/instructions.txt",
    "docs/research/2026-11-10-study-production.md",
    "docs/research/2026-11-10-dp900-study-production.md",
    "docs/STUDY-PRODUCTION.md",
    "guides/diagrams/az-900/role-scope.svg",
    "docs/STUDY-PRODUCTION-BACKLOG.md",
    "adapters/podcast-services.md",
    "examples/study-packs/az-900-governance/study-guide.md",
    "examples/study-packs/az-900-governance/visuals/permissions-and-policy.svg",
    "examples/study-packs/az-900-governance/visuals/locks-and-recovery.svg",
    "examples/study-packs/az-900-governance/visuals/tags-and-cost.svg",
    "examples/podcasts/az-900-governance/part-01/transcript.md",
    "docs/research/2026-10-29-az401-refresh.md",
    "data/objective-snapshots/az-401-official-objectives.txt",
    "ADLC_Docs/operations/2026-10-29-az401-site-guide-publication.json",
    "docs/research/2026-10-29-nonms-refresh-group-17.md",
    "ADLC_Docs/operations/2026-10-29-nonms-refresh-group-17.json",
    "docs/research/2026-10-28-microsoft-refresh-group-05.md",
    "ADLC_Docs/operations/2026-10-28-microsoft-refresh-group-05.json",
    "docs/research/2026-10-28-microsoft-refresh-group-04.md",
    "ADLC_Docs/operations/2026-10-28-microsoft-refresh-group-04.json",
    "docs/research/2026-10-28-microsoft-refresh-group-03.md",
    "ADLC_Docs/operations/2026-10-28-microsoft-refresh-group-03.json",
    "docs/research/2026-10-28-microsoft-refresh-group-02.md",
    "ADLC_Docs/operations/2026-10-28-microsoft-refresh-group-02.json",
    "data/objective-snapshots/ms-721-2026-10-29-future-official-objectives.txt",
    "docs/research/2026-10-28-microsoft-refresh-group-01.md",
    "ADLC_Docs/operations/2026-10-28-microsoft-refresh-group-01.json",
    "docs/research/2026-10-28-ab100-gh300-ai103-refresh.md",
    "ADLC_Docs/operations/2026-10-28-ab100-gh300-ai103-refresh.json",
    "data/objective-snapshots/ab-100-2026-11-16-future-official-objectives.txt",
    "docs/research/2026-10-28-microsoft-wave1-deep-review.md",
    "ADLC_Docs/operations/2026-10-28-microsoft-wave1-deep-review.json",
    "AGENTS.md",
    "docs/research/2026-10-28-microsoft-refresh.md",
    "docs/research/2026-10-28-microsoft-refresh-evidence.json",
    "docs/research/2026-10-28-ibm-bob-certification-intake.md",
    "docs/research/2026-10-04-ab-100-maintenance-pilot.md",
    "docs/research/2026-09-30-splk-5002-deep-review.md",
    "docs/research/2026-09-30-splunk-advanced-power-user-deep-review.md",
    "docs/research/2026-09-30-splunk-core-power-user-deep-review.md",
    "docs/research/2026-09-30-splunk-core-user-deep-review.md",
    "docs/CERTIFICATION-LIFECYCLE.md",
    "docs/CERTIFICATION-INVENTORY.md",
    "docs/research/2026-09-30-pcei-30-01-deep-review.md",
    "docs/research/2026-09-30-pcea-30-01-deep-review.md",
    "docs/research/2026-09-30-pces-30-01-deep-review.md",
    "docs/research/2026-09-30-pcat-31-01-deep-review.md",
    "docs/research/2026-09-30-pcet-30-01-deep-review.md",
    "docs/research/2026-09-29-pcad-31-02-deep-review.md",
    "website/assets/pced-synthetic-summary.png",
    "docs/research/2026-09-29-pced-30-02-deep-review.md",
    "docs/research/2026-09-29-pcpp-32-101-deep-review.md",
    "docs/research/2026-09-29-cpp-22-02-deep-review.md",
    "docs/research/2026-09-29-cpa-21-02-deep-review.md",
    "docs/research/2026-09-29-clp-12-01-deep-review.md",
    "docs/research/2026-09-29-cla-11-03-deep-review.md",
    "docs/research/2026-09-29-wda-41-01-deep-review.md",
    "docs/research/2026-09-29-wde-40-01-deep-review.md",
    "docs/research/2026-09-29-jsa-41-01-deep-review.md",
    "docs/research/2026-09-29-pcap-31-03-deep-review.md",
    "docs/research/2026-09-29-cle-10-01-deep-review.md",
    "docs/research/2026-09-29-jse-40-01-deep-review.md",
    "docs/research/2026-09-29-cpe-20-01-deep-review.md",
    "docs/research/2026-09-29-pcep-30-02-deep-review.md",
    "docs/research/2026-09-29-crisc-deep-review.md",
    "docs/research/2026-09-29-cism-deep-review.md",
    "docs/research/2026-09-29-cisa-deep-review.md",
    "docs/research/2026-09-29-splk-5001-deep-review.md",
    "docs/research/2026-09-29-nse-4-fortios-deep-review.md",
    "docs/research/2026-09-29-panw-cybersecurity-apprentice-deep-review.md",
    "docs/research/2026-09-29-servicenow-cad-deep-review.md",
    "docs/research/2026-09-29-servicenow-csa-deep-review.md",
    "docs/research/2026-09-29-mongodb-associate-atlas-administrator-deep-review.md",
    "docs/research/2026-09-29-mongodb-associate-data-modeler-deep-review.md",
    "docs/research/2026-09-29-mongodb-associate-developer-deep-review.md",
    "docs/research/2026-09-29-salesforce-agentforce-specialist-deep-review.md",
    "docs/research/2026-09-29-salesforce-platform-developer-deep-review.md",
    "docs/research/2026-09-29-salesforce-platform-app-builder-deep-review.md",
    "docs/research/2026-09-29-salesforce-platform-administrator-deep-review.md",
    "docs/research/2026-09-29-ncp-aio-deep-review.md",
    "docs/research/2026-09-29-nca-aiio-deep-review.md",
    "docs/research/2026-09-29-nca-genl-deep-review.md",
    "docs/research/2026-09-29-cissp-deep-review.md",
    "docs/research/2026-09-29-ccsp-deep-review.md",
    "docs/research/2026-09-29-sscp-deep-review.md",
    "docs/research/2026-09-29-cc-deep-review.md",
    "docs/research/2026-09-29-ges-c02-deep-review.md",
    "docs/research/2026-09-29-dea-c02-deep-review.md",
    "docs/research/2026-09-29-cof-c03-deep-review.md",
    "docs/research/2026-09-29-sol-c01-deep-review.md",
    "docs/research/2026-09-29-200-901-deep-review.md",
    "docs/research/2026-09-29-200-301-deep-review.md",
    "docs/research/2026-09-29-100-160-deep-review.md",
    "docs/research/2026-09-29-100-150-deep-review.md",
    "docs/research/2026-09-29-google-professional-agentic-architect-deep-review.md",
    "docs/research/2026-09-29-google-professional-machine-learning-engineer-deep-review.md",
    "docs/research/2026-09-29-google-professional-cloud-security-engineer-deep-review.md",
    "docs/research/2026-09-29-google-professional-data-engineer-deep-review.md",
    "docs/research/2026-09-29-google-professional-cloud-architect-deep-review.md",
    "docs/research/2026-09-29-google-associate-cloud-engineer-deep-review.md",
    "docs/research/2026-09-29-google-generative-ai-leader-deep-review.md",
    "docs/research/2026-09-29-google-cloud-digital-leader-deep-review.md",
    "docs/research/2026-09-29-cks-deep-review.md",
    "docs/research/2026-09-29-ckad-deep-review.md",
    "docs/research/2026-09-29-cka-deep-review.md",
    "docs/research/2026-09-29-lfcs-deep-review.md",
    "docs/research/2026-09-29-lfca-deep-review.md",
    "docs/research/2026-09-29-cv0-004-deep-review.md",
    "docs/research/2026-09-29-xk0-006-deep-review.md",
    "docs/research/2026-09-29-sy0-701-deep-review.md",
    "docs/research/2026-09-29-n10-009-deep-review.md",
    "docs/research/2026-09-28-220-1202-deep-review.md",
    "docs/research/2026-09-28-220-1201-deep-review.md",
    "docs/research/2026-09-28-fc0-u71-deep-review.md",
    "docs/research/2026-09-28-ex267-deep-review.md",
    "docs/research/2026-09-28-ex378-deep-review.md",
    "docs/research/2026-09-28-ex294-deep-review.md",
    "docs/research/2026-09-28-ex280-deep-review.md",
    "docs/research/2026-09-28-ex200-deep-review.md",
    "docs/research/2026-09-28-databricks-associate-developer-apache-spark-deep-review.md",
    "docs/research/2026-09-28-databricks-generative-ai-engineer-associate-deep-review.md",
    "docs/research/2026-09-28-databricks-machine-learning-professional-deep-review.md",
    "docs/research/2026-09-28-databricks-machine-learning-associate-deep-review.md",
    "docs/research/2026-09-28-databricks-data-engineer-professional-deep-review.md",
    "docs/research/2026-09-28-databricks-data-engineer-associate-deep-review.md",
    "docs/research/2026-09-28-databricks-data-analyst-associate-deep-review.md",
    "docs/research/2026-09-28-vault-operations-professional-deep-review.md",
    "docs/research/2026-09-28-vault-associate-003-deep-review.md",
    "docs/research/2026-09-28-terraform-authoring-operations-professional-deep-review.md",
    "docs/research/2026-09-28-terraform-associate-004-deep-review.md",
    "docs/research/2026-09-28-scs-c03-deep-review.md",
    "docs/research/2026-09-28-aip-c01-deep-review.md",
    "docs/research/2026-09-28-dop-c02-deep-review.md",
    "docs/research/2026-09-28-saa-c03-deep-review.md",
    "docs/research/2026-09-28-dea-c01-deep-review.md",
    "docs/research/2026-09-28-soa-c03-deep-review.md",
    "docs/research/2026-09-28-aif-c01-deep-review.md",
    "docs/research/2026-09-28-clf-c02-deep-review.md",
    "docs/research/2026-09-28-ans-c01-deep-review.md",
    "docs/research/2026-09-28-sap-c02-deep-review.md",
    "docs/research/2026-09-28-dva-c02-deep-review.md",
    "docs/research/2026-09-28-aib-c01-deep-review.md",
    "docs/research/2026-09-28-mla-c02-deep-review.md",
    "docs/research/2026-09-28-mla-c01-deep-review.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "THIRD-PARTY-NOTICES.md",
    "docs/ABOUT.md",
    "docs/ACCESSIBILITY.md",
    "docs/AI-AUDIT.md",
    "docs/ARCHITECTURE.md",
    "docs/AUTOMATION.md",
    "docs/NOTIFICATION-PILOT.md",
    "docs/MICROSOFT-REVIEW-STATUS.md",
    "docs/research/2026-12-20-microsoft-development.md",
    "docs/research/2026-12-20-microsoft-next.md",
    "docs/research/2026-12-20-microsoft-fabric-business.md",
    "docs/research/2026-12-20-azure-ai.md",
    "docs/research/2026-12-31-ab-900-scope-and-practice-refresh.md",
    "docs/research/2026-12-20-data-dynamics.md",
    "docs/research/2026-12-20-office-teams.md",
    "ADLC_Docs/operations/2026-12-20-microsoft-development.json",
    "ADLC_Docs/operations/2026-12-20-microsoft-next.json",
    "ADLC_Docs/operations/2026-12-20-microsoft-fabric-business.json",
    "ADLC_Docs/operations/2026-12-20-azure-ai.json",
    "ADLC_Docs/operations/2026-12-20-data-dynamics.json",
    "ADLC_Docs/operations/2026-12-20-office-teams.json",
    "docs/research/2026-12-20-reconciliation.md",
    "docs/research/2026-12-20-reconciliation.json",
    "docs/BACKLOG.md",
    "docs/CONTENT-POLICY.md",
    "docs/GUIDE-QUALITY-STANDARD.md",
    "docs/LEARNING-RESOURCES.md",
    "docs/VOUCHER-OPPORTUNITIES.md",
    "docs/LAB-VALIDATION.md",
    "docs/labs/ab-100.md",
    "docs/labs/ai-103.md",
    "docs/labs/gh-300.md",
    "docs/learning-journeys/README.md",
    "docs/learning-journeys/identity-security.md",
    "docs/learning-journeys/data-security.md",
    "docs/learning-journeys/sentinel.md",
    "docs/learning-journeys/copilot-studio.md",
    "docs/learning-journeys/foundry.md",
    "docs/learning-journeys/frontier-transformation-engineer.md",
    "docs/partner-ai/README.md",
    "docs/references/README.md",
    "docs/PROJECT-BRIEF.md",
    "docs/PUBLISHING.md",
    "docs/ROADMAP.md",
    "docs/research/2026-09-17-certification-discovery.md",
    "docs/research/2026-09-17-catalog-audit.md",
    "docs/research/2026-09-17-catalog-follow-up.md",
    "docs/research/2026-09-17-exam-validation.md",
    "docs/research/2026-09-27-repository-maintenance.md",
    "docs/research/2026-09-27-ab-100-deep-review.md",
    "docs/research/2026-09-27-gh-300-ai-103-deep-review.md",
    "docs/research/2026-09-27-az-800-deep-review.md",
    "docs/research/2026-09-27-az-801-deep-review.md",
    "docs/research/2026-09-27-az-802-deep-review.md",
    "docs/research/2026-09-27-dp-420-deep-review.md",
    "docs/research/2026-09-27-ab-900-deep-review.md",
    "docs/research/2026-09-27-sc-401-deep-review.md",
    "docs/research/2026-09-27-pl-400-deep-review.md",
    "docs/research/2026-09-27-dp-600-deep-review.md",
    "docs/research/2026-09-27-dp-700-deep-review.md",
    "docs/research/2026-09-27-pl-300-deep-review.md",
    "docs/research/2026-09-27-dp-750-deep-review.md",
    "docs/research/2026-09-27-dp-800-deep-review.md",
    "docs/research/2026-09-27-ab-730-deep-review.md",
    "docs/research/2026-09-27-mb-330-deep-review.md",
    "docs/research/2026-09-27-sc-100-deep-review.md",
    "docs/research/2026-09-27-sc-200-deep-review.md",
    "docs/research/2026-09-27-sc-900-deep-review.md",
    "docs/research/2026-09-27-dp-300-deep-review.md",
    "docs/research/2026-09-27-md-102-deep-review.md",
    "docs/research/2026-09-28-ms-102-deep-review.md",
    "docs/research/2026-09-28-sc-300-deep-review.md",
    "docs/research/2026-09-28-ms-700-deep-review.md",
    "docs/research/2026-09-28-ms-721-deep-review.md",
    "docs/research/2026-09-28-ab-210-deep-review.md",
    "docs/research/2026-09-28-ab-650-deep-review.md",
    "docs/research/2026-09-28-ai-500-deep-review.md",
    "docs/research/2026-09-28-ab-250-deep-review.md",
    "docs/research/2026-09-28-ab-410-deep-review.md",
    "docs/research/2026-09-28-ab-620-deep-review.md",
    "docs/research/2026-09-28-ab-731-deep-review.md",
    "docs/research/2026-09-28-ai-200-deep-review.md",
    "docs/research/2026-09-28-ai-300-deep-review.md",
    "docs/research/2026-09-28-ai-901-deep-review.md",
    "docs/research/2026-09-28-az-104-deep-review.md",
    "docs/research/2026-09-28-az-120-deep-review.md",
    "docs/research/2026-09-28-az-140-deep-review.md",
    "docs/research/2026-09-28-az-305-deep-review.md",
    "docs/research/2026-09-28-az-400-deep-review.md",
    "docs/research/2026-09-28-az-700-deep-review.md",
    "docs/research/2026-09-28-az-900-deep-review.md",
    "docs/research/2026-09-28-dp-900-deep-review.md",
    "docs/research/2026-09-28-mb-230-deep-review.md",
    "docs/research/2026-09-28-mb-310-deep-review.md",
    "docs/research/2026-09-28-mb-500-deep-review.md",
    "docs/research/2026-09-28-mb-800-deep-review.md",
    "docs/research/2026-09-28-mb-820-deep-review.md",
    "docs/research/2026-09-28-pl-900-deep-review.md",
    "docs/research/2026-09-28-sc-500-deep-review.md",
    "docs/research/2026-09-28-mo-110-deep-review.md",
    "docs/research/2026-09-28-mo-111-deep-review.md",
    "docs/research/2026-09-28-mo-210-deep-review.md",
    "docs/research/2026-09-28-mo-211-deep-review.md",
    "docs/research/2026-09-28-mo-310-deep-review.md",
    "docs/research/2026-09-28-microsoft-followup.md",
    "docs/research/2026-09-28-microsoft-blocker-followup.md",
    "docs/SSH-DIRECT-EVIDENCE.md",
    "docs/SOURCE-INTAKE.md",
    "docs/SOURCE-FRESHNESS.md",
    "docs/SOURCE-QUALITY.md",
    "docs/SOURCE-VALIDATION.md",
    "docs/research/2026-11-23-discovery-triage.json",
    "docs/research/2026-11-23-source-rechecks.json",
    "docs/research/2026-11-23-library-refresh-evidence.json",
    "docs/research/2026-11-23-library-refresh.md",
    "docs/research/2026-11-23-refresh-27-evidence.json",
    "docs/research/2026-11-23-refresh-27.md",
    "docs/research/2026-11-23-refresh-26-evidence.json",
    "docs/research/2026-11-23-refresh-26.md",
    "docs/research/2026-11-23-refresh-25-evidence.json",
    "docs/research/2026-11-23-refresh-25.md",
    "docs/research/2026-11-23-refresh-24-evidence.json",
    "docs/research/2026-11-23-refresh-24.md",
    "docs/research/2026-11-23-refresh-23-evidence.json",
    "docs/research/2026-11-23-refresh-23.md",
    "docs/research/2026-11-23-refresh-22-evidence.json",
    "docs/research/2026-11-23-refresh-22.md",
    "docs/research/2026-11-23-refresh-21-evidence.json",
    "docs/research/2026-11-23-refresh-21.md",
    "docs/research/2026-11-23-refresh-20-evidence.json",
    "docs/research/2026-11-23-refresh-20.md",
    "docs/research/2026-11-23-refresh-19-evidence.json",
    "docs/research/2026-11-23-refresh-19.md",
    "docs/research/2026-11-23-refresh-18-evidence.json",
    "docs/research/2026-11-23-refresh-18.md",
    "docs/research/2026-11-23-refresh-17-evidence.json",
    "docs/research/2026-11-23-refresh-17.md",
    "docs/research/2026-11-23-refresh-16-evidence.json",
    "docs/research/2026-11-23-refresh-16.md",
    "docs/research/2026-11-23-refresh-15-evidence.json",
    "docs/research/2026-11-23-refresh-15.md",
    "docs/research/2026-11-23-refresh-14-evidence.json",
    "docs/research/2026-11-23-refresh-14.md",
    "docs/research/2026-11-23-refresh-13-evidence.json",
    "docs/research/2026-11-23-refresh-13.md",
    "docs/research/2026-11-23-refresh-12-evidence.json",
    "docs/research/2026-11-23-refresh-12.md",
    "docs/research/2026-11-23-refresh-11-evidence.json",
    "docs/research/2026-11-23-refresh-11.md",
    "docs/research/2026-11-23-refresh-10-evidence.json",
    "docs/research/2026-11-23-refresh-10.md",
    "docs/research/2026-11-23-refresh-09-evidence.json",
    "docs/research/2026-11-23-refresh-09.md",
    "docs/research/2026-11-23-refresh-08-evidence.json",
    "docs/research/2026-11-23-refresh-08.md",
    "docs/research/2026-11-23-refresh-07-evidence.json",
    "docs/research/2026-11-23-refresh-07.md",
    "docs/research/2026-11-23-refresh-06-evidence.json",
    "docs/research/2026-11-23-refresh-06.md",
    "docs/research/2026-11-23-refresh-05-evidence.json",
    "docs/research/2026-11-23-refresh-05.md",
    "docs/research/2026-11-23-refresh-04-evidence.json",
    "docs/research/2026-11-23-refresh-04.md",
    "docs/research/2026-11-23-refresh-03-evidence.json",
    "docs/research/2026-11-23-refresh-03.md",
    "docs/research/2026-11-23-microsoft-editions-evidence.json",
    "docs/research/2026-11-23-microsoft-editions.md",
    "docs/research/2026-11-23-microsoft-application-refresh.md",
    "docs/research/2026-11-23-microsoft-application-refresh-evidence.json",
)

PROJECT_NAV = (
    ("About this project", "docs/ABOUT.md"),
    ("Changelog", "CHANGELOG.md"),
    ("Project brief", "docs/PROJECT-BRIEF.md"),
    ("Content and exam integrity", "docs/CONTENT-POLICY.md"),
    ("Source quality", "docs/SOURCE-QUALITY.md"),
    ("Source validation", "docs/SOURCE-VALIDATION.md"),
    ("Independent AI audits", "docs/AI-AUDIT.md"),
    ("Official-source freshness", "docs/SOURCE-FRESHNESS.md"),
    ("SSH Direct evidence", "docs/SSH-DIRECT-EVIDENCE.md"),
    ("Add a source", "docs/SOURCE-INTAKE.md"),
    ("Guide quality standard", "docs/GUIDE-QUALITY-STANDARD.md"),
    ("Runnable learning labs", "docs/LAB-VALIDATION.md"),
    ("Accessibility", "docs/ACCESSIBILITY.md"),
    ("Architecture", "docs/ARCHITECTURE.md"),
    ("Automation", "docs/AUTOMATION.md"),
    ("Study guides, visuals, and podcasts", "docs/STUDY-PRODUCTION.md"),
    ("Podcast archive", "examples/podcasts/README.md"),
    ("Microsoft review progress", "docs/MICROSOFT-REVIEW-STATUS.md"),
    ("Roadmap", "docs/ROADMAP.md"),
    ("Guide backlog", "docs/BACKLOG.md"),
    ("Publishing", "docs/PUBLISHING.md"),
)

REVIEW_LABELS = {
    "ai-generated-draft": "Published draft",
    "source-validated": "Sources + objectives checked",
    "community-reviewed": "Community reviewed",
    "review-required": "Review required",
    "retired": "Retired",
}

LEVEL_GROUPS = (
    (
        "beginner",
        "Beginner and foundational",
        "Start here for foundational vocabulary, concepts, and low-prerequisite certifications.",
    ),
    (
        "intermediate",
        "Intermediate, associate, and specialty",
        "Role-based and specialty guides that assume practical product or platform experience.",
    ),
    (
        "expert",
        "Expert and professional",
        "Advanced architecture, leadership, and professional certifications for experienced practitioners.",
    ),
)
LEVEL_LABELS = {
    "beginner": "Beginner",
    "intermediate": "Intermediate",
    "expert": "Expert",
}
LEVEL_ORDER = {level: index for index, (level, _, _) in enumerate(LEVEL_GROUPS)}

REPOSITORY_URL = "https://github.com/cterpening/certification-study-library"

def is_accreditation(item):
    return item.get("reference", {}).get("kind") == "accreditation"


def attach_references(vendors, certifications):
    """Use the inventory for titles, access rules and official credential links."""
    by_id = {vendor["id"]: vendor for vendor in vendors}
    for item in certifications:
        if "reference" in item:
            by_id[item["vendor_id"]].setdefault("references", []).append(item)
    for vendor in vendors:
        vendor["courses"] = COURSE_PAGES.get(vendor["id"], ())
        vendor["study_companions"] = STUDY_COMPANION_PAGES.get(vendor["id"], ())


def reference_path(ref):
    return f"docs/{ref.get('section', 'partner-ai')}/{ref['slug']}"


def reference_documents(vendors):
    for vendor in vendors:
        for item in vendor.get("references", []):
            yield reference_path(item["reference"]) + ".md"
        for _, slug, _ in vendor.get("courses", ()):
            yield f"docs/partner-ai/{slug}.md"
        for _, slug in vendor.get("study_companions", ()):
            yield f"docs/partner-ai/{slug}.md"


def read_json(path: Path) -> dict[str, object]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return data


def vendor_name(vendor_id: str, vendors: list[dict[str, object]] | None = None) -> str:
    """Resolve a provider label from the vendor catalog."""

    for vendor in vendors or []:
        if vendor.get("id") == vendor_id:
            return str(vendor["name"])
    return vendor_id.replace("-", " ").title()


def natural_sort_key(value: str) -> tuple[tuple[int, object], ...]:
    """Sort codes alphabetically while treating numeric components as numbers."""

    return tuple(
        (1, int(part)) if part.isdigit() else (0, part.casefold())
        for part in re.split(r"(\d+)", value)
        if part
    )


def exam_sort_key(exam: dict[str, object]) -> tuple[object, ...]:
    """Order exams by editorial level, natural exam code, then title."""

    level = str(exam["level"])
    return (
        LEVEL_ORDER[level],
        natural_sort_key(str(exam["code"])),
        str(exam["title"]).casefold(),
    )


def visible_vendors(
    exams: list[dict[str, object]],
    vendors: list[dict[str, object]] | None = None,
) -> list[dict[str, object]]:
    """Return catalog-ordered providers that have published guides or references."""

    used_ids = {str(exam["vendor_id"]) for exam in exams}
    if vendors is None:
        ordered_ids = list(dict.fromkeys(str(exam["vendor_id"]) for exam in exams))
        return [{"id": item, "name": vendor_name(item)} for item in ordered_ids]
    return [vendor for vendor in vendors if str(vendor.get("id")) in used_ids or vendor.get("references") or vendor.get("courses") or vendor.get("paths")]


def yaml_string(value: str) -> str:
    """Return a JSON-quoted string, which is also valid YAML."""

    return json.dumps(value, ensure_ascii=False)


def markdown_slug(value: str) -> str:
    """Approximate Python-Markdown heading IDs for generated guide links."""

    slug = re.sub(r"[^\w\- ]", "", value, flags=re.UNICODE).strip().lower()
    return re.sub(r"[\s\-]+", "-", slug)


def extract_domain_rows(markdown: str) -> list[tuple[str, str]]:
    """Extract the first objective/domain table with weights or an unweighted label."""

    lines = markdown.splitlines()
    for index, line in enumerate(lines):
        if not re.match(r"^#{2,3}\s+.*(?:domain|objective).*(?:map|coverage)", line, re.I):
            continue
        rows: list[tuple[str, str]] = []
        for candidate in lines[index + 1 : index + 24]:
            if not candidate.startswith("|"):
                if rows:
                    break
                continue
            cells = [cell.strip() for cell in candidate.strip("|").split("|")]
            if len(cells) < 2 or not (
                re.search(r"\d+\s*[–-]\s*\d+%", cells[1])
                or cells[1].casefold() in {"not published", "unweighted"}
            ):
                continue
            rows.append((cells[0], cells[1]))
        if rows:
            return rows
    return []


def find_first_lab(markdown: str) -> tuple[str, str] | None:
    """Return the first useful lab heading and its generated anchor."""

    fallback: tuple[str, str] | None = None
    for line in markdown.splitlines():
        match = re.match(r"^#{1,3}\s+(.+)$", line)
        if not match or not re.search(r"\b(?:lab|exercise)\b", match.group(1), re.I):
            continue
        title = match.group(1).strip()
        explicit_anchor = re.search(r"\s+\{#([A-Za-z0-9_.:-]+)\}\s*$", title)
        if explicit_anchor:
            anchor = explicit_anchor.group(1)
            title = title[: explicit_anchor.start()].rstrip()
        else:
            anchor = markdown_slug(title)
        item = (title, anchor)
        if re.search(r"\b(?:lab|exercise)\s+\d+", title, re.I):
            return item
        fallback = fallback or item
    return fallback


def active_reading_estimate(markdown: str) -> str:
    """Estimate guide-only active technical reading at 90–130 words per minute."""

    body = re.sub(r"^---.*?---", "", markdown, count=1, flags=re.S)
    words = len(re.findall(r"\b[\w'-]+\b", body))
    low_minutes = max(15, round(words / 130 / 15) * 15)
    high_minutes = max(low_minutes + 15, round(words / 90 / 15) * 15)

    def format_minutes(minutes: int) -> str:
        hours, remainder = divmod(minutes, 60)
        if not hours:
            return f"{remainder} min"
        if not remainder:
            return f"{hours} hr"
        return f"{hours} hr {remainder} min"

    return f"{format_minutes(low_minutes)}–{format_minutes(high_minutes)}"


def render_guide_start(exam: dict[str, object], markdown: str) -> str:
    code = str(exam["code"])
    domains = extract_domain_rows(markdown)
    domain_items = "".join(
        f"<li><span>{escape(name)}</span><strong>{escape(weight)}</strong></li>"
        for name, weight in domains
    )
    if not domain_items:
        domain_items = "<li><span>See the objective map in this guide</span></li>"
    lab = find_first_lab(markdown)
    first_lab = (
        f'<a href="#{escape(lab[1], quote=True)}">{escape(lab[0])}</a>'
        if lab
        else "Use the first hands-on exercise in the guide"
    )
    issue_query = urlencode(
        {
            "template": "content-correction.yml",
            "title": f"[{code} content correction]: ",
        }
    )
    issue_url = f"{REPOSITORY_URL}/issues/new?{issue_query}"
    review_status = "retired" if exam.get("status") == "retired" else str(exam["review_status"])
    review_label = REVIEW_LABELS.get(review_status, review_status)
    if exam.get("status") == "announced":
        review_label = "Announced · " + review_label
    if exam.get("status") == "legacy":
        review_label = "Legacy · " + review_label
    review_detail = (
        f' <a href="../../review-queue/#{code.lower()}">See follow-up</a>'
        if exam["review_status"] == "review-required" else ""
    )
    terms_link = (
        ' Review the <a href="#key-terms-and-phrases">key terms and phrases</a>.'
        if re.search(r"^## Key terms and phrases$", markdown, re.M)
        else ""
    )

    checked_label = "Latest recorded blueprint check" if exam.get("vendor_id") in CLEANUP_VENDORS else "Blueprint checked"
    checked_date = str(exam["blueprint_last_checked"])
    status_checked = str(exam.get("upcoming_change_checked") or "")
    if status_checked > checked_date:
        checked_label = "Latest exam-status check"
        checked_date = status_checked

    return f"""<section class="guide-start" aria-labelledby="guide-start-heading">
  <div class="guide-start__heading">
    <div>
      <p class="page-eyebrow">Study guide at a glance</p>
      <h2 id="guide-start-heading">Start here</h2>
    </div>
    <a class="guide-start__report" href="{escape(issue_url, quote=True)}">Report an issue with {escape(code)}</a>
  </div>
  <div class="guide-start__facts">
    <div><span>{checked_label}</span><strong>{escape(checked_date)}</strong></div>
    <div><span>Review state</span><strong>{escape(review_label)}</strong>{review_detail}</div>
    <div><span>Guide-only active reading</span><strong>{escape(active_reading_estimate(markdown))}</strong></div>
  </div>
  <p><strong>Prerequisites:</strong> {escape(str(exam['study_prerequisites']))}</p>
  <div class="guide-start__paths">
    <div><strong>Exam essentials</strong><span>Read the objective map, key distinctions, and readiness checklist.{terms_link}</span></div>
    <div><strong>Deep understanding</strong><span>Work through every domain, including decisions, failure modes, and related items.</span></div>
    <div><strong>Hands-on labs</strong><span>Begin with {first_lab}, then use the remaining labs to produce evidence you can inspect and explain.</span></div>
  </div>
  <details class="guide-start__domains">
    <summary>Official objective domains</summary>
    <ul>{domain_items}</ul>
  </details>
  <p class="guide-start__estimate">The active-reading range uses 90–130 words per minute for technical material. Labs, troubleshooting, note-taking, spaced review, and prerequisite gaps add time; it is not a total preparation promise.</p>
</section>"""


def render_ab100_knowledge_checks(markdown: str) -> str:
    """Pair the existing AB-100 numbered checks with their exact answer rows.

    Leave the source and evidence unchanged. If the structure changes, keep
    the complete original section rather than guessing at question/answer pairs.
    """
    match = re.search(
        r"(?ms)^### Knowledge checks\n\n(.*?)^### Answer checkpoints\n\n"
        r"(.*?)^### Distinctions to explain without notes$",
        markdown,
    )
    if not match:
        return markdown

    question_text, answer_text = match.groups()
    question_block, separator, instructions = question_text.partition(
        "\nFor each answer,"
    )
    if not separator:
        return markdown
    questions = re.findall(r"(?m)^(\d+)\. (.+)$", question_block)
    if any(line.strip() and not re.fullmatch(r"\d+\. .+", line)
           for line in question_block.splitlines()):
        return markdown

    intro, separator, rest = answer_text.partition(
        "| Check | A defensible answer must include |\n|---|---|\n"
    )
    if not separator:
        return markdown
    answer_table, separator, closing = rest.partition("\n\n")
    if not separator:
        return markdown
    answers = re.findall(r"(?m)^\| (\d+) \| (.+?) \|$", answer_table)
    if len(answers) != len(answer_table.splitlines()):
        return markdown
    expected = [str(i) for i in range(1, len(questions) + 1)]
    if not expected or [n for n, _ in questions] != expected or [n for n, _ in answers] != expected:
        return markdown

    parts = [
        "### Knowledge checks",
        "Read each question, think through your answer, then select **Show answer** to compare.",
        "For each answer," + instructions.strip("\n"),
        '<a id="answer-checkpoints"></a>',
        intro.strip().replace("questions above.", "questions."),
    ]
    for (n, question), (_, answer) in zip(questions, answers):
        parts.extend([
            f"**{n}.** {question}",
            f'??? question "Show answer for question {n}"\n    {answer}',
        ])
    parts.extend([closing.strip(), "### Distinctions to explain without notes"])
    return markdown[:match.start()] + "\n\n".join(parts) + markdown[match.end():]


def prepare_guide_markdown(markdown: str, exam: dict[str, object],
                           voucher_notices: list[dict] | None = None,
                           intro_cleanup: dict | None = None) -> str:
    """Add generated discovery metadata and navigation to a published guide copy."""

    original_markdown = markdown
    markdown = clean_intro(markdown, exam, intro_cleanup or {})
    lines = markdown.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError(f"Guide {exam['code']} is missing front matter")
    try:
        front_matter_end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError(f"Guide {exam['code']} has unclosed front matter") from exc
    description = (
        f"Independent {exam['code']} {exam['title']} study guide with objective "
        "mapping, explanations, labs, readiness checks, and public learning sources."
    )
    lines.insert(front_matter_end, f"description: {yaml_string(description)}")
    markdown = "\n".join(lines) + "\n"
    disclosure = re.search(
        r"^> \*\*Independent AI-assisted resource[^\n]*\n", markdown, re.M
    )
    if not disclosure:
        raise ValueError(f"Guide {exam['code']} is missing its visible disclosure")
    insertion = disclosure.end()
    notice = render_notices(exam, voucher_notices or [])
    start = (notice + "\n\n" if notice else "") + render_guide_start(exam, original_markdown)
    markdown = markdown[:insertion] + "\n" + start + "\n\n" + markdown[insertion:]
    # Objective-map links use stable #topic-N targets, while Markdown's
    # automatic heading slugs also include the topic title. Add explicit
    # anchors to the generated copy so those map links resolve consistently.
    markdown = re.sub(
        r"(?m)^(## Topic (\d+):)",
        lambda match: f'<a id="topic-{match.group(2)}"></a>\n{match.group(1)}',
        markdown,
    )
    if exam["code"] == "AB-100":
        markdown = render_ab100_knowledge_checks(markdown)
    elif exam.get("vendor_id") in PRIORITY_VENDORS or exam["code"] in OPT_IN_EXAMS:
        markdown = render_knowledge_checks(markdown, str(exam["code"]))
    return markdown


def ensure_public_source(root: Path, relative_path: str) -> Path:
    """Resolve an allowlisted source without permitting repository escape."""

    source = (root / relative_path).resolve()
    resolved_root = root.resolve()
    if source != resolved_root and resolved_root not in source.parents:
        raise ValueError(f"Public source escapes repository: {relative_path}")
    if not source.is_file():
        raise FileNotFoundError(f"Missing public site source: {relative_path}")
    return source


def stage_guide_diagrams(
    root: Path, docs_dir: Path, exam: dict[str, object], markdown: str
) -> list[str]:
    """Publish checked SVGs embedded on their own lines in a registered guide."""
    if "](diagrams/" not in markdown:
        return []

    exam_code = str(exam["code"]).lower()
    guide_dir = Path(str(exam["guide_path"])).parent
    context = None
    published: list[str] = []
    for line in guide_lines(markdown):
        image = re.fullmatch(r" {0,3}!\[((?:\\.|[^\[\]\\])*)\]\((diagrams/[^)]*)\)[ \t]*", line)
        if not image:
            continue
        alt, target = image.groups()
        if not alt.strip() or not re.fullmatch(
            rf"diagrams/{re.escape(exam_code)}/[a-z0-9]+(?:-[a-z0-9]+)*\.svg", target
        ):
            raise ValueError(f"Invalid diagram embed in {exam['guide_path']}: {line.strip()}")
        relative_path = (guide_dir / target).as_posix()
        if relative_path in published:
            continue
        if context is None:
            context = exam_context(exam_code, root)
        source = root / relative_path
        build_diagram(source.with_suffix(".json"), check=True, root=root, context=context)
        destination = docs_dir / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        published.append(relative_path)
    return published


def render_exam_card(
    exam: dict[str, object],
    *,
    page_prefix: str = "",
    vendors: list[dict[str, object]] | None = None,
    heading_level: int = 3,
) -> str:
    code = escape(str(exam["code"]))
    title = escape(str(exam["title"]))
    vendor_id = str(exam["vendor_id"])
    vendor = escape(vendor_name(vendor_id, vendors))
    level = str(exam["level"])
    level_label = escape(LEVEL_LABELS[level])
    guide_source_path = str(exam["guide_path"]).replace("\\", "/")
    guide_path = escape(page_prefix + guide_source_path.removesuffix(".md") + "/")
    blueprint = escape(str(exam["study_guide_url"]), quote=True)
    reviewed = escape(str(exam["blueprint_last_checked"]))
    review_date_label = "Official objectives checked"
    status_checked = str(exam.get("upcoming_change_checked") or "")
    if status_checked > str(exam["blueprint_last_checked"]):
        reviewed = escape(status_checked)
        review_date_label = "Exam status checked"
    review_status = "retired" if exam.get("status") == "retired" else str(exam["review_status"])
    review_label = escape(REVIEW_LABELS.get(review_status, review_status))
    if exam.get("status") == "announced":
        review_label = "Announced · " + review_label
    if exam.get("status") == "legacy":
        review_label = "Legacy · " + review_label
    review_class = escape(review_status)
    change_status = str(exam["upcoming_change_status"])
    change_label = {
        "none-announced": "No change announced",
        "unverified": "Change status unverified",
        "scheduled": "Change scheduled",
        "retirement-announced": "Retirement announced",
    }.get(change_status, change_status.replace("-", " ").title())

    return f"""<article class="exam-card">
  <div class="exam-card__topline">
    <span class="exam-code">{code}</span>
    <span class="exam-card__tags">
      <span class="level-tag level-tag--{escape(level)}">{level_label}</span>
      <span class="vendor-tag vendor-tag--{escape(vendor_id)}">{vendor}</span>
    </span>
  </div>
  <h{heading_level} class="exam-card__title"><a href="{guide_path}">{title}</a></h{heading_level}>
  <div class="exam-card__meta">
    <span class="review-badge review-badge--{review_class}">{review_label}</span>
    <span>{escape(change_label)}</span>
  </div>
  <p class="exam-card__date">{review_date_label} {reviewed}</p>
  <div class="exam-card__actions">
    <a class="exam-card__primary" href="{guide_path}">Open guide</a>
    <a href="{blueprint}" target="_blank" rel="noopener">Official blueprint ↗</a>
  </div>
</article>"""


def render_exam_groups(
    exams: list[dict[str, object]],
    *,
    page_prefix: str,
    heading_level: int,
    vendors: list[dict[str, object]] | None = None,
) -> str:
    """Render consistently ordered level groups for any guide listing."""

    sections: list[str] = []
    marker = "#" * heading_level
    for level, label, description in LEVEL_GROUPS:
        level_exams = sorted(
            (exam for exam in exams if exam["level"] == level),
            key=exam_sort_key,
        )
        if not level_exams:
            continue
        cards = "\n".join(
            render_exam_card(
                exam,
                page_prefix=page_prefix,
                vendors=vendors,
                heading_level=heading_level + 1,
            )
            for exam in level_exams
        )
        sections.append(
            f"""{marker} {label}

<p class="level-intro">{description}</p>

<div class="exam-grid">
{cards}
</div>"""
        )
    return "\n\n".join(sections)


def render_collection_card(
    collection: dict[str, object],
    *,
    page_prefix: str = "collections/",
    exams_by_code: dict[str, dict[str, object]] | None = None,
) -> str:
    collection_id = escape(str(collection["id"]), quote=True)
    title = escape(str(collection["title"]))
    summary = escape(str(collection["summary"]))
    exam_codes = collection["exam_codes"]
    if not isinstance(exam_codes, list):
        raise ValueError(f"Collection {collection_id} needs an exam_codes array")
    display_codes = [str(code) for code in exam_codes]
    if exams_by_code is not None:
        display_codes.sort(key=lambda code: exam_sort_key(exams_by_code[code]))
    else:
        display_codes.sort(key=natural_sort_key)
    codes = " · ".join(escape(code) for code in display_codes)

    return f"""<a class="collection-card collection-card--{collection_id}" href="{page_prefix}{collection_id}/">
  <span class="collection-card__count">{len(exam_codes)} guides</span>
  <strong>{title}</strong>
  <span class="collection-card__summary">{summary}</span>
  <span class="collection-card__codes">{codes}</span>
</a>"""


def render_homepage(
    template: str,
    exams: list[dict[str, object]],
    collections: list[dict[str, object]],
    source_count: int,
    vendors: list[dict[str, object]] | None = None,
    credential_count: int = 0,
) -> str:
    grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
    for exam in exams:
        grouped[str(exam["vendor_id"])].append(exam)

    track_cards: list[str] = []
    nav_vendors = sorted(
        visible_vendors(exams, vendors),
        key=lambda vendor_record: str(vendor_record["name"]).casefold(),
    )
    for vendor_record in nav_vendors:
        vendor_id = str(vendor_record["id"])
        vendor_exams = grouped.get(vendor_id, [])
        label = str(vendor_record["name"])
        codes = " · ".join(
            escape(str(exam["code"]))
            for exam in sorted(vendor_exams, key=exam_sort_key)
        )
        summary = []
        if vendor_exams:
            summary.append(f"{len(vendor_exams)} guides · {codes}")
        if paths := vendor_record.get("paths"):
            summary.append(f"{len(paths['items'])} catalog listings")
        references = vendor_record.get("references", [])
        if references:
            accreditation_count = sum(map(is_accreditation, references))
            cert_count = len(references) - accreditation_count
            if cert_count and not vendor_record.get("paths"):
                summary.append(f"{cert_count} certification reference" + ("s" if cert_count != 1 else ""))
            if accreditation_count:
                summary.append(f"{accreditation_count} partner accreditation" + ("s" if accreditation_count != 1 else ""))
                summary.extend(escape(item["title"].removesuffix(" accreditation"))
                               for item in references if is_accreditation(item))
            summary.extend(escape(item["exam_code"]) for item in references
                           if not item["reference"].get("library_key"))
        if vendor_record.get("courses"):
            summary.append("Public courses")
        track_cards.append(
            f"""<a class="track-card track-card--{vendor_id}" href="exams/{vendor_id}/">
  <span class="track-card__eyebrow">Browse by provider</span>
  <strong>{escape(label)}</strong>
  <span>{" · ".join(summary)}</span>
</a>"""
        )

    tracked_snapshot_paths: set[str] | None = None
    try:
        tracked = subprocess.run(
            ["git", "ls-files", "--", "data/objective-snapshots"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        tracked_snapshot_paths = set(tracked.stdout.splitlines())
    except (OSError, subprocess.CalledProcessError):
        # A source archive without Git metadata can still be built from its files.
        tracked_snapshot_paths = None
    monitored_guide_count = sum(
        (
            f"data/objective-snapshots/{str(exam['code']).lower()}-official-objectives.txt" in tracked_snapshot_paths
            if tracked_snapshot_paths is not None
            else (ROOT / "data/objective-snapshots" / f"{str(exam['code']).lower()}-official-objectives.txt").is_file()
        )
        for exam in exams
    )
    exams_by_code = {str(exam["code"]): exam for exam in exams}
    collection_cards = "\n".join(
        render_collection_card(collection, exams_by_code=exams_by_code)
        for collection in collections
    )
    return (
        template.replace("{{GUIDE_COUNT}}", str(len(exams)))
        .replace("{{CREDENTIAL_COUNT}}", str(credential_count))
        .replace("{{SOURCE_COUNT}}", str(source_count))
        .replace("{{MONITORED_GUIDE_COUNT}}", str(monitored_guide_count))
        .replace("{{TRACK_CARDS}}", "\n".join(track_cards))
        .replace("{{COLLECTION_CARDS}}", collection_cards)
        .replace("{{GENERATED_DATE}}", date.today().isoformat())
    )


def render_reference_groups(vendor, prefix, heading_level):
    """Use the same card layout as guides without implying a blueprint review."""
    def card(title, path, label, access, official=None):
        href = f"{prefix}{path}/"
        heading = heading_level + 1
        action = "Open reference" if official else "Explore course options"
        listing = f'<a href="{escape(official)}">Official listing ↗</a>' if official else ""
        return f"""<article class="exam-card">
  <div class="exam-card__topline">
    <span class="exam-code">{escape(label)}</span>
    <span class="vendor-tag vendor-tag--{escape(vendor['id'])}">{escape(vendor['name'])}</span>
  </div>
  <h{heading} class="exam-card__title"><a href="{href}">{escape(title)}</a></h{heading}>
  <div class="exam-card__meta"><span>{escape(access)}</span></div>
  <div class="exam-card__actions">
    <a class="exam-card__primary" href="{href}">{action}</a>
    {listing}
  </div>
</article>"""

    references = []
    accreditations = []
    for item in vendor.get("references", []):
        ref = item["reference"]
        label = "Reference" if ref.get("library_key") else item["exam_code"]
        group = accreditations if is_accreditation(item) else references
        group.append(card(item["title"], reference_path(ref), label, ref["access"], item["official_url"]))
    courses = [card(title, f"docs/partner-ai/{slug}", "Course completion", access)
               for title, slug, access in vendor.get("courses", ())]
    companions = [card(title, f"docs/partner-ai/{slug}", "Study companion", "Independent AI-assisted practice")
                  for title, slug in vendor.get("study_companions", ())]
    sections = []
    for title, cards in [
        ("Certification references", references),
        ("Partner accreditations", accreditations),
        ("Public courses", courses),
        ("Independent study companions", companions),
    ]:
        if cards:
            sections.append(f"""{'#' * heading_level} {title}

<div class="exam-grid">
{chr(10).join(cards)}
</div>""")
    return "\n\n".join(sections)


def render_catalog(
    exams: list[dict[str, object]],
    vendors: list[dict[str, object]] | None = None,
) -> str:
    grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
    for exam in exams:
        grouped[str(exam["vendor_id"])].append(exam)

    sections: list[str] = []
    nav_vendors = sorted(
        visible_vendors(exams, vendors),
        key=lambda vendor_record: str(vendor_record["name"]).casefold(),
    )
    for vendor_record in nav_vendors:
        vendor_id = str(vendor_record["id"])
        vendor = str(vendor_record["name"])
        groups = render_exam_groups(
            grouped.get(vendor_id, []),
            page_prefix="../",
            heading_level=3,
            vendors=vendors,
        )
        groups += "\n\n" + render_reference_groups(vendor_record, "../", 3)
        if paths := vendor_record.get("paths"):
            groups = f"[Browse {len(paths['items'])} catalog listings]({vendor_id}.md#catalog)\n\n" + groups
        sections.append(
            f"""## {vendor} {{#{vendor_id}}}

{groups}"""
        )

    return f"""---
title: Study guide catalog
description: Browse every public-source certification study guide in the library.
hide:
  - toc
  - edit
---

# Study guide catalog

Every guide starts with the official blueprint, carries a visible review state, and links back to its canonical source. A sources-and-objectives check is an AI-assisted quality gate, not an independent human endorsement; only **Community reviewed** records a complete contributor review.

Use global search when you know the concept but not the exam. Use the vendor sections below when you want to work through one certification.

[Provider research and watchlist](../docs/references/README.md) covers certification references, partner access and programs under investigation. Public courses are listed separately within each provider.

{chr(10).join(sections)}
"""


def public_review_text(markdown):
    """Keep historical source files intact and omit pending sign-off boilerplate."""
    markdown = markdown.replace("full technical and human review pending", "full technical review pending")
    markdown = markdown.replace("A reviewed topic can still have human review pending.",
                                "A topic review covers only that topic.")
    markdown = markdown.replace("This same-context AI review leaves human review pending.",
                                "The same AI context performed this review.")
    markdown = markdown.replace("A completed AI content review does not satisfy pending human review.",
                                "AI checks cannot confer community review.")
    markdown = markdown.replace(" and pending human review", "")
    markdown = markdown.replace(" is awaiting human review", " is a draft")
    markdown = markdown.replace("Same-context AI review leaves human review pending.", "The same AI context performed this review.")
    markdown = markdown.replace("paid interiors andhuman review remain pending", "paid interiors remain pending")
    markdown = markdown.replace("Full technical and human review remain pending", "Full technical review remains pending")
    markdown = re.sub(r"; independent\s+and\s+human reviews? remain pending", "", markdown, flags=re.I)
    markdown = re.sub(r" (?:and|plus) (?:independent )?human review (remain|are) pending",
                      r" \1 pending", markdown, flags=re.I)
    markdown = markdown.replace("AI review retains human review as pending", "AI review covers this scope only")
    pending = r"(?:independent )?human review (?:(?:is still|is|remains|still) )?pending"
    markdown = re.sub(r"(?:[ \t][—·] |; *|,? (?:with|and) |, )" + pending, "", markdown, flags=re.I)
    return re.sub(pending + r"\. ?", "", markdown, flags=re.I)


def render_queue(exams, records):
    flagged = [x for x in exams if x["review_status"] == "review-required"]
    lines = ["# Review queue", "",
             "We revisit flagged guides against the official outline and dated evidence. "
             "Follow-up notes describe AI-assisted comparisons. They do not establish current booking, "
             "live product testing or a full validation pass.", "",
             f"[Report a correction]({REPOSITORY_URL}/issues/new/choose) · "
             "[Review labels](../docs/ABOUT.md#what-the-review-labels-mean)", ""]
    for retired, title in [(False, "Study guides"), (True, "Archive maintenance")]:
        group = [x for x in flagged if (x["status"] == "retired") == retired]
        lines.extend([f"## {title} ({len(group)})", ""])
        for exam in sorted(group, key=lambda x: (x["upcoming_change_status"] != "scheduled",
                                                 x["status"] != "changing", x["code"])):
            code = exam["code"]
            lines.extend([f"### {code} {{#{code.lower()}}}", "",
                          f"[{exam['title']}](../{exam['guide_path']}) · [Official outline]({exam['study_guide_url']})", ""])
            if code in records:
                rec = records[code]
                lines.extend([f"**Follow-up · {rec['date']}** — {rec['checked']} "
                              f"[Evidence]({REPOSITORY_URL}/blob/main/{rec['evidence']})", "",
                              f"**Next check** — {rec['remaining']}", ""])
            else:
                lines.extend(["Compare the latest issuer material with the guide and record any differences.", ""])
    return "\n".join(lines)


def render_paths(paths, exams=()):
    """Catalog rows include alternate routes and course awards outside guide counts."""
    guide_paths = {exam["code"]: exam["guide_path"] for exam in exams}
    items = paths["items"]
    lines = ["## Catalog listings {#catalog}", "",
             f"[Issuer catalog]({paths['catalog']}) · {paths['observed']} · {len(items)} listings", "",
             paths["scope"], "",
             "Identifiers may name an exam or a credential. Listed means the issuer names the route. "
             "Confirm eligibility and registration before paying.", ""]
    groups = defaultdict(list)
    for item in items:
        groups[item["group"]].append(item)
    for group, rows in groups.items():
        lines.extend([f"### {group}", "", "| Path | Identifier | Status |", "|---|---|---|"])
        for row in rows:
            status = row["status"].title()
            if row.get("guide_code") in guide_paths:
                status += f" · [Study guide](../{guide_paths[row['guide_code']]})"
            lines.append(f"| [{row['title']}]({row['url']}) | {row['code'] or '—'} | {status} |")
        lines.append("")
    if extras := paths.get("supplemental"):
        lines.extend(["### Additional catalog records", "", paths["supplemental_note"], ""])
        lines.extend(f"- [{row['title']}]({row['url']}) · {row['code']}" for row in extras)
        lines.append("")
    return "\n".join(lines)


def render_vendor_catalog(
    vendor_record: dict[str, object],
    exams: list[dict[str, object]],
    vendors: list[dict[str, object]] | None = None,
) -> str:
    vendor_id = str(vendor_record["id"])
    vendor = str(vendor_record["name"])
    groups = render_exam_groups(
        [exam for exam in exams if exam["vendor_id"] == vendor_id],
        page_prefix="../../",
        heading_level=2,
        vendors=vendors,
    )
    refs = vendor_record.get("references", [])
    only_accreditations = refs and all(map(is_accreditation, refs))
    title = f"{vendor} study guides" if groups else f"{vendor} credentials"
    intro = (
        "Guides are grouped by editorial learning level, then sorted by exam code."
        if groups else "These references cover eligibility and preparation. Full study guides are pending."
    )
    if only_accreditations and not groups:
        intro = "The partner program documents accreditation. Public individual exam registration remains unverified."
    if any(item["reference"].get("section", "partner-ai") == "partner-ai" for item in refs):
        intro += " [Compare access requirements](../docs/partner-ai/README.md)."
    groups += "\n\n" + render_reference_groups(vendor_record, "../../", 2)
    if paths := vendor_record.get("paths"):
        if not groups.strip():
            intro = "Check eligibility on the issuer’s site."
        intro += f" [Browse {len(paths['items'])} catalog listings](#catalog)."
        groups += "\n\n" + render_paths(paths, exams)
    return f"""---
title: {title}
description: Browse independent certification study resources for {vendor}.
hide:
  - toc
  - edit
---

# {title}

{intro}

{groups}
"""


def render_collections_index(
    collections: list[dict[str, object]],
    exams_by_code: dict[str, dict[str, object]] | None = None,
) -> str:
    cards = "\n".join(
        render_collection_card(
            collection,
            page_prefix="",
            exams_by_code=exams_by_code,
        )
        for collection in collections
    )
    return f"""---
title: Study collections
description: Browse certification guides by learning focus rather than exam provider.
hide:
  - toc
  - edit
---

# Study collections

Choose a broad topic or start with a [role-based scenario](#role-based-scenarios). Guides can appear in multiple collections. For partner program requirements, use the [journey checklists](../docs/learning-journeys/README.md).

## Role-based scenarios

{chr(10).join(f"- [{c['title']}]({c['id']}.md) — {c['exercise']}" for c in collections if c.get('exercise'))}

## All collections

<div class="collection-grid collection-grid--catalog">
{cards}
</div>
"""


def render_collection_page(
    collection: dict[str, object],
    exams_by_code: dict[str, dict[str, object]],
    vendors: list[dict[str, object]] | None = None,
) -> str:
    title = str(collection["title"])
    summary = str(collection["summary"])
    practice = ""
    if collection.get("exercise"):
        practice = f"**Try this scenario** — {collection['exercise']}\n\n"
    related = []
    for page in collection.get("related_pages", []):
        path = ensure_public_source(ROOT, f"docs/{page}.md")
        heading = next(line[2:] for line in path.read_text(encoding="utf-8").splitlines()
                       if line.startswith("# "))
        kind = "Partner journey" if page.startswith("learning-journeys/") else "Reference"
        related.append(f"- {kind} — [{heading}](../docs/{page}.md)")
    if related:
        practice += "## Related credentials and journeys\n\n" + "\n".join(related) + "\n\n"
    codes = collection["exam_codes"]
    if not isinstance(codes, list):
        raise ValueError(f"Collection {collection['id']} needs an exam_codes array")
    selected_exams = [exams_by_code[str(code)] for code in codes]
    groups = render_exam_groups(
        selected_exams,
        page_prefix="../../",
        heading_level=2,
        vendors=vendors,
    )
    return f"""---
title: {yaml_string(title)}
description: {yaml_string(summary)}
hide:
  - toc
  - edit
---

<p class="page-eyebrow">Editorial study collection</p>

# {title}

<p class="collection-lede">{summary}</p>

This is an independent study selection, not an official sequence. Guide counts exclude related credentials and journeys.

{practice}

{groups}

<p class="page-links"><a href="../../exams/">View every guide</a> · <a href="../">Explore other collections</a></p>
"""


def render_nav(
    exams: list[dict[str, object]],
    collections: list[dict[str, object]] | None = None,
    vendors: list[dict[str, object]] | None = None,
) -> str:
    lines = [
        "nav:",
        "  - Home: index.md",
        "  - Certification inventory: certifications/index.md",
        "  - Exam vouchers and discounts: docs/VOUCHER-OPPORTUNITIES.md",
        "  - Listen and practice: case-lessons/index.md",
        "  - Review queue: review-queue/index.md",
        "  - Provider research and watchlist: docs/references/README.md",
        "  - Study guides:",
        "      - Browse all: exams/index.md",
    ]

    nav_vendors = sorted(
        visible_vendors(exams, vendors),
        key=lambda vendor_record: str(vendor_record["name"]).casefold(),
    )
    for vendor_record in nav_vendors:
        vendor_id = str(vendor_record["id"])
        lines.append(
            f"      - {yaml_string(str(vendor_record['name']))}: exams/{vendor_id}.md"
        )

    lines.extend(
        [
            "  - Collections:",
            "      - Explore collections: collections/index.md",
        ]
    )
    for collection in collections or []:
        label = str(collection["title"])
        path = f"collections/{collection['id']}.md"
        lines.append(f"      - {yaml_string(label)}: {yaml_string(path)}")

    lines.extend(
        [
            "  - Partner learning journeys:",
            "      - Overview: docs/learning-journeys/README.md",
            "      - Frontier Transformation Engineer: docs/learning-journeys/frontier-transformation-engineer.md",
            "      - Identity Security – Project Ready: docs/learning-journeys/identity-security.md",
            "      - Data Security – Project Ready: docs/learning-journeys/data-security.md",
            "      - Microsoft Sentinel – Unified SecOps – Project Ready: docs/learning-journeys/sentinel.md",
            "      - Agentic AI Solutions with Copilot Studio – Tech Deal Ready: docs/learning-journeys/copilot-studio.md",
            "      - Agentic AI Solutions on Microsoft Foundry – Tech Deal Ready: docs/learning-journeys/foundry.md",
            "  - Places to learn: docs/LEARNING-RESOURCES.md",
            "  - Certification lifecycle: docs/CERTIFICATION-LIFECYCLE.md",
            "  - About:",
        ]
    )
    for label, path in PROJECT_NAV:
        lines.append(f"      - {yaml_string(label)}: {yaml_string(path)}")
    lines.extend(
        [
            "      - Contribute: CONTRIBUTING.md",
            "      - License: https://github.com/cterpening/certification-study-library/blob/main/LICENSE",
            "      - Third-party notices: THIRD-PARTY-NOTICES.md",
        ]
    )
    return "\n".join(lines)


def render_certification_inventory(
    certifications: list[dict[str, object]],
    exams: list[dict[str, object]],
    vendors: list[dict[str, object]],
) -> str:
    """Render every research-inventory row, with an explicit guide state."""

    guides_by_identity = {
        (str(exam["vendor_id"]), str(exam["code"])): exam for exam in exams
    }
    certifications_by_vendor: dict[str, list[dict[str, object]]] = defaultdict(list)
    for certification in certifications:
        certifications_by_vendor[str(certification["vendor_id"])].append(certification)

    vendor_order = {str(vendor["id"]): index for index, vendor in enumerate(vendors)}
    ordered_vendor_ids = sorted(
        certifications_by_vendor,
        key=lambda vendor_id: (
            vendor_order.get(vendor_id, len(vendor_order)),
            vendor_name(vendor_id, vendors).casefold(),
        ),
    )
    accreditation_count = sum(map(is_accreditation, certifications))
    status_labels = {
        "announced": "Announced",
        "availability-unverified": "Availability unverified",
        "active": "Active",
        "beta": "Beta",
        "legacy": "Legacy",
        "retirement-announced": "Retirement announced",
        "retired": "Retired",
    }
    lines = [
        "# Certification inventory",
        "",
        (
            f"This catalog lists all **{len(certifications)} entries** in the "
            "repository inventory. "
            + (f"It includes {len(certifications) - accreditation_count} certification entries and "
               f"{accreditation_count} partner accreditation" + ("s. " if accreditation_count != 1 else ". ")
               if accreditation_count else "")
            + "References provide preparation and access details. Library keys are local identifiers."
        ),
        "",
        (
            "Use the official listing to confirm current status and exam details. "
            "A published guide is linked where one exists; **Not published** "
            "means the credential is tracked in our inventory, but no full guide "
            "is currently available here. Search the page for a credential code, "
            "title, or provider."
        ),
        "",
        "For broader coverage, [browse provider catalogs](../exams/index.md). These include alternate routes, certificates and legacy listings that can overlap this inventory.", "",
        "[Browse the published study guides](../exams/index.md) · [How this inventory is maintained](../docs/CERTIFICATION-INVENTORY.md)",
        "",
    ]

    for vendor_id in ordered_vendor_ids:
        rows = sorted(
            certifications_by_vendor[vendor_id],
            key=lambda item: (
                natural_sort_key(str(item["exam_code"])),
                str(item["title"]).casefold(),
            ),
        )
        lines.extend(
            [
                f"## {vendor_name(vendor_id, vendors)}",
                "",
                "| Code | Credential | Status | Official listing | Study resource |",
                "| --- | --- | --- | --- | --- |",
            ]
        )
        for item in rows:
            identity = (vendor_id, str(item["exam_code"]))
            guide = guides_by_identity.get(identity)
            official_url = str(item["official_url"])
            status = status_labels.get(str(item["status"]), str(item["status"]))
            title = str(item["title"]).replace("|", "\\|").replace("\n", " ")
            guide_path = str(guide["guide_path"]).replace("\\", "/") if guide else ""
            guide_link = (
                f"[Open guide](../{guide_path})"
                if guide
                else "Not published"
            )
            code = item["exam_code"]
            if ref := item.get("reference"):
                if ref.get("library_key"):
                    code = f"{code} (library key)"
                status += " · " + ref["access"].replace("|", "\\|")
                link = f"[Open reference](../{reference_path(ref)}.md)"
                guide_link = f"{guide_link} · {link}" if guide else link
            lines.append(
                f"| {code} | {title} | {status} | "
                f"[Official listing](<{official_url}>) | {guide_link} |"
            )
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def prepare_site(root: Path = ROOT, build_dir: Path | None = None) -> dict[str, object]:
    root = root.resolve()
    build_dir = (build_dir or (root / ".site-build")).resolve()
    if build_dir.parent != root or build_dir.name != ".site-build":
        raise ValueError("The generated site directory must be <repository>/.site-build")

    if build_dir.exists():
        shutil.rmtree(build_dir)
    docs_dir = build_dir / "docs"
    docs_dir.mkdir(parents=True)

    exams_data = read_json(root / "config/exams.json")
    seeds_data = read_json(root / "config/certification-seeds.json")
    collections_data = read_json(root / "config/collections.json")
    sources_data = read_json(root / "data/sources.json")
    vendors_data = read_json(root / "data/vendors.json")
    raw_exams = exams_data.get("exams")
    raw_certifications = seeds_data.get("certifications")
    raw_collections = collections_data.get("collections")
    raw_sources = sources_data.get("sources")
    raw_vendors = vendors_data.get("vendors")
    if not isinstance(raw_exams, list) or not raw_exams:
        raise ValueError("config/exams.json needs a non-empty exams array")
    if not isinstance(raw_certifications, list) or not raw_certifications:
        raise ValueError(
            "config/certification-seeds.json needs a non-empty certifications array"
        )
    if not isinstance(raw_sources, list):
        raise ValueError("data/sources.json needs a sources array")
    if not isinstance(raw_collections, list) or not raw_collections:
        raise ValueError("config/collections.json needs a non-empty collections array")
    if not isinstance(raw_vendors, list) or not raw_vendors:
        raise ValueError("data/vendors.json needs a non-empty vendors array")
    exams = [exam for exam in raw_exams if isinstance(exam, dict)]
    if len(exams) != len(raw_exams):
        raise ValueError("Every exam entry must be an object")
    certifications = [item for item in raw_certifications if isinstance(item, dict)]
    if len(certifications) != len(raw_certifications):
        raise ValueError("Every certification seed must be an object")
    collections = [item for item in raw_collections if isinstance(item, dict)]
    if len(collections) != len(raw_collections):
        raise ValueError("Every collection entry must be an object")
    vendors = [item for item in raw_vendors if isinstance(item, dict)]
    if len(vendors) != len(raw_vendors):
        raise ValueError("Every vendor entry must be an object")
    exams_by_code = {str(exam["code"]): exam for exam in exams}
    for collection in collections:
        codes = collection.get("exam_codes")
        if not isinstance(codes, list) or not codes:
            raise ValueError(f"Collection {collection.get('id')} needs exam codes")
        unknown_codes = set(str(code) for code in codes).difference(exams_by_code)
        if unknown_codes:
            raise ValueError(
                f"Collection {collection.get('id')} references unknown exams: "
                + ", ".join(sorted(unknown_codes))
            )

    notices_by_exam = load_notices(root, exams)
    intro_cleanup = load_cleanup(root, exams)
    audio_codes = write_index(root, docs_dir, exams, PUBLIC_DOCUMENTS)
    published_sources: list[str] = []
    for exam in exams:
        relative_path = str(exam["guide_path"]).replace("\\", "/")
        source = ensure_public_source(root, relative_path)
        destination = docs_dir / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        guide_markdown = source.read_text(encoding="utf-8")
        destination.write_text(
            stage_case(root, docs_dir, exam, prepare_guide_markdown(guide_markdown, exam, notices_by_exam.get(str(exam["code"]), []), intro_cleanup),
                       audio_codes), encoding="utf-8"
        )
        published_sources.append(relative_path)
        published_sources.extend(stage_guide_diagrams(root, docs_dir, exam, guide_markdown))

    attach_references(vendors, certifications)
    paths = read_json(root / "config/provider-paths.json")
    for vendor in vendors:
        if vendor["id"] in paths:
            vendor["paths"] = paths[vendor["id"]]
    for relative_path in (*PUBLIC_DOCUMENTS, *reference_documents(vendors)):
        if relative_path in published_sources:
            continue
        source = ensure_public_source(root, relative_path)
        destination = docs_dir / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        published_sources.append(relative_path)

    # Let readers who land directly on a single reference find the broader catalog.
    for vendor in vendors:
        if not (catalog := vendor.get("paths")):
            continue
        for item in vendor.get("references", []):
            page = docs_dir / (reference_path(item["reference"]) + ".md")
            body = page.read_text(encoding="utf-8")
            target = f"exams/{vendor['id']}/#catalog"
            if target not in body:
                heading, rest = body.split("\n", 1)
                link = f"[Browse {len(catalog['items'])} listings for {vendor['name']}](../../exams/{vendor['id']}.md#catalog)"
                page.write_text(f"{heading}\n\n{link}\n{rest}", encoding="utf-8")

    website_dir = root / "website"
    homepage_template = (website_dir / "home.md.template").read_text(encoding="utf-8")
    homepage = render_homepage(
        homepage_template, exams, collections, len(raw_sources), vendors,
        credential_count=len(certifications),
    )
    (docs_dir / "index.md").write_text(homepage, encoding="utf-8")

    catalog_dir = docs_dir / "exams"
    catalog_dir.mkdir()
    (catalog_dir / "index.md").write_text(
        render_catalog(exams, vendors), encoding="utf-8"
    )
    for vendor_record in visible_vendors(exams, vendors):
        vendor_id = str(vendor_record["id"])
        (catalog_dir / f"{vendor_id}.md").write_text(
            render_vendor_catalog(vendor_record, exams, vendors), encoding="utf-8"
        )

    # Keep the portable inventory in sync with the exact checkout used by Pages.
    from guide_inventory import build as build_guide_inventory
    build_guide_inventory(docs_dir / "guide-inventory" / "index.html", root)

    inventory_dir = docs_dir / "certifications"
    inventory_dir.mkdir()
    (inventory_dir / "index.md").write_text(
        render_certification_inventory(certifications, exams, vendors),
        encoding="utf-8",
    )

    collections_dir = docs_dir / "collections"
    collections_dir.mkdir()
    (collections_dir / "index.md").write_text(
        render_collections_index(collections, exams_by_code), encoding="utf-8"
    )
    for collection in collections:
        (collections_dir / f"{collection['id']}.md").write_text(
            render_collection_page(collection, exams_by_code, vendors),
            encoding="utf-8",
        )

    queue_dir = docs_dir / "review-queue"
    queue_dir.mkdir()
    records = read_json(root / "data/guide-follow-ups.json")
    (queue_dir / "index.md").write_text(render_queue(exams, records), encoding="utf-8")
    for page in docs_dir.rglob("*"):
        if page.suffix not in {".md", ".svg", ".txt"}:
            continue
        source = page.read_text(encoding="utf-8")
        if "human review" in source.lower():
            page.write_text(public_review_text(source), encoding="utf-8")

    assets_source = website_dir / "assets"
    shutil.copytree(assets_source, docs_dir / "assets")

    robots_template = (website_dir / "robots.txt.template").read_text(
        encoding="utf-8"
    )
    (docs_dir / "robots.txt").write_text(robots_template, encoding="utf-8")

    overrides_source = website_dir / "overrides"
    shutil.copytree(overrides_source, build_dir / "overrides")

    config_template = (website_dir / "mkdocs.yml.template").read_text(
        encoding="utf-8"
    )
    config = config_template.replace(
        "{{SITE_NAV}}", render_nav(exams, collections, vendors)
    )
    (build_dir / "mkdocs.yml").write_text(config, encoding="utf-8")

    accreditation_count = sum(map(is_accreditation, certifications))
    manifest = {
        "generated_on": date.today().isoformat(),
        "guide_count": len(exams),
        "credential_count": len(certifications),
        "certification_count": len(certifications) - accreditation_count,
        "accreditation_count": accreditation_count,
        "collection_count": len(collections),
        "source_count": len(raw_sources),
        "published_sources": sorted(published_sources),
    }
    (build_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return manifest


def main() -> int:
    manifest = prepare_site()
    print(
        f"Prepared {manifest['guide_count']} guides across "
        f"{manifest['credential_count']} credential entries and "
        f"{manifest['source_count']} registered sources in .site-build"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
