# The reduced diagonal ideals and injectivity of the Katz morphism

The ideals computed in [the graded-pieces note](diagonal-graded-pieces.md) filter the degree-zero derived reduction of the fibre. The Bockstein relates them to the integral kernel and cokernel.

Use the notation of *Functions on Tate modules and their perfectizations*. Let $K/\mathbf Q_p$ be finite unramified, $p$ odd, and $G$ connected, $R$ the ring of the formal Tate module, $A=R/p$, $S=H^0(X^{\mathrm{pfd}},\mathcal O)$, $\rho\colon R\to S$, and
$$\mathcal K=\operatorname{fib}\big(R\to R\Gamma(X^{\mathrm{pfd}},\mathcal O)\big),\qquad J=H^0(\mathcal K)=\ker\rho,\qquad M=H^0(\mathcal K\otimes^{L}\mathbf F_p).$$
By Lemma 1.1 of the paper, $\rho$ followed by $S\hookrightarrow\operatorname{Map}_{\mathrm{cts}}(T,\mathcal O_{\mathbf C_p})$, $T=T_pG(\mathcal O_{\mathbf C_p})$, has the same kernel $J$. We call $R\to\operatorname{Map}_{\mathrm{cts}}(T,\mathcal O_{\mathbf C_p})$ the Katz morphism. The reduced diagonal ideals are $I_n=H^0(D_n\otimes^L\mathbf F_p)\subset A$ (§9.5).

For $\mu_{p^\infty}$, Fresnel–de Mathan's injectivity gives $J=0$. Nonzero $I_n$ in this case detect a failure of $p$-saturation in $S$. For $\mu_{p^\infty}^g$ with $g\ge2$, source Proposition 11.1 gives integral kernel classes in $I_1$. Section 6 identifies which contributions are known in each degree.

## 1. Where the implication fails

**Lemma 1.1.** (i) $\bigcup_nI_n=M$. (ii) There is an exact sequence $0\to J/pJ\to M\xrightarrow{\beta}H^1(\mathcal K)[p]\to0$, with $H^1(\mathcal K)=S/\rho(R)$ and $\beta(\bar f)=[\rho(f)/p]$. (iii) $\beta$ is $A$-linear.

*Proof.* (i) is stated in §9.5 of the paper; it also follows from (10), since (10) gives $K_{n-1,1}\subset I_n\subset K_{n,1}$ (see [`diagonal-graded-pieces.md`](diagonal-graded-pieces.md), Lemma 1.1), and $\bigcup_mK_{m,1}=K_{\infty,1}=H^0(\mathcal K/p)$ by §7.1. (ii) is the long exact sequence of $\mathcal K\xrightarrow{p}\mathcal K\to\mathcal K\otimes^L\mathbf F_p$ together with $H^0(\mathcal K)=J$ and $H^1(\mathcal K)=S/\rho(R)$; see (13). (iii) For $r\in R$, $\rho(rf)/p=\rho(r)\rho(f)/p$, and the target is killed by $p$. $\square$

**Corollary 1.2.** If $J=0$, then $\beta\colon M\to(S/\rho(R))[p]$ is an isomorphism of $A$-modules. In particular, for every $n$, $\beta$ identifies $I_n$ with an $A$-submodule of $(S/\rho(R))[p]$ and $\operatorname{gr}_n=I_n/I_{n-1}$ with $\beta(I_n)/\beta(I_{n-1})$.

The Katz morphism is injective if and only if $J/pJ=0$. Indeed $J=pJ$ implies $J\subseteq\bigcap_m p^mR=0$ by separatedness.

## 2. $\mu_{p^\infty}$ by hand

