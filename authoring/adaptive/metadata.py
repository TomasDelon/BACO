"""Reviewed, item-specific teaching metadata for the additive practice bank."""

# Order within each module: worked, guided, independent-1, independent-2, transfer.
RATIONALES = {
 'norms': [
  'Deux idées liées : reconnaître une norme euclidienne après une application linéaire injective, puis transférer ses trois propriétés.',
  'Distinguer les trois signes du paramètre, puis réutiliser la transformation linéaire dans le seul cas admissible.',
  'Deux calculs directs de normes et une comparaison par positivité des carrés.',
  'Construire une majoration valable pour tout vecteur, puis trouver un vecteur qui atteint la constante pour prouver son optimalité.',
  'Tester une seule propriété décisive, l’homogénéité, sur un multiple non trivial du vecteur.'
 ],
 'topology': [
  'Relier l’image réciproque d’un fermé à une fonction continue, puis borner chaque coordonnée pour appliquer la compacité en dimension finie.',
  'Construire une suite dans la boule ouverte et calculer une limite située sur sa frontière.',
  'Séparer les indices pairs et impairs, calculer les deux valeurs d’adhérence et sélectionner la plus petite.',
  'Combiner une preuve de fermeture par continuité avec une famille explicite de points dont la norme diverge.',
  'Déterminer exactement une image de fermé, puis exhiber une limite manquante dans cette image : deux notions topologiques doivent être distinguées.'
 ],
 'differentiate': [
  'Développer un accroissement à deux variables, isoler sa partie linéaire et majorer le reste quadratique avant de lire le gradient.',
  'Appliquer la chaîne aux deux carrés de fonctions affines, puis substituer le point donné.',
  'Calculer les deux dérivées partielles d’un polynôme quadratique, puis les évaluer au point demandé.',
  'Appliquer la dérivée de l’exponentielle et conserver les deux coefficients de la forme affine intérieure.',
  'Comparer deux limites directionnelles opposées pour réfuter la différentiabilité au point anguleux.'
 ],
 'matrix-calculus': [
  'Calculer un point image, deux jacobiennes de tailles différentes et leur produit dans l’ordre imposé par la composition.',
  'Suivre les dimensions des espaces pour déterminer les tailles des jacobiennes et le seul ordre de produit compatible.',
  'Dériver les deux applications, évaluer l’extérieure au point image et effectuer un produit matriciel à une ligne.',
  'Combiner règle du produit et dérivée exponentielle, puis extraire un coefficient numérique à un point.',
  'Repérer simultanément le bon point d’évaluation et le bon ordre dans une formule générale de chaîne.'
 ],
 'quadratic-forms': [
  'La matrice n’est pas symétrique : il faut faire apparaître sa partie symétrique avant d’identifier le gradient.',
  'Dériver une somme de deux carrés affines, résoudre une équation linéaire et justifier l’unicité par une courbure positive.',
  'Calculer le gradient puis réécrire la forme quadratique comme somme de carrés pour établir la stricte convexité.',
  'Compléter un carré tout en conservant une coordonnée libre, afin de distinguer minimum unique en une variable et ensemble de minima.',
  'Identifier une direction du noyau de la Hessienne où le terme linéaire fait décroître la fonction sans borne.'
 ],
 'spectral-sign': [
  'Reconnaître deux directions propres d’une matrice symétrique et relier les signes des valeurs propres à la forme quadratique.',
  'Appliquer le critère des mineurs dominants à une matrice deux par deux et combiner les deux inégalités sur le paramètre.',
  'Calculer deux valeurs propres d’une matrice symétrique simple et les classer dans l’ordre demandé.',
  'Lire les signes sur une matrice diagonale et distinguer semi-définie, définie et indéfinie.',
  'Construire un contre-exemple singulier qui satisfait les mineurs dominants larges mais possède une direction négative.'
 ],
 'affine-geometry': [
  'Choisir une solution particulière, résoudre une équation homogène et vérifier la paramétrisation dans les deux sens.',
  'Une chaîne de trois équivalences transforme l’équation affine en appartenance au noyau après soustraction de la solution particulière.',
  'Choisir une variable libre, résoudre les deux autres et vérifier deux contraintes sur la paramétrisation obtenue.',
  'Comparer deux ensembles décrits par la même formule mais par des domaines de poids différents, réel ou compris entre zéro et un.',
  'Tester l’hypothèse d’existence d’une solution particulière avec un système incompatible.'
 ],
 'convex-sets': [
  'Vérifier les deux contraintes de signe et une contrainte affine sur une combinaison convexe arbitraire.',
  'Un choix de deux points opposés et de leur milieu fournit un contre-exemple explicite.',
  'Former la combinaison des couples, appliquer le triangle puis remplacer chaque valeur absolue par sa borne admissible.',
  'La preuve exige une comparaison de fractions à dénominateurs positifs et la reconnaissance d’un carré après mise au même dénominateur.',
  'Comparer le milieu de deux images à l’image du domaine pour détecter l’échec d’une préservation par application non affine.'
 ],
 'convex-hull': [
  'Prouver deux inclusions : lire les contraintes dans les poids, puis reconstruire trois poids admissibles à partir des coordonnées.',
  'Deux coordonnées fixent deux poids ; la normalisation détermine le troisième, puis il faut vérifier leur signe.',
  'Construire quatre poids produits à partir de deux paramètres indépendants et vérifier positivité, somme un et reconstruction du point.',
  'Résoudre deux équations de coordonnées et la somme des poids pour reconnaître le barycentre des trois sommets.',
  'Comparer une union de deux points à son segment convexe pour réfuter une commutation erronée entre union et enveloppe.'
 ],
 'cones': [
  'Contrôler séparément fermeture, convexité et stabilité sous les multiples positifs, y compris le multiple nul.',
  'Transformer deux inégalités en coefficients positifs devant deux générateurs, puis vérifier la réciproque.',
  'Une inégalité linéaire homogène fournit à la fois un fermé, la stabilité par combinaison convexe et la propriété de cône.',
  'Le test du coefficient nul suffit à distinguer l’orthant strictement positif d’un cône au sens du cours.',
  'L’union de deux rayons est stable par multiplication positive mais le milieu de leurs générateurs en sort.'
 ],
 'extreme-points': [
  'Une égalité à la borne maximale de chaque coordonnée force les deux points de toute décomposition stricte à coïncider.',
  'Trouver deux points distincts du carré dont le milieu est le point d’une arête.',
  'Identifier les sommets puis exclure tout autre point par une décomposition convexe, ce qui demande de distinguer sommet, arête et intérieur.',
  'L’égalité de la première coordonnée à sa borne sur le disque force chaque point de la décomposition à être le même point du cercle.',
  'Un point au milieu d’un côté fournit un contre-exemple à l’implication frontière vers extrémalité.'
 ],
 'convex-functions': [
  'Reconnaître le maximum de deux fonctions affines, ou relier directement le triangle à la définition de convexité.',
  'Identifier une somme de fonctions convexes, puis confirmer sa courbure par une dérivée seconde.',
  'Utiliser une opération de convexité, résoudre le croisement des branches et comparer deux dérivées unilatérales.',
  'Écarter une règle de composition inapplicable, dériver un quotient et établir le signe d’une dérivée seconde.',
  'Calculer une composée avec une fonction extérieure décroissante et tester la définition de convexité au milieu.'
 ],
 'differential-convexity': [
  'Calculer une Hessienne constante et exprimer sa forme quadratique comme somme de carrés strictement positive hors de zéro.',
  'Distinguer positivité stricte de la Hessienne et stricte monotonie de la dérivée, afin de traiter un point de courbure nulle.',
  'Établir la convexité par une Hessienne positive puis trouver une droite où la fonction reste constante pour exclure la stricte convexité.',
  'Combiner Hessienne définie positive en chaque point et absence de minoration uniforme lorsque une coordonnée tend vers moins l’infini.',
  'Vérifier les hypothèses du critère hessien avant de l’appliquer sur un domaine qui ne contient pas les segments.'
 ],
 'strict-strong-convexity': [
  'Établir une stricte monotonie de dérivée, puis comparer la courbure nulle en un point à la minoration uniforme nécessaire à la forte convexité.',
  'Lire la plus petite valeur propre d’une Hessienne diagonale et l’identifier au plus grand module uniforme admissible.',
  'Minorer la dérivée seconde par une constante, puis prouver l’optimalité de cette constante avec une limite à l’infini.',
  'Calculer une courbure strictement positive mais tendant vers zéro pour séparer stricte convexité et forte convexité.',
  'Distinguer l’unicité conditionnelle des minimiseurs de leur existence, à l’aide d’une fonction strictement convexe dont l’infimum est non atteint.'
 ],
 'quasiconvexity': [
  'Décrire les sous-niveaux d’une fonction croissante et vérifier séparément l’échec de l’inégalité de convexité.',
  'Choisir deux points d’un même sous-niveau dont le milieu en sort.',
  'Distinguer les niveaux négatifs, vides, et les niveaux positifs ou nuls, qui donnent des intervalles.',
  'Calculer les sous-niveaux sur un domaine ouvert, puis utiliser la concavité stricte pour réfuter la convexité.',
  'Vérifier la quasiconvexité de deux fonctions de monotonies opposées, calculer leur somme et construire un sous-niveau non convexe.'
 ],
 'extended-functions': [
  'Relier une fonction indicatrice à son domaine et à son épigraphe, puis examiner la propreté, la convexité et la semi-continuité.',
  'Construire une suite dans un domaine ouvert qui converge vers un point de valeur infinie pour tester la semi-continuité.',
  'Combiner une fonction finie convexe avec l’indicatrice d’un fermé, tout en vérifiant les points frontières et la propreté.',
  'La semi-continuité au bord exige de suivre la divergence vers plus l’infini ; un domaine non fermé ne suffit pas à la réfuter.',
  'Lire exactement la définition de fonction propre en distinguant valeur finie quelque part, absence de moins l’infini et valeur plus l’infini autorisée.'
 ],
 'inequalities': [
  'Choisir la fonction carrée et des poids égaux dans Jensen, puis multiplier pour retrouver la forme demandée.',
  'Associer les exposants conjugués aux bons poids et aux bonnes puissances avant d’appliquer l’inégalité arithmético-géométrique.',
  'Déduire une borne de Jensen sous une contrainte de somme puis exhiber des valeurs égales qui atteignent cette borne.',
  'Calculer deux moyennes classiques pour vérifier une inégalité sur des données numériques simples.',
  'Tester une inégalité avec des poids de somme un dont l’un est négatif, afin d’isoler l’hypothèse manquante.'
 ],
 'existence-minima': [
  'Prouver la coercivité avec une minoration quadratique, appliquer l’existence, puis établir l’unicité par stricte convexité.',
  'Distinguer un infimum approché par une suite de valeurs et un minimum qui devrait être atteint en un point.',
  'Trouver le minimiseur non contraint d’une somme de carrés, vérifier son admissibilité, puis conclure globalement par positivité.',
  'Sur un intervalle ouvert, calculer l’infimum et montrer qu’aucun point admissible ne l’atteint.',
  'Vérifier la coercivité d’une fonction modifiée en un point, puis constater l’échec de la semi-continuité et de l’atteinte de l’infimum.'
 ],
 'optimality': [
  'Identifier le point frontière pertinent et vérifier une inégalité variationnelle dont le gradient n’est pas nul.',
  'Un gradient nul doit être confronté aux valeurs de part et d’autre pour réfuter un extremum.',
  'Résoudre deux équations du gradient puis utiliser une Hessienne définie positive pour transformer stationnarité en minimum unique.',
  'Tester la condition variationnelle à la frontière positive et distinguer optimum contraint et gradient nul.',
  'Comparer deux fonctions ayant la même Hessienne nulle au point critique mais des comportements de signe opposés autour de ce point.'
 ],
 'projection': [
  'Partir de l’appartenance et de la normalité, introduire un coefficient inconnu, le déterminer par la contrainte puis vérifier le point obtenu.',
  'Décomposer la distance au carré en deux minimisations scalaires sur des demi-droites.',
  'Identifier le normal de l’hyperplan, résoudre une équation pour le coefficient du déplacement et calculer deux coordonnées.',
  'Vérifier que le point est extérieur à la boule, appliquer la projection radiale et calculer le facteur de réduction.',
  'Tester un point admissible dans la caractérisation variationnelle afin de distinguer inégalité générale et orthogonalité du cas affine.'
 ],
 'gradient-descent': [
  'Calculer un gradient diagonal, effectuer un pas et comparer la valeur après mise à jour à la valeur initiale.',
  'Passer des valeurs propres à l’intervalle de stabilité, puis équilibrer les facteurs extrêmes pour minimiser la pire contraction.',
  'Appliquer une formule de gradient à deux coordonnées puis un pas numérique fixé.',
  'Calculer le gradient, sa norme au carré et sa forme quadratique pour déterminer un pas de recherche linéaire exacte.',
  'Suivre une composante propre au pas frontière pour montrer une alternance sans contraction et réfuter la convergence globale.'
 ],
 'projected-gradient': [
  'Effectuer successivement une descente scalaire et une projection sur une demi-droite, puis contrôler le caractère fixe du résultat.',
  'Simplifier algébriquement le pas de gradient de taille un avant d’appliquer la projection, ce qui élimine le point initial.',
  'Répéter deux fois une mise à jour affine et une troncature sur un intervalle fermé.',
  'Montrer qu’un point de frontière reste fixe pour tout pas positif et relier ce calcul à une condition variationnelle non nulle.',
  'Construire un point fixe avec gradient nul dans un problème non convexe, puis comparer sa valeur à des points admissibles meilleurs.'
 ],
 'duality': [
  'Utiliser deux vecteurs canoniques pour obtenir les contraintes nécessaires puis prouver leur suffisance pour tout point du cône.',
  'Exploiter les deux signes d’un paramètre libre pour transformer deux inégalités opposées en égalité orthogonale.',
  'Tester deux générateurs puis développer le produit scalaire d’une combinaison conique pour prouver la réciproque.',
  'Combiner deux directions horizontales opposées et une direction verticale positive pour identifier exactement le cône dual.',
  'Comparer les domaines d’un quantificateur universel pour déduire le renversement d’inclusion.'
 ],
 'separation': [
  'Calculer une projection simple, transformer sa condition variationnelle en comparaison de formes linéaires et choisir un niveau intermédiaire.',
  'Développer l’inégalité de projection puis identifier l’écart strict à une norme au carré non nulle.',
  'Trouver un projeté sur un demi-espace par un déplacement normal, vérifier l’admissibilité et construire une forme séparatrice.',
  'Translater une projection sur une boule, calculer le déplacement normal et en déduire une marge de séparation.',
  'Distinguer distance nulle non atteinte, séparation ponctuellement stricte et absence de marge uniforme à la frontière d’un ouvert.'
 ]
}

