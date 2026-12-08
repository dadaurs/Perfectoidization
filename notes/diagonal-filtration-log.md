# Graded pieces of the diagonal filtration — working log

Source: *Functions on Tate modules and their perfectizations* (project PDF), §9.3–9.5.

## Setup and reading of the question

* $K/\mathbf Q_p$ finite unramified, $G/\mathcal O_K$ connected $p$-divisible group of dimension $g$, $R$ the ring of the formal Tate module, $A=R/p$.
* By (7), $A\cong k[x_1^{1/p^\infty},\dots,x_g^{1/p^\infty}]/(x_1,\dots,x_g)$, with $k$-basis the monomials $x^\lambda$, $\lambda\in(\mathbf Z[1/p]\cap[0,1))^g$.
* Diagonal filtration: $D_n=\operatorname{fib}(R\to C_n)$, $C_n=R\Gamma(V_n,P_{pn})$; graded pieces $Q_n=D_n/D_{n-1}$ (Prop. 9.2).
* Degree 0: integrally $H^0(Q_n)=0$ (Lemma 9.3), so the only nonzero degree-0 information is after reduction mod $p$:
  $I_n=H^0(D_n\otimes^L\mathbf F_p)\subset A$, with graded pieces $\operatorname{gr}_n=I_n/I_{n-1}\hookrightarrow H^0(Q_n\otimes^L\mathbf F_p)$.
* We compute $\operatorname{gr}_n=I_n/I_{n-1}$. The exact sequence relating it to $H^0(Q_n\otimes^L\mathbf F_p)$ is in the graded-pieces note.

## Log

### 2026-12-07
* Located definitions (§9.3, §9.5, criterion (10), Prop. 9.4: $I_1=\mathfrak a^p$, $\mathfrak a=\ker F_A$).
* Reformulated (10): with $\operatorname{ord}_k(x):=\max\{0\le j\le p^k: z^{p^k}\in d^jB\}$ ($z$ any lift),
  $x\in I_n \iff \operatorname{ord}_n(x)\ge p^n$ and $\operatorname{ord}_{n-1}(x)\ge p^{n-1}-n$.
  Comparison with Frobenius stages (§7.1): $K_{n,1}=\{\operatorname{ord}_n\ge p^n\}$, and $I_{n-1}\subset K_{n-1,1}\subset I_n\subset K_{n,1}$.
* Plan: (a) compute $I_1$ and its monomial generators; (b) show $I_n$, $n\ge2$, depends on $G$ beyond $g$; (c) compute exactly for $G=\mu_{p^\infty}^g$ where the Breuil–Kisin envelope is explicit.

### 2026-12-07 (cont.)
* **Result:** $\mu_{p^\infty}$ settled. $\beta(M)=M+\lfloor (M-1)/(p-1)\rfloor$ is proved by hand (Lemma 3.1 / Prop. 3.2) and machine-checked. $I_n=x^{1-1/p+1/p^n}A$, and $\operatorname{gr}_n$ is free of rank one over $A/(x^{(p-1)/p^n})$.
* **Result:** $\operatorname{gr}_1=\mathfrak a^p$ for every $G$; for $g\ge2$ it is not free on its monomial generators.
* **Surprise:** for $\mu^g$, $g\ge2$, $n\ge2$, $I_n$ is *not monomial*. Binomials $x^\mu(x_1^{(p-1)/p^k}-x_2^{(p-1)/p^k})$ enter. The leading-term identity is $x^{M+p-1}\sim-u^p x^M$ for $M\ge1$.
* **Dead end:** a Gauss-type valuation on $k((u))\langle T^{1/p^\infty}\rangle$ does not compute $\operatorname{ord}_B$; it is negative on integral elements such as $w^{(1)}$. Integrality is forced by the torsion relations, not by a monomial valuation.
* **Lubin–Tate calculation:** for $[p](Y)=pY+Y^q$ the compatible lift gives the congruence $T/p\equiv-T^{1/q}-pT^{1/q^2}\pmod{p^2}$. The resulting orders and ideals are now proved in [the Lubin–Tate note](lubin-tate-diagonal-ideals.md).
* **Open:** full generator set of $I_n$ for $\mu^g$; $H^0(Q_n\otimes\mathbf F_p)$.

