# BACO · TD 1 · Calcul différentiel et matrices

### 1 · Calcul différentiel

Rappels du chapitre 1, § 1.3. On identifie les vecteurs de $\mathbb R^n$ à des vecteurs colonnes.

> **Définition 1 · Différentielle**
>
> Soient $U\subset\mathbb R^n$ un ouvert, $f:U\to\mathbb R^p$ et $x\in U$.
>
> \[
> f\text{ différentiable en }x\iff\exists L\in\mathcal L(\mathbb R^n,\mathbb R^p),\quad f(x+h)=f(x)+Lh+o(\|h\|).
> \]
>
> La limite est prise lorsque $h\to0$. L’application linéaire $L$ est unique et se note $Df(x)$.

> **Définition 2 · Jacobienne et gradient**
>
> Lorsque les dérivées partielles existent, $J_f(x)\in\mathbb R^{p\times n}$ est la matrice des dérivées partielles. Si $p=1$, le gradient est un vecteur colonne.
>
> \[
> J_f(x)=\left(\frac{\partial f_i}{\partial x_j}(x)\right)_{i,j},\qquad \nabla f(x)=J_f(x)^T\quad(p=1).
> \]

> **Théorème 1 · Expression de la différentielle**
>
> Si $f$ est différentiable en $x$, alors, pour tout $h\in\mathbb R^n$,
>
> \[
> Df(x)(h)=J_f(x)h,\qquad Df(x)(h)=\nabla f(x)^T h\quad(p=1).
> \]

> **Méthode 1 · Identifier la partie linéaire**
>
> Soit $h\in\mathbb R^n$. Développer $f(x+h)-f(x)$, isoler les termes linéaires en $h$ et montrer que le reste est $o(\|h\|)$. Pour une fonction scalaire, écrire cette partie sous la forme $v^Th$ : alors $\nabla f(x)=v$.

> **Théorème 2 · Dérivation des fonctions composées**
>
> Soient $U\subset\mathbb R^n$, $V\subset\mathbb R^m$ deux ouverts, $u:U\to V$ et $f:V\to\mathbb R^p$ de classe $C^1$. Alors $f\circ u$ est de classe $C^1$ et
>
> \[
> J_{f\circ u}(x)=J_f(u(x))J_u(x).
> \]

Notation : $S^n$ désigne l’ensemble des matrices symétriques réelles d’ordre $n$ et $S^n_{++}$ celles qui vérifient $v^TXv>0$ pour tout $v\ne0$.

#### 1.1 · Exercice 1

Calculer $\nabla f$ (ou $J_f$ si $f$ est vectorielle) des fonctions suivantes:

**(1)** $f:x\in\mathbb R^n\mapsto u^Tx$.

**(2)** $f:x\in\mathbb R^n\mapsto Ax+b\in\mathbb R^m$ avec $A\in\mathbb R^{m\times n}, b\in\mathbb R^m$.

**(3)** $f:x\in\mathbb R^n\mapsto\frac12(x^TAx)+b^Tx+c$, avec $A\in\mathbb R^{n\times n}, b\in\mathbb R^n$ et $c\in\mathbb R$. Même question pour $A\in S^n$.

**(4)** $f:\mathbb R^n\mapsto\|Ax-b\|_2^2$.

**(5)** $f(x)=\|x\|_2$.

**(6)** $f(x)=\log\left(\sum_{i=1}^m\exp(a_i^Tx+b_i)\right)$, avec $a_1,\cdots,a_m\in\mathbb R^n, b_1,\cdots,b_m\in\mathbb R$.

**(7)** $f(X)=\log\det(X)$ avec $X\in S^n_{++}$.

