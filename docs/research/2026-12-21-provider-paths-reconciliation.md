# Certification inventory crosswalk

Checked: December 23, 2026. This is a local snapshot reconciliation of `config/certification-seeds.json`, `config/provider-paths.json` and linked guide files. Provider-path entries can be awards, components, older editions, announced products, portfolios or uncertain identities. Unmatched rows are investigation candidates, not confirmed missing certifications.

## Current reconciliation result

The current inventory contains **496 seed entries**, of which **491 have guide records**. The provider-path snapshot has **518 rows** across 27 providers. A prior exact/explicit/title crosswalk reported 235 matched and 283 unmatched rows; six provider rows were subsequently mapped to new GitLab and Atlassian guides, bringing the current working count to **241 mapped and 277 unmatched candidate rows**. The provider-specific table below is a historical enumeration and is not a current row-by-row disposition. See the [December 22 gap-fill audit](2026-12-22-catalog-gap-fill-audit.md) for the ongoing evidence-backed review.

The detailed historical enumeration below is preserved as dated research and is not a current row-by-row disposition. New batches and current decisions are recorded in `.maintenance/catalog-gap-fill/batch-*.md` and `docs/research/2026-12-22-catalog-gap-fill-audit.md`.

Checked: December 21, 2026. Scope: `config/certification-seeds.json`, `config/provider-paths.json`, generated `CERTIFICATIONS.txt`, the specified provider and partner references, `docs/ROADMAP.md`, `docs/BACKLOG.md`, and only the three `docs/research/2026-12-21-*` notes. No web research was performed. This is a local evidence reconciliation, not live issuer verification.

## December 21 baseline (superseded)

The current seed file contains **409 rows**. `CERTIFICATIONS.txt` contains **409 rows** after regeneration and matches the seed inventory. The 518 provider-path records cover 27 provider IDs. Those providers now have 177 seed rows total; 161 path rows match and 357 path rows remain unmatched. These are not a 212-row arithmetic backlog: provider-paths includes supplementary listings, course/certificate awards, component exams, historical/uncertain products, and paths outside the selected seed scope, while many seed rows belong to other vendors.

The crosswalk compares `exam_code`, `aliases`, `guide_code`, issuer codes explicitly embedded in seed titles (for example C_ADBTP), and normalized exact-title equality. Normalization ignores case, whitespace and punctuation only; no fuzzy or title-family matches were used. Unmatched entries and their statuses are enumerated by provider below. Exact item issuer URLs remain in the corresponding `items[].url` field of `config/provider-paths.json`.

## SAP intake delta: before and after

| Snapshot | Total seed rows | SAP seed rows | SAP provider-path rows matched | SAP path rows unmatched | Generated `CERTIFICATIONS.txt` rows |
|---|---:|---:|---:|---:|---:|
| Before the coordinator's SAP intake | 306 | 1 | 1 of 104 | 103 | 306 |
| Current worktree after intake | 409 | 104 | 104 of 104 | 0 | 409 |

The intake added the 103 previously unrepresented SAP directory rows with code, title, direct URL, directory status/date and access caveat, and retained C_ADBTP with a C_ADBTP alias. **C_S4CPB is no longer a missing item:** it is now among the 104 SAP seeds and exactly matches its provider-path record. The local path snapshot records 104 unique codes, 103 marked listed and one beta. Its scope describes 103 export-matched records plus directory-only C_ABAPX, but the December 21 SAP census could not reproduce that filter from the mixed learning-object download. Treat this as a dated local directory snapshot, not confirmation of current booking or a validated export mapping. The previous missing-item note for C_S4CPB is retained below as a before-intake finding with its current disposition.

## Strongest remaining next candidates

- **F5:** Eight other `listed` credential titles are absent from seeds (exact titles below; the path data gives no issuer codes). Separately, `docs/references/f5.md` identifies F5CAB1-F5CAB5 as five required component exams, also absent as individual rows. Current path source and the December 20 reference both document the umbrella pathway; exact component titles and current per-exam availability still need issuer checks.
- **Coded `listed` rows with clear distinct identities:** Confluent CCAAK and CCAC; seven CrowdStrike codes; Dell's 33 listed codes; Juniper's 22 path codes; NetApp's 18 path codes; and PMI's named credentials. GIAC has 58 `listed` codes, but separate its portfolio rows from stand-alone exams. These are good source-validation batch candidates; each provider scope below records access, lifecycle or selection limits.
- **GitLab Certified Git Associate:** provider-paths marks this title `listed`, but no issuer code, active direct exam page, booking route or detailed objectives were confirmed. Keep it in identity verification, not the current guide batch.
- **Other rows needing a gate before current-exam promotion:** Cloudflare Zero Trust Associate is beta; Dell VxRail Design v2 is announced; GIAC has two announced and five legacy rows; Open Group has two legacy rows; Veeam VMCA is retired. Atlassian Certificate Holder entries, GIAC portfolio credentials, PMI APL, GitLab partner journey/components and PeopleCert product/transition links need separate credential-vs-exam treatment.

## Before-intake SAP C_S4CPB finding (now represented)

- **Vendor and exact item:** SAP; `C_S4CPB`, SAP Certified - Implementation Consultant - SAP S/4HANA Cloud Public Edition.
- **Original local evidence:** [`docs/references/sap.md`, “What to recheck” and “Official sources”](../references/sap.md), lines 23-33; issuer page: <https://learning.sap.com/certifications/sap-certified-associate-implementation-consultant-sap-s-4hana-cloud-public-edition-1>.
- **Before intake:** Mentioned as separately listed and linked in the C_ADBTP seed's supporting source URLs/lifecycle note, but not a `certifications[]` row; it was one of 103 unmatched SAP path records.
- **Current disposition:** The coordinator's SAP intake added it. It is now present as a seed row and matches the exact `provider-paths` code/title. The local notes support a listed route but do not independently confirm booking or the full assessment contract.
- **Residual check:** Confirm current lifecycle, booking and exact assessment details before guide work.

## GitLab Certified Git Associate (watch only)