Let $G=\mu_{p^\infty}$ over $\mathbf Z_p$, $R=\mathbf Z_p\langle Z^{1/p^\infty}\rangle/(Z-1)$, and $x^{1/p^m}=Z^{1/p^m}-1\bmod p$, so that $A=\mathbf F_p[x^{1/p^\infty}]/(x)$ with basis $x^\lambda$, $\lambda\in\Lambda=\mathbf Z[1/p]\cap[0,1)$. A point $t\in T$ is a compatible system $(\varepsilon_m)_{m\ge0}$ of $p^m$-th roots of unity with $\varepsilon_0=1$, and $\rho(Z^{j/p^m})(t)=\varepsilon_m^j$. Recall $v_p(\zeta-1)=1/(p^{m-1}(p-1))$ for $\zeta$ of exact order $p^m\ge p$.

**Proposition 2.1.** $M=\bigoplus_{\lambda>1-1/p}\mathbf F_p\,x^\lambda$.

*Proof.* Fix $N$ and $\bar f=\sum_\lambda c_\lambda x^\lambda$ with $\lambda\in p^{-N}\mathbf Z\cap[0,1)$, $c_\lambda\in\mathbf F_p$. Lift it to $f=\sum_\lambda[c_\lambda]f_\lambda$ with $f_\lambda=(Z^{1/p^N}-1)^{p^N\lambda}$. By Prop. 10.1, $\bar f\in M$ iff $f(0)\in p\mathbf Z_p$ and $v_p(f(t)-f(0))>1$ for every point $t$ of $\mu_{p^N}$. Now $f(0)=[c_0]$. At a point where $Z^{1/p^N}\mapsto\zeta$ has exact order $p^m$, $1\le m\le N$,
$$v_p\big(f_\lambda(\zeta)\big)=\frac{p^{N-m+1}\lambda}{p-1}.$$
For fixed $m$ these numbers are pairwise distinct as $\lambda$ varies, so $v_p(f(\zeta))=\min_{c_\lambda\ne0,\ \lambda>0}p^{N-m+1}\lambda/(p-1)$ when $c_0=0$. The minimum over $m$ is attained at $m=N$. Hence $\bar f\in M$ iff $c_0=0$ and $p\lambda/(p-1)>1$ for every $\lambda$ with $c_\lambda\ne0$, i.e. iff $\bar f$ is supported on $\{\lambda>1-1/p\}$. $\square$

**Corollary 2.2.** For $n\ge2$ put $c_n=1-\frac1p+\frac1{p^n}$ and $f_n=(Z^{1/p^n}-1)^{p^nc_n}\in R$. Then $f_n\notin pR$, but $\rho(f_n)\in pS$. Hence $\beta(x^{c_n})=[\rho(f_n)/p]$ is a nonzero element of $(S/\rho(R))[p]$.

*Proof.* $f_n\bmod p=x^{c_n}\neq0$, and $x^{c_n}\in M=\ker(A\to S/p)$ by Proposition 2.1 (or by the proof of Prop. 10.1, which identifies $M$ with $\ker(A\to S/p)$). So $\rho(f_n)=ps$ with $s\in S$. If $s=\rho(r)$, then $f_n-pr\in J=0$, contradicting $f_n\notin pR$. $\square$

**Corollary 2.3 (the norm elements).** Let $\nu_N=\sum_{j=0}^{p^N-1}Z^{j/p^N}\in R$, $N\ge1$. Then
$$\nu_N\equiv x^{1-1/p^N}\pmod p,\qquad \rho(\nu_N)=p^N\cdot\mathbf 1_{p^NT}.$$
In particular $\nu_N\notin pR$ while $\rho(\nu_N)\in p^{N-1}S$. So the Katz morphism of $\mu_{p^\infty}$, although injective, is not bounded below: $\rho(R)[1/p]$ is not closed in $\operatorname{Map}_{\mathrm{cts}}(T,\mathbf C_p)$, and $S/\rho(R)$ has elements of every order $p^{N-1}$.