> **Démonstration 1 · Correction de l’exercice 1**
>
> **(1) Application linéaire**
>
> Soient $x,h\in\mathbb R^n$. Pour identifier le différentiel, calculons
>
> \[
> f(x+h)-f(x)=u^T(x+h)-u^Tx=u^Th.
> \]
>
> Le reste est nul. D’après la définition, $Df(x)(h)=u^Th$. Par identification avec $\nabla f(x)^Th$ pour tout $h$, on obtient $\boxed{\nabla f(x)=u}$.
>
> **(2) Application affine**
>
> Soient $x,h\in\mathbb R^n$. On applique le même principe :
>
> \[
> f(x+h)-f(x)=A(x+h)+b-(Ax+b)=Ah.
> \]
>
> Le reste est nul, donc $Df(x)(h)=Ah$. Comme $Df(x)(h)=J_f(x)h$ pour tout $h$, $\boxed{J_f(x)=A}$.
>
> **(3) Fonction quadratique**
>
> Soient $x,h\in\mathbb R^n$. Pour isoler la partie linéaire en $h$, développons :
>
> \[
> \begin{aligned}f(x+h)-f(x)&=\tfrac12(x^TAh+h^TAx+h^TAh)+b^Th\\&=\left[\tfrac12(A+A^T)x+b\right]^Th+\tfrac12h^TAh&&\text{Transposition des scalaires}.\end{aligned}
> \]
>
> Comme $|h^TAh|\leq\|A\|_2\|h\|_2^2=o(\|h\|_2)$, où $\|A\|_2$ est la norme d’opérateur, le dernier terme est négligeable. Par identification avec $Df(x)(h)=\nabla f(x)^Th$,
>
> \[
> \boxed{\nabla f(x)=\tfrac12(A+A^T)x+b.}
> \]
>
> Si $A\in S^n$, alors $A^T=A$, d’où $\boxed{\nabla f(x)=Ax+b}$.
>
> **(4) Norme au carré**
>
> Soient $x,h\in\mathbb R^n$. Pour faire apparaître la partie linéaire, écrivons la norme au carré comme un produit scalaire :
>
> \[
> \begin{aligned}f(x+h)-f(x)&=\|(Ax-b)+Ah\|_2^2-\|Ax-b\|_2^2\\&=2(Ax-b)^TAh+\|Ah\|_2^2&&\text{Développement}\\&=[2A^T(Ax-b)]^Th+\|Ah\|_2^2&&\text{Transposition}.\end{aligned}
> \]
>
> Comme $\|Ah\|_2^2\leq\|A\|_2^2\|h\|_2^2=o(\|h\|_2)$, on identifie $\boxed{\nabla f(x)=2A^T(Ax-b)}$.
>
> **(5) Norme euclidienne**
>
> Soit $x\ne0$. Posons $q(x)=x^Tx$ et $r(t)=\sqrt t$ pour $t>0$. On a $f=r\circ q$ hors de $0$. D’après la question (3), $\nabla q(x)=2x$. Par composition,
>
> \[
> \begin{aligned}\nabla f(x)&=r^{\prime}(q(x))\nabla q(x)&&\text{Règle de chaîne}\\&=\frac{2x}{2\sqrt{x^Tx}}=\boxed{\frac{x}{\|x\|_2}}.\end{aligned}
> \]
>
> En $0$, soit $e_1$ le premier vecteur de la base canonique. On a
>
> \[
> \frac{f(te_1)-f(0)}{t}=\frac{|t|}{t}.
> \]
>
> Les limites à droite et à gauche valent respectivement $1$ et $-1$. La dérivée partielle selon $x_1$ n’existe pas. Ainsi $f$ n’est pas différentiable en $0$.
>
> **(6) Log-sum-exp**
>
> Posons $s(x)=\sum_{i=1}^m\exp(a_i^Tx+b_i)>0$. Comme $f=\log\circ s$, il suffit de calculer $\nabla s(x)$, puis de diviser par $s(x)$. Par la règle de chaîne et la question (1),
>
> \[
> \nabla s(x)=\sum_{i=1}^m\exp(a_i^Tx+b_i)a_i.
> \]
>
> \[
> \begin{aligned}\nabla f(x)&=\frac{\nabla s(x)}{s(x)}&&\text{Dérivée de }\log\\&=\boxed{\frac{\sum_{i=1}^m\exp(a_i^Tx+b_i)a_i}{\sum_{i=1}^m\exp(a_i^Tx+b_i)}}.\end{aligned}
> \]
>
> **(7) Logarithme du déterminant**
>
> On travaille dans $S^n$ muni du produit scalaire de Frobenius $\langle U,V\rangle_F=\mathrm{tr}(U^TV)$, de norme associée $\|\cdot\|_F$. Soient $X\in S^n_{++}$ et $H\in S^n$ suffisamment petit pour que $X+H\in S^n_{++}$.
>
> Pour identifier la partie linéaire en $H$, ramenons le déterminant à un développement autour de $I_n$. Comme $X$ est inversible, $\det(X+H)=\det(X)\det(I_n+X^{-1}H)$. Posons $K=X^{-1}H$.
>
> Par multilinéarité du déterminant en ses colonnes, si $K=(k_{ij})$, le terme constant de $\det(I_n+K)$ vaut $1$ et les termes de degré un sont les $k_{ii}$. Tous les autres termes sont de degré au moins deux. Ainsi
>
> \[
> \det(I_n+K)=1+\mathrm{tr}(K)+O(\|K\|_F^2).
> \]
>
> Comme $\|K\|_F=O(\|H\|_F)$ et $\log(1+t)=t+o(|t|)$, on obtient
>
> \[
> \begin{aligned} f(X+H)-f(X)&=\log\det(I_n+X^{-1}H)\\&=\log\bigl(1+\mathrm{tr}(X^{-1}H)+O(\|H\|_F^2)\bigr)\\&=\mathrm{tr}(X^{-1}H)+o(\|H\|_F).\end{aligned}
> \]
>
> D’après la définition, $Df(X)(H)=\mathrm{tr}(X^{-1}H)$. Puisque $X^{-1}$ est symétrique, cette expression vaut $\langle X^{-1},H\rangle_F$. Par identification dans le produit scalaire de Frobenius, $\boxed{\nabla f(X)=X^{-1}}$.

