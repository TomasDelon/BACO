# BACO · TD 4 · Rappels et corrections

### 1 · Existence de minimiseurs

> **Définition 1 · Minimum et minimiseur**
>
> Soient $C\subset\mathbb R^n$, $f:C\to\mathbb R$ et $x^*\in C$.
>
> \[
> \begin{aligned}x^*\in\operatorname{argmin}_C f&\iff\forall x\in C,\ f(x^*)\le f(x),\\x^*\text{ minimum local}&\iff\exists r>0,\ \forall x\in C\cap B(x^*,r),\ f(x^*)\le f(x).\end{aligned}
> \]
>
> Le minimiseur est un point ; le minimum est la valeur $f(x^*)$. L’infimum existe dans $\overline{\mathbb R}$, mais peut ne pas être atteint.

> **Théorème 1 · Compacité séquentielle**
>
> Soit $K\subset\mathbb R^n$ fermé et borné. Toute suite de points de $K$ possède une sous-suite convergeant vers un point de $K$.

#### 1.1 · Exercice 1

Soit $C\subset\mathbb R^n$ un compact non vide et $f:C\to\mathbb R$ une fonction continue. Montrer qu’il existe $x^*\in C$ tel que $f(x^*)=\min_{x\in C}f(x)$.

> **Démonstration 1 · Correction de l’exercice 1**
>
> Pour appliquer la compacité, construisons une suite dont les valeurs se rapprochent de l’infimum. Montrons d’abord que $f$ est minorée. Sinon, pour tout $k\geq1$, il existe $x_k\in C$ tel que $f(x_k)\leq-k$. Par compacité, une sous-suite $x_{k_j}$ converge vers $x^*\in C$. La continuité donnerait $f(x_{k_j})\to f(x^*)\in\mathbb R$, en contradiction avec $f(x_{k_j})\to-\infty$.
>
> Posons donc $m=\inf_C f\in\mathbb R$. Par définition de l’infimum, choisissons $x_k\in C$ tel que
>
> \[
> m\le f(x_k)<m+\frac1k.
> \]
>
> Une sous-suite converge vers $x^*\in C$. Par continuité et encadrement,
>
> \[
> f(x^*)=\lim_{j\to\infty}f(x_{k_j})=m.
> \]
>
> Ainsi $x^*$ réalise le minimum de $f$ sur $C$.

> **Notation 1 · Domaine et sous-niveau**
>
> Pour $f:\mathbb R^n\to\overline{\mathbb R}$ et $\alpha\in\mathbb R$,
>
> \[
> \operatorname{dom}f=\{x:f(x)<+\infty\},\qquad \operatorname{Lev}(f,\alpha)=\{x:f(x)\le\alpha\}.
> \]

#### 1.2 · Exercice 2

Soit $f:\mathbb R^n\to\overline{\mathbb R}$. On rappelle que $f$ est dite propre si $-\infty\notin f(\mathbb R^n)$ et $\operatorname{dom}(f)\ne\varnothing$. On dira que $f$ est coercive si $\lim_{\|x\|\to\infty}f(x)=+\infty$. Finalement, $f$ est dite semi-continue inférieurement (sci) ssi pour toute suite $(x_n)_n$ convergeant vers $x$ on a $f(x)\le\liminf_{n\to\infty}f(x_n)$.

**(1)** Montrer que $f$ est coercive si et seulement si $\operatorname{Lev}(f,\alpha)$ est borné pour tout $\alpha\in\mathbb R$.

**(2)** Supposons que $f:\mathbb R^n\to(-\infty,+\infty]$ est propre, semi-continue inférieurement et coercive. Montrer qu’il existe $x^*\in\mathbb R^n$ tel que $f(x^*)=\min_{x\in\mathbb R^n}f(x)$.

**(3)** Supposons que $f:\mathbb R^n\to\mathbb R$ est continue et coercive et soit $S\subset\mathbb R^n$ un fermé non vide. Montrer qu’il existe $x^*\in S$ tel que $f(x^*)=\min_{x\in S}f(x)$.

**(4)** Montrer que $f(x,y)=x^2+y^2$ admet un minimum global sur $C=\{(x,y)\in\mathbb R^2:x+y\le-1\}$.

> **Démonstration 2 · Correction de l’exercice 2**
>
> **(1)** Fixons $\alpha\in\mathbb R$. Si $f$ est coercive, il existe $R>0$ tel que $\|x\|>R\Rightarrow f(x)>\alpha$. Donc $\operatorname{Lev}(f,\alpha)\subset\overline B(0,R)$.
>
> Réciproquement, si chaque sous-niveau est borné, pour tout $M\in\mathbb R$ choisissons $R>0$ tel que $\operatorname{Lev}(f,M)\subset\overline B(0,R)$. Alors $\|x\|>R\Rightarrow f(x)>M$, ce qui est exactement la coercivité.
>
> **(2)** Pour se ramener à un compact, cherchons un sous-niveau non vide. Comme $f$ est propre, il existe $x_0\in\operatorname{dom}f$. Posons $\alpha=f(x_0)\in\mathbb R$ et $K=\operatorname{Lev}(f,\alpha)$. Alors $x_0\in K$ et $K$ est borné d’après (1). Il est fermé : si $x_k\in K$ et $x_k\to x$, la semi-continuité inférieure donne
>
> \[
> f(x)\le\liminf_{k\to\infty}f(x_k)\le\alpha.
> \]
>
> Ainsi $K$ est compact. Posons $m=\inf_K f\in[-\infty,\alpha]$. Si $m=-\infty$, choisissons $x_k\in K$ tel que $f(x_k)\leq-k$. Sinon, choisissons $x_k\in K$ tel que $m\leq f(x_k)<m+1/k$. Dans les deux cas, $f(x_k)\to m$. Par compacité, une sous-suite converge vers $x^*\in K$.
>
> \[
> m\leq f(x^*)\leq\liminf_{j\to\infty} f(x_{k_j})=m\qquad\text{Semi-continuité inférieure}.
> \]
>
> Comme $f$ ne prend pas la valeur $-\infty$, $m\in\mathbb R$ et $f(x^*)=m$. Pour $x\notin K$, $f(x)>\alpha\geq m$. Donc $x^*$ minimise $f$ sur tout $\mathbb R^n$.
>
> **(3)** Choisissons $x_0\in S$. Par coercivité, il existe $R>\|x_0\|$ tel que $\|x\|>R\Rightarrow f(x)>f(x_0)$. Le compact non vide $K=S\cap\overline B(0,R)$ admet un minimiseur $x^*$ de $f$ par l’exercice 1. Comme $f(x^*)\le f(x_0)$, tous les points de $S\setminus K$ ont une valeur strictement supérieure à $f(x^*)$. Donc $x^*$ minimise $f$ sur $S$.
>
> **(4)** La fonction $f(x,y)=\|(x,y)\|^2$ est continue et coercive. Le demi-espace $C$ est fermé et non vide : par (3), $f$ admet un minimum global sur $C$.

