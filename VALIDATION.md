# BACO 2.1.0: release verification

**Status: all 15 candidate gates passed; native installation verified.** This report distinguishes the new candidate from the historical 2.0 release. The current gate ledger is `quality/v2.1/release-gates.json`; its A01-A15 retain the approved R2 meanings, extended by the subsequently approved features. The archive verifier finalizes A15. Native installation and public publication have separate postcondition receipts, rather than being inferred from a test pass.

## Preserved content and new work

The six original canonical MathReact documents, original 283 cards, 126 review units, prerequisite catalog and stable identity registry remain preserved. The 52 exercises now have 126 independently collapsible question corrections, using the supplied and approved question component. This explicitly requested architecture replaces the original exercise-wide controls while preserving global controls, typography, figures and the original mathematical content.

The additive corpus contains 24 competency modules and 120 activities: one worked example, one guided task, two independent variants and one transfer task per module. All 126 original TD review units have three authored hints, 378 hints in total. There is no model call during study.

The application adds persisted resumable sessions, direct prerequisite review, optional diagnostics, cumulative checks, bounded interleaving, targeted remediation, a descriptive progress view and private content feedback. Explicit module choice remains possible. The default daily session has at most 12 entries and introduces at most one new module per local day; original due queues and card quotas remain available through their existing review pages.

Evidence: `original-content-validation.json`, `pedagogical-coverage.json`, `quality/questions/integration.json` and the files listed by the current release ledger.

## Mathematical and pedagogical review

A separate collaborating agent reconstructed all 120 activity solutions and compared all 126 hint packs with the exact canonical statements and corrections. The review independently checked all 29 numerical vectors and 23 choice keys, every complexity rationale and 243 unique exact source references. Three reused figures appear only in answers and were visually inspected. Findings and repairs remain recorded in `independent-pedagogical-review.json` and its Markdown companion.

This establishes a completed independent agent review for the recorded source hashes. It is not formal proof checking, professor certification or a measured student-learning result. An automated numerical check verifies its declared final values; a choice check verifies the selected option. A requested proof or justification still requires comparison with the rubric and learner self-assessment.

## Evidence and persistence rules

Worked examples, guided activities and helped responses never count as independent success. Two distinct independent tasks can establish a first autonomy marker on one day; durable consolidation requires successful evidence on multiple dates and transfer. No success automatically validates prerequisites.

An ungraded hint, reveal or checked answer in one adaptive session remains assistance for the same item and revision in another session on the same configured local date. Closing the session and restarting do not remove that evidence. A completed real attempt settles earlier exposure, preserving FSRS minute learning/relearning. The next calendar day is not penalized by a rolling 24-hour cutoff. Ordinary own-session reveal remains part of proof self-assessment.

These are transparent application rules, not Math Academy's proprietary algorithm or a calibrated model of individual mathematical mastery. Feedback and repeated difficulty are descriptive observations, not automatic diagnoses of a defective exercise.

SQLite remains the sole progress store, outside the replaceable project. Schema 2 adds eight tables to the previous nine. Migration backs up before writing, and tests exercise rollback preserving the original tables. Sessions, histories, schedules, assistance, feedback and mutation receipts survive restart. GET requests do not invent learning evidence. Exact mutation UUID retries, stale versions and content revisions are handled explicitly.

## Executed checks and current boundaries

All **104 Python tests passed**. The current result and source hashes are in `quality/v2.1/unit-tests.json`, with actual output in `quality/v2.1/unit-tests.log`. Its scope includes backend/API validation, original scheduling, additive practice, migration/restore, local calendar boundaries, legitimate FSRS minute repeats, ungraded cross-session exposure, offline clean launcher and release privacy/archive rollback. All test databases are temporary and separate from personal progress.

`full-corpus-update.json` records actual original-corpus persistence, backup/restore and fresh-process replacement using production services and real FSRS. `questions-browser/validation.json` records the new 126 question controls at 1100 and 390 pixels, including keyboard, mobile, print restoration and a multiline/table/figure pressure fixture. `practice-rendering.json` and `publish/` record genuine MathReact compilation; compilation is separate from a final browser interaction check.

