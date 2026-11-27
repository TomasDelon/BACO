# BACO : rédaction indépendante des éléments proposés

## Périmètre

Les trois matériaux fournis donnent **six éléments distincts** : cinq cartes et un exercice de révision. Les identifiants ci-dessous sont des identifiants de travail ; aucune entrée de la banque existante ni aucune donnée personnelle n’a été modifiée.

Les versos des cartes de rappel sont présentés ici pour être lisibles. Dans la banque, ils doivent référencer les extraits canoniques indiqués, en conservant leurs hypothèses de section, plutôt que constituer une deuxième version indépendante du cours. Les trois extraits transmis ne fournissent pas de pointeurs vers la banque réelle : je n’en invente pas.

## A. Existence et unicité du projeté

**ID proposé :** `forward:source-a:projection-existence`  
**Type :** carte de rappel. **Catégorie visible :** Connaissances.  
**Complexité : 2.** Restituer un théorème précis avec trois hypothèses sur l’ensemble, son cadre euclidien et une conclusion d’existence et d’unicité ; aucune démonstration n’est demandée.  
**Référence canonique :** `source-A.source_context` et `source-A.source_statement`, à conserver ensemble.

### Recto

Énoncer le théorème d’existence et d’unicité de la projection orthogonale dans \(\mathbb R^n\), en précisant les hypothèses sur l’ensemble.

### Verso

Soit \(C\subset\mathbb R^n\) **convexe, fermé et non vide**. Pour tout \(x\in\mathbb R^n\), le problème

\[
\min_{y\in C}\|y-x\|^2
\]

admet une unique solution, appelée projeté orthogonal de \(x\) sur \(C\), notée \(P_C(x)\).

**Critère de réussite :** les trois hypothèses sur \(C\), le cadre \(\mathbb R^n\), le quantificateur « pour tout \(x\) » et l’unicité accompagnent l’existence.

**Changement matériel :** les hypothèses présentes uniquement dans l’introduction de section sont rétablies au verso. Le niveau 3 est remplacé par 2 : le caractère avancé du théorème ne transforme pas sa restitution en raisonnement conceptuel.

## B. Stricte convexité et dérivée seconde

**ID proposé :** `forward:source-b:strict-convexity-converse`  
**Type :** carte de compréhension. **Catégorie visible :** Compréhension.  
**Complexité : 3.** Distinguer une implication de sa réciproque et vérifier un contre-exemple contre toutes les hypothèses.  
**Source :** `source-B.source_statement`. Le contre-exemple et son explication constituent une rédaction dérivée.

### Recto

Soit \(f\in C^2(\mathbb R,\mathbb R)\) strictement convexe. A-t-on nécessairement \(f''(x)>0\) pour tout \(x\in\mathbb R\) ? Justifier la réponse.

### Verso

Non. Prenons \(f(x)=x^4\). Cette fonction est de classe \(C^2\) et

\[
f'(x)=4x^3,\qquad f''(x)=12x^2.
\]

