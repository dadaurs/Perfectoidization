# The reduced diagonal ideals and injectivity of the Katz morphism

*Status: working document (review of [`diagonal-graded-pieces.md`](diagonal-graded-pieces.md)). Prompted by the objection that for $G=\mu_{p^\infty}$ the Katz morphism is injective (Fresnel–de Mathan), which seems to contradict $I_n\neq0$. The log is in [`diagonal-filtration-log.md`](diagonal-filtration-log.md).*

Notation as in the paper. $K/\mathbf Q_p$ unramified, $G$ connected, $R$ the ring of the formal Tate module, $A=R/p$, $S=H^0(X^{\mathrm{pfd}},\mathcal O)$, $\rho\colon R\to S$, and
$$\mathcal K=\operatorname{fib}\big(R\to R\Gamma(X^{\mathrm{pfd}},\mathcal O)\big),\qquad J=H^0(\mathcal K)=\ker\rho,\qquad M=H^0(\mathcal K\otimes^{L}\mathbf F_p).$$
By Lemma 1.1, $\rho$ followed by $S\hookrightarrow\operatorname{Map}_{\mathrm{cts}}(T,\mathcal O_{\mathbf C_p})$, $T=T_pG(\mathcal O_{\mathbf C_p})$, has the same kernel $J$. We call $R\to\operatorname{Map}_{\mathrm{cts}}(T,\mathcal O_{\mathbf C_p})$ the Katz morphism. The reduced diagonal ideals are $I_n=H^0(D_n\otimes^L\mathbf F_p)\subset A$ (§9.5).

## 0. Verdict

1. **The step that fails is the implication "Katz injective $\Rightarrow I_n=0$".** Injectivity of the Katz morphism says $J=0$. The ideals $I_n$ are not subgroups of $J/pJ$: they exhaust $M$, and
$$0\to J/pJ\to M\xrightarrow{\ \beta\ }H^1(\mathcal K)[p]\to0,\qquad H^1(\mathcal K)=S/\rho(R)$$
(paper, (13)). For $\mu_{p^\infty}$ one has $J=0$, so $\beta$ embeds $M$, and every $I_n$, into the $p$-torsion of the cokernel of $\rho$. Nonzero $I_n$ is therefore not a kernel element. It says that $\rho(R)$ is not $p$-saturated in $S$.
2. **For $\mu_{p^\infty}$ the nonvanishing of $M$ is elementary** (Proposition 2.1, which uses only Prop. 10.1 of the paper and valuations of roots of unity). For instance $f=(Z^{1/p^2}-1)^{p^2-p+1}$ is not in $pR$, yet every value of $\rho(f)$ has valuation $>1$; so $\rho(R)$ is not $p$-saturated in $S$. The norm elements $\nu_N=\sum_{j<p^N}Z^{j/p^N}$ satisfy $\nu_N\equiv x^{1-1/p^N}\not\equiv0$ and $\rho(\nu_N)=p^N\mathbf 1_{p^NT}$, so the Katz morphism is injective but not bounded below, and its image is not closed (Corollary 2.3). This is Fresnel–de Mathan's "injective mais non bicontinue" (§7).
3. **Audit of the earlier computation.** Criterion (10) is re-derived in §3 from the definitions in §9.1–9.3 of the paper. The order function $\beta$ of the earlier notes is re-proved in §4. In §5, $\bigcup_nI_n$ is checked against the geometric criterion (Prop. 10.1) for $\mu_{p^\infty}^2$, which is the case where nothing is monomial. No error was found in the ideals $I_n$ stated for $\mu_{p^\infty}$. Smaller errors and overstatements found in the earlier notes, none of which affects $\mu_{p^\infty}$, are listed in §8.
4. **What has to be corrected is the interpretation of the result**, not the ideals themselves. §6 gives the corrected description: the integral graded pieces in degree $0$, the reduced graded pieces with their Bockstein classes, and the induced filtration on $J/pJ$, which is zero for $\mu_{p^\infty}$, as injectivity requires. For $\mu_{p^\infty}^g$, $g\ge2$, the paper asserts $J\neq0$ (Example 5.3, Cor. 8.2). There the kernel part is nonzero already for $n=1$ (§6.4).

