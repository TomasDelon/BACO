# Standard éditorial BACO v1.1.0

**Principe directeur : compresser la rédaction, jamais le raisonnement.** La meilleure rédaction est celle qu'un étudiant connaissant les prérequis peut reconstruire seul, puis rédiger sur sa copie. Les décisions se prennent dans cet ordre : vérité mathématique, origine naturelle de la méthode, compréhension, économie, rendu visuel. Ne pas optimiser le nombre de lignes isolément.

## 1. Deux passes obligatoires

**Construction.** Identifier l'objectif de la question et le résultat du cours (ou d'une question antérieure) qui permet de l'atteindre. Vérifier les hypothèses. Écrire la forme générale utile et l'adapter à l'énoncé : identification des objets, substitution, résolution d'une condition, décomposition ou choix d'une direction. Faire apparaître le premier geste. Déduire chaque quantité auxiliaire de la propriété qui la rend naturelle. Une preuve directe va des hypothèses à la conclusion ; si la recherche à rebours est utile, faire une analyse-synthèse complète, ou exploiter une existence-unicité déjà établie pour identifier l'objet. Choisir la méthode valide, naturelle et la moins coûteuse en nouveaux objets, opérations et connaissances.

**Raffinement.** Relire l'argument obtenu. Garder le cadre et les raisons décisives ; éliminer les reformulations redondantes, quantificateurs et hypothèses répétés, notations inutilisées, calculs recopiés, rubriques artificielles. Fusionner les étapes de même nature ; séparer celles dont le but change. Contrôler de nouveau la validité des déductions après compression. Si une variante compacte masque le premier geste ou un changement d'objectif, restaurer la phrase ou l'étape qui le rend explicite.

## 2. Grammaire de la rédaction

| Situation observable | Forme à utiliser |
|---|---|
| Introduire un objet arbitraire | « Soit $x\in E$. » |
| Nommer un objet connu ou construit | « Notons $p=P_H(x)$. » ; « Posons $z=\ldots$. » |
| Exploiter une existence | « Il existe $\lambda\in\mathbb R$ tel que ... » ; le témoin est fixé dans la suite de l'argument |
| Hypothèses ou relations courtes | Mathématiques inline dans une phrase, à la suite de « Soient », « Comme », « D'après » |
| Plusieurs conditions courtes qui seront citées ensuite | Une ligne de formule : `(i) :` condition `\qquad\text{et}\qquad` `(ii) :` condition ; même ordre lors de leur réutilisation ou ordre naturel de résolution |
| Changement de sous-objectif non immédiat | Une phrase de but et de moyen : « Pour déterminer $\lambda$, utilisons (i) : » |
| Plusieurs opérations sur le même objet ou la même proposition | Un bloc `aligned` avec justifications locales à droite |
| Nouveau résultat issu d'un calcul terminé | Transition française brève (« Ainsi », « En remplaçant », « On en déduit »), puis résultat inline ou affiché selon sa taille et son importance |

Un paragraphe court peut contenir plusieurs expressions inline. L'affichage n'est pas une récompense pour chaque formule : réserver les blocs aux conditions parallèles, chaînes, matrices, expressions longues, résultats structurants. Une phrase de transition utile vaut mieux qu'un bloc géant. Les labels préfixés `(i) :` remplacent les accolades sous les expressions ; ne numéroter que les relations dont on aura réellement besoin. Laisser les numéros des questions en gras. Employer la notation de l'énoncé ; ne pas introduire un symbole uniquement pour éviter une courte expression.

## 3. Choisir la structure logique, puis l'alignement

- **Identité ou calcul d'une expression :** chaîne de `=` ; même membre gauche, continuation alignée sur l'opérateur. Pour majorer ou minorer, chaîne compatible de `\leq` ou `\geq`. Un changement de quantité exige une transition ou un lien logique explicite, pas un second membre gauche aligné de force.
- **Transformation de propositions :** `\iff` uniquement si les deux sens sont vrais dans le cadre fixé. `\implies` pour une déduction non réversible. Si l'on a besoin seulement d'une implication, ne pas imposer une équivalence. Une chaîne peut combiner des opérateurs si chacun est exact et si l'effet logique global est clair. Pour prouver une équivalence, une implication à sens unique ne suffit pas.
- **Preuve directe / déduction :** partir d'une donnée vraie ; écrire le résultat qui en découle. Une phrase « D'après ... » ou « Donc ... » peut être plus naturelle qu'une flèche. Pour déterminer un objet dont l'existence et l'unicité sont acquises, les conditions nécessaires peuvent suffire à l'identifier ; sinon vérifier le candidat ou prouver les deux sens.
- **Réutilisation :** une hypothèse, une relation ou un témoin établi reste disponible dans son domaine de validité. Citer son label plutôt que recopier un système invariant ou répéter `\exists`. Ne pas déplacer un quantificateur à travers une formule si cela change sa portée. Introduire un témoin à chaque changement de dépendance réel (par exemple $z_t$ dépend de $t$).

### Patron préféré, largeur suffisante

Première expression sur la même ligne que le premier opérateur ; aligner les opérateurs au même endroit et les justifications dans une deuxième colonne. Exemple générique, dans un cadre où les deux sens sont établis :

$$
\begin{aligned}
P&\iff Q &&\text{Justification 1}\\
 &\iff R &&\text{Justification 2}.
\end{aligned}
$$

### Si la largeur est insuffisante

Placer la première expression seule, avec les opérateurs de continuation et leurs membres alignés ; cela libère l'espace occupé par le membre initial.

$$
\begin{aligned}
& P\\
\iff{}& Q &&\text{Justification 1}\\
\iff{}& R &&\text{Justification 2}.
\end{aligned}
$$

