> Historical 2.0 report, retained for provenance. It is not acceptance evidence for 2.1. Private implementation requests mentioned below are deliberately excluded from the public release.

# BACO V2.0.0: validation report

**Contract:** final approved revision 2.  
**Date:** 27 November 2026, Europe/Paris.  
**Candidate:** complete application and permanent pedagogical corpus.  
**Status:** application acceptance passed. Archive integrity is verified by the release packager before transfer. The separate installation receipt records subsequent native-device checks, the active path, backup and running application. This portable report does not assert that installation has already occurred.

## 1. Exact inputs and preserved baseline

The complete implementation request and authoritative plan are included in `docs/`. Verified SHA-256 values:

| Input | SHA-256 |
|---|---|
| `BACO_V2_TECHNICAL_PLAN_R2.md` | `a04d6fdcd0005eb4be37c85a1b183c7e85fcb3b8c889233b1fc539783768a873` |
| `BACO_V2_PRO_IMPLEMENTATION_PROMPT_R2.md` | `4ebfe4ce6d5cacf9ecd2da92f3dc344a238c99d0514eac4fcdca6147553bcade` |
| Original `BACO_HTML_v1.1.0.zip` | `5f0fde40e65f7913b80a7d29438d43e589c6d625a215c178e050c6abef84baed` |
| Original seven-skill archive | `b52ce72d8c699eed0698cc64661c1bff5b2ad96ab92e4ecdfb3e6030e30b773f` |
| Original BACO course and TD PDF archive | `345ffde4180871ae0f37820981d09677b8311212bfce6313077bed18bf4acdcf` |
| *The Math Academy Way*, draft 13 August 2026 | `2c5dab740bfca35869b72910e92be68a7e3f45ecd09fafee9f64f745da385a43` |

`quality/v2/source-provenance.json` records the recovered sources and genuine MathReact runtime. Read-only inspection through the authorized device connector found all 137 local project files identical to the approved V1.1 baseline. A repeated preflight found the same file-list digest, no project symlinks, no existing personal BACO database, and an available port 8765. The active V1.1 folder was not modified during development.

All six original mathematical JSON sources, approved corrections and figures are preserved. Standalone review questions add documented context where isolating a subquestion would otherwise omit a hypothesis or needed earlier result. These are sidecar additions, not silent edits to the TDs.

Evidence: `quality/content-source-integrity.json`, `quality/v2/current-corrections-review.json`, `quality/v2/question-context-review.json`, `quality/v2/question-context-delta.json`, `quality/v2/device-preflight.json`.

## 2. Complete content inventory

| Content | Count |
|---|---:|
| Original exercises | 52 |
| Independently assessable exercise units | 126 |
| TD1 / TD2 / TD3 / TD4 / TD5 units | 17 / 22 / 30 / 41 / 16 |
| Recall cards | 183 |
| Understanding cards | 100 |
| Total flashcards | 283 |
| Total review items | 409 |
| Compiled front/back fragments | 818 |
| Course and TD callout mappings | 345 |
| Additional nested warning mappings | 4 |
| Knowledge nodes | 161, including 7 explicit external foundations |
| Observable competencies | 24 |
| Direct prerequisite edges | 334 |

Every active item has a reviewed complexity and item-specific rationale. The distribution is 49 items at level 1, 176 at level 2, 127 at level 3, 42 at level 4 and 15 at level 5. Every competency has substantive understanding coverage. The bank is permanent and authored before release; study invokes no model or external service.

The strict validator checks identity, source checksums/spans, exact coverage, canonical projections, graph consistency and acyclicity, complexity, explicit revisions, and rendered digests. It does not purport to prove mathematics. Reports: `quality/v2/content-validation.json`, `quality/question-coverage.json`, `quality/v2/question-structural-review.json`.

## 3. Independent mathematical and pedagogical review

Separate collaborating agents authored and reviewed the material. The independent card review covers all 283 final cards, including materialized canonical answers and the 40 repaired or added items. The exercise review covers all 126 units and 52 exercises, with source-PDF inspection, context/correction pairing, labels and complexity. A 3,697-assertion structural review complements that semantic review.

Registration added derived semantic hashes. An independent follow-up materialized 1,170 canonical spans and verified that all 409 front/back digests and reviewed records remained unchanged apart from those fields. The question reviewer separately reconstructed the exact pre-registration file. Final registered hashes:

| File | SHA-256 |
|---|---|
| `content/learning/cards.json` | `95da2f6a8109c7da7e8e287c3530ce588be33a5ef67b044783075bacb212cf70` |
| `content/learning/catalog.json` | `06d8280bc10ee086a56c5c5c263e12d717107f9421ab6199798d9b04f1b3844a` |
| `content/learning/questions.json` | `94c92b9333a59592979120b4973f1c020e6b7be4da30602f3db24adbb2fa5c65` |
| `content/learning/id-registry.json` | `569d6678d0cfe3aa0a3698fa44ea21be772b956c38c7e2db82dc84bb2b53606a` |

