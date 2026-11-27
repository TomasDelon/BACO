# BACO · TD 5 · Rappels et corrections

### 1 · Inégalités spectrales

> **Théorème 1 · Décomposition dans une base propre**
>
> Soit $A\in S^n_{++}$, l’ensemble des matrices symétriques réelles définies positives. Il existe une base orthonormée $(u_i)_{i=1}^n$ telle que $Au_i=\lambda_i u_i$, avec $\lambda_1\ge\cdots\ge\lambda_n>0$. Si $x=\sum_i z_i u_i$,
>
> \[
> \begin{aligned}\|x\|^2&=\sum_i z_i^2,\\\langle Ax,x\rangle&=\sum_i\lambda_i z_i^2,\\\langle A^{-1}x,x\rangle&=\sum_i\frac{z_i^2}{\lambda_i}.\end{aligned}
> \]

> **Théorème 2 · Encadrement de Rayleigh**
>
> Soit $A\in S^n$, de valeurs propres extrêmes $\lambda_n\le\lambda_1$. Pour tout $x\in\mathbb R^n$,
>
> \[
> \lambda_n\|x\|^2\le\langle Ax,x\rangle\le\lambda_1\|x\|^2.
> \]

#### 1.1 · Exercice 1

Soit $A\in S^n_{++}$, de plus grande (resp. plus petite) valeur propre $\lambda_1$ (resp. $\lambda_n$). Montrer que, pour tout $x\in\mathbb R^n\setminus\{0\}$ :

**(1)** $\|x\|^4\le\langle Ax,x\rangle\langle A^{-1}x,x\rangle$,

**(2)** $\displaystyle\langle Ax,x\rangle\langle A^{-1}x,x\rangle\le\frac{\|x\|^4}{4}\left(\sqrt{\frac{\lambda_1}{\lambda_n}}+\sqrt{\frac{\lambda_n}{\lambda_1}}\right)^2$ (inégalité de Kantorovich).

Indication pour **(2)** : étudier $\varphi(t)=t+\lambda_1\lambda_n/t$ sur $[\lambda_n,\lambda_1]$.

> **Démonstration 1 · Correction de l’exercice 1**
>
> **(1)** D’après le théorème spectral, écrivons $x=\sum_i z_i u_i$ dans une base orthonormée de vecteurs propres de $A$. Alors $\|x\|^2=\sum_i z_i^2$, $\langle Ax,x\rangle=\sum_i\lambda_i z_i^2$ et $\langle A^{-1}x,x\rangle=\sum_i z_i^2/\lambda_i$.
>
> Pour faire apparaître ces deux dernières sommes dans Cauchy-Schwarz, écrivons $z_i^2=(\sqrt{\lambda_i}z_i)(z_i/\sqrt{\lambda_i})$, ce qui est possible puisque $\lambda_i>0$. Ainsi
>
> \[
> \begin{aligned}\|x\|^4&=\left(\sum_i\sqrt{\lambda_i}z_i\frac{z_i}{\sqrt{\lambda_i}}\right)^2\\&\leq\left(\sum_i\lambda_i z_i^2\right)\left(\sum_i\frac{z_i^2}{\lambda_i}\right)&&\text{Cauchy-Schwarz}\\&=\langle Ax,x\rangle\langle A^{-1}x,x\rangle.\end{aligned}
> \]
>
> **(2)** Posons $M=\lambda_1$ et $m=\lambda_n>0$. Suivons l’indication : soit $t\in[m,M]$ et $\varphi(t)=t+Mm/t$. Les deux facteurs $t-m$ et $M-t$ sont positifs ou nuls. D’où
>
> \[
> \begin{aligned}(t-m)(M-t)\geq0&\iff t^2-(M+m)t+Mm\leq0\\&\iff t+\frac{Mm}{t}\leq M+m&&t>0.\end{aligned}
> \]
>
> La borne est atteinte pour $t=m$ et $t=M$. Pour retrouver les produits scalaires de (1), appliquons cette inégalité à chaque $\lambda_i$, multiplions par $z_i^2\geq0$ et sommons :
>
> \[
> \begin{aligned}&\sum_i\left(\lambda_i+\frac{Mm}{\lambda_i}\right)z_i^2\leq(M+m)\sum_i z_i^2\\\iff{}&\langle Ax,x\rangle+Mm\langle A^{-1}x,x\rangle\leq(M+m)\|x\|^2&&\text{Identités de (1)}.\end{aligned}
> \]
>
> Pour passer de cette somme à un produit, utilisons $4ab\leq(a+b)^2$ pour les deux termes positifs du membre de gauche :
>
> \[
> \begin{aligned}4Mm\langle Ax,x\rangle\langle A^{-1}x,x\rangle&\leq\bigl(\langle Ax,x\rangle+Mm\langle A^{-1}x,x\rangle\bigr)^2\\&\leq(M+m)^2\|x\|^4.\end{aligned}
> \]
>
> Comme $Mm>0$, il vient
>
> \[
> \boxed{\langle Ax,x\rangle\langle A^{-1}x,x\rangle\leq\frac{\|x\|^4}{4}\left(\sqrt{\frac Mm}+\sqrt{\frac mM}\right)^2.}
> \]

