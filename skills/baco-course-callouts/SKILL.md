---
name: baco-course-callouts
description: Use when writing BACO course reminders, definitions, theorems, criteria, notation or operational methods before TD exercises, or improving their mathematical readability.
---

# Rappels et callouts mathématiques

**Principe :** maximiser la lisibilité des énoncés, pas le nombre de mots ni le nombre de symboles. Lire les résultats officiels puis choisir la formulation la plus immédiatement exploitable. Une phrase française courte fixe le cadre ; une formule exprime la structure mathématique ; une phrase d'intuition n'est ajoutée que si elle change la compréhension.

Lire [le standard éditorial v1.1](../../references/editorial-standard.md) pour le choix inline/display, les formulations parallèles et les démonstrations des rappels. Les énoncés formels doivent être courts mais immédiatement exploitables : reconnaître les hypothèses, la conclusion et la propriété qui servira de premier geste.

## Choisir et ordonner les rappels

Pour chaque groupe d'exercices consécutifs : identifier les objets, définitions, résultats et gestes réellement utilisés, puis leurs prérequis. Introduire une unité avant son premier usage. Ne pas inclure tout un chapitre sous prétexte qu'il est associé au TD. Éviter les doublons ; renvoyer à un rappel déjà introduit. Si le rappel dévoile exactement la réponse à une question, le placer après cette question ou dans sa correction. Le cours visible doit préparer, pas résoudre.

## Sémantique

| Type | Contrat de contenu |
|---|---|
| Définition | Cadre, objet, condition caractéristique exacte ou notation définie |
| Théorème | Hypothèses complètes, conclusion, statut implication/équivalence ; titre fonctionnel |
| Méthode | Signal de reconnaissance, première action, étapes nécessaires, contrôle pertinent |
| Algorithme | Entrées, conditions, opérations précises, sortie et terminaison si nécessaire |
| Notation | Symbole et objet associé, uniquement si utiles et non introduits ailleurs |
| Exemple | Cas minimal qui distingue ou illustre le concept, prose non encadrée |
| Attention | Erreur plausible, raison et bon réflexe, au point de danger |

Ne pas fusionner des définitions et des théorèmes indépendants pour réduire la longueur. Deux formulations équivalentes d'un même concept peuvent être rapprochées en distinguant ce qui est définition et ce qui est un résultat. Utiliser `definition-theorem` uniquement si la source et l'utilisateur autorisent véritablement cette unité ; sinon séparer. Les lemmes, propositions et critères sont des callouts de type Théorème avec un titre explicite. Un théorème ne doit pas être un algorithme déguisé.

## Règles de rédaction

- Introduire le cadre avec « Soit »/« Soient », les fonctions avec domaine, codomaine et loi, les paramètres et dimensions nécessaires. Ne pas introduire des noms qui ne seront pas utilisés.
- Préférer des formules standard : `\iff`, `\implies`, `\forall`, `\exists`, `\in`, `\subset`, normes et produits scalaires du cours. Les quantificateurs formels sont dans les formules, pas des abréviations glissées dans la prose française.
- Utiliser `aligned` pour des conditions parallèles, des équivalences ou des comparaisons ; `cases` pour une vraie disjonction de cas ou une définition par morceaux ; ne pas transformer un énoncé simple en tableau ou en notation artificielle.
- Placer hypothèses communes une seule fois, avant la formule ; inline si elles sont courtes. Si des conditions sont réutilisées, les préfixer (i) : et (ii) : sur une même ligne quand elles tiennent. Ne pas supprimer une hypothèse sous prétexte qu'elle est « intuitive ». Une équivalence engage les deux sens. Différencier strict et large, domaine et codomaine, existence et unicité, notation de définition et propriété démontrée.
- Utiliser le texte pour les transitions, l'intuition, le domaine d'application ou une subtilité, pas pour lire la formule à voix haute. Préférer l'inline pour les expressions courtes ; afficher une équation si sa structure mérite l'espace. Un court paragraphe est acceptable si une formule obscure serait pire.

Les démonstrations de callouts suivent les deux passes du standard ; ne pas convertir toute phrase en un bloc de formule. Les commentaires de calcul se placent à droite sans parenthèses.

## Exemple approuvé : critère spectral

Conserver les cinq critères du prototype, sous la forme validée par l'utilisateur. Exemple éditorial, à rattacher au passage du cours avant usage dans un vrai TD. Introduire $S^n$ comme ensemble des matrices symétriques réelles d'ordre $n$.

**Théorème (Critère spectral)**

Soient $n\in\mathbb N^*$ et $A\in S^n$, de valeurs propres $\lambda_1\leq\cdots\leq\lambda_n$.

$$
\begin{aligned}
A\text{ définie positive}&\iff\lambda_1>0\\
A\text{ semi-définie positive}&\iff\lambda_1\geq0\\
A\text{ définie négative}&\iff\lambda_n<0\\
A\text{ semi-définie négative}&\iff\lambda_n\leq0\\
A\text{ indéfinie}&\iff\lambda_1<0<\lambda_n.
\end{aligned}
$$

Les classes semi-définies incluent les classes définies correspondantes. Ne pas les traiter comme cinq catégories disjointes. Ne pas rajouter une longue paraphrase des lignes. Si une notion nouvelle exige une intuition, la donner à côté, pas à la place de sa formulation.

## Exemple de définition compacte

**Définition (Ensemble convexe)**

Soit $C\subset\mathbb R^n$.

$$
C\text{ convexe}\iff
\forall x,y\in C,\ \forall t\in[0,1],\ (1-t)x+ty\in C.
$$

Une phrase comme « le segment $[x,y]$ reste dans $C$ » est utile si elle connecte cette formule à une figure ; ne pas la rendre obligatoire. Si le cours impose un cadre différent, préserver ce cadre.

## Contrôle avant validation

Vérifier les variables, notations, domaines, quantificateurs, hypothèses, conclusion et statut épistémique de chaque bloc. Se demander : un étudiant peut-il identifier immédiatement le critère à appliquer et les conditions nécessaires ? Si non, réorganiser le bloc sans perdre une information. Examiner la pertinence d'une figure avec `baco-pedagogical-design`. Le rendu du callout et ses compteurs relèvent de `baco-mathreact-publishing`, pas de styles CSS inventés.
