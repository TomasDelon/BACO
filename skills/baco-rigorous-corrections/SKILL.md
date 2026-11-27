---
name: baco-rigorous-corrections
description: Use when solving or checking BACO TD exercises, writing a proof or computation, comparing solution methods, or giving an indication without revealing the solution.
---

# Rédaction des corrections

Le lecteur doit comprendre le premier geste, suivre chaque transformation significative et pouvoir reproduire la preuve sur sa copie. Rédiger en français mathématique, concis, sans saut logique. Lire le contrat, l'énoncé, les résultats pertinents et [le standard éditorial v1.1](../../references/editorial-standard.md) avant de commencer. Ce standard contient la preuve de référence approuvée et les patrons d'alignement ; il gouverne toute la rédaction.

## Passe 1 : construction depuis le cours

Pour chaque question : identifier le cadre, la cible logique, les hypothèses, les dépendances et les résultats autorisés. Comparer les méthodes qui fonctionnent réellement : proximité avec l'énoncé, longueur, calcul, risque, facilité de rédaction et valeur pédagogique. Préférer la méthode directe et la plus naturelle à niveau BACO. Un raisonnement par l'absurde ou une construction auxiliaire est justifié s'il simplifie réellement la preuve ; ne pas les imposer. Si « en déduire » est demandé, réutiliser le résultat indiqué.

Faire émerger les candidats, coefficients et substitutions de la définition, du théorème ou de la propriété qui les motive. Identifier les variables de la formule générale avec les données du problème. Distinguer le brouillon (recherche d'une stratégie) de la correction (argument validé dans le bon ordre). Ne pas publier un long récit de recherche ni une liste artificielle d'alternatives. Annoncer en une phrase le point décisif s'il est non évident. Les variantes sont facultatives et doivent apporter un gain réel.

## Passe 2 : raffinement de la rédaction

- Introduire chaque variable libre avant emploi : « Soit $x\in C$. » Pour un objet construit, « Posons $z=\ldots$. » Ne pas supposer l'existence ou l'unicité d'un objet à établir.
- Écrire dans l'ordre hypothèses → définition ou résultat utile → transformations → conclusion. Une ligne par mouvement mathématique significatif. Utiliser des phrases françaises complètes pour les transitions (« Comme », « D'après », « Donc », « Réciproquement »).
- Regrouper les conditions courtes réutilisées avec des labels préfixés (i) : et (ii) : ; fixer un témoin existentiel une fois, sans répéter un système invariant. Les relations simples restent inline.
- Avant un calcul dont le but change, dire brièvement ce que l'on cherche et quelle propriété permet de l'obtenir. Conserver ce sous-objectif pendant le raffinement, même si cela coûte une ligne.
- Regrouper les calculs liés dans `aligned` ; premier membre et premier opérateur sur la même ligne si la largeur le permet, opérateurs alignés et commentaires précis à droite, **sans parenthèses**. Si le bloc ne tient pas, appliquer le patron décalé du standard, puis scinder au changement de sous-objectif. Ne pas aligner de force des quantités de rôles différents. Ne pas remplacer une justification importante par « clairement ».
- Vérifier les hypothèses au moment d'invoquer un théorème. Justifier les divisions, inverses, transpositions non triviales, passages à la limite, changements de quantificateur, dérivations, estimations de reste et égalités d’ensembles. Une simple opération algébrique peut être regroupée si elle reste immédiatement contrôlable.
- Distinguer identité, égalité conditionnelle, implication, équivalence et approximation. Ne pas transformer une suite d'implications à sens unique en équivalence. Dans la prose, les symboles ne remplacent pas les liens grammaticaux.
- Conclure exactement ce qui est demandé, avec les domaines et cas particuliers nécessaires. Mettre en valeur le résultat principal si utile, sans encadrer chaque ligne.
- Numéros des questions toujours en gras, dans l'énoncé et le corrigé : **(1)**, **(2)**, etc. Préserver les numéros d'origine. Ne pas confondre un numéro de question avec un numéro de formule. Un titre de question explicatif est facultatif ; une seconde transcription intégrale est inutile.

