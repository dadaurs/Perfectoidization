# Q3, stuck step of 3.4: the carry sum on the Katz kernel

*2026-12-08. Answers the step handed back from `notes/conjectures/Q3-proofs.md` §5 (branch `claude/project-thread-e8bdqj`). Notation as there: $G=\mu_{p^\infty}^2$, $T=\mathbf Z_p^2$, $R=\mathbf Z_p[\Gamma]^\wedge$ with $\Gamma=(\mathbf Q_p/\mathbf Z_p)^2$, $J=\ker\rho$, $\bar J=J/pJ\subseteq A$, $\mathcal R=\{w\ge1\}/(x)$, $\mathcal R^+=\{w>1\}/(x)$, and for $j=\sum c_\gamma Z^\gamma\in J$*
$$\Lambda_j(t)=\sum_\gamma c_\gamma\lfloor t\cdot\tilde\gamma\rfloor\qquad(t\in\mathbf Z_{\ge0}^2),\qquad \lambda(j)=\Lambda_j(1,1)=\sum_\gamma c_\gamma\,\mathbf 1[\tilde\gamma_1+\tilde\gamma_2\ge1].$$
*Recall $\Lambda_j(e_i)=0$, $\Lambda_j(st)=s\Lambda_j(t)$, and $\bar j\in\mathcal R^+\iff\Lambda_j\equiv0\pmod p$. Put $J^{\rm lin}=\{j\in J:\Lambda_j\equiv0\bmod p\}\supseteq pJ$, so that $J^{\rm lin}/pJ=\bar J\cap\mathcal R^+$.*

## Outcome

The congruence $\lambda(j)\equiv0\pmod p$ is **not proved**, and the evidence is now against expecting a soft proof. What is proved:

1. **(Theorem 3.1)** $[p]^*J=J^{\rm lin}$. Equivalently $F_A(\bar J)=\bar J\cap\mathcal R^+$: the Frobenius image of the reduced Katz kernel is exactly its part with linear strict symbol.
2. **(Corollary 3.2)** The following are equivalent: (i) $\bar J\subseteq\mathcal R^+$ (the stuck step); (ii) $F_A(\bar J)=\bar J$; (iii) $[p]^*\colon J\to J$ is surjective; (iv) $\Lambda_j=0$ **exactly** in $\mathbf Z_p$ for every $j\in J$. So the congruence modulo $p$ holds only if the carry sums vanish identically.
3. **(Corollary 2.3)** $\Lambda_j=0$ exactly for every $j\in J$ killed by some $[p^n]^*$. This covers every kernel element produced by Theorem 1.4 of the proof file, so no element constructed so far can test the congruence.
4. **(§4)** No argument using only that the line sums vanish modulo a fixed $p^n$ can work: classes with nonlinear symbol lift to the mod $p^n$ Radon kernel (computed for $p=2$, $n\le3$, and $p=3$, $n=2$).
5. **(Corollary 3.4)** Alternative (a) of the dichotomy holds iff some $j\in J$ has $\Lambda_j(1,pu)\equiv-u\pmod p$ for all $u$.

## 1. Two exact identities

**Lemma 1.1 (scaling).** For $j\in J$ and $t\in\mathbf Z_{\ge0}^2$: $\Lambda_{[p]^*j}(t)=p\,\Lambda_j(t)$.

*Proof.* $[p]^*j=\sum_\gamma c_\gamma Z^{p\gamma}$ and $\widetilde{p\gamma_i}=p\tilde\gamma_i-d(\gamma_i)$ with $d(\gamma_i)=\lfloor p\tilde\gamma_i\rfloor\in\{0,\dots,p-1\}$. Hence
$$\Lambda_{[p]^*j}(t)=\sum_\gamma c_\gamma\lfloor pt\cdot\tilde\gamma\rfloor-\sum_it_i\sum_\gamma c_\gamma d(\gamma_i)=\Lambda_j(pt)-0=p\Lambda_j(t),$$
because $\sum_\gamma c_\gamma d(\gamma_i)$ is a bounded function of $\gamma_i$ summed against the line sums of $j$ in the direction $e_i$, which vanish. $\square$

