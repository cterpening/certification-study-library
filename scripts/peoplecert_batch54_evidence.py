import json,hashlib,re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
codes=['LIB-PC-AIOPS-FOUNDATION-V11','LIB-PC-CONTINUOUS-TESTING-FOUNDATION','LIB-PC-DEVOPS-FOUNDATION','LIB-PC-DEVOPS-LEADER','LIB-PC-DEVSECOPS-FOUNDATION','LIB-PC-DEVSECOPS-PRACTITIONER-V11','LIB-PC-OBSERVABILITY-FOUNDATION-V11','LIB-PC-SRE-FOUNDATION','LIB-PC-SRE-PRACTITIONER','LIB-PC-VSM-FOUNDATION-V2']
exams=json.loads((root/'config/exams.json').read_text(encoding='utf-8'))['exams']
providers=json.loads((root/'config/provider-paths.json').read_text(encoding='utf-8'))['peoplecert']['items']
seed=json.loads((root/'config/certification-seeds.json').read_text(encoding='utf-8'))['certifications']
sources=json.loads((root/'data/sources.json').read_text(encoding='utf-8'))['sources']
health=json.loads((root/'data/source-health.json').read_text(encoding='utf-8'))['sources']
lines=['# Batch 54 current ledger and source evidence','','Prepared 2026-12-23 for independent read-only review. These are current repository facts; read each full guide at the listed path.','','## Exact exam, provider and seed records','']
for code in codes:
 e=next(x for x in exams if x['code']==code); p=next(x for x in providers if x['title']==e['title']); s=next(x for x in seed if x.get('exam_code')==code)
 lines += [f"### {code} — {e['title']}",f"- Guide: `{e['guide_path']}`; blueprint: {e['study_guide_url']}; status `{e['status']}`, review `{e['review_status']}`; prerequisite note: {e['study_prerequisites']}",f"- Provider path title `{p['title']}`, issuer code `{p.get('code')}`, status `{p['status']}`, guide_code `{p.get('guide_code')}`",f"- Seed source id `{s['source_id']}`, official URL {s['official_url']}; reference URLs: {', '.join(s['reference']['source_urls'])}"]
 guide_text=(root/e['guide_path']).read_text(encoding='utf-8')
 guide_urls=set(re.findall(r'\]\((https?://[^)]+)\)',guide_text))
 relevant=[x for x in sources if code in x.get('supported_exams',[]) and x['url'] in guide_urls.union({e['study_guide_url'],p['url']})]
 for src in relevant:
  hr=next((x for x in health if x['id']==src['id']),None)
  lines.append(f"- Registered source `{src['id']}`: {src['title']}; `{src['source_type']}`; {src['url']}; health `{hr['status'] if hr else 'missing'}`; `last_checked` {src['last_checked']}")
 raw=(root/e['guide_path']).read_bytes().replace(b'\r\n',b'\n').replace(b'\r',b'\n')
 lines.append(f"- Guide normalized SHA-256: `{hashlib.sha256(raw).hexdigest().upper()}`")
 candidate=root/'.maintenance/catalog-gap-fill/batch54-review-inputs'/(code.lower()+'.objective-candidate.txt')
 lines.append(f"- Candidate public-topic snapshot `{candidate.relative_to(root)}` SHA-256: `{hashlib.sha256(candidate.read_bytes()).hexdigest().upper()}`")
 lines.append('')
lines += ['## Review-gate status','','These ten codes have no corresponding source-validation record in `data/reviews.json`; they remain `review-required`. No Sources + objectives checked or community-reviewed state is claimed. Current repository validation passed. The scoped source-health run checked 20 official issuer page/blueprint entries (20/20 OK, 0 blocked, 0 broken), and three new exact supplementary entries (3/3 OK, 0 blocked, 0 broken). Reachability does not establish semantic claim support.','','## Rubric','','Apply `docs/AI-AUDIT.md` rubric 2: official scope; substantive objective coverage; material claim support; exam-contract integrity; technical coherence; volatility/lifecycle; lab safety and feasibility; readiness-check quality; review-evidence accuracy; duplication/contamination. For each check record status and concrete evidence.']
out=root/'.maintenance/catalog-gap-fill/batch-54-ledger-evidence.md'
out.write_text('\n'.join(lines)+'\n',encoding='utf-8')
