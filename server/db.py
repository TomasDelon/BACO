"""SQLite persistence. All state/history/receipts commit in one transaction."""
from __future__ import annotations

from contextlib import contextmanager, nullcontext
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sqlite3
import uuid

from . import scheduling

SCHEMA_VERSION = 2
ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9:._-]{0,180}$")


class ApiError(Exception):
    def __init__(self, message, code="invalid_request", status=400):
        super().__init__(message)
        self.message, self.code, self.status = message, code, status


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def fingerprint(value):
    return sha256(canonical(value).encode()).hexdigest()


def default_data_dir():
    return Path(os.environ.get("XDG_DATA_HOME", str(Path.home() / ".local/share"))) / "ensimag-baco"


def semantic_hash(item):
    supplied = item.get("semantic_hash", item.get("semantic_sha256"))
    if supplied is not None:
        if not isinstance(supplied, str) or not re.fullmatch(r"[0-9a-f]{64}", supplied):
            raise ValueError(f"Invalid semantic hash: {item['id']}")
        return supplied
    fields = ("front_blocks", "question_blocks", "answer_blocks", "answer_ref", "answer_refs",
              "statement_spans", "correction_spans", "context_spans", "source_hashes", "grading_criteria")
    value = {k: item[k] for k in fields if k in item}
    if not value:
        raise ValueError(f"Missing semantic source fields: {item['id']}")
    return fingerprint(value)


def load_content(project_root):
    """Validate backend-facing identity metadata before opening/writing a DB.

    The publishing pipeline additionally checks mathematical spans and coverage.
    """
    folder = Path(project_root) / "content/learning"
    catalog = json.loads((folder / "catalog.json").read_text())
    cards_doc = json.loads((folder / "cards.json").read_text())
    questions_doc = json.loads((folder / "questions.json").read_text())
    content_version = catalog.get("content_version")
    if not isinstance(content_version, str) or not content_version:
        raise ValueError("Missing content_version")
    items = {}
    for typ, document, key in (("card", cards_doc, "cards"), ("exercise", questions_doc, "questions")):
        if not isinstance(document.get(key), list):
            raise ValueError(f"Invalid {key} manifest")
        for source in document[key]:
            item = dict(source)
            identifier = item.get("id")
            if not isinstance(identifier, str) or not ID_PATTERN.fullmatch(identifier) or identifier in items:
                raise ValueError(f"Invalid or duplicate ID: {identifier}")
            if not isinstance(item.get("revision"), str) or not item["revision"]:
                raise ValueError(f"Missing revision: {identifier}")
            if item.get("status") not in ("active", "retired"):
                raise ValueError(f"Missing status: {identifier}")
            if type(item.get("complexity")) is not int or not 1 <= item["complexity"] <= 5:
                raise ValueError(f"Invalid complexity: {identifier}")
            if not isinstance(item.get("complexity_rationale"), str) or not item["complexity_rationale"].strip():
                raise ValueError(f"Missing complexity rationale: {identifier}")
            for field in ("prerequisites", "competencies", "knowledge_ids"):
                if not isinstance(item.get(field), list) or not all(isinstance(x, str) for x in item[field]):
                    raise ValueError(f"Invalid {field}: {identifier}")
            if typ == "card" and item.get("category") not in ("recall", "understanding"):
                raise ValueError(f"Invalid card category: {identifier}")
            if typ == "exercise" and item.get("td") not in {f"td{i}" for i in range(1, 6)}:
                raise ValueError(f"Invalid TD: {identifier}")
            item["type"] = typ
            item["semantic_hash"] = semantic_hash(item)
            items[identifier] = item
    if not items:
        raise ValueError("The content corpus is empty")
    nodes = {}
    for field in ("knowledge", "competencies"):
        if not isinstance(catalog.get(field), list):
            raise ValueError(f"Invalid catalog {field}")
        for node in catalog[field]:
            if not isinstance(node.get("id"), str) or node["id"] in nodes:
                raise ValueError("Invalid or duplicate graph node")
            nodes[node["id"]] = node
    for item in items.values():
        for ref in item["prerequisites"] + item["knowledge_ids"] + item["competencies"]:
            if ref not in nodes:
                raise ValueError(f"Unresolved graph reference {ref} on {item['id']}")
    graph = {key: [] for key in nodes}
    for edge in catalog.get("edges", []):
        before, after = edge.get("from", edge.get("source")), edge.get("to", edge.get("target"))
        if before not in nodes or after not in nodes or not edge.get("rationale", edge.get("justification")):
            raise ValueError("Invalid graph edge")
        if edge.get("type") == "requires":
            graph[after].append(before)
        elif edge.get("type") != "related":
            raise ValueError("Invalid edge type")
    done, visiting = set(), set()
    def visit(key):
        if key in visiting:
            raise ValueError("Prerequisite cycle")
        if key in done:
            return
        visiting.add(key)
        for dep in graph[key]:
            visit(dep)
        visiting.remove(key)
        done.add(key)
    for key in graph:
        visit(key)
    return {"version": content_version, "catalog": catalog, "items": items,
            "fingerprint": fingerprint({"catalog": catalog, "items": items})}