### 2 · Descente de gradient à pas optimal

> **Définition 1 · Conditionnement spectral**
>
> Soit $A\in S^n_{++}$. Son conditionnement est
>
> \[
> c(A)=\frac{\lambda_{\max}(A)}{\lambda_{\min}(A)}\ge1.
> \]
>
> Le cas $c(A)=1$ correspond à $A=\lambda I$ pour un $\lambda>0$.

#### 2.2 · Exercice 2

On considère le problème d’optimisation suivant :

\[
\min_{x\in\mathbb R^n}f(x),\qquad\text{(P)}
\]

où $f(x)=\frac12x^TAx+b^Tx+c$, avec $A\in S^n_{++}(\mathbb R)$, $b\in\mathbb R^n$, $c\in\mathbb R$.

**(1)** Justifier pourquoi (P) admet une unique solution, que l’on notera $x^*$, qui est l’unique solution de l’équation $\nabla f(x)=0$. Montrer que, pour tout $x\in\mathbb R^n$,

\[
\nabla f(x)=A(x-x^*),\qquad f(x)-f^*=\frac12\langle A(x-x^*),x-x^*\rangle,\quad f^*=f(x^*).
\]

**(2)** On se propose d’approcher $x^*$ en utilisant une descente de gradient à pas optimal, i.e., générer une suite $(x_k)_{k\ge0}$ où $x_{k+1}=x_k-t_k\nabla f(x_k)$ avec

\[
t_k=\operatorname{argmin}_t f(x_k-t\nabla f(x_k)).
\]

Montrer les propriétés suivantes (tant que $\nabla f(x_k)\ne0$) :

**(a)** $\displaystyle t_k=\frac{\|\nabla f(x_k)\|^2}{\langle A\nabla f(x_k),\nabla f(x_k)\rangle}$,

**(b)** $\nabla f(x_{k+1})=\nabla f(x_k)-t_kA\nabla f(x_k)$,

**(c)** $\langle\nabla f(x_{k+1}),\nabla f(x_k)\rangle=0$,

**(d)** 

\[
\begin{aligned}f(x_{k+1})-f^*&=(f(x_k)-f^*)\\&\quad\times\left(1-\frac{\|\nabla f(x_k)\|^4}{\langle A\nabla f(x_k),\nabla f(x_k)\rangle\langle A^{-1}\nabla f(x_k),\nabla f(x_k)\rangle}\right).\end{aligned}
\]

Indication : montrer d’abord que $\langle A^{-1}\nabla f(x),\nabla f(x)\rangle=2(f(x)-f^*)$.