## 1. Where the implication fails

**Lemma 1.1.** (i) $\bigcup_nI_n=M$. (ii) There is an exact sequence $0\to J/pJ\to M\xrightarrow{\beta}H^1(\mathcal K)[p]\to0$, with $H^1(\mathcal K)=S/\rho(R)$ and $\beta(\bar f)=[\rho(f)/p]$. (iii) $\beta$ is $A$-linear.

*Proof.* (i) is stated in §9.5 of the paper; it also follows from (10), since (10) gives $K_{n-1,1}\subset I_n\subset K_{n,1}$ (see [`diagonal-graded-pieces.md`](diagonal-graded-pieces.md), Lemma 1.1), and $\bigcup_mK_{m,1}=K_{\infty,1}=H^0(\mathcal K/p)$ by §7.1. (ii) is the long exact sequence of $\mathcal K\xrightarrow{p}\mathcal K\to\mathcal K\otimes^L\mathbf F_p$ together with $H^0(\mathcal K)=J$ and $H^1(\mathcal K)=S/\rho(R)$; see (13). (iii) For $r\in R$, $\rho(rf)/p=\rho(r)\rho(f)/p$, and the target is killed by $p$. $\square$

**Corollary 1.2.** If $J=0$, then $\beta\colon M\to(S/\rho(R))[p]$ is an isomorphism of $A$-modules. In particular, for every $n$, $\beta$ identifies $I_n$ with an $A$-submodule of $(S/\rho(R))[p]$ and $\operatorname{gr}_n=I_n/I_{n-1}$ with $\beta(I_n)/\beta(I_{n-1})$.

So the injectivity of the Katz morphism is equivalent to $J/pJ=0$, i.e. to $M\cap\ker\beta=0$. It says nothing against $M\neq0$.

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

*Proof.* With $y=Z^{1/p^N}$, $\nu_N=(y^{p^N}-1)/(y-1)\equiv(y-1)^{p^N-1}\pmod p$, which is $x^{1-1/p^N}$. At $t\in T$, $\rho(\nu_N)(t)=\sum_j\varepsilon_N^{\,j}$, which is $p^N$ if $\varepsilon_N=1$ (i.e. $t\in p^NT$) and $0$ otherwise. The function $p\cdot\mathbf 1_{p^NT}$ has values in $p\mathcal O_{\mathbf C_p}$, so it has the common residue $0$ and lies in $S$ (Prop. 10.1 and its proof). The last sentence follows from the open mapping theorem, since $\|\rho(\nu_N)\|_{\sup}=|p|^N$ while $\nu_N$ has a unit coefficient; and the class of $p\cdot\mathbf 1_{p^NT}=\rho(\nu_N)/p^{N-1}$ has order $p^{N-1}$ in $S/\rho(R)$ by the argument of Corollary 2.2. $\square$

For $N\ge2$, $1-1/p^N\ge c_2$, so $x^{1-1/p^N}\in I_2$: the first nonzero reduced diagonal ideal already contains the reductions of all the norm elements.

**Remark 2.3.** The kernel of the reduction $A\to\operatorname{Map}_{\mathrm{cts}}(T,\mathcal O_{\mathbf C_p}/p)$ of the Katz morphism is larger than $M$: it contains $x^{1-1/p}=(Z^{1/p}-1)^{p-1}\bmod p$, whose values are $(\zeta_p-1)^{p-1}\in p\,\mathcal O_{\mathbf C_p}$ at generators of $T$ and $0$ elsewhere. This element is not in $M$, because $\rho(f)/p$ has residue $-1$ at generators and $0$ at the other points, so it does not have a common residue.

## 3. Criterion (10) re-derived

Work on the geometric chart $(A_{\inf}(\mathcal O_{\mathbf C_p}),(\xi))$, $\xi=[p^\flat]-p$, with $\Delta$ the relative prismatic cohomology, $t_j=\varphi^j(\xi)$, $s=\varphi^{-1}(\xi)$, $N_i=\{z\in\Delta:\varphi(z)\in\xi^i\Delta\}$, $B=\Delta/p$, $d=\xi\bmod p$. The following two facts are the chart description of §9.3.

