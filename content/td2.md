# BACO · TD 2 · Ensembles convexes

### 1 · Ensembles convexes

> **Définition 1 · Ensemble convexe**
>
> Soit $C\subset\mathbb R^n$.
>
> \[
> C\text{ convexe}\iff\forall x,y\in C,\ \forall t\in[0,1],\quad(1-t)x+ty\in C.
> \]

![Deux points d’une ellipse pleine et le segment qui les joint, entièrement contenu dans l’ellipse.](<figures/td2-segment.svg>)

> **Méthode 1 · Vérifier la stabilité d’un segment**
>
> Choisir deux points quelconques de l’ensemble et $t\in[0,1]$. Écrire leur combinaison $(1-t)x+ty$ puis vérifier chaque condition définissant l’ensemble.

#### 1.1 · Exercice 1

Montrer que les ensembles suivants sont convexes :

**(1)** $L=\{x+td:t\in\mathbb R\}$ avec $x,d\in\mathbb R^n$ et $d\ne0$.

**(2)** Les boules ouvertes et fermées : $B(a,r)$, $B_f(a,r)$ avec $a\in\mathbb R^n$, $r>0$.

**(3)** $H=\{x\in\mathbb R^n:a^Tx=b\}$, $a\in\mathbb R^n$, $b\in\mathbb R$.

**(4)** $H^-=\{x\in\mathbb R^n:a^Tx\leq b\}$, $a\in\mathbb R^n$, $b\in\mathbb R$.

> **Démonstration 1 · Correction de l’exercice 1**
>
> **(1)** Soient $u,v\in L$ et $t\in[0,1]$. Il existe $s,r\in\mathbb R$ tels que $u=x+sd$ et $v=x+rd$. Alors
>
> \[
> \begin{aligned}(1-t)u+tv&=(1-t)(x+sd)+t(x+rd)\\&=x+((1-t)s+tr)d\in L.\end{aligned}
> \]
>
> Donc $L$ est convexe.
>
> **(2)** Soient $u,v$ dans la boule considérée et $t\in[0,1]$. L’inégalité triangulaire donne
>
> \[
> \begin{aligned}\|(1-t)u+tv-a\|&=\|(1-t)(u-a)+t(v-a)\|\\&\leq(1-t)\|u-a\|+t\|v-a\|.\end{aligned}
> \]
>
> Pour la boule fermée, cette quantité est au plus $r$. Pour la boule ouverte, elle est strictement inférieure à $r$ si $0<t<1$ ; les cas $t=0,1$ sont les points de départ. Les deux boules sont convexes.
>
> **(3)** Soient $u,v\in H$ et $t\in[0,1]$. Alors
>
> \[
> a^T((1-t)u+tv)=(1-t)b+tb=b.
> \]
>
> Donc $(1-t)u+tv\in H$.
>
> **(4)** Soient $u,v\in H^-$ et $t\in[0,1]$. Alors
>
> \[
> \begin{aligned}a^T((1-t)u+tv)&=(1-t)a^Tu+ta^Tv&&\text{linéarité}\\&\leq(1-t)b+tb=b&&t,1-t\geq0.\end{aligned}
> \]
>
> Donc $H^-$ est convexe. Si l’un de ces ensembles est vide, la convexité reste vraie par définition.

#### 1.2 · Exercice 2

Soient $C_1,C_2\subset\mathbb R^n$ deux ensembles convexes. Montrer que les ensembles $C_1\cap C_2$, $C_1+C_2$, $C_1\times C_2$ sont convexes.

