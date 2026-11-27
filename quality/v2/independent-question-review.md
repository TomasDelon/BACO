# Independent review of BACO exercise review units

**Result:** 126 units passed the mathematical/context review; no unresolved blocking finding remains.

Reviewed questions SHA-256: `2d593605643905b20afdffb8b10a1b67497d9dafb58c37ce05ffff2a8c330d77`.
Registered questions SHA-256: `94c92b9333a59592979120b4973f1c020e6b7be4da30602f3db24adbb2fa5c65`.

Independently removed only the semantic_hash field from every current question record and serialized with the original formatting; the reconstructed complete-file SHA-256 exactly matches the independently reviewed and structurally validated file.

Read all 126 materialized fronts and backs against the canonical TD1-TD5 source JSON. Manually assessed mathematical reasoning, hypotheses, local notation, prior-result dependencies, active-answer exposure, unit boundaries and complexity rationale. Reviewed all authored contextual additions and the corrections made in response to independent findings.

## Evidence and limits

The source-span validator was independently inspected and rerun: 3697 assertions passed. It checks exact hashed source projections, complete original statement/correction coverage, all 126 stable leaf IDs, label occurrence anchors and an acyclic dependency graph. These mechanical checks support source fidelity; they do not replace the manual proof review.

- This is a reasoned mathematical and pedagogical review, not formal machine verification.
- The independent review uses canonical V1.1 TD JSON; the author separately established original-PDF leaf coverage.
- This report does not certify rendered layout, equation copy, accessibility, scheduling, persistence or the full 15 acceptance gates.
- Complexity is an editorial prior, not a measured student-specific difficulty.

## Findings corrected during review

- **F01**, td1:e1:q1, td1:e1:q4, td1:e1:q5: Implicit domains/dimensions were incomplete in isolated prompts. Explicit compatible vector/matrix domains added.
- **F02**, td2:e4:q4: Copied reciprocal-transition text preceded the direct inclusion and depended on locally missing variables. A separate back-context introduction defines the convex-combination variables without claiming the reciprocal step has started.
- **F03**, td3:e13: A naked slope inequality appeared before its variables and convexity hypotheses were introduced. The prior result is now a fully scoped statement using its own function h and a<u<b.
- **F04**, td3:e15:q2, td3:e15:q4: Imported criteria could read as unconditional inequalities. Source slices now preserve their iff clauses and regularity assumptions.
- **F05**, td3:e15:q6: The symbol g had incompatible meanings in shared and active contexts. A local-notation clarification explicitly rebinds g to the added convex function.
- **F06**, td3:e15:q7, td3:e15:q8: Inherited arbitrary C made the full-space conclusions false on some restricted domains. The active domain is explicitly Rn; the quadratic equivalence distinguishes existence of a modulus from a fixed modulus.
- **F07**, td4:e9, td4:e10: A recalled stationarity inequality did not scope the feasible set and function. An explicit definition now introduces f,C,x* and quantifies feasible x.
- **F08**, td3:e11: New weighted-AM-GM context allowed zero inputs and endpoint weights without specifying 0^0. The available prior result now uses lambda in (0,1), which suffices for Young.
- **F09**, td5:e3:q2: The recalled optimal-step quotient was shown without excluding the zero iterate. The front now applies it only before reaching the origin and states post-stop continuation.
- **F10**, td5:e2:q3:b, td5:e2:q3:c: A known previous error bound followed inherited Montrer que text as though it were an additional target. The bound is now a labeled prior-result addition; the bare inherited context copy was removed.

## Per-unit result

### TD 1