*Proof.* With $y=Z^{1/p^N}$, $\nu_N=(y^{p^N}-1)/(y-1)\equiv(y-1)^{p^N-1}\pmod p$, which is $x^{1-1/p^N}$. At $t\in T$, $\rho(\nu_N)(t)=\sum_j\varepsilon_N^{\,j}$, which is $p^N$ if $\varepsilon_N=1$ (i.e. $t\in p^NT$) and $0$ otherwise. The function $p\cdot\mathbf 1_{p^NT}$ has values in $p\mathcal O_{\mathbf C_p}$, so it has the common residue $0$ and lies in $S$ (Prop. 10.1 and its proof). Nonclosedness of the rational image follows from the open mapping theorem, since $\|\rho(\nu_N)\|_{\sup}=|p|^N$ while $\nu_N$ has a unit coefficient; and the class of $p\cdot\mathbf 1_{p^NT}=\rho(\nu_N)/p^{N-1}$ has order $p^{N-1}$ in $S/\rho(R)$ by the argument of Corollary 2.2. The integral image is also nonclosed in the function space. If $\rho(R)$ were closed, then $p\rho(R)$ would be a closed subgroup of countable index and hence open by Baire. But $\rho(\nu_N)$ converges to zero outside $p\rho(R)$. $\square$

For $N\ge2$, $1-1/p^N\ge c_2$, so $x^{1-1/p^N}\in I_2$: the first nonzero reduced diagonal ideal already contains the reductions of all the norm elements.

**Remark 2.4.** The kernel of the reduction $A\to\operatorname{Map}_{\mathrm{cts}}(T,\mathcal O_{\mathbf C_p}/p)$ of the Katz morphism is larger than $M$: it contains $x^{1-1/p}=(Z^{1/p}-1)^{p-1}\bmod p$, whose values are $(\zeta_p-1)^{p-1}\in p\,\mathcal O_{\mathbf C_p}$ at generators of $T$ and $0$ elsewhere. This element is not in $M$, because $\rho(f)/p$ has residue $-1$ at generators and $0$ at the other points, so it does not have a common residue.

## 3. Criterion (10) re-derived

Work on the geometric chart $(A_{\inf}(\mathcal O_{\mathbf C_p}),(\xi))$, $\xi=[p^\flat]-p$, with $\Delta$ the relative prismatic cohomology, $t_j=\varphi^j(\xi)$, $s=\varphi^{-1}(\xi)$, $N_i=\{z\in\Delta:\varphi(z)\in\xi^i\Delta\}$, $B=\Delta/p$, $d=\xi\bmod p$. The following two facts are the chart description of §9.3.

* **(C1)** The chart value of $C_n=R\Gamma(V_n,P_{pn})$ is the discrete, $p$-torsion-free module $N_{pn}/t_{n-1}N_{pn}$ (untwisted coordinates).
* **(C2)** The scalar map $R\to C_n$ is the composite $R\to E_{n-1}\to C_n$. On the chart it is $x\mapsto s^{pn}\varphi^{n-1}(z)$, where $z\in\Delta$ lifts the Hodge–Tate image of $x$: the first map is $x\mapsto\varphi^{n-1}(z)\bmod t_{n-1}$, and $P_0\to P_{pn}$ is multiplication by $s^{pn}$.

**Lemma 3.1.** $\Delta/N_i$ is $p$-torsion-free, and $N_i/p\subset B$ equals $\{y\in B:y^p\in d^iB\}$.

*Proof.* $\varphi$ induces an injection $\Delta/N_i\hookrightarrow\Delta/\xi^i$, and $\Delta/\xi^i$ is $p$-torsion-free, so $\Delta/N_i$ is $p$-torsion-free and $N_i/p\hookrightarrow B$. If $z\in N_i$ then $\bar z^p\in d^iB$. Conversely let $y^p\in d^iB$ and lift $y$ to $z$. Then $\varphi(z)\equiv pw\pmod{\xi^i}$ for some $w\in\Delta/\xi^i$. The cokernel of $\varphi\colon\Delta/N_i\to\Delta/\xi^i$ has a finite filtration with graded pieces $\xi^j(\Delta/\xi)/\operatorname{Fil}^{\mathrm{conj}}_j$, $j<i$ [BS, Thm. 12.2]. Each has an exhaustive filtration by divided powers of the free conormal module over the $p$-torsion-free base-changed Tate ring. Hence the cokernel is $p$-torsion-free, so $w=\varphi(v)\bmod\xi^i$ for some $v\in\Delta$. Then $\varphi(z-pv)\in\xi^i\Delta$, i.e. $z-pv\in N_i$, and $y$ is the reduction of $z-pv$. $\square$

