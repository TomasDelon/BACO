# BACO · Cours

## 1 · Rappels et préliminaires

On travaille dans $\mathbb R^n$, avec $n\geq1$. Les vecteurs sont des colonnes; $e_1,\ldots,e_n$ est la base canonique et $I_n$ la matrice identité. Les suites de vecteurs sont notées $(x^k)_{k\in\mathbb N}$.

### 1.1 · Normes, produit scalaire et distances

> **Définition 1 · Norme**
>
> Soit $N:\mathbb R^n\to\mathbb R_+$. C’est une norme lorsque, pour tous $x,y\in\mathbb R^n$ et $\lambda\in\mathbb R$,
>
> \[
> \begin{aligned}N(x)=0&\iff x=0,\\N(\lambda x)&=|\lambda|N(x),\\N(x+y)&\leq N(x)+N(y).\end{aligned}
> \]

**Exemple** \[
\|x\|_p=\left(\sum_{i=1}^n|x_i|^p\right)^{1/p}\quad(1\leq p<\infty),\qquad\|x\|_\infty=\max_i|x_i|.
\]

On note simplement $\|x\|=\|x\|_2$ pour la norme euclidienne.

> **Théorème 1 · Équivalence des normes**
>
> Soient $N,N^{\prime}$ deux normes sur $\mathbb R^n$.
>
> \[
> \exists\alpha,\beta>0,\quad\forall x\in\mathbb R^n,\quad\alpha N(x)\leq N^{\prime}(x)\leq\beta N(x).
> \]
>
> \[
> \|x\|_\infty\leq\|x\|_2\leq\|x\|_1\leq\sqrt n\|x\|_2\leq n\|x\|_\infty.
> \]
>
> Les notions de convergence, continuité et différentiabilité ne dépendent donc pas de la norme choisie en dimension finie.

> **Définition 2 · Produit scalaire euclidien**
>
> Soient $x,y\in\mathbb R^n$.
>
> \[
> \langle x,y\rangle=x^Ty=\sum_{i=1}^n x_i y_i,\qquad x\perp y\iff\langle x,y\rangle=0.
> \]
>
> \[
> \|x\|^2=\langle x,x\rangle,\qquad\|x+y\|^2=\|x\|^2+2\langle x,y\rangle+\|y\|^2.
> \]

> **Théorème 2 · Cauchy–Schwarz**
>
> Pour tous $x,y\in\mathbb R^n$,
>
> \[
> |\langle x,y\rangle|\leq\|x\|\|y\|,\qquad\text{égalité}\iff x,y\text{ colinéaires}.
> \]

> **Démonstration 1 · **
>
> Si $y=0$, le résultat est immédiat. Sinon $0\leq\|x+ty\|^2=\|x\|^2+2t\langle x,y\rangle+t^2\|y\|^2$ pour tout $t\in\mathbb R$. Le discriminant est donc négatif ou nul. Il est nul exactement lorsque $x+ty=0$ pour un certain $t$.

> **Définition 3 · Distance induite par une norme**
>
> Soit $N$ une norme sur $\mathbb R^n$.
>
> \[
> d_N(x,y)=N(x-y).
> \]
>
> \[
> \begin{aligned}d_N(x,y)=0&\iff x=y,\\d_N(x,y)&=d_N(y,x),\\d_N(x,y)&\leq d_N(x,z)+d_N(z,y).\end{aligned}
> \]

> **Définition 4 · Boules**
>
> Soient une norme $N$, $a\in\mathbb R^n$ et $r\geq0$.
>
> \[
> \begin{aligned}B_N(a,r)&=\{x:N(x-a)\leq r\},\\B_N^\circ(a,r)&=\{x:N(x-a)<r\}.\end{aligned}
> \]
>
> Dans ce cours, $B(a,r)$ désigne la boule euclidienne fermée.

![Trois boules unités exactes dans R² : norme 1, norme euclidienne et norme infinie.](<figures/cours-norms.svg>)

> **Définition 5 · Ensemble borné**
>
> Soit $S\subset\mathbb R^n$.
>
> \[
> S\text{ borné}\iff\exists R>0,\quad S\subset B_N(0,R).
> \]

> **Définition 6 · Somme de Minkowski**
>
> Soient $A,B\subset\mathbb R^n$ et $\lambda\in\mathbb R$.
>
> \[
> \lambda A=\{\lambda a:a\in A\},\qquad A+B=\{a+b:a\in A,\ b\in B\}.
> \]
>
> Pour un singleton, on écrit $a+B$. En particulier $B(a,r)=a+rB(0,1)$.

### 1.2 · Topologie

> **Définition 7 · Ouvert et fermé**
>
> Soient $U,F\subset\mathbb R^n$.
>
> \[
> \begin{aligned}U\text{ ouvert}&\iff\forall x\in U,\ \exists r>0,\ B(x,r)\subset U,\\F\text{ fermé}&\iff\mathbb R^n\setminus F\text{ ouvert}.\end{aligned}
> \]

> **Théorème 3 · Opérations topologiques**
>
> $\varnothing$ et $\mathbb R^n$ sont ouverts et fermés. Toute union d’ouverts est ouverte; une intersection finie d’ouverts est ouverte. Toute intersection de fermés est fermée; une union finie de fermés est fermée.

**Attention** \[
\bigcap_{k\geq1}(-1/k,1/k)=\{0\}.
\]

Une intersection infinie d’ouverts peut ne pas être ouverte.

> **Théorème 4 · Fermeture et limites de suites**
>
> Soit $F\subset\mathbb R^n$.
>
> \[
> F\text{ fermé}\iff\left[\forall(x^k)\subset F,\quad x^k\to x\Longrightarrow x\in F\right].
> \]

> **Définition 8 · Intérieur, adhérence et bord**
>
> Soit $S\subset\mathbb R^n$.
>
> \[
> \begin{aligned}\operatorname{int}S&=\{x:\exists r>0,\ B(x,r)\subset S\},\\\overline S&=\{x:\exists(x^k)\subset S,\ x^k\to x\},\\\partial S&=\overline S\setminus\operatorname{int}S.\end{aligned}
> \]
>
> L’intérieur est le plus grand ouvert contenu dans $S$; l’adhérence est le plus petit fermé qui contient $S$.

> **Définition 9 · Compact de dimension finie**
>
> Soit $K\subset\mathbb R^n$.
>
> \[
> K\text{ compact}\iff K\text{ fermé et borné}.
> \]

> **Théorème 5 · Bolzano–Weierstrass**
>
> Soit $K\subset\mathbb R^n$ compact. Toute suite de $K$ possède une sous-suite convergeant vers un point de $K$.

> **Théorème 6 · Weierstrass**
>
> Soient $K\subset\mathbb R^n$ compact non vide et $f:K\to\mathbb R$ continue.
>
> \[
> \exists x_{\min},x_{\max}\in K,\quad\forall x\in K,\quad f(x_{\min})\leq f(x)\leq f(x_{\max}).
> \]

**Attention** Sur $(0,1]$, la fonction $x\mapsto x$ n’atteint pas son infimum. Sur $\mathbb R$, $x\mapsto e^x$ ne l’atteint pas non plus. Fermeture et contrôle à l’infini jouent des rôles différents.

### 1.3 · Calcul différentiel

> **Définition 10 · Dérivée en dimension un**
>
> Soient $f$ définie au voisinage de $a\in\mathbb R$ et $\ell\in\mathbb R$.
>
> \[
> f^{\prime}(a)=\ell\iff\lim_{h\to0}\frac{f(a+h)-f(a)}h=\ell\iff f(a+h)=f(a)+\ell h+o(|h|).
> \]

> **Définition 11 · Différentielle**
>
> Soient $U\subset\mathbb R^n$ ouvert, $f:U\to\mathbb R^p$ et $a\in U$.
>
> \[
> f\text{ différentiable en }a\iff\exists L\in\mathcal L(\mathbb R^n,\mathbb R^p),\quad f(a+h)=f(a)+Lh+o(\|h\|).
> \]
>
> Cette application linéaire est unique et se note $Df(a)$. La différentiabilité implique la continuité.

> **Définition 12 · Dérivée partielle**
>
> Soient $U\subset\mathbb R^n$ ouvert, $f:U\to\mathbb R^p$, $a\in U$ et $i\in\{1,\ldots,n\}$. Lorsque la limite existe,
>
> \[
> \frac{\partial f}{\partial x_i}(a)=\lim_{t\to0}\frac{f(a+te_i)-f(a)}t.
> \]

> **Définition 13 · Dérivée directionnelle**
>
> Soient $f:U\to\mathbb R$, $U$ ouvert, $a\in U$ et $d\in\mathbb R^n$. Lorsque la limite finie existe,
>
> \[
> f^{\prime}(a;d)=\lim_{t\downarrow0}\frac{f(a+td)-f(a)}t.
> \]

**Attention** La dérivée partielle est bilatérale; la dérivée directionnelle est prise pour $t\downarrow0$. Pour $f(x)=|x|$, on a $f^{\prime}(0;1)=f^{\prime}(0;-1)=1$, mais $f$ n’est pas dérivable en $0$. L’existence de toutes les dérivées partielles ne garantit pas la continuité.

> **Définition 14 · Jacobienne et gradient**
>
> Soit $f:U\subset\mathbb R^n\to\mathbb R^p$ admettant toutes ses dérivées partielles en $a$.
>
> \[
> J_f(a)=\left(\frac{\partial f_i}{\partial x_j}(a)\right)_{1\leq i\leq p,\,1\leq j\leq n}\in\mathbb R^{p\times n}.
> \]
>
> Pour une fonction scalaire, le gradient est une colonne :
>
> \[
> \nabla f(a)=J_f(a)^T\in\mathbb R^n.
> \]

> **Théorème 7 · Expression de la différentielle**
>
> Si $f:U\to\mathbb R^p$ est différentiable en $a$, alors
>
> \[
> Df(a)h=J_f(a)h\quad\forall h\in\mathbb R^n.
> \]
>
> Dans le cas scalaire,
>
> \[
> Df(a)h=\langle\nabla f(a),h\rangle,\qquad f^{\prime}(a;d)=\langle\nabla f(a),d\rangle.
> \]

**Exemple** Si $\nabla f(a)\ne0$, la plus forte décroissance parmi les directions unitaires est obtenue en $d=-\nabla f(a)/\|\nabla f(a)\|$, avec $f^{\prime}(a;d)=-\|\nabla f(a)\|$. Cela résulte de Cauchy–Schwarz.

> **Définition 15 · Classe C1**
>
> Soient $U\subset\mathbb R^n$ ouvert et $f:U\to\mathbb R^p$. On écrit $f\in C^1(U;\mathbb R^p)$ lorsque toutes ses dérivées partielles existent et sont continues sur $U$.

> **Théorème 8 · Une fonction C1 est différentiable**
>
> Soient $U\subset\mathbb R^n$ ouvert et $f:U\to\mathbb R^p$.
>
> \[
> f\in C^1(U)\Longrightarrow f\text{ différentiable sur }U\Longrightarrow f\text{ continue sur }U.
> \]
>
> Les réciproques sont fausses en général.

> **Théorème 9 · Règle de la chaîne**
>
> Soient $U\subset\mathbb R^n$, $V\subset\mathbb R^m$ ouverts, $f:U\to V$ et $g:V\to\mathbb R^p$ de classe $C^1$. Alors $g\circ f\in C^1$ et
>
> \[
> J_{g\circ f}(x)=J_g(f(x))J_f(x).
> \]

> **Théorème 10 · Restriction à une droite**
>
> Soient $f\in C^1(U;\mathbb R)$, $x\in U$, $d\in\mathbb R^n$ et $\varphi(t)=f(x+td)$ sur $I=\{t:x+td\in U\}$.
>
> \[
> \varphi^{\prime}(t)=\langle\nabla f(x+td),d\rangle.
> \]
>
> Si $f\in C^2(U)$,
>
> \[
> \varphi^{\prime\prime}(t)=\langle\nabla^2 f(x+td)d,d\rangle.
> \]

> **Définition 16 · Dérivées secondes et classe C2**
>
> Soient $U\subset\mathbb R^n$ ouvert et $f\in C^1(U;\mathbb R)$.
>
> \[
> \partial_{ij}f=\frac{\partial}{\partial x_i}\left(\frac{\partial f}{\partial x_j}\right).
> \]
>
> La fonction $f$ est de classe $C^2$ lorsque toutes ces dérivées existent et sont continues sur $U$.

> **Définition 17 · Hessienne**
>
> Soit $f\in C^2(U;\mathbb R)$.
>
> \[
> H_f(x)=\nabla^2f(x)=\bigl(\partial_{ij}f(x)\bigr)_{i,j}=J_{\nabla f}(x).
> \]

> **Théorème 11 · Schwarz**
>
> Soit $f\in C^2(U;\mathbb R)$, avec $U$ ouvert.
>
> \[
> \partial_{ij}f(x)=\partial_{ji}f(x)\quad\forall x\in U,\quad\forall i,j.
> \]

> **Théorème 12 · Symétrie de la hessienne**
>
> Pour $f\in C^2(U;\mathbb R)$,
>
> \[
> \nabla^2f(x)=\nabla^2f(x)^T\quad\forall x\in U.
> \]

