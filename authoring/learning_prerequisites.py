"""Curated direct dependencies. Edges are mathematical prerequisites, not mastery propagation."""
PREREQUISITES={
'd1':[],'t1':['d1'],'d2':['d1'],'t2':['d2'],'d3':['d1'],'d4':['d3'],'d5':['d4'],'d6':[],
'd7':['d4'],'t3':['d7'],'p1':['d7'],'d8':['d7','p1'],'d9':['d5','d7'],'t4':['d9'],'t5':['d9'],
'd10':[],'d11':['d1'],'d12':['d10'],'d13':['d10'],'d14':['d12'],'p2':['d11','d14','d2'],'d15':['d12'],'t6':['d15','d11'],'t7':['d11','d14'],'c1':['t7','p2'],'d16':['d15'],'d17':['d16','d14'],'t8':['d16'],'c2':['t8','d17'],'t9':['p2','c1'],'t10':['d17','c1'],
'd18':[],'t11':['d18'],'d19':['t11'],'d20':['d18'],'d21':['d20'],'d22':[],'t12':['d18','d20'],'t13':['t12','d22'],'d23':['d18'],'t14':['d23','d22'],'d24':['d22'],'p3':['d24','d19','t14'],
'd25':[],'t15':['d25','d2'],'c3':['t15'],'p4':['t15','d2'],'d26':['d2'],'p5':['d26'],'p6':['d26'],'t16':['t15','d26'],'c4':['t16','p4'],'t17':['d26'],
'd27':[],'p7':['d27'],'p8':['d27'],
'd28':['d21'],'d29':['d28','d18'],'t18':['d28','d6'],'d30':['d22'],'t19':['d28','d30'],'d31':['d30'],'t20':['d31','t19'],'t21':['d31','p3'],'p9':['t21','d9'],'t22':['d28','p1'],'l1':['d28','d8'],'t23':['l1'],'p10':['l1','t22'],
'd32':[],'p11':['d32','d28'],'d33':['p11'],'d34':['d21'],'p12':['d34','d28'],'p13':['d1','p12'],'p14':['d34','t5'],'t24':['d34','d31'],'c5':['t24'],'p15':['t24','c5'],'t25':['d34','d9','d31'],'t26':['t25','t5'],
'd35':['d28'],'t27':['d35','d30'],'c6':['t27'],'t28':['d35'],'t29':['d35'],'t30':['d35'],'l2':['d35'],'t31':['d35','p2'],'c7':['t31'],'p16':['d35','t31'],'t32':['t31'],'t33':['d17','t31'],'p17':['t33','p16'],'d36':['d35','d2'],'p18':['d36','t31','t33'],'t34':['d35'],'t35':['d35','d8'],'t36':['d35','d13'],
'd37':[],'t37':['d37','d35'],'d38':['d37','d28'],'p19':['d38'],'d39':[],'d40':['d39'],'d41':['d39'],'t38':['d41','d35'],'t39':['t38','t18'],'d42':['d41','d7'],'d43':['d27'],'t40':['d43','d42','d37'],'t41':['l2','d8'],'t42':['t27','t25','t5'],'p20':['t27'],'p21':['p20'],'p22':['p21','d1'],'p23':['d35','d1'],
'd44':[],'d45':['d44'],'d46':['d44','d4'],'p24':['d46','d10'],'t43':['p24','d12'],'d47':['d14'],'t44':['t43','t10','d26'],'t45':['t10','p4','d47'],'t46':['t33','c7'],'d48':['d47','d46'],'t47':['t10','d26','d48'],'d49':['d5'],'t48':['d49','t5'],'t49':['d40','d43','d49','t4'],
'd50':['d28','d35'],'t50':['d50','d46'],'t51':['d35','d45'],'c8':['p18','t48','t51'],'d51':['d28','p2'],'t52':['d51','t31'],'d52':['d14','d1'],'l3':['d52','t9','t2'],'t53':['p18','l3','c7'],'p25':['t26','t25'],'t54':['t48','t51'],'d53':['t54'],'t55':['t54','t52'],'t56':['t55','t2'],'p26':['d51','t55'],'projected-gradient':['p26','d53']}
COMPETENCIES={
'norms':('Comparer et manipuler des normes','d1 t1 t2'),
'topology':('Vérifier fermeture, compacité et propriétés de limites','d7 p1 d9'),
'differentiate':('Calculer une différentielle et identifier son gradient','d11 p2 t7'),
'matrix-calculus':('Composer des jacobiennes et contrôler leurs dimensions','d14 t7'),
'quadratic-forms':('Développer et analyser une forme quadratique','p4 d26 t33'),
'spectral-sign':('Déterminer le signe d’une matrice symétrique','t15 t16 t17'),
'affine-geometry':('Construire un espace affine et identifier sa direction','d18 t11 t14'),
'convex-sets':('Vérifier la convexité d’un ensemble','d28 t18'),
'convex-hull':('Calculer une enveloppe convexe et ses représentations','d31 t20 t21'),
'cones':('Reconnaître un cône convexe et ses stabilités','d32 p11'),
'extreme-points':('Identifier des points extrémaux et utiliser une représentation','d34 p12 t25'),
'convex-functions':('Prouver la convexité par la définition et les opérations','d35 t27 t28 t29'),
'differential-convexity':('Choisir et appliquer un critère différentiel de convexité','t31 t32 t33'),
'strict-strong-convexity':('Distinguer convexité, stricte convexité et forte convexité','p16 d36 p18'),
'quasiconvexity':('Tester la quasi-convexité par les sous-niveaux','d38 p19'),
'extended-functions':('Manipuler domaines effectifs, épigraphes et semi-continuité','d39 d40 d41 d43 t40'),
'inequalities':('Construire une majoration par Jensen, Young ou une inégalité spectrale','t27 p20 p21 p22'),
'existence-minima':('Séparer existence, atteinte et unicité d’un minimum','t5 t48 t49 t51'),
'optimality':('Vérifier une condition d’optimalité dans son cadre admissible','t43 t44 t45 t50 t52'),
'projection':('Caractériser et calculer un projeté orthogonal','t54 d53 t55 t56'),
'gradient-descent':('Analyser un pas et la convergence d’une descente de gradient','d52 l3 t53 t15'),
'projected-gradient':('Interpréter une itération et un point fixe de gradient projeté','p26 projected-gradient'),
'duality':('Exploiter les inégalités qui définissent un cône dual','d32 p11 t18'),
'separation':('Construire une séparation à partir d’une projection','t55')}
REMINDER_MAP={
'td1:diff':['d11'],'td1:gradient':['d14'],'td1:diff-gradient':['p2'],'td1:method-linear':['td1:method-linear'],'td1:chain':['t7'],'td1:classification':['d26'],'td1:spectrum':['t16'],'td1:spectral-decomposition':['t15'],'td1:norm-axioms':['d1'],
'td2:convex-set':['d28'],'td2:convex-proof':['td2:convex-proof'],'td2:convex-hull':['d31'],'td2:minimal-hull':['t20'],'td2:distance-sets':['td2:distance-sets'],'td2:cone':['d32','p11'],'td2:closed-sequential':['p1','t3'],'td2:extreme-point':['d34'],
'td3:td3-convexite':['d35'],'td3:td3-quasiconvexite':['d38'],'td3:td3-simplexe':['d30'],'td3:td3-jensen':['t27'],'td3:td3-ordre-un':['t31'],'td3:td3-ordre-deux':['t33','p17'],'td3:td3-stricte':['d35'],
'td4:td4-minimum':['d44','d45','d46'],'td4:td4-compact':['d9','t4'],'td4:td4-level':['d39','d37'],'td4:td4-convex-gradient':['td4:td4-convex-gradient'],'td4:td4-hessian-test':['t45','t47','t17'],'td4:td4-direction':['td4:td4-direction'],
'td5:td5-spectral':['td5:td5-spectral'],'td5:td5-rayleigh':['p4'],'td5:td5-condition':['td5:td5-condition']}
EXTRA_RECALL=[
('td1:method-linear','differentiate',2,r'À partir de $f(x+h)-f(x)$, comment identifier une différentielle sans supposer à l’avance la formule du gradient ?', 'Isoler une partie linéaire et contrôler un reste petit devant la norme.',['d11','p2']),
('td2:convex-proof','convex-sets',2,r'Quel premier geste issu de la définition permet de prouver directement qu’un ensemble donné par des contraintes est convexe ?', 'Tester une combinaison de deux points arbitraires dans chaque contrainte.',['d28']),
('td2:distance-sets','norms',2,r'Comment définir la distance entre deux parties non vides de $\mathbb R^n$ ? Comment justifier une valeur exacte lorsque la borne est atteinte ?', 'Comparer tous les couples puis exhiber un couple qui atteint la minoration.',['d3']),
('td4:td4-convex-gradient','differential-convexity',2,r'Pour $f:\mathbb R^n\to\mathbb R$ convexe et différentiable, quelle minoration affine du cours relie $f(y)$ au gradient en $x$ ?', 'Appliquer le quotient de convexité sous la seule hypothèse de différentiabilité.',['d35','p2']),
('td4:td4-direction','differentiate',2,r'Si $f:\mathbb R^n\to\mathbb R$ est différentiable, quelle limite décrit sa variation le long d’une direction $d$ ? Quelles directions de segment restent admissibles dans un convexe ?', 'Relier la différentielle à une direction et vérifier son admissibilité géométrique.',['p2','d28']),
('td5:td5-spectral','quadratic-forms',2,r'Pour $A\succ0$ et $x=\sum_i z_i u_i$ dans une base propre orthonormée, exprimer $\|x\|^2$, $\langle Ax,x\rangle$ et $\langle A^{-1}x,x\rangle$.', 'Transférer les valeurs propres à trois formes diagonales, dont celle de l’inverse.',['t15','c4']),
('td5:td5-condition','gradient-descent',2,r'Définir le conditionnement spectral d’une matrice symétrique définie positive. Que signifie qu’il vaut un ?', 'Comparer les deux courbures extrêmes et reconnaître le cas scalaire.',['t15','t16'])]