class Database:
    def __init__(self, data_dir, project_root, *, clock=None, fault_hook=None):
        self.directory = Path(data_dir).resolve()
        self.path = self.directory / "study.sqlite3"
        self.project_root = Path(project_root).resolve()
        self.clock = clock or (lambda: datetime.now(timezone.utc))
        self.fault_hook = fault_hook

    def now(self):
        return scheduling.utc(self.clock())

    @contextmanager
    def connection(self):
        connection = sqlite3.connect(self.path, timeout=10, isolation_level=None)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys=ON")
        connection.execute("PRAGMA busy_timeout=10000")
        try:
            yield connection
        finally:
            connection.close()

    @contextmanager
    def transaction(self):
        with self.connection() as connection:
            connection.execute("BEGIN IMMEDIATE")
            try:
                yield connection
                connection.commit()
            except BaseException:
                connection.rollback()
                raise

    def fault(self, point):
        if self.fault_hook:
            self.fault_hook(point)

    def initialize(self, content):
        self.directory.mkdir(parents=True, exist_ok=True, mode=0o700)
        self.directory.chmod(0o700)
        existed = self.path.exists() and self.path.stat().st_size > 0
        with self.connection() as connection:
            version = connection.execute("PRAGMA user_version").fetchone()[0]
            if version > SCHEMA_VERSION:
                raise ValueError("Database schema is newer than this BACO application")
            connection.execute("PRAGMA journal_mode=WAL")
        if existed and version < SCHEMA_VERSION:
            self.backup(reason="before-schema-migration")
        if version < SCHEMA_VERSION:
            # Every migration is one atomic unit; an interrupted upgrade leaves
            # the prior schema and all personal rows usable by the old version.
            with self.transaction() as connection:
                for next_version in range(version + 1, SCHEMA_VERSION + 1):
                    matches = list((self.project_root / "migrations").glob(f"{next_version:03d}_*.sql"))
                    if len(matches) != 1:
                        raise ValueError(f"Missing or ambiguous migration {next_version}")
                    statement = ""
                    for line in matches[0].read_text().splitlines(True):
                        statement += line
                        if sqlite3.complete_statement(statement):
                            connection.execute(statement)
                            statement = ""
                            self.fault("during_migration")
                    if statement.strip():
                        raise ValueError("Incomplete migration")
                    if next_version == 1:
                        connection.execute("INSERT INTO settings VALUES (?,?)", ("policy", canonical(scheduling.DEFAULT_POLICY)))
                    connection.execute(f"PRAGMA user_version={next_version}")
        self.path.chmod(0o600)
        self.reconcile(content)

    def backup(self, destination=None, reason="manual"):
        if not self.path.exists():
            raise ValueError("There is no database to back up")
        if destination is None:
            folder = self.directory / "backups"
            folder.mkdir(exist_ok=True, mode=0o700)
            stamp = self.now().strftime("%Y%m%dT%H%M%S%fZ")
            destination = folder / f"study-{stamp}-{reason}-{uuid.uuid4().hex[:8]}.sqlite3"
        destination = Path(destination).resolve()
        if destination.exists():
            raise ValueError("Backup destination already exists")
        destination.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        destination.touch(mode=0o600, exist_ok=False)
        try:
            with self.connection() as source:
                target = sqlite3.connect(destination)
                try:
                    source.backup(target)
                    result = target.execute("PRAGMA integrity_check").fetchone()[0]
                    if result != "ok":
                        raise RuntimeError("Backup integrity check failed")
                finally:
                    target.close()
        except BaseException:
            destination.unlink(missing_ok=True)
            raise
        return destination

    def reconcile(self, content):
        with self.connection() as connection:
            previous = connection.execute("SELECT value_json FROM settings WHERE key='content_fingerprint'").fetchone()
            if previous and json.loads(previous[0]) == content["fingerprint"]:
                return
            existing = {r["id"]: dict(r) for r in connection.execute("SELECT * FROM catalog_items")}
        # All incompatibility checks happen before backup or catalog mutation.
        for key, item in content["items"].items():
            old = existing.get(key)
            if old:
                if old["type"] != item["type"]:
                    raise ValueError(f"Incompatible item type change: {key}")
                if not old["active"] and item["status"] == "active":
                    raise ValueError(f"A retired identity cannot be reused: {key}")
                if old["semantic_hash"] != item["semantic_hash"] and old["revision"] == item["revision"]:
                    raise ValueError(f"Undocumented semantic change without revision: {key}")
        if existing:
            self.backup(reason="before-content-update")
        with self.transaction() as connection:
            changed, retired = [], []
            for key, item in content["items"].items():
                old = existing.get(key)
                revised = bool(old and old["revision"] != item["revision"])
                if revised:
                    changed.append(key)
                values = (key, item["type"], item["revision"], item["semantic_hash"],
                          int(item["status"] == "active"), item["complexity"], item["complexity_rationale"],
                          canonical(item), int(bool(revised or (old and old["needs_refresh"]))))
                connection.execute("""INSERT INTO catalog_items VALUES (?,?,?,?,?,?,?,?,?)
                    ON CONFLICT(id) DO UPDATE SET revision=excluded.revision, semantic_hash=excluded.semantic_hash,
                    active=excluded.active,complexity=excluded.complexity,complexity_rationale=excluded.complexity_rationale,
                    metadata_json=excluded.metadata_json,needs_refresh=excluded.needs_refresh""", values)
                self.fault("during_content_reconciliation")
            for key in existing.keys() - content["items"].keys():
                connection.execute("UPDATE catalog_items SET active=0 WHERE id=?", (key,))
                retired.append(key)
            for key, value in (("content_version", content["version"]), ("content_fingerprint", content["fingerprint"])):
                connection.execute("INSERT INTO settings VALUES (?,?) ON CONFLICT(key) DO UPDATE SET value_json=excluded.value_json", (key, canonical(value)))
            connection.execute("INSERT INTO content_events(happened_at,data_json) VALUES (?,?)", (
                scheduling.iso(self.now()), canonical({"version": content["version"], "revised": changed, "retired": retired})))

    def policy(self, connection=None):
        if connection is None:
            with self.connection() as conn:
                return self.policy(conn)
        return scheduling.validate_policy(json.loads(connection.execute("SELECT value_json FROM settings WHERE key='policy'").fetchone()[0]))

    def set_policy(self, policy):
        scheduling.validate_policy(policy)
        self.backup(reason="before-policy-change")
        with self.transaction() as connection:
            old = self.policy(connection)
            if old == policy:
                return
            connection.execute("UPDATE settings SET value_json=? WHERE key='policy'", (canonical(policy),))
            connection.execute("INSERT INTO settings_events(happened_at,data_json) VALUES (?,?)", (
                scheduling.iso(self.now()), canonical({"old": old, "new": policy})))

    def item(self, connection, item_id, *, active=True):
        row = connection.execute("SELECT * FROM catalog_items WHERE id=?", (item_id,)).fetchone()
        if not row:
            raise ApiError("Question inconnue.", "unknown_item", 404)
        if active and not row["active"]:
            raise ApiError("Cette question a été retirée.", "retired_item", 409)
        item = json.loads(row["metadata_json"])
        item["needs_refresh"] = bool(row["needs_refresh"])
        return item

    def state(self, connection, item):
        table = "card_state" if item["type"] == "card" else "exercise_state"
        row = connection.execute(f"SELECT * FROM {table} WHERE item_id=?", (item["id"],)).fetchone()
        if not row:
            return {"id": item["id"], "version": 0, "due": None, "qualifying_count": 0,
                    "last_success": None, "status": "none", "content_revision": item["revision"]}
        value = dict(row)
        value["id"] = value.pop("item_id")
        value["content_revision"] = item["revision"]
        if "fsrs_card_json" in value:
            value["fsrs_card"] = json.loads(value.pop("fsrs_card_json"))
            value["scheduler"] = json.loads(value.pop("scheduler_json"))
        return value

    def public_state(self, state, item):
        keys = ("id", "version", "due", "qualifying_count", "content_revision")
        result = {k: state.get(k) for k in keys}
        result["type"] = item["type"]
        if item["type"] == "exercise":
            result["status"] = state.get("status", "none")
        return result

    def receipt(self, connection, mutation_id, request_fingerprint):
        try:
            if str(uuid.UUID(mutation_id)) != mutation_id:
                raise ValueError()
        except (ValueError, TypeError, AttributeError):
            raise ApiError("Identifiant de sauvegarde invalide.")
        previous = connection.execute("SELECT * FROM mutation_receipts WHERE mutation_id=?", (mutation_id,)).fetchone()
        if previous:
            if previous["fingerprint"] != request_fingerprint:
                raise ApiError("Cet identifiant a déjà servi à une autre modification.", "mutation_conflict", 409)
            return json.loads(previous["response_json"])

    def commit_receipt(self, connection, mutation_id, request_fingerprint, response, now):
        self.fault("before_receipt")
        connection.execute("INSERT INTO mutation_receipts VALUES (?,?,?,?)", (
            mutation_id, request_fingerprint, canonical(response), scheduling.iso(now)))
        self.fault("before_commit")

    def check_version(self, state, expected):
        if type(expected) is not int or expected < 0:
            raise ApiError("Version invalide.")
        if state["version"] != expected:
            raise ApiError("Cette question a changé dans un autre onglet. Actualisez-la.", "stale_version", 409)

    def mark(self, item_id, payload):
        request_hash = fingerprint({"operation": "mark", "id": item_id, "payload": payload})
        with self.transaction() as connection:
            replay = self.receipt(connection, payload["mutation_id"], request_hash)
            if replay:
                return replay
            item = self.item(connection, item_id)
            if item["type"] != "exercise":
                raise ApiError("Cette question n'est pas un exercice.")
            status = payload["status"]
            if status not in ("none", "green", "orange", "red"):
                raise ApiError("Évaluation invalide.")
            old = self.state(connection, item)
            self.check_version(old, payload["expected_version"])
            now = self.now()
            if old["status"] == status:
                response = {"ok": True, **self.public_state(old, item), "no_op": True}
                self.commit_receipt(connection, payload["mutation_id"], request_hash, response, now)
                return response
            policy = self.policy(connection)
            result = scheduling.exercise_schedule(item["complexity"], old, status, now, policy, manual=True)
            new_version = old["version"] + 1
            connection.execute("""INSERT INTO exercise_state VALUES (?,?,?,?,?,?,?,?)
                ON CONFLICT(item_id) DO UPDATE SET status=excluded.status,due=excluded.due,
                qualifying_count=excluded.qualifying_count,last_success=excluded.last_success,
                policy_version=excluded.policy_version,changed_at=excluded.changed_at,version=excluded.version""", (
                item_id, status, result["due"], 0, None, policy["exercise_version"], scheduling.iso(now), new_version))
            event = {"origin": "manual_mark", "old_status": old["status"], "status": status,
                     "old_due": old["due"], "due": result["due"], "old_count": old["qualifying_count"],
                     "qualifying_count": 0, "qualification_reason": result["qualification_reason"],
                     "content_revision": item["revision"], "config": result["config"], "version": new_version}
            connection.execute("INSERT INTO mark_events(item_id,mutation_id,happened_at,data_json) VALUES (?,?,?,?)", (
                item_id, payload["mutation_id"], scheduling.iso(now), canonical(event)))
            self.fault("after_history")
            response = {"ok": True, "id": item_id, "type": "exercise", "status": status,
                        "due": result["due"], "qualifying_count": 0, "version": new_version,
                        "content_revision": item["revision"]}
            self.commit_receipt(connection, payload["mutation_id"], request_hash, response, now)
            return response

    def new_count_today(self, connection, now, policy):
        day = scheduling.local_day(now, policy["timezone"])
        rows = connection.execute("SELECT introduced_at FROM card_state")
        return sum(scheduling.local_day(datetime.fromisoformat(row[0]), policy["timezone"]) == day for row in rows)

    def review(self, payload, *, fuzzing=True, connection=None):
        request_hash = fingerprint({"operation": "review", "payload": payload})
        # Adaptive session completion can join this exact review transaction.
        with (self.transaction() if connection is None else nullcontext(connection)) as connection:
            replay = self.receipt(connection, payload["mutation_id"], request_hash)
            if replay:
                return replay
            item = self.item(connection, payload["item_id"])
            old = self.state(connection, item)
            self.check_version(old, payload["expected_version"])
            if payload["content_revision"] != item["revision"]:
                raise ApiError("Le contenu a changé. Relisez la question.", "stale_revision", 409)
            now, policy = self.now(), self.policy(connection)
            rating = payload["rating"]
            if item["type"] == "card":
                if type(rating) is not int or rating not in (1, 2, 3, 4):
                    raise ApiError("Évaluation de carte invalide.")
                if not old["version"] and self.new_count_today(connection, now, policy) >= policy["new_limit"]:
                    raise ApiError("La limite quotidienne de nouvelles cartes est atteinte.", "daily_new_limit", 429)
                result = scheduling.review_card(item["id"], item["complexity"], old, rating, now,
                                                policy, fuzzing=fuzzing, fresh_revision=item["needs_refresh"])
            else:
                if rating not in ("green", "orange", "red"):
                    raise ApiError("Évaluation d'exercice invalide.")
                if old["status"] == "none":
                    raise ApiError("Évaluez d'abord cette question dans le TD.", "exercise_not_marked", 409)
                result = scheduling.exercise_schedule(item["complexity"], old, rating, now,
                                                       policy, fresh_revision=item["needs_refresh"])
            event = {"origin": "explicit_review", "rating": rating, "note": payload.get("note", ""),
                     "content_revision": item["revision"], "old_due": old["due"], "due": result["due"],
                     "old_count": old["qualifying_count"], "qualifying_count": result["qualifying_count"],
                     "last_success": result["last_success"], "qualified": result["qualified"],
                     "qualification_reason": result["qualification_reason"], "config": result["config"],
                     "fresh_revision": item["needs_refresh"]}
            if item["type"] == "card":
                event["fsrs_log"] = result["fsrs_log"]
            connection.execute("INSERT INTO review_attempts(item_id,item_type,mutation_id,happened_at,rating,data_json) VALUES (?,?,?,?,?,?)", (
                item["id"], item["type"], payload["mutation_id"], scheduling.iso(now), str(rating), canonical(event)))
            self.fault("after_history")
            new_version = old["version"] + 1
            if item["type"] == "card":
                connection.execute("""INSERT INTO card_state VALUES (?,?,?,?,?,?,?,?,?)
                    ON CONFLICT(item_id) DO UPDATE SET fsrs_card_json=excluded.fsrs_card_json,scheduler_json=excluded.scheduler_json,
                    due=excluded.due,qualifying_count=excluded.qualifying_count,last_success=excluded.last_success,
                    changed_at=excluded.changed_at,version=excluded.version""", (
                    item["id"], canonical(result["fsrs_card"]), canonical(result["config"]), result["due"],
                    old.get("introduced_at", scheduling.iso(now)), result["qualifying_count"], result["last_success"],
                    scheduling.iso(now), new_version))
            else:
                connection.execute("""UPDATE exercise_state SET status=?,due=?,qualifying_count=?,last_success=?,
                    policy_version=?,changed_at=?,version=? WHERE item_id=?""", (
                    rating, result["due"], result["qualifying_count"], result["last_success"], policy["exercise_version"],
                    scheduling.iso(now), new_version, item["id"]))
            connection.execute("UPDATE catalog_items SET needs_refresh=0 WHERE id=?", (item["id"],))
            response = {"ok": True, "id": item["id"], "type": item["type"], "due": result["due"],
                        "version": new_version, "qualifying_count": result["qualifying_count"],
                        "content_revision": item["revision"], "qualification_reason": result["qualification_reason"]}
            if item["type"] == "exercise":
                response["status"] = rating
            self.commit_receipt(connection, payload["mutation_id"], request_hash, response, now)
            return response

    def export(self):
        tables = ("catalog_items", "exercise_state", "card_state", "mark_events", "review_attempts",
                  "mutation_receipts", "settings", "settings_events", "content_events",
                  "practice_catalog", "practice_state", "practice_attempts", "study_sessions",
                  "study_events", "content_feedback", "adaptive_meta", "remediation_targets")
        with self.connection() as connection:
            connection.execute("BEGIN")
            available = {r[0] for r in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            actual_schema = connection.execute("PRAGMA user_version").fetchone()[0]
            result = {name: [dict(row) for row in connection.execute(f"SELECT * FROM {name} ORDER BY 1")]
                      for name in tables if name in available}
            connection.rollback()
        return {"schema_version": actual_schema, "tables": result}

    def integrity(self):
        with self.connection() as connection:
            return {"integrity_check": connection.execute("PRAGMA integrity_check").fetchone()[0],
                    "foreign_key_errors": [tuple(x) for x in connection.execute("PRAGMA foreign_key_check")],
                    "schema_version": connection.execute("PRAGMA user_version").fetchone()[0]}


def restore_to_new(source, destination):
    source, destination = Path(source).resolve(), Path(destination).resolve()
    if destination.exists():
        raise ValueError("Restore only accepts a new destination; no database is overwritten")
    if not source.is_file():
        raise ValueError("Backup file not found")
    src = sqlite3.connect(f"file:{source}?mode=ro", uri=True)
    try:
        if src.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("Invalid backup")
        if src.execute("PRAGMA user_version").fetchone()[0] not in (1, SCHEMA_VERSION):
            raise ValueError("Unsupported backup schema")
        destination.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        destination.touch(mode=0o600, exist_ok=False)
        dst = sqlite3.connect(destination)
        try:
            src.backup(dst)
            if dst.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                raise ValueError("Restored database integrity check failed")
        finally:
            dst.close()
    except BaseException:
        destination.unlink(missing_ok=True)
        raise
    finally:
        src.close()
    return destination