> **Théorème 13 · Taylor à l’ordre un**
>
> Soient $f\in C^1(U;\mathbb R)$ et $x,y\in U$ avec $[x,y]\subset U$.
>
> \[
> f(y)-f(x)=\int_0^1\langle\nabla f(x+t(y-x)),y-x\rangle\,dt.
> \]
>
> \[
> \exists\xi\in[x,y],\quad f(y)-f(x)=\langle\nabla f(\xi),y-x\rangle.
> \]
>
> \[
> f(x+h)=f(x)+\langle\nabla f(x),h\rangle+o(\|h\|).
> \]

> **Théorème 14 · Taylor à l’ordre deux**
>
> Soient $f\in C^2(U;\mathbb R)$, $x,y\in U$ et $h=y-x$, avec $[x,y]\subset U$.
>
> \[
> \begin{aligned}f(x+h)&=f(x)+\langle\nabla f(x),h\rangle\\&\quad+\int_0^1(1-t)\langle\nabla^2f(x+th)h,h\rangle\,dt.\end{aligned}
> \]
>
> \[
> \exists\xi\in[x,y],\quad f(y)=f(x)+\langle\nabla f(x),h\rangle+\tfrac12\langle\nabla^2f(\xi)h,h\rangle.
> \]
>
> \[
> f(x+h)=f(x)+\langle\nabla f(x),h\rangle+\tfrac12\langle\nabla^2f(x)h,h\rangle+o(\|h\|^2).
> \]

**Exemple** Soient $A\in\mathbb R^{n\times n}$, $b,u\in\mathbb R^n$, $c\in\mathbb R$, $M\in\mathbb R^{m\times n}$ et $y\in\mathbb R^m$.

\[
\begin{aligned}f(x)=u^Tx&\quad\Longrightarrow\quad\nabla f(x)=u,\\f(x)=\tfrac12x^TAx+b^Tx+c&\quad\Longrightarrow\quad\nabla f(x)=\tfrac12(A+A^T)x+b,\\f(x)=\tfrac12\|Mx-y\|^2&\quad\Longrightarrow\quad\nabla f(x)=M^T(Mx-y),\\f(x)=\|x\|,\quad x\ne0&\quad\Longrightarrow\quad\nabla f(x)=x/\|x\|.\end{aligned}
\]

La norme euclidienne n’est pas différentiable à l’origine.

### 1.4 · Structure affine

> **Définition 18 · Ensemble affine**
>
> Un ensemble affine non vide est une partie $A\subset\mathbb R^n$ de la forme
>
> \[
> A=a+V=\{a+v:v\in V\},
> \]
>
> où $a\in\mathbb R^n$ et $V$ est un sous-espace vectoriel. Le polycopié emploie aussi le mot « plan ». Par convention, $\varnothing$ est affine.

> **Théorème 15 · Direction d’un ensemble affine**
>
> Soit $A$ affine non vide. Sa direction est l’unique sous-espace
>
> \[
> V=A-A=\{x-y:x,y\in A\},\qquad A=a+V\iff a\in A.
> \]
>
> \[
> A\text{ sous-espace vectoriel}\iff0\in A.
> \]

> **Définition 19 · Dimension affine**
>
> Pour un ensemble affine non vide $A$,
>
> \[
> \operatorname{lin}(A)=A-A,\qquad\dim A=\dim\operatorname{lin}(A).
> \]
>
> Par convention $\dim\varnothing=-1$. Points, droites et hyperplans ont respectivement les dimensions $0$, $1$ et $n-1$.

**Exemple** Si $S=\{x:Mx=b\}\ne\varnothing$ et $x_0\in S$, alors

\[
S=x_0+\ker M,\qquad\dim S=n-\operatorname{rang}M.
\]

> **Définition 20 · Droite passant par deux points**
>
> Soient $x\ne y$ dans $\mathbb R^n$.
>
> \[
> D(x,y)=\{(1-t)x+ty:t\in\mathbb R\}=x+\operatorname{Vect}(y-x).
> \]

> **Définition 21 · Segments**
>
> Soient $x,y\in\mathbb R^n$.
>
> \[
> \begin{aligned}{}[x,y]&=\{(1-t)x+ty:0\leq t\leq1\},\\{}[x,y)&=\{(1-t)x+ty:0\leq t<1\},\\(x,y]&=\{(1-t)x+ty:0<t\leq1\},\\(x,y)&=\{(1-t)x+ty:0<t<1\}.\end{aligned}
> \]

![Droite affine D(x,y) et segment fermé [x,y\], avec un point (1-t)x+ty pour t=0,4.](<figures/cours-affine.svg>)

> **Définition 22 · Combinaison affine**
>
> Soient $x_1,\ldots,x_m\in\mathbb R^n$. Une combinaison affine est
>
> \[
> \sum_{i=1}^m\lambda_i x_i,\qquad\lambda_i\in\mathbb R,\quad\sum_{i=1}^m\lambda_i=1.
> \]

> **Théorème 16 · Stabilité par droites**
>
> Soit $A\subset\mathbb R^n$ non vide.
>
> \[
> A\text{ affine}\iff\forall x,y\in A,\ \forall t\in\mathbb R,\quad(1-t)x+ty\in A.
> \]

> **Théorème 17 · Stabilité par combinaisons affines**
>
> Une partie non vide de $\mathbb R^n$ est affine exactement lorsqu’elle contient toutes les combinaisons affines finies de ses points.

> **Définition 23 · Enveloppe affine**
>
> Soit $S\subset\mathbb R^n$.
>
> \[
> \operatorname{aff}(S)=\bigcap_{A\supset S,\ A\text{ affine}}A.
> \]
>
> C’est le plus petit ensemble affine contenant $S$.

> **Théorème 18 · Calcul de l’enveloppe affine**
>
> Pour $S\ne\varnothing$, $\operatorname{aff}(S)$ est l’ensemble de toutes les combinaisons affines finies de points de $S$. En particulier,
>
> \[
> \operatorname{aff}\{x_1,\ldots,x_m\}=x_1+\operatorname{Vect}(x_2-x_1,\ldots,x_m-x_1).
> \]

> **Définition 24 · Indépendance affine**
>
> Les points $x_1,\ldots,x_m\in\mathbb R^n$ sont affinement indépendants lorsque, pour tous $\lambda_1,\ldots,\lambda_m\in\mathbb R$,
>
> \[
> \left[\sum_i\lambda_i x_i=0\quad\text{et}\quad\sum_i\lambda_i=0\right]\Longrightarrow\lambda_1=\cdots=\lambda_m=0.
> \]
>
> Un point seul est affinement indépendant.

> **Théorème 19 · Critères d’indépendance affine**
>
> Soient $x_1,\ldots,x_m\in\mathbb R^n$. Les conditions suivantes sont équivalentes :
>
> \[
> \begin{aligned}&x_1,\ldots,x_m\text{ affinement indépendants},\\&x_2-x_1,\ldots,x_m-x_1\text{ linéairement indépendants},\\&\binom{x_1}{1},\ldots,\binom{x_m}{1}\text{ linéairement indépendants},\\&\dim\operatorname{aff}\{x_1,\ldots,x_m\}=m-1.\end{aligned}
> \]
>
> Une famille affinement indépendante de $\mathbb R^n$ contient donc au plus $n+1$ points.

### 1.5 · Valeurs propres et matrices symétriques

On note $S^n=\{A\in\mathbb R^{n\times n}:A^T=A\}$ et $O(n)=\{U:U^TU=I_n\}$. Pour $A\in S^n$, on conserve l’ordre du cours : $\lambda_1(A)\geq\cdots\geq\lambda_n(A)$, avec $\lambda_{\max}=\lambda_1$ et $\lambda_{\min}=\lambda_n$.

> **Définition 25 · Valeur propre**
>
> Soit $A\in\mathbb R^{n\times n}$.
>
> \[
> \lambda\in\sigma(A)\iff\exists v\in\mathbb C^n\setminus\{0\},\quad Av=\lambda v.
> \]
>
> Le vecteur $v$ est un vecteur propre et $\sigma(A)$ le spectre. Pour $A\in S^n$, les valeurs propres sont réelles.

> **Théorème 20 · Décomposition spectrale**
>
> Soit $A\in S^n$.
>
> \[
> \exists U\in O(n),\quad A=U\operatorname{diag}(\lambda_1,\ldots,\lambda_n)U^T.
> \]
>
> Les colonnes $u_i$ de $U$ forment une base orthonormée de vecteurs propres; $A=\sum_i\lambda_i u_i u_i^T$.

> **Théorème 21 · Trace et déterminant**
>
> Soit $A\in S^n$.
>
> \[
> \operatorname{tr}A=\sum_i\lambda_i(A),\qquad\det A=\prod_i\lambda_i(A).
> \]

> **Théorème 22 · Quotient de Rayleigh**
>
> Soit $A\in S^n$.
>
> \[
> \lambda_{\min}(A)\|x\|^2\leq x^TAx\leq\lambda_{\max}(A)\|x\|^2\quad\forall x\in\mathbb R^n.
> \]
>
> \[
> \lambda_{\min}(A)=\min_{\|x\|=1}x^TAx,\qquad\lambda_{\max}(A)=\max_{\|x\|=1}x^TAx.
> \]

> **Démonstration 2 · **
>
> Écrivons $A=UDU^T$ et $y=U^Tx$. Alors $\|y\|=\|x\|$ et $x^TAx=\sum_i\lambda_i y_i^2$. Encadrer chaque $\lambda_i$ donne les inégalités. Les bornes sont atteintes sur des vecteurs propres unitaires.

**Exemple** Pour $M\in\mathbb R^{m\times n}$,

\[
\|M\|_2=\max_{\|x\|=1}\|Mx\|=\sqrt{\lambda_{\max}(M^TM)},\qquad\|Mx\|\leq\|M\|_2\|x\|.
\]

Pour $A\in S^n$, $\|A\|_2=\max_i|\lambda_i(A)|$.

### 1.6 · Signe des matrices symétriques

> **Définition 26 · Matrices définies et semi-définies**
>
> Soit $A\in S^n$.
>
> \[
> \begin{aligned}A\succeq0&\iff\forall x,\ x^TAx\geq0,\\A\succ0&\iff\forall x\ne0,\ x^TAx>0,\\A\preceq0&\iff\forall x,\ x^TAx\leq0,\\A\prec0&\iff\forall x\ne0,\ x^TAx<0,\\A\text{ indéfinie}&\iff\exists x,y,\ x^TAx<0<y^TAy.\end{aligned}
> \]
>
> On note $S^n_+$, $S^n_{++}$, $S^n_-$, $S^n_{--}$ ces quatre premières classes. Pour $A,B\in S^n$, $A\succeq B$ signifie $A-B\succeq0$.

> **Théorème 23 · Signe de la diagonale**
>
> Soit $A=(a_{ij})\in S^n$.
>
> \[
> \begin{aligned}A\succeq0&\Longrightarrow a_{ii}\geq0,\\A\succ0&\Longrightarrow a_{ii}>0.\end{aligned}
> \]
>
> Les signes sont renversés dans les cas négatifs. Il suffit de calculer $e_i^TAe_i=a_{ii}$.

> **Théorème 24 · Deux signes diagonaux opposés**
>
> Soit $A\in S^n$.
>
> \[
> \exists i,j,\ a_{ii}<0<a_{jj}\Longrightarrow A\text{ indéfinie}.
> \]

> **Théorème 25 · Critère spectral**
>
> Soit $A\in S^n$.
>
> \[
> \begin{aligned}A\text{ définie positive}&\iff\lambda_{\min}(A)>0,\\A\text{ semi-définie positive}&\iff\lambda_{\min}(A)\geq0,\\A\text{ définie négative}&\iff\lambda_{\max}(A)<0,\\A\text{ semi-définie négative}&\iff\lambda_{\max}(A)\leq0,\\A\text{ indéfinie}&\iff\lambda_{\min}(A)<0<\lambda_{\max}(A).\end{aligned}
> \]

> **Théorème 26 · Conséquences de la positivité**
>
> Soit $A\in S^n$.
>
> \[
> A\succ0\Longrightarrow A\text{ inversible et }A^{-1}\succ0.
> \]
>
> \[
> A\succ0\Longrightarrow\forall x\in\mathbb R^n,\quad x^TAx\geq\lambda_{\min}(A)\|x\|^2.
> \]
>
> \[
> A\succeq0\Longrightarrow\det A\geq0,\quad\operatorname{tr}A\geq0.
> \]

> **Théorème 27 · Critère de Sylvester**
>
> Soient $A=(a_{ij})\in S^n$ et $\Delta_k=\det(a_{ij})_{1\leq i,j\leq k}$.
>
> \[
> A\succ0\iff\Delta_k>0\quad\forall k\in\{1,\ldots,n\}.
> \]

**Attention** Pour $A\succeq0$, il faut que tous les mineurs principaux soient positifs ou nuls, pas seulement les dominants. La matrice $\operatorname{diag}(0,-1)$ a ses deux mineurs dominants nuls, mais elle n’est pas semi-définie positive. Une diagonale positive ne suffit pas non plus.

**Exemple** Pour $A=\begin{pmatrix}a&b\\b&c\end{pmatrix}$,

\[
\begin{aligned}A\succ0&\iff a>0,\ ac-b^2>0,\\A\prec0&\iff a<0,\ ac-b^2>0,\\A\text{ indéfinie}&\iff ac-b^2<0.\end{aligned}
\]

### 1.7 · Limites inférieure et supérieure

> **Définition 27 · Lim inf et lim sup**
>
> Soit $(u_k)$ une suite réelle. Dans $\overline{\mathbb R}=[-\infty,+\infty]$,
>
> \[
> \liminf_{k\to\infty}u_k=\sup_m\inf_{k\geq m}u_k,\qquad\limsup_{k\to\infty}u_k=\inf_m\sup_{k\geq m}u_k.
> \]

