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

## 4. Conjecture 5.4(a), "$\supseteq$", at all levels

Since $S$ is a graded ring and $A\bar w^\nu=A\,\operatorname{lt}_{|\nu|}(T^\nu)\subseteq S_{|\nu|}$ for $\nu\in[0,p)^g$ (Lemma 2.1), everything reduces to producing $\bar w_k$ at the levels $1+tp$. The periodicity step of Q5, Lemma 0.6(1) loses one unit of precision per application and therefore stops at $t=p-1$; we replace it by two operators, one of which restores the precision.

**Definition.** Let $N\ge1$ and $\pi\in\mathbf Z_{\ge1}\cup\{\infty\}$. A *$w$-vector of level $N$ and precision $\ge\pi$* is a $z=(z_1,\dots,z_g)\in(A^\flat)^g$ with
$$s(z_k)=u^N(w_k+e_k),\qquad e_k\in u^\pi B\qquad(1\le k\le g).$$
Then $z_k\in\operatorname{Fil}^N$ and $\operatorname{lt}_N(z_k)=\bar w_k$. Example: $T=(T_1,\dots,T_g)$ has level $1$ and precision $\infty$. With $\gamma$ as in (1.1) define
$$\Pi(z)_k=\sum_l\gamma_{kl}\,z_l^{\,p},\qquad G(z^{(1)},\dots,z^{(p)})_k=\sum_l\gamma_{kl}\prod_{i=1}^pz^{(i)}_l .$$

**Lemma 4.1.** (1) If $z$ is a $w$-vector of level $N$ and precision $\ge\pi\ge1$, then $\Pi(z)$ is a $w$-vector of level $pN+1$ and precision $\ge p-1$.
(2) If $z^{(i)}$ are $w$-vectors of levels $N_i$ and precisions $\ge\pi_i\ge1$ ($1\le i\le p$), then $G(z^{(1)},\dots,z^{(p)})$ is a $w$-vector of level $N_1+\dots+N_p+1$ and precision $\ge\min(p-1,\pi_1-1,\dots,\pi_p-1)$.

