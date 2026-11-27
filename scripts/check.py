"""Check the complete static delivery without installing dependencies."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json

ROOT = Path(__file__).resolve().parents[1]
PAGES = ['index', 'cours', 'td1', 'td2', 'td3', 'td4', 'td5', 'flashcards', 'revision']
COUNTS = {'td1': 6, 'td2': 12, 'td3': 17, 'td4': 13, 'td5': 4}
QUESTIONS = json.loads((ROOT/'content/learning/questions.json').read_text())['questions']
QUESTION_COUNTS = {td: sum(q['td']==td and q.get('status')!='retired' for q in QUESTIONS) for td in COUNTS}

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.nav = []
        self.current = []
        self.in_nav = False
        self.corrections = 0
        self.closed = 0
        self.chapters = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        classes = a.get('class', '').split()
        if 'id' in a:
            assert a['id'] not in self.ids, 'Duplicate HTML id: '+a['id']
            self.ids.add(a['id'])
        if tag == 'nav' and 'site-nav' in classes:
            self.in_nav = True
        if tag == 'a':
            if self.in_nav:
                self.nav.append(a.get('href'))
                if a.get('aria-current') == 'page':
                    self.current.append(a.get('href'))
            self.links.append(a.get('href', ''))
        if 'src' in a:
            self.links.append(a['src'])
        self.corrections += 'rs1-question-interaction-demo' in classes
        self.closed += tag == 'details' and 'rs1-correction' in classes and 'open' not in a
        self.chapters += 'mr-chapter-title' in classes
    def handle_endtag(self, tag):
        if tag == 'nav':
            self.in_nav = False

def walk(blocks):
    for block in blocks:
        yield block
        yield from walk(block.get('children', []))

for key in PAGES:
    raw = (ROOT/(key+'.html')).read_text()
    page = Page()
    page.feed(raw)
    assert page.nav == [p+'.html' for p in PAGES], (key, page.nav)
    assert page.current == [key+'.html'], key
    for link in page.links:
        url = urlsplit(link)
        if url.scheme:
            assert url.scheme == 'data', (key, 'Unexpected external dependency', url.scheme)
        elif url.path:
            assert (ROOT/unquote(url.path)).is_file(), (key, url.path)
        elif url.fragment:
            assert unquote(url.fragment) in page.ids, (key, url.fragment)
    assert 'Démonstration · exercices 1 à 3 du TD 1.' not in raw
    assert page.corrections == QUESTION_COUNTS.get(key, 0), key
    assert page.closed == page.corrections, key
    if key not in ('index','flashcards','revision'):
        source = json.loads((ROOT/'content'/(key+'.json')).read_text())
        assert source['blocks'], (key, 'Empty authoring source')
        blocks = list(walk(source['blocks']))
        ids = [b['id'] for b in blocks if 'id' in b]
        assert len(ids) == len(set(ids)), key
        assert set(ids) <= page.ids, (key, sorted(set(ids)-page.ids))
        for b in blocks:
            if b['type'] == 'image':
                assert (ROOT/'content'/b['path']).is_file(), b['path']
        if key in COUNTS:
            assert [b['id'] for b in source['blocks'] if b.get('id','').startswith('correction-')] == ['correction-'+str(i) for i in range(1, COUNTS[key]+1)]
        else:
            assert page.chapters == 4
            expected = {f'cours-{kind}{n}' for kind,total in [('d',53),('t',56),('p',26),('c',8),('l',3)] for n in range(1,total+1)}
            assert expected <= set(ids), sorted(expected-set(ids))

learning=ROOT/'content/learning'
assert all((learning/(name+'.json')).is_file() for name in ('catalog','cards','questions','id-registry'))
assert (ROOT/'assets/learning/fragments.json').is_file()
print('PASS: 9 pages, 4 course chapters, 146 numbered course results, 126 closed question corrections across 52 exercises, local links and complete learning manifests.')
