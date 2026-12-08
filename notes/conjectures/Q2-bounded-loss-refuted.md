# Q2, stuck step: the ideals $\{\beta_g\ge m\}$ and the failure of bounded loss

Companion to [Q2](Q2-stages-and-vanishing.md) and to `Q2-results.md` (branch `claude/project-thread-fdk2w9`), whose notation is kept: $G=\mu_{p^\infty}^2$, $B=\widehat\bigoplus_\rho y_\rho C$, $C=B_0\widehat\otimes B_0$, $\beta_2(h)=\operatorname{ord}_uh(x)$ for $h\in k[x_1,x_2]$, $\beta(M)=\lceil pM/(p-1)\rceil-1$, $\operatorname{loss}_n(f)=p^{n-1}-\operatorname{ord}_{n-1}(f)$ for $f\in K_{n,1}$, $\Lambda_n(p,g)=\sup\operatorname{loss}_n$. For an element $F$ of $k[x_1^{1/p^\infty},x_2^{1/p^\infty}]$ write $\operatorname{ord}_B(F)$ for the $u$-order of its lift $x_i^{1/q}\mapsto Z_i^{1/q}-1$; thus $\operatorname{ord}_n(f)=\min(p^n,\operatorname{ord}_B(f^{p^n}))$. $\mathbb G_k$ is the line product over $\mathbf P^1(\mathbf Z/p^k)$, with the lifts $Z_1^b-Z_2$ ($0\le b<p^k$) and $Z_1-Z_2^a$ ($0\le a<p^k$, $p\mid a$).

## Outcome

**Conjecture 2.1 (bounded loss, $\operatorname{loss}_n\le2g-1$) is false**, and so is its consequence $I_n=K_{n,1}$ for $n\ge2g-1$.

| | Statement | Status |
|---|---|---|
| Thm 1.2 | $\beta_2(\mathbb G_1)=2p+1$ for every odd $p$ | **Proved** |
| Cor 1.3 | $\Lambda_2(p,2)\ge\frac{p+1}2$; so 2.1 fails at stage $2$ for every $p\ge7$ | **Proved**; equality for $p=3,5,7$ by exhaustion at level $2$ |
| Prop 2.2 | $\operatorname{ord}_B(F)\le v(F(z))$ for $z$ in the $J$-th thickening of the Tate module | **Proved** |
| §3 | $\operatorname{loss}_3\ge8$ for $p=5$; $\operatorname{loss}_4\ge6$ and $\operatorname{loss}_5\ge11$ for $p=3$; $\operatorname{loss}_2=4$ for $p=7$ | **Computed** (explicit elements, `scripts/loss_counterexample.py`); $\beta_2(H)\ge p^n$ also follows from additivity and $\beta_2(\mathbb G_2)$ |
| §4 | $\Lambda_n(p,2)\to\infty$ with $n$ for each $p$ | **Open**; reduced to $\beta_2(\mathbb G_k)\ge(k+1)p^k$, $k\ge2$ |

The ideals $J_m=\{\beta_2\ge m\}$ are not described in closed form. What is obtained is a method for each direction: lower bounds by congruences modulo $\Phi_p(Z_1)$ (§1), upper bounds by evaluation (§2). Together they locate the loss: it is the jump $\tfrac1p\beta_2(H)-\min_s\beta_2(C_sH)$ of a line product, which is about $p^{k-1}$ for $\mathbb G_k$ and is not bounded.

## 1. The first line product

Write $q=Z_1=1+x_1$, $Y=Z_2=1+x_2$, and $F_p=\prod_{b=0}^{p-1}(Y-q^b)$, so that $\mathbb G_1=\pm x_1F_p$. Recall that in $B_0$, with $x=uw_0$ and $\delta(x)=\frac{(1+x)^p-1-x^p}p$,
$$x^p=u^{2p}w_1-u^p\delta(x).\tag{1.1}$$

**Lemma 1.1.** In $\mathbf Z[q,Y]$ there is $\Theta$ of $Y$-degree $\le p-1$ with $\Theta(1,1)=0$ and
$$F_p=Y^p-1+\Phi_p(q)\,\Theta,\qquad \Theta(q,q^c)=-(q-1)\,[c]_{q^p}\quad(0\le c<p),$$
where $[c]_q=(q^c-1)/(q-1)$.