### 2 · Convexité, points critiques et fonctions quadratiques

> **Théorème 2 · Inégalité du gradient**
>
> Soit $f:\mathbb R^n\to\mathbb R$ convexe et différentiable. Pour tous $x,y\in\mathbb R^n$,
>
> \[
> f(y)\ge f(x)+\langle\nabla f(x),y-x\rangle.
> \]

#### 2.3 · Exercice 3

Soit $C\subset\mathbb R^n$ un convexe non vide et $f:C\to\mathbb R$ une fonction convexe.

**(1)** Montrer que tout minimum local de $f$ sur $C$ est un minimum global.

**(2)** Montrer que l’ensemble $\operatorname{argmin}_C f$ des minimiseurs de $f$ sur $C$ est convexe.

**(3)** Si $f$ est strictement convexe, montrer que $f$ admet au plus un minimiseur sur $C$.

**(4)** Soit $f:\mathbb R^n\to\mathbb R$ de classe $C^1$ et $\mu$-fortement convexe, et $C\subset\mathbb R^n$ un convexe fermé non vide. Montrer que $f$ est coercive, puis que $f$ admet un unique minimiseur sur $C$.

Indication : utiliser l’inégalité $f(y)\ge f(x)+\langle\nabla f(x),y-x\rangle+\frac\mu2\|y-x\|^2$ du TD3.

> **Démonstration 3 · Correction de l’exercice 3**
>
> **(1)** Soit $x^*$ un minimum local. Il existe $r>0$ tel que $f(x^*)\leq f(z)$ pour tout $z\in C\cap B(x^*,r)$. Soit $y\in C$, distinct de $x^*$. Pour comparer $f(y)$ à $f(x^*)$, rapprochons $y$ de $x^*$ sur le segment. Choisissons $0<t<\min(1,r/\|y-x^*\|)$ et posons $z=(1-t)x^*+ty$. Alors $z\in C$ par convexité et $\|z-x^*\|=t\|y-x^*\|<r$.
>
> \[
> \begin{aligned}f(x^*)&\leq f(z)&&\text{Minimalité locale}\\&\leq(1-t)f(x^*)+tf(y)&&\text{Convexité}.\end{aligned}
> \]
>
> Donc $t f(x^*)\leq t f(y)$, puis $f(x^*)\leq f(y)$ car $t>0$. Le cas $y=x^*$ est immédiat ; le minimum est global.
>
> **(2)** Si $\operatorname{argmin}_C f$ est vide, il est convexe. Sinon, soient $x,y$ deux minimiseurs, $m=f(x)=f(y)$ et $t\in[0,1]$. Par convexité de $C$ et de $f$,
>
> \[
> m\le f((1-t)x+ty)\le(1-t)m+tm=m.
> \]
>
> Donc $(1-t)x+ty$ est encore un minimiseur.
>
> **(3)** Si deux minimiseurs distincts $x,y$ existaient, la stricte convexité donnerait
>
> \[
> f\!\left(\frac{x+y}{2}\right)<\frac{f(x)+f(y)}2=\min_C f,
> \]
>
> ce qui est impossible. Cette preuve garantit l’unicité éventuelle, pas l’existence.
>
> **(4)** Pour établir l’existence du minimum, utilisons la coercivité. L’inégalité indiquée, appliquée en $x=0$, donne
>
> \[
> \begin{aligned}f(y)&\geq f(0)+\langle\nabla f(0),y\rangle+\frac\mu2\|y\|^2\\&\geq f(0)-\|\nabla f(0)\|\,\|y\|+\frac\mu2\|y\|^2&&\text{Cauchy-Schwarz}.\end{aligned}
> \]
>
> Comme $\mu>0$, le minorant tend vers $+\infty$ lorsque $\|y\|\to\infty$. Donc $f$ est coercive. Sa continuité et le caractère fermé non vide de $C$ donnent l’existence par l’exercice 2 (3).
>
> Pour l’unicité, la convexité forte implique la stricte convexité. Par (3), le minimiseur est unique.

> **Théorème 3 · Classer un point critique**
>
> Soit $f\in C^2(U)$, où $U\subset\mathbb R^n$ est ouvert, et soit $x^*\in U$ tel que $\nabla f(x^*)=0$. Alors
>
> \[
> \begin{aligned}\nabla^2f(x^*)\succ0&\implies x^*\text{ minimum local strict},\\\nabla^2f(x^*)\prec0&\implies x^*\text{ maximum local strict},\\\nabla^2f(x^*)\text{ indéfinie}&\implies x^*\text{ point selle}.\end{aligned}
> \]
>
> Une hessienne semi-définie singulière ne permet pas, à elle seule, de conclure. Pour $H=\left(\begin{smallmatrix}a&b\\b&c\end{smallmatrix}\right)$, $H\succ0\iff a>0$ et $\det H>0$ ; $\det H<0$ implique que $H$ est indéfinie.

#### 2.4 · Exercice 4

Trouver et déterminer la nature des points critiques des fonctions $f:\mathbb R^d\to\mathbb R$, $d=2,3$.

**(1)** $f(x,y)=2x^3+3y^2+3x^2y-24y$.

**(2)** $f(x,y)=x^2+y^2-2x-4y$.

**(3)** $f(x,y)=x^2-y^2$.

**(4)** $f(x,y)=x^3+y^3-3x-3y$.

**(5)** $f(x,y,z)=-3z^2+2y^2+2xz+2y+1$.