**Proposition 3.2 (criterion (10)).** Assume (C1) and (C2). For $x\in A$ with lift $z\in B$ of its Hodge–Tate image,
$$x\in I_n\iff z^{p^n}\in d^{p^n}B\ \text{ and }\ z^{p^{n-1}}\in d^{p^{n-1}-n}B.$$

*Proof.* By (C1), $H^0(C_n\otimes^L\mathbf F_p)$ on the chart is $(N_{pn}/p)/d^{p^{n-1}}(N_{pn}/p)$, since $t_{n-1}\equiv d^{p^{n-1}}$. As $H^0(C_n)$ is $p$-torsion-free on the chart, $I_n=\ker\big(A\to H^0(C_n\otimes^L\mathbf F_p)\big)$, and by descent the global $H^0$ injects into the chart value. Modulo $p$, $s^p\equiv\xi$, so $s^{pn}\equiv d^n$, and $\varphi^{n-1}(z)\equiv z^{p^{n-1}}$. By (C2), $x\in I_n$ iff $d^nz^{p^{n-1}}=d^{p^{n-1}}y$ for some $y\in N_{pn}/p$. Since $p^{n-1}\ge n$ and $d$ is regular on $B$, this says $z^{p^{n-1}}=d^{p^{n-1}-n}y$. By Lemma 3.1 the remaining condition $y^p\in d^{pn}B$ is equivalent, after multiplying by the regular element $d^{p^n-pn}$, to $z^{p^n}\in d^{p^n}B$. $\square$

**Consistency checks.** (a) $K_{n-1,1}\subset I_n\subset K_{n,1}$, so the $I_n$ are nested and $\bigcup_nI_n=K_{\infty,1}=M$, matching §7.1 and Prop. 10.1. (b) For $n=1$ the second condition is empty, and Prop. 9.4 ($I_1=\mathfrak a^p$) is recovered for $\mu_{p^\infty}^g$ from $\beta(m)=m$ for $m<p$ (§4).

**Derivation of (C1)–(C2) from §9.1–9.3 (untwisting).** Since $\varphi$ is bijective on $A_{\inf}$, $z\mapsto z\otimes1$ identifies $\Delta$ with $\varphi^*\Delta$. Under this identification the linearised Frobenius becomes $\varphi$, and $a\in A_{\inf}$ acts on $\varphi^*\Delta$ through $\varphi^{-1}(a)$. Hence $\operatorname{Fil}^i_N\varphi^*\Delta$ corresponds to $N_i$, and the transition $P_{i-1}\to P_i$ (multiplication by $\xi$ on the twisted side) becomes multiplication by $s$; so $P_0\to P_b$ is multiplication by $s^b$. Restriction to $V_m=\{t_m=0\}$ gives $N_i/t_{m-1}N_i$, because $t_m$ acts as $t_{m-1}$. On the other side, $E_m$ corresponds to $\Delta/t_m$, with $E_{m-1}\to E_m$ given by $\varphi$ and $C_m\to E_m$ by $\varphi(-)/\xi^{pm}$. As a check, the composite $E_{m-1}\to C_m\to E_m$ is $z\mapsto\varphi(s^{pm}z)/\xi^{pm}=\varphi(z)$, as it must be, and the description recovers (9). This gives (C1) and (C2). Discreteness and $p$-torsion-freeness of $N_b/t_{m-1}N_b$ follow because $t_{m-1}$ is regular on $N_b$ and $d$ is regular on $N_b/p\subset B$. The argument uses the pullbacks of $P_i$ and $V_m$ to the atlas and the descent statements of the source paper, including discreteness on the higher Čech levels (Lemma 9.3).

