#!/usr/bin/env python3
"""Materialize the reviewed, explicit BACO question-span registry.

Boundaries and complexity rationales below were authored against all five PDFs
and the frozen V1.1 JSON, not inferred from paragraph positions or a regex.
Original source documents are never modified. Character slices preserve exact
source text, including nested TD4 (4)(a-c) in one paragraph.
"""
from __future__ import annotations
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = {i: json.loads((ROOT / f"content/td{i}.json").read_text()) for i in range(1, 6)}
SOURCE_SHA = {i: hashlib.sha256((ROOT / f"content/td{i}.json").read_bytes()).hexdigest() for i in DOCS}
QUESTIONS = []
LEDGER = []

def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

def get(td, pointer):
    value = DOCS[td]
    for part in pointer.strip("/").split("/"):
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value

def ref(td, block, child=None, start=None, end=None):
    pointer = f"/blocks/{block}" + (f"/children/{child}" if child is not None else "")
    b = get(td, pointer)
    result = {"path": f"content/td{td}.json", "pointer": pointer, "sha256": digest(b)}
    if start is not None or end is not None:
        s = b["source"]
        if isinstance(start, str): start = s.index(start)
        if isinstance(end, str): end = s.index(end)
        result["source_slice"] = [0 if start is None else start, len(s) if end is None else end]
    return result

def materialize(r):
    td = int(Path(r["path"]).stem[2:])
    b = copy.deepcopy(get(td, r["pointer"]))
    assert digest(b) == r["sha256"]
    if "source_slice" in r:
        start, end = r["source_slice"]
        assert 0 <= start < end <= len(b["source"])
        b["source"] = b["source"][start:end]
    return b

def refs(td, blocks):
    return [ref(td, b) for b in blocks]

def children(td, block, start, end):
    return [ref(td, block, c) for c in range(start, end)]

def addition(source, reason, references, kind="prior-result"):
    return {"block": {"type": "paragraph", "source": source}, "reason": reason,
            "source_refs": references, "kind": kind, "provenance": "DERIVED"}

def unit(td, ex, label, statement, answer, complexity, rationale, competencies,
         knowledge, *, context=(), back_context=(), additions=(), depends=(), mark=None, page=1):
    """All refs supplied explicitly; no automatic boundary detection."""
    suffix = ":" + ":".join(["q" + label[0]] + label[1:]) if label else ""
    uid = f"td{td}:e{ex}" + suffix
    lab = "".join(f"({x})" for x in label) if label else "Exercice entier"
    blocks = DOCS[td]["blocks"]
    exblock = next(b for b in blocks if b.get("id") == f"exo-{ex}")
    allfront = list(context) + list(statement)
    allback = list(back_context) + list(answer)
    if mark is None:
        first = statement[0]
        p = first["pointer"]
        source = get(td, p).get("source", "")
        source_label = f"({label[-1]})" if label else None
        token = r"\textbf{" + source_label + "}" if label else ""
        start = source.index(token) if label else 0
        mark = {"pointer": p, "source_start": start, "source_label": source_label,
                "label_occurrence": 0, "label": lab, "sha256": digest(get(td, p))}
    record = {
        "id": uid, "type": "exercise", "td": f"td{td}", "exercise": f"exo-{ex}",
        "exercise_number": ex, "label": lab, "starred": "★" in exblock["title"],
        "parent_id": (f"td{td}:e{ex}" + (":q" + label[0] if len(label) > 1 else "")) if label else None,
        "revision": "1", "status": "active", "complexity": complexity,
        "complexity_rationale": rationale, "complexity_reviewed": True,
        "competencies": ["competency:" + c for c in competencies],
        "knowledge_ids": ["cours:" + k for k in knowledge],
        "prerequisites": ["cours:" + k for k in knowledge],
        "chapter": {1: 1, 2: 2, 3: 3, 4: 4, 5: 4}[td],
        "order": len(QUESTIONS) + 1,
        "source_refs": [{"path": f"content/td{td}.json", "anchor": f"exo-{ex}",
                         "pdf": f"TD{td}.pdf", "pdf_page": page, "source_sha256": SOURCE_SHA[td]}],
        "statement_spans": list(statement), "context_spans": list(context),
        "correction_spans": list(answer), "back_context_spans": list(back_context),
        "front_refs": allfront, "back_refs": allback,
        "front_context_additions": list(additions), "back_context_additions": [],
        "front_blocks": [copy.deepcopy(a["block"]) for a in additions] + [materialize(r) for r in allfront],
        "back_blocks": [materialize(r) for r in allback], "mark_anchor": mark,
        "depends_on_questions": list(depends),
        "leaf_ids": [uid],
        "grouping_rationale": "Une question explicite de la feuille." if label else "Exercice sans sous-question numérotée : une unité cohérente conserve l’ensemble de la tâche.",
        "mathematical_review": {"status": "reviewed", "reviewer": "exercise_mapping",
                                "scope": "Prompt, exact original correction, source context, logical dependencies and intrinsic complexity."},
    }
    record["semantic_sha256"] = digest({"front": record["front_blocks"], "back": record["back_blocks"]})
    assert record["front_blocks"] and record["back_blocks"]
    QUESTIONS.append(record)

def numbered(td, ex, context_blocks, correction_block, rows, comp, knowledge, page=1, back_shared=()):
    for q, stmt, crange, c, why in rows:
        unit(td, ex, [str(q)], refs(td, stmt), children(td, correction_block, *crange), c, why,
             comp, knowledge, context=refs(td, context_blocks),
             back_context=children(td, correction_block, *back_shared) if back_shared else (), page=page)

def whole(td, ex, statement_blocks, correction_block, complexity, rationale, comp, knowledge, page=1, **kw):
    unit(td, ex, [], refs(td, statement_blocks), children(td, correction_block, 0, len(get(td, f"/blocks/{correction_block}")["children"])), complexity, rationale, comp, knowledge, page=page, **kw)

# TD 1: differential calculus and symmetric matrices.
numbered(1, 1, [9], 17, [
    (1,[10],(0,4),2,"Identifier la partie linéaire d’une application linéaire et la représenter par le gradient."),
    (2,[11],(4,8),2,"Identifier une application linéaire vectorielle à partir de l’accroissement affine."),
    (3,[12],(8,14),3,"Développer une quadratique non symétrique, contrôler le reste puis spécialiser au cas symétrique."),
    (4,[13],(14,18),3,"Développer une norme au carré et transposer correctement pour identifier le gradient."),
    (5,[14],(18,24),3,"Combiner la règle de chaîne hors de zéro et un test séparé de non-différentiabilité en zéro."),
    (6,[15],(24,28),4,"Reconnaître deux compositions successives, dériver une somme d’exponentielles puis normaliser."),
    (7,[16],(28,36),5,"Construire le développement du déterminant à l’identité puis identifier le gradient matriciel de Frobenius."),
], ["differentiate"], ["cours-d11","cours-d14","cours-t7"])
QUESTIONS[6]["competencies"].append("competency:matrix-calculus")
whole(1,2,[19,20,21],22,3,"Composer les jacobiennes dans le bon ordre et les évaluer aux deux points correspondants.",["differentiate"],["cours-t7","cours-d14"])
numbered(1,3,[],32,[
    (1,[29],(0,4),3,"Construire une forme quadratique positive avec un coefficient hors diagonale négatif, et distinguer n=1."),
    (2,[30],(4,8),2,"Tester la définition de positivité sur les vecteurs de la base canonique."),
    (3,[31],(8,13),3,"Appliquer les tests diagonaux aux signes négatifs puis exhiber deux directions de signes opposés."),
],["quadratic-forms","spectral-sign"],["cours-d26"])
numbered(1,4,[],38,[
    (1,[34],(0,3),2,"Décomposer la forme quadratique d’une somme et vérifier la symétrie."),
    (2,[35],(3,7),4,"Transformer la forme en norme carrée puis relier positivité stricte, noyau et rang."),
    (3,[36,37],(7,10),3,"Écrire la forme d’une matrice par blocs et établir les deux sens en annulant chaque composante."),
],["quadratic-forms"],["cours-d26","cours-t16"])
whole(1,5,[43],44,4,"Construire une transformation inversible par diagonalisation puis transporter les trois axiomes d’une norme.",["norms","spectral-sign"],["cours-d1","cours-t15","cours-t16"])
numbered(1,6,[46],50,[
    (1,[47,48],(0,3),3,"Passer en base propre orthonormée et encadrer une somme à coefficients positifs."),
    (2,[49],(3,6),2,"Utiliser la minoration spectrale strictement positive pour obtenir un rayon uniforme."),
],["spectral-sign"],["cours-t15","cours-t16","cours-d5"])

