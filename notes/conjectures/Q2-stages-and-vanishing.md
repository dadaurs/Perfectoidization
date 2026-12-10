# Q2. Which stages vanish; the diagonal ideals against the Frobenius stages

Status: **2.1 is false ([Q2-bounded-loss-refuted](Q2-bounded-loss-refuted.md), checked in [Q2-results](Q2-results.md) §5); the lower bound in 2.2 is false (Q2-results, Theorem 2); 2.3–2.4 are open; 2.5 collects what is known about vanishing.** Notation of [the graded-pieces note](../diagonal-graded-pieces.md): $\operatorname{ord}_k(x)=\max\{j\le p^k:z^{p^k}\in d^jB\}$, $K_{n,1}=\{\operatorname{ord}_n\ge p^n\}$ the Frobenius stage (§7.1), and by (10)
$$I_n=\{x\in K_{n,1}:\ \operatorname{ord}_{n-1}(x)\ge p^{n-1}-n\},\qquad K_{n-1,1}\subseteq I_n\subseteq K_{n,1}.$$
For $x\in K_{n,1}\smallsetminus K_{n-1,1}$ call $\operatorname{loss}_n(x)=p^{n-1}-\operatorname{ord}_{n-1}(x)\ge1$. Thus $I_n=\{x\in K_{n,1}:\operatorname{loss}_n(x)\le n\}$. $w$ is the line order of [Q4](Q4-mod-p-fibre.md).

## 2.1 Conjecture (bounded loss)

**Update 2026-12-08: false.** See [Q2-bounded-loss-refuted.md](Q2-bounded-loss-refuted.md): $\Lambda_2(p,2)\ge\frac{p+1}2$ for odd $p$ (so the bound $2g-1$ fails at stage $2$ for $p\ge7$), and $\operatorname{loss}_3\ge8$ for $p=5$, $\operatorname{loss}_4\ge6$ for $p=3$; in particular $I_n\ne K_{n,1}$ at $(p,n)=(7,2),(5,3),(3,4)$. The statement below is kept for the record; the monomial case and the data are correct.

For $G$ of dimension $g$ and every $n\ge1$: $\operatorname{loss}_n(x)\le2g-1$ for all $x\in K_{n,1}$. Consequently
$$I_n=K_{n,1}\quad\text{for all }n\ge2g-1,$$
so from stage $2g-1$ on the reduced diagonal filtration is the Frobenius-stage filtration $K_{n,1}=\ker(A\to B_n/p)$ and the second condition of (10) is void.

**Proved for monomials of $\mu^g_{p^\infty}$.** Write $M_i=\lfloor p^n\lambda_i\rfloor=pM_i'+s_i$, $M_i'-1=(p-1)a_i+r_i$. Then $\beta(M_i)-p\beta(M_i')=s_i+r_i+1+\lfloor(r_i+s_i)/(p-1)\rfloor\le2p-1$, so $\sum_i\beta(M_i)\ge p^n$ forces $\sum_i\beta(M_i')\ge p^{n-1}-g(2p-1)/p>p^{n-1}-2g$.

**The condition in (10) is not void for small $n$.** For $\mu^2$, $p=5$, level $N=2$: $\dim K_{2,1}\cap V_2=451$ but $\dim I_2\cap V_2=435$; the difference consists of classes of loss $3>n=2$. For $p=3$ no loss-3 class exists at $n=2$ and $I_n=K_{n,1}$ in all computed cases.

**Data** (`scripts/stage_vs_diagonal.py`; $\dim\{x\in K_{n,1}:\operatorname{loss}\le i\}\cap V_N$ for $i=0,1,2,\dots$):

| $(p,N)$ | $n=2$ | $n=3$ | $n=4$ |
|---|---|---|---|
| $(3,2)$ | 27, 51, 56 | 56, 58 | |
| $(3,3)$ | 243, 459, 504 | 504, 546, 569, 579 | 579, 582, 587, 591 |
| $(5,2)$ | 250, 370, 435, **451** | 451, 458, 462 | |

In every row the sequence is constant from $i=3=2g-1$ on. For $g=1$ ($\mu_{p^\infty}$ and the law $[p](Y)=pY+Y^q$) the loss is always $1$.

**Approach for general $G$.** The statement is $N_{pm}/p\subseteq d^{\,m-(2g-1)}B+\dots$, a comparison of the Nygaard filtration with the $d$-adic filtration in a prism whose conjugate graded pieces are $\Gamma^j$ of a module of rank $g$.

## 2.2 Conjecture (the stages are $w$ up to bounded rounding), $G=\mu^g$

