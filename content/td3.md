# BACO · TD 3 · Fonctions convexes

### 1 · Caractérisation par la définition

> **Définition 1 · Fonction convexe**
>
> Soient $C\subset\mathbb R^n$ un convexe et $f:C\to\mathbb R$.
>
> \[
> f\text{ convexe}\iff\forall x,y\in C,\ \forall\lambda\in[0,1],\quad f(\lambda x+(1-\lambda)y)\leq\lambda f(x)+(1-\lambda)f(y).
> \]

![Illustration ajoutée : pour q(t)=t² entre 0 et 2, le graphe est sous la corde. À t=0,8, q(t)=0,64 et la corde vaut1,6.](<figures/td3-corde.svg>)

#### 1.1 · Exercice 1

Montrer que les fonctions suivantes sont convexes :

**(1)** $f_1(x)=\langle a,x\rangle+b$, pour $x\in\mathbb R^n$, avec $a\in\mathbb R^n$ et $b\in\mathbb R$.

**(2)** $f_2(x)=\|x\|$, $x\in\mathbb R^n$.

**(3)** $f_6(x)=\max_{i=1,\ldots,n}x_i$ avec $x\in\mathbb R^n$.

> **Démonstration 1 · Correction de l’exercice 1**
>
> Soient $x,y\in\mathbb R^n$ et $\lambda\in[0,1]$.
>
> **(1)** Par linéarité du produit scalaire,
>
> \[
> \begin{aligned}f_1(\lambda x+(1-\lambda)y)&=\lambda\langle a,x\rangle+(1-\lambda)\langle a,y\rangle+b\\&=\lambda f_1(x)+(1-\lambda)f_1(y).\end{aligned}
> \]
>
> L’inégalité de convexité est donc une égalité.
>
> **(2)** Pour majorer la norme de la combinaison convexe, utilisons successivement l’inégalité triangulaire et l’homogénéité de la norme :
>
> \[
> \begin{aligned}\|\lambda x+(1-\lambda)y\|&\leq\|\lambda x\|+\|(1-\lambda)y\|&&\text{inégalité triangulaire}\\&=\lambda\|x\|+(1-\lambda)\|y\|&&\lambda,1-\lambda\geq0.\end{aligned}
> \]
>
> **(3)** Pour majorer un maximum, il suffit de majorer chacun de ses termes par la même quantité. Pour tout $i\in\{1,\ldots,n\}$,
>
> \[
> \lambda x_i+(1-\lambda)y_i\leq\lambda\max_jx_j+(1-\lambda)\max_jy_j.
> \]
>
> Le membre de droite ne dépend pas de $i$. En prenant le maximum à gauche, on obtient
>
> \[
> f_6(\lambda x+(1-\lambda)y)\leq\lambda f_6(x)+(1-\lambda)f_6(y).
> \]
>
> Les trois fonctions sont donc convexes.

#### 1.2 · Exercice 2

Soit $f:C\to\mathbb R$ avec $C\subset\mathbb R^n$ convexe. On rappelle que l’épigraphe de $f$ est l’ensemble

\[
\operatorname{epi}(f):=\{(x,t)\in C\times\mathbb R:f(x)\leq t\}.
\]

Montrer que $f$ est convexe si et seulement si $\operatorname{epi}(f)$ est un sous-ensemble convexe de $\mathbb R^n\times\mathbb R$.

> **Démonstration 2 · Correction de l’exercice 2**
>
> **Sens direct.** Supposons $f$ convexe. Soient $(x,s),(y,t)\in\operatorname{epi}(f)$ et $\lambda\in[0,1]$. Comme $C$ est convexe, $\lambda x+(1-\lambda)y\in C$. De plus,
>
> \[
> \begin{aligned}f(\lambda x+(1-\lambda)y)&\leq\lambda f(x)+(1-\lambda)f(y)&&\text{convexité de }f\\&\leq\lambda s+(1-\lambda)t&&f(x)\leq s,\ f(y)\leq t.\end{aligned}
> \]
>
> Ainsi $\lambda(x,s)+(1-\lambda)(y,t)\in\operatorname{epi}(f)$.
>
> **Réciproquement.** Supposons l’épigraphe convexe. Soient $x,y\in C$ et $\lambda\in[0,1]$. Pour obtenir exactement $\lambda f(x)+(1-\lambda)f(y)$ comme seconde coordonnée, prenons les points $(x,f(x))$ et $(y,f(y))$ de l’épigraphe. Leur combinaison convexe y appartient, d’où, par définition de l’épigraphe,
>
> \[
> f(\lambda x+(1-\lambda)y)\leq\lambda f(x)+(1-\lambda)f(y).
> \]
>
> Ainsi $f$ est convexe.

#### 1.3 · Exercice 3

Soit $f:\mathbb R^n\to\mathbb R$ une fonction convexe bornée supérieurement. Montrer que $f$ est constante.

> **Démonstration 3 · Correction de l’exercice 3**
>
> Soit $M\in\mathbb R$ tel que $f\leq M$ sur $\mathbb R^n$. Soient $x,y\in\mathbb R^n$. Montrons que $f(x)\leq f(y)$. Par convexité, pour tous $z\in\mathbb R^n$ et $t\in(0,1)$,
>
> \[
> \begin{aligned}f((1-t)y+tz)&\leq(1-t)f(y)+tf(z)&&\text{Convexité}\\&\leq(1-t)f(y)+tM&&f(z)\leq M.\end{aligned}
> \]
>
> Pour obtenir $f(x)$ à gauche, fixons $t\in(0,1)$ et cherchons $z$ tel que
>
> \[
> \begin{aligned}(1-t)y+tz=x&\iff tz=x-(1-t)y\\&\iff z=y+\frac{x-y}{t}&&t>0.\end{aligned}
> \]
>
> Ce choix est admissible puisque le domaine est $\mathbb R^n$. On obtient $f(x)\leq(1-t)f(y)+tM$ pour tout $t\in(0,1)$. En faisant tendre $t$ vers $0^+$, on a $f(x)\leq f(y)$. En échangeant $x$ et $y$, on obtient l’inégalité inverse. Donc $f(x)=f(y)$ et $f$ est constante.

