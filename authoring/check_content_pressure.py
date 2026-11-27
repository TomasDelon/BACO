#!/usr/bin/env python3
"""Execute structural negative fixtures in temporary content copies only.

Mathematical/editorial judgments are recorded separately and are not inferred
from this validator. Never touches a personal database or the release registry.
"""
import copy,json,shutil,sys,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from validate_learning import validate,ValidationError

results=[]
with tempfile.TemporaryDirectory(prefix='baco-content-pressure-') as td:
 root=Path(td)
 for rel in [f'content/{x}.json' for x in ['cours','td1','td2','td3','td4','td5']]+[f'content/learning/{x}.json' for x in ['catalog','cards','questions']]:
  dest=root/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/rel,dest)
 validate(root,register=True)
 originals={p:p.read_bytes() for p in (root/'content').rglob('*.json')}
 def save(path,obj):path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
 def negative(ident,reason,mutate,needle):
  for p,data in originals.items():p.write_bytes(data)
  mutate()
  try:validate(root)
  except ValidationError as e:
   assert needle in str(e),(ident,str(e))
   results.append({'id':ident,'fixture':reason,'result':'rejected','observed_error':str(e)})
  else:raise AssertionError('Invalid fixture unexpectedly accepted: '+ident)
 cards=root/'content/learning/cards.json';catalog=root/'content/learning/catalog.json';course=root/'content/cours.json'
 def card_edit(field,value):
  d=json.loads(cards.read_text());d['cards'][0][field]=value;save(cards,d)
 def stale_source():
  d=json.loads(course.read_text());b=next(x for x in d['blocks'] if x.get('id')=='cours-d1');b['children'][0]['source']+=' Fixture: formule changée sans révision.';save(course,d)
 def unversioned():
  d=json.loads(cards.read_text());b=next(x for x in d['cards'] if x['id']=='understanding:norm-comparison');b['answer_blocks'][0]['source']='Les trois normes sont égales.';save(cards,d)
 def cycle():
  d=json.loads(catalog.read_text());d['edges'].append({'source':'cours:cours-t1','target':'cours:cours-d1','type':'requires','rationale':'Fixture: reverse an existing dependency.'});save(catalog,d)
 negative('P08-source-stale','Canonical theorem changed while old source span checksum was retained.',stale_source,'Stale source span')
 negative('P08-semantic-unversioned','A source-derived answer was changed while keeping its semantic revision.',unversioned,'Unversioned semantic edit')
 negative('P15-complexity-unreviewed','Integer complexity present but actual review flag removed.',lambda:card_edit('complexity_reviewed',False),'Complexity not reviewed')
 negative('P15-complexity-out-of-range','Intrinsic complexity set to 0 outside the approved scale.',lambda:card_edit('complexity',0),'Invalid complexity')
 negative('P03-unresolved-prerequisite','Question references an invented course anchor.',lambda:card_edit('prerequisites',['cours:not-a-source']),'Unresolved prerequisites')
 negative('P03-cycle','Dependency reversal creates a cycle between a norm and equivalence of norms.',cycle,'Prerequisite cycle')
report={'schema_version':1,'status':'passed','scope':'Executed negative structural fixtures; no claim of automated mathematical review. Temporary copies only, no production registry or student data altered.','results':results}
(ROOT/'quality/content-pressure-structural.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','negative_fixtures_rejected':len(results),'results':[r['id'] for r in results]},indent=2))