#### 1.2 · Exercice 2

Soit $f:\mathbb R^2\to\mathbb R$ une fonction de classe $C^1$ et $g:\mathbb R^2\to\mathbb R$ définie par

\[
g(x,y)=f(x+y,x^2+y^2).
\]

Exprimer les dérivées partielles de $g$ en $(1,2)$ en fonction de celles de $f$.

> **Démonstration 2 · Correction de l’exercice 2**
>
> Posons $u(x,y)=(x+y,x^2+y^2)$, de sorte que $g=f\circ u$. D’après la règle de chaîne, les fonctions étant de classe $C^1$,
>
> \[
> J_g(x,y)=J_f(u(x,y))J_u(x,y).
> \]
>
> Pour évaluer cette identité en $(1,2)$, calculons $u(1,2)=(3,5)$ et
>
> \[
> J_u(x,y)=\begin{pmatrix}1&1\\2x&2y\end{pmatrix}.
> \]
>
> D’où
>
> \[
> \begin{aligned}J_g(1,2)&=J_f(3,5)\begin{pmatrix}1&1\\2&4\end{pmatrix}\\&=\begin{pmatrix}\partial_1 f(3,5)&\partial_2 f(3,5)\end{pmatrix}\begin{pmatrix}1&1\\2&4\end{pmatrix}.\end{aligned}
> \]
>
> En lisant les deux composantes de cette matrice ligne :
>
> \[
> \boxed{\begin{aligned}\partial_x g(1,2)&=\partial_1 f(3,5)+2\partial_2 f(3,5),\\\partial_y g(1,2)&=\partial_1 f(3,5)+4\partial_2 f(3,5).\end{aligned}}
> \]

### 2 · Matrices symétriques

Rappels du chapitre 1, § 1.5 et § 1.6.

