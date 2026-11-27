#!/usr/bin/env python3
"""Assemble the permanent, manually authored BACO corpus and curated DAG.

This program does no question generation. Editorial inputs live in recall-specs,
recall_splits, understanding_specs and learning_prerequisites.
"""
import copy,hashlib,json
from pathlib import Path
from understanding_specs import ITEMS
from recall_splits import SPLITS
from learning_prerequisites import PREREQUISITES,COMPETENCIES,REMINDER_MAP,EXTRA_RECALL,EXTERNAL_FOUNDATIONS,EXTERNAL_DEPENDENCIES,REMINDER_DEDUP_RATIONALES,REMINDER_CARD_IDS
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'content/learning'
def digest(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
DOCS={page:json.loads((ROOT/f'content/{page}.json').read_text()) for page in ['cours','td1','td2','td3','td4','td5']}
B={};CHAPTER={};INDEX={};NESTED={};POINTER={};PARENTS={}
for short,deps in EXTERNAL_DEPENDENCIES.items():
 PREREQUISITES[short]=PREREQUISITES[short]+["external:"+d for d in deps]
for page,d in DOCS.items():
 ch=1
 for i,b in enumerate(d['blocks']):
  if b['type']=='chapter':ch=int(b['number'])
  if b.get('id'):
   sid=page+':'+b['id'];B[sid]=b;INDEX[sid]=i;POINTER[sid]=f'/blocks/{i}';CHAPTER[sid]=ch if page=='cours' else {1:1,2:2,3:3,4:4,5:4}[int(page[-1])]
   def scan_nested(parent,ptr):
    for j,child in enumerate(parent.get('children',[])):
     cptr=ptr+f'/children/{j}'
     if child.get('id'):
      nsid=page+':'+child['id'];NESTED[nsid]=child;POINTER[nsid]=cptr;CHAPTER[nsid]=CHAPTER[sid];PARENTS[nsid]=sid
     scan_nested(child,cptr)
   scan_nested(b,POINTER[sid])
LEDGER={e['id']:e for e in json.loads((ROOT/'quality/v1-baseline/cours-source-ledger.json').read_text())['entries']}
def kid(short):return short if ':' in short else 'cours:cours-'+short
def ref(sid,children=False,index=None):
 page,bid=sid.split(':',1);block=B[sid] if sid in B else NESTED[sid]
 r={'path':f'content/{page}.json','block_id':bid,'anchor':bid,'source_sha256':hashlib.sha256((ROOT/f'content/{page}.json').read_bytes()).hexdigest(),'pdf':'Cours/lectures_temp.pdf' if page=='cours' else f'TD{page[-1]}.pdf'}
 if page=='cours' and bid in LEDGER:r['pdf_pages']=LEDGER[bid]['pdf_pages']
 if index is not None:r['pointer']=POINTER[sid]+f'/children/{index}';r['sha256']=digest(block['children'][index])
 else:
  r['sha256']=digest(block)
  if children:r['children_only']=True
 return r
SPECS=[]
for line in (ROOT/'authoring/recall-specs.txt').read_text().splitlines():
 short,comp,c,rest=line.split('|',3);front,reason=rest.rsplit('|',1)
 SPECS.append(dict(key='cours-'+short,bid=short,competency=comp,complexity=int(c),front=front,reason=reason,indices=None))
SPECS+=SPLITS
# Restrict the main quantitative card to its stated objective; the two other
# conclusions have dedicated retrieval cards.
for spec in SPECS:
 if spec['key']=='cours-t53':spec['indices']=[0,1]
 if spec['key']=='cours-t9':spec['indices']=[0,1]
 if spec['key']=='cours-t10':spec['indices']=[0,1]
 if spec['key']=='cours-d35':spec['indices']=[0,1]
knowledge=[];cards=[];edges=[];maps=[]
EXTERNAL_LABELS={'external:'+x[0]:x[1] for x in EXTERNAL_FOUNDATIONS}
def label(sid):return EXTERNAL_LABELS[sid] if sid in EXTERNAL_LABELS else B[sid].get('title',sid)
for n,(short,title,description,usage) in enumerate(EXTERNAL_FOUNDATIONS):
 knowledge.append({'id':'external:'+short,'label':title,'category':'foundation','chapter':0,'order':n,'canonical_statement_ref':None,'source_refs':[],'usage_refs':[ref(kid(x)) for x in usage],'prerequisites':[],'revision':'1','provenance':'EXTERNAL_ASSUMED','external':True,'description':description,'rationale':'Prérequis antérieur explicitement supposé; les références d’usage indiquent où il intervient, sans attribuer au cours une définition absente.'})
for sid,b in B.items():
 if not (sid.startswith('cours:') and b['type']=='callout' and b['kind'] not in ['example','proof','warning']):continue
 short=b['id'][6:];pre=[kid(x) for x in PREREQUISITES[short]]
 knowledge.append({'id':sid,'label':b.get('title') or b['id'],'category':b['kind'],'chapter':CHAPTER[sid],'order':INDEX[sid],'canonical_statement_ref':ref(sid,True),'source_refs':[ref(sid)],'prerequisites':pre,'revision':'1','provenance':'SOURCE'})
 for dep in pre:
  edges.append({'source':dep,'target':sid,'type':'requires','rationale':f"L’énoncé {b.get('title',b['id'])} utilise la notion ou le résultat « {label(dep)} » pour son objet, ses hypothèses ou sa justification."})
for spec in SPECS:
 sid=kid(spec['bid']);b=B[sid];indices=spec['indices'];refs=[ref(sid,index=i) for i in indices] if indices is not None else [ref(sid,True)]
 # Keep canonical text, but trim dangling prose at an approved exact sentence boundary.
 trim_rules={'affine-hull-combinations':(0,' En particulier,'),'extreme-nested-convexes':(2,' Pour une bijection affine'),'concavity-definition':(2,'La fonction $f$ est concave'),'gamma-zero':(2,'On note $\\Gamma_0'),'liminf-eventual-order':(2,' Les deux inégalités de somme'),'loewner-order':(2,'Pour $A,B')}
 if spec['key'] in trim_rules:
  ix,marker=trim_rules[spec['key']];rr=next(r for r in refs if r.get('pointer')==POINTER[sid]+f'/children/{ix}');text=b['children'][ix]['source'];at=text.index(marker)
  rr['source_slice']=[at,len(text)] if spec['key'] in ['concavity-definition','gamma-zero','loewner-order'] else [0,at]
 if spec['key']=='cours-t54':
  context=DOCS['cours']['blocks'][295];text=context['source']
  refs.insert(0,{'path':'content/cours.json','pointer':'/blocks/295','anchor':'cours-sec-4-6','sha256':digest(context),'source_slice':[text.index('$C'),len(text)],'pdf':'Cours/lectures_temp.pdf','pdf_pages':[81],'role':'section-hypotheses'})
 cards.append({'id':'recall:'+spec['key'],'type':'card','revision':'1','status':'active','category':'recall','complexity':spec['complexity'],'complexity_rationale':spec['reason'],'complexity_reviewed':True,'knowledge_ids':[sid],'competencies':['competency:'+spec['competency']],'prerequisites':[kid(x) for x in PREREQUISITES[spec['bid']]],'chapter':CHAPTER[sid],'order':INDEX[sid]*100,'front_blocks':[{'type':'paragraph','source':spec['front']}],'answer_refs':refs,'source_refs':[ref(sid)],'grading_criteria':[spec['reason']],'author_review':{'status':'author-reviewed','method':'Question confrontée au bloc source complet, hypothèses réintroduites au recto, cible et complexité relues.','independent':False}})
EXTRA_RATIONALES={
 'td1:method-linear':'Méthode opérationnelle distincte de la définition : identifier puis contrôler le reste. Le rappel est conservé comme connaissance dérivée, sans dupliquer la définition.',
 'td2:convex-proof':'Méthode de vérification des contraintes, distincte de la définition formelle de convexité.',
 'td2:distance-sets':'Définition de la distance entre ensembles et preuve par deux bornes, non identique à la distance de deux points.',
 'td4:td4-convex-gradient':'Le rappel utilise la seule différentiabilité sur tout R^n, plus générale que la formulation C1 du callout canonique du cours. Il reçoit une identité propre.',
 'td4:td4-direction':'Le rappel admet la seule différentiabilité et ajoute l’admissibilité géométrique des segments; ces hypothèses diffèrent du corollaire C1 du cours.',
 'td5:td5-spectral':'Le rappel ajoute explicitement la forme quadratique de A inverse dans une base propre positive. La décomposition spectrale seule ne couvre pas cette expression opérationnelle.',
 'td5:td5-condition':'Définition dédiée du conditionnement spectral et du cas égal à un; elle complète les exemples de régularité du cours.'}
for sid,comp,c,front,reason,pre in EXTRA_RECALL:
 b=B[sid];knowledge.append({'id':sid,'label':b['title'],'category':b['kind'],'chapter':CHAPTER[sid],'order':500+INDEX[sid],'canonical_statement_ref':ref(sid,True),'source_refs':[ref(sid)],'prerequisites':[kid(x) for x in pre],'revision':'1','provenance':'DERIVED','dedup_rationale':EXTRA_RATIONALES[sid]})
 for dep in pre:edges.append({'source':kid(dep),'target':sid,'type':'requires','rationale':reason})
 cards.append({'id':'recall:'+sid,'type':'card','revision':'1','status':'active','category':'recall','complexity':c,'complexity_rationale':reason,'complexity_reviewed':True,'knowledge_ids':[sid],'competencies':['competency:'+comp],'prerequisites':[kid(x) for x in pre],'chapter':CHAPTER[sid],'order':(500+INDEX[sid])*100,'front_blocks':[{'type':'paragraph','source':front}],'answer_refs':[ref(sid,True)],'source_refs':[ref(sid)],'grading_criteria':[reason],'author_review':{'status':'author-reviewed','method':EXTRA_RATIONALES[sid],'independent':False}})
TD_SUPPORT={
 'dual-cone-inclusion':('td2:correction-12','td2:exo-12'),
 'normal-cone-interior':('td2:correction-9','td2:exo-9'),
 'gauge-triangle':('td2:correction-10','td2:exo-10'),
 'optimal-step-orthogonality':('td5:correction-2','td5:exo-2'),
 'constant-step-boundary':('td5:correction-4','td5:exo-4'),
 'conditioning-one-step':('td5:td5-condition','td5:correction-4'),
 'kantorovich-weight-choice':('td5:correction-1','td5:exo-1'),
 'projection-hyperplane-form':('td2:td2-ex6-zero',),
 'strong-shift':('td3:td3-module-fixe',),
 'hessian-global':('td3:td3-domaine-hessienne',),
 'direction-not-linear':('td3:td3-gradient-existence',)}
for u in ITEMS:
 ks=[kid(x) for x in u['knowledge']];sources=list(dict.fromkeys(ks+['cours:'+x for x in u['occurrences']]+list(TD_SUPPORT.get(u['key'],[]))))
 cards.append({'id':'understanding:'+u['key'],'type':'card','revision':'1','status':'active','category':'understanding','complexity':u['complexity'],'complexity_rationale':u['reason'],'complexity_reviewed':True,'knowledge_ids':ks,'competencies':['competency:'+u['competency']],'prerequisites':ks,'chapter':max(CHAPTER[k] for k in ks),'order':max(INDEX[k] for k in ks)*100+50,'front_blocks':[{'type':'paragraph','source':u['front']}],'answer_blocks':u['back'] if isinstance(u['back'],list) else [{'type':'paragraph','source':u['back']}],'source_refs':[ref(s) for s in sources],'grading_criteria':[u['reason'],'La réponse doit être justifiée par le calcul, le contre-exemple ou la condition décisive indiqués au verso.'],'pedagogical_purpose':u['reason'],'expected_reasoning':' '.join(b.get('source',b.get('tex','')) for b in u['back']) if isinstance(u['back'],list) else u['back'],'provenance':'DERIVED','author_review':{'status':'author-reviewed','method':'Vérification du cadre, du premier geste, des signes, des quantificateurs et du contre-exemple ou de la déduction; objectif propre sans titre révélateur.','independent':False}})
for c in cards:
 if c['id']=='understanding:projection-hyperplane-form':c['prerequisites'].append('external:orthogonal-complements')
questions_path=OUT/'questions.json';questions=json.loads(questions_path.read_text())['questions'] if questions_path.exists() else []
competencies=[]
for short,(label,krefs) in COMPETENCIES.items():
 ident='competency:'+short;ks=[kid(k) for k in krefs.split()]
 competencies.append({'id':ident,'label':label,'knowledge_ids':ks,'prerequisites':ks,'card_ids':[c['id'] for c in cards if ident in c['competencies']],'question_ids':[q['id'] for q in questions if ident in q['competencies']],'revision':'1','source_refs':[ref(k) for k in ks]})
 for k in ks:edges.append({'source':k,'target':ident,'type':'requires','rationale':f'La compétence « {label} » mobilise directement « {B[k].get("title",k)} ».'})
next(c for c in competencies if c['id']=='competency:projection')['prerequisites'].append('external:orthogonal-complements')
edges.append({'source':'external:orthogonal-complements','target':'competency:projection','type':'requires','rationale':'Le calcul d’un projeté sur un hyperplan identifie le déplacement normal à partir de (ker a^T) perpendiculaire = Vect(a). La caractérisation générale sur un convexe n’utilise pas cette identité.'})
for sid,b in B.items():
 if b['type']!='callout':continue
 if sid.startswith('cours:'):
  if b['kind'] in ['proof','example','warning']:
   related=[u for u in ITEMS if b['id'] in u['occurrences']];ks=list(dict.fromkeys(kid(k) for u in related for k in u['knowledge']));cids=['understanding:'+u['key'] for u in related]
   why='Occurrence de '+b['kind']+' reliée aux questions conceptuelles qui vérifient son argument, sa distinction ou son contre-exemple. Pas de mémorisation d’une preuve complète.'
  else:
   ks=[sid];cids=[c['id'] for c in cards if c['category']=='recall' and sid in c['knowledge_ids']];why='Énoncé canonique conservé comme source unique; objectifs distincts décomposés en rappels ciblés sans recopier les réponses.'
  qids=[]
 elif b['id'].startswith('correction-'):
  page=sid.split(':')[0];ex='exo-'+b['id'].split('-')[-1];qs=[q for q in questions if q['td']==page and q['exercise']==ex];ks=list(dict.fromkeys(k for q in qs for k in q['knowledge_ids']));cids=[];qids=[q['id'] for q in qs];why='Correction originale reliée à ses feuilles de questions explicitement révisables; elle n’est pas dupliquée comme carte de mémoire.'
 else:
  ks=[kid(k) for k in REMINDER_MAP[sid]];cids=REMINDER_CARD_IDS.get(sid,['recall:'+sid]);qids=[]
  why=EXTRA_RATIONALES[sid] if sid in EXTRA_RATIONALES else REMINDER_DEDUP_RATIONALES[sid]
 maps.append({'source_id':sid,'source_ref':ref(sid),'knowledge_ids':ks,'card_ids':cids,'question_ids':qids,'dedup_rationale':why})
knowledge.sort(key=lambda k:(k['chapter'],k['order'],k['id']));cards.sort(key=lambda c:(c['order'],c['id']))
# New atomic objective is physically appended to keep already compiled batches stable.
# Its pedagogical order field still places it beside p7 in the study queue.
new_cluster_card=next(c for c in cards if c['id']=='recall:liminf-cluster-values');cards.remove(new_cluster_card);cards.append(new_cluster_card)
assert len(maps)==345 and len(knowledge)==161
assert len({c['id'] for c in cards})==len(cards)
assert {m['source_id'] for m in maps}=={s for s,b in B.items() if b['type']=='callout'}
for m in maps:assert m['card_ids'] or m['question_ids'],m['source_id']
NESTED_TARGETS={
 'td2:td2-ex6-zero':(['understanding:projection-hyperplane-form'],['td2:e6'],'Le cas a=0 est conservé dans la question source; la carte reliée explicite la nécessité de a non nul avant toute division.'),
 'td3:td3-domaine-hessienne':(['understanding:hessian-global','understanding:relative-interior'],['td3:e15:q5'],'Le critère hessien requiert un ouvert; la distinction d’espace ambiant est ciblée par la seconde carte et le contre-exemple complet demeure dans la question source.'),
 'td3:td3-module-fixe':(['understanding:strong-shift'],['td3:e15:q8'],'La carte conserve un même module fixé dans la soustraction quadratique; la question source confronte explicitement existence d’un module et valeur imposée.'),
 'td3:td3-gradient-existence':(['understanding:direction-not-linear'],['td3:e16'],'Le contre-exemple de la valeur absolue montre précisément pourquoi convexité et dérivées directionnelles ne garantissent pas un gradient.')
}
nested_maps=[]
bycard={c['id']:c for c in cards};byq={q['id']:q for q in questions}
for sid,(cids,qids,why) in NESTED_TARGETS.items():
 ks=list(dict.fromkeys(k for ident in cids+qids for k in (bycard.get(ident) or byq[ident])['knowledge_ids']))
 nested_maps.append({'source_id':sid,'parent_source_id':PARENTS[sid],'source_ref':ref(sid),'knowledge_ids':ks,'card_ids':cids,'question_ids':qids,'dedup_rationale':why})
assert set(NESTED_TARGETS)=={sid for sid,b in NESTED.items() if b['type']=='callout'}
catalog={'schema_version':1,'content_version':'2.0.0','knowledge':knowledge,'competencies':competencies,'edges':edges,'callout_map':maps,'nested_callout_map':nested_maps,'source_policy':'Canonical V1.1 mathematical JSON is immutable. Derived questions are separately authored and source-referenced. No generated review evidence.','pedagogy':{'reference':'The Math Academy Way, working draft 13 August 2026','consulted_pages':[74,75,219,285,299,300],'adaptations':['Prérequis directs et explicites','Sous-objectifs et premier geste','Récupération avant lecture de la réponse','Remédiation sans crédit automatique'],'limitations':'Les classifications et intervalles de BACO sont des choix de conception, sans garantie empirique individuelle; FSRS est distinct de HSRS.'}}
OUT.mkdir(parents=True,exist_ok=True)
(OUT/'catalog.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
(OUT/'cards.json').write_text(json.dumps({'schema_version':1,'content_version':'2.0.0','cards':cards},ensure_ascii=False,indent=2)+'\n')
review={'status':'author-reviewed','independent':False,'knowledge':len(knowledge),'cards':len(cards),'recall':sum(c['category']=='recall' for c in cards),'understanding':sum(c['category']=='understanding' for c in cards),'competencies':len(competencies),'edges':len(edges),'callouts':len(maps),'canonical_numbered_statements_reviewed':146,'external_foundations':len(EXTERNAL_FOUNDATIONS),'nested_callouts':len(nested_maps),'source_reference':'All current canonical V1.1 statements and card targets reviewed by the author. Original PDF contexts checked for global hypotheses and flagged edge cases; this is not a claim of independent review of all source pages.','items':[{'id':c['id'],'status':'author-reviewed','complexity':c['complexity'],'rationale':c['complexity_rationale'],'source_refs':c['source_refs'],'objective':c.get('pedagogical_purpose',c['grading_criteria'][0])} for c in cards]}
(ROOT/'quality/content-review-author.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in review.items() if k!='items'},ensure_ascii=False,indent=2))