> **Démonstration 4 · Correction de l’exercice 4**
>
> Pour chaque fonction, la règle de Fermat impose $\nabla f=0$ aux extrema locaux. On détermine d’abord tous les points critiques, puis on étudie la Hessienne en ces points.
>
> **(1)** On calcule
>
> \[
> \nabla f(x,y)=\begin{pmatrix}6x(x+y)\\6y+3x^2-24\end{pmatrix},\qquad\nabla^2 f(x,y)=\begin{pmatrix}12x+6y&6x\\6x&6\end{pmatrix}.
> \]
>
> Pour déterminer les points critiques, résolvons
>
> \[
> \nabla f(x,y)=0\iff\begin{cases}x(x+y)=0\\6y+3x^2-24=0.\end{cases}
> \]
>
> Si $x=0$, la seconde équation donne $y=4$. Si $y=-x$, elle donne $x^2-2x-8=(x-4)(x+2)=0$. Réciproquement, les trois points $(0,4)$, $(4,-4)$ et $(-2,2)$ annulent le gradient. Pour les classer, calculons :
>
> \[
> \begin{aligned}\nabla^2f(0,4)&=\operatorname{diag}(24,6)\succ0,\\\det\nabla^2f(4,-4)&=24\cdot6-24^2=-432<0,\\\det\nabla^2f(-2,2)&=(-12)\cdot6-(-12)^2=-216<0.\end{aligned}
> \]
>
> Ainsi $(0,4)$ est un minimum local strict ; les deux autres points sont des points selles. Ce minimum n’est pas global : $f(x,0)=2x^3\to-\infty$ lorsque $x\to-\infty$.
>
> **(2)** Le gradient $(2x-2,2y-4)^T$ s’annule uniquement en $(1,2)$. Pour déterminer la nature globale du point, complétons les carrés :
>
> \[
> f(x,y)=x^2-2x+y^2-4y=(x-1)^2+(y-2)^2-5.
> \]
>
> Les deux carrés sont positifs ou nuls et s’annulent simultanément seulement en $(1,2)$. C’est l’unique minimum global, strict, de valeur $-5$.
>
> **(3)** $\nabla f=(2x,-2y)^T$ s’annule uniquement en $(0,0)$. La hessienne $\operatorname{diag}(2,-2)$ est indéfinie, donc l’origine est un point selle. On le voit aussi avec $f(t,0)=t^2>0$ et $f(0,t)=-t^2<0$ pour $t\ne0$.
>
> **(4)** Les équations $3x^2-3=0$ et $3y^2-3=0$ donnent les quatre points $(\pm1,\pm1)$. La Hessienne $\nabla^2 f(x,y)=\operatorname{diag}(6x,6y)$ est diagonale : son signe est celui de ses éléments diagonaux.
>
> \[
> \begin{aligned}(1,1)&:\ \text{minimum local strict}&&\nabla^2 f\succ0,\\(-1,-1)&:\ \text{maximum local strict}&&\nabla^2 f\prec0,\\(1,-1),\ (-1,1)&:\ \text{points selles}&&\nabla^2 f\text{ indéfinie}.\end{aligned}
> \]
>
> Les extrema ne sont pas globaux, car $f(x,0)=x^3-3x$ n’est ni majorée ni minorée.
>
> **(5)** Les équations du gradient donnent
>
> \[
> \nabla f(x,y,z)=\begin{pmatrix}2z\\4y+2\\2x-6z\end{pmatrix}=0\iff(x,y,z)=\left(0,-\frac12,0\right).
> \]
>
> La hessienne constante vaut
>
> \[
> H=\begin{pmatrix}0&0&2\\0&4&0\\2&0&-6\end{pmatrix},\qquad e_2^THe_2=4>0,\quad e_3^THe_3=-6<0.
> \]
>
> Elle est indéfinie : ce point critique est un point selle.

#### 2.5 · Exercice 5 ★

Soit $n\ge2$ et $p:\mathbb R^n\to\mathbb R$ la fonction polynomiale définie par

\[
x=(x_1,\ldots,x_n)\longmapsto p(x):=(1+x_n)^3\sum_{i=1}^{n-1}x_i^2+x_n^2.
\]

**(1)** Montrer que $0_{\mathbb R^n}$ est le seul point critique de $p$.

**(2)** Montrer que $0_{\mathbb R^n}$ est minimum local strict de $p$, mais qu’il n’est pas minimum global de $p$.

> **Démonstration 5 · Correction de l’exercice 5**
>
> **(1)** Les dérivées partielles sont
>
> \[
> \begin{aligned}\frac{\partial p}{\partial x_i}(x)&=2(1+x_n)^3x_i &&i<n,\\\frac{\partial p}{\partial x_n}(x)&=3(1+x_n)^2\sum_{i=1}^{n-1}x_i^2+2x_n.\end{aligned}
> \]
>
> Si $x_n=-1$, la dernière dérivée vaut $-2$, donc le point n’est pas critique. Sinon, l’annulation des $n-1$ premières dérivées impose $x_1=\cdots=x_{n-1}=0$. La dernière dérivée impose alors $x_n=0$. Réciproquement, toutes les dérivées sont nulles à l’origine.
>
> **(2)** Pour vérifier la minimalité locale, examinons le signe de $p(x)-p(0)=p(x)$. Si $\|x\|<1$, alors $1+x_n>0$. Ainsi les deux termes de $p(x)=(1+x_n)^3\sum_{i=1}^{n-1}x_i^2+x_n^2$ sont positifs ou nuls et leur somme s’annule seulement en $x=0$. Donc $0$ est un minimum local strict.
>
> Pour exclure un minimum global, cherchons à rendre le premier terme négatif. Prenons $x_n=-2$, puis faisons varier une autre coordonnée. Comme $n\geq2$, pour $t\in\mathbb R$,
>
> \[
> p(t,0,\ldots,0,-2)=(-1)^3t^2+4=4-t^2.
> \]
>
> Pour $|t|>2$, cette valeur est strictement négative, donc inférieure à $p(0)$. Le minimum n’est pas global.

#### 2.6 · Exercice 6

Soit $f(x)=x^TAx+2b^Tx+c$ avec $A\in S^n$, $b\in\mathbb R^n$, $c\in\mathbb R$.