## 4. The order function on the Breuil–Kisin chart

Use $x=Z-1$ and the auxiliary envelope $B_0$ of §3 in [the graded-pieces note](diagonal-graded-pieces.md). For $m\ge1$, Proposition 3.2 there gives the raw order
$$\beta(m)=m+\left\lfloor\frac{m-1}{p-1}\right\rfloor$$
and the leading coefficient $\ell(m)=(-1)^a\bar w_0^{r+1}$, where $m-1=(p-1)a+r$, $0\le r\le p-2$. Set $\beta(0)=0$. This leading coefficient formula uses $p\ge3$.

If $p^k\lambda=m+\rho$ with $0\le\rho<1$, the $p^k$-th power of the chosen lift of $x^\lambda$ is $x^m y_\rho$ in the slot indexed by $\rho$. The intrinsic order is $\min(p^k,\beta(m))$. Together with Proposition 3.2 above this gives $I_1=0$ and $I_n=x^{c_n}A$ for $n\ge2$, where $c_n=1-1/p+p^{-n}$. The union gives the strict cutoff of Proposition 2.1.

## 5. Numerical cross-check against Prop. 10.1

For $\mu_{p^\infty}$ the cross-check is Proposition 2.1, which is a proof. The informative case is $G=\mu_{p^\infty}^2$, where neither $M$ nor $I_n$ ($n\ge2$) is spanned by monomials. Let $V_N=\operatorname{span}\{x^{l/p^N}\}\subset A$ ($l\in\{0,\dots,p^N-1\}^2$). Two subspaces were computed independently:

* $I_n\cap V_N$, from (10) and the expansions in the mod-$p$ Breuil–Kisin envelope (the conditions $\operatorname{ord}_k\ge j$ are $\mathbf F_p$-linear, since Frobenius is additive);
* $M\cap V_N$, from Prop. 10.1, with exact valuations at all points of $\mu_{p^N}^2$ computed in $\mathbf Z_p[\zeta_{p^N}]$.

| $p$ | $N$ | $\dim V_N$ | $\dim M\cap V_N$ | $\dim I_n\cap V_N$ |
|---|---|---|---|---|
| 3 | 2 | 81 | 58 | $I_1$: 27, $I_2$: 56, $I_3$: 58 |
| 3 | 3 | 729 | 591 | $I_3$: 579, $I_4$: 591 |
| 5 | 2 | 625 | 462 | $I_2$: 435, $I_3$: 462 |

In the three cases $I_{N+1}\cap V_N=M\cap V_N$. The [verification script](../scripts/verify_diagonal_tables.py) checks this by stacking the two matrices and computing the dimension of their common kernel. For the geometric matrix it evaluates at Galois-orbit representatives using $\zeta_{p^N}-1$ as uniformizer and retaining terms through degree $p^N-p^{N-1}$. On the prismatic side it solves in the digit basis with absolute precision sufficient for each threshold in (10).

For $p=3$, $N=2$, the monomials in $M\cap V_N$ are the $53$ with $\lambda_1+\lambda_2>2/3$. A basis modulo their span is given by the following classes, with exponents in units of $1/9$:
$$x^{(1,5)}-x^{(5,1)},\quad x^{(3,3)}-x^{(5,1)},\quad x^{(2,4)}-x^{(4,2)},\quad x^{(1,4)}-x^{(3,2)}+x^{(4,2)}-x^{(5,1)},\quad x^{(2,3)}-x^{(4,1)}-x^{(4,2)}+x^{(5,1)}.$$
The first three lie in $I_2$. The last two first occur in $I_3$. The script checks the five memberships and independence modulo monomials. The geometric monomial counts for $(p,N)=(3,3),(5,2)$ are $539$ and $394$.

