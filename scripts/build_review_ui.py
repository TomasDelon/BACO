#!/usr/bin/env python3
"""Integrate the approved compact review UI using existing compiled MathReact headers.

No mathematical source or compiled answer is rewritten.
"""
from collections import Counter
from pathlib import Path
from html.parser import HTMLParser
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
LEARNING = ROOT / "content/learning"

class Tag(HTMLParser):
    def handle_starttag(self, tag, attrs):
        self.attrs = dict(attrs)

def header_for(ref, pages):
    anchor = ref.get("block_id") or ref.get("anchor")
    if not anchor:
        return None
    filename = Path(ref["path"]).stem
    if filename not in pages:
        return None
    pattern = r'(<aside\b[^>]*\bid="' + re.escape(anchor) + r'"[^>]*>)\s*(<h3\b[^>]*class="mr-callout-heading"[^>]*>[\s\S]*?</h3>)'
    found = re.findall(pattern, pages[filename])
    if not found:
        return None
    assert len(found) == 1, (filename, anchor)
    tag, header = found[0]
    parser = Tag()
    parser.feed(tag)
    attrs = parser.attrs
    assert "mr-callout" in attrs.get("class", "").split(), (filename, anchor)
    assert not re.search(r'<(?:script|iframe|object|embed)\b|\bon[a-z]+\s*=', header, re.I)
    return dict(css=attrs["class"], label=attrs.get("aria-label", ""), header=header,
                kind=attrs.get("data-callout-kind"), number=attrs.get("data-callout-number"),
                source=filename+".html#"+anchor)

def main():
    pages = {name: (ROOT/(name+".html")).read_text() for name in ["cours", *["td"+str(i) for i in range(1,6)]]}
    cards = json.loads((LEARNING/"cards.json").read_text())["cards"]
    recalls = [c for c in cards if c["status"] == "active" and c["category"] == "recall"]
    headers = {}
    for c in recalls:
        refs = c.get("answer_refs", []) + c.get("source_refs", [])
        result = next((h for ref in refs if (h := header_for(ref, pages))), None)
        assert result, ("No canonical header", c["id"])
        headers[c["id"]] = result
    full = Counter(headers[c["id"]]["source"] for c in recalls if len(c.get("answer_refs", [])) == 1 and c["answer_refs"][0].get("children_only"))
    for c in recalls:
        entry = headers[c["id"]]
        # A focused/split recall must keep its original question and hypotheses.
        # Reusing just the common title would make different cards indistinguishable.
        entry["scoped"] = not (len(c.get("answer_refs", [])) == 1 and
                               c["answer_refs"][0].get("children_only") and full[entry["source"]] == 1)
    catalog = json.loads((LEARNING/"catalog.json").read_text())
    labels = {n["id"]:n["label"] for n in catalog["knowledge"] + catalog["competencies"]}
    questions = json.loads((LEARNING/"questions.json").read_text())["questions"]
    hints = {q["id"]: [labels[k] for k in q.get("prerequisites", []) if k in labels][:2]
             for q in questions if q["status"] == "active"}
    assert len(headers) == len(recalls) and len(hints) == len([q for q in questions if q["status"] == "active"])
    data = {"headers":headers,"hints":hints}
    (ROOT/"assets/learning/review-headers.js").write_text("window.BACO_REVIEW_META="+json.dumps(data,ensure_ascii=False,separators=(",",":"))+";\n")
    shutil.copyfile(ROOT/"src/review.js", ROOT/"assets/review.js")
    for name in ("flashcards","revision"):
        p = ROOT/(name+".html")
        raw = p.read_text()
        old = '<script src="assets/learning.js" defer="" id="baco-learning-script"></script>'
        new = '<script src="assets/learning/review-headers.js" defer="" id="baco-review-metadata"></script><script src="assets/review.js" defer="" id="baco-learning-script"></script>'
        if old in raw:
            assert raw.count(old)==1
            raw=raw.replace(old,new)
        else:
            assert raw.count(new)==1, name
        p.write_text(raw)
    p=ROOT/"index.html"
    raw=p.read_text()
    marker='<div id="baco-home-counts">'
    link='<a class="baco-session-start" href="flashcards.html?session=day">Commencer ma séance <span aria-hidden="true">›</span></a>'
    if link not in raw:
        assert raw.count(marker)==1
        raw=raw.replace(marker,link+marker)
    p.write_text(raw)
    print(json.dumps({"recall_headers":len(headers),"focused_headers":sum(x["scoped"] for x in headers.values()),"exercise_hints":len(hints),"status":"passed"}))

if __name__ == "__main__":
    main()