> **Démonstration 2 · Correction de l’exercice 2**
>
> Soit $t\in[0,1]$. Pour chaque ensemble, appliquons la définition de convexité.
>
> **Intersection.** Soient $u,v\in C_1\cap C_2$. Comme $u,v\in C_i$ pour $i=1,2$, $(1-t)u+tv\in C_i$ pour $i=1,2$. Donc $(1-t)u+tv\in C_1\cap C_2$.
>
> **Somme.** Soient $u,v\in C_1+C_2$. Par définition, il existe $u_i,v_i\in C_i$ tels que $u=u_1+u_2$ et $v=v_1+v_2$. Pour retrouver une somme d’éléments des deux ensembles, regroupons les termes :
>
> \[
> \begin{aligned}(1-t)u+tv&=(1-t)(u_1+u_2)+t(v_1+v_2)\\&=\underbrace{(1-t)u_1+tv_1}_{\in C_1}+\underbrace{(1-t)u_2+tv_2}_{\in C_2}\in C_1+C_2.\end{aligned}
> \]
>
> **Produit.** Soient $(u_1,u_2),(v_1,v_2)\in C_1\times C_2$. Par convexité de $C_1$ et $C_2$,
>
> \[
> (1-t)(u_1,u_2)+t(v_1,v_2)=((1-t)u_1+tv_1,(1-t)u_2+tv_2)\in C_1\times C_2.
> \]
>
> Les trois ensembles sont donc convexes.

#### 1.3 · Exercice 3

Soient $C_1,C_2\subset\mathbb R^m\times\mathbb R^n$ deux ensembles convexes. Montrer que la somme partielle de $C_1$ et $C_2$ définie par

\[
C=\{(x,y_1+y_2):(x,y_1)\in C_1,\ (x,y_2)\in C_2\}
\]

est convexe, où $x\in\mathbb R^m$ et $y_1,y_2\in\mathbb R^n$.

> **Démonstration 3 · Correction de l’exercice 3**
>
> Soient $u,v\in C$ et $t\in[0,1]$. D’après la définition de $C$, écrivons $u=(x,y_1+y_2)$ et $v=(x^{\prime},y_1^{\prime}+y_2^{\prime})$, où $(x,y_i),(x^{\prime},y_i^{\prime})\in C_i$ pour $i=1,2$. Pour retrouver une somme partielle, conservons la même première coordonnée dans les deux ensembles. Posons
>
> \[
> x_t=(1-t)x+tx^{\prime},\qquad y_{i,t}=(1-t)y_i+ty_i^{\prime}\quad(i=1,2).
> \]
>
> Par convexité de $C_i$, $(x_t,y_{i,t})\in C_i$ pour $i=1,2$. Ainsi
>
> \[
> (1-t)u+tv=(x_t,y_{1,t}+y_{2,t})\in C.
> \]
>
> Ainsi $C$ est convexe.

### 2 · Enveloppes et fermeture

> **Définition 2 · Enveloppe convexe**
>
> Soit $S\subset\mathbb R^n$. Pour $S\ne\varnothing$,
>
> \[
> \operatorname{Conv}(S)=\left\{\sum_{i=1}^m\lambda_i s_i:\ m\geq1,\ s_i\in S,\ \lambda_i\geq0,\ \sum_{i=1}^m\lambda_i=1\right\}.
> \]
>
> On pose $\operatorname{Conv}(\varnothing)=\varnothing$.

> **Théorème 1 · Plus petit convexe contenant un ensemble**
>
> Pour $S\subset\mathbb R^n$, $\operatorname{Conv}(S)$ est convexe, contient $S$, et
>
> \[
> S\subset D,\quad D\text{ convexe}\quad\Longrightarrow\quad\operatorname{Conv}(S)\subset D.
> \]

#### 2.1 · Exercice 4

Soient $S,T\subset\mathbb R^n$. Montrer que :

**(1)** Si $S\subset T$ alors $\operatorname{Conv}(S)\subset\operatorname{Conv}(T)$.

**(2)** $\operatorname{Conv}(S+T)=\operatorname{Conv}(S)+\operatorname{Conv}(T)$.

**(3)** $\operatorname{Conv}(\operatorname{Conv}(S))=\operatorname{Conv}(S)$.

**(4)** Montrer que $\operatorname{Conv}(S\times T)=\operatorname{Conv}(S)\times\operatorname{Conv}(T)$.