### 2026-12-07 (review, after the objection "Katz is injective for $\mu_{p^\infty}$")
* **Objection examined:** for $\mu_{p^\infty}$ the Katz morphism $R\to\operatorname{Map}_{\mathrm{cts}}(T,\mathcal O_{\mathbf C_p})$ is injective (Fresnel–de Mathan), i.e. $J=0$; this was read as contradicting $I_n=x^{c_n}A\neq0$.
* **Finding:** the implication "$J=0\Rightarrow I_n=0$" is false. $\bigcup_nI_n=M=H^0(\mathcal K\otimes^L\mathbf F_p)$ and $0\to J/pJ\to M\to H^1(\mathcal K)[p]\to0$ with $H^1(\mathcal K)=S/\rho(R)$ ((13) of the paper). With $J=0$, the $I_n$ embed via the Bockstein into the $p$-torsion of $S/\rho(R)$.
* **Elementary confirmation (no prismatic input):** $M=\bigoplus_{\lambda>1-1/p}\mathbf F_px^\lambda$ for $\mu_{p^\infty}$, from Prop. 10.1 and $v_p(\zeta_{p^m}-1)=1/(p^{m-1}(p-1))$. Norm elements $\nu_N=\sum_{j<p^N}Z^{j/p^N}$ satisfy $\nu_N\equiv x^{1-1/p^N}$ and $\rho(\nu_N)=p^N\mathbf 1_{p^NT}$: Katz is injective but not bounded below (image not closed).
* **Re-derived:** criterion (10) from the chart description (C1)–(C2) of §9.3 (Lemma 3.1/Prop. 3.2 of `katz-injectivity-check.md`); the order function $\beta$ (Prop. 4.2 there). No error found in the stated $I_n$ for $\mu_{p^\infty}$.
* **Audit (independent session):** (C1)–(C2) derived from §9.1–9.3 by untwisting along $\varphi^{-1}$ on $A_{\inf}$; (10) and $\beta$ confirmed line by line. **Cross-check:** for $\mu^2$, $I_{N+1}\cap V_N=M\cap V_N$ exactly for $(p,N)=(3,2),(3,3),(5,2)$, with $M$ computed from Prop. 10.1 by exact valuations.
* **Literature:** injectivity for $\mathbf Q_p$-coefficients is Fresnel–de Mathan, Bull. SMF 106 (1978), Thm. 6; non-closed image ("non bicontinue") is Prop. 7 there. Over $\mathbf C_p$ the transform is not injective (Astérisque 24–25, 1975).
* **Product:** Example 5.3 and Corollary 8.2 give $J\ne0$. Proposition 11.1 puts the socle classes in $\bar J\cap I_1$, so $\operatorname{gr}_1^J\ne0$. The split rank-one factor gives $\operatorname{gr}_n^\beta\ne0$ for every $n\ge2$. The other contributions remain to be computed.

### 2026-12-08

* The intrinsic order formulas take the minimum of the raw order and $p^k$. This preserves the membership conditions in (10). The rank-one leading-coefficient formula uses odd $p$.
* [Proposition 8.1](katz-injectivity-check.md#8-non-monomial-classes-in-the-product) supplies a binomial in $I_n$ whose class lies outside the monomial span of $I_n/I_{n-1}$ for every odd $p$, $g\ge2$, and $n\ge2$.
* For $[p](Y)=pY+Y^q$, [the fractional-order computation](lubin-tate-diagonal-ideals.md) gives $I_n=x^{1-1/q+1/(qp^{n-1})}A$ for $n\ge2$.
* [The verification script](../scripts/verify_diagonal_tables.py) reproduces the three finite comparisons, including equality of the subspaces and the five displayed basis classes. The selected-shift counts $3,27,39$ become $4,36,79$ when all normalized binomials are counted.

### 2026-12-08 (Lubin–Tate duals)

New note: [lt-dual-diagonal-filtration.md](lt-dual-diagonal-filtration.md), with scripts in [`scripts/lt_dual/`](../scripts/lt_dual/).

* **Model.** Over $W(\bar k)$, the dual of the degree-$d$ unramified Lubin–Tate group is the formal group over $\mathbf Z_p$ given by Hazewinkel's functional equation $f_j=X_j+p^{-1}f_{j+1}(X^{(p)})$, $f_{g-1}=X_{g-1}+p^{-1}f_0(X^{(p^2)})$. Its $[p]$ reduces to $h=(X_1^p,\dots,X_{g-1}^p,X_0^{p^2})$. The kernel of $\theta$ is generated by $f'_j\equiv[x_j]+p[x^{(1)}_j]\pmod{p^2}$.
* **Envelope.** $x_j=uw_j$, $w_0^p=-x_{g-1}^{1/p}+u^pv_0$, $w_j^p=-uw_{j-1}+u^pv_j$. This gives a cycle of $d$ elements with $c_i^p=\pm u^{[i\ne0]}c_{i+1}+u^p(\cdot)$.
* **Result (Theorem 3.3, $p\ge d$).** $\operatorname{ord}_u(x^\mu)=L(\mu)$, a cyclic carry count in base $p$ modulo $p^d-1$. The proof is valid at all orders and never needs the $\delta^2$-level. For $p>d$ the leading coefficient is $\pm$ an explicit basis monomial. **Counterexample for $p<d$:** $p=3$, $d=4$, $\mu=(2,2,17/3)$ has order $12<L=13$.
* **Result.** The monomial part of $I_n$ is $\{L(p^n\lambda)\ge p^n,\ L(p^{n-1}\lambda)\ge p^{n-1}-n\}$. Its union over $n$ is $\{\sum\lambda_j\xi_j>1\}$. The second test is automatic for $n\ge2d-3$, hence always for $d=3$, but not for $d=4$ at $n=2,3$.
* **Result ($d=2$).** $I_n=x^{1-p^{-2}+p^{-n-1}}A$, and $\operatorname{gr}_n$ is free of rank one and of cokernel type.
* **Result ($d=3$, all $p\ge3$).** An explicit binomial gives a class in $\operatorname{gr}_2$ outside the monomial span. Its monomials have degree $<1$, so $M=\bigcup I_n$ is not a monomial subspace. At $d=p=3$ there is also such a class in $\operatorname{gr}_3$. Exact computations of $I_2\cap V_N$ show non-monomial classes for $d=4,5$ too.
* **Open.** Non-monomial part of $I_n$ for $n\ge3$; module structure of $\operatorname{gr}_n$ for $d\ge3$; the split $\operatorname{gr}_n^J$ versus $\operatorname{gr}_n^\beta$ for $n\ge2$.
* **Blocked.** $p<d$, where error terms undercut the main carry. The exact $\delta^2$-level, which needs $f'$ modulo $p^3$ and is needed for exact $I_3$ computations.
