CREATE TABLE practice_catalog (
 id TEXT PRIMARY KEY,
 revision TEXT NOT NULL,
 semantic_hash TEXT NOT NULL,
 active INTEGER NOT NULL CHECK(active IN (0,1)),
 metadata_json TEXT NOT NULL,
 needs_refresh INTEGER NOT NULL DEFAULT 0 CHECK(needs_refresh IN (0,1))
);
CREATE TABLE practice_state (
 item_id TEXT PRIMARY KEY REFERENCES practice_catalog(id),
 version INTEGER NOT NULL CHECK(version>0),
 due TEXT NOT NULL,
 introduced_at TEXT NOT NULL,
 changed_at TEXT NOT NULL,
 rating TEXT NOT NULL CHECK(rating IN ('viewed','red','orange','green')),
 qualifying_count INTEGER NOT NULL DEFAULT 0 CHECK(qualifying_count>=0),
 last_success TEXT
);
CREATE TABLE study_sessions (
 id TEXT PRIMARY KEY,
 mode TEXT NOT NULL CHECK(mode IN ('daily','diagnostic','cumulative','practice')),
 status TEXT NOT NULL CHECK(status IN ('active','completed','closed')),
 version INTEGER NOT NULL CHECK(version>0),
 created_at TEXT NOT NULL,
 updated_at TEXT NOT NULL,
 content_fingerprint TEXT NOT NULL,
 queue_json TEXT NOT NULL,
 cursor INTEGER NOT NULL DEFAULT 0 CHECK(cursor>=0),
 step_json TEXT NOT NULL
);
CREATE TABLE practice_attempts (
 attempt_id INTEGER PRIMARY KEY,
 item_id TEXT NOT NULL REFERENCES practice_catalog(id),
 session_id TEXT NOT NULL REFERENCES study_sessions(id),
 mutation_id TEXT NOT NULL UNIQUE,
 happened_at TEXT NOT NULL,
 rating TEXT NOT NULL CHECK(rating IN ('viewed','red','orange','green')),
 assessment TEXT NOT NULL CHECK(assessment IN ('viewed','self_report','machine_checked','mixed')),
 assisted INTEGER NOT NULL CHECK(assisted IN (0,1)),
 qualified INTEGER NOT NULL CHECK(qualified IN (0,1)),
 data_json TEXT NOT NULL
);
CREATE INDEX practice_item_time ON practice_attempts(item_id,happened_at,attempt_id);
CREATE INDEX practice_due ON practice_state(due);
CREATE TABLE study_events (
 event_id INTEGER PRIMARY KEY,
 session_id TEXT NOT NULL REFERENCES study_sessions(id),
 mutation_id TEXT NOT NULL UNIQUE,
 happened_at TEXT NOT NULL,
 event_type TEXT NOT NULL,
 data_json TEXT NOT NULL
);
CREATE TABLE content_feedback (
 feedback_id INTEGER PRIMARY KEY,
 item_id TEXT NOT NULL,
 mutation_id TEXT NOT NULL UNIQUE,
 happened_at TEXT NOT NULL,
 kind TEXT NOT NULL CHECK(kind IN ('unclear','incorrect','layout','other')),
 note TEXT NOT NULL
);
CREATE TABLE adaptive_meta (key TEXT PRIMARY KEY, value_json TEXT NOT NULL);
CREATE TRIGGER practice_attempts_immutable_update BEFORE UPDATE ON practice_attempts BEGIN SELECT RAISE(ABORT,'append-only history'); END;
CREATE TRIGGER practice_attempts_immutable_delete BEFORE DELETE ON practice_attempts BEGIN SELECT RAISE(ABORT,'append-only history'); END;
CREATE TRIGGER study_events_immutable_update BEFORE UPDATE ON study_events BEGIN SELECT RAISE(ABORT,'append-only history'); END;
CREATE TRIGGER study_events_immutable_delete BEFORE DELETE ON study_events BEGIN SELECT RAISE(ABORT,'append-only history'); END;
CREATE TRIGGER content_feedback_immutable_update BEFORE UPDATE ON content_feedback BEGIN SELECT RAISE(ABORT,'append-only history'); END;
CREATE TRIGGER content_feedback_immutable_delete BEFORE DELETE ON content_feedback BEGIN SELECT RAISE(ABORT,'append-only history'); END;
CREATE TABLE remediation_targets (
 id TEXT PRIMARY KEY,
 module_id TEXT NOT NULL,
 source_item_id TEXT NOT NULL,
 created_at TEXT NOT NULL,
 resolved_at TEXT
);