# TD 2: set convexity, hulls, gauges, cones.
numbered(2,1,[5],10,[
    (1,[6],(0,3),2,"Recombiner les paramètres de deux points d’une droite."),
    (2,[7],(3,6),3,"Appliquer l’inégalité triangulaire et traiter séparément la frontière du cas ouvert."),
    (3,[8],(6,9),2,"Utiliser la linéarité pour conserver une équation affine."),
    (4,[9],(9,12),2,"Utiliser la linéarité et le signe des poids pour conserver une inégalité affine."),
],["convex-sets"],["cours-d28","cours-d1"])
whole(2,2,[12],13,3,"Construire la combinaison convexe dans une intersection, une somme et un produit sans confondre leurs coordonnées.",["convex-sets"],["cours-d28","cours-d6"])
whole(2,3,[15,16,17],18,4,"Décomposer deux points tout en conservant une même première coordonnée dans les deux ensembles.",["convex-sets"],["cours-d28","cours-d6"])
numbered(2,4,[23],28,[
    (1,[24],(0,1),2,"Transporter une combinaison convexe par l’inclusion des générateurs."),
    (2,[25],(1,6),4,"Établir deux inclusions et construire des poids produits pour recombiner deux représentations."),
    (3,[26],(6,7),2,"Appliquer la minimalité de l’enveloppe à un ensemble déjà convexe."),
    (4,[27],(7,11),4,"Synchroniser deux familles de poids pour construire une combinaison convexe de couples."),
],["convex-hull"],["cours-d31","cours-t19","cours-t20"])
whole(2,5,[30,31,32],33,5,"Distinguer demi-somme et convexité par un contre-exemple puis construire une approximation dyadique par récurrence.",["convex-sets","topology"],["cours-d28","cours-p1"])
whole(2,6,[37,38,39],40,4,"Minorer la distance par Cauchy-Schwarz puis construire deux points qui réalisent la borne, avec cas dégénéré.",["affine-geometry","norms"],["cours-d18","cours-t2","cours-d3"])
whole(2,7,[42,43,44],45,5,"Développer les distances, compléter un carré et suivre le changement du sens géométrique suivant le paramètre.",["affine-geometry","quadratic-forms"],["cours-d4","cours-d18","cours-d28"])
numbered(2,8,[],52,[
    (1,[50],(0,3),3,"Vérifier convexité et stabilité conique via les formes quadratiques, en préservant le cas strict."),
    (2,[51],(3,8),4,"Passer à la limite dans une forme quadratique puis construire une approximation strictement positive."),
],["quadratic-forms","cones","topology"],["cours-d26","cours-d28","cours-d32","cours-p1"],page=2)
whole(2,9,[54,55,56],57,3,"Reconnaître une intersection de demi-espaces fermés homogènes et examiner le cas du point extérieur.",["cones"],["cours-d32","cours-d28","cours-t3"],page=2)
whole(2,10,[59,60,61],62,5,"Contrôler un infimum non nécessairement atteint, établir les axiomes de norme puis construire une combinaison aux échelles approchées.",["norms","convex-sets"],["cours-d1","cours-d28","cours-d8","cours-d5"],page=2)
whole(2,11,[65,66,67],68,4,"Établir une enveloppe par deux inclusions puis caractériser les points extrémaux, y compris les points du bord.",["convex-hull","extreme-points"],["cours-d31","cours-d34"],page=2)
numbered(2,12,[70,71],78,[
    (1,[72],(0,1),2,"Exprimer le dual comme intersection de demi-espaces homogènes, sans supposer la convexité initiale."),
    (2,[73],(1,2),2,"Suivre le quantificateur universel pour inverser correctement le sens de l’inclusion."),
    (3,[74,75],(2,5),4,"Prouver l’autodualité par Cauchy-Schwarz puis choisir une direction extrémale et traiter le vecteur nul."),
    (4,[76,77],(5,10),4,"Combiner la dualité des normes avec des tests sur les vecteurs signés de la base."),
],["cones","duality"],["cours-d32","cours-t2","cours-d1"],page=2)

