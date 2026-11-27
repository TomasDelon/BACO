# BACO V2 learning content: author review

## Scope and status

The complete candidate bank contains **283 permanent cards**: **183 recall** and **100 comprehension**. There are **161 knowledge nodes**, including **154 BACO statements or methods** and **7 explicitly external foundations**, plus **24 observable competencies** and **334 direct prerequisite edges**. Every original top-level occurrence is accounted for: **260 course callouts, 33 TD reminders, and 52 TD corrections**. Recursive inspection also found **4 warning callouts nested inside corrections**; their additional mappings are separate from the contract's top-level count of 345.

This is an **author review**, not an independent mathematical certification. The separate exercise-mapping agent independently reviewed all 283 final cards, including the actual canonical answer spans for recall, and approved the final 40 deltas. The item-level result is recorded in `v2/independent-card-review.json`; this author report remains explicitly separate from that independent evidence. The root coordinator owns final acceptance, compilation and the identity registry. Structural validation has passed all source, identity, DAG, complexity and coverage checks up to the deliberately absent initial release registry. No authoring operation has modified a personal learning database.

## What was authored

The 147 structural course callouts consist of 53 definitions, 93 theorem/proposition/corollary/lemma statements and one algorithm. Each has a targeted recall prompt. Twenty-nine additional atomic prompts separate distinct objectives inside compound source callouts, including Taylor variants, strict convexity, the quantitative gradient bounds and projection properties. Their answers reference exact canonical blocks or child spans. Seven TD formulations or operational methods retain their own identities because they contain information or hypotheses not safely identical to a single existing course statement.

The 100 comprehension questions ask for a decisive choice, a short reconstruction, a counterexample, a hypothesis check or an interpretation. Examples include finding the scalar displacement of a hyperplane projection from the course characterization, normalizing weights in a convex combination, choosing the two instances of a projection inequality, distinguishing a nonattained infimum from escape to infinity, and explaining why a maximum-at-vertices statement does not solve minimization. Proofs are not copied into long recall tasks. All 113 course proof/example/warning occurrences are related to relevant comprehension objectives.

Every card has an immutable namespaced ID, revision, active status, target knowledge, competencies, direct prerequisites, an integer intrinsic complexity, a specific rationale, source references, grading criteria and author-review metadata. Comprehension cards additionally include their pedagogical purpose and expected reasoning. Runtime presentation is French. Fronts contain no source title or hidden answer metadata in their authored blocks.

## Source fidelity and deduplication

The authoritative source remains the approved `content/cours.json` and `content/td1.json` through `content/td5.json`. None was rewritten. Recall backs use references, not a second manually maintained theorem. Original PDF pages are recorded where the existing course source ledger supplies them. Every reference has an anchor and checksum; exact child pointers and paragraph slices are used where an atomic answer requires a smaller source span.

A final span review removed dangling source prose such as an isolated “En particulier,” and restored the displayed gradient inequality alongside the sentence defining its strict version. This changed which complete source sentences are selected, without changing those sentences or formulas.

All 33 reminder mappings have specific deduplication explanations. The mapping distinguishes semantic equivalence, an explicit specialization and a genuinely distinct formulation. For example:

- TD1's chain rule is the same composition rule with renamed functions and unchanged matrix order.
- TD2's cone reminder combines both the cone definition and its addition criterion, so it maps to both knowledge targets.
- TD3's strict-convexity reminder maps specifically to the atomic strict-convexity card, rather than to every card sharing the larger course callout.
- TD4's Hessian reminder maps to both sufficient extremum tests and relevant comprehension of the indefinite and inconclusive singular cases.
- TD5's inverse quadratic-form expression is retained as a dedicated operational statement instead of silently treating it as the spectral decomposition theorem alone.

The seven external nodes identify genuinely assumed linear algebra or calculus, not fabricated BACO sections. They carry `external: true`, an explicit description and usage references that are clearly distinguished from a canonical statement. In particular, orthogonal-complement identities support the affine-projection calculation; they are not falsely made a prerequisite of the general projection theorem.

## Pedagogical decisions