The new `baco-learning-content` skill was written and loaded before bulk authoring, refined from actual findings and persisted with git. All six packaged files match commit `155f8f872aa4bdbb66a7242ef7259760562ccc0a`. Six executed invalid structural fixtures were rejected. Eighteen content pressure cases retain the defect, diagnosis and repair; these are author judgments, not executable proofs. An existing independent project agent applied the skill to three raw fixtures, producing five cards and one exercise. That use exposed a missing linked foundations document, which was restored and checked. Fixture items are not part of the study bank.

Primary evidence: `quality/v2/independent-card-review.json`, `independent-card-review-summary.md`, `independent-question-review.json`, `independent-question-review.md`, `independent-registration-review.json`, `reviewed-source-registration.json`; also `quality/content-review-repairs.json`, `quality/skill-*` and `quality/content-pressure-*`.

These are actual independent agent reviews. They are not human-professor certification, formal proof checking or blind review in a fresh conversation.

## 4. Fifteen acceptance gates

The machine-readable ledger is `quality/v2/release-gates.json`. The release packager finalizes A15 only after archive verification. Native installation has its own subsequent receipts.

| Gate | Actual result and primary evidence |
|---|---|
| **A01** | **PASS.** All 52 exercises and 126 explicit leaves have curated statement/correction/context mappings. Coverage, independent question review and structural review. |
| **A02** | **PASS.** All 260 course, 33 reminder and 52 correction callouts mapped; all 24 competencies covered; all 409 complexities reviewed. Content validator, item reviews and invalid-metadata fixtures. |
| **A03** | **PASS.** Stable unique identities, resolved sources/anchors, acyclic graph, explicit retirements and retained history. Registry, identity/reorder tests and full-corpus update. |
| **A04** | **PASS within the stated review scope.** Every final card and exercise unit independently reviewed for mathematics, context and complexity. Registration equivalence verified. |
| **A05** | **PASS.** Real HTTP browser cycles all 126 dots through all four states. Marks create events without review attempts. Reload, fresh-profile and backend-restart persistence tested. No browser progress storage. |
| **A06** | **PASS.** Visible failed-write/retry behavior, lost committed response, exact UUID replay, stale-tab rejection, strict request validation and transaction rollback tested. |
| **A07** | **PASS.** Real FSRS Card/log round trips and returned due equality; all five retention/cap policies, first Easy bounds, minute learning/relearning, spaced growth, early/same-day limits, Again reset, fuzz bounds, quota and due priority tested. |
| **A08** | **PASS.** All five exercise bases, red/orange rules, spaced green growth and 90-day cap, earlier-due preservation, resets/unmark, atomic dot update and Europe/Paris DST cases tested. |
| **A09** | **PASS.** Closed initial/next correction, reveal before grading, keyboard paths, source timing, prompt/correction order and figures verified. All 818 sides rendered at two widths. |
| **A10** | **PASS.** Five initially collapsed trees, exact canonical links and shared identities. Remediation is optional and creates no prerequisite grades. |
| **A11** | **PASS.** All 52 original correction controls and global toggles work. Original math/image/text preservation, legacy seven-page regression, nine-page file reading and real HTTP tests pass. |
| **A12** | **PASS.** Nine-page navigation, 1100/390 px screenshots, exact LaTeX copy-handler behavior, no global overflow, runtime page errors or external study requests. 1,636 fragment viewport checks. |
| **A13** | **PASS.** Loopback binding, Host/Origin/token checks, schemas, note escaping, traversal/symlink rejection and static allowlist. DB, backend/source files and raw answer banks are not web-root routes. Debug/reloader disabled. |
| **A14** | **PASS.** Full 409-item corpus tested through seeded history, exact nine-table backup/restore, fresh-process replacement, interrupted reconciliation rollback and metadata/policy changes. Repeated integration is byte-identical. |
| **A15** | Clean offline venv/launcher test **PASS**. Sources, skills, locked wheels, tests and evidence present. The final gate becomes **PASS** only when the packager verifies the complete archive and its exclusions. See the included gate ledger and external archive receipt. Native activation additionally requires separate stage and installed-behavior receipts. |

## 5. Executed software and rendering checks

