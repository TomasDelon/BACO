# BACO V2 backend operations

## Scope and verified implementation

BACO serves the nine compiled study pages and a same-origin JSON API on `127.0.0.1:8765`. Personal learning state is a SQLite file outside the replaceable project directory. The launcher has no public-bind option, debug mode, automatic service installation or cloud synchronization.

The scheduler uses the actual `fsrs==6.3.3` package with its default model weights. Flask is pinned to `3.1.3`. The locked wheelhouse contains all required runtime dependencies, including Linux x86_64 MarkupSafe wheels for CPython 3.11, 3.12, 3.13 and 3.14. No optimizer or Torch is installed. Exact wheel hashes and packaged licenses are recorded in `quality/dependency-provenance.json`, `requirements.lock` and `licenses/`.

This report covers backend behavior and isolated tests. Full mathematical rendering, browser interaction and local installation have their own acceptance evidence.

## Start and stop

From the project directory:

```sh
./setup-baco.sh
./start-baco.sh
```

Setup creates `.venv` and installs only hash-verified local wheels with `--no-index`; no network installation is attempted. Python 3.11 or newer with `venv` support is required. The bundled wheelhouse targets Linux x86_64. The start script runs setup if the virtual environment is absent, then opens the local study page after HTTP readiness. Stop the terminal process with Ctrl+C.

To avoid opening a browser, or choose another available unprivileged port:

```sh
./start-baco.sh --no-browser --port 8766
```

A port conflict produces an error; the launcher does not kill the existing process or silently choose a different port. `BACO_PORT` is also supported.

Before initializing a database, startup validates catalog identity, references, graph structure and every active compiled front/back fragment. Missing or unsafe fragments abort startup before creating the personal data directory. It never regenerates mathematical content during study.

## Personal data and isolation

Default database:

```text
${XDG_DATA_HOME:-~/.local/share}/ensimag-baco/study.sqlite3
```

The directory uses mode 0700 and the database mode 0600. SQLite foreign keys, WAL and a busy timeout are enabled. Learning state, marks, attempt history, exact FSRS state/logs, mutation receipts and policy history are in this database. Browser storage is not the source of truth.

For a fully isolated manual test, choose a temporary directory outside the project:

```sh
BACO_DATA_DIR=/tmp/baco-isolated-review ./start-baco.sh --no-browser
```

The CLI equivalent places global options before the subcommand:

```sh
.venv/bin/python -m server.cli --data-dir /tmp/baco-isolated-review serve --no-browser
```

Do not put personal state under the replaceable BACO project. The application rejects that location. Replacing application files, rebuilding HTML, reordering content or changing metadata does not replace the external database.

## Scheduling policy

The following are configurable initial engineering choices, not individual learning predictions or an implementation of Math Academy's HSRS.

| Intrinsic complexity | Card retention target | Initial card interval ceiling | Exercise green base | Exercise orange | Exercise red |
|---|---:|---:|---:|---:|---:|
| 1 | 0.90 | 3 days | 3 days | 2 days | 1 day |
| 2 | 0.93 | 2 days | 2 days | 1 day | 1 day |
| 3 | 0.95 | 2 days | 2 days | 1 day | 1 day |
| 4 | 0.95 | 2 days | 2 days | 1 day | 1 day |
| 5 | 0.95 | 1 day | 1 day | 1 day | 1 day |

A first independent correct answer establishes qualifying count `q=1`. Later successes increase it only when the previous due time/date has arrived and the local calendar date is later than the last qualifying success. Early or same-day practice still records the actual attempt but cannot repeatedly raise the growth tier. Failed or assisted results reset it. The exponent is bounded before computation, including for unexpectedly large persisted counters.

For cards, the maximum interval is `min(365, base × 2^max(0,q-1))` days. This value is passed to the real FSRS `Scheduler(maximum_interval=...)` before the review; BACO never changes the returned Card due date. Learning steps remain 1 and 10 minutes, relearning is 10 minutes, and production fuzzing is enabled. The adapter verifies that the returned interval respects the ceiling and that Card/ReviewLog JSON round trips preserve the returned state. The actual scheduler configuration, library version, qualification decision, Card and ReviewLog are stored with each attempt.

Card ratings are Again=1, Hard=2, Good=3 and Easy=4. Hard means a correct independent answer with serious effort; forgetting or essential help is Again. Reveal alone is not a review. A semantic revision flags a fresh assessment and resets the growth qualification at that next assessment, while retaining prior history and the existing FSRS Card until reviewed.

Exercise green intervals use the same doubling rule with a 90-day absolute ceiling. Red and orange use the table and reset growth. Custom policy values also respect the configured absolute exercise ceiling for every grade. Early or same-day green cannot postpone an earlier due date. Manual dot changes reset the growth count, schedule from the table and create a mark event, never a fabricated review attempt. Unmarking removes the question from the review queue and preserves history. A confirmed exercise review updates its dot and attempt atomically.