The consulted Math Academy Way material is the supplied working draft dated 13 August 2026, particularly PDF pages 74, 75, 219, 285, 299 and 300. The adaptations are concrete: explicit prerequisites, smaller learning objectives, a visible first step, retrieval before correction, and remediation targeted to the failed concept. The book's discussion of targeted remediation also states limitations of the direct evidence. BACO's categories and scheduling numbers are design decisions, not claims that this book specifies FSRS or proves individualized retention guarantees.

Complexity describes the actual retrieval or reasoning task. A long definition is not automatically difficult, and a short proof prompt is not automatically elementary. The bank intentionally concentrates on short tasks, mostly levels 1 to 3. The closed-image counterexample is level 4 because it requires separate checks of convexity, ambient closure and image geometry. There is no artificial quota requiring a level-5 memory card. Longer integrated work remains in the independently mapped exercise review bank.

Fronts state necessary domains, non-vacuity, differentiability and convexity rather than depending on a chapter heading that disappears during isolated review. Answers begin from the source fact needed for the task and explain the step that transforms it into the requested conclusion. A proposed formula is not introduced as if it were an unexplained starting assumption. Logical equivalence is used only when both directions are valid.

## Pressure cases and actual checks

`content-pressure-review.md` and `content-pressure-math-review.json` preserve 18 concrete defective artifacts, the detected error and the corrected strategy. These are explicit author judgments, not automatic mathematical tests. They include missing projection hypotheses, a false strict-to-strong converse, merged nested subquestions, title-based deduplication, answer leakage, a false stationary-to-global claim, an overbroad recall task, an unexplained projection formula, a false Hessian equivalence and missing complexity review.

`authoring/check_content_pressure.py` executed six negative structural fixtures on temporary copies of the full candidate content. The validator rejected stale source checksums, an unversioned semantic edit, an unreviewed complexity value, an out-of-range complexity, an invented prerequisite and a dependency cycle. The receipts are in `content-pressure-structural.json`. The release registry and source files were not changed by these tests.

Six real production scheduler/backend tests were also executed successfully, with their output in `content-pressure-runtime.txt`. They cover the first Easy ceiling at every complexity, same-day/early successes, failure after several successes, metadata-only policy changes, semantic revision with history preservation, and rejection of undocumented semantic/identity changes. These establish the tested software behavior, not the mathematical correctness of card prose.

## Reproducible authoring inputs

The builder `authoring/build_learning_content.py` assembles the curated corpus. It does not generate questions at runtime or synthesize a question from every paragraph. Its inputs are `recall-specs.txt`, `recall_splits.py`, `understanding_specs.py` and `learning_prerequisites.py`. The source inventory and the separate independent review ledger remain available for inspection.

The `baco-learning-content` skill was created in the actual personal skill checkout, validated with the canonical skill-creator tool, loaded before bulk authoring, committed and pushed. An identical release copy is packaged under `skills/baco-learning-content`. Its pressure-case reference explicitly distinguishes mathematical judgment, content validation and persistent-state tests.

## Remaining release work at this snapshot

All independent review findings have been applied in a coordinated batch, and the reviewer has approved the exact final deltas. Forty items were changed or added, including 14 recall complexity calibrations and one new atomic cluster-values prompt. The three measured mobile overflow chains are now genuine aligned equation blocks. The before/after ledger is `content-review-repairs.json`. The coordinator can now register the final semantic hashes and complete the genuine MathReact compilation. The card bank and catalog are frozen for that integration. This report does not claim a completed render pass or local installation; those are separate application gates.

## Independent use of the final authoring skill

A separate agent applied the skill to three raw draft/source fixtures without receiving expected diagnoses. The result is `skill-forward-result.md`, and the original input and evaluation are preserved alongside it. This was an independent fixture-authoring pass by an existing project agent, not a fresh-thread blind experiment. It produced five coherent cards and one derived exercise, fixed the false converse, removed an answer-bearing title, restored inherited assumptions and calibrated complexity by the actual task. It also discovered a missing linked foundations reference in the installed skill. That reference was restored from the approved source, then the agent read it and confirmed the authored mathematics required no further substantive changes. The original failure is preserved in the report. These fixture items were not inserted into the frozen study bank.
