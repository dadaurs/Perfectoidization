# Graded pieces of the diagonal filtration in degree 0

*Review (2026-12-07): see [`katz-injectivity-check.md`](katz-injectivity-check.md). The ideals $I_n$ below are not contradicted by the injectivity of the Katz morphism for $\mu_{p^\infty}$: they live in $M=H^0(\mathcal K\otimes^L\mathbf F_p)$, and for $\mu_{p^\infty}$ the Bockstein embeds them into the $p$-torsion of the cokernel $S/\rho(R)$, not into $J/pJ$. The reading of "graded pieces in degree 0" in §0 is corrected in §6 of that file.*

*Status: working document. Results marked **(proved)** have complete proofs below, conditional only on the criterion (10) of the source paper. Results marked **(machine-verified)** were checked with the scripts in `scripts/`. See the log for blocked routes.*

## 0. Setting and the question

Let $K/\mathbf Q_p$ be finite unramified with residue field $k$, $p$ odd, and $G/\mathcal O_K$ a connected $p$-divisible group of dimension $g$. Let $R$ be the ring of the formal Tate module and $A=R/p$. By (7) of the paper,
$$A\cong k[x_1^{1/p^\infty},\dots,x_g^{1/p^\infty}]/(x_1,\dots,x_g),$$
with $k$-basis the monomials $x^\lambda$, $\lambda\in\Lambda^g$, $\Lambda=\mathbf Z[1/p]\cap[0,1)$. Write $\mathfrak a=\ker(F_A)=(x_1^{1/p},\dots,x_g^{1/p})$.

The diagonal filtration is $D_n=\operatorname{fib}(R\to C_n)$, $C_n=R\Gamma(V_n,P_{pn})$, with graded pieces $Q_n=D_n/D_{n-1}$ (§9.3).

**Degree 0.** Integrally $H^0(D_n)=H^0(Q_n)=0$ for all $n$ (Lemma 9.3: the chart complex (9) is concentrated in degree one). Thus the graded pieces are *zero* in degree 0, and the degree-0 question only has content after reduction modulo $p$. There one has the nested ideals $I_n=H^0(D_n\otimes^L\mathbf F_p)\subset A$ and the exact sequence of §9.5,
$$0\to I_n/I_{n-1}\to H^0(Q_n\otimes^L\mathbf F_p)\to H^1(D_{n-1}\otimes^L\mathbf F_p).$$
**Reading adopted.** The "graded pieces in degree 0" are $\operatorname{gr}_n:=I_n/I_{n-1}$, as $A$-modules. The question is whether $\operatorname{gr}_n$ is free (over $A$ or a quotient of $A$) on explicit generators.

## Summary of answers

1. **$n=1$, any $G$ (proved, using Prop. 9.4).** $\operatorname{gr}_1=I_1=\mathfrak a^p$ has $k$-basis $\{x^\lambda:\sum_i\lfloor p\lambda_i\rfloor\ge p\}$ and minimal generators $x^{\nu/p}$, $\nu\in\{0,\dots,p-1\}^g$, $|\nu|=p$. For $g=1$ it is $0$. For $g\ge2$ it is **not** free on these generators over any quotient of $A$: the sum $\sum_\nu A\,x^{\nu/p}$ is not direct.
2. **$n\ge2$: the answer depends on $G$, not only on $g$.** For $g=1$, $\bigcup_nI_n=\{\lambda>1-1/q\}$ with $q=p^{\mathrm{ht}\,G}$ (Example 10.4), so already the union depends on the height.
3. **$G=\mu_{p^\infty}$ (proved).** $I_1=0$ and, for $n\ge2$,
$$I_n=x^{c_n}A,\qquad c_n=1-\tfrac1p+\tfrac1{p^n},\qquad \operatorname{gr}_n\cong A/\big(x^{(p-1)/p^n}\big),$$
**free of rank one over $A/(x^{(p-1)/p^n})$ on the generator $x^{1-1/p+1/p^n}$.**
4. **$G=\mu_{p^\infty}^g$, $g\ge2$.** A monomial $x^\lambda$ lies in $I_n$ iff
$$\sum_i\beta(\lfloor p^n\lambda_i\rfloor)\ge p^n\quad\text{and}\quad\sum_i\beta(\lfloor p^{n-1}\lambda_i\rfloor)\ge p^{n-1}-n,\qquad \beta(M)=M+\Big\lfloor\frac{M-1}{p-1}\Big\rfloor\ (M\ge1),\ \beta(0)=0$$
**(proved)**. But $I_n$ is **not a monomial ideal** for $n\ge2$: it contains binomials such as $x^{\mu}\big(x_1^{(p-1)/p^k}-x_2^{(p-1)/p^k}\big)$ whose two monomials are not in $I_n$ (the jump in order is proved; the specific memberships are machine-verified for $p=3$). So $\operatorname{gr}_n$ is not free on monomial generators.

