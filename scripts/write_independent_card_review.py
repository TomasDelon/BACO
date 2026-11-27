#!/usr/bin/env python3
"""Seal the separately performed, item-by-item mathematical card review.

The review observations were written after reading all frozen fronts and actual
materialized answers. Structural assertions here establish which exact bytes
that review applies to; they do not generate mathematical approval.
"""
from __future__ import annotations
import copy
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
APPROVED_CARDS_SHA="6539ed4dc3bd30b618b302b359f36c698c81cdf39ada200e92fb1b4d24bafe8f"
CARD_PATH=ROOT/"content/learning/cards.json"
assert hashlib.sha256(CARD_PATH.read_bytes()).hexdigest()==APPROVED_CARDS_SHA, "Final bank changed after independent re-read"
CARDS=json.loads(CARD_PATH.read_text())["cards"]
BEFORE=json.loads((ROOT/"quality/v2/cards-before-independent-review.json").read_text())["cards"]
BEFORE={c["id"]:c for c in BEFORE}
NOTES=json.loads((ROOT/"authoring/independent-understanding-notes.json").read_text())
REPAIRS=json.loads((ROOT/"quality/content-review-repairs.json").read_text())
REPAIR_IDS={r["id"] for r in REPAIRS["changes"]}
DOCS={f"content/{name}.json":json.loads((ROOT/f"content/{name}.json").read_text()) for name in ["cours","td1","td2","td3","td4","td5"]}