EXTRA_KNOWLEDGE = {
 'topology':['cours:cours-d27','cours:cours-p7'],
 'quadratic-forms':['cours:cours-p2','cours:cours-p17'],
 'affine-geometry':['cours:cours-d31'],
 'convex-functions':['cours:cours-t33','cours:cours-p17'],
 'differential-convexity':['cours:cours-p17','cours:cours-p18'],
 'strict-strong-convexity':['cours:cours-t32','cours:cours-p17'],
 'extended-functions':['cours:cours-t38'],
 'gradient-descent':['td5:td5-spectral','td5:td5-condition'],
 'separation':['cours:cours-t54','cours:cours-t56'],
}

# Exact original exercise spans supplement course references, never replace them.
EXTRA_TD_QUESTIONS = {
 'quadratic-forms':['td1:e1:q3','td1:e1:q4','td4:e6:q1','td4:e6:q3'],
 'spectral-sign':['td1:e3:q1','td1:e3:q3'],
 'convex-sets':['td2:e1:q3','td2:e1:q4'],
 'convex-hull':['td2:e4:q4','td2:e11'],
 'strict-strong-convexity':['td3:e15:q7','td3:e15:q8'],
 'inequalities':['td3:e10','td3:e11'],
 'existence-minima':['td4:e2:q2','td4:e3:q3'],
 'projection':['td4:e12:q4:a','td4:e12:q4:b','td4:e12:q4:c'],
 'gradient-descent':['td5:e2:q2:a','td5:e4:q2','td5:e4:q3'],
 'duality':['td2:e12:q1','td2:e12:q2'],
}

