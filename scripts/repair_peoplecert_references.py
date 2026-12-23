import json
from pathlib import Path

root=Path(__file__).resolve().parents[1]
links={
 'lib-pc-aiops-foundation-v11-aiops-foundation-v11.md':('NIST AI Risk Management Framework','https://www.nist.gov/itl/ai-risk-management-framework','official-guidance'),
 'lib-pc-continuous-testing-foundation-continuous-testing-foundation.md':('PeopleCert Continuous Testing Foundation outline','https://www.peoplecert.org/browse-certifications/devops/DevOps-13/continuous-testing-foundation-3786','credential-page'),
 'lib-pc-devops-foundation-devops-foundation.md':('DORA software delivery metrics','https://dora.dev/guides/dora-metrics/','official-reference'),
 'lib-pc-devops-leader-devops-leader.md':('DORA software delivery metrics','https://dora.dev/guides/dora-metrics/','official-reference'),
 'lib-pc-devsecops-foundation-devsecops-foundation.md':('NIST SP 800-218 Secure Software Development Framework','https://csrc.nist.gov/pubs/sp/800/218/final','security-guidance'),
 'lib-pc-devsecops-practitioner-v11-devsecops-practitioner-v11.md':('NIST SP 800-218 Secure Software Development Framework','https://csrc.nist.gov/pubs/sp/800/218/final','security-guidance'),
 'lib-pc-observability-foundation-v11-observability-foundation-v11.md':('OpenTelemetry documentation','https://opentelemetry.io/docs/','official-documentation'),
 'lib-pc-sre-foundation-sre-foundation.md':('Google SRE Workbook','https://sre.google/workbook/table-of-contents/','official-reference'),
 'lib-pc-sre-practitioner-sre-practitioner.md':('Google SRE Workbook','https://sre.google/workbook/table-of-contents/','official-reference'),
 'lib-pc-vsm-foundation-v2-value-stream-management-(vsm)-foundation-version-2.md':('DORA software delivery metrics','https://dora.dev/guides/dora-metrics/','official-reference')}
sources=json.loads((root/'data/sources.json').read_text(encoding='utf-8'))
codes=[]
for filename,(title,url,stype) in links.items():
    p=root/'guides'/filename
    text=p.read_text(encoding='utf-8')
    text=text.replace('> **Related item:** The supplementary source below adds context for selected topics. It does not define PeopleCert exam scope.',f'> **Related item:** [{title}]({url}) adds context for selected topics. It does not define PeopleCert exam scope.')
    p.write_text(text,encoding='utf-8')
    code=text.split('exam_code: ',1)[1].splitlines()[0]
    codes.append(code)
    match=next((x for x in sources['sources'] if x['url']==url),None)
    if match:
        if code not in match['supported_exams']: match['supported_exams'].append(code)
    else:
        sources['sources'].append({'id':'peoplecert-context-'+code.lower(),'title':title,'url':url,'publisher':{'official-reference':'DORA','official-documentation':'OpenTelemetry','official-guidance':'NIST','security-guidance':'NIST','credential-page':'PeopleCert'}.get(stype,'Google'),'authority_class':2 if stype in {'official-reference','official-documentation','official-guidance','security-guidance'} else 1,'source_type':stype,'access_model':'public','last_checked':'2026-12-23','supported_exams':[code],'notes':'Supplementary technical or learning context only; does not define the PeopleCert exam scope.'})
(root/'data/sources.json').write_text(json.dumps(sources,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