- **Vendor/title:** GitLab Certified Git Associate; no issuer exam code is established.
- **Local evidence:** [`docs/references/gitlab.md`, “Certified Git Associate”](../references/gitlab.md), lines 15-17, plus the unmatched `listed` row in `config/provider-paths.json`. The row links to <https://university.gitlab.com/pages/ubs-certifications>.
- **Status/evidence:** A saved issuer overview names an assessment and provider-paths marks it `listed`. The reference says the direct listing returned a JavaScript shell and that no active code, current booking route or detailed objective baseline could be confirmed. The provider-path scope says confirm the route before paying and warns the indexed list may be incomplete.
- **Why it remains unmatched:** The seeds contain GitLab Fundamentals, CI/CD and Security entries, but no Git Associate row. The local reference keeps Git Associate provisional.
- **Confidence and unresolved questions:** Moderate confidence that this is a useful issuer identity watch; low confidence that current exam availability is established. Confirm exact credential name, exam code, availability, booking and current objectives before adding a row.

## Exclusions and matched items

- The five Anthropic exam references and two OpenAI certification references are present as seed rows. Grok FDE is a partner accreditation, not an exam certification. OpenAI Academy and Claude Academy course badges, including ChatGPT Foundations for Teachers, are course-completion awards and excluded.
- MO-410 is announced as coming soon and has a seed row. It is not a missing item.
- All 21 VMware provider-path rows match seeds. Citrix's five and LangChain's one row also match. Veeam's only unmatched path item is retired VMCA.
- The December 21 provider note's Atlassian, GitLab CI/CD/Security, Veeam VMCSE and Anthropic CCDV-P entries are seeded. The six December 21 catalog conversions were also already seed entries. Earlier/discontinued editions and generic breadth statements are not treated as current exams.
- GitLab Fundamentals remains an existing row with unresolved certification-versus-course-award status. That is a classification issue for an existing row, not an unlisted candidate.

## Recommended bounded follow-up

1. Source-validate the code-bearing `listed` candidates in coherent provider packets of about ten, prioritizing exact identity while preserving per-provider lifecycle/access caveats. Keep beta, announced, legacy, certificate/portfolio, component-exam, partner-only and unresolved-identity queues separate.
2. Reconcile the eight F5 listed credentials and F5CAB1-F5CAB5 component exams as separate record types; verify titles and current registration before seeding component rows.
3. Keep GitLab Certified Git Associate on watch until issuer evidence resolves its code and active exam route.
4. Do not bulk-add all 357 unmatched path rows as current exams; several are awards, components, portfolios, older editions or uncertain listings.

## Historical provider-paths crosswalk (December 21 baseline; superseded)

`config/provider-paths.json` contains 518 raw listing rows. Table values below use the current 409-row seed inventory. Per-provider “seed rows” counts include rows whose vendor ID appears in provider-paths, including selected seed rows that have no corresponding path entry. Status counts are taken from each unmatched item.

Current totals: **518 path rows**, **177 seed rows** across these 27 providers, **161 path rows matched**, and **357 unmatched path rows**. SAP now contributes 104 matched rows and zero unmatched rows; the 357 remaining unmatched rows are distributed across the other providers.

| Provider | Path rows | Seed rows | Matched path rows | Unmatched | Unmatched status counts |
|---|---:|---:|---:|---:|---|
| `aruba` | 19 | 1 | 1 | 18 | listed 18 |
| `atlassian` | 13 | 5 | 5 | 8 | certificate 5, listed 3 |
| `citrix` | 5 | 5 | 5 | 0 | — |
| `cloudflare` | 2 | 1 | 1 | 1 | beta 1 |
| `confluent` | 3 | 1 | 1 | 2 | listed 2 |
| `crowdstrike` | 8 | 1 | 1 | 7 | listed 7 |
| `dell` | 35 | 1 | 1 | 34 | announced 1, listed 33 |
| `elastic` | 4 | 1 | 1 | 3 | listed 3 |
| `f5` | 9 | 1 | 1 | 8 | listed 8 |
| `giac` | 66 | 1 | 1 | 65 | announced 2, legacy 5, listed 58 |
| `gitlab` | 9 | 3 | 3 | 6 | listed 6 |
| `google-education` | 6 | 1 | 1 | 5 | listed 5 |
| `juniper` | 23 | 1 | 1 | 22 | listed 22 |
| `langchain` | 1 | 1 | 1 | 0 | — |
| `meta` | 7 | 0 | 0 | 7 | listed 7 |
| `netapp` | 19 | 1 | 1 | 18 | listed 18 |
| `nutanix` | 15 | 1 | 1 | 14 | listed 14 |
| `okta` | 8 | 1 | 1 | 7 | listed 7 |
| `open-group` | 15 | 1 | 1 | 14 | legacy 2, listed 12 |
| `palo-alto-networks` | 5 | 18 | 1 | 4 | listed 4 |
| `peoplecert` | 85 | 1 | 1 | 84 | listed 84 |
| `pmi` | 13 | 1 | 1 | 12 | listed 12 |
| `pure-storage` | 16 | 1 | 1 | 15 | listed 15 |
| `sap` | 104 | 104 | 104 | 0 | — |
| `veeam` | 4 | 2 | 3 | 1 | retired 1 |
| `vmware` | 21 | 21 | 21 | 0 | — |
| `zscaler` | 3 | 1 | 1 | 2 | listed 2 |

### Exact remaining unmatched path entries

Every item below is an exact `provider-paths.json` title and code (or `[no code]`) with source status/group. Each exact linked issuer URL remains at that item’s `url` property in `config/provider-paths.json`. Codes do not by themselves establish current scheduling; use the provider-level scope caveats below.

#### aruba — 19 path rows; 1 seed rows; 18 unmatched

- `[listed; Professional]` `ACP-CA` — Aruba Certified Professional, Campus Access
- `[listed; Expert]` `ACX-CAM` — Aruba Certified Expert, Campus Access Mobility
- `[listed; Expert]` `ACX-CAS` — Aruba Certified Expert, Campus Access Switching
- `[listed; Professional]` `ACP-CAA` — Aruba Certified Professional, Campus Access Architect
- `[listed; Expert]` `ACX-CAA` — Aruba Certified Expert, Campus Access Architect
- `[listed; Professional]` `ACP-DC` — Aruba Certified Professional, Data Center
- `[listed; Professional]` `ACP-DCA` — Aruba Certified Professional, Data Center Architect
- `[listed; Associate]` `ACA-NS` — Aruba Certified Associate, Network Security
- `[listed; Professional]` `ACP-NS` — Aruba Certified Professional, Network Security
- `[listed; Expert]` `ACX-NS` — Aruba Certified Expert, Network Security
- `[listed; Associate]` `ACA-S` — Aruba Certified Associate, Switching
- `[listed; Professional]` `ACP-S` — Aruba Certified Professional, Switching
- `[listed; Expert]` `ACX-S` — Aruba Certified Expert, Switching
- `[listed; Technician]` `ACNT` — Aruba Certified Network Technician
- `[listed; Advanced Product Certified]` `[no code]` — Advanced Product Certified, Comware
- `[listed; Advanced Product Certified]` `[no code]` — Advanced Product Certified, ClearPass
- `[listed; Advanced Product Certified]` `[no code]` — Advanced Product Certified, CX 10000
- `[listed; Advanced Product Certified]` `[no code]` — Advanced Product Certified, HPE Networking Central
#### atlassian — 13 path rows; 5 seed rows; 8 unmatched

