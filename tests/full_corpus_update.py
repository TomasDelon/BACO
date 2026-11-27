#!/usr/bin/env python3
"""A14 integration on the reviewed 409-item BACO release, never personal data.

Run with: .venv/bin/python tests/full_corpus_update.py

This is a persistence/content-replacement test using the production Database,
content loader, queue selector and actual FSRS implementation. It deliberately
does not substitute HTML fixtures for MathReact or claim a rendering test.
Every mutable source copy and every SQLite file lives in TemporaryDirectory.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import traceback
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from server.db import Database, load_content, restore_to_new
from server.queues import select_queue
from server.scheduling import local_day, validate_policy

FROZEN = {
    "content/learning/cards.json": "95da2f6a8109c7da7e8e287c3530ce588be33a5ef67b044783075bacb212cf70",
    "content/learning/questions.json": "94c92b9333a59592979120b4973f1c020e6b7be4da30602f3db24adbb2fa5c65",
}
PROGRESS = ("card_state", "exercise_state", "review_attempts", "mark_events", "mutation_receipts")
CARD_TARGET = "recall:cours-t54"
EXERCISE_TARGET = "td4:e12:q4:c"
CARD_IDS = [CARD_TARGET, "understanding:projection-sign", "recall:cours-d1"]
EXERCISE_IDS = ["td1:e1:q1", "td2:e1:q1", "td3:e1:q1", EXERCISE_TARGET, "td5:e1:q1"]


def digest(value):
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(encoded.encode()).hexdigest()


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_tree(project):
    return {str(p.relative_to(project)): file_digest(p)
            for directory in ("content", "migrations")
            for p in sorted((project / directory).rglob("*")) if p.is_file()}


def table_summary(export):
    return {name: {"rows": len(rows), "sha256": digest(rows)}
            for name, rows in export["tables"].items()}


def state_rows(export):
    return {row["item_id"]: row for name in ("card_state", "exercise_state")
            for row in export["tables"][name]}


def assert_progress_equal(before, after):
    for name in PROGRESS:
        assert before["tables"][name] == after["tables"][name], f"Unexpected change to {name}"


def queue_counts(db, content):
    with db.connection() as connection:
        introduced = db.new_count_today(connection, db.now(), db.policy(connection))
    return {"introduced_today": introduced,
            "card": select_queue(db, content, kind="card")["counts"],
            "exercise": select_queue(db, content, kind="exercise")["counts"]}


def copy_project(source, destination):
    destination.mkdir()
    for name in ("content", "migrations"):
        shutil.copytree(source / name, destination / name)
    assert source_tree(source) == source_tree(destination)


def strict_validate(project):
    spec = importlib.util.spec_from_file_location("baco_full_corpus_validator", ROOT / "scripts/validate_learning.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.validate(project)


def run(project):
    for name, expected in FROZEN.items():
        assert file_digest(project / name) == expected, f"Not the frozen reviewed release: {name}"
    original_tree = source_tree(project)
    report = {"schema_version": 1, "gate": "A14", "status": "running",
              "test": "actual frozen full-corpus replacement and policy upgrade",
              "script_sha256": file_digest(Path(__file__).resolve()),
              "source_sha256": original_tree,
              "scope": "Production persistence/content services, real FSRS and a separate fresh Python process. Not a second MathReact rebuild or HTTP/browser test.",
              "stages": []}
    now = [datetime(2026, 11, 27, 12, tzinfo=timezone.utc)]
    sequence = [0]

    def mutation_id():
        sequence[0] += 1
        return str(uuid.uuid5(uuid.NAMESPACE_URL, f"baco-v2:a14:full-corpus:{sequence[0]}"))

    try:
        with tempfile.TemporaryDirectory(prefix="baco-full-corpus-update-") as temporary:
            folder = Path(temporary).resolve()
            assert not folder.is_relative_to(project)
            first_project, replacement = folder / "release-before", folder / "release-replacement"
            data = folder / "personal-test-data"
            copy_project(project, first_project)
            validation = strict_validate(first_project)
            content = load_content(first_project)
            assert len(content["items"]) == 409
            assert sum(i["type"] == "card" for i in content["items"].values()) == 283
            assert sum(i["type"] == "exercise" for i in content["items"].values()) == 126
            db = Database(data, first_project, clock=lambda: now[0])
            db.initialize(content)
            assert not db.path.is_relative_to(first_project)
            report["corpus"] = {"items": 409, "cards": 283, "exercise_units": 126,
                                "exercises": validation["exercises"], "callouts": validation["callouts"],
                                "content_fingerprint": content["fingerprint"]}
            seed_payloads = []

            def review(uid, rating):
                with db.connection() as connection:
                    item = db.item(connection, uid)
                    state = db.state(connection, item)
                payload = {"item_id": uid, "rating": rating, "expected_version": state["version"],
                           "content_revision": item["revision"], "mutation_id": mutation_id(),
                           "note": "A14 : tentative de validation sur données temporaires."}
                result = db.review(payload, fuzzing=False)
                seed_payloads.append((deepcopy(payload), deepcopy(result)))
                return result

            for uid in CARD_IDS:
                review(uid, 4)
            for uid, rating in zip(EXERCISE_IDS, ("green", "orange", "red", "green", "orange")):
                db.mark(uid, {"status": "green", "expected_version": 0, "mutation_id": mutation_id()})
                review(uid, rating)
            now[0] += timedelta(days=3)
            review(CARD_TARGET, 4)
            review(EXERCISE_TARGET, "green")
            review("understanding:descent-step", 3)

            seeded = db.export()
            counts = queue_counts(db, content)
            assert len(seeded["tables"]["catalog_items"]) == 409
            assert len(seeded["tables"]["card_state"]) == 4
            assert len(seeded["tables"]["exercise_state"]) == 5
            assert len(seeded["tables"]["review_attempts"]) == 11
            assert len(seeded["tables"]["mark_events"]) == 5
            assert len(seeded["tables"]["mutation_receipts"]) == 16
            assert state_rows(seeded)[CARD_TARGET]["qualifying_count"] == 2
            assert state_rows(seeded)[EXERCISE_TARGET]["qualifying_count"] == 2
            assert counts["introduced_today"] == 1
            report["stages"].append({"name": "seed_actual_corpus", "status": "pass",
                                      "tables": table_summary(seeded), "queue_counts": counts,
                                      "seeded_items": CARD_IDS + ["understanding:descent-step"] + EXERCISE_IDS})

            backup = db.backup(reason="a14-seeded-full-corpus")
            restored_path = folder / "restored-before/study.sqlite3"
            restore_to_new(backup, restored_path)
            restored = Database(restored_path.parent, first_project, clock=lambda: now[0])
            assert restored.export() == seeded, "Backup/restore changed an exported table"
            assert restored.integrity() == {"integrity_check": "ok", "foreign_key_errors": [], "schema_version": 2}
            try:
                restore_to_new(backup, restored_path)
            except ValueError:
                pass
            else:
                raise AssertionError("Restore unexpectedly overwrote an existing destination")
            report["stages"].append({"name": "backup_restore_every_table", "status": "pass",
                                      "tables": table_summary(restored.export()),
                                      "integrity": restored.integrity(), "overwrite_refused": True})

            copy_project(first_project, replacement)
            # A real new Python process imports the production backend and opens
            # the same test DB against a different, byte-identical project copy.
            child = """import json,sys
