#!/usr/bin/env python3
"""Record the substantive V1.1 correction review separately from syntax QA."""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
NOTES={
"td1:e1":"Les sept différentielles ont été reconstruites. La quadratique non symétrique donne (A+Aᵀ)/2 ; la norme traite séparément zéro ; log-sum-exp conserve le dénominateur strictement positif. Pour log det, le développement en colonnes à l’identité puis le produit scalaire de Frobenius donnent X⁻¹ sur Sⁿ₊₊.",
"td1:e2":"L’ordre J_f(u(x,y)) J_u(x,y) et les deux points d’évaluation ont été contrôlés. Les dimensions et l’identification des quatre dérivées partielles concordent avec l’énoncé.",
"td1:e3":"Le contre-exemple défini positif à coefficient hors diagonale négatif a une forme quadratique strictement positive. Les signes diagonaux suivent des tests e_i ; deux signes opposés imposent l’indéfinition. Le cas n=1 est distingué.",
"td1:e4":"Les formes quadratiques de A+B, AAᵀ et de la matrice diagonale par blocs ont été développées. La condition de positivité stricte de AAᵀ est le noyau nul de Aᵀ, donc le rang plein en lignes ; les deux sens pour les blocs sont justifiés.",
"td1:e5":"La racine spectrale inversible de M est construite puis la séparation, l’homogénéité et l’inégalité triangulaire sont transportées depuis la norme euclidienne. La stricte positivité des valeurs propres justifie l’inversibilité.",
"td1:e6":"L’encadrement spectral suit d’une base orthonormée et de coefficients carrés positifs. Le sous-niveau est inclus dans la boule de rayon sqrt(alpha/lambda_min), dont le dénominateur est strictement positif.",
"td2:e1":"Chaque combinaison affine reste dans la droite, l’hyperplan ou le demi-espace indiqué. Pour les boules ouvertes et fermées, les inégalités stricte et large sont distinguées et les extrémités du segment restent admissibles.",
"td2:e2":"Les témoins des trois opérations, intersection, somme et produit, sont correctement recombinés. La somme ne confond pas somme vectorielle et produit cartésien ; les cas vides n’introduisent pas de témoin inexistant.",
"td2:e3":"La preuve conserve la même première coordonnée dans C₁ et C₂. C’est la condition essentielle à la somme partielle ; les deux secondes coordonnées se recombinent avec les mêmes poids.",
"td2:e4":"Les quatre identités ont été vérifiées par inclusions et combinaisons finies. Le produit utilise les poids alpha_i beta_j, positifs et de somme un. Le contexte de la seconde inclusion a été réintroduit sans transition réciproque prématurée dans la carte isolée.",
"td2:e5":"Q fournit un contre-exemple stable par demi-somme. Dans le cas fermé, la récurrence sur les points dyadiques, puis la limite de floor(2^k t)/2^k, établissent la convexité sans supposer celle-ci au départ.",
"td2:e6":"Cauchy-Schwarz donne la borne inférieure ; une translation parallèle à a réalise cette borne. La division par ||a||² exige a non nul. Le cas a=0 et la convention inf(vide)=+infini sont déjà traités dans la correction et sont maintenant explicites au recto.",
"td2:e7":"Le développement des distances et la complétion du carré ont été recalculés. Le signe de 1-theta² distingue demi-espace, boule fermée et extérieur d’une boule ouverte. La prolongation theta>1, malgré l’intervalle initial de la feuille, est annoncée au recto.",
"td2:e8":"La convexité des deux cônes de matrices suit des formes quadratiques ; seul le cône semi-défini est déclaré stable par le facteur nul. La fermeture est obtenue par limites, et A+epsilon I approche toute matrice semi-définie positive par des matrices définies positives.",
"td2:e9":"Le cône normal est une intersection de demi-espaces homogènes fermés. Pour un point extérieur, il est vide selon la définition de la feuille ; cela reste un cône selon la convention vacuement vraie du cours.",
"td2:e10":"Les bornes intérieure et extérieure sur K rendent la jauge finie et séparante. L’homogénéité utilise la symétrie. L’inégalité triangulaire emploie des échelles approchées, sans supposer que l’infimum est atteint ni que K est fermé.",
"td2:e11":"Les deux inclusions entre la boule unité de la norme 1 et l’enveloppe des quatre points ont été contrôlées. Les sommets sont extrémaux ; chaque autre point, y compris sur une arête, admet une décomposition non triviale.",
"td2:e12":"Le dual est fermé et convexe même sans convexité initiale ; le sens de l’inclusion est inversé. L’autodualité de Lorentz est établie par Cauchy-Schwarz et un point test adapté, avec vecteur nul séparé. Le dual du cône de norme 1 utilise la norme infinie et les vecteurs signés de la base.",
"td3:e1":"La définition est appliquée séparément à l’application affine, la norme et le maximum de coordonnées. Le passage au maximum repose sur une même borne valable pour chaque coordonnée.",
"td3:e2":"La convexité de l’épigraphe découle de Jensen ; la réciproque choisit exactement les points (x,f(x)) et (y,f(y)). Les domaines et les coefficients sont conservés dans les deux sens.",
"td3:e3":"La preuve extrapole au-delà d’un segment, utilise la majoration globale puis fait tendre le coefficient vers zéro. L’échange des deux points donne l’égalité ; la majoration est requise sur tout Rⁿ.",
"td3:e4":"Le niveau max(f(x),f(y)) rend les deux points admissibles dans le même sous-niveau. Les deux sens établissent précisément la quasi-convexité, sans la confondre avec la convexité de f.",
"td3:e5":"Les poids de la corde sont obtenus en résolvant l’équation affine. Les deux inégalités de pentes résultent de divisions par x-a et b-x strictement positifs ; l’usage des extrémités est correctement restreint.",
"td3:e6":"Le déterminant a été développé avec son signe. Sa positivité équivaut exactement à la borne de la corde au point intermédiaire ; le sens réciproque et les cas limites de Jensen sont traités.",
"td3:e7":"Le sens direct intègre Jensen. La réciproque transforme l’inégalité sur chaque sous-segment, puis construit un intervalle de niveau strictement positif ; la continuité fournit ses extrémités et l’intégrale donne la contradiction. Aucune convexité du résidu n’est supposée.",
"td3:e8":"L’extrapolation et la combinaison convexe inverse utilisent des poids admissibles. La condition que le point extrapolé reste dans C est conservée ; le choix alpha=(1-t)/t reconstitue Jensen dans la réciproque.",
"td3:e9":"La preuve distingue l’application de la monotonie puis de la convexité de la fonction extérieure. L’intervalle contenant f(C) contient aussi la combinaison des deux valeurs, ce qui justifie la seconde étape.",
"td3:e10":"Jensen appliqué à -log donne la moyenne géométrique pondérée. Les facteurs nuls et les poids nuls sont isolés, avec convention explicite pour les facteurs de poids nul, avant de passer au cas équipondéré.",
"td3:e11":"Les poids 1/p et 1/q et les valeurs a^p et b^q transforment exactement l’inégalité arithmético-géométrique en Young. Le rappel isolé a été restreint à des poids strictement entre zéro et un afin d’éviter tout 0^0 inutile.",
"td3:e12":"Les dérivées secondes des trois fonctions scalaires ont été vérifiées avec leurs domaines ; la puissance est prolongée au bord par continuité. Pour x²/y, la forme quadratique de la Hessienne est un carré sur y>0.",
"td3:e13":"Les limites unilatérales des quotients de pentes donnent les bornes par f′(a) et f′(b). La croissance de f′ implique la positivité de f″ là où elle existe. Le rappel des pentes possède désormais ses propres variables et hypothèses.",
"td3:e14":"Le changement de variable F(x)=int_0^1 f(tx) dt conserve un intervalle fixe. Jensen s’intègre avec des coefficients indépendants de t ; le domaine x>0 est maintenu.",
"td3:e15":"Les huit preuves ont été reconstruites : identité quadratique du défaut de Jensen ; stricte convexité ; critère du premier ordre ; monotonie forte par intégration ; critère hessien sur un ouvert ; somme ; exemple strict non uniformément fort ; modules de la quadratique. Les erreurs de domaine et de module fixé de la feuille sont explicitement qualifiées. Les questions 7 et 8 sont sur Rⁿ, et la nouvelle portée de g en 6 est annoncée.",
"td3:e16":"La somme des deux inégalités du premier ordre donne la monotonie. La rotation en dimension deux est monotone mais ne peut être un gradient, par incompatibilité des dérivées croisées. La différentiabilité de f, absente de la feuille, est explicitement requise.",
"td3:e17":"La fonction est une somme de perspectives scalaires s²/t composées avec des applications affines. Le dénominateur est positif sur le demi-espace considéré ; le segment y reste, ce qui permet d’appliquer la convexité scalaire à chaque terme.",
"td4:e1":"La minoration est démontrée avant la construction de la suite minimisante. Une sous-suite convergente et la continuité produisent le minimum sur le compact non vide, sans utiliser circulairement le résultat à prouver.",
"td4:e2":"L’équivalence coercivité/sous-niveaux bornés respecte les quantificateurs. Pour la fonction propre sci, l’infimum éventuellement -infini est traité puis exclu par la propriété de fonction propre. La restriction au fermé se réduit à un compact ; l’exemple vérifie toutes les hypothèses.",
"td4:e3":"Le segment près d’un minimum local donne la minimalité globale. L’ensemble des minimiseurs est convexe même s’il est vide ; la stricte convexité donne au plus un point. La convexité forte sur Rⁿ produit une minoration quadratique coercive, puis existence et unicité sur C fermé convexe non vide.",
"td4:e4":"Les cinq systèmes de gradient nul et leurs Hessiennes ont été recalculés. Les points selles sont justifiés par des directions de signes opposés ; les minimums locaux et globaux sont distingués, notamment pour le premier polynôme non minoré.",
"td4:e5":"Les premières n-1 équations imposent x_i=0 sauf éventuellement x_n=-1 ; la dernière dérivée exclut cette exception. La positivité près de zéro établit le minimum local strict ; une direction avec x_n<-1 donne des valeurs arbitrairement négatives, puisque n>=2.",
"td4:e6":"Stationnarité, optimalité sous A semi-définie, compatibilité avec l’image, minoration et coercivité ont été vérifiées séparément. La nécessité de coercivité utilise une direction non positive. L’homogénéisation de f avec une coordonnée supplémentaire traite aussi la coordonnée nulle par continuité.",
"td4:e7":"Gradient, Hessienne et équations normales concordent. L’égalité des noyaux donne l’égalité des images et l’existence sans hypothèse de rang ; l’unicité équivaut à l’injectivité. La régularisation ajoute lambda||v||² et rend le système inversible.",
"td4:e8":"Une dérivée unilatérale le long d’un segment admissible donne le bon signe de stationnarité, même au bord. La convexité rend cette condition suffisante. Dans l’intérieur les deux directions donnent un gradient nul ; sur un espace affine elles donnent l’orthogonalité à sa direction.",
"td4:e9":"Les variations coordonnées admissibles donnent égalité sur les coordonnées positives et inégalité sur les coordonnées nulles. La réciproque est obtenue par sommation de termes non négatifs. Le rappel de stationnarité est maintenant défini, avec domaine, plutôt qu’affirmé sans condition.",
"td4:e10":"La direction de la contrainte est ker(aᵀ), et son orthogonal est Vect(a). Les composantes strictement positives de a autorisent les divisions ; l’équivalence des rapports est exactement l’orthogonalité du gradient.",
"td4:e11":"Les transferts de masse entre une coordonnée positive et les autres donnent un multiplicateur commun et les inégalités actives. La réciproque est vérifiée par sommation. Le seuil de projection est unique par monotonie stricte au niveau 1 ; l’exemple donne (0.7,0.3,0).",
"td4:e12":"Existence et unicité viennent de coercivité et stricte convexité. Le signe du critère variationnel a été contrôlé ; deux points tests donnent la non-expansivité. Les trois formules sont obtenues séparément : contraintes coordonnées, distance radiale et orthogonalité affine. Pour l’hyperplan, le coefficient lambda est déterminé par l’appartenance à C, sans saut de calcul.",
"td4:e13":"Le segment différentie seulement g et utilise la convexité de h, y compris aux valeurs étendues. L’appartenance de x-bar au domaine de h est explicite. Pour la réciproque de (F), le théorème des accroissements finis suffit ; aucune continuité du gradient non donnée n’est ajoutée.",
"td5:e1":"Cauchy-Schwarz appliqué aux coordonnées spectrales donne la borne inférieure. La borne t+Mm/t<=M+m est sommée sur le spectre ; 4ab<=(a+b)² donne Kantorovich avec le facteur exact. Tous les dénominateurs sont strictement positifs pour x non nul.",
"td5:e2":"L’expansion quadratique autour de x* justifie les identités. Le pas optimal, la récurrence du gradient et l’orthogonalité sont exacts. Kantorovich donne la contraction ((kappa-1)/(kappa+1))² ; la borne en position et la borne logarithmique d’itérations en découlent avec kappa=1 et l’arrêt exact traités séparément.",
"td5:e3":"L’invariant x_k²=gamma² y_k² donne un pas constant avant arrêt et les deux récurrences signées. Les formules de f et du rapport ont été vérifiées pour gamma de part et d’autre de 1. Pour gamma=1, le quotient n’est plus calculé après l’arrivée à zéro ; le rapport 0/0 n’est pas déclaré égal à zéro.",
"td5:e4":"La diagonalisation de e_{k+1}=(I-tA)e_k donne les conditions nécessaires et suffisantes pour toute initialisation. Le maximum sur les valeurs propres est celui des deux extrémités ; son minimum est en 2/(lambda_max+lambda_min). La comparaison distingue le facteur garanti de la performance effective de chaque méthode."
}
qdata=json.loads((ROOT/"content/learning/questions.json").read_text())
coverage=json.loads((ROOT/"quality/question-coverage.json").read_text())
entries=[]
for item in coverage["ledger"]:
    uid=item["td"]+":e"+item["exercise"][4:]
    assert uid in NOTES
    questions=[q for q in qdata["questions"] if q["id"] in item["unit_ids"]]
    qualifications=[{"item_id":q["id"],"kind":a["kind"],"text":a["block"]["source"]}
                    for q in questions for a in q["front_context_additions"]
                    if a["kind"] in ["necessary-qualification","domain-convention","local-notation","iteration-convention"]]
    entries.append({"exercise_id":uid,"source_pdf":item["source_pdf"],"pdf_pages":item["pdf_pages"],
                    "source_json_sha256":item["source_sha256"],"units":item["unit_ids"],
                    "status":"pass-with-explicit-qualifications" if qualifications else "pass",
                    "mathematical_check":NOTES[uid],"qualifications":qualifications,
                    "course_knowledge_used":sorted({k for q in questions for k in q["knowledge_ids"]})})
