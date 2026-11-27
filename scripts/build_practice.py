#!/usr/bin/env python3
"""Compile additive practice/hints with the verified MathReact publisher.

The original fragments.json is never opened for writing. Each completed batch
must pass the publisher's source reconciliation and real browser validation.
"""
from __future__ import annotations
import argparse
import copy
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()).hexdigest()

def blocks_for_hint(hint):
    if isinstance(hint, list):
        return hint
    if isinstance(hint, dict) and isinstance(hint.get('blocks'), list):
        return hint['blocks']
    raise ValueError('Each hint must contain authored MathReact blocks')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--runtime', type=Path, required=True)
    parser.add_argument('--publisher', type=Path, required=True)
    parser.add_argument('--batch-size', type=int, default=40)
    parser.add_argument('--jobs', type=int, default=2)
    parser.add_argument('--hints-only', action='store_true', help='Compile/cache TD hints only; do not publish a partial bank')
    args = parser.parse_args()
    paths = json.loads((ROOT/'content/learning/paths.json').read_text())
    hints = json.loads((ROOT/'content/learning/hints.json').read_text())
    out = ROOT/'build/practice'; out.mkdir(parents=True, exist_ok=True)
    evidence = ROOT/'quality/v2.1/publish'; evidence.mkdir(parents=True, exist_ok=True)
    entries = []

    def add(item_id, field, blocks, index=None, option_id=None):
        if not isinstance(blocks, list) or not blocks:
            raise ValueError(f'Missing authored blocks for {item_id}/{field}')
        key = item_id+'/'+field+'/'+str(index)
        fid = 'practice-fragment-'+hashlib.sha256(key.encode()).hexdigest()[:20]
        original = copy.deepcopy(blocks)
        blocks = copy.deepcopy(blocks)
        mapping = {}
        image_count = 0
        def remap(nodes):
            nonlocal image_count
            for node in nodes:
                if node.get('id'):
                    old = node['id']; node['id'] = fid+'-'+old; mapping[old] = node['id']
                if node['type'] == 'image':
                    image_count += 1
                    # The canonical publisher requires an identity for figure
                    # audit. Supply a deterministic build identity when the
                    # authored sidecar references an original unnamed image.
                    node.setdefault('id', fid+'-figure-'+str(image_count))
                    p = Path(node['path'])
                    if not p.is_absolute():
                        candidates = [ROOT/'content/learning'/p, ROOT/'content'/p, ROOT/p]
                        p = next((p.resolve() for p in candidates if p.is_file()), candidates[0].resolve())
                    node['path'] = os.path.relpath(p, out)
                remap(node.get('children', []))
        remap(blocks)
        def relink(nodes):
            for node in nodes:
                for link in node.get('links', []):
                    if link.get('target') in mapping: link['target'] = mapping[link['target']]
                relink(node.get('children', []))
        relink(blocks)
        entries.append({'item_id':item_id,'field':field,'index':index,'option_id':option_id,
                        'fragment_id':fid,'source_digest':digest(original),
                        'block':{'type':'callout','id':fid,'kind':'proof','title':'BACO','children':blocks}})

    for item in paths['activities']:
        for side in ['front','back']: add(item['id'], side, item[side+'_blocks'])
        for i, hint in enumerate(item.get('hints', [])): add(item['id'], 'hint', blocks_for_hint(hint), i)
        spec = item.get('answer_spec') or {}
        if spec.get('kind') == 'choice':
            for i, option in enumerate(spec['options']):
                blocks = option.get('blocks') or option.get('label_blocks')
                if not blocks and isinstance(option.get('label'), str):
                    blocks = [{'type':'paragraph','source':option['label']}]
                add(item['id'], 'option', blocks, i, option['id'])
    for item in hints['items']:
        for i, hint in enumerate(item['hints']): add(item['question_id'], 'td_hint', blocks_for_hint(hint), i)

    batches = []
    pools = [('practice', [e for e in entries if e['field'] != 'td_hint']),
             ('td-hints', [e for e in entries if e['field'] == 'td_hint'])]
    for family, pool in pools:
        if args.hints_only and family != 'td-hints':
            continue
        for start in range(0, len(pool), args.batch_size):
            group = pool[start:start+args.batch_size]
            name = family+'-'+str(start//args.batch_size).zfill(3)
            source = out/(name+'.json')
            doc = {'schemaVersion':2,'id':name,'title':'BACO · Parcours de pratique','language':'fr','blocks':[e['block'] for e in group]}
            source.write_text(json.dumps(doc, ensure_ascii=False, indent=2)+'\n')
            # These are exercise projections, not a redesign of course callouts.
            # Figures selected in the authored activity bank are retained verbatim.
            source.with_suffix('.visual-plan.json').write_text(json.dumps({'version':1,'decisions':[]})+'\n')
            prefix = out/(name+'-compiled')
            batches.append({'source':str(source),'prefix':str(prefix),'path':str(prefix)+'.html',
                            'receipt':str(prefix)+'.publish.json',
                            'entries':[{k:v for k,v in e.items() if k != 'block'} for e in group]})

    def compile_batch(batch):
        receipt = Path(batch['receipt'])
        stamp = hashlib.sha256(Path(batch['source']).read_bytes()).hexdigest()
        old = json.loads(receipt.read_text()) if receipt.exists() else {}
        if old.get('inputSHA256') != stamp or old.get('status') != 'complete' or not Path(batch['path']).exists():
            if receipt.exists() and old.get('status') != 'complete':
                attempts = evidence/'failed-attempts'; attempts.mkdir(exist_ok=True)
                failure_id = hashlib.sha256(receipt.read_bytes()).hexdigest()[:12]
                shutil.copyfile(receipt, attempts/(receipt.stem+'-'+failure_id+'.json'))
                previous_log = out/(Path(batch['source']).stem+'.log')
                if previous_log.exists():
                    shutil.copyfile(previous_log, attempts/(Path(batch['source']).stem+'-'+failure_id+'.log'))
            run = subprocess.run([sys.executable, str(args.publisher.resolve()), batch['source'], batch['prefix'], '--runtime', str(args.runtime.resolve())], capture_output=True, text=True)
            (out/(Path(batch['source']).stem+'.log')).write_text(run.stdout+run.stderr)
            if receipt.exists(): shutil.copyfile(receipt, evidence/receipt.name)
            if run.returncode:
                raise RuntimeError(Path(batch['source']).name+': '+(run.stdout+run.stderr)[-3000:])
        result = json.loads(receipt.read_text())
        if result.get('status') != 'complete' or not result.get('htmlValidated') or result.get('inputSHA256') != stamp:
            raise RuntimeError('Missing genuine successful publication receipt: '+str(receipt))
        shutil.copyfile(receipt, evidence/receipt.name)
        print('PASS', Path(batch['source']).name, len(batch['entries']), 'fragments', flush=True)
        return batch

    failures = []
    with ThreadPoolExecutor(max_workers=max(1,min(3,args.jobs))) as pool:
        futures = {pool.submit(compile_batch,b):b for b in batches}
        for future in as_completed(futures):
            try: future.result()
            except Exception as error:
                failures.append(str(error)); print('BLOCKED',error,flush=True)
    if failures: raise SystemExit('No partial practice bank published.\n'+'\n'.join(failures))
    if args.hints_only:
        print('TD hint batches cached. No partial bank published.', flush=True)
        return
    manifest = out/'extract-manifest.json'
    manifest.write_text(json.dumps({'batches':batches,'activities':paths['activities'],'td_hint_count':len(hints['items'])},ensure_ascii=False,indent=2)+'\n')
    subprocess.run(['node',str(ROOT/'scripts/extract_practice.cjs'),str(args.runtime.resolve()),str(manifest)],check=True)

if __name__ == '__main__':
    main()