**(1)** Montrer que $x^*$ est un point stationnaire si et seulement si $Ax^*=-b$.

**(2)** Si $A\succeq0$, alors $x^*$ est un minimum global si et seulement si $Ax^*=-b$.

**(3)** Si $A\succeq0$, montrer que les assertions suivantes sont équivalentes : **(i)** $b\in\operatorname{Im}(A)$ ; **(ii)** $f$ admet un minimiseur ; **(iii)** $f$ est minorée.

**(4)** Si $A\succ0$, alors $x^*=-A^{-1}b$ est un minimum global strict de $f$.

**(5)** Montrer que $f$ est coercive ssi $A\succ0$.

**(6)** Montrer que

\[
f(x)\ge0,\ \forall x\in\mathbb R^n\iff\begin{pmatrix}A&b\\b^T&c\end{pmatrix}\succeq0.
\]

> **Démonstration 6 · Correction de l’exercice 6**
>
> **(1)** Puisque $A^T=A$, on a $\nabla f(x)=2Ax+2b$. Ainsi $\nabla f(x^*)=0\iff Ax^*=-b$.
>
> **(2)** Tout minimum global est stationnaire par la règle de Fermat. Réciproquement, si $Ax^*=-b$, alors, pour tout $h\in\mathbb R^n$,
>
> \[
> \begin{aligned}f(x^*+h)-f(x^*)&=2\langle Ax^*+b,h\rangle+h^TAh\\&=h^TAh\ge0 &&\text{car }A\succeq0.\end{aligned}
> \]
>
> Donc $x^*$ est un minimum global.
>
> **(3)** D’après (2), l’existence d’un minimiseur équivaut à celle d’une solution de $Ax^*=-b$, soit $-b\in\operatorname{Im}(A)$. Comme l’image de $A$ est un sous-espace vectoriel, cela équivaut à $b\in\operatorname{Im}(A)$ : (i) et (ii) sont équivalentes. De plus, (ii) implique (iii). Montrons la contraposée de (iii) $\implies$ (i). Comme $A$ est symétrique, $\operatorname{Im}(A)=(\ker A)^\perp$. Si $b\notin\operatorname{Im}(A)$, il existe $v\in\ker A$ tel que $b^Tv\ne0$.
>
> Pour tester la minoration, prenons donc la direction $v$ : le terme quadratique disparaît, mais le terme linéaire reste.
>
> \[
> \begin{aligned}f(tv)&=t^2v^TAv+2t\,b^Tv+c\\&=2t\,b^Tv+c&&Av=0.\end{aligned}
> \]
>
> Lorsque $t$ tend vers l’infini du signe opposé à $b^Tv$, $f(tv)\to-\infty$. Ainsi $f$ n’est pas minorée. Les trois assertions sont donc équivalentes.
>
> **(4)** Si $A\succ0$, elle est inversible et l’unique solution de $Ax^*=-b$ est $x^*=-A^{-1}b$. Pour tout $h\ne0$, l’identité de la question 2 donne $f(x^*+h)-f(x^*)=h^TAh>0$. Le minimum global est donc strict.
>
> **(5)** Si $A\succ0$, alors $\lambda_{\min}(A)>0$. Pour contrôler la valeur de $f(x)$ lorsque $\|x\|\to\infty$, minorons le terme quadratique par l’encadrement spectral et le terme linéaire par Cauchy-Schwarz :
>
> \[
> \begin{aligned}f(x)&=x^TAx+2b^Tx+c\\&\geq\lambda_{\min}(A)\|x\|^2-2\|b\|\,\|x\|+c.\end{aligned}
> \]
>
> Le minorant tend vers $+\infty$ lorsque $\|x\|\to\infty$, donc $f$ est coercive. Réciproquement, si $A$ n’est pas définie positive, il existe $v\ne0$ tel que $v^TAv\leq0$. Étudions $f(tv)=t^2v^TAv+2t\,b^Tv+c$. Si $v^TAv<0$, $f(tv)\to-\infty$ lorsque $|t|\to\infty$. Si $v^TAv=0$, la fonction de $t$ est affine : constante, ou tendant vers $-\infty$ dans un sens. Dans les deux cas, $f$ n’est pas coercive.
>
> **(6)** Posons $M=\left(\begin{smallmatrix}A&b\\b^T&c\end{smallmatrix}\right)$. Si $M\succeq0$, alors $f(x)=(x,1)^TM(x,1)\geq0$ pour tout $x$.
>
> Réciproquement, supposons $f\geq0$. Pour obtenir la positivité de la forme quadratique de $M$ sur tout $\mathbb R^{n+1}$, soient $u\in\mathbb R^n$ et $t\ne0$. Développons et factorisons $t^2$ :
>
> \[
> \begin{aligned}\begin{pmatrix}u\\t\end{pmatrix}^{T}M\begin{pmatrix}u\\t\end{pmatrix}&=u^TAu+2t\,b^Tu+ct^2\\&=t^2\left[(u/t)^TA(u/t)+2b^T(u/t)+c\right]\\&=t^2f(u/t)\geq0.\end{aligned}
> \]
>
> Pour $t=0$, la même inégalité résulte de la continuité du membre de gauche en $t$. Ainsi $M\succeq0$.

#### 2.7 · Exercice 7

Soit $A\in\mathbb R^{m\times n}$, $y\in\mathbb R^m$ et $f(x)=\frac12\|Ax-y\|^2$ (problème des moindres carrés).

**(1)** Montrer que $f$ est convexe, que $\nabla f(x)=A^T(Ax-y)$, et que $x^*$ minimise $f$ ssi $A^TAx^*=A^Ty$.

**(2)** Montrer que $\operatorname{Im}(A^TA)=\operatorname{Im}(A^T)$. En déduire que $f$ admet toujours au moins un minimiseur.

**(3)** Montrer que le minimiseur est unique ssi $A$ est injective.

**(4)** Soit $\lambda>0$ et $f_\lambda(x)=\frac12\|Ax-y\|^2+\frac\lambda2\|x\|^2$ (régularisation de Tikhonov). Montrer que $f_\lambda$ admet un unique minimiseur $x_\lambda=(A^TA+\lambda I)^{-1}A^Ty$, quelle que soit $A$.