> **Théorème 28 · Valeurs d’adhérence et convergence**
>
> La limite inférieure est la plus petite valeur d’adhérence dans $\overline{\mathbb R}$; la limite supérieure est la plus grande.
>
> \[
> \liminf u_k\leq\limsup u_k,\qquad u_k\to\ell\iff\liminf u_k=\limsup u_k=\ell.
> \]

> **Théorème 29 · Calcul avec les limites inférieure et supérieure**
>
> Soient $(u_k),(v_k)$ réelles. Lorsque les sommes ne présentent pas de forme $+\infty-\infty$,
>
> \[
> \begin{aligned}\liminf(-u_k)&=-\limsup u_k,\\\liminf u_k+\liminf v_k&\leq\liminf(u_k+v_k),\\\limsup(u_k+v_k)&\leq\limsup u_k+\limsup v_k.\end{aligned}
> \]
>
> Une inégalité $u_k\leq v_k$ à partir d’un certain rang se transmet aux deux limites. Les deux inégalités de somme deviennent des égalités si l’une des suites converge vers un réel.
>
> \[
> \liminf u_k\geq\ell\iff\forall\varepsilon>0,\ \exists K,\ \forall k\geq K,\ u_k\geq\ell-\varepsilon\quad(\ell\in\mathbb R).
> \]

**Exemple** \[
u_k=(-1)^k+1/k\quad\Longrightarrow\quad\liminf u_k=-1,\quad\limsup u_k=1.
\]

## 2 · Ensembles convexes

### 2.1 · Convexité et affinité

> **Définition 28 · Ensemble convexe**
>
> Soit $C\subset\mathbb R^n$.
>
> \[
> C\text{ convexe}\iff\forall x,y\in C,\ \forall t\in[0,1],\quad(1-t)x+ty\in C.
> \]
>
> Autrement dit, $[x,y]\subset C$ pour tous $x,y\in C$. L’ensemble vide est convexe.

![Un disque convexe et un anneau non convexe : le milieu d’une corde de l’anneau sort de l’ensemble.](<figures/cours-convexity.svg>)

**Exemple** Les intervalles de $\mathbb R$, les boules de toute norme, les hyperplans et demi-espaces, les sous-espaces affines, $S^n_+$ et $S^n_{++}$ sont convexes. La sphère unité n’est pas convexe : $e_1$ et $-e_1$ y sont, mais leur milieu $0$ n’y est pas.

> **Définition 29 · Ensemble affine et convexité**
>
> Soit $A\subset\mathbb R^n$.
>
> \[
> A\text{ affine}\iff\forall x,y\in A,\ \forall t\in\mathbb R,\quad(1-t)x+ty\in A.
> \]
>
> Un ensemble affine est convexe. La réciproque est fausse : un segment non réduit à un point est convexe mais non affine.

### 2.2 · Opérations préservant la convexité

> **Théorème 30 · Intersection, somme, produit et applications affines**
>
> Soient $(C_i)$ des ensembles convexes. Une intersection quelconque $\bigcap_iC_i$ est convexe. Pour une famille finie et des scalaires réels $\alpha_i$,
>
> \[
> \sum_{i=1}^m\alpha_i C_i\quad\text{et}\quad\prod_{i=1}^m C_i\quad\text{sont convexes}.
> \]
>
> Si $\Phi(x)=Ax+b$ est affine, alors l’image $\Phi(C)$ d’un convexe $C$ et l’image réciproque $\Phi^{-1}(D)$ d’un convexe $D$ sont convexes.

> **Démonstration 3 · **
>
> Pour l’intersection, deux points appartiennent à chaque $C_i$, donc leur segment aussi. Pour la somme, soient $x=\sum_i\alpha_i x_i$, $y=\sum_i\alpha_i y_i$ avec $x_i,y_i\in C_i$; alors
>
> \[
> (1-t)x+ty=\sum_i\alpha_i\bigl((1-t)x_i+ty_i\bigr)\in\sum_i\alpha_i C_i.
> \]
>
> Pour une application affine, utiliser $\Phi((1-t)x+ty)=(1-t)\Phi(x)+t\Phi(y)$. Le produit se traite coordonnée par coordonnée.

**Attention** Une réunion de convexes peut ne pas être convexe, comme $[0,1]\cup[2,3]$. En revanche, la réunion d’une suite croissante de convexes est convexe.

**Exemple** Un polyèdre $P=\{x\in\mathbb R^n:Ax\leq b\}$ est une intersection finie de demi-espaces, donc un convexe fermé. Un polyèdre borné est un polytope; les polytopes sont exactement les enveloppes convexes d’ensembles finis, résultat admis dans le cours.

**Exemple** Soient $c\in\mathbb R^n$ et $P\succ0$. L’ellipsoïde

\[
E=\{x:(x-c)^TP^{-1}(x-c)\leq1\}=c+P^{1/2}B(0,1)
\]

est convexe, comme image affine d’une boule. La racine $P^{1/2}$ s’obtient en prenant les racines positives des valeurs propres.

### 2.3 · Enveloppe convexe et Carathéodory

> **Définition 30 · Combinaison convexe et simplexe**
>
> Soient $x_1,\ldots,x_m\in\mathbb R^n$. Une combinaison convexe est
>
> \[
> \sum_{i=1}^m\lambda_i x_i,\qquad\lambda\in\Delta_m:=\left\{\lambda\in\mathbb R^m:\lambda_i\geq0,\ \sum_i\lambda_i=1\right\}.
> \]
>
> Les coefficients sont des masses positives ou nulles, de masse totale $1$.

> **Théorème 31 · Stabilité par combinaisons convexes finies**
>
> Soit $C\subset\mathbb R^n$ convexe. Alors
>
> \[
> \forall m\geq1,\ \forall x_1,\ldots,x_m\in C,\ \forall\lambda\in\Delta_m,\quad\sum_i\lambda_i x_i\in C.
> \]

> **Démonstration 4 · **
>
> On raisonne par récurrence sur $m$. Si le dernier coefficient vaut $1$, la somme est le dernier point. Sinon,
>
> \[
> \sum_{i=1}^{m+1}\lambda_i x_i=(1-\lambda_{m+1})\underbrace{\sum_{i=1}^m\frac{\lambda_i}{1-\lambda_{m+1}}x_i}_{y\in C}+\lambda_{m+1}x_{m+1}.
> \]
>
> Les coefficients de $y$ sont positifs ou nuls et de somme $1$. L’hypothèse de récurrence donne $y\in C$, puis la convexité conclut.

> **Définition 31 · Enveloppe convexe**
>
> Soit $S\subset\mathbb R^n$.
>
> \[
> \operatorname{Conv}(S)=\left\{\sum_{i=1}^m\lambda_i x_i:m\geq1,\ x_i\in S,\ \lambda\in\Delta_m\right\}.
> \]
>
> Par convention, $\operatorname{Conv}(\varnothing)=\varnothing$.

![Enveloppe convexe de trois points non alignés et barycentre de poids 1/3, 1/3, 1/3.](<figures/cours-hull.svg>)

> **Théorème 32 · Plus petit convexe contenant un ensemble**
>
> Pour toute partie $S\subset\mathbb R^n$,
>
> \[
> \operatorname{Conv}(S)=\bigcap_{C\supset S,\ C\text{ convexe}}C,\qquad S\text{ convexe}\iff S=\operatorname{Conv}(S).
> \]

> **Démonstration 5 · **
>
> Une combinaison convexe de deux combinaisons convexes reste une combinaison convexe, en multipliant leurs coefficients par $1-t$ et $t$. Donc $\operatorname{Conv}(S)$ est convexe et contient $S$. Tout convexe contenant $S$ contient ses combinaisons convexes finies, donc contient $\operatorname{Conv}(S)$.

> **Théorème 33 · Carathéodory**
>
> Soient $S\subset\mathbb R^n$ et $x\in\operatorname{Conv}(S)$.
>
> \[
> \exists m\leq n+1,\ \exists x_1,\ldots,x_m\in S,\quad x\in\operatorname{Conv}\{x_1,\ldots,x_m\}.
> \]
>
> On peut choisir les points affinement indépendants. Si $\dim\operatorname{aff}(S)=d$, la borne devient $d+1$.

> **Démonstration 6 · **
>
> Écrivons $x=\sum_{i=1}^k\lambda_i x_i$ avec tous les $\lambda_i>0$. Si les points sont affinement dépendants, choisissons $\mu\ne0$ tel que $\sum_i\mu_i x_i=0$ et $\sum_i\mu_i=0$. Il existe un indice avec $\mu_i<0$. Posons
>
> \[
> \varepsilon=\min_{\mu_i<0}\frac{\lambda_i}{-\mu_i}>0,\qquad\beta_i=\lambda_i+\varepsilon\mu_i.
> \]
>
> \[
> \beta_i\geq0,\qquad\sum_i\beta_i=1,\qquad\sum_i\beta_i x_i=x.
> \]
>
> Au moins un coefficient est nul. On supprime les poids nuls et on recommence jusqu’à obtenir une famille affinement indépendante, qui compte au plus $n+1$ points.

![Réduction de Carathéodory sur un carré : les poids (1/8,1/4,1/2,1/8) deviennent (0,3/8,5/8,0), sans changer le point (13/8,11/8).](<figures/cours-carath.svg>)

> **Théorème 34 · Enveloppe convexe d’un compact**
>
> Si $K\subset\mathbb R^n$ est compact, alors $\operatorname{Conv}(K)$ est compact.

> **Démonstration 7 · **
>
> Pour $K\ne\varnothing$, Carathéodory donne $\operatorname{Conv}(K)=F(\Delta_{n+1}\times K^{n+1})$, avec $F(\lambda,x_1,\ldots,x_{n+1})=\sum_i\lambda_i x_i$. Le domaine est compact et $F$ continue. Le cas vide est immédiat.

**Attention** L’enveloppe convexe d’un fermé non borné peut ne pas être fermée. Par exemple, pour $S=\{(0,0)\}\cup\{(t,1):t\in\mathbb R\}$,

\[
\operatorname{Conv}(S)=\{(0,0)\}\cup\bigl(\mathbb R\times(0,1]\bigr).
\]

### 2.4 · Convexité et topologie

> **Théorème 35 · Adhérence d’un convexe**
>
> Si $C\subset\mathbb R^n$ est convexe, alors $\overline C$ est convexe.

> **Démonstration 8 · **
>
> Soient $x,y\in\overline C$ et $t\in[0,1]$. Prenons $x^k,y^k\in C$ convergeant vers $x,y$. Alors $(1-t)x^k+ty^k\in C$ et cette suite converge vers $(1-t)x+ty$, qui appartient donc à $\overline C$.

> **Théorème 36 · Lemme du segment**
>
> Soient $C\subset\mathbb R^n$ convexe, $x\in\operatorname{int}C$ et $y\in\overline C$.
>
> \[
> [x,y)\subset\operatorname{int}C.
> \]
>
> Le point $y$ peut appartenir seulement à l’adhérence, et l’extrémité $y$ est exclue de la conclusion.

> **Démonstration 9 · **
>
> Choisissons $r>0$ tel que $B(x,r)\subset C$, puis $t\in(0,1)$ et $z=(1-t)x+ty$. Pour $\|w-z\|<(1-t)r$, choisissons $u\in C$ assez proche de $y$ pour que
>
> \[
> \|w-z\|+t\|y-u\|<(1-t)r.
> \]
>
> Posons $v=(w-tu)/(1-t)$. Alors $\|v-x\|<r$, donc $v\in C$. Comme $w=(1-t)v+tu$, la convexité donne $w\in C$. Une boule ouverte autour de $z$ est ainsi contenue dans $C$. Le cas $t=0$ est immédiat.

![Lemme du segment dans le disque unité : x=0, y=(1,0), et les boules de rayon (1-t)r restent dans le disque pour t<1.](<figures/cours-segment.svg>)

> **Théorème 37 · Intérieur d’un convexe**
>
> Si $C\subset\mathbb R^n$ est convexe, alors $\operatorname{int}C$ est convexe.

> **Théorème 38 · Adhérence et intérieur d’un convexe**
>
> Soit $C\subset\mathbb R^n$ convexe avec $\operatorname{int}C\ne\varnothing$.
>
> \[
> \overline{\operatorname{int}C}=\overline C,\qquad\operatorname{int}(\overline C)=\operatorname{int}C.
> \]

> **Démonstration 10 · **
>
> Fixons $a\in\operatorname{int}C$. Pour $y\in\overline C$, les points $(1-1/k)y+a/k$ appartiennent à $\operatorname{int}C$ et tendent vers $y$. Cela donne la première égalité. Si $z\in\operatorname{int}(\overline C)$, on prolonge légèrement le segment de $a$ vers $z$ jusqu’à un point $y\in\overline C$; alors $z\in[a,y)\subset\operatorname{int}C$.

**Attention** Un segment de $\mathbb R^2$ a un intérieur vide. Pour un convexe de dimension inférieure à $n$, l’intérieur relatif est l’intérieur dans $\operatorname{aff}(C)$. Un convexe non vide a un intérieur relatif non vide. La somme de deux fermés convexes, ou l’image linéaire d’un fermé convexe, peut ne pas être fermée.

### 2.5 · Cônes convexes

> **Définition 32 · Cône**
>
> Soit $K\subset\mathbb R^n$.
>
> \[
> K\text{ cône}\iff\forall x\in K,\ \forall\lambda\geq0,\quad\lambda x\in K.
> \]
>
> Tout cône non vide contient $0$. Un cône peut ne pas être convexe, comme la réunion de deux axes.