> **Définition 2 · Fonction quasi-convexe**
>
> Soient $C\subset\mathbb R^n$ un convexe et $f:C\to\mathbb R$. Pour $\alpha\in\mathbb R$, posons $\operatorname{Lev}(f,\alpha)=\{x\in C:f(x)\leq\alpha\}$.
>
> \[
> f\text{ quasi-convexe}\iff\forall\alpha\in\mathbb R,\quad\operatorname{Lev}(f,\alpha)\text{ est convexe}.
> \]

#### 1.4 · Exercice 4

Soit $f:C\to\mathbb R$ avec $C\subset\mathbb R$ convexe. Montrer que $f$ est quasi-convexe ssi

\[
f(\lambda x+(1-\lambda)y)\leq\max\{f(x),f(y)\},\qquad\forall x,y\in C,\ \lambda\in[0,1].
\]

> **Démonstration 4 · Correction de l’exercice 4**
>
> **Sens direct.** Soient $x,y\in C$ et $\lambda\in[0,1]$. Par définition de la quasi-convexité, les sous-niveaux sont convexes. Pour appliquer cette propriété à $x,y$, choisissons le plus petit niveau qui contient ces deux points : $\alpha=\max\{f(x),f(y)\}$. Alors $x,y\in\operatorname{Lev}(f,\alpha)$, donc $\lambda x+(1-\lambda)y\in\operatorname{Lev}(f,\alpha)$. C’est l’inégalité demandée.
>
> **Réciproquement.** Supposons l’inégalité vérifiée. Soit $\alpha\in\mathbb R$. Pour $x,y\in\operatorname{Lev}(f,\alpha)$ et $\lambda\in[0,1]$,
>
> \[
> f(\lambda x+(1-\lambda)y)\leq\max\{f(x),f(y)\}\leq\alpha.
> \]
>
> Le sous-niveau est donc convexe. Cela vaut aussi lorsqu’il est vide. Ainsi $f$ est quasi-convexe.

#### 1.5 · Exercice 5

Soit $f:\mathbb R\to\mathbb R$ une fonction convexe et $a<b$ deux réels.

**(1)** Montrer que

\[
f(x)\leq\frac{b-x}{b-a}f(a)+\frac{x-a}{b-a}f(b),\qquad\forall x\in[a,b].
\]

**(2)** Montrer que

\[
\frac{f(x)-f(a)}{x-a}\leq\frac{f(b)-f(a)}{b-a}\leq\frac{f(b)-f(x)}{b-x},\qquad\forall x\in(a,b).
\]

> **Démonstration 5 · Correction de l’exercice 5**
>
> **(1)** Soit $x\in[a,b]$. Pour appliquer la définition de convexité aux extrémités $a,b$, cherchons $t\in[0,1]$ tel que $x=(1-t)a+tb$.
>
> \[
> \begin{aligned}x=(1-t)a+tb&\iff x-a=t(b-a)\\&\iff t=\frac{x-a}{b-a}&&a<b.\end{aligned}
> \]
>
> Comme $a\leq x\leq b$, ce coefficient appartient à $[0,1]$. De plus, $1-t=(b-x)/(b-a)$. Par convexité,
>
> \[
> f(x)\leq\frac{b-x}{b-a}f(a)+\frac{x-a}{b-a}f(b).
> \]
>
> **(2)** Soit $x\in(a,b)$. Pour retrouver les quotients de pentes, transformons l’inégalité de (1). Notons $t=(x-a)/(b-a)\in(0,1)$.
>
> \[
> \begin{aligned}&f(x)\leq(1-t)f(a)+tf(b)\\\iff{}&f(x)-f(a)\leq t(f(b)-f(a))\\\iff{}&f(x)-f(a)\leq\frac{x-a}{b-a}(f(b)-f(a))&&\text{Valeur de }t.\end{aligned}
> \]
>
> En divisant par $x-a>0$, on obtient la première inégalité. De même, en isolant $f(b)-f(x)$ :
>
> \[
> \begin{aligned}f(b)-f(x)&\geq(1-t)(f(b)-f(a))\\&=\frac{b-x}{b-a}(f(b)-f(a)).\end{aligned}
> \]
>
> On divise cette fois par $b-x>0$. En réunissant les deux résultats,
>
> \[
> \frac{f(x)-f(a)}{x-a}\leq\frac{f(b)-f(a)}{b-a}\leq\frac{f(b)-f(x)}{b-x}.
> \]
>
> Les pentes des cordes augmentent de gauche à droite.

#### 1.6 · Exercice 6

Montrer qu’une fonction $f:\mathbb R\to\mathbb R$ est convexe si et seulement si

\[
\Delta:=\begin{vmatrix}1&1&1\\x&y&z\\f(x)&f(y)&f(z)\end{vmatrix}\geq0
\]

pour tout $x,y,z$ tels que $x<y<z$.