- `[listed; Associate]` `[no code]` — Confluence Essentials
- `[listed; Associate]` `[no code]` — Jira Essentials
- `[listed; Associate]` `[no code]` — Jira Service Management Agent Essentials
- `[certificate; Certificate Holder]` `[no code]` — Rovo Fundamentals
- `[certificate; Certificate Holder]` `[no code]` — Forge Fundamentals
- `[certificate; Certificate Holder]` `[no code]` — Loom Fundamentals
- `[certificate; Certificate Holder]` `[no code]` — Jira Service Management with AI Fundamentals
- `[certificate; Certificate Holder]` `[no code]` — Atlassian Cloud Fundamentals
#### cloudflare — 2 path rows; 1 seed rows; 1 unmatched

- `[beta; Associate]` `[no code]` — Cloudflare Zero Trust Associate
#### confluent — 3 path rows; 1 seed rows; 2 unmatched

- `[listed; Apache Kafka]` `CCAAK` — Confluent Certified Administrator for Apache Kafka
- `[listed; Confluent Cloud]` `CCAC` — Confluent Cloud Certified Operator
#### crowdstrike — 8 path rows; 1 seed rows; 7 unmatched

- `[listed; Falcon]` `CCFP` — CrowdStrike Certified Falcon Practitioner
- `[listed; Falcon]` `CCFR` — CrowdStrike Certified Falcon Responder
- `[listed; Falcon]` `CCFH` — CrowdStrike Certified Falcon Hunter
- `[listed; SIEM]` `CCSA` — CrowdStrike Certified SIEM Analyst
- `[listed; SIEM]` `CCSE` — CrowdStrike Certified SIEM Engineer
- `[listed; Identity]` `CCIS` — CrowdStrike Certified Identity Specialist
- `[listed; Cloud]` `CCCS` — CrowdStrike Certified Cloud Specialist
#### dell — 35 path rows; 1 seed rows; 34 unmatched

- `[listed; Storage]` `D-PST-DY-01` — Dell PowerStore Deploy
- `[listed; Storage]` `D-PSTE-OE-00` — Dell PowerStore 5.x Operate
- `[listed; Storage]` `D-PST-DS-00` — Dell PowerStore Design
- `[listed; Storage]` `D-PST-OE-23` — Dell PowerStore Operate
- `[listed; Protection and security]` `D-DP-DS-01` — Dell PowerProtect Solutions Design
- `[listed; Servers and networking]` `D-PE-FN-01` — Dell PowerEdge Foundations
- `[listed; Servers and networking]` `D-PCM-DY-23` — Dell PowerSwitch Campus Deploy
- `[listed; Servers and networking]` `D-PDC-DY-23` — Dell PowerSwitch Data Center Deploy
- `[listed; Servers and networking]` `D-PEXE-OE-00` — Dell PowerEdge XE Operate
- `[listed; Servers and networking]` `D-PE-OE-01` — Dell PowerEdge Operate
- `[listed; Servers and networking]` `D-PEMX-DY-23` — Dell PowerEdge MX Modular Deploy
- `[listed; Storage]` `D-PVM-OE-01` — Dell PowerMax Operate
- `[listed; Servers and networking]` `D-NWG-FN-23` — Dell Networking Foundations
- `[listed; Storage]` `D-PSC-MN-01` — Dell PowerScale Maintenance
- `[listed; Storage]` `D-PM-IN-23` — Dell PowerMax Install
- `[listed; Storage]` `D-PVM-DS-01` — Dell PowerMax Design
- `[listed; Storage]` `D-PSC-DS-01` — Dell PowerScale Design
- `[listed; Storage]` `D-PSC-DY-01` — Dell PowerScale Deploy
- `[listed; Storage]` `D-PM-MN-23` — Dell PowerMax Maintenance
- `[listed; Storage]` `D-UN-DY-01` — Dell Unity Deploy
- `[listed; Protection and security]` `D-PDD-DY-01` — Dell PowerProtect Data Domain Deploy
- `[listed; Protection and security]` `D-PDD-OE-01` — Dell PowerProtect Data Domain Operate
- `[listed; Protection and security]` `D-NWR-DY-02` — Dell NetWorker Deploy
- `[listed; Protection and security]` `D-PDM-DY-01` — Dell PowerProtect Data Manager Deploy
- `[listed; Protection and security]` `D-PCR-DY-02` — Dell PowerProtect Cyber Recovery Deploy
- `[listed; Foundations]` `D-GAI-F-01` — Dell GenAI Foundations
- `[listed; Foundations]` `D-ISM-FN-02` — Dell Information Systems and Management Foundations
- `[listed; Storage]` `D-MSS-DS-23` — Dell Midrange Storage Solutions Design
- `[listed; Hybrid cloud]` `D-VXR-DY-02` — Dell VxRail Deploy
- `[listed; Hybrid cloud]` `D-VXR-OE-02` — Dell VxRail Operate
- `[listed; Hybrid cloud]` `D-CIS-FN-01` — Dell Cloud Infrastructure and Services Foundations
- `[listed; Hybrid cloud]` `D-CS-DS-23` — Dell Cloud Services Design
- `[listed; Protection and security]` `D-ZT-DS-01` — Dell Zero Trust Design
- `[announced; Hybrid cloud]` `D-VXR-DS-01` — Dell VxRail Design v2
#### elastic — 4 path rows; 1 seed rows; 3 unmatched

- `[listed; Performance-based]` `[no code]` — Elastic Certified Observability Engineer
- `[listed; Performance-based]` `[no code]` — Elastic Certified Analyst
- `[listed; Knowledge assessment]` `[no code]` — Elastic Certified SIEM Analyst
#### f5 — 9 path rows; 1 seed rows; 8 unmatched

