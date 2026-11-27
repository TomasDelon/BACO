#!/usr/bin/env python3
"""Independent structural checks for the manually authored question registry.

This does not replace mathematical or pedagogical review. The expected leaf
inventory was read from the five original PDFs, including nested (a,b,c) parts.
"""
from __future__ import annotations
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QPATH = ROOT / "content/learning/questions.json"
DATA = json.loads(QPATH.read_text())
QUESTIONS = DATA["questions"]
DOCS = {f"content/td{i}.json": json.loads((ROOT / f"content/td{i}.json").read_text()) for i in range(1, 6)}
EXPECTED = {
    1: ["1 2 3 4 5 6 7", "", "1 2 3", "1 2 3", "", "1 2"],
    2: ["1 2 3 4", "", "", "1 2 3 4", "", "", "", "1 2", "", "", "", "1 2 3 4"],
    3: ["1 2 3", "", "", "", "1 2", "", "", "", "", "", "", "1 2 3 4", "", "", "1 2 3 4 5 6 7 8", "", ""],
    4: ["", "1 2 3 4", "1 2 3 4", "1 2 3 4 5", "1 2", "1 2 3 4 5 6", "1 2 3 4", "1 2 3", "", "", "1 2", "1 2 3 4:a 4:b 4:c", "1 2"],
    5: ["1 2", "1 2:a 2:b 2:c 2:d 3:a 3:b 3:c", "1 2 3", "1 2 3"],
}
CHECKS = []

def check(condition, code, item=None):
    CHECKS.append({"check": code, "item_id": item, "pass": bool(condition)})