# TD 3: function convexity and its differential characterizations.
numbered(3,1,[4],8,[
    (1,[5],(1,4),2,"Développer une application affine et reconnaître l’égalité de convexité."),
    (2,[6],(4,6),2,"Assembler homogénéité positive et inégalité triangulaire pour obtenir Jensen à deux points."),
    (3,[7],(6,11),3,"Majorer chaque coordonnée par une borne indépendante de l’indice avant de prendre le maximum."),
],["convex-functions"],["cours-d35","cours-d1"],back_shared=(0,1))
whole(3,2,[10,11,12],13,3,"Traduire la convexité entre deux objets puis choisir les points exacts du graphe pour la réciproque.",["convex-functions","convex-sets"],["cours-d35","cours-d41","cours-d28"])
whole(3,3,[15],16,4,"Construire un point au-delà du segment à partir de Jensen puis passer à la limite et échanger les points.",["convex-functions"],["cours-d35"])
whole(3,4,[19,20],21,3,"Choisir le niveau maximal adapté aux deux points puis établir l’équivalence avec les sous-niveaux convexes.",["convex-functions","quasiconvexity"],["cours-d38","cours-d37","cours-d28"])
numbered(3,5,[23],28,[
    (1,[24,25],(0,4),3,"Résoudre l’équation du segment pour obtenir les poids admissibles dans Jensen."),
    (2,[26,27],(4,11),3,"Réarranger la corde en deux inégalités de pentes en contrôlant chaque division positive."),
],["convex-functions"],["cours-d35","cours-d21"])
whole(3,6,[30,31,32],33,4,"Développer un déterminant puis identifier la corde et vérifier la réciproque jusque dans les cas limites.",["convex-functions"],["cours-d35","cours-d21"])
whole(3,7,[35,36],37,5,"Établir le sens intégral direct puis construire un intervalle de niveau pour exclure une violation de la corde.",["convex-functions","topology"],["cours-d35","cours-t5"])
whole(3,8,[39,40],41,4,"Inverser une extrapolation affine dans les deux sens et choisir le paramètre admissible pour reconstruire Jensen.",["convex-functions"],["cours-d35","cours-d21"],page=2)
whole(3,9,[43],44,3,"Distinguer le rôle de la monotonie et de la convexité de la fonction extérieure, en contrôlant son domaine.",["convex-functions"],["cours-d35"],page=2)
whole(3,10,[48,49,50,51],52,4,"Transformer un produit pondéré par le logarithme, appliquer Jensen et traiter zéros et poids nuls.",["convex-functions","inequalities"],["cours-t27","cours-d30"],page=2)
whole(3,11,[54,55],56,3,"Choisir les poids conjugués et les puissances qui transforment l’inégalité arithmético-géométrique en produit.",["convex-functions","inequalities"],["cours-p20"],page=2)
numbered(3,12,[61],66,[
    (1,[62],(1,4),3,"Dériver sur l’ouvert puis étendre la convexité au bord par continuité."),
    (2,[63],(4,5),2,"Calculer une dérivée seconde et vérifier le domaine ouvert convexe."),
    (3,[64],(5,6),2,"Utiliser le signe de la dérivée seconde et traiter le paramètre nul."),
    (4,[65],(6,11),4,"Calculer une Hessienne à deux variables et découvrir sa forme quadratique en carré."),
],["differential-convexity","differentiate"],["cours-t33","cours-d17"],page=2,back_shared=(0,1))
whole(3,13,[68,69,70],71,3,"Passer aux limites dans les inégalités de pentes puis utiliser la croissance de la dérivée.",["differential-convexity"],["cours-d10","cours-d35"],page=2,context=refs(3,[27]))
whole(3,14,[73,74,75],76,4,"Choisir un changement de variable pour fixer l’intervalle d’intégration puis transporter Jensen sous l’intégrale.",["convex-functions"],["cours-d35"],page=2)
numbered(3,15,[79],93,[
    (1,[80,81,82],(0,6),4,"Traduire Jensen pour la fonction corrigée puis établir l’identité quadratique du défaut de convexité."),
    (2,[83],(6,7),2,"Reconnaître le terme strictement positif dans le défaut de convexité entre deux points distincts."),
    (3,[84,85],(7,16),5,"Établir le critère différentiel sur un convexe puis traduire la fonction corrigée dans les deux sens."),
    (4,[86,87],(16,23),4,"Additionner les deux inégalités du premier ordre puis reconstruire la réciproque par intégration sur un segment."),
    (5,[88,89],(23,26),3,"Appliquer le critère hessien à la fonction corrigée en conservant l’hypothèse d’ouverture indispensable."),
    (6,[90],(26,29),2,"Choisir un module existant et écrire la fonction corrigée comme somme de fonctions convexes."),
    (7,[91],(29,36),5,"Calculer la Hessienne, montrer sa positivité ponctuelle puis construire une direction où toute minoration uniforme échoue."),
    (8,[92],(36,41),3,"Relier les modules admissibles au spectre de la Hessienne constante et distinguer module fixé et existence."),
],["strict-strong-convexity"],["cours-d36","cours-t31","cours-t33"],page=3)
whole(3,16,[95,96,97],98,4,"Relier le critère différentiel à la monotonie puis construire un champ monotone qui viole la symétrie des dérivées croisées.",["differential-convexity"],["cours-t31","cours-t8"],page=3)
whole(3,17,[100,101,102],103,4,"Décomposer une norme carrée en perspectives scalaires puis transporter la convexité par chaque application affine.",["convex-functions"],["cours-t28","cours-t33"],page=3)

# TD 4: existence, optimality, projections.
whole(4,1,[4],5,4,"Construire une suite minimisante après avoir établi la minoration puis exploiter compacité et continuité.",["existence-minima","topology"],["cours-d9","cours-t4","cours-d45"])
numbered(4,2,[8],13,[
    (1,[9],(0,2),3,"Traduire les quantificateurs de coercivité en bornitude de tous les sous-niveaux et réciproquement."),
    (2,[10],(2,7),5,"Construire un sous-niveau compact non vide, une suite minimisante et traiter explicitement l’infimum infini."),
    (3,[11],(7,8),4,"Localiser le problème sur un compact puis exclure tous les points extérieurs grâce à la coercivité."),
    (4,[12],(8,9),2,"Reconnaître les hypothèses exactes d’un théorème d’existence sur un fermé non vide."),
],["existence-minima"],["cours-d49","cours-d43","cours-d40","cours-t4"])
numbered(4,3,[17],23,[
    (1,[18],(0,3),4,"Rapprocher un point arbitraire du minimiseur local dans un segment et exploiter les deux minimalités."),
    (2,[19],(3,6),3,"Encadrer la valeur sur un segment de minimiseurs et traiter l’ensemble vide."),
    (3,[20],(6,9),2,"Appliquer la stricte convexité à deux minimiseurs hypothétiques pour contredire la valeur minimale."),
    (4,[21,22],(9,13),4,"Transformer l’inégalité forte en minoration coercive puis combiner existence et unicité."),
],["existence-minima","convex-functions"],["cours-d35","cours-d44","cours-d46","cours-d36"])
numbered(4,4,[26],32,[
    (1,[27],(1,8),4,"Résoudre un système factorisé, classer trois Hessiennes puis distinguer minimum local et global."),
    (2,[28],(8,11),2,"Trouver le point critique puis compléter les carrés pour identifier le minimum global."),
    (3,[29],(11,12),2,"Reconnaître une Hessienne diagonale indéfinie et des directions de signes opposés."),
    (4,[30],(12,15),3,"Énumérer quatre points critiques et combiner les signes de la Hessienne diagonale."),
    (5,[31],(15,20),3,"Résoudre un système affine à trois variables puis exhiber deux directions de signes opposés."),
],["optimality","spectral-sign"],["cours-t43","cours-t45","cours-t47"],back_shared=(0,1))
numbered(4,5,[34,35],38,[
    (1,[36],(0,3),4,"Calculer les dérivées en dimension arbitraire et séparer la valeur exceptionnelle de la dernière coordonnée."),
    (2,[37],(3,7),4,"Comparer les signes près de zéro puis construire une famille faisant décroître la fonction loin de zéro."),
],["optimality"],["cours-d47","cours-d46","cours-d44"],page=2)
numbered(4,6,[40],48,[
    (1,[41],(0,1),2,"Identifier directement la stationnarité à une équation linéaire par le gradient quadratique."),
    (2,[42],(1,4),3,"Combiner Fermat et le développement autour du point stationnaire pour prouver les deux sens."),
    (3,[43],(4,8),4,"Relier image et existence puis construire une direction du noyau qui contredit la minoration."),
    (4,[44],(8,9),2,"Exploiter l’inversibilité et la positivité stricte de l’écart quadratique."),
    (5,[45],(9,12),4,"Établir la coercivité par une borne spectrale puis tester une direction non positive pour la réciproque."),
    (6,[46,47],(12,16),4,"Homogénéiser une quadratique avec une coordonnée supplémentaire et traiter la coordonnée nulle par continuité."),
],["quadratic-forms","optimality"],["cours-d26","cours-t43","cours-d49","cours-t15"],page=2)
numbered(4,7,[50],55,[
    (1,[51],(0,3),3,"Calculer gradient et Hessienne puis transformer le critère convexe du minimum en équations normales."),
    (2,[52],(3,8),4,"Comparer les noyaux puis passer aux images par orthogonalité pour garantir la solvabilité."),
    (3,[53],(8,11),3,"Décrire l’ensemble des solutions par un noyau et interpréter son caractère singleton."),
    (4,[54],(11,17),3,"Ajouter une contribution strictement positive, établir l’inversibilité puis résoudre le système régularisé."),
],["optimality","quadratic-forms"],["cours-c7","cours-d26","cours-t33"],page=2)
numbered(4,8,[59,60],64,[
    (1,[61],(0,3),3,"Choisir une direction admissible puis prendre une limite unilatérale sans supposer un point intérieur."),
    (2,[62],(3,6),3,"Associer la condition nécessaire et l’inégalité convexe du premier ordre pour obtenir l’équivalence globale."),
    (3,[63],(6,10),3,"Utiliser les deux signes des directions admissibles dans l’intérieur puis dans un sous-espace affine."),
],["optimality","affine-geometry"],["cours-d51","cours-t31","cours-d18"],page=3)
whole(4,9,[66,67,68,69],70,4,"Identifier les directions de chaque coordonnée active puis reconstruire la stationnarité par sommation.",["optimality"],["cours-d51"],page=3,context=refs(4,[60]))
whole(4,10,[72,73,74,75],76,3,"Identifier la direction de l’hyperplan puis traduire l’orthogonalité du gradient en rapports égaux.",["optimality","affine-geometry"],["cours-d51","cours-t11"],page=3,context=refs(4,[60]))
numbered(4,11,[78],82,[
    (1,[79,80],(0,7),5,"Construire des transferts de masse admissibles puis prouver une réciproque coordonnée par coordonnée."),
    (2,[81],(7,15),5,"Traduire les conditions du simplexe, démontrer l’existence d’un seuil puis identifier les coordonnées actives du cas numérique."),
],["optimality","projection"],["cours-d30","cours-d51","cours-t52"],page=3)
numbered(4,12,[84],89,[
    (1,[85],(0,1),3,"Vérifier coercivité, continuité, stricte convexité et les propriétés du domaine avant d’appliquer existence et unicité."),
    (2,[86],(1,4),3,"Appliquer le critère variationnel à la distance carrée et contrôler l’orientation du produit scalaire."),
    (3,[87],(4,9),4,"Choisir deux points tests symétriques, additionner les inégalités puis appliquer Cauchy-Schwarz."),
],["projection"],["cours-t48","cours-t51","cours-d51"],page=4)
_q4 = get(4, "/blocks/88")["source"]
_starts = [_q4.index(r"\textbf{("+a+")}") for a in ["a","b","c"]]
for a, start, end, arange, c, why, kn in [
    ("a",_starts[0],_starts[1],(9,11),3,"Séparer les contraintes coordonnées et résoudre la distance scalaire selon le signe de chaque coordonnée.",["cours-d53"]),
    ("b",_starts[1],_starts[2],(11,15),4,"Minorer la distance par l’inégalité triangulaire puis construire le point radial réalisant la borne.",["cours-d53","cours-d1"]),
    ("c",_starts[2],len(_q4),(15,22),4,"Transformer la caractérisation variationnelle en orthogonalité puis déterminer le coefficient par la contrainte affine.",["cours-t55","cours-t11"]),
]:
    # Preserve the original separator as punctuation; it carries no extra task.
    unit(4,12,["4",a],[ref(4,88,start=start,end=end)],children(4,89,*arange),c,why,["projection"],kn,
         context=refs(4,[84])+[ref(4,88,start=0,end=_starts[0])],page=4,
         mark={"pointer":"/blocks/88","source_start":start,"source_label":f"({a})","label_occurrence":0,"label":f"(4)({a})","sha256":digest(get(4,"/blocks/88"))})
