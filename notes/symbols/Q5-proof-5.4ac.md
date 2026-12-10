# Q5, Conjecture 5.4 (a) and (c): the first-order part of $S_m$ and the second-order part of $S_{2p}$

This note proves parts (a) and (c) of Conjecture 5.4 of [Q5](Q5-symbol-image-conjectures.md), with one gap in (a) "$\subseteq$" at levels $m\ge2p^2$, and proves the hypothesis $\mathfrak b\supseteq\mathfrak a$ of Lemma 0.6(2) there for every $G$. Parts (b), (d) are treated in [Q5-proof-5.4bd](Q5-proof-5.4bd.md) and are not used.

**Results.** $G$ is a connected $p$-divisible group over $W(k)$ of dimension $g$, $p$ odd.

| statement | status | where |
|---|---|---|
| $\mathfrak b=\mathfrak p\supseteq\mathfrak a$ ($\mathfrak p$ = ideal of $pT_pG$); hence $L\subseteq J$ and Lemma 0.6(2) of Q5 hold unconditionally | **proved**, every $G$ | Theorem 1.1, Corollary 1.2 |
| $F\tilde f_1,\dots,F\tilde f_g$ is a regular sequence (Koszul exactness on $A^\flat$) | **proved**, every $G$ | Lemma 1.3 |
| exact expansion of $s(a)$ below $u^{2p^2}$ | **proved**, every $G$ | Proposition 2.4 |
| $S_m$ for $m\le 2p$ | **proved**, every $G$ | Theorem 3.1 |
| **5.4(c)** | **proved**, every $G$ | Corollary 3.2 |
| **5.4(a) "$\supseteq$"**, all $m\ge1$ | **proved**, every $G$ | Theorem 4.2 |
| **5.4(a) "$\subseteq$"**, $m<2p^2$ | **proved**, every $G$ | Theorem 5.1 |
| **5.4(a) "$\subseteq$"**, all $m$ | **proved** for $\mu^g$ (and for $g=1$ by Q5-proof-5.3, Theorem 5.1); for general $G$ reduced to the statement (P) of §5.3 | Theorem 5.4, §5.3 |

So (a) holds for every $G$ at all levels $m<2p^2$ and for $\mu^g$ and all one-dimensional $G$ at all levels; the only open point is the pure ($A$-) coordinate of $S_m$ for $m\ge 2p^2$, $p\mid m$, which is controlled by an ideal $\mathfrak i\supseteq\mathfrak j$ (Proposition 5.2) that equals $\mathfrak j$ for $\mu^g$ but not for $\mathrm{LT}_2$.

## 0. Conventions

**0.1.** We use the notation of Q5, §0, and of [symbol-image.md](symbol-image.md), §1: $A=k[x^{1/p^\infty}]/(x_1,\dots,x_g)$, $\mathfrak a=\ker F_A$, $A^\flat=\varprojlim_FA$, the $(T)$-adic completion of $k[T_1^{1/p^\infty},\dots,T_g^{1/p^\infty}]$, $\theta_0\colon A^\flat\to A$, $T^\lambda\mapsto x^\lambda$, $L=\ker\theta_0$, the ring map $s\colon A^\flat\to B=\Delta/p$ with $s(T^\lambda)=T^\lambda$, $v=\operatorname{ord}_u\circ s$, $\operatorname{Fil}^m=\{v\ge m\}$, $\operatorname{lt}_m$, $S_m=\operatorname{lt}_m(\operatorname{Fil}^m)$. $S=\bigoplus_mS_m$ is a graded ring with $S_0=A$, each $S_m$ is an $A$-module, and $S_m\subseteq(\operatorname{Fil}^{\rm conj}_m)_{-m}$ (Q5, Lemma 0.5, confirmed in [Q5-proof-5.2](Q5-proof-5.2.md)). The chart: $T_k=uw_k$ with $w_k=w_{k,0}$, $w_{k,l}^{\,p}=c_{k,l}+u^{p^{l+1}}w_{k,l+1}$ (Q1-proofs, Theorem 5.1), and for $l=0$
$$w_k^{\,p}=s(Y_k)+u^pw_{k,1},\qquad Y_k:=F\tilde f_k\in A^\flat,\qquad \theta_0(Y_k)=\bar r_k^{\,p},\qquad T_k^{\,p}=u^ps(Y_k)+u^{2p}w_{k,1}.\tag{0.1}$$
$J=(Y_1,\dots,Y_g)\subseteq A^\flat$, $\bar W_k=\bar w_{k,1}$, $\mathfrak j=(\bar r_1^{\,p},\dots,\bar r_g^{\,p})$, $\mathfrak b=(\bar r_1,\dots,\bar r_g)+\mathfrak a^p$. For $a\in A$, $a=\sum_\rho c_\rho x^\rho$ ($\rho\in[0,1)^g$, finite sum), put $[a]=\sum_\rho c_\rho T^\rho\in A^\flat$; then $\theta_0([a])=a$.

