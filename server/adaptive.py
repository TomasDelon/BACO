"""Offline, persisted study paths with explicit and conservative evidence.

The scheduler for the original 409 items remains in scheduling.py. Practice
activities have separate records. Reading, hints, and prerequisite links never
create an independent success. Competency states are transparent heuristics,
not calibrated probabilities or claims of objective proof verification.
"""
from __future__ import annotations

from datetime import datetime, timedelta
from fractions import Fraction
import json
from html import escape
from hashlib import sha256
import math
from pathlib import Path
import re
import uuid

from .db import ApiError, ID_PATTERN, canonical, fingerprint
from .queues import select_queue
from . import scheduling

POLICY = {
    "version": "study-paths-1", "daily_session_limit": 12, "due_slot_limit": 8,
    "new_modules_per_day": 1, "diagnostic_limit": 10, "cumulative_limit": 8,
    "independent_min_successes": 2, "independent_min_days": 2,
    "independent_min_variants": 2, "requires_transfer": True, "baseline_min_distinct_tasks": 2,
    "cross_session_exposure_window": "ungraded_same_local_date",
    "description": "Repères de progression fondés sur les tentatives, sans crédit automatique aux prérequis.",
}
EMPTY_STEP = {"revealed": False, "hint_count": 0, "checked": None}
SOURCE_LINK = re.compile(r"(?:cours|td[1-5])\.html(?:#[A-Za-z0-9_.:-]+)?$")


def practice_semantic(item):
    fields = ("front_blocks", "back_blocks", "hints", "answer_spec", "rubric",
              "module_id", "kind", "competency_ids", "assessment_mode", "verification_scope")
    return fingerprint({key: item.get(key) for key in fields})


def hint_blocks(hint):
    blocks = hint if isinstance(hint, list) else hint.get("blocks") if isinstance(hint, dict) else None
    if not isinstance(blocks, list) or not blocks:
        raise ValueError("A hint must contain authored MathReact blocks")
    return blocks


def expected_fragment_digests(item):
    result = {side+"/null": fingerprint(item[side+"_blocks"]) for side in ("front", "back")}
    for index, hint in enumerate(item.get("hints", [])):
        result["hint/"+str(index)] = fingerprint(hint_blocks(hint))
    spec = item.get("answer_spec") or {}
    if spec.get("kind") == "choice":
        for index, option in enumerate(spec["options"]):
            blocks = option.get("blocks") or option.get("label_blocks")
            if not blocks and isinstance(option.get("label"), str):
                blocks = [{"type": "paragraph", "source": option["label"]}]
            if not isinstance(blocks, list) or not blocks:
                raise ValueError("A choice option must have authored blocks")
            result["option/"+str(index)] = fingerprint(blocks)
    return result


def validate_html(html):
    return (isinstance(html, str) and bool(html.strip()) and not re.search(
        r"<\s*(?:script|iframe|object|embed)\b|\bon[a-z]+\s*=|javascript\s*:", html, re.I))