Si cela ne suffit pas, couper au changement de sous-objectif naturel, abréger les commentaires sans supprimer leur sens ou conserver un défilement horizontal local lisible. Ne pas réduire la taille des mathématiques au détriment de la lecture. Éviter les alignements imposés à des expressions de rôles différents. Le nombre de blocs n'est pas une métrique de qualité.

**Commentaires :** à droite, après `&&`, sans parenthèses, courts et précis : `\text{Déf. de }H`, `\text{Substitution}`, `\text{Linéarité}`, ou une condition mathématique comme `a\neq0`. Ne pas mettre une formule mathématique dans `\text{...}`. Une justification longue ou stratégique reste dans une phrase avant le bloc. Les opérations élémentaires n'exigent pas systématiquement de commentaire si la transition est immédiatement lisible. Justifier les opérations conditionnelles, les théorèmes, les transformations non immédiates, le changement de signe, les cas limites et la réversibilité au niveau exact où ils interviennent.

## 4. Référence approuvée : projection sur un hyperplan

Version validée par l'utilisateur dans la conversation du 26 novembre 2026. C'est un modèle de rédaction, non une nouvelle transcription de TD4. Pour la résolution effective, respecter les lettres de l'énoncé et établir au préalable la caractérisation affine si elle n'est pas déjà acquise (voir [fondements et sources](pedagogical-foundations.md)).

Soient $a\in\mathbb R^n\setminus\{0\}$, $b\in\mathbb R$ et $H=\{y\in\mathbb R^n:a^Ty=b\}$.

Soit $x\in\mathbb R^n$. Notons $p=P_H(x)$.

D'après la caractérisation du projeté orthogonal,

$$
\text{(i)}:\ p\in H
\qquad\text{et}\qquad
\text{(ii)}:\ x-p\in(\ker a^T)^\perp
=\operatorname{Vect}(a).
$$

D'après (ii), il existe $\lambda\in\mathbb R$ tel que $p=x-\lambda a$.

Pour déterminer $\lambda$, utilisons (i) :

$$
\begin{aligned}
p\in H
&\iff a^Tp=b
&&\text{Déf. de }H\\
&\iff a^T(x-\lambda a)=b
&&\text{Substitution}\\
&\iff a^Tx-\lambda\|a\|^2=b
&&\text{Linéarité}\\
&\iff\lambda=\frac{a^Tx-b}{\|a\|^2}
&&a\neq0.
\end{aligned}
$$

Ainsi,

$$
\boxed{P_H(x)=x-\frac{a^Tx-b}{\|a\|^2}a.}
$$

### Ce qu'il faut reproduire, et non copier mécaniquement

La condition (ii) donne la forme du déplacement ; la condition (i) fixe son coefficient. Le lecteur apprend ce qu'il cherche et pourquoi. Les hypothèses simples restent inline, les deux conditions sont regroupées, le témoin est introduit une fois, la relation est citée au moment utile, la chaîne porte sur une seule cible, les justifications restent à côté des transformations et la conclusion est séparée par un connecteur. On ne demande pas à l'étudiant de mémoriser une formule de projection sortie de nulle part. Les mathématiques restent valides si l'on retire uniquement la mise en forme.

## 5. Deux tests de transfert

**Test A : dérivation quadratique.** Exemple original hors énoncé officiel. Soit $A\in\mathbb R^{n\times n}$. Posons $f:\mathbb R^n\to\mathbb R,\ x\mapsto x^TAx$. Soient $x,h\in\mathbb R^n$. Pour identifier la partie linéaire en $h$, développons :

$$
\begin{aligned}
f(x+h)-f(x)
&=(x+h)^TA(x+h)-x^TAx &&\text{Déf. de }f\\
&=x^TAh+h^TAx+h^TAh &&\text{Développement}\\
&=h^T(A^T+A)x+h^TAh &&\text{Transposition du scalaire }x^TAh.
\end{aligned}
$$

Comme $|h^TAh|\leq\|A\|_{\mathrm{op}}\|h\|^2$, où $\|A\|_{\mathrm{op}}$ est la norme opérateur euclidienne, le dernier terme est $o(\|h\|)$. D'après la définition du différentiel, $df(x)[h]=h^T(A^T+A)x$. Par identification dans le produit scalaire euclidien,

$$\nabla f(x)=(A^T+A)x.$$

La chaîne a un seul membre gauche. Le but explique le développement ; la définition donne la procédure et le reste est justifié. Aucune symétrie non supposée.

**Test B : construction à partir de Jensen.** Soit $f:\mathbb R^n\to\mathbb R$ convexe et majorée par $M\in\mathbb R$. Soient $x,y\in\mathbb R^n$. Montrons que $f(x)\leq f(y)$. Par convexité, pour tous $t\in(0,1)$ et $z\in\mathbb R^n$,

$$f((1-t)y+tz)\leq (1-t)f(y)+tM.$$

Pour obtenir $f(x)$ à gauche, fixons $t\in(0,1)$ et choisissons $z$ tel que

$$
\begin{aligned}
(1-t)y+tz=x
&\iff tz=x-(1-t)y &&\text{Réarrangement}\\
&\iff z=y+\frac{x-y}{t} &&t>0.
\end{aligned}
$$

Ce choix donne $f(x)\leq(1-t)f(y)+tM$ pour tout $t\in(0,1)$. En faisant tendre $t$ vers $0^+$, on obtient $f(x)\leq f(y)$. En échangeant $x$ et $y$, on obtient $f(y)\leq f(x)$. Ainsi $f$ est constante.

Le point auxiliaire est déduit de la formule du cours ; le lecteur n'a pas à deviner sa forme. Pour un calcul direct qui ne comporte aucun changement d'objectif, une seule phrase peut suffire. Ne pas imposer la densité ni la longueur de ces deux modèles à tous les exercices.