> **Définition 3 · Classification des matrices symétriques**
>
> Soit $A\in S^n=\{M\in\mathbb R^{n\times n}:M^T=M\}$.
>
> \[
> \begin{aligned}A\in S^n_+&\iff\forall x\in\mathbb R^n,\quad x^TAx\geq0,\\A\in S^n_{++}&\iff\forall x\ne0,\quad x^TAx>0,\\A\in S^n_-&\iff\forall x\in\mathbb R^n,\quad x^TAx\leq0,\\A\in S^n_{--}&\iff\forall x\ne0,\quad x^TAx<0,\\A\in S^n_{\pm}&\iff\exists x,y\in\mathbb R^n,\quad x^TAx<0<y^TAy.\end{aligned}
> \]
>
> Les classes semi-définies incluent les classes définies correspondantes.

![Sur le cercle unité, deux formes quadratiques donnent des signes différents : l’une est toujours positive, l’autre change de signe. Exemple ajouté.](<figures/td1-signs.svg>)

> **Théorème 3 · Critère spectral**
>
> Soit $A\in S^n$, de plus petite valeur propre $\lambda_{\min}$ et de plus grande valeur propre $\lambda_{\max}$.
>
> \[
> \begin{aligned}A\in S^n_{++}&\iff\lambda_{\min}>0,\\A\in S^n_+&\iff\lambda_{\min}\geq0,\\A\in S^n_{--}&\iff\lambda_{\max}<0,\\A\in S^n_-&\iff\lambda_{\max}\leq0,\\A\in S^n_{\pm}&\iff\lambda_{\min}<0<\lambda_{\max}.\end{aligned}
> \]

#### 2.1 · Exercice 3

**(1)** Soit $A\in S^n_{++}$. Peut-on dire que les composantes de $A$ sont positives ?

**(2)** Soit $A\in S^n_+$ (respectivement dans $S^n_{++}$). Montrer que les éléments diagonaux de $A$ sont positifs (respectivement strictement positifs).

**(3)** Soit $A\in S^n_-$ (respectivement dans $S^n_{--}$). Montrer que les éléments diagonaux de $A$ sont négatifs (respectivement strictement négatifs). Soit $A\in S^n$. Montrer que si $A$ possède des éléments diagonaux strictement négatifs et positifs, alors $A$ est non-définie.

> **Démonstration 3 · Correction de l’exercice 3**
>
> **(1) Contre-exemple**
>
> Pour construire une matrice définie positive, partons d’une forme quadratique strictement positive : $\|x\|_2^2$. Ajoutons un carré dont le développement comporte un terme croisé négatif, $(x_1-x_2)^2$. Soit $x\in\mathbb R^2$.
>
> \[
> \begin{aligned}\|x\|_2^2+(x_1-x_2)^2&=2x_1^2-2x_1x_2+2x_2^2\\&=x^T\begin{pmatrix}2&-1\\-1&2\end{pmatrix}x.\end{aligned}
> \]
>
> Notons $A$ cette matrice. Pour $x\ne0$, $x^TAx\geq\|x\|_2^2>0$. Donc $A\in S^2_{++}$, mais $a_{12}=-1<0$. Pour $n>2$, on peut compléter $A$ par un bloc $I_{n-2}$. La réponse est donc non dès $n\geq2$ ; pour $n=1$, elle est oui.
>
> **(2) Diagonale positive**
>
> Soit $A\in S^n_+$ et soit $i\in\{1,\ldots,n\}$. On note $e_i$ le $i$-ème vecteur de la base canonique. Par définition,
>
> \[
> a_{ii}=e_i^TAe_i\geq0.
> \]
>
> Si $A\in S^n_{++}$, comme $e_i\ne0$, on a $a_{ii}=e_i^TAe_i>0$. Le résultat vaut pour tout $i$.
>
> **(3) Diagonale négative et matrice indéfinie**
>
> Soit $A\in S^n_-$ et soit $i\in\{1,\ldots,n\}$. Alors $a_{ii}=e_i^TAe_i\leq0$. Si $A\in S^n_{--}$, comme $e_i\ne0$, on a $a_{ii}<0$.
>
> Soit maintenant $A\in S^n$ possédant des indices $i,j$ tels que $a_{ii}<0<a_{jj}$. On choisit $x=e_i$ et $y=e_j$. Alors
>
> \[
> x^TAx=a_{ii}<0<a_{jj}=y^TAy.
> \]
>
> Par définition, $A\in S^n_{\pm}$.