*Proof.* Modulo $\Phi_p(q)$ the powers $q^b$ are the $p$-th roots of unity, so $F_p\equiv Y^p-1$; as $\Phi_p$ is monic, the quotient $\Theta$ is integral. Setting $Y=q^c$ gives $0=q^{cp}-1+\Phi_p(q)\Theta(q,q^c)$ and $(q^{cp}-1)/\Phi_p(q)=(q-1)[c]_{q^p}$. At $q=Y=1$: $0=p\,\Theta(1,1)$. $\square$

**Theorem 1.2.** For every odd prime $p$, $\beta_2(\mathbb G_1)=2p+1$.

*Proof of $\ge$.* Reduce Lemma 1.1 mod $p$: $\Phi_p(q)=x_1^{p-1}$, so $x_1F_p=x_1x_2^p+x_1^p\bar\Theta$. By (1.1) in both variables,
$$x_1F_p=u^{2p}\big(x_1w_{1,2}+w_{1,1}\bar\Theta\big)-u^p\,\Psi,\qquad\Psi=x_1\delta(x_2)+\delta(x_1)\bar\Theta .$$
Since $x_1$ and $\bar\Theta\in(x_1,x_2)$ lie in $uC$, the first term lies in $u^{2p+1}C$. For the second, lift to $\mathbf Z[q,Y]$: $p\,x_1\delta(x_2)=(q-1)\big(Y^p-1-(Y-1)^p\big)$ and $p\,\delta(x_1)=(q-1)\big(\Phi_p(q)-(q-1)^{p-1}\big)$, hence by Lemma 1.1
$$\tilde\Psi=(q-1)\tilde\Psi_1,\qquad p\,\tilde\Psi_1=F_p-(Y-1)^p-(q-1)^{p-1}\Theta .$$
$\tilde\Psi_1$ has $Y$-degree $\le p-1$, and at $Y=q^c$
$$p\,\tilde\Psi_1(q,q^c)=-(q^c-1)^p+(q-1)^p[c]_{q^p}=(q-1)^p\big(\varphi([c]_q)-[c]_q^p\big)=p\,(q-1)^p\,\delta([c]_q).$$
Lagrange interpolation at the $p$ nodes $q^c$, whose differences are $q^c-q^{c'}=\pm q^{\min}(q-1)[|c-c'|]_q$, gives
$$\tilde\Psi_1=(q-1)\sum_{c=0}^{p-1}\kappa_c\prod_{c'\ne c}(Y-q^{c'}),\qquad\kappa_c\in\mathbf Z[q^{\pm1}]\big[[m]_q^{-1}:1\le m<p\big].$$
In $C$ the elements $Z_1$ and $[m]_{Z_1}$ ($m<p$) are units, and each $Z_2-Z_1^{c'}=Z_1^{c'}(Z_2Z_1^{-c'}-1)$ lies in $(x_1,x_2)C\subseteq uC$. Hence $\Psi\in x_1^2u^{p-1}C\subseteq u^{p+1}C$ and $x_1F_p\in u^{2p+1}C$.

*Proof of $\le$.* Proposition 2.2 with $J=1$ at the point $z=(\epsilon,1+\eta)$, $v(\eta)=p$: the factor $Z_2-1$ has valuation $p$ and each of the other $p$ factors has valuation $\frac p{p-1}$, so $v(\mathbb G_1(z))=2p+1+\frac1{p-1}<p^2$. $\square$

**Corollary 1.3.** Let $p$ be odd, $e=\frac{p-1}2$, $H=\mathbb G_1^{\,e}\,x_1^{e+1}$ and $f=H^{1/p^2}$. Then
$$\operatorname{ord}_2(f)=p^2,\qquad\operatorname{ord}_1(f)=\frac{p-1}2,\qquad\operatorname{loss}_2(f)=\frac{p+1}2 .$$
Hence $\Lambda_2(p,2)\ge\frac{p+1}2$, which exceeds $2g-1=3$ for $p\ge7$.

*Proof.* $\beta_2(H)\ge e(2p+1)+\beta(e+1)=e(2p+1)+e+1=p^2$. The initial form of $H$ is $\pm x_1^{e+1}(x_1x_2^p-x_1^px_2)^e$, of degree $d_0=p(e+1)$; its monomials are $x^\mu$ with $\mu=(e+1+j+p(e-j),\,pj+e-j)$, $0\le j\le e$, with coefficients $\pm\binom ej\ne0$. The lift of $x^{\mu/p}$ is $y_{\{\mu/p\}}x^{\lfloor\mu/p\rfloor}$, and $|\lfloor\mu/p\rfloor|=e$ for $j<e$. Every monomial of $H$ has degree $\ge d_0$, hence contributes to its slot a monomial of degree $\ge\lceil(d_0-2(p-1))/p\rceil=e$, and the monomial $x^{\lfloor\mu/p\rfloor}$ of the slot $\{\mu/p\}$ comes from $x^\mu$ alone. Since $\beta_2$ is the $x$-adic order on polynomials of order $<p$, the least slot order of $H^{1/p}$ is $e$. $\square$

For $p=3,5$ this gives $2,3$, the values of $\Lambda_2$ found in Q2-results by exhaustion. For $p=7$: `loss_counterexample.py 7 0 52 4 1:3:0` returns $49$ and `7 1 8 4 1:3:0` returns $3$.

## 2. Upper bounds: evaluation on thickened Tate modules

Let $K=C^\flat$, with $u\mapsto p^\flat$ and valuation $v$ normalised by $v(u)=1$; $\epsilon=(1,\zeta_p,\zeta_{p^2},\dots)\in\mathcal O_K$, so $v(\epsilon^s-1)=\frac p{p-1}p^{v_p(s)}$ for $s\in\mathbf Z_p\smallsetminus0$. For $J\ge0$ put
$$D_J=\{\epsilon^t(1+\eta):\ t\in\mathbf Z_p,\ \eta\in K,\ v(\eta)\ge p^J\}\subset\mathcal O_K^\times .$$
The $w_j=\delta^j(w_0)$ are polynomials in $x=Z-1$ over $k((u))$ after reduction mod $p$, so $w_j(z)\in K$ is defined for $z\in\mathcal O_K$.

**Lemma 2.1.** If $z\in D_J$ then $w_j(z)\in\mathcal O_K$ for $0\le j\le J$.

*Proof.* The $\delta$-map $\mathfrak S[Z]\to W(\mathcal O_K)$, $u\mapsto[u]$, $Z\mapsto[z]$, extends to $\mathfrak S[Z][\varphi^i(E)^{-1}]_{i\ge0}\to W(K)$, because $\varphi^i(E)=[u^{p^i}]-p$ is a unit of $W(K)$; it is a $\delta$-map and sends $w_j$ to $\delta^j(a)$, $a=([z]-1)/E$. Hence $w_j(z)$ is the reduction mod $p$ of $\delta^j(a)$. Since $\delta(x+p^my)\equiv\delta(x)\pmod{p^{m-1}}$, it suffices to show $a\in W(\mathcal O_K)+p^{J+1}W(K)$. Write $z=\epsilon^t(1+\eta)$; then $[z]-1=([\epsilon^t]-1)[1+\eta]+([1+\eta]-1)$ and $[\epsilon^t]-1\in\ker\theta=E\,W(\mathcal O_K)$. Next $[1+\eta]-1=\sum_{l\ge0}V^l[c_l]$ with $c_l\in\eta\,\mathbf F_p[\eta]$ (Witt subtraction polynomials), and $E^{-1}=\sum_{i\ge0}p^i[u]^{-i-1}$ in $W(K)$. From $p^i=V^iF^i$ and $xV(y)=V(F(x)y)$,
$$\frac{[1+\eta]-1}E=\sum_{i,l\ge0}V^{l+i}\big[b_{l,i}\big],\qquad b_{l,i}=c_l^{\,p^i}u^{-(i+1)p^{l+i}},\qquad v(b_{l,i})\ge p^i\big(p^J-(i+1)p^l\big).$$
For $l+i\le J$ this is $\ge0$, as $i+1\le p^i$. The terms with $l+i>J$ lie in $V^{J+1}W(K)=p^{J+1}W(K)$. $\square$

**Proposition 2.2.** Let $F=\sum_\rho y_\rho h_\rho$ be the lift of an element of $k[x_1^{1/p^\infty},x_2^{1/p^\infty}]$ ($h_\rho\in k[x_1,x_2]$), let $J\ge0$ and $z\in D_J^2$, and let $F(z)$ be the value at the compatible roots of $z$ in $K$. If $v(F(z))<p^{J+1}$, then $\operatorname{ord}_B(F)\le v(F(z))$.

*Proof.* Split $F=F'+F''$, where $F''$ collects the monomials $y_\rho x^M$ with some $M_i\ge p^{J+1}$. As $v(z_i-1)\ge1$, $v(F''(z))\ge p^{J+1}$, so $v(F'(z))=v(F(z))$. Expand $F'=\sum a_{\rho,n}(u)\,y_\rho W_{n_1}W_{n_2}$ with $n_i<p^{J+1}$; then $\operatorname{ord}_B(F')=\min\operatorname{ord}_ua_{\rho,n}$, the $y_\rho(z)$ are units, and $W_n(z_i)\in\mathcal O_K$ by Lemma 2.1. Thus $\operatorname{ord}_B(F')\le v(F(z))<p^{J+1}<\beta(p^{J+1})\le\operatorname{ord}_B(F'')$, and $\operatorname{ord}_B(F)=\operatorname{ord}_B(F')$. $\square$