*Proof.* By (0.1) and (1.1),
$$\sum_ls(\gamma_{kl})\,w_l^{\,p}=\sum_ls(\gamma_{kl})\big(s(Y_l)+u^pw_{l,1}\big)=s(T_k)+u^p\sum_ls(\gamma_{kl})w_{l,1}=u\big(w_k+u^{p-1}\textstyle\sum_ls(\gamma_{kl})w_{l,1}\big).$$
(1) In characteristic $p$, $s(z_l^{\,p})=u^{pN}(w_l^{\,p}+e_l^{\,p})$ with $e_l^{\,p}\in u^{p\pi}B$. Hence $s(\Pi(z)_k)=u^{pN+1}(w_k+e_k')$ with $e_k'\in u^{p-1}B+u^{p\pi-1}B=u^{p-1}B$.
(2) $\prod_i(w_l+e^{(i)}_l)=w_l^{\,p}+\varepsilon_l$, where every term of $\varepsilon_l$ contains some $e^{(i)}_l$, so $\varepsilon_l\in u^{\min_i\pi_i}B$. Hence $s(G_k)=u^{\sum N_i+1}(w_k+e_k')$ with $e_k'\in u^{p-1}B+u^{\min\pi_i-1}B$. $\square$

In terms of $t$, where the level is $N=1+tp$: $\Pi$ maps $t\mapsto1+pt$, and $G$ maps $(t_1,\dots,t_p)\mapsto1+t_1+\dots+t_p$ (indeed $p(1+tp)+1=1+p(1+tp)$ and $\sum_i(1+t_ip)+1=1+p(1+\sum t_i)$).

**Theorem 4.2.** For every connected $G$ and every $t\ge0$ there is a $w$-vector $z^{[t]}$ of level $1+tp$ and precision $\ge p-2\ge1$. Hence $\bar w_k\in S_{1+tp}$ for all $k$ and all $t\ge0$.

*Proof.* Induction on $t$. Put $z^{[0]}=T$. For $t\ge1$ write $t-1=pq+r$ with $0\le r\le p-1$; then $q<t$. If $r=0$ put $z^{[t]}=\Pi(z^{[q]})$: by Lemma 4.1(1) it has $t$-index $1+pq=t$ and precision $\ge p-1$. If $r\ge1$ put
$$z^{[t]}=G\big(\Pi(z^{[q]}),\ \underbrace{\Pi(T),\dots,\Pi(T)}_{r-1},\ \underbrace{T,\dots,T}_{p-r}\big).$$
The inputs have $t$-indices $1+pq$, $1$ ($r-1$ times), $0$ ($p-r$ times) and precisions $\ge p-1,\ p-1,\ \infty$, so by Lemma 4.1(2) the output has $t$-index $1+(1+pq)+(r-1)=t$ and precision $\ge p-2$. Since $p\ge3$, $p-2\ge1$. $\square$

**Theorem 4.3 (Conjecture 5.4(a), "$\supseteq$").** For every connected $G$, $p$ odd, and every $m\ge1$,
$$\bigoplus_{\substack{\nu\in[0,p)^g\smallsetminus\{0\}\\|\nu|\le m,\ |\nu|\equiv m\ (p)}}A\,\bar w^\nu\ \oplus\ \begin{cases}\mathfrak j&p\mid m\\0&p\nmid m\end{cases}\ \ \subseteq\ S_m .$$

*Proof.* Let $\nu\ne0$, $m=|\nu|+tp$ with $t\ge0$, and $\nu_k\ge1$. Then $\bar w^{\nu-e_k}=\operatorname{lt}_{|\nu|-1}(T^{\nu-e_k})\in S_{|\nu|-1}$ by Lemma 2.1, so $A\bar w^\nu\subseteq S_{|\nu|-1}\cdot S_{1+tp}\subseteq S_m$ by Theorem 4.2. If $m=tp$ with $t\ge1$: reducing (0.1) modulo $u$ gives $\bar w_k^{\,p}=\theta_0(Y_k)=\bar r_k^{\,p}$ in $B/u$, so $\bar r_k^{\,p}=\bar w_k^{\,p-1}\cdot\bar w_k\in S_{p-1}S_{1+(t-1)p}\subseteq S_{tp}$, and $\mathfrak j\subseteq S_m$ because $S_m$ is an $A$-module. $\square$

**Remark 4.4 (why Lemma 0.6(1) stops at $t=p-1$, and an example).** Iterating Q5, Lemma 0.6(1) on $T$ amounts to iterating $Q(z)_k=\sum_l\gamma_{kl}T_l^{\,p-1}z_l=G(z,T,\dots,T)_k$, which by Lemma 4.1(2) loses one unit of precision per step: $Q^t(T)$ has level $1+tp$ and precision $\ge p-t$, so its leading term is $\bar w_k$ only for $t\le p-1$. At $t=p$ the leading term acquires further terms. For the Lubin–Tate dual of degree $d=g+1$ (model of the LT-dual note: $s(Y_j)=-T_{j-1}$ for $j\ge1$, $s(Y_0)=-T_{g-1}^{1/p}$), one may take $T_j=-Y_{j+1}$ ($j\le g-2$) and $T_{g-1}=-T_{g-1}^{(p-1)/p}Y_0$. For $p=3$ and $d\ge5$:
* $Q^3(T)_0=-T_1^{\,2}T_2^{\,2}T_3^{\,3}$ has $v=10$ and $\operatorname{lt}_{10}=2\bar w_0+\bar w_1^{\,2}\bar w_2^{\,2}\bar v_3$ ($\bar v_j=\bar W_j$);
* $z^{[3]}_0=G(\Pi(T),\Pi(T),T)_0=\gamma_{01}\Pi(T)_1^{\,2}T_1=-T_1T_2^{\,6}$ has $v=10$ and $\operatorname{lt}_{10}=2\bar w_0$ (also for $d=4$).

(`python scripts/symbols/p54ac/monomial_lt.py 3 d 1 0,6,6,9[,0...]` and `... 3 d 1 0,3,18[,0...]`; exponents in units of $1/3$.) The extra term of $Q^3(T)_0$ is $\bar w_1^{\,2}\bar w_2^{\,2}\bar v_3$, the leading term of the error $(\gamma w^{p-1})^{p-1}\gamma W$ produced by the $p-1$ factors $T_l^{\,p-1}$; $\Pi$ avoids it because the error enters as $e^p$.

## 5. Conjecture 5.4(a), "$\subseteq$"

### 5.1 Levels below $2p^2$

**Theorem 5.1.** For every connected $G$ and $1\le m<2p^2$: $\pi_0(S_m)\subseteq\mathfrak j$ (and $\pi_0(S_m)=0$ if $p\nmid m$). Consequently Conjecture 5.4(a) holds for $1\le m<2p^2$:
$$S_m\cap A[\bar w]=\bigoplus_{\substack{\nu\in[0,p)^g\smallsetminus\{0\}\\|\nu|\le m,\ |\nu|\equiv m\ (p)}}A\,\bar w^\nu\ \oplus\ \begin{cases}\mathfrak j&p\mid m\\0&p\nmid m.\end{cases}$$
Moreover, for $a\in\operatorname{Fil}^m$, $m<2p^2$, the first-order part of the symbol is $\pi_{\rm fo}(\operatorname{lt}_m(a))=\sum_{0\le j\le m/p}[c_0(\mathcal T^ja)]_{m-pj}$, and $\operatorname{lt}_m(a)$ involves no digit $\bar w_{k,l}$ with $l\ge2$.

*Proof.* For $a\in\operatorname{Fil}^m$, $\operatorname{lt}_m(a)=\beta_m(s(a))$, so the first statement is Proposition 2.4(2) with $i=m$, and the last one is Proposition 2.4(1),(3). By 0.4, $\pi_0(S_m)\subseteq\mathfrak j$ gives "$\subseteq$", and "$\supseteq$" is Theorem 4.3. $\square$

### 5.2 An upper bound at all levels, and $\mu^g$

Let $W\subseteq B$ be the closure of the ideal generated by all $w_{k,l}$ ($k\le g$, $l\ge0$), and
$$\iota\colon A[[u]]\to B/W,\qquad \sum_iu^ia_i\mapsto\sum_iu^i[a_i]\bmod W .$$

**Lemma 5.2.** $\iota$ is a surjective ring homomorphism, and $b\equiv\iota\big(\sum_iu^i\pi_0(\beta_i(b))\big)\pmod W$ for every $b\in B$.

*Proof.* The continuous ring map $k[x^{1/p^\infty}][[u]]\to B$, $x^\lambda\mapsto T^\lambda$, sends $x_k$ to $T_k=uw_k\in W$, hence (as $W$ is closed) every power series with coefficients in $(x_1,\dots,x_g)$ into $W$; so it induces $\iota$, which is $\sum u^ia_i\mapsto\sum u^i[a_i]$ because $[a]$ is the image of the polynomial representative of $a$ with exponents in $[0,1)^g$. Every element of $\mathfrak B$ other than the $T^\rho$ lies in $W$, so $b-\sum_iu^i[\pi_0\beta_i(b)]=\sum_iu^i\big(\beta_i(b)-[\pi_0\beta_i(b)]\big)\in W$. $\square$

Let $\mathfrak i(u)=\ker\iota$ and let $\mathfrak i\subseteq A$ be the ideal generated by the coefficients of all elements of $\mathfrak i(u)$; thus $B/W\cong A[[u]]/\mathfrak i(u)$. Recall that $(B/u)^p\subseteq A$ (symbol-image.md, proof of Lemma 1.1), so $\bar c_{k,l}:=c_{k,l}\bmod u=\bar w_{k,l}^{\,p}\in A$.

**Proposition 5.3.** For every connected $G$: $\pi_0(S_m)\subseteq\mathfrak i$ for all $m\ge1$, and $\mathfrak i\supseteq\mathfrak j+(\bar c_{k,l})_{k,l}$.

*Proof.* Let $a\in A^\flat$. Then $a-[\theta_0(a)]\in L=(T_1,\dots,T_g)$, so $s(a)-[\theta_0(a)]\in\sum_kuw_kB\subseteq W$, and Lemma 5.2 gives $\sum_iu^i\pi_0\beta_i(s(a))-\theta_0(a)\in\mathfrak i(u)$. As $\pi_0\beta_0(s(a))=\theta_0(a)$ (Lemma 2.1), $\sum_{i\ge1}u^i\pi_0\beta_i(s(a))\in\mathfrak i(u)$. For $a\in\operatorname{Fil}^m$ this series begins with $u^m\pi_0(\operatorname{lt}_m(a))$, so $\pi_0(\operatorname{lt}_m(a))\in\mathfrak i$. Next, $\bar r_k^{\,p}=\pi_0(\operatorname{lt}_p(T_k^{\,p}))\in\mathfrak i$. Finally $c_{k,l}=w_{k,l}^{\,p}-u^{p^{l+1}}w_{k,l+1}\in W$, so $\sum_iu^i\pi_0\beta_i(c_{k,l})\in\mathfrak i(u)$, whose constant term is $\bar c_{k,l}$. $\square$

**Theorem 5.4.** Conjecture 5.4(a) holds at all levels $m\ge1$ for $G=\mu_{p^\infty}^g$ (where $\mathfrak j=0$ and $\pi_0(S_m)=0$ for $m\ge1$) and for every $G$ of dimension $1$.

*Proof.* $\mu^g$: in the model of Q5, 0.7 (see also Q5-proof-5.4bd, 0.1), $B=\widehat\bigoplus_\rho T^\rho C$, $\rho\in[0,1)^g\cap\mathbf Z[1/p]^g$, where $C=\widehat\bigotimes_kC_1$ is the closed $k[[u]]$-subalgebra generated by the $T_k$ and the $w_{k,l}$, and $C_1=D_{\mathfrak S}/p$ with $D_{\mathfrak S}=\mathfrak S[Z]\{(Z-1)/E\}^\wedge$, $w=(Z-1)/E$, $w_l=\delta^l(w)$. The $\delta$-map $\mathfrak S[Z]\to\mathfrak S$, $Z\mapsto1$, sends $Z-1$ to $0\in E\mathfrak S$, so it extends to the prismatic envelope, $D_{\mathfrak S}\to\mathfrak S$; it sends $w$ to $0$ ($E$ is a nonzerodivisor on $\mathfrak S$) and hence $w_l=\delta^l(w)$ to $0$. Tensoring and reducing mod $p$ gives a $k[[u]]$-algebra map $\epsilon\colon C\to k[[u]]$ killing all $w_{k,l}$ and $T_k$. Let $W_C\subseteq C$ be the closed ideal generated by the $w_{k,l}$. Every monomial in the topological generators other than $1$ lies in $W_C$, so $C=k[[u]]+W_C$, and $\epsilon$ shows $k[[u]]\cap W_C=0$. Hence $W=\widehat\bigoplus_\rho T^\rho W_C$ and $B=\widehat\bigoplus_\rho T^\rho k[[u]]\oplus W$, i.e. $\iota$ is injective, $\mathfrak i(u)=0$ and $\mathfrak i=0$. By Proposition 5.3, $\pi_0(S_m)=0$ for $m\ge1$; with 0.4 and Theorem 4.3 this is (a).

$g=1$: Q5-proof-5.3, Theorem 5.1(1) gives $S_m=A\bar w^{m\bmod p}$ for $p\nmid m$ and $S_m=x^{p/q}A=\mathfrak j$ for $p\mid m\ge p$, which is (a). $\square$

### 5.3 The open step

For general $G$ the bound $\mathfrak i$ of Proposition 5.3 is not sharp. For the Lubin–Tate group of height $2$ with $[p](X)=pX+X^{q}$, $q=p^2$ ($g=1$), write $x_n\in R$ for the level-$n$ coordinate, so $x_{n-1}=px_n+x_n^{\,q}$, $x_0=0$, $x_n\bmod p=x^{1/q^n}$. Then $[x]\equiv x_1^{\,q}=-px_1$ and $[x^{1/q}]\equiv x_2^{\,q}=x_1-px_2$ modulo $p^3$, so $r=[x]/p\equiv-x_1\pmod{p^2}$ and $f=-T^{1/q}+pg$ with $g$ lifting $(r+[x^{1/q}])/p\equiv-x_2\pmod p$. Since $\delta(-T^{1/q})=0$ and $\delta(a+pb)\equiv\delta(a)+\varphi(b)\pmod p$, $\delta(f)\equiv g^p$, so by Q5-proof-5.1 ($\Psi(\bar W)=\delta(f)\bmod\mathfrak a^p$) $\bar c_1=\bar W^{\,p}=\Psi(\bar W)^p=-x^{1/p^2}$, which is not in $\mathfrak j=(x^{1/p})$. So $\mathfrak i\ne\mathfrak j$ there, although (a) holds (Theorem 5.4).

What is missing is the following statement.

**(P)** *For every connected $G$ and every $m\ge2p^2$ with $p\mid m$: $\pi_0(S_m)\subseteq\mathfrak j$ (or at least $\pi_0(S_m\cap A[\bar w])\subseteq\mathfrak j$).*

By 0.4, Theorem 4.3 and Theorem 5.1, (P) is equivalent to Conjecture 5.4(a). Its first instance can be made explicit. For a word $\omega=l_1\cdots l_n$ in $\{1,\dots,g\}$ let $a_\omega=(\cdots(a_{l_1})_{l_2}\cdots)_{l_n}$ (iterated coefficients of (0.2)), and write $l^p$ for the word $l\cdots l$ of length $p$.

**Proposition 5.5.** For every $a\in A^\flat$,
$$\pi_0\big(\beta_{2p^2}(s(a))\big)=\theta_0(\mathcal T^{2p}a)+\sum_{l=1}^g\bar c_{l,1}\,\theta_0(a_{l^p}),\qquad \theta_0(\mathcal T^{2p}a)\in\mathfrak j .$$
Hence (P) holds at $m=2p^2$ if and only if $\sum_l\bar c_{l,1}\theta_0(a_{l^p})\in\mathfrak j$ for every $a\in\operatorname{Fil}^{2p^2}$ (for instance if all $\bar c_{l,1}\in\mathfrak j$, as for $\mu^g$, where $\bar c_{l,1}=0$).

*Proof.* Apply Lemma 2.2 repeatedly to every term $s(b)$ that occurs, stopping at $u$-order $>2p^2$. This writes $s(a)$ modulo $u^{2p^2+1}$ as a finite sum of terms $u^{e(\omega)}w_1^{\,\mu(\omega)}s(c_0(a_\omega))$, over words $\omega$ in the letters $\mathcal T,1,\dots,g$, with $a_\omega$ defined letter by letter ($b\mapsto\mathcal Tb$, $b\mapsto b_l$), $e(\omega)=p\cdot\#\{\mathcal T\}+2p\cdot\#\{\text{other letters}\}\le2p^2$ and $\mu(\omega)_l=\#\{l\text{ in }\omega\}$. If all $\mu_l<p$, the term is in basis form (Lemma 2.1) and contributes to $\pi_0\beta_{2p^2}$ only if $\mu=0$ and $e(\omega)=2p^2$, i.e. $\omega=\mathcal T^{2p}$, with contribution $\theta_0(\mathcal T^{2p}a)$. If some $\mu_l\ge p$, then $e(\omega)\ge2p^2$ forces $\omega=l^p$, and $u^{2p^2}w_{l,1}^{\,p}s(c_0(a_{l^p}))\equiv u^{2p^2}\bar c_{l,1}\theta_0(a_{l^p})\pmod{u^{2p^2+1}}$, which is pure since $\bar c_{l,1}\in A$. The membership $\theta_0(\mathcal T^{2p}a)\in\mathfrak j$ is as in Proposition 2.4(2). $\square$

For $g=1$ the condition of Proposition 5.5 holds by Theorem 5.4, so membership $a\in\operatorname{Fil}^{2p^2}$ must force $\theta_0(a_{1^p})\in(\mathfrak j:\bar c_1)$; we have no argument for this that does not go through the explicit valuations of Q5-proof-5.3, §5, and none for $g\ge2$.

## 6. Numerical checks

All statements above are proved; the computations below are consistency checks with the Lubin–Tate dual engine, beyond the range $m<p^2$ of Q5, §4 (exact by Remark 2.5).

| command | result |
|---|---|
| `python scripts/symbols/p54ac/lt_beyond.py 3 3 1 13` | $(p,d)=(3,3)$, exact mod $u^{14}$: $\dim S_m=18,27,24,27,27,30,42,51,48,54,51,54,66$ ($m=1,\dots,13$); first-order part $=$ prediction of (a) at every $m$ ($24$ for $3\mid m$, $27$ otherwise from $m=2$ on); $\dim S_6-24=6=\dim x_1^{1/3}A\,\bar v_1$, i.e. (c) |
| `python scripts/symbols/p54ac/lt_beyond.py 3 4 1 12` | $(3,4)$, exact mod $u^{13}$: first-order part $81,162,207,243,243,234,243,243,234,243,243,234$ $=$ prediction; $\dim S_6=270=234+36$ ($36=\dim(A\beta_{01}+A\beta_{02})$) |
| `python scripts/symbols/p54ac/lt_beyond.py 3 5 1 11` (47 s) | $(3,5)$, exact mod $u^{12}$: first-order part $324,810,1350,1863,2106,2160,2187,2187,2160,2187,2187$ $=$ prediction; $\dim S_6=2322=2160+162$ |
| `python scripts/symbols/p54ac/find_preimage.py 3 4 1 10 0,0,0 1,0,0` | $\bar w_0\in S_{10}$ is the symbol of the single monomial $2T_1T_2^{\,6}$, i.e. of $z^{[3]}_0$ (Remark 4.4) |
| `python scripts/symbols/p54ac/monomial_lt.py 3 d 1 0,3,18[,0..]`, $d=4,5,6$ | $v=10$, $\operatorname{lt}=2\bar w_0$ |
| `python scripts/symbols/p54ac/monomial_lt.py 3 d 1 0,6,6,9[,0..]`, $d=5,6$ | $v=10$, $\operatorname{lt}=2\bar w_0+\bar w_1^2\bar w_2^2\bar v_3$ |
| `python scripts/symbols/p54ac/reachable.py p 400`, $p=3,5,7$ | every $t\le400$ is reached by the recursion of Theorem 4.2 |

No run raised `VPowerError`. The engine needs $K\ge1$: with $K=0$ it replaces $T_{g-1}^{1/p}$ by $1$ and returns wrong answers (for instance $1\in S_3$).

## 7. Log

* **Proved (every connected $G$, $p$ odd).**
  * Theorem 1.1: $\mathfrak b=\mathfrak p\supseteq\mathfrak a$, $\mathfrak j=F_A(\mathfrak p)A$. Key point: $[p]=F\circ V$ gives $\mathfrak a\subseteq\ker[p]^*=\mathfrak p$; writing $[p](Y)=\tilde V(Y^p)+p(Y+B(Y))$ and $U_k^p\equiv\tilde V_k(Y^p)$, the elements $U_k(X^{(1)})\in\mathfrak a$ have Bockstein $\equiv-Y^{(1)}_k\pmod{\mathfrak p^2}$. Hence $L\subseteq J$ and Lemma 0.6(2) of Q5 hold unconditionally (Corollary 1.2). This settles item B6 of Q5.
  * Lemma 1.3: $Y_1,\dots,Y_g$ is Koszul-regular on $A^\flat$ (system of parameters in each $k[[T^{1/p^M}]]$, slotwise).
  * Proposition 2.4: the exact first-order part of $s(a)$ below $u^{2p^2}$, $\sum_ju^{pj}[c_0(\mathcal T^ja)]$, with pure part $\theta_0(\mathcal T^{i/p}a)\in\mathfrak j$; only digits of level $\le1$ occur below $u^{2p^2}$.
  * Theorem 3.1 / Corollary 3.2: $S_m$ for all $m\le2p$; **Conjecture 5.4(c)**. The $\bar W$-part of $\operatorname{lt}_{2p}$ is $\sum_l\theta_0(a_l)\bar W_l$ with $\sum Y_la_l\in L^p$, and regularity leaves only the Koszul classes $\beta_{kl}$.
  * Theorem 4.2 / 4.3: **Conjecture 5.4(a) "$\supseteq$" at every level**, via the operators $\Pi(z)_k=\sum_l\gamma_{kl}z_l^p$ (precision restored to $p-1$) and $G(z^{(1)},\dots,z^{(p)})_k=\sum_l\gamma_{kl}\prod_iz^{(i)}_l$, where $T_k=\sum_l\gamma_{kl}Y_l$.
  * Theorem 5.1: **Conjecture 5.4(a) "$\subseteq$" for $m<2p^2$**; hence (a) holds for $m<2p^2$.
* **Proved for special $G$.** Theorem 5.4: (a) at all levels for $\mu^g$ (the ideal $\mathfrak i$ of Proposition 5.3 vanishes, via the augmentation $Z\mapsto1$ of the prismatic envelope) and for $g=1$ (from Q5-proof-5.3, Theorem 5.1).
* **Reduced / open.** (a) "$\subseteq$" for $m\ge2p^2$, $p\mid m$, general $G$: statement (P) of §5.3, i.e. $\pi_0(S_m)\subseteq\mathfrak j$. Its first instance $m=2p^2$ is equivalent (Proposition 5.5) to: *for every $a\in\operatorname{Fil}^{2p^2}$, $\sum_l\bar c_{l,1}\,\theta_0(a_{l^p})\in\mathfrak j$*, where $\bar c_{l,1}=\bar W_l^{\,p}=F_A(\delta(f_l)\bmod p)$ and $a_{l^p}$ is the $p$-fold iterated $T_l^{\,p}$-coefficient of (0.2). This holds when all $\bar c_{l,1}\in\mathfrak j$ (e.g. $\mu^g$), and for $g=1$; I have no general argument.
* **Refuted guesses / blocked routes.**
  * Iterating Q5, Lemma 0.6(1) (equivalently $Q(z)_k=\sum_l\gamma_{kl}T_l^{p-1}z_l$) beyond $t=p-1$: the leading term stops being pure; for the LT dual, $p=3$, $Q^3(T)_0=-T_1^2T_2^2T_3^3$ has $\operatorname{lt}_{10}=2\bar w_0+\bar w_1^2\bar w_2^2\bar v_3$ (Remark 4.4). Replaced by $\Pi$, $G$.
  * Bounding $\pi_0(S_m)$ by the quotient $B/W$ (kill all $w_{k,l}$; Proposition 5.3): the resulting ideal $\mathfrak i$ contains all $\bar c_{k,l}$ and is not sharp; for the Lubin–Tate group of height $2$, $\bar c_1=-x^{1/p^2}\notin\mathfrak j=(x^{1/p})$ (§5.3), although (a) holds there. Killing only the $w_{k,0}$ instead gives $B/(w_{k,0})$, whose reduction mod $u$ has base $A/\mathfrak j$, but $B/(w_{k,0})$ has $u$-torsion (e.g. $u^{p^2}(c_{1}+u^{p^2}w_{2})=0$ for $\mathrm{LT}_2$, from $(u^pw_1)^p=(-\bar r^p)^p=0$), so $u^m\bar y=0$ does not force $\bar y=0$: this route gives nothing beyond $\mathfrak i$.
  * Using a "canonical" chart with $\tilde f_k\in\Lambda_1$: not needed; all arguments use only (0.1).
* **Corrections to Q5.** Lemma 0.6(2) holds without the hypothesis $\mathfrak b\supseteq\mathfrak a$ (Theorem 1.1). The sentence "What is proved" of Q5, §4 can be replaced by: (a) "$\supseteq$" for all $m$, (a) "$\subseteq$" for $m<2p^2$ (all $G$) and for all $m$ ($\mu^g$, $g=1$), (c) for all $G$.