At a primitive Tate vector the map $\Delta\to A_{\inf}$ sends $u$ modulo $p$ to $p^\flat$ and $x$ to $\varepsilon^\flat-1$, of valuation $p/(p-1)$ with $v(p^\flat)=1$. This gives $\beta(m)\le\lfloor pm/(p-1)\rfloor$, an equality when $(p-1)\nmid m$. At a nonzero vector divisible by $p^a$ but not $p^{a+1}$ the valuation is $p^a p/(p-1)$.

## 6. Corrected description of the graded pieces

### 6.1 Integral, degree 0

For every $G$ and every $n$, $H^0(D_n)=0$ by source Lemma 9.3. For $n\ge2$ its chart complex (9) is concentrated in degree one and gives $H^0(Q_n)=0$ by descent. At $n=1$ the triangle $R[-2]=D_0\to D_1\to Q_1$ gives the same vanishing. No finite stage sees $J$ in degree $0$; $J$ only appears in the limit, as $J\simeq T_p\operatorname{colim}_mH^1(F_m)$ (§9.4). For $\mu_{p^\infty}$ this is consistent with $J=0$.

### 6.2 Reduced pieces: the kernel part and the cokernel part

Put $\bar J=J/pJ\subset M$ and $\operatorname{Fil}_n\bar J=\bar J\cap I_n=\ker(\beta|_{I_n})$. Since $\beta(I_{n-1})\to\beta(I_n)$ is injective, the snake lemma gives an exact sequence of $A$-modules
$$0\to\operatorname{gr}_n^{J}\to\operatorname{gr}_n\to\operatorname{gr}_n^{\beta}\to0,\qquad \operatorname{gr}_n^{J}=\operatorname{Fil}_n\bar J/\operatorname{Fil}_{n-1}\bar J,\quad \operatorname{gr}_n^{\beta}=\beta(I_n)/\beta(I_{n-1}).$$
The first term is the part of the $n$-th graded piece that comes from the kernel of the Katz morphism. The last term lies in the $p$-torsion of the cokernel $S/\rho(R)$, modulo the previous stage. The earlier notes computed the middle term $\operatorname{gr}_n$ and did not separate the two.

### 6.3 The case $G=\mu_{p^\infty}$

**Theorem 6.1.** Let $p$ be odd, $G=\mu_{p^\infty}$ over $\mathbf Z_p$, and $c_n=1-1/p+1/p^n$. Then:

1. $\operatorname{gr}_n^{J}=0$ for all $n$.
2. $I_1=0$ and, for $n\ge2$, $I_n=x^{c_n}A$. The Bockstein restricts to an isomorphism of $A$-modules $I_n\xrightarrow{\sim}A\sigma_n\subset(S/\rho(R))[p]$, where $\sigma_n$ is the class of the function
$$t\longmapsto\frac{(\varepsilon_n(t)-1)^{\,p^n-p^{n-1}+1}}{p}$$
on $T=T_p\mu_{p^\infty}(\mathcal O_{\mathbf C_p})$. One has $\operatorname{ann}_A(\sigma_n)=(x^{1/p-1/p^n})$ and $x^{(p-1)/p^n}\sigma_n=\sigma_{n-1}$, with $\sigma_1=0$.
3. The first piece $\operatorname{gr}_1$ is zero. For $n\ge2$, $\operatorname{gr}_n=\operatorname{gr}_n^{\beta}=A\sigma_n/A\sigma_{n-1}$ is free of rank one over $A/(x^{(p-1)/p^n})$ on the class of $\sigma_n$.