For $J\ge1$ one has $v(z_i-1)\ge\frac p{p-1}$ and the hypothesis may be weakened to $v(F(z))<\beta(p^{J+1})$.

**Corollary 2.3 (roots of line products).** Let $s_i(k)=\operatorname{ord}_B\big(\mathbb G_k^{1/p^{k-i}}\big)$ as in Q2-results. For $1\le i\le\min(k,p-1)$,
$$s_i(k)\ \le\ p^i\Big(i+1+\frac1{p-1}\Big),\qquad\text{i.e.}\quad s_i(k)\le(i+1)p^i+p^{i-1}+\dots+p+1 .$$

*Proof.* Take $J=i$ and $z=(1+\eta,\epsilon)$ with $v(\eta)=p^i$, $q=p^{k-i}$. The factor $W_1^b-W_2$ ($W=Z^{1/q}$) has valuation $\frac p{(p-1)q}$. The factor $W_1-W_2^a$ takes the value $(1+\eta^{1/q})-\epsilon^{a/q}$, of valuation $\frac1q\min\big(p^i,\frac p{p-1}p^{v_p(a)}\big)$, where $v_p(a)=l$ for $(p-1)p^{k-1-l}$ values of $a$ ($1\le l<k$) and $a=0$ once; the minimum is $\frac{p^{l+1}}{p-1}$ for $l<i$ and $p^i$ for $l\ge i$. Summing,
$$v(F(z))=\frac1q\Big[\frac{p^{k+1}}{p-1}+(i-1)p^k+p^i\big(p^{k-i}-1\big)+p^i\Big]=p^i\Big(i+1+\frac1{p-1}\Big),$$
which is $<\beta(p^{i+1})$ for $i\le p-1$. $\square$