* **(C1)** The chart value of $C_n=R\Gamma(V_n,P_{pn})$ is the discrete, $p$-torsion-free module $N_{pn}/t_{n-1}N_{pn}$ (untwisted coordinates).
* **(C2)** The scalar map $R\to C_n$ is the composite $R\to E_{n-1}\to C_n$. On the chart it is $x\mapsto s^{pn}\varphi^{n-1}(z)$, where $z\in\Delta$ lifts the Hodge–Tate image of $x$: the first map is $x\mapsto\varphi^{n-1}(z)\bmod t_{n-1}$, and $P_0\to P_{pn}$ is multiplication by $s^{pn}$.

**Lemma 3.1.** $\Delta/N_i$ is $p$-torsion-free, and $N_i/p\subset B$ equals $\{y\in B:y^p\in d^iB\}$.

*Proof.* $\varphi$ induces an injection $\Delta/N_i\hookrightarrow\Delta/\xi^i$, and $\Delta/\xi^i$ is $p$-torsion-free, so $\Delta/N_i$ is $p$-torsion-free and $N_i/p\hookrightarrow B$. If $z\in N_i$ then $\bar z^p\in d^iB$. Conversely let $y^p\in d^iB$ and lift $y$ to $z$. Then $\varphi(z)\equiv pw\pmod{\xi^i}$ for some $w\in\Delta/\xi^i$. The cokernel of $\varphi\colon\Delta/N_i\to\Delta/\xi^i$ has a finite filtration with graded pieces $\xi^j(\Delta/\xi)/\operatorname{Fil}^{\mathrm{conj}}_j$, $j<i$ [BS, Thm. 12.2]. These are successive extensions of conjugate graded pieces, which are divided powers of the (free) conormal module over the $p$-torsion-free Hodge–Tate ring. Hence the cokernel is $p$-torsion-free, so $w=\varphi(v)\bmod\xi^i$ for some $v\in\Delta$. Then $\varphi(z-pv)\in\xi^i\Delta$, i.e. $z-pv\in N_i$, and $y$ is the reduction of $z-pv$. $\square$

**Proposition 3.2 (criterion (10)).** Assume (C1) and (C2). For $x\in A$ with lift $z\in B$ of its Hodge–Tate image,
$$x\in I_n\iff z^{p^n}\in d^{p^n}B\ \text{ and }\ z^{p^{n-1}}\in d^{p^{n-1}-n}B.$$

*Proof.* By (C1), $H^0(C_n\otimes^L\mathbf F_p)$ on the chart is $(N_{pn}/p)/d^{p^{n-1}}(N_{pn}/p)$, since $t_{n-1}\equiv d^{p^{n-1}}$. As $H^0(C_n)$ is $p$-torsion-free on the chart, $I_n=\ker\big(A\to H^0(C_n\otimes^L\mathbf F_p)\big)$, and by descent the global $H^0$ injects into the chart value. Modulo $p$, $s^p\equiv\xi$, so $s^{pn}\equiv d^n$, and $\varphi^{n-1}(z)\equiv z^{p^{n-1}}$. By (C2), $x\in I_n$ iff $d^nz^{p^{n-1}}=d^{p^{n-1}}y$ for some $y\in N_{pn}/p$. Since $p^{n-1}\ge n$ and $d$ is regular on $B$, this says $z^{p^{n-1}}=d^{p^{n-1}-n}y$. By Lemma 3.1 the remaining condition $y^p\in d^{pn}B$ is equivalent, after multiplying by the regular element $d^{p^n-pn}$, to $z^{p^n}\in d^{p^n}B$. $\square$

**Consistency checks.** (a) $K_{n-1,1}\subset I_n\subset K_{n,1}$, so the $I_n$ are nested and $\bigcup_nI_n=K_{\infty,1}=M$, matching §7.1 and Prop. 10.1. (b) For $n=1$ the second condition is empty, and Prop. 9.4 ($I_1=\mathfrak a^p$) is recovered for $\mu_{p^\infty}^g$ from $\beta(m)=m$ for $m<p$ (§4).