- `[listed; Technical Professional]` `[no code]` — F5 Certified Technical Professional
- `[listed; Administrator]` `[no code]` — F5 Certified Administrator, NGINX
- `[listed; Technology Specialist]` `[no code]` — F5 Certified Technology Specialist, BIG-IP LTM
- `[listed; Technology Specialist]` `[no code]` — F5 Certified Technology Specialist, BIG-IP DNS
- `[listed; Technology Specialist]` `[no code]` — F5 Certified Technology Specialist, BIG-IP ASM
- `[listed; Technology Specialist]` `[no code]` — F5 Certified Technology Specialist, BIG-IP APM
- `[listed; Solution Expert]` `[no code]` — F5 Certified Solution Expert, Security
- `[listed; Solution Expert]` `[no code]` — F5 Certified Solution Expert, Cloud
#### giac — 66 path rows; 1 seed rows; 65 unmatched

- `[listed; Artificial intelligence]` `GSOC` — GIAC Security Operations Certified
- `[listed; Artificial intelligence]` `GISF` — GIAC Information Security Fundamentals
- `[listed; Artificial intelligence]` `GMLE` — GIAC Machine Learning Engineer
- `[listed; Artificial intelligence]` `GPYC` — GIAC Python Coder
- `[announced; Presale]` `GGRCL` — GIAC GRC Leader
- `[listed; Artificial intelligence]` `GCCC` — GIAC Critical Controls Certification
- `[listed; Artificial intelligence]` `GASF` — GIAC Advanced Smartphone Forensics Certification
- `[listed; Artificial intelligence]` `GPCS` — GIAC Public Cloud Security
- `[listed; Artificial intelligence]` `GAIPS` — GIAC AI Platform Security
- `[announced; Presale]` `GAIPT` — GIAC AI Penetration Tester
- `[listed; Artificial intelligence]` `GASAE` — GIAC AI Security Automation Engineer
- `[listed; Artificial intelligence]` `GOAA` — GIAC Offensive AI Analyst
- `[listed; Artificial intelligence]` `GCIH` — GIAC Certified Incident Handler
- `[listed; Industrial systems]` `GICSP` — Global Industrial Cyber Security Professional Certification
- `[listed; Industrial systems]` `GRID` — GIAC Response and Industrial Defense
- `[listed; Industrial systems]` `GCIP` — GIAC Critical Infrastructure Protection Certification
- `[listed; Cloud security]` `GCLD` — GIAC Cloud Security Essentials Certification
- `[listed; Cloud security]` `GWEB` — GIAC Certified Web Application Defender
- `[listed; Cloud security]` `GCSA` — GIAC Cloud Security Automation
- `[listed; Cloud security]` `GCTD` — GIAC Cloud Threat Detection
- `[listed; Cloud security]` `GCFR` — GIAC Cloud Forensics Responder
- `[listed; Cloud security]` `GCAD` — GIAC Cloud Security Architecture and Design
- `[listed; Cloud security]` `GCPN` — GIAC Cloud Penetration Tester
- `[legacy; In abeyance]` `GCPM` — GIAC Certified Project Manager
- `[legacy; In abeyance]` `GLEG` — GIAC Law of Data Security & Investigations
- `[listed; Leadership]` `GSLC` — GIAC Security Leadership
- `[listed; Leadership]` `GSOM` — GIAC Security Operations Manager Certification
- `[listed; Leadership]` `GSTRT` — GIAC Strategic Planning, Policy, and Leadership
- `[listed; Leadership]` `GISP` — GIAC Information Security Professional Certification
- `[listed; Leadership]` `GCIL` — GIAC Cyber Incident Leader
- `[listed; Cyber defense]` `GOSI` — GIAC Open Source Intelligence Certification
- `[listed; Cyber defense]` `GCIA` — GIAC Certified Intrusion Analyst
- `[listed; Cyber defense]` `GMON` — GIAC Continuous Monitoring Certification
- `[listed; Cyber defense]` `GDSA` — GIAC Defensible Security Architect Certification
- `[listed; Cyber defense]` `GCDA` — GIAC Certified Detection Analyst
- `[listed; Applied knowledge]` `GX-IA` — GIAC Experienced Intrusion Analyst
- `[listed; Cyber defense]` `GSOA` — GIAC Strategic OSINT Analyst
- `[listed; Cyber defense]` `GCED` — GIAC Certified Enterprise Defender
- `[listed; Applied knowledge]` `GX-CS` — GIAC Experienced Cybersecurity Specialist
- `[listed; Cyber defense]` `GFACT` — GIAC Foundational Cybersecurity Technologies
- `[listed; Cyber defense]` `GDAT` — GIAC Defending Advanced Threats
- `[listed; Digital forensics and incident response]` `GIME` — GIAC iOS and macOS Examiner
- `[listed; Digital forensics and incident response]` `GBFA` — GIAC Battlefield Forensics and Acquisition
- `[listed; Digital forensics and incident response]` `GCFE` — GIAC Certified Forensic Examiner
- `[listed; Applied knowledge]` `GX-FE` — GIAC Experienced Forensics Examiner
- `[listed; Digital forensics and incident response]` `GEIR` — GIAC Enterprise Incident Response
- `[listed; Digital forensics and incident response]` `GCFA` — GIAC Certified Forensic Analyst
- `[listed; Digital forensics and incident response]` `GNFA` — GIAC Network Forensic Analyst
- `[listed; Digital forensics and incident response]` `GCTI` — GIAC Cyber Threat Intelligence
- `[listed; Digital forensics and incident response]` `GREM` — GIAC Reverse Engineering Malware Certification
- `[listed; Applied knowledge]` `GX-FA` — GIAC Experienced Forensics Analyst
- `[listed; Digital forensics and incident response]` `GLIR` — GIAC Linux Incident Responder
- `[listed; Applied knowledge]` `GX-IH` — GIAC Experienced Incident Handler
- `[listed; Offensive operations]` `GRTP` — GIAC Red Team Professional
- `[listed; Offensive operations]` `GPEN` — GIAC Penetration Tester Certification
- `[listed; Offensive operations]` `GWAPT` — GIAC Web Application Penetration Tester
- `[listed; Offensive operations]` `GMOB` — GIAC Mobile Device Security Analyst
- `[listed; Offensive operations]` `GXPN` — GIAC Exploit Researcher and Advanced Penetration Tester
- `[listed; Offensive operations]` `GAWN` — GIAC Assessing and Auditing Wireless Networks
- `[legacy; In abeyance]` `GEVA` — GIAC Enterprise Vulnerability Assessor Certification
- `[listed; Applied knowledge]` `GX-PT` — GIAC Experienced Penetration Tester
- `[listed; Portfolio]` `GSP` — GIAC Security Professional
- `[listed; Portfolio]` `GSE` — GIAC Security Expert
- `[legacy; In abeyance]` `GCWN` — GIAC Certified Windows Security Administrator
- `[legacy; In abeyance]` `GSNA` — GIAC Systems and Network Auditor
#### gitlab — 9 path rows; 3 seed rows; 6 unmatched

