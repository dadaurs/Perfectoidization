# Q2. Results on the stage and vanishing conjectures

Companion to [Q2](Q2-stages-and-vanishing.md). Notation as there and in [the graded-pieces note](../diagonal-graded-pieces.md): $G=\mu_{p^\infty}^g$ unless stated otherwise, $B=\widehat\bigoplus_{\rho\in\Lambda^g}y_\rho C$ with $C=B_0^{\widehat\otimes g}$, $\operatorname{ord}_n(x)=\min(p^n,\operatorname{ord}_u z^{p^n})$, $K_{n,1}=\{\operatorname{ord}_n\ge p^n\}$, $\operatorname{loss}_n(x)=p^{n-1}-\operatorname{ord}_{n-1}(x)$ for $x\in K_{n,1}$. For a polynomial $h\in k[x_1,\dots,x_g]$ put $\beta_g(h)=\operatorname{ord}_u h(x)\in C$; thus $\beta_1(x^M)=\beta(M)$.

## Summary

| | Statement | Status |
|---|---|---|
| 2.1 | $\operatorname{loss}_n\le 2g-1$ | **Open.** Reduced to level $n$ (Lemma 1), so each stage is a finite computation; complete for $g=2$, $(p,n)=(3,2),(3,3),(5,2)$. The uniform Cartier form of the bound is **false** (Proposition 3). No counterexample in the extremal family $\mathbb G_k$. |
| 2.2 | lower bound $\operatorname{ord}_n\ge\beta(\lfloor p^nw\rfloor)-3(g-1)$ | **False** (Theorem 2): the deficiency is unbounded, even for canonical lifts; $\{w\ge1\}\not\subseteq K_{n,1}$ for every $n\ge1$. The upper bound stands. |
| 2.3 | $M\cap V_N\subseteq I_{N+1}$ | Open. Equivalent to a statement on integral polynomials (Remark 4); data unchanged. |
| 2.4 | $\operatorname{gr}_n\neq0$, $n\ge2$ | $\operatorname{gr}_1$ part proved (Prop. 9.4). Stable under products (Remark 5). General $G$ open. |

## 1. Reduction of 2.1 to level $n$