**(3)** Soient $\lambda_1\ge\lambda_2\ge\cdots\ge\lambda_n$ les valeurs propres de $A$ rangées dans l’ordre décroissant. On rappelle que le conditionnement de $A$ est donné par $c(A)=\lambda_1/\lambda_n$. Montrer que :

**(a)** $\displaystyle f(x_k)-f^*\le(f(x_0)-f^*)\left(\frac{c(A)-1}{c(A)+1}\right)^{2k}$,

**(b)** $\displaystyle\|x_k-x^*\|\le\sqrt{\frac{2(f(x_0)-f^*)}{\lambda_n}}\left(\frac{c(A)-1}{c(A)+1}\right)^k$,

**(c)** pour tout $\varepsilon\in(0,1)$, on a $f(x_k)-f^*\le\varepsilon(f(x_0)-f^*)$ dès que $k\ge\frac{c(A)}4\ln\frac1\varepsilon$.

Indication : $\ln\frac{1+u}{1-u}\ge2u$ pour $u\in[0,1)$.

> **Démonstration 2 · Correction de l’exercice 2**
>
> **(1)** D’après le TD4, un point critique d’une quadratique convexe est un minimiseur global. Ici $\nabla f(x)=Ax+b$ et $\nabla^2 f=A\succ0$, donc $f$ est strictement convexe. Comme $A$ est inversible,
>
> \[
> \nabla f(x^*)=0\iff Ax^*=-b\iff x^*=-A^{-1}b.
> \]
>
> Ce point critique est donc l’unique minimiseur. Pour exprimer l’erreur en fonction de la distance à $x^*$, développons la quadratique en $x^*$. Soit $h=x-x^*$.
>
> \[
> \begin{aligned}f(x)-f^*&=\langle Ax^*+b,h\rangle+\frac12h^TAh&&\text{Développement}\\&=\frac12\langle A(x-x^*),x-x^*\rangle&&Ax^*+b=0.\end{aligned}
> \]
>
> De même, $\nabla f(x)=Ax+b=A(x-x^*)$, ce qui donne les deux identités demandées.
>
> **(2)** Posons $g_k=\nabla f(x_k)$. Si $g_k=0$, alors $x_k=x^*$ : on arrête l’algorithme. Pour écrire une suite à tous les indices, on la prolonge par $x_j=x^*$ pour $j\ge k$. Le quotient qui définit le pas n’est jamais utilisé en ce cas.
>
> **(a)** Supposons $g_k\ne0$. Pour déterminer le pas optimal, minimisons la fonction $\psi_k(t)=f(x_k-tg_k)$. Partons du développement exact d’une quadratique : $f(x+h)=f(x)+\langle\nabla f(x),h\rangle+\tfrac12 h^TAh$. Avec $x=x_k$ et $h=-tg_k$,
>
> \[
> \begin{aligned}\psi_k(t)&=f(x_k)+\langle g_k,-tg_k\rangle+\tfrac12(-tg_k)^TA(-tg_k)\\&=f(x_k)-t\|g_k\|^2+\frac{t^2}2\langle Ag_k,g_k\rangle.\end{aligned}
> \]
>
> Comme $\langle Ag_k,g_k\rangle>0$, $\psi_k$ est strictement convexe et son unique minimiseur est son point critique :
>
> \[
> \begin{aligned}\psi_k^{\prime}(t_k)=0&\iff-\|g_k\|^2+t_k\langle Ag_k,g_k\rangle=0\\&\iff t_k=\boxed{\frac{\|g_k\|^2}{\langle Ag_k,g_k\rangle}}>0.\end{aligned}
> \]
>
> **(b)** Le gradient est affine, donc
>
> \[
> g_{k+1}=A(x_k-t_kg_k)+b=g_k-t_kAg_k.
> \]
>
> **(c)** Au pas optimal, la dérivée de $\psi_k$ s’annule. Or, par la règle de chaîne, $\psi_k^{\prime}(t)=\langle\nabla f(x_k-tg_k),-g_k\rangle$. En $t=t_k$, on obtient directement
>
> \[
> 0=\psi_k^{\prime}(t_k)=-\langle g_{k+1},g_k\rangle.
> \]
>
> Les gradients consécutifs sont donc orthogonaux. Cette propriété vient de la minimisation exacte dans la direction $-g_k$.
>
> **(d)** Pour exprimer la décroissance relative en fonction du gradient, utilisons les deux identités de (1) : $A^{-1}\nabla f(x)=x-x^*$, d’où
>
> \[
> \begin{aligned}\langle A^{-1}\nabla f(x),\nabla f(x)\rangle&=\langle x-x^*,A(x-x^*)\rangle\\&=2(f(x)-f^*).\end{aligned}
> \]
>
> Reprenons le développement de (a) et remplaçons $t_k$ par sa valeur :
>
> \[
> \begin{aligned}f(x_{k+1})-f^*&=f(x_k)-f^*-t_k\|g_k\|^2+\frac{t_k^2}2\langle Ag_k,g_k\rangle\\&=f(x_k)-f^*-\frac{\|g_k\|^4}{2\langle Ag_k,g_k\rangle}&&\text{Pas optimal}.\end{aligned}
> \]
>
> Pour obtenir le facteur de décroissance demandé, factorisons $f(x_k)-f^*>0$ puisque $g_k\ne0$. Grâce à l’identité précédente,
>
> \[
> \boxed{f(x_{k+1})-f^*=(f(x_k)-f^*)\left(1-\frac{\|g_k\|^4}{\langle Ag_k,g_k\rangle\langle A^{-1}g_k,g_k\rangle}\right).}
> \]
>
> **(3)** Notons $\kappa=c(A)\geq1$, $q=(\kappa-1)/(\kappa+1)$ et $\delta_k=f(x_k)-f^*\geq0$.
>
> **(a)** Pour obtenir une contraction uniforme, minorons le quotient de (2)(d) par une constante indépendante de $k$. Si $g_k\ne0$, l’inégalité de Kantorovich de l’exercice 1 donne
>
> \[
> \begin{aligned}&\langle Ag_k,g_k\rangle\langle A^{-1}g_k,g_k\rangle\leq\frac{(\kappa+1)^2}{4\kappa}\|g_k\|^4\\\iff{}&\frac{\|g_k\|^4}{\langle Ag_k,g_k\rangle\langle A^{-1}g_k,g_k\rangle}\geq\frac{4\kappa}{(\kappa+1)^2}&&\text{Quantités positives}.\end{aligned}
> \]
>
> Par (2)(d), puis simplification,
>
> \[
> \delta_{k+1}\leq\delta_k\left(1-\frac{4\kappa}{(\kappa+1)^2}\right)=q^2\delta_k.
> \]
>
> Après un arrêt, cette inégalité reste vraie puisque les erreurs sont nulles. Par récurrence,
>
> \[
> \delta_k\le q^{2k}\delta_0.
> \]
>
> Au rang $k=0$, la borne est simplement $\delta_0\le\delta_0$. Si $\kappa=1$, $A=\lambda_n I$ et le premier pas non nul vaut $1/\lambda_n$, donc $x_1=x^*$ ; pour $k\ge1$, l’erreur vaut zéro.
>
> **(b)** Pour passer de la convergence en valeur à la convergence en position, minorons $\delta_k$ par le carré de la distance. Par (1) et l’encadrement de Rayleigh,
>
> \[
> \frac{\lambda_n}{2}\|x_k-x^*\|^2\leq\delta_k\leq q^{2k}\delta_0.
> \]
>
> Comme $\lambda_n>0$, en divisant et en prenant la racine carrée, on obtient
>
> \[
> \boxed{\|x_k-x^*\|\leq\sqrt{\frac{2\delta_0}{\lambda_n}}\,q^k.}
> \]
>
> **(c)** Si $\delta_0=0$, la conclusion est immédiate. Supposons $\kappa>1$ et $\delta_0>0$. D’après (a), il suffit d’avoir $q^{2k}\leq\varepsilon$. Pour obtenir une condition simple sur $k$, écrivons cette puissance sous forme exponentielle. Avec $u=1/\kappa\in(0,1)$, l’indication donne $\ln((\kappa+1)/(\kappa-1))\geq2/\kappa$.
>
> \[
> \begin{aligned}q^{2k}&=\exp\left(-2k\ln\frac{\kappa+1}{\kappa-1}\right)\\&\leq e^{-4k/\kappa}&&\text{Indication}.\end{aligned}
> \]
>
> Il suffit donc que $e^{-4k/\kappa}\leq\varepsilon$. Comme $\kappa>0$,
>
> \[
> \begin{aligned}e^{-4k/\kappa}\leq\varepsilon&\iff -\frac{4k}{\kappa}\leq\ln\varepsilon&&\ln\text{ croissante}\\&\iff k\geq\frac\kappa4\ln(1/\varepsilon).\end{aligned}
> \]
>
> Si $\kappa=1$, tout entier vérifiant cette dernière condition est au moins égal à $1$ et l’erreur est nulle dès le premier pas. Dans tous les cas, $\lceil\frac{c(A)}4\ln(1/\varepsilon)\rceil$ itérations suffisent.