numbered(4,13,[91,92,93],98,[
    (1,[94,95],(0,6),4,"Choisir un segment pour différencier seulement la partie lisse puis établir le sens suffisant avec des valeurs étendues."),
    (2,[96,97],(6,13),5,"Exploiter la monotonie puis utiliser le théorème des accroissements finis sans ajouter une hypothèse de continuité du gradient."),
],["optimality","convex-functions","extended-functions"],["cours-t31","cours-d39","cours-d35"],page=4)

# TD 5: exact line search, quantitative convergence, and constant steps.
numbered(5,1,[4],8,[
    (1,[5],(0,3),3,"Choisir les deux familles spectrales complémentaires auxquelles appliquer Cauchy-Schwarz."),
    (2,[6,7],(3,11),5,"Construire une borne scalaire, la sommer sur le spectre puis convertir une borne de somme en borne de produit."),
],["spectral-sign","inequalities"],["cours-t15","cours-t2"])
numbered(5,2,[12,13,14],31,[
    (1,[15,16],(0,5),3,"Résoudre la stationnarité puis développer exactement autour du minimiseur pour établir les deux identités."),
],["optimality","gradient-descent"],["cours-c7","cours-d26"])
for letter, stmt, crange, comp, why in [
    ("a",[20],(6,10),4,"Développer la quadratique le long du gradient puis résoudre le minimum scalaire en contrôlant le dénominateur."),
    ("b",[21],(10,12),2,"Utiliser l’affinité du gradient dans la mise à jour de l’itération."),
    ("c",[22],(12,15),3,"Relier la dérivée de la recherche linéaire au produit scalaire de deux gradients successifs."),
    ("d",[23,24,25],(15,21),4,"Relier l’erreur en valeur au gradient inverse puis substituer le pas et factoriser sans division par zéro."),
]:
    unit(5,2,["2",letter],refs(5,stmt),children(5,31,*crange),comp,why,["gradient-descent"],["cours-t7","cours-c7","cours-t15"],
         context=refs(5,[12,13,14,16,17,18,19]),back_context=children(5,31,5,6),page=1)
for letter, stmt, crange, comp, why in [
    ("a",[27],(22,29),5,"Transformer Kantorovich en contraction uniforme puis itérer et traiter le cas d’arrêt exact."),
    ("b",[28],(29,33),3,"Combiner une borne spectrale de l’erreur en position avec la contraction des valeurs."),
    ("c",[29,30],(33,38),4,"Transformer le facteur de convergence en borne exponentielle puis isoler un nombre entier d’itérations."),
]:
    unit(5,2,["3",letter],refs(5,stmt),children(5,31,*crange),comp,why,["gradient-descent","spectral-sign"],["cours-p4","cours-t15"],
         context=refs(5,[12,13,14,16,17,18,26]),back_context=children(5,31,5,6)+children(5,31,21,22),page=1)
numbered(5,3,[33,34,35],39,[
    (1,[36],(0,3),3,"Spécialiser le quotient de pas à une matrice diagonale et traiter le gradient nul."),
    (2,[37],(3,12),5,"Découvrir puis conserver un invariant entre les coordonnées, résoudre deux récurrences et gérer l’arrêt fini."),
    (3,[38],(12,18),3,"Substituer l’expression des itérés, comparer au conditionnement et traiter les rapports indéfinis après arrêt."),
],["gradient-descent"],["cours-t15","cours-p4"],page=2)
numbered(5,4,[12,13,14,42],46,[
    (1,[43],(0,2),2,"Substituer l’expression du gradient centré dans une mise à jour à pas constant."),
    (2,[44],(2,7),4,"Diagonaliser l’erreur, contrôler toutes les composantes puis construire une condition initiale pour la nécessité."),
    (3,[45],(7,19),5,"Estimer la récurrence, minimiser un maximum de deux fonctions affines puis comparer deux méthodes de descente."),
],["gradient-descent","spectral-sign"],["cours-t15","cours-p4"],page=2)

