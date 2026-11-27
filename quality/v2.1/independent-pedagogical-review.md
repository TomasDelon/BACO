# Independent pedagogical review, BACO 2.1

Reviewed on 27 November 2026 by the question-component agent, separately from the content author.

**Result: passed after corrections.** All 120 new activities and all 126 canonical-question hint packs were read and checked. Every numerical answer vector and multiple-choice key was independently verified. No unresolved mathematical finding remains in this reviewed revision.

## Evidence and scope

| Check | Actual result |
|---|---|
| Activity solutions reconstructed | 120 of 120 across 24 modules |
| Objective keys independently checked | 29 numerical vectors and 23 choice keys, all 52 passed |
| Hint packs compared to exact canonical fronts and solutions | 126 of 126, comprising 378 progressive hints |
| Exact source references resolved and hash-checked | 243 unique references |
| Intrinsic-complexity rationales | 120 distinct, item-specific rationales reviewed |
| Explicit numeric input targets | Present for all 29 numeric activities |
| Canonical preservation | Course, all five TD JSON sources, original catalog and original questions remain byte-identical to the installed baseline |
| Reused figures | Three original SVGs, visually inspected, appearing only in answers |

The review did not rely on the author-reviewed flags. It compared the source statements and exact assumptions, reconstructed each result, and then checked the final corrected files. The JSON companion contains one independent mathematical note for every activity and one source-matching note for every question hint pack, with their individual semantic hashes.

## Corrections verified

| Area | Finding and verified repair |
|---|---|
| A01: French learner text | Four matrix-calculus rubrics were in English. Translate the learner-visible rubrics into French. |
| A02: Standalone dual convention | Four dual exercises relied on an omitted or relative sign convention. State the >=0 convention in every independently presented front. |
| A03: Dual source fidelity | General cone course anchors did not contain the actual dual definition. Add the exact TD2 exercise 12 definition and relevant correction references. |
| A04: Step optimization objective | The best constant step did not specify the minimized contraction quantity. Explicitly minimize the worst-case spectral contraction factor and cite TD5 exercise 4. |
| A05: Ambient spaces | The affine-system and abstract separation tasks omitted dimensions in standalone form. Supply A, b, p dimensions and C subset of R^n where required. |
| A06: Prerequisite order | An early convex-set example invoked a later Hessian/epigraph criterion. Replace it with the direct reciprocal convex-combination identity. |
| A07: Exact theorem support | Several derivative, strictness, extended-value and lower-limit arguments needed more precise theorem anchors. Add exact course/TD source refs and module prerequisite dependencies without modifying the original catalog. |
| A08: Affine-image logical strength | The explanation could be read as claiming affine maps are necessary to preserve convexity. State the theorem guarantees preservation for affine maps and does not apply to arbitrary maps. |
| A09: Student mathematical typography | Early hint packs contained raw mathematical notation outside math delimiters. Render nontrivial notation as standard inline LaTeX without changing its meaning. |
| H01: Rank wording | A warning conflated column rank with full column rank. Name the actual mistaken dimension k versus the required row rank n. |
| H02: Ball boundary | The Apollonius hint spoke of ball interior/exterior without the retained equality boundary. Name a closed ball or the exterior of an open ball, with boundary included. |
| H03: Scalar restriction | The n-dimensional integral hint wrote h=f-ell but then used one-dimensional intervals. Define the scalar restriction phi(s)=f(u+s(v-u)), then h=phi-ell. |
| H04: Compactness conclusion | A hint said a minimizing sequence has a limit. Use a convergent subsequence and the lower-semicontinuity inequality. |
| H05: Exercise notation | The polynomial p was called f in its second hint pack. Use the same symbol p as the canonical exercise. |
| H06: Efficient proof guidance | The final composite-optimality hint named an unclear alternative to the mean-value theorem. Give the mean-value theorem on the scalar segment restriction directly. |

## Pedagogical decisions checked

Each of the 24 modules has a worked example, a guided task, two independent variants and a transfer task. The new bank separates the task statement from its answer, gives explicit input quantities where a numeric vector is expected, and preserves full proof rubrics when the automatic check only concerns a final value.

The independent review specifically checked recurring mathematical risks: affine maps versus arbitrary images, positive-semidefinite versus positive-definite forms, open versus closed boundaries, strict versus strong convexity, uniqueness versus existence, a fixed strong-convexity modulus versus some positive modulus, sign conventions for cone duals, derivatives at image points in the chain rule, zero-gradient stopping in exact line search, and eigenmode convergence for every initialization.

The 378 hints progress from a relevant course idea, through the useful transformation, to the decisive step. They preserve the exact exercise hypotheses and do not introduce a method that contradicts the original solution. The review corrected a missing scalar segment restriction in an n-dimensional integral argument and a compactness statement that needed a convergent subsequence.

The three figures were rendered directly from the unchanged SVG bytes and inspected: the convex-hull triangle accurately marks its barycenter, the square/disk comparison distinguishes extreme boundary points from non-extreme points, and the projection figure uses the same exterior point x, projection p and normal x-p as the separation example. Their answer-only placement prevents a diagram from disclosing the result before retrieval.

## What this pass establishes

The numeric checker verifies the requested final numbers, and the choice checker verifies the selected option. Neither establishes that a learner produced a valid proof. The interface therefore keeps comparison with the correction and learner assessment of reasoning. Complexity ratings and time estimates are authored judgments, not empirical guarantees derived from The Math Academy Way.

Browser behavior is separate from this mathematical review. The parent agent reports that the actual remote Chrome question-component suite passed 252 individual toggle cycles over five TD pages at desktop and mobile widths, including keyboard, hover, shared-border geometry and print-state restoration. Its browser receipt and screenshots are collected separately.

## Reviewed file hashes

| File | SHA-256 |
|---|---|
| `content/learning/paths.json` | `88f9d268964fae1fa33eec55f87f6da0b4e103fb8e5be7cf5423c61f942a3833` |
| `content/learning/hints.json` | `9400b6cb3dd3efc522fad5f5cc7b6b86a9cf2c0174a7627a26b3205b0ccb31ab` |
| `authoring/adaptive/modules.py` | `e58965a8461287528525a077a85f9032c2f96174e28d586f6a8248b367c391bf` |
| `authoring/adaptive/hints.py` | `1c5165693c973c128e4eff84662f2c837550722e735e1cd6b967a781d496c8c8` |
| `authoring/adaptive/metadata.py` | `74b981c6ac22b00fd94579de084589526a472c1bbfc3128343d0df6952404df9` |
| `authoring/adaptive/build.py` | `3bd4e146e7b1177f29ed591ea2e1cdcedf0c70c59e0f432beebf3c4bd8191973` |

A later change to these mathematical sources requires checking the changed items again. This receipt should not be interpreted as approval of future content that has a different hash.