#### 2.3 · Exercice 3

On considère la fonction $f(x,y)=\frac12(x^2+\gamma y^2)$, avec $\gamma>0$. On applique la descente de gradient à pas optimal

\[
\begin{aligned}(x_{k+1},y_{k+1})&=(x_k,y_k)-t_k\nabla f(x_k,y_k),\\t_k&\in\operatorname{argmin}_{t\in\mathbb R}f\bigl((x_k,y_k)-t\nabla f(x_k,y_k)\bigr),\end{aligned}
\]

à partir de $(x_0,y_0)=(\gamma,1)$.

**(1)** Calculer $t_k$ en fonction de $(x_k,y_k)$.

**(2)** Trouver l’expression de $(x_k,y_k)$ pour tout $k\ge0$ (on pourra poser $\alpha=\frac{\gamma-1}{\gamma+1}$).

**(3)** Calculer $f(x_k)$ et le rapport $f(x_{k+1})/f(x_k)$. Comparer à la borne de l’exercice 2.

> **Démonstration 3 · Correction de l’exercice 3**
>
> **(1)** Ici $A=\operatorname{diag}(1,\gamma)$ et $\nabla f(x,y)=(x,\gamma y)$. Tant que $(x_k,y_k)\ne(0,0)$, l’exercice 2 donne
>
> \[
> t_k=\frac{x_k^2+\gamma^2y_k^2}{x_k^2+\gamma^3y_k^2}.
> \]
>
> Le dénominateur est strictement positif, car $\gamma>0$. En $(0,0)$, le gradient est nul : tout $t$ minimise la fonction constante sur la direction nulle ; on arrête ou on conserve le point $(0,0)$ sans calculer ce quotient.
>
> **(2)** Pour exploiter le point initial $(\gamma,1)$ dans la formule de (1), remarquons que $x_0^2=\gamma^2 y_0^2$. Cherchons si cette relation se conserve. Supposons qu’au rang $k$ le point soit non nul et $x_k^2=\gamma^2y_k^2$. Alors $y_k\ne0$ et
>
> \[
> \begin{aligned}t_k&=\frac{x_k^2+\gamma^2y_k^2}{x_k^2+\gamma^3y_k^2}&&\text{Question (1)}\\&=\frac{2\gamma^2y_k^2}{\gamma^2(1+\gamma)y_k^2}&&x_k^2=\gamma^2y_k^2\\&=\frac2{1+\gamma}&&y_k\ne0.\end{aligned}
> \]
>
> La mise à jour du gradient donne alors
>
> \[
> \begin{aligned}x_{k+1}&=(1-t_k)x_k=\frac{\gamma-1}{\gamma+1}x_k,\\y_{k+1}&=(1-\gamma t_k)y_k=-\frac{\gamma-1}{\gamma+1}y_k.\end{aligned}
> \]
>
> Posons $\alpha=(\gamma-1)/(\gamma+1)\in(-1,1)$. Les deux facteurs sont opposés, donc $x_{k+1}^2=\alpha^2 x_k^2=\gamma^2\alpha^2 y_k^2=\gamma^2y_{k+1}^2$ : la relation est bien conservée.
>
> Si $\gamma\ne1$, alors $\alpha\ne0$ et les points restent non nuls. Par récurrence, le pas vaut toujours $2/(1+\gamma)$ et les deux suites sont géométriques, de raisons $\alpha$ et $-\alpha$. Comme $(x_0,y_0)=(\gamma,1)$,
>
> \[
> \boxed{(x_k,y_k)=(\gamma\alpha^k,(-\alpha)^k).}
> \]
>
> Comme $|\alpha|<1$, les points convergent vers $(0,0)$. Si $\gamma=1$, $t_0=1$ donne $(x_1,y_1)=(0,0)$ ; on conserve ensuite ce point. La formule reste valable pour $k\geq1$, avec $\alpha=0$.
>
> ![Exemple exact gamma égal à quatre : les six premiers pas de gradient à pas optimal suivent les points (4 alpha^k, (-alpha)^k), alpha égal à trois cinquièmes, sur les ellipses de niveau de la quadratique. Les axes ont la même échelle.](<figures/td5-zigzag.svg>)
>
> **(3)** Dans cette question, la notation $f(x_k)$ de l’énoncé désigne la valeur au couple $(x_k,y_k)$. Pour $\gamma\ne1$,
>
> \[
> \begin{aligned}f(x_k,y_k)&=\frac12\bigl(\gamma^2\alpha^{2k}+\gamma\alpha^{2k}\bigr)=\frac{\gamma(\gamma+1)}2\alpha^{2k},\\\frac{f(x_{k+1},y_{k+1})}{f(x_k,y_k)}&=\alpha^2.\end{aligned}
> \]
>
> Comme $c(A)=\max(1,\gamma)/\min(1,\gamma)$, on a
>
> \[
> |\alpha|=\frac{c(A)-1}{c(A)+1}.
> \]
>
> La borne sur les valeurs de l’exercice 2 est donc atteinte à chaque itération : ce choix initial réalise le facteur de convergence maximal garanti.
>
> Si $\gamma=1$, $f(x_0,y_0)=1$, puis $f(x_k,y_k)=0$ pour $k\ge1$. Le premier rapport vaut $0$ ; les rapports suivants sont indéfinis, car ils prennent la forme $0/0$. La borne de l’exercice 2 reste correcte.