pdfdir=ROOT.parent/"baco-v2-official/[26-27] Bases d'analyse convexe et optimisation/TD"
sources=[{"path":str(pdfdir/f"TD{i}.pdf"),"sha256":hashlib.sha256((pdfdir/f"TD{i}.pdf").read_bytes()).hexdigest(),
          "pages_visually_inspected":list(range(1,{1:1,2:2,3:3,4:4,5:2}[i]+1))} for i in range(1,6)]
report={"schema_version":1,"status":"pass-with-documented-source-qualifications","reviewer":"exercise_mapping",
        "independence":"This reviewer did not author the pre-existing V1.1 corrections. The new question extraction and context additions were authored by this reviewer and require the separate backend/root review; they are not described as independently approved here.",
        "scope":"All 52 original exercise statements, all complete V1.1 corrections and all 126 explicit leaf tasks. Mathematical reasoning was read and reconstructed, distinct from structural tests.",
        "source_materials":sources,
        "course_checks":"Canonical course callouts were checked for the used criteria. Original lectures_temp.pdf text confirms section 3.3 uses an open convex domain, the strong-convexity criteria, proper sci coercive existence and the complete closed-convex nonempty projection hypotheses.",
        "pedagogy_checks":"Course principle before transformation; valid direction of implications; positive divisors and boundary cases; explicit prior results in isolated cards; concise comments and preserved original corrections.",
        "questions_sha256":hashlib.sha256((ROOT/"content/learning/questions.json").read_bytes()).hexdigest(),
        "exercises_reviewed":len(entries),"explicit_leaves_reviewed":len(qdata["questions"]),"entries":entries}
assert len(entries)==52
(ROOT/"quality/v2/current-corrections-review.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"exercises":len(entries),"leaves":len(qdata["questions"]),"status":report["status"]}))