- `[listed; Associate]` `[no code]` — GitLab Certified Git Associate
- `[listed; Associate]` `[no code]` — GitLab Certified Agile Portfolio Management Associate
- `[listed; Associate]` `[no code]` — GitLab Certified Duo Agent Platform Associate
- `[listed; Authorized partner journey]` `PSE` — GitLab Certified Professional Services Engineer
- `[listed; Partner service exams]` `[no code]` — GitLab Certified Migration Services Certification Exam
- `[listed; Partner service exams]` `[no code]` — GitLab Certified Implementation Services Exam
#### google-education — 6 path rows; 1 seed rows; 5 unmatched

- `[listed; Google Certified Educator]` `[no code]` — Google Certified Educator Level 1
- `[listed; Google Certified Educator]` `[no code]` — Google Certified Educator Level 2
- `[listed; Gemini]` `[no code]` — Gemini Certified Faculty
- `[listed; Gemini]` `[no code]` — Gemini Certified Student (K–12, ages 13–17)
- `[listed; Gemini]` `[no code]` — Gemini Certified Student (university, ages 18+)
#### juniper — 23 path rows; 1 seed rows; 22 unmatched

- `[listed; Specialist]` `JNCIS-ENT` — Enterprise Routing and Switching, Specialist (JNCIS-ENT)
- `[listed; Professional]` `JNCIP-ENT` — Enterprise Routing and Switching, Professional (JNCIP-ENT)
- `[listed; Expert]` `JNCIE-ENT` — Enterprise Routing and Switching, Expert (JNCIE-ENT)
- `[listed; Specialist]` `JNCIS-SP` — Service Provider Routing and Switching, Specialist (JNCIS-SP)
- `[listed; Professional]` `JNCIP-SP` — Service Provider Routing and Switching, Professional (JNCIP-SP)
- `[listed; Expert]` `JNCIE-SP` — Service Provider Routing and Switching, Expert (JNCIE-SP)
- `[listed; Associate]` `JNCIA-DC` — Data Center, Associate (JNCIA-DC)
- `[listed; Specialist]` `JNCIS-DC` — Data Center, Specialist (JNCIS-DC)
- `[listed; Professional]` `JNCIP-DC` — Data Center, Professional (JNCIP-DC)
- `[listed; Expert]` `JNCIE-DC` — Data Center, Expert (JNCIE-DC)
- `[listed; Associate]` `JNCIA-SEC` — Security, Associate (JNCIA-SEC)
- `[listed; Specialist]` `JNCIS-SEC` — Security, Specialist (JNCIS-SEC)
- `[listed; Professional]` `JNCIP-SEC` — Security, Professional (JNCIP-SEC)
- `[listed; Expert]` `JNCIE-SEC` — Security, Expert (JNCIE-SEC)
- `[listed; Associate]` `JNCIA-DevOps` — Automation and DevOps, Associate (JNCIA-DevOps)
- `[listed; Specialist]` `JNCIS-DevOps` — Automation and DevOps, Specialist (JNCIS-DevOps)
- `[listed; Associate]` `JNCIA-MistAI` — Mist AI, Associate (JNCIA-MistAI)
- `[listed; Associate]` `JNCIA-Cloud` — Cloud, Associate (JNCIA-Cloud)
- `[listed; Associate]` `JNCIA-Design` — Design, Associate (JNCIA-Design)
- `[listed; Specialist]` `JNCIS-MistAI-Wireless` — Mist AI Wireless, Specialist (JNCIS-MistAI-Wireless)
- `[listed; Specialist]` `JNCIS-MistAI-Wired` — Mist AI Wired, Specialist (JNCIS-MistAI-Wired)
- `[listed; Professional]` `JNCIP-MistAI` — Mist AI, Professional (JNCIP-MistAI)
#### meta — 7 path rows; 0 seed rows; 7 unmatched

- `[listed; Role-based]` `[no code]` — Digital Marketing Associate
- `[listed; Role-based]` `[no code]` — Media Buying Professional
- `[listed; Role-based]` `[no code]` — Media Planning Professional
- `[listed; Role-based]` `[no code]` — Creative Strategy Professional
- `[listed; Role-based]` `[no code]` — Marketing Science Professional
- `[listed; Skill-based]` `[no code]` — Community Management
- `[listed; Skill-based]` `[no code]` — Business Marketing Strategy
#### netapp — 19 path rows; 1 seed rows; 18 unmatched

- `[listed; Professional]` `NS0-005` — NetApp Certified Technology Solutions Professional
- `[listed; Specialist]` `NS0-594` — NetApp Certified Support Engineer ONTAP Specialist
- `[listed; Expert]` `NS0-901` — NetApp Certified AI Expert
- `[listed; Specialist]` `NS0-522` — NetApp Certified Implementation Engineer SAN Specialist, ONTAP
- `[listed; Expert]` `NS0-950` — NetApp Certified Cyber Resiliency Expert
- `[listed; Professional]` `NS0-701` — NetApp Certified Cloud and Storage Services Engineer Professional
- `[listed; Specialist]` `NS0-529` — NetApp Certified Implementation Engineer Data Protection Specialist
- `[listed; Expert]` `NS0-604` — NetApp Certified Hybrid Cloud Architect
- `[listed; Professional]` `NS0-305` — NetApp Certified Hybrid Cloud Administrator
- `[listed; Specialist]` `NS0-516` — NetApp Certified Implementation Engineer SAN Specialist, E-Series
- `[listed; Professional]` `NS0-185` — NetApp Certified Storage Installation Engineer, ONTAP
- `[listed; Specialist]` `NS0-015` — NetApp Certified Implementation Engineer MetroCluster Specialist
- `[listed; Professional]` `NS0-194` — NetApp Certified Support Engineer
- `[listed; Specialist]` `NS0-404` — NetApp Certified Hybrid Cloud Implementation Engineer
- `[listed; Professional]` `NS0-077` — NetApp Certified StorageGRID Administrator
- `[listed; Specialist]` `NS0-177` — Cisco and NetApp FlexPod Design Specialist
- `[listed; Professional]` `NS0-094` — NetApp Certified Hardware Support Engineer
- `[listed; Specialist]` `NS0-176` — Cisco and NetApp FlexPod Implementation and Administration Specialist
#### nutanix — 15 path rows; 1 seed rows; 14 unmatched