> **Démonstration 7 · Correction de l’exercice 7**
>
> **(1)** D’après le calcul du gradient d’une norme au carré du TD1, $\nabla f(x)=A^T(Ax-y)$. En dérivant de nouveau, $\nabla^2 f(x)=A^TA$.
>
> Pour appliquer la caractérisation du minimum par le gradient, vérifions d’abord la convexité. Pour tout $v\in\mathbb R^n$, $v^TA^TAv=\|Av\|^2\geq0$. La Hessienne est donc semi-définie positive. Par convexité et différentiabilité de $f$ sur $\mathbb R^n$,
>
> \[
> \begin{aligned}x^*\in\operatorname{argmin} f&\iff\nabla f(x^*)=0&&\text{Critère du premier ordre}\\&\iff A^T(Ax^*-y)=0&&\text{Gradient}\\&\iff A^TAx^*=A^Ty.\end{aligned}
> \]
>
> **(2)** Pour assurer l’existence d’une solution de l’équation normale, il suffit de montrer $A^Ty\in\operatorname{Im}(A^TA)$. Comparons les noyaux. Soit $v\in\mathbb R^n$.
>
> \[
> \begin{aligned}A^TAv=0&\implies v^TA^TAv=0\\&\iff\|Av\|^2=0\\&\iff Av=0.\end{aligned}
> \]
>
> Réciproquement, $Av=0\implies A^TAv=0$. Donc $\ker(A^TA)=\ker A$. Par orthogonalité image-noyau et symétrie de $A^TA$,
>
> \[
> \operatorname{Im}(A^TA)=\ker(A^TA)^\perp=(\ker A)^\perp=\operatorname{Im}(A^T).
> \]
>
> Comme $A^Ty\in\operatorname{Im}(A^T)$, l’équation normale admet une solution, donc $f$ admet un minimiseur.
>
> **(3)** Soit $x^*$ un minimiseur, dont l’existence vient d’être établie. Les solutions des équations normales sont exactement
>
> \[
> \operatorname{argmin}f=x^*+\ker(A^TA)=x^*+\ker A.
> \]
>
> Cet ensemble est un singleton exactement lorsque $\ker A=\{0\}$, c’est-à-dire lorsque $A$ est injective.
>
> **(4)** On a
>
> \[
> \nabla f_\lambda(x)=(A^TA+\lambda I)x-A^Ty.
> \]
>
> Pour tout $v\ne0$,
>
> \[
> v^T(A^TA+\lambda I)v=\|Av\|^2+\lambda\|v\|^2>0.
> \]
>
> La matrice $A^TA+\lambda I$ est donc définie positive, même si $A$ n’est pas injective. L’exercice 6 donne l’unique minimum global
>
> \[
> x_\lambda=(A^TA+\lambda I)^{-1}A^Ty.
> \]

### 3 · Optimisation sur un convexe

> **Théorème 4 · Dérivée le long d’un segment**
>
> Soit $f:\mathbb R^n\to\mathbb R$ différentiable, $x,d\in\mathbb R^n$. Alors
>
> \[
> \lim_{t\to0}\frac{f(x+td)-f(x)}t=\langle\nabla f(x),d\rangle.
> \]
>
> Si $C$ est convexe et $x,y\in C$, la direction $d=y-x$ reste admissible pour les pas $t\in[0,1]$.

#### 3.8 · Exercice 8

Soit $C\subset\mathbb R^n$ un convexe fermé non vide et $f:\mathbb R^n\to\mathbb R$ différentiable. On dit que $x^*\in C$ est un point stationnaire du problème $\min_{x\in C}f(x)$ si

\[
\langle\nabla f(x^*),x-x^*\rangle\ge0,\qquad\forall x\in C.
\]

**(1)** Montrer que si $x^*$ est un minimum local de $f$ sur $C$, alors $x^*$ est stationnaire.

**(2)** Si de plus $f$ est convexe, montrer que $x^*$ est un minimiseur global de $f$ sur $C$ ssi $x^*$ est stationnaire.

**(3)** Que devient la condition de stationnarité quand $x^*\in\operatorname{int}(C)$ ? Quand $C=x_0+V$ est un sous-espace affine ($V$ sous-espace vectoriel) ?

> **Démonstration 8 · Correction de l’exercice 8**
>
> **(1)** Soit $x\in C$. Pour exploiter la minimalité locale de $x^*$ dans une direction admissible, considérons $d=x-x^*$. Par convexité de $C$, $x^*+td\in C$ pour tout $t\in[0,1]$. Pour $t>0$ assez petit, la minimalité locale donne
>
> \[
> \frac{f(x^*+td)-f(x^*)}{t}\geq0.
> \]
>
> En faisant tendre $t\downarrow0$, par différentiabilité, $\langle\nabla f(x^*),x-x^*\rangle\geq0$. Comme $x$ est arbitraire dans $C$, $x^*$ est stationnaire.
>
> **(2)** Un minimum global est un minimum local, donc stationnaire par la question 1. Réciproquement, pour un point stationnaire et tout $x\in C$,
>
> \[
> \begin{aligned}f(x)&\ge f(x^*)+\langle\nabla f(x^*),x-x^*\rangle &&\text{convexité de }f\\&\ge f(x^*) &&\text{stationnarité}.\end{aligned}
> \]
>
> Donc $x^*$ est un minimum global.
>
> **(3)** Si $x^*\in\operatorname{int}(C)$, pour chaque vecteur $v$, les points $x^*\pm tv$ appartiennent à $C$ pour $t>0$ assez petit. La stationnarité impose alors $\langle\nabla f(x^*),v\rangle\ge0$ et $\le0$. Ainsi
>
> \[
> x^*\text{ stationnaire}\iff\nabla f(x^*)=0\qquad\text{si }x^*\in\operatorname{int}(C).
> \]
>
> Si $C=x_0+V$, les différences $x-x^*$ parcourent $V$, avec les deux signes. Donc
>
> \[
> x^*\text{ stationnaire}\iff\forall v\in V,\ \langle\nabla f(x^*),v\rangle=0\iff\nabla f(x^*)\in V^\perp.
> \]