- **63 automated tests passed:** 38 backend/API/queue/launcher, 14 scheduler and 11 content tests. Exact output: `quality/v2/unit-tests.txt`.
- **Full-corpus update integration passed** using production services and actual FSRS. Four real card fixtures and five exercise fixtures span every TD. Final fixture history contains 13 attempts, five mark events and 18 receipts. All nine exported tables survive backup/restore exactly. An update interrupted after 23 catalog writes rolls back. All fixture databases are temporary and outside the project. Report: `quality/v2/full-corpus-update.json`.
- **Genuine MathReact compilation passed:** 409 items in 28 publisher batches, all 818 sides. Studio 1.3.0 and renderer 0.7.1 produced complete, HTML-validated receipts. Evidence: `quality/v2/publish/`, `fragment-rendering.json`, `full-compilation.log`, `runtime-doctor.json`.
- **Real HTTP browser acceptance passed:** nine pages, all dots/original controls, retries, stale tabs, fresh profiles and keyboard reviews. Report: `quality/v2/browser/acceptance.json`; 18 page screenshots in that directory.
- **Exhaustive HTTP fragment rendering passed:** 818 sides at 1100 and 390 px, 1,636 checks, valid source/tree links, loaded figures, no global overflow, errors or external requests. Actual compiled fragments are placed in production study containers; full React interaction is tested separately. Report: `quality/v2/all-fragments.json`.
- **Direct file reading and legacy static regression passed:** `quality/v2/static-reading.json`, `legacy-static/site-browser-last-run.json`, `static-checks.txt`.
- **Reproducibility passed:** authored card/catalog reassembly and repeated complete nine-page integration/learning bundle. Reports: `quality/v2/authoring-rebuild.json`, `rebuild-determinism.json`. This is distinct from a second cold XeLaTeX compilation of every unchanged original document.
- **Native Chrome/CDP harness passed in the execution environment:** seven checks, six screenshots and process/profile cleanup. Report: `quality/v2/device-smoke/run-OWGbGw/result.json`. This container run required its container-specific sandbox flag and is not the user-device check. The subsequent device run uses installed Chrome with its normal sandbox and temporary test data.

The coordinator visually inspected the final flashcard layouts and hyperplane correction at mobile width. Mathematical blocks may retain their established local horizontal scroller where needed; the page does not overflow and formulas are not shrunk to unreadability. Clipboard testing checks the exact LaTeX handler payload, not native operating-system clipboard permissions.

## 6. Resolved findings retained in the evidence

Three understanding answers contained long inline chains rejected by the publisher for mobile overflow. They were rewritten as aligned displays, independently re-reviewed and successfully compiled. Original failure receipts and diagnostics remain under `quality/v2/build-failures/` and `diagnostic*`.

The first HTTP run asserted an ARIA state before the asynchronous answer request completed. The harness now awaits the actual state; no application behavior was weakened. Its historical failure file remains next to the passing report. Two early native-CDP harness runs exposed polling/serialization errors; they were fixed and preserved separately. The device-smoke README identifies each outcome.

The exercise reviewer corrected three inaccurate descriptions in the TD4 exercise 12 audit prose. The study bank was already correct and unchanged. These resolved findings are development evidence, not outstanding release blockers.

## 7. Scheduling, persistence and runtime boundaries

FSRS is the actual `fsrs==6.3.3` package. Flask is pinned to 3.1.3. Hash-locked wheels support offline Linux x86_64 installation on CPython 3.11 through 3.14. Dependency provenance, source/license inspection and notices are in `quality/dependency-provenance.json` and `licenses/`.

Desired retention is 0.90 / 0.93 / 0.95 / 0.95 / 0.95, with initial card caps of 3 / 2 / 2 / 2 / 1 days. Qualifying independent, time-separated successes can grow the cap, up to 365 days. Learning/relearning minutes and actual FSRS Card/log data remain intact. Exercises use the same base vector, red at one day, orange at ceiling(base/2) with a one-day minimum, and qualifying green growth capped at 90 days. Early practice cannot inflate the tier or postpone an earlier exercise due date. Manual marks and real attempts are separate. The default quota is 15 new cards per local day, shared by recall and understanding.

These defaults implement approved BACO R2 engineering choices. They do not reproduce Math Academy's proprietary scheduler or claim individual scientific optimization.

Personal progress is outside the replaceable project, normally `~/.local/share/ensimag-baco/study.sqlite3`. SQLite WAL, foreign keys, explicit transactions and mutation receipts protect state/history consistency. Backup uses SQLite's backup API; restore refuses an existing destination. The browser stores no persistent progress. Notes are rendered as text. The app binds only to loopback and needs no external requests for study.

## 8. Packaging, local installation and limits

`MANIFEST.json` and `MANIFEST.sha256` enumerate release files and exclude themselves to avoid self-reference. The packager checks archive CRCs, member uniqueness, byte lengths and each SHA-256; it rejects symlinks, SQLite/database/cache files and SQLite headers. The archive's own digest and verification receipt are supplied beside it. The private MathReact runtime, original PDF archives, virtual environments and personal databases are not redistributed.

The delivered pages can be studied after `./setup-baco.sh` and `./start-baco.sh`. Rebuilding mathematics additionally requires the genuine private runtime, XeLaTeX and authoring dependencies documented in `README.md`. No substitute compiler is shipped.

Local activation is reversible: recheck the 137-file baseline, verify the transferred archive and manifest, install offline dependencies into a separate candidate, run tests and native browser interactions with temporary data, preserve the previous folder and any existing SQLite data, activate, then verify installed files and behavior again. Test grades never enter personal data. The separate installation report states what actually happened and where rollback backups are stored.

There is no public deployment, cloud progress sync, automatic grading, Anki integration or runtime-generated exercise corpus. Browser evidence records actual local HTTP/file tests, not rendering inside ChatGPT's live HTML host. No unresolved application blocker is known within the tested scopes.