### 3 · Descente de gradient à pas constant

#### 3.4 · Exercice 4 ★ Pas constant

Dans le cadre de l’exercice 2, on remplace le pas optimal par un pas constant $t>0$ : $x_{k+1}=x_k-t\nabla f(x_k)$.

**(1)** Montrer que $x_{k+1}-x^*=(I-tA)(x_k-x^*)$.

**(2)** Montrer que $x_k\to x^*$ pour tout $x_0\in\mathbb R^n$ si et seulement si $0<t<2/\lambda_1$.

**(3)** Pour $t\in(0,2/\lambda_1)$, on pose $\rho(t)=\max_i|1-t\lambda_i|$. Montrer que $\|x_k-x^*\|\le\rho(t)^k\|x_0-x^*\|$, puis que $\rho$ est minimal en $t^*=\frac2{\lambda_1+\lambda_n}$, avec $\rho(t^*)=\frac{c(A)-1}{c(A)+1}$. Comparer avec l’exercice 2.

> **Démonstration 4 · Correction de l’exercice 4**
>
> **(1)** Par l’exercice 2, $\nabla f(x_k)=A(x_k-x^*)$. Donc
>
> \[
> x_{k+1}-x^*=x_k-x^*-tA(x_k-x^*)=(I-tA)(x_k-x^*).
> \]
>
> **(2)** Notons $e_k=x_k-x^*$. Pour étudier la convergence de cette récurrence linéaire, utilisons une base orthonormée de vecteurs propres $(u_i)$ de $A$. Écrivons $e_0=\sum_i a_i u_i$. D’après (1),
>
> \[
> \begin{aligned}e_k&=(I-tA)^ke_0\\&=\sum_i a_i(1-t\lambda_i)^ku_i&&\text{Diagonalisation}.\end{aligned}
> \]
>
> Pour chaque $i$, la composante suivant $u_i$ converge vers $0$ pour toute valeur de $a_i$ si et seulement si $|1-t\lambda_i|<1$. Ainsi
>
> \[
> \begin{aligned}&x_k\to x^*\text{ pour tout }x_0\in\mathbb R^n\\\iff{}&\forall i,\ |1-t\lambda_i|<1\\\iff{}&\forall i,\ 0<t<2/\lambda_i&&\lambda_i>0\\\iff{}&0<t<2/\lambda_1.\end{aligned}
> \]
>
> La nécessité se voit en choisissant $x_0=x^*+u_i$ pour une valeur propre qui ne vérifie pas $|1-t\lambda_i|<1$ : seule cette composante subsiste et elle ne tend pas vers $0$.
>
> **(3)** Par orthonormalité,
>
> \[
> \begin{aligned}\|e_k\|^2&=\sum_i a_i^2|1-t\lambda_i|^{2k}\\&\le\rho(t)^{2k}\sum_i a_i^2=\rho(t)^{2k}\|e_0\|^2.\end{aligned}
> \]
>
> En prenant la racine carrée, $\|e_k\|\leq\rho(t)^k\|e_0\|$. Pour déterminer le meilleur pas, minimisons $\rho(t)$. Notons $m=\lambda_n$ et $M=\lambda_1$. Comme $\lambda\mapsto|1-t\lambda|$ est convexe, son maximum sur $[m,M]$ est atteint à une extrémité ; les deux extrémités sont des valeurs propres.
>
> \[
> \begin{aligned}\rho(t)&=\max\{|1-tm|,|1-tM|\}\\&=\max\{1-tm,tM-1\}&&0<m\leq M,\ t>0.\end{aligned}
> \]
>
> Le premier terme décroît et le second croît. Pour minimiser leur maximum, cherchons leur point d’intersection :
>
> \[
> \begin{aligned}1-t^*m=t^*M-1&\iff t^*(M+m)=2\\&\iff t^*=\frac2{M+m}.\end{aligned}
> \]
>
> Ce pas appartient à $(0,2/M)$. En le substituant dans $\rho$,
>
> \[
> \boxed{\rho(t^*)=\frac{M-m}{M+m}=\frac{c(A)-1}{c(A)+1}.}
> \]
>
> Si $m=M$, le pas vaut $1/M$ et $\rho(t^*)=0$ : le minimiseur est atteint en un seul pas.
>
> On retrouve le facteur géométrique $q=(c(A)-1)/(c(A)+1)$ de l’exercice 2 pour l’erreur en position. Avec ce pas constant, la décomposition spectrale donne aussi
>
> \[
> f(x_k)-f^*=\frac12\sum_i\lambda_i a_i^2(1-t^*\lambda_i)^{2k}\le q^{2k}(f(x_0)-f^*).
> \]
>
> Les deux méthodes ont donc la même borne générale sur les valeurs. Le pas constant $t^*$ utilise les deux valeurs propres extrêmes ; le pas optimal minimise exactement le long de la direction courante et peut varier d’une itération à l’autre.