**Derivation of (C1)–(C2) from §9.1–9.3 (untwisting).** Since $\varphi$ is bijective on $A_{\inf}$, $z\mapsto z\otimes1$ identifies $\Delta$ with $\varphi^*\Delta$. Under this identification the linearised Frobenius becomes $\varphi$, and $a\in A_{\inf}$ acts on $\varphi^*\Delta$ through $\varphi^{-1}(a)$. Hence $\operatorname{Fil}^i_N\varphi^*\Delta$ corresponds to $N_i$, and the transition $P_{i-1}\to P_i$ (multiplication by $\xi$ on the twisted side) becomes multiplication by $s$; so $P_0\to P_b$ is multiplication by $s^b$. Restriction to $V_m=\{t_m=0\}$ gives $N_i/t_{m-1}N_i$, because $t_m$ acts as $t_{m-1}$. On the other side, $E_m$ corresponds to $\Delta/t_m$, with $E_{m-1}\to E_m$ given by $\varphi$ and $C_m\to E_m$ by $\varphi(-)/\xi^{pm}$. As a check, the composite $E_{m-1}\to C_m\to E_m$ is $z\mapsto\varphi(s^{pm}z)/\xi^{pm}=\varphi(z)$, as it must be, and the description recovers (9). This gives (C1) and (C2). Discreteness and $p$-torsion-freeness of $N_b/t_{m-1}N_b$ follow because $t_{m-1}$ is regular on $N_b$ and $d$ is regular on $N_b/p\subset B$. The derivation was carried out independently by a second check and agrees with the paper.

**Not re-proved.** The stack-level inputs: that $P_i$ and $V_m$ pull back to the atlas as stated, and discreteness on the higher Čech levels (Lemma 9.3).

## 4. The order function on the Breuil–Kisin chart

Let $\mathfrak S=\mathbf Z_p[[u]]$, $E=u-p$, $\varphi(u)=u^p$, $\varphi(Z)=Z^p$, $B_0=\mathfrak S[Z]\{(Z-1)/E\}^\wedge/p$, $w_0=(Z-1)/E$, $w_1=\delta(w_0)$, $x=Z-1$.

**Lemma 4.1.** In $B_0$: $x=uw_0$ and $w_0^p=u(\eta w_0+u^{p-1}w_1)$ with $\eta\equiv-1\pmod u$; and $\bar w_0^{\,j}\neq0$ in $B_0/u$ for $j\le p-1$.

*Proof.* From $\delta(ab)=a^p\delta(b)+b^p\delta(a)+p\delta(a)\delta(b)$ and $\varphi(E)=E^p+p\delta(E)$ we get $\delta(Ew_0)=\varphi(E)w_1+\delta(E)w_0^p=\delta(x)$. Modulo $p$: $\varphi(E)\equiv u^p$, $\delta(E)=(u^p-p-(u-p)^p)/p\equiv-1$, and $\delta(x)=((1+x)^p-1-x^p)/p\equiv x\varepsilon(x)$ with $\varepsilon(0)=1$. Thus $w_0^p=u^pw_1-uw_0\,\varepsilon(uw_0)$. The last claim is the conjugate filtration on $B_0/u$, whose $j$-th graded piece is $\Gamma^j$ of the conormal line spanned by $\bar w_0$; there $\bar w_0^{\,j}=j!\,\gamma_j(\bar w_0)\neq0$ for $j<p$. $\square$

**Proposition 4.2.** $\beta(M):=\max\{j:x^M\in u^jB_0\}$ equals $M+\lfloor(M-1)/(p-1)\rfloor$ for $M\ge1$, and the leading term is $x^M/u^{\beta(M)}\equiv(-1)^a\bar w_0^{\,r+1}$, where $M-1=(p-1)a+r$, $0\le r\le p-2$.

*Proof.* This is Prop. 3.2 of the earlier notes; the proof there was checked line by line. With $\mathfrak b=w_0B_0+u^{p-2}w_1B_0$ one has $w_0^{p-1}\mathfrak b\subset u\mathfrak b$ (this uses $p\ge3$), and induction gives $w_0^{1+(p-1)a}\equiv\eta^au^aw_0\pmod{u^{a+1}\mathfrak b}$. Multiplying by $w_0^r$ and using Lemma 4.1 gives order exactly $a$ for $w_0^M$, and $x^M=u^Mw_0^M$ with $u$ regular. $\square$