def by_id(uid): return next(q for q in QUESTIONS if q["id"] == uid)

def extend_context(uid, newrefs=(), newadditions=(), backrefs=(), deps=(), backadditions=()):
    q=by_id(uid)
    q["context_spans"] += list(newrefs)
    q["front_context_additions"] += list(newadditions)
    q["back_context_spans"] += list(backrefs)
    q["back_context_additions"] += list(backadditions)
    q["depends_on_questions"] += list(deps)
    q["front_refs"] = q["context_spans"] + q["statement_spans"]
    q["back_refs"] = q["back_context_spans"] + q["correction_spans"]
    q["front_blocks"] = [copy.deepcopy(a["block"]) for a in q["front_context_additions"]] + [materialize(r) for r in q["front_refs"]]
    q["back_blocks"] = [copy.deepcopy(a["block"]) for a in q["back_context_additions"]] + [materialize(r) for r in q["back_refs"]]
    q["semantic_sha256"] = digest({"front":q["front_blocks"],"back":q["back_blocks"]})

def prior(uid, source, references, dependencies=()):
    extend_context(uid, newadditions=[addition(
        source,
        "Résultat antérieur nécessaire à la correction, rendu disponible sans donner la conclusion de la question active.",
        references)], deps=dependencies)

# Necessary previously established results, never the answer to the active leaf.
extend_context("td1:e6:q2", refs(1,[48]), deps=["td1:e6:q1"])
extend_context("td2:e4:q4", deps=["td2:e4:q2"], backadditions=[addition(
    r"Pour la seconde inclusion, on utilisera les représentations $u=\sum_i\alpha_i s_i\in\operatorname{Conv}(S)$ et $v=\sum_j\beta_j t_j\in\operatorname{Conv}(T)$ de (2), où $s_i\in S$, $t_j\in T$, $\alpha_i,\beta_j\geq0$ et $\sum_i\alpha_i=\sum_j\beta_j=1$.",
    "Les variables utilisées dans la seconde inclusion étaient définies dans la correction de (2). Les réintroduire sans annoncer prématurément le sens réciproque.",
    [ref(2,28,3),ref(2,28,4),ref(2,28,5)],kind="local-notation")])
extend_context("td3:e5:q2", refs(3,[25]), deps=["td3:e5:q1"])
extend_context("td3:e15:q2", [ref(3,80,start="$f$ est")]+refs(3,[81,82]), deps=["td3:e15:q1"])
extend_context("td3:e15:q4", [ref(3,84,start="$f$ est")]+refs(3,[85]), deps=["td3:e15:q3"])
extend_context("td4:e13:q2", refs(4,[95]), deps=["td4:e13:q1"], newadditions=[addition(
    "On considère $\\bar x\\in\\operatorname{dom}h$.",
    "L’appartenance au domaine rend les différences de valeurs bien définies, comme le précise la correction originale.",
    [ref(4,98,6)])])
extend_context("td5:e1:q2", backrefs=children(5,8,0,1), deps=["td5:e1:q1"])
extend_context("td5:e2:q2:c", backrefs=[ref(5,31,6,start="Pour déterminer",end=" Partons")], deps=["td5:e2:q2:a"])
for label in ["a","b","c","d"]:
    extend_context(f"td5:e2:q2:{label}",deps=["td5:e2:q1"])
for label in ["a","b","c"]:
    extend_context(f"td5:e2:q3:{label}",deps=["td5:e2:q1","td5:e2:q2:d"])
extend_context("td5:e2:q3:a", refs(5,[24]))
extend_context("td5:e2:q3:b", [ref(5,27,start=len(r"\textbf{(a)} "))], deps=["td5:e2:q3:a"])
extend_context("td5:e2:q3:c", [ref(5,27,start=len(r"\textbf{(a)} "))], deps=["td5:e2:q3:a"])
extend_context("td5:e3:q2", [ref(5,39,1)], deps=["td5:e3:q1"])
extend_context("td5:e3:q3", [ref(5,39,9)], deps=["td5:e3:q2"])
for label in ["1","2","3"]:
    extend_context(f"td5:e4:q{label}", [ref(5,26,start=len(r"\textbf{(3)} "),end=" Montrer que")], deps=["td5:e2:q1"])
extend_context("td5:e4:q3", backrefs=children(5,46,2,4), deps=["td5:e4:q2"])

# Second pass: audit the actual backward references in every correction. A
# citation to another exercise must remain usable when its leaf is reviewed
# in isolation. These are givens, not additional tasks and not active answers.
prior("td1:e1:q5",r"Résultat disponible de (3) : pour $q(x)=x^Tx$, $\nabla q(x)=2x$.",
      [ref(1,17,13)],["td1:e1:q3"])
prior("td1:e1:q6",r"Résultat disponible de (1) : pour $\ell(x)=u^Tx$, $\nabla\ell(x)=u$.",
      [ref(1,17,3)],["td1:e1:q1"])
prior("td3:e6",r"Résultat disponible de l’exercice 5 : pour $a<x<b$, la convexité équivaut à $f(x)\leq\frac{b-x}{b-a}f(a)+\frac{x-a}{b-a}f(b)$ pour tous ces triplets.",
      [ref(3,25)],["td3:e5:q1"])
prior("td3:e11",r"Résultat disponible de l’exercice 10 : si $u,v\geq0$ et $\lambda\in(0,1)$, alors $u^\lambda v^{1-\lambda}\leq\lambda u+(1-\lambda)v$.",
      [ref(3,48),ref(3,49)],["td3:e10"])
extend_context("td3:e13",deps=["td3:e5:q2"])
prior("td3:e15:q7",r"Critère disponible de (5) : sur un ouvert convexe, une fonction $C^2$ est $\mu$-fortement convexe si et seulement si $\nabla^2f(x)\succeq\mu I$ pour tout $x$.",
      [ref(3,88),ref(3,89),ref(3,93,23)],["td3:e15:q5"])
prior("td3:e16",r"Critère disponible du cours : pour une fonction convexe différentiable, $f(y)\geq f(x)+\langle\nabla f(x),y-x\rangle$ pour tous $x,y$.",
      [ref(3,98,2)],[])
prior("td3:e17",r"Résultat disponible de l’exercice 12 (4) : $(s,t)\mapsto s^2/t$ est convexe sur $\mathbb R\times(0,+\infty)$.",
      [ref(3,65)],["td3:e12:q4"])
prior("td4:e2:q2",r"Résultat disponible de (1) : la coercivité entraîne la bornitude de chaque sous-niveau $\operatorname{Lev}(f,\alpha)=\{x:f(x)\leq\alpha\}$, $\alpha\in\mathbb R$.",
      [ref(4,9)],["td4:e2:q1"])
prior("td4:e2:q3",r"Résultat disponible de l’exercice 1 : une fonction continue atteint son minimum sur tout compact non vide.",
      [ref(4,4)],["td4:e1"])
prior("td4:e2:q4",r"Résultat disponible de (3) : une fonction continue et coercive sur $\mathbb R^n$ atteint son minimum sur tout fermé non vide.",
      [ref(4,11)],["td4:e2:q3"])
