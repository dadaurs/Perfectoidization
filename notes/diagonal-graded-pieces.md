# Graded pieces of the diagonal filtration in degree 0

The reduced ideals $I_n$ filter $H^0(\mathcal K\otimes^L\mathbf F_p)$. Their relation to the integral kernel and cokernel is described in [the Katz note](katz-injectivity-check.md). The calculations use criterion (10) of *Functions on Tate modules and their perfectizations*.

## 0. Setting and the question

Let $K/\mathbf Q_p$ be finite unramified with residue field $k$, $p$ odd, and $G/\mathcal O_K$ a connected $p$-divisible group of dimension $g$. Let $R$ be the ring of the formal Tate module and $A=R/p$. By (7) of the paper,
$$A\cong k[x_1^{1/p^\infty},\dots,x_g^{1/p^\infty}]/(x_1,\dots,x_g),$$
with $k$-basis the monomials $x^\lambda$, $\lambda\in\Lambda^g$, $\Lambda=\mathbf Z[1/p]\cap[0,1)$. Write $\mathfrak a=\ker(F_A)=(x_1^{1/p},\dots,x_g^{1/p})$.

For $n\ge1$ put $D_n=\operatorname{fib}(R\to C_n)$ and $C_n=R\Gamma(V_n,P_{pn})$. The initial term is $D_0=R[-2]$ and $Q_n=D_n/D_{n-1}$ (§9.3).

Lemma 9.3 gives $H^0(D_n)=0$. The integral chart complex (9) gives $H^0(Q_n)=0$ for $n\ge2$. For $n=1$, the triangle $D_0\to D_1\to Q_1$ gives $H^0(Q_1)=0$ since $H^1(D_0)=0$. After derived reduction modulo $p$, the ideals $I_n=H^0(D_n\otimes^L\mathbf F_p)\subset A$ fit in the exact sequence of §9.5,
$$0\to I_n/I_{n-1}\to H^0(Q_n\otimes^L\mathbf F_p)\to H^1(D_{n-1}\otimes^L\mathbf F_p).$$
We compute $\operatorname{gr}_n=I_n/I_{n-1}$ as an $A$-module. It equals $H^0(Q_1\otimes^L\mathbf F_p)$ for $n=1$. In higher degrees its inclusion above has cokernel $\ker(H^1(D_{n-1}\otimes^L\mathbf F_p)\to H^1(D_n\otimes^L\mathbf F_p))$.

## Summary of answers

1. **$n=1$, any $G$ (proved, using Prop. 9.4).** $\operatorname{gr}_1=I_1=\mathfrak a^p$ has $k$-basis $\{x^\lambda:\sum_i\lfloor p\lambda_i\rfloor\ge p\}$ and minimal generators $x^{\nu/p}$, $\nu\in\{0,\dots,p-1\}^g$, $|\nu|=p$. For $g=1$ it is $0$. For $g\ge2$ it is **not** free on these generators over any quotient of $A$: the sum $\sum_\nu A\,x^{\nu/p}$ is not direct.
2. **$n\ge2$: the answer depends on $G$, not only on $g$.** For $g=1$, the union $\bigcup_n I_n$ has basis $x^\lambda$ for $\lambda>1-1/q$, where $q=p^{\mathrm{ht}\,G}$ (Example 10.4). The individual ideals for the law $[p](Y)=pY+Y^q$ are computed in [the Lubin–Tate note](lubin-tate-diagonal-ideals.md).
3. **$G=\mu_{p^\infty}$ (proved).** $I_1=0$ and, for $n\ge2$,
$$I_n=x^{c_n}A,\qquad c_n=1-\tfrac1p+\tfrac1{p^n},\qquad \operatorname{gr}_n\cong A/\big(x^{(p-1)/p^n}\big),$$
**free of rank one over $A/(x^{(p-1)/p^n})$ on the generator $x^{1-1/p+1/p^n}$.**
4. **$G=\mu_{p^\infty}^g$, $g\ge2$.** A monomial $x^\lambda$ lies in $I_n$ iff
$$\sum_i\beta(\lfloor p^n\lambda_i\rfloor)\ge p^n\quad\text{and}\quad\sum_i\beta(\lfloor p^{n-1}\lambda_i\rfloor)\ge p^{n-1}-n,\qquad \beta(M)=M+\Big\lfloor\frac{M-1}{p-1}\Big\rfloor\ (M\ge1),\ \beta(0)=0$$
For every $n\ge2$, a binomial in §4 gives a class in $\operatorname{gr}_n$ outside the $A$-span of the monomials in $I_n$.