In terms of the carry function $\chi(\gamma)=\mathbf 1[\tilde\gamma_1+\tilde\gamma_2\ge1]$ this is the identity $\chi(\gamma)-p^{-n}\chi(p^n\gamma)=\psi_n(\gamma_1)+\psi_n(\gamma_2)-\psi_n(\gamma_1+\gamma_2)$ with $\psi_n(\rho)=p^{-n}\lfloor p^n\tilde\rho\rfloor$: up to bounded ridge functions, $\chi$ is $p^{-n}$ times its own rescaling.

Let $\pi_1\colon R\to R$, $Z_1^{\gamma_1}Z_2^{\gamma_2}\mapsto Z_1^{p\gamma_1}Z_2^{\gamma_2}$, so $\rho(\pi_1f)(t_1,t_2)=\rho(f)(pt_1,t_2)$; it is surjective with kernel $yR$, $y=Z_1^{1/p}-1$, and identifies $R/yR$ (functions on $H=\{t_1\in p\mathbf Z_p\}$) with $R$. Define $\pi_2$ likewise; $[p]^*=\pi_1\pi_2$.

**Lemma 1.2 (transport).** For $j\in J$: $\Lambda_{\pi_1j}(t_1,t_2)=\Lambda_j(pt_1,t_2)$. In particular $\Lambda_{\pi_1j}(1,pu)=p\Lambda_j(1,u)\equiv0\pmod p$.

*Proof.* As in Lemma 1.1, with $d(\gamma_1)$ only. $\square$

## 2. Restriction to $H$

Let $\Phi=\Phi_p(Z_1^{1/p})$, $C=(R/\Phi R)^\wedge\cong\mathcal O_\infty\widehat\otimes R(\mu)$ with $\mathcal O=\mathbf Z_p[\zeta_{p^\infty}]^\wedge$, $\zeta_{p^n}=Z_1^{1/p^n}$, $\varpi=\zeta_p-1$ (the image of $y$), and $u=t_2/t_1\in\mathbf Z_p$ the coordinate on $T_{e_1}$ up to scaling.

**Lemma 2.1.** $C_{\rm perfd}=\{\psi\in C(\mathbf Z_p,\mathcal O):\ \psi\bmod\mathfrak m_{\mathcal O}\ \text{is constant}\}$, and $C\to C_{\rm perfd}$ is surjective.

*Proof.* Surjectivity is [BS, Thm. 7.4]. By [Ish, Cor. 5.9], $C_{\rm perfd}=(C^{\rm rc})^\wedge$. At level $N$, $C_N[1/p]=\prod_{u\in\mathbf Z/p^N}\mathbf Q_p(\zeta_{p^N})$ and $C_N$ is local with residue field $\mathbf F_p$ and contains $p^b\prod_u\mathbf Z_p[\zeta_{p^N}]$ for some $b$. If $v^{p^\ell}\in C_N$ then $v$ is integral and $v^{p^\ell}$ has constant residue, so $v$ has. Conversely if $v=[c]+v_0$ with $v_0$ topologically nilpotent, then $v^{p^\ell}\in\mathbf Z_p+p^b\prod_u\mathbf Z_p[\zeta_{p^N}]\subseteq C_N$ for $\ell\gg0$. Complete. $\square$

(Consistency: for $g=1$ the same description of $S(\mu)$ gives $\mathbf 1_{p\mathbf Z_p}\notin S(\mu)$, i.e. $x^{(p-1)/p}\notin M(\mu)$, as in the paper.)

**Proposition 2.2 (image of the restriction).** For every prime $p$,
$$\pi_1(J)=\{\,j'\in J:\ \Lambda_{j'}(1,pu)\equiv0\pmod p\ \text{ for all }u\in\mathbf Z_{\ge0}\,\},\qquad \ker(\pi_1|_J)=J\cap yR .$$