- **td1:e1:q1**, pass, complexity 2: Linear differential and Euclidean gradient are correctly identified; the fixed vector now has an explicit domain.
- **td1:e1:q2**, pass, complexity 2: Affine mapping dimensions and the Jacobian/differential relation are consistent.
- **td1:e1:q3**, pass, complexity 3: The quadratic differential accounts for both factors; the symmetric-matrix simplification is justified.
- **td1:e1:q4**, pass, complexity 3: The squared residual uses the transpose through the chain rule; rectangular A and b dimensions are now explicit.
- **td1:e1:q5**, pass, complexity 3: The norm derivative is restricted to nonzero x, and nondifferentiability at the origin is addressed. The recalled squared-norm gradient is a prior result, not the active answer.
- **td1:e1:q6**, pass, complexity 4: The log-sum-exp denominator is strictly positive and the gradient is the weighted sum of the input vectors. The recalled linear-gradient rule does not expose those weights.
- **td1:e1:q7**, pass, complexity 5: The log-determinant differential is taken on the positive-definite domain; the trace pairing and symmetric gradient are correctly distinguished.
- **td1:e2**, pass, complexity 3: The chain-rule calculation starts with the differential and converts to gradients with the correct transpose.
- **td1:e3:q1**, pass, complexity 3: The classification follows the symmetric spectral criterion; signs of the relevant eigenvalues are checked.
- **td1:e3:q2**, pass, complexity 2: The quadratic form is evaluated in the stated domain and gives the claimed positivity classification.
- **td1:e3:q3**, pass, complexity 3: The symmetry and eigenvalue-sign conditions used for the matrix classification are both retained.
- **td1:e4:q1**, pass, complexity 2: Nonnegative quadratic forms are added directly; the proof does not incorrectly infer definiteness from semidefiniteness.
- **td1:e4:q2**, pass, complexity 4: The Gram-matrix argument uses the squared norm and identifies the kernel/rank condition needed for strict positivity.
- **td1:e4:q3**, pass, complexity 3: The block-matrix quadratic form is evaluated with compatible vector dimensions and both directions are justified.
- **td1:e5**, pass, complexity 4: Positive definiteness gives an inner product and its norm; spectral bounds compare it with the Euclidean norm.
- **td1:e6:q1**, pass, complexity 3: Rayleigh bounds follow from an orthonormal eigenbasis, with the correct smallest/largest eigenvalues.
- **td1:e6:q2**, pass, complexity 2: A positive lower eigenvalue bounds the sublevel radius; the argument uses the required strict positivity.

### TD 2

- **td2:e1:q1**, pass, complexity 2: An affine combination of two points of the line stays on the line, with no restriction accidentally added to its parameter.
- **td2:e1:q2**, pass, complexity 3: The triangle inequality and positive homogeneity prove convexity of the norm ball, including endpoint weights.
- **td2:e1:q3**, pass, complexity 2: The affine equation is preserved by convex combinations, establishing hyperplane convexity.
- **td2:e1:q4**, pass, complexity 2: The affine inequality is preserved with nonnegative weights, establishing halfspace convexity.
- **td2:e2**, pass, complexity 3: Intersection, sum and Cartesian-product constructions each preserve convex combinations with the correct component witnesses.
- **td2:e3**, pass, complexity 4: The constrained partial sum is handled through compatible witnesses; the linking constraint is preserved under convex combinations.
- **td2:e4:q1**, pass, complexity 2: Inclusion of the generating sets induces inclusion of their finite convex combinations.
- **td2:e4:q2**, pass, complexity 4: Both inclusions for the convex hull of a sum are proved; product weights are nonnegative and sum to one.
- **td2:e4:q3**, pass, complexity 2: Convexity of the convex hull and containment of its generators justify idempotence.
- **td2:e4:q4**, pass, complexity 4: The product-hull proof supplies both inclusions and product weights. Added back context now introduces u,v and weights without a premature reciprocal transition.
- **td2:e5**, pass, complexity 5: Dyadic approximation proves midpoint convexity plus closedness implies convexity; the limit step uses closedness explicitly.
- **td2:e6**, pass, complexity 4: The hyperplane distance proof gives a lower bound and an attaining displacement. The a=0 case uses an explicit empty-set infimum convention.
- **td2:e7**, pass, complexity 5: The Apollonius inequality is expanded and completed to a square with sign-sensitive cases; theta>1 is an explicitly stated extension of the original definition.
- **td2:e8:q1**, pass, complexity 3: Nonnegative combinations of positive semidefinite matrices stay in the cone; symmetry and quadratic-form inequalities are retained.
- **td2:e8:q2**, pass, complexity 4: The limiting quadratic-form argument gives closedness, with strict/weak positivity cases distinguished.
- **td2:e9**, pass, complexity 3: Normal-cone membership is expressed by all supporting inequalities, and these are stable under nonnegative combinations.
- **td2:e10**, pass, complexity 5: The Minkowski functional proof uses absorption, symmetry and convexity; its triangle inequality works with approximating admissible radii instead of assuming the infimum is attained.
- **td2:e11**, pass, complexity 4: The extreme points of the l1 ball are distinguished from nontrivial convex combinations; the sign and zero-coordinate cases are handled.
- **td2:e12:q1**, pass, complexity 2: The dual-cone inequalities are tested against the appropriate coordinate directions.
- **td2:e12:q2**, pass, complexity 2: Orthogonality and polarity are derived by testing both signs where the generating set is a subspace.
- **td2:e12:q3**, pass, complexity 4: The Lorentz-cone argument proves sufficiency by Cauchy-Schwarz and necessity by an explicit opposing vector.
- **td2:e12:q4**, pass, complexity 4: The l1/linfinity duality calculation uses the sharp coordinate choice as well as the norm inequality.

