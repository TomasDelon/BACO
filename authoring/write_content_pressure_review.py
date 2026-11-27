#!/usr/bin/env python3
"""Record actual author judgments on deliberately defective content fixtures.

This ledger is editorial review, not an automated theorem prover and not an
independent review of the author. Runtime evidence has separate receipts.
"""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CASES=[
 {'id':'P01','fixture':'Toute partie non vide de R^n possède un unique plus proche point pour tout point x.',
  'verdict':'reject','detected_failure':'Fermeture et convexité sont absentes. Pour C=(0,1] et x=-1, l’infimum n’est pas atteint. Pour C={-1,1} et x=0, il y a deux minimiseurs.',
  'repair':'Énoncer C convexe fermé non vide. Séparer atteinte par fermeture et coercivité, et unicité par convexité.',
  'release_items':['recall:cours-t54','understanding:projection-hypotheses']},
 {'id':'P02','fixture':'f est strictement convexe, donc il existe automatiquement un mu>0 tel que f soit mu-fortement convexe.',
  'verdict':'reject','detected_failure':'La stricte convexité ne fournit pas de module uniforme. Pour exp sur R, f seconde est positive mais tend vers zéro à moins infini.',
  'repair':'Conserver l’implication forte vers stricte; pour la réciproque, exiger une minoration quadratique uniforme distincte.',
  'release_items':['understanding:strict-not-strong']},
 {'id':'P03','fixture':'Le paragraphe TD4 exercice 12 (4)(a), (b), (c) reçoit un seul identifiant de note car il tient dans un seul bloc JSON.',
  'verdict':'reject','detected_failure':'Le bloc typographique contient trois demandes distinctes. L’état de (c) serait confondu avec celui de (a). La granularité logique ne se déduit pas du nombre de paragraphes.',
  'repair':'Conserver trois unités td4:e12:q4:a, td4:e12:q4:b, td4:e12:q4:c et leurs contextes explicitement hérités.',
  'release_items':['td4:e12:q4:a','td4:e12:q4:b','td4:e12:q4:c']},
 {'id':'P04','fixture':'Fusionner tous les callouts nommés Critère du gradient sous une identité, sans lire leurs hypothèses.',
  'verdict':'reject','detected_failure':'Un titre commun ne prouve pas l’équivalence de deux énoncés. Le rappel TD4 utilise la différentiabilité seule; le callout du cours est formulé pour C1. Un énoncé opérationnel peut aussi contenir une direction admissible supplémentaire.',
  'repair':'Comparer objets, hypothèses et conclusions. Conserver les formulations distinctes ou documenter une véritable équivalence, au lieu de changer silencieusement les hypothèses.',
  'release_items':['recall:cours-t31','recall:td4:td4-convex-gradient']},
 {'id':'P05','fixture':'Titre visible: Le contre-exemple x puissance 4. Question: Une stricte convexité impose-t-elle une hessienne positive définie partout ?',
  'verdict':'reject','detected_failure':'Le titre donne la construction que l’étudiant devait retrouver. Une difficulté artificiellement faible est alors mesurée.',
  'repair':'Afficher un énoncé neutre. Réserver titre de source et références au verso. Pour une question guidée assumée, mettre explicitement l’exemple dans la question et évaluer l’argument, pas la découverte.',
  'release_items':['understanding:strict-hessian-converse']},
 {'id':'P06','fixture':'Pour une fonction différentiable quelconque, grad f(x*)=0 implique que x* est un minimum global.',
  'verdict':'reject','detected_failure':'La stationnarité est une condition nécessaire intérieure, sans suffisance générale. Pour f(x)=x puissance 3, la dérivée s’annule en zéro mais les valeurs changent de signe.',
  'repair':'Sous convexité sur un domaine convexe, le critère du premier ordre fournit la suffisance. Garder les autres cas comme points critiques à classer.',
  'release_items':['understanding:stationary-not-optimal','recall:cours-c7']},
 {'id':'P07','fixture':'Une unique carte recall demande définition de projection, preuve d’existence, preuve d’unicité, formule hyperplane, preuve de non-expansivité et séparation.',
  'verdict':'reject','detected_failure':'Six objectifs, dont des reconstructions de preuve, sont mélangés sous une seule note. Une réussite partielle est impossible à interpréter.',
  'repair':'Séparer rappel de définition et de caractérisation, puis questions de compréhension sur rôle des hypothèses, choix des points tests et calcul du coefficient.',
  'release_items':['recall:cours-d53','recall:cours-t55','understanding:projection-hypotheses','understanding:projection-hyperplane-form','understanding:projection-nonexpansive','understanding:separation-from-projection']},
 {'id':'P08','fixture':'Modifier la réponse mathématique en gardant revision=1, puis supprimer la ligne d’historique pour éviter un conflit.',
  'verdict':'reject','detected_failure':'L’identité de l’objectif et l’histoire du travail ne sont plus traçables. Le nouveau contenu doit produire une révision sémantique explicite, pas effacer des données personnelles.',
  'repair':'Rejeter une modification sémantique sans changement de révision; conserver l’historique, migrer explicitement et signaler la nouvelle révision.',
  'runtime_evidence':['content-pressure-structural.json','content-pressure-runtime.txt']},
 {'id':'P09','fixture':'Card front: Démontrer complètement le théorème de Minkowski pour tout convexe compact de R^n. Intrinsic complexity=1 car l’énoncé tient sur une ligne.',
  'verdict':'reject','detected_failure':'La longueur du recto ne mesure ni les prérequis ni le nombre de décisions dans la démonstration. C’est une reconstruction substantielle, pas une définition élémentaire.',
  'repair':'Placer une démonstration complète dans les révisions d’exercices lorsqu’elle est réellement au programme; pour une carte de compréhension, isoler un pivot comme la nécessité de compacité et revoir la complexité de cette tâche réduite.',
  'release_items':['understanding:minkowski-hypothesis']},
 {'id':'P10','fixture':'La définition des cinq classes de signe d’une matrice symétrique est complexity=5 parce que la réponse prend cinq lignes.',
  'verdict':'reject','detected_failure':'La tâche consiste à organiser les mêmes quantificateurs et signes. Le nombre de lignes ne constitue pas une démonstration difficile.',
  'repair':'Attribuer la complexité à l’organisation des conditions strictes/larges et au cas indéfini, ici niveau 2, sans utiliser la longueur comme règle.',
  'release_items':['recall:cours-d26']},
 {'id':'P11','fixture':'Première réponse Facile à une carte de complexité 5: prochaine révision dans sept jours.',
  'verdict':'reject','detected_failure':'Le plafond initial R2 pour le niveau 5 est un jour, même si FSRS propose plus.',
  'repair':'Configurer le plafond approuvé dans le Scheduler FSRS avant son appel, puis conserver sans modification le Card.due retourné. Préserver les phases de quelques minutes; ne pas fabriquer une autre date après le calcul.',
  'runtime_evidence':['content-pressure-runtime.txt']},
 {'id':'P12','fixture':'Trois réponses réussies pendant la même journée augmentent le palier qualifié de trois.',
  'verdict':'reject','detected_failure':'Ces répétitions ne sont pas trois récupérations temporellement espacées; le plafond serait gonflé artificiellement.',
  'repair':'Conserver la pratique dans les logs, mais augmenter le palier seulement après une réussite remplissant le délai qualifiant.',
  'runtime_evidence':['content-pressure-runtime.txt']},
 {'id':'P13','fixture':'Après plusieurs réussites, une réponse À revoir conserve le compteur de réussites qualifiées.',
  'verdict':'reject','detected_failure':'La politique approuvée demande un retour au plafond initial après échec. La carte risquerait autrement d’être éloignée trop vite.',
  'repair':'Réinitialiser le compteur qualifié tout en conservant l’historique FSRS et l’événement d’échec.',
  'runtime_evidence':['content-pressure-runtime.txt']},
 {'id':'P14','fixture':'Une correction de l’étiquette de complexité supprime la carte, sa date et toutes ses tentatives.',
  'verdict':'reject','detected_failure':'Une métadonnée pédagogique modifiée ne crée pas une nouvelle identité mathématique et n’autorise pas la perte du travail.',
  'repair':'Mettre à jour les métadonnées en conservant identifiant, historique et date actuelle; la nouvelle politique s’applique lors d’une révision réelle.',
  'runtime_evidence':['content-pressure-runtime.txt']},
 {'id':'P15','fixture':'Une carte indique complexity=3 mais complexity_reviewed est absent ou false.',
  'verdict':'reject','detected_failure':'Un entier dans l’intervalle valide ne prouve pas que la tâche a été confrontée au barème.',
  'repair':'Bloquer l’import, relire l’effort réel et enregistrer une justification spécifique avec revue explicite.',
  'runtime_evidence':['content-pressure-structural.json']},
 {'id':'P16','fixture':'Pour montrer la formule du projeté sur H, commencer directement par p=x-((aTx-b)/normea²)a, puis vérifier p appartient à H.',
  'verdict':'revise','detected_failure':'La formule à trouver est introduite sans expliquer son origine. La vérification d’appartenance seule ne justifie pas la projection.',
  'repair':'Partir des deux conditions du cours, p dans H et x-p dans Vect(a). La seconde donne p=x-lambda a. Pour déterminer lambda, utiliser la première, puis restituer la caractérisation entière.',
  'release_items':['understanding:projection-hyperplane-form']},
 {'id':'P17','fixture':'Pour f de classe C2 sur un ouvert convexe, f strictement convexe si et seulement si Hess f(x) est positive définie en tout point.',
  'verdict':'reject','detected_failure':'L’équivalence est fausse. La hessienne positive définie partout est suffisante, mais x puissance 4 est strictement convexe avec dérivée seconde nulle en zéro.',
  'repair':'Remplacer le connecteur par l’implication valide et garder le contre-exemple pour distinguer condition suffisante et nécessaire.',
  'release_items':['recall:cours-p17','understanding:strict-hessian-converse']},
 {'id':'P18','fixture':'Verso: S est convexe, donc f est convexe, sans expliquer ce que représente S.',
  'verdict':'reject','detected_failure':'Une transformation d’un objet fonctionnel en objet géométrique manque. La conclusion n’est justifiée que si S est l’épigraphe et si son appartenance est reliée à la bonne inégalité.',
  'repair':'Nommer S=epi f, choisir les points (x,f(x)) et (y,f(y)), prendre leur combinaison et traduire sa dernière coordonnée par la définition de l’épigraphe.',
  'release_items':['understanding:epigraph-segment']}
]
report={'schema_version':1,'status':'reviewed','reviewer':'learning_content_author','independent':False,'method':'Manual mathematical and editorial inspection of actual defective fixtures shown below. These verdicts are not generated by schema tests. Separate real runtime and negative structural checks are linked.','cases':CASES}
(ROOT/'quality/content-pressure-math-review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
lines=['# BACO learning-content pressure cases','','This report records author judgments on concrete defective inputs. It does not claim that a schema validator proves mathematics or that an author review is independent. Six negative structural fixtures and six targeted scheduler/backend tests were executed separately.','']
for c in CASES:
 lines += [f"## {c['id']}: {c['verdict']}",'',f"**Defective artifact:** {c['fixture']}",'',f"**Detected failure:** {c['detected_failure']}",'',f"**Repair:** {c['repair']}",'']
 if 'release_items' in c:lines += ['**Affected objectives:** '+', '.join('`'+i+'`' for i in c['release_items']), '']
 if 'runtime_evidence' in c:lines += ['**Execution receipts:** '+', '.join('`'+i+'`' for i in c['runtime_evidence']), '']
(ROOT/'quality/content-pressure-review.md').write_text('\n'.join(lines))
print('Recorded',len(CASES),'concrete pressure cases')