> **Démonstration 6 · Correction de l’exercice 6**
>
> Soient $x<y<z$. D’après l’exercice 5, la convexité se reconnaît à l’inégalité de la corde en $y$. Pour retrouver cette expression à partir de $\Delta$, développons le déterminant puis regroupons les coefficients de $f(x),f(y),f(z)$ :
>
> \[
> \begin{aligned}\Delta&=(z-y)f(x)-(z-x)f(y)+(y-x)f(z)&&\text{Développement}\\&=(z-x)\left[\frac{z-y}{z-x}f(x)+\frac{y-x}{z-x}f(z)-f(y)\right]&&\text{Factorisation}.\end{aligned}
> \]
>
> Comme $z-x>0$,
>
> \[
> \Delta\geq0\iff f(y)\leq\frac{z-y}{z-x}f(x)+\frac{y-x}{z-x}f(z).
> \]
>
> Si $f$ est convexe, le membre de droite est vrai par l’exercice 5. Réciproquement, si tous ces déterminants sont positifs ou nuls, l’inégalité de convexité vaut pour chaque point strictement entre deux réels distincts. Aux extrémités, elle est une égalité ; si les deux points sont confondus, également. Cela couvre tous les cas de la définition.

#### 1.7 · Exercice 7

Montrer qu’une fonction continue $f:\mathbb R^n\to\mathbb R$ est convexe ssi pour tout $x,y\in\mathbb R^n$

\[
\int_0^1f(x+t(y-x))\,dt\leq\frac{f(x)+f(y)}2.\qquad\text{(1)}
\]

> **Démonstration 7 · Correction de l’exercice 7**
>
> **Sens direct.** Si $f$ est convexe, alors, pour $t\in[0,1]$,
>
> \[
> f(x+t(y-x))\leq(1-t)f(x)+tf(y).
> \]
>
> En intégrant cette inégalité sur $[0,1]$, on obtient $(1)$.
>
> **Réciproquement.** Supposons (1). Soient $u,v\in\mathbb R^n$. Pour montrer la convexité, il faut comparer $f$ à sa corde sur le segment $[u,v]$. Posons, pour $s\in[0,1]$,
>
> \[
> \varphi(s)=f(u+s(v-u)),\qquad \ell(s)=(1-s)f(u)+sf(v).
> \]
>
> Notons $h=\varphi-\ell$ : il suffit de montrer que $h\leq0$. La fonction $h$ est continue et $h(0)=h(1)=0$. Appliquons (1) à deux points quelconques de ce segment, $u+a(v-u)$ et $u+b(v-u)$, où $0\leq a<b\leq1$. Avec le changement de variable $s=a+t(b-a)$ et l’identité $\frac1{b-a}\int_a^b\ell(s)\,ds=(\ell(a)+\ell(b))/2$ pour une fonction affine, on obtient
>
> \[
> \frac1{b-a}\int_a^b h(s)\,ds\leq\frac{h(a)+h(b)}2.\qquad\text{(*)}
> \]
>
> Si $h(c)>0$ en un point $c\in(0,1)$, cherchons un sous-intervalle sur lequel la moyenne de $h$ est strictement plus grande que la moyenne de ses valeurs aux extrémités, pour contredire (*). Posons $\eta=h(c)/2>0$. Comme $h(0)=h(1)=0$, la continuité donne un dernier point $a<c$ et un premier point $b>c$ tels que $h(a)=h(b)=\eta$ ; ces points existent par fermeture des ensembles de niveau dans des segments compacts. Par choix de $a,b$, $h(s)>\eta$ sur $(a,b)$.
>
> \[
> \frac1{b-a}\int_a^b h(s)\,ds>\eta=\frac{h(a)+h(b)}2,
> \]
>
> ce qui contredit (*). Ainsi $h\leq0$, soit $f(u+s(v-u))\leq(1-s)f(u)+sf(v)$ pour tout $s\in[0,1]$. Les points $u,v$ étant arbitraires, $f$ est convexe.

#### 1.8 · Exercice 8

Montrer qu’une fonction $f:C\to\mathbb R$ est convexe, avec $C$ convexe, si et seulement si pour tout $x,y\in C$ et $\alpha\geq0$ tel que $y+\alpha(y-x)\in C$ on a

\[
f(y+\alpha(y-x))\geq f(y)+\alpha\bigl(f(y)-f(x)\bigr).\qquad\text{(2)}
\]

> **Démonstration 8 · Correction de l’exercice 8**
>
> **Sens direct.** Supposons $f$ convexe. Soient $x,y\in C$, $\alpha\geq0$ et $z=y+\alpha(y-x)\in C$. Pour utiliser la définition de convexité, exprimons $y$ comme combinaison de $x,z$ :
>
> \[
> \begin{aligned}z=y+\alpha(y-x)&\iff(1+\alpha)y=\alpha x+z\\&\iff y=\frac\alpha{1+\alpha}x+\frac1{1+\alpha}z&&1+\alpha>0.\end{aligned}
> \]
>
> Les poids sont positifs ou nuls et de somme $1$. Par convexité, $(1+\alpha)f(y)\leq\alpha f(x)+f(z)$. En isolant $f(z)$, on obtient $f(z)\geq f(y)+\alpha(f(y)-f(x))$.
>
> **Réciproquement.** Supposons (2). Soient $u,v\in C$, $t\in(0,1]$ et $w=tu+(1-t)v\in C$. Pour appliquer (2) au couple $(v,w)$, cherchons $\alpha\geq0$ tel que $u=w+\alpha(w-v)$. Or $w-v=t(u-v)$, donc le choix $\alpha=(1-t)/t$ donne bien $u=w+\alpha(w-v)$. D’après (2),
>
> \[
> \begin{aligned}f(u)\geq f(w)+\frac{1-t}{t}(f(w)-f(v))&\iff tf(u)\geq f(w)-(1-t)f(v)&&t>0\\&\iff f(w)\leq tf(u)+(1-t)f(v).\end{aligned}
> \]
>
> Pour $t=0$, l’inégalité est une égalité. Ainsi $f$ est convexe.

#### 1.9 · Exercice 9

Soit $f:C\to\mathbb R$ convexe, avec $C\subset\mathbb R^n$ convexe, et soit $g:I\to\mathbb R$ convexe et croissante sur un intervalle $I$ contenant $f(C)$. Montrer que $g\circ f$ est convexe sur $C$.