Exercises use calendar dates in `Europe/Paris`; cards use timezone-aware UTC instants. The daily new-card limit is 15, shared by recall and understanding. The first actual rating introduces a card and consumes its daily slot. Repeated ratings do not consume another slot.

Due work keeps its age priority. Equal-priority ties are deterministically interleaved across knowledge areas for cards and TDs for exercises. Related understanding cards are introduced after available related recall, with an unrelated gap where possible. No prerequisite is declared mastered or automatically graded. Repeated exercise difficulty offers optional course, recall, understanding and related-exercise links; fetching or following a suggestion does not alter scheduling.

## Read or change settings

After the application has initialized a database:

```sh
.venv/bin/python -m server.cli settings
.venv/bin/python -m server.cli settings --new-limit 10
```

For all numeric policy choices, save the current complete JSON, edit its values and version identifiers, then apply it:

```sh
.venv/bin/python -m server.cli settings > /tmp/baco-policy.json
.venv/bin/python -m server.cli settings --policy-file /tmp/baco-policy.json
```

The second command is intended after editing that file. Policy validation requires all five complexity levels, supported retention targets and absolute ceilings no larger than 365/90 days. A changed policy creates a database backup and an audit event. Existing due dates, qualification counters, state and logs remain unchanged until each next explicit review uses the new policy. Metadata-only complexity changes behave the same way.

## Backup, verify, export and restore

```sh
.venv/bin/python -m server.cli verify
.venv/bin/python -m server.cli backup
.venv/bin/python -m server.cli export --output /tmp/baco-learning-export.json
```

`verify` reports SQLite integrity, foreign-key errors and schema version. The default backup goes to the data directory's `backups/` folder. An explicit backup destination is accepted through `backup --output PATH`. Backup uses SQLite's backup API, so it is consistent with committed WAL state. Export captures all learning tables in a single read transaction. Neither command overwrites an existing destination.

Restore validates the backup and writes only to a **new** destination:

```sh
.venv/bin/python -m server.cli restore --from /absolute/backup.sqlite3 --output /tmp/baco-restore-check/study.sqlite3
.venv/bin/python -m server.cli --data-dir /tmp/baco-restore-check verify
```

This leaves the current learning database untouched. A rebuilt or updated application reconciles stable IDs transactionally, backs up before changes, preserves retired histories, rejects reuse of retired IDs and rejects semantic content changes without a revision change. Interrupted migration/reconciliation tests verify rollback. A still-running process with an outdated catalog fingerprint rejects requests with `content_updated` until restarted.

## Writes, retry and concurrent tabs

All mutations require an allowed Host, matching same Origin, bootstrap-issued `X-BACO-Token`, valid JSON and a canonical UUID. Each request carries the version observed by the UI. A successful response is the commit acknowledgement. GET, front, back, queue, history and suggestion routes are read-only.

The same UUID with exactly the same payload returns the original committed result. Reusing it for a different payload fails. Stale tab versions and content revisions return HTTP 409. State, append-only history and the UUID receipt commit in one transaction. Fault-injection tests exercise failures after history insertion and before commit. Notes remain JSON text, never executable HTML.

The web root is an allowlist of compiled pages and safe assets. Databases, source JSON, raw fragment collections, authoring files, symlinks and traversal paths are not served. Errors use structured JSON; there is no CORS permission for other origins.

## Actual test evidence

At this backend checkpoint, **38 backend tests and 14 scheduling tests passed** on CPython 3.12. Logs are `quality/backend-test-output.txt` and `quality/scheduling-test-output.txt`. All tests create isolated temporary databases. The clean-launcher test copies the release inputs to a fresh directory, builds a new virtual environment offline, launches actual HTTP, checks bootstrap and port conflict, and runs backup/export/verification against temporary data.

Coverage includes all five complexity levels, genuine FSRS state/log equality, learning/graduation/relearning, production fuzzing extremes and long trajectories, daily quota reset, UTC/Paris date boundaries and DST, exercise growth/reset tables, all TD mark cycles, idempotency, stale tabs, transactional faults, restart persistence, missing fragments, source privacy, input validation, security headers, backup restore equality and content/policy preservation. These tests support the backend portions of A05-A08 and A13-A14. They are not a substitute for the full-corpus browser acceptance gates or testing the installed CPython 3.14 environment.

Reproduce the isolated suites:

```sh
.venv/bin/python -m unittest discover -s tests -p 'test_backend*.py' -v
.venv/bin/python -m unittest discover -s tests -p 'test_scheduling*.py' -v
```
