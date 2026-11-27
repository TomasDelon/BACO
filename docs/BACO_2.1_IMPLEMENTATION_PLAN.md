# BACO 2.1.0 implementation plan

Scope approved by Tomas on 27 November 2026: apply the supplied collapsible-question component, complete the previously proposed pedagogical improvements except personalized AI tutoring, validate the application, preserve local data and backups, and publish the finished project in a public GitHub repository with installation instructions.

## Product decisions before implementation

1. Preserve the six original MathReact course/TD sources, their complete text, formulas, tables, figures, fonts and stable identifiers. The question component changes only the statement/correction architecture. Its supplied CSS and disclosure code are the visual reference. Keep existing marking and source navigation working.
2. Keep one main action, **Commencer ma séance**, and the approved compact review layout. Study remains local, offline and immediate. Additional diagnosis, cumulative review and progress details are optional and collapsed from the home page. No runtime AI or AI account is introduced.
3. Add permanent authored content covering all 24 existing competencies: one worked example, one guided activity, two independent variants and one transfer activity per competency. Add three specific progressive hints to each of the 126 existing review questions. Store additions separately, with exact source references, stable IDs, complexity, reasoning and success criteria.
4. Reuse the real MathReact compiler for new mathematics. Preserve the existing 409 compiled items byte for byte. New exercises are checked independently and their source coverage is reported. Rendering checks do not establish mathematical correctness.
5. Add a persisted study-session coordinator and learner evidence alongside the existing FSRS/exercise scheduler. Keep the original 15-new-card daily admission policy, complexity parameters, marks and review history. Bound daily sessions and interleave due retrieval, appropriate new practice and cumulative checks. Resume the same session after a restart.
6. Distinguish example viewing, assisted performance, independent self-assessment and objectively checked short answers. Progress is a transparent heuristic from recorded performance, not a scientifically validated mastery probability. An error routes to a relevant prerequisite or worked/guided step. Prerequisite edges do not grant automatic credit.
7. Offer a short optional diagnostic and cumulative mixed checks. Introduce new material from the reachable competency frontier, respecting explicit prerequisites and uncertainty. Track baseline independence separately from later spaced consolidation; do not demand perfect automaticity before all progression.
8. Add optional content feedback and local quality summaries. A personal error is not automatically a content defect. Repeated difficulty and explicit content reports are separate signals, with counts and enough context to review the actual question.
9. Keep persistent learning data outside the repository. Use additive transactional migration, coherent database backups, strict mutation validation, idempotent requests and stale-session protection. Preserve the prior application and database before installation. Publish only application/content/test/documentation files.

## Parallel implementation ownership

- Question integration: supplied component, semantic pairing, source-preservation and interaction tests.
- Pedagogy: authored practice bank, progressive hints, coverage and mathematical review.
- Backend: additive data model, session planner, progress, diagnostics, remediation, cumulative checks and tests.
- Integration: MathReact compilation, compact study interface, independent review, end-to-end verification, installation and GitHub release.

## Acceptance checks

1. All original mathematical source hashes and 409 existing fragment records preserved.
2. Every original exercise statement/correction and all 126 stable review identities survive question conversion.
3. All corrections start closed; independent toggles, keyboard focus, multiline/subquestions, figures/tables and print/restore work.
4. Supplied hover, chevron, shared border and equal content width verified on desktop and mobile in a real browser.
5. Complete 24-competency practice coverage and 126 targeted hint sets, with valid source references and independently reviewed answers.
6. All new mathematics compiled by the real MathReact engine and checked at desktop/mobile widths, without changing existing typography.
7. Legacy unit/API/scheduling/content tests pass; original scheduling policies remain unchanged.
8. Migration, backup/restore, invalid input, retry/idempotency and stale-tab behavior tested with isolated data.
9. Worked viewing and assisted answers cannot create independent mastery evidence; prerequisite mastery is never inferred automatically.
10. Diagnostic, new learning, remediation and cumulative sessions operate from the same study interface.
11. Session progress and pending work survive reload/restart, with no browser-based progress storage.
12. Real-browser study flow exercises numeric checking, self-rated proof, hints, retries, mixed review and completion.
13. Public package contains no personal database, credentials, tokens, personal notes or test learner state.
14. Separate local candidate validated before activation, coherent backup retained, final live version and data integrity verified.
15. Public repository and downloadable release verified, with concise French and English installation instructions and honest limitations.

## Evidence and limitations

The Math Academy Way motivates retrieval, meaningful subgoals, interleaving, prerequisite repair and cumulative review. The application's learning and scheduling heuristics remain BACO policies. Self-rated proof quality is not automatically verified, and no learning-effectiveness claim follows from software tests. Validation reports distinguish inherited evidence from checks rerun for 2.1.0.