> **Démonstration 4 · Correction de l’exercice 4**
>
> **(1)** Toute combinaison convexe de points de $S$ est aussi une combinaison convexe de points de $T$.
>
> **(2)** Si $S$ ou $T$ est vide, les deux membres sont vides. Sinon, soit $z\in\operatorname{Conv}(S+T)$. D’après la caractérisation par combinaisons convexes, écrivons $z=\sum_i\lambda_i(s_i+t_i)$ avec $s_i\in S$, $t_i\in T$, $\lambda_i\geq0$ et $\sum_i\lambda_i=1$. Alors
>
> \[
> z=\sum_i\lambda_i s_i+\sum_i\lambda_i t_i\in\operatorname{Conv}(S)+\operatorname{Conv}(T).
> \]
>
> Réciproquement, soient $u=\sum_i\alpha_i s_i\in\operatorname{Conv}(S)$ et $v=\sum_j\beta_jt_j\in\operatorname{Conv}(T)$ des combinaisons convexes. Pour obtenir des termes de la forme $s_i+t_j$, utilisons $\sum_i\alpha_i=\sum_j\beta_j=1$ :
>
> \[
> \begin{aligned}u+v&=\left(\sum_i\alpha_i s_i\right)\left(\sum_j\beta_j\right)+\left(\sum_j\beta_jt_j\right)\left(\sum_i\alpha_i\right)\\&=\sum_{i,j}\alpha_i\beta_j(s_i+t_j)&&\text{Distributivité}.\end{aligned}
> \]
>
> Comme $\alpha_i\beta_j\geq0$ et $\sum_{i,j}\alpha_i\beta_j=(\sum_i\alpha_i)(\sum_j\beta_j)=1$, cette expression est une combinaison convexe de points de $S+T$. D’où l’inclusion réciproque et l’égalité.
>
> **(3)** L’ensemble $D=\operatorname{Conv}(S)$ est déjà convexe. La propriété de minimalité donne $\operatorname{Conv}(D)\subset D$, et l’inclusion $D\subset\operatorname{Conv}(D)$ est toujours vraie.
>
> **(4)** Le cas vide est immédiat. Soit un point de $\operatorname{Conv}(S\times T)$, écrit comme combinaison convexe de couples $(s_i,t_i)$. Ses deux composantes appartiennent respectivement à $\operatorname{Conv}(S)$ et $\operatorname{Conv}(T)$.
>
> Réciproquement, avec les représentations de (2), pour faire apparaître les mêmes poids dans les deux coordonnées, multiplions de nouveau chaque somme par $1$ :
>
> \[
> \begin{aligned}(u,v)&=\left(\sum_i\alpha_i s_i\sum_j\beta_j,\ \sum_j\beta_j t_j\sum_i\alpha_i\right)\\&=\sum_{i,j}\alpha_i\beta_j(s_i,t_j)\in\operatorname{Conv}(S\times T).\end{aligned}
> \]
>
> Les poids vérifient les conditions de (2). Ainsi $\operatorname{Conv}(S\times T)=\operatorname{Conv}(S)\times\operatorname{Conv}(T)$.

#### 2.2 · Exercice 5

Soit $C\subset\mathbb R^n$ vérifiant la propriété dite de demi-somme :

\[
x,y\in C\quad\Longrightarrow\quad\frac{x+y}{2}\in C.
\]

$C$ est-il convexe ? Que dire si $C$ est supposé être fermé ?

