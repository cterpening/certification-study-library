import hashlib, json
from pathlib import Path

root=Path(__file__).resolve().parents[1]
exams=json.loads((root/'config/exams.json').read_text(encoding='utf-8'))
codes=['LIB-PC-AIOPS-FOUNDATION-V11','LIB-PC-CONTINUOUS-TESTING-FOUNDATION','LIB-PC-DEVOPS-FOUNDATION','LIB-PC-DEVOPS-LEADER','LIB-PC-DEVSECOPS-FOUNDATION','LIB-PC-DEVSECOPS-PRACTITIONER-V11','LIB-PC-OBSERVABILITY-FOUNDATION-V11','LIB-PC-SRE-FOUNDATION','LIB-PC-SRE-PRACTITIONER','LIB-PC-VSM-FOUNDATION-V2']
out=root/'.maintenance/catalog-gap-fill/batch54-review-inputs'; out.mkdir(parents=True,exist_ok=True)
for code in codes:
    exam=next(x for x in exams['exams'] if x['code']==code)
    guide=root/exam['guide_path']; raw=guide.read_bytes(); normalized=raw.replace(b'\r\n',b'\n').replace(b'\r',b'\n')
    text=guide.read_text(encoding='utf-8')
    headings=[line[2:].strip() for line in text.splitlines() if line.startswith('## Topic ')]
    objective='Credential: '+exam['title']+'\nOfficial public source: '+exam['study_guide_url']+'\nPublic topic headings recorded by coordinator:\n'+'\n'.join('- '+x.split(': ',1)[1] for x in headings)+'\n\nLimit: headings only; no complete weighted task map or issuer exam code was publicly readable. Do not expand beyond them.\n'
    snap=out/(code.lower()+'.objective-candidate.txt'); snap.write_text(objective,encoding='utf-8')
    print(code+'\t'+exam['guide_path']+'\t'+hashlib.sha256(normalized).hexdigest().upper()+'\t'+hashlib.sha256(snap.read_bytes()).hexdigest().upper()+'\t'+exam['study_guide_url'])