## 1. Frobenius-divisibility orders

Work on a chart $(\Delta,(\xi))$ as in §9.5, with $B=\Delta/p$, $d=\xi\bmod p$ (or on the Breuil–Kisin chart $(\mathfrak S,(E))$, $\mathfrak S=W(k)[[u]]$, $E=u-p$, with $d=u$; see Remark 1.2). For $x\in A$ let $z\in B$ lift its Hodge–Tate image and set
$$\operatorname{ord}_k(x)=\sup\{j\le p^k:\ z^{p^k}\in d^jB\}.$$
Changing $z$ by $dB$ changes $z^{p^k}$ by $d^{p^k}B$, so $\operatorname{ord}_k$ is well defined.

**Lemma 1.1.** For $n\ge1$,
$$I_n=\{x\in A:\ \operatorname{ord}_n(x)\ge p^n\ \text{and}\ \operatorname{ord}_{n-1}(x)\ge p^{n-1}-n\}.$$
Moreover, with $K_{n,1}=\{\operatorname{ord}_n\ge p^n\}$ the $n$-th Frobenius stage of §7.1, one has $I_{n-1}\subset K_{n-1,1}\subset I_n\subset K_{n,1}$.

*Proof.* This is (10) rewritten: $z^{p^n}\in d^{p^n}B$ and $z^{p^{n-1}}\in d^{p^{n-1}-n}B$. For the chain, $z^{p^{n-1}}\in d^{p^{n-1}}B$ implies both conditions for $n$. $\square$

**Remark 1.2 (charts).** The map of prisms $(\mathfrak S,(E))\to(A_{\inf}(\mathcal O_{\mathbf C_p}),(\xi))$, $u\mapsto[p^\flat]$, is $(p,E)$-completely faithfully flat, and base change identifies the relative prismatic cohomologies. Since $k[[u]]\to\mathcal O_{\mathbf C_p^\flat}$, $u\mapsto p^\flat$, is faithfully flat, the conditions $z^{p^k}\in d^jB$ can be tested on either chart.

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
the prismatic envelope of a regular sequence [BS, Prop. 3.13, Ex. 7.9]. Since $\mathfrak S\langle Z^{1/p^\infty}\rangle$ is free over $\mathfrak S[Z]$ on $Z^\rho$, $\rho\in\Lambda$, and envelopes commute with flat base change,
$$B=\Delta/p=\widehat\bigoplus_{\rho\in\Lambda}Z^\rho B_0,\qquad B_0=\mathfrak S[Z]\{(Z-1)/E\}^\wedge/p.$$
In characteristic $p$, $Z^\rho$ and $y_\rho:=(Z^{1/p^N}-1)^{p^N\rho}$ differ by a unipotent triangular change of basis, so also $B=\widehat\bigoplus_\rho y_\rho B_0$.

Put $w_0=(Z-1)/E$, $w_1=\delta(w_0)$ and $x=Z-1$.

**Lemma 3.1.** In $B_0$: $x=uw_0$ and $w_0^p=u(\eta w_0+u^{p-1}w_1)$ with $\eta\equiv-1\pmod u$. Moreover $\bar w_0^{\,j}\neq0$ in $B_0/u$ for $0\le j\le p-1$.

*Proof.* Apply $\delta$ to $Ew_0=x$: $\varphi(E)w_1+\delta(E)w_0^p=\delta(x)$. Modulo $p$, $\varphi(E)\equiv u^p$, $\delta(E)\equiv-1$, and $\delta(x)=((1+x)^p-1-x^p)/p\equiv\sum_{i=1}^{p-1}(-1)^{i-1}x^i/i=x\,\varepsilon(x)$ with $\varepsilon(0)=1$. Hence $w_0^p=u^pw_1-uw_0\varepsilon(uw_0)$. For the last claim, $B_0/u=\Delta_0/(p,E)$ carries the conjugate filtration whose $j$-th graded piece is $\Gamma^j$ of the conormal line spanned by $\bar w_0$ [BS, Prop. 3.13 and §4]. The class of $\bar w_0^{\,j}$ there is $j!\gamma_j(\bar w_0)\ne0$ for $j<p$. $\square$