#### 2.2 · Exercice 4

**(1)** Soient $A,B\in S^n_+$. Montrer que $A+B\in S^n_+$.

**(2)** Soit $A\in\mathbb R^{n\times k}$ et posons $B=AA^T$. Montrer que $B\in S^n_+$. Montrer que $B\in S^n_{++}$ si et seulement si $\operatorname{rg}(A)=n$.

**(3)** Soient $A\in S^n$ et $B\in S^m$. Montrer que $A\in S^n_+$ et $B\in S^m_+$ si et seulement si

\[
\begin{pmatrix}A&0_{n\times m}\\0_{m\times n}&B\end{pmatrix}\in S^{n+m}_+.
\]

> **Démonstration 4 · Correction de l’exercice 4**
>
> **(1)** La matrice $A+B$ est symétrique. Soit $x\in\mathbb R^n$. Alors
>
> \[
> x^T(A+B)x=x^TAx+x^TBx\geq0\qquad\text{car }A,B\in S^n_+.
> \]
>
> Donc $A+B\in S^n_+$.
>
> **(2)** On a $B^T=B$. Soit $x\in\mathbb R^n$. Alors
>
> \[
> x^TBx=x^TAA^Tx=\|A^Tx\|_2^2\geq0.
> \]
>
> Ainsi $B\in S^n_+$. Pour la positivité stricte, la norme calculée doit être non nulle pour chaque $x\ne0$ :
>
> \[
> \begin{aligned}B\in S^n_{++}&\iff\forall x\in\mathbb R^n\setminus\{0\},\ A^Tx\ne0&&\text{Déf. et norme}\\&\iff\ker A^T=\{0\}&&\text{Injectivité}\\&\iff\operatorname{rg}(A^T)=n&&\text{Théorème du rang}\\&\iff\operatorname{rg}(A)=n.\end{aligned}
> \]
>
> **(3)** Notons $M$ la matrice par blocs. Pour $x\in\mathbb R^n$ et $y\in\mathbb R^m$,
>
> \[
> \begin{pmatrix}x\\y\end{pmatrix}^{T}M\begin{pmatrix}x\\y\end{pmatrix}=x^TAx+y^TBy.
> \]
>
> Si $A$ et $B$ sont semi-définies positives, le membre de droite est positif ou nul, donc $M\in S^{n+m}_+$. Réciproquement, si $M\in S^{n+m}_+$, prendre successivement $y=0$ puis $x=0$ donne $x^TAx\geq0$ pour tout $x$ et $y^TBy\geq0$ pour tout $y$.

### 3 · Normes et formes quadratiques

> **Théorème 4 · Décomposition spectrale**
>
> Soit $M\in S^n$. Il existe une matrice orthogonale $Q$ et des réels $\lambda_1,\ldots,\lambda_n$ tels que
>
> \[
> M=Q\operatorname{diag}(\lambda_1,\ldots,\lambda_n)Q^T,\qquad Q^TQ=QQ^T=I_n.
> \]
>
> Le changement de coordonnées $y=Q^Tx$ conserve la norme euclidienne.

> **Définition 4 · Norme**
>
> Soit $N:\mathbb R^n\to[0,+\infty)$. On dit que $N$ est une norme lorsque, pour tous $x,y\in\mathbb R^n$ et $a\in\mathbb R$,
>
> \[
> \begin{aligned}N(x)=0&\iff x=0,\\N(ax)&=|a|N(x),\\N(x+y)&\leq N(x)+N(y).\end{aligned}
> \]

#### 3.1 · Exercice 5