*Proof.* (1) holds because $J=0$ by injectivity of the Katz morphism. (2) The description of $I_n$ is Theorem 3.3 of the earlier notes, re-checked in §§3–4 (it assumes (C1)–(C2)). By Corollary 1.2, $\beta$ is injective on $M$. Corollary 2.2 identifies $\beta(x^{c_n})$ with $\sigma_n$. The annihilator of $x^{c_n}$ in $A$ is $(x^{1-c_n})$, and $x^{(p-1)/p^n}x^{c_n}=x^{c_{n-1}}$, with $x^{c_1}=x=0$. (3) follows from (1), (2) and §6.2. $\square$

### 6.4 The product $\mu_{p^\infty}^g$

For $g\ge2$ over $\mathbf Z_p$, the paper gives $J\ne0$ (Example 5.3 and Corollary 8.2). By Proposition 11.1 the socle classes $s_r=\prod_i x_i^{1-p^{-r}}$ lie in $\bar J\cap I_1$ for $r\gg0$. Thus $\operatorname{gr}_1^J\ne0$. Projection onto the first coordinate and its section through the identities of the remaining factors give maps of the diagonal filtrations and commute with the Bockstein. Consequently $\operatorname{gr}_n^\beta(\mu_{p^\infty})$ splits off $\operatorname{gr}_n^\beta(\mu_{p^\infty}^g)$ for every $n$, so $\operatorname{gr}_n^\beta(\mu_{p^\infty}^g)\ne0$ for $n\ge2$. The higher $\operatorname{gr}_n^J$ and $\operatorname{gr}_1^\beta$ remain to be computed.

For all $n$, the exact sequence of §9.5 identifies the cokernel of
$$\operatorname{gr}_n\hookrightarrow H^0(Q_n\otimes^L\mathbf F_p)\simeq H^1(Q_n)[p]$$
with $\ker(H^1(D_{n-1}\otimes^L\mathbf F_p)\to H^1(D_n\otimes^L\mathbf F_p))$. This vanishes for $n=1$, since $D_0=R[-2]$. It remains to compute that kernel for $n\ge2$.

## 7. Literature on the injectivity statement

*Sources were read through OCR summaries of the Numdam scans. Theorem and page numbers should be checked against the scans before citing.*

