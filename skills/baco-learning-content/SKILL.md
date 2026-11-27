---
name: baco-learning-content
description: Author and audit BACO recall cards, comprehension questions, stable knowledge and competency graphs, and semantic TD review units from the approved course and exercises. Use for BACO study-bank creation, coverage review, source changes, and intrinsic-complexity classification.
---

# BACO learning content

Read the current approved BACO specification, actual course and TD PDFs, existing source JSON, and the project's editorial standard before authoring. The V2 specification takes priority over V1 statements excluding flashcards or persistence. Preserve every approved source statement, correction, figure and stable identifier.

## Work from source

1. Freeze source hashes. Inventory every callout occurrence and every explicit exercise leaf, including nested labels. Identify source PDF pages and canonical JSON blocks. Do not infer a question boundary from a paragraph or regex alone.
2. Create knowledge identities for distinct mathematical statements. Merge equivalent reminders only after comparing hypotheses, quantifiers, conclusions and scope. Preserve non-equivalent additions as separate identities. Map proofs, examples and warnings to targeted understanding objectives, and corrections to review units.
3. Define competencies as observable mathematical actions. Add only direct prerequisite edges with a mathematical reason. Validate the directed acyclic graph. Mark genuinely external foundations explicitly. Do not equate related ideas with prerequisites.
4. Author the complete corpus. Every distinct definition, theorem, method, algorithm or notation needs meaningful recall coverage. Every major conceptual cluster and assessed competency needs targeted comprehension coverage. A count or generic paraphrase does not establish coverage.

## Write the question before the answer

Make each front self-contained, precise and answerable without its source title. State its domain and givens; ask one coherent task. Never reveal a target through titles, metadata, hints or a previous-result assumption. Separate inseparable subparts only when the new front preserves the original task. Use only a generic visible category before reveal.

For recall, reference the canonical source answer rather than maintaining another manually copied theorem. If a callout contains distinct claims, give each its own question and exact source span. Preserve every required hypothesis and conclusion. Read section-level assumptions as well as the callout: a theorem-recall back must include those assumptions even when the front asks the learner to recall them. Check scalar versus vector codomains. Do not extract a sentence with a missing antecedent, an unnamed inequality or a dangling transition; use complete exact spans. For understanding, write a permanent original question and concise justified answer. Test a converse, missing assumption, method choice, conceptual distinction, interpretation or transfer. Do not turn a long proof into a memory card.

Read `references/editorial-standard.md` and its source explanation in `references/pedagogical-foundations.md`. The latter preserves the V1.1 editorial history; the current V2 feature contract still takes priority. Construct reasoning from the relevant course definition or theorem, identify its specialization, announce a non-obvious subgoal, justify the transformations, and conclude. Then refine without removing reasoning. Keep short mathematics inline; use `aligned` for a genuine chain. Align operators and short right-side comments without parentheses. Use equality, implication and equivalence with their exact meanings. Fix existential witnesses once. Keep original question labels bold.

Require a decisive reason in every comprehension back. Check strict versus strong convexity, infimum versus minimum, existence versus uniqueness, and necessary versus sufficient optimality. Test counterexamples against every assumption. Preserve regularity, openness, convexity and nonemptiness when the invoked theorem needs them.

## Record complexity honestly

Classify the actual task, not its length or category. Record a short item-specific rationale:

| Level | Required reconstruction |
|---|---|
| 1 | One elementary fact or direct operation |
| 2 | A precise advanced fact or one main inference |
| 3 | A conceptual distinction, counterexample or short connected argument |
| 4 | Several linked inferences with method selection |
| 5 | A substantial independent argument with auxiliary constructions |

A short proof can be difficult; a long recall prompt can be easy. In the approved R2 rubric, stating an advanced characterization precisely is level 2 unless the actual prompt also demands a distinct explanation or reconstruction. Calibrate each card separately. Intrinsic complexity is content metadata, not the student's current correctness or FSRS difficulty. Preserve IDs and history when metadata changes. Exact retention targets and intervals belong to the current versioned application policy, not this skill. Never invent review attempts or prerequisite mastery.

## Validate separately

- Structural: unique stable IDs, resolvable spans, complete occurrence and leaf coverage, DAG, nonempty fronts/backs, valid source revisions, reviewed complexity and rationale.
- Mathematical: every answer independently reconstructed against its precise prompt and source; every theorem's assumptions checked; each edge justified. Label author self-review honestly. Seek a separate reviewer when available.
- Presentation: genuine MathReact source and compilation; prompt first, answer hidden, original components and figures, mobile and desktop readable. Rendering success is not a mathematical audit. When a measured mobile failure comes from a long inline chain, split that chain into a genuine aligned equation block with its introduction and conclusion preserved. Do not weaken overflow checks or alter the mathematical steps.

Exercise pressure cases in `references/pressure-cases.md`. Record rejected and repaired artifacts and reasons. Do not mark a gate passed merely because metadata says reviewed. If a source or necessary check is unavailable, retain verified work and report the exact blocker.

## Pedagogical basis

Use the supplied 13 August 2026 draft of Justin Skycak's *The Math Academy Way*: pp. 74-76 for precise prerequisites, pp. 219-220 for worked-example subgoals, pp. 251-264 for distributed practice, pp. 271-278 for discrimination through mixed practice, pp. 285-287 for retrieval and feedback, and pp. 299-301 for targeted remediation. These motivate design choices, not numerical scheduling guarantees. The BACO FSRS and exercise policies are not Math Academy HSRS. Do not infer mastery from exposure or automatically propagate successful reviews.