prior("td4:e3:q4",r"Résultats disponibles : une fonction continue et coercive atteint son minimum sur tout fermé non vide, exercice 2 (3) ; une fonction strictement convexe admet au plus un minimiseur sur un convexe, question (3).",
      [ref(4,11),ref(4,20)],["td4:e2:q3","td4:e3:q3"])
prior("td4:e6:q3",r"Résultat disponible de (2) : si $A\succeq0$, les minimiseurs de $f$ sont exactement les solutions de $Ax^*=-b$.",
      [ref(4,42)],["td4:e6:q2"])
prior("td4:e6:q4",r"Identité disponible de (2) : si $Ax^*=-b$, alors $f(x^*+h)-f(x^*)=h^TAh$ pour tout $h\in\mathbb R^n$.",
      [ref(4,48,2)],["td4:e6:q2"])
prior("td4:e7:q2",r"Résultat disponible de (1) : $x^*$ minimise $f$ si et seulement si $A^TAx^*=A^Ty$.",
      [ref(4,51)],["td4:e7:q1"])
prior("td4:e7:q3",r"Résultats disponibles de (1) et (2) : les minimiseurs sont les solutions de $A^TAx=A^Ty$ ; il en existe au moins un, et $\ker(A^TA)=\ker A$.",
      [ref(4,51),ref(4,52),ref(4,55,5)],["td4:e7:q1","td4:e7:q2"])
prior("td4:e7:q4",r"Résultat disponible de l’exercice 6 : une quadratique de Hessienne définie positive admet un unique minimiseur, caractérisé par l’annulation de son gradient.",
      [ref(4,41),ref(4,44)],["td4:e6:q1","td4:e6:q4"])
prior("td4:e8:q2",r"Résultat disponible de (1) : tout minimiseur local sur $C$ est stationnaire.",
      [ref(4,61)],["td4:e8:q1"])
prior("td4:e10",r"Résultat disponible de l’exercice 8 (3) : sur un sous-espace affine $C=x_0+V$, un point admissible $x^*$ est stationnaire si et seulement si $\nabla f(x^*)\in V^\perp$.",
      [ref(4,64,8),ref(4,64,9)],["td4:e8:q3"])
_stationarity = r"Résultat disponible de l’exercice 8 (2) : pour une fonction convexe différentiable et un convexe fermé non vide $C$, un point $p\in C$ minimise la fonction si et seulement si $\langle\nabla f(p),y-p\rangle\geq0$ pour tout $y\in C$."
prior("td4:e11:q1",_stationarity,[ref(4,59),ref(4,60),ref(4,62)],["td4:e8:q2"])
prior("td4:e11:q2",r"Résultat disponible de (1) : $x^*\in\Delta_n$ minimise une fonction convexe $C^1$ si et seulement s’il existe $\lambda\in\mathbb R$ tel que $\partial_i f(x^*)=\lambda$ lorsque $x_i^*>0$, et $\partial_i f(x^*)\geq\lambda$ lorsque $x_i^*=0$.",
      [ref(4,79),ref(4,80)],["td4:e11:q1"])
prior("td4:e12:q1",r"Résultats disponibles : une fonction continue et coercive atteint son minimum sur tout fermé non vide, exercice 2 (3) ; la stricte convexité assure au plus un minimiseur sur un convexe, exercice 3 (3).",
      [ref(4,11),ref(4,20)],["td4:e2:q3","td4:e3:q3"])
prior("td4:e12:q2",_stationarity,[ref(4,59),ref(4,60),ref(4,62)],["td4:e8:q2"])
_projection = r"Résultat disponible de (2), pour $C$ convexe fermé non vide : $p=p_C(x)$ si et seulement si $p\in C$ et $\langle x-p,y-p\rangle\leq0$ pour tout $y\in C$."
for suffix in ["3","4:a","4:b","4:c"]:
    prior(f"td4:e12:q{suffix}",_projection,[ref(4,86)],["td4:e12:q2"])
prior("td5:e2:q2:d",r"Résultat disponible de (2)(a), tant que $\nabla f(x_k)\ne0$ : $t_k=\|\nabla f(x_k)\|^2/\langle A\nabla f(x_k),\nabla f(x_k)\rangle$.",
      [ref(5,20)],["td5:e2:q2:a"])
prior("td5:e2:q3:a",r"Résultat disponible de l’exercice 1 : pour $A\succ0$ de conditionnement $\kappa$, $\langle Av,v\rangle\langle A^{-1}v,v\rangle\leq\frac{(\kappa+1)^2}{4\kappa}\|v\|^4$ pour tout $v\ne0$.",
      [ref(5,4),ref(5,6),ref(5,26)],["td5:e1:q2"])
for suffix in ["b","c"]:
    by_id(f"td5:e2:q3:{suffix}")["depends_on_questions"].remove("td5:e2:q2:d")
prior("td5:e3:q1",r"Résultat disponible de l’exercice 2 (2)(a) : pour une quadratique de Hessienne $A\succ0$, le pas optimal dans la direction $-g_k$ vaut $t_k=\|g_k\|^2/\langle Ag_k,g_k\rangle$ lorsque $g_k\ne0$.",
      [ref(5,14),ref(5,20)],["td5:e2:q2:a"])
_comparison = r"Référence de comparaison, exercice 2 (3)(a) : pour une quadratique $h$ de Hessienne $M\succ0$, de conditionnement $\kappa=\lambda_{\max}(M)/\lambda_{\min}(M)$, la descente à pas optimal vérifie $h(z_k)-h^*\leq(h(z_0)-h^*)[(\kappa-1)/(\kappa+1)]^{2k}$."
prior("td5:e3:q3",_comparison,[ref(5,14),ref(5,26),ref(5,27)],["td5:e2:q3:a"])
for suffix in ["1","2","3"]:
    extend_context(f"td5:e4:q{suffix}",refs(5,[16]))
for suffix in ["2","3"]:
    prior(f"td5:e4:q{suffix}",r"Résultat disponible de (1) : en posant $e_k=x_k-x^*$, on a $e_{k+1}=(I-tA)e_k$.",
          [ref(5,43)],["td5:e4:q1"])
prior("td5:e4:q3",_comparison,[ref(5,14),ref(5,26),ref(5,27)],["td5:e2:q3:a"])

# PDF page boundaries do not always coincide with exercise boundaries.
for uid in ["td4:e4:q4","td4:e4:q5"]:
    by_id(uid)["source_refs"][0]["pdf_page"]=2

# Explicit, source-grounded qualifications for mistakes already recorded in V1.1.
extend_context("td2:e6",newadditions=[addition(
    r"\textbf{Précision de l’énoncé.} On considère d’abord $a\ne0$, condition nécessaire pour parler d’hyperplans. Dans le cas dégénéré $a=0$, on prend la convention $\inf\varnothing=+\infty$ pour la distance entre ensembles.",
    "Rendre disponible la convention nécessaire au cas dégénéré déjà traité dans la correction originale, sans en dévoiler les ensembles ni la distance.",
    [ref(2,40,0),ref(2,40,6)],kind="necessary-qualification")])