VISUAL_PLANS = {
 'norms':('text-only','Les tests de norme et les constantes optimales se lisent dans les coefficients ; un dessin ne justifierait ni l’injectivité ni l’optimalité.'),
 'topology':('text-only','Les suites explicites et leurs limites suffisent ; une figure risquerait de confondre fermeture et bornitude.'),
 'differentiate':('text-only','L’objectif est d’isoler une partie linéaire et un reste, pas d’interpréter une surface.'),
 'matrix-calculus':('text-only','Les tailles des matrices et le point image sont plus précis qu’un schéma de composition supplémentaire.'),
 'quadratic-forms':('text-only','Les décompositions algébriques rendent visibles les directions plates ou strictes sans surface en perspective.'),
 'spectral-sign':('text-only','Deux directions test et les valeurs propres portent toute la preuve ; la visualisation des surfaces n’est pas nécessaire.'),
 'affine-geometry':('text-only','Le point particulier et le vecteur directeur sont explicités dans une paramétrisation directement vérifiable.'),
 'convex-sets':('text-only','Les contraintes et les contre-exemples sont courts ; la comparaison réciproque doit rester une preuve, non un dessin de courbe.'),
 'convex-hull':('reuse-after-reveal','Le triangle du cours illustre le barycentre à trois poids égaux dans la seconde variante indépendante. Le dessin reste dans la réponse.'),
 'cones':('text-only','Le rôle du coefficient nul et les tests de stabilité sont plus décisifs qu’une région coloriée.'),
 'extreme-points':('reuse-after-reveal','Le dessin original juxtapose les quatre sommets d’un carré et le cercle entièrement extrémal ; il soutient la distinction frontière/extrémalité après le raisonnement.'),
 'convex-functions':('text-only','Les branches affines et leurs pentes sont indiquées exactement ; aucune figure ne doit révéler le point anguleux avant la réponse.'),
 'differential-convexity':('text-only','La distinction positivité ponctuelle/minoration uniforme repose sur un calcul de courbure et une limite.'),
 'strict-strong-convexity':('text-only','Les courbures minimales et leurs limites ne seraient pas prouvées par une courbe tracée sur un intervalle fini.'),
 'quasiconvexity':('text-only','Les sous-niveaux sont explicitement des intervalles ou des unions ; leur écriture donne une décision exacte.'),
 'extended-functions':('text-only','Les valeurs infinies et le comportement au bord sont expliqués par sous-niveaux et suites, sans représentation graphique ambiguë.'),
 'inequalities':('text-only','Les poids, les exposants et les cas d’égalité sont l’objet à reconnaître dans chaque formule.'),
 'existence-minima':('text-only','Une suite minimisante distingue exactement infimum et minimum, alors qu’un tracé pourrait sembler atteindre une asymptote.'),
 'optimality':('text-only','Les signes des directions admissibles et les valeurs des contre-exemples sont donnés explicitement.'),
 'projection':('text-only','L’hyperplan est traité par appartenance et normalité, avec calcul du coefficient. La visualisation générale de projection est reprise dans la séparation.'),
 'gradient-descent':('text-only','Les activités demandent des pas et facteurs exacts ; une trajectoire particulière ne prouverait pas la convergence pour toute initialisation.'),
 'projected-gradient':('text-only','Les exemples scalaires montrent directement la descente puis la troncature, sans diagramme supplémentaire.'),
 'duality':('text-only','Chaque contrainte vient d’un vecteur test nommé ; les deux inclusions demeurent visibles dans le calcul.'),
 'separation':('reuse-after-reveal','Le diagramme original du disque montre le projeté p, le normal x-p et l’angle obtus avec y-p, exactement utilisés dans l’exemple résolu.')
}