**0.2 The basis of $B$.** $u$ is regular on $B$ and $B$ is $u$-adically complete (Q1-proofs, Theorem 5.1, Step 1). The digit monomials $x^\rho\prod_{k,l}\bar w_{k,l}^{\,e_{k,l}}$ ($\rho\in[0,1)^g\cap\mathbf Z[1/p]^g$, $0\le e_{k,l}<p$, almost all $0$) form a $k$-basis of $B/u$ (Q5, 0.1). Let $\mathfrak B\subseteq B$ be the set of their lifts $T^\rho w^E$, $w^E=\prod_{k,l}w_{k,l}^{\,e_{k,l}}$. Every $b\in B$ has a unique expansion
$$b=\sum_{i\ge0}u^i\beta_i(b),\qquad \beta_i(b)\in\operatorname{span}_k\mathfrak B,$$
(take $\beta_0(b)$ to be the lift of $b\bmod u$, and induct with $(b-\beta_0(b))/u$), and $b\in u^mB$ iff $\beta_i(b)=0$ for $i<m$. We identify $\operatorname{span}_k\mathfrak B$ with $B/u$, so $\beta_m(s(a))=\operatorname{lt}_m(a)$ for $a\in\operatorname{Fil}^m$. We write $w^\nu=\prod_kw_{k,0}^{\nu_k}$ and $w_1^\mu=\prod_kw_{k,1}^{\mu_k}$. On $\operatorname{span}_k\mathfrak B=B/u$ let
* $\pi_0$ be the projection onto $\operatorname{span}\{T^\rho\}=A$ (the *pure part*), and
* $\pi_{\rm fo}$ the projection onto $\operatorname{span}\{T^\rho w^\nu:\nu\in[0,p)^g\}=A[\bar w]$ (the *first-order part*),

both along the remaining digit monomials. Since the digit basis is adapted to $\operatorname{Fil}^{\rm conj}$ and consists of $\Theta$-eigenvectors, for $y\in S_m$ every digit monomial occurring in $y$ has conjugate degree $\le m$ and Sen weight $\equiv-m$; for $x^\rho\bar w^\nu$ these are $|\nu|\le m$ and $|\nu|\equiv m\pmod p$. In particular $\pi_0(S_m)=0$ if $p\nmid m$.

**0.3 The slot $\Lambda_p$.** Every $a\in A^\flat$ is uniquely a convergent sum $\sum_\alpha c_\alpha T^\alpha$ over $\alpha\in\mathbf Z[1/p]_{\ge0}^g$, with only finitely many $\alpha$ with $|\lfloor\alpha\rfloor|<n$ for each $n$ ($\lfloor\alpha\rfloor$ and $\{\alpha\}$ are taken componentwise). The ideal $L^n$ is the closed span of the $T^\alpha$ with $|\lfloor\alpha\rfloor|\ge n$ (it is generated by the finitely many $T^\beta$, $\beta\in\mathbf Z^g_{\ge0}$, $|\beta|=n$). Let $\Lambda_p\subseteq A^\flat$ be the closed span of the $T^\alpha$ with $\alpha\in[0,p)^g$, and $\Lambda_p^{\ge n}=\Lambda_p\cap L^n$. For $c=\sum c_\alpha T^\alpha\in\Lambda_p$ and $i\ge0$ put
$$[c]_i=\sum_{|\lfloor\alpha\rfloor|=i}c_\alpha\,x^{\{\alpha\}}\bar w^{\lfloor\alpha\rfloor}\in A[\bar w]\qquad(\text{a finite sum}).$$
For every $a\in A^\flat$ we fix the decomposition
$$a=c_0(a)+\sum_{l=1}^gT_l^{\,p}a_l,\qquad c_0(a)\in\Lambda_p,\tag{0.2}$$
where $c_0(a)$ collects the monomials with $\alpha\in[0,p)^g$ and $a_l$ collects $T^{\alpha-pe_l}$ for the monomials $T^\alpha$ with $l=\min\{l':\alpha_{l'}\ge p\}$. All maps $a\mapsto c_0(a),a_l$ are $k$-linear and continuous. Put
$$\mathcal T(a)=\sum_lY_la_l .$$