### TD 3

- **td3:e1:q1**, pass, complexity 2: Affine functions satisfy the convexity inequality with equality.
- **td3:e1:q2**, pass, complexity 2: A norm satisfies convexity by its triangle inequality and positive homogeneity.
- **td3:e1:q3**, pass, complexity 3: The pointwise maximum is bounded by the same weighted maximum values, so each constituent need not attain the maximum at both endpoints.
- **td3:e2**, pass, complexity 3: Both directions of the epigraph characterization preserve the vertical-coordinate inequalities.
- **td3:e3**, pass, complexity 4: A hypothetical nonzero secant slope contradicts the global bound by extrapolation; the reverse ordering is treated.
- **td3:e4**, pass, complexity 3: Convexity of sublevels is equivalent to the max-value inequality, including equal endpoint levels.
- **td3:e5:q1**, pass, complexity 3: The chord expression uses weights in [0,1] and gives the intended one-dimensional convexity criterion.
- **td3:e5:q2**, pass, complexity 3: The two slope inequalities are obtained by multiplication by positive distances, so their directions are correct.
- **td3:e6**, pass, complexity 4: The determinant criterion is converted to the chord inequality with the correct orientation; the recalled chord theorem is fully scoped.
- **td3:e7**, pass, complexity 5: The integral characterization is proved in both directions; the limiting/local contradiction step is justified rather than inferred from the forward direction.
- **td3:e8**, pass, complexity 4: The extrapolation relation uses parameters outside the segment with the correct sign, then reverses to the convexity inequality.
- **td3:e9**, pass, complexity 3: The composition proof uses monotonicity at the required comparison step and convexity at the weighted-input step.
- **td3:e10**, pass, complexity 4: Weighted AM-GM follows from concavity of log for positive inputs and extends to zero inputs with the stated zero-weight convention.
- **td3:e11**, pass, complexity 3: Young is obtained by weighted AM-GM at lambda=1/p. The recalled result now restricts lambda to (0,1), avoiding undefined zero-weight powers.
- **td3:e12:q1**, pass, complexity 3: The second derivative classifies powers on the positive domain; the endpoint x=0 is considered separately when included.
- **td3:e12:q2**, pass, complexity 2: The second derivative of x log x is positive on its stated positive domain.
- **td3:e12:q3**, pass, complexity 2: The exponential Hessian/second derivative has the required nonnegative sign.
- **td3:e12:q4**, pass, complexity 4: The Hessian of x squared over y is tested on y>0 and factored as a nonnegative quadratic form.
- **td3:e13**, pass, complexity 3: Secant inequalities pass to derivative limits, then to the second-derivative criterion under the stated differentiability assumptions. The prior slope result now names its own function and interval.
- **td3:e14**, pass, complexity 4: The average-integral transformation is expressed with a fixed integration range, allowing the convexity inequality to be integrated with nonnegative weights.
- **td3:e15:q1**, pass, complexity 4: Subtracting the squared norm gives the strong Jensen inequality through the exact quadratic identity.
- **td3:e15:q2**, pass, complexity 2: The midpoint specialization is derived from the full strong-convexity criterion; imported source text now retains its equivalence status.
- **td3:e15:q3**, pass, complexity 5: The first-order characterization follows from the shifted function, with differentiability on a neighborhood of C explicitly defined.
- **td3:e15:q4**, pass, complexity 4: The strong gradient-monotonicity criterion is proved with both directions and appropriate regularity; the recalled first-order condition is not asserted without its iff hypothesis.
- **td3:e15:q5**, pass, complexity 3: The Hessian criterion is restricted to an open convex domain, which is necessary for its ambient-matrix equivalence.
- **td3:e15:q6**, pass, complexity 2: Adding a convex function preserves the given strong-convexity modulus; the reused symbol g now has an explicit local meaning.
- **td3:e15:q7**, pass, complexity 5: The Hessian is positive but has no positive uniform lower bound over all of Rn. The front now fixes that full-space domain, preventing a false bounded-domain interpretation.
- **td3:e15:q8**, pass, complexity 3: Positive definiteness is equivalent to existence of a positive strong-convexity modulus on Rn; admissible moduli and the largest eigenvalue-bound modulus are distinguished from a fixed arbitrary mu.
- **td3:e16**, pass, complexity 4: Convex differentiability yields the displayed gradient inequality; the converse/counterexample part uses a correctly scoped differentiability assumption.
- **td3:e17**, pass, complexity 4: The quadratic-over-affine construction reduces to the convex perspective function on its positive-denominator domain, with the prior result explicitly available.

