# BACO learning-content pressure cases

This report records author judgments on concrete defective inputs. It does not claim that a schema validator proves mathematics or that an author review is independent. Six negative structural fixtures and six targeted scheduler/backend tests were executed separately.

## P01: reject

**Defective artifact:** Toute partie non vide de R^n possède un unique plus proche point pour tout point x.

**Detected failure:** Fermeture et convexité sont absentes. Pour C=(0,1] et x=-1, l’infimum n’est pas atteint. Pour C={-1,1} et x=0, il y a deux minimiseurs.

**Repair:** Énoncer C convexe fermé non vide. Séparer atteinte par fermeture et coercivité, et unicité par convexité.

**Affected objectives:** `recall:cours-t54`, `understanding:projection-hypotheses`

## P02: reject

**Defective artifact:** f est strictement convexe, donc il existe automatiquement un mu>0 tel que f soit mu-fortement convexe.

**Detected failure:** La stricte convexité ne fournit pas de module uniforme. Pour exp sur R, f seconde est positive mais tend vers zéro à moins infini.

**Repair:** Conserver l’implication forte vers stricte; pour la réciproque, exiger une minoration quadratique uniforme distincte.

**Affected objectives:** `understanding:strict-not-strong`

## P03: reject

**Defective artifact:** Le paragraphe TD4 exercice 12 (4)(a), (b), (c) reçoit un seul identifiant de note car il tient dans un seul bloc JSON.

**Detected failure:** Le bloc typographique contient trois demandes distinctes. L’état de (c) serait confondu avec celui de (a). La granularité logique ne se déduit pas du nombre de paragraphes.

**Repair:** Conserver trois unités td4:e12:q4:a, td4:e12:q4:b, td4:e12:q4:c et leurs contextes explicitement hérités.

**Affected objectives:** `td4:e12:q4:a`, `td4:e12:q4:b`, `td4:e12:q4:c`

## P04: reject

**Defective artifact:** Fusionner tous les callouts nommés Critère du gradient sous une identité, sans lire leurs hypothèses.

**Detected failure:** Un titre commun ne prouve pas l’équivalence de deux énoncés. Le rappel TD4 utilise la différentiabilité seule; le callout du cours est formulé pour C1. Un énoncé opérationnel peut aussi contenir une direction admissible supplémentaire.

**Repair:** Comparer objets, hypothèses et conclusions. Conserver les formulations distinctes ou documenter une véritable équivalence, au lieu de changer silencieusement les hypothèses.

**Affected objectives:** `recall:cours-t31`, `recall:td4:td4-convex-gradient`

## P05: reject

**Defective artifact:** Titre visible: Le contre-exemple x puissance 4. Question: Une stricte convexité impose-t-elle une hessienne positive définie partout ?

**Detected failure:** Le titre donne la construction que l’étudiant devait retrouver. Une difficulté artificiellement faible est alors mesurée.

**Repair:** Afficher un énoncé neutre. Réserver titre de source et références au verso. Pour une question guidée assumée, mettre explicitement l’exemple dans la question et évaluer l’argument, pas la découverte.

**Affected objectives:** `understanding:strict-hessian-converse`

## P06: reject

**Defective artifact:** Pour une fonction différentiable quelconque, grad f(x*)=0 implique que x* est un minimum global.

**Detected failure:** La stationnarité est une condition nécessaire intérieure, sans suffisance générale. Pour f(x)=x puissance 3, la dérivée s’annule en zéro mais les valeurs changent de signe.

**Repair:** Sous convexité sur un domaine convexe, le critère du premier ordre fournit la suffisance. Garder les autres cas comme points critiques à classer.

**Affected objectives:** `understanding:stationary-not-optimal`, `recall:cours-c7`

## P07: reject

**Defective artifact:** Une unique carte recall demande définition de projection, preuve d’existence, preuve d’unicité, formule hyperplane, preuve de non-expansivité et séparation.

**Detected failure:** Six objectifs, dont des reconstructions de preuve, sont mélangés sous une seule note. Une réussite partielle est impossible à interpréter.

**Repair:** Séparer rappel de définition et de caractérisation, puis questions de compréhension sur rôle des hypothèses, choix des points tests et calcul du coefficient.

**Affected objectives:** `recall:cours-d53`, `recall:cours-t55`, `understanding:projection-hypotheses`, `understanding:projection-hyperplane-form`, `understanding:projection-nonexpansive`, `understanding:separation-from-projection`

## P08: reject

**Defective artifact:** Modifier la réponse mathématique en gardant revision=1, puis supprimer la ligne d’historique pour éviter un conflit.

**Detected failure:** L’identité de l’objectif et l’histoire du travail ne sont plus traçables. Le nouveau contenu doit produire une révision sémantique explicite, pas effacer des données personnelles.

**Repair:** Rejeter une modification sémantique sans changement de révision; conserver l’historique, migrer explicitement et signaler la nouvelle révision.

**Execution receipts:** `content-pressure-structural.json`, `content-pressure-runtime.txt`

## P09: reject

