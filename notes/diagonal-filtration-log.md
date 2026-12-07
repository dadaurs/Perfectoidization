# Graded pieces of the diagonal filtration — working log

Source: *Functions on Tate modules and their perfectizations* (project PDF), §9.3–9.5.

## Setup and reading of the question

* $K/\mathbf Q_p$ finite unramified, $G/\mathcal O_K$ connected $p$-divisible group of dimension $g$, $R$ the ring of the formal Tate module, $A=R/p$.
* By (7), $A\cong k[x_1^{1/p^\infty},\dots,x_g^{1/p^\infty}]/(x_1,\dots,x_g)$, with $k$-basis the monomials $x^\lambda$, $\lambda\in(\mathbf Z[1/p]\cap[0,1))^g$.
* Diagonal filtration: $D_n=\operatorname{fib}(R\to C_n)$, $C_n=R\Gamma(V_n,P_{pn})$; graded pieces $Q_n=D_n/D_{n-1}$ (Prop. 9.2).
* Degree 0: integrally $H^0(Q_n)=0$ (Lemma 9.3), so the only nonzero degree-0 information is after reduction mod $p$:
  $I_n=H^0(D_n\otimes^L\mathbf F_p)\subset A$, with graded pieces $\operatorname{gr}_n=I_n/I_{n-1}\hookrightarrow H^0(Q_n\otimes^L\mathbf F_p)$.
* **Working reading:** "graded pieces in degree 0" $=\operatorname{gr}_n=I_n/I_{n-1}$.

## Log

### 2026-12-07
* Located definitions (§9.3, §9.5, criterion (10), Prop. 9.4: $I_1=\mathfrak a^p$, $\mathfrak a=\ker F_A$).
* Reformulated (10): with $\operatorname{ord}_k(x):=\max\{j: z^{p^k}\in d^jB\}$ ($z$ any lift),
  $x\in I_n \iff \operatorname{ord}_n(x)\ge p^n$ and $\operatorname{ord}_{n-1}(x)\ge p^{n-1}-n$.
  Comparison with Frobenius stages (§7.1): $K_{n,1}=\{\operatorname{ord}_n\ge p^n\}$, and $I_{n-1}\subset K_{n-1,1}\subset I_n\subset K_{n,1}$.
* Plan: (a) prove $\operatorname{ord}_1(x^\lambda)=\sum_i\lfloor p\lambda_i\rfloor$ and monomiality; (b) show $I_n$, $n\ge2$, depends on $G$ beyond $g$; (c) compute exactly for $G=\mu_{p^\infty}^g$ where the Breuil–Kisin envelope is explicit.

### 2026-12-07 (cont.)
* **Result:** $\mu_{p^\infty}$ settled. $\beta(M)=M+\lfloor (M-1)/(p-1)\rfloor$ is proved by hand (Lemma 3.1 / Prop. 3.2) and machine-checked. $I_n=x^{1-1/p+1/p^n}A$, and $\operatorname{gr}_n$ is free of rank one over $A/(x^{(p-1)/p^n})$.
* **Result:** $\operatorname{gr}_1=\mathfrak a^p$ for every $G$; for $g\ge2$ it is not free on its monomial generators.
* **Surprise:** for $\mu^g$, $g\ge2$, $n\ge2$, $I_n$ is *not monomial*. Binomials $x^\mu(x_1^{(p-1)/p^k}-x_2^{(p-1)/p^k})$ enter. Mechanism: $x^{p-1}\equiv-u^p$ at leading order (cf. $(\zeta_p-1)^{p-1}\sim-p$).
* **Dead end:** a Gauss-type valuation on $k((u))\langle T^{1/p^\infty}\rangle$ does not compute $\operatorname{ord}_B$; it is negative on integral elements such as $w^{(1)}$. Integrality is forced by the torsion relations, not by a monomial valuation.
* **Blocked:** general one-dimensional height $h$ (Lubin–Tate) and the Lubin–Tate duals. These need an exact relation $T=pf(T)$ in $R$ modulo $p^2$ for $\delta(f)$. Obtained: $f\equiv-T^{1/q}-pT^{1/q^2}\pmod{p^2}$ for $[p](Y)=pY+Y^q$, $h\ge2$, but the envelope computation was not run. The natural guess $\beta_q(M)=\lceil qM/(q-1)\rceil-1$ is **unverified**.
* **Open:** full generator set of $I_n$ for $\mu^g$; $H^0(Q_n\otimes\mathbf F_p)$.