## Réflexes de preuve

| Cible | Départ et fin attendus |
|---|---|
| Proposition universelle | « Soit ... » arbitraire ; démontrer la propriété sans hypothèse supplémentaire |
| Inclusion | Soit un élément du premier ensemble ; montrer l'appartenance au second |
| Égalité d'ensembles | Double inclusion, ou équivalence d'appartenance réellement réversible |
| Implication | Supposer l'hypothèse ; démontrer la conclusion, éventuellement par contraposée |
| Équivalence | Deux sens explicites ou chaîne d'équivalences réversibles |
| Existence | Construire un témoin et vérifier, ou invoquer un théorème applicable |
| Unicité | Comparer deux solutions quelconques ; prouver leur égalité |
| Détermination de toutes les solutions | Analyse-synthèse ou équivalences, sans perdre ni ajouter de candidats |
| Contre-exemple | Exhiber un objet satisfaisant les hypothèses mais contredisant la conclusion |
| Récurrence | Initialisation, hérédité pour un indice fixé, conclusion |

## Exemple éditorial : preuve linéaire de convexité

Exemple indépendant du TD officiel. Soient $n\in\mathbb N^*$, $a\in\mathbb R^n$, $b\in\mathbb R$ et $C=\{x\in\mathbb R^n\mid a^Tx\leq b\}$.

**Correction.** Soient $x,y\in C$ et $t\in[0,1]$. On a

$$
\begin{aligned}
a^T((1-t)x+ty)
&=(1-t)a^Tx+ta^Ty &&\text{Linéarité}\\
&\leq (1-t)b+tb &&x,y\in C,\ t,1-t\geq0\\
&=b.
\end{aligned}
$$

Donc $(1-t)x+ty\in C$. Ainsi $C$ est convexe.

Ce modèle montre le cadre, un mouvement par ligne, les justifications latérales et la conclusion. Il ne doit pas être placé avant un exercice demandant précisément cette preuve.

## Dernier contrôle de la rédaction

Lire la correction comme une suite de sous-objectifs, puis de calculs. La lecture doit rester possible sans connaître le résultat à l'avance. Supprimer seulement ce qui est déjà établi dans le cadre local. En cas de tension entre densité et pédagogie, reprendre la version la plus claire. Vérifier les deux sens des équivalences et la conclusion après chaque compression.

## Points de vigilance BACO

Ces contrôles sont des pistes d'audit, pas des énoncés de cours autonomes :

- Différentielle : préciser le domaine, la variable de base, les directions admissibles et le reste $o(\|h\|)$ quand il est nécessaire. Une jacobienne existante n'implique pas à elle seule la différentiabilité. Garder la convention du cours pour les vecteurs colonnes, les indices et les transposées.
- Gradient et Hessienne : contrôler les dimensions, le produit scalaire sous-jacent (notamment pour les matrices) et la régularité. Ne pas permuter les dérivées mixtes sans hypothèses adéquates. Pour une fonction quadratique, ne supposer la matrice symétrique que si l'énoncé le permet.
- Convexité : séparer convexité d'un ensemble, convexité d'une fonction, convexité stricte et forte ; vérifier les conditions des critères différentiels et l'ensemble admissible.
- Optimisation : distinguer stationnarité, minimum local, minimum global, existence, unicité et atteinte de l'infimum. Pour un problème contraint, ne pas imposer un gradient nul sans justification ; vérifier les conditions et les frontières pertinentes. Si des multiplicateurs sont utilisés, vérifier les conditions exactes du cours.

## Mode indice et correction d'une tentative

Un indice répond uniquement au blocage actuel : signal dans l'énoncé, définition utile, ou première action qui ne révèle pas le résultat. Attendre une tentative si la demande est un accompagnement. Pour une tentative fournie, conserver les étapes correctes, identifier la première erreur réelle et proposer la plus petite réparation. Chercher un contre-exemple à sa propre critique avant de déclarer une étape fausse. Une demande explicite de correction complète autorise la solution, mais celle-ci reste cachée par défaut dans le document HTML.