> **Démonstration 5 · Correction de l’exercice 5**
>
> **Sans fermeture.** Non : $\mathbb Q\subset\mathbb R$ est stable par demi-somme, mais $0,1\in\mathbb Q$ et $(1-t)0+t\cdot1=t\notin\mathbb Q$ pour $t=\sqrt2/2$. Il n’est donc pas convexe.
>
> **Si $C$ est fermé.** Soient $x,y\in C$. Pour approcher toute combinaison convexe, construisons d’abord les points obtenus par subdivisions successives en milieux. Montrons par récurrence sur $k\in\mathbb N$ que
>
> \[
> \forall j\in\{0,\ldots,2^k\},\qquad z_{k,j}:=\left(1-\frac j{2^k}\right)x+\frac j{2^k}y\in C.
> \]
>
> Pour $k=0$, $z_{0,0}=x$ et $z_{0,1}=y$. Supposons la propriété vraie au rang $k$. Pour $0\leq j\leq2^k$, $z_{k+1,2j}=z_{k,j}\in C$. Pour $0\leq j<2^k$,
>
> \[
> z_{k+1,2j+1}=\frac{z_{k,j}+z_{k,j+1}}2\in C\qquad\text{Stabilité par demi-somme}.
> \]
>
> La propriété est établie. Soit $t\in[0,1]$. Posons $t_k=\lfloor 2^kt\rfloor/2^k$ : $0\leq t-t_k<2^{-k}$, donc $t_k\to t$. Les points $(1-t_k)x+t_ky\in C$ convergent vers $(1-t)x+ty$. Comme $C$ est fermé, cette limite appartient à $C$. Donc $C$ est convexe.

### 3 · Distances et lieux géométriques

> **Définition 3 · Distance entre deux ensembles**
>
> Soient $A,B\subset\mathbb R^n$ non vides.
>
> \[
> d(A,B)=\inf\{\|x-y\|_2:x\in A,\ y\in B\}.
> \]
>
> Pour calculer cette distance, une minoration valable pour tous les couples puis un couple qui réalise la borne suffisent.

#### 3.1 · Exercice 6

Soit $a\in\mathbb R^n$ et considérons les deux hyperplans parallèles suivants

\[
H_i=\{x\in\mathbb R^n:a^Tx=b_i\},\qquad i=1,2.
\]

Calculer la distance entre $H_1$ et $H_2$.

> **Démonstration 6 · Correction de l’exercice 6**
>
> Le mot hyperplan suppose $a\ne0$. Soient $x\in H_1$ et $y\in H_2$. Pour minorer $\|y-x\|_2$ indépendamment de $x,y$, exploitons $a^T(y-x)=b_2-b_1$ :
>
> \[
> |b_2-b_1|=|a^T(y-x)|\leq\|a\|_2\|y-x\|_2\qquad\text{Cauchy-Schwarz}.
> \]
>
> Donc $d(H_1,H_2)\geq|b_2-b_1|/\|a\|_2$. Pour atteindre cette borne, cherchons le cas d’égalité : $y-x$ doit être colinéaire à $a$. Fixons $x\in H_1$ et cherchons $y=x+\lambda a$ dans $H_2$.
>
> \[
> \begin{aligned}y\in H_2&\iff a^Ty=b_2&&\text{Déf. de }H_2\\&\iff b_1+\lambda\|a\|_2^2=b_2&&x\in H_1\\&\iff\lambda=\frac{b_2-b_1}{\|a\|_2^2}&&a\ne0.\end{aligned}
> \]
>
> Ce choix donne bien $y\in H_2$ et $\|y-x\|_2=|\lambda|\|a\|_2=|b_2-b_1|/\|a\|_2$. La borne est atteinte :
>
> \[
> \boxed{d(H_1,H_2)=\frac{|b_2-b_1|}{\|a\|_2}.}
> \]
>
> **Attention** Si $a=0$, chaque ensemble est $\mathbb R^n$ lorsque $b_i=0$, et vide sinon. Les deux hyperplans de l’énoncé ne sont donc plus des hyperplans ; leur distance vaut $0$ si les deux ensembles sont $\mathbb R^n$, et $+\infty$ avec la convention $\inf\varnothing=+\infty$ si l’un est vide.

#### 3.2 · Exercice 7

Soient $a\ne b\in\mathbb R^n$ et $\theta\in[0,1]$. On considère l’ensemble

\[
V_\theta=\{x\in\mathbb R^n:\|x-a\|\leq\theta\|x-b\|\}.
\]