### 2026-12-07 (review, after the objection "Katz is injective for $\mu_{p^\infty}$")
* **Objection examined:** for $\mu_{p^\infty}$ the Katz morphism $R\to\operatorname{Map}_{\mathrm{cts}}(T,\mathcal O_{\mathbf C_p})$ is injective (Fresnel–de Mathan), i.e. $J=0$; this was read as contradicting $I_n=x^{c_n}A\neq0$.
* **Finding:** the implication "$J=0\Rightarrow I_n=0$" is false. $\bigcup_nI_n=M=H^0(\mathcal K\otimes^L\mathbf F_p)$ and $0\to J/pJ\to M\to H^1(\mathcal K)[p]\to0$ with $H^1(\mathcal K)=S/\rho(R)$ ((13) of the paper). With $J=0$, the $I_n$ embed via the Bockstein into the $p$-torsion of the *cokernel* of the Katz morphism.
* **Elementary confirmation (no prismatic input):** $M=\bigoplus_{\lambda>1-1/p}\mathbf F_px^\lambda$ for $\mu_{p^\infty}$, from Prop. 10.1 and $v_p(\zeta_{p^m}-1)=1/(p^{m-1}(p-1))$. Norm elements $\nu_N=\sum_{j<p^N}Z^{j/p^N}$ satisfy $\nu_N\equiv x^{1-1/p^N}$ and $\rho(\nu_N)=p^N\mathbf 1_{p^NT}$: Katz is injective but not bounded below (image not closed).
* **Re-derived:** criterion (10) from the chart description (C1)–(C2) of §9.3 (Lemma 3.1/Prop. 3.2 of `katz-injectivity-check.md`); the order function $\beta$ (Prop. 4.2 there). No error found in the stated $I_n$ for $\mu_{p^\infty}$.
* **Not re-proved:** the chart identifications (C1)–(C2) themselves (value of $C_n$ on the $A_{\inf}$ chart and the scalar map); only consistency checks.
* **Audit (independent session):** (C1)–(C2) derived from §9.1–9.3 by untwisting along $\varphi^{-1}$ on $A_{\inf}$; (10) and $\beta$ confirmed line by line. **Cross-check:** for $\mu^2$, $I_{N+1}\cap V_N=M\cap V_N$ exactly for $(p,N)=(3,2),(3,3),(5,2)$, with $M$ computed from Prop. 10.1 by exact valuations.
* **Literature:** injectivity for $\mathbf Q_p$-coefficients is Fresnel–de Mathan, Bull. SMF 106 (1978), Thm. 6; non-closed image ("non bicontinue") is Prop. 7 there. Over $\mathbf C_p$ the transform is not injective (Astérisque 24–25, 1975).
* **Correction of my own draft:** I had written "if $J=0$ for $\mu^g$". The paper asserts $J\neq0$ for $\mu_{p^\infty}^2$ (Ex. 5.3, Cor. 8.2), and Prop. 11.1 puts $s_r$ in $\bar J\cap I_1$. So for $g\ge2$, $\operatorname{gr}_n$ mixes kernel and cokernel classes.
* **Errata to the earlier notes** are collected in §8 of `katz-injectivity-check.md`. The main one: the log's "$x^{p-1}\equiv-u^p$" should read "$x^{M+p-1}\equiv-u^px^M$ for $M\ge1$". Non-monomiality for $\mu^g$ is now proved for all $p\ge3$, $n\ge2$ (Prop. 8.1 there).
* **Open:** $H^0(Q_n\otimes^L\mathbf F_p)$ versus $\operatorname{gr}_n$ for $n\ge2$; the Bockstein on $I_n$ for $\mu^g$; the stack-level inputs behind (C1)–(C2).
