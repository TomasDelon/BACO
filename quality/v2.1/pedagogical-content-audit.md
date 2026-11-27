# BACO V2.1 pedagogical content audit

## Delivered content

The additive practice bank contains 24 modules covering all 24 existing competencies. Every module has one worked example, one guided activity, two independent variants and one transfer question. This gives 120 authored activities, with 48 diagnostic references reusing independent or transfer activities rather than duplicating their prompts. The 126 original TD review units each have three progressively explicit, problem-specific hints, for 378 hints.

The six canonical mathematical documents, the existing competency catalog and the original question bank were read as sources and not edited by this authoring task. The new content lives in sidecars. Exact source file hashes, original statement/correction spans, knowledge IDs and semantic fingerprints connect each new item to its source material. The validator checks these links against the accessible source bytes.

## Pedagogical decisions and evidence

The supplied *The Math Academy Way*, first-edition working draft updated 13 August 2026, was used for the following design principles. Page numbers below are the PDF page numbers and match its printed pagination. This bank adapts the principles; it does not reproduce the proprietary scheduling system or claim a measured learning gain.

- **Prerequisite graph and small steps:** each module points to explicit course knowledge and a limited objective. Its worked, guided and independent stages develop the same method with different data (pp. 74–75, 219).
- **Course first, then a named subgoal:** corrections begin with a definition or criterion, announce the useful quantity to find and justify the transformation. Projection examples explicitly find the normal coefficient from admissibility (p. 219).
- **Fading support:** worked examples are read, guided tasks retain a method cue, independent variants ask for reconstruction, and transfer tasks test a changed hypothesis or representation. Worked/guided attempts must not certify independent mastery (pp. 222–223).
- **Retrieval before reveal:** full corrections, rubrics and explanatory diagrams belong to the answer side. Hints are progressive and optional, so a learner can first attempt the question without seeing the method (pp. 285–286).
- **Mixed review:** every activity remains intelligible outside its module. In particular, dual-cone questions repeat the sign convention and matrix questions give dimensions. Stable competency/family IDs let the application interleave these authored tasks (pp. 271–272).
- **Targeted remediation:** each original TD unit receives its own three-stage cue sequence and an identified likely error. The hints move from the relevant course idea, through the transformation, to the decisive step (pp. 299–300).
- **Selective visual explanation:** three existing figures are reused after reveal where the relation is geometric and the labels match the reasoning. The other 21 module decisions explain why a figure would not improve that specific task (pp. 219–220).

## Coverage by competency

Each row contains five activities in the sequence worked, guided, independent 1, independent 2, transfer. Complexity is intrinsic task complexity, not the learner’s latest rating. All 120 complexity rationales identify the actual operations and inference needed; none uses a generic copied description.

| Module | Course anchors | Complexity by stage | Objective input checks | Visual decision |
|---|---:|---|---:|---|
| Comparer des normes | 3 | 2, 2, 2, 3, 2 | 3 | Text and mathematics |
| Fermeture, bornitude et limites | 5 | 2, 2, 2, 3, 3 | 2 | Text and mathematics |
| Différentielle et gradient | 3 | 2, 2, 2, 2, 2 | 4 | Text and mathematics |
| Composer des jacobiennes | 2 | 3, 2, 3, 2, 2 | 3 | Text and mathematics |
| Lire une quadratique | 5 | 2, 2, 3, 2, 3 | 4 | Text and mathematics |
| Déterminer le signe d’une matrice | 3 | 2, 2, 2, 2, 3 | 3 | Text and mathematics |
| Écrire un espace affine | 4 | 2, 2, 2, 3, 2 | 2 | Text and mathematics |
| Tester la convexité d’un ensemble | 2 | 2, 2, 3, 3, 3 | 0 | Text and mathematics |
| Construire une enveloppe convexe | 3 | 3, 2, 4, 2, 3 | 3 | Answer figure |
| Reconnaître un cône convexe | 2 | 2, 2, 3, 2, 3 | 2 | Text and mathematics |
| Reconnaître un point extrémal | 3 | 3, 2, 3, 3, 2 | 2 | Answer figure |
| Construire une fonction convexe | 6 | 2, 2, 3, 3, 3 | 1 | Text and mathematics |
| Choisir un critère différentiel | 5 | 3, 3, 3, 3, 2 | 1 | Text and mathematics |
| Distinguer trois convexités | 5 | 3, 2, 3, 3, 2 | 3 | Text and mathematics |
| Lire les sous-niveaux | 2 | 3, 2, 2, 3, 4 | 0 | Text and mathematics |
| Domaines et fonctions étendues | 6 | 3, 2, 3, 4, 2 | 1 | Text and mathematics |
| Construire une inégalité | 4 | 2, 3, 3, 2, 2 | 3 | Text and mathematics |
| Existence et unicité | 4 | 3, 2, 2, 2, 3 | 2 | Text and mathematics |
| Choisir la bonne condition d’optimalité | 5 | 3, 2, 2, 3, 3 | 2 | Text and mathematics |
| Calculer une projection | 4 | 3, 2, 3, 3, 3 | 4 | Text and mathematics |
| Analyser un pas de gradient | 4 | 2, 3, 2, 3, 3 | 3 | Text and mathematics |
| Revenir dans le domaine admissible | 2 | 3, 2, 3, 3, 3 | 2 | Text and mathematics |
| Tester un cône dual | 3 | 3, 3, 3, 3, 2 | 1 | Text and mathematics |
| Séparer grâce à une projection | 3 | 3, 3, 3, 3, 4 | 1 | Answer figure |