Sa dérivée \(f'\) est strictement croissante sur \(\mathbb R\), ce qui entraîne la stricte convexité de \(f\). Pourtant, \(f''(0)=0\).

La condition \(f''>0\) partout est donc **suffisante** pour la stricte convexité ; sa réciproque est fausse.

**Critère de réussite :** fournir un contre-exemple \(C^2\), justifier sa stricte convexité et exhiber un point où la dérivée seconde n’est pas strictement positive. Le seul calcul \(f''\geq0\) prouve la convexité, sans justifier à lui seul la stricte convexité.

**Changements matériels :** la réponse fausse est remplacée par une réfutation justifiée. Le titre qui révélait \(x^4\) est supprimé du recto. La complexité passe de 1 à 3, car le travail demandé est une discrimination conceptuelle avec contre-exemple, indépendamment de la longueur de la question.

## C1. Axiomes d’une norme

**ID proposé :** `forward:source-c:norm-axioms`  
**Type :** carte de rappel. **Catégorie visible :** Connaissances.  
**Complexité : 1.** Restituer les trois propriétés constitutives d’une définition élémentaire, sans les démontrer.  
**Référence canonique :** première entrée de `source-C.source_statements`.

### Recto

Soient \(E\) un espace vectoriel réel et \(N:E\to[0,+\infty)\). Quelles propriétés caractérisent une norme sur \(E\) ?

### Verso

L’application \(N\) est une norme si, pour tous \(x,y\in E\) et \(\lambda\in\mathbb R\),

- **Séparation :** \(N(x)=0\iff x=0\).
- **Homogénéité absolue :** \(N(\lambda x)=|\lambda|N(x)\).
- **Inégalité triangulaire :** \(N(x+y)\leq N(x)+N(y)\).

**Critère de réussite :** conserver la valeur absolue de \(\lambda\), les domaines des variables et les deux sens de la séparation.

**Changement matériel :** la définition devient une carte autonome. Ses trois propriétés ne justifient pas à elles seules une complexité élevée.

## C2. Atteinte des extrema sur un compact

**ID proposé :** `forward:source-c:weierstrass`  
**Type :** carte de rappel. **Catégorie visible :** Connaissances.  
**Complexité : 2.** Énoncer précisément un théorème en associant continuité, compacité, non-vacuité et atteinte des deux extrema.  
**Référence canonique :** deuxième entrée de `source-C.source_statements`.

### Recto

Énoncer le théorème de Weierstrass pour une fonction réelle définie sur \(\mathbb R^n\), avec ses hypothèses et sa conclusion.

### Verso

Soient \(f:\mathbb R^n\to\mathbb R\) continue et \(K\subset\mathbb R^n\) compact non vide. Il existe \(x_{\min},x_{\max}\in K\) tels que

\[
\forall x\in K,\qquad
f(x_{\min})\leq f(x)\leq f(x_{\max}).
\]

Ainsi, \(f\) atteint son minimum et son maximum sur \(K\).

**Critère de réussite :** annoncer l’atteinte, pas seulement l’existence d’un infimum et d’un supremum ; conserver le codomaine réel et la non-vacuité de \(K\).

**Changement matériel :** le résultat est séparé des axiomes de norme et de la projection. Le domaine de la fonction reste celui de l’extrait fourni.

## C3. Caractérisation variationnelle du projeté

**ID proposé :** `forward:source-c:projection-characterization`  
**Type :** carte de rappel. **Catégorie visible :** Connaissances.  
**Complexité : 2.** Restituer une caractérisation avancée avec l’appartenance au convexe, le bon signe et une quantification universelle ; aucune dérivation n’est demandée.  
**Référence canonique :** troisième entrée de `source-C.source_statements`.

### Recto

Énoncer la caractérisation variationnelle du projeté orthogonal sur un ensemble convexe, avec toutes ses hypothèses.

### Verso

Soit \(C\subset\mathbb R^n\) convexe, fermé et non vide. Pour tous \(x,z\in\mathbb R^n\),

\[
z=P_C(x)
\iff z\in C\quad\text{et}\quad
\forall y\in C,\ \langle x-z,y-z\rangle\leq0.
\]

**Critère de réussite :** inclure \(z\in C\), quantifier sur tous les \(y\in C\) et respecter simultanément l’ordre des vecteurs et le signe de l’inégalité.

**Changement matériel :** l’équivalence complète est conservée. Cette carte couvre une propriété différente du théorème d’existence et d’unicité de A ; les deux éléments ne sont pas fusionnés.

## C4. Projection sur un hyperplan

**ID proposé :** `forward:source-c:hyperplane-projection`  
**Type :** exercice de révision, hors file des cartes de rappel.  
**Complexité : 4.** Adapter la caractérisation générale à une direction affine, identifier le déplacement normal puis déterminer son coefficient par la contrainte. Le niveau repose sur ces inférences, pas sur le nombre de lignes.  
**Sources :** caractérisation de `source-C`, existence et unicité de `source-A`. L’identité \((\ker a^T)^\perp=\operatorname{Vect}(a)\) est un prérequis d’algèbre linéaire explicitement nommé, pas un résultat contenu dans les trois phrases de C.

### Énoncé

Soient \(a\in\mathbb R^n\setminus\{0\}\), \(b\in\mathbb R\) et
\(H=\{y\in\mathbb R^n:a^Ty=b\}\).

Pour \(x\in\mathbb R^n\), déterminer \(P_H(x)\) à partir de la caractérisation variationnelle du projeté orthogonal. Justifier le choix du déplacement avant d’en calculer le coefficient.

**Résultat disponible :** pour \(C\) convexe fermé non vide,
\(z=P_C(x)\iff z\in C\) et \(\langle x-z,y-z\rangle\leq0\) pour tout \(y\in C\).

### Correction

L’hyperplan \(H\) est fermé et convexe. Il est non vide, puisque \(\frac{b}{\|a\|^2}a\in H\). Le théorème de projection assure donc l’existence et l’unicité de \(p=P_H(x)\).

Pour adapter la caractérisation du cours, prenons \(v\in\ker a^T\). Comme \(p\in H\), les points \(p+v\) et \(p-v\) appartiennent à \(H\). Les deux inégalités de projection donnent
\(\langle x-p,v\rangle\leq0\) et \(-\langle x-p,v\rangle\leq0\), donc \(\langle x-p,v\rangle=0\).

On obtient ainsi les deux conditions utiles :

\[
\textbf{(i)}:\ p\in H
\qquad\text{et}\qquad
\textbf{(ii)}:\ x-p\in(\ker a^T)^\perp
=\operatorname{Vect}(a).
\]

D’après **(ii)**, il existe \(\lambda\in\mathbb R\) tel que \(p=x-\lambda a\).

Pour déterminer \(\lambda\), utilisons **(i)** :

\[
\begin{aligned}
p\in H
&\iff a^Tp=b &&\text{Définition de }H\\
&\iff a^T(x-\lambda a)=b &&\text{Substitution}\\
&\iff a^Tx-\lambda\|a\|^2=b &&\text{Linéarité}\\
&\iff \lambda=\frac{a^Tx-b}{\|a\|^2} &&a\ne0.
\end{aligned}
\]

Ainsi,

\[
\boxed{P_H(x)=x-\frac{a^Tx-b}{\|a\|^2}a.}
\]

L’existence et l’unicité étaient acquises avant le calcul : les conditions nécessaires ont identifié l’unique projeté. Aucun témoin existentiel n’est réintroduit à chaque ligne.

**Critère de réussite :** justifier la direction normale, annoncer la recherche de \(\lambda\), utiliser l’appartenance à \(H\) pour le calculer et conserver \(a\ne0\). La formule seule ne suffit pas.

**Changements matériels :** les quatre tâches hétérogènes du brouillon C sont séparées. La démonstration reste un exercice, et sa correction part d’un résultat du cours. Le passage du critère variationnel général à l’orthogonalité affine est établi, au lieu d’être présenté comme une propriété apparue sans justification.

## Observations éditoriales et limites de cette tâche

- Les identifiants A, B et C des matériaux sont conservés dans les références ; aucune identité existante n’est remplacée pour changer une complexité.
- L’interface doit afficher uniquement « Connaissances », « Compréhension » ou la référence de l’exercice avant révélation. Les réponses et le nom du contre-exemple ne doivent pas apparaître dans un titre visible ou des métadonnées présentées au recto.
- Chaque unité possède maintenant un objectif cohérent et une réponse complète. Une réponse courte n’est pas automatiquement élémentaire ; une liste longue ne constitue pas automatiquement une démonstration difficile.
- Les classifications sont des propositions éditoriales auto-vérifiées pour les tâches effectivement demandées. Elles ne représentent ni des performances observées ni une difficulté FSRS.
- Sources consultées pour ce travail borné : uniquement `request.json`, le fichier `SKILL.md` demandé et ses références `editorial-standard.md` et `pressure-cases.md`. Le lien vers `references/pedagogical-foundations.md`, mentionné par le standard éditorial, mène à un fichier absent dans l’installation fournie. Cette référence doit être réparée. Aucun contenu attendu ou autre audit n’a été consulté.
- Il s’agit d’une rédaction concrète et d’une vérification mathématique de l’auteur, pas d’un résultat de compilation. Aucun rendu mobile, contrôle visuel ou intégration dans la banque n’est déclaré réussi.


## Vérification après réparation de la référence

**Résultat observé : référence résolue et lue intégralement.** Le fichier `references/pedagogical-foundations.md` est maintenant présent dans l’installation de la skill. Le `SKILL.md` actuel le mentionne explicitement et maintient la priorité du contrat V2 sur les anciennes exclusions de fonctionnalités de V1.1.

SHA-256 du fichier effectivement lu : `5a1d07272c66c82f3f16687c384a09e915d822931772bebf819fcb7c902e848e`.

Cette lecture **n’exige aucune correction mathématique ou pédagogique substantielle des six éléments ci-dessus** :

- La correction C4 distingue déjà la caractérisation variationnelle du cours de son adaptation à un espace affine. Elle établit l’orthogonalité par les deux points admissibles \(p+v\) et \(p-v\) avant d’introduire le coefficient \(\lambda\).
- L’existence du projeté est justifiée avant son identification. Le calcul de \(\lambda\) conserve son sous-objectif explicite, un témoin unique, des équivalences valides et des justifications locales sans parenthèses.
- Les cartes restent séparées selon leur objectif. Les conventions éditoriales sont utilisées comme adaptations BACO ; elles ne sont pas attribuées au livre comme prescriptions de mise en page.
- Les exclusions de flashcards figurant dans l’historique V1.1 ne s’appliquent pas à cette tâche V2.

Le constat initial de fichier manquant est conservé plus haut comme trace de l’échec réellement rencontré ; son état est désormais **résolu**. Cette vérification porte sur le fichier accessible et son contenu. Aucune comparaison avec une archive externe, aucun résultat attendu et aucune autre revue n’ont été consultés. Les six rédactions sont conservées sans modification ; aucune banque ni donnée personnelle n’a changé.