> **Démonstration 9 · Correction de l’exercice 9**
>
> Soient $x,y\in C$ et $\lambda\in[0,1]$. Comme $I$ est un intervalle contenant $f(x)$ et $f(y)$, il contient aussi $\lambda f(x)+(1-\lambda)f(y)$. Donc
>
> \[
> \begin{aligned}g\bigl(f(\lambda x+(1-\lambda)y)\bigr)&\leq g\bigl(\lambda f(x)+(1-\lambda)f(y)\bigr)&&f\text{ convexe, }g\text{ croissante}\\&\leq\lambda g(f(x))+(1-\lambda)g(f(y))&&g\text{ convexe}.\end{aligned}
> \]
>
> C’est l’inégalité de convexité de $g\circ f$.

> **Notation 1 · Poids d’une combinaison convexe**
>
> \[
> \Delta_n=\left\{\lambda\in\mathbb R^n:\lambda_i\geq0\ \forall i,\quad\sum_{i=1}^n\lambda_i=1\right\}.
> \]

> **Théorème 1 · Inégalité de Jensen**
>
> Soient $C$ un convexe, $\varphi:C\to\mathbb R$ convexe, $x_1,\ldots,x_n\in C$ et $\lambda\in\Delta_n$.
>
> \[
> \varphi\!\left(\sum_{i=1}^n\lambda_i x_i\right)\leq\sum_{i=1}^n\lambda_i\varphi(x_i).
> \]

#### 1.10 · Exercice 10

Soient $x_1,\ldots,x_n\geq0$ et $\lambda\in\Delta_n$. Montrer que

\[
\sum_{i=1}^n\lambda_i x_i\geq\prod_{i=1}^n x_i^{\lambda_i}.
\]

En déduire que

\[
\frac1n\sum_{i=1}^n x_i\geq\sqrt[n]{\prod_{i=1}^n x_i}.
\]

> **Démonstration 10 · Correction de l’exercice 10**
>
> Les facteurs de poids nul sont omis du produit : ils ne contribuent ni à la somme ni au produit. Cette convention évite l’expression indéfinie $0^0$. Posons $J=\{i:\lambda_i>0\}$.
>
> S’il existe $i\in J$ tel que $x_i=0$, le produit vaut $0$ et l’inégalité résulte de $\sum_i\lambda_i x_i\geq0$. Sinon, les $x_i$ de $J$ sont strictement positifs. Pour faire apparaître une combinaison convexe dans un produit pondéré, utilisons le logarithme : $\log\prod_{i\in J}x_i^{\lambda_i}=\sum_{i\in J}\lambda_i\log x_i$. Or $-\log$ est convexe sur $\mathbb R_+^*$. D’après Jensen,
>
> \[
> -\log\left(\sum_{i\in J}\lambda_i x_i\right)\leq-\sum_{i\in J}\lambda_i\log x_i.
> \]
>
> Comme $\exp$ est croissante, après multiplication par $-1$ on obtient
>
> \[
> \begin{aligned}\sum_{i=1}^n\lambda_i x_i&\geq\exp\left(\sum_{i\in J}\lambda_i\log x_i\right)\\&=\prod_{i\in J}x_i^{\lambda_i}.\end{aligned}
> \]
>
> Pour $\lambda_i=1/n$, cette inégalité devient
>
> \[
> \frac1n\sum_{i=1}^n x_i\geq\prod_{i=1}^n x_i^{1/n}=\sqrt[n]{\prod_{i=1}^n x_i}.
> \]

#### 1.11 · Exercice 11

Soient $a,b\geq0$ et $p,q>1$ avec $1/p+1/q=1$. Montrer que

\[
ab\leq\frac{a^p}{p}+\frac{b^q}{q}.
\]

> **Démonstration 11 · Correction de l’exercice 11**
>
> D’après l’exercice 10, $\lambda_1x_1+\lambda_2x_2\geq x_1^{\lambda_1}x_2^{\lambda_2}$ si les poids sont positifs et de somme $1$. Pour retrouver $ab$ au membre de droite, choisissons $\lambda_1=1/p$ et $\lambda_2=1/q$, dont la somme vaut $1$, puis $x_1=a^p$ et $x_2=b^q$. Ainsi
>
> \[
> \frac{a^p}{p}+\frac{b^q}{q}\geq(a^p)^{1/p}(b^q)^{1/q}=ab.
> \]
>
> Les cas $a=0$ ou $b=0$ sont également inclus.

### 2 · Caractérisations différentielles

> **Théorème 2 · Critère du premier ordre**
>
> Soient $C\subset\mathbb R^n$ un ouvert convexe et $f\in C^1(C;\mathbb R)$.
>
> \[
> f\text{ convexe}\iff\forall x,y\in C,\quad f(y)\geq f(x)+\langle\nabla f(x),y-x\rangle.
> \]

> **Théorème 3 · Critère du second ordre**
>
> Soient $C\subset\mathbb R^n$ un ouvert convexe et $f\in C^2(C;\mathbb R)$. La notation $H\succeq0$ signifie $v^THv\geq0$ pour tout $v\in\mathbb R^n$.
>
> \[
> f\text{ convexe}\iff\forall x\in C,\quad\nabla^2f(x)\succeq0.
> \]
>
> Si $\nabla^2f(x)\succ0$ en tout point, alors $f$ est strictement convexe. En dimension $1$, le critère de convexité s’écrit $f^{\prime\prime}\geq0$.

#### 2.1 · Exercice 12

Montrer, en utilisant une caractérisation différentielle de la convexité, que les fonctions suivantes sont convexes :

**(1)** $f_3(x)=x^p$, pour $x\in\mathbb R^+$ avec $p\geq1$.

**(2)** $f_4(x)=x\ln(x)$, pour $x>0$.