* **Injectivity with $\mathbf Q_p$-coefficients.** J. Fresnel, B. de Mathan, *Algèbres $L^1$ $p$-adiques*, Bull. SMF 106 (1978), 225–260, Théorème 6 (p. 241). The Fourier transform on $L^1(\Gamma,L)$, $\Gamma=\mu_{p^\infty}$, is injective iff $L$ does not have zero different over $\mathbf Q_p$; in particular for $L$ finite over $\mathbf Q_p$. See also the Corollary to Théorème 3 in *Transformation de Fourier $p$-adique*, Astérisque 24–25 (1975), 139–155. This is the injectivity of $R\to\operatorname{Map}_{\mathrm{cts}}(T,\mathcal O_{\mathbf C_p})$ for $\mu_{p^\infty}$, i.e. $J=0$.
* **Over $\mathbf C_p$ the transform is not injective** (1975 paper, Théorème 1 and Proposition 1, credited also to Amice–Escassut). It is surjective and an isometry modulo its kernel (Théorème 2).
* **The image is not closed.** 1978 paper, Proposition 7 (pp. 250–251): for coefficients of nonzero different, the image is dense in the closed subalgebra of Galois-equivariant functions but different from it. The transform is "injective et continue mais non bicontinue". This is the analytic form of Corollary 2.3 above, and the reason the reduced ideals $I_n$, which live in $(S/\rho(R))[p]$, are nonzero.
* **Terminology.** In Ardakov–Berger (arXiv:2301.13650, Def. 3.3.4) and Berger (*Galois measures and the Katz map*, arXiv:2504.20558, Def. 2.2, Thm. B), the Katz map is $\hat U(G)\to C^0_{\mathrm{Gal}}(T_pH,\mathcal O_{\mathbf C_p})$ for a formal group $G$ with Cartier dual $H$. Berger proves injectivity in height two over unramified $K$. For $L=\mathbf Q_{p^2}$ and $\pi=p$, Ardakov–Berger, Theorem 1.7.4, proves that the rational map has dense proper image in the Galois-equivariant function space. The saturation statements here concern the integral image in $S$. [Ardakov–Berger](https://arxiv.org/abs/2301.13650), [Berger](https://arxiv.org/abs/2504.20558).
* **Cokernel with respect to all continuous functions.** $\ker\big(A\to\operatorname{Map}_{\mathrm{cts}}(T,\mathcal O_{\mathbf C_p}/p)\big)=x^{1-1/p}A$, which strictly contains $M=\bigoplus_{\lambda>1-1/p}\mathbf F_px^\lambda$. The difference is the common-residue condition defining $S$ (Remark 2.4). No reference computing either cokernel was found.

## 8. Non-monomial classes in the product

**Proposition 8.1.** Let $G=\mu_{p^\infty}^g$, $g\ge2$, $n\ge2$, and write $P=p^n$, $H=P/p$, $b=H-H/p-1$, and $m=pb$. Then
$$h=x_1^{1/P}x_2^{(m+p-1)/P}-x_1^{p/P}x_2^{m/P}\in I_n.$$
Neither monomial belongs to $I_n$. The class of $h$ in $I_n/I_{n-1}$ lies outside the $A$-span of the classes of monomials in $I_n$.

*Proof.* Take $g=2$. At stage $n$ both monomials have fractional slot zero. Their integer exponents are $(1,m+p-1)$ and $(p,m)$, and both have raw order $P-1$, since $\beta(m)=P-p-2$ and $\beta(m+p-1)=\beta(m)+p$. The leading coefficients are both $-\ell(1)\otimes\ell(m)$, where $\ell$ is as in §4. Hence their difference has order at least $P$. At stage $n-1$ their exponent pairs are $(1/p,b+(p-1)/p)$ and $(1,b)$. The orders are $\beta(b)=H-2$ and $1+\beta(b)=H-1$, both at least $H-n$. This proves membership and shows why each monomial fails on its own.

For the quotient, let $f=\sum c_\lambda x^\lambda\in I_{n-1}$ and take the $H$-th power of its canonical lift, which belongs to $u^HB$. Project to the fractional slot $(1/p,(p-1)/p)$ and augment its first auxiliary envelope by $Z_1\mapsto1$, $w_{1,j}\mapsto0$. This gives an element of $u^HB_0$. With $X_2=Z_2-1$ it is
$$\sum_{j\ge0} c_{(1/P,\,(j+(p-1)/p)/H)}^H\,X_2^j.$$
All terms in the slot with positive first integer exponent vanish under augmentation. Since the orders $\beta(j)$ strictly increase, every displayed coefficient with $\beta(j)<H$ vanishes. At $j=b$, this shows that the coefficient of the first monomial of $h$ vanishes on all of $I_{n-1}$.

That coefficient also vanishes on the $A$-span of monomials in $I_n$. Multiplying a monomial of $I_n$ by another monomial gives a monomial of $I_n$ or zero, and the first monomial of $h$ is outside $I_n$. The coefficient takes value $1$ on $h$, so its class lies outside the span. For $g>2$, setting the remaining coordinates to zero gives the same obstruction. $\square$

**A second cancellation at $p=3$.** In a single factor write $X=uw$ and $w=w_0$. Then $w^3=-uw-u^2w^2+u^3w_1\in uB_0$, so $w^4+uw^2\in u^3B_0$ and $X^4+u^3X^2\in u^7B_0$. Hence
$$X_1^2X_2^4-X_1^4X_2^2
  =X_1^2(X_2^4+u^3X_2^2)-(X_1^4+u^3X_1^2)X_2^2\in u^9B.$$
The two terms have order $7$ individually at stage two and order $1$ at stage one. Thus $x^{(2,4)/9}-x^{(4,2)/9}$ belongs to $I_2$.