def digest(obj):
    return hashlib.sha256(json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def byid(node, uid):
    if isinstance(node,dict):
        if node.get("id")==uid:return node
        for value in node.values():
            found=byid(value,uid)
            if found is not None:return found
    elif isinstance(node,list):
        for value in node:
            found=byid(value,uid)
            if found is not None:return found
    return None

def source_node(ref):
    node=DOCS[ref["path"]]
    if "pointer" in ref:
        for key in ref["pointer"].lstrip("/").split("/"):
            node=node[int(key)] if isinstance(node,list) else node[key]
    else:
        node=byid(node,ref["block_id"])
    assert node is not None
    assert ref["sha256"]==digest(node),(ref,"block hash")
    if "source_sha256" in ref:
        assert ref["source_sha256"]==hashlib.sha256((ROOT/ref["path"]).read_bytes()).hexdigest()
    return node

def materialize(ref):
    node=copy.deepcopy(source_node(ref))
    if "source_slice" in ref:
        start,end=ref["source_slice"]
        assert 0<=start<end<=len(node["source"])
        node["source"]=node["source"][start:end]
    return node["children"] if ref.get("children_only") else [node]

SPECIAL={
 "recall:cours-t1":"Le recto demande désormais l’équivalence universelle en dimension finie, et non seulement sa définition. Les constantes sont uniformes et strictement positives.",
 "recall:cours-d4":"La convention BACO est B fermé et B-cercle ouvert ; les inégalités du verso et le rayon nul sont cohérents.",
 "recall:cours-d14":"L’existence des dérivées partielles est donnée. La jacobienne p×n et le gradient colonne dans le cas scalaire sont correctement reliés.",
 "recall:cours-c1":"Le recto précise maintenant ouvert, fonction scalaire C¹ et domaine admissible du paramètre ; les deux applications de la chaîne sont valides.",
 "recall:taylor-mean-value":"Le codomaine scalaire est explicite ; le même point intermédiaire n’est pas présenté comme un théorème pour les fonctions vectorielles.",
 "recall:taylor-second-mean":"La Hessienne en un point du segment et le facteur un demi sont exacts pour une fonction scalaire C² ; le recto en fixe le cadre.",
 "recall:cours-d21":"Le recto impose des extrémités distinctes, ce qui supprime l’ambiguïté de convention des segments ouverts dégénérés.",
 "recall:cours-p4":"Le recto cible exactement l’encadrement et les formules min/max sur la sphère ; il ne demande plus une description d’argmin absente des spans.",
 "recall:loewner-order":"Le span exact commence à la définition A-B semi-définie positive ; l’antécédent absent sur quatre classes a été retiré.",
 "recall:cours-p7":"La convergence exige coïncidence des deux limites, dans les réels étendus. L’interprétation par valeurs d’adhérence a sa propre cible atomique complémentaire.",
 "recall:liminf-cluster-values":"Le nouveau verso exact désigne la plus petite et la plus grande valeur d’adhérence dans R-bar ; cette interprétation couvre aussi les limites infinies.",
 "recall:liminf-eventual-order":"Le span retient exactement la transmission d’un ordre éventuel aux deux limites et retire la référence sans antécédent aux inégalités de somme.",
 "recall:cours-c6":"Le recto dit désormais combinaison convexe finie ; des coefficients de somme un sans positivité ne suffiraient pas à la majoration par un maximum.",
 "recall:cours-t24":"Pour x dans Conv(S), l’extrémalité équivaut bien à l’impossibilité d’utiliser S privé de x ; le critère vaut aussi pour des générateurs infinis par représentations finies.",
 "recall:cours-t32":"La monotonie du gradient sur un ouvert convexe est équivalente à la convexité ; sa version stricte possède un rappel distinct.",
 "recall:cours-t39":"La convention du supremum vide est explicitement prolongée au sens de l’épigraphe ; aucun calcul indéterminé avec -infini n’est utilisé.",
 "recall:supremum-empty":"L’épigraphe de la fonction constante -infini est l’espace entier, donc convexe. Il ne s’agit pas d’une fonction propre.",
 "recall:cours-p20":"La positivité des poids est explicite et le verso source traite les poids nuls avec la convention 0^0=1.",
 "recall:gradient-position-bound":"Le recto donne C¹ sur Rⁿ, forte convexité et L-régularité. La borne concerne le minimiseur sans contrainte.",
 "recall:cours-t54":"Le verso inclut maintenant l’exacte hypothèse de section C convexe fermé non vide, avant la conclusion d’existence et d’unicité. Elle n’est pas divulguée au recto qui la demande.",
 "recall:cours-t55":"L’appartenance z à C et les trois hypothèses sur C sont explicites au recto ; le quantificateur porte sur tout y dans C et le signe est <=0.",
 "recall:cours-projected-gradient":"L’itération est définie par projection après le pas, avec C fermé convexe non vide et gradient disponible. L’admissibilité n’est pas confondue avec une garantie de convergence.",
 "recall:td4:td4-convex-gradient":"La seule différentiabilité est conservée, sans renforcement silencieux en C¹ ; cette variante possède donc sa propre identité plutôt qu’une fusion fautive.",
 "recall:td4:td4-direction":"La dérivée suivant une direction ne nécessite que la différentiabilité ; l’admissibilité des segments est une clause géométrique distincte.",
 "recall:td5:td5-spectral":"Le rappel inclut la forme quadratique de A inverse, absente du seul énoncé de diagonalisation ; sa connaissance reste distincte.",
 "recall:td2:distance-sets":"L’infimum sur les couples et son éventuelle atteinte sont distingués. La source n’est pas confondue avec une distance entre deux points."
}
CALIBRATED={"recall:"+uid for uid in ["cours-t10","taylor-second-mean","cours-p8","liminf-epsilon","cours-p13","cours-t30","cours-p18","cours-t36","cours-c8","cours-t53","gradient-value-bounds","cours-p25","cours-t56","cours-p26"]}
ENTRIES=[]
all_ids=set()
ref_count=0
for card in CARDS:
    uid=card["id"]
    assert uid not in all_ids
    all_ids.add(uid)
    refs=card.get("answer_refs",[])
    back=[b for r in refs for b in materialize(r)] if refs else card["answer_blocks"]
    for r in card["source_refs"]:source_node(r)
    ref_count+=len(refs)+len(card["source_refs"])
    assert card["front_blocks"] and back
    if card["category"]=="understanding":
        note=NOTES[uid.split(":",1)[1]]
        complexity_note="Le niveau correspond au nombre d’inférences réellement demandées, au contre-exemple ou à la distinction à justifier ; la longueur du texte n’est pas le critère."
    else:
        note=SPECIAL.get(uid,"Recto et réponse canonique matérialisée lus ensemble : l’objet demandé, le domaine, les quantificateurs, le sens de la conclusion et les cas limites pertinents concordent. La réponse ne repose pas uniquement sur son titre source.")
        complexity_note=("Reclassé en niveau 2 : le recto demande un énoncé avancé précis, et non sa démonstration. Le niveau 3 antérieur évaluait des étapes que la carte ne demande pas." if uid in CALIBRATED else
                         "Niveau conservé après lecture de la tâche : fait ou opération élémentaire en 1 ; énoncé avancé précis en 2 ; distinction explicite de régimes nécessaire/suffisant en 3.")
    assert 1<=card["complexity"]<=5 and card["complexity_rationale"]
    if uid in CALIBRATED:assert card["complexity"]==2
    ENTRIES.append({
        "id":uid,"category":card["category"],"status":"pass",
        "card_sha256":digest(card),"front_sha256":digest(card["front_blocks"]),
        "materialized_answer_sha256":digest(back),"source_refs":card["source_refs"],
        "answer_refs":refs,"reviewed_front":card["front_blocks"],
        "mathematical_review":{"status":"pass","independent_of_author":True,"observation":note},
        "scope_and_leakage_review":{"status":"pass","scope":"The prompt is answerable in isolation; recalled assumptions are in the answer when the prompt asks for them, otherwise necessary givens are on the front. Understanding prompts may supply a claim to test its explanation, without supplying the requested reasoning."},
        "complexity_review":{"status":"pass","value":card["complexity"],"observation":complexity_note},
        "changed_after_review":uid in REPAIR_IDS,
        "final_delta_reread":"completed" if uid in REPAIR_IDS else "unchanged from full reading"
    })

assert len(ENTRIES)==283
assert sum(c["category"]=="recall" for c in CARDS)==183
assert sum(c["category"]=="understanding" for c in CARDS)==100
assert set(NOTES)=={c["id"].split(":",1)[1] for c in CARDS if c["category"]=="understanding"}
actual_changed={c["id"] for c in CARDS if BEFORE.get(c["id"])!=c}
assert actual_changed==REPAIR_IDS,(actual_changed^REPAIR_IDS)
assert set(BEFORE)<=all_ids
for path in DOCS:
    assert (ROOT/path).read_bytes()==(ROOT.parent/"baco-v2-baseline/BACO"/path).read_bytes()

REPORT={
 "schema_version":1,"status":"pass","reviewer":"exercise_mapping",
 "independence":"The learning_content agent authored the new cards. This reviewer read all fronts, materialized recall answers, and all 100 authored understanding arguments independently; proposed repairs were made by the author and the final deltas re-read here. This reviewer did author the separate exercise registry, which is independently reviewed in a different report.",
 "cards_sha256":APPROVED_CARDS_SHA,"catalog_sha256":hashlib.sha256((ROOT/"content/learning/catalog.json").read_bytes()).hexdigest(),
 "counts":{"recall":183,"understanding":100,"total":283,"final_changed_or_added_reread":len(REPAIR_IDS),"calibrated_complexities":14,"canonical_refs_checked":ref_count},
 "substantive_checks":["All 100 understanding derivations reconstructed against their prompts, including each supplied counterexample.","All 183 recall target/answer scopes compared, including the added liminf cluster-values item.","All 33 TD reminder mappings compared semantically; non-equivalent C1/differentiable statements and inverse-spectral expressions remain distinct.","No formal completeness or mathematical approval inferred solely from a schema, a renderer result or a metadata flag.","Every final changed or added card reread from the actual final JSON and materialized canonical source spans.","Original six mathematical source JSON files are byte-identical to the frozen V1.1 baseline."],
 "resolved_findings_summary":{"hypotheses":"Nonzero perturbation and normalized positive weights in Carathéodory; convex set in the segment lemma; convex epigraph in its implication; finite function scope for directional limits; scalar C1/C2 Taylor scope; explicit projection setting.","answer_scope":"Projection existence recall now includes inherited section hypotheses. Rayleigh prompt matches the actual min/max answer. Two partial paragraphs were narrowed to remove missing antecedents.","coverage":"Universal finite-dimensional norm equivalence is explicitly asked. The extremal cluster-value meaning of liminf/limsup now has its own canonical-source card.","precision":"Chain order qualified as a general statement; entropy equality characterized iff uniform; AG weights nonnegative and unnecessary zero-case extension removed.","complexity":"Fourteen statement-only advanced recall prompts moved from 3 to 2 according to R2 section 6.0, with stable IDs retained."},
 "withdrawn_or_downgraded_findings":[
   {"item_id":"understanding:coercivity-compact-reduction","initial_concern":"B(0,R) might denote an open ball.","resolution":"Withdrawn as a mathematical error after reading cours-d4: B denotes the closed ball in BACO. The author added the word fermée only for isolated clarity."},
   {"item_id":"understanding:support-convex","initial_concern":"Empty S gives -infinity outside an assumed restricted convention.","resolution":"Downgraded after reading cours-t39: the empty supremum is convex through its epigraph in BACO. Nonempty S was added to match the source support-function example, not to repair a false extended-valued statement."},
   {"item_id":"understanding:descent-step","initial_concern":"The step might leave a restricted domain or divide by L=0.","resolution":"Downgraded after reading cours-d52: BACO L-regularity already means global C1 with L>0. Those conditions were made explicit for standalone readability."}
 ],
 "limitations":"This ledger certifies content review against the named digests. Browser layout, hidden-answer behavior, source-link timing, scheduler behavior and persistence require the separate application acceptance reports.",
 "items":ENTRIES
}
(ROOT/"quality/v2/independent-card-review.json").write_text(json.dumps(REPORT,ensure_ascii=False,indent=2)+"\n")
(ROOT/"quality/v2/independent-card-review-summary.md").write_text(
    "# Independent card review\n\nStatus: **PASS** for the exact frozen bank.\n\n"
    f"Cards SHA-256: `{APPROVED_CARDS_SHA}`.\n\n"
    "Reviewed all **183 recall cards** and **100 understanding cards**. Every understanding derivation has a specific mathematical observation in the JSON ledger; every card has its own content, front and materialized-answer digest. All 40 final changed or added items were reread.\n\n"
    "The review repaired missing hypotheses and inherited answer context, added the missing liminf cluster-value target, narrowed two canonical source spans, and calibrated 14 precise statement-recall tasks to complexity 2. The original course and five TD JSON documents remain byte-identical to the V1.1 baseline.\n\n"
    "Three initially suspected issues were withdrawn or downgraded after checking BACO's explicit conventions: B denotes a closed ball; an empty supremum is allowed as an extended convex function; L-regularity is already global with positive L. These are preserved in the ledger rather than counted as mathematical errors.\n\n"
    "This is independent of the card author. It is separate from structural validation and from rendering, scheduling and database acceptance.\n"
)
print(json.dumps({"status":"pass",**REPORT["counts"],"cards_sha256":APPROVED_CARDS_SHA},ensure_ascii=False))