Montrer que $V_1$ est un demi-plan, i.e., s’écrit sous la forme $\{x:u^Tx\leq r\}$ pour $u\in\mathbb R^n$, $r\in\mathbb R$ à préciser. Que devient $V_\theta$ pour $\theta<1$ ? Pour $\theta>1$ ?

> **Démonstration 7 · Correction de l’exercice 7**
>
> Les deux membres sont positifs ou nuls. Élever au carré préserve donc l’équivalence :
>
> \[
> x\in V_\theta\iff(1-\theta^2)\|x\|^2-2(a-\theta^2b)^Tx+\|a\|^2-\theta^2\|b\|^2\leq0.
> \]
>
> **Cas $\theta=1$.** Les termes quadratiques disparaissent :
>
> \[
> V_1=\left\{x:2(b-a)^Tx\leq\|b\|^2-\|a\|^2\right\}.
> \]
>
> On peut prendre $u=2(b-a)$ et $r=\|b\|^2-\|a\|^2$. C’est un demi-espace fermé, appelé demi-plan lorsque $n=2$.
>
> **Cas $\theta\ne1$.** Pour identifier un centre et un rayon, écrivons l’expression quadratique sous la forme d’un carré. Posons $c=1-\theta^2\ne0$ et $v=(a-\theta^2b)/c$. Alors
>
> \[
> \begin{aligned}c\|x\|^2-2(a-\theta^2b)^Tx&=c(\|x\|^2-2v^Tx)\\&=c(\|x-v\|^2-\|v\|^2).\end{aligned}
> \]
>
> Pour simplifier le terme constant, calculons
>
> \[
> \begin{aligned}c^2\|v\|^2-c(\|a\|^2-\theta^2\|b\|^2)&=\|a-\theta^2b\|^2-(1-\theta^2)(\|a\|^2-\theta^2\|b\|^2)\\&=\theta^2(\|a\|^2-2a^Tb+\|b\|^2)\\&=\theta^2\|a-b\|^2.\end{aligned}
> \]
>
> Posons $c_\theta=v$ et $R_\theta=\theta\|a-b\|/|1-\theta^2|$. Par substitution, $x\in V_\theta\iff c(\|x-c_\theta\|^2-R_\theta^2)\leq0$. Il reste à distinguer le signe de $c$ :
>
> \[
> \begin{aligned}0\leq\theta<1:&\quad V_\theta=\{x:\|x-c_\theta\|\leq R_\theta\},\\\theta>1:&\quad V_\theta=\{x:\|x-c_\theta\|\geq R_\theta\}.\end{aligned}
> \]
>
> Pour $\theta=0$, on obtient le singleton $\{a\}$. Pour $\theta>1$, la dernière question prolonge la définition au-delà de l’intervalle initial : $V_\theta$ est l’extérieur de la boule ouverte, frontière comprise.

### 4 · Cônes, jauges et dualité

> **Définition 4 · Cône**
>
> Soit $K\subset\mathbb R^n$.
>
> \[
> K\text{ cône}\iff\forall x\in K,\ \forall\lambda\geq0,\quad\lambda x\in K.
> \]
>
> Un cône est convexe s’il est aussi stable par addition. La convention du cours autorise le cône vide.

> **Théorème 2 · Fermeture et suites**
>
> Soit $F\subset\mathbb R^n$.
>
> \[
> F\text{ fermé}\iff\left[x_k\in F,\quad x_k\to x\quad\Longrightarrow\quad x\in F\right].
> \]
>
> L’intersection d’une famille quelconque de fermés est fermée.

#### 4.1 · Exercice 8

**(1)** Montrer que $S^n_+$ et $S^n_{++}$ sont convexes. Montrer que $S^n_+$ est un cône, i.e., pour tout $\lambda\geq0$ et $A\in S^n_+$, on a $\lambda A\in S^n_+$.

**(2)** Montrer que $S^n_+$ est fermé. Quelle est l’adhérence de $S^n_{++}$ ?

