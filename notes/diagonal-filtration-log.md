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