For $\lambda\in\Lambda$, $(x^\lambda)^{p^k}=x^My_\rho$ in $B=\widehat\bigoplus_\rho y_\rho B_0$, where $p^k\lambda=M+\rho$. So $\operatorname{ord}_k(x^\lambda)=\beta(\lfloor p^k\lambda\rfloor)$, and Theorem 3.3 of the earlier notes follows from Proposition 3.2: $I_1=0$ and $I_n=x^{c_n}A$ for $n\ge2$. Its consistency with Proposition 2.1 is the identity $\bigcup_n\{\lambda\ge c_n\}=\{\lambda>1-1/p\}$.

## 5. Numerical cross-check against Prop. 10.1

For $\mu_{p^\infty}$ the cross-check is Proposition 2.1, which is a proof. The informative case is $G=\mu_{p^\infty}^2$, where neither $M$ nor $I_n$ ($n\ge2$) is spanned by monomials. Let $V_N=\operatorname{span}\{x^{l/p^N}\}\subset A$ ($l\in\{0,\dots,p^N-1\}^2$). Two subspaces were computed independently:

* $I_n\cap V_N$, from (10) and the expansions in the mod-$p$ Breuil–Kisin envelope (the conditions $\operatorname{ord}_k\ge j$ are $\mathbf F_p$-linear, since Frobenius is additive);
* $M\cap V_N$, from Prop. 10.1, with exact valuations at all points of $\mu_{p^N}^2$ computed in $\mathbf Z_p[\zeta_{p^N}]$.

| $p$ | $N$ | $\dim V_N$ | $\dim M\cap V_N$ | $\dim I_n\cap V_N$ |
|---|---|---|---|---|
| 3 | 2 | 81 | 58 | $I_1$: 27, $I_2$: 56, $I_3$: 58 |
| 3 | 3 | 729 | 591 | $I_3$: 579, $I_4$: 591 |
| 5 | 2 | 625 | 462 | $I_2$: 435, $I_3$: 462 |

In every case $I_n\cap V_N\subset M\cap V_N$, and $I_{N+1}\cap V_N=M\cap V_N$. So the prismatic computation reproduces the geometric kernel exactly, including its non-monomial part. Scripts: `scratchpad/run/crosscheck_fast.py`, `check5.py` of the audit session; not committed. The order formula was also re-run: $\beta$ agrees for $p=3$, $M<27$ and $p=5$, $M<25$.

**Second, independent cross-check** (separate code; $M$ via $\mathbf F_p$-linear conditions $f(t)\bmod p\,\mathfrak m_t$ at Galois-orbit representatives, spot-checked against exact norms):

* $g=1$, $p=3$ ($N\le3$) and $p=5$ ($N\le3$): $M\cap A_N$ is spanned by the $x^\lambda$ with $\lambda>1-1/p$ (dimensions $0,2,8$ and $0,4,24$). The envelope computation gives $I_1=0$ and $I_n\cap A_N=x^{c_n}A\cap A_N$, and $M\cap A_N=I_N\cap A_N$.
* $g=2$, $p=3$, $N=2$: the same dimensions $27,56,58$ for $I_1,I_2,I_3$ and $58$ for $M$, with $I_3\cap A_2=M\cap A_2$. The monomials in $M$ are exactly those with $\lambda_1+\lambda_2>1-1/p$ ($53$ of them). Modulo monomials, $M\cap A_2$ has basis (exponents in units of $1/9$)
$$x^{(1,5)}-x^{(5,1)},\quad x^{(3,3)}-x^{(5,1)},\quad x^{(2,4)}-x^{(4,2)},\quad x^{(1,4)}-x^{(3,2)}+x^{(4,2)}-x^{(5,1)},\quad x^{(2,3)}-x^{(4,1)}-x^{(4,2)}+x^{(5,1)}.$$
The first three lie in $I_2$. The last two enter only at $n=3$. So for $g=2$, unlike $g=1$, the level-$N$ part of $M$ is not exhausted by $I_N$.
* $g=2$, $p=3$, $N=3$: $\dim M\cap A_3=591$ ($539$ monomials, again $\lambda_1+\lambda_2>2/3$). $p=5$, $N=2$: $\dim=462$ ($394$ monomials). These agree with the table above. The $I_n$ at $p=3$, $N=3$ were not rerun in this second check.
* Raising the $u$-adic precision of the repository scripts from $60$ to $150$ changes nothing.