### TD 4

- **td4:e1**, pass, complexity 4: A minimizing sequence on a nonempty compact set has a convergent subsequence, and continuity transfers its values to a minimizer.
- **td4:e2:q1**, pass, complexity 3: The sequence contradiction establishes the equivalence between coercivity and bounded finite sublevels.
- **td4:e2:q2**, pass, complexity 5: A nonempty bounded sublevel is closed by lower semicontinuity; properness prevents an identically infinite problem, and the minimizing-sequence argument handles attainment.
- **td4:e2:q3**, pass, complexity 4: A finite starting level cuts the nonempty closed feasible set down to a compact one; coercivity and continuity justify the cut and attainment.
- **td4:e2:q4**, pass, complexity 2: The concrete function satisfies the continuity/coercivity hypotheses of the recalled existence result.
- **td4:e3:q1**, pass, complexity 4: A better feasible point would produce arbitrarily close improvements along its segment, contradicting local minimality.
- **td4:e3:q2**, pass, complexity 3: The segment between two minimizers has value no larger than the common minimum and no smaller by minimality.
- **td4:e3:q3**, pass, complexity 2: Strict convexity excludes two distinct minimizers through a strict midpoint inequality.
- **td4:e3:q4**, pass, complexity 4: The strong-convexity lower bound gives coercivity, then existence; strict convexity supplies uniqueness. Both earlier results are made available.
- **td4:e4:q1**, pass, complexity 4: Gradient zeros and Hessian signs are checked at each critical point; local classifications are supported by the appropriate second-order tests.
- **td4:e4:q2**, pass, complexity 2: The stationary equations give (1,2), then completing two squares proves its unique strict global minimality and value -5.
- **td4:e4:q3**, pass, complexity 2: The candidate critical points are substituted into the second-order criterion with the correct sign.
- **td4:e4:q4**, pass, complexity 3: The four critical points (plus or minus 1 in each coordinate) are classified by diag(6x,6y); the cubic restriction excludes global extrema.
- **td4:e4:q5**, pass, complexity 3: The local classification distinguishes strict curvature from saddle behavior without inferring global optimality solely from stationarity.
- **td4:e5:q1**, pass, complexity 4: The polynomial gradient system is solved and the Hessian is evaluated at its resulting critical points.
- **td4:e5:q2**, pass, complexity 4: A local minimum is distinguished from a global minimum by an explicit direction/path giving lower or unbounded values.
- **td4:e6:q1**, pass, complexity 2: The quadratic stationarity equation has the factor conventions of the source function.
- **td4:e6:q2**, pass, complexity 3: At a stationary point the exact increment is h^T A h; positive semidefiniteness yields global minimality and the converse uses necessary curvature.
- **td4:e6:q3**, pass, complexity 4: Existence is tied to the range condition for the linear stationarity equation, with the prior minimizer characterization explicitly given.
- **td4:e6:q4**, pass, complexity 2: The exact quadratic increment separates strict and non-strict minima using definite versus semidefinite curvature.
- **td4:e6:q5**, pass, complexity 4: Spectral lower bounds prove coercivity for positive definiteness and an eigenvector supplies the obstruction when it fails.
- **td4:e6:q6**, pass, complexity 4: The block-matrix condition is derived through its quadratic form, with the range/nullspace requirements checked where inverses are unavailable.
- **td4:e7:q1**, pass, complexity 3: The least-squares gradient gives normal equations and convexity makes them sufficient.
- **td4:e7:q2**, pass, complexity 4: Orthogonal complements identify the relevant image spaces and prove solvability of the normal equations.
- **td4:e7:q3**, pass, complexity 3: Uniqueness reduces to ker(A^T A)=ker A, and both existence and the kernel identity are available in the standalone front.
- **td4:e7:q4**, pass, complexity 3: The positive regularization term makes the Hessian positive definite and yields a unique solution to the shifted normal equations.
- **td4:e8:q1**, pass, complexity 3: The feasible-segment directional derivative yields the variational necessary condition at a local constrained minimizer.
- **td4:e8:q2**, pass, complexity 3: Convexity makes stationarity sufficient; the local-minimizer direction and interior specialization are justified separately.
- **td4:e8:q3**, pass, complexity 3: Both signs of every affine tangent direction force orthogonality of the gradient.
- **td4:e9**, pass, complexity 4: Coordinate feasible directions produce orthant stationarity/complementarity; the recalled general definition now explicitly scopes f,C and x*.
- **td4:e10**, pass, complexity 3: The affine tangent orthogonality condition specializes to the hyperplane, with the stated nonzero coefficient assumptions respected.
- **td4:e11:q1**, pass, complexity 5: Simplex feasible directions give a common gradient level on the positive support and the correct inequality off support; sufficiency is verified by the variational condition.
- **td4:e11:q2**, pass, complexity 5: The projection threshold follows from the simplex optimality criterion and is determined by normalization; the numerical example has nonnegative coordinates summing to one.
- **td4:e12:q1**, pass, complexity 3: Existence uses continuous coercive squared distance on the nonempty closed set; strict convexity on a convex set gives uniqueness.
- **td4:e12:q2**, pass, complexity 3: The gradient of squared distance converts convex stationarity exactly into the projection variational inequality.
- **td4:e12:q3**, pass, complexity 4: The two projection inequalities are added with consistent signs, then Cauchy-Schwarz proves nonexpansiveness.
- **td4:e12:q4:a**, pass, complexity 3: The positive-orthant projection is derived by separating the squared distance into independent coordinate minima; both signs of x_i and the boundary x_i=0 are covered.
- **td4:e12:q4:b**, pass, complexity 4: The closed-ball projection distinguishes the feasible case from the outside case. The triangle inequality gives the lower bound; the radial point attains it, with division by the norm only when it is greater than r>0.
- **td4:e12:q4:c**, pass, complexity 4: The hyperplane projection uses the supplied variational characterization and both tangent directions to establish orthogonality. It then determines the single normal coefficient from feasibility, with a nonzero squared-norm denominator.
- **td4:e13:q1**, pass, complexity 4: The composite convex optimality condition is derived by feasible-segment comparison, keeping extended-valued terms in their finite domain.
- **td4:e13:q2**, pass, complexity 5: The directional argument and mean-value theorem justify the equivalence without assuming C1 unnecessarily; the front now states xbar belongs to dom h.