**Proposition 3.2 (proved).** For $M\ge0$ let $\beta(M)=\max\{j: x^M\in u^jB_0\}$. Then
$$\beta(0)=0,\qquad \beta(M)=M+\Big\lfloor\frac{M-1}{p-1}\Big\rfloor=\Big\lceil\frac{pM}{p-1}\Big\rceil-1\quad(M\ge1),$$
and the leading term is $x^M/u^{\beta(M)}\equiv(-1)^{a}\,\bar w_0^{\,r+1}\pmod u$, where $M-1=(p-1)a+r$, $0\le r\le p-2$.

*Proof.* Let $\mathfrak b=w_0B_0+u^{p-2}w_1B_0$. By Lemma 3.1, $w_0^{p-1}\cdot w_0=w_0^p\in u\mathfrak b$ and $w_0^{p-1}\cdot u^{p-2}w_1=u\cdot u^{p-3}w_0^{p-1}w_1\in u\mathfrak b$ (as $p\ge3$), so $w_0^{p-1}\mathfrak b\subset u\mathfrak b$. We claim that
$$w_0^{1+(p-1)a}\equiv\eta^au^aw_0\pmod{u^{a+1}\mathfrak b}\qquad(a\ge0).$$
The case $a=0$ is trivial. If it holds for $a$, multiply by $w_0^{p-1}$: the error term goes to $u^{a+1}w_0^{p-1}\mathfrak b\subset u^{a+2}\mathfrak b$, and
$$\eta^au^aw_0^p=\eta^{a+1}u^{a+1}w_0+\eta^au^{a+p}w_1,\qquad u^{a+p}w_1=u^{a+2}\cdot u^{p-2}w_1\in u^{a+2}\mathfrak b.$$
Multiplying the claim by $w_0^r$ gives $w_0^{M}=\eta^au^aw_0^{r+1}+u^{a+1}(\cdots)$. Since $\bar\eta=-1$ and $\bar w_0^{\,r+1}\neq0$ in $B_0/u$, the order of $w_0^M$ is exactly $a$, and $x^M=u^Mw_0^M$. $\square$

**Theorem 3.3 (proved).** For $G=\mu_{p^\infty}$: $\operatorname{ord}_k(x^\lambda)=\beta(\lfloor p^k\lambda\rfloor)$, every $I_n$ is a monomial ideal, $I_1=0$, and for $n\ge2$
$$I_n=K_{n,1}=x^{c_n}A,\quad c_n=1-\frac1p+\frac1{p^n};\qquad \operatorname{gr}_n=I_n/I_{n-1}\cong A/\big(x^{(p-1)/p^n}\big)\cdot x^{c_n}.$$
Thus $\operatorname{gr}_n$ is free of rank one over $A/(x^{(p-1)/p^n})$ on $x^{1-1/p+1/p^n}$. Consistently, $\bigcup_nI_n=\{\lambda>1-1/p\}$, which is Example 10.4 with $q=p$.

*Proof.* Write $p^k\lambda=M+r/p^N$. Then $(x^\lambda)^{p^k}=y\,x^M$ with $y$ in the slot $y_{r/p^N}B_0$, and the order of $x^M$ in $B_0$ is $\beta(M)$. For $z=\sum c_\lambda x^\lambda$, the terms of $z^{p^k}=\sum c_\lambda^{p^k}x^{p^k\lambda}$ lie in distinct slots, or in the same slot with distinct $M$ and hence distinct $\beta(M)$ ($\beta$ is strictly increasing). So $\operatorname{ord}_k(z)=\min_\lambda\operatorname{ord}_k(x^\lambda)$, and each $I_n$ is spanned by monomials. Now $\beta(m)\ge p^n$ iff $m\ge p^n-p^{n-1}+1$, so $\operatorname{ord}_n(x^\lambda)\ge p^n$ iff $\lambda\ge c_n$. For $n=1$ this would need $\lambda\ge1$, so $I_1=0$. For $n\ge2$ and $\lambda\ge c_n$ we have $\lfloor p^{n-1}\lambda\rfloor\ge p^{n-1}-p^{n-2}$, hence $\beta(\lfloor p^{n-1}\lambda\rfloor)\ge p^{n-1}-1\ge p^{n-1}-n$. The second condition of Lemma 1.1 is therefore automatic, and $I_n=\{\lambda\ge c_n\}=x^{c_n}A$. Finally $\operatorname{ann}(x^{c_n}\bmod x^{c_{n-1}}A)=(x^{c_{n-1}-c_n})$ with $c_{n-1}-c_n=(p-1)/p^n$; for $n=2$ use $x^{c_1}=x=0$. $\square$

