# Compact question corrections

## Provenance and scope

This integration reuses the user-supplied **MathReact Questions Repliables Kit**,
extracted from the approved TP1 v11 component. Its README is retained as
`QUESTION_KIT_README.md`. `assets/questions.css` is an unchanged copy of the
supplied stylesheet. The demo's reading stylesheet and fictitious questions are
not included in BACO.

The architecture changes only the placement and disclosure of existing
MathReact statements and corrections. The six canonical `content/*.json`
sources, original mathematics, fonts, semantic callouts, figures and stable
learning identities are preserved.

## Per-question boundaries

| Document | Exercises | Independent corrections |
| --- | ---: | ---: |
| TD 1 | 6 | 17 |
| TD 2 | 12 | 22 |
| TD 3 | 17 | 30 |
| TD 4 | 13 | 41 |
| TD 5 | 4 | 16 |
| Total | 52 | 126 |

The reviewed `statement_spans`, `correction_spans` and `back_context_spans` in
`content/learning/questions.json` define every boundary. Shared problem context
remains visible outside the questions. Five shared proof-introduction
paragraphs are reused unchanged where needed by independent answers. Existing
back-context references to earlier calculations are likewise reused unchanged.
These copies preserve the scope of the displayed proof without inventing new
steps.

TD 4, exercise 12, question (4) contains three inline subquestions in one source
paragraph. The integration divides its existing child nodes at the three stable
mark slots, according to the already reviewed source slices. Its parent prompt
stays outside the three independent controls. Exact concatenation of the four
original inner-HTML segments is checked before writing.

One reviewed TD 5 premise is a sentence slice of an earlier calculation. Its
already compiled MathReact fragment is reused. Repeated SVG premises get
namespaced glyph IDs and local references; their paths, formula content and
appearance remain unchanged.

## Interaction

All 126 corrections are closed in the delivered HTML. Only the right-hand
chevron opens an individual correction; statement text remains selectable.
Opening a question exposes one shared rounded container, with equal left/right
insets for question and correction. Each correction is independent, including
the three TD 4 subquestions.

The supplied hover, touch-target, keyboard, reduced-motion and print behavior
is retained. A small runtime adaptation gives each control an unambiguous
French label containing its exercise and question number, and preserves the
existing global **Tout afficher / Tout masquer** control. One print-state owner
opens all corrections for printing and restores precisely the previous state.

`assets/questions-adapter.css` has one necessary BACO accommodation: existing
learning dots extend into the left gutter. It keeps that gutter reachable and
rounds the component's two surfaces without clipping the dots. This does not
introduce indentation between the statement and its correction. Long equations,
tables and figures retain their existing local horizontal scrolling.

## Build

After the existing MathReact compilation, study enhancement and learning-control
integration, run:

```sh
python3 scripts/build_questions.py
python3 scripts/check.py
```

The transformer uses a standard-library lossless HTML parser. It records exact
source offsets and moves already compiled blocks, instead of serializing or
re-typesetting their mathematics. It reconciles all root and correction blocks
against the canonical JSON before writing. It preserves the original MathReact
figure/hydration bundle and removes only the obsolete exercise-wide study
controller. Thus it performs no mutation of React-managed figure children at
runtime. Re-running it on integrated pages verifies the expected question count
and makes no changes.

The structural receipt is `quality/questions/integration.json`. Its hashes
describe the architectural integration stage. The release manifest describes
the final application after other build stages.

## Browser acceptance

Run with the actual MathReact runtime and a real Chrome/Chromium executable:

```sh
MATHREACT_RUNTIME=/path/to/MathReact \
MATHREACT_CHROMIUM=/path/to/chrome \
node tests/questions.cjs
```

The suite reads the actual delivered file URLs and cannot write personal
learning data. It checks all 126 independent controls at desktop and mobile
widths, hover geometry, shared widths and insets, keyboard activation, mobile
touch targets, multiple simultaneously open answers, global controls, print
restoration, source mark identities, local overflow, runtime errors and external
requests. A separate pressure fixture places an actual compiled BACO figure and
formula alongside multiline text and a table inside the same component.

The browser receipt, when the suite has actually completed, is
`quality/questions/browser/validation.json`. The demo ZIP's validation record
is not evidence of BACO integration acceptance.