- `[listed; Associate]` `NCA` — Nutanix Certified Associate
- `[listed; Master]` `NCM-MCI` — Nutanix Certified Master - Multicloud Infrastructure
- `[listed; Professional]` `NCP-CN` — Nutanix Certified Professional - Cloud Native
- `[listed; Professional]` `NCP-AI` — Nutanix Certified Professional - Artificial Intelligence
- `[listed; Professional]` `NCP-BC` — Nutanix Certified Professional - Business Continuity
- `[listed; Professional]` `NCP-NS` — Nutanix Certified Professional - Network & Security
- `[listed; Professional]` `NCP-US` — Nutanix Certified Professional - Unified Storage
- `[listed; Professional]` `NCP-MCA` — Nutanix Certified Professional - Multicloud Automation
- `[listed; Professional]` `NCP-DB` — Nutanix Certified Professional - Database Automation
- `[listed; Professional]` `NCP-CI-AWS` — Nutanix Certified Professional - Cloud Integration - AWS
- `[listed; Professional]` `NCP-CI-Azure` — Nutanix Certified Professional - Cloud Integration - Azure
- `[listed; Professional]` `NCP-EUC` — Nutanix Certified Professional - End User Computing
- `[listed; Expert]` `NCX-MCI` — Nutanix Certified Expert - Multicloud Infrastructure
- `[listed; Expert]` `NPX` — Nutanix Platform Expert
#### okta — 8 path rows; 1 seed rows; 7 unmatched

- `[listed; Core]` `OKPRO1` — Okta Certified Professional
- `[listed; Core]` `[no code]` — Okta Certified Developer
- `[listed; Core]` `[no code]` — Okta Certified Consultant
- `[listed; Core]` `[no code]` — Okta Certified Technical Architect
- `[listed; Core]` `[no code]` — Auth0 Certified Developer
- `[listed; Specialty]` `OKWF1` — Okta Certified Workflows – Specialty
- `[listed; Specialty]` `[no code]` — Okta Certified Access Gateway – Specialty
#### open-group — 15 path rows; 1 seed rows; 14 unmatched

- `[listed; TOGAF]` `[no code]` — TOGAF Enterprise Architecture Practitioner
- `[listed; TOGAF]` `[no code]` — TOGAF Business Architecture Foundation
- `[listed; ArchiMate]` `[no code]` — ArchiMate 3 Foundation
- `[listed; ArchiMate]` `[no code]` — ArchiMate 3 Practitioner
- `[listed; Knowledge-based]` `[no code]` — Open FAIR 2 Foundation
- `[listed; Knowledge-based]` `[no code]` — Open Agile Architecture Practitioner
- `[listed; Knowledge-based]` `[no code]` — IT4IT 3 Foundation
- `[listed; Open Professions]` `[no code]` — Open Certified Architect
- `[listed; Open Professions]` `[no code]` — Open Certified Data Scientist
- `[listed; Open Professions]` `[no code]` — Open Certified Technical Specialist
- `[listed; Open Professions]` `[no code]` — Certified Trusted Technology Practitioner
- `[listed; Knowledge-based]` `[no code]` — DPBoK Foundation
- `[legacy; Prior edition]` `[no code]` — TOGAF 9 Foundation
- `[legacy; Prior edition]` `[no code]` — TOGAF 9 Certified
#### palo-alto-networks — 5 path rows; 18 seed rows; 4 unmatched

- `[listed; Identity Security]` `[no code]` — Identity and Access Management Engineer
- `[listed; Identity Security]` `[no code]` — Endpoint Privilege Manager Engineer
- `[listed; Identity Security]` `[no code]` — Privileged Access Manager SaaS Engineer
- `[listed; Identity Security]` `[no code]` — Privileged Access Manager Self-Hosted Engineer
#### peoplecert — 85 path rows; 1 seed rows; 84 unmatched

