# Fondements pédagogiques et décisions de V1.1

## Source pédagogique effectivement consultée

Justin Skycak, conseillé par Jason Roberts, *The Math Academy Way*, première édition, working draft mis à jour le 13 août 2026, PDF de 510 pages fourni dans la bibliothèque de l'utilisateur. Pages imprimées = pages PDF pour les passages ci-dessous. Les pages 74–75, 140, 217–219, 222–223, 225 et 227 ont été relues dans le PDF original. Les règles de rédaction ci-dessous sont des adaptations BACO, pas des conventions LaTeX prescrites par le livre.

| Passage | Principe exposé par l'auteur | Adaptation BACO |
|---|---|---|
| Ch. 4, p. 74–75, Scaffolded Mastery Learning et Key Prerequisites | Les points de connaissance s'appuient sur des prérequis précis ; les exemples progressent par difficulté | Partir de l'acquis exact qui rend le premier geste possible, adapter la formule à la question |
| P. 140, Direct Instruction is Needed | Démonstration explicite de la compétence et entraînement avec retour correctif pour l'apprenant novice | Une correction résolue montre la sélection de la méthode et son application, plutôt que la seule formule finale |
| Ch. 14, p. 217–218 | Limiter la charge de mémoire de travail par une progression en petits pas | Une transformation significative par ligne ; ne pas cacher une déduction dans une formule complexe |
| P. 219, Micro-Scaffolding | Les exemples résolus fournissent un schéma initial ; le regroupement en sous-objectifs (subgoal labeling, Catrambone 1995) aide à reconnaître la structure du problème et à la transférer | Une phrase de but, par exemple « Pour déterminer $\lambda$, utilisons (i) », organise la chaîne suivante ; aucune rubrique forcée |
| P. 222–223, The Expertise Reversal Effect | Les aides sont retirées progressivement lorsque l'apprenant progresse ; les problèmes de révision demandent de reconnaître la méthode | Détailler le premier usage d'une technique, raccourcir les usages suivants lorsque le patron est déjà établi ; ne pas prétendre que le lecteur le maîtrise sans preuve |
| Ch. 15, p. 225 et 227, Developing Automaticity | L'automatisation des compétences de base libère des ressources de mémoire de travail | Employer des patrons et une notation cohérents ; éviter de recommencer chaque calcul élémentaire comme une nouvelle leçon |

La correction HTML fermée par défaut autorise un essai indépendant, mais ne constitue ni une mesure de maîtrise ni une implémentation du système Math Academy. Pas de quiz, graphe de progression ou flashcards ajoutés en V1.1. Le livre ne dit pas que la formule inline est toujours préférable ni qu'il faut utiliser `aligned` ou numéroter des hypothèses : ces conventions proviennent du retour explicite de l'utilisateur.

## Fidélité au cours BACO : exemple de projection

Le polycopié fourni, `Cours/lectures_temp.pdf`, chapitre 4, §4.4, p. imprimée 78 (page PDF 81), énonce l'existence et l'unicité du projeté sur un convexe fermé non vide (théorème 54), puis la caractérisation variationnelle (théorème 55). TD4, p. 4, exercice 12, questions (1) et (2), demande précisément ces deux résultats avant le calcul de la projection sur l'hyperplan à la question (4)(c). La formulation avec orthogonalité à la direction est un corollaire pour l'espace affine ; ne pas l'attribuer textuellement au théorème 55.

Si cette formulation n'a pas été établie dans un rappel ou une question précédente, la justifier au point d'usage : $H$ est un hyperplan affine fermé, convexe et non vide puisque $a\neq0$ (un point est $ba/\|a\|^2$). Le projeté $p$ existe. Par la caractérisation variationnelle, $p\in H$ et $\langle x-p,y-p\rangle\leq0$ pour tout $y\in H$. Soit $u\in\ker a^T$. Comme $p+u,p-u\in H$, on obtient $\langle x-p,u\rangle\leq0$ et $-\langle x-p,u\rangle\leq0$, donc $\langle x-p,u\rangle=0$. Ainsi $x-p\in(\ker a^T)^\perp=\operatorname{Vect}(a)$, cette dernière égalité provenant de la direction de l'hyperplan (ou de l'inclusion et des dimensions). Réciproquement, la perpendicularité implique l'inégalité variationnelle. Le modèle approuvé est donc utilisable une fois ce prérequis disponible. En situation réelle, conserver $p_C$ et le produit scalaire de l'énoncé si c'est la notation en vigueur ; le modèle $P_H$ est une illustration éditoriale.

## Retour utilisateur : analyse des variantes réelles

Les essais successifs constituent une baseline qualitative observée dans la conversation, et non un test contrôlé avec des agents indépendants.

| Variante observée | Problème constaté | Règle de régression |
|---|---|---|
| Énoncé spectral en prose | Dense et lent à parcourir | Formuler les conditions parallèles par équivalences alignées |
| Première expression seule dans chaque chaîne | Espace gaspillé lorsque le premier membre tient sur la même ligne | Format compact par défaut, format décalé seulement si nécessaire |
| Commentaires entre parenthèses | Bruit typographique | Colonne de justifications sans parenthèses |
| Système répété sous chaque `\iff` avec `\exists\lambda` | Répétition d'informations déjà fixées ; surcharge | Fixer le témoin une fois, conserver les hypothèses et ne réutiliser que la condition utile |
| Chaîne comprimée avec `\implies` final, sans sous-objectif | Le lecteur ne sait plus pourquoi il calcule le coefficient | Garder la phrase de but avant le calcul |
| Chaîne d'égalités de trois quantités différentes | Alignement forcé ; lien logique incertain | Même quantité par chaîne, changement d'objectif annoncé et lié |
| Chaîne mélangeant toutes les propositions avec flèches | Relation entre les conditions du cours moins lisible, malgré la validité locale | Distinguer structure de preuve et bloc de calcul, ne pas forcer le bloc unique |
| Conditions sur plusieurs lignes ou sous accolades | Une partie importante du cadre est visuellement lourde | Conditions courtes préfixées `(i) :`, `(ii) :` sur une ligne si possible |
| Transition seulement « D'après (i) » | Absence du but immédiat, malgré la référence correcte | « Pour déterminer $\lambda$, utilisons (i) : » |
| Version finale approuvée | Bon équilibre entre cadre, but, adaptation, calcul et conclusion | Référence canonique dans `editorial-standard.md` ; ne pas recommencer une variante rejetée sans gain démontré |

Les anciennes règles sur la couleur, la duplication systématique des énoncés ou l'affichage obligatoire de morales ne sont pas réintroduites. Les 82 entrées originales restent tracées dans la matrice V1 ; le livre, l'audit pédagogique et cette série de retours sont des références complémentaires de V1.1.