> **Démonstration 8 · Correction de l’exercice 8**
>
> **(1)** Soient $A,B\in S^n_+$ et $t\in[0,1]$. La matrice $(1-t)A+tB$ est symétrique et, pour tout $x\in\mathbb R^n$,
>
> \[
> x^T((1-t)A+tB)x=(1-t)x^TAx+tx^TBx\geq0.
> \]
>
> Si $A,B\in S^n_{++}$ et $x\ne0$, la somme est strictement positive, y compris pour $t=0,1$. Cela prouve les deux convexités. Pour $\lambda\geq0$, $x^T(\lambda A)x=\lambda x^TAx\geq0$, donc $S^n_+$ est un cône.
>
> **(2)** Soit une suite $A_k\in S^n_+$ convergeant vers $A$. Le passage à la limite donne $A^T=A$ et, pour tout $x$, $x^TAx=\lim_k x^TA_kx\geq0$. Donc $S^n_+$ est fermé.
>
> Puisque $S^n_{++}\subset S^n_+$ et que $S^n_+$ est fermé, $\overline{S^n_{++}}\subset S^n_+$. Réciproquement, soit $A\in S^n_+$. Pour approcher $A$ par des matrices définies positives, ajoutons une petite contribution strictement positive dans toutes les directions. Pour $k\geq1$,
>
> \[
> \forall x\ne0,\quad x^T(A+k^{-1}I_n)x=x^TAx+k^{-1}\|x\|^2>0.
> \]
>
> Ainsi $A+k^{-1}I_n\in S^n_{++}$ et cette suite converge vers $A$. Donc
>
> \[
> \overline{S^n_{++}}=S^n_+.
> \]

#### 4.2 · Exercice 9

Soit $C\subset\mathbb R^n$ un convexe non vide. On définit le cône normal de $C$ en $x$ par

\[
N_C(x)=\begin{cases}\{z\in\mathbb R^n:\langle z,y-x\rangle\leq0\ \forall y\in C\},&x\in C,\\\varnothing,&x\notin C.\end{cases}
\]

Montrer que $N_C(x)$ est un cône convexe fermé.

> **Démonstration 9 · Correction de l’exercice 9**
>
> Si $x\notin C$, $N_C(x)=\varnothing$, ensemble fermé, convexe et conique selon la convention du cours. Supposons $x\in C$. Alors
>
> \[
> N_C(x)=\bigcap_{y\in C}\{z:\langle z,y-x\rangle\leq0\}.
> \]
>
> Pour chaque $y\in C$, l’application $z\mapsto\langle z,y-x\rangle$ est linéaire continue. Son sous-niveau en $0$ est fermé, convexe et stable par multiplication par un scalaire positif ou nul. Ces propriétés se conservent par intersection. Donc $N_C(x)$ est un cône convexe fermé.

#### 4.3 · Exercice 10

Soit $K\subset\mathbb R^n$ un convexe borné et symétrique tel que $0\in\operatorname{int}(K)$. Montrer que

\[
g_K(x)=\inf\{\lambda>0:x/\lambda\in K\}
\]

est une norme.

