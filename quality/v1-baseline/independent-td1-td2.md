# Independent mathematical review: TD1 and TD2

Reviewer: TD3 authoring agent, independent of the author of TD1 and TD2.

## Scope and evidence

Read every statement, reminder, and proof in `content/td1.json` and `content/td2.json`. Compared them with all original TD1 and TD2 PDF pages, rendered and inspected visually. Consulted the supplied course for the definitions of differentiability, symmetry, cone, and the relevant mathematical criteria. This review concerns source fidelity and mathematics. It does not certify browser behavior, pagination, or the final visual layout.

Result: no critical or major mathematical defect found in either page. Every exercise and original numbered subquestion is represented, in the original order.

## TD1

| Exercise | Checks and result |
|---|---|
| 1(1)–(2) | Linear and affine derivatives have the correct dimensions and row/column convention. |
| 1(3) | The nonsymmetric quadratic gradient is `(A+Aᵀ)x/2+b`; only the symmetric case simplifies to `Ax+b`. The remainder is quadratic in the perturbation. |
| 1(4) | The least-squares gradient is `2Aᵀ(Ax−b)`, with a valid remainder estimate. |
| 1(5) | The gradient formula is restricted to nonzero vectors; nondifferentiability at zero is shown by two one-sided directional quotients. |
| 1(6) | All weights and exponentials are differentiated correctly; the logarithm's argument is positive. |
| 1(7) | The ambient symmetric-matrix space and Frobenius product are specified. The determinant expansion yields the correct derivative `tr(X⁻¹H)` and gradient `X⁻¹`. |
| 2 | Chain rule evaluated at the correct intermediate point `(3,5)`; coefficients in the two derivatives are respectively 2 and 4. |
| 3 | Positive definiteness is correctly distinguished from entrywise positivity. Canonical basis vectors prove the diagonal claims and the mixed-sign countercriterion. |
| 4 | Symmetry is checked; the Gram matrix identity is correct; the rank criterion uses the kernel of `Aᵀ`; the block diagonal equivalence is proved in both directions. |
| 5 | Spectral factorization provides an invertible R with `RᵀR=M`. Positivity, separation, absolute homogeneity, and triangle inequality all follow correctly. |
| 6 | The spectral estimates include the zero vector, use nonnegative squared coordinates, and lead to a finite enclosing radius because the least eigenvalue is strictly positive. |

The general reminders preserve the relevant domains and hypotheses. Their equivalences are valid. All 6 original exercises are covered. No mathematical amendment requested.

## TD2

| Exercise | Checks and result |
|---|---|
| 1 | Line, open and closed balls, hyperplane and closed half-space proofs are valid. The strict-radius issue and endpoint weights are correctly handled. |
| 2 | Intersection, sum, and product proofs retain the correct spaces; the product belongs to R^(2n). |
| 3 | The same first coordinate is maintained in both representations of the partial sum. |
| 4 | Both inclusions are proved for sums and products of convex hulls. Product weights αᵢβⱼ have sum one. Empty sets and idempotence are handled. |
| 5 | Rational numbers give a valid counterexample without closedness. The induction over dyadic coefficients and closed-limit argument prove the positive result. |
| 6 | Cauchy-Schwarz gives a universal lower bound; the normal-direction displacement realizes it. The missing a≠0 condition is made explicit, and the degenerate case is described. |
| 7 | Squaring preserves the inequality for θ≥0. Half-space orientation, ball center, radius, θ=0, and the exterior-of-ball case θ>1 are all correct. The source interval mismatch is explained. |
| 8 | Strict positive definiteness is preserved by convex combinations, including endpoint weights. Closedness and approximation by A+I/k prove the closure equality. |
| 9 | The normal cone uses the correct nonpositive sign. The outside-C case uses the empty-cone convention allowed by the source definition. Closedness and convexity follow from intersection; conicity follows from homogeneity. |
| 10 | The gauge proof does not incorrectly assume closedness or attainment of its infimum. The interior/ boundedness bounds prove finiteness and separation, symmetry handles negative scalars, and approximate minimizers prove the triangle inequality. |
| 11 | Both convex-hull inclusions are correct; the representation with zero handles interior points. The extreme-point characterization checks all four vertices and excludes all other boundary and interior points. |
| 12 | Dual-cone sign convention is positive. Inclusion reverses correctly. The Lorentz-cone proof uses the appropriate testing vector; the ℓ1/ℓ∞ cone argument checks both directions and the required nonnegative final coordinate. |

All 12 original exercises are covered. The original numbered questions in exercises 1, 4, 8, and 12 are retained.

## Minor wording improvement

In TD2, correction 9, a half-space containing the origin is not automatically a cone. The proof's actual reason, the homogeneous linear inequality, is already given immediately afterward. Recommended wording: “Chaque ensemble de l’intersection est défini par une inégalité linéaire homogène : c’est un cône convexe fermé.” This removes a potentially misleading general inference without changing the proof.

No additional optional tests are needed to resolve a mathematical risk in this review. Rendering and integration checks remain the coordinator's responsibility.

## TD2 exercise 9 wording repair verified

The final correction now attributes the convex closed cone property to the homogeneous linear closed inequality defining each set in the intersection. This removes the earlier possible inference that merely containing the origin makes a halfspace a cone. Both the JSON source and rendered HTML were independently re-read. The proof, hypotheses and result are correct. The updated TD2 source SHA-256 is recorded in the JSON audit.