> **Théorème 39 · Caractérisation d’un cône convexe**
>
> Soit $K\subset\mathbb R^n$.
>
> \[
> K\text{ cône convexe}\iff\begin{cases}\lambda x\in K&\forall x\in K,\ \lambda\geq0,\\x+y\in K&\forall x,y\in K.\end{cases}
> \]

> **Démonstration 11 · **
>
> La stabilité par somme et multiplication positive donne les combinaisons convexes. Réciproquement, si $K$ est un cône convexe, $x+y=2\bigl((x+y)/2\bigr)\in K$.

> **Définition 33 · Enveloppe conique**
>
> Soit $S\subset\mathbb R^n$ non vide.
>
> \[
> \operatorname{cone}(S)=\left\{\sum_{i=1}^m\lambda_i x_i:m\geq1,\ x_i\in S,\ \lambda_i\geq0\right\}.
> \]
>
> C’est le plus petit cône convexe contenant $S$. Le cours fixe séparément la convention $\operatorname{cone}(\varnothing)=\{0\}$.

**Exemple** \[
\operatorname{cone}\{e_1,\ldots,e_n\}=\mathbb R_+^n,\qquad\operatorname{cone}\{a_1,\ldots,a_m\}=\{A\lambda:\lambda\in\mathbb R_+^m\},
\]

où les $a_i$ sont les colonnes de $A$. Les ensembles $\{x:Ax\leq0\}$, $S^n_+$ et le cône de Lorentz $\{(x,t):\|x\|\leq t\}$ sont des cônes convexes.

### 2.6 · Points extrémaux

> **Définition 34 · Point extrémal**
>
> Soient $S\subset\mathbb R^n$ et $x\in S$. On dit que $x\in\operatorname{ext}(S)$ lorsque, pour tous $y,z\in S$ et $t\in(0,1)$,
>
> \[
> x=(1-t)y+tz\Longrightarrow y=z=x.
> \]
>
> Un point extrémal n’appartient à aucun segment ouvert non trivial joignant deux points de $S$.

> **Théorème 40 · Outils pour reconnaître les points extrémaux**
>
> Soient $C\subset\mathbb R^n$ convexe et $x\in C$.
>
> \[
> x\notin\operatorname{ext}(C)\iff\exists d\ne0,\quad x-d\in C,\quad x+d\in C.
> \]
>
> Un point intérieur n’est pas extrémal. Si $C\subset C^{\prime}$ avec $C^{\prime}$ convexe, alors $\operatorname{ext}(C^{\prime})\cap C\subset\operatorname{ext}(C)$. Pour une bijection affine $\Phi$,
>
> \[
> \operatorname{ext}(\Phi(C))=\Phi(\operatorname{ext}(C)).
> \]
>
> Si $x$ est l’unique maximiseur sur $C$ d’une forme linéaire $w\mapsto\langle c,w\rangle$, alors $x$ est extrémal; on dit qu’il est exposé.

> **Démonstration 12 · **
>
> Dans un convexe, tout point d’un segment ouvert est le milieu d’un sous-segment non trivial : choisir deux petits déplacements opposés le long du segment. Cela donne le premier critère. Un point intérieur admet ces déplacements. Les inclusions et bijections affines transportent les segments. Enfin, si un maximiseur unique était milieu de deux points distincts, la linéarité forcerait ces deux points à être aussi maximisateurs.

![Carré : seuls les quatre sommets sont extrémaux. Disque : tous les points du cercle sont extrémaux. Des segments montrent les points qui ne le sont pas.](<figures/cours-extreme.svg>)

**Exemple** \[
\begin{aligned}\operatorname{ext}([-1,1]^n)&=\{-1,1\}^n,\\\operatorname{ext}(B_{\|\cdot\|_1}(0,1))&=\{\pm e_1,\ldots,\pm e_n\},\\\operatorname{ext}(\Delta_m)&=\{e_1,\ldots,e_m\},\\\operatorname{ext}(B_{\|\cdot\|_p}(0,1))&=\{x:\|x\|_p=1\}\quad(1<p<\infty).\end{aligned}
\]

Un ouvert non vide et un espace affine de dimension au moins $1$ n’ont aucun point extrémal. Le seul point extrémal de $\mathbb R_+^n$ est $0$.

> **Théorème 41 · Segments plats sur une sphère**
>
> Soient $N$ une norme, $B=\{x:N(x)\leq1\}$ et $N(x)=1$. Alors
>
> \[
> x\notin\operatorname{ext}(B)\iff\exists y\ne z,\quad x=\tfrac12(y+z),\quad[y,z]\subset\{w:N(w)=1\}.
> \]
>
> Pour $1<p<\infty$, la sphère de la norme $\ell^p$ ne contient pas de segment non trivial. Cela ne signifie pas que la fonction norme est strictement convexe sur tout l’espace.

**Exemple** Dans le stade $C=[(-1,0),(1,0)]+B(0,1)$, les quatre points $(\pm1,\pm1)$ sont extrémaux sans être exposés. La droite d’appui horizontale touche tout un segment. Ainsi « exposé » est plus fort que « extrémal ».

**Exemple** Le cours admet les exemples suivants : les points extrémaux de la boule de norme spectrale dans $\mathbb R^{n\times n}$ sont les matrices orthogonales; ceux de $\{A\succeq0:\operatorname{tr}A=1\}$ sont les $uu^T$ avec $\|u\|=1$; ceux du polytope des matrices bistochastiques sont les matrices de permutation, théorème de Birkhoff–von Neumann. Une matrice bistochastique $P\in\mathbb R^{n\times n}$ vérifie

\[
P_{ij}\geq0,\qquad\sum_j P_{ij}=1\quad\forall i,\qquad\sum_i P_{ij}=1\quad\forall j.
\]

> **Théorème 42 · Existence de points extrémaux**
>
> Soient $C\subset\mathbb R^n$ convexe compact non vide et $a\in\mathbb R^n$. Tout maximiseur sur $C$ de $x\mapsto\|x-a\|$ est extrémal. Donc $\operatorname{ext}(C)\ne\varnothing$.

> **Démonstration 13 · **
>
> Weierstrass assure l’existence d’un point le plus éloigné $x$. S’il était le milieu de $y\ne z$ dans $C$, alors
>
> \[
> \|x-a\|^2=\tfrac12\|y-a\|^2+\tfrac12\|z-a\|^2-\tfrac14\|y-z\|^2<\max\{\|y-a\|^2,\|z-a\|^2\},
> \]
>
> ce qui contredit sa maximalité.

> **Théorème 43 · Points indispensables à une enveloppe convexe**
>
> Soient $S\subset\mathbb R^n$, $C=\operatorname{Conv}(S)$ et $x\in C$.
>
> \[
> x\in\operatorname{ext}(C)\iff x\notin\operatorname{Conv}(S\setminus\{x\}).
> \]

> **Démonstration 14 · **
>
> Si $x$ est combinaison convexe de points distincts de lui, on regroupe un point et les autres pour écrire $x$ à l’intérieur d’un segment de $C$. Réciproquement, si $x=(y+z)/2$ avec $y\ne z$ dans $C$, on développe $y,z$ comme combinaisons de points de $S$. Le coefficient total de $x$ est strictement inférieur à $1$. On le transfère à gauche et on normalise les autres poids, ce qui écrit $x$ dans $\operatorname{Conv}(S\setminus\{x\})$.

> **Théorème 44 · Les points extrémaux font partie des générateurs**
>
> Si $C=\operatorname{Conv}(S)$, alors
>
> \[
> \operatorname{ext}(C)\subset S.
> \]

> **Théorème 45 · Un polytope est engendré par ses sommets**
>
> Soit $S\subset\mathbb R^n$ fini et $C=\operatorname{Conv}(S)$. Alors $\operatorname{ext}(C)$ est fini et
>
> \[
> C=\operatorname{Conv}(\operatorname{ext}(C)).
> \]

> **Démonstration 15 · **
>
> Choisissons une partie $S^{\prime}\subset S$ minimale telle que $\operatorname{Conv}(S^{\prime})=C$. Un point non extrémal de $S^{\prime}$ pourrait être supprimé sans modifier l’enveloppe, contradiction. Donc $S^{\prime}\subset\operatorname{ext}(C)$; l’inclusion inverse vient du corollaire précédent.

> **Théorème 46 · Représentation de Minkowski**
>
> Soit $C\subset\mathbb R^n$ convexe compact. Alors
>
> \[
> C=\operatorname{Conv}(\operatorname{ext}(C)).
> \]
>
> Ce résultat est admis dans le cours. La compacité est essentielle; aucune adhérence supplémentaire n’est nécessaire en dimension finie.

**Attention** Le cône $\mathbb R_+^n$ n’est pas l’enveloppe convexe de son seul point extrémal $0$. La boule ouverte n’a aucun point extrémal. Même lorsque $C$ est compact, $\operatorname{ext}(C)$ peut ne pas être fermé en dimension $3$.

### 2.7 · Principe du maximum

> **Théorème 47 · Optimisation linéaire sur un convexe compact**
>
> Soient $C\subset\mathbb R^n$ convexe compact non vide et $c\in\mathbb R^n$.
>
> \[
> \begin{aligned}\max_{x\in C}\langle c,x\rangle&=\max_{x\in\operatorname{ext}(C)}\langle c,x\rangle,\\\min_{x\in C}\langle c,x\rangle&=\min_{x\in\operatorname{ext}(C)}\langle c,x\rangle.\end{aligned}
> \]

> **Démonstration 16 · **
>
> Un maximiseur $x$ existe par Weierstrass. Minkowski l’écrit $x=\sum_i\lambda_i v_i$ avec $v_i$ extrémaux et $\lambda_i>0$ de somme $1$. La moyenne $\sum_i\lambda_i\langle c,v_i\rangle$ vaut le maximum; chaque terme utilisé atteint donc lui aussi le maximum. Pour le minimum, remplacer $c$ par $-c$.

**Exemple** Sur $[0,1]^2$, la fonction $2x_1+x_2$ prend aux sommets les valeurs $0,2,1,3$. Son maximum vaut donc $3$, atteint en $(1,1)$. Un optimum linéaire peut aussi être atteint sur une arête entière.

## 3 · Fonctions convexes

Dans ce chapitre, $C\subset\mathbb R^n$ est un convexe non vide. Les fonctions sont à valeurs réelles jusqu’à la section consacrée aux valeurs étendues.

### 3.1 · Convexité, stricte convexité et Jensen

> **Définition 35 · Fonction convexe**
>
> Soit $f:C\to\mathbb R$. La fonction est convexe lorsque, pour tous $x,y\in C$ et $t\in[0,1]$,
>
> \[
> f((1-t)x+ty)\leq(1-t)f(x)+tf(y).
> \]
>
> La convexité est stricte si l’inégalité est stricte pour $x\ne y$ et $0<t<1$. La fonction $f$ est concave lorsque $-f$ est convexe.

![Pour f(x)=x², le graphe est sous ses cordes et au-dessus de ses tangentes.](<figures/cours-convex-function.svg>)

**Exemple** Les fonctions affines, les normes, $x\mapsto x^2$, $x\mapsto e^x$, $x\mapsto-\log x$ sur $(0,\infty)$ et $x\mapsto\max_i x_i$ sont convexes. Une fonction convexe et concave est affine. Pour tester la convexité, on peut tester toutes les restrictions $t\mapsto f(x+td)$.

**Attention** La norme euclidienne n’est pas une fonction strictement convexe sur $\mathbb R^n$ : elle est affine sur chaque demi-droite issue de $0$. En revanche, $x\mapsto\|x\|^2$ est strictement convexe.

> **Théorème 48 · Inégalité de Jensen**
>
> Soient $f:C\to\mathbb R$ convexe, $x_1,\ldots,x_m\in C$ et $\lambda\in\Delta_m$.
>
> \[
> f\left(\sum_{i=1}^m\lambda_i x_i\right)\leq\sum_{i=1}^m\lambda_i f(x_i).
> \]

> **Démonstration 17 · **
>
> La preuve est une récurrence sur le nombre de points. Si le dernier poids est inférieur à $1$, regrouper les autres points en leur barycentre de poids renormalisés. Appliquer d’abord la convexité à ces deux groupes, puis l’hypothèse de récurrence au premier groupe. Si le dernier poids vaut $1$, l’inégalité est une égalité.

> **Théorème 49 · Majoration par les valeurs aux générateurs**
>
> Avec les hypothèses de Jensen,
>
> \[
> f\left(\sum_i\lambda_i x_i\right)\leq\sum_i\lambda_i f(x_i)\leq\max_i f(x_i).
> \]

### 3.2 · Opérations préservant la convexité

> **Théorème 50 · Sommes positives, maximum et composition affine**
>
> Soient $f_i:C\to\mathbb R$ convexes et $\alpha_i\geq0$, pour $i=1,\ldots,m$ avec $m\geq1$. Les fonctions
>
> \[
> \sum_{i=1}^m\alpha_i f_i\quad\text{et}\quad\max_{1\leq i\leq m} f_i
> \]
>
> sont convexes. Si $f:C\to\mathbb R$ est convexe et $\Phi(y)=Ay+b$, alors $f\circ\Phi$ est convexe sur le convexe $\{y:Ay+b\in C\}$.