#### 3.9 · Exercice 9

On considère le problème

\[
\min_{x\in\mathbb R^n_+} f(x).\qquad\text{(P)}
\]

avec $f$ une fonction de classe $C^1$ sur $\mathbb R^n$. Montrer que $x^*\in\mathbb R^n_+$ est un point stationnaire (au sens de l’exercice 8) ssi

\[
\frac{\partial f}{\partial x_i}(x^*)\begin{cases}=0,&\text{si }x_i^*>0,\\\ge0,&\text{si }x_i^*=0.\end{cases}
\]

> **Démonstration 9 · Correction de l’exercice 9**
>
> Supposons $x^*$ stationnaire. Pour obtenir les conditions sur $\partial_i f(x^*)$, testons la stationnarité selon chaque direction de la base canonique. Fixons $i$. Si $x_i^*>0$, les points $x^*\pm te_i$ sont admissibles pour $0<t<x_i^*$ ; les deux inégalités donnent $\partial_i f(x^*)=0$. Si $x_i^*=0$, le point $x^*+te_i$ est admissible pour $t>0$, ce qui donne $\partial_i f(x^*)\geq0$.
>
> Réciproquement, supposons ces conditions vérifiées. Pour tout $x\in\mathbb R^n_+$,
>
> \[
> \begin{aligned}\langle\nabla f(x^*),x-x^*\rangle&=\sum_{i:x_i^*>0}0\cdot(x_i-x_i^*)+\sum_{i:x_i^*=0}\partial_i f(x^*)x_i\\&\ge0 &&\text{chaque terme est positif ou nul}.\end{aligned}
> \]
>
> Donc $x^*$ est stationnaire. La convexité de $f$ n’est pas nécessaire à cette équivalence ; elle serait nécessaire pour en déduire ici l’optimalité globale.

#### 3.10 · Exercice 10

On considère le problème

\[
\min_{x\in\mathbb R^n}\{f(x):\langle a,x\rangle=1\}.\qquad\text{(P)}
\]

où $f$ est une fonction de classe $C^1$ sur $\mathbb R^n$ et $a\in\mathbb R^n_{++}$. Montrer qu’un point $x^*\in\mathbb R^n$ vérifiant $\langle a,x^*\rangle=1$ est un point stationnaire de (P) ssi

\[
\frac1{a_1}\frac{\partial f}{\partial x_1}(x^*)=\frac1{a_2}\frac{\partial f}{\partial x_2}(x^*)=\cdots=\frac1{a_n}\frac{\partial f}{\partial x_n}(x^*).
\]

> **Démonstration 10 · Correction de l’exercice 10**
>
> Comme $x^*$ est admissible, l’ensemble des contraintes est $C=x^*+V$, où $V=\ker a^T=a^\perp$. D’après l’exercice 8 (3), la stationnarité équivaut à l’orthogonalité du gradient aux directions de $V$ :
>
> \[
> \begin{aligned}x^*\text{ stationnaire}&\iff\nabla f(x^*)\in V^\perp\\&\iff\nabla f(x^*)\in\operatorname{Vect}(a)\\&\iff\exists\lambda\in\mathbb R,\ \forall i,\ \partial_i f(x^*)=\lambda a_i.\end{aligned}
> \]
>
> Comme $a_i>0$ pour tout $i$, cette dernière condition équivaut à l’égalité des rapports $\partial_i f(x^*)/a_i$.

#### 3.11 · Exercice 11 ★

Soit $\Delta_n=\{x\in\mathbb R^n:x_i\ge0,\ \sum_{i=1}^n x_i=1\}$ le simplexe et $f:\mathbb R^n\to\mathbb R$ convexe et de classe $C^1$.

**(1)** Montrer que $x^*\in\Delta_n$ minimise $f$ sur $\Delta_n$ ssi il existe $\lambda\in\mathbb R$ tel que

\[
\frac{\partial f}{\partial x_i}(x^*)=\lambda\text{ si }x_i^*>0,\qquad \frac{\partial f}{\partial x_i}(x^*)\ge\lambda\text{ si }x_i^*=0.
\]

**(2)** Soit $z\in\mathbb R^n$ et $f(x)=\frac12\|x-z\|^2$. Montrer que la projection de $z$ sur $\Delta_n$ est $x_i^*=(z_i-\tau)_+:=\max(z_i-\tau,0)$, où $\tau\in\mathbb R$ est tel que $\sum_i(z_i-\tau)_+=1$. Calculer cette projection pour $z=(0.9,0.5,0.1)$.