*Proof.* $R=R/yR\times_{A'}C$ with $A'=R/(y,p)$ (Remark 3.4 of the proof file), and $j\in J$ iff its two components vanish on $H$ and on $T_{e_1}$. So $J=J\times_{A'}J_C$ via $(\pi_1,\ \mathrm{mod}\ \Phi)$, where $J_C=\ker(C\to C_{\rm perfd})$, and $j'\in\pi_1(J)$ iff the class of $j'$ in $A'=C/\varpi C$ lies in the image of $J_C$. By surjectivity of $C\to C_{\rm perfd}$ this image is $\ker(C/\varpi\to C_{\rm perfd}/\varpi)$.

Write $j'=\sum_\delta c'_\delta Z^\delta$ and take $r=\sum_\delta c'_\delta Z_1^{\tilde\delta_1/p}Z_2^{\tilde\delta_2}$, so $\pi_1r=j'$. For $u\in\mathbf Z_{\ge0}$, $\rho(r)(1,u)$ is the value of $\iota^*_{(1,pu)}\tilde\jmath'\in\mathbf Z_p\langle Z^{1/p^\infty}\rangle$ at the compatible system $Z^{1/p^n}=\zeta_{p^{n+1}}$. By Prop. 5.2 of the proof file $\iota^*_{(1,pu)}\tilde\jmath'=(Z-1)h$ with $h(1)=\Lambda_{j'}(1,pu)$, and evaluating at that system gives $Z=\zeta_p$ and $h\equiv h(1)\pmod{\mathfrak m_{\mathcal O}}$. Thus
$$\rho_C(r)=\varpi\cdot\psi,\qquad \psi(u)\equiv\Lambda_{j'}(1,pu)\pmod{\mathfrak m_{\mathcal O}}\quad(u\in\mathbf Z_{\ge0}).$$
By Lemma 2.1, $\rho_C(r)\in\varpi C_{\rm perfd}$ iff $\psi$ has constant residue, i.e. iff $\Lambda_{j'}(1,pu)\equiv\Lambda_{j'}(1,0)=0$ for all $u$ ($\mathbf Z_{\ge0}$ is dense and $\psi$ continuous). The kernel is clear. $\square$

**Corollary 2.3.** If $j\in J$ and $[p^n]^*j=0$ for some $n$, then $\Lambda_j=0$ identically; in particular $\bar j\in\mathcal R^+$. This applies to all $y_a\tilde c\in J$ (Theorem 1.4 of the proof file), since $[p]^*y_a=W_a^p-1=0$.

*Proof.* $p^n\Lambda_j=\Lambda_{[p^n]^*j}=0$ by Lemma 1.1. $\square$

## 3. The Frobenius image of the reduced kernel

**Theorem 3.1.** $[p]^*J=J^{\rm lin}$. Consequently $pJ\subseteq[p]^*J$ and
$$F_A(\bar J)=\bar J\cap\mathcal R^+,\qquad \bar J/(\bar J\cap\mathcal R^+)\ \cong\ J/[p]^*J .$$

*Proof.* "$\subseteq$" is Lemma 1.1. Let $j''\in J^{\rm lin}$. Then $\Lambda_{j''}(pu,1)\equiv0$, so by Proposition 2.2 with the coordinates exchanged, $j''=\pi_2j'$ with $j'\in J$. By Lemma 1.2 for $\pi_2$, $\Lambda_{j'}(1,pu)=\Lambda_{j''}(1,u)\equiv0$ for all $u$, so by Proposition 2.2, $j'=\pi_1j$ with $j\in J$. Then $j''=\pi_2\pi_1j=[p]^*j$. Reduce modulo $p$: $\overline{[p]^*j}=F_A(\bar j)$. $\square$

**Corollary 3.2.** Equivalent: (i) $\bar J\subseteq\mathcal R^+$; (ii) $F_A(\bar J)=\bar J$; (iii) $[p]^*J=J$; (iv) $\Lambda_j=0$ in $\mathbf Z_p$ for all $j\in J$, on all of $\mathbf Z^2_{\ge0}$.

*Proof.* (i)$\iff$(ii) by the theorem; (ii)$\Rightarrow$(iii) by successive approximation in the $p$-complete module $J$; (iii)$\Rightarrow$(iv): $\Lambda(J)=p\Lambda(J)$ by Lemma 1.1, so $\Lambda(J)\subseteq\bigcap p^n=0$; (iv)$\Rightarrow$(i). $\square$

**Corollary 3.3 (the symbol module).** Let $\Sigma=\bar J/(\bar J\cap\mathcal R^+)$, the strict symbols of $\bar J$ modulo linear forms.
1. $\Sigma\cong J/[p]^*J\cong\{\phi\in\rho(R):\phi|_{pT}=0\}\,/\,\rho(y_{e_1}R+y_{e_2}R)$ (snake lemma for $[p]^*$ on $0\to J\to R\to\rho(R)\to0$).
2. $\Sigma$ is a quotient of $\bar J/\mathfrak m\bar J$: only minimal generators of the ideal $\bar J$ can carry a nonlinear symbol.
3. For every $j$ there is $j_1\in J$ with $[p]^*j_1=pj$, and then $\Lambda_{j_1}=\Lambda_j$ and $\bar j_1\in\mathfrak a$: every class of $\Sigma$ is represented in $\bar J\cap\ker F_A$.
4. If $\Sigma\ne0$, some $j\in J$ has $\Lambda_j(1,pu)\not\equiv0$ for some $u$: nonlinear symbols cannot all have level $1$ (dependence on $t\bmod p$ only). *Proof:* otherwise $\pi_1$ and $\pi_2$ are surjective on $J$ by Proposition 2.2, so (iii) holds.

**Corollary 3.4 (alternative (a)).** $x_1^{(p-1)/p}x_2^{1/p}\in\bar J$ iff there is $j'\in J$ with $\Lambda_{j'}(1,pu)\equiv-u\pmod p$ for all $u\in\mathbf Z_{\ge0}$.

*Proof.* By Remark 3.4 of the proof file, (a) holds iff $(Z_2^{1/p}-1)+j'$ has class in the image of $J_C$ for some $j'\in J$ (primed coordinates). In the proof of Proposition 2.2 the function $\psi$ for $Z_2^{1/p}-1$ is $(\zeta_p^u-1)/(\zeta_p-1)\equiv u$, so the condition is that $u+\Lambda_{j'}(1,pu)$ be constant modulo $p$; it vanishes at $u=0$. $\square$

So (a) forces a symbol of level $2$, whose existence is governed by the same criterion one level up: the question is self-similar and is not decided by any finite stage.

## 4. Why finite precision cannot decide it

Let $\mathcal R(p^n)=\ker\big(R/p^n\to\prod_tR(\mu)/p^n\big)$ be the mod $p^n$ Radon kernel, $\mathcal E_\infty\subseteq\prod_tA_\infty(\mu)$ the saturation of the image of $A_\infty$, and $Q_\infty=\mathcal E_\infty/\rho(A_\infty)$, a countable $p$-torsion group with $Q_\infty[p^n]=\mathcal R(p^n)$.

**Proposition 4.1.** $J=T_p(Q_\infty)$. Hence $\bar J=D[p]$, where $D\subseteq Q_\infty$ is the maximal divisible subgroup, while $\bigcap_n\operatorname{Im}(\mathcal R(p^n)\to\mathcal R)=\big(\bigcap_np^nQ_\infty\big)[p]$ is the $p$-torsion of the first Ulm subgroup. The two can differ.

*Proof.* $J=\bigcap_t\ker\iota_t^*=\varprojlim_n\mathcal R(p^n)=\varprojlim_nQ_\infty[p^n]$, and $T_pQ=T_pD$, $T_pD/p=D[p]$. $\square$

**Computed.** $v_p$ of the elementary divisors of the level-$N$ Radon matrix (`scripts/radon_snf.py`) give $Q_N$:

| $(p,N)$ | number of elementary divisors with $v_p=0,1,2,\dots$ |
|---|---|
| $(2,1)$ | 3, 1 |
| $(2,2)$ | 9, 4, 2, 1 |
| $(2,3)$ | 30, 6, 19, 6, 2, 1 |
| $(2,4)$ | 96, 30, 36, 64, 21, 6, 2, 1 |
| $(3,1)$ | 6, 3 |
| $(3,2)$ | 36, 27, 15, 3 |
| $(5,1)$ | 15, 10 |

The exponent of $Q_N$ is $p^{2N-1}$ in every case.

Liftings of classes with **nonlinear** symbol (`scripts/radon_pn_lift.py`, `scripts/radon_stable.py`):

* $p=2$: $\bar x=x_1^{1/2}x_2^{1/2}$ lifts to $\mathcal R(2^n)$ at level $N'$ exactly when $N'\ge2n-1$, for $n=2,3$ (levels $3$ and $5$; it does not lift to $\mathcal R(16)$ at level $5$).
* $p=2$, classes of level $2$ ($\dim\mathcal R_2=7$, $\dim\mathcal R^+_2=5$): the classes lifting to $\mathcal R(4)$ at level $3,4$ and to $\mathcal R(8)$ at level $5$ form a space of dimension $6$ containing $\mathcal R_2^+$.
* $p=3$: $x_1^{2/3}x_2^{1/3}$ does not lift to $\mathcal R(9)$ at level $\le3$. But among classes of level $2$ ($\dim\mathcal R_2=45$, $\dim\mathcal R_2^+=39$) those lifting to $\mathcal R(9)$ at level $3$ have dimension $29$, of which $27$ have linear symbol: two independent classes with nonlinear symbol lift.

So the carry sum does **not** vanish modulo $p$ on $\operatorname{Im}(\mathcal R(p^n)\to\mathcal R)$ for the $n$ reached: a proof of the stuck step must use the whole tower, i.e. divisibility in $Q_\infty$, and by Corollary 3.2 it would have to prove exact vanishing.

Sanity check of Theorem 3.1 (`scripts/frobenius_image*.py`): $F_A(\mathcal R)\subseteq\mathcal R^+$ always, and $\dim\big(F_A(\mathcal R_{N'})\cap\mathbf F_2[\Gamma_2]\big)=0,1,3,3,3$ for $N'=3,4,5,6,7$ ($\dim\mathcal R^+_2=5$); the socle $x_1^{3/4}x_2^{3/4}$ appears at $N'=4$. Since $\mathfrak L_2=\mathcal R_2^+$ here, the theorem predicts that this reaches $5$ for $N'$ large. This is **not yet confirmed**: by the Dickson–line Hilbert function, preimages of the two missing classes (initial degree $\tfrac12$) are only possible from $N'\ge6$, where the count is borderline, and at $N'=7$ the dimension is still $3$ ($\dim\mathcal R_7=12544$, $\dim F_A(\mathcal R_7)=1632$). Until the value $5$ is seen, Theorem 3.1 rests on the proof alone; its inputs beyond the proof file are Lemma 2.1 and the fibre product $R=R/yR\times_{A'}C$.

*Recheck (Q3-proofs.md §7.1, branch `claude/project-thread-e8bdqj`).*

* The stall is not a contradiction; the theorem gives no level bound for preimages.
* An exact reduction to a branch-Radon system one level lower extends the count to $N'=8$, where it is still $3$.
* From $N'=8$ on, the missing class $x_1^{1/4}x_2^{3/4}+x_1^{1/2}x_2^{1/2}$ enters exactly when the monomial $x_1^{1/4}x_2^{7/8}$ does. That monomial lies in $\bar J\cap\mathcal R^+$ by Corollary 2.1 of the proof file and is not in $F_A(\mathcal R_8)$.
* The proof was rechecked step by step and no gap was found.

## 5. Status and the precise obstruction

* **Open.** Whether $\Sigma=0$. Equivalent forms: $F_A(\bar J)=\bar J$; $[p]^*J=J$; every function of $\rho(R)$ vanishing on $pT$ is $\rho$ of an element of $(Z_1^{1/p}-1,Z_2^{1/p}-1)$; the class of $h=\mathbf 1_{p\mathbf Z_p}(t_1)(\zeta_p^{t_2}-1)$ and its analogues do not lie in the divisible part of $Q_\infty$.
* **Obstruction.** The gluing along $H$ turns the question for a symbol of level $k$ into the same question for a symbol of level $k+1$ (Corollary 3.4), and never terminates. All explicit kernel elements are killed by $[p]^*$ and have $\Lambda=0$ (Corollary 2.3). The numerical evidence at $p=2$ (lifting of $\bar x$ to $\mathcal R(2^n)$ at level $2n-1$) is what alternative (a) would produce, so Conjecture 3.4 ($\subseteq$) should be treated as genuinely uncertain, not as a missing lemma.
* **Blocked routes.** (1) Surjectivity of $C\to C_{\rm perfd}$ alone: $\mathbf 1_{p\mathbf Z_p}(u)\notin C_{\rm perfd}$ (Lemma 2.1), so $h$ is not $y_{e_2}\tilde c$. (2) A bounded functional congruent to $\chi$ that is a finite sum of ridge functions: a bounded finite sum of ridge functions has integral summands up to constants, so it kills $\mathcal R$ modulo $p$, and $\chi$ does not. (3) Degree or line-order arguments for the nilpotence of $\frac1p[p]^*$ on $\{j:\bar j\in\mathfrak a\}$: this operator needs $j$ modulo $p^2$.
* **Not affected.** Theorem 1.4, the dichotomy 3.3, and §4 of the proof file. Theorem 3.1 here sharpens 3.4 to: $\bar J\cap\mathcal R^+=F_A(\bar J)\supseteq\mathfrak L$.

## References

[BS], [Ish] as in `Q3-proofs.md`.