> **Démonstration 18 · **
>
> Pour le maximum, appliquer la convexité à chaque $f_i$, puis utiliser
>
> \[
> \max_i\bigl((1-t)f_i(x)+tf_i(y)\bigr)\leq(1-t)\max_i f_i(x)+t\max_i f_i(y).
> \]
>
> La somme positive conserve directement les inégalités. Pour la composition affine, utiliser $\Phi((1-t)x+ty)=(1-t)\Phi(x)+t\Phi(y)$.

**Attention** Le minimum de deux fonctions convexes peut ne pas être convexe : $\min(x^2,(x-2)^2)$ vaut $0$ en $0$ et $2$, mais $1$ en leur milieu. Le produit de fonctions convexes n’est pas stable non plus : $x$ et $x^2$ sont convexes sur $\mathbb R$, mais pas leur produit $x^3$.

> **Théorème 51 · Composition avec une fonction convexe croissante**
>
> Soient $f:C\to\mathbb R$ convexe et $g:I\to\mathbb R$ convexe et croissante, avec $I$ intervalle contenant $f(C)$. Alors $g\circ f$ est convexe sur $C$.

> **Démonstration 19 · **
>
> Pour $x,y\in C$ et $t\in[0,1]$,
>
> \[
> \begin{aligned}g(f((1-t)x+ty))&\leq g((1-t)f(x)+tf(y))&&\text{convexité de }f,\text{ croissance de }g,\\&\leq(1-t)g(f(x))+tg(f(y))&&\text{convexité de }g.\end{aligned}
> \]

**Exemple** Si $f$ est convexe, $e^f$ est convexe. Pour $p\geq1$, $x\mapsto\|x\|^p$ est convexe. Pour $p>1$, $t\mapsto|t|^p$ est strictement convexe sur $\mathbb R$. L’hypothèse de croissance de la fonction extérieure est essentielle : $e^{-x^2}$ n’est pas convexe sur $\mathbb R$.

> **Théorème 52 · Minimisation partielle**
>
> Soient $C\subset\mathbb R^n$, $D\subset\mathbb R^m$ convexes non vides et $f:C\times D\to\mathbb R$ conjointement convexe. Si
>
> \[
> g(x)=\inf_{y\in D}f(x,y)>-\infty\quad\forall x\in C,
> \]
>
> alors $g:C\to\mathbb R$ est convexe.

> **Démonstration 20 · **
>
> Pour $x_1,x_2\in C$ et $\varepsilon>0$, choisissons $y_i\in D$ tels que $f(x_i,y_i)\leq g(x_i)+\varepsilon$. Pour $t\in[0,1]$,
>
> \[
> \begin{aligned}g((1-t)x_1+tx_2)&\leq f((1-t)x_1+tx_2,(1-t)y_1+ty_2)\\&\leq(1-t)f(x_1,y_1)+tf(x_2,y_2)\\&\leq(1-t)g(x_1)+tg(x_2)+\varepsilon.\end{aligned}
> \]
>
> Faire tendre $\varepsilon$ vers $0$. Aucune atteinte des infima n’a été supposée.

**Exemple** Si $S\subset\mathbb R^n$ est convexe non vide, $d_S(x)=\inf_{y\in S}\|x-y\|$ est convexe. Appliquer la minimisation partielle à la fonction conjointement convexe $(x,y)\mapsto\|x-y\|$.

> **Théorème 53 · Au-delà d’une corde**
>
> Soit $f:C\to\mathbb R$. La fonction $f$ est convexe exactement lorsque, pour tous $x,y\in C$ et $\alpha\geq0$ tels que $z=y+\alpha(y-x)\in C$,
>
> \[
> f(z)\geq f(y)+\alpha\bigl(f(y)-f(x)\bigr).
> \]

> **Démonstration 21 · **
>
> L’identité $y=\alpha x/(1+\alpha)+z/(1+\alpha)$ transforme l’inégalité de convexité en l’inégalité affichée. Réciproquement, appliquer cette dernière au couple $(y,(1-t)y+tx)$ avec $\alpha=(1-t)/t$ pour $t>0$. Le cas $t=0$ est immédiat.

### 3.3 · Critères différentiels et convexité forte

Dans cette section, $C$ est un ouvert convexe. Cette hypothèse autorise les variations dans toutes les directions.

> **Théorème 54 · Critère du premier ordre**
>
> Soit $f\in C^1(C;\mathbb R)$.
>
> \[
> f\text{ convexe}\iff\forall x,y\in C,\quad f(y)\geq f(x)+\langle\nabla f(x),y-x\rangle.
> \]

> **Démonstration 22 · **
>
> Si $f$ est convexe, pour $0<t<1$,
>
> \[
> \frac{f(x+t(y-x))-f(x)}t\leq f(y)-f(x).
> \]
>
> Le passage à la limite $t\downarrow0$ donne le critère. Réciproquement, pour $z=(1-t)x+ty$, appliquer la minoration affine en $z$ aux points $x$ et $y$. Multiplier les deux inégalités par $1-t$ et $t$, puis sommer; les termes de gradient s’annulent.

> **Théorème 55 · Un point critique d’une fonction convexe minimise**
>
> Soient $f\in C^1(C)$ convexe et $x^*\in C$.
>
> \[
> \nabla f(x^*)=0\Longrightarrow\forall y\in C,\quad f(y)\geq f(x^*).
> \]

> **Théorème 56 · Critère du premier ordre pour la stricte convexité**
>
> Soit $f\in C^1(C;\mathbb R)$.
>
> \[
> f\text{ strictement convexe}\iff\forall x\ne y\in C,\quad f(y)>f(x)+\langle\nabla f(x),y-x\rangle.
> \]

> **Démonstration 23 · **
>
> Pour le sens direct, appliquer la stricte convexité au milieu $(x+y)/2$, puis le critère du premier ordre à ce milieu depuis $x$. Pour la réciproque, reprendre la preuve du critère précédent; lorsque $x\ne y$ et $0<t<1$, les deux inégalités sont strictes.

> **Théorème 57 · Monotonie du gradient**
>
> Soit $f\in C^1(C;\mathbb R)$.
>
> \[
> f\text{ convexe}\iff\forall x,y\in C,\quad\langle\nabla f(x)-\nabla f(y),x-y\rangle\geq0.
> \]
>
> La stricte convexité équivaut à la stricte monotonie : l’inégalité est stricte pour $x\ne y$.

> **Démonstration 24 · **
>
> Si $f$ est convexe, sommer les minorations affines en $(x,y)$ et $(y,x)$. Réciproquement, avec $h=y-x$,
>
> \[
> \begin{aligned}f(y)-f(x)-\langle\nabla f(x),h\rangle&=\int_0^1\langle\nabla f(x+th)-\nabla f(x),h\rangle\,dt\\&\geq0.\end{aligned}
> \]
>
> Pour $t>0$, le produit scalaire est positif ou nul par monotonie, en divisant par $t$. La continuité traite $t=0$. Dans le cas strict et pour $x\ne y$, les minorations affines sont strictes; réciproquement, la stricte monotonie rend l’intégrande strictement positif pour $t>0$.

> **Théorème 58 · Critère de la hessienne**
>
> Soit $f\in C^2(C;\mathbb R)$, avec $C$ ouvert convexe.
>
> \[
> f\text{ convexe}\iff\forall x\in C,\quad\nabla^2f(x)\succeq0.
> \]

> **Démonstration 25 · **
>
> Si $f$ est convexe, la monotonie du gradient donne, pour $t>0$ petit,
>
> \[
> 0\leq\left\langle\frac{\nabla f(x+td)-\nabla f(x)}t,d\right\rangle\longrightarrow\langle\nabla^2f(x)d,d\rangle.
> \]
>
> Cela vaut pour toute direction $d$. Réciproquement, le reste intégral de Taylor d’ordre deux est positif ou nul, donc $f$ vérifie le critère du premier ordre.

> **Théorème 59 · Hessienne définie positive et stricte convexité**
>
> Soit $f\in C^2(C;\mathbb R)$, avec $C$ ouvert convexe.
>
> \[
> \bigl[\forall x\in C,\ \nabla^2f(x)\succ0\bigr]\Longrightarrow f\text{ strictement convexe}.
> \]

**Attention** La réciproque est fausse : $x\mapsto x^4$ est strictement convexe, mais $f^{\prime\prime}(0)=0$. Sur un convexe de dimension inférieure à $n$, seule la hessienne restreinte aux directions de son espace affine contrôle la convexité; la positivité de la hessienne ambiante n’est pas nécessaire.

**Exemple** Soient $A\in S^n$, $b\in\mathbb R^n$ et $f(x)=\tfrac12x^TAx+b^Tx+c$.

\[
\nabla^2f=A,\qquad f\text{ convexe}\iff A\succeq0,\qquad f\text{ strictement convexe}\iff A\succ0.
\]

Dans le cas semi-défini singulier, une direction non nulle de $\ker A$ rend $f$ affine le long d’une droite. Dans le cas non semi-défini positif, $f$ n’est même pas convexe.

**Exemple** La fonction $g(u,t)=u^2/t$ est convexe sur $\mathbb R\times(0,\infty)$ car

\[
\nabla^2g(u,t)=\frac{2}{t^3}\begin{pmatrix}t\\-u\end{pmatrix}\begin{pmatrix}t&-u\end{pmatrix}\succeq0.
\]

Elle n’est pas strictement convexe, puisque $g(su,st)=sg(u,t)$ pour $s>0$.

**Exemple** La fonction $f(x)=\log\sum_i e^{x_i}$ est convexe et vérifie

\[
\max_i x_i\leq f(x)\leq\max_i x_i+\log n.
\]

Elle est affine dans la direction $(1,\ldots,1)$, donc pas strictement convexe sur $\mathbb R^n$.

> **Définition 36 · Convexité forte**
>
> Soient $f:C\to\mathbb R$ et $\mu>0$.
>
> \[
> f\text{ $\mu$-fortement convexe}\iff x\longmapsto f(x)-\frac\mu2\|x\|^2\text{ convexe sur }C.
> \]

> **Théorème 60 · Critères de convexité forte**
>
> Soient $C$ ouvert convexe et $\mu>0$. Si $f\in C^1(C)$,
>
> \[
> \begin{aligned}f\text{ $\mu$-fortement convexe}\iff\forall x,y\in C,\quad f(y)&\geq f(x)+\langle\nabla f(x),y-x\rangle\\&\quad+\frac\mu2\|y-x\|^2.\end{aligned}
> \]
>
> Si $f\in C^2(C)$,
>
> \[
> f\text{ $\mu$-fortement convexe}\iff\forall x\in C,\quad\nabla^2f(x)\succeq\mu I_n.
> \]

> **Démonstration 26 · **
>
> Appliquer les critères du premier et du second ordre à $g(x)=f(x)-\mu\|x\|^2/2$, avec $\nabla g=\nabla f-\mu x$ et $\nabla^2g=\nabla^2f-\mu I_n$. L’identité $\|y\|^2-\|x\|^2-2\langle x,y-x\rangle=\|y-x\|^2$ donne le premier critère.

**Attention** \[
\text{fortement convexe}\Longrightarrow\text{strictement convexe}\Longrightarrow\text{convexe}.
\]

Les réciproques sont fausses. La fonction $e^x$ est strictement convexe sur $\mathbb R$, mais sa dérivée seconde n’est minorée par aucun $\mu>0$. Pour une quadratique avec $A\succ0$, le meilleur module de convexité forte est $\lambda_{\min}(A)$.

### 3.4 · Continuité et dérivées directionnelles

> **Théorème 61 · Une fonction convexe finie est continue**
>
> Toute fonction convexe $f:\mathbb R^n\to\mathbb R$ est continue sur $\mathbb R^n$.

> **Théorème 62 · Régularité à l’intérieur du domaine**
>
> Soient $f:C\to\mathbb R$ convexe et $x_0\in\operatorname{int}C$. Il existe $r,L>0$ tels que $B(x_0,r)\subset C$ et
>
> \[
> |f(x)-f(x_0)|\leq L\|x-x_0\|\quad\forall x\in B(x_0,r).
> \]
>
> En particulier, $f$ est continue sur $\operatorname{int}C$. Elle est même lipschitzienne sur une boule plus petite.

> **Démonstration 27 · **
>
> Choisir un petit cube centré en $x_0$ et contenu dans $C$. Jensen majore $f$ dans ce cube par le maximum $M$ de ses valeurs aux sommets. Pour $x$ proche de $x_0$, comparer $x$ aux deux points opposés de la petite sphère dans la direction $x-x_0$. La convexité donne
>
> \[
> |f(x)-f(x_0)|\leq\frac{M-f(x_0)}r\|x-x_0\|.
> \]
>
> Si $M=f(x_0)$, la fonction est constante sur la boule.

**Attention** Au bord, la continuité peut échouer : sur $[0,1]$, poser $f(0)=1$ et $f(x)=x^2$ pour $x>0$. La fonction est convexe, mais discontinue en $0$.

> **Théorème 63 · Dérivée directionnelle d’une fonction convexe**
>
> Soient $f:C\to\mathbb R$ convexe, $x\in\operatorname{int}C$ et $d\in\mathbb R^n$. Alors $f^{\prime}(x;d)$ existe et est finie, avec
>
> \[
> f^{\prime}(x;d)=\inf_{t>0,\ x+td\in C}\frac{f(x+td)-f(x)}t.
> \]
>
> \[
> f(x+td)\geq f(x)+tf^{\prime}(x;d)\quad\text{si }t\geq0,\ x+td\in C.
> \]

