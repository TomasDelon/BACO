# Independent mathematical review: BACO course

## Verdict

**Pass.** All 146 numbered results from the official 85-page course are represented. The complete authored mathematical text and all 56 proof blocks were independently read. No incorrect substantive theorem, invalid proof, or circular argument was found. Three precision issues were reported to the author and corrected; their final replacements have been checked.

This review is independent of the course author. It concerns mathematical content and source coverage. Rendering, responsive figures and browser controls remain separate publishing checks.

## Evidence and scope

- Official source: `recovered/[26-27] Bases d'analyse convexe et optimisation/Cours/lectures_temp.pdf`, dated 16 November 2026.
- Authored document: `content/cours.json`.
- Source tracking: `audit/cours-source-ledger.json`.
- All numbered original statements were read from `extracted/lectures_temp.txt` and compared with their authored blocks. The raw statement extraction contains three references to earlier theorems in addition to the 146 unique statements; these references are not missing or duplicate results.
- Selected original PDF pages were visually inspected independently, including the norm definition, extreme-point examples, finite-family convexity operations and final projected-gradient characterization. Further chapter 3 source pages had already been visually inspected for the independent TD3 work.
- A complete machine-readable coverage receipt, exact hashes, all source-to-block identifiers and the proof inventory are in `audit/independent-cours.json`.

| Source category | Expected | Present and reviewed |
|---|---:|---:|
| Definitions D1 to D53 | 53 | 53 |
| Theorems T1 to T56 | 56 | 56 |
| Propositions P1 to P26 | 26 | 26 |
| Corollaries C1 to C8 | 8 | 8 |
| Lemmas L1 to L3 | 3 | 3 |
| **Total** | **146** | **146** |

All corresponding IDs are unique. There are 56 authored proof blocks. The document contains additional examples and warnings, which were read with the proofs but are not counted as numbered source results.

## Findings resolved before approval

### Finite sums and maxima, T28

The initial compact wording left the index set implicit. The final statement specifies `i=1,...,m` with `m>=1` and displays a finite sum and finite maximum. This preserves the original finite-family hypothesis and avoids suggesting that an arbitrary infinite sum or a nonattained maximum is automatically a real-valued convex function.

### Projection fixed-point characterization, P26

The final statement explicitly says that C is nonempty, closed and convex. Those hypotheses had previously been inherited from an earlier section. They now remain visible when the callout is read alone. The smoothness hypothesis is correctly stated on an open neighbourhood U containing C.

### Bistochastic matrix example

The final example defines bistochastic matrices by nonnegative entries and row and column sums equal to one. This makes the Birkhoff-von Neumann example understandable without assuming a term not yet defined on the page.

The norm definition, closed-set sequential characterization, affine-independence definition and extreme-point definition were also checked for unambiguous quantifier scope. Their final formulations are correct.

## Mathematical review by chapter

### Chapter 1: foundations

The norm, topology and compactness statements have the correct finite-dimensional scope. Differential, Jacobian and Hessian conventions are consistent. The distinction between existence of partial derivatives and differentiability is retained. The use of a C2 hypothesis makes the Hessian symmetry and Jacobian-of-gradient formulations compatible.

The Rayleigh quotient and operator norm statements use symmetric matrices where required. Positive definiteness uses positive eigenvalues, and positive semidefiniteness uses nonnegative eigenvalues. The principal-minor criterion is correctly distinguished from the positive-definite leading-principal-minor criterion. The liminf/limsup rules exclude undefined extended-real sums and preserve the correct inequality directions.

The authored Cauchy-Schwarz and Rayleigh proofs were checked, including the zero-vector case and orthogonal diagonalization.

### Chapter 2: convex sets

Convexity under intersection, affine image and inverse image is correctly scoped. Convex-hull minimality, finite convex combinations and Caratheodory's coefficient-elimination argument preserve nonnegative coefficients and total weight one. The compact-hull proof uses a compact finite product and simplex, with Caratheodory providing the fixed number of terms.

Closure, interior and segment arguments use the required nonempty-interior hypothesis. The lower-dimensional limitation is retained. Cone conventions are handled carefully: the empty cone is allowed by the source, while `cone(empty)={0}` is a separate convention. The smallest-convex-cone characterization is therefore stated for a nonempty generating set.