> **Démonstration 10 · Correction de l’exercice 10**
>
> La symétrie signifie $K=-K$. Comme $0$ est intérieur et $K$ est borné, il existe $r,R>0$ tels que $B(0,r)\subset K\subset B_f(0,R)$, avec la première boule ouverte.
>
> **Finitude et séparation.** Pour $\lambda>\|x\|/r$, on a $x/\lambda\in K$, donc l’ensemble définissant l’infimum est non vide. Si $x/\lambda\in K$, alors $\|x\|\leq\lambda R$. Ainsi
>
> \[
> \frac{\|x\|}{R}\leq g_K(x)\leq\frac{\|x\|}{r}.
> \]
>
> En particulier, $g_K(x)\geq0$ et $g_K(x)=0\iff x=0$.
>
> **Homogénéité.** Pour $a>0$, le changement de variable $\lambda=a\mu$ donne
>
> \[
> g_K(ax)=\inf\{a\mu:\mu>0,\ x/\mu\in K\}=a\,g_K(x).
> \]
>
> Comme $K=-K$, $g_K(-x)=g_K(x)$. Le cas $a=0$ est immédiat ; donc $g_K(ax)=|a|g_K(x)$ pour tout réel $a$.
>
> **Inégalité triangulaire.** Soient $x,y\in\mathbb R^n$ et $\varepsilon>0$. Pour utiliser la convexité de $K$, cherchons des représentants $x/s,y/t\in K$ avec des échelles proches des infimums. Par définition de $g_K$, il existe $s,t>0$ tels que
>
> \[
> x/s\in K,\quad y/t\in K,\quad s<g_K(x)+\varepsilon,\quad t<g_K(y)+\varepsilon.
> \]
>
> Pour obtenir une combinaison convexe de ces représentants, écrivons $x+y=s(x/s)+t(y/t)$ et divisons par la somme des poids :
>
> \[
> \frac{x+y}{s+t}=\frac{s}{s+t}\frac{x}{s}+\frac{t}{s+t}\frac{y}{t}\in K\qquad\text{Convexité}.
> \]
>
> Par définition de $g_K$, $g_K(x+y)\leq s+t<g_K(x)+g_K(y)+2\varepsilon$. En faisant tendre $\varepsilon\downarrow0$, on obtient l’inégalité triangulaire. Aucune atteinte de l’infimum n’est supposée.

> **Définition 5 · Point extrémal**
>
> Soient $C$ un ensemble convexe et $x\in C$.
>
> \[
> x\text{ extrémal}\iff\left[x=(1-t)u+tv,\ u,v\in C,\ 0<t<1\ \Longrightarrow\ u=v=x\right].
> \]

#### 4.4 · Exercice 11

Montrer que

\[
\{x\in\mathbb R^2:|x_1|+|x_2|\leq1\}=:B_{\|\cdot\|_1}(0,1)=\operatorname{Conv}(e_1,-e_1,e_2,-e_2),
\]

$e_1$ et $e_2$ étant les vecteurs de la base canonique de $\mathbb R^2$. Quels sont les points extrémaux de $B_{\|\cdot\|_1}(0,1)$ ?

> **Démonstration 11 · Correction de l’exercice 11**
>
> Notons $B=\{x:|x_1|+|x_2|\leq1\}$ et $E=\{e_1,-e_1,e_2,-e_2\}$. Comme $B$ est convexe et contient $E$, $\operatorname{Conv}(E)\subset B$.
>
> Réciproquement, soit $x\in B$. Pour écrire $x$ comme combinaison convexe des sommets, décomposons-le dans la base canonique. Choisissons $\sigma_i\in\{-1,1\}$ tel que $x_i=\sigma_i|x_i|$. Alors $x=|x_1|\sigma_1e_1+|x_2|\sigma_2e_2$. Les poids sont positifs ou nuls et leur somme $s=|x_1|+|x_2|$ est au plus $1$.
>
> Pour compléter les poids sans modifier $x$, utilisons $0\in\operatorname{Conv}(E)$, car $0=(e_1-e_1)/2$ :
>
> \[
> x=|x_1|\sigma_1 e_1+|x_2|\sigma_2 e_2+(1-s)\,0.
> \]
>
> Cette combinaison convexe de points de $\operatorname{Conv}(E)$ appartient à $\operatorname{Conv}(E)$. D’où l’égalité.
>
> ![Boule unité de la norme 1 : losange aux sommets e1, e2, moins e1, moins e2.](<figures/td2-diamond.svg>)
>
> **Points extrémaux.** Si $e_1=(1-t)u+tv$ avec $u,v\in B$ et $0<t<1$, alors $u_1,v_1\leq1$ et $(1-t)u_1+tv_1=1$. Donc $u_1=v_1=1$, puis $u_2=v_2=0$. Ainsi $e_1$ est extrémal. La même preuve vaut pour les trois autres sommets.
>
> Un point intérieur n’est pas extrémal : il est le milieu de $x\pm\varepsilon e_1\in B$ pour $\varepsilon>0$ assez petit. Un point du bord qui n’est pas un sommet a ses deux coordonnées non nulles et vérifie $|x_1|+|x_2|=1$ ; l’expression $x=|x_1|\sigma_1e_1+|x_2|\sigma_2e_2$ est alors une combinaison stricte de deux sommets distincts. Les points extrémaux sont exactement $e_1,-e_1,e_2,-e_2$.