# These are explicitly assumed facts, not numbered BACO statements. Usage refs
# identify where the assumption is needed; they do not pretend to define it.
EXTERNAL_FOUNDATIONS=[
 ('vector-spaces','Espaces vectoriels, sous-espaces, bases et dimension',
  'Manipuler les combinaisons linéaires, une base et la dimension d’un sous-espace.', ['d18','d22']),
 ('matrix-operations','Produit matriciel, transposition, inverse, trace et déterminant',
  'Contrôler les dimensions des produits, la transposition et les opérations matricielles usuelles.', ['d14','d25','t17']),
 ('linear-maps','Applications linéaires, noyau, image et théorème du rang',
  'Reconnaître une application linéaire et relier son noyau à ses solutions et à son rang.', ['d11','t11']),
 ('orthogonal-complements','Orthogonal d’un sous-espace et noyau d’une forme linéaire',
  'Pour a non nul, utiliser (ker a^T) perpendiculaire = Vect(a) dans un calcul de projection affine.', ['t55']),
 ('real-limits','Limites réelles, continuité et opérations sur les limites',
  'Passer à la limite dans les sommes et produits, et reconnaître la continuité d’une application.', ['p1','d10','t5']),
 ('real-order','Ordre réel, bornes supérieure et inférieure et complétude',
  'Manipuler les quantificateurs d’un infimum ou supremum et les bornes de suites monotones.', ['d27','d44']),
 ('one-variable-calculus','Dérivation usuelle, accroissements finis et intégration sur un segment',
  'Appliquer les résultats élémentaires à une fonction réelle d’une variable obtenue par restriction à une droite.', ['t9','t10'])
]
EXTERNAL_DEPENDENCIES={
 'd1':['vector-spaces'],'d2':['matrix-operations'],'d6':['vector-spaces'],
 'p1':['real-limits'],'t5':['real-limits'],'d10':['real-limits'],
 'd11':['linear-maps','real-limits'],'d18':['vector-spaces'],
 'd22':['vector-spaces'],'d25':['matrix-operations'],'t17':['matrix-operations'],
 'd27':['real-order'],'d32':['vector-spaces'],'d39':['real-order'],
 'd44':['real-order'],'t9':['one-variable-calculus'],'t10':['one-variable-calculus']
}