def load_practice(root, content):
    """Validate the optional additive bank before opening personal storage."""
    root = Path(root)
    path = root / "content/learning/paths.json"
    if not path.is_file():
        return None
    doc = json.loads(path.read_text())
    if doc.get("schema_version") != 1 or not isinstance(doc.get("revision"), str):
        raise ValueError("Unsupported practice bank schema/revision")
    known = {x["id"] for x in content["catalog"]["competencies"]}
    knowledge = {x["id"] for x in content["catalog"]["knowledge"]}
    modules, activities = {}, {}
    for module in doc.get("modules", []):
        mid = module.get("id")
        if not isinstance(mid, str) or not ID_PATTERN.fullmatch(mid) or mid in modules:
            raise ValueError("Invalid practice module identity")
        if module.get("competency_id") not in known:
            raise ValueError(f"Unknown competency on {mid}")
        if not set(module.get("prerequisite_knowledge_ids", [])) <= knowledge:
            raise ValueError(f"Unknown prerequisite on {mid}")
        modules[mid] = module
    if not modules:
        raise ValueError("Empty practice modules")
    for item in doc.get("activities", []):
        key = item.get("id")
        if not isinstance(key, str) or not ID_PATTERN.fullmatch(key) or key in activities:
            raise ValueError("Invalid practice activity identity")
        if item.get("module_id") not in modules or item.get("kind") not in ("worked", "guided", "independent", "transfer"):
            raise ValueError(f"Invalid activity module/kind: {key}")
        if not isinstance(item.get("revision"), str) or not item["revision"]:
            raise ValueError(f"Missing activity revision: {key}")
        if type(item.get("complexity")) is not int or not 1 <= item["complexity"] <= 5:
            raise ValueError(f"Invalid activity complexity: {key}")
        if not isinstance(item.get("complexity_rationale"), str) or not item["complexity_rationale"].strip():
            raise ValueError(f"Missing activity complexity rationale: {key}")
        if not item.get("competency_ids") or not set(item["competency_ids"]) <= known:
            raise ValueError(f"Invalid activity competency: {key}")
        if not item.get("front_blocks") or not item.get("back_blocks") or not item.get("rubric"):
            raise ValueError(f"Missing practice content: {key}")
        spec = item.get("answer_spec")
        if spec is not None:
            if not isinstance(spec, dict) or spec.get("kind") not in ("number", "choice"):
                raise ValueError(f"Unsupported answer check: {key}")
            if spec["kind"] == "number":
                if not isinstance(spec.get("values"), list) or not 1 <= len(spec["values"]) <= 12:
                    raise ValueError(f"Invalid numeric answers: {key}")
                for value in spec["values"]:
                    parse_number(value)
                tolerance = spec.get("tolerance", 0)
                if isinstance(tolerance, bool) or not isinstance(tolerance, (float, int)) or not math.isfinite(tolerance) or tolerance < 0 or tolerance > 0.1:
                    raise ValueError(f"Invalid answer tolerance: {key}")
            else:
                opts = spec.get("options", [])
                ids = [x.get("id") for x in opts]
                if not 2 <= len(opts) <= 10 or len(set(ids)) != len(ids) or spec.get("correct") not in ids or any(not isinstance(x, str) for x in ids):
                    raise ValueError(f"Invalid choice options: {key}")
        activities[key] = item
    for module in modules.values():
        ids = module.get("activity_ids", [])
        if not ids or len(ids) != len(set(ids)) or any(key not in activities or activities[key]["module_id"] != module["id"] for key in ids):
            raise ValueError(f"Invalid module activities: {module['id']}")
    if set(activities) != {key for module in modules.values() for key in module["activity_ids"]}:
        raise ValueError("Unmapped practice activities")
    compiled_path = root / "assets/learning/practice-fragments.json"
    if not compiled_path.is_file():
        raise ValueError("Practice fragments must be compiled before installation")
    compiled = json.loads(compiled_path.read_text())
    if "items" in compiled:
        compiled = compiled["items"]
    for key, item in activities.items():
        piece = compiled.get(key, {})
        if piece.get("source_digests") != expected_fragment_digests(item):
            raise ValueError(f"Stale compiled practice fragment: {key}")
        if not all(validate_html(piece.get(side)) for side in ("front_html", "back_html")):
            raise ValueError(f"Incomplete or unsafe practice fragment: {key}")
        if len(piece.get("hint_html", [])) != len(item.get("hints", [])) or not all(validate_html(x) for x in piece.get("hint_html", [])):
            raise ValueError(f"Incomplete or unsafe practice hints: {key}")
        for link in piece.get("source_links", []):
            if not isinstance(link, dict) or not SOURCE_LINK.fullmatch(link.get("href", "")):
                raise ValueError(f"Unsafe practice source: {key}")
        if item.get("answer_spec") and item["answer_spec"]["kind"] == "choice":
            expected = [x["id"] for x in item["answer_spec"]["options"]]
            if [x.get("id") for x in piece.get("options", [])] != expected or not all(validate_html(x.get("html")) for x in piece.get("options", [])):
                raise ValueError(f"Incomplete compiled choice options: {key}")
    hints = {}
    hints_path = root / "assets/learning/hints-fragments.json"
    authored_path = root / "content/learning/hints.json"
    authored = json.loads(authored_path.read_text()) if authored_path.is_file() else None
    if authored is not None and not hints_path.is_file():
        raise ValueError("Authored TD hints must be compiled before installation")
    if hints_path.exists():
        raw_hints = json.loads(hints_path.read_text())
        hints = raw_hints.get("items", raw_hints)
        for key, entries in hints.items():
            if key not in content["items"] or content["items"][key]["type"] != "exercise" or not isinstance(entries, list) or not entries or not all(validate_html(x) for x in entries):
                raise ValueError(f"Invalid original TD hints: {key}")
        if authored is not None:
            expected_ids = {key for key, item in content["items"].items() if item["type"] == "exercise" and item["status"] == "active"}
            authored_items = authored.get("items")
            if not isinstance(authored_items, list):
                raise ValueError("Invalid authored TD hints")
            authored_ids = [item.get("question_id") for item in authored_items]
            if len(authored_ids) != len(set(authored_ids)) or set(authored_ids) != expected_ids or set(hints) != expected_ids:
                raise ValueError("TD hints must cover every active original exercise unit exactly once")
            if authored.get("original_questions_sha256") != sha256((root/"content/learning/questions.json").read_bytes()).hexdigest():
                raise ValueError("Authored hints refer to a different original question bank")
            digests = raw_hints.get("source_digests", {})
            if set(digests) != expected_ids:
                raise ValueError("Missing TD hint source digests")
            for item in authored_items:
                key = item["question_id"]
                sources = item.get("hints", [])
                if len(sources) != 3 or [h.get("level") for h in sources] != [1,2,3] or len(hints[key]) != 3:
                    raise ValueError(f"Three ordered authored hints are required: {key}")
                expected = [fingerprint(hint_blocks(h)) for h in sources]
                if digests[key] != expected:
                    raise ValueError(f"Stale compiled TD hint: {key}")
    return {"revision": doc["revision"], "modules": modules, "activities": activities,
            "fragments": compiled, "hints": hints,
            "fingerprint": fingerprint({"paths": doc, "fragments": compiled, "hints": hints})}


def parse_number(value):
    """Bounded exact rational parsing, without eval, symbols or executable input."""
    if isinstance(value, bool) or not isinstance(value, (str, int, float)):
        raise ValueError("Expected a number or fraction")
    text = str(value).strip().replace("−", "-").replace(",", ".")
    if len(text) > 100 or not re.fullmatch(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d{1,3})?(?:/[+-]?\d+(?:\.\d*)?)?", text):
        raise ValueError("Invalid number or fraction")
    if "/" in text:
        numerator, denominator = text.split("/")
        number = Fraction(numerator) / Fraction(denominator)
    else:
        number = Fraction(text)
    if number.numerator.bit_length() > 4096 or number.denominator.bit_length() > 4096:
        raise ValueError("Number out of bounds")
    return number


