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

### 2026-12-08 (conjectures)

* Conjectures for the four questions (cotangent complex, vanishing, Katz kernel for $\dim G\ge2$, mod $p$ fibre) are in [notes/conjectures](conjectures/README.md), one file each, with evidence and scripts.
* **New tool:** the line order $w(f)=\min_a\operatorname{ord}_y\iota_a^*f$ along $\iota_a\colon\mu_{p^\infty}\to\mu_{p^\infty}^g$. $M=\{w>1-1/p\}$; $J/pJ\subseteq\{w\ge1\}$.
* **Result (sketch complete):** for $\mu^2$ every monomial of degree $>1$ lies in $J/pJ$, by the semiperfectoid tower over $\{a\cdot t\in\mathbf Z_p^\times\}$; $J/pJ\not\subseteq I_1$.
* **Refuted:** $I_n=K_{n,1}$ for all $n$ ($\mu^2$, $p=5$, $n=2$: $435$ against $451$); $K_{n,1}=\{w\ge c_n\}$; $\operatorname{codim}\mathcal R\cap V_N=\binom{p+1}2^N$.
* **Open:** whether $x_1^{(p-1)/p}x_2^{1/p}$ lifts to $J$ (dichotomy 3.3 of Q3).

### 2026-12-08 (Q1 proofs)

* [Q1-proofs.md](conjectures/Q1-proofs.md): presentation $R=P_0/(T_i-pf_i)$ and envelope chart for **every** $G$; $\operatorname{ord}_1=\min(p,v_{\mathfrak a})$, so $I_1=\mathfrak a^p$ with $\mathfrak a$-adic pieces $T^j$ of the Frobenius untwist of $\omega\otimes A$.
* $n=2$ for every $G$: $I_2=K_{2,1}\cap\mathfrak a^{p-2}$; symbols are $\mathfrak a$-adic symbols in $T^{p-i}(\omega)$, conjugate degree $p-i$.
* **Every one-dimensional $G$:** $\overline{[x]/p}=-x^{1/q}\cdot$unit, so the Lubin–Tate computation applies: $I_n=x^{1-1/q+1/(qp^{n-1})}A$ and $\operatorname{gr}_n\cong F^{n-1}_*(\operatorname{Ann}(\mathfrak p^{p-1})\otimes\Gamma^{p-1}\omega)$.
* Correction: $\operatorname{gr}_n$ contains the tail $K_{n-1,1}/I_{n-1}$ (weights $L_n,L_{n+1},\dots$ of (8)). Blocked: homogeneity of $w_{i,k}$, $k\ge3$ (Sen grading).
* (evening) Sen congruence (Q1, 1.4) proved for every $G$ and $n$: a derivation $\Theta$ of $B=\Delta/p$ with $\Theta(u)=u$, $\Theta(T^\alpha)=0$, $\Theta^p=\Theta$, from Fable's identity $D\varphi=p\varphi D$ for $D=u\partial_u$, made rigorous on the free $\delta$-ring (Theorem 5.1 of Q1-proofs).

## 2026-12-08 (stuck step of Q3, 3.4)

* **Proved** ([Q3-carry-sum.md](conjectures/Q3-carry-sum.md)): $[p]^*J=\{j\in J:\ \bar j\in\{w>1\}\}$, i.e. $F_A(J/pJ)=J/pJ\cap\{w>1\}$; the carry sums vanish exactly on every $j\in J$ killed by some $[p^n]^*$ (all branch elements).
* **Reduced, not proved:** $J/pJ\subseteq\{w>1\}$ iff $F_A(J/pJ)=J/pJ$ iff $[p]^*J=J$ iff the carry sums vanish exactly on $J$.
* **Blocked:** any argument using line sums modulo a fixed $p^n$. Nonlinear classes lift to the mod $p^n$ Radon kernel ($p=2$: $x_1^{1/2}x_2^{1/2}$ lifts modulo $2^n$ at level $2n-1$, $n=2,3$; $p=3$: two classes of level $2$ lift modulo $9$ at level $3$).
* **Open:** whether the symbol module $\Sigma=J/[p]^*J$ vanishes; evidence at $p=2$ points to $\Sigma\ne0$ (alternative (a)).


## 2026-12-08 (stuck step of Q2, 2.1)

* **Refuted** ([Q2-bounded-loss-refuted.md](conjectures/Q2-bounded-loss-refuted.md)): bounded loss 2.1 and "$I_n=K_{n,1}$ for $n\ge2g-1$". Proved $\beta_2(\mathbb G_1)=2p+1$ and $\Lambda_2(p,2)\ge\frac{p+1}2$ (element $(\mathbb G_1^{(p-1)/2}x_1^{(p+1)/2})^{1/p^2}$); equality for $p=3,5,7$ by exhaustion. Computed: loss $8$ at $(p,n)=(5,3)$ ($\mathbb G_2x_1^{19}x_2^{18}$), loss $6$ at $(3,4)$ ($\mathbb G_2x_1^{17}x_2^{17}$).
* **Computed later the same day:** $\beta_2(\mathbb G_3)=120$ for $p=3$; loss $11$ at $(p,n)=(3,5)$ ($\mathbb G_3x_1^{42}x_2^{41}$).
* **New tool:** evaluation on the thickenings $D_J=\{\epsilon^t(1+\eta):v(\eta)\ge p^J\}$ of the Tate module: $w_j$ is integral on $D_J$ for $j\le J$ (Witt coordinates of $([z]-1)/E$), so $\operatorname{ord}_B(F)\le v(F(z))$ when $v(F(z))<p^{J+1}$. Gives $s_i(k)\le p^i(i+1+\frac1{p-1})$, matching the table of Q2-results up to $1$.
* **Dead end:** the same bound as an estimate for products with non-$p$-power exponents ($\operatorname{ord}_B(\mathbb G_3^{2/3})=61$ against $81$, $p=3$).
* **Open:** $\beta_2(\mathbb G_k)\ge(k+1)p^k$ for $k\ge2$ (would give $\Lambda_{k+1}(p,2)>\frac{p-2}{p-1}p^{k-1}-1$); closed form of the ideals $\{\beta_2\ge m\}$, $m>p$.

## 2026-12-08 (stuck step of Q1, 1.4)

* **Proved** ([Q1-sen-homogeneity.md](conjectures/Q1-sen-homogeneity.md)): Lemma 5.2 of Q1-proofs for every $k$. The derivation $D=u\partial_u$ of $\mathfrak S\langle T^{1/p^\infty}\rangle[\varphi^j(E)^{-1}]$ satisfies $D\varphi=p\varphi D$, so $D(\delta x)=\varphi(Dx)-x^{p-1}Dx$; with $D(F/E)\equiv-F/E$ this gives $D(\delta^k(F/E))\equiv0\pmod p$ for $k\ge1$. Hence $B$ is $\mathbf Z/p$-graded with all $w_{i,k}$ homogeneous, and the Sen congruence $j\equiv-i$ holds for all $n$ and all $G$ (via Lemma 5.1 of Q1-proofs).
* **Superseded route:** gradings of $\mathfrak S$ making $E$ homogeneous, and expansions of $\delta(E)$ modulo $p^{k+1}$.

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