> **Démonstration 28 · **
>
> Le taux $q(t)=(f(x+td)-f(x))/t$ est croissant pour $t>0$, par convexité sur le segment. Un point $x-t_0d\in C$ donne la minoration $q(t)\geq(f(x)-f(x-t_0d))/t_0$. Le taux admet donc une limite finie en $0$, égale à son infimum.

**Exemple** Pour $f(x)=\|x\|$, $f^{\prime}(0;d)=\|d\|$ existe pour toute direction, mais dépend de $d$ de façon non linéaire : $f$ n’est pas différentiable en $0$. En dimension un, une fonction convexe vérifie $f_-^{\prime}(x)\leq f_+^{\prime}(x)$ à l’intérieur du domaine.

### 3.5 · Sous-niveaux et quasi-convexité

> **Définition 37 · Sous-ensemble de niveau**
>
> Soient $f:S\to\mathbb R$ et $\alpha\in\mathbb R$.
>
> \[
> \operatorname{Lev}(f,\alpha)=\{x\in S:f(x)\leq\alpha\}.
> \]

> **Théorème 64 · Sous-niveaux convexes**
>
> Si $f:C\to\mathbb R$ est convexe, alors $\operatorname{Lev}(f,\alpha)$ est convexe pour tout $\alpha\in\mathbb R$.

> **Démonstration 29 · **
>
> Soient $x,y$ de valeurs au plus $\alpha$. Alors $f((1-t)x+ty)\leq(1-t)f(x)+tf(y)\leq\alpha$ pour $0\leq t\leq1$.

![Sous-niveaux de f(x,y)=(x²+4y²)/2. Les contours sont des ellipses; chaque sous-niveau contient toute la région intérieure.](<figures/cours-levels.svg>)

> **Définition 38 · Quasi-convexité**
>
> Soit $f:C\to\mathbb R$.
>
> \[
> f\text{ quasi-convexe}\iff\forall\alpha\in\mathbb R,\quad\operatorname{Lev}(f,\alpha)\text{ convexe}.
> \]
>
> La fonction $f$ est quasi-concave si $-f$ est quasi-convexe.

> **Théorème 65 · Critère de quasi-convexité**
>
> Soit $f:C\to\mathbb R$.
>
> \[
> f\text{ quasi-convexe}\iff\forall x,y\in C,\ t\in[0,1],\quad f((1-t)x+ty)\leq\max\{f(x),f(y)\}.
> \]

> **Démonstration 30 · **
>
> Dans le sens direct, prendre le sous-niveau $\alpha=\max\{f(x),f(y)\}$. Dans l’autre sens, si les deux valeurs sont au plus $\alpha$, le critère garde tout le segment dans le même sous-niveau.

**Exemple** La fonction $f(x)=\sqrt{|x|}$ est quasi-convexe, car ses sous-niveaux non vides sont $[-\alpha^2,\alpha^2]$, mais elle n’est pas convexe. Toute fonction monotone sur $\mathbb R$ est quasi-convexe. La somme de deux fonctions quasi-convexes peut ne pas l’être : $x^3$ et $-x$ sont monotones, mais $x^3-x$ n’est pas quasi-convexe.

### 3.6 · Valeurs étendues, épigraphe et semi-continuité

On pose $\overline{\mathbb R}=[-\infty,+\infty]$. On adopte $0\cdot(\pm\infty)=0$, mais on ne forme jamais $+\infty-\infty$. Pour les problèmes de minimisation, on utilise principalement les fonctions propres à valeurs dans $\mathbb R\cup\{+\infty\}$.

> **Définition 39 · Domaine effectif**
>
> Soit $f:\mathbb R^n\to\overline{\mathbb R}$.
>
> \[
> \operatorname{dom}f=\{x\in\mathbb R^n:f(x)<+\infty\}.
> \]

**Exemple** L’indicatrice convexe d’un ensemble $C$ vaut

\[
\delta_C(x)=\begin{cases}0&x\in C,\\+\infty&x\notin C.\end{cases}\qquad\operatorname{dom}\delta_C=C.
\]

Elle encode la contrainte : minimiser $f$ sur $C$ revient à minimiser $f+\delta_C$ sur $\mathbb R^n$. Elle diffère de la fonction indicatrice à valeurs $0$ et $1$ utilisée en probabilités.

> **Définition 40 · Fonction propre**
>
> Soit $f:\mathbb R^n\to\overline{\mathbb R}$.
>
> \[
> f\text{ propre}\iff\left[\forall x,\ f(x)>-\infty\right]\ \text{et}\ \operatorname{dom}f\ne\varnothing.
> \]

> **Définition 41 · Épigraphe**
>
> Soit $f:\mathbb R^n\to\overline{\mathbb R}$.
>
> \[
> \operatorname{epi}f=\{(x,t)\in\mathbb R^n\times\mathbb R:f(x)\leq t\}.
> \]
>
> Pour $f:C\to\mathbb R$, on impose aussi $x\in C$.

> **Théorème 66 · Convexité de l’épigraphe**
>
> Pour $f:C\to\mathbb R$, ou $f:\mathbb R^n\to\mathbb R\cup\{+\infty\}$,
>
> \[
> f\text{ convexe}\iff\operatorname{epi}f\text{ convexe}.
> \]
>
> Plus généralement, pour une fonction à valeurs dans $\overline{\mathbb R}$, on définit la convexité par celle de son épigraphe.

![Épigraphe de f(x)=x²/2 et segment entre deux points de cet épigraphe.](<figures/cours-epigraph.svg>)

> **Démonstration 31 · **
>
> Si $f$ est convexe et $s\geq f(x)$, $t\geq f(y)$, alors $f((1-\lambda)x+\lambda y)\leq(1-\lambda)s+\lambda t$. Réciproquement, appliquer la convexité de l’épigraphe aux points $(x,f(x))$ et $(y,f(y))$ lorsque les valeurs sont finies. Si une valeur est $+\infty$ et $0<\lambda<1$, l’inégalité de convexité est automatique.

**Exemple** \[
\operatorname{epi}\delta_C=C\times\mathbb R_+,\qquad\delta_C\text{ convexe}\iff C\text{ convexe}.
\]

Le domaine d’une fonction convexe est convexe. Prolonger une fonction convexe par $+\infty$ en dehors de son domaine conserve la convexité.

> **Théorème 67 · Supremum de fonctions convexes**
>
> Soit $(f_i)_{i\in I}$ une famille de fonctions convexes $\mathbb R^n\to\mathbb R\cup\{+\infty\}$. Alors
>
> \[
> f(x)=\sup_{i\in I}f_i(x)\quad\text{est convexe},\qquad\operatorname{epi}f=\bigcap_{i\in I}\operatorname{epi}f_i.
> \]
>
> Si $I=\varnothing$, la convention $\sup\varnothing=-\infty$ donne la fonction constante $-\infty$, convexe au sens de son épigraphe.

**Exemple** La fonction d’appui $\sigma_S(x)=\sup_{y\in S}\langle x,y\rangle$ d’un ensemble non vide est convexe, même si $S$ ne l’est pas. La fonction $A\mapsto\lambda_{\max}(A)$ est convexe sur $S^n$, car elle est le supremum des formes linéaires $A\mapsto u^TAu$ sur $\|u\|=1$.

> **Définition 42 · Fonction fermée**
>
> Soit $f:\mathbb R^n\to\overline{\mathbb R}$.
>
> \[
> f\text{ fermée}\iff\operatorname{epi}f\text{ fermé dans }\mathbb R^{n+1}.
> \]

> **Définition 43 · Semi-continuité inférieure**
>
> Soit $f:\mathbb R^n\to\overline{\mathbb R}$.
>
> \[
> f\text{ sci en }x\iff\forall(x^k)\to x,\quad f(x)\leq\liminf_{k\to\infty}f(x^k).
> \]
>
> La fonction est sci si elle l’est en tout point. On note $\Gamma_0(\mathbb R^n)$ la classe des fonctions convexes, propres et sci à valeurs dans $\mathbb R\cup\{+\infty\}$.

> **Théorème 68 · Trois critères équivalents de fermeture**
>
> Soit $f:\mathbb R^n\to\overline{\mathbb R}$.
>
> \[
> f\text{ sci}\iff\operatorname{epi}f\text{ fermé}\iff\forall\alpha\in\mathbb R,\quad\operatorname{Lev}(f,\alpha)\text{ fermé}.
> \]

> **Démonstration 32 · **
>
> Si $f$ est sci et $(x^k,t_k)\in\operatorname{epi}f$ converge vers $(x,t)$, alors $f(x)\leq\liminf f(x^k)\leq t$, donc l’épigraphe est fermé. Un épigraphe fermé donne des sous-niveaux fermés en fixant la dernière coordonnée. Enfin, si la sci échouait, on choisirait $\alpha$ strictement entre $\liminf f(x^k)$ et $f(x)$; une sous-suite appartiendrait au sous-niveau fermé $\alpha$ et convergerait vers $x$, contradiction.

**Exemple** Toute fonction continue est sci. Une fonction convexe finie sur $\mathbb R^n$ appartient à $\Gamma_0(\mathbb R^n)$. Pour $C$ convexe fermé non vide, $\delta_C\in\Gamma_0(\mathbb R^n)$.

### 3.7 · Maxima de fonctions convexes

> **Théorème 69 · Maximum atteint à l’intérieur**
>
> Soit $f:C\to\mathbb R$ convexe. Si un maximum global est atteint en un point de $\operatorname{int}C$, alors $f$ est constante sur $C$.

> **Démonstration 33 · **
>
> Supposons que $a\in\operatorname{int}C$ maximise $f$ et qu’il existe $y\in C$ avec $f(y)<f(a)$. Pour $\varepsilon>0$ petit, $z=a+\varepsilon(a-y)\in C$. Le lemme au-delà d’une corde donne $f(z)\geq f(a)+\varepsilon(f(a)-f(y))>f(a)$, contradiction.

> **Théorème 70 · Un maximum convexe se trouve en un point extrémal**
>
> Soient $C\subset\mathbb R^n$ convexe compact non vide et $f:C\to\mathbb R$ convexe et continue.
>
> \[
> \max_{x\in C}f(x)=\max_{x\in\operatorname{ext}(C)}f(x).
> \]

> **Démonstration 34 · **
>
> Weierstrass fournit un maximiseur $x$. Minkowski donne $x=\sum_i\lambda_i v_i$ avec $v_i$ extrémaux. Jensen donne $f(x)\leq\sum_i\lambda_i f(v_i)\leq\max_C f=f(x)$. Tout sommet utilisé avec un poids positif est donc aussi maximiseur.

**Exemple** Pour un polytope $P=\operatorname{Conv}\{v_1,\ldots,v_m\}$ et $a\in\mathbb R^n$,

\[
\max_{x\in P}\|x-a\|=\max_i\|v_i-a\|,\qquad\operatorname{diam}P=\max_{i,j}\|v_i-v_j\|.
\]

Cela ne dit pas que le point le plus proche de $a$ est un sommet. Pour une fonction convexe, le minimum peut être intérieur.

**Exemple** Sur $\Delta_n$, avec $0\log0=0$,

\[
-\log n\leq\sum_{i=1}^n x_i\log x_i\leq0.
\]

Le minimum est atteint à la loi uniforme $(1/n,\ldots,1/n)$; le maximum est atteint aux sommets. La fonction opposée est l’entropie de Shannon.

### 3.8 · Inégalités classiques

> **Théorème 71 · Inégalité arithmético-géométrique**
>
> Soient $x_i\geq0$ et $\lambda\in\Delta_n$. Avec la convention $0^0=1$,
>
> \[
> \prod_{i=1}^n x_i^{\lambda_i}\leq\sum_{i=1}^n\lambda_i x_i.
> \]
>
> En particulier, pour $\lambda_i=1/n$,
>
> \[
> \left(\prod_{i=1}^n x_i\right)^{1/n}\leq\frac1n\sum_{i=1}^n x_i.
> \]

> **Démonstration 35 · **
>
> Si un $x_i$ est nul avec $\lambda_i>0$, le résultat est immédiat. Sinon, ignorer les poids nuls et appliquer Jensen à la fonction concave $\log$, puis la croissance de l’exponentielle.

> **Théorème 72 · Young**
>
> Soient $a,b\geq0$ et $p,q>1$ avec $1/p+1/q=1$.
>
> \[
> ab\leq\frac{a^p}{p}+\frac{b^q}{q}.
> \]

> **Démonstration 36 · **
>
> Appliquer l’inégalité arithmético-géométrique aux nombres $a^p,b^q$ et aux poids $1/p,1/q$.

> **Théorème 73 · Hölder**
>
> Soient $p,q\in[1,\infty]$ conjugués, avec $1/p+1/q=1$ et $1/\infty=0$. Pour tous $x,y\in\mathbb R^n$,
>
> \[
> |\langle x,y\rangle|\leq\sum_i|x_i y_i|\leq\|x\|_p\|y\|_q.
> \]

> **Démonstration 37 · **
>
> Pour $1<p<\infty$ et $x,y\ne0$, appliquer Young à $a_i=|x_i|/\|x\|_p$ et $b_i=|y_i|/\|y\|_q$, puis sommer : $\sum_i a_i b_i\leq1/p+1/q=1$. Si $p=1,q=\infty$, utiliser $\sum_i|x_i y_i|\leq\max_i|y_i|\sum_i|x_i|$. Le cas symétrique et les vecteurs nuls sont immédiats.

> **Théorème 74 · Minkowski**
>
> Soient $p\in[1,\infty]$ et $x,y\in\mathbb R^n$.
>
> \[
> \|x+y\|_p\leq\|x\|_p+\|y\|_p.
> \]