class Study:
    def __init__(self, db, content, practice, legacy_fragments, *, fuzzing=True):
        self.db, self.content, self.practice = db, content, practice
        self.legacy_fragments, self.fuzzing = legacy_fragments, fuzzing
        self.modules = practice["modules"] if practice else {}
        self.activities = practice["activities"] if practice else {}
        self.knowledge = {x["id"]: x for x in content["catalog"]["knowledge"]}
        self.dependencies = {}
        for edge in content["catalog"].get("edges", []):
            if edge.get("type") == "requires":
                source = edge.get("from", edge.get("source"))
                target = edge.get("to", edge.get("target"))
                self.dependencies.setdefault(target, set()).add(source)

    def initialize(self):
        if not self.practice:
            return
        with self.db.connection() as c:
            old_stamp = c.execute("SELECT value_json FROM adaptive_meta WHERE key='content_fingerprint'").fetchone()
            if old_stamp and json.loads(old_stamp[0]) == self.practice["fingerprint"]:
                return
            previous = {r["id"]: dict(r) for r in c.execute("SELECT * FROM practice_catalog")}
        for key, item in self.activities.items():
            old = previous.get(key)
            if old and not old["active"]:
                raise ValueError(f"Retired practice identity cannot be reused: {key}")
            if old and old["semantic_hash"] != practice_semantic(item) and old["revision"] == item["revision"]:
                raise ValueError(f"Practice change requires revision: {key}")
        if previous:
            self.db.backup(reason="before-practice-update")
        with self.db.transaction() as c:
            for key, item in self.activities.items():
                old = previous.get(key)
                needs_refresh = bool(old and (old["revision"] != item["revision"] or old["needs_refresh"]))
                c.execute("""INSERT INTO practice_catalog VALUES (?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET
                    revision=excluded.revision,semantic_hash=excluded.semantic_hash,active=excluded.active,
                    metadata_json=excluded.metadata_json,needs_refresh=excluded.needs_refresh""", (key, item["revision"], practice_semantic(item), 1, canonical(item), int(needs_refresh)))
            for key in previous.keys() - self.activities.keys():
                c.execute("UPDATE practice_catalog SET active=0 WHERE id=?", (key,))
            for key, val in (("content_fingerprint", self.practice["fingerprint"]), ("content_revision", self.practice["revision"])):
                c.execute("INSERT INTO adaptive_meta VALUES (?,?) ON CONFLICT(key) DO UPDATE SET value_json=excluded.value_json", (key, canonical(val)))
            self.db.fault("during_practice_reconciliation")

    def available(self):
        if not self.practice:
            raise ApiError("Le parcours n'est pas disponible dans cette édition.", "practice_unavailable", 503)

    def day(self, dt=None):
        return scheduling.local_day(dt or self.db.now(), self.db.policy()["timezone"]).isoformat()

    def _knowledge_evidence(self, c):
        # Only direct recall evidence is used, never prerequisite propagation.
        supported = set()
        for row in c.execute("SELECT c.metadata_json FROM catalog_items c JOIN card_state s ON s.item_id=c.id WHERE s.qualifying_count>0 AND c.needs_refresh=0 AND c.active=1"):
            item = json.loads(row[0])
            if item.get("category") == "recall":
                supported.update(item.get("knowledge_ids", []))
        return supported

    def _prerequisites(self, module):
        result, seen = [], set()
        def visit(key):
            if key in seen:
                return
            seen.add(key)
            for before in sorted(self.dependencies.get(key, [])):
                visit(before)
            if key in self.knowledge:
                result.append(key)
        for key in sorted(self.dependencies.get(module["competency_id"], set()) | set(module.get("prerequisite_knowledge_ids", []))):
            visit(key)
        return result

    def _source_links(self, node):
        links = []
        for ref in node.get("source_refs", []) or node.get("usage_refs", []):
            page = ref.get("page") or Path(ref.get("path", "")).stem
            anchor = ref.get("anchor", ref.get("block_id"))
            href = page.removesuffix(".html") + ".html" + ("#"+anchor if anchor else "")
            if SOURCE_LINK.fullmatch(href) and href not in [x["href"] for x in links]:
                links.append({"href": href, "label": node.get("label", "Cours")})
        return links[:2]

    def _frontier_fields(self, c, module, supported):
        needed = self._prerequisites(module)
        internal = [key for key in needed if not self.knowledge[key].get("external")]
        external = [key for key in needed if self.knowledge[key].get("external")]
        missing = [key for key in internal if key not in supported]
        unseen_external = [key for key in external if not c.execute("SELECT 1 FROM adaptive_meta WHERE key=?", ("foundation_seen:"+key,)).fetchone()]
        return {"available": not missing and not unseen_external,
            "prerequisites_to_review": missing, "external_prerequisites": unseen_external,
            "prerequisite_refs": [{"id": key, "label": self.knowledge[key].get("label", key),
                "external": bool(self.knowledge[key].get("external")), "source_links": self._source_links(self.knowledge[key])} for key in missing+unseen_external]}

    def profile(self, connection):
        now = self.db.now()
        timezone = self.db.policy(connection)["timezone"]
        attempts = [dict(r) for r in connection.execute("SELECT * FROM practice_attempts ORDER BY attempt_id")]
        result = []
        supported = self._knowledge_evidence(connection)
        for module in self.modules.values():
            ids = set(module["activity_ids"])
            rows = [r for r in attempts if r["item_id"] in ids and json.loads(r["data_json"]).get("content_revision") == self.activities[r["item_id"]]["revision"]]
            independent = [r for r in rows if r["rating"] == "green" and not r["assisted"] and r["qualified"] and self.activities[r["item_id"]]["kind"] in ("independent", "transfer")]
            # A failure removes the current competency assertion until subsequent
            # independent evidence is rebuilt. Historical attempts remain visible.
            last_failure = max((r["attempt_id"] for r in rows if r["rating"] in ("red", "orange") and self.activities[r["item_id"]]["kind"] in ("independent", "transfer")), default=0)
            current = [r for r in independent if r["attempt_id"] > last_failure]
            days = {scheduling.local_day(datetime.fromisoformat(r["happened_at"]), timezone).isoformat() for r in current}
            variants = {r["item_id"] for r in current}
            transfer = any(self.activities[r["item_id"]]["kind"] == "transfer" for r in current)
            baseline = len(variants) >= 2
            passed = baseline and len(days) >= 2 and transfer
            states = [dict(r) for r in connection.execute("SELECT * FROM practice_state") if r["item_id"] in ids]
            due = any(r["due"] <= scheduling.iso(now) and self.activities[r["item_id"]]["kind"] in ("independent", "transfer") for r in states)
            status = "independent" if baseline and not due else "consolidate" if last_failure or baseline and due else "in_progress" if rows else "new"
            result.append({"id": module["id"], "title": module["title"], "competency_id": module["competency_id"],
                "status": status, **self._frontier_fields(connection, module, supported),
                "reason": "Révision arrivée à échéance." if passed and due else "Une tentative indique un point à consolider." if last_failure else "Deux tâches indépendantes distinctes ouvrent la suite; l'espacement et le transfert consolident ensuite." if rows else "Commencer par le rappel et l'exemple du cours.",
                "evidence": {"baseline_ready": baseline, "durable": passed, "attempts": len(rows), "independent_successes": len(current), "spaced_days": len(days), "distinct_variants": len(variants), "transfer_success": transfer,
                    "machine_checked": sum(r["assessment"] in ("machine_checked", "mixed") for r in current), "self_reported": sum(r["assessment"] in ("self_report", "mixed") for r in current), "mixed_assessment": sum(r["assessment"] == "mixed" for r in current),
                    "guided_or_viewed": sum(self.activities[r["item_id"]]["kind"] in ("worked", "guided") for r in rows)},
                "next_due": min((r["due"] for r in states if self.activities[r["item_id"]]["kind"] in ("independent", "transfer")), default=None)})
        return result

    def overview(self):
        with self.db.connection() as c:
            modules = self.profile(c)
            active = c.execute("SELECT id,mode,version,cursor,queue_json FROM study_sessions WHERE status='active' ORDER BY updated_at DESC LIMIT 1").fetchone()
        for module in modules:
            module["recommended"] = False
        candidates = [x for x in modules if x["status"] == "consolidate"]
        if not candidates:
            candidates = [x for x in modules if x["available"] and not x["evidence"]["baseline_ready"]]
        if not candidates:
            # A blocked frontier routes to its earliest prerequisites, not to
            # an unexplained transformed advanced task.
            candidates = sorted((x for x in modules if not x["evidence"]["baseline_ready"]),
                key=lambda x: (len(x["prerequisites_to_review"])+len(x["external_prerequisites"]), list(self.modules).index(x["id"])))
        if candidates:
            candidates[0]["recommended"] = True
        return {"ok": True, "available": bool(self.practice), "modules": modules,
            "counts": {name: sum(m["status"] == status for m in modules) for name, status in (("new", "new"), ("in_progress", "in_progress"), ("independent", "independent"), ("consolidate", "consolidate"))},
            "active_session": {"id": active["id"], "mode": active["mode"], "version": active["version"], "completed": active["cursor"], "total": len(json.loads(active["queue_json"]))} if active else None,
            "policy": POLICY}

    def _row(self, c, session_id, expected=None, *, allow_stale=False):
        row = c.execute("SELECT * FROM study_sessions WHERE id=?", (session_id,)).fetchone()
        if not row:
            raise ApiError("Séance introuvable.", "unknown_session", 404)
        row = dict(row)
        row["queue"] = json.loads(row.pop("queue_json"))
        row["step"] = json.loads(row.pop("step_json"))
        if not allow_stale and row["content_fingerprint"] != self.practice["fingerprint"]:
            raise ApiError("Le contenu du parcours a changé. Fermez cette séance et commencez-en une nouvelle.", "study_content_updated", 409)
        if expected is not None:
            self.db.check_version(row, expected)
            if row["status"] != "active":
                raise ApiError("Cette séance est terminée.", "session_completed", 409)
        return row

    def _current(self, row):
        return row["queue"][row["cursor"]] if row["status"] == "active" and row["cursor"] < len(row["queue"]) else None

    def _hints(self, entry):
        if entry["source"] == "practice":
            return self.practice["fragments"][entry["id"]].get("hint_html", [])
        if entry["source"] == "foundation":
            return []
        return self.practice["hints"].get(entry["id"], [])

    def public(self, c, row):
        result = {"ok": True, "session_id": row["id"], "mode": row["mode"], "status": row["status"],
            "version": row["version"], "index": row["cursor"], "total": len(row["queue"]),
            "progress": {"completed": row["cursor"], "total": len(row["queue"])}, "current": None}
        entry = self._current(row)
        if entry is None:
            return result
        step = row["step"]
        if entry["source"] == "practice":
            item = self.activities.get(entry["id"])
            if item is None:
                raise ApiError("Cette activité n'est plus disponible.", "retired_activity", 409)
            frag = self.practice["fragments"][item["id"]]
            state = c.execute("SELECT * FROM practice_state WHERE item_id=?", (item["id"],)).fetchone()
            current = {"id": item["id"], "source": "practice", "type": "practice", "kind": item["kind"],
                "category": None, "module_id": item["module_id"], "competency_ids": item["competency_ids"],
                "item_version": entry["item_version"], "content_revision": entry["content_revision"], "answer_format": None}
            spec = item.get("answer_spec")
            if spec and spec["kind"] == "number":
                current["answer_format"] = {"kind": "number", "count": len(spec["values"])}
            elif spec and spec["kind"] == "choice":
                current["answer_format"] = {"kind": "choice", "options": frag["options"]}
        elif entry["source"] == "foundation":
            item = self.knowledge[entry["id"]]
            prompt = "<p><strong>Prérequis : " + escape(item["label"]) + ".</strong> " + escape(item.get("description", "")) + "</p>"
            frag = {"front_html": prompt, "back_html": "<p>Cette base est supposée connue dans le cours BACO. Les liens indiquent où elle intervient. Si elle pose difficulté, consulte ton cours antérieur avant le module.</p>", "source_links": self._source_links(item)}
            current = {"id": item["id"], "source": "foundation", "type": "practice", "kind": "worked", "category": None,
                "module_id": entry.get("module_id"), "competency_ids": [], "item_version": 0, "content_revision": item.get("revision", "1"), "answer_format": None}
        else:
            item = self.db.item(c, entry["id"])
            state = self.db.state(c, item)
            frag = self.legacy_fragments[item["id"]]
            current = {"id": item["id"], "source": "legacy", "type": item["type"],
                "kind": item.get("category", "exercise"), "category": item.get("category"),
                "module_id": None, "competency_ids": item.get("competencies", []),
                "item_version": entry["item_version"], "content_revision": entry["content_revision"], "answer_format": None}
            if item["type"] == "exercise":
                current.update(td=item["td"], exercise=item.get("exercise"), label=item.get("label"))
        current.update(html=frag["front_html"], front_html=frag["front_html"],
            revealed=step["revealed"], hint_count=step["hint_count"],
            hint_html=self._hints(entry)[:step["hint_count"]],
            hint_available=not step["revealed"] and step["hint_count"] < len(self._hints(entry)),
            checked={"correct": step["checked"]["correct"], "assisted": bool(step["hint_count"] or step.get("assisted")), "verification_scope": item.get("verification_scope", "final-answer-only")} if step["checked"] is not None else None)
        if step["revealed"]:
            current.update(back_html=frag["back_html"], source_links=frag.get("source_links", []),
                rubric=item.get("rubric", item.get("grading_criteria", [])))
        result["current"] = current
        return result

    def session(self, session_id):
        self.available()
        with self.db.connection() as c:
            return self.public(c, self._row(c, session_id))

    def _entry(self, source, key, **extra):
        return {"source": source, "id": key, **extra}

    def _capture_entry(self, c, entry):
        if entry["source"] == "legacy":
            item = self.db.item(c, entry["id"])
            state = self.db.state(c, item)
            entry.update(item_version=state["version"], content_revision=item["revision"])
        elif entry["source"] == "foundation":
            entry.update(item_version=0, content_revision=self.knowledge[entry["id"]].get("revision", "1"))
        else:
            item = self.activities[entry["id"]]
            state = c.execute("SELECT version FROM practice_state WHERE item_id=?", (item["id"],)).fetchone()
            entry.update(item_version=state[0] if state else 0, content_revision=item["revision"])
        return entry

    def _module_next(self, c, module):
        states = {r["item_id"]: dict(r) for r in c.execute("SELECT * FROM practice_state")}
        unseen = [key for key in module["activity_ids"] if key not in states]
        return unseen or [min(module["activity_ids"], key=lambda key: states[key]["due"])]

    def _make_queue(self, c, mode, module_id):
        profiles = self.profile(c)
        if mode == "practice":
            if module_id not in self.modules:
                raise ApiError("Parcours inconnu.", "unknown_module", 404)
            return [self._entry("practice", key) for key in self.modules[module_id]["activity_ids"]]
        if mode == "diagnostic":
            mods = list(self.modules.values())
            indices = sorted({round(i * (len(mods) - 1) / max(1, min(10, len(mods)) - 1)) for i in range(min(10, len(mods)))})
            return [self._entry("practice", next(key for key in mods[i]["activity_ids"] if self.activities[key]["kind"] == "independent")) for i in indices]
        introduced = [p for p in profiles if p["status"] != "new"]
        if mode == "cumulative":
            # Oldest evidence first, spanning competencies; never expose a fresh
            # module merely to fill an assessment quota.
            ranked = sorted(introduced, key=lambda p: (p["next_due"] or "", p["id"]))
            result = []
            for p in ranked[:POLICY["cumulative_limit"]]:
                keys = [key for key in self.modules[p["id"]]["activity_ids"] if self.activities[key]["kind"] in ("independent", "transfer")]
                states = {r["item_id"]: r["due"] for r in c.execute("SELECT item_id,due FROM practice_state")}
                key = min(keys, key=lambda k: (states.get(k, ""), k))
                result.append(self._entry("practice", key))
            return result
        cards = select_queue(self.db, self.content, kind="card", limit=500)["items"]
        exercises = select_queue(self.db, self.content, kind="exercise", limit=500)["items"]
        due_cards = [x for x in cards if not x["is_new"]]
        new_cards = [x for x in cards if x["is_new"]]
        result = []
        while (due_cards or exercises) and len(result) < POLICY["due_slot_limit"]:
            if due_cards:
                result.append(self._entry("legacy", due_cards.pop(0)["id"]))
            if exercises and len(result) < POLICY["due_slot_limit"]:
                result.append(self._entry("legacy", exercises.pop(0)["id"]))
        # Include spaced practice from known modules before introducing a new one.
        states = {r["item_id"]: dict(r) for r in c.execute("SELECT * FROM practice_state")}
        refresh_ids = {r[0] for r in c.execute("SELECT id FROM practice_catalog WHERE needs_refresh=1")}
        due_practice = [key for key, s in states.items() if key in self.activities and (key in refresh_ids or s["due"] <= scheduling.iso(self.db.now())) and self.activities[key]["kind"] in ("independent", "transfer")]
        due_practice.sort(key=lambda key: (states[key]["due"], key))
        selected_competencies = set()
        for key in due_practice:
            item = self.activities[key]
            if set(item["competency_ids"]) & selected_competencies:
                continue
            result.append(self._entry("practice", key))
            selected_competencies.update(item["competency_ids"])
            if len(selected_competencies) >= 2 or len(result) >= 10:
                break
        # Unresolved failures, including cumulative checks, remain targeted
        # until the learner actually completes the suggested worked example.
        pending_blocked = None
        for target in c.execute("SELECT * FROM remediation_targets WHERE resolved_at IS NULL ORDER BY created_at,id LIMIT 2"):
            module = self.modules.get(target["module_id"])
            profile = next((p for p in profiles if p["id"] == target["module_id"]), None)
            if profile and not profile["available"]:
                pending_blocked = pending_blocked or profile
                continue
            if module and len(result) < 12:
                key = next((k for k in module["activity_ids"] if self.activities[k]["kind"] == "worked"), None)
                if key and not any(e["id"] == key for e in result):
                    result.append(self._entry("practice", key, remediation=True, remediation_target=target["id"]))
        today = self.day()
        introduced_today = {self.activities[key]["module_id"] for key, state in states.items() if key in self.activities and self.day(datetime.fromisoformat(state["introduced_at"])) == today}
        ever_before_today = {self.activities[key]["module_id"] for key, state in states.items() if key in self.activities and self.day(datetime.fromisoformat(state["introduced_at"])) < today}
        new_today = introduced_today - ever_before_today
        ongoing = [p for p in profiles if p["status"] in ("in_progress", "consolidate") and not p["evidence"]["baseline_ready"]]
        chosen = next((p for p in ongoing if p["available"] and any(key not in states for key in self.modules[p["id"]]["activity_ids"])), None)
        candidates = [p for p in profiles if p["status"] == "new"] if len(new_today) < POLICY["new_modules_per_day"] else []
        if chosen is None:
            chosen = next((p for p in candidates if p["available"]), None)
        blocked = pending_blocked
        if blocked:
            chosen = None
        elif chosen is None:
            blocked_candidates = ongoing + candidates
            blocked = min(blocked_candidates, key=lambda p: (len(p["prerequisites_to_review"])+len(p["external_prerequisites"]), list(self.modules).index(p["id"])), default=None)
        additional = []
        if chosen:
            for key in self._module_next(c, self.modules[chosen["id"]])[:3]:
                if not any(e["id"] == key for e in result):
                    additional.append(self._entry("practice", key))
        if blocked:
            for key in blocked["external_prerequisites"][:2]:
                additional.append(self._entry("foundation", key, module_id=blocked["id"]))
            missing = set(blocked["prerequisites_to_review"])
            # Select only admissions already permitted by the original queue.
            prerequisite_cards = [x for x in new_cards if missing & set(self.content["items"][x["id"]].get("knowledge_ids", [])) and self.content["items"][x["id"]].get("category") == "recall"]
            rest = [x for x in new_cards if x not in prerequisite_cards]
            new_cards = prerequisite_cards + rest
        # Actually weave new recall between guided steps. Existing due entries
        # stay at the front in exactly their previously determined order.
        while len(result) < 12 and (additional or new_cards):
            if additional:
                result.append(additional.pop(0))
            if new_cards and len(result) < 12:
                result.append(self._entry("legacy", new_cards.pop(0)["id"]))
        return result[:12]

    def start(self, data):
        self.available()
        mode = data.get("mode")
        if mode not in ("daily", "diagnostic", "cumulative", "practice"):
            raise ApiError("Type de séance inconnu.")
        if mode == "practice" and not isinstance(data.get("module_id"), str):
            raise ApiError("Choisissez un parcours précis.")
        if mode != "practice" and data.get("module_id"):
            raise ApiError("Le parcours ne s'applique qu'à l'entraînement choisi.")
        request_hash = fingerprint({"operation": "study.start", "payload": data})
        with self.db.transaction() as c:
            replay = self.db.receipt(c, data["mutation_id"], request_hash)
            if replay:
                return replay
            active = c.execute("SELECT id FROM study_sessions WHERE mode=? AND status='active' AND content_fingerprint=? ORDER BY updated_at DESC", (mode, self.practice["fingerprint"])).fetchall()
            for found in active:
                row = self._row(c, found[0])
                if mode != "practice" or any(self.activities.get(e["id"], {}).get("module_id") == data.get("module_id") for e in row["queue"]):
                    result = self.public(c, row)
                    self.db.commit_receipt(c, data["mutation_id"], request_hash, result, self.db.now())
                    return result
            queue = [self._capture_entry(c, e) for e in self._make_queue(c, mode, data.get("module_id"))]
            now = scheduling.iso(self.db.now())
            sid = str(uuid.uuid4())
            c.execute("INSERT INTO study_sessions VALUES (?,?,?,?,?,?,?,?,?,?)", (sid, mode, "active" if queue else "completed", 1, now, now, self.practice["fingerprint"], canonical(queue), 0, canonical(EMPTY_STEP)))
            c.execute("INSERT INTO study_events(session_id,mutation_id,happened_at,event_type,data_json) VALUES (?,?,?,?,?)", (sid, data["mutation_id"], now, "start", canonical({"count": len(queue), "mode": mode})))
            result = self.public(c, self._row(c, sid))
            self.db.commit_receipt(c, data["mutation_id"], request_hash, result, self.db.now())
            return result

    def _save_session(self, c, row, data, action):
        row["version"] += 1
        c.execute("UPDATE study_sessions SET status=?,version=?,updated_at=?,queue_json=?,cursor=?,step_json=? WHERE id=?", (row["status"], row["version"], scheduling.iso(self.db.now()), canonical(row["queue"]), row["cursor"], canonical(row["step"]), row["id"]))
        c.execute("INSERT INTO study_events(session_id,mutation_id,happened_at,event_type,data_json) VALUES (?,?,?,?,?)", (row["id"], data["mutation_id"], scheduling.iso(self.db.now()), action, canonical({"cursor": row["cursor"], "hint_count": row["step"]["hint_count"]})))
        self.db.fault("after_study_event")

    def _exposure_key(self, entry):
        return "study_exposure:" + entry["source"] + ":" + entry["id"]

    def _recent_exposures(self, c, entry):
        found = c.execute("SELECT value_json FROM adaptive_meta WHERE key=?", (self._exposure_key(entry),)).fetchone()
        today = self.day()
        return {sid: exposure for sid, exposure in (json.loads(found[0]) if found else {}).items()
                if self.day(datetime.fromisoformat(exposure["at"])) == today
                and exposure["revision"] == entry.get("content_revision")}

    def _record_exposure(self, c, row, entry):
        # Per-session values prevent a current-session reveal from overwriting
        # evidence that the same answer was seen elsewhere just beforehand.
        exposures = self._recent_exposures(c, entry)
        exposures[row["id"]] = {"at": scheduling.iso(self.db.now()), "revision": entry.get("content_revision")}
        c.execute("INSERT INTO adaptive_meta VALUES (?,?) ON CONFLICT(key) DO UPDATE SET value_json=excluded.value_json",
                  (self._exposure_key(entry), canonical(exposures)))

    def act(self, session_id, action, data):
        self.available()
        request_hash = fingerprint({"operation": "study." + action, "session_id": session_id, "payload": data})
        with self.db.transaction() as c:
            replay = self.db.receipt(c, data["mutation_id"], request_hash)
            if replay:
                return replay
            if type(data["expected_version"]) is not int or data["expected_version"] < 0:
                raise ApiError("Version invalide.")
            row = self._row(c, session_id, data["expected_version"], allow_stale=action == "close")
            entry = self._current(row)
            if entry is None:
                raise ApiError("Cette séance est terminée.", "session_completed", 409)
            step = row["step"]
            last_result = None
            if action in ("hint", "reveal", "check", "answer", "resync"):
                if any(sid != row["id"] for sid in self._recent_exposures(c, entry)):
                    step["assisted"] = True
                    step["cross_session_exposure"] = True
            if action == "close":
                row["status"] = "closed"
            elif action == "hint":
                hints = self._hints(entry)
                if step["revealed"] or step["hint_count"] >= len(hints):
                    raise ApiError("Aucun indice supplémentaire.", "no_hint", 409)
                step["hint_count"] += 1
            elif action == "resync":
                old_revision = entry.get("content_revision")
                exposed = bool(step["revealed"] or step["hint_count"] or step.get("checked"))
                self._capture_entry(c, entry)
                step["assisted"] = bool(step.get("assisted") or exposed)
                if old_revision != entry.get("content_revision"):
                    step["checked"] = None
                step["resynced"] = True
            elif action == "reveal":
                step["revealed"] = True
            elif action == "check":
                if entry["source"] != "practice" or step["revealed"] or step["checked"] is not None:
                    raise ApiError("La première réponse est déjà fixée, ou cette question est auto-évaluée.", "answer_already_revealed", 409)
                item = self.activities[entry["id"]]
                spec = item.get("answer_spec")
                if not spec:
                    raise ApiError("Cette réponse se compare à la correction.")
                answer = data.get("answer")
                if spec["kind"] == "choice":
                    if not isinstance(answer, str) or answer not in [o["id"] for o in spec["options"]]:
                        raise ApiError("Choisissez une réponse proposée.")
                    correct = answer == spec["correct"]
                else:
                    values = answer if isinstance(answer, list) else [answer]
                    if len(values) != len(spec["values"]):
                        raise ApiError("Le nombre de valeurs attendu est incorrect.")
                    try:
                        parsed = [parse_number(x) for x in values]
                        target = [parse_number(x) for x in spec["values"]]
                    except (ValueError, ZeroDivisionError, OverflowError):
                        raise ApiError("Saisissez des nombres ou fractions valides.")
                    tolerance = Fraction(str(spec.get("tolerance", 0)))
                    correct = all(abs(a-b) <= tolerance for a,b in zip(parsed,target))
                step["checked"] = {"correct": correct, "answer": answer}
                step["revealed"] = True
            elif action == "answer":
                if not step["revealed"]:
                    raise ApiError("Ouvrez la réponse avant de valider votre tentative.", "answer_not_revealed", 409)
                if entry["source"] == "practice":
                    last_result = self._practice_answer(c, row, entry, data)
                elif entry["source"] == "foundation":
                    if data.get("rating") != "viewed":
                        raise ApiError("Confirmez simplement ce rappel de prérequis.")
                    c.execute("INSERT INTO adaptive_meta VALUES (?,?) ON CONFLICT(key) DO UPDATE SET value_json=excluded.value_json", ("foundation_seen:"+entry["id"], canonical(scheduling.iso(self.db.now()))))
                    last_result = {"id": entry["id"], "rating": "viewed", "assessment": "viewed", "qualified": False, "assisted": True}
                else:
                    last_result = self._legacy_answer(c, row, entry, data)
                # This real attempt has now accounted for any earlier help.
                # FSRS may legitimately repeat it minutes later; do not keep
                # treating a completed review as ungraded answer exposure.
                c.execute("DELETE FROM adaptive_meta WHERE key=?", (self._exposure_key(entry),))
                if entry.get("remediation_target"):
                    c.execute("UPDATE remediation_targets SET resolved_at=? WHERE id=?", (scheduling.iso(self.db.now()), entry["remediation_target"]))
                # Specific, optional remediation is scheduled only after an
                # actual failed attempt. It never credits prerequisites.
                if last_result.get("rating") in ("red", "orange"):
                    self._insert_remediation(c, row, entry, data["mutation_id"])
                row["cursor"] += 1
                row["step"] = dict(EMPTY_STEP)
                if row["cursor"] >= len(row["queue"]):
                    row["status"] = "completed"
            else:
                raise ApiError("Action inconnue.")
            if action in ("hint", "reveal", "check"):
                self._record_exposure(c, row, entry)
            self._save_session(c, row, data, action)
            result = self.public(c, row)
            if last_result is not None:
                result["last_result"] = last_result
            self.db.commit_receipt(c, data["mutation_id"], request_hash, result, self.db.now())
            return result

    def _practice_answer(self, c, row, entry, data):
        item = self.activities[entry["id"]]
        step = row["step"]
        rating = data.get("rating")
        if item["kind"] == "worked":
            if rating != "viewed":
                raise ApiError("Confirmez simplement la lecture de l'exemple.")
        elif rating not in ("red", "orange", "green"):
            raise ApiError("Évaluation de pratique invalide.")
        assisted = bool(step["hint_count"] or step.get("assisted") or item["kind"] in ("worked", "guided") or (item.get("answer_spec") and step["checked"] is None))
        assessment = "viewed" if item["kind"] == "worked" else "mixed" if step["checked"] is not None and item.get("assessment_mode") == "objective-and-self" else "machine_checked" if step["checked"] is not None else "self_report"
        if step["checked"] is not None and not step["checked"]["correct"]:
            rating = "red"
        elif assisted and rating == "green":
            rating = "orange"
        state = c.execute("SELECT * FROM practice_state WHERE item_id=?", (item["id"],)).fetchone()
        state = dict(state) if state else None
        if (state["version"] if state else 0) != entry["item_version"]:
            raise ApiError("Cette activité a été évaluée ailleurs. Actualisez son état enregistré.", "stale_item", 409)
        if entry["content_revision"] != item["revision"]:
            raise ApiError("Le contenu de cette activité a changé.", "stale_revision", 409)
        now = self.db.now()
        today = self.day(now)
        fresh_revision = bool(c.execute("SELECT needs_refresh FROM practice_catalog WHERE id=?", (item["id"],)).fetchone()[0])
        is_spaced = fresh_revision or not state or (state["due"] <= scheduling.iso(now) and (not state["last_success"] or state["last_success"] != today))
        qualified = bool(rating == "green" and not assisted and is_spaced and item["kind"] in ("independent", "transfer"))
        count = (state["qualifying_count"] if state and not fresh_revision else 0) + int(qualified)
        if rating in ("red", "orange"):
            count = 0
        base = [3,2,2,2,1][item["complexity"]-1]
        interval = 1 if rating in ("red", "orange", "viewed") else min(90, base * 2**min(count-1 if count else 0, 7))
        due = scheduling.iso(now + timedelta(days=interval))
        if state and not qualified and rating == "green":
            due = min(due, state["due"])
        last_success = today if qualified else state["last_success"] if state else None
        event = {"rating": rating, "requested_rating": data["rating"], "content_revision": item["revision"],
            "kind": item["kind"], "module_id": item["module_id"], "competency_ids": item["competency_ids"],
            "self_assessment_rating": data["rating"], "assessment_mode": item.get("assessment_mode", "self"),
            "hint_count": step["hint_count"], "checked": step["checked"], "verification_scope": item.get("verification_scope", "self-report"), "note": data.get("note", ""),
            "cross_session_exposure": bool(step.get("cross_session_exposure")),
            "feedback_code": data.get("feedback_code", ""), "policy": POLICY["version"],
            "due": due, "fresh_revision": fresh_revision, "qualification_reason": "independent_spaced_success" if qualified else "assisted" if assisted else "early_or_unsuccessful", "qualifying_count": count}
        c.execute("INSERT INTO practice_attempts(item_id,session_id,mutation_id,happened_at,rating,assessment,assisted,qualified,data_json) VALUES (?,?,?,?,?,?,?,?,?)", (item["id"], row["id"], data["mutation_id"], scheduling.iso(now), rating, assessment, int(assisted), int(qualified), canonical(event)))
        self.db.fault("after_practice_history")
        version = state["version"]+1 if state else 1
        c.execute("""INSERT INTO practice_state VALUES (?,?,?,?,?,?,?,?) ON CONFLICT(item_id) DO UPDATE SET version=excluded.version,
            due=excluded.due,changed_at=excluded.changed_at,rating=excluded.rating,qualifying_count=excluded.qualifying_count,last_success=excluded.last_success""", (item["id"], version, due, state["introduced_at"] if state else scheduling.iso(now), scheduling.iso(now), rating, count, last_success))
        c.execute("UPDATE practice_catalog SET needs_refresh=0 WHERE id=?", (item["id"],))
        return {"id": item["id"], "rating": rating, "assessment": assessment, "verification_scope": item.get("verification_scope", "self-report"), "assisted": assisted, "qualified": qualified, "due": due}

    def _legacy_answer(self, c, row, entry, data):
        item = self.db.item(c, entry["id"])
        state = self.db.state(c, item)
        # Snapshot at presentation/reveal is held in step state below. A second
        # tab may not silently overwrite an original item's independent rating.
        expected = entry["item_version"]
        if state["version"] != expected:
            raise ApiError("Cette question a été évaluée ailleurs. Actualisez son état enregistré.", "stale_item", 409)
        revision = entry["content_revision"]
        rating = data.get("rating")
        if item["type"] == "card":
            if type(rating) is not int or rating not in (1, 2, 3, 4):
                raise ApiError("Évaluation de carte invalide.")
        elif rating not in ("red", "orange", "green"):
            raise ApiError("Évaluation d'exercice invalide.")
        if row["step"]["hint_count"] or row["step"].get("assisted"):
            if item["type"] == "card":
                rating = 1
            elif rating == "green":
                rating = "orange"
        # A deterministic child UUID keeps both receipts distinct and atomically
        # bound to the outer session action in the same SQLite transaction.
        child = str(uuid.uuid5(uuid.UUID(data["mutation_id"]), "legacy-review"))
        result = self.db.review({"item_id": item["id"], "rating": rating, "expected_version": expected,
            "content_revision": revision, "mutation_id": child, "note": data.get("note", "")}, fuzzing=self.fuzzing, connection=c)
        return {**result, "rating": "red" if rating == 1 else "orange" if rating == 2 else "green" if isinstance(rating,int) else rating, "assessment": "self_report", "assisted": bool(row["step"]["hint_count"] or row["step"].get("assisted"))}

    def _insert_remediation(self, c, row, entry, mutation_id):
        # No forced diagnostic: failure suggests one reviewed worked example.
        # Inserting at most two per session bounds the workload.
        if entry["source"] == "practice":
            item = self.activities[entry["id"]]
            if item["kind"] in ("worked", "guided"):
                return
            competencies = item["competency_ids"]
        else:
            item = self.content["items"][entry["id"]]
            if item["type"] != "exercise":
                return
            competencies = item.get("competencies", [])
        module = next((m for m in self.modules.values() if m["competency_id"] in competencies), None)
        if not module:
            return
        pending = c.execute("SELECT id FROM remediation_targets WHERE module_id=? AND resolved_at IS NULL ORDER BY created_at LIMIT 1", (module["id"],)).fetchone()
        target_id = pending[0] if pending else str(uuid.uuid5(uuid.UUID(mutation_id), "remediation"))
        if not pending:
            c.execute("INSERT INTO remediation_targets VALUES (?,?,?,?,NULL)", (target_id, module["id"], entry["id"], scheduling.iso(self.db.now())))
        ready = self._frontier_fields(c, module, self._knowledge_evidence(c))["available"]
        if row["mode"] == "cumulative" or (not ready and row["mode"] != "practice") or sum(bool(e.get("remediation")) for e in row["queue"]) >= 2 or (row["mode"] == "daily" and len(row["queue"]) >= POLICY["daily_session_limit"]):
            return
        key = next((k for k in module["activity_ids"] if self.activities[k]["kind"] == "worked"), None)
        if key and not any(e["id"] == key for e in row["queue"][row["cursor"]+1:]):
            row["queue"].insert(row["cursor"]+1, self._capture_entry(c, self._entry("practice", key, remediation=True, remediation_target=target_id)))

    def feedback(self, data):
        self.available()
        item_id, kind = data.get("item_id"), data.get("kind")
        if not isinstance(item_id, str) or item_id not in self.activities and item_id not in self.content["items"] and item_id not in self.knowledge:
            raise ApiError("Question inconnue.", "unknown_item", 404)
        if kind not in ("unclear", "incorrect", "layout", "other"):
            raise ApiError("Type de signalement invalide.")
        request_hash = fingerprint({"operation": "study.feedback", "payload": data})
        with self.db.transaction() as c:
            replay = self.db.receipt(c, data["mutation_id"], request_hash)
            if replay:
                return replay
            c.execute("INSERT INTO content_feedback(item_id,mutation_id,happened_at,kind,note) VALUES (?,?,?,?,?)", (item_id,data["mutation_id"],scheduling.iso(self.db.now()),kind,data.get("note", "")))
            result = {"ok": True, "saved": True}
            self.db.commit_receipt(c, data["mutation_id"], request_hash, result, self.db.now())
            return result

    def analytics(self):
        with self.db.connection() as c:
            attempts = [dict(r) for r in c.execute("SELECT item_id,rating,assessment,assisted,qualified,happened_at FROM practice_attempts")]
            feedback = [dict(r) for r in c.execute("SELECT item_id,kind,note,happened_at FROM content_feedback ORDER BY feedback_id DESC LIMIT 100")]
            profiles = self.profile(c)
            legacy_count = c.execute("SELECT count(*) FROM review_attempts").fetchone()[0]
            trouble = []
            for key in sorted({r["item_id"] for r in attempts}):
                rs = [r for r in attempts if r["item_id"] == key and r["assessment"] != "viewed"]
                failed = sum(r["rating"] in ("red", "orange") for r in rs)
                if len(rs) >= 3 and failed >= 2:
                    trouble.append({"item_id": key, "attempts": len(rs), "difficult_attempts": failed,
                        "interpretation": "Point à examiner avec les tentatives et le contenu; ne prouve pas une erreur de rédaction."})
        return {"ok": True, "practice_attempts": len(attempts), "legacy_review_attempts": legacy_count,
            "machine_checked": sum(r["assessment"] in ("machine_checked", "mixed") for r in attempts),
            "self_reported": sum(r["assessment"] in ("self_report", "mixed") for r in attempts),
            "mixed_assessment": sum(r["assessment"] == "mixed" for r in attempts),
            "guided_or_viewed": sum(r["assisted"] or r["assessment"] == "viewed" for r in attempts),
            "modules": profiles, "repeated_difficulty": trouble, "feedback": feedback,
            "interpretation": "Données personnelles descriptives. Une auto-évaluation n'est pas une preuve vérifiée; un échec isolé ne diagnostique pas un défaut du contenu."}