An independent upper bound confirms $\beta$: each $t\in T$ gives a map of prisms $\Delta\to A_{\inf}$ which modulo $p$ sends $u\mapsto p^\flat$ and $x\mapsto\varepsilon^\flat-1$, of valuation $p/(p-1)$. Hence $\beta(M)\le\lfloor pM/(p-1)\rfloor$. The formula $\beta(M)=\lceil pM/(p-1)\rceil-1$ meets this bound exactly when $(p-1)\nmid M$.

## 6. Corrected description of the graded pieces

### 6.1 Integral, degree 0

For every $G$ and every $n$, $H^0(D_n)=0$ and $H^0(Q_n)=0$. Indeed the chart complex (9) is concentrated in degree one (Lemma 9.3), and global $H^0$ injects into its chart value. No finite stage sees $J$ in degree $0$; $J$ only appears in the limit, as $J\simeq T_p\operatorname{colim}_mH^1(F_m)$ (§9.4). For $\mu_{p^\infty}$ this is consistent with $J=0$.

### 6.2 Reduced pieces: the kernel part and the cokernel part

Put $\bar J=J/pJ\subset M$ and $\operatorname{Fil}_n\bar J=\bar J\cap I_n=\ker(\beta|_{I_n})$. Since $\beta(I_{n-1})\to\beta(I_n)$ is injective, the snake lemma gives an exact sequence of $A$-modules
$$0\to\operatorname{gr}_n^{J}\to\operatorname{gr}_n\to\operatorname{gr}_n^{\beta}\to0,\qquad \operatorname{gr}_n^{J}=\operatorname{Fil}_n\bar J/\operatorname{Fil}_{n-1}\bar J,\quad \operatorname{gr}_n^{\beta}=\beta(I_n)/\beta(I_{n-1}).$$
The first term is the part of the $n$-th graded piece that comes from the kernel of the Katz morphism. The last term lies in the $p$-torsion of the cokernel $S/\rho(R)$, modulo the previous stage. The earlier notes computed the middle term $\operatorname{gr}_n$ and did not separate the two.

### 6.3 The case $G=\mu_{p^\infty}$

**Theorem 6.1.** Let $G=\mu_{p^\infty}$ over $\mathbf Z_p$ and $c_n=1-1/p+1/p^n$. Then:

1. $\operatorname{gr}_n^{J}=0$ for all $n$.
2. $I_1=0$ and, for $n\ge2$, $I_n=x^{c_n}A$. The Bockstein restricts to an isomorphism of $A$-modules $I_n\xrightarrow{\sim}A\sigma_n\subset(S/\rho(R))[p]$, where $\sigma_n$ is the class of the function
$$t\longmapsto\frac{(\varepsilon_n(t)-1)^{\,p^n-p^{n-1}+1}}{p}$$
on $T=T_p\mu_{p^\infty}(\mathcal O_{\mathbf C_p})$. One has $\operatorname{ann}_A(\sigma_n)=(x^{1/p-1/p^n})$ and $x^{(p-1)/p^n}\sigma_n=\sigma_{n-1}$, with $\sigma_1=0$.
3. Consequently $\operatorname{gr}_n=\operatorname{gr}_n^{\beta}=A\sigma_n/A\sigma_{n-1}$ is free of rank one over $A/(x^{(p-1)/p^n})$ on $\sigma_n$, the Bockstein image of $x^{c_n}$.

*Proof.* (1) holds because $J=0$ by injectivity of the Katz morphism. (2) The description of $I_n$ is Theorem 3.3 of the earlier notes, re-checked in §§3–4 (it assumes (C1)–(C2)). By Corollary 1.2, $\beta$ is injective on $M$. Corollary 2.2 identifies $\beta(x^{c_n})$ with $\sigma_n$. The annihilator of $x^{c_n}$ in $A$ is $(x^{1-c_n})$, and $x^{(p-1)/p^n}x^{c_n}=x^{c_{n-1}}$, with $x^{c_1}=x=0$. (3) follows from (1), (2) and §6.2. $\square$