> **Démonstration 38 · **
>
> Pour $p<\infty$ et $x,y\ne0$, poser $a=\|x\|_p$, $b=\|y\|_p$. La convexité de $t\mapsto|t|^p$ donne
>
> \[
> \sum_i\left|\frac{x_i+y_i}{a+b}\right|^p\leq\frac a{a+b}\sum_i\left|\frac{x_i}a\right|^p+\frac b{a+b}\sum_i\left|\frac{y_i}b\right|^p=1.
> \]
>
> Prendre la racine $p$-ième. Pour $p=\infty$, appliquer $|x_i+y_i|\leq|x_i|+|y_i|$ puis prendre le maximum. Si un vecteur est nul, l’égalité est immédiate.

**Attention** Pour $0<p<1$ et $n\geq2$, l’expression $(\sum_i|x_i|^p)^{1/p}$ n’est pas une norme : $\|e_1+e_2\|_p=2^{1/p}>2=\|e_1\|_p+\|e_2\|_p$.

## 4 · Introduction à l’optimisation convexe

### 4.1 · Extrema et conditions d’optimalité

> **Définition 44 · Minimum et maximum globaux**
>
> Soient $f:S\to\mathbb R$ et $x^*\in S$.
>
> \[
> \begin{aligned}x^*\text{ minimum global}&\iff\forall x\in S,\quad f(x)\geq f(x^*),\\x^*\text{ minimum global strict}&\iff\forall x\in S\setminus\{x^*\},\quad f(x)>f(x^*).\end{aligned}
> \]
>
> Les maxima se définissent en inversant les inégalités; ils sont les minima de $-f$.

> **Définition 45 · Valeur optimale et minimiseurs**
>
> Soient $f:S\to\mathbb R$ et $m=\inf_{x\in S}f(x)$.
>
> \[
> \operatorname*{argmin}_{x\in S}f(x)=\{x\in S:f(x)=m\}.
> \]
>
> Cet ensemble peut être vide. On écrit $\min_S f$ lorsque l’infimum est atteint. La valeur minimale est un nombre; un minimiseur est un point. On définit de même $\operatorname*{argmax}_S f$.

> **Définition 46 · Extrema locaux**
>
> Soient $f:S\to\mathbb R$ et $x^*\in S$.
>
> \[
> x^*\text{ minimum local}\iff\exists r>0,\ \forall x\in S\cap B(x^*,r),\quad f(x)\geq f(x^*).
> \]
>
> Le minimum local est strict lorsque l’inégalité est stricte pour $x\ne x^*$. Les maxima locaux s’obtiennent en remplaçant $f$ par $-f$. Un extremum local est un minimum local ou un maximum local.

> **Théorème 75 · Règle de Fermat en dimension un**
>
> Soit $f:(a,b)\to\mathbb R$ dérivable en $x^*\in(a,b)$.
>
> \[
> x^*\text{ extremum local}\Longrightarrow f^{\prime}(x^*)=0.
> \]

> **Démonstration 39 · **
>
> Pour un minimum local, les quotients $(f(x^*+h)-f(x^*))/h$ sont positifs ou nuls pour $h>0$, et négatifs ou nuls pour $h<0$. Leur limite commune est donc $0$. Appliquer ce raisonnement à $-f$ pour un maximum.

> **Théorème 76 · Condition nécessaire du premier ordre**
>
> Soient $f:S\to\mathbb R$ et $x^*\in\operatorname{int}S$. Si $x^*$ est un extremum local et si toutes les dérivées partielles de $f$ existent en $x^*$, alors
>
> \[
> \nabla f(x^*)=0.
> \]

> **Démonstration 40 · **
>
> Pour chaque $i$, la restriction $t\mapsto f(x^*+te_i)$ est définie autour de $0$, dérivable en $0$, et y possède un extremum local. Fermat donne $\partial_i f(x^*)=0$.

> **Définition 47 · Point critique**
>
> Soit $f$ différentiable au voisinage de $x^*\in\operatorname{int}S$.
>
> \[
> x^*\text{ point critique ou stationnaire}\iff\nabla f(x^*)=0.
> \]

**Attention** Un point critique peut ne pas être un extremum : $x^3$ en $0$, ou $x^2-y^2$ en $(0,0)$. Au bord d’une contrainte, un minimum peut avoir un gradient non nul : $f(x)=x$ sur $[0,1]$ minimise en $0$, mais $f^{\prime}(0)=1$.

> **Théorème 77 · Conditions nécessaires du second ordre**
>
> Soient $U\subset\mathbb R^n$ ouvert, $f\in C^2(U)$ et $x^*\in U$.
>
> \[
> \begin{aligned}x^*\text{ minimum local}&\Longrightarrow\nabla f(x^*)=0,\quad\nabla^2f(x^*)\succeq0,\\x^*\text{ maximum local}&\Longrightarrow\nabla f(x^*)=0,\quad\nabla^2f(x^*)\preceq0.\end{aligned}
> \]

> **Démonstration 41 · **
>
> Le gradient est nul par Fermat. Pour une direction $d$, Taylor donne
>
> \[
> 0\leq f(x^*+td)-f(x^*)=\tfrac12t^2d^T\nabla^2f(x^*)d+o(t^2).
> \]
>
> Diviser par $t^2/2$ et faire tendre $t$ vers $0$. Le cas du maximum se traite avec $-f$.

> **Théorème 78 · Conditions suffisantes du second ordre**
>
> Soient $U$ ouvert, $f\in C^2(U)$ et $x^*\in U$ avec $\nabla f(x^*)=0$.
>
> \[
> \begin{aligned}\nabla^2f(x^*)\succ0&\Longrightarrow x^*\text{ minimum local strict},\\\nabla^2f(x^*)\prec0&\Longrightarrow x^*\text{ maximum local strict}.\end{aligned}
> \]

> **Démonstration 42 · **
>
> Si $\lambda=\lambda_{\min}(\nabla^2f(x^*))>0$, Taylor donne
>
> \[
> f(x^*+h)-f(x^*)\geq\tfrac\lambda2\|h\|^2+o(\|h\|^2)\geq\tfrac\lambda4\|h\|^2>0
> \]
>
> pour $h\ne0$ assez petit. Pour le maximum, remplacer $f$ par $-f$.

> **Théorème 79 · Optimalité globale par une hessienne positive**
>
> Soit $f\in C^2(\mathbb R^n)$ telle que $\nabla^2f(x)\succeq0$ pour tout $x$.
>
> \[
> \nabla f(x^*)=0\Longrightarrow x^*\in\operatorname*{argmin}_{\mathbb R^n}f.
> \]
>
> La hessienne est positive en tout point, pas seulement en $x^*$. Cela équivaut à la convexité de $f$.

> **Définition 48 · Point selle**
>
> Soient $f\in C^1(U)$, $U$ ouvert, et $x^*\in U$ critique. Le point $x^*$ est un point selle lorsqu’il n’est ni minimum local ni maximum local.

> **Théorème 80 · Hessienne indéfinie et point selle**
>
> Soient $f\in C^2(U)$, $U$ ouvert, et $\nabla f(x^*)=0$.
>
> \[
> \nabla^2f(x^*)\text{ indéfinie}\Longrightarrow x^*\text{ point selle}.
> \]

> **Démonstration 43 · **
>
> Choisir des directions $d_+,d_-$ donnant des formes quadratiques strictement positive et strictement négative. Taylor montre que, pour $t\ne0$ petit, $f(x^*+td_+)>f(x^*)$ et $f(x^*+td_-)<f(x^*)$. Aucun extremum local n’est possible.

**Attention** Une hessienne semi-définie singulière ne permet pas de conclure en général. Les fonctions $x^4$, $0$ et $x^3$ ont toutes dérivée et dérivée seconde nulles en $0$, avec trois comportements différents.

**Exemple** Pour $f(x,y)=(x^2+y^2-1)^2+(y^2-1)^2$, les points critiques sont $(0,0)$, $(\pm1,0)$ et $(0,\pm1)$. Leurs hessiennes sont respectivement $\operatorname{diag}(-4,-8)$, $\operatorname{diag}(8,-4)$ et $\operatorname{diag}(0,16)$. Les deux derniers points $(0,\pm1)$ sont des minima globaux car $f\geq0$ et y vaut $0$; cette conclusion ne vient pas du seul signe de leur hessienne.

### 4.2 · Existence d’un minimiseur

> **Définition 49 · Coercivité**
>
> Soit $f:\mathbb R^n\to\mathbb R\cup\{+\infty\}$.
>
> \[
> f\text{ coercive}\iff\lim_{\|x\|\to\infty}f(x)=+\infty.
> \]
>
> \[
> \forall M\in\mathbb R,\ \exists R>0,\quad\|x\|>R\Longrightarrow f(x)>M.
> \]

**Exemple** Les fonctions $\|x\|$ et $\|x-a\|^2$ sont coercives. Si $A\succ0$,

\[
\tfrac12x^TAx-b^Tx\geq\tfrac12\lambda_{\min}(A)\|x\|^2-\|b\|\|x\|\longrightarrow+\infty.
\]

En revanche, $e^x$ sur $\mathbb R$ et $(x,y)\mapsto x^2$ sur $\mathbb R^2$ ne sont pas coercives.

> **Théorème 81 · Minimum d’une fonction continue et coercive**
>
> Soient $f:\mathbb R^n\to\mathbb R$ continue et coercive, et $S\subset\mathbb R^n$ fermé non vide. Alors $f$ atteint un minimum global sur $S$.

> **Démonstration 44 · **
>
> Fixons $x_0\in S$. La coercivité fournit $R$ tel que $f(x)>f(x_0)$ pour $\|x\|>R$. Le minimum sur $S$ se ramène donc au compact non vide $S\cap B(0,R)$, où Weierstrass s’applique.

> **Théorème 82 · Minimum d’une fonction propre, sci et coercive**
>
> Soit $f:\mathbb R^n\to\mathbb R\cup\{+\infty\}$ propre, sci et coercive. Alors
>
> \[
> \exists x^*\in\operatorname{dom}f,\quad f(x^*)=\min_{x\in\mathbb R^n}f(x)\in\mathbb R.
> \]

> **Démonstration 45 · **
>
> Une suite minimisante peut être choisie dans un sous-niveau fini de $f$. La coercivité la rend bornée; une sous-suite converge vers $x^*$. La semi-continuité inférieure donne
>
> \[
> f(x^*)\leq\liminf_j f(x^{k_j})=\inf f\leq f(x^*).
> \]
>
> L’égalité s’ensuit. Comme $f$ est propre, cette valeur n’est pas $-\infty$; elle est finie puisque le domaine est non vide.

### 4.3 · Optimisation convexe et stationnarité

> **Définition 50 · Problème convexe**
>
> Le problème $\min_{x\in C}f(x)$ est convexe lorsque $C\subset\mathbb R^n$ est convexe et $f:C\to\mathbb R$ est convexe.

**Exemple** Les contraintes $Ax=b$ et $h_i(x)\leq0$ avec $h_i$ convexes définissent un ensemble admissible convexe. Une égalité portant sur une fonction convexe ne suffit pas : $\|x\|^2=1$ décrit une sphère non convexe.

> **Théorème 83 · Un minimum local convexe est global**
>
> Soient $C$ convexe, $f:C\to\mathbb R$ convexe et $x^*\in C$.
>
> \[
> x^*\text{ minimum local sur }C\Longrightarrow x^*\text{ minimum global sur }C.
> \]

> **Démonstration 46 · **
>
> Si $f(y)<f(x^*)$ pour un $y\in C$, alors, pour tout $0<t<1$,
>
> \[
> f((1-t)x^*+ty)\leq(1-t)f(x^*)+tf(y)<f(x^*).
> \]
>
> Ces points appartiennent à $C$ et se rapprochent de $x^*$ lorsque $t\downarrow0$, ce qui contredit la minimalité locale.

> **Théorème 84 · Ensemble des minimiseurs et unicité**
>
> Soient $C$ convexe et $f:C\to\mathbb R$ convexe. Alors $S=\operatorname*{argmin}_C f$ est convexe. Si $f$ est strictement convexe,
>
> \[
> \#S\leq1.
> \]

> **Démonstration 47 · **
>
> Deux minimiseurs de valeur $m$ ont des combinaisons convexes de valeur au plus $m$, donc exactement $m$. S’ils étaient distincts et $f$ strictement convexe, leur milieu aurait une valeur strictement inférieure à $m$, contradiction.

**Attention** La stricte convexité assure au plus un minimiseur; elle n’en assure pas l’existence. La fonction $e^x$ est strictement convexe sur $\mathbb R$ et n’a pas de minimiseur.

> **Théorème 85 · Existence et unicité sous convexité forte**
>
> Soient $f\in C^1(\mathbb R^n)$ $\mu$-fortement convexe avec $\mu>0$, et $C\subset\mathbb R^n$ convexe fermé non vide. Alors $\min_C f$ possède une unique solution.

> **Démonstration 48 · **
>
> La minoration quadratique
>
> \[
> f(x)\geq f(0)-\|\nabla f(0)\|\|x\|+\tfrac\mu2\|x\|^2
> \]
>
> donne la coercivité. La continuité et la fermeture donnent l’existence; la stricte convexité donne l’unicité.

**Exemple** Pour $A\succ0$, minimiser $\tfrac12x^TAx-b^Tx$ sur $\mathbb R^n$ revient à résoudre $Ax=b$, donc $x^*=A^{-1}b$. Pour $M\in\mathbb R^{m\times n}$, les minimiseurs de $\tfrac12\|Mx-y\|^2$ vérifient