## 1. Frobenius-divisibility orders

Work on a chart $(\Delta,(\xi))$ as in §9.5, with $B=\Delta/p$, $d=\xi\bmod p$ (or on the Breuil–Kisin chart $(\mathfrak S,(E))$, $\mathfrak S=W(k)[[u]]$, $E=u-p$, with $d=u$; see Remark 1.2). For $x\in A$ let $z\in B$ lift its Hodge–Tate image and set
$$\operatorname{ord}_k(x)=\max\{0\le j\le p^k:\ z^{p^k}\in d^jB\}.$$
Changing $z$ by $dB$ changes $z^{p^k}$ by $d^{p^k}B$, so $\operatorname{ord}_k$ is well defined.

**Lemma 1.1.** For $n\ge1$,
$$I_n=\{x\in A:\ \operatorname{ord}_n(x)\ge p^n\ \text{and}\ \operatorname{ord}_{n-1}(x)\ge p^{n-1}-n\}.$$
Moreover, with $K_{n,1}=\{\operatorname{ord}_n\ge p^n\}$ the $n$-th Frobenius stage of §7.1, one has $I_{n-1}\subset K_{n-1,1}\subset I_n\subset K_{n,1}$.

*Proof.* This is (10) rewritten: $z^{p^n}\in d^{p^n}B$ and $z^{p^{n-1}}\in d^{p^{n-1}-n}B$. For the chain, $z^{p^{n-1}}\in d^{p^{n-1}}B$ implies both conditions for $n$. $\square$

**Remark 1.2 (charts).** Choose an embedding of $W(k)$ in $A_{\inf}(\mathcal O_{\mathbf C_p})$ and map $u\mapsto[p^\flat]$. This map of prisms is $(p,E)$-completely faithfully flat. Completed prismatic base change identifies the Breuil–Kisin calculation with the corresponding factor on the geometric chart. The factors for the other embeddings are conjugate. Reduction modulo $(p,E^j)$ detects the required divisibilities by faithful flatness.

## 2. The first piece, for every $G$

**Proposition 2.1.** $\operatorname{gr}_1=I_1=\mathfrak a^p$, and:

1. $\mathfrak a^p$ has $k$-basis $\{x^\lambda:\lambda\in\Lambda^g,\ \sum_i\lfloor p\lambda_i\rfloor\ge p\}$;
2. its minimal monomial generators are $x^{\nu/p}$, $\nu\in\{0,\dots,p-1\}^g$, $|\nu|=p$;
3. if $g=1$ then $I_1=0$; if $g\ge2$, the canonical map $\bigoplus_\nu A/\operatorname{ann}(x^{\nu/p})\to\mathfrak a^p$ is surjective but not injective. In particular $\mathfrak a^p$ is not free on its monomial generators over any quotient of $A$.

