#!/usr/bin/env python3
"""Assemble reviewed authored sidecars. Does not modify original course/TD/cards."""
from pathlib import Path
import hashlib, json, sys
from copy import deepcopy
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(Path(__file__).resolve().parent))
from modules import MODULES
from hints import HINTS
from metadata import RATIONALES, EXTRA_KNOWLEDGE, EXTRA_TD_QUESTIONS, VISUAL_PLANS, NUMERIC_TARGETS

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def unique_refs(refs):
    result=[];seen=set()
    for r in refs:
        key=(r['path'],r.get('pointer'),r.get('block_id'),r.get('anchor'))
        if key not in seen:
            seen.add(key);result.append(r)
    return result

def main():
    catalog=json.loads((ROOT/'content/learning/catalog.json').read_text())
    comps={c['id']:c for c in catalog['competencies']}
    knowledge={k['id']:k for k in catalog['knowledge']}
    questions=json.loads((ROOT/'content/learning/questions.json').read_text())['questions']
    question_by_id={q['id']:q for q in questions}
    data={'schema_version':1,'revision':'2.1.0','content_version':'2.1.0',
          'provenance':'DERIVED','original_source_hashes':{f'content/{n}.json':sha(ROOT/f'content/{n}.json') for n in ['cours','td1','td2','td3','td4','td5']},
          'pedagogical_basis':[{'title':'The Math Academy Way','version':'2026-08-13 working draft','pages':[74,75,219,220,222,223,271,272,285,286,299,300],
                                 'scope':'Principles of prerequisites, worked examples, fading, retrieval, interleaving and targeted remediation; not a numerical scheduling guarantee.'}],
          'modules':[],'activities':[]}
    for order,m in enumerate(MODULES):
        cid='competency:'+m['slug']; c=comps[cid]; mid='module:'+m['slug']
        prerequisite_ids=list(dict.fromkeys(c['prerequisites']+EXTRA_KNOWLEDGE.get(m['slug'],[])))
        source_refs=deepcopy(c['source_refs'])
        for kid in EXTRA_KNOWLEDGE.get(m['slug'],[]):
            source_refs.extend(deepcopy(knowledge[kid]['source_refs']))
        for qid in EXTRA_TD_QUESTIONS.get(m['slug'],[]):
            q=question_by_id[qid]
            source_refs.extend(deepcopy(q['source_refs']+q['front_refs']+q['back_refs']))
        source_refs=unique_refs(source_refs)
        visual_mode,visual_reason=VISUAL_PLANS[m['slug']]
        module={'id':mid,'competency_id':cid,'title':m['title'],'objective':m['objective'],'order':order,
                'prerequisite_knowledge_ids':prerequisite_ids,
                'course_anchor_ids':list(dict.fromkeys(r['block_id'] for r in source_refs if r.get('block_id') and r['path']=='content/cours.json')),
                'source_refs':source_refs,'activity_ids':[],'revision':'1',
                'visual_plan':{'mode':visual_mode,'rationale':visual_reason,'answer_only':True}}
        stages=[('worked',m['worked']),('guided',m['guided']),('independent-1',m['independent'][0]),('independent-2',m['independent'][1]),('transfer',m['transfer'])]
        for index,(suffix,a) in enumerate(stages):
            aid=f'practice:{m["slug"]}:{suffix}'; kind='independent' if suffix.startswith('independent') else suffix
            activity=dict(deepcopy(a),id=aid,module_id=mid,kind=kind,competency_ids=[cid],source_refs=deepcopy(source_refs),revision='1',provenance='DERIVED',order=index,
                          variant_family=f'family:{m["slug"]}',
                          estimated_minutes=3 if kind in ('worked','guided') else 4 if kind=='independent' else 5,
                          assessment_mode='none' if kind=='worked' else 'objective-and-self' if a['answer_spec'] else 'self',
                          verification_scope='none' if kind=='worked' else 'final-answer-only' if a['answer_spec'] and a['answer_spec']['kind']=='number' else 'selected-answer-only' if a['answer_spec'] else 'learner-reported-reasoning',
                          mathematical_review={'status':'author-reviewed','scope':'Source anchors, hypotheses, solutions, counterexamples, arithmetic and pedagogical sequence. Independent review is recorded separately.'})
            activity['complexity_rationale']=RATIONALES[m['slug']][index]
            if a['answer_spec'] and a['answer_spec']['kind']=='number':
                instruction='Saisir '+NUMERIC_TARGETS[f'{m["slug"]}:{suffix}']+'. Comparer ensuite la justification au corrigé.'
                activity['answer_instruction']=instruction
                activity['front_blocks'].append({'type':'paragraph','source':instruction})
            figure=None
            if aid=='practice:convex-hull:independent-2':
                figure={'type':'image','path':'figures/cours-hull.svg','description':'Triangle de sommets x_1, x_2 et x_3 ; le barycentre g correspond aux trois poids égaux à un tiers.','width':390}
            elif aid=='practice:extreme-points:worked':
                figure={'type':'image','path':'figures/cours-extreme.svg','description':'À gauche, les quatre sommets du carré sont extrémaux et un point intérieur à un côté ne l’est pas. À droite, tous les points du cercle sont extrémaux dans le disque.','width':500}
            elif aid=='practice:separation:worked':
                figure={'type':'image','path':'figures/td4-projection.svg','description':'Le point x est extérieur au disque fermé C ; p est son projeté. Le vecteur x-p est normal à la droite tangente en p, et son produit scalaire avec y-p est négatif ou nul pour tout y du disque.','width':500}
            if figure:
                activity['back_blocks'].append(figure)
                activity['visual_sources']=[{'path':'content/'+figure['path'],'sha256':sha(ROOT/'content'/figure['path'])}]
                module.setdefault('visual_sources',[]).extend(activity['visual_sources'])
            activity['semantic_sha256']=hashlib.sha256(json.dumps(activity,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
            data['activities'].append(activity);module['activity_ids'].append(aid)
        module['diagnostic_activity_ids']=[f'practice:{m["slug"]}:independent-1',f'practice:{m["slug"]}:transfer']
        data['modules'].append(module)
    assert set(c['id'] for c in catalog['competencies'])==set(x['competency_id'] for x in data['modules'])
    (ROOT/'content/learning/paths.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print('Assembled',len(data['modules']),'modules and',len(data['activities']),'activities')
    assert set(HINTS)=={q['id'] for q in questions}
    hints={'schema_version':1,'revision':'2.1.0','provenance':'DERIVED',
           'original_questions_sha256':sha(ROOT/'content/learning/questions.json'),'items':[]}
    for q in questions:
        h=HINTS[q['id']]
        record={'question_id':q['id'],'revision':'1','competency_ids':q['competencies'],
                'hints':[{'level':i+1,'blocks':[{'type':'paragraph','source':t}]} for i,t in enumerate(h['hints'])],
                'common_error':h['common_error'],'source_refs':q['source_refs'],
                'statement_refs':q['front_refs'],'correction_refs':q['back_refs'],
                'original_semantic_sha256':q['semantic_sha256'],
                'mathematical_review':{'status':'author-reviewed','scope':'Progressive method, transformation and key step checked against the exact original question and correction.'}}
        record['semantic_sha256']=hashlib.sha256(json.dumps(record,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        hints['items'].append(record)
    (ROOT/'content/learning/hints.json').write_text(json.dumps(hints,ensure_ascii=False,indent=2)+'\n')
    print('Assembled',len(hints['items']),'original-question hint packs and',sum(len(x['hints']) for x in hints['items']),'progressive hints')
if __name__=='__main__': main()