#### 4.5 · Exercice 12

Soit $C\subseteq\mathbb R^n$ un cône. Le cône dual de $C$ est défini par

\[
C^*=\{y\in\mathbb R^n:\langle y,x\rangle\geq0\ \forall x\in C\}.
\]

**(1)** Montrer que $C^*$ est un cône convexe fermé, même si $C$ n’est pas convexe.

**(2)** Montrer que si $C_1,C_2$ sont des cônes convexes tels que $C_1\subseteq C_2$, alors $C_2^*\subseteq C_1^*$.

**(3)** Montrer que $(L^n)^*=L^n$ avec

\[
L^n=\{(x,t)\in\mathbb R^n\times\mathbb R:\|x\|\leq t\}.
\]

**(4)** Montrer que le cône dual de $K=\{(x,t):\|x\|_1\leq t\}$ est

\[
K^*=\{(x,t):\|x\|_\infty\leq t\}.
\]

> **Démonstration 12 · Correction de l’exercice 12**
>
> **(1)** On a $C^*=\bigcap_{x\in C}\{y:\langle y,x\rangle\geq0\}$. Chaque demi-espace est un cône convexe fermé. Leur intersection possède les trois propriétés. Cette preuve ne suppose aucune convexité de $C$.
>
> **(2)** Soit $y\in C_2^*$. Pour tout $x\in C_1$, on a $x\in C_2$, donc $\langle y,x\rangle\geq0$. Ainsi $y\in C_1^*$.
>
> **(3)** Soient $(y,s),(x,t)\in L^n$. Par Cauchy-Schwarz et puisque $s,t\geq0$,
>
> \[
> \langle y,x\rangle+st\geq-\|y\|\|x\|+st\geq0.
> \]
>
> Donc $L^n\subseteq(L^n)^*$. Réciproquement, soit $(y,s)\in(L^n)^*$. Par définition, $\langle y,x\rangle+st\geq0$ pour tout $(x,t)\in L^n$. Pour déduire $s\geq\|y\|$, choisissons $t=1$ et cherchons le plus petit produit scalaire sous $\|x\|\leq1$. Le cas d’égalité de Cauchy-Schwarz indique $x=-y/\|y\|$ si $y\ne0$. On obtient $-\|y\|+s\geq0$. Si $y=0$, le choix $(0,1)$ donne $s\geq0$. Donc $(y,s)\in L^n$ et $(L^n)^*=L^n$.
>
> **(4)** Soit $(y,s)$ tel que $s\geq\|y\|_\infty$. Pour $(x,t)\in K$,
>
> \[
> \langle y,x\rangle+st\geq-\|y\|_\infty\|x\|_1+st\geq0.
> \]
>
> Donc $(y,s)\in K^*$. Réciproquement, soit $(y,s)\in K^*$. Pour obtenir une borne sur $\|y\|_\infty$, fixons $i$ et testons la définition contre $(e_i,1)$ et $(-e_i,1)$, qui appartiennent à $K$ car $\|\pm e_i\|_1=1$.
>
> \[
> s+y_i\geq0\quad\text{et}\quad s-y_i\geq0\implies s\geq|y_i|.
> \]
>
> Comme $i$ est arbitraire, $s\geq\max_i|y_i|=\|y\|_\infty$. Ainsi $K^*=\{(y,s):\|y\|_\infty\leq s\}$.