**Comparison with the data.** In all cases of the table of Q2-results in this range the bound is attained or missed by one: $s_1(1)=2p+1$ (equality, Theorem 1.2); $s_1(k)=2p$ for $k\ge2$; $s_2(k)=3p^2+p$ for $p=3,5$; and $s_3(4)=120=4p^3+p^2+p$ for $p=3$, one less than the value $121$ of the formula (outside the proved range by $\frac12$). In particular the linear growth of $s_i(k)/p^i$ in $i$, observed there, is explained: the $u$-order at stage $i$ sees the Tate module only up to the thickening $D_i$, and a line form $Z^c-1$ has valuation at most $p^i$ on $D_i^2$, far below its valuation $\frac p{p-1}p^{v_p(c\cdot t)}$ at the nearby points $t$ of $T$.

**Caveat (recorded dead end).** The bound of Proposition 2.2 is not sharp for products outside the range $v(F(z))<p^{J+1}$: for $p=3$, $\operatorname{ord}_B(\mathbb G_3^{2/3})=61$, close to $2s_2=60$, while the level-$3$ value is $81$. So "$\operatorname{ord}_B\approx$ sup-norm at the smallest admissible level" fails for non-$p$-power exponents; the examples of §3 use integral exponents and additivity instead.

## 3. Counterexamples at stages $3$ and $4$

For $H\in k[x_1,x_2]$ put $f=H^{1/p^n}$; then $\operatorname{ord}_n(f)=\min(p^n,\beta_2(H))$ and $\operatorname{ord}_{n-1}(f)=\min\big(p^{n-1},\min_s\beta_2(C_sH)\big)$ (Q2-results, Lemma 1). Take $H=\mathbb G_k\,x_1^{m_1}x_2^{m_2}$; then $\beta_2(H)\ge\beta_2(\mathbb G_k)+\beta(m_1)+\beta(m_2)$, with $\beta_2(\mathbb G_2)=30,80$ for $p=3,5$ (Q2-results), $\beta_2(\mathbb G_3)=120$ for $p=3$ (`3 0 124 0 3:1:0`) and $\beta_2(\mathbb G_1)=2p+1$.

