# The diagonal filtration for the dual of a Lubin–Tate group

This note works out the ideals $I_n=H^0(D_n\otimes^L\mathbf F_p)$ and the graded pieces $\operatorname{gr}_n=I_n/I_{n-1}$ for $G=\mathcal F[p^\infty]^\vee$, the Cartier dual of an unramified Lubin–Tate group. Conventions follow [the graded-pieces note](diagonal-graded-pieces.md). Criterion (10) is used in the form of Lemma 1.1 there, on the Breuil–Kisin chart $(\mathfrak S,(E))$ with $\mathfrak S=W(k)[[u]]$ and $E=u-p$ (Remark 1.2 there). The scripts are in [`scripts/lt_dual/`](../scripts/lt_dual/). The status of every claim is recorded in §7.

## 0. Setting and summary

Let $K/\mathbf Q_p$ be unramified of degree $d\ge2$ with residue field $k$, $p$ odd, $q=p^d$, $\mathcal F$ a Lubin–Tate $\mathcal O_K$-module and $G=\mathcal F[p^\infty]^\vee$. It is connected of height $d$ and dimension $g=d-1$. Coordinates are indexed by $j\in\{0,\dots,g-1\}$. Put $\Lambda=\mathbf Z[1/p]\cap[0,1)$ and
$$A=R/p=k[x_0^{1/p^\infty},\dots,x_{g-1}^{1/p^\infty}]/(x_0,\dots,x_{g-1}),$$
with $k$-basis $x^\lambda$, $\lambda\in\Lambda^g$, in the coordinates of §2. Define rational numbers
$$\gamma_0=\frac{p^{d-1}-1}{(p-1)(p^d-1)},\qquad \gamma_i=p^i\gamma_0-\frac{p^{i-1}-1}{p-1}\ \ (1\le i\le d-1),$$
$$\xi_0=1+\gamma_0,\qquad \xi_j=1+\gamma_{d-j}\ \ (1\le j\le g-1),\qquad \deg\lambda=\textstyle\sum_j\lambda_j\xi_j .$$
For $d=2$, $\xi_0=q/(q-1)$. For $d=3$, $\xi_0=(q+p)/(q-1)$ and $\xi_1=(q+p^2)/(q-1)$.

**Summary.**

1. **Model (Prop. 1.1).** Over $W(\bar k)$, $G$ is isomorphic to the formal group $G_f$ over $\mathbf Z_p$ given by Hazewinkel's functional equation $f_j=X_j+p^{-1}f_{j+1}(X^{(p)})$ ($j\le g-2$), $f_{g-1}=X_{g-1}+p^{-1}f_0(X^{(p^2)})$. Its $[p]$ reduces to $h(X)=(X_1^p,\dots,X_{g-1}^p,X_0^{p^2})$.
2. **Envelope (Prop. 2.2).** In $B=\Delta_{R/\mathfrak S}/p$ one has $x_j=uw_j$, $w_0^p=-x_{g-1}^{1/p}+u^pv_0$ and $w_j^p=-uw_{j-1}+u^pv_j$ for $j\ge1$. Thus $d$ elements $c_0,\dots,c_{d-1}$ form a cycle with $c_i^p=\pm u^{[i\ne0]}c_{i+1}+O(u^p)$.
3. **Orders (Theorem 3.3), for $p\ge d$.** $\operatorname{ord}_u(x^\mu)=L(\mu)$, an explicit cyclic carry count in base $p$ modulo $p^d-1$. For $p>d$ the leading coefficient is $\pm$ an explicit basis monomial $N(\mu)$. Moreover $L(\mu)=\deg\mu-\deg N(\mu)$. The formula is **false for $p<d$** (Example 3.5).
4. **Monomials in $I_n$ (§4), for $p\ge d$.** $x^\lambda\in I_n$ iff $L(p^n\lambda)\ge p^n$ and $L(p^{n-1}\lambda)\ge p^{n-1}-n$. The second condition follows from the first for $n\ge2d-3$, hence for all $n$ when $d\le3$. It does not follow for $d=4$, $n=2,3$, nor for $d=5$, $n=2$. The monomial part satisfies $\{\deg\lambda\ge1+D/p^n\}\cap\{\text{second test}\}\subset S_n\subset\{\deg\lambda\ge1+\gamma_0/p^n\}$. Moreover $\bigcup_nS_n=\{\deg\lambda>1\}$, and $S_n$ is a finite union of cells of the grid $(p^{-n}\mathbf Z)^{g-1}\times p^{-n-1}\mathbf Z$.
5. **Graded pieces (§5).**
   * $\operatorname{gr}_1=\mathfrak a^p$ (all $d$). It is $0$ for $d=2$.
   * $d=2$ (complete answer): $I_n=x^{c_n}A$ with $c_n=1-p^{-2}+p^{-n-1}$ for $n\ge2$. Thus $\operatorname{gr}_n$ is free of rank one over $A/(x^{(p-1)/p^{n+1}})$, and $\operatorname{gr}_n=\operatorname{gr}_n^\beta$ is entirely of cokernel type.
   * $d\ge3$: the monomial classes in $\operatorname{gr}_n$ are the $x^\lambda$, $\lambda\in S_n\smallsetminus S_{n-1}$. In addition $\operatorname{gr}_n$ is **not spanned by monomial classes**. For $d=3$ and every $p\ge3$ an explicit binomial (Prop. 5.3) gives a class of $\operatorname{gr}_2$ outside the monomial span. Its two monomials lie in no $I_m$, so $M=\bigcup_nI_n$ is not a monomial subspace either (Cor. 5.4). For $d=p=3$ there is also such a class in $\operatorname{gr}_3$ (Prop. 5.5). Exact computations show non-monomial classes in $\operatorname{gr}_2$ for $(p,d)=(3,4),(5,4),(3,5)$.
   * Kernel and cokernel parts. For $d\ge3$, $\operatorname{gr}_1^J\ne0$. The decomposition $0\to\operatorname{gr}_n^J\to\operatorname{gr}_n\to\operatorname{gr}_n^\beta\to0$ is not determined for $n\ge2$ (§5.4).

## 1. An explicit model

For $e\ge0$ write $X^{(p^e)}=(X_0^{p^e},\dots,X_{g-1}^{p^e})$.

**Proposition 1.1.** Let $f=(f_0,\dots,f_{g-1})\in\mathbf Q_p[[X_0,\dots,X_{g-1}]]^g$ be determined by
$$f_j(X)=X_j+\tfrac1pf_{j+1}(X^{(p)})\quad(0\le j\le g-2),\qquad f_{g-1}(X)=X_{g-1}+\tfrac1pf_0(X^{(p^2)}).$$
For $d=2$ this reads $f_0=X_0+p^{-1}f_0(X^{p^2})$. Let $G_f(X,Y)=f^{-1}(f(X)+f(Y))$ and $h(X)=(X_1^p,\dots,X_{g-1}^p,X_0^{p^2})$.