\[
M^TMx=M^Ty.
\]

Ils existent, car il s’agit de projeter $y$ sur le sous-espace fermé $\operatorname{Im}M$. Si $\operatorname{rang}M=n$, le minimiseur est unique : $(M^TM)^{-1}M^Ty$.

> **Définition 51 · Stationnarité avec contrainte convexe**
>
> Soient $C\subset\mathbb R^n$ convexe fermé non vide et $f$ de classe $C^1$ sur un ouvert contenant $C$.
>
> \[
> x^*\in C\text{ stationnaire}\iff\forall y\in C,\quad\langle\nabla f(x^*),y-x^*\rangle\geq0.
> \]
>
> Aucune direction vers un autre point admissible ne fait décroître $f$ au premier ordre. Si $x^*\in\operatorname{int}C$, cette condition équivaut à $\nabla f(x^*)=0$.

> **Théorème 86 · Optimalité sur un convexe**
>
> Soient $C\subset\mathbb R^n$ convexe fermé non vide, $f\in C^1(U)$ sur un ouvert $U\supset C$, et $x^*\in C$. Un minimum local est stationnaire. Si $f$ est convexe sur $C$,
>
> \[
> x^*\in\operatorname*{argmin}_C f\iff\forall y\in C,\quad\langle\nabla f(x^*),y-x^*\rangle\geq0.
> \]

> **Démonstration 49 · **
>
> Pour un minimum local, $x^*+t(y-x^*)\in C$ et le quotient $[f(x^*+t(y-x^*))-f(x^*)]/t$ est positif ou nul pour $t>0$ petit. Passer à la limite donne la stationnarité. Si $f$ est convexe, l’inégalité du premier ordre le long du segment donne $f(y)\geq f(x^*)+\langle\nabla f(x^*),y-x^*\rangle\geq f(x^*)$.

**Exemple** Pour $f(x)=(x-2)^2$ sur $[0,1]$, le minimum est $x^*=1$, bien que $f^{\prime}(1)=-2\ne0$ : $-2(y-1)\geq0$ pour tout $y\in[0,1]$. Pour $\tfrac12\|x-a\|^2$ sur $\mathbb R_+^n$, la solution est $x_i^*=\max(a_i,0)$.

### 4.4 · Régularité et estimations quantitatives

> **Définition 52 · Gradient lipschitzien et fonction L-régulière**
>
> Soient $f\in C^1(\mathbb R^n)$ et $L>0$.
>
> \[
> f\text{ $L$-régulière}\iff\forall x,y\in\mathbb R^n,\quad\|\nabla f(x)-\nabla f(y)\|\leq L\|x-y\|.
> \]
>
> Pour $f\in C^2(\mathbb R^n)$, la condition $\|\nabla^2f(x)\|_2\leq L$ pour tout $x$ suffit.

**Exemple** On note $C_L^{1,1}(\mathbb R^n)$ la classe des fonctions $L$-régulières, $F_L^{1,1}$ celles qui sont aussi convexes et $S_{\mu,L}^{1,1}$ celles qui sont $\mu$-fortement convexes. Pour $f(x)=\tfrac12x^TAx-b^Tx$ avec $A\succ0$, on peut prendre $\mu=\lambda_{\min}(A)$ et $L=\lambda_{\max}(A)$.

> **Théorème 87 · Lemme de descente**
>
> Soit $f:\mathbb R^n\to\mathbb R$ $L$-régulière.
>
> \[
> f(y)\leq f(x)+\langle\nabla f(x),y-x\rangle+\tfrac L2\|y-x\|^2\quad\forall x,y.
> \]

> **Démonstration 50 · **
>
> Posons $h=y-x$. Taylor et Cauchy–Schwarz donnent
>
> \[
> \begin{aligned}f(y)-f(x)-\langle\nabla f(x),h\rangle&=\int_0^1\langle\nabla f(x+th)-\nabla f(x),h\rangle\,dt\\&\leq\int_0^1 Lt\|h\|^2\,dt=\tfrac L2\|h\|^2.\end{aligned}
> \]

**Exemple** Si $f$ est à la fois $\mu$-fortement convexe et $L$-régulière, $0<\mu\leq L$ et son conditionnement est $\kappa=L/\mu$. En chaque point, $f$ est encadrée par une minoration quadratique de courbure $\mu$ et une majoration quadratique de courbure $L$.

> **Théorème 88 · Erreur en valeur, erreur en position et gradient**
>
> Soit $f\in C^1(\mathbb R^n)$ $\mu$-fortement convexe et $L$-régulière. Soient $x^*$ son unique minimiseur sur $\mathbb R^n$ et $f^*=f(x^*)$. Pour tout $x\in\mathbb R^n$,
>
> \[
> \frac\mu2\|x-x^*\|^2\leq f(x)-f^*\leq\frac L2\|x-x^*\|^2,
> \]
>
> \[
> \frac1{2L}\|\nabla f(x)\|^2\leq f(x)-f^*\leq\frac1{2\mu}\|\nabla f(x)\|^2,
> \]
>
> \[
> \|x-x^*\|\leq\frac1\mu\|\nabla f(x)\|.
> \]

> **Démonstration 51 · **
>
> Les bornes en position s’obtiennent par les minorations et majorations quadratiques en $x^*$, où $\nabla f(x^*)=0$. Pour la borne supérieure en gradient, minimiser la minoration quadratique en $y$ :
>
> \[
> f(y)\geq f(x)+\langle\nabla f(x),y-x\rangle+\tfrac\mu2\|y-x\|^2\geq f(x)-\tfrac1{2\mu}\|\nabla f(x)\|^2.
> \]
>
> Puis prendre $y=x^*$. Pour la borne inférieure, le lemme de descente en $y=x-\nabla f(x)/L$ donne $f^*\leq f(y)\leq f(x)-\|\nabla f(x)\|^2/(2L)$. Enfin, la forte monotonie du gradient et Cauchy–Schwarz donnent
>
> \[
> \mu\|x-x^*\|^2\leq\langle\nabla f(x),x-x^*\rangle\leq\|\nabla f(x)\|\|x-x^*\|.
> \]
>
> Diviser si $x\ne x^*$; le cas $x=x^*$ est immédiat.

**Exemple** Sous les mêmes hypothèses, un critère $\|\nabla f(x)\|\leq\varepsilon$ garantit

\[
f(x)-f^*\leq\frac{\varepsilon^2}{2\mu},\qquad\|x-x^*\|\leq\frac\varepsilon\mu.
\]

Ces garanties portent sur le problème sans contraintes. Au bord d’un ensemble admissible, un minimiseur peut avoir un gradient non nul.

### 4.5 · Solutions des problèmes linéaires

> **Théorème 89 · La face des solutions optimales**
>
> Soient $C\subset\mathbb R^n$ convexe compact non vide, $c\in\mathbb R^n$ et $S=\operatorname*{argmin}_{x\in C}\langle c,x\rangle$. Alors $S$ est convexe compact non vide et
>
> \[
> \operatorname{ext}(S)=\operatorname{ext}(C)\cap S,\qquad S=\operatorname{Conv}(\operatorname{ext}(C)\cap S).
> \]

> **Démonstration 52 · **
>
> L’ensemble $S$ est l’intersection de $C$ avec l’hyperplan de valeur optimale. Si un point de $S$ est le milieu de $y,z\in C$, la moyenne de leurs valeurs vaut la valeur minimale; leurs deux valeurs sont donc minimales, et $y,z\in S$. Les points extrémaux de $S$ sont ainsi exactement les points extrémaux optimaux de $C$. Appliquer Minkowski à $S$.

**Exemple** Sur $[0,1]^2$, minimiser $x_1+x_2$ donne le sommet unique $(0,0)$. Minimiser $x_1$ donne toute l’arête $\{0\}\times[0,1]$, enveloppe convexe de ses deux sommets.

### 4.6 · Projection orthogonale

Dans cette section, $C\subset\mathbb R^n$ est un convexe fermé non vide.

> **Théorème 90 · Existence et unicité de la projection**
>
> Pour tout $x\in\mathbb R^n$, le problème
>
> \[
> \min_{y\in C}\|y-x\|^2
> \]
>
> possède une unique solution.

> **Démonstration 53 · **
>
> La fonction $y\mapsto\|y-x\|^2$ est continue et coercive, donc le minimum existe sur le fermé non vide $C$. Sa stricte convexité et la convexité de $C$ donnent l’unicité.

> **Définition 53 · Projecteur orthogonal**
>
> Le projecteur sur $C$ est l’application $P_C:\mathbb R^n\to C$ définie par
>
> \[
> P_C(x)=\operatorname*{argmin}_{y\in C}\|y-x\|^2.
> \]
>
> Ici, on identifie l’ensemble singleton des minimiseurs à son unique élément. On a $d_C(x)=\|x-P_C(x)\|$ et $P_C(x)=x\iff x\in C$.

> **Théorème 91 · Caractérisation de la projection**
>
> Soient $x\in\mathbb R^n$ et $z\in C$.
>
> \[
> z=P_C(x)\iff\forall y\in C,\quad\langle x-z,y-z\rangle\leq0.
> \]

> **Démonstration 54 · **
>
> Appliquer la condition d’optimalité convexe à $\varphi(y)=\|y-x\|^2$, de gradient $\nabla\varphi(z)=2(z-x)$. On obtient $\langle z-x,y-z\rangle\geq0$, soit l’inégalité annoncée.

![Projection d’un point extérieur sur le disque unité : le produit scalaire entre x-z et y-z est négatif, et la tangente sépare x du disque.](<figures/cours-projection.svg>)

**Attention** Sans fermeture, la projection peut ne pas exister : projeter $-1$ sur $(0,1]$. Sans convexité, elle peut ne pas être unique : projeter $0$ sur $\{-1,1\}$.

**Exemple** Pour un pavé $C=\prod_i[a_i,b_i]$,

\[
(P_C(x))_i=\min\{\max\{x_i,a_i\},b_i\}.
\]

Pour une boule $B(c,r)$,

\[
P_{B(c,r)}(x)=\begin{cases}x&\|x-c\|\leq r,\\c+r\dfrac{x-c}{\|x-c\|}&\|x-c\|>r.\end{cases}
\]

Pour $u\ne0$, $H=\{y:u^Ty=\beta\}$ et $H_-=\{y:u^Ty\leq\beta\}$,

\[
P_H(x)=x-\frac{u^Tx-\beta}{\|u\|^2}u,\qquad P_{H_-}(x)=x-\frac{\max\{u^Tx-\beta,0\}}{\|u\|^2}u.
\]

> **Théorème 92 · Cocoercivité et non-expansivité**
>
> Pour tous $x,y\in\mathbb R^n$,
>
> \[
> \|P_C(x)-P_C(y)\|^2\leq\langle P_C(x)-P_C(y),x-y\rangle.
> \]
>
> En particulier, $P_C$ est monotone et $1$-lipschitzien :
>
> \[
> \langle P_C(x)-P_C(y),x-y\rangle\geq0,\qquad\|P_C(x)-P_C(y)\|\leq\|x-y\|.
> \]

> **Démonstration 55 · **
>
> Posons $p=P_C(x)$ et $q=P_C(y)$. La caractérisation de la projection donne
>
> \[
> \langle x-p,q-p\rangle\leq0,\qquad\langle y-q,p-q\rangle\leq0.
> \]
>
> Sommer puis réorganiser donne $\|p-q\|^2\leq\langle p-q,x-y\rangle$. Cauchy–Schwarz donne la non-expansivité après division par $\|p-q\|$ si $p\ne q$; sinon elle est immédiate.

### 4.7 · Vers le gradient projeté

> **Théorème 93 · Stationnarité comme équation de point fixe**
>
> Soient $C\subset\mathbb R^n$ convexe fermé non vide, $f\in C^1(U)$ sur un ouvert $U\supset C$, $\tau>0$ et $x^*\in C$.
>
> \[
> x^*\text{ stationnaire sur }C\iff x^*=P_C\bigl(x^*-\tau\nabla f(x^*)\bigr).
> \]
>
> Si $f$ est convexe sur $C$, ces points fixes sont exactement les minimiseurs de $f$ sur $C$.

> **Démonstration 56 · **
>
> La caractérisation de la projection transforme le point fixe en $\langle-\tau\nabla f(x^*),y-x^*\rangle\leq0$ pour tout $y\in C$. Diviser par $\tau>0$ donne exactement la stationnarité.

> **Algorithme 1 · Itération du gradient projeté**
>
> Données : un convexe fermé non vide $C$, une fonction $f\in C^1(U)$ sur $U\supset C$, un point initial $x^0\in C$ et un pas $\tau>0$. Répéter
>
> \[
> \begin{aligned}z^k&=x^k-\tau\nabla f(x^k)&&\text{pas de gradient},\\x^{k+1}&=P_C(z^k)&&\text{retour dans }C.\end{aligned}
> \]
>
> Chaque itéré appartient à $C$. Pour $C=\mathbb R^n$, on retrouve $x^{k+1}=x^k-\tau\nabla f(x^k)$. La récurrence seule ne garantit pas la convergence; le choix du pas et son analyse nécessitent des hypothèses supplémentaires.

![Gradient projeté sur C=[0,1\] pour f(x)=(x-2)²/2 : x⁰=0,3, pas τ=1, z⁰=2, puis x¹=P_C(z⁰)=1.](<figures/cours-projected-step.svg>)
