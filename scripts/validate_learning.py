#!/usr/bin/env python3
"""Strict source, identity, coverage and dependency checks for BACO learning data.

These checks deliberately do not claim to prove mathematical correctness. That
gate is recorded separately in item-level author and independent review ledgers.
"""
from __future__ import annotations
import argparse
from collections import Counter
import copy
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parents[1]

def digest(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

def walk(nodes):
    for b in nodes:
        yield b
        yield from walk(b.get('children',[]))

class ValidationError(ValueError):pass

def require(ok,message):
    if not ok:raise ValidationError(message)

def resolve(root,ref,check_hash=True):
    require(isinstance(ref,dict),'Reference must be an object')
    name=ref.get('path',ref.get('json_path'))
    require(name in {f'content/{x}.json' for x in ['cours','td1','td2','td3','td4','td5']},'Unapproved source path '+str(name))
    source=json.loads((root/name).read_text())
    if 'pointer' in ref:
        require(re.fullmatch(r'/blocks/\d+(?:/children/\d+)*',ref['pointer']) is not None,'Invalid block pointer')
        block=source
        try:
            for part in ref['pointer'].strip('/').split('/'):block=block[int(part)] if isinstance(block,list) else block[part]
        except (KeyError,ValueError,IndexError):raise ValidationError('Unresolved source span '+ref['pointer'])
    else:
        anchor=ref.get('block_id',ref.get('anchor'))
        matches=[b for b in walk(source['blocks']) if b.get('id')==anchor]
        require(len(matches)==1,'Unresolved source anchor '+str(anchor));block=matches[0]
    if check_hash and 'sha256' in ref:require(ref['sha256']==digest(block),'Stale source span '+str(ref))
    block=copy.deepcopy(block)
    if 'source_slice' in ref:
        bounds=ref['source_slice'];require(isinstance(bounds,list) and len(bounds)==2 and all(type(n)is int for n in bounds),'Invalid slice')
        a,b=bounds;require(block.get('type')=='paragraph' and 0<=a<b<=len(block['source']),'Out-of-range paragraph slice')
        block['source']=block['source'][a:b]
    return block['children'] if ref.get('children_only') else [block]

def blocks_for(root,item,side):
    if side=='front':
        require(isinstance(item.get('front_blocks'),list) and item['front_blocks'],'Missing front '+item['id'])
        return item['front_blocks']
    if item.get('answer_refs') or item.get('answer_ref'):
        refs=item.get('answer_refs',item.get('answer_ref'));refs=refs if isinstance(refs,list) else [refs]
        return [b for ref in refs for b in resolve(root,ref)]
    answer=item.get('answer_blocks',item.get('back_blocks'))
    require(isinstance(answer,list) and answer,'Missing answer '+item['id']);return answer

def validate(root=ROOT,register=False,require_rendered=False):
    root=Path(root);folder=root/'content/learning'
    catalog=json.loads((folder/'catalog.json').read_text());cards_doc=json.loads((folder/'cards.json').read_text());questions_doc=json.loads((folder/'questions.json').read_text())
    cards=cards_doc['cards'];questions=questions_doc['questions'];items=cards+questions
    require(catalog.get('content_version')==cards_doc.get('content_version')==questions_doc.get('content_version'),'Content versions disagree')
    ids=[i['id'] for i in items];require(len(ids)==len(set(ids)),'Duplicate learning identity')
    nodes=catalog['knowledge']+catalog['competencies'];node_ids=[n['id'] for n in nodes];require(len(node_ids)==len(set(node_ids)),'Duplicate knowledge/competency identity')
    known=set(node_ids);require(not known.intersection(ids),'Learning and knowledge identities overlap');by_id={i['id']:i for i in items};registry_items={};registry_nodes={};source_hashes={}
    for page in ['cours','td1','td2','td3','td4','td5']:
        p=root/f'content/{page}.json';source_hashes[str(p.relative_to(root))]=hashlib.sha256(p.read_bytes()).hexdigest()
    for item in items:
        ident=item['id'];require(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9:._-]{0,180}',ident) is not None,'Invalid ID '+ident)
        require(item.get('status') in {'active','retired'},'Missing status '+ident);require(isinstance(item.get('revision'),str) and item['revision'],'Missing revision '+ident)
        require(type(item.get('complexity')) is int and 1<=item['complexity']<=5,'Invalid complexity '+ident)
        require(isinstance(item.get('complexity_rationale'),str) and len(item['complexity_rationale'].strip())>=15,'Missing specific complexity rationale '+ident)
        require(item.get('complexity_reviewed') is True,'Complexity not reviewed '+ident)
        for field in ['knowledge_ids','competencies','prerequisites']:
            require(isinstance(item.get(field),list),'Missing '+field+' '+ident)
            require(len(item[field])==len(set(item[field])),'Duplicate '+field+' '+ident)
            for ref in item[field]:require(ref in known,'Unresolved '+field+' '+ref+' on '+ident)
        require(item['knowledge_ids'] and item['competencies'],'Untargeted item '+ident)
        front=blocks_for(root,item,'front');back=blocks_for(root,item,'back')
        for b in walk(front+back):
            require(b.get('type') in {'paragraph','equation','callout','image','illustration','table','center','code'},'Unsupported fragment block '+str(b.get('type')))
            if b['type']=='paragraph':require(isinstance(b.get('source'),str) and b['source'].strip(),'Empty paragraph '+ident)
            if b['type']=='equation':require(isinstance(b.get('tex'),str) and b['tex'].strip(),'Empty equation '+ident)
        require(item.get('source_refs'),'Missing provenance '+ident)
        for ref in item['source_refs']:
            if isinstance(ref,dict) and (ref.get('pointer') or ref.get('block_id') or ref.get('anchor')):resolve(root,ref)
        semantic=digest({'front':front,'back':back})
        item['semantic_hash']=semantic
        registry_items[ident]={'type':'card' if item in cards else 'exercise','status':item['status'],'revision':item['revision'],'semantic_hash':semantic}
        if item in cards:
            require(item.get('category') in {'recall','understanding'},'Unknown card type '+ident)
            require(isinstance(item.get('grading_criteria'),list) and item['grading_criteria'],'Missing grading criteria '+ident)
            if item['category']=='understanding':
                require(item.get('pedagogical_purpose') and item.get('expected_reasoning'),'Missing conceptual reasoning objective '+ident)
        else:
            for field in ['statement_spans','correction_spans','front_refs','back_refs']:
                require(item.get(field),'Missing source mapping '+field+' '+ident)
                for ref in item[field]:resolve(root,ref)
            expected_front=[x['block'] for x in item.get('front_context_additions',[])]+[b for ref in item['front_refs'] for b in resolve(root,ref)]
            expected_back=[x['block'] for x in item.get('back_context_additions',[])]+[b for ref in item['back_refs'] for b in resolve(root,ref)]
            require(front==expected_front,'Front differs from source projection '+ident)
            require(back==expected_back,'Correction differs from source projection '+ident)
            for add in item.get('front_context_additions',[])+item.get('back_context_additions',[]):require(add.get('rationale') or add.get('reason'),'Unjustified context addition '+ident)
            require(item.get('mark_anchor'),'Missing mark target '+ident)
            anchor=item['mark_anchor'];original=resolve(root,{'path':f'content/{item["td"]}.json','pointer':anchor['pointer'],'sha256':anchor['sha256']})[0]
            if anchor.get('source_label'):
                require('\\textbf{'+anchor['source_label']+'}' in original.get('source',''),'Mark label not in original statement '+ident)
            for dependency in item.get('depends_on_questions',[]):require(dependency in by_id,'Unresolved question dependency '+dependency)
    graph={i:[] for i in known}
    for edge in catalog['edges']:
        a,b=edge.get('source',edge.get('from')),edge.get('target',edge.get('to'))
        require(a in known and b in known and a!=b,'Invalid graph endpoint')
        require(edge.get('type') in {'requires','related'},'Invalid edge type');require(edge.get('rationale') or edge.get('justification'),'Unjustified graph edge')
        if edge['type']=='requires':graph[b].append(a)
    visiting=set();done=set()
    def visit(n):
        require(n not in visiting,'Prerequisite cycle at '+n)
        if n in done:return
        visiting.add(n)
        for dep in graph[n]:visit(dep)
        visiting.remove(n);done.add(n)
    for n in graph:visit(n)
    for node in nodes:
        require(node.get('label'),'Missing graph label '+node['id'])
        require(node.get('revision'),'Missing graph revision '+node['id'])
        for field in ['prerequisites','knowledge_ids']:
            for ident in node.get(field,[]):require(ident in known,'Unresolved graph '+field+' '+ident)
        for field in ['card_ids','question_ids']:
            for ident in node.get(field,[]):require(ident in by_id,'Unresolved graph learning link '+ident)
        require(set(node.get('prerequisites',[]))==set(graph[node['id']]),'Graph/node prerequisites disagree '+node['id'])
        for ref in node.get('source_refs',[])+node.get('usage_refs',[]):
            if isinstance(ref,dict) and (ref.get('pointer') or ref.get('block_id')):resolve(root,ref)
        canonical=node.get('canonical_statement_ref')
        if canonical:resolve(root,canonical)
        if node.get('external'):require(not canonical and node.get('provenance')=='EXTERNAL_ASSUMED','External prerequisite has fictitious canonical attribution')
        registry_nodes[node['id']]={'type':'knowledge' if node in catalog['knowledge'] else 'competency','status':node.get('status','active'),'revision':str(node['revision'])}
    expected_callouts={};nested_callouts={};expected_exercises=set()
    for page in ['cours','td1','td2','td3','td4','td5']:
        source=json.loads((root/f'content/{page}.json').read_text())
        for block in source['blocks']:
            if block['type']=='callout':
                key=page+':'+block['id'];expected_callouts[key]=block
                if page!='cours' and block['id'].startswith('correction-'):expected_exercises.add((page,'exo-'+block['id'].split('-')[-1]))
                for child in walk(block.get('children',[])):
                    if child['type']=='callout':nested_callouts[page+':'+child['id']]=child
    maps=catalog['callout_map'];mapped=[m['source_id'] for m in maps]
    require(len(mapped)==len(set(mapped)),'Duplicate callout occurrence mapping')
    require(set(mapped)==set(expected_callouts),'Callout coverage mismatch: '+str(set(expected_callouts)^set(mapped)))
    require(len(expected_callouts)==345,'Unexpected baseline callout count')
    nested_maps=catalog.get('nested_callout_map',[])
    require({m['source_id'] for m in nested_maps}==set(nested_callouts),'Nested callout coverage mismatch')
    require(len(nested_maps)==len(nested_callouts),'Duplicate nested callout mapping')
    for m in maps+nested_maps:
        require(m.get('dedup_rationale'),'Missing mapping rationale '+m['source_id'])
        require(m.get('card_ids') or m.get('question_ids'),'Empty learning mapping '+m['source_id'])
        for n in m.get('knowledge_ids',[]):require(n in known,'Unknown mapped knowledge '+n)
        for n in m.get('card_ids',[])+m.get('question_ids',[]):require(n in by_id,'Unknown mapped item '+n)
    actual_exercises={(q['td'],q['exercise']) for q in questions};require(actual_exercises==expected_exercises and len(actual_exercises)==52,'Exercise coverage mismatch')
    leaves=[leaf for q in questions for leaf in q.get('leaf_ids',[])];require(len(leaves)==len(set(leaves)),'Leaf assessed in multiple units')
    require(all(q.get('leaf_ids') for q in questions),'Missing assessed leaf')
    comprehension={c for i in cards if i['category']=='understanding' and i['status']=='active' for c in i['competencies']}
    require({n['id'] for n in catalog['competencies']}<=comprehension,'Competencies without comprehension coverage')
    path=folder/'id-registry.json'
    if path.exists():
        prior_registry=json.loads(path.read_text());old=prior_registry['items']
        for ident,prior in old.items():
            require(ident in registry_items,'Missing retired or active identity '+ident)
            now=registry_items[ident];require(prior['type']==now['type'],'Identity changes type '+ident)
            require(prior['status']!='retired' or now['status']=='retired','Retired identity reused '+ident)
            require(prior['semantic_hash']==now['semantic_hash'] or prior['revision']!=now['revision'],'Unversioned semantic edit '+ident)
        for ident,prior in prior_registry.get('nodes',{}).items():
            require(ident in registry_nodes,'Missing registered knowledge/competency '+ident)
            require(prior['type']==registry_nodes[ident]['type'],'Graph identity changes type '+ident)
            require(prior['status']!='retired' or registry_nodes[ident]['status']=='retired','Retired graph identity reused '+ident)
    elif not register:raise ValidationError('Missing immutable ID registry. Register the reviewed first release explicitly.')
    if register:
        path.write_text(json.dumps({'schema_version':1,'content_version':catalog['content_version'],'items':registry_items,'nodes':registry_nodes,'source_sha256':source_hashes,'retired_ids':[i for i,x in {**registry_items,**registry_nodes}.items() if x['status']=='retired'],'aliases':{}},ensure_ascii=False,indent=2)+'\n')
        (folder/'cards.json').write_text(json.dumps(cards_doc,ensure_ascii=False,indent=2)+'\n');(folder/'questions.json').write_text(json.dumps(questions_doc,ensure_ascii=False,indent=2)+'\n')
    if require_rendered:
        fragments=json.loads((root/'assets/learning/fragments.json').read_text())
        require(set(fragments)=={i['id'] for i in items if i['status']=='active'},'Compiled fragment coverage mismatch')
        for item in items:
            if item['status']=='retired':continue
            for side in ['front','back']:
                f=fragments[item['id']];require(f.get(side+'_html'),'Empty compiled side')
                require(f.get(side+'_source_digest')==digest(blocks_for(root,item,side)),'Stale compiled fragment '+item['id'])
    report={'status':'passed','scope':'Structural/source/identity/coverage only; mathematical review is separate','version':catalog['content_version'],'exercises':52,'review_units':len(questions),'leaves':len(leaves),'units_by_td':dict(Counter(q['td'] for q in questions)),'cards':dict(Counter(c['category'] for c in cards)),'callouts':len(maps),'nested_callouts':len(nested_maps),'knowledge':len(catalog['knowledge']),'competencies':len(catalog['competencies']),'edges':len(catalog['edges']),'complexity':dict(Counter(str(i['complexity']) for i in items)),'source_sha256':source_hashes}
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT);p.add_argument('--register',action='store_true');p.add_argument('--rendered',action='store_true');p.add_argument('--report',type=Path);a=p.parse_args()
    try:
        report=validate(a.root,a.register,a.rendered)
        if a.report:a.report.parent.mkdir(parents=True,exist_ok=True);a.report.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
        print(json.dumps(report,ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError) as e:print('FAIL:',e,file=sys.stderr);sys.exit(1)