**(3)** $f_5(x)=e^{\alpha x}$, $x\in\mathbb R$ et $\alpha\in\mathbb R$.

**(4)** $f_7(x,y)=x^2/y$ avec $(x,y)\in\mathbb R\times\mathbb R_+^*$.

> **Démonstration 12 · Correction de l’exercice 12**
>
> Pour une fonction $C^2$ sur un ouvert convexe, le critère du second ordre ramène la convexité à la positivité de la dérivée seconde en dimension un, ou de la Hessienne en dimension supérieure.
>
> **(1)** Pour $x>0$, $f_3^{\prime}(x)=px^{p-1}$, puis $f_3^{\prime\prime}(x)=p(p-1)x^{p-2}\geq0$. Ainsi $f_3$ est convexe sur $(0,+\infty)$. Pour inclure $0$, soient $x,y\geq0$, $\lambda\in[0,1]$ et $\varepsilon>0$. La convexité sur l’ouvert donne
>
> \[
> \bigl(\lambda x+(1-\lambda)y+\varepsilon\bigr)^p\leq\lambda(x+\varepsilon)^p+(1-\lambda)(y+\varepsilon)^p.
> \]
>
> Faire tendre $\varepsilon$ vers $0$ et utiliser la continuité de $x\mapsto x^p$ sur $[0,+\infty)$ donne la convexité sur $\mathbb R^+$. Cela inclut $p=1$, où la fonction est affine.
>
> **(2)** Pour $x>0$, $f_4^\prime(x)=\ln x+1$ et $f_4^{\prime\prime}(x)=1/x>0$. Le domaine $(0,+\infty)$ est un ouvert convexe : $f_4$ est même strictement convexe.
>
> **(3)** Pour tout $x\in\mathbb R$, $f_5^{\prime}(x)=\alpha e^{\alpha x}$, puis $f_5^{\prime\prime}(x)=\alpha^2e^{\alpha x}\geq0$. Donc $f_5$ est convexe, et strictement convexe si $\alpha\ne0$. Pour $\alpha=0$, elle est constante.
>
> **(4)** La fonction est de classe $C^2$ sur l’ouvert convexe $\mathbb R\times\mathbb R_+^*$. Calculons son gradient, puis la Hessienne :
>
> \[
> \nabla f_7(x,y)=\begin{pmatrix}2x/y\\-x^2/y^2\end{pmatrix},\qquad\nabla^2 f_7(x,y)=\begin{pmatrix}2/y&-2x/y^2\\-2x/y^2&2x^2/y^3\end{pmatrix}.
> \]
>
> Pour vérifier la positivité de la Hessienne, développons sa forme quadratique et cherchons un carré. Soit $(u,v)\in\mathbb R^2$.
>
> \[
> \begin{aligned}\begin{pmatrix}u&v\end{pmatrix}\nabla^2 f_7(x,y)\begin{pmatrix}u\\v\end{pmatrix}&=\frac{2u^2}{y}-\frac{4xuv}{y^2}+\frac{2x^2v^2}{y^3}\\&=\frac2{y^3}(y^2u^2-2xyuv+x^2v^2)\\&=\frac2{y^3}(yu-xv)^2\geq0&&y>0.\end{aligned}
> \]
>
> La Hessienne est semi-définie positive, donc $f_7$ est convexe.

#### 2.2 · Exercice 13

Soit $f:\mathbb R\to\mathbb R$ une fonction convexe et $a<b$ deux réels, et reprenons les notations de l’exercice 5. Supposons que $f$ est différentiable. En utilisant l’exercice 5, montrer que

\[
f^\prime(a)\leq\frac{f(b)-f(a)}{b-a}\leq f^\prime(b).
\]

En déduire que si $f$ est deux fois différentiable, on a $f^{\prime\prime}(a)\geq0$ et $f^{\prime\prime}(b)\geq0$.

> **Démonstration 13 · Correction de l’exercice 13**
>
> Pour $x\in(a,b)$, l’exercice 5 donne
>
> \[
> \frac{f(x)-f(a)}{x-a}\leq\frac{f(b)-f(a)}{b-a}\leq\frac{f(b)-f(x)}{b-x}.
> \]
>
> Dans la première inégalité, faisons tendre $x$ vers $a^+$ ; dans la seconde, faisons tendre $x$ vers $b^-$. Par dérivabilité,
>
> \[
> f^\prime(a)\leq\frac{f(b)-f(a)}{b-a}\leq f^\prime(b).
> \]
>
> En particulier $f^\prime(a)\leq f^\prime(b)$ pour tous $a<b$ : $f^\prime$ est croissante. Si $f^{\prime\prime}(t)$ existe, alors, pour tout $h\ne0$,
>
> \[
> \frac{f^\prime(t+h)-f^\prime(t)}h\geq0.
> \]
>
> En passant à la limite lorsque $h\to0$, on obtient $f^{\prime\prime}(t)\geq0$, notamment en $a$ et en $b$.

#### 2.3 · Exercice 14

Soit $f:\mathbb R\to\mathbb R$ une fonction convexe différentiable. On définit, pour $x>0$,

\[
F(x)=\frac1x\int_0^x f(t)\,dt.
\]

Montrer que $F$ est convexe.

> **Démonstration 14 · Correction de l’exercice 14**
>
> Pour appliquer la convexité de $f$ sous l’intégrale, ramenons les intervalles d’intégration à un même intervalle fixe. Pour $x>0$, le changement de variable $t=xu$, $dt=x\,du$, donne
>
> \[
> \begin{aligned}F(x)&=\frac1x\int_0^x f(t)\,dt\\&=\int_0^1 f(ux)\,du.\end{aligned}
> \]
>
> Soient $x,y>0$ et $\lambda\in[0,1]$. Pour chaque $u\in[0,1]$, la convexité de $f$ donne
>
> \[
> f\bigl(u(\lambda x+(1-\lambda)y)\bigr)\leq\lambda f(ux)+(1-\lambda)f(uy).
> \]
>
> On intègre cette inégalité sur $[0,1]$ :
>
> \[
> F(\lambda x+(1-\lambda)y)\leq\lambda F(x)+(1-\lambda)F(y).
> \]
>
> C’est exactement la convexité de $F$ sur $(0,+\infty)$.