### TD 5

- **td5:e1:q1**, pass, complexity 3: The spectral coordinates are split as sqrt(lambda_i) z_i and z_i/sqrt(lambda_i), giving Cauchy-Schwarz with positive denominators.
- **td5:e1:q2**, pass, complexity 5: The endpoint polynomial inequality yields a spectral sum bound, then 4ab<=(a+b)^2 gives Kantorovich. The prefixed source context defines all spectral coordinates used.
- **td5:e2:q1**, pass, complexity 3: The unique critical point exists by invertibility; the exact expansion cancels its linear term and gives both gradient/error identities.
- **td5:e2:q2:a**, pass, complexity 4: The exact quadratic line restriction has strictly positive curvature for nonzero gradient; its derivative yields the positive optimal quotient.
- **td5:e2:q2:b**, pass, complexity 2: The affine-gradient update is substituted directly, with g_k defined in the preserved back context.
- **td5:e2:q2:c**, pass, complexity 3: The derivative of the exact line search vanishes and the chain rule identifies orthogonality of consecutive gradients.
- **td5:e2:q2:d**, pass, complexity 4: The inverse-Hessian error identity and the optimal step give the relative decrease, with all denominators and the factored error positive before stopping.
- **td5:e2:q3:a**, pass, complexity 5: Kantorovich bounds the quotient from below, giving a uniform contraction; exact stopping, k=0 and condition number one are explicitly treated.
- **td5:e2:q3:b**, pass, complexity 3: A lower Rayleigh bound converts value error into distance error; the prior value estimate is now clearly labeled as available rather than another target.
- **td5:e2:q3:c**, pass, complexity 4: The logarithmic bound gives exp(-4k/kappa), then an integer ceiling; zero initial error and kappa=1 are treated. The previous value estimate is explicitly given.
- **td5:e3:q1**, pass, complexity 3: The diagonal Hessian specializes the step quotient and its denominator is positive away from the origin; the zero-gradient case is separated.
- **td5:e3:q2**, pass, complexity 5: The invariant x_k²=gamma² y_k² determines a constant step and two geometric sequences. The front now restricts its recalled quotient to nonzero iterates and defines post-stop behavior.
- **td5:e3:q3**, pass, complexity 3: Substitution gives the exact value ratio and the worst-case condition-number factor; gamma=1 has one zero ratio then undefined 0/0 ratios, correctly distinguished.
- **td5:e4:q1**, pass, complexity 2: The centered-gradient identity immediately gives the constant-step error recurrence.
- **td5:e4:q2**, pass, complexity 4: Diagonalization proves convergence exactly when every spectral multiplier has modulus below one; a single-eigenvector initial error proves necessity.
- **td5:e4:q3**, pass, complexity 5: The norm bound is spectral; the maximum reduces to the two extreme affine terms, whose intersection gives the best constant step. Comparison uses value-error bounds with matching exponents.

## Report corrections

- TD4 exercise 12(4)(a-c) review descriptions were corrected against the actual source: positive orthant by coordinate minimization, closed ball by a triangle-inequality lower bound and attaining radial point, hyperplane by variational orthogonality and feasibility. No authored item or source was modified.

## Nonblocking editorial observations

- Several standalone prompts necessarily repeat prior hypotheses. Their added context is explicitly distinguished from the active target and gives no newly derived active conclusion.
- Some back-side source context retains an earlier numbered label to establish notation. The active correction remains complete; a future purely editorial pass could replace those labels with neutral notation introductions.
