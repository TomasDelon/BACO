"""Prepare the contract's real vertical slice without changing the full corpus."""
from pathlib import Path
import json,shutil,sys
ROOT=Path(__file__).resolve().parents[1]
target=Path(sys.argv[1]).resolve()
if target.exists():raise SystemExit('Choose a new isolated slice directory')
shutil.copytree(ROOT,target,ignore=shutil.ignore_patterns('.venv','wheelhouse','build','audit','__pycache__','*.sqlite3'))
learning=target/'content/learning';learning.mkdir(exist_ok=True,parents=True)
for name in ['questions','cards','catalog']:
 shutil.copy2(ROOT/f'quality/v2/vertical-slice-{name}.json',learning/f'{name}.json')
q=json.loads((learning/'questions.json').read_text())['questions']
catalog=json.loads((learning/'catalog.json').read_text())
allknowledge={n['id'] for n in catalog['knowledge']}
course=json.loads((ROOT/'content/cours.json').read_text())
blocks={b['id']:b for b in course['blocks'] if b.get('id')}
for ident in sorted({n for item in q for n in item['prerequisites']+item['knowledge_ids']} - allknowledge):
 page,anchor=ident.split(':',1)
 if page!='cours':raise ValueError('Unexpected prerequisite for projection slice')
 catalog['knowledge'].append({'id':ident,'label':blocks[anchor]['title'],'chapter':4,'source_refs':[{'path':'content/cours.json','block_id':anchor}]})
catalog['competencies'].append({'id':'competency:projection','label':'Caractériser et calculer une projection','knowledge_ids':sorted({n for item in q for n in item['knowledge_ids']}),'prerequisites':[]})
(learning/'catalog.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
print(target)