Soit $M\in S^n_{++}$. Montrer que $\|x\|_M=\sqrt{x^TMx}$ est une norme.

> **Démonstration 5 · Correction de l’exercice 5**
>
> D’après le théorème spectral, $M=QDQ^T$, où $Q$ est orthogonale et $D=\operatorname{diag}(\lambda_i)$ avec $\lambda_i>0$. Pour ramener $\|\cdot\|_M$ à la norme euclidienne, transformons la forme quadratique. Soit $x\in\mathbb R^n$.
>
> \[
> \begin{aligned}x^TMx&=(Q^Tx)^TD(Q^Tx)&&\text{Diagonalisation}\\&=(D^{1/2}Q^Tx)^T(D^{1/2}Q^Tx)&&D^{1/2}=\operatorname{diag}(\sqrt{\lambda_i})\\&=\|D^{1/2}Q^Tx\|_2^2.\end{aligned}
> \]
>
> Posons donc $R=D^{1/2}Q^T$. La matrice $R$ est inversible car toutes les $\lambda_i$ sont strictement positives. On a $\|x\|_M=\|Rx\|_2$. Soient $y\in\mathbb R^n$ et $a\in\mathbb R$.
>
> **Séparation.** La quantité $\|x\|_M$ est positive ou nulle et $\|x\|_M=0\iff Rx=0\iff x=0$ puisque $R$ est inversible.
>
> **Homogénéité.** Par linéarité de $R$, $\|ax\|_M=\|aRx\|_2=|a|\|x\|_M$.
>
> **Inégalité triangulaire.**
>
> \[
> \begin{aligned}\|x+y\|_M&=\|Rx+Ry\|_2&&\text{Linéarité}\\&\leq\|Rx\|_2+\|Ry\|_2&&\text{Inégalité triangulaire}\\&=\|x\|_M+\|y\|_M.\end{aligned}
> \]
>
> Ainsi $\|\cdot\|_M$ est une norme.

#### 3.2 · Exercice 6

Soit $A\in S^n_{++}$. On note $\lambda_{\min}$ et $\lambda_{\max}$ respectivement la plus petite et la plus grande valeur propre de $A$.

**(1)** Montrer que pour tout $x\in\mathbb R^n$, on a :

\[
\lambda_{\min}\|x\|_2^2\leq x^TAx\leq\lambda_{\max}\|x\|_2^2.
\]

**(2)** En déduire que pour tout $\alpha>0$, l’ensemble $C_\alpha=\{x\in\mathbb R^n:x^TAx\leq\alpha\}$ est borné.

> **Démonstration 6 · Correction de l’exercice 6**
>
> **(1)** D’après le théorème spectral, $A=Q\operatorname{diag}(\lambda_i)Q^T$ avec $Q$ orthogonale. Soit $x\in\mathbb R^n$ et posons $y=Q^Tx$. Comme $Q$ est orthogonale, $\|y\|_2=\|x\|_2$. Alors $x^TAx=\sum_{i=1}^n\lambda_i y_i^2$.
>
> \[
> \lambda_{\min}\|y\|_2^2\leq\sum_{i=1}^n\lambda_i y_i^2\leq\lambda_{\max}\|y\|_2^2\qquad y_i^2\geq0.
> \]
>
> D’où $\lambda_{\min}\|x\|_2^2\leq x^TAx\leq\lambda_{\max}\|x\|_2^2$.
>
> **(2)** Soient $\alpha>0$ et $x\in C_\alpha$. D’après (1), $\lambda_{\min}\|x\|_2^2\leq x^TAx\leq\alpha$. Comme $A\in S^n_{++}$, $\lambda_{\min}>0$. Ainsi
>
> \[
> \|x\|_2^2\leq\frac{\alpha}{\lambda_{\min}}\implies\|x\|_2\leq\sqrt{\frac{\alpha}{\lambda_{\min}}}.
> \]
>
> Donc $C_\alpha\subset B_f(0,\sqrt{\alpha/\lambda_{\min}})$ : $C_\alpha$ est borné.