| $p$ | $n$ | $H$ | $\beta_2(H)$ | $\min_s\beta_2(C_sH)$ | $\operatorname{loss}_n(f)$ |
|---|---|---|---|---|---|
| 7 | 2 | $\mathbb G_1^3x_1^4$ | $49$ (Cor. 1.3) | $3$ (Cor. 1.3) | $4$ |
| 5 | 3 | $\mathbb G_2x_1^{37}$ | $126\ \ (\ge80+46)$ | $19$ | $6$ |
| 5 | 3 | $\mathbb G_2x_1^{19}x_2^{18}$ | $126\ \ (\ge80+23+22)$ | $17$ | $8$ |
| 3 | 4 | $\mathbb G_2x_1^{22}x_2^{13}$ | $82\ \ (\ge30+32+19)$ | $22$ | $5$ |
| 3 | 4 | $\mathbb G_2x_1^{17}x_2^{17}$ | $81$ | $21$ | $6$ |
| 3 | 5 | $\mathbb G_3x_1^{42}x_2^{41}$ | $\ge243\ \ (\ge120+62+61)$ | $70$ | $11$ |

The fourth column is the computed value, with the additive lower bound in brackets where it already reaches $p^n$; the fifth column is computed (`scripts/loss_counterexample.py`, e.g. `5 0 127 19,18 2:1:0` and `5 1 26 19,18 2:1:0`). For the second row Proposition 2.2 gives independently $\min_s\beta_2(C_sH)\le\frac15\big(56.25+46.25\big)=20.5$ (level $1$, $z=(\epsilon,1+\eta)$). For $(p,n)=(7,2)$ the exhaustive method of `stage_vs_diagonal.py` gives $\dim K_{2,1}\cap V_2=1755$ and $\dim\{\operatorname{loss}_2\le i\}\cap V_2=1029,1365,1594,1722,1755$ for $i=0,\dots,4$: a $33$-dimensional space of classes has loss $4$, and $\Lambda_2(7,2)=4=\frac{p+1}2$ by Lemma 1 of Q2-results.

**Consequences.**

1. 2.1 fails for $(p,n)=(7,2),(5,3),(3,4),(3,5)$, and at stage $2$ for all $p\ge7$.
2. $I_n=\{f\in K_{n,1}:\operatorname{loss}_n(f)\le n\}$ is strictly smaller than $K_{n,1}$ at $(p,n)=(7,2)$, $(5,3)$, $(3,4)$, $(3,5)$ (losses $4,8,6,11$). So the second condition of (10) is not void from stage $2g-1$ on; for $p=3$ the first stage where it is not void is $n=4$ (it is void for $n\le3$ by $\Lambda_2(3)=2$, $\Lambda_3(3)=3$).
3. The last bullet of 2.5 ("only the weights $L_1,\dots,L_{2g-1}$ contribute to $\operatorname{gr}_n$") loses its support.

## 4. The mechanism, and what is missing

For $H=\mathbb G_k\cdot(\text{monomial})$ the loss is governed by the **jump** of the line product,
$$\operatorname{jump}_k=\tfrac1p\beta_2(\mathbb G_k)-s_{k-1}(k),\qquad\operatorname{jump}_1=1+\tfrac1p,\quad\operatorname{jump}_2=p+1\ (p=3,5),\quad\operatorname{jump}_3=10\ (p=3),$$
since a monomial factor changes $\beta_2(H)$ and $p\min_s\beta_2(C_sH)$ by nearly the same amount (its own loss is $<2$ per variable, Q2 2.1) and may be chosen to bring $\beta_2(H)$ up to $p^n$ whenever $\beta_2(\mathbb G_k)\le p^n$. The table has losses $\operatorname{jump}_k$ plus the monomial contribution: $4$ at $p=3$, $k=2$ gives $5$–$6$; $6$ at $p=5$, $k=2$ gives $6$–$8$; $10$ at $p=3$, $k=3$ gives $11$.

**Proposition 4.1 (conditional).** Let $2\le k\le p-2$ and suppose $\beta_2(\mathbb G_k)\ge(k+1)p^k$. Then
$$\Lambda_{k+1}(p,2)\ >\ \frac{p-2}{p-1}\,p^{k-1}-1 .$$