def digest(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

def lookup(path, pointer):
    node = DOCS[path]
    for part in pointer.lstrip("/").split("/"):
        node = node[int(part)] if isinstance(node, list) else node[part]
    return node

def project(ref):
    node = lookup(ref["path"], ref["pointer"])
    check(ref["sha256"] == digest(node), "source-block-sha256")
    out = copy.deepcopy(node)
    if "source_slice" in ref:
        a, b = ref["source_slice"]
        check(isinstance(a, int) and isinstance(b, int) and 0 <= a < b <= len(node["source"]), "valid-character-slice")
        out["source"] = out["source"][a:b]
    return out

def all_ids(node):
    if isinstance(node, dict):
        if node.get("id"): yield node["id"]
        for val in node.values(): yield from all_ids(val)
    elif isinstance(node, list):
        for val in node: yield from all_ids(val)

expected_ids = []
exercise_records = []
for td, exercises in EXPECTED.items():
    for ex, leaves in enumerate(exercises, 1):
        ids = [f"td{td}:e{ex}:q{leaf}" for leaf in leaves.split()] if leaves else [f"td{td}:e{ex}"]
        expected_ids.extend(ids)
        exercise_records.append({"td": f"td{td}", "exercise": f"exo-{ex}", "expected_ids": ids})

actual_ids = [q["id"] for q in QUESTIONS]
check(actual_ids == expected_ids, "ordered-original-pdf-leaf-inventory")
check(len(actual_ids) == len(set(actual_ids)) == 126, "126-unique-leaves")
check(len(exercise_records) == 52, "52-exercises")
course_ids = {"cours:" + value for value in all_ids(json.loads((ROOT / "content/cours.json").read_text()))}
allq = {q["id"]: q for q in QUESTIONS}

for path in DOCS:
    baseline = ROOT.parent / "baco-v2-baseline/BACO" / path
    check(baseline.exists() and baseline.read_bytes() == (ROOT / path).read_bytes(), "frozen-v11-source-unchanged", path)

for q in QUESTIONS:
    uid = q["id"]
    check(q["parent_id"] != uid, "no-self-parent", uid)
    check(q["leaf_ids"] == [uid], "leaf-is-independently-graded", uid)
    check(q["type"] == "exercise" and q["status"] == "active" and q["revision"] == "1", "record-state", uid)
    check(isinstance(q["complexity"], int) and 1 <= q["complexity"] <= 5 and len(q["complexity_rationale"]) >= 50, "complexity-with-specific-rationale", uid)
    check(bool(q["knowledge_ids"]) and all(k in course_ids for k in q["knowledge_ids"]), "knowledge-links-resolve", uid)
    check(all(d in allq and d != uid for d in q["depends_on_questions"]), "question-dependencies-resolve", uid)
    check(len(set(q["depends_on_questions"])) == len(q["depends_on_questions"]), "question-dependencies-unique", uid)
    check(q["front_refs"] == q["context_spans"] + q["statement_spans"], "front-ref-order-contract", uid)
    check(q["back_refs"] == q["back_context_spans"] + q["correction_spans"], "back-ref-order-contract", uid)
    for side in ["front", "back"]:
        additions = q.get(f"{side}_context_additions", [])
        for a in additions:
            check(a.get("provenance") == "DERIVED" and bool(a.get("reason")) and bool(a.get("source_refs")), "authored-context-provenance", uid)
            for r in a["source_refs"]: project(r)
        expected = [a["block"] for a in additions] + [project(r) for r in q[f"{side}_refs"]]
        check(expected == q[f"{side}_blocks"], f"exact-{side}-materialization", uid)
    check(q["semantic_sha256"] == digest({"front":q["front_blocks"],"back":q["back_blocks"]}), "materialized-semantic-hash", uid)
    anchor = q["mark_anchor"]
    path = f"content/{q['td']}.json"
    node = lookup(path, anchor["pointer"])
    check(anchor["sha256"] == digest(node), "mark-anchor-source-hash", uid)
    check(any(r["pointer"] == anchor["pointer"] and r["path"] == path for r in q["statement_spans"]), "mark-attaches-to-active-statement", uid)
    if anchor["source_label"]:
        token = r"\textbf{" + anchor["source_label"] + "}"
        positions = []
        start = 0
        while (found := node["source"].find(token, start)) >= 0:
            positions.append(found)
            start = found + len(token)
        check(anchor["label_occurrence"] < len(positions) and positions[anchor["label_occurrence"]] == anchor["source_start"], "exact-label-anchor", uid)
        ranges = [r.get("source_slice", [0,len(node["source"])]) for r in q["statement_spans"] if r["pointer"] == anchor["pointer"]]
        check(any(a <= anchor["source_start"] < b for a,b in ranges), "anchor-within-leaf-slice", uid)
    else:
        check(q["label"] == "Exercice entier" and anchor["source_start"] == 0, "unnumbered-unit-anchor", uid)
    for sr in q["source_refs"]:
        check(sr["source_sha256"] == hashlib.sha256((ROOT/sr["path"]).read_bytes()).hexdigest(), "document-source-hash", uid)

# Read every original statement block and correction child into a coverage set.
# This detects omissions even when the number of question records is correct.
for exercise in exercise_records:
    td, ex = exercise["td"], exercise["exercise"]
    path = f"content/{td}.json"
    blocks = DOCS[path]["blocks"]
    start = next(i for i,b in enumerate(blocks) if b.get("id") == ex)
    correction = next(i for i in range(start+1,len(blocks)) if blocks[i].get("id") == "correction-"+ex[4:])
    group = [allq[uid] for uid in exercise["expected_ids"]]
    front_refs = [r for q in group for r in q["front_refs"] if r["path"] == path]
    back_refs = [r for q in group for r in q["back_refs"] if r["path"] == path]
    for i in range(start+1,correction):
        node = blocks[i]
        matches = [r for r in front_refs if r["pointer"] == f"/blocks/{i}"]
        if "source" in node:
            covered = set()
            for r in matches:
                a,b = r.get("source_slice", [0,len(node["source"])])
                covered.update(range(a,b))
            check(covered == set(range(len(node["source"]))), "complete-statement-character-coverage", f"{td}:{ex}:/blocks/{i}")
        else:
            check(bool(matches), "complete-statement-block-coverage", f"{td}:{ex}:/blocks/{i}")
    expected_back = {f"/blocks/{correction}/children/{i}" for i in range(len(blocks[correction]["children"]))}
    covered_back = {r["pointer"] for r in back_refs}
    check(expected_back <= covered_back, "complete-original-correction-coverage", f"{td}:{ex}")
    for q in group:
        check(all(r["path"] == path and r["pointer"] in expected_back for r in q["correction_spans"]), "active-answer-from-own-correction", q["id"])
    exercise["statement_blocks"] = correction-start-1
    exercise["correction_blocks"] = len(expected_back)

visiting, visited = set(), set()
def visit(uid):
    if uid in visiting: raise AssertionError("Dependency cycle: "+uid)
    if uid in visited:return
    visiting.add(uid)
    for dep in allq[uid]["depends_on_questions"]:visit(dep)
    visiting.remove(uid);visited.add(uid)
try:
    for uid in allq:visit(uid)
    check(True,"question-dependency-dag")
except AssertionError:
    check(False,"question-dependency-dag")

failed = [c for c in CHECKS if not c["pass"]]
report = {"schema_version":1,"scope":"Source identity, exact span projection, original PDF leaf inventory, complete statement/correction coverage, stable mark anchors and resolved dependencies. Mathematical and visual quality require separate review.",
          "status":"pass" if not failed else "fail","checks":len(CHECKS),"passed":len(CHECKS)-len(failed),"failed":failed,
          "questions_sha256":hashlib.sha256(QPATH.read_bytes()).hexdigest(),"questions":126,"exercises":52,
          "exercise_coverage":exercise_records}
(ROOT/"quality/v2/question-structural-review.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({k:report[k] for k in ["status","checks","passed","failed","questions","exercises"]},ensure_ascii=False))
raise SystemExit(bool(failed))