*Proof.* $I_1=\mathfrak a^p$ is Prop. 9.4. A monomial $x^\lambda$ lies in $\mathfrak a^p$ iff $\lambda\ge\nu/p$ coordinatewise for some $\nu\in\mathbf N^g$ with $|\nu|=p$, i.e. iff $\sum_i\lfloor p\lambda_i\rfloor\ge p$; since $\mathfrak a^p$ is spanned by monomials this gives (1). The minimal elements of this set satisfy $p\lambda_i\in\mathbf Z$ and $\sum p\lambda_i=p$, and $\lambda_i<1$ forces $\nu_i\le p-1$; this gives (2). For $g=1$ the condition reads $\lfloor p\lambda\rfloor\ge p$, impossible. For $g\ge2$ and $p\ge3$ put $\nu=(p-1,1,0,\dots)$, $\nu'=(p-2,2,0,\dots)$. Then
$$x_2^{1/p}\cdot x^{\nu/p}=x_1^{(p-1)/p}x_2^{2/p}=x_1^{1/p}\cdot x^{\nu'/p}\neq0,$$
so $(x_2^{1/p},-x_1^{1/p})$ is a nonzero element of the kernel. $\square$

## 3. The model $G=\mu_{p^\infty}$

Take $K=\mathbf Q_p$ (the unramified case is identical after replacing $\mathbf F_p$ by $k$). Then $R=\mathbf Z_p\langle Z^{1/p^\infty}\rangle/(Z-1)$, and we use the coordinates $x^{1/p^m}:=Z^{1/p^m}-1\bmod p$ in (7). Over $\mathfrak S$ with $\varphi(u)=u^p$ and $\varphi(Z)=Z^p$,
$$\Delta_{R/\mathfrak S}=\mathfrak S\langle Z^{1/p^\infty}\rangle\{(Z-1)/E\}^\wedge,$$
the prismatic envelope of a regular sequence [BS, Prop. 3.13, Ex. 7.9]. The ambient root algebra modulo $E$ has vanishing $p$-completed cotangent complex over $W(k)$ because the transition on relative differentials is a multiple of $p$. This allows the ambient prism in Example 7.9 by the Hodge–Tate comparison. The algebraic root algebra is free over $\mathfrak S[Z]$ on $Z^\rho$, $\rho\in\Lambda$. Flat base change of the envelope followed by completion gives
$$B=\Delta/p=\widehat\bigoplus_{\rho\in\Lambda}Z^\rho B_0,\qquad B_0=\mathfrak S[Z]\{(Z-1)/E\}^\wedge/p.$$
In characteristic $p$, $Z^\rho$ and $y_\rho:=(Z^{1/p^N}-1)^{p^N\rho}$ differ by a unipotent triangular change of basis, so also $B=\widehat\bigoplus_\rho y_\rho B_0$.

Put $w_0=(Z-1)/E$, $w_1=\delta(w_0)$ and $x=Z-1$.

**Lemma 3.1.** In $B_0$: $x=uw_0$ and $w_0^p=u(\eta w_0+u^{p-1}w_1)$ with $\eta\equiv-1\pmod u$. Moreover $\bar w_0^{\,j}\neq0$ in $B_0/u$ for $0\le j\le p-1$.

*Proof.* Apply $\delta$ to $Ew_0=x$: $\varphi(E)w_1+\delta(E)w_0^p=\delta(x)$. Modulo $p$, $\varphi(E)\equiv u^p$, $\delta(E)\equiv-1$, and $\delta(x)=((1+x)^p-1-x^p)/p\equiv\sum_{i=1}^{p-1}(-1)^{i-1}x^i/i=x\,\varepsilon(x)$ with $\varepsilon(0)=1$. Hence $w_0^p=u^pw_1-uw_0\varepsilon(uw_0)$. For nonvanishing, equip $C=W(k)[t]/(t^p)$ with the Frobenius lift $\varphi(t)=(1-(1-pt)^p)/p$. This belongs to $ptC$ and respects $t^p=0$. The map $u\mapsto0$, $Z\mapsto1-pt$ extends to the crystalline prism $(C,(p))$ by $w_0\mapsto t$. Thus $1,\bar w_0,\ldots,\bar w_0^{p-1}$ have independent images in $C/p$. $\square$

**Proposition 3.2 (proved).** For $M\ge0$ let $\beta(M)=\max\{j: x^M\in u^jB_0\}$. Then
$$\beta(0)=0,\qquad \beta(M)=M+\Big\lfloor\frac{M-1}{p-1}\Big\rfloor=\Big\lceil\frac{pM}{p-1}\Big\rceil-1\quad(M\ge1),$$
and the leading term is $x^M/u^{\beta(M)}\equiv(-1)^{a}\,\bar w_0^{\,r+1}\pmod u$, where $M-1=(p-1)a+r$, $0\le r\le p-2$.

*Proof.* Let $\mathfrak b=w_0B_0+u^{p-2}w_1B_0$. By Lemma 3.1, $w_0^{p-1}\cdot w_0=w_0^p\in u\mathfrak b$ and $w_0^{p-1}\cdot u^{p-2}w_1=u\cdot u^{p-3}w_0^{p-1}w_1\in u\mathfrak b$ (as $p\ge3$), so $w_0^{p-1}\mathfrak b\subset u\mathfrak b$. We claim that
$$w_0^{1+(p-1)a}\equiv\eta^au^aw_0\pmod{u^{a+1}\mathfrak b}\qquad(a\ge0).$$
The case $a=0$ is trivial. If it holds for $a$, multiply by $w_0^{p-1}$: the error term goes to $u^{a+1}w_0^{p-1}\mathfrak b\subset u^{a+2}\mathfrak b$, and
$$\eta^au^aw_0^p=\eta^{a+1}u^{a+1}w_0+\eta^au^{a+p}w_1,\qquad u^{a+p}w_1=u^{a+2}\cdot u^{p-2}w_1\in u^{a+2}\mathfrak b.$$
Multiplying the claim by $w_0^r$ gives $w_0^{M}=\eta^au^aw_0^{r+1}+u^{a+1}(\cdots)$. Since $\bar\eta=-1$ and $\bar w_0^{\,r+1}\neq0$ in $B_0/u$, the order of $w_0^M$ is exactly $a$, and $x^M=u^Mw_0^M$. $\square$

**Theorem 3.3 (proved).** For $G=\mu_{p^\infty}$: $\operatorname{ord}_k(x^\lambda)=\min(p^k,\beta(\lfloor p^k\lambda\rfloor))$, every $I_n$ is a monomial ideal, $I_1=0$, and for $n\ge2$
$$I_n=K_{n,1}=x^{c_n}A,\quad c_n=1-\frac1p+\frac1{p^n};\qquad \operatorname{gr}_n=I_n/I_{n-1}\cong A/\big(x^{(p-1)/p^n}\big)\cdot x^{c_n}.$$
Thus $\operatorname{gr}_n$ is free of rank one over $A/(x^{(p-1)/p^n})$ on $x^{1-1/p+1/p^n}$. Consistently, $\bigcup_nI_n=\{\lambda>1-1/p\}$, which is Example 10.4 with $q=p$.

*Proof.* Write $p^k\lambda=M+r/p^N$. Then $(x^\lambda)^{p^k}=y\,x^M$ with $y$ in the slot $y_{r/p^N}B_0$, and the order of $x^M$ in $B_0$ is $\beta(M)$. For a sum $z=\sum c_\lambda x^\lambda$ of canonical lifts, the terms of $z^{p^k}$ in each slot have distinct $M$ and hence distinct $\beta(M)$. The raw order is the least of these orders, and capping it at $p^k$ gives $\operatorname{ord}_k$. Thus each $I_n$ is spanned by monomials. Now $\beta(m)\ge p^n$ iff $m\ge p^n-p^{n-1}+1$, so $\operatorname{ord}_n(x^\lambda)\ge p^n$ iff $\lambda\ge c_n$. For $n=1$ this would need $\lambda\ge1$, so $I_1=0$. For $n\ge2$ and $\lambda\ge c_n$ we have $\lfloor p^{n-1}\lambda\rfloor\ge p^{n-1}-p^{n-2}$, hence $\beta(\lfloor p^{n-1}\lambda\rfloor)\ge p^{n-1}-1\ge p^{n-1}-n$. The second condition of Lemma 1.1 is therefore automatic, and $I_n=\{\lambda\ge c_n\}=x^{c_n}A$. Finally $\operatorname{ann}(x^{c_n}\bmod x^{c_{n-1}}A)=(x^{c_{n-1}-c_n})$ with $c_{n-1}-c_n=(p-1)/p^n$; for $n=2$ use $x^{c_1}=x=0$. $\square$

**The digit basis used in the computation.** Write $w_j=\delta^j(w_0)$. Crystalline base change at $u=0$ identifies the auxiliary envelope with the $p$-completed divided-power polynomial algebra on $t=w_0$, with $Z=1-pt$ and $\varphi(t)=(1-(1-pt)^p)/p$. To see the identification, in the crystalline envelope $\varphi(t)$ is a multiple of $p$. Once $t^{[p^j]}=t^{p^j}/(p^j)!$ is present, its Frobenius is a multiple of $p$ since $v_p((p^j)!)<p^j$. The $\delta$ relation then gives $(t^{[p^j]})^p/p$, a unit multiple of $t^{[p^{j+1}]}$. These elements generate all divided powers. The divided-power algebra with the displayed Frobenius gives the inverse map by the universal property.

Modulo $p$ the class of $w_j$ has top divided-power degree $p^j$ with unit coefficient. In fact, for any element $h$ of the divided-power ideal, $\varphi(h)/p$ has degree at most one modulo $p$. This follows from $\varphi(t)/p\equiv t\pmod p$ and $\varphi(t^{[d]})\in p^d(t^{[i]})_{i\ge1}$. In $\delta(h)=\varphi(h)/p-(p-1)!\gamma_p(h)$, applying $\gamma_p$ to a top term of degree $p^j$ gives a top coefficient multiplied by the unit $(p^{j+1})!/(p!((p^j)!)^p)$. Starting with $w_0=t$ proves the assertion. Consequently $\prod_j\bar w_j^{e_j}$, $0\le e_j<p$, form a triangular basis modulo $u$, ordered by $\sum_j e_jp^j$. As $u$ is regular and $B_0$ is $u$-complete, these lift to a completed $k[[u]]$-basis.

**Machine check.** [The order script](../scripts/beta.py) computes $w_j$ as polynomials in $x$ over $k((u))$ and uses the triangular basis to expand $x^M$ through a certified precision. The orders agree with Proposition 3.2 for $p=3$, $M<81$ and $p=5,7$, $M<p^2$. [The rank script](../scripts/leading_indep.py) gives dimensions $2,4,6$ for the spans of the leading terms in these ranges.

**The prime $2$.** The formula for the leading term in Proposition 3.2 uses odd $p$. At $p=2$ one has $w_0^2=uw_0+u^2w_1$, hence $w_0^3/u^2\equiv\bar w_0(1+\bar w_1)\pmod u$. Here $\bar w_0\bar w_1\ne0$: in the crystalline divided-power algebra it maps to $t^{[3]}\bmod 2$. The numerical order still equals $2M-1$ for $M\ge1$. Indeed $c_M=w_0^M/u^{M-1}$ is integral by $c_1=w_0$, $c_2=w_0+uw_1$ and $c_M=c_{M-1}+w_1c_{M-2}$ for $M\ge3$. The crystalline test $W(k)[t]/(t^2)$ sends $\bar w_0$ and $\bar w_1$ to $t$, and hence every $\bar c_M$ to $t$. The rank-one ideal formula follows at $2$ by the same strict-order argument.

## 4. The model $G=\mu_{p^\infty}^g$, $g\ge2$

Here $B=B^{(1)}\widehat\otimes_{k[[u]]}\cdots\widehat\otimes_{k[[u]]}B^{(g)}$ with each factor as in §3. Since $(B^{(1)}\otimes B^{(2)})/u=B^{(1)}/u\otimes_kB^{(2)}/u$, orders add on pure tensors.

**Proposition 4.1.** $\operatorname{ord}_k(x^\lambda)=\min(p^k,\sum_i\beta(\lfloor p^k\lambda_i\rfloor))$. Hence the monomials in $I_n$ are exactly those satisfying the two inequalities in item 4 of the summary.

**Proposition 4.2.** For $M_1,M_2\ge1$, the leading terms of $x_1^{M_1+p-1}x_2^{M_2}$ and $x_1^{M_1}x_2^{M_2+p-1}$ coincide. By Proposition 3.2, both are $-\ell(M_1)\otimes\ell(M_2)$ at raw order $\beta(M_1)+\beta(M_2)+p$, where $\ell(M)$ denotes the leading term of $x^M$. Their difference has strictly higher raw order.

For every $n\ge2$, put $P=p^n$ and $m=P-P/p-p$. Then
$$x_1^{1/P}x_2^{(m+p-1)/P}-x_1^{p/P}x_2^{m/P}\in I_n.$$
Neither term alone belongs to $I_n$. Its class lies outside the span of monomials in $I_n/I_{n-1}$. The membership and coefficient argument on the quotient are in [§8 of the Katz note](katz-injectivity-check.md#8-non-monomial-classes-in-the-product).

The [binomial scan](../scripts/mu2.py) restricts to opposite shifts $(p-1)p^{N-k}$ on the denominator-$p^N$ grid. At $p=3$ it finds $3$ in $I_2$ for $N=2$, and $27$ in $I_2$ and $39$ in $I_3$ for $N=3$. The counts over all normalized pairs are $4$, $36$ and $79$, respectively, by [the table verification](../scripts/verify_diagonal_tables.py).

Minimal generators of the monomial subideals for $p=3$, $g=2$ (exponents in units of $1/27$):
* $I_1$: $(9,18),(18,9)$, i.e. $\mathfrak a^3$;
* $I_2$: $(3j,21-3j)$, $0\le j\le7$, i.e. $\lambda_1+\lambda_2\ge7/9$ on the lattice $\frac19\mathbf Z^2$;
* $I_3$: $(j,19-j)$, $0\le j\le19$, i.e. $\lambda_1+\lambda_2\ge19/27$.

## 5. Remaining calculations

* The full generator set for $I_n$ for $\mu_{p^\infty}^g$, $g\ge2$.
* The cokernel of $\operatorname{gr}_n\to H^0(Q_n\otimes^L\mathbf F_p)$ in higher degrees.
* The calculation for general $G$. For the one-dimensional law $[p](Y)=pY+Y^q$ over an unramified base, see [the explicit calculation](lubin-tate-diagonal-ideals.md). For the Cartier dual of an unramified Lubin–Tate group of degree $d$, [the Lubin–Tate dual note](lt-dual-diagonal-filtration.md) computes the orders of all monomials for $p\ge d$ and the monomial part of every $I_n$. It gives the complete answer for $d=2$, and non-monomial classes in $\operatorname{gr}_2$ for $d=3$ and every $p\ge3$.
