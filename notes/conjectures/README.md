# Conjectures on the diagonal filtration (2026-12-08)

One file per question. Each file separates statements with proof sketches from conjectures, lists the numerical evidence with the script that produced it, and ends with a log of refuted guesses and blocked routes.

| File | Question | Main statements |
|---|---|---|
| [Q1-cotangent-complex.md](Q1-cotangent-complex.md), proofs in [Q1-proofs.md](Q1-proofs.md) | graded pieces as a function of the cotangent complex | $\operatorname{gr}_1$ via truncated symmetric powers of $\omega$; symbol maps into Hodge–Tate cohomology; Sen congruence $j\equiv-i$; complete answer for $g=1$ |
| [Q2-stages-and-vanishing.md](Q2-stages-and-vanishing.md) | vanishing at some stages | bounded loss $\le2g-1$ (**refuted**, see [Q2-bounded-loss-refuted.md](Q2-bounded-loss-refuted.md)); $I_2\subsetneq K_{2,1}$ for $\mu^2$, $p=5$; no global vanishing for $n\ge2$ |
| [Q3-katz-kernel.md](Q3-katz-kernel.md) | non-injectivity of Katz seen directly for $\dim G\ge2$ | branch lower bound $\mathfrak L\subseteq J/pJ$; all monomials of degree $>1$ lift to $J$; conjecture $J/pJ=\{w>1\}$ |
| [Q4-mod-p-fibre.md](Q4-mod-p-fibre.md) | combinatorial description of the mod $p$ fibre | line criterion $M=\{w>1-1/p\}$; Dickson–line conjecture and Hilbert function of $A/M$ |

Follow-up on a stuck proof step: [Q3-carry-sum.md](Q3-carry-sum.md) (the half $J/pJ\subseteq\{w>1\}$ of 3.4 is equivalent to $F_A(J/pJ)=J/pJ$; open). Scripts: `radon_snf.py`, `radon_pn_lift.py`, `radon_p2_lift.py`, `radon_stable.py`, `frobenius_image*.py`.

Follow-up on a stuck proof step: [Q2-bounded-loss-refuted.md](Q2-bounded-loss-refuted.md) (2.1 is false: $\Lambda_2(p,2)\ge\frac{p+1}2$, and losses $8$, $6$ at $(p,n)=(5,3),(3,4)$; evaluation bound on thickened Tate modules). Scripts: `loss_counterexample.py`, `slot_orders.py`.

Follow-up on a stuck proof step: [Q1-sen-homogeneity.md](Q1-sen-homogeneity.md) (the envelope generators $\delta^k(F_i/E)$ are homogeneous for all $k$, by the Euler derivation $u\partial_u$ with $D\varphi=p\varphi D$; hence the Sen congruence 1.4 for all $n$ and all $G$). Script: `sen_derivation_check.py`.

Scripts (all for $\mu^2_{p^\infty}$): `radon.py`, `radon_hilbert.py`, `dickson_check.py` (Q4); `branch_kernel.py`, `strict_radon.py`, `kernel_stages.py` (Q3); `stage_vs_diagonal.py`, `sandwich.py` (Q2); `symbol_degrees.py` (Q1).