**0.4 The pure coordinate.** Conjecture 5.4(a) is a statement about $S_m\cap A[\bar w]$. For $y=\sum_\nu b_\nu\bar w^\nu\in S_m\cap A[\bar w]$, 0.2 shows that $b_\nu\ne0$ only if $|\nu|\le m$, $|\nu|\equiv m\pmod p$, and $b_0=\pi_0(y)$. So (a) "$\subseteq$" at level $m$ is equivalent to
$$\pi_0\big(S_m\cap A[\bar w]\big)\subseteq\mathfrak j\quad(p\mid m),\tag{0.3}$$
and we shall prove the stronger $\pi_0(S_m)\subseteq\mathfrak j$ where we can. (a) "$\supseteq$" says that $A\bar w^\nu\subseteq S_m$ for $\nu\in[0,p)^g\smallsetminus0$, $|\nu|\le m$, $|\nu|\equiv m$, and $\mathfrak j\subseteq S_m$ for $p\mid m\ge p$.

## 1. The Bockstein ideal, and the regular sequence $Y_1,\dots,Y_g$

Let $\mathfrak p\subseteq A$ be the ideal of the closed subscheme $pT_pG_k\subseteq T_pG_k$. Writing $X^{(n)}=(X^{(n)}_1,\dots,X^{(n)}_g)\in R^g$ for the coordinates of the level-$n$ component ($T_pG=\varprojlim_nG[p^n]$, $R=\varinjlim_n\mathcal O(G[p^n])$ along $[p]^*$), the relation between levels is $X^{(n-1)}=[p](X^{(n)})$ with $X^{(0)}=0$. Multiplication by $p$ is a closed immersion of $T_pG$ onto $pT_pG=\ker(T_pG\to G[p])$, so
$$\mathfrak p=\ker\big([p]^*\colon A\to A\big)=(Y^{(1)}_1,\dots,Y^{(1)}_g),\qquad Y^{(1)}_k=X^{(1)}_k\bmod p .$$
$\mathfrak p$ is finitely generated and nilpotent (every element of the maximal ideal of $A$ is nilpotent). Recall the Bockstein $\beta\colon\mathfrak a\to A$, $\beta(z)=\tilde z^{\,p}/p\bmod p$ for any lift $\tilde z\in R$ of $z$; it is well defined (changing $\tilde z$ by $pe$ changes $\tilde z^p/p$ by a multiple of $p$), additive modulo $\mathfrak a^p$ (the cross terms of $(\tilde z+\tilde z')^p/p$ are products of $p$ factors from $\mathfrak a$), $p$-semilinear, and $\beta(x_k^{1/p})=\bar r_k$. Hence $\beta(\mathfrak a)\subseteq\mathfrak b$ and $\mathfrak b=(\beta(\mathfrak a))+\mathfrak a^p$.

**Theorem 1.1.** For every connected $G$: $\mathfrak b=\mathfrak p\supseteq\mathfrak a$. Consequently $\mathfrak j=F_A(\mathfrak p)A=\big((Y^{(1)}_1)^p,\dots,(Y^{(1)}_g)^p\big)$.

*Proof.* *$\mathfrak a\subseteq\mathfrak p$.* For a commutative affine flat group scheme $H$ over $k$ one has $[p]_{H^{(p)}}=F_H\circ V_H$ with $F_H\colon H\to H^{(p)}$ the relative Frobenius. Apply this to $H=G[p^n]_k^{(1/p)}$ ($k$ is perfect) for every $n$ and pass to the limit: $[p]=F\circ V$ on $T_pG_k$, with $F\colon T_pG_k^{(1/p)}\to T_pG_k$ the relative Frobenius. So $[p]^*=V^*\circ F^*$. The comorphism $F^*\colon A\to\mathcal O(T_pG_k^{(1/p)})$ is the absolute Frobenius of $A$ followed by a ring isomorphism (the $\sigma^{-1}$-semilinear identification $\mathcal O(T_pG_k^{(1/p)})\cong A$), so $\ker F^*=\ker F_A=\mathfrak a$. Hence $[p]^*(\mathfrak a)=0$.

*$\mathfrak b\subseteq\mathfrak p$.* $\mathfrak a^p\subseteq\mathfrak a\subseteq\mathfrak p$. Let $z\in\mathfrak a$ and $\tilde z\in R$ a lift. Since $[p]^*(z)=0$ in $A$, $[p]^*(\tilde z)=pc$ with $c\in R$, so $[p]^*(\tilde z^p/p)=p^{p-1}c^p\equiv0\pmod p$, i.e. $\beta(z)\in\ker[p]^*=\mathfrak p$.

*$\mathfrak p\subseteq\mathfrak b$.* Since $[p]\equiv V\circ F\pmod p$, the series $[p](Y)\in W(k)[[Y]]^g$ is congruent mod $p$ to a series in $Y_1^p,\dots,Y_g^p$; choose $\tilde V\in W(k)[[Y]]^g$ without constant term with $[p](Y)-\tilde V(Y^p)\in pW(k)[[Y]]^g$. Its linear part is $pY$ (that of $[p]$), so
$$[p](Y)=\tilde V(Y^p)+p\big(Y+B(Y)\big),\qquad B\text{ of order}\ge2 .$$
If $\tilde V_k=\sum_\alpha a_{k,\alpha}Y^{\alpha}$, put $U_k(Y)=\sum_\alpha\sigma^{-1}(a_{k,\alpha})Y^\alpha$; then $U_k(Y)^p\equiv\tilde V_k(Y^p)\pmod p$ and $E_k:=(\tilde V_k(Y^p)-U_k(Y)^p)/p$ has order $\ge p$. Evaluate at $X^{(1)}$, where $[p](X^{(1)})=X^{(0)}=0$:
$$U_k(X^{(1)})^p=\tilde V_k\big((X^{(1)})^p\big)-pE_k(X^{(1)})=-p\big(X^{(1)}_k+B_k(X^{(1)})+E_k(X^{(1)})\big).$$
So $u_k:=U_k(X^{(1)})\bmod p$ satisfies $u_k^p=0$, i.e. $u_k\in\mathfrak a$, and $\beta(u_k)=-Y^{(1)}_k-\bar B_k(Y^{(1)})-\bar E_k(Y^{(1)})$. As $B_k,E_k$ have order $\ge2$, $Y^{(1)}_k\equiv-\beta(u_k)\pmod{\mathfrak p^2}$. Thus $\mathfrak p\subseteq\mathfrak b+\mathfrak p^2$, hence $\mathfrak p\subseteq\mathfrak b+\mathfrak p^N$ for all $N$, and $\mathfrak p\subseteq\mathfrak b$ since $\mathfrak p$ is nilpotent.

Finally $F_A(\mathfrak a^p)=0$, so $\mathfrak j=F_A(\mathfrak b)A=F_A(\mathfrak p)A$. $\square$

In the cases listed in Q5, 0.4, this recovers $\mathfrak b=\mathfrak p$ ($g=1$: $\mathfrak p=(x^{1/q})$; $\mu^g$: $\mathfrak p=\mathfrak a$; the Lubin–Tate dual: $\mathfrak p=(x_{g-1}^{1/p^2},x_0^{1/p},\dots,x_{g-2}^{1/p})$).

**Corollary 1.2.** $L\subseteq J$ for every $G$. Hence Lemma 0.6(2) of Q5 holds without hypothesis: $A\bar w^\nu\subseteq S_{|\nu|+tp}$ for $\nu\ne0$, $0\le t\le p-1$, and $\mathfrak j\subseteq S_{tp}$ for $1\le t\le p$. Moreover $L^n\subseteq J\,L^{n-1}$ for $n\ge1$.

*Proof.* The first two statements are the proof of Q5, Lemma 0.6(2), whose only hypothesis is $\mathfrak a\subseteq\mathfrak b$. For the last, $L^n$ is generated by the $T^\beta$, $|\beta|=n$, and $T^\beta=T_k\cdot T^{\beta-e_k}$ with $T_k\in J$, $T^{\beta-e_k}\in L^{n-1}$. $\square$

Fix once and for all $\gamma_{kl}\in A^\flat$ with
$$T_k=\sum_l\gamma_{kl}Y_l\qquad(1\le k\le g).\tag{1.1}$$

**Lemma 1.3.** $Y_1,\dots,Y_g$ is a regular sequence on $A^\flat$ in the Koszul sense: if $b_1,\dots,b_g\in A^\flat$ and $\sum_lY_lb_l=0$, there are $h_{kl}=-h_{lk}\in A^\flat$ with $b_l=\sum_kY_kh_{kl}$ for all $l$.

*Proof.* For $M\ge0$ let $A_M=k[[T_1^{1/p^M},\dots,T_g^{1/p^M}]]\subseteq A^\flat$, a regular local ring of dimension $g$ with maximal ideal $\mathfrak m_M$. Since $f_k\in P_0=W(k)\langle T^{1/p^\infty}\rangle$, its reduction $\tilde f_k$ is a polynomial, so $\tilde f_k,Y_k\in k[T^{1/p^{M_0}}]$ for some $M_0$. By Theorem 1.1, $x_k^{1/p}=\sum_la_{kl}\bar r_l+e_k$ with $a_{kl}\in A$ and $e_k\in\mathfrak a^p$. Lifting with $[\,\cdot\,]$ and enlarging $M_0$, $T_k^{1/p}-\sum_l[a_{kl}]\tilde f_l-\epsilon_k\in L\cap A_{M_0}=(T_1,\dots,T_g)A_{M_0}$ with $\epsilon_k\in(T_1^{1/p},\dots,T_g^{1/p})^pA_{M_0}$. Applying $F$ (an isomorphism $A_{M_0}\to A_{M_0-1}\subseteq A_{M_0}$) gives $T_k\in JA_{M_0}+(T_1,\dots,T_g)^pA_{M_0}$, so $(T)A_{M_0}\subseteq JA_{M_0}+\mathfrak m_{M_0}(T)A_{M_0}$ and $(T)A_{M_0}\subseteq JA_{M_0}$ by Nakayama. The same holds in $A_M$ for $M\ge M_0$. As $(T)A_M$ is $\mathfrak m_M$-primary, $Y_1,\dots,Y_g$ is a system of parameters of the Cohen–Macaulay ring $A_M$, hence a regular sequence, and the Koszul complex $K_\bullet(Y;A_M)$ is exact in degree $1$.

Now $A^\flat=\widehat\bigoplus_\sigma T^\sigma A_M$, $\sigma\in\big([0,p^{-M})\cap\mathbf Z[1/p]\big)^g$, each summand being an $A_M$-module; since $Y_l\in A_M$, a relation $\sum_lY_lb_l=0$ holds slot by slot, $\sum_lY_lb_{l,\sigma}=0$ in $A_M$. By the Artin–Rees lemma applied to $K_2(Y;A_M)\to K_1(Y;A_M)$ there is $c\ge0$ such that a cycle with entries in $\mathfrak m_M^n$ is the boundary of an element with entries in $\mathfrak m_M^{n-c}$; choosing the $h_{kl,\sigma}$ accordingly, $h_{kl}=\sum_\sigma T^\sigma h_{kl,\sigma}$ converges (for each $n$ only finitely many $b_{l,\sigma}$ lie outside $\mathfrak m_M^{n}$), and it does the job. $\square$

## 2. The expansion of $s(a)$ below $u^{2p^2}$

**Lemma 2.1.** For $c=\sum_\alpha c_\alpha T^\alpha\in\Lambda_p$,
$$s(c)=\sum_\alpha c_\alpha\,u^{|\lfloor\alpha\rfloor|}\,T^{\{\alpha\}}w^{\lfloor\alpha\rfloor},\qquad T^{\{\alpha\}}w^{\lfloor\alpha\rfloor}\in\mathfrak B,$$
so $\beta_i(s(c))=[c]_i$ for all $i$. Hence $v(c)=\min\{|\lfloor\alpha\rfloor|:c_\alpha\ne0\}$, $\Lambda_p\cap\operatorname{Fil}^n=\Lambda_p^{\ge n}$, and $\operatorname{lt}_n(c)=[c]_n$ for $c\in\Lambda_p^{\ge n}$. For every $a\in A^\flat$, $\beta_0(s(a))=\theta_0(a)$.

*Proof.* $s(T^\alpha)=T^{\{\alpha\}}T^{\lfloor\alpha\rfloor}=T^{\{\alpha\}}u^{|\lfloor\alpha\rfloor|}w^{\lfloor\alpha\rfloor}$, and for $\alpha\in[0,p)^g$ the element $T^{\{\alpha\}}w^{\lfloor\alpha\rfloor}$ is the lift of the digit monomial $x^{\{\alpha\}}\bar w^{\lfloor\alpha\rfloor}$; distinct $\alpha$ give distinct digit monomials. The sum converges $u$-adically because only finitely many $\alpha$ with $c_\alpha\ne0$ have $|\lfloor\alpha\rfloor|<n$, and $s$ is continuous. The last statement is $s(a)\equiv\theta_0(a)\pmod u$ (symbol-image.md, Lemma 1.1). $\square$

**Lemma 2.2.** Let $a=c+\sum_lT_l^{\,p}b_l$ with $c,b_l\in A^\flat$ (any decomposition). Then
$$s(a)=s(c)+u^p\,s\Big(\sum_lY_lb_l\Big)+u^{2p}\sum_lw_{l,1}\,s(b_l).$$
In particular $s(a)=s(c_0(a))+u^ps(\mathcal Ta)+u^{2p}\sum_lw_{l,1}s(a_l)$ for the decomposition (0.2).

*Proof.* Apply $s$ and (0.1). $\square$

Let $\mathcal Z\subseteq B$ be the closure of the $k[[u]]$-span of the elements $u^{2p|\mu|}w_1^{\,\mu}s(c)$, $\mu\in\mathbf Z_{\ge0}^g$, $c\in\Lambda_p$, and $\mathcal Z_{\ge1}$ the closure of the span of those with $|\mu|\ge1$.

**Lemma 2.3.** (1) $s(A^\flat)\subseteq\mathcal Z$ and $u^{2p}w_{l,1}\mathcal Z\subseteq\mathcal Z_{\ge1}$.
(2) For $z\in\mathcal Z_{\ge1}$ and $i<2p^2$, $\beta_i(z)$ is a combination of elements $T^\rho w^\nu w_1^{\,\mu}\in\mathfrak B$ with $1\le|\mu|$, $2p|\mu|\le i$ (and $\nu\in[0,p)^g$). In particular $\pi_{\rm fo}(\beta_i(z))=0$.

*Proof.* (1) The second inclusion is clear. We show $s(a)\in\mathcal Z+u^{pN}B$ for all $a$ and $N$, by induction on $N$; then $s(a)\in\bigcap_N(\mathcal Z+u^{pN}B)=\mathcal Z$. For $N=0$ there is nothing to show. By Lemma 2.2, $s(a)=s(c_0(a))+u^ps(\mathcal Ta)+u^{2p}\sum_lw_{l,1}s(a_l)$; the first term lies in $\mathcal Z$, and by induction $u^ps(\mathcal Ta)\in u^p\mathcal Z+u^{p(N+1)}B$ and $u^{2p}w_{l,1}s(a_l)\in\mathcal Z_{\ge1}+u^{p(N+2)}B$.
(2) Modulo $u^{2p^2}B$, $z$ is a convergent combination of $\lambda(u)u^{2p|\mu|}w_1^{\,\mu}s(c)$ with $1\le|\mu|\le p-1$; for these all $\mu_k<p$, and by Lemma 2.1, $w_1^{\,\mu}s(c)=\sum_\alpha c_\alpha u^{|\lfloor\alpha\rfloor|}T^{\{\alpha\}}w^{\lfloor\alpha\rfloor}w_1^{\,\mu}$ with $T^{\{\alpha\}}w^{\lfloor\alpha\rfloor}w_1^{\,\mu}\in\mathfrak B$. $\square$

**Proposition 2.4 (expansion below $2p^2$).** Let $a\in A^\flat$ and $0\le i<2p^2$.
1. $\pi_{\rm fo}\big(\beta_i(s(a))\big)=\sum_{0\le j\le i/p}\big[c_0(\mathcal T^ja)\big]_{i-pj}$.
2. $\pi_0\big(\beta_i(s(a))\big)=\theta_0(\mathcal T^{i/p}a)$ if $p\mid i$, and $0$ otherwise. In particular $\pi_0(\beta_i(s(a)))\in\mathfrak j$ for $0<i<2p^2$.
3. $\beta_i(s(a))-\pi_{\rm fo}(\beta_i(s(a)))$ involves only the digit monomials $x^\rho\bar w^\nu\bar W^\mu$ with $1\le|\mu|$, $2p|\mu|\le i$; no digit $\bar w_{k,l}$ with $l\ge2$ occurs.

*Proof.* Iterating Lemma 2.2 $N$ times, with $pN\ge2p^2$,
$$s(a)=\sum_{j<N}u^{pj}s\big(c_0(\mathcal T^ja)\big)+u^{pN}s(\mathcal T^Na)+\sum_{j<N}u^{p(j+2)}\sum_lw_{l,1}\,s\big((\mathcal T^ja)_l\big).$$
The middle term lies in $u^{2p^2}B$, the last sum lies in $\mathcal Z_{\ge1}$ by Lemma 2.3(1), and $\beta_i(u^{pj}s(c_0(\mathcal T^ja)))=[c_0(\mathcal T^ja)]_{i-pj}$ by Lemma 2.1. With Lemma 2.3(2) this gives (1) and (3). For (2), $\pi_0([c]_n)=0$ for $n\ge1$ and $\pi_0([c]_0)=\theta_0(c)$, and $\theta_0(c_0(b))=\theta_0(b)$ since $b-c_0(b)\in L$. If $i=pj\ge p$ then $\theta_0(\mathcal T^ja)=\sum_l\theta_0(Y_l)\theta_0\big((\mathcal T^{j-1}a)_l\big)=\sum_l\bar r_l^{\,p}\,\theta_0\big((\mathcal T^{j-1}a)_l\big)\in\mathfrak j$. $\square$

The decomposition (0.2) involves a choice when $g\ge2$, but by (1) the right-hand side of (1) does not depend on it.

**Remark 2.5 (exactness of the Lubin–Tate engine beyond $p^2$).** For the Lubin–Tate dual of degree $d=g+1$ the engine [`scripts/lt_dual/envelope.py`](../../scripts/lt_dual/envelope.py) expands elements in the basis $u^aT^\rho w^ev^f$ ($v_j=w_{j,1}$, $0\le e_j,f_j<p$), using only the identities $T_j=uw_j$ and $w_j^{\,p}=-uw_{j-1}+u^pv_j$, $w_0^{\,p}=-T_{g-1}^{1/p}+u^pv_0$, which hold exactly in $B$ (they are (0.1) in the model of the LT-dual note). It is therefore exact modulo $u^{\rm cut}$ for every cut, as long as no power $v_j^{\,p}$ has to be reduced below the cut; with `strict=False` it raises `VPowerError` exactly in that case. By Proposition 2.4(3) no $v_j^{\,p}$ occurs below $u^{2p^2}$ in the final expansion, and in all runs of §6 (cut $\le2p^2-1$) the error was never raised. The engine needs twisted level $K\ge1$ (it uses $T_{g-1}^{1/p}$).

## 3. $S_m$ for $m\le2p$, and Conjecture 5.4(c)

In this section $\nu$ always ranges over $[0,p)^g$, and empty direct sums are $0$.

**Theorem 3.1.** For every connected $G$:
1. $\operatorname{Fil}^m=L^m$ for $0\le m\le p$; $S_m=\bigoplus_{|\nu|=m}A\bar w^\nu$ for $m<p$, and $S_p=\bigoplus_{|\nu|=p}A\bar w^\nu\oplus\mathfrak j$.
2. For $p<m<2p$: $\operatorname{Fil}^m=\{a:c_0(a)\in\Lambda_p^{\ge m},\ \mathcal Ta\in L^{m-p}\}$ and $S_m=\bigoplus_{|\nu|\in\{m-p,m\}}A\bar w^\nu$.
3. $S_{2p}=\bigoplus_{|\nu|\in\{p,2p\}}A\bar w^\nu\ \oplus\ \mathfrak j\ \oplus\ \sum_{k<l}A\,\beta_{kl}$, $\beta_{kl}=\bar r_k^{\,p}\bar W_l-\bar r_l^{\,p}\bar W_k$.

*Proof.* (1) By Lemma 2.2, $s(a)-s(c_0(a))\in u^pB$. So for $m\le p$, $v(a)\ge m$ iff $c_0(a)\in\Lambda_p^{\ge m}$ (Lemma 2.1) iff $a\in L^m$ (as $a-c_0(a)\in L^p$ and $\Lambda_p\cap L^m=\Lambda_p^{\ge m}$). For $m<p$, $\operatorname{lt}_m(a)=[c_0(a)]_m$, and $[c]_m$ runs through $\bigoplus_{|\nu|=m}A\bar w^\nu$ as $c$ runs through $\Lambda_p^{\ge m}$ (take $c=\sum c_{\rho\nu}T^\rho T^\nu$). For $m=p$, Lemma 2.2 and $\beta_0(s(b))=\theta_0(b)$ give $\operatorname{lt}_p(a)=[c_0(a)]_p+\theta_0(\mathcal Ta)=[c_0(a)]_p+\sum_l\bar r_l^{\,p}\theta_0(a_l)$, which lies in $\bigoplus_{|\nu|=p}A\bar w^\nu\oplus\mathfrak j$. Conversely, for $c\in\Lambda_p^{\ge p}$ and $b_l\in A$, Lemma 2.2 applied to $a=c+\sum_lT_l^{\,p}[b_l]$ gives $\operatorname{lt}_p(a)=[c]_p+\sum_l\bar r_l^{\,p}b_l$. The sum is direct because distinct digit monomials are involved.

(2) For $i<2p$, Lemma 2.2 applied to $a$ and to $\mathcal Ta$ gives $\beta_i(s(a))=[c_0(a)]_i+[c_0(\mathcal Ta)]_{i-p}$ (the second term read as $0$ for $i<p$). The two terms involve $\bar w^\nu$ with $|\nu|=i$ and $|\nu|=i-p$ respectively, so they cannot cancel, and $v(a)\ge m$ iff $c_0(a)\in\Lambda_p^{\ge m}$ and $c_0(\mathcal Ta)\in\Lambda_p^{\ge m-p}$, i.e. $\mathcal Ta\in L^{m-p}$ by (1). Then $\operatorname{lt}_m(a)=[c_0(a)]_m+\operatorname{lt}_{m-p}(\mathcal Ta)\in\bigoplus_{|\nu|=m}A\bar w^\nu\oplus S_{m-p}$, and $S_{m-p}=\bigoplus_{|\nu|=m-p}A\bar w^\nu$ by (1). Conversely let $c\in\Lambda_p^{\ge m}$ and $b\in L^{m-p}$. As $m-p\ge1$, $b\in J$ (Corollary 1.2), say $b=\sum_lY_lb_l$; for $a=c+\sum_lT_l^{\,p}b_l$ Lemma 2.2 gives $s(a)=s(c)+u^ps(b)+u^{2p}(\dots)$, so $a\in\operatorname{Fil}^m$ and $\operatorname{lt}_m(a)=[c]_m+\operatorname{lt}_{m-p}(b)$.

(3) Let $a\in\operatorname{Fil}^{2p}$. The argument of (2) for $i<2p$ shows $c_0(a)\in\Lambda_p^{\ge2p}$ and $\mathcal Ta\in L^p$, and then Lemma 2.2 gives
$$\operatorname{lt}_{2p}(a)=[c_0(a)]_{2p}+\operatorname{lt}_p(\mathcal Ta)+\sum_l\theta_0(a_l)\,\bar W_l,\tag{3.1}$$
because $\beta_0\big(w_{l,1}s(a_l)\big)=w_{l,1}\cdot[\theta_0(a_l)]$ is a combination of elements $T^\rho w_{l,1}$ of $\mathfrak B$. The first two terms lie in $\bigoplus_{|\nu|=2p}A\bar w^\nu$ and in $S_p$. For the third: $\sum_lY_la_l=\mathcal Ta\in L^p\subseteq J\,L^{p-1}$ (Corollary 1.2), so $\mathcal Ta=\sum_lY_lb_l$ with $b_l\in L^{p-1}\subseteq L$. By Lemma 1.3, $a_l-b_l=\sum_kY_kh_{kl}$ with $h_{kl}=-h_{lk}$, so $\theta_0(a_l)=\sum_k\bar r_k^{\,p}\theta_0(h_{kl})$ and
$$\sum_l\theta_0(a_l)\bar W_l=\sum_{k,l}\theta_0(h_{kl})\,\bar r_k^{\,p}\bar W_l=\sum_{k<l}\theta_0(h_{kl})\big(\bar r_k^{\,p}\bar W_l-\bar r_l^{\,p}\bar W_k\big)\in\sum_{k<l}A\beta_{kl}.$$
Conversely, let $c\in\Lambda_p^{\ge2p}$, $b\in L^p$, written $b=\sum_jY_jb_j$ with $b_j\in L^{p-1}$, and let $h\in A^\flat$, $k<l$. The element
$$a=c+\sum_jT_j^{\,p}b_j+h\big(Y_kT_l^{\,p}-Y_lT_k^{\,p}\big)$$
has, by Lemma 2.2 (with $\sum_jY_j\cdot(\text{coefficient of }T_j^{\,p})=b$), $s(a)=s(c)+u^ps(b)+u^{2p}\big(\sum_jw_{j,1}s(b_j)+s(h)(s(Y_k)w_{l,1}-s(Y_l)w_{k,1})\big)$, so $a\in\operatorname{Fil}^{2p}$ and $\operatorname{lt}_{2p}(a)=[c]_{2p}+\operatorname{lt}_p(b)+\theta_0(h)\beta_{kl}$, using $\theta_0(b_j)=0$. Since $\operatorname{lt}_p(L^p)=S_p$, $S_{2p}$ contains all three summands. Finally $\sum_{k<l}A\beta_{kl}\subseteq\bigoplus_lA\bar W_l$, which meets $A[\bar w]$ in $0$; this gives the directness. $\square$

**Corollary 3.2 (Conjecture 5.4(c)).** For every connected $G$ and $p$ odd,
$$S_{2p}=\big(S_{2p}\cap A[\bar w]\big)\oplus\sum_{k<l}A\,\beta_{kl},\qquad S_{2p}\cap A[\bar w]=\bigoplus_{|\nu|\in\{p,2p\}}A\bar w^\nu\oplus\mathfrak j .$$
In particular Conjecture 5.4(a) holds for $m\le2p$, and $S_{2p}\subseteq A[\bar w]$ when $\mathfrak j=0$ (e.g. $\mu^g$).

*Proof.* If $y=y_1+y_2\in A[\bar w]$ with $y_1\in\bigoplus_{|\nu|\in\{p,2p\}}A\bar w^\nu\oplus\mathfrak j$ and $y_2\in\sum A\beta_{kl}$, then $y_2\in A[\bar w]\cap\bigoplus_lA\bar W_l=0$. For $m\le2p$ the right-hand side of (a) is the first-order part given by Theorem 3.1. $\square$

The proof shows where the classes $\beta_{kl}$ come from: (3.1) identifies the $\bar W$-part of $\operatorname{lt}_{2p}$ with $\theta_0$ of a solution of $\sum_lY_la_l\equiv0\pmod{L^p}$, and regularity (Lemma 1.3) leaves only the Koszul relations.