- `[listed; ECDL]` `[no code]` — ECDL Advanced Word Processing
- `[listed; DevOps]` `[no code]` — AIOps Foundation v1.1
- `[listed; COBIT5]` `[no code]` — COBIT 5 Assessor
- `[listed; COBIT5]` `[no code]` — COBIT 5 Assessor For Security
- `[listed; COBIT5]` `[no code]` — COBIT 5 Foundation
- `[listed; COBIT5]` `[no code]` — COBIT 5 Implementation
- `[listed; DevOps]` `[no code]` — Continuous Testing Foundation
- `[listed; DevOps]` `[no code]` — DevOps Foundation
- `[listed; DevOps]` `[no code]` — DevOps Leader
- `[listed; DevOps]` `[no code]` — DevSecOps Foundation
- `[listed; DevOps]` `[no code]` — DevSecOps Practitioner v1.1
- `[listed; ECDL]` `[no code]` — ECDL Computer Essentials
- `[listed; COBIT5]` `[no code]` — Implementing the NIST Standards Using COBIT 5
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Specialist – Business Relationship Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Foundation
- `[listed; ITIL 4]` `[no code]` — ITIL 4 – How to Implement
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Specialist – IT Asset Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Leader – Digital and IT Strategy
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Incident Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Monitoring and Event Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Specialist – Monitor, Support and Fulfil
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Problem Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Service Desk
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Service Request Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Change Enablement
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Continual Improvement
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Deployment Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Information Security Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner IT Asset Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Relationship Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Release Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Service Configuration Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Service Level Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Practitioner Supplier Management
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Sales Professional
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Specialist – Acquiring and Managing Cloud Services
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Specialist Collaborate Assure and Improve
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Specialist Create Deliver and Support
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Specialist Drive Stakeholder Value
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Specialist High Velocity IT
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Specialist Plan Implement and Control
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Specialist Sustainability in Digital and IT
- `[listed; ITIL 4]` `[no code]` — ITIL 4 Strategist Direct Plan and Improve
- `[listed; ITIL (Version 5)]` `[no code]` — ITIL AI Governance (Version 5)
- `[listed; ITIL (Version 5)]` `[no code]` — ITIL Experience (Version 5)
- `[listed; ITIL (Version 5)]` `[no code]` — ITIL Foundation Bridge (Version 5)
- `[listed; ITIL (Version 5)]` `[no code]` — ITIL Managing Professional Transition (Version 5)
- `[listed; ITIL (Version 5)]` `[no code]` — ITIL Product (Version 5)
- `[listed; ITIL (Version 5)]` `[no code]` — ITIL Service (Version 5)
- `[listed; ITIL (Version 5)]` `[no code]` — ITIL Strategy (Version 5)
- `[listed; ITIL (Version 5)]` `[no code]` — ITIL Transformation (Version 5)
- `[listed; M_o_R]` `[no code]` — M_o_R 4 Practitioner
- `[listed; M_o_R]` `[no code]` — M_o_R Foundation (3rd edition)
- `[listed; M_o_R]` `[no code]` — M_o_R Practitioner
- `[listed; MoP]` `[no code]` — MoP Foundation
- `[listed; MoP]` `[no code]` — MoP Practitioner
- `[listed; MSP]` `[no code]` — MSP Foundation 5th Edition
- `[listed; MSP]` `[no code]` — MSP Practitioner 5th Edition
- `[listed; DevOps]` `[no code]` — Observability Foundation v1.1
- `[listed; P3O]` `[no code]` — P3O Foundation
- `[listed; P3O]` `[no code]` — P3O Practitioner
- `[listed; PeopleCert Data Science]` `[no code]` — PeopleCert Data Science Data Analyst
- `[listed; PeopleCert Data Science]` `[no code]` — PeopleCert Data Science Foundation
- `[listed; IASSC Lean]` `[no code]` — PeopleCert Lean IASSC Certified Lean Expert
- `[listed; IASSC Lean]` `[no code]` — PeopleCert Lean IASSC Certified Lean Leader
- `[listed; IASSC Lean]` `[no code]` — PeopleCert Lean IASSC Certified Lean Practitioner
- `[listed; IASSC Lean Six Sigma]` `[no code]` — PeopleCert Lean Six Sigma IASSC Certified Black Belt ICBB
- `[listed; IASSC Lean Six Sigma]` `[no code]` — PeopleCert Lean Six Sigma IASSC Certified Green Belt ICGB
- `[listed; IASSC Lean Six Sigma]` `[no code]` — PeopleCert Lean Six Sigma IASSC Certified Yellow Belt ICYB
- `[listed; ECDL]` `[no code]` — ECDL Presentation
- `[listed; PRINCE2]` `[no code]` — PRINCE2 7 Foundation
- `[listed; PRINCE2]` `[no code]` — PRINCE2 7 Practitioner
- `[listed; PRINCE2 Agile]` `[no code]` — PRINCE2 Agile Foundation
- `[listed; PRINCE2 Agile]` `[no code]` — PRINCE2 Agile Practitioner
- `[listed; SDI]` `[no code]` — Service Desk Analyst SDA v9 2026
- `[listed; SDI]` `[no code]` — Service Desk Analyst v8 SDA
- `[listed; SDI]` `[no code]` — Service Desk and Support Analyst SDA
- `[listed; SDI]` `[no code]` — Service Desk and Support Manager SDM
- `[listed; SDI]` `[no code]` — Service Desk Manager SDM v9 2026
- `[listed; SDI]` `[no code]` — Service Desk Manager v8 SDM
- `[listed; DevOps]` `[no code]` — SRE Foundation
- `[listed; DevOps]` `[no code]` — SRE Practitioner
- `[listed; TRIM]` `[no code]` — TRIM Foundation
- `[listed; DevOps]` `[no code]` — Value Stream Management (VSM) Foundation Version 2
#### pmi — 13 path rows; 1 seed rows; 12 unmatched

- `[listed; Project management]` `CAPM` — Certified Associate in Project Management
- `[listed; Project management]` `PgMP` — Program Management Professional
- `[listed; Project management]` `PfMP` — Portfolio Management Professional
- `[listed; Specializations]` `PMI-CP` — PMI Construction Professional
- `[listed; Specializations]` `PMI-PMOCP` — PMI PMO Certified Professional
- `[listed; Specializations]` `PMI-ACP` — PMI Agile Certified Practitioner
- `[listed; Specializations]` `PMI-RMP` — PMI Risk Management Professional
- `[listed; Specializations]` `PMI-PBA` — PMI Professional in Business Analysis
- `[listed; Specializations]` `PMI-CPMAI` — PMI Certified Professional in Managing AI
- `[listed; Specializations]` `CSPP` — Certified Sustainable Project Professional
- `[listed; Specializations]` `PMI-SP` — PMI Scheduling Professional
- `[listed; Organization-based assessment]` `APL` — Advanced Project Leader
#### pure-storage — 16 path rows; 1 seed rows; 15 unmatched

- `[listed; Professional]` `CRP` — Everpure Certified Cyber Resilience Professional
- `[listed; Associate]` `DSA` — Everpure Certified Data Storage Associate
- `[listed; Professional]` `FASP` — Everpure Certified FlashArray Storage Professional
- `[listed; Specialist]` `FASS` — Everpure Certified FlashArray Support Specialist
- `[listed; Specialist]` `FBIS` — Everpure Certified FlashBlade Implementation Specialist
- `[listed; Professional]` `FBSP` — Everpure Certified FlashBlade Storage Professional
- `[listed; Specialist]` `FBSS` — Everpure Certified FlashBlade Support Specialist
- `[listed; Specialist]` `MGS` — Everpure Certified Migration Specialist
- `[listed; Expert]` `PAE` — Everpure Certified Platform Architect Expert
- `[listed; Professional]` `PEP` — Everpure Certified Portworx Enterprise Professional
- `[listed; Professional]` `P1P` — Everpure Certified Pure1 Professional
- `[listed; Partner architecture]` `[no code]` — Everpure Certified FlashArray Architect Professional
- `[listed; Partner architecture]` `[no code]` — Everpure Certified FlashBlade Architect Professional
- `[listed; Partner architecture]` `[no code]` — Everpure Certified FlashArray Architect Associate
- `[listed; Partner architecture]` `[no code]` — Everpure Certified FlashBlade Architect Associate
#### veeam — 4 path rows; 2 seed rows; 1 unmatched