> **Démonstration 11 · Correction de l’exercice 11**
>
> **(1)** Le simplexe est convexe, fermé et non vide. Par l’exercice 8 (2), il suffit de caractériser la stationnarité. Soit $x^*\in\Delta_n$ stationnaire. Il existe $j$ tel que $x_j^*>0$, car $\sum_i x_i^*=1$.
>
> Pour comparer les dérivées partielles sans modifier la somme des coordonnées, transférons une quantité $t$ de la coordonnée $j$ vers la coordonnée $i$. Pour tout $i$ et $0<t\leq x_j^*$, $x^*+t(e_i-e_j)\in\Delta_n$. La stationnarité donne
>
> \[
> \begin{aligned}0&\leq\langle\nabla f(x^*),t(e_i-e_j)\rangle\\&=t(\partial_i f(x^*)-\partial_j f(x^*)).\end{aligned}
> \]
>
> Donc $\partial_i f(x^*)\geq\partial_j f(x^*)$. Si $x_i^*>0$, l’échange inverse est admissible, d’où l’égalité. En posant $\lambda=\partial_j f(x^*)$, on obtient les deux conditions demandées.
>
> Réciproquement, supposons ces conditions. Pour $x\in\Delta_n$, comme $\sum_i x_i=\sum_i x_i^*=1$ et $(\partial_i f(x^*)-\lambda)x_i^*=0$,
>
> \[
> \begin{aligned}\langle\nabla f(x^*),x-x^*\rangle&=\sum_i(\partial_i f(x^*)-\lambda)(x_i-x_i^*)\\&=\sum_i(\partial_i f(x^*)-\lambda)x_i\ge0.\end{aligned}
> \]
>
> Donc $x^*$ est stationnaire, et par convexité c’est un minimiseur.
>
> **(2)** La fonction est continue et strictement convexe ; le simplexe est compact non vide. Le minimiseur existe et est unique. Comme $\partial_i f(x)=x_i-z_i$, traduisons (1) en conditions sur les coordonnées de $x^*$. En posant $\tau=-\lambda$,
>
> \[
> \begin{aligned}x_i^*>0&\implies x_i^*=z_i-\tau>0,\\x_i^*=0&\implies z_i\leq\tau.\end{aligned}
> \]
>
> Ces deux cas imposent $x_i^*=\max(z_i-\tau,0)=(z_i-\tau)_+$. Pour déterminer $\tau$, utilisons la contrainte $\sum_i x_i^*=1$ :
>
> \[
> \sum_i(z_i-\tau)_+=1.
> \]
>
> Réciproquement, tout $\tau$ vérifiant cette équation fournit un point du simplexe satisfaisant (1), donc le minimiseur. La somme est continue, tend vers $+\infty$ lorsque $\tau\to-\infty$, vaut $0$ pour $\tau\geq\max_i z_i$ et est strictement décroissante tant qu’elle est positive. La solution est donc unique.
>
> Pour $z=(0.9,0.5,0.1)$, notons $S(\tau)=\sum_i(z_i-\tau)_+$. On a $S(0.1)=1.2>1$ et $S(0.5)=0.4<1$. Donc $0.1<\tau<0.5$ : seules les deux premières coordonnées sont actives. Il reste à résoudre
>
> \[
> \begin{aligned}S(\tau)=1&\iff (0.9-\tau)+(0.5-\tau)=1\\&\iff\tau=0.2.\end{aligned}
> \]
>
> Ainsi $\boxed{x^*=(0.7,0.3,0)}$.

#### 3.12 · Exercice 12 ★

Soit $C\subset\mathbb R^n$ un convexe fermé non vide et $x\in\mathbb R^n$. On note $p_C(x)=\operatorname{argmin}_{y\in C}\frac12\|y-x\|^2$.

**(1)** Montrer que $p_C(x)$ existe et est unique.

**(2)** Montrer que $p=p_C(x)$ ssi $p\in C$ et $\langle x-p,y-p\rangle\le0$ pour tout $y\in C$.

**(3)** Montrer que $p_C$ est $1$-lipschitzienne : $\|p_C(x)-p_C(x^{\prime})\|\le\|x-x^{\prime}\|$.

**(4)** Calculer $p_C$ pour **(a)** $C=\mathbb R^n_+$ ; **(b)** $C=\overline B(0,r)$, $r>0$ ; **(c)** $C=\{y:\langle a,y\rangle=b\}$, $a\ne0$.

> **Démonstration 12 · Correction de l’exercice 12**
>
> **(1)** La fonction $y\mapsto\tfrac12\|y-x\|^2$ est continue, coercive et strictement convexe. Comme $C$ est fermé non vide, l’exercice 2 donne l’existence ; comme $C$ est convexe, l’exercice 3 donne l’unicité. La notation $p_C(x)$ désigne donc bien un seul point.
>
> **(2)** Pour $\varphi(y)=\tfrac12\|y-x\|^2$, on a $\nabla\varphi(p)=p-x$. Par l’exercice 8,
>
> \[
> \begin{aligned}p=p_C(x)&\iff p\in C\text{ et }\forall y\in C,\ \langle p-x,y-p\rangle\ge0\\&\iff p\in C\text{ et }\forall y\in C,\ \langle x-p,y-p\rangle\le0.\end{aligned}
> \]
>
> ![Exemple dans le disque unité fermé : p est la projection de x, et le vecteur x moins p forme un angle obtus avec toute direction y moins p vers le disque.](<figures/td4-projection.svg>)
>
> **(3)** Notons $p=p_C(x)$ et $q=p_C(x^{\prime})$. Pour faire apparaître $p-q$ et $x-x^{\prime}$ dans une même inégalité, utilisons (2) en $p$ avec $y=q$, puis en $q$ avec $y=p$ :
>
> \[
> \text{(i)}:\ \langle x-p,q-p\rangle\leq0\qquad\text{et}\qquad\text{(ii)}:\ \langle x^{\prime}-q,p-q\rangle\leq0.
> \]
>
> En additionnant (i) et (ii),
>
> \[
> \begin{aligned}&\langle x-p,q-p\rangle+\langle x^{\prime}-q,p-q\rangle\leq0\\\iff{}&\langle x-x^{\prime}-(p-q),p-q\rangle\geq0\\\iff{}&\|p-q\|^2\leq\langle x-x^{\prime},p-q\rangle.\end{aligned}
> \]
>
> Par Cauchy-Schwarz, $\|p-q\|^2\leq\|x-x^{\prime}\|\,\|p-q\|$. Si $p=q$, le résultat est immédiat. Sinon, on divise par $\|p-q\|>0$ : $\|p_C(x)-p_C(x^{\prime})\|\leq\|x-x^{\prime}\|$.
>
> **(4) (a) Orthant positif.** Comme $\|y-x\|^2=\sum_i(y_i-x_i)^2$ et que les contraintes $y_i\geq0$ sont indépendantes, il suffit de minimiser chaque terme sur $[0,+\infty)$. Si $x_i\geq0$, le carré s’annule en $y_i=x_i$. Si $x_i<0$, $y_i-x_i\geq-x_i>0$, donc le minimum est atteint en $y_i=0$. Ainsi
>
> \[
> \boxed{p_{\mathbb R^n_+}(x)=\bigl(\max(x_i,0)\bigr)_{i=1}^n.}
> \]
>
> **(b) Boule fermée.** Si $\|x\|\leq r$, $x$ est admissible et donne une distance nulle. Supposons $\|x\|>r$. Pour tout $y\in\overline B(0,r)$, l’inégalité triangulaire donne
>
> \[
> \|x-y\|\geq\|x\|-\|y\|\geq\|x\|-r.
> \]
>
> Pour atteindre cette borne, cherchons $y$ sur le rayon dirigé par $x$, avec $\|y\|=r$. En écrivant $y=t x$ avec $t\geq0$, on obtient $t\|x\|=r$, soit $t=r/\|x\|\in(0,1)$. Pour ce choix, $\|x-y\|=(1-t)\|x\|=\|x\|-r$. Ainsi
>
> \[
> \boxed{p_{\overline B(0,r)}(x)=\begin{cases}x,&\|x\|\leq r,\\\displaystyle r\frac{x}{\|x\|},&\|x\|>r.\end{cases}}
> \]
>
> **(c) Hyperplan.** Notons $p=p_C(x)$. D’après (2), $p\in C$ et $\langle x-p,y-p\rangle\leq0$ pour tout $y\in C$. Or $C=p+\ker a^T$ : les directions $v$ et $-v$ sont toutes deux admissibles pour $v\in\ker a^T$. On en déduit $\langle x-p,v\rangle=0$ pour tout $v\in\ker a^T$. Ainsi
>
> \[
> \text{(i)}:\ p\in C\qquad\text{et}\qquad\text{(ii)}:\ x-p\in(\ker a^T)^\perp=\operatorname{Vect}(a).
> \]
>
> D’après (ii), il existe $\lambda\in\mathbb R$ tel que $p=x-\lambda a$.
>
> Pour déterminer $\lambda$, utilisons (i) :
>
> \[
> \begin{aligned}p\in C&\iff\langle a,p\rangle=b&&\text{Déf. de }C\\&\iff\langle a,x-\lambda a\rangle=b&&\text{Substitution}\\&\iff\langle a,x\rangle-\lambda\|a\|^2=b&&\text{Linéarité}\\&\iff\lambda=\frac{\langle a,x\rangle-b}{\|a\|^2}&&a\ne0.\end{aligned}
> \]
>
> Ainsi,
>
> \[
> \boxed{p_C(x)=x-\frac{\langle a,x\rangle-b}{\|a\|^2}a.}
> \]

