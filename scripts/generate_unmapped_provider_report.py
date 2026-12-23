import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
data=json.loads((root/'config/provider-paths.json').read_text(encoding='utf-8'))
rows=[(provider,item) for provider,record in data.items() for item in record.get('items',[]) if not item.get('guide_code')]
lines=['# Provider catalog rows without a guide mapping','',f"Current `config/provider-paths.json` snapshot inspected 2026-12-23. **Unmapped rows: {len(rows)} across {len(set(p for p,_ in rows))} providers.** This is a work queue, not a claim that every row needs a guide. Classify each by issuer identity, lifecycle, objective availability, role-scope sufficiency, portfolio status and any equivalent guide.",'','| Provider | Code | Status | Catalog title | Catalog URL | Existing review note |','|---|---|---|---|---|---|']
for provider,item in rows:
    title=str(item.get('title','')).replace('|','\\|')
    fields=[provider,str(item.get('code') or 'None'),str(item.get('status') or 'listed'),title,str(item.get('url') or data[provider].get('catalog','')),str(item.get('review_note') or '').replace('|','\\|').replace('\n',' ')]
    lines.append('| '+' | '.join(x.replace('|','\\|') for x in fields)+' |')
out=root/'.maintenance/catalog-gap-fill/unmapped-provider-rows-2026-12-23.md'
out.write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f'Wrote {len(rows)} rows')