- `[retired; Previous program]` `VMCA` — Veeam Certified Architect
#### zscaler — 3 path rows; 1 seed rows; 2 unmatched

- `[listed; Engineer]` `ZDTE` — Zscaler Digital Transformation Engineer
- `[listed; Administrator]` `ZDXA` — Zscaler Digital Experience Administrator

### Provider-level scope and lifecycle caveats

These notes are copied from each provider object in `config/provider-paths.json`; they explain why a listed row is not by itself an admission decision.
- **aruba:** October 2026 HPE training framework. Pathway abbreviations are credential identifiers and the HPE6-A85 identifier needs confirmation during the portal transition. Planned or transitioning tracks may lack open registration.
- **atlassian:** The expanded catalog lists three Associate and five Professional certifications. Five free Certificate Holder awards are shown separately. Multi-credential designations are combinations of existing awards. [Compare designations](https://community.atlassian.com/learning/hub/resources-and-support/atlassian-certified-designations).
- **citrix:** Indexed Citrix exam guides for EUC and NetScaler. Gateway and traffic management are alternative AppDS associate exams. The current directory names security and expert tracks, but current individual registration was not verified in Webassessor.
- **cloudflare:** Public credential page lists two exams. Verify event availability for in-person proctored delivery. Partner accreditations may require separate access.
- **confluent:** All three exam routes on the certification page. The Cloud Operator heading and exam description use different word order for CCAC. Excludes training badges.
- **crowdstrike:** Public CrowdStrike University certification list. Voucher and course access vary. Training packages and courses are excluded.
- **dell:** Partial inventory of indexed Dell Learning exam pages. The public catalog loads dynamically. Confirm active versions before purchase. Separate achievements, retired variants and exams with ambiguous scope were excluded. The VxRail Design v2 code comes from its predecessor’s replacement notice. Confirm availability.
- **elastic:** All four exams in the public Elastic certification FAQ. Exam versions and booking terms may change independently.
- **f5:** Public F5 Education credential catalog. Component tests including the five BIG-IP administrator exams are grouped under the credential they support.
- **giac:** 64 exam listings reconciled from GIAC focus areas, the certification index and pricing, plus two portfolio awards. The five legacy entries are in abeyance with renewal terms separate. GAIPT and GGRCL are presale. Portfolio credentials combine existing achievements. Verify scheduling directly. Microcredentials excluded.
- **gitlab:** The [GitLab University overview](https://university.gitlab.com/pages/ubs-certifications) suggests Git Associate as a starting point. Git Associate and Fundamentals appear under separate names. Confirm the current route before paying. The interactive catalog requires JavaScript, so this list combines indexed University pages and may be incomplete. The Professional Services Engineer journey is restricted to authorized partners. Its two service exams are components of the journey.
- **google-education:** Two Educator levels and four Gemini exam listings. Student routes share an award name and have separate age requirements. Google also lists Certified Innovator, Trainer, Coach and GEG Leader as Champion community pathways, outside this exam list.
- **juniper:** October 2026 HPE framework and pathway pages. Track abbreviations identify credentials. Confirm the exam version and delivery separately. Mist AI expert is shown in planning and excluded.
- **langchain:** One named professional exam verified through LangChain Academy. Course completion certificates excluded. No other proctored exam was established.
- **meta:** Seven public Blueprint marketing certifications. Specialist badges, including AI and Performance Marketing Specialist, and Coursera certificates are separate. No Llama developer certification established.
- **netapp:** NetApp INSIGHT 2026 public exam table. Confirm live registration and regional availability through the individual credential portal. Event offers are excluded.
- **nutanix:** All 15 role and specialist paths linked by the public certification catalog. Identifiers are credential abbreviations. Confirm current exam versions and any required sequence before booking.
- **okta:** Six core paths including Auth0 plus two specialty credentials. Practice tests and maintenance exams are excluded. Check current prerequisites on each path.
- **open-group:** Knowledge-based and experience-based certification families sampled from issuer support indexes. Open Professions groups several levels per specialization. Bridge exams and secondary badges excluded. Legacy status and availability need individual review.
- **palo-alto-networks:** Five Identity Security specialist roles from Palo Alto Networks. Verify legacy CyberArk transitions individually. Prior brand credentials have no assumed equivalence.
- **peoplecert:** Product links in the public issuer sitemap, grouped by family with shortened labels derived from URL paths. Excludes renewals and aggregate designations. Listed links may represent transition modules, older editions or products no longer bookable. PeopleCert plans to sunset ITIL 4 modules and the Version 5 Foundation Bridge on December 31, 2027. Verify current terms in the ITIL FAQ. [ITIL FAQ](https://www.peoplecert.org/help-and-support/faq-itil)
- **pmi:** All 12 certification cards and the separately linked Advanced Project Leader credential. APL requires a qualifying role through an accredited organization. Training and micro-credentials excluded.
- **pure-storage:** Indexed issuer study-guide directory plus partner architecture listings. The direct guide directory requires a rendered session. Verify audience and booking through the relevant academy.
- **sap:** The December 20 local directory snapshot records 104 results, 103 marked listed and one beta. Its scope note describes 103 export-matched records and directory-only C_ABAPX; the December 21 census could not reproduce that filter from the mixed learning-object endpoint, so this mapping remains an unverified snapshot note. Some SuccessFactors certifications reserve provisioning rights for registered SAP partners. SAP lists both C_HCMP and C_HRHPC for Employee Central Payroll implementation. Confirm access, version and exam attempts with SAP.
- **veeam:** The current certification page lists two active tracks. The training FAQ confirms the older VMCE and VMCA retirements. VMCE+ and required training precede VMCSE. Partner sales accreditations are outside this public exam list. [Training FAQ](https://www.veeam.com/support/training/vmce-training-faq.html)
- **vmware:** All 21 paths on the December 20 Broadcom page, including legacy listings and the design defense. Confirm availability in CertMetrics before preparing for a legacy exam. VCDX requires a design defense. Check the prerequisites for your chosen route.
- **zscaler:** Three proctored certification programs in the 2026 candidate handbook. Z-Badges and training courses are outside this set.