from datetime import datetime
from server.db import Database,load_content
db=Database(sys.argv[2],sys.argv[1],clock=lambda:datetime.fromisoformat(sys.argv[3]))
db.initialize(load_content(sys.argv[1]))
print(json.dumps(db.export(),ensure_ascii=False,sort_keys=True))
"""
            env = {**os.environ, "PYTHONPATH": str(ROOT)}
            child_result = subprocess.run([sys.executable, "-c", child, str(replacement), str(data), now[0].isoformat()],
                                          cwd=replacement, env=env, capture_output=True, text=True, timeout=30)
            assert child_result.returncode == 0, child_result.stderr
            assert json.loads(child_result.stdout) == seeded
            content = load_content(replacement)
            db = Database(data, replacement, clock=lambda: now[0])
            db.initialize(content)
            assert db.export() == seeded
            assert queue_counts(db, content) == counts
            report["stages"].append({"name": "replacement_and_fresh_process", "status": "pass",
                                      "new_process_exit_code": child_result.returncode,
                                      "all_tables_exact": True, "queue_counts": queue_counts(db, content),
                                      "replacement_source_tree_sha256": digest(source_tree(replacement))})

            before_metadata = db.export()
            changed = {}
            for filename, key, uid, complexity in (("cards.json", "cards", CARD_TARGET, 1),
                                                  ("questions.json", "questions", EXERCISE_TARGET, 5)):
                path = replacement / "content/learning" / filename
                document = json.loads(path.read_text())
                item = next(item for item in document[key] if item["id"] == uid)
                changed[uid] = {"before": item["complexity"], "after": complexity,
                                "semantic_hash": item["semantic_hash"], "revision": item["revision"]}
                item["complexity"] = complexity
                item["complexity_rationale"] = "A14 uniquement : changement de métadonnée testé sans modifier la question ni la réponse."
                item["order"] += 1000
                if key == "cards":
                    item["label"] = "A14 : titre de classement temporaire"
                    document[key].reverse()
                document["content_version"] = "2.0.1-a14-test"
                path.write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n")
            catalog_path = replacement / "content/learning/catalog.json"
            catalog = json.loads(catalog_path.read_text())
            catalog["content_version"] = "2.0.1-a14-test"
            catalog_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n")
            strict_validate(replacement)
            upgraded_content = load_content(replacement)
            assert set(upgraded_content["items"]) == set(content["items"])
            for uid, old in content["items"].items():
                new = upgraded_content["items"][uid]
                assert (new["semantic_hash"], new["revision"]) == (old["semantic_hash"], old["revision"])

            visits = [0]
            def interruption(point):
                if point == "during_content_reconciliation":
                    visits[0] += 1
                    if visits[0] == 23:
                        raise RuntimeError("A14 deliberate interruption after 23 catalog writes")
            interrupted = Database(data, replacement, clock=lambda: now[0], fault_hook=interruption)
            try:
                interrupted.initialize(upgraded_content)
            except RuntimeError as error:
                assert "A14 deliberate interruption" in str(error)
            else:
                raise AssertionError("Expected reconciliation interruption did not occur")
            assert db.export() == before_metadata
            assert list((data / "backups").glob("*before-content-update*.sqlite3"))
            report["stages"].append({"name": "interrupted_full_corpus_reconciliation", "status": "pass",
                                      "writes_before_interrupt": visits[0], "all_tables_rolled_back": True,
                                      "backup_preserved": True})

            db = Database(data, replacement, clock=lambda: now[0])
            db.initialize(upgraded_content)
            after_metadata = db.export()
            assert_progress_equal(before_metadata, after_metadata)
            assert queue_counts(db, upgraded_content) == counts
            assert len(after_metadata["tables"]["content_events"]) == len(before_metadata["tables"]["content_events"]) + 1
            assert all(not row["needs_refresh"] for row in after_metadata["tables"]["catalog_items"])
            report["stages"].append({"name": "metadata_and_content_version_upgrade", "status": "pass",
                                      "version_before": content["version"], "version_after": upgraded_content["version"],
                                      "metadata_changes": changed, "progress_tables_exact": list(PROGRESS),
                                      "progress_sha256": digest({name: after_metadata["tables"][name] for name in PROGRESS}),
                                      "queue_counts": queue_counts(db, upgraded_content)})

            old_policy = db.policy()
            policy = deepcopy(old_policy)
            policy.update(version="a14-policy-2", card_version="fsrs-6.3.3-a14-policy-2",
                          exercise_version="exercise-v2-a14-policy-2")
            policy["base_days"]["1"] = 4
            policy["retention"]["1"] = .91
            validate_policy(policy)
            db.set_policy(policy)
            before_next_rating = db.export()
            assert_progress_equal(after_metadata, before_next_rating)
            assert queue_counts(db, upgraded_content) == counts
            assert len(before_next_rating["tables"]["settings_events"]) == len(after_metadata["tables"]["settings_events"]) + 1
            assert db.policy() == policy
            assert db.review(seed_payloads[0][0], fuzzing=False) == seed_payloads[0][1]
            assert db.export() == before_next_rating, "Old receipt replay mutated learning state"
            report["stages"].append({"name": "policy_upgrade_and_old_receipt_replay", "status": "pass",
                                      "policy_before": old_policy, "policy_after": policy,
                                      "progress_tables_exact": list(PROGRESS), "queue_counts": counts,
                                      "old_receipt_exactly_once": True})

            # The scheduled times themselves survive both upgrades. Only these
            # explicit future ratings may apply the new complexity and policy.
            previous_states = state_rows(before_next_rating)
            now[0] += timedelta(days=7)
            card_response = review(CARD_TARGET, 4)
            exercise_response = review(EXERCISE_TARGET, "green")
            final = db.export()
            new_states = state_rows(final)
            for uid, old in previous_states.items():
                if uid not in (CARD_TARGET, EXERCISE_TARGET):
                    assert new_states[uid] == old, f"Unrated item changed: {uid}"
            assert final["tables"]["mark_events"] == before_next_rating["tables"]["mark_events"]
            assert final["tables"]["review_attempts"][:-2] == before_next_rating["tables"]["review_attempts"]
            old_receipts = {r["mutation_id"]: r for r in before_next_rating["tables"]["mutation_receipts"]}
            new_receipts = {r["mutation_id"]: r for r in final["tables"]["mutation_receipts"]}
            assert all(new_receipts[key] == row for key, row in old_receipts.items())
            assert len(new_receipts) == len(old_receipts) + 2
            attempts = {row["item_id"]: json.loads(row["data_json"]) for row in final["tables"]["review_attempts"][-2:]}
            card_event, exercise_event = attempts[CARD_TARGET], attempts[EXERCISE_TARGET]
            assert card_event["config"]["complexity"] == 1
            assert card_event["config"]["policy_version"] == policy["card_version"]
            assert card_event["config"]["scheduler"]["desired_retention"] == .91
            assert card_event["config"]["cap_days"] == 16
            assert exercise_event["config"]["complexity"] == 5
            assert exercise_event["config"]["policy_version"] == policy["exercise_version"]
            assert exercise_event["config"]["base_days"] == 1
            assert exercise_event["config"]["interval_days"] == 4
            assert exercise_response["due"] == (local_day(now[0]) + timedelta(days=4)).isoformat()
            for uid, response in ((CARD_TARGET, card_response), (EXERCISE_TARGET, exercise_response)):
                assert response["qualifying_count"] == 3
                assert response["version"] == previous_states[uid]["version"] + 1
                assert attempts[uid]["old_count"] == previous_states[uid]["qualifying_count"]
                assert attempts[uid]["old_due"] == previous_states[uid]["due"]
                assert not attempts[uid]["fresh_revision"]
            fsrs_card = json.loads(new_states[CARD_TARGET]["fsrs_card_json"])
            assert fsrs_card["due"] == new_states[CARD_TARGET]["due"] == card_response["due"]
            assert card_event["fsrs_log"]["review_datetime"] == now[0].isoformat()
            report["stages"].append({"name": "next_explicit_ratings_apply_new_policy", "status": "pass",
                                      "review_datetime": now[0].isoformat(), "card_response": card_response,
                                      "exercise_response": exercise_response, "recorded_card_config": card_event["config"],
                                      "recorded_exercise_config": exercise_event["config"],
                                      "prior_history_and_receipts_preserved": True, "unrated_states_exact": True,
                                      "actual_fsrs_due_and_log_match": True})

            final_backup = db.backup(reason="a14-after-policy-and-ratings")
            final_restored_path = folder / "restored-after/study.sqlite3"
            restore_to_new(final_backup, final_restored_path)
            final_restored = Database(final_restored_path.parent, replacement, clock=lambda: now[0])
            assert final_restored.export() == final
            assert final_restored.integrity()["integrity_check"] == "ok"
            assert not final_restored.integrity()["foreign_key_errors"]
            report["stages"].append({"name": "final_backup_restore_every_table", "status": "pass",
                                      "tables": table_summary(final), "integrity": final_restored.integrity()})
            report["final_counts"] = {name: len(rows) for name, rows in final["tables"].items()}
            report["temporary_database_outside_project"] = True
        report["temporary_data_removed"] = not folder.exists()
        assert report["temporary_data_removed"]
        report["status"] = "pass"
        return report
    finally:
        assert source_tree(project) == original_tree, "The actual frozen project sources changed during A14"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=ROOT)
    parser.add_argument("--report", type=Path, default=ROOT / "quality/v2/full-corpus-update.json")
    args = parser.parse_args()
    try:
        report = run(args.project.resolve())
    except Exception as error:
        report = {"schema_version": 1, "gate": "A14", "status": "fail",
                  "error": str(error), "traceback": traceback.format_exc()}
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
        raise
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"gate": "A14", "status": report["status"], "corpus": report["corpus"],
                      "stages": len(report["stages"]), "final_counts": report["final_counts"],
                      "report": str(args.report)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