> **Définition 3 · Convexité stricte**
>
> Soient $C\subset\mathbb R^n$ un convexe et $f:C\to\mathbb R$.
>
> \[
> f\text{ strictement convexe}\iff\forall x\ne y\in C,\ \forall\lambda\in(0,1),\quad f(\lambda x+(1-\lambda)y)<\lambda f(x)+(1-\lambda)f(y).
> \]

#### 2.4 · Exercice 15

Soit $C\subset\mathbb R^n$ un convexe et $\mu>0$. On rappelle qu’une fonction $f:C\to\mathbb R$ est dite $\mu$-fortement convexe, ou fortement convexe de module $\mu$, si $g(x):=f(x)-\frac\mu2\|x\|^2$ est convexe sur $C$.

**(1)** Montrer que $f$ est $\mu$-fortement convexe sur $C$ ssi

\[
f(\lambda x+(1-\lambda)y)\leq\lambda f(x)+(1-\lambda)f(y)-\frac\mu2\lambda(1-\lambda)\|x-y\|^2,
\]

$\forall x,y\in C$ et $\lambda\in[0,1]$.

**(2)** Montrer si $f$ est fortement convexe alors $f$ est strictement convexe.

**(3)** Supposons que $f$ est $C^1$. Montrer que $f$ est $\mu$-fortement convexe sur $C$ ssi

\[
f(y)\geq f(x)+\langle\nabla f(x),y-x\rangle+\frac\mu2\|x-y\|^2,\qquad\forall x,y\in C.
\]

**(4)** Supposons que $f$ est $C^1$. Montrer que $f$ est $\mu$-fortement convexe sur $C$ ssi

\[
\langle\nabla f(x)-\nabla f(y),x-y\rangle\geq\mu\|x-y\|^2,\qquad\forall x,y\in C.
\]

**(5)** Supposons que $f$ est $C^2$. Montrer que $f$ est $\mu$-fortement convexe sur $C$ ssi

\[
\nabla^2f(x)\succeq\mu I,\qquad\forall x\in C.
\]

**(6)** Soit $h=f+g$ avec $f$ fortement convexe et $g$ convexe. Montrer que $h$ est fortement convexe.

**(7)** Montrer que $f(x)=\sqrt{1+\|x\|^2}$ est strictement convexe mais pas fortement convexe.

**(8)** Soit $f(x)=x^TAx+2b^Tx+c$ avec $A\in S^n$, $b\in\mathbb R^n$ et $c\in\mathbb R$. Montrer que $f$ est $\mu$-fortement convexe ssi $A\in S^n_{++}$. Dans ce cas le module de forte convexité est $\mu=2\lambda_{\min}(A)$.