#### 3.13 · Exercice 13 ★

Soit $g:\mathbb R^n\to\mathbb R$ convexe et différentiable sur $\mathbb R^n$, et $h:\mathbb R^n\to\mathbb R\cup\{+\infty\}$ convexe, fini en au moins un point. On pose

\[
f(x):=(g+h)(x)=g(x)+h(x),\qquad x\in\mathbb R^n,
\]

et on considère le problème $\min_{x\in\mathbb R^n}f(x)$.

**(1)** Montrer que $\bar x$ minimise $f$ sur $\mathbb R^n$ si et seulement si $\bar x\in\operatorname{dom}(h)$ et

\[
\langle\nabla g(\bar x),x-\bar x\rangle+h(x)-h(\bar x)\ge0\quad\text{pour tout }x\in\mathbb R^n.\qquad\text{(E)}
\]

**(2)** Vérifier que (E) est équivalente à

\[
\langle\nabla g(x),x-\bar x\rangle+h(x)-h(\bar x)\ge0\quad\text{pour tout }x\in\mathbb R^n.\qquad\text{(F)}
\]

> **Démonstration 13 · Correction de l’exercice 13**
>
> **(1)** Supposons d’abord que $\bar x$ minimise $f$. Comme $f$ est finie en au moins un point, $h(\bar x)<+\infty$. Soit $x\in\operatorname{dom}h$. Pour faire intervenir $\nabla g(\bar x)$ sans différencier $h$, posons $x_t=\bar x+t(x-\bar x)$ pour $t\in(0,1)$. Par minimalité de $\bar x$ puis convexité de $h$,
>
> \[
> \begin{aligned}0&\le g(x_t)-g(\bar x)+h(x_t)-h(\bar x)\\&\le g(x_t)-g(\bar x)+t\bigl(h(x)-h(\bar x)\bigr).\end{aligned}
> \]
>
> En divisant par $t>0$ et en faisant tendre $t\downarrow0$, la différentiabilité de $g$ donne (E). Pour $x\notin\operatorname{dom}h$, le membre de gauche de (E) vaut $+\infty$, donc (E) est aussi satisfaite.
>
> Réciproquement, si $\bar x\in\operatorname{dom}h$ vérifie (E), alors, pour tout $x\in\operatorname{dom}h$,
>
> \[
> \begin{aligned}f(x)-f(\bar x)&\ge\langle\nabla g(\bar x),x-\bar x\rangle+h(x)-h(\bar x) &&\text{convexité de }g\\&\ge0 &&\text{par (E)}.\end{aligned}
> \]
>
> Pour les autres $x$, $f(x)=+\infty\ge f(\bar x)$. Donc $\bar x$ est un minimiseur.
>
> **(2)** On travaille toujours avec $\bar x\in\operatorname{dom}h$, afin que les différences soient définies. L’inégalité du gradient, écrite dans les deux sens et additionnée, donne
>
> \[
> \langle\nabla g(x)-\nabla g(\bar x),x-\bar x\rangle\ge0.
> \]
>
> Ainsi (E) implique (F). Réciproquement, supposons (F). Pour retrouver un écart de valeurs de $g$, utilisons le gradient le long d’un segment. Soit $x\in\operatorname{dom}h$, $d=x-\bar x$ et $\varphi(t)=g(\bar x+td)$. Pour $t\in(0,1)$, (F) appliquée en $x_t=\bar x+td$ puis la convexité de $h$ donnent
>
> \[
> \begin{aligned}0&\le t\varphi^{\prime}(t)+h(x_t)-h(\bar x)\\&\le t\bigl[\varphi^{\prime}(t)+h(x)-h(\bar x)\bigr].\end{aligned}
> \]
>
> Donc $\varphi^{\prime}(t)\ge h(\bar x)-h(x)$ pour tout $t\in(0,1)$. Le théorème des accroissements finis, appliqué à $\varphi$ sur $[0,1]$, fournit un $\theta\in(0,1)$ tel que
>
> \[
> g(x)-g(\bar x)=\varphi(1)-\varphi(0)=\varphi^{\prime}(\theta)\ge h(\bar x)-h(x).
> \]
>
> Par conséquent $f(x)\ge f(\bar x)$, aussi lorsque $h(x)=+\infty$. Ainsi $\bar x$ minimise $f$, et la question 1 donne (E). Cette preuve utilise seulement la différentiabilité de $g$, sans lui ajouter une hypothèse $C^1$.