For $f\in A$,
$$\beta\big(\lfloor p^nw(f)\rfloor\big)-3(g-1)\ \le\ \operatorname{ord}_n(f)\ \le\ \beta\big(\lfloor p^nw(f)\rfloor\big),\qquad\beta(M)=\Big\lceil\frac{pM}{p-1}\Big\rceil-1 .$$
The upper bound holds by functoriality along the lines $\iota_a$ and Theorem 3.3 of the graded-pieces note. The lower bound holds for monomials ($\lfloor p^n|\lambda|\rfloor-\sum\lfloor p^n\lambda_i\rfloor\le g-1$ and $\beta$ is superadditive up to $g-1$). In particular
$$\{w\ge c_n+\tfrac{\kappa}{p^n}\}\subseteq K_{n,1}\subseteq\{w\ge c_n\},\qquad c_n=1-\tfrac1p+\tfrac1{p^n},$$
with $\kappa$ depending only on $g$ and $p$.

**Data** (`scripts/sandwich.py`, $(p,N)=(3,2)$): $\{w\ge8/9\}\subseteq K_{2,1}\subseteq\{w\ge7/9\}$ with dimensions $52\le56\le58$, both inclusions strict; $K_{3,1}\cap V_2=\{w\ge7/9\}\cap V_2$. For $(5,2)$: $\{w\ge23/25\}\subseteq K_{2,1}\subseteq\{w\ge21/25\}$ with dimensions $433\le451\le462$, and $23/25$ is the least such threshold, so the deficiency $3=3(g-1)$ is attained ($\beta(22)=27=p^2+2$, $\beta(23)=28$); $K_{3,1}\cap V_2=\{w\ge21/25\}\cap V_2$.

## 2.3 Conjecture (finite-level stabilisation), $G=\mu^g$

$M\cap V_N\subseteq I_{N+1}$ for $g=2$, and $I_N\cap V_N\subsetneq M\cap V_N$ for $N\ge2$. So an element of level $N$ of the mod $p$ fibre enters the filtration by stage $N+1$, and $\operatorname{gr}_n\cap(\text{level }N)=0$ for $n>N+1$. For $g=1$ the bound is $N$. (Follows from 2.2 for $p+1\ge3(g-1)$.)

**Data:** $\dim I_n\cap V_N$ equals $\dim M\cap V_N$ first at $n=N+1$ for $(p,N)=(3,2),(3,3),(5,2)$.

## 2.4 Conjecture (no global vanishing)

For every connected $G$ over unramified $K$: $\operatorname{gr}_1=0$ iff $g=1$, and $\operatorname{gr}_n\ne0$ for all $n\ge2$.

**Known.** $\operatorname{gr}_1=\mathfrak a^p$ (Prop. 9.4). $\operatorname{gr}_n\ne0$, $n\ge2$: $\mu_{p^\infty}$; the law $[p](Y)=pY+Y^q$; $\mu^g$ (retract onto a factor). Not known for a general $G$; a route is to show $I_n\ne M$ for every $n$ using elements of $M$ of level $\to\infty$ and 2.3-type bounds.

## 2.5 What vanishes

* Integrally $H^0(Q_n)=0$ for all $n$ (Lemma 9.3).
* $\operatorname{gr}_1=0$ iff $g=1$.
* Kernel part: $\operatorname{gr}_n^J=0$ for all $n$ iff $g=1$; for $g\ge2$ it is conjecturally nonzero for all $n$ ([Q3](Q3-katz-kernel.md), 3.5).
* Only the weights $L_1,\dots,L_{2g-1}$ of Prop. 9.2 contribute to $\operatorname{gr}_n=I_n/I_{n-1}$ (2.1), not all of $L_1,\dots,L_n$; see [Q1](Q1-cotangent-complex.md).

## Log

* **Refuted.** The lower bound of 2.2 and the inclusion $\{w\ge c_n+\kappa/p^n\}\subseteq K_{n,1}$: roots of the line products $\mathbb G_k$ ([Q2-results](Q2-results.md), §2).
* **Refuted.** The uniform Cartier form of 2.1 (Q2-results, Proposition 3), and 2.1 itself: $\Lambda_2(p,2)\ge\frac{p+1}2$, losses $8$, $6$ at $(p,n)=(5,3),(3,4)$ ([Q2-bounded-loss-refuted](Q2-bounded-loss-refuted.md)).

* **Refuted.** "$I_n=K_{n,1}$ for all $n$" (true for $g=1$): fails for $\mu^2$, $p=5$, $n=2$.
* **Refuted.** "$K_{n,1}=\{w\ge c_n\}$": fails for $\mu^2$, $p=3$, $n=2$ ($56\ne58$).