> **Démonstration 15 · Correction de l’exercice 15**
>
> **(1)** Posons $g=f-\frac\mu2\|\cdot\|^2$. Par définition, $f$ est $\mu$-fortement convexe si et seulement si $g$ est convexe. Soient $x,y\in C$, $\lambda\in[0,1]$ et $z=\lambda x+(1-\lambda)y$. Pour traduire la convexité de $g$ en une condition sur $f$,
>
> \[
> \begin{aligned}&g(z)\leq\lambda g(x)+(1-\lambda)g(y)\\\iff{}& f(z)\leq\lambda f(x)+(1-\lambda)f(y)-\frac\mu2\left[\lambda\|x\|^2+(1-\lambda)\|y\|^2-\|z\|^2\right]&&\text{Déf. de }g.\end{aligned}
> \]
>
> Simplifions le terme entre crochets. En développant $\|z\|^2$,
>
> \[
> \begin{aligned}&\lambda\|x\|^2+(1-\lambda)\|y\|^2-\|z\|^2\\&=\lambda(1-\lambda)(\|x\|^2+\|y\|^2-2\langle x,y\rangle)\\&=\lambda(1-\lambda)\|x-y\|^2.\end{aligned}
> \]
>
> En substituant cette identité, la convexité de $g$ équivaut donc à
>
> \[
> f(\lambda x+(1-\lambda)y)\leq\lambda f(x)+(1-\lambda)f(y)-\frac\mu2\lambda(1-\lambda)\|x-y\|^2\quad\forall x,y\in C,\ \lambda\in[0,1].
> \]
>
> **(2)** Si $x\ne y$ et $\lambda\in(0,1)$, le terme $\frac\mu2\lambda(1-\lambda)\|x-y\|^2$ est strictement positif. L’inégalité obtenue à la question précédente est donc stricte après suppression de ce terme : $f$ est strictement convexe.
>
> **(3)** Dans les questions **(3)** et **(4)**, $f\in C^1(C)$ désigne la restriction à $C$ d’une fonction de classe $C^1$ sur un voisinage ouvert de $C$. Le convexe $C$ lui-même peut être fermé ou de dimension inférieure. Posons $g(x)=f(x)-\frac\mu2\|x\|^2$.
>
> Établissons le critère du premier ordre dans ce cadre. Si $g$ est convexe, pour $x,y\in C$, $d=y-x$ et $t\in(0,1]$,
>
> \[
> \frac{g(x+td)-g(x)}t\le g(y)-g(x).
> \]
>
> En faisant tendre $t\downarrow0$, on obtient $g(y)\ge g(x)+\langle\nabla g(x),y-x\rangle$.
>
> Réciproquement, supposons cette inégalité vraie pour tous $x,y\in C$. Soient $x,y\in C$, $\lambda\in[0,1]$ et $z=\lambda x+(1-\lambda)y$. Appliquons l’inégalité aux couples $(z,x)$ et $(z,y)$, puis multiplions respectivement par $\lambda$ et $1-\lambda$. Leur somme donne
>
> \[
> \lambda g(x)+(1-\lambda)g(y)\ge g(z)+\langle\nabla g(z),\lambda x+(1-\lambda)y-z\rangle=g(z).
> \]
>
> Appliquons maintenant le critère obtenu à $g=f-\frac\mu2\|\cdot\|^2$. On a $\nabla g(x)=\nabla f(x)-\mu x$. Pour traduire l’inégalité du premier ordre,
>
> \[
> \begin{aligned}&g(y)\geq g(x)+\langle\nabla g(x),y-x\rangle\\\iff{}& f(y)\geq f(x)+\langle\nabla f(x),y-x\rangle\\&\qquad+\frac\mu2(\|y\|^2-\|x\|^2-2\langle x,y-x\rangle)\\\iff{}& f(y)\geq f(x)+\langle\nabla f(x),y-x\rangle+\frac\mu2\|y-x\|^2.\end{aligned}
> \]
>
> Cette équivalence pour tous $x,y\in C$, jointe à la définition de $g$, donne le critère demandé.
>
> **(4)** Pour faire apparaître la différence des gradients, utilisons le critère de (3) dans les deux sens :
>
> \[
> \begin{aligned}f(y)-f(x)&\geq\langle\nabla f(x),y-x\rangle+\frac\mu2\|x-y\|^2,\\f(x)-f(y)&\geq\langle\nabla f(y),x-y\rangle+\frac\mu2\|x-y\|^2.\end{aligned}
> \]
>
> En additionnant puis en isolant le produit scalaire, $\langle\nabla f(x)-\nabla f(y),x-y\rangle\geq\mu\|x-y\|^2$. Réciproquement, supposons cette inégalité vraie. Pour retrouver l’inégalité de (3), intégrons le gradient le long du segment. Soient $x,y\in C$ et $d=y-x$. Pour $t\in(0,1]$, appliquons l’hypothèse au couple $(x+td,x)$ puis divisons par $t>0$ :
>
> \[
> \langle\nabla f(x+td)-\nabla f(x),d\rangle\geq\mu t\|d\|^2.
> \]
>
> En intégrant sur $[0,1]$, grâce à $f\in C^1$,
>
> \[
> \begin{aligned}f(y)-f(x)-\langle\nabla f(x),d\rangle&=\int_0^1\langle\nabla f(x+td)-\nabla f(x),d\rangle\,dt\\&\geq\frac\mu2\|d\|^2.\end{aligned}
> \]
>
> La question précédente implique alors la $\mu$-forte convexité de $f$.
>
> **(5)** **Précision sur le domaine.** La conclusion utilise l’hypothèse « $C$ ouvert convexe » de la section 3.3 du cours, omise dans l’énoncé de cet exercice. Sous cette hypothèse,
>
> \[
> \begin{aligned}f\text{ $\mu$-fortement convexe}&\iff g=f-\frac\mu2\|\cdot\|^2\text{ convexe}\\&\iff\nabla^2g(x)\succeq0\quad\forall x\in C&&\text{critère du second ordre}\\&\iff\nabla^2f(x)\succeq\mu I\quad\forall x\in C.\end{aligned}
> \]
>
> **Attention** Pour un convexe de dimension inférieure, l’énoncé littéral est faux. Sur $C=\mathbb R\times\{0\}$, la restriction de $f(x_1,x_2)=\frac\mu2x_1^2-x_2^2$ est $\mu$-fortement convexe, car $f-\frac\mu2\|\cdot\|^2=0$ sur $C$. Pourtant $\nabla^2f=\operatorname{diag}(\mu,-2)\not\succeq\mu I$. Les directions extérieures à $C$ ne sont pas contrôlées par la convexité sur $C$.
>
> **(6)** Soit $\mu>0$ un module de forte convexité de $f$. Alors
>
> \[
> h-\frac\mu2\|\cdot\|^2=\left(f-\frac\mu2\|\cdot\|^2\right)+g.
> \]
>
> Les deux termes de droite sont convexes. Leur somme l’est aussi, donc $h$ est $\mu$-fortement convexe.
>
> **(7)** La fonction est de classe $C^2$ sur $\mathbb R^n$. D’après le critère hessien, cherchons le signe de sa Hessienne et l’existence d’une borne strictement positive uniforme. Par la règle de chaîne, $\nabla f(x)=x(1+\|x\|^2)^{-1/2}$. Pour dériver ce produit, notons $s(x)=(1+\|x\|^2)^{-1/2}$. Alors $\nabla s(x)=-x(1+\|x\|^2)^{-3/2}$, d’où
>
> \[
> \begin{aligned}\nabla^2 f(x)&=s(x)I+x\nabla s(x)^T&&\text{Dérivation de }s(x)x\\&=\frac I{\sqrt{1+\|x\|^2}}-\frac{xx^T}{(1+\|x\|^2)^{3/2}}.\end{aligned}
> \]
>
> Soit $v\ne0$. Par Cauchy-Schwarz,
>
> \[
> \begin{aligned}v^T\nabla^2f(x)v&=\frac{(1+\|x\|^2)\|v\|^2-\langle x,v\rangle^2}{(1+\|x\|^2)^{3/2}}\\&\geq\frac{\|v\|^2}{(1+\|x\|^2)^{3/2}}>0.\end{aligned}
> \]
>
> La Hessienne est définie positive en chaque point, donc $f$ est strictement convexe. Pour tester une borne uniforme $\mu I$, cherchons les directions où le minorant précédent est atteint. C’est le cas lorsque $v$ et $x$ sont colinéaires, par égalité dans Cauchy-Schwarz. Prenons $x=te_1$ et $v=e_1$ :
>
> \[
> e_1^T\nabla^2 f(te_1)e_1=\frac1{(1+t^2)^{3/2}}\longrightarrow0\quad\text{lorsque }t\to+\infty.
> \]
>
> Aucun $\mu>0$ ne minore uniformément ces courbures. D’après (5), $f$ n’est donc pas fortement convexe sur $\mathbb R^n$.
>
> **(8)** Puisque $A$ est symétrique, $\nabla f(x)=2Ax+2b$ et $\nabla^2f(x)=2A$. Pour un module fixé $\mu>0$,
>
> \[
> \begin{aligned}f\text{ $\mu$-fortement convexe}&\iff2A\succeq\mu I\\&\iff\mu\leq2\lambda_{\min}(A).\end{aligned}
> \]
>
> Il existe donc un module $\mu>0$ si et seulement si $A\succ0$. Dans ce cas, tous les modules admissibles sont $0<\mu\leq2\lambda_{\min}(A)$, et le plus grand est
>
> \[
> \mu_{\max}=2\lambda_{\min}(A).
> \]
>
> **Attention** L’énoncé doit distinguer « fortement convexe pour un certain module » et « $\mu$-fortement convexe pour un module fixé ». Par exemple, $A=I$ est définie positive mais $f(x)=\|x\|^2$ n’est pas $3$-fortement convexe. Le critère exact pour un $\mu$ fixé est $2A\succeq\mu I$.