*Proof.* By Corollary 2.3, $\beta_2(\mathbb G_k)\le(k+1+\frac1{p-1})p^k\le p^{k+1}$. Put $R=p^{k+1}-\beta_2(\mathbb G_k)\le p^{k+1}-(k+1)p^k$, let $m$ be least with $\beta(m)\ge R$, and $H=\mathbb G_kx_2^m$, $f=H^{1/p^{k+1}}$. Then $\beta_2(H)\ge p^{k+1}$, so $f\in K_{k+1,1}$, and $\frac m{p-1}\le\frac{R+1}p+\frac1{p-1}$. Evaluate $H^{1/p}$ at level $J=k-1$ at the point $z=(1+\eta,\epsilon)$, $v(\eta)=p^{k-1}$: the line product contributes $p^{k-1}(k+\frac1{p-1})$ (the computation of Corollary 2.3 with $i=k-1$) and $x_2^{m/p}$ contributes $\frac m{p-1}$. Hence
$$v\big(H^{1/p}(z)\big)\le kp^{k-1}+\frac{p^{k-1}}{p-1}+p^k-(k+1)p^{k-1}+\frac1p+\frac1{p-1}=p^k-\frac{p-2}{p-1}p^{k-1}+\frac1p+\frac1{p-1}<\beta(p^k),$$
and Proposition 2.2 gives $\operatorname{ord}_k(f)\le\operatorname{ord}_B(H^{1/p})\le v(H^{1/p}(z))$. $\square$

For $p=5$, $k=2$ the hypothesis holds ($80\ge75$) and the bound is $\Lambda_3(5,2)\ge3$; with the true value $80$ in place of $75$ the same argument gives $\ge5$, and the table has $8$.

**Limits of the method.** The evaluation bound certifies a loss only at stage $n=k+1$. For $n>k+1$ the components of $\mathbb G_kx^m$ have order near $p^{n-1}$, the admissible level in Proposition 2.2 is $n-2\ge k$, and there the value of $\mathbb G_k$ is no smaller than $\beta_2(\mathbb G_k)$; yet the loss is there (row $(3,4)$ of the table, with $k=2$). So for fixed $p$ and $n\to\infty$ two things are missing: the lower bound below for all $k$, and an upper bound for the components of $\mathbb G_kx^m$ that does not come from evaluation (for instance a lonely-monomial argument on the leading symbol of a slot of $\mathbb G_k^{1/p}$, as in Q2-results, Lemma 2.2).

So the whole question of the growth of $\Lambda_n$ is reduced to:

> **Missing lower bound.** $\beta_2(\mathbb G_k)\ge(k+1)p^k$ for $k\ge2$. Known: $k=1$ (Theorem 1.2, where $\beta_2=2p+1$); $k=2$, $p=3,5$ by computation ($3p^2+p$); $k=3$, $p=3$ by computation ($120=4p^3+p^2+p$). The upper bound $\beta_2(\mathbb G_k)\le(k+1)p^k+p^{k-1}+\dots+1$ holds for $k\le p-1$ (Corollary 2.3).

**Route.** The proof of Theorem 1.2 uses the congruence $F_p\equiv Y^p-1$ modulo $\Phi_p(q)$ and its $p$-derivative. For $F_{p^k}=\prod_{b<p^k}(Y-q^b)$ one has the $k+1$ congruences $F_{p^k}\equiv(Y^{p^j}-1)^{p^{k-j}}$ modulo $\Phi_{p^j}(q)$, $0\le j\le k$, and $\Phi_{p^j}(q)\equiv x_1^{p^{j-1}(p-1)}$; the factor $x_1^{p^{k-1}}$ of $\mathbb G_k/F_{p^k}$ is what makes the interpolation denominators integral. The expected statement is that $\mathbb G_k$ lies in the ideal generated by the $u^{c(n_1)+c(n_2)}W_{n_1}W_{n_2}$ with $c(n_1)+c(n_2)\ge(k+1)p^k$, $c(n)=\sum_je_j(j+1)p^j$ the $u$-exponent of the leading coefficient of $W_n$. The step not done is the iterated ($k$-fold) $p$-derivative of these congruences, i.e. the analogue of the identity $p\tilde\Psi_1(q,q^c)=p(q-1)^p\delta([c]_q)$ for $\delta^j$, $j\le k$.

