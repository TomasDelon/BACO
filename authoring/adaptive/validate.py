#!/usr/bin/env python3
"""Validate the authored sidecars against canonical sources and their exact spans.

This script checks content integrity and coverage. Independent reconstruction of
proofs/answer keys and the real MathReact/browser checks are separate gates.
"""
from pathlib import Path
from collections import Counter
import hashlib
import json
import math
import re

ROOT = Path(__file__).resolve().parents[2]


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def walk(value):
    yield value
    if isinstance(value, dict):
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def pointer(document, ptr):
    value = document
    for part in ptr.strip('/').split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value


def main():
    paths_path = ROOT / 'content/learning/paths.json'
    hints_path = ROOT / 'content/learning/hints.json'
    paths = json.loads(paths_path.read_text())
    hints = json.loads(hints_path.read_text())
    catalog = json.loads((ROOT / 'content/learning/catalog.json').read_text())
    questions = json.loads((ROOT / 'content/learning/questions.json').read_text())['questions']
    original_questions = {q['id']: q for q in questions}
    errors = []
    checks = []

    def check(condition, label):
        checks.append(label)
        if not condition:
            errors.append(label)

    check(len(paths['modules']) == 24, '24 modules')
    check(len(paths['activities']) == 120, '120 authored activities')
    check({m['competency_id'] for m in paths['modules']} == {c['id'] for c in catalog['competencies']}, 'Exact coverage of all 24 original competencies')
    activities = {a['id']: a for a in paths['activities']}
    check(len(activities) == 120, 'Unique stable activity IDs')
    check(len({a['complexity_rationale'] for a in activities.values()}) == 120, '120 item-specific complexity rationales')
    check({x['question_id'] for x in hints['items']} == set(original_questions), 'Exact 126-question hint coverage')
    check(len(hints['items']) == 126, 'No duplicate original-question hint packs')
    check(hints['original_questions_sha256'] == file_digest(ROOT / 'content/learning/questions.json'), 'Original question bank hash preserved')
    for path, pinned in paths['original_source_hashes'].items():
        check(file_digest(ROOT / path) == pinned, f'Original source preserved: {path}')

    documents = {}
    refs_checked = set()
    for owner in paths['modules'] + paths['activities'] + hints['items']:
        oid = owner.get('id', owner.get('question_id'))
        for ref in owner['source_refs'] + owner.get('statement_refs', []) + owner.get('correction_refs', []):
            key = json.dumps(ref, sort_keys=True)
            if key in refs_checked:
                continue
            refs_checked.add(key)
            path = ROOT / ref['path']
            check(path.is_file(), f'Existing source: {ref["path"]}')
            if not path.is_file():
                continue
            if 'source_sha256' in ref:
                check(file_digest(path) == ref['source_sha256'], f'Exact source file: {ref["path"]}')
            documents.setdefault(ref['path'], json.loads(path.read_text()))
            source = documents[ref['path']]
            block = None
            if 'pointer' in ref:
                try:
                    block = pointer(source, ref['pointer'])
                except (KeyError, ValueError, IndexError):
                    errors.append(f'Unresolved pointer {oid}: {ref}')
            elif 'block_id' in ref:
                blocks = [b for b in walk(source) if isinstance(b, dict) and b.get('id') == ref['block_id']]
                check(len(blocks) == 1, f'Unique source block: {ref["block_id"]}')
                if len(blocks) == 1:
                    block = blocks[0]
            elif 'anchor' in ref:
                check(any(isinstance(b, dict) and b.get('id') == ref['anchor'] for b in walk(source)), f'Existing source anchor: {ref["anchor"]}')
            if block is not None and 'sha256' in ref:
                check(digest(block) == ref['sha256'], f'Exact source span: {ref["path"]}:{ref.get("pointer", ref.get("block_id"))}')

    known_ids = {k['id'] for k in catalog['knowledge']}
    expected_kinds = ['worked', 'guided', 'independent', 'independent', 'transfer']
    for module in paths['modules']:
        mid = module['id']
        stages = [activities[aid] for aid in module['activity_ids']]
        check([a['kind'] for a in stages] == expected_kinds, f'Complete fading sequence: {mid}')
        check(set(module['prerequisite_knowledge_ids']) <= known_ids, f'Existing prerequisites: {mid}')
        check(bool(module['course_anchor_ids']), f'Course entry point: {mid}')
        check(bool(module['visual_plan']['rationale']), f'Explicit visual decision: {mid}')
        check(module['diagnostic_activity_ids'] == [stages[2]['id'], stages[4]['id']], f'Independent diagnostics without duplicate prompts: {mid}')

    counters = Counter()
    for activity in activities.values():
        aid = activity['id']
        counters[activity['kind']] += 1
        check(activity['front_blocks'] and activity['back_blocks'], f'Complete prompt and correction: {aid}')
        check(1 <= activity['complexity'] <= 5, f'Intrinsic complexity within range: {aid}')
        check(len(activity['complexity_rationale']) >= 50, f'Concrete complexity rationale: {aid}')
        check(bool(activity['rubric']), f'Reasoning rubric: {aid}')
        check(not any(isinstance(b, dict) and b.get('type') == 'image' for b in walk(activity['front_blocks'])), f'No answer diagram on front: {aid}')
        copy = dict(activity)
        pinned = copy.pop('semantic_sha256')
        check(digest(copy) == pinned, f'Exact activity digest: {aid}')
        spec = activity['answer_spec']
        if spec:
            check(spec['kind'] in ('number', 'choice'), f'Explicit objective type: {aid}')
            if spec['kind'] == 'number':
                counters['number'] += 1
                check(all(isinstance(x, (int, float)) and math.isfinite(x) for x in spec['values']), f'Finite numeric key: {aid}')
                check(math.isfinite(spec['tolerance']) and spec['tolerance'] >= 0, f'Valid tolerance: {aid}')
                check(activity['verification_scope'] == 'final-answer-only', f'Numeric result does not certify proof: {aid}')
                check(activity.get('answer_instruction', '').startswith('Saisir '), f'Explicit input quantities: {aid}')
            else:
                counters['choice'] += 1
                option_ids = [o['id'] for o in spec['options']]
                check(len(option_ids) == len(set(option_ids)) and spec['correct'] in option_ids, f'Well-formed choice key: {aid}')
                check(activity['verification_scope'] == 'selected-answer-only', f'Choice does not certify proof: {aid}')
        for visual in activity.get('visual_sources', []):
            check(file_digest(ROOT / visual['path']) == visual['sha256'], f'Original answer figure preserved: {aid}')
            counters['answer_figures'] += 1
        if activity['kind'] == 'worked':
            check(activity['assessment_mode'] == 'none', f'Worked example not assessed as independent success: {aid}')

    for pack in hints['items']:
        qid = pack['question_id']
        check([x['level'] for x in pack['hints']] == [1, 2, 3], f'Three ordered hints: {qid}')
        check(len({json.dumps(x['blocks'], sort_keys=True) for x in pack['hints']}) == 3, f'Distinct hint stages: {qid}')
        check(pack['original_semantic_sha256'] == original_questions[qid]['semantic_sha256'], f'Pinned original question semantics: {qid}')
        check(pack['common_error']['code'] in ('method', 'hypothesis', 'calculation', 'logic', 'boundary'), f'Targeted error classification: {qid}')
        copy = dict(pack)
        pinned = copy.pop('semantic_sha256')
        check(digest(copy) == pinned, f'Exact hint digest: {qid}')

    for document in (paths, hints):
        for value in walk(document):
            if isinstance(value, str):
                check('\u2014' not in value, 'No em dash in authored text')
                check(not any(ord(c) < 32 and c not in '\n\t' for c in value), 'No accidental string escape control characters')
            if isinstance(value, dict) and value.get('type') == 'paragraph':
                source = value['source']
                check(len(re.findall(r'(?<!\\)\$', source)) % 2 == 0, 'Balanced inline math delimiters')
                outside = re.sub(r'\$[^$]*\$', '', source)
                check(not re.search(r'(?<!\\)[_^]', outside), 'No raw subscript or exponent outside math')

    output = {
        'status': 'pass' if not errors else 'fail',
        'scope': 'Coverage, canonical-source integrity, source-span integrity, semantic hashes, standalone input scope and authored-sidecar structure. Mathematical reconstruction and real rendering are separate reviews.',
        'paths_sha256': file_digest(paths_path),
        'hints_sha256': file_digest(hints_path),
        'modules': len(paths['modules']),
        'activities': len(activities),
        'original_question_hint_packs': len(hints['items']),
        'progressive_hints': sum(len(x['hints']) for x in hints['items']),
        'activity_counts': dict(counters),
        'unique_source_refs_checked': len(refs_checked),
        'assertions': len(checks),
        'errors': errors,
        'module_coverage': [{'id': m['id'], 'competency_id': m['competency_id'], 'activities': len(m['activity_ids']), 'course_anchor_ids': m['course_anchor_ids'], 'visual_plan': m['visual_plan']} for m in paths['modules']]
    }
    target = ROOT / 'quality/v2.1/pedagogical-coverage.json'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k: v for k, v in output.items() if k != 'module_coverage'}, ensure_ascii=False, indent=2))
    raise SystemExit(bool(errors))


if __name__ == '__main__':
    main()