# Bare numeric inputs check only these explicit quantities; proofs remain self-rated.
NUMERIC_TARGETS = {
 'norms:independent-1':'les deux normes, dans l’ordre euclidienne puis infinie',
 'norms:independent-2':'la constante optimale L',
 'topology:independent-1':'la limite inférieure',
 'differentiate:guided':'les deux composantes du gradient, dans l’ordre x puis y',
 'differentiate:independent-1':'les deux composantes du gradient, dans l’ordre x puis y',
 'differentiate:independent-2':'les deux composantes du gradient, dans l’ordre x puis y',
 'matrix-calculus:independent-1':'les deux composantes de la jacobienne ligne, dans l’ordre x puis y',
 'matrix-calculus:independent-2':'le coefficient numérique devant e',
 'quadratic-forms:guided':'l’abscisse du minimiseur',
 'quadratic-forms:independent-1':'les deux composantes du gradient, dans l’ordre x puis y',
 'quadratic-forms:independent-2':'la valeur minimale, puis la coordonnée y des minimiseurs',
 'spectral-sign:independent-1':'les deux valeurs propres, par ordre croissant',
 'convex-hull:guided':'les trois poids, dans l’ordre des sommets de l’énoncé',
 'convex-hull:independent-2':'les trois poids, dans l’ordre des sommets de l’énoncé',
 'extreme-points:independent-1':'le nombre de points extrémaux',
 'strict-strong-convexity:guided':'le plus grand module de forte convexité',
 'strict-strong-convexity:independent-1':'le plus grand module de forte convexité',
 'inequalities:independent-1':'la valeur minimale de la somme des carrés',
 'inequalities:independent-2':'la moyenne géométrique puis la moyenne arithmétique',
 'existence-minima:independent-1':'les coordonnées x et y du minimiseur, puis la valeur minimale',
 'optimality:independent-1':'les coordonnées x et y du minimiseur',
 'optimality:independent-2':'le minimiseur',
 'projection:guided':'les deux coordonnées du projeté',
 'projection:independent-1':'les deux coordonnées du projeté',
 'projection:independent-2':'les deux coordonnées du projeté',
 'gradient-descent:independent-1':'les deux coordonnées après le pas',
 'gradient-descent:independent-2':'le pas optimal',
 'projected-gradient:independent-1':'le premier puis le deuxième itéré',
 'separation:independent-1':'les deux coordonnées du projeté'
}