**Remark 6.2.** Every nonzero element of $\operatorname{gr}_n$ is a class that does not lift to $J$. This is the only content of the earlier result, and it is what Fresnel–de Mathan's injectivity predicts. The paper itself records this phenomenon in Example 10.4: for the dual of the unramified quadratic Lubin–Tate group, $J=0$ while $M\neq0$, "so this class gives a nonzero Bockstein".

### 6.4 What changes in `diagonal-graded-pieces.md`

* The ideals $I_n$ and the order computations there are unchanged.
* §0 of that file ("reading adopted": graded pieces in degree $0$ := $I_n/I_{n-1}$) conflated the two parts of §6.2. The correct statement for $\mu_{p^\infty}$ is Theorem 6.1. Its kernel part is $0$, and its graded pieces lie entirely in the $p$-torsion of $\operatorname{coker}(\rho)$.
* For $\mu_{p^\infty}^g$ ($g\ge2$), the description of the $I_n$ there (monomial test and non-monomial binomials) is unaffected; see §8 for the precise status. Here, however, the paper asserts $J\neq0$ over $\mathbf Z_p$ (Example 5.3 for $\mu_{p^\infty}^2$, Cor. 8.2 for $g>1$, $e\le p-1$). By Prop. 11.1 the socle classes $s_r=\prod_ix_i^{1-p^{-r}}$ lie in $\bar J\cap I_1$ for $r\gg0$. So for $g\ge2$ the kernel part $\operatorname{gr}_1^J$ is nonzero, and $\operatorname{gr}_n$ mixes kernel and cokernel classes. Separating them requires the Bockstein, which has not been computed.
* $\operatorname{gr}_n=I_n/I_{n-1}$ is the associated graded of the filtration induced on $M$. It is not $H^0(Q_n\otimes^L\mathbf F_p)\cong H^1(Q_n)[p]$. By the exact sequence of §9.5 the two differ by $\ker\big(H^1(D_{n-1}\otimes^L\mathbf F_p)\to H^1(D_n\otimes^L\mathbf F_p)\big)$. They agree for $n=1$, since $D_0=R[-2]$. For $n\ge2$ the difference has not been computed, so all freeness statements here concern $\operatorname{gr}_n$ only.

## 7. Literature on the injectivity statement

*Sources were read through OCR summaries of the Numdam scans. Theorem and page numbers should be checked against the scans before citing.*

* **Injectivity with $\mathbf Q_p$-coefficients.** J. Fresnel, B. de Mathan, *Algèbres $L^1$ $p$-adiques*, Bull. SMF 106 (1978), 225–260, Théorème 6 (p. 241). The Fourier transform on $L^1(\Gamma,L)$, $\Gamma=\mu_{p^\infty}$, is injective iff $L$ does not have zero different over $\mathbf Q_p$; in particular for $L$ finite over $\mathbf Q_p$. See also the Corollary to Théorème 3 in *Transformation de Fourier $p$-adique*, Astérisque 24–25 (1975), 139–155. This is the injectivity of $R\to\operatorname{Map}_{\mathrm{cts}}(T,\mathcal O_{\mathbf C_p})$ for $\mu_{p^\infty}$, i.e. $J=0$.
* **Over $\mathbf C_p$ the transform is not injective** (1975 paper, Théorème 1 and Proposition 1, credited also to Amice–Escassut). It is surjective and an isometry modulo its kernel (Théorème 2).
* **The image is not closed.** 1978 paper, Proposition 7 (pp. 250–251): for coefficients of nonzero different, the image is dense in the closed subalgebra of Galois-equivariant functions but different from it. The transform is "injective et continue mais non bicontinue". This is the analytic form of Corollary 2.3 above, and the reason the reduced ideals $I_n$, which live in $(S/\rho(R))[p]$, are nonzero.
* **Terminology.** In Ardakov–Berger (arXiv:2301.13650, Def. 3.3.4) and Berger (*Galois measures and the Katz map*, arXiv:2504.20558, Def. 2.2, Thm. B), the Katz map is $\hat U(G)\to C^0_{\mathrm{Gal}}(T_pH,\mathcal O_{\mathbf C_p})$ for a formal group $G$ with Cartier dual $H$. Berger proves injectivity in height two over unramified $K$. Neither paper discusses closedness or saturation of the image.
* **Cokernel with respect to all continuous functions.** $\ker\big(A\to\operatorname{Map}_{\mathrm{cts}}(T,\mathcal O_{\mathbf C_p}/p)\big)=x^{1-1/p}A$, which strictly contains $M=\bigoplus_{\lambda>1-1/p}\mathbf F_px^\lambda$. The difference is the common-residue condition defining $S$ (Remark 2.3). No reference computing either cokernel was found.