Extreme-point criteria, midpoint reductions, indispensable finite generators and the compact farthest-point argument are valid. The square, diamond, simplex and strictly convex norm-ball descriptions are mathematically consistent. The nonexposed extreme-point example and the matrix examples are correct. Minkowski's compact convex-hull theorem is identified as an admitted source result, and the linear optimization consequence uses that result without circularity.

### Chapter 3: convex functions

The finite-valued convexity and strict convexity definitions have the correct quantifiers and parameter ranges. Jensen, finite sums and maxima, affine composition, and increasing convex composition preserve their hypotheses. Partial minimization explicitly assumes a nonempty auxiliary domain and finite resulting values; its epsilon-minimizer proof does not assume an infimum is attained.

The first-order, gradient-monotonicity and Hessian criteria require the appropriate open convex domain. Strict convexity is not equated with a positive definite Hessian everywhere. Strong convexity includes a positive parameter and the correct one-half factors. The local continuity estimate is valid, as is the one-sided directional derivative formula at an interior point.

Quasiconvexity is correctly separated from convexity. Extended-real convexity is defined through epigraphs where arithmetic could otherwise be undefined. The empty supremum is explicitly handled as the constant minus-infinity function, with the full epigraph as an empty intersection. The lower-semicontinuity, closed-epigraph and closed-sublevel characterizations are correct.

The maximum principles use compactness, continuity or an interior maximizer exactly where needed. Arithmetic-geometric mean handles zero weights through an explicit convention. Young, Holder and Minkowski retain exponent restrictions, zero-vector cases and endpoint cases. The Minkowski argument does not assume the triangle inequality that it is proving.

### Chapter 4: optimization and projection

Local and global extrema, Fermat stationarity and the second-order conditions have the required interior and differentiability hypotheses. The saddle-point sufficient condition uses an indefinite Hessian, not merely a singular one. The displayed polynomial example has the stated critical points and Hessian classifications.

Existence proofs use closedness, coercivity and finite-dimensional compactness. The lower-semicontinuous extended-real version also uses properness, so the attained value cannot be minus infinity. Local minima of a convex function are global, strict convexity gives at most one minimizer, and the strong-convexity existence result includes a nonempty closed convex feasible set.

Constrained stationarity uses the correct one-sided feasible derivative. The descent estimate and the quantitative strong-convexity bounds have the correct constants, including `1/(2 mu)`, `1/(2 L)` and `1/mu`. The optimal-face identity has the correct extremal-point direction in both implications.

The Euclidean projection arguments use nonempty closed convex sets. The variational inequality, firm nonexpansiveness and fixed-point characterization have the correct signs. The final projected-gradient recurrence follows from the fixed-point identity. It makes no unsupported convergence claim beyond the scope of the supplied source.

## Source conventions and remaining scope limits

The course writes B(a,r) for a closed ball, while the original TD2 uses B(a,r) for an open ball and B_f(a,r) for a closed ball. Both authored pages preserve their respective sources. This is a cross-source notation difference, not a false theorem.

The course is an original compact presentation of every numbered source result. It does not claim to reproduce every unnumbered remark, example or redundant proof. Results admitted by the official source remain explicitly admitted. Visual geometry, responsive layout and interaction checks are reported separately by the publishing owner.

## Post-review typography correction

The final `cours-d21` segment formula inserts empty TeX groups before the square brackets at the beginning of aligned rows. This prevents TeX from reading `[x,y)` as an optional row-spacing argument. The four segment definitions and their endpoint conditions are unchanged. The corrected source expression was independently re-read. The updated document hash is recorded in the JSON receipt.

## Final callout title cleanup verified

The final frozen source removes redundant generic titles from 39 example callouts, 18 warning callouts and 56 proof callouts. The renderer still supplies the canonical labels. The only other change is the title of `cours-t25`, from “Théorème de Minkowski” to “Représentation de Minkowski”.

These are exactly 114 title-field changes. To verify that no mathematical text changed, the reviewer restored those titles in a copy of the final JSON and serialized it identically. The reconstructed file matches the exact previously-reviewed SHA-256 `97bd28e07a45425d20bd241abf2b2f96583d50e0fd1a45b9f9763e1894642936`. Thus all mathematical children and other document fields remain unchanged. The verification receipt lists every changed ID in `audit/cours-title-delta-verification.json`.

The final frozen document SHA-256 is `eeb0bc6869c8f3947cd6d70a4278cc075ce182db9ab74b936ef784b21a058b77`. The independent mathematical verdict remains **PASS**, with the typography notes resolved.