The final actual Chrome checks passed:

| Check | Actual result | Evidence |
|---|---|---|
| Supplied disclosure component | 252 toggle cycles across all 126 questions at desktop/mobile widths, keyboard, hover, shared container, touch and print restoration | `quality/v2.1/questions-browser/validation.json` |
| Nine-page HTTP regression | All pages, all 126 four-state mark cycles, independent disclosures, navigation, formula copy, fresh-profile persistence, retries, stale tabs and reviews | `quality/v2.1/legacy-browser/acceptance.json` |
| Adaptive study flow | Nine check groups covering resume, callout identity, objective checking, hints, feedback, lost acknowledgement, modes, keyboard and storage | `quality/v2.1/adaptive-ui/result.json` |
| Complete new fragment bank | 879 fragments at both 1100 and 390 pixels, 1,758 render checks, no broken images, math errors, global overflow or reduced display-math scale | `quality/v2.1/adaptive-fragments/result.json` |
| Original corpus updates | Eight stages with all 409 original items, real FSRS, metadata/content changes, replacement and restoration | `quality/v2.1/full-corpus-update.json` |
| Populated adaptive restore | All 17 tables preserved exactly, including eight populated adaptive tables; fresh-process resume, pending answer and exact UUID replay | `quality/v2.1/full-practice-restore.json` |

No external HTTP requests or browser-based progress storage were observed during the study-flow tests. The original six source documents and original 409-item corpus remain unchanged. Desktop and mobile screenshots were inspected for the supplied question layout and compact study interface.

Historical files under `quality/v1-baseline/` and `quality/v2/` remain provenance, not substituted current passes. The previous top-level report is preserved as `quality/v2/VALIDATION_historical.md`. Resolved compiler, fixture and state-transition findings are recorded in `quality/v2.1/resolved-validation-findings.md`; earlier failed attempts are retained separately.

## Public packaging and local activation

The release packager reads only the current 2.1 gate ledger. It refuses an older or incomplete ledger, missing evidence, personal databases, disguised SQLite data, symlinks, credential-like files and unreviewed nested archives. It excludes raw PDFs, the private full-text course extraction, private implementation requests, runtime archives, build environments, backups, exports and private Git history.

The public tree retains editable canonical content, generated pages, application sources, locked wheels, notices and portable tests. No builder depends on the excluded `authoring/official-course.txt`. Rebuilding mathematical output still requires the separately authorized genuine MathReact runtime; studying the delivered pages does not.

`MANIFEST.json` and `MANIFEST.sha256` describe the actual package members, excluding themselves to avoid self-reference. Packaging verifies a preliminary archive and a final archive after A15 is finalized, checking safe paths, member uniqueness, CRCs, lengths and SHA-256. Its external verification receipt explicitly does not claim installation or publication. No new blanket license is assigned to the course or MathReact components; existing notices and permissions remain in effect.

**Separate delivery postconditions:** native staging and activation with personal-data preservation, installed HTTP/browser smoke checks, and publication of a fresh public Git tree. Their observed receipts supplement these candidate checks; no personal record values are published. Download, offline setup, data location, backup, restore and rollback instructions are in `README.md` and `docs/INSTALL_AND_UPDATE.md`.

## Observed native installation

The packaged release passed a fresh offline installation, the complete Python suite and the adaptive HTTP browser flow on the authorized Linux device. All 531 candidate manifest files were verified, and all 81 application/content files in the critical comparison matched the tested staging copy.

The previous application was retained and the personal database was backed up coherently. Schema 1 was upgraded to schema 2. All nine original personal-data tables remained exactly equal before and after the upgrade. A final installed-browser smoke check used only GET requests, opened and closed a TD correction without grading, and observed no errors or external requests. Its public receipt contains no personal record values.

Evidence: `quality/v2.1/native-stage-validation.json` and `quality/v2.1/native-installation.json`. The public GitHub transport check and final downloadable-archive digest are recorded separately at release delivery. Documentation and receipts added after activation do not change the tested application code or content.
