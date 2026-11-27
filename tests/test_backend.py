"""Persistence, transactions, API boundaries, upgrades and actual HTTP tests.

All fixtures and SQLite files live in TemporaryDirectory. No student DB is read.
The tiny HTML strings below are transport fixtures, not rendered math claims.
"""
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import shutil
import sqlite3
import tempfile
import threading
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, urlopen
import uuid

from werkzeug.serving import make_server

from server.app import create_app
from server.db import Database, fingerprint, load_content, restore_to_new
from server.scheduling import DEFAULT_POLICY

ROOT = Path(__file__).resolve().parents[1]


def fixture_content(path, *, cards=20):
    folder = path / "content/learning"
    folder.mkdir(parents=True)
    common = {"revision": "1", "status": "active", "complexity": 5,
              "complexity_rationale": "Relier la caractérisation et la condition orthogonale.",
              "prerequisites": ["knowledge:projection"], "knowledge_ids": ["knowledge:projection"],
              "competencies": ["competency:project"], "chapter": 4,
              "semantic_hash": "a"*64}
    card_list = [{**deepcopy(common), "id": f"recall:test{i:02}", "category": "recall" if i % 2 else "understanding", "order": i}
                 for i in range(cards)]
    questions = [{**deepcopy(common), "id": f"td{i}:e12:q4:c", "td": f"td{i}", "exercise": "exo-12", "label": "Exercice 12, (4)(c)", "order": 100 + i}
                 for i in range(1, 6)]
    catalog = {"content_version": "2.0.0", "knowledge": [{"id": "knowledge:projection", "label": "Projection",
               "source_refs": [{"page": "cours", "anchor": "cours-t54"}]}],
               "competencies": [{"id": "competency:project", "label": "Déterminer une projection"}],
               "edges": [{"from": "knowledge:projection", "to": "competency:project", "type": "requires", "rationale": "La caractérisation est nécessaire."}],
               "callout_map": []}
    (folder / "catalog.json").write_text(json.dumps(catalog))
    (folder / "cards.json").write_text(json.dumps({"cards": card_list}))
    (folder / "questions.json").write_text(json.dumps({"questions": questions}))
    (path / "assets/learning").mkdir(parents=True)
    fragments = {x["id"]: {"front_html": "<p>QUESTION FIXTURE</p>", "back_html": "<p>ANSWER FIXTURE</p>",
                              "source_links": [{"href": "cours.html#cours-t54", "label": "Cours"}]}
                 for x in card_list + questions}
    (path / "assets/learning/fragments.json").write_text(json.dumps(fragments))
    for filename in ["index.html", "cours.html", "flashcards.html", "revision.html", *[f"td{i}.html" for i in range(1,6)]]:
        (path / filename).write_text("<!doctype html><html lang='fr'><title>BACO fixture</title><p>Test</p></html>")
    (path / "assets/study.css").write_text("body{color:black}")
    shutil.copytree(ROOT / "migrations", path / "migrations")
    return catalog, card_list, questions


class BackendTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="baco-v2-tests-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "project"
        self.root.mkdir()
        self.catalog, self.cards, self.questions = fixture_content(self.root)
        self.data = Path(self.temp.name) / "data"
        self.time = datetime(2026, 11, 27, 12, tzinfo=timezone.utc)
        self.app = self.build_app()
        self.client = self.app.test_client()
        self.db = self.app.config["BACO_DB"]
        self.refresh_headers()

    def build_app(self, **kwargs):
        return create_app(self.root, self.data, clock=lambda: self.time, testing=True, fuzzing=False, **kwargs)

    def refresh_headers(self):
        token = self.client.get("/api/v1/bootstrap").get_json()["mutation_token"]
        self.headers = {"X-BACO-Token": token, "Origin": "http://localhost"}

    def mark(self, status, version=0, item="td4:e12:q4:c", mutation=None):
        return self.client.put(f"/api/v1/exercises/{item}/mark", json={"status": status, "expected_version": version,
            "mutation_id": mutation or str(uuid.uuid4())}, headers=self.headers)

    def review(self, item="recall:test01", rating=4, version=0, revision="1", mutation=None, note=None):
        data = {"item_id": item, "rating": rating, "expected_version": version, "content_revision": revision,
                "mutation_id": mutation or str(uuid.uuid4())}
        if note is not None:
            data["note"] = note
        return self.client.post("/api/v1/reviews", json=data, headers=self.headers)

    def rows(self, table):
        with self.db.connection() as connection:
            return [dict(row) for row in connection.execute(f"SELECT * FROM {table}")]

    def rewrite(self, name, value):
        (self.root / "content/learning" / name).write_text(json.dumps(value))

    def test_mark_cycle_all_tds_creates_no_review_attempts(self):
        for td in range(1,6):
            for version, status in enumerate(("green", "orange", "red", "none")):
                response = self.mark(status, version, item=f"td{td}:e12:q4:c")
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.get_json()["status"], status)
        self.assertEqual(len(self.rows("mark_events")), 20)
        self.assertEqual(self.rows("review_attempts"), [])
        self.assertEqual(self.rows("card_state"), [])
        self.assertEqual(self.client.get("/api/v1/queue?kind=exercise").get_json()["items"], [])

    def test_same_mark_is_noop_with_idempotent_receipt(self):
        self.mark("green")
        result = self.mark("green", 1).get_json()
        self.assertTrue(result["no_op"])
        self.assertEqual(result["version"], 1)
        self.assertEqual(len(self.rows("mark_events")), 1)

    def test_restart_and_new_client_rehydrate_state(self):
        self.mark("red")
        self.review()
        state_before = self.db.export()
        app = self.build_app()
        new_client = app.test_client()
        response = new_client.get("/api/v1/td/td4/marks").get_json()
        self.assertEqual(response["marks"]["td4:e12:q4:c"]["status"], "red")
        self.assertEqual(app.config["BACO_DB"].export(), state_before)
        self.assertEqual(new_client.get("/api/v1/bootstrap").headers.get("Set-Cookie"), None)

    def test_idempotent_mark_and_review_exactly_once(self):
        mid = str(uuid.uuid4())
        a = self.mark("green", mutation=mid)
        b = self.mark("green", mutation=mid)
        self.assertEqual(a.get_json(), b.get_json())
        self.assertEqual(len(self.rows("mark_events")), 1)
        mid = str(uuid.uuid4())
        a = self.review(mutation=mid)
        b = self.review(mutation=mid)
        self.assertEqual(a.get_json(), b.get_json())
        self.assertEqual(len(self.rows("review_attempts")), 1)
        self.assertEqual(len(self.rows("mutation_receipts")), 2)

    def test_conflicting_uuid_and_stale_two_tabs_rejected(self):
        mid = str(uuid.uuid4())
        self.mark("green", mutation=mid)
        self.assertEqual(self.mark("red", 1, mutation=mid).status_code, 409)
        self.assertEqual(self.mark("orange", 0).status_code, 409)
        self.assertEqual(len(self.rows("mark_events")), 1)
        self.review()
        self.assertEqual(self.review(rating=1).status_code, 409)
        self.assertEqual(len(self.rows("review_attempts")), 1)

    def test_atomic_failure_before_commit_rolls_back_all_three_tables(self):
        before = self.db.export()
        def fail(point):
            if point == "before_commit":
                raise sqlite3.OperationalError("simulated storage fault")
        self.db.fault_hook = fail
        response = self.review()
        self.assertEqual(response.status_code, 503)
        self.assertEqual(self.db.export(), before)
        self.db.fault_hook = None
        self.assertEqual(self.review().status_code, 200)

    def test_atomic_failure_after_history_rolls_back(self):
        before = self.db.export()
        self.db.fault_hook = lambda point: (_ for _ in ()).throw(RuntimeError("simulated crash")) if point == "after_history" else None
        with self.assertRaises(RuntimeError):
            self.mark("red")
        self.assertEqual(self.db.export(), before)
        self.db.fault_hook = None

    def test_reveal_and_all_gets_never_create_attempts(self):
        before = self.db.export()
        for path in ("/api/v1/bootstrap", "/api/v1/queue?kind=card", "/api/v1/items/recall:test01?side=front",
                     "/api/v1/items/recall:test01?side=back", "/api/v1/items/recall:test01/history",
                     "/api/v1/td/td4/marks", "/api/v1/items/td4:e12:q4:c/suggestions"):
            self.assertEqual(self.client.get(path).status_code, 200)
        self.assertEqual(self.db.export(), before)

    def test_front_and_queue_do_not_expose_back_or_source(self):
        response = self.client.get("/api/v1/items/recall:test01?side=front").get_json()
        self.assertNotIn("ANSWER", json.dumps(response))
        self.assertNotIn("source_links", response)
        self.assertNotIn("grading_criteria", response)
        self.assertNotIn("complexity_rationale", response)
        queue = self.client.get("/api/v1/queue?kind=card").get_json()
        self.assertNotIn("ANSWER", json.dumps(queue))
        self.assertNotIn("knowledge_ids", json.dumps(queue))
        back = self.client.get("/api/v1/items/recall:test01?side=back").get_json()
        self.assertIn("ANSWER", back["html"])
        self.assertTrue(back["source_links"])

    def test_invalid_item_rating_revision_fields_and_note(self):
        self.assertEqual(self.review(item="unknown").status_code, 404)
        for rating in (0, 5, True, "green", [], None):
            self.assertEqual(self.review(rating=rating).status_code, 400)
        self.assertEqual(self.review(revision="outdated").status_code, 409)
        self.assertEqual(self.review(version=True).status_code, 400)
        self.assertEqual(self.review(mutation="not-a-uuid").status_code, 400)
        self.assertEqual(self.review(note="x"*2001).status_code, 400)
        self.assertEqual(self.mark("blue").status_code, 400)
        self.assertEqual(self.client.post("/api/v1/reviews", json={"surprise": 1}, headers=self.headers).status_code, 400)
        self.assertEqual(self.review("td4:e12:q4:c", "green").status_code, 409)
        self.assertEqual(self.rows("review_attempts"), [])

    def test_card_state_due_matches_actual_serialized_card(self):
        response = self.review().get_json()
        state = self.rows("card_state")[0]
        serialized = json.loads(state["fsrs_card_json"])
        self.assertEqual(serialized["due"], state["due"])
        self.assertEqual(response["due"], state["due"])
        log = json.loads(self.rows("review_attempts")[0]["data_json"])["fsrs_log"]
        self.assertEqual(log["review_datetime"], self.time.isoformat())
        self.assertEqual(log["rating"], 4)

    def test_shared_daily_new_limit_due_priority_and_local_reset(self):
        policy = deepcopy(DEFAULT_POLICY)
        policy["new_limit"] = 2
        self.db.set_policy(policy)
        self.assertEqual(self.review("recall:test00").status_code, 200)
        self.assertEqual(self.review("recall:test01").status_code, 200)
        self.assertEqual(self.review("recall:test02").status_code, 429)
        response = self.client.get("/api/v1/queue?kind=card").get_json()
        self.assertEqual(response["counts"]["new"], 0)
        self.time += timedelta(days=1)
        response = self.client.get("/api/v1/queue?kind=card").get_json()
        self.assertEqual(response["counts"]["due"], 2)
        self.assertEqual(response["counts"]["new"], 2)
        self.assertFalse(response["items"][0]["is_new"])
        self.assertFalse(response["items"][1]["is_new"])
        self.assertTrue(response["items"][2]["is_new"])
        self.assertEqual(self.review("recall:test02").status_code, 200)

    def test_daily_reset_uses_paris_not_utc(self):
        policy = deepcopy(DEFAULT_POLICY); policy["new_limit"] = 1; self.db.set_policy(policy)
        self.time = datetime(2026, 11, 27, 22, 59, tzinfo=timezone.utc)
        self.review()
        self.time += timedelta(minutes=2)
        self.assertEqual(self.client.get("/api/v1/queue?kind=card").get_json()["counts"]["new"], 1)

    def test_exercise_review_updates_td_dot_atomically(self):
        self.mark("red")
        response = self.review("td4:e12:q4:c", "green", 1).get_json()
        self.assertEqual(response["status"], "green")
        self.assertEqual(response["due"], "2026-11-28")
        self.assertEqual(response["qualifying_count"], 1)
        mark = self.client.get("/api/v1/td/td4/marks").get_json()["marks"]["td4:e12:q4:c"]
        self.assertEqual(mark["status"], "green")
        self.assertEqual(len(self.rows("review_attempts")), 1)
        self.assertEqual(len(self.rows("mark_events")), 1)

    def test_exercise_practice_only_marked_and_none_preserves_history(self):
        self.mark("green")
        self.assertFalse(self.client.get("/api/v1/queue?kind=exercise").get_json()["items"])
        practice = self.client.get("/api/v1/queue?kind=exercise&mode=practice").get_json()
        self.assertEqual([x["id"] for x in practice["items"]], ["td4:e12:q4:c"])
        self.review("td4:e12:q4:c", "green", 1)
        self.mark("none", 2)
        self.assertFalse(self.client.get("/api/v1/queue?kind=exercise&mode=practice").get_json()["items"])
        self.assertEqual(len(self.rows("review_attempts")), 1)
        self.assertEqual(len(self.rows("mark_events")), 2)

    def test_suggestions_are_readonly_after_two_failures(self):
        self.mark("green")
        self.review("td4:e12:q4:c", "orange", 1)
        self.review("td4:e12:q4:c", "red", 2)
        before = self.db.export()
        result = self.client.get("/api/v1/items/td4:e12:q4:c?side=back").get_json()
        self.assertTrue(result["suggestions"])
        self.assertEqual(self.db.export(), before)
        self.assertEqual(self.rows("card_state"), [])

    def test_notes_are_json_text_not_html_and_history_append_only(self):
        note = '<script>alert("x")</script><img src=x onerror=alert(1)>'
        self.review(note=note)
        response = self.client.get("/api/v1/items/recall:test01/history")
        self.assertEqual(response.mimetype, "application/json")
        self.assertEqual(response.get_json()["attempts"][0]["note"], note)
        with self.db.connection() as connection, self.assertRaises(sqlite3.IntegrityError):
            connection.execute("DELETE FROM review_attempts")

    def test_host_origin_token_and_http_methods(self):
        body = {"status": "red", "expected_version": 0, "mutation_id": str(uuid.uuid4())}
        target = "/api/v1/exercises/td4:e12:q4:c/mark"
        self.assertEqual(self.client.get("/api/v1/bootstrap", headers={"Host": "evil.invalid"}).status_code, 403)
        for headers in ({}, {"Origin": "http://localhost"}, {**self.headers, "Origin": "https://evil.invalid"},
                        {**self.headers, "Origin": "null"}, {**self.headers, "X-BACO-Token": "wrong"}):
            self.assertEqual(self.client.put(target, json=body, headers=headers).status_code, 403)
        self.assertIn(self.client.get(target).status_code, (404, 405))
        self.assertEqual(self.client.put(target, data="{}", headers=self.headers).status_code, 415)
        self.assertEqual(self.rows("mark_events"), [])
        self.assertNotIn("Access-Control-Allow-Origin", self.client.get("/api/v1/bootstrap").headers)

    def test_request_size_invalid_json_and_unknown_filter(self):
        response = self.client.post("/api/v1/reviews", data="x"*20000, content_type="application/json", headers=self.headers)
        self.assertEqual(response.status_code, 413)
        response = self.client.post("/api/v1/reviews", data="{broken", content_type="application/json", headers=self.headers)
        self.assertEqual(response.status_code, 400)
        for query in ("kind=other", "limit=0", "limit=9999", "td=td99", "sql=DROP", "mode=wrong"):
            self.assertEqual(self.client.get("/api/v1/queue?"+query).status_code, 400)

    def test_static_allowlist_traversal_source_db_and_symlinks(self):
        for page in ("index.html", "cours.html", "td1.html", "td5.html", "flashcards.html", "revision.html", "assets/study.css"):
            with self.client.get("/" + page) as response:
                self.assertEqual(response.status_code, 200)
        for path in ("content/learning/cards.json", "server/app.py", "assets/learning/fragments.json", "../study.sqlite3",
                     "%2e%2e/study.sqlite3", "assets/../content/learning/cards.json", ".venv/bin/python", "study.sqlite3", "quality/test.json"):
            self.assertEqual(self.client.get("/" + path).status_code, 404)
        secret = Path(self.temp.name)/"secret.css"; secret.write_text("SECRET")
        (self.root/"assets/leak.css").symlink_to(secret)
        self.assertEqual(self.client.get("/assets/leak.css").status_code, 404)

    def test_backup_restore_matches_every_table_and_refuses_overwrite(self):
        self.mark("orange"); self.review()
        before = self.db.export()
        backup = self.db.backup()
        destination = Path(self.temp.name)/"restored/study.sqlite3"
        restore_to_new(backup, destination)
        restored = Database(destination.parent, self.root)
        self.assertEqual(restored.export(), before)
        self.assertEqual(restored.integrity()["integrity_check"], "ok")
        with self.assertRaises(ValueError):
            restore_to_new(backup, destination)
        self.assertEqual(self.db.path.stat().st_mode & 0o777, 0o600)
        self.assertEqual(self.data.stat().st_mode & 0o777, 0o700)

    def test_unchanged_rebuild_and_title_reorder_preserve_all_learning_state(self):
        self.mark("orange"); self.review()
        before = self.db.export()["tables"]
        cards = deepcopy(self.cards)
        for item in cards:
            item["label"] = "Titre corrigé"
            item["order"] = 99-item["order"]
        self.rewrite("cards.json", {"cards": list(reversed(cards))})
        new_app = self.build_app()
        after = new_app.config["BACO_DB"].export()["tables"]
        for name in ("card_state", "exercise_state", "review_attempts", "mark_events", "mutation_receipts"):
            self.assertEqual(after[name], before[name])

    def test_complexity_metadata_only_and_policy_update_preserve_until_next_rating(self):
        self.review()
        state = self.rows("card_state")
        attempts = self.rows("review_attempts")
        for card in self.cards:
            if card["id"] == "recall:test01":
                card.update(complexity=1, complexity_rationale="Rappeler un fait élémentaire.")
        self.rewrite("cards.json", {"cards": self.cards})
        self.app = self.build_app(); self.client = self.app.test_client(); self.db = self.app.config["BACO_DB"]; self.refresh_headers()
        self.assertEqual(self.rows("card_state"), state)
        self.assertEqual(self.rows("review_attempts"), attempts)
        policy = deepcopy(DEFAULT_POLICY); policy["version"] = "complexity-2"; policy["base_days"]["1"] = 2
        policy["card_version"] = "fsrs-6.3.3-complexity-2"
        self.db.set_policy(policy)
        self.assertEqual(self.rows("card_state"), state)
        self.time += timedelta(days=1)
        self.assertEqual(self.review(version=1).status_code, 200)
        new_attempt = json.loads(self.rows("review_attempts")[-1]["data_json"])
        self.assertEqual(new_attempt["config"]["complexity"], 1)
        self.assertEqual(new_attempt["config"]["policy_version"], "fsrs-6.3.3-complexity-2")

    def test_semantic_revision_preserves_logs_and_card_due_but_requires_fresh_review(self):
        self.review()
        before = self.rows("card_state")
        for card in self.cards:
            if card["id"] == "recall:test01":
                card.update(revision="2", semantic_hash="b"*64)
        self.rewrite("cards.json", {"cards": self.cards})
        new_app = self.build_app()
        self.assertEqual(new_app.config["BACO_DB"].export()["tables"]["card_state"], before)
        result = new_app.test_client().get("/api/v1/queue?kind=card").get_json()
        self.assertEqual(result["items"][0]["id"], "recall:test01")
        self.assertEqual(result["items"][0]["content_revision"], "2")
        self.assertEqual(len(self.rows("review_attempts")), 1)

    def test_undocumented_semantic_or_incompatible_id_change_fails_before_writes(self):
        self.review()
        before = self.db.export()
        self.cards[1]["semantic_hash"] = "c"*64
        self.rewrite("cards.json", {"cards": self.cards})
        with self.assertRaisesRegex(ValueError, "Undocumented semantic"):
            self.build_app()
        self.assertEqual(self.db.export(), before)

    def test_retirement_keeps_history_and_cannot_reuse_id(self):
        self.review()
        self.cards[1]["status"] = "retired"
        self.rewrite("cards.json", {"cards": self.cards})
        app = self.build_app()
        queue = app.test_client().get("/api/v1/queue?kind=card&mode=practice").get_json()
        self.assertNotIn("recall:test01", [x["id"] for x in queue["items"]])
        self.assertEqual(len(self.rows("review_attempts")), 1)
        self.cards[1]["status"] = "active"
        self.rewrite("cards.json", {"cards": self.cards})
        with self.assertRaisesRegex(ValueError, "retired identity"):
            self.build_app()

    def test_old_running_process_cannot_serve_or_grade_changed_catalog(self):
        self.catalog["content_version"] = "2.0.1"
        self.rewrite("catalog.json", self.catalog)
        newer = self.build_app()
        self.assertEqual(newer.test_client().get("/api/v1/bootstrap").status_code, 200)
        response = self.review()
        self.assertEqual(response.status_code, 409)
        self.assertEqual(response.get_json()["error"]["code"], "content_updated")
        self.assertEqual(self.rows("review_attempts"), [])

    def test_interrupted_content_update_rolls_back_and_keeps_backup(self):
        self.review()
        before = self.db.export()
        self.catalog["content_version"] = "2.0.1"
        self.rewrite("catalog.json", self.catalog)
        def crash(point):
            if point == "during_content_reconciliation":
                raise RuntimeError("simulated interrupted update")
        with self.assertRaises(RuntimeError):
            self.build_app(fault_hook=crash)
        self.assertEqual(self.db.export(), before)
        self.assertTrue(list((self.data/"backups").glob("*.sqlite3")))

    def test_interrupted_initial_migration_has_no_partial_schema(self):
        separate = Path(self.temp.name)/"interrupted"
        def crash(point):
            if point == "during_migration":
                raise RuntimeError("simulated power loss")
        with self.assertRaises(RuntimeError):
            create_app(self.root, separate, testing=True, fault_hook=crash)
        conn = sqlite3.connect(separate/"study.sqlite3")
        self.assertEqual(conn.execute("PRAGMA user_version").fetchone()[0], 0)
        self.assertEqual(conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall(), [])
        conn.close()
        repaired = create_app(self.root, separate, testing=True)
        self.assertEqual(repaired.config["BACO_DB"].integrity()["integrity_check"], "ok")

    def test_invalid_content_metadata_and_graph_fail_before_import(self):
        before = self.db.export()
        for bad in ({"complexity": 6}, {"complexity": True}, {"complexity_rationale": ""}, {"prerequisites": ["unknown"]}):
            cards = deepcopy(self.cards); cards[0].update(bad)
            self.rewrite("cards.json", {"cards": cards})
            with self.assertRaises(ValueError):
                self.build_app()
        self.rewrite("cards.json", {"cards": self.cards})
        self.catalog["edges"].append({"from":"competency:project","to":"knowledge:projection","type":"requires","rationale":"cycle"})
        self.rewrite("catalog.json", self.catalog)
        with self.assertRaisesRegex(ValueError, "cycle"):
            self.build_app()
        self.assertEqual(self.db.export(), before)

    def test_missing_or_unsafe_fragments_fail_before_database_creation(self):
        fragments_path = self.root/"assets/learning/fragments.json"
        original = fragments_path.read_text()
        separate = Path(self.temp.name)/"must-not-exist"
        fragments_path.unlink()
        with self.assertRaisesRegex(ValueError, "fragments MathReact"):
            create_app(self.root, separate)
        self.assertFalse(separate.exists())
        fragments = json.loads(original)
        fragments["recall:test01"]["back_html"] = ""
        fragments_path.write_text(json.dumps(fragments))
        with self.assertRaisesRegex(ValueError, "incomplet"):
            create_app(self.root, separate)
        self.assertFalse(separate.exists())
        fragments["recall:test01"]["back_html"] = '<script>alert("bad")</script>'
        fragments_path.write_text(json.dumps(fragments))
        with self.assertRaisesRegex(ValueError, "non autorisé"):
            create_app(self.root, separate)
        self.assertFalse(separate.exists())

    def test_actual_loopback_http_mutation_and_server_restart(self):
        server = make_server("127.0.0.1", 0, self.app)
        thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
        address = f"http://127.0.0.1:{server.server_port}"
        try:
            with urlopen(address+"/api/v1/bootstrap") as response:
                token = json.load(response)["mutation_token"]
            body = json.dumps({"status":"red","expected_version":0,"mutation_id":str(uuid.uuid4())}).encode()
            request = Request(address+"/api/v1/exercises/td4:e12:q4:c/mark", data=body, method="PUT",
                              headers={"Content-Type":"application/json","Origin":address,"X-BACO-Token":token})
            with urlopen(request) as response:
                self.assertEqual(json.load(response)["status"], "red")
        finally:
            server.shutdown(); thread.join(); server.server_close()
        restarted = make_server("127.0.0.1", 0, self.build_app())
        thread = threading.Thread(target=restarted.serve_forever, daemon=True); thread.start()
        try:
            with urlopen(f"http://127.0.0.1:{restarted.server_port}/api/v1/td/td4/marks") as response:
                self.assertEqual(json.load(response)["marks"]["td4:e12:q4:c"]["status"], "red")
        finally:
            restarted.shutdown(); thread.join(); restarted.server_close()


if __name__ == "__main__":
    unittest.main()