#### 2.5 · Exercice 16

On rappelle qu’une application $F:\mathbb R^n\to\mathbb R^n$ est monotone si

\[
\langle F(x)-F(y),x-y\rangle\geq0,\qquad\forall x,y\in\mathbb R^n.
\]

Soit $f:\mathbb R^n\to\mathbb R$ une fonction convexe. Montrer que $\nabla f$ est monotone. Peut-on dire que toute application monotone est le gradient d’une fonction convexe ?

> **Démonstration 16 · Correction de l’exercice 16**
>
> **Attention** La première question suppose que $f$ est différentiable, hypothèse manquante dans la feuille. La convexité seule ne suffit pas à définir $\nabla f$ partout : $t\mapsto|t|$ n’est pas différentiable en $0$. On travaille donc ici avec une fonction convexe différentiable.
>
> Soient $x,y\in\mathbb R^n$. Pour faire apparaître $\nabla f(x)-\nabla f(y)$, utilisons deux fois le critère du premier ordre de la convexité, déjà établi en 15 (3) :
>
> \[
> \begin{aligned}f(y)&\geq f(x)+\langle\nabla f(x),y-x\rangle,\\f(x)&\geq f(y)+\langle\nabla f(y),x-y\rangle.\end{aligned}
> \]
>
> En les additionnant, on obtient $\langle\nabla f(x)-\nabla f(y),x-y\rangle\geq0$. Ainsi $\nabla f$ est monotone.
>
> **La réciproque est fausse dès la dimension $2$.** Cherchons une application linéaire $F(x)=Bx$ qui soit monotone sans pouvoir être un gradient. La monotonie équivaut à $h^TBh\geq0$ pour tout $h$, alors qu’un gradient de classe $C^1$ aurait une jacobienne symétrique. Une matrice antisymétrique non nulle convient, car $h^TBh=0$.
>
> Prenons $B=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, soit $F(x_1,x_2)=(-x_2,x_1)$. Pour $h=x-y$,
>
> \[
> \langle F(x)-F(y),x-y\rangle=(-h_2)h_1+h_1h_2=0.
> \]
>
> Cette application est monotone. Si $F=\nabla\varphi$, alors, puisque $F$ est de classe $C^1$, $\varphi$ serait de classe $C^2$. Le théorème de Schwarz imposerait
>
> \[
> \frac{\partial F_1}{\partial x_2}=\frac{\partial F_2}{\partial x_1},\qquad\text{alors que}\qquad-1\ne1.
> \]
>
> C’est impossible : $F$ n’est le gradient d’aucune fonction, convexe ou non.

#### 2.6 · Exercice 17

Soient $A\in\mathbb R^{m\times n}$, $b\in\mathbb R^m$, $c\in\mathbb R^n\setminus\{0\}$ et $d\in\mathbb R$. Montrer que

\[
f(x)=\frac{\|Ax+b\|^2}{c^Tx+d}
\]

est convexe sur $C=\{x:c^Tx+d>0\}$.

> **Démonstration 17 · Correction de l’exercice 17**
>
> Pour reconnaître une fonction déjà étudiée, développons le numérateur :
>
> \[
> f(x)=\frac{\sum_{i=1}^m(Ax+b)_i^2}{c^Tx+d}=\sum_{i=1}^m\frac{(Ax+b)_i^2}{c^Tx+d}.
> \]
>
> D’après l’exercice 12 (4), $g(s,t)=s^2/t$ est convexe sur $\mathbb R\times(0,+\infty)$. Chaque terme est donc la composée $g\circ u_i$, où $u_i(x)=((Ax+b)_i,c^Tx+d)$ est affine. Pour tout $x\in C$, $u_i(x)$ appartient au domaine de $g$ puisque $c^Tx+d>0$.
>
> Soit $x,y\in C$ et $\lambda\in[0,1]$. Comme $C$ est un demi-espace ouvert, le segment est dans $C$. Par affinité, $u_i(\lambda x+(1-\lambda)y)=\lambda u_i(x)+(1-\lambda)u_i(y)$. La convexité de $g$, puis la somme sur $i$, donnent
>
> \[
> f(\lambda x+(1-\lambda)y)\leq\lambda f(x)+(1-\lambda)f(y).
> \]
>
> Ainsi $f$ est convexe sur $C$.
