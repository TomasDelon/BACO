CREATE TABLE catalog_items (
 id TEXT PRIMARY KEY,
 type TEXT NOT NULL CHECK(type IN ('card','exercise')),
 revision TEXT NOT NULL,
 semantic_hash TEXT NOT NULL,
 active INTEGER NOT NULL CHECK(active IN (0,1)),
 complexity INTEGER NOT NULL CHECK(complexity BETWEEN 1 AND 5),
 complexity_rationale TEXT NOT NULL,
 metadata_json TEXT NOT NULL,
 needs_refresh INTEGER NOT NULL DEFAULT 0 CHECK(needs_refresh IN (0,1))
);
CREATE TABLE exercise_state (
 item_id TEXT PRIMARY KEY REFERENCES catalog_items(id),
 status TEXT NOT NULL CHECK(status IN ('none','green','orange','red')),
 due TEXT,
 qualifying_count INTEGER NOT NULL DEFAULT 0 CHECK(qualifying_count>=0),
 last_success TEXT,
 policy_version TEXT NOT NULL,
 changed_at TEXT NOT NULL,
 version INTEGER NOT NULL CHECK(version>0)
);
CREATE TABLE card_state (
 item_id TEXT PRIMARY KEY REFERENCES catalog_items(id),
 fsrs_card_json TEXT NOT NULL,
 scheduler_json TEXT NOT NULL,
 due TEXT NOT NULL,
 introduced_at TEXT NOT NULL,
 qualifying_count INTEGER NOT NULL DEFAULT 0 CHECK(qualifying_count>=0),
 last_success TEXT,
 changed_at TEXT NOT NULL,
 version INTEGER NOT NULL CHECK(version>0)
);
CREATE TABLE mark_events (
 event_id INTEGER PRIMARY KEY,
 item_id TEXT NOT NULL REFERENCES catalog_items(id),
 mutation_id TEXT NOT NULL UNIQUE,
 happened_at TEXT NOT NULL,
 data_json TEXT NOT NULL
);
CREATE TABLE review_attempts (
 attempt_id INTEGER PRIMARY KEY,
 item_id TEXT NOT NULL REFERENCES catalog_items(id),
 item_type TEXT NOT NULL,
 mutation_id TEXT NOT NULL UNIQUE,
 happened_at TEXT NOT NULL,
 rating TEXT NOT NULL,
 data_json TEXT NOT NULL
);
CREATE INDEX review_item_time ON review_attempts(item_id,happened_at,attempt_id);
CREATE INDEX card_due ON card_state(due);
CREATE INDEX exercise_due ON exercise_state(due);
CREATE TABLE mutation_receipts (
 mutation_id TEXT PRIMARY KEY,
 fingerprint TEXT NOT NULL,
 response_json TEXT NOT NULL,
 committed_at TEXT NOT NULL
);
CREATE TABLE settings (
 key TEXT PRIMARY KEY,
 value_json TEXT NOT NULL
);
CREATE TABLE settings_events (
 event_id INTEGER PRIMARY KEY,
 happened_at TEXT NOT NULL,
 data_json TEXT NOT NULL
);
CREATE TABLE content_events (
 event_id INTEGER PRIMARY KEY,
 happened_at TEXT NOT NULL,
 data_json TEXT NOT NULL
);
CREATE TRIGGER mark_events_immutable_update BEFORE UPDATE ON mark_events BEGIN SELECT RAISE(ABORT,'append-only history'); END;
CREATE TRIGGER mark_events_immutable_delete BEFORE DELETE ON mark_events BEGIN SELECT RAISE(ABORT,'append-only history'); END;
CREATE TRIGGER review_attempts_immutable_update BEFORE UPDATE ON review_attempts BEGIN SELECT RAISE(ABORT,'append-only history'); END;
CREATE TRIGGER review_attempts_immutable_delete BEFORE DELETE ON review_attempts BEGIN SELECT RAISE(ABORT,'append-only history'); END;