**On the ideals $J_m$ themselves.** $J_m=(x_1,x_2)^m$ for $m\le p$. For $m>p$ they are not monomial: $\mathbb G_1\in J_{2p+1}$ while its monomials have $\beta_2=p+2$. The two tools above give $J_m\supseteq$ (monomials with $\beta(M_1)+\beta(M_2)\ge m$) $+$ (products of $\mathbb G_1$, and of $\mathbb G_2$ for $p=3,5$, with total additive weight $\ge m$), and $J_m\subseteq\{h:\ v(h(z))\ge m\ \text{for all }z\in D_J^2\}$ on polynomials of degree $<p^{J+1}$. No closed description is claimed, and the caveat of §2 shows that the second inclusion is far from an equality.

## 5. Status

**Proved.**
* $\beta_2(\mathbb G_1)=2p+1$ for odd $p$ (Theorem 1.2).
* $\Lambda_2(p,2)\ge\frac{p+1}2$ (Corollary 1.3). Conjecture 2.1 is false for every $p\ge7$, already at stage $2$ and level $2$.
* The evaluation bound (Proposition 2.2) and the bound $s_i(k)\le p^i(i+1+\frac1{p-1})$ for $i\le\min(k,p-1)$ (Corollary 2.3).
* Conditionally on $\beta_2(\mathbb G_k)\ge(k+1)p^k$: $\Lambda_{k+1}(p,2)>\frac{p-2}{p-1}p^{k-1}-1$ for $2\le k\le p-2$ (Proposition 4.1).

**Computed.** The table of §3: losses $8$ at $(p,n)=(5,3)$, $6$ at $(3,4)$ and $11$ at $(3,5)$; hence $I_n\ne K_{n,1}$ there. $\beta_2(\mathbb G_3)=120$ for $p=3$, so the values $2p+1$, $3p^2+p$, $4p^3+p^2+p$ of $\beta_2(\mathbb G_k)$, $k=1,2,3$, are within $2$ of $p^k(k+1+\frac1{p-1})$, the bound of Corollary 2.3 ($k\le p-1$).

**Replacement for 2.1 (conjectural).** $\Lambda_2(p,2)=\frac{p+1}2$ for odd $p$ (true for $p=3,5,7$), and $\Lambda_n(p,2)\to\infty$ as $n\to\infty$ for every $p\ge3$, of the order of $p^{n-1}/n$. For $g=2$ and $p\ge5$: $I_n\ne K_{n,1}$ for all $n\ge2$.

**Refuted / dead ends.**
* 2.1, and "$I_n=K_{n,1}$ for $n\ge2g-1$".
* "$\operatorname{ord}_B$ equals the sup-norm order at the smallest admissible level up to a bounded defect": false for $\mathbb G_3^{2/3}$, $p=3$ ($61$ against $81$).
* Fractional powers $\mathbb G_3^{a/3}$ as test elements for $p=3$, $n=4$: their orders are additive in the $p$-adic digits of the exponent and give no loss beyond the integral ones.

**Open (precise).**
1. $\beta_2(\mathbb G_k)\ge(k+1)p^k$ for $k\ge2$ (§4, route by $k$-fold $p$-derivatives of the congruences modulo $\Phi_{p^j}(Z_1)$).
2. An upper bound for $\min_s\beta_2(C_s(\mathbb G_kx^m))$ when $n>k+1$.
3. A closed description of $J_m$ for $m>p$; equivalently of the symbol algebra $\operatorname{gr}_Jk[x_1,x_2]\subset\Gamma_k(V)[\bar u]$, which contains, besides the symbols of monomials, the symbol of $\mathbb G_1$ in degree $2p+1$.
4. The upper bound $\Lambda_2(p,2)\le\frac{p+1}2$ for $p>7$.

## References

* Q2-results (branch `claude/project-thread-fdk2w9`): Lemma 1 (reduction to level $n$), Lemma 2.1–2.2, the table of $s_i(k)$, `scripts/slot_orders.py`.
* [BS] Bhatt–Scholze, *Prisms and prismatic cohomology*, §2 ($\delta$-rings, Witt vectors as cofree $\delta$-rings), §3 (prismatic envelopes).
* `scripts/loss_counterexample.py` (this note), `scripts/slot_orders.py` (copied from the Q2 branch), `scripts/stage_vs_diagonal.py`.