**Machine check.** `scripts/beta.py` computes $w_0,w_1,w_2,w_3$ exactly from the $\delta$-structure, expands $x^M$ in the $k[[u]]$-basis $\prod_j\bar w_j^{e_j}$ ($0\le e_j<p$) of $B_0$, and recovers $\beta$. This agrees with Prop. 3.2 for $p=3$, $M<81$ and for $p=5,7$, $M<p^2$. `scripts/leading_indep.py` confirms that the leading terms span a space of dimension exactly $p-1$, as the formula $(-1)^a\bar w_0^{\,r+1}$ predicts.

## 4. The model $G=\mu_{p^\infty}^g$, $g\ge2$

Here $B=B^{(1)}\widehat\otimes_{k[[u]]}\cdots\widehat\otimes_{k[[u]]}B^{(g)}$ with each factor as in §3. Since $(B^{(1)}\otimes B^{(2)})/u=B^{(1)}/u\otimes_kB^{(2)}/u$, orders add on pure tensors.

**Proposition 4.1 (proved).** $\operatorname{ord}_k(x^\lambda)=\sum_i\beta(\lfloor p^k\lambda_i\rfloor)$. Hence the monomials in $I_n$ are exactly those satisfying the two inequalities in item 4 of the summary.

**Proposition 4.2 (proved: jump; machine-verified: memberships).** Let $M_1,M_2\ge1$ and $s\ge0$. The leading terms of $x_1^{M_1+(p-1)}x_2^{M_2}$ and $x_1^{M_1}x_2^{M_2+(p-1)}$ coincide by Prop. 3.2: both are $-\ell(M_1)\otimes\ell(M_2)$ at the same order $\beta(M_1)+\beta(M_2)+p$. So their difference has strictly larger order. Consequently, for $n\ge2$, $I_n$ contains binomials $x^\mu(x_1^{(p-1)/p^k}-x_2^{(p-1)/p^k})$ neither of whose monomials lies in $I_n$. For $p=3$, `scripts/mu2.py` finds exactly 3 such binomials (all with coefficient $-1$) at denominator $9$ for $n=2$, e.g. $x^{(1,5)/9}-x^{(3,3)/9}\in I_2$. At denominator $27$ it finds 27 for $n=2$ and 39 for $n=3$, and none for $n=1$, in agreement with Prop. 2.1.

Monomial generators found for $p=3$, $g=2$ (exponents in units of $1/27$):
* $I_1$: $(9,18),(18,9)$, i.e. $\mathfrak a^3$;
* $I_2$: $(3j,21-3j)$, $0\le j\le7$, i.e. $\lambda_1+\lambda_2\ge7/9$ on the lattice $\frac19\mathbf Z^2$;
* $I_3$: $(j,19-j)$, $0\le j\le19$, i.e. $\lambda_1+\lambda_2\ge19/27$.

**Consequence.** For $g\ge2$ and $n\ge2$, $\operatorname{gr}_n$ is not spanned by monomials, so it is not free on monomial generators. Its full structure (all non-monomial generators) has not been determined.

## 5. What is not done

* General $G$ (in particular the Lubin–Tate duals of §2): for $n\ge2$ one needs the envelope $\Delta_{R/\mathfrak S}/p$ to second order. With rank-one coordinates $T_i$ and $T_i=pf_i$ one finds $\bar f=-x^{1/q}$ for a one-dimensional Lubin–Tate group with $[p](Y)=pY+Y^q$. However, $\delta(f)$ needs $f\bmod p^2$, and an exact relation in $R$ was only obtained modulo $p^3$ (see the log).
* $H^0(Q_n\otimes^L\mathbf F_p)$ itself, beyond its submodule $\operatorname{gr}_n$.
* Everything above rests on criterion (10) of the paper, which was not re-derived.