1. $G_f$ has coefficients in $\mathbf Z_p$ and $f(h(X))=pf(X)-pX$. Hence $[p](X)=h(X)+_{G_f}f^{-1}(pX)$, so $[p]\equiv h\pmod p$ and $[p](X)\equiv h(X)+pJ(h(X))X\pmod{p^2}$ with $J=(df)^{-1}$. In particular $G_f$ has height $d$.
2. Let $\sigma$ be the Frobenius of $W(\mathbf F_q)$. For $a\in W(\mathbf F_q)$ the series $[a]=f^{-1}\circ\operatorname{diag}(a,\sigma^{-1}a,\dots,\sigma^{-(g-1)}a)\circ f$ has coefficients in $W(\mathbf F_q)$. These series define an action of $\mathcal O_K$ on $G_f\otimes W(\mathbf F_q)$. On $\operatorname{Lie}G_f$, $\mathcal O_K$ acts through the $d-1$ embeddings $\sigma^{-j}$, $0\le j\le d-2$.
3. $G_f\otimes W(\bar k)\cong G\otimes W(\bar k)$ as $p$-divisible groups.

*Proof.* (1) Write $f_j=\sum_{k\ge0}p^{-k}X_{i_k}^{p^{e_k}}$, where $(i_0,e_0)=(j,0)$. The successor of $(i,e)$ is $(i+1,e+1)$ for $i<g-1$ and $(0,e+2)$ for $i=g-1$. By definition of $h$, $h(X)_i^{p^e}=X_{i'}^{p^{e'}}$ with $(i',e')$ the successor of $(i,e)$. Hence $f_j(h(X))=\sum_kp^{-k}X_{i_{k+1}}^{p^{e_{k+1}}}=p(f_j(X)-X_j)$. Integrality of $G_f$ is Hazewinkel's functional-equation lemma (*Formal groups and applications*, §10.2), applied to $f=X+p^{-1}M_1f(X^{(p)})+p^{-1}M_2f(X^{(p^2)})$, where $M_1$ is the shift matrix and $M_2=E_{g-1,0}$. Then
$$[p]=f^{-1}(pf(X))=f^{-1}\big(f(h(X))+pX\big)=h(X)+_{G_f}f^{-1}(pX).$$
The exponential $f^{-1}=\sum b_\alpha Z^\alpha$ has $\alpha!\,b_\alpha$ integral, so $v_p(b_\alpha)\ge-(|\alpha|-1)/(p-1)>1-|\alpha|$ for $|\alpha|\ge2$. Hence $f^{-1}(pX)\equiv pX\pmod{p^2}$. Expanding $G_f(h,pZ)$ to first order in $pZ$, with $\partial_2G_f(Y,0)=J(Y)$, gives the congruence modulo $p^2$. Finally $k[[X]]$ is free of rank $p^{g-1}\cdot p^2=p^d$ over $k[[h(X)]]$.

(2) For a Teichmüller representative $\zeta$ put $\zeta\cdot X=(\sigma^{-j}(\zeta)X_j)_j$. Along the path above, $e_k-i_k\equiv-j\pmod d$: the first kind of step preserves $e-i$, and the second adds $2+(g-1)=d$. Hence $\sigma^{-i_k}(\zeta)^{p^{e_k}}=\sigma^{e_k-i_k}(\zeta)=\sigma^{-j}(\zeta)$, and so $f(\zeta\cdot X)=\operatorname{diag}(\sigma^{-j}\zeta)f(X)$. Thus the linear map $X\mapsto\zeta\cdot X$ is an endomorphism of $G_f$. The assignment $a\mapsto\operatorname{diag}(\sigma^{-j}a)$ is a ring homomorphism, and $a\mapsto[a]$ inherits this. Its values on Teichmüller representatives are integral, $W(\mathbf F_q)$ is spanned over $\mathbf Z_p$ by them, and integral endomorphisms form a $p$-adically closed $\mathbf Z_p$-module. Hence every $[a]$ is integral. The action on the tangent space is $\operatorname{diag}(\sigma^{-j}a)$.

