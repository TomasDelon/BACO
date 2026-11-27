"""Apply the supplied compact question component without re-typesetting content.

The reviewed question map owns semantic boundaries. This lossless HTML parser
moves the exact, already compiled MathReact blocks; it never renders formulas,
reconstructs an answer, or modifies content/*.json. Run after integrate_learning.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from hashlib import sha256
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
VOID = frozenset('area base br col embed hr img input link meta param source track wbr'.split())


@dataclass
class Element:
    tag: str
    attrs: dict
    start: int
    open_end: int
    close_start: int = 0
    end: int = 0
    parent: Element | None = None
    children: list = field(default_factory=list)

    def has_class(self, name):
        return name in self.attrs.get('class', '').split()


class Document(HTMLParser):
    """Record source offsets, retaining all original bytes between those offsets."""
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source = source
        self.lines = [0]
        self.lines.extend(m.end() for m in re.finditer('\n', source))
        self.root = Element('#document', {}, 0, 0, len(source), len(source))
        self.stack = [self.root]
        self.elements = []
        self.feed(source)
        self.close()
        assert len(self.stack) == 1, [e.tag for e in self.stack]

    def position(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def handle_starttag(self, tag, attrs):
        start = self.position()
        n = Element(tag, dict(attrs), start, start + len(self.get_starttag_text()), parent=self.stack[-1])
        self.stack[-1].children.append(n)
        self.elements.append(n)
        if tag in VOID:
            n.close_start = n.end = n.open_end
        else:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if self.stack[-1].tag == tag:
            n = self.stack.pop()
            n.close_start = n.end = n.open_end

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        assert self.stack[-1].tag == tag, (tag, self.stack[-1].tag, self.getpos())
        n = self.stack.pop()
        n.close_start = self.position()
        n.end = self.source.index('>', n.close_start) + 1

    def raw(self, node):
        return self.source[node.start:node.end]

    def inner(self, node):
        return self.source[node.open_end:node.close_start]

    def by_id(self, identity):
        matches = [n for n in self.elements if n.attrs.get('id') == identity]
        assert len(matches) == 1, (identity, len(matches))
        return matches[0]


def location(pointer):
    return 'document' + ''.join('['+p+']' if p.isdigit() else '.'+p for p in pointer.split('/') if p)


def safe_id(identity):
    return identity.replace(':', '-')


def digest(data):
    return sha256(data.encode('utf-8')).hexdigest()


def tag_with_attrs(node, extra=None):
    attrs = {**node.attrs, **(extra or {})}
    return '<'+node.tag+''.join(' '+k if v is None else ' '+k+'="'+escape(v, quote=True)+'"' for k, v in attrs.items())+'>'


def namespace_clone_ids(raw, suffix):
    """A repeated compiled SVG needs private glyph IDs, not a second drawing."""
    fragment = Document(raw)
    ids = [n.attrs['id'] for n in fragment.elements if n.attrs.get('id')]
    for old in ids:
        new = old+'--'+suffix
        raw = raw.replace('id="'+old+'"', 'id="'+new+'"')
        raw = raw.replace('href="#'+old+'"', 'href="#'+new+'"')
        raw = raw.replace('url(#'+old+')', 'url(#'+new+')')
    return raw


def signature(doc):
    return {
        'formulas': Counter(n.attrs['data-latex'] for n in doc.elements if 'data-latex' in n.attrs),
        'images': Counter(n.attrs.get('src', '') for n in doc.elements if n.tag == 'img'),
    }


def transform(root, td, questions, fragments):
    path = root/(td+'.html')
    source = path.read_text()
    doc = Document(source)
    qs = [q for q in questions if q['td'] == td and q.get('status') != 'retired']
    if any(n.attrs.get('id') == 'baco-questions-script' for n in doc.elements):
        count = sum(n.has_class('rs1-question-interaction-demo') for n in doc.elements)
        assert count == len(qs), (td, count, len(qs))
        return {'page': td, 'status': 'already-integrated', 'questions': count}

    sources = defaultdict(list)
    for n in doc.elements:
        if 'data-source-location' in n.attrs:
            sources[n.attrs['data-source-location']].append(n)

    # The renderer tags paragraphs/callouts but not equations, headings or
    # images. Reconcile the full ordered root sequence with the canonical
    # source before binding those untagged nodes. Every binding is checked by
    # its stable ID, exact LaTeX or the renderer's existing source location.
    source_document = json.loads((root/'content'/(td+'.json')).read_text())
    page_content = next(n for n in doc.elements if n.has_class('mr-page-content'))
    source_blocks = source_document['blocks']
    first_id = source_blocks[0]['id']
    start_index = next(i for i, n in enumerate(page_content.children) if n.attrs.get('id') == first_id)
    root_nodes = page_content.children[start_index:]
    assert len(root_nodes) == len(source_blocks), (td, 'Root block reconciliation')

    def bind(block, node, pointer):
        loc = location(pointer)
        if block.get('id'):
            assert block['id'] == node.attrs.get('id'), (td, pointer, block['id'], node.attrs.get('id'))
        if block['type'] == 'equation':
            assert node.has_class('mr-equation') and node.attrs.get('data-latex') == block['tex'], (td, pointer, 'Equation mismatch')
        elif block['type'] == 'paragraph':
            assert node.tag == 'p' and node.attrs.get('data-source-location') == loc, (td, pointer, 'Paragraph mismatch')
        elif 'data-source-location' in node.attrs:
            assert node.attrs['data-source-location'] == loc
        if not sources[loc]:
            sources[loc].append(node)
        else:
            assert sources[loc] == [node], (td, pointer, 'Ambiguous existing source anchor')
        if node.has_class('td-correction'):
            body = next(n for n in node.children if n.has_class('td-solution'))
            assert len(body.children) == len(block['children']), (td, pointer, 'Correction block reconciliation')
            for i, (child, child_node) in enumerate(zip(block['children'], body.children)):
                bind(child, child_node, pointer+'/children/'+str(i))

    for index, (block, node) in enumerate(zip(source_blocks, root_nodes)):
        bind(block, node, '/blocks/'+str(index))

    def node_for(span):
        found = sources[location(span['pointer'])]
        assert len(found) == 1, (td, span['pointer'], len(found))
        return found[0]

    def canonical_block(span):
        data = json.loads((root/span['path']).read_text())
        for part in span['pointer'].split('/')[1:]:
            data = data[int(part)] if isinstance(data, list) else data[part]
        return data

    # These statements and proofs have already been semantically reviewed.
    # No inferred regex boundaries or automatic mathematical rewriting occur.
    edits = []
    additions = []
    split_locations = set()
    consumed = set()
    all_correction_nodes = set()
    context_used = Counter()
    groups = defaultdict(list)
    for q in qs:
        for span in q['statement_spans']:
            groups[span['pointer']].append(q)

    # Exactly one existing paragraph contains three separately mapped leaves.
    # Split at the actual stable mark slots, preserving every original child.
    split_statements = {}
    split_prefixes = {}
    for pointer, owners in groups.items():
        if len(owners) == 1:
            continue
        assert all(len(q['statement_spans']) == 1 and 'source_slice' in q['statement_spans'][0] for q in owners)
        parent = node_for(owners[0]['statement_spans'][0])
        assert parent.tag == 'p'
        owners = sorted(owners, key=lambda q: q['statement_spans'][0]['source_slice'][0])
        marks = [doc.by_id('question-'+safe_id(q['id'])) for q in owners]
        assert all(mark.parent is parent for mark in marks)
        boundaries = [mark.start for mark in marks]+[parent.close_start]
        prefix = source[parent.open_end:boundaries[0]]
        split_prefixes[pointer] = tag_with_attrs(parent, {'data-source-slice': 'context'})+prefix+'</p>'
        parts = []
        for index, q in enumerate(owners):
            inner = source[boundaries[index]:boundaries[index+1]]
            parts.append(inner)
            split_statements[q['id']] = tag_with_attrs(parent, {'data-source-question': q['id']})+inner+'</p>'
        assert prefix+''.join(parts) == doc.inner(parent)
        split_locations.add(location(pointer))

    # Source correction nodes each move exactly once. Shared proof premises
    # are reused verbatim, per the pre-existing reviewed back-context mapping.
    def solution(q):
        parts = []
        for context_index, span in enumerate(q.get('back_context_spans', [])):
            if span.get('source_slice'):
                # One existing reviewed slice in TD5. Reuse its already
                # MathReact-compiled fragment rather than re-typesetting it.
                back = Document(fragments[q['id']]['back_html'])
                blocks = back.root.children
                expected = canonical_block(span)['source'][slice(*span['source_slice'])]
                assert q['back_blocks'][context_index]['source'] == expected
                raw = back.raw(blocks[context_index])
                raw = re.sub(r'data-source-location="[^"]+"',
                             'data-source-location="'+location(span['pointer'])+'" data-source-slice="'+','.join(map(str, span['source_slice']))+'"', raw, count=1)
            else:
                node = node_for(span)
                raw = doc.raw(node)
                context_used[node.start] += 1
                all_correction_nodes.add(node.start)
                assert not node.attrs.get('id'), 'Shared premises need explicit clone ID handling'
            raw = namespace_clone_ids(raw, safe_id(q['id'])+'-context-'+str(context_index))
            parts.append(raw)
            additions.append(raw)
        for span in q['correction_spans']:
            node = node_for(span)
            assert node.start not in consumed, (q['id'], span['pointer'])
            consumed.add(node.start)
            all_correction_nodes.add(node.start)
            parts.append(doc.raw(node))
        return ''.join(parts)

    seen_exercises = set()
    wrappers = {}
    for q in qs:
        identity = safe_id(q['id'])
        label = ('l’exercice '+str(q['exercise_number']) if q['label']=='Exercice entier'
                 else 'la question '+q['label']+' de l’exercice '+str(q['exercise_number']))
        statement = split_statements.get(q['id']) or ''.join(doc.raw(node_for(s)) for s in q['statement_spans'])
        details_id = 'correction-question-'+identity
        anchors = ''
        if q['exercise'] not in seen_exercises:
            old_id = 'correction-'+str(q['exercise_number'])
            anchors = '<span class="baco-correction-anchor" id="'+old_id+'"></span><span id="'+old_id+'-content"></span>'
            seen_exercises.add(q['exercise'])
        wrappers[q['id']] = (
            anchors+'<div class="rs1-question-interaction rs1-question-interaction-demo"'
            ' id="interaction-'+identity+'" data-question-interaction="'+escape(q['id'], quote=True)+'"'
            ' data-question-label="'+escape(label, quote=True)+'" data-open="false">'
            '<div class="rs1-question-row"><div class="rs1-question-body">'+statement+'</div>'
            '<button type="button" class="rs1-question-toggle" aria-expanded="false"'
            ' aria-controls="'+details_id+'" aria-label="Afficher la correction de '+escape(label, quote=True)+'"'
            ' title="Afficher la correction de '+escape(label, quote=True)+'">'
            '<svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><path d="M5 7.5 10 12.5 15 7.5"'
            ' stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div>'
            '<details class="rs1-disclosure rs1-correction" id="'+details_id+'" data-question="'+escape(q['id'], quote=True)+'">'
            '<summary class="rs1-visually-hidden" tabindex="-1">Correction</summary>'
            '<div class="rs1-solution" id="solution-'+identity+'"><p class="rs1-correction-heading">Correction</p>'
            +solution(q)+'</div></details></div>'
        )

    replaced = set()
    for q in qs:
        spans = q['statement_spans']
        pointer = spans[0]['pointer']
        if pointer in split_prefixes:
            if pointer not in replaced:
                n = node_for(spans[0])
                edit = split_prefixes[pointer]+''.join(wrappers[x['id']] for x in groups[pointer])
                edits.append((n.start, n.end, edit))
                replaced.add(pointer)
        else:
            for index, span in enumerate(spans):
                n = node_for(span)
                edits.append((n.start, n.end, wrappers[q['id']] if index == 0 else ''))

    old_boxes = [n for n in doc.elements if n.has_class('td-correction')]
    assert len(old_boxes) == len(seen_exercises)
    for box in old_boxes:
        old_solution = next(n for n in box.children if n.has_class('td-solution'))
        assert all(n.start in all_correction_nodes for n in old_solution.children), (td, box.attrs['id'], 'Unmapped proof block')
        edits.append((box.start, box.end, ''))

    # Only figures are hydrated in the retained MathReact bundle. The obsolete
    # study bundle owned only the old toolbar and correction buttons.
    old_controls = [n for n in doc.elements if n.tag == 'script' and 'td-study-controls' in doc.inner(n) and '.td-correction' in doc.inner(n)]
    assert len(old_controls) == 1, (td, 'Expected exactly one old study controller')
    edits.append((old_controls[0].start, old_controls[0].end, ''))
    control_mount = doc.by_id('td-study-controls')
    toolbar = '<div class="td-toolbar"><span aria-live="polite" data-baco-question-count>0 / '+str(len(qs))+' corrections affichées</span><button type="button" class="td-all" data-baco-questions-all aria-expanded="false">Tout afficher</button></div>'
    edits.append((control_mount.open_end, control_mount.close_start, toolbar))

    main = doc.by_id('main')
    edits.append((main.start, main.open_end, tag_with_attrs(main, {'class': main.attrs.get('class', '')+' rs1-interactive'})))
    head = next(n for n in doc.elements if n.tag == 'head')
    edits.append((head.close_start, head.close_start, '<link rel="stylesheet" href="assets/questions.css" id="baco-questions-style"><link rel="stylesheet" href="assets/questions-adapter.css">'))
    learning_script = doc.by_id('baco-learning-script')
    edits.append((learning_script.start, learning_script.start, '<script src="assets/questions.js" defer id="baco-questions-script"></script>'))

    last = 0
    output = []
    for start, end, value in sorted(edits):
        assert start >= last, (td, 'Overlapping architectural edits', start, last)
        output.extend((source[last:start], value))
        last = end
    output.append(source[last:])
    html = ''.join(output)
    after = Document(html)

    # Prove all existing compiled source nodes survived byte-for-byte. The one
    # split paragraph was separately reconciled by exact child concatenation.
    original_blocks = [n for n in doc.elements if 'data-source-location' in n.attrs]
    preserved = 0
    for n in original_blocks:
        if n.attrs['data-source-location'] in split_locations:
            continue
        assert doc.raw(n) in html, (td, 'Changed original MathReact node', n.attrs['data-source-location'])
        preserved += 1
    ids = [n.attrs['id'] for n in after.elements if n.attrs.get('id')]
    assert len(ids) == len(set(ids)), (td, 'Duplicate IDs', [k for k,v in Counter(ids).items() if v>1])
    assert Counter(n.attrs['data-mark-slot'] for n in after.elements if 'data-mark-slot' in n.attrs) == Counter(q['id'] for q in qs)
    assert sum(n.has_class('rs1-question-interaction-demo') for n in after.elements) == len(qs)
    assert all('open' not in n.attrs for n in after.elements if n.has_class('rs1-correction'))
    # Repeated premises are intentional copies; all original formulas/images
    # remain and no new mathematics is introduced by this architectural pass.
    before_sig, after_sig = signature(doc), signature(after)
    for key in before_sig:
        assert not (before_sig[key]-after_sig[key]), (td, key, 'Lost content')
    path.write_text(html)
    return {
        'page': td, 'status': 'passed', 'questions': len(qs), 'exercises': len(seen_exercises),
        'original_html_sha256': digest(source), 'html_sha256': digest(html),
        'original_compiled_source_nodes_preserved_exactly': preserved,
        'split_source_locations': sorted(split_locations),
        'shared_context_copies': sum(context_used.values()),
        'original_formulas': sum(before_sig['formulas'].values()),
        'rendered_formulas': sum(after_sig['formulas'].values()),
        'figures_preserved': sum(before_sig['images'].values()),
        'all_initially_collapsed': True, 'unique_ids': True,
        'canonical_mathreact_bundle_sha256': digest(doc.raw(next(n for n in doc.elements if n.tag == 'script'))),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--pages', nargs='+', choices=['td1', 'td2', 'td3', 'td4', 'td5'], default=['td1', 'td2', 'td3', 'td4', 'td5'])
    args = parser.parse_args()
    root = args.root.resolve()
    questions = json.loads((root/'content/learning/questions.json').read_text())['questions']
    fragments = json.loads((root/'assets/learning/fragments.json').read_text())
    reports = [transform(root, key, questions, fragments) for key in args.pages]
    receipt = root/'quality/questions/integration.json'
    receipt.parent.mkdir(parents=True, exist_ok=True)
    if not all(r['status'] == 'already-integrated' for r in reports):
        receipt.write_text(json.dumps({'component': 'MathReact Questions Repliables Kit / TP1 v11', 'status': 'passed', 'scope': 'Architecture only, original compiled content preserved. Browser validation is separate.', 'pages': reports}, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(reports, ensure_ascii=False))


if __name__ == '__main__':
    main()