For $x\in V_N$ write $x^{p^{n-1}}=\sum_\rho y_\rho h_\rho(x)$ and $x^{p^n}=\sum_{\rho'}y_{\rho'}H_{\rho'}(x)$, with $h_\rho,H_{\rho'}$ polynomials whose exponents are $<p^{n-1}$, resp. $<p^n$. Since $y_\rho^p=y_{\{p\rho\}}x^{\lfloor p\rho\rfloor}$,
$$H_{\rho'}=\sum_{s\in\{0,\dots,p-1\}^g}x^s\,h_{(\rho'+s)/p}^{(p)}(x^p),\tag{1.1}$$
the decomposition of $H_{\rho'}$ in the basis $x^s$ of $k[x]$ over $k[x^p]$; here $h^{(p)}$ raises coefficients to the $p$-th power. As $B$ is the completed direct sum of the $y_\rho C$, $\operatorname{ord}_n(x)=\min(p^n,\min_{\rho'}\beta_g(H_{\rho'}))$ and $\operatorname{ord}_{n-1}(x)=\min(p^{n-1},\min_\rho\beta_g(h_\rho))$. The Frobenius of $k$ acts on $C=C_{\mathbf F_p}\otimes_{\mathbf F_p}k$ by ring automorphisms fixing $u$, so $\beta_g(h^{(p)})=\beta_g(h)$.

**Lemma 1.** Let $\Lambda_n(p,g)=\sup\{\operatorname{loss}_n(x):x\in K_{n,1}\}$. Then $\Lambda_n$ equals
$$\max\Big\{p^{n-1}-\min_s\min\big(p^{n-1},\beta_g(C_sH)\big)\ :\ H\in k[x],\ \deg_{x_i}H<p^n,\ \beta_g(H)\ge p^n\Big\},$$
where $C_sH$ denotes the $s$-component in (1.1). The supremum is attained on $V_n$.

*Proof.* By (1.1) each $h_\rho$ is a component of exactly one $H_{\rho'}$, so $\operatorname{loss}_n(x)$ is the maximum over $\rho'$ of the displayed quantity for $H=H_{\rho'}$. Conversely, for $H=\sum_Ma_Mx^M$ put $x'=\sum_Ma_M^{1/p^n}x^{M/p^n}\in V_n$. Then $x'^{p^n}=H$ has one slot, and $x'^{p^{n-1}}=\sum_sy_{s/p}\,h'_s$ with $H=\sum_sx^s(h_s'^{(p)})(x^p)$; by uniqueness of (1.1), $h'_s=C_sH$ up to the coefficient twist. $\square$

**Consequence.** The computations of `scripts/stage_vs_diagonal.py` on $V_n$ determine $\Lambda_n$ at **all** levels: for $g=2$, $\Lambda_2(3)=2$, $\Lambda_3(3)=3$, $\Lambda_2(5)=3$. The rows of the Q2 table with $n>N$ are only lower bounds for $\Lambda_n$.

## 2. The line products and the failure of 2.2

Let $g=2$ and let $\mathbb G_k=\prod_{[a:b]\in\mathbf P^1(\mathbf Z/p^k)}\ell_{[a:b]}$ be the line product of [Q4, 4.3]; $w(\mathbb G_k)=2p^k+(k-1)(p-1)p^{k-1}$.

**Lemma 2.1.** The coefficient of $x_1^{p^{k-1}}x_2^{p^k}$ in $\mathbb G_k$ is $\pm1$.

*Proof.* The monomial has the least total degree $p^k+p^{k-1}$ occurring, so its coefficient is read off from the product of the lowest forms: $\operatorname{in}\ell_{[1:b]}=bx_1-x_2$ and $\operatorname{in}\ell_{[a:1]}=x_1$ for $p\mid a$. Hence
$$\operatorname{in}\mathbb G_k=x_1^{p^{k-1}}\prod_{b=0}^{p^k-1}(bx_1-x_2)=\pm\big(x_1(x_2^p-x_1^{p-1}x_2)\big)^{p^{k-1}}=\pm\big(x_1^{p^{k-1}}x_2^{p^k}-x_1^{p^k}x_2^{p^{k-1}}\big).\ \square$$

**Lemma 2.2 (lonely monomial).** Let $z$ be the lift of $\mathbb G_k^{1/p^k}$ obtained from $x_i^{1/p^k}\mapsto Z_i^{1/p^k}-1$. Then $\operatorname{ord}_uz\le1$.

*Proof.* A monomial $x^{\mu/p^k}$ lifts to $y_{\{\mu/p^k\}}x^{\lfloor\mu/p^k\rfloor}$. In the slot $\rho=(1/p,0)$ the monomial of Lemma 2.1 contributes $\pm y_\rho x_2$; every other contribution is $y_\rho x^M$ with $M\ne(0,1)$, and $M\ne(0,0)$ because $\mathbb G_k$ has no monomial of degree $p^{k-1}$. Expand in the basis $W_{n_1}\otimes W_{n_2}$ of $C$. The point $Z=1$ of the envelope ($w_j\mapsto0$) shows that $x^{M_1}$ has no $W_0$-component when $M_1\ge1$, and $x^{M_2}$ has $W_1$-coefficient of order $\ge\beta(M_2)\ge2$ when $M_2\ge2$. The $W_0\otimes W_1$-coefficient of the slot is therefore $\pm u$ plus terms of order $\ge2$. $\square$

**Theorem 2.** For $j\ge0$ and $k\ge1$ let $f=\mathbb G_k^{1/p^{k+j}}$ and let $f^c$ be its canonical lift (the monomials of $f$ with all exponents $<1$). Then $\operatorname{ord}_j(f)\le1$, while
$$w(f)=\frac{2+(k-1)(p-1)/p}{p^j},\qquad w(f^c)\ge\min(w(f),1).$$
Consequently, for every $n\ge1$ there are elements with $w(f^c)\ge1$ and $\operatorname{ord}_n(f)\le1$. Thus $\{w\ge1\}\not\subseteq K_{n,1}$ for all $n\ge1$, the inclusion $\{w\ge c_n+\kappa/p^n\}\subseteq K_{n,1}$ fails for every $\kappa\le p^{n-1}-1$, and the lower bound of 2.2 fails for every $n\ge2$ (and $n=1$, $p\ge5$), with deficiency at least $p^n-1$.

*Proof.* $\operatorname{ord}_j(f)=\min(p^j,\operatorname{ord}_u z)$ with $z$ as in Lemma 2.2. The formula for $w(f)$ is $w(\mathbb G_k)/p^{k+j}$. The difference $f-f^c$ is a combination of monomials $x^\lambda$ with some $\lambda_i\ge1$, and $\operatorname{ord}_a(x^\lambda)\ge|\lambda|\ge1$; since $w$ is a minimum of valuations, $w(f^c)\ge\min(w(f),1)$. Given $n=j$, choose $k$ with $2+(k-1)(p-1)/p\ge p^n$. For $n\ge2$ and $p\ge3$, $\beta(p^n)-3=p^n+(p^n-1)/(p-1)-3\ge p^n$, so 2.2 would give $\operatorname{ord}_n(f)=p^n$. $\square$

**Integral stages.** The deficiency already exceeds $3(g-1)$ at the integral stage $n=N$, where no slots are present. $f=\mathbb G_2^{1/p^4}$ is its own canonical lift in $V_4$ for $p=3,5$, and
$$\operatorname{ord}_4(f)=\beta_2(\mathbb G_2)=\begin{cases}30<\beta(24)-3=32,&p=3,\\ 80<\beta(70)-3=84,&p=5.\end{cases}$$
So $\beta_g(H)\ge\beta(w(H))-3(g-1)$ fails for integral $H$ (defects $5$ and $7$).

**Remark.** The Q2 data ($\{w\ge8/9\}\subseteq K_{2,1}$ at $(3,2)$, $\{w\ge23/25\}\subseteq K_{2,1}$ at $(5,2)$) are correct at those levels; the counterexamples live at level $N=n+k$. The upper bound $\operatorname{ord}_n(f)\le\beta(\lfloor p^nw(f)\rfloor)$ is unaffected.

**The orbit of $\mathbb G_k$.** Put $s_i(k)=\operatorname{ord}_u$ of the lift of $\mathbb G_k^{1/p^{k-i}}$, so that $\operatorname{ord}_{j+i}(\mathbb G_k^{1/p^{k+j}})=\min(p^{j+i},s_i(k))$. Computed with `scripts/slot_orders.py` (engine checked against `stage_vs_diagonal.tests` on 900 random orders):

| $p$ | $k$ | $s_0,s_1,s_2,s_3$ | upper bounds $\beta(\lfloor w(\mathbb G_k)/p^{k-i}\rfloor)$ |
|---|---|---|---|
| 3 | 2 | 1, 6, 30 | 2, 11, 35 |
| 3 | 3 | 1, 6, 30, $\ge40$ | 4, 14, 44, 134 |
| 3 | 4 | 1, 6, 30, 120 | 5, 17, 53, 161 |
| 5 | 1 | 1, 11 | 2, 12 |
| 5 | 2 | 1, 10, 80 | 2, 17, 87 |
| 5 | 3 | 1, 10, 80 | 2, 22, 112 |

So $s_1=2p$ for $k\ge2$, and $s_2=30$ for $p=3$, $s_2=80$ for $p=5$, for $k\ge2$: the first terms stabilise in $k$ while the upper bounds grow linearly. For $p=3$ the pair $(s_1,s_2)=(6,30)$ gives $\operatorname{loss}_3(\mathbb G_k^{1/3^{k+1}})=9-6=3=2g-1$: the bound of 2.1 is attained by this family.

## 3. 2.1 cannot be proved by a uniform Cartier estimate

By Lemma 1, 2.1 says: $\beta_g(H)\ge p^n\Rightarrow\beta_g(C_sH)\ge p^{n-1}-(2g-1)$. A natural strengthening is $\beta_g(H)\ge pm\Rightarrow\beta_g(C_sH)\ge m-(2g-1)$ for all $m$; for $g=1$ it holds with defect $1$ (the $x$-adic order commutes with (1.1) and $\beta(pM'+s)-p\beta(M')\le2p-1$).

**Proposition 3.** For $g=2$, $p=3$ the strengthening fails for $m=10$.

*Proof (computation).* All slots of $\mathbb G_3^{1/3}$ have $\beta_2\ge30=3\cdot10$, and some slot of $\mathbb G_3^{1/9}$, a component $C_sH$ of one of them, has $\beta_2=6=10-4$. $\square$

At $m=9$ the same pair gives $6=9-3$. So 2.1 holds in this family only because the thresholds are powers of $p$: the Nygaard jump $\operatorname{ord}(z^{p^n})-p\operatorname{ord}(z^{p^{n-1}})$ is $12>2gp-1$ along $6\to30$. Any proof has to use the thresholds $p^n$, or a finer invariant than $\beta_g$ of the components.

**What 2.1 needs (precise step).** For $g\ge2$, a description of the ideals $J_m=\{h\in k[x]:\beta_g(h)\ge m\}$ of $k[x_1,\dots,x_g]$. They are not monomial ($\beta_2(L_2)>\beta$ of its monomials), they are $\mathrm{GL}_g(\mathbf Z_p)$-stable, and $J_m\subseteq\{w\ge\beta^{-1}(m)\}$. The question is how $J_{p^n}$ meets $\bigoplus_sx^s\,k[x^p]^{(p)}$.

## 4. Remarks on 2.3 and 2.4

**Remark 4 (2.3).** For $x\in V_N$, $x^{p^N}=H$ is one integral slot. So $M\cap V_N\subseteq I_{N+1}$ says: if $\beta_g(H^{(p^j)}(x^{p^j}))\ge p^{N+j}$ for some $j$, then $\beta_g(H^{(p)}(x^p))\ge p^{N+1}$ and $\beta_g(H)\ge p^N-N-1$. For $x\in M\cap V_N$ one has $p^Nw\ge p^N-p^{N-1}+1$, hence $\beta(p^{N+1}w)\ge p^{N+1}+p+1$ and $\beta(p^Nw)\ge p^N+1$. Thus 2.3 would follow from an integral sandwich $\beta_g(H)\ge\beta(w(H))-c$ with $c\le\min(p+1,N+2)$, needed only for $w(H)$ close to $p^N(1-1/p)$. It cannot hold uniformly in $w$: $\mathbb G_2$ has defect $7>p+1$ at $p=5$ (§2). Theorem 2 does not bear on 2.3, since its counterexamples are not integral at the relevant stage. The $\mathbb G_k$ family satisfies 2.3 trivially (e.g. $\mathbb G_3^{1/81}\in I_3$ at $p=3$).

**Remark 5 (2.4).** $\operatorname{gr}_1=\mathfrak a^p$ is $0$ iff $g=1$ by Prop. 9.4. If $G=G'\times G''$, the inclusion and projection make $R_{G'}$ a retract of $R_G$ compatibly with $D_n$, so $\operatorname{gr}_n(G')$ is a direct summand of $\operatorname{gr}_n(G)$. Hence $\operatorname{gr}_n\ne0$ for $n\ge2$ for products with a factor $\mu_{p^\infty}$ or the Lubin–Tate law $[p](Y)=pY+Y^q$. For a general $G$ the ring $B$ mod $u^{p^n}$ depends on $G$ beyond $B/u=\mathrm{dR}_{A/k}$, and no general argument is available.

## Log

* **Refuted** 2.2 (lower bound, all forms tried: any lift, canonical lift, and the inclusion form). Mechanism: a monomial alone in its slot at stage $j$ keeps $\operatorname{ord}_j\le1$ while $w$ is large.
* **Proved** Lemma 1 (stage $n$ is decided at level $n$).
* **Refuted** the uniform Cartier form of 2.1 (Proposition 3).
* **Dead end.** Bounding the Nygaard jump of leading terms: in $B_0$, $\operatorname{ord}(w_1^p)=1$ with leading term $-\bar w_0$, so Frobenius shifts digits down, but after cancellation leading terms leave $\operatorname{span}\{\bar w_0^e\}$ and the jump is not bounded by $2gp-1$ (jump $12$ at $p=3$).
* **Dead end.** "Bounded loss for all of $B$": the defect between $\operatorname{ord}_u$ and the spectral order is unbounded on $B$ (elements $\prod_j w_j^{e_j}$ with many high digits), so 2.1 must use that $z$ lifts an element of $A$.
* **Open, next computation.** $\Lambda_4(3,2)$ needs the $6561$-dimensional $V_4$; $\Lambda_3(5,2)$ needs $V_3$ of dimension $15625$.