## Assessment scope

There are 29 numerical-vector answer keys and 23 choice keys. Numerical prompts say exactly which quantities and ordering to enter. A numerical match checks only the requested values; a choice match checks only the selected option. Neither claims that a proof or justification has been machine-verified. Every activity has a reasoning rubric for comparison after reveal, and the metadata explicitly distinguishes `final-answer-only`, `selected-answer-only` and learner-reported reasoning. Worked examples have assessment mode `none`.

The independent reviewer reconstructed all 120 solutions and all 126 original-question hint sequences and separately recalculated all 52 objective keys. That review is recorded separately and bound to final source hashes; the structural report does not substitute for it.

## Editorial and mathematical repairs completed

- All new content is in French, including the matrix-calculus rubrics.
- Early convex-set practice now proves the reciprocal epigraph directly through a positive-denominator identity, avoiding an unstated later Hessian theorem.
- Duality fronts repeat the positive-product convention, and their references include the exact original TD2 exercise 12 definition.
- Affine-system prompts state compatible dimensions and require a particular solution before writing a translate of a kernel.
- The best constant gradient step is explicitly the step minimizing the worst Euclidean error-contraction factor.
- Lim inf, curvature, strict/strong convexity and epigraph tasks carry their additional precise course dependencies.
- Source-preserving hints distinguish a closed ball from the exterior of an open ball, full row rank from an incorrect column-count requirement, and a convergent subsequence from convergence of the full minimizing sequence.
- The semi-continuity hint states the direction of the limiting inequality and the opposite inequality supplied by the infimum. The integral convexity argument first restricts the function to its one-dimensional segment.
- Strong convexity uses a uniform positive curvature bound; strict convexity is not substituted for existence. Gradient formulas treat zero-gradient stopping and do not divide by a vanished error.
- All explanatory figures occur on answer sides. No diagram revealing the projection, barycentre or extremality classification appears in a question front.

## Visual plan

