#!/usr/bin/env python3
"""Compile reviewed learning sources with the genuine MathReact publisher.

The immutable source references, not HTML, define every fragment. Compilation
is batched; extraction only separates already validated canonical components.
"""
from __future__ import annotations
import argparse
import copy
import hashlib
import json
import os
import shutil
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]

def digest(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def at_pointer(document,pointer):
    node=document
    for token in pointer.strip('/').split('/'):
        token=token.replace('~1','/').replace('~0','~')
        node=node[int(token)] if isinstance(node,list) else node[token]
    return node

def source_ref(ref):
    if isinstance(ref,str):
        page,anchor=ref.split(':',1);ref={'path':f'content/{page}.json','block_id':anchor}
    path=ROOT/ref.get('path',ref.get('json_path','content/cours.json'))
    document=json.loads(path.read_text())
    if ref.get('pointer'):node=at_pointer(document,ref['pointer'])
    else:
        anchor=ref.get('block_id',ref.get('anchor',ref.get('id')))
        def walk(blocks):
            for b in blocks:
                yield b
                yield from walk(b.get('children',[]))
        node=next(b for b in walk(document['blocks']) if b.get('id')==anchor)
    node=copy.deepcopy(node)
    if 'source_slice' in ref:
        a,b=ref['source_slice'];node['source']=node['source'][a:b]
    if ref.get('children_only'):return node['children']
    return [node]

def item_blocks(item,side):
    field='front_blocks' if side=='front' else 'answer_blocks' if item.get('answer_blocks') else 'back_blocks'
    blocks=item.get(field)
    if blocks:return copy.deepcopy(blocks)
    refs=item.get('answer_refs',item.get('answer_ref')) if side=='back' else item.get('front_refs')
    if refs:
        if not isinstance(refs,list):refs=[refs]
        return [block for ref in refs for block in source_ref(ref)]
    raise ValueError(f'Missing {side} source for {item["id"]}')

def source_links(item):
    links=[]
    if item.get('td'):
        links.append({'href':item['td']+'.html#question-'+item['id'].replace(':','-'),'label':item['td'].upper().replace('TD','TD ')+' · Exercice '+item['exercise'].replace('exo-','')+' '+item.get('label','')})
    for ref in item.get('source_refs',[]):
        if isinstance(ref,str) and ':' in ref:
            page,anchor=ref.split(':',1)
            if page in ['cours','td1','td2','td3','td4','td5']:links.append({'href':page+'.html#'+anchor,'label':'Cours' if page=='cours' else page.upper()})
        elif isinstance(ref,dict):
            href=ref.get('href')
            anchor=ref.get('block_id',ref.get('anchor'))
            page=Path(ref.get('path',ref.get('json_path',''))).stem
            if not href and anchor and page in ['cours','td1','td2','td3','td4','td5']:href=page+'.html#'+anchor
            if href and not (item.get('td')==page and anchor==item.get('exercise')):links.append({'href':href,'label':ref.get('label','Cours' if page=='cours' else page.upper())})
    return list({l['href']:l for l in links}.values())

def compile_sources(runtime,publisher,batch_size=30,only=None):
    cards=json.loads((ROOT/'content/learning/cards.json').read_text())['cards']
    questions=json.loads((ROOT/'content/learning/questions.json').read_text())['questions']
    items=[i for i in cards+questions if i.get('status','active')=='active' and (not only or i['id'] in only)]
    generated=ROOT/'build/learning';generated.mkdir(parents=True,exist_ok=True)
    entries=[];batches=[];failures=[]
    for item in items:
        for side in ['front','back']:
            blocks=item_blocks(item,side)
            fid='fragment-'+hashlib.sha256((item['id']+'/'+side).encode()).hexdigest()[:20]
            ids={}
            def remap(nodes):
                for n in nodes:
                    if n.get('id'):
                        old=n['id'];n['id']=fid+'-'+old;ids[old]=n['id']
                    if n['type']=='image':
                        image_path=Path(n['path'])
                        if not image_path.is_absolute():
                            candidates=[ROOT/'content'/image_path,ROOT/'content/learning'/image_path,ROOT/image_path]
                            image_path=next((p.resolve() for p in candidates if p.is_file()),candidates[0].resolve())
                        n['path']=os.path.relpath(image_path,generated)
                    if n.get('children'):remap(n['children'])
            remap(blocks)
            def relink(nodes):
                for n in nodes:
                    for link in n.get('links',[]):
                        if link.get('target') in ids:link['target']=ids[link['target']]
                    if n.get('children'):relink(n['children'])
            relink(blocks)
            entries.append({'item_id':item['id'],'side':side,'fragment_id':fid,'source_digest':digest(item_blocks(item,side)),
                            'source_links':source_links(item),'block':{'type':'callout','id':fid,'kind':'proof','title':'Question' if side=='front' else 'Correction','children':blocks}})
    for start in range(0,len(entries),batch_size):
        group=entries[start:start+batch_size];name=f'fragments-{start//batch_size:03d}'
        doc={'schemaVersion':2,'id':name,'title':'BACO · Banque de révision','language':'fr','blocks':[e['block'] for e in group]}
        src=generated/(name+'.json');src.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
        # This is a source-preserving study projection. Existing figures remain
        # present, with no redesign of approved teaching components.
        plan={'version':1,'scope':'unchanged-visual-maintenance','scopeReason':'Projection de sources BACO approuvées dans le format de révision demandé, avec conservation des figures originales et des composants MathReact.'}
        src.with_suffix('.visual-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
        prefix=generated/(name+'-compiled');receipt=Path(str(prefix)+'.publish.json')
        expected=hashlib.sha256(src.read_bytes()).hexdigest()
        cached=json.loads(receipt.read_text()) if receipt.exists() else {}
        if cached.get('inputSHA256')!=expected or cached.get('status')!='complete' or not Path(str(prefix)+'.html').exists():
            print('Compiling',name,'fragments',len(group),flush=True)
            result=subprocess.run([sys.executable,str(publisher),str(src),str(prefix),'--runtime',str(runtime)])
            if result.returncode:
                failures.append(name)
                if receipt.exists():
                    failure_folder=ROOT/'quality/v2/build-failures';failure_folder.mkdir(parents=True,exist_ok=True)
                    shutil.copy2(receipt,failure_folder/(name+'-'+expected[:12]+'.publish.json'))
                continue
        receipt_data=json.loads(receipt.read_text())
        if receipt_data.get('status')!='complete' or not receipt_data.get('htmlValidated'):raise RuntimeError('Incomplete actual publisher receipt: '+str(receipt))
        receipt_folder=ROOT/'quality/v2/publish';receipt_folder.mkdir(parents=True,exist_ok=True)
        shutil.copy2(receipt,receipt_folder/receipt.name)
        batches.append({'path':str(prefix)+'.html','receipt':str(receipt),'entries':[{k:v for k,v in e.items() if k!='block'} for e in group]})
    if failures:raise RuntimeError('MathReact validation blocked these batches; no fragments published: '+', '.join(failures))
    manifest=generated/'extract-manifest.json';manifest.write_text(json.dumps({'batches':batches},ensure_ascii=False,indent=2)+'\n')
    subprocess.run(['node',str(ROOT/'scripts/extract_learning.cjs'),str(runtime),str(manifest)],check=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--runtime',default=os.environ.get('MATHREACT_RUNTIME'),required=not bool(os.environ.get('MATHREACT_RUNTIME')));p.add_argument('--publisher',default=os.environ.get('MATHREACT_PUBLISHER'),required=not bool(os.environ.get('MATHREACT_PUBLISHER')));p.add_argument('--batch-size',type=int,default=30);p.add_argument('--only',nargs='+');a=p.parse_args()
    compile_sources(Path(a.runtime).resolve(),Path(a.publisher).resolve(),a.batch_size,set(a.only) if a.only else None)