**Defective artifact:** Card front: Démontrer complètement le théorème de Minkowski pour tout convexe compact de R^n. Intrinsic complexity=1 car l’énoncé tient sur une ligne.

**Detected failure:** La longueur du recto ne mesure ni les prérequis ni le nombre de décisions dans la démonstration. C’est une reconstruction substantielle, pas une définition élémentaire.

**Repair:** Placer une démonstration complète dans les révisions d’exercices lorsqu’elle est réellement au programme; pour une carte de compréhension, isoler un pivot comme la nécessité de compacité et revoir la complexité de cette tâche réduite.

**Affected objectives:** `understanding:minkowski-hypothesis`

## P10: reject

**Defective artifact:** La définition des cinq classes de signe d’une matrice symétrique est complexity=5 parce que la réponse prend cinq lignes.

**Detected failure:** La tâche consiste à organiser les mêmes quantificateurs et signes. Le nombre de lignes ne constitue pas une démonstration difficile.

**Repair:** Attribuer la complexité à l’organisation des conditions strictes/larges et au cas indéfini, ici niveau 2, sans utiliser la longueur comme règle.

**Affected objectives:** `recall:cours-d26`

## P11: reject

**Defective artifact:** Première réponse Facile à une carte de complexité 5: prochaine révision dans sept jours.

**Detected failure:** Le plafond initial R2 pour le niveau 5 est un jour, même si FSRS propose plus.

**Repair:** Configurer le plafond approuvé dans le Scheduler FSRS avant son appel, puis conserver sans modification le Card.due retourné. Préserver les phases de quelques minutes; ne pas fabriquer une autre date après le calcul.

**Execution receipts:** `content-pressure-runtime.txt`

## P12: reject

**Defective artifact:** Trois réponses réussies pendant la même journée augmentent le palier qualifié de trois.

**Detected failure:** Ces répétitions ne sont pas trois récupérations temporellement espacées; le plafond serait gonflé artificiellement.

**Repair:** Conserver la pratique dans les logs, mais augmenter le palier seulement après une réussite remplissant le délai qualifiant.

**Execution receipts:** `content-pressure-runtime.txt`

## P13: reject

**Defective artifact:** Après plusieurs réussites, une réponse À revoir conserve le compteur de réussites qualifiées.

**Detected failure:** La politique approuvée demande un retour au plafond initial après échec. La carte risquerait autrement d’être éloignée trop vite.

**Repair:** Réinitialiser le compteur qualifié tout en conservant l’historique FSRS et l’événement d’échec.

**Execution receipts:** `content-pressure-runtime.txt`

## P14: reject

**Defective artifact:** Une correction de l’étiquette de complexité supprime la carte, sa date et toutes ses tentatives.

**Detected failure:** Une métadonnée pédagogique modifiée ne crée pas une nouvelle identité mathématique et n’autorise pas la perte du travail.

**Repair:** Mettre à jour les métadonnées en conservant identifiant, historique et date actuelle; la nouvelle politique s’applique lors d’une révision réelle.

**Execution receipts:** `content-pressure-runtime.txt`

## P15: reject

**Defective artifact:** Une carte indique complexity=3 mais complexity_reviewed est absent ou false.

**Detected failure:** Un entier dans l’intervalle valide ne prouve pas que la tâche a été confrontée au barème.

**Repair:** Bloquer l’import, relire l’effort réel et enregistrer une justification spécifique avec revue explicite.

**Execution receipts:** `content-pressure-structural.json`

## P16: revise

**Defective artifact:** Pour montrer la formule du projeté sur H, commencer directement par p=x-((aTx-b)/normea²)a, puis vérifier p appartient à H.

**Detected failure:** La formule à trouver est introduite sans expliquer son origine. La vérification d’appartenance seule ne justifie pas la projection.

**Repair:** Partir des deux conditions du cours, p dans H et x-p dans Vect(a). La seconde donne p=x-lambda a. Pour déterminer lambda, utiliser la première, puis restituer la caractérisation entière.

**Affected objectives:** `understanding:projection-hyperplane-form`

## P17: reject

**Defective artifact:** Pour f de classe C2 sur un ouvert convexe, f strictement convexe si et seulement si Hess f(x) est positive définie en tout point.

**Detected failure:** L’équivalence est fausse. La hessienne positive définie partout est suffisante, mais x puissance 4 est strictement convexe avec dérivée seconde nulle en zéro.

**Repair:** Remplacer le connecteur par l’implication valide et garder le contre-exemple pour distinguer condition suffisante et nécessaire.

**Affected objectives:** `recall:cours-p17`, `understanding:strict-hessian-converse`

## P18: reject

**Defective artifact:** Verso: S est convexe, donc f est convexe, sans expliquer ce que représente S.

**Detected failure:** Une transformation d’un objet fonctionnel en objet géométrique manque. La conclusion n’est justifiée que si S est l’épigraphe et si son appartenance est reliée à la bonne inégalité.

**Repair:** Nommer S=epi f, choisir les points (x,f(x)) et (y,f(y)), prendre leur combinaison et traduire sa dernière coordonnée par la définition de l’épigraphe.

**Affected objectives:** `understanding:epigraph-segment`