## 8. Errata to `diagonal-graded-pieces.md` and the log

None of the following affects the $\mu_{p^\infty}$ results.

1. **Reading of "graded pieces in degree 0"** (§0 there). See §6.2 and §6.4 above: $\operatorname{gr}_n$ mixes kernel and cokernel classes, and it differs from $H^0(Q_n\otimes^L\mathbf F_p)$ for $n\ge2$.
2. **Non-monomiality for $\mu_{p^\infty}^g$ was proved there only for $p=3$** (by machine). It holds for all $p\ge3$ and $n\ge2$.

   **Proposition 8.1.** Let $g\ge2$, $p\ge3$, $n\ge2$, and $m=p^n-p^{n-1}-p$. Then
   $$x_1^{1/p^n}x_2^{(m+p-1)/p^n}-x_1^{p/p^n}x_2^{m/p^n}\in I_n,$$
   while neither monomial lies in $I_n$.

   *Proof.* Write $\ell(M)$ for the leading term of $x^M$ (Prop. 4.2). Then $\beta(M+p-1)=\beta(M)+p$ and $\ell(M+p-1)=-\ell(M)$. At stage $n$ both monomials sit in the slot $\rho=0$ and have exponent pairs $(1,m+p-1)$ and $(p,m)$. Their orders are $1+\beta(m)+p$ and $(p+1)+\beta(m)$, and their leading terms are $-\ell(1)\otimes\ell(m)$ in both cases. Since $\beta(m)=p^n-p-2$, each monomial has order $p^n-1<p^n$, and the difference has order $\ge p^n$. At stage $n-1$ the exponent pairs are $(1/p,\,m'+\tfrac{p-1}p)$ and $(1,m')$ with $m'=p^{n-1}-p^{n-2}-1$. These lie in different slots, with orders $\beta(m')=p^{n-1}-2$ and $1+\beta(m')$, both $\ge p^{n-1}-n$. Now apply (10). $\square$

   For $p=3$, $n=2$ this is the example $x^{(1,5)/9}-x^{(3,3)/9}$ of the earlier notes. The audit confirmed it by machine for $(p,n)=(5,2),(3,3)$.
3. **The "Consequently" in Prop. 4.2 there is too broad.** The leading-term cancellation only explains binomials whose monomials have order exactly $p^n-1$. For example $x^{(2,4)/9}-x^{(4,2)/9}\in I_2$ ($p=3$) has monomials of order $7$ and needs a second cancellation. That membership is machine-verified only.
4. **"$\operatorname{gr}_n$ is not spanned by monomials".** This follows for $n=2$, because $I_1=\mathfrak a^p$ is monomial. For $n\ge3$, $I_{n-1}$ is itself non-monomial, so the statement needs an argument that was not given.
5. **Log entry "$x^{p-1}\equiv-u^p$ at leading order" is wrong.** $x^{p-1}$ has order $p-1$ with leading term $\bar w_0^{\,p-1}$. The correct statement is $x^{M+p-1}\equiv-u^px^M$ at leading order for $M\ge1$.
6. **The citation [BS, Ex. 7.9] needs one more line.** $\Delta_{P/\mathfrak S}=\mathfrak S\langle Z^{1/p^\infty}\rangle$ for $P=\mathbf Z_p\langle Z^{1/p^\infty}\rangle$, because the completed cotangent complex of $P$ over $\mathbf Z_p$ vanishes.