extend_context("td2:e7",newadditions=[addition(
    r"\textbf{Précision de l’énoncé.} Pour la dernière question, prolonger la même définition de $V_\theta$ aux valeurs $\theta>1$.",
    "La feuille fixe initialement l’intervalle [0,1] puis demande le cas supérieur à 1 ; la correction originale explicite ce prolongement.",
    [ref(2,42),ref(2,44),ref(2,45,11)],kind="domain-convention")])
extend_context("td3:e15:q5",newadditions=[addition(
    "\\textbf{Précision de l’énoncé.} Pour cette question, on suppose $C$ ouvert convexe, comme dans le critère du second ordre du cours.",
    "L’équivalence hessienne littérale est fausse sur un convexe de dimension inférieure. La correction V1.1 consigne déjà cette précision.",
    [ref(3,93,23),ref(3,93,25)],kind="necessary-qualification")])
extend_context("td3:e15:q8",newadditions=[addition(
    "\\textbf{Précision de l’énoncé.} Ici, $C=\\mathbb R^n$. Dans la question reproduite ci-dessous, lire « il existe un module $\\mu>0$ de forte convexité » dans l’équivalence. Déterminer ensuite les modules admissibles et le plus grand d’entre eux.",
    "Distinguer le module fixé de l’existence d’un module. Le qualificatif « le module » désigne ici le plus grand module, conformément à la correction V1.1.",
    [ref(3,93,36),ref(3,93,38),ref(3,93,40)],kind="necessary-qualification")])
extend_context("td3:e15:q7",newadditions=[addition(
    r"\textbf{Précision de l’énoncé.} Dans cette question, $C=\mathbb R^n$ et la convexité demandée porte sur tout cet espace.",
    "La non-existence d’un module uniforme est une propriété sur tout R^n ; sur un domaine borné la conclusion peut changer. C’est le domaine explicitement traité par la correction originale.",
    [ref(3,93,29),ref(3,93,35)],kind="necessary-qualification")])
extend_context("td3:e15:q6",newadditions=[addition(
    r"Dans cette question, $g$ désigne la fonction convexe ajoutée à $f$, et non la fonction auxiliaire de la définition commune.",
    "La lettre g est réutilisée dans l’énoncé original pour un objet différent ; expliciter sa portée évite de confondre les deux fonctions.",
    [ref(3,79),ref(3,90)],kind="local-notation")])
extend_context("td3:e16",newadditions=[addition(
    "\\textbf{Précision de l’énoncé.} On suppose $f$ différentiable sur $\\mathbb R^n$.",
    "La feuille omet l’hypothèse nécessaire pour que le gradient existe partout ; la correction V1.1 l’explicite déjà.",
    [ref(3,98,0)],kind="necessary-qualification")])
for label in ["3","4"]:
    extend_context(f"td3:e15:q{label}",newadditions=[addition(
        "Ici, $f\\in C^1(C)$ signifie que $f$ est la restriction à $C$ d’une fonction de classe $C^1$ sur un voisinage ouvert de $C$.",
        "Rendre explicite la convention de différentiabilité sur un convexe non nécessairement ouvert, déjà présente dans la correction.",
        [ref(3,93,7)],kind="domain-convention")])

# Definitions lost when a dependent part is reviewed away from its original page.
_opt = addition("On note $x^*$ l’unique minimiseur de $f$ et $f^*=f(x^*)$.",
                "Résultat et notation établis à la question (1), nécessaires aux questions suivantes.",[ref(5,15),ref(5,16)])
for q in list(QUESTIONS):
    if q["id"].startswith("td5:e2:q2:") or q["id"].startswith("td5:e2:q3:") or q["id"].startswith("td5:e4:"):
        extend_context(q["id"],newadditions=[_opt])
    if q["id"].startswith("td5:e2:q3:"):
        extend_context(q["id"],newadditions=[addition(
            "Si le gradient s’annule, on conserve ensuite le minimiseur dans la suite.",
            "Convention d’arrêt nécessaire pour formuler une borne à tous les indices, explicitée dans la correction originale.",[ref(5,31,5)],kind="iteration-convention")])
extend_context("td5:e3:q3",newadditions=[addition(
    "On pose $\\alpha=(\\gamma-1)/(\\gamma+1)$. Si $\\gamma=1$, l’itération reste à l’origine après le premier pas.",
    "Conserver la définition du paramètre et le cas d’arrêt de la question précédente pour interpréter la formule des itérés.",
    [ref(5,37),ref(5,39,10)],kind="prior-result")])

# The original first exercise leaves a few compatible dimensions implicit.
for uid, source, anchors in [
    ("td1:e1:q1",r"On fixe $u\in\mathbb R^n$.",[ref(1,10)]),
    ("td1:e1:q4",r"On fixe $A\in\mathbb R^{m\times n}$ et $b\in\mathbb R^m$.",[ref(1,11),ref(1,13)]),
    ("td1:e1:q5",r"La variable $x$ appartient à $\mathbb R^n$.",[ref(1,14),ref(1,17,18)]),
    ("td1:e1:q6",r"La variable $x$ appartient à $\mathbb R^n$.",[ref(1,15)]),
]:
    extend_context(uid,newadditions=[addition(source,
        "Expliciter un domaine ou des dimensions compatibles avec l’expression originale, sans donner de méthode ni de résultat.",
        anchors,kind="implicit-domain")])

# Bare formulas from another exercise must not appear as unexplained assumptions.
by_id("td3:e13")["context_spans"] = []
prior("td3:e13",r"Résultat disponible de l’exercice 5 : si $h:\mathbb R\to\mathbb R$ est convexe, $a<b$ et $u\in(a,b)$, alors $\frac{h(u)-h(a)}{u-a}\leq\frac{h(b)-h(a)}{b-a}\leq\frac{h(b)-h(u)}{b-u}$.",
      [ref(3,23),ref(3,27)])
for uid in ["td4:e9","td4:e10"]:
    by_id(uid)["context_spans"] = []
    prior(uid,r"Définition de la stationnarité : pour une fonction différentiable $f$ et un convexe $C$, un point $x^*\in C$ est stationnaire sur $C$ si $\langle\nabla f(x^*),x-x^*\rangle\geq0$ pour tout $x\in C$.",
          [ref(4,59),ref(4,60)])
extend_context("td5:e2:q3:a",newadditions=[addition(
    r"L’identité de (2)(d) rappelée ci-dessous s’utilise avant l’arrêt, lorsque $\nabla f(x_k)\ne0$ ; après l’arrêt, les erreurs sont nulles.",
    "Conserver la condition de non-nullité du gradient lorsque le quotient de la question précédente est isolé de son chapeau original.",
    [ref(5,19),ref(5,24),ref(5,31,5)],kind="iteration-convention")])
extend_context("td5:e3:q2",newadditions=[addition(
    r"Le quotient donnant le pas optimal rappelé ci-dessous s’applique seulement si $(x_k,y_k)\ne(0,0)$. Dès que l’origine est atteinte, on y conserve les itérés suivants sans calculer ce quotient.",
    "Préserver la condition du résultat de (1), notamment pour gamma=1, où l’itération atteint l’origine dès le premier pas.",
    [ref(5,39,0),ref(5,39,1),ref(5,39,2)],kind="iteration-convention")])
for suffix in ["b","c"]:
    q = by_id(f"td5:e2:q3:{suffix}")
    q["context_spans"] = [r for r in q["context_spans"] if r["pointer"] != "/blocks/27"]
    prior(q["id"],r"Résultat disponible de (3)(a), dans le cadre ci-dessous : $f(x_k)-f^*\leq(f(x_0)-f^*)\left(\frac{c(A)-1}{c(A)+1}\right)^{2k}$.",
          [ref(5,26),ref(5,27)])