REMINDER_DEDUP_RATIONALES={
 'td1:diff':'Même application linéaire unique et même reste o(normeh) que la définition du cours, sur un ouvert; seul le nom du point change.',
 'td1:gradient':'Même matrice p par n et même convention de gradient colonne; changement de lettre sans changement de type.',
 'td1:diff-gradient':'Même identification Df(x)h = Jf(x)h et produit scalaire dans le cas scalaire, sous différentiabilité.',
 'td1:chain':'Même chaîne C1 sur des ouverts et même ordre des deux jacobiennes; les lettres des fonctions sont permutées sans changer la composition.',
 'td1:classification':'Les cinq classes et leurs quantificateurs sur les formes quadratiques coïncident; le rappel ne définit pas un nouvel ordre matriciel.',
 'td1:spectrum':'Les cinq critères utilisent les mêmes valeurs propres extrêmes et les mêmes inégalités strictes ou larges.',
 'td1:spectral-decomposition':'Même diagonalisation orthogonale réelle. La conservation de norme découle de Q transposée Q = I déjà présent dans cette représentation.',
 'td1:norm-axioms':'Les trois axiomes, la valeur absolue du scalaire et le domaine réel sont identiques à la définition canonique.',
 'td2:convex-set':'Même fermeture de chaque segment pour t dans [0,1], avec les deux points arbitraires dans C.',
 'td2:convex-hull':'Même union des combinaisons finies à poids non négatifs de somme un; même convention Conv(vide)=vide.',
 'td2:minimal-hull':'Même propriété de plus petit convexe contenant S, exprimée par une implication d’inclusion plutôt que par une intersection.',
 'td2:cone':'Le rappel combine exactement la définition de cône, y compris le cas vide, et le critère d’addition du cône convexe; les deux connaissances sont reliées.',
 'td2:closed-sequential':'Le critère séquentiel et la stabilité des intersections de fermés sont deux énoncés distincts du cours, tous deux reliés.',
 'td2:extreme-point':'La définition du cours pour une partie quelconque est ici spécialisée à une partie convexe; le test de segment strict et la conclusion u=v=x sont inchangés.',
 'td3:td3-convexite':'Même inégalité de convexité après échange des poids t et 1-t; la carte cible uniquement la convexité, pas la stricte convexité du même callout source.',
 'td3:td3-quasiconvexite':'Même définition par convexité de tous les sous-niveaux d’une fonction réelle sur un convexe.',
 'td3:td3-simplexe':'Le simplexe des poids non négatifs de somme un est exactement celui de la définition de combinaison convexe.',
 'td3:td3-jensen':'Même combinaison finie, mêmes poids du simplexe et même fonction convexe; aucune nouvelle condition d’égalité n’est ajoutée.',
 'td3:td3-ordre-un':'Mêmes hypothèses ouvert convexe et classe C1, même équivalence avec la minoration affine globale.',
 'td3:td3-ordre-deux':'Le rappel combine le critère PSD équivalent et la condition PD suffisante de stricte convexité. Les deux sources sont reliées, sans transformer la seconde implication en équivalence.',
 'td3:td3-stricte':'Même définition stricte, avec points distincts et poids dans (0,1); seule la carte atomique de stricte convexité est reliée.',
 'td4:td4-minimum':'Le rappel rassemble minimiseur global, minimum local et distinction valeur/point/infimum; les trois connaissances correspondantes sont reliées.',
 'td4:td4-compact':'Le cadre fermé et borné de dimension finie est la définition de compact du cours; la conclusion est exactement sa propriété séquentielle.',
 'td4:td4-level':'Le domaine effectif correspond exactement à la définition étendue du cours. Le sous-niveau réemploie la même inégalité large avec valeurs étendues; cette extension de notation ne change pas le test f(x) inférieur ou égal à alpha.',
 'td4:td4-hessian-test':'Les critères suffisants et le cas indéfini reprennent deux théorèmes. Le test 2 par 2 reprend Sylvester; les cartes de compréhension reliées couvrent le déterminant négatif et le cas singulier non concluant.',
 'td5:td5-rayleigh':'Même encadrement spectral pour toute matrice symétrique; l’ordre décroissant des indices dans le TD ne modifie pas les deux bornes.'
}
REMINDER_CARD_IDS={
 'td1:diff':['recall:cours-d11'],'td1:gradient':['recall:cours-d14'],
 'td1:diff-gradient':['recall:cours-p2'],'td1:chain':['recall:cours-t7'],
 'td1:classification':['recall:cours-d26'],'td1:spectrum':['recall:cours-t16'],
 'td1:spectral-decomposition':['recall:cours-t15'],'td1:norm-axioms':['recall:cours-d1'],
 'td2:convex-set':['recall:cours-d28'],'td2:convex-hull':['recall:cours-d31'],
 'td2:minimal-hull':['recall:cours-t20'],'td2:cone':['recall:cours-d32','recall:cours-p11'],
 'td2:closed-sequential':['recall:cours-p1','recall:cours-t3'],'td2:extreme-point':['recall:cours-d34'],
 'td3:td3-convexite':['recall:cours-d35'],'td3:td3-quasiconvexite':['recall:cours-d38'],
 'td3:td3-simplexe':['recall:cours-d30'],'td3:td3-jensen':['recall:cours-t27'],
 'td3:td3-ordre-un':['recall:cours-t31'],'td3:td3-ordre-deux':['recall:cours-t33','recall:cours-p17'],
 'td3:td3-stricte':['recall:strict-convex-definition'],
 'td4:td4-minimum':['recall:cours-d44','recall:cours-d45','recall:cours-d46'],
 'td4:td4-compact':['recall:cours-d9','recall:cours-t4'],
 'td4:td4-level':['recall:cours-d39','recall:cours-d37'],
 'td4:td4-hessian-test':['recall:cours-t45','recall:cours-t47','recall:cours-t17','understanding:singular-hessian-inconclusive','understanding:symmetric-two-by-two'],
 'td5:td5-rayleigh':['recall:cours-p4']
}