(3) Over $W(\bar k)$, a $p$-divisible group of height $d$ with $\mathcal O_K$-action whose Lie algebra has type "all embeddings except $\tau$" is unique up to isomorphism. Its Dieudonné module is a sum of lines $D_{\tau'}$. On each line $F$ is an isomorphism or $p$ times one, as dictated by the type. Such a module is unique over $\bar k$, and the Hodge filtration is forced by the type, so Grothendieck–Messing gives a unique lift. The dual of the Lubin–Tate $\mathcal O_K$-module for $\tau$ has this type. Precomposing the action in (2) with a power of $\sigma$ moves the missing embedding to $\tau$ without changing the underlying group. $\square$

The ideals $I_n$ are compatible with the base change $W(k)\to W(\bar k)$. From now on we compute with $G_f$ over $\mathbf Z_p$ (any $k$), and monomials refer to the coordinates of $G_f$ fixed in §2. [`model_check.py`](../scripts/lt_dual/model_check.py) checks integrality of $G_f$ and the congruence in (1) through total degree $28$ for $(p,d)=(3,3)$ and $12$ for $(3,4)$.

## 2. The Tate-module ring and its envelope

Let $X^{(m)}\in R^g$ be the coordinates of the universal compatible system of torsion points: $X^{(0)}=0$ and $X^{(m)}=[p](X^{(m+1)})$. Put $x^{(m)}=X^{(m)}\bmod p$, so that $x^{(m)}=h(x^{(m+1)})$ by Prop. 1.1. Let $P=k[[x_0^{1/p^\infty},\dots,x_{g-1}^{1/p^\infty}]]$ be the $x$-adically completed perfect power series ring, and set $x=h(x^{(1)})$ and $x^{(m)}=h^{-m}(x)$. Explicitly
$$x^{(1)}=(x_{g-1}^{1/p^2},x_0^{1/p},\dots,x_{g-2}^{1/p}),\qquad h^{-g}(x)=x^{1/q}.$$
Then $A=P/(x_0,\dots,x_{g-1})$ and $\varprojlim_\varphi A=P$, which gives $\theta\colon W(P)\to R$.

**Lemma 2.1.** $\ker\theta$ is generated by $f'_0,\dots,f'_{g-1}$ with $f'_j\equiv[x_j]+p[x^{(1)}_j]\pmod{p^2}$.

*Proof.* Put $t=\theta([x])$. Since $h^m$ is a monomial map with exponents $p^e$, $e\ge m$, we get $t=\lim_mh^m(X^{(m)})$. Here $h^m(X^{(m)})-h^{m-1}(X^{(m-1)})=h^{m-1}(h(X^{(m)}))-h^{m-1}([p]X^{(m)})$, and $h\equiv[p]\pmod p$. Raising to $p^e$-th powers with $e\ge m-1$ improves congruences, so for $m\ge2$ the difference is divisible by $p^2$. Hence $t\equiv h(X^{(1)})\pmod{p^2}$.

From $0=[p](X^{(1)})\equiv h(X^{(1)})+pJ(h(X^{(1)}))X^{(1)}\pmod{p^2}$ we get $J(h(X^{(1)}))\equiv J(0)=1\pmod p$, since $h(X^{(1)})\in pR^g$. Hence $t\equiv-pX^{(1)}\equiv-p\,\theta([x^{(1)}])\pmod{p^2}$. So $\theta([x_j]+p[x^{(1)}_j])\in p^2R$, and one corrects by $p^2c_j$ to land in $\ker\theta$. The images of the $f'_j$ generate $\ker(P\to A)=(x)$. Since $R$ is $p$-torsion-free and $W(P)$ is $p$-complete, successive approximation shows that they generate $\ker\theta$. $\square$

**Proposition 2.2.** Let $\Delta=\big(W(P)[[u]]\{f'/E\}\big)^\wedge$ with $\varphi(u)=u^p$. This is $\Delta_{R/\mathfrak S}$. Put $B=\Delta/p$, $w_j=f'_j/E\bmod p$, $v_j=\delta(f'_j/E)\bmod p$ and $y=x_{g-1}^{1/p}$. Then $B$ is $u$-complete and $u$-torsion-free, and
$$x_j=uw_j,\qquad w_0^p=-y+u^pv_0,\qquad w_j^p=-uw_{j-1}+u^pv_j\quad(1\le j\le g-1).$$

*Proof.* The envelope description and flatness over $\mathfrak S$ follow as in [the Lubin–Tate note](lubin-tate-diagonal-ideals.md#the-breuilkisin-envelope). The ambient ring is perfect, and $f'\bmod(p,E)=(x_j)$ is a regular sequence ([BS, Prop. 3.13, Ex. 7.9]). Since $f'_j\equiv[x_j]\pmod p$ and $E\equiv u$, we get $x_j=uw_j$. Apply $\delta$ to $E\cdot(f'_j/E)=f'_j$. Modulo $p$, using $\delta(E)\equiv-1$ and $\varphi(E)\equiv u^p$, the left side is $u^pv_j-w_j^p$. On the right, $\delta([x_j]+p[x^{(1)}_j]+p^2c)\equiv(x^{(1)}_j)^p$, because $\delta$ of a Teichmüller representative vanishes, the cross terms are divisible by $p$, and $\delta(pz)\equiv z^p$. Finally $(x^{(1)}_j)^p=x_{j-1}=uw_{j-1}$ for $j\ge1$, and $(x^{(1)}_0)^p=y$. $\square$

**Lemma 2.3 (basis of $B/u$).** The products $\prod_{j,k}(\delta^kw_j)^{e_{jk}}$ with $0\le e_{jk}<p$, almost all zero, form a basis of $B/u$ over $A$. In particular, the elements $x^\rho w^ev^f$ with $\rho\in\Lambda^g$ and $0\le e_j,f_j<p$ are $k$-linearly independent in $B/u$.

*Proof (sketch for the full statement; complete for pure monomials).* The conjugate filtration of $\bar\Delta$ (Hodge–Tate comparison, [BS, Thm. 4.11]) has $\operatorname{gr}_i\cong\Gamma^i_R(N)$, with $N=(f')/(f')^2$ free on the classes of the $f'_j$. Modulo $p$, $\delta^k(w_j)$ has filtration degree $p^k$ and image a unit multiple of $\gamma_{p^k}(\bar w_j)$. This is the computation of §3 of [the graded-pieces note](diagonal-graded-pieces.md) after crystalline base change $u\mapsto0$. By Lucas' theorem the products $\prod\gamma_{p^k}(\bar w_j)^{e_{jk}}$ with $e<p$ form an $A$-basis of $\Gamma_A(N/p)$.

For the pure monomials $x^\rho w^e$ there is a direct test. Let $D$ be the $p$-completion of $W(k)[U_j^{1/p^\infty},z_j]/(U_j-pz_j,z_j^p)$ with $\varphi(U^\alpha)=U^{p\alpha}$ and $\varphi(z_j)=0$. It is free over $W(k)[z]/(z^p)$ on $U^\alpha$, $\alpha\in\Lambda^g$, hence $p$-torsion-free. Send $[x^\alpha]\mapsto U^\alpha$ and $u\mapsto0$. Then $E\mapsto-p$, and $f'_j\mapsto U_j+pU^{(1)}_j+p^2(\cdots)=p(z_j+U^{(1)}_j+p(\cdots))$, where $U^{(1)}=h^{-1}(U)$. The envelope therefore maps to the crystalline prism $(D,(p))$, with $w_j\mapsto-(z_j+U^{(1)}_j)$ in $D/p=k[U^{1/p^\infty}]/(U)\,[z]/(z^p)$. The image of $x^\rho w^e$ is $(-1)^{|e|}U^\rho z^e$ plus terms of lower $z$-degree, which is triangular. $\square$

Only the pure part of Lemma 2.3 is used for $p>d$. The full statement is used for the leading coefficients at $p=d$ (Theorem 3.3(3)).

**The cycle.** Put
$$c_0=w_0,\qquad c_1=y=x_{g-1}^{1/p},\qquad c_i=w_{d-i}\quad(2\le i\le d-1),\qquad c_d:=c_0,\qquad \kappa_i=[i\ne0].$$
Proposition 2.2 becomes, with indices modulo $d$,
$$c_0^p=-c_1+u^pv_0,\qquad c_1^p=u\,c_2,\qquad c_i^p=-u\,c_{i+1}+u^pv_{d-i}\quad(2\le i\le d-1).\tag{2.4}$$
Give $u$ degree $1$ and $c_i$ degree $\gamma_i$. The numbers $\gamma_i$ of §0 are the unique solution of $p\gamma_i=\kappa_i+\gamma_{i+1}$ (indices mod $d$), so the main terms of (2.4) are homogeneous. Then $\deg x_j=\xi_j$ and $\deg y=\gamma_1=\xi_{g-1}/p$. One checks $\sum_i\gamma_i=(d-1)/(p-1)$. Moreover $\gamma_i>\gamma_0$ for $i\ne0$, since $(p^i-1)\gamma_0-\frac{p^{i-1}-1}{p-1}=\frac{p^{d-1}-p^{i-1}}{p^d-1}>0$.

## 3. Orders of monomials

For $z\in B$ let $\operatorname{ord}(z)=\sup\{j:z\in u^jB\}$. By Lemma 2.3 and $u$-torsion-freeness, $\operatorname{ord}(z)$ is the least $u$-power with a nonzero coefficient in the expansion along the basis. Moreover $\operatorname{ord}(z_1z_2)\ge\operatorname{ord}(z_1)+\operatorname{ord}(z_2)$.

**Digits.** Let $\mu\in\mathbf Z[1/p]_{\ge0}^g$. Put
$$n_0=\lfloor\mu_0\rfloor,\quad n_1=\lfloor p\{\mu_{g-1}\}\rfloor,\quad n_i=\lfloor\mu_{d-i}\rfloor\ (2\le i\le d-1),$$
$$\iota_j=\{\mu_j\}\ (j\ne g-1),\qquad \iota_{g-1}=\{\mu_{g-1}\}-n_1/p\in[0,1/p).$$
Then $x^\mu=u^{|\lfloor\mu\rfloor|}\,x^\iota\prod_ic_i^{n_i}$. Write $M(\iota,n)=x^\iota\prod_ic_i^{n_i}$ and $V(n)=\sum_in_ip^i$.

**Lemma 3.1 (carry calculus).** For $n\in\mathbf N^d$ with $n_i\ge p$, a *carry at $i$* replaces $n$ by $n-pe_i+e_{i+1}$ (indices mod $d$). Its cost is $\kappa_i$. Let $n\ne0$.

1. Every sequence of carries terminates. The terminal state $n^*$ is the base-$p$ digit vector of the unique $V^*\in[1,p^d-1]$ with $V^*\equiv V(n)\pmod{p^d-1}$.
2. Along any terminating sequence, the number of carries at $i$ is
$$k_i(n)=\Big\lfloor\frac{m+\sum_{l\le i}n_lp^l}{p^{i+1}}\Big\rfloor,\qquad m=\frac{V-V^*}{p^d-1}=\Big\lfloor\frac{V-1}{p^d-1}\Big\rfloor .$$
Hence the total cost $\ell(n)=\sum_{i=1}^{d-1}k_i(n)$ and the sign $\varepsilon(n)=(-1)^{\sum_{i\ne1}k_i(n)}$ do not depend on the sequence.
3. If $n_i\ge p$ then $\ell(n)=\kappa_i+\ell(n-pe_i+e_{i+1})$.

*Proof.* A carry lowers $\sum n_i$ by $p-1$ and keeps it positive. It changes $V$ by $0$ ($i<d-1$) or by $1-p^d$ ($i=d-1$). This gives (1). If $k_i$ carries occur at $i$, then $n^*_i=n_i+k_{i-1}-pk_i$ with $k_{-1}=k_{d-1}$. Hence $\sum_{l\le i}n^*_lp^l=\sum_{l\le i}n_lp^l+k_{d-1}-p^{i+1}k_i$. For $i=d-1$ this gives $k_{d-1}=m$, and $0\le\sum_{l\le i}n^*_lp^l<p^{i+1}$ gives the formula. (3) follows by performing the carry at $i$ first. $\square$

Set $L(\mu)=|\lfloor\mu\rfloor|+\ell(n(\mu))$, $\varepsilon(\mu)=\varepsilon(n(\mu))$ and $N(\mu)=M(\iota,n^*)=x^{\iota}y^{n_1^*}w_0^{n^*_0}\prod_{i\ge2}w_{d-i}^{n^*_i}$. Since $\iota_{g-1}+n_1^*/p<1$, $N(\mu)$ is one of the basis monomials $x^\rho w^e$ of Lemma 2.3. If $V=0$, then $\lfloor\mu\rfloor=0$, $L=0$ and $N(\mu)=x^\iota$.

**Lemma 3.2 (cascade).** For $T\in\mathbf N^d$ and $i\in\mathbf Z/d$, $\ell(T+e_{i+1})-\ell(T)\in[0,d-1]$. If $i\ne0$, equality with $d-1$ holds iff $T^*=(p-1,\dots,p-1)$, that is, iff $T\ne0$ and $V(T)\equiv0\pmod{p^d-1}$.

*Proof.* A terminating sequence for $T$ stays legal for $T+e_{i+1}$ and leads to $T^*+e_{i+1}$. Let $r$ be the number of consecutive digits $T^*_{i+1},T^*_{i+2},\dots$ equal to $p-1$ ($0\le r\le d$). Carrying at $i+1,\dots,i+r$ then terminates. For $r=d$, the last chip lands on the emptied position $i+1$. The cost is the number of positions $\ne0$ among $i+1,\dots,i+\min(r,d)$, at most $d-1$. For $r\le d-1$ the cost is $d-1$ only if $r=d-1$ and $0\notin\{i+1,\dots,i+d-1\}$, i.e. $i=0$. For $r=d$ the cost is exactly $d-1$. $\square$

**Theorem 3.3.** Assume $p\ge d$. Let $\iota$ be as above and $n\in\mathbf N^d$.

1. $\operatorname{ord}M(\iota,n)\ge\ell(n)$.
2. If $p>d$, then $M(\iota,n)\equiv\varepsilon(n)\,u^{\ell(n)}M(\iota,n^*)\pmod{u^{\ell(n)+1}}$.
3. If $p=d$, then $M(\iota,n)\equiv u^{\ell(n)}\big(\varepsilon(n)M(\iota,n^*)+a\,v_{d-i}\,x^\iota\textstyle\prod_sc_s^{p-1}\big)\pmod{u^{\ell(n)+1}}$ for some $a\in\mathbf F_p$. Here $a=0$ unless $V^*\equiv p^{i+1}\pmod{p^d-1}$ for some $2\le i\le d-1$, i.e. $V^*\in\{p^3,\dots,p^{d-1},1\}$. For $d=3$ this means $V^*=1$.

In all cases $\operatorname{ord}M(\iota,n)=\ell(n)$. Consequently, for $p\ge d$,
$$\operatorname{ord}(x^\mu)=L(\mu)=|\lfloor\mu\rfloor|+\sum_{i=1}^{d-1}k_i(n(\mu)),$$
and for $p>d$, $x^\mu\equiv\varepsilon(\mu)u^{L(\mu)}N(\mu)\pmod{u^{L(\mu)+1}}$.

*Proof.* Induction on $|n|=\sum n_i$. If all $n_i<p$, then $M(\iota,n)$ is a basis element, $\ell(n)=0$ and $n^*=n$. Otherwise pick $i$ with $n_i\ge p$ and put $T=n-pe_i$. By (2.4),
$$M(\iota,n)=s_i\,u^{\kappa_i}M(\iota,T+e_{i+1})+u^p\,v_{(i)}M(\iota,T),$$
with $s_1=+1$ and $s_i=-1$ otherwise. Here $v_{(0)}=v_0$, $v_{(i)}=v_{d-i}$ for $i\ge2$, and the second term is absent for $i=1$. By Lemma 3.1(3) the first term has order at least $\kappa_i+\ell(T+e_{i+1})=\ell(n)$. The second has order at least $p+\ell(T)$. Its excess over $\ell(n)$ is
$$\epsilon_i(T)=p-\kappa_i-\big(\ell(T+e_{i+1})-\ell(T)\big)\ \ge\ p-d\ \ge0$$
by Lemma 3.2. This proves (1).

If $p>d$, then $\epsilon_i(T)>0$, and (2) follows from the induction hypothesis for $T+e_{i+1}$. The signs multiply correctly, and $(T+e_{i+1})^*=n^*$ because carries preserve $V$ modulo $p^d-1$.

Now let $p=d$. By Lemma 3.2, $\epsilon_i(T)=0$ iff $i\ne0$ and $T^*$ is the all-$(p-1)$ state, i.e. $V(n)\equiv p^{i+1}$. Since $i=1$ has no error term, this needs $2\le i\le d-1$. The residue $V(n)$ is the same along all carries, and the $p^{i+1}$ are distinct modulo $p^d-1$, so only one $i$ can occur. In that case the induction hypothesis for $T$ applies with $V^*(T)=p^d-1$, which is not of the special form. It gives $M(\iota,T)\equiv\pm u^{\ell(T)}x^\iota\prod c_s^{p-1}$, a pure leading term. So the error term contributes $\pm v_{d-i}x^\iota\prod c_s^{p-1}$ at order exactly $\ell(n)$, and (3) follows by induction. The monomials $M(\iota,n^*)=x^\iota c_{i+1}$ and $v_{d-i}x^\iota\prod c_s^{p-1}$ are distinct elements of the basis of Lemma 2.3, so the leading coefficient is nonzero. $\square$

**Remark 3.4 (homogeneity).** Each carry preserves degree: $p\gamma_i=\kappa_i+\gamma_{i+1}$. Hence
$$L(\mu)=\deg\mu-\deg N(\mu),\qquad \deg N(\mu)=\textstyle\sum_j\iota_j\xi_j+\sum_in^*_i\gamma_i .$$
If $V\ge1$ then $\deg N(\mu)\ge\gamma_0$. Always $\deg N(\mu)<D:=\sum_{j\ne g-1}\xi_j+\xi_{g-1}/p+(d-1)$, using $\iota_{g-1}<1/p$ and $(p-1)\sum\gamma_i=d-1$. For $d=3$, $D=3+(p+1)^2/(q-1)$.

**Example 3.5 ($p<d$: the formula fails).** Let $p=3$, $d=4$ and $\mu=(2,2,17/3)$. Then $n=(2,2,5,2)$, $V=107$, $m=1$, $k=(1,1,2,1)$ and $L(\mu)=9+4=13$. The exact expansion is
$$x^\mu\equiv u^{12}\,x_2^{2/3}w_0^2w_1^2w_2^2\,v_2+u^{13}(w_1+2x_2^{2/3}w_0^2w_2^2v_1)\pmod{u^{14}},$$
with no $v_j^p$ below $u^{15}$. Thus $\operatorname{ord}(x^\mu)=12<L(\mu)$. In the proof above, a carry at $i=2$ into the all-$2$ state has $\epsilon=p-1-(d-1)=-1$. ([`hand_example.py`](../scripts/lt_dual/hand_example.py).)

**Remark 3.6 ($d=2$).** Here $g=1$ and $L(\mu)=\lfloor(p^2J-1)/(p^2-1)\rfloor$ with $J=\lfloor p\mu\rfloor$ (for $J\ge1$). This is the order $L(e)$ of [the Lubin–Tate note](lubin-tate-diagonal-ideals.md#orders-of-fractional-powers) for $q=p^2$.

## 4. The ideals $I_n$

For $x=\sum_\lambda a_\lambda x^\lambda\in A$, take the lift $z=\sum[a_\lambda]x^\lambda$. Then $z^{p^k}=\sum a_\lambda^{p^k}x^{p^k\lambda}$, and $\operatorname{ord}_k(x)=\min(p^k,\operatorname{ord}(z^{p^k}))$.

**Corollary 4.1.** Let $p\ge d$. Then $\operatorname{ord}_k(x^\lambda)=\min(p^k,L(p^k\lambda))$, and $x^\lambda\in I_n$ iff
$$\text{(T1)}\ \ L(p^n\lambda)\ge p^n\qquad\text{and}\qquad\text{(T2)}\ \ L(p^{n-1}\lambda)\ge p^{n-1}-n.$$
Let $S_n\subset\Lambda^g$ be this set. Then $x^\lambda\in I_n$ iff $\lambda\in S_n$, and the span of $\{x^\lambda:\lambda\in S_n\}$ is the largest monomial ideal in $I_n$.

**Proposition 4.2 (grid).** $L(p^n\lambda)$ depends only on $\lfloor p^n\lambda_j\rfloor$ ($j\ne g-1$) and $\lfloor p^{n+1}\lambda_{g-1}\rfloor$. Hence $S_n$ is a union of cells of the grid $G_n=(p^{-n}\mathbf Z)^{g-1}\times p^{-n-1}\mathbf Z$ (last factor: coordinate $g-1$). The minimal generators of the monomial part of $I_n$ are finitely many monomials $x^\lambda$ with $\lambda\in G_n$.

*Proof.* The digits $n(p^n\lambda)$ are $\lfloor p^n\lambda_j\rfloor$ and $\lfloor p\{p^n\lambda_{g-1}\}\rfloor$. Test (T2) depends on the coarser grid $G_{n-1}$. $\square$

**Proposition 4.3 (band and union).** Let $p\ge d$.

1. If $\lambda$ satisfies (T1) then $\deg\lambda\ge1+\gamma_0/p^n$. Conversely, $\deg\lambda\ge1+D/p^n$ implies (T1).
2. $\bigcup_nS_n=\{\lambda\in\Lambda^g:\deg\lambda>1\}$.

*Proof.* (1) By Remark 3.4, (T1) reads $p^n(\deg\lambda-1)\ge\deg N(p^n\lambda)$, and $\gamma_0\le\deg N<D$ when $V\ge1$. If $V=0$ then $L=0$. (2) Let $\deg\lambda>1$. By (1), (T1) holds once $p^n(\deg\lambda-1)\ge D$. By Remark 3.4, $L(p^{n-1}\lambda)>p^{n-1}\deg\lambda-D\ge p^{n-1}-n$ for large $n$, so (T2) holds as well. If $\deg\lambda\le1$, then either $V=0$ and $L=0$, or $L(p^n\lambda)\le p^n-\gamma_0<p^n$. $\square$

For $d=2$ this gives $\lambda>1-1/p^2$, as in Example 10.4 of the paper. For $d\ge3$, $\bigcup_nS_n$ is only the monomial part of $M=\bigcup_nI_n$ (Cor. 5.4).

**Proposition 4.4 (the second test).** Let $p\ge d$.

1. Let $d\ge3$. For $n\ge2d-3$, (T1) implies (T2). (For $d=2$, see §5.2.)
2. For $d=3$, (T1) implies (T2) for every $n\ge2$. Hence $S_n=\{L(p^n\lambda)\ge p^n\}$.
3. (T2) is not implied by (T1) for $(p,d,n)=(5,4,2),(7,4,2),(5,4,3),(5,5,2)$. For example, with $p=5$, $d=4$ and $\lambda=(4,4,14)/25$, one has $L(25\lambda)=25$ but $L(5\lambda)=2<3$.

*Proof.* (1) Assume (T1). By Prop. 4.3(1) and Remark 3.4,
$$L(p^{n-1}\lambda)=p^{n-1}\deg\lambda-\deg N>p^{n-1}+\gamma_0/p-D .$$
Here $D-\gamma_0/p=2d-3+\big(\tfrac{d-1}{p-1}-\gamma_2-\gamma_0/p\big)$, and the bracket lies in $(0,1)$ for $p\ge d$. Since $L$ is an integer, $L(p^{n-1}\lambda)\ge p^{n-1}-(2d-3)$.

(2) For $n\ge3$ use (1). For $n=2$, note that $p\lambda\in[0,p)^g$ has all digits $<p$, so $L(p\lambda)=\sum_j\lfloor p\lambda_j\rfloor$. If $a_j=\lfloor p\lambda_j\rfloor$ satisfy $\sum a_j\le p-3$, then $\deg\lambda<\sum_j(a_j+1)\xi_j/p\le(p-1)\xi_1/p=(p^3-p)/(p^3-1)<1$, using $\xi_1>\xi_0$. So (T1) fails.

(3) In the example, $25\lambda=(4,4,14)$ gives $n=(4,0,14,4)$, $V=854$, $m=1$, $k=(1,0,2,1)$ and $L=22+3=25$. Also $5\lambda=(4/5,4/5,14/5)$ has no carries and $L=2$. The other cases are counted in §6. $\square$

**Proposition 4.5 (sums of monomials).**

1. Let $p>d$, or $p=d$ with $V^*$ not special in the sense of Theorem 3.3(3). Monomials $x^\mu$ and $x^{\mu'}$ have proportional leading terms iff $L(\mu)=L(\mu')$ and $N(\mu)=N(\mu')$. Given the second condition, the first is equivalent to $\deg\mu=\deg\mu'$. And $N(\mu)=N(\mu')$ iff $\iota(\mu)=\iota(\mu')$ and $V(\mu)\equiv V(\mu')\pmod{p^d-1}$.
2. (Top collisions.) Under the hypothesis of (1) for $p^n\lambda$ and $p^n\lambda'$: if $L(p^n\lambda)=L(p^n\lambda')=p^n-1$, $N(p^n\lambda)=N(p^n\lambda')$ and both satisfy (T2), then $x^\lambda-\varepsilon(p^n\lambda)\varepsilon(p^n\lambda')\,x^{\lambda'}\in I_n$.
3. (Blocks, $n\le2$.) Let $\lambda\sim\lambda'$ iff $\lambda-\lambda'\in(p^{-n}\mathbf Z)^{g-1}\times p^{-n-1}\mathbf Z$. Then $I_n=\bigoplus_{[\lambda]}\big(I_n\cap\operatorname{span}[\lambda]\big)$ for $n\le2$. In particular the projection of $I_n$ to $V_N=\operatorname{span}\{x^\lambda:\lambda\in(p^{-N}\mathbf Z)^g\}$ lies in $I_n$ when $N\ge n+1$.

*Proof.* (1) follows from Theorem 3.3 and Remark 3.4. For (2), $h^{p^n}=x^{p^n\lambda}-\varepsilon\varepsilon'x^{p^n\lambda'}\equiv0\pmod{u^{p^n}}$, and (T2) holds termwise. For (3), the relations of Prop. 2.2 change the $x$-exponent only by elements of $\mathbf Z^{g-1}\times p^{-1}\mathbf Z$. Hence the expansion of $x^{p^n\lambda}$ modulo $u^{p^2}$ lives on basis elements $x^\rho w^ev^f$ with $\rho\equiv p^n\lambda$ modulo that lattice. The test (T2) is compatible with the finer equivalence for $n-1$. $\square$

The argument for part (3) does not extend beyond $u^{p^2}$. The $\delta^2$-relation brings in $(x^{(2)}_0)^{p^2}=x_{g-2}^{1/p}$ for $d\ge3$ (§7).

For $d=3$, $(q-1)\xi_0=p(p^2+1)$ and $(q-1)\xi_1=p^2(p+1)$. Hence $\deg$ is constant exactly along the direction $\big(p(p+1),-(p^2+1)\big)$. All collisions at a given stage differ by multiples of it. For example, the pair in Prop. 5.3 differs by $p^{-3}\big(p(p+1),-(p^2+1)\big)$.

## 5. The graded pieces

### 5.1 $n=1$

At stage one there are no carries ($p\lambda\in[0,p)^g$), so $L(p\lambda)=\sum_j\lfloor p\lambda_j\rfloor$, and distinct monomials have distinct normal forms. Hence $I_1$ is monomial and $I_1=\mathfrak a^p$, which recovers Prop. 9.4 of the paper. For $d=2$, $I_1=0$. For $d\ge3$, $\operatorname{gr}_1=\mathfrak a^p$ has minimal generators $x^{\nu/p}$ with $|\nu|=p$ and $\nu_j\le p-1$. It is not free on them ([graded-pieces note, Prop. 2.1](diagonal-graded-pieces.md#2-the-first-piece-for-every-g)).

### 5.2 $d=2$: complete answer

For $g=1$, equal degree forces equal exponent, so there are no collisions and every $I_n$ is monomial. By Remark 3.6 the tests coincide with those of the Lubin–Tate note for $q=p^2$. Hence
$$I_1=0,\qquad I_n=x^{c_n}A,\quad c_n=1-\frac1{p^2}+\frac1{p^{n+1}}\ (n\ge2),\qquad \operatorname{gr}_n\cong A/\big(x^{(p-1)/p^{n+1}}\big)\cdot x^{c_n}.$$
So $\operatorname{gr}_n$ is free of rank one over $A/(x^{(p-1)/p^{n+1}})$. Since $J=0$ for $d=2$ (Theorem 2.1 of the paper), $\operatorname{gr}_n=\operatorname{gr}_n^\beta$.

### 5.3 $d\ge3$, $n\ge2$

**Monomial classes.** By Cor. 4.1, $x^\lambda$ is a nonzero class in $\operatorname{gr}_n$ iff $\lambda\in S_n\smallsetminus S_{n-1}$. Such $\lambda$ satisfy $\deg\lambda\ge1+\gamma_0/p^n$ (Prop. 4.3). If (T2) holds at stage $n-1$, then (T1) fails there and $\deg\lambda<1+D/p^{n-1}$. This is the case for $n=2$, where (T2) at stage $1$ is empty, and for $d=3$ and all $n$ (Prop. 4.4). So for $n=2$, and for $d=3$ and all $n\ge2$, the monomial support of $\operatorname{gr}_n$ lies in the band $1+\gamma_0p^{-n}\le\deg\lambda<1+Dp^{1-n}$. The minimal generators of $S_n$ are finite in number (Prop. 4.2). For $d=3$, $p=3$, in units of the grid $G_n$:

* $n=1$ (units $1/9$): $(3,6),(6,3)$.
* $n=2$ (units $1/27$): $(0,21),(3,18),(6,17),(9,14),(12,11),(15,8),(18,7),(21,4),(24,1)$.
* $n=3$ (units $1/81$): 26 generators, from $(0,61)$ to $(75,0)$; the full list is in §6.

For $p=5$, $n=2$ there are 25 generators (units $1/125$). As in [Prop. 2.1(3) of the graded-pieces note](diagonal-graded-pieces.md#2-the-first-piece-for-every-g), the monomial generators satisfy nontrivial relations in $\operatorname{gr}_n$. For instance ($d=p=3$, $n=2$): $x_0^{1/9}\cdot x^{(0,21)/27}=x_1^{1/9}\cdot x^{(3,18)/27}=x^{(3,21)/27}\notin I_1$.

**Proposition 5.3 (a non-monomial class in $\operatorname{gr}_2$, $d=3$).** Let $d=3$ and $p\ge3$. Put
$$\lambda=\Big(\frac1p,\ \frac{p-2}p+\frac{p-1}{p^3}\Big),\qquad \lambda'=\Big(\frac{2p+1}{p^2},\ \frac{p-2}p-\frac{p^2-p+2}{p^3}\Big),\qquad h=x^\lambda-x^{\lambda'}.$$
Then $h\in I_2\smallsetminus I_1$, neither $x^\lambda$ nor $x^{\lambda'}$ lies in $I_2$, and the class of $h$ in $\operatorname{gr}_2$ is not in the span of the monomial classes.

*Proof.* $p^2\lambda=(p,\ p^2-2p+1-1/p)$ has digits $n=(p,p-1,p^2-2p)$, $\iota=0$, $|\lfloor\cdot\rfloor|=p^2-p$ and $V=p^4-2p^3+p^2$. Hence $V^*=p^2+p-2$, $n^*=(p-2,0,1)$, $m=p-2$, $k=(1,1,p-2)$ and $L=p^2-1$. Likewise $p^2\lambda'=(2p+1,\ p^2-3p+1-2/p)$ has digits $n=(2p+1,p-2,p^2-3p)$, $\iota=0$, $|\lfloor\cdot\rfloor|=p^2-p+1$ and $V=p^4-3p^3+p^2+1$. Hence again $V^*=p^2+p-2$, with $m=p-3$, $k=(2,1,p-3)$ and $L=p^2-1$.

Both have $N=w_0^{p-2}w_1$ and sign $(-1)^{k_0+k_2}=(-1)^{p-1}=+1$. Since $V^*\ne1$, the leading terms are pure also for $p=3$ (Theorem 3.3(3)). So $h^{p^2}\equiv u^{p^2-1}(N-N)=0\pmod{u^{p^2}}$, i.e. $h$ passes (T1).

At stage one there are no carries: $L(p\lambda)=1+(p-2)=p-1$ and $L(p\lambda')=2+(p-3)=p-1$, both $\ge p-2$. So $h$ passes (T2) and $h\in I_2$. Neither monomial passes (T1), since $L=p^2-1$, and neither lies in $I_1=\mathfrak a^p$, since $\sum\lfloor p\lambda_j\rfloor=p-1$. Hence $h\notin I_1$, because $I_1$ is monomial.

Finally, suppose $h\equiv\sum c_\mu x^\mu\pmod{I_1}$ with all $\mu\in S_2$. Since $I_1$ is spanned by monomials with exponents in $S_1\subset S_2$, $h$ would lie in $\operatorname{span}\{x^\mu:\mu\in S_2\}$. But $h$ has coefficient $1$ at $x^\lambda$, and $\lambda\notin S_2$. $\square$

**Corollary 5.4.** For $d=3$, $\deg\lambda=\deg\lambda'=1-\frac{p-2+1/p}{p^3-1}<1$. Hence $x^\lambda,x^{\lambda'}\notin\bigcup_mI_m=M$, while $x^\lambda-x^{\lambda'}\in M$. So $M=H^0(\mathcal K\otimes^L\mathbf F_p)$ is not spanned by monomials. Its monomial part is $\{\deg\lambda>1\}$ (Prop. 4.3).

*Proof.* $(q-1)\deg\lambda=p^3-p+1-1/p$ by direct computation, and the same for $\lambda'$. Also $L(p^m\lambda)=p^m\deg\lambda-\deg N\le p^m\deg\lambda<p^m$ for all $m$. $\square$

At $p=3$ the pair is $\lambda=(9,11)/27$, $\lambda'=(21,1)/27$. [`family_d3.py`](../scripts/lt_dual/family_d3.py) confirms the arithmetic for $p\le19$.

**Proposition 5.5 (a non-monomial class in $\operatorname{gr}_3$, $d=p=3$).** The element
$$h=x^{(6,52)/81}-x^{(18,42)/81}$$
lies in $I_3$. Its class in $\operatorname{gr}_3$ is not in the span of the monomial classes.

*Proof.* Both $27\lambda$ have $L=26$, the same normal form $w_0^2$ ($V^*=2$, not special) and the same sign. They also pass (T2), with $L(9\lambda)\ge6$. So $h\in I_3$, as in Prop. 4.5(2). Suppose $h-\sum c_\mu x^\mu\in I_2$ with $x^\mu$ monomials in $I_3$. Projecting to the block of $(6,52)/81$ in $V_4$ (Prop. 4.5(3), $n=2$, $N=4$) gives an element of $I_2\cap V_4$ with coefficient $1$ at $x^{(6,52)/81}$, because $(6,52)/81\notin S_3$. But the exact computation of $I_2\cap V_4$ (dimension $4266$) shows that $x^{(6,52)/81}$ occurs in none of its elements. $\square$

[`gr3_nonmonomial.py`](../scripts/lt_dual/gr3_nonmonomial.py) certifies 12 such classes at $p=3$, $N=4$, all with normal forms $x^\iota w_0^2$. At $p=5$, $N=3,4$, every stage-3 top-collision monomial occurs in $I_2\cap V_N$, so the method certifies none there.

**Exact computations for $n=2$ (§6, Table 1).** $I_2\cap V_N$ is not spanned by monomials for $(p,d,N)=(3,3,3),(5,3,3),(3,4,2),(3,4,3),(5,4,2),(3,5,2)$. Since $I_1$ is monomial, each of these gives non-monomial classes in $\operatorname{gr}_2$. These computations are exact modulo $u^{p^2}$ and do not use Theorem 3.3, so they also hold for $p<d$.

For $d=3$ the non-monomial part decomposes along collision classes (same $L$ and same $N$ at stage $2$). The sum of the per-class kernels equals the excess (Table 2). Only classes with $L\ge7$ ($p=3$) and $L\ge17$ ($p=5$) contribute. This is observed, not proved.

### 5.4 Kernel part and cokernel part

Recall $0\to\operatorname{gr}_n^J\to\operatorname{gr}_n\to\operatorname{gr}_n^\beta\to0$ ([Katz note, §6.2](katz-injectivity-check.md#62-reduced-pieces-the-kernel-part-and-the-cokernel-part)).

* $d=2$: $J=0$, so $\operatorname{gr}_n=\operatorname{gr}_n^\beta$ is the cyclic module of §5.2.
* $d\ge3$: $J\ne0$ (Theorem 2.1 of the paper). By Prop. 11.1 there, $s_r=\prod_jx_j^{1-p^{-r}}$ (in the coordinates of (7)) lies in $\bar J\cap I_1$ for $r\gg0$. Indeed $\sum_j\lfloor p(1-p^{-r})\rfloor=g(p-1)\ge p$, so $s_r\in\mathfrak a^p$. Hence $\operatorname{gr}_1^J\ne0$, a coordinate-free statement.

Neither the computations above nor the tools of the paper separate $\operatorname{gr}_n^J$ from $\operatorname{gr}_n^\beta$ for $n\ge2$, or decide whether $\operatorname{gr}_1^\beta\ne0$. The orders computed here see only $\operatorname{gr}_n$.

## 6. Machine computations

All scripts are in [`scripts/lt_dual/`](../scripts/lt_dual/). Expansions in $B$ use [`envelope.py`](../scripts/lt_dual/envelope.py), which applies the relations of Prop. 2.2 term by term. The result is exact modulo $u^{p^2}$, below which no $v_j^p$ can occur.

**Table 1.** $I_n\cap V_N$ ([`diagonal_ideals.py`](../scripts/lt_dual/diagonal_ideals.py)). Each entry gives the dimension and the number of monomials; the difference is the non-monomial excess. $I_1$ is monomial ($=\mathfrak a^p$) in all cases. The monomial counts agree with Cor. 4.1 in all cases.

| $(p,d,N)$ | $\dim I_1$ | $\dim I_2$ | monomials in $I_2$ | excess |
|---|---|---|---|---|
| $(3,3,2)$ | 27 | 44 | 44 | 0 |
| $(3,3,3)$ | 243 | 474 | 426 | 48 |
| $(5,3,2)$ | 250 | 344 | 344 | 0 |
| $(5,3,3)$ | 6250 | 10575 | 8880 | 1695 |
| $(7,3,2)$ | 1029 | 1308 | 1308 | 0 |
| $(3,4,2)$ | 459 | 624 | 612 | 12 |
| $(3,4,3)$ | 12393 | 17541 | 16767 | 774 |
| $(5,4,2)$ | 11250 | 13756 | 13406 | 350 |
| $(3,5,2)$ | 5346 | 6297 | 6240 | 57 |

**Table 2.** Non-monomial part of $I_2\cap V_3$ for $d=3$ by stage-2 order $L$ of the monomials ([`analyze_classes.py`](../scripts/lt_dual/analyze_classes.py)). Lower $L$ contribute $0$.

| $p$ | $L$: kernel dimension | total |
|---|---|---|
| 3 | $7$: 18, $8$: 30 | 48 |
| 5 | $17$: 10, $18$: 50, $19$: 100, $20$: 140, $21$: 310, $22$: 350, $23$: 355, $24$: 380 | 1695 |

At $p=3$ a typical element is $x^{(12,8)/27}-x^{(0,18)/27}$, with $L=8$. At $p=5$ some classes of size $4$ have kernel dimension $2$, e.g. $x^{(60,28)/125}+x^{(0,80)/125}+3x^{(30,54)/125}$ at $L=19$.

**Table 3.** Complete check of (T1)$\Rightarrow$(T2) on the grid $G_n$ ([`second_test.py`](../scripts/lt_dual/second_test.py)). The table gives the number of cells satisfying (T1) and how many of them fail (T2). Rows with $p<d$ are omitted, since there $L$ is not the order.

| $(p,d,n)$ | (T1) cells | (T2) fails |
|---|---|---|
| $(3,3,2),(5,3,2),(7,3,2),(11,3,2),(13,3,2)$ | 142, 1776, 9318, 86670, 197952 | 0 |
| $(3,3,3),(5,3,3),(7,3,3)$ | 1430, 46744, 470238 | 0 |
| $(3,3,4),(3,3,5)$ | 13311, 121073 | 0 |
| $(5,4,2)$ | 67444 | 27 |
| $(7,4,2)$ | 709183 | 531 |
| $(5,4,3)$ | 8676760 | 898 |
| $(5,5,2)$ | 1885195 | 2347 |

**Further checks.**
* [`check_theorem_a.py`](../scripts/lt_dual/check_theorem_a.py) expanded beyond $u^{p^2}$, skipping monomials where some $v_j^p$ occurs below the cut. For $(p,d)=(5,3)$ to $u^{60}$, $(7,3)$ to $u^{80}$ and $(5,4)$ to $u^{40}$: $\operatorname{ord}=L$ and the leading coefficients are pure. For $(3,3)$ to $u^{26}$: $\operatorname{ord}=L$, and 33 leading coefficients carry a $v$-term, all with $V^*=1$. For $(3,4)$ to $u^{26}$: 9 violations of $\operatorname{ord}=L$, consistent with Example 3.5.
* [`explore_orders.py`](../scripts/lt_dual/explore_orders.py) compares exact orders with $L$ on grids $\mu\in[0,p^2)^g$.
* [`staircase.py`](../scripts/lt_dual/staircase.py): the minimal generators of $S_3$ for $d=p=3$ (units $1/81$) are $(0,61),(3,58),(6,55),(9,52),(12,51),(15,48),(18,45),(21,42),(24,41),(27,38),(30,35),(33,32),(36,31),(39,28),(42,25),(45,22),(48,21),(51,18),(54,15),(57,12),(60,11),(63,8),(66,5),(69,2),(72,1),(75,0)$.
* [`top_collisions.py`](../scripts/lt_dual/top_collisions.py) lists stage-$n$ top collisions for $d=3$ and checks (T2).

## 7. Log: status, partial results and blocked routes

**Proved here.**
* Prop. 1.1 (model), Lemma 2.1 ($f'$ modulo $p^2$) and Prop. 2.2 (relations). Lemma 2.3 is complete for pure monomials and sketched for the $v$-terms.
* Theorem 3.3 for $p\ge d$: all orders, not only below $u^{p^2}$. The lower bound uses only $\operatorname{ord}(v\,z)\ge\operatorname{ord}(z)$, so the $\delta^2$-level relations are never needed.
* Cor. 4.1, Props. 4.2–4.5, the $d=2$ answer, Props. 5.3 and 5.5, and Cor. 5.4. Prop. 5.5 also uses the exact computation of $I_2\cap V_4$.

**Machine facts, not proved in general.** The non-monomial excess in Table 1 for $d=4,5$. The decomposition of the non-monomial part of $I_2$ along collision classes (Table 2).

**Not determined.**
* A description of all of $I_n$ (including non-monomial elements) for $n\ge3$, and for $n=2$ beyond the computed grids.
* The module structure of $\operatorname{gr}_n$ for $d\ge3$, $n\ge2$: minimal number of generators and annihilators. Freeness over a quotient of $A$ is not decided. What is known: it is not spanned by monomial classes, and the monomial generators satisfy relations.
* The split $\operatorname{gr}_n^J$ versus $\operatorname{gr}_n^\beta$ for $d\ge3$, $n\ge2$, and whether $\operatorname{gr}_1^\beta\ne0$.

**Blocked routes.**
* *$p<d$.* The cascade in a carry can cost up to $d-1$ $u$'s, so the error term $u^pv$ can undercut the main term (Example 3.5). Orders then depend on the $v$-terms, whose own leading terms are known only at the first level. Monomial orders for $p<d$ are therefore available only below $u^{p^2}$, by direct expansion.
* *Exact $\delta^2$-level.* Orders $\ge p^2$ in non-monomial elements need the reduction of $v_j^p$. Applying $\delta$ twice to $E\cdot(f'_j/E)=f'_j$ expresses $v_j^p$ through $\delta^2(f'_j)$, $\delta^2(f'_j/E)$ and multiples of $u^p$. Here $\delta^2(f'_j)\bmod p$ involves the third Witt component of $f'_j$, hence $f'$ modulo $p^3$, which Lemma 2.1 does not give. For $d\ge3$ an incomplete sketch gives $v_j^p\equiv-\tfrac12(x^{(2)}_j)^{p^2}\pmod u$. This is $-\tfrac12x_{g-2}^{1/p}$ for $j=0$, $-\tfrac12x_{g-1}^{1/p}$ for $j=1$, and $0$ for $j\ge2$. It was not completed. It is not needed for Theorem 3.3, but it blocks:
  * the block decomposition (Prop. 4.5(3)) for $n\ge3$, since $x^{(2)}_0=x_{g-2}^{1/p^3}$ mixes blocks;
  * exact computation of $I_3$ on grids;
  * leading terms of collisions with $L\ge p^2$ beyond the first carry layer.
* *Monomial valuations.* As for $\mu_{p^\infty}^g$, $I_n$ is not cut out by any function of the form $\sum a_\lambda x^\lambda\mapsto\min_{a_\lambda\ne0}\phi(\lambda)$. The binomial of Prop. 5.3 lies in $I_2$ although neither of its monomials does.

**Corrections during this work.** An earlier scan of (T2) on coarser grids suggested that (T2) is automatic for $n\ge3$ when $d=4$. The complete grid check (Table 3) shows failures at $(5,4,3)$. Prop. 4.4(1) gives automaticity only for $n\ge2d-3=5$ when $d=4$. Likewise, a count of 22 generators for $S_3$ ($d=p=3$) came from a coarse grid. On the complete grid $G_3$ there are 26.