# A shared exercise theme is not enough to determine a leaf's actual course
# prerequisites. Refine the longer multi-part exercises individually.
_direct_knowledge = {
    "td1:e1:q1": ["cours-d11","cours-d14"],
    "td1:e1:q2": ["cours-d11","cours-d14"],
    "td1:e1:q3": ["cours-d11","cours-d14","cours-d2"],
    "td1:e1:q4": ["cours-d11","cours-d14","cours-d2"],
    "td1:e1:q5": ["cours-t7","cours-d10","cours-d11"],
    "td1:e1:q6": ["cours-t7","cours-d10","cours-d14"],
    "td1:e1:q7": ["cours-d11","cours-d14","cours-c3"],
    "td1:e6:q1": ["cours-t15","cours-p4"],
    "td1:e6:q2": ["cours-t16","cours-d5","cours-p4"],
    "td2:e1:q1": ["cours-d18","cours-d28"],
    "td2:e1:q2": ["cours-d1","cours-d4","cours-d28"],
    "td2:e1:q3": ["cours-d18","cours-d28"],
    "td2:e1:q4": ["cours-d28"],
    "td2:e8:q1": ["cours-d26","cours-d28","cours-d32"],
    "td2:e8:q2": ["cours-d26","cours-p1"],
    "td3:e15:q1": ["cours-d36","cours-d35","cours-d2"],
    "td3:e15:q2": ["cours-d36","cours-d35"],
    "td3:e15:q3": ["cours-d36","cours-t31"],
    "td3:e15:q4": ["cours-d36","cours-t31","cours-c1"],
    "td3:e15:q5": ["cours-d36","cours-t33"],
    "td3:e15:q6": ["cours-d36","cours-t28"],
    "td3:e15:q7": ["cours-d36","cours-t33","cours-p17","cours-t2"],
    "td3:e15:q8": ["cours-d36","cours-t33","cours-t16"],
    "td4:e2:q1": ["cours-d49","cours-d37"],
    "td4:e2:q2": ["cours-d43","cours-d40","cours-d9","cours-t4"],
    "td4:e2:q3": ["cours-d49","cours-d9","cours-t5"],
    "td4:e2:q4": ["cours-t48"],
    "td4:e3:q1": ["cours-d35","cours-d46","cours-d44"],
    "td4:e3:q2": ["cours-d35","cours-d45"],
    "td4:e3:q3": ["cours-d35","cours-d44"],
    "td4:e3:q4": ["cours-d36","cours-t48","cours-t51"],
    "td4:e5:q1": ["cours-d47","cours-d14"],
    "td4:e5:q2": ["cours-d46","cours-d44"],
    "td4:e6:q1": ["cours-d14","cours-d47"],
    "td4:e6:q2": ["cours-t43","cours-d26"],
    "td4:e6:q3": ["cours-d26","cours-d2"],
    "td4:e6:q4": ["cours-t16","cours-d26"],
    "td4:e6:q5": ["cours-d49","cours-t15","cours-t2"],
    "td4:e6:q6": ["cours-d26","cours-p1"],
    "td4:e7:q1": ["cours-d14","cours-t33","cours-c7"],
    "td4:e7:q2": ["cours-d26","cours-d2"],
    "td4:e7:q3": ["cours-d26","cours-d45"],
    "td4:e7:q4": ["cours-d26","cours-c7"],
    "td4:e12:q1": ["cours-t48","cours-t51"],
    "td4:e12:q2": ["cours-t52","cours-d14"],
    "td4:e12:q3": ["cours-t55","cours-t2"],
}
for uid, knowledge in _direct_knowledge.items():
    q=by_id(uid)
    q["knowledge_ids"]=["cours:"+k for k in knowledge]
    q["prerequisites"]=list(q["knowledge_ids"])

# The source sentence for TD4(4) has multiple leaves in one paragraph. This
# registry explicitly counts those leaves and excludes parent/container marks.
assert len(QUESTIONS) == 126
assert len({q["id"] for q in QUESTIONS}) == 126
for td, expected in [(1,17),(2,22),(3,30),(4,41),(5,16)]:
    assert sum(q["td"]==f"td{td}" for q in QUESTIONS)==expected
for td in range(1,6):
    for ex in range(1,{1:6,2:12,3:17,4:13,5:4}[td]+1):
        units=[q for q in QUESTIONS if q["td"]==f"td{td}" and q["exercise_number"]==ex]
        assert units
        LEDGER.append({"td":f"td{td}","exercise":f"exo-{ex}","source_pdf":f"TD{td}.pdf", "pdf_pages":sorted({q["source_refs"][0]["pdf_page"] for q in units}),
                       "source_sha256":SOURCE_SHA[td],"unit_ids":[q["id"] for q in units],"explicit_leaf_labels":[q["label"] for q in units],
                       "review_status":"checked against original PDF and current V1.1 statement and complete correction",
                       "independent_of_v11_authorship":True,"mapping_author":"exercise_mapping"})

OUT=ROOT/"content/learning/questions.json"
OUT.parent.mkdir(parents=True,exist_ok=True)
OUT.write_text(json.dumps({"schema_version":1,"content_version":"2.0.0","questions":QUESTIONS},ensure_ascii=False,indent=2)+"\n")
(ROOT/"quality/question-coverage.json").write_text(json.dumps({
    "schema_version":1,"status":"complete","exercises":52,"explicit_review_leaves":126,
    "by_td":{"td1":17,"td2":22,"td3":30,"td4":41,"td5":16},
    "span_hash_format":"SHA256 of UTF-8 JSON with ensure_ascii=False, sort_keys=True, separators=(',',':'); full referenced block before source_slice",
    "registry_authoring":"Manually curated per-question statement/correction intervals; no automated question-boundary inference.",
    "extraction_review":"Author self-review of the new span registry; independent review of prior V1.1 corrections, not of this newly authored registry.",
    "ledger":LEDGER,
    "qualifications":[{"item_id":q["id"],**a} for q in QUESTIONS for a in q["front_context_additions"] if a["kind"] in ["necessary-qualification","domain-convention"]]
},ensure_ascii=False,indent=2)+"\n")
(ROOT/"quality/v2/vertical-slice-questions.json").write_text(json.dumps({
    "schema_version":1,"content_version":"2.0.0",
    "questions":[q for q in QUESTIONS if q["td"]=="td4" and q["exercise"]=="exo-12"]
},ensure_ascii=False,indent=2)+"\n")
(ROOT/"quality/v2/question-context-review.json").write_text(json.dumps({
    "schema_version":1,
    "review_scope":"Every authored front/back context addition; exact reference slices remain in questions.json.",
    "review_status":"author-self-review; separate independent reviewer must assess pedagogy, truth and absence of active-answer leakage",
    "items":[{"id":q["id"],"front_context_additions":q["front_context_additions"],
              "back_context_additions":q["back_context_additions"],
              "context_spans":q["context_spans"],"depends_on_questions":q["depends_on_questions"]}
             for q in QUESTIONS if q["front_context_additions"] or q["back_context_additions"]]
},ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"exercises":len(LEDGER),"units":len(QUESTIONS),"path":str(OUT)},ensure_ascii=False))