| Module | Decision and reason |
|---|---|
| Comparer des normes | Les tests de norme et les constantes optimales se lisent dans les coefficients ; un dessin ne justifierait ni l’injectivité ni l’optimalité. |
| Fermeture, bornitude et limites | Les suites explicites et leurs limites suffisent ; une figure risquerait de confondre fermeture et bornitude. |
| Différentielle et gradient | L’objectif est d’isoler une partie linéaire et un reste, pas d’interpréter une surface. |
| Composer des jacobiennes | Les tailles des matrices et le point image sont plus précis qu’un schéma de composition supplémentaire. |
| Lire une quadratique | Les décompositions algébriques rendent visibles les directions plates ou strictes sans surface en perspective. |
| Déterminer le signe d’une matrice | Deux directions test et les valeurs propres portent toute la preuve ; la visualisation des surfaces n’est pas nécessaire. |
| Écrire un espace affine | Le point particulier et le vecteur directeur sont explicités dans une paramétrisation directement vérifiable. |
| Tester la convexité d’un ensemble | Les contraintes et les contre-exemples sont courts ; la comparaison réciproque doit rester une preuve, non un dessin de courbe. |
| Construire une enveloppe convexe | Le triangle du cours illustre le barycentre à trois poids égaux dans la seconde variante indépendante. Le dessin reste dans la réponse. |
| Reconnaître un cône convexe | Le rôle du coefficient nul et les tests de stabilité sont plus décisifs qu’une région coloriée. |
| Reconnaître un point extrémal | Le dessin original juxtapose les quatre sommets d’un carré et le cercle entièrement extrémal ; il soutient la distinction frontière/extrémalité après le raisonnement. |
| Construire une fonction convexe | Les branches affines et leurs pentes sont indiquées exactement ; aucune figure ne doit révéler le point anguleux avant la réponse. |
| Choisir un critère différentiel | La distinction positivité ponctuelle/minoration uniforme repose sur un calcul de courbure et une limite. |
| Distinguer trois convexités | Les courbures minimales et leurs limites ne seraient pas prouvées par une courbe tracée sur un intervalle fini. |
| Lire les sous-niveaux | Les sous-niveaux sont explicitement des intervalles ou des unions ; leur écriture donne une décision exacte. |
| Domaines et fonctions étendues | Les valeurs infinies et le comportement au bord sont expliqués par sous-niveaux et suites, sans représentation graphique ambiguë. |
| Construire une inégalité | Les poids, les exposants et les cas d’égalité sont l’objet à reconnaître dans chaque formule. |
| Existence et unicité | Une suite minimisante distingue exactement infimum et minimum, alors qu’un tracé pourrait sembler atteindre une asymptote. |
| Choisir la bonne condition d’optimalité | Les signes des directions admissibles et les valeurs des contre-exemples sont donnés explicitement. |
| Calculer une projection | L’hyperplan est traité par appartenance et normalité, avec calcul du coefficient. La visualisation générale de projection est reprise dans la séparation. |
| Analyser un pas de gradient | Les activités demandent des pas et facteurs exacts ; une trajectoire particulière ne prouverait pas la convergence pour toute initialisation. |
| Revenir dans le domaine admissible | Les exemples scalaires montrent directement la descente puis la troncature, sans diagramme supplémentaire. |
| Tester un cône dual | Chaque contrainte vient d’un vecteur test nommé ; les deux inclusions demeurent visibles dans le calcul. |
| Séparer grâce à une projection | Le diagramme original du disque montre le projeté p, le normal x-p et l’angle obtus avec y-p, exactement utilisés dans l’exemple résolu. |

The preserved SVGs are `content/figures/cours-hull.svg`, `content/figures/cours-extreme.svg` and `content/figures/td4-projection.svg`. Their exact bytes are fingerprinted in the activities. The independent review visually inspected each diagram and its relationship to the mathematical text.

## Verification performed by this authoring task

The content validator passed with no errors. It resolved 930 unique source references, checked the original six document hashes and original question-bank hash, checked exact span and semantic fingerprints, enforced 24 complete stage sequences and 126 three-level hint packs, verified finite numerical keys and well-formed choices, and checked LaTeX delimiters and accidental escape characters. The report contains 36666 assertions, many of which are repeated schema checks over source references. This count is not a claim of that many mathematical tests.

Run the reproducible authoring build with `python authoring/adaptive/build.py`, then validate with `python authoring/adaptive/validate.py`. The real MathReact compilation and browser/session/backend checks are owned by the application integration gate and must also pass before installation.

## Scope and practical limits

This release supplies two independent variants and one transfer task per competency, not an unlimited problem generator. Proof evaluation remains self-assessed against a rubric. Difficulty levels and estimated minutes are editorial classifications that the application can combine with observed performance; they are not empirically fitted estimates of this individual learner’s retention. No runtime AI service, generated-on-demand question or online tutoring dependency is introduced.

## Final fingerprints

- `content/learning/paths.json`: `88f9d268964fae1fa33eec55f87f6da0b4e103fb8e5be7cf5423c61f942a3833`
- `content/learning/hints.json`: `9400b6cb3dd3efc522fad5f5cc7b6b86a9cf2c0174a7627a26b3205b0ccb31ab`

Artifacts: `authoring/adaptive/modules.py`, `authoring/adaptive/hints.py`, `authoring/adaptive/metadata.py`, `authoring/adaptive/build.py`, `authoring/adaptive/validate.py`, `content/learning/paths.json`, `content/learning/hints.json`, and `quality/v2.1/pedagogical-coverage.json`.
