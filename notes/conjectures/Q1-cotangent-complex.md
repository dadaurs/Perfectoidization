# Q1. The graded pieces in terms of the cotangent complex

Status (updated): **proofs are in [Q1-proofs.md](Q1-proofs.md).** 1.1, 1.2 and 1.5 (every one-dimensional $G$) are proved; 1.4 is proved for every $G$ and $n$; 1.6 is proved for $n=2$; 1.3 is false as stated and is replaced by Conjecture 3.2 there. $K$ unramified, $G$ connected of dimension $g$, $\omega=\omega_G$, $L_{R/\mathcal O_K}=(\omega\otimes R)[1]$ (Lemma 2.2). On the Breuil–Kisin chart $B=\Delta/p$, $d=u$, and $B/d=\overline\Delta_R/p$ carries the conjugate filtration with
$$\operatorname{gr}^{\rm conj}_j(B/d)=\Gamma^j_A(\omega\otimes A),\qquad \operatorname{Fil}^{\rm conj}_0=A .$$
$T^j(V)=\operatorname{im}(\operatorname{Sym}^jV\to\Gamma^jV)$ is the truncated symmetric power (degree $j$ part of $\operatorname{Sym}V/(v^p)$); $T^j(V)=0$ for $j>(p-1)\operatorname{rk}V$. $F=F_A$, $\mathfrak a=\ker F$. Losses and Frobenius stages as in [Q2](Q2-stages-and-vanishing.md).

## 1.1 Proposition (the first piece)

Let $N=\mathfrak a/\mathfrak a^2=\pi_1L_{F(A)/A}$, free over $A/\mathfrak a$ on the classes of $x_i^{1/p}$, canonically $N\cong\omega^{(1/p)}\otimes A/\mathfrak a$. Then $\mathfrak a^j/\mathfrak a^{j+1}=T^j_{A/\mathfrak a}(N)$ for all $j$, and
$$\operatorname{gr}_{\mathfrak a}\big(\operatorname{gr}_1\big)=\operatorname{gr}_{\mathfrak a}(\mathfrak a^p)=\bigoplus_{j=p}^{g(p-1)}T^j_{A/\mathfrak a}(N).$$
In particular $\operatorname{gr}_1=0$ iff $g(p-1)<p$ iff $g=1$, and $\operatorname{gr}_1/\mathfrak m\operatorname{gr}_1=T^p(\omega^{(1/p)})$. The top symbol $x\mapsto z^p/d^p\bmod d$ maps $I_1$ onto $F_*\big(A\otimes T^p(\omega)\big)\subset\operatorname{gr}^{\rm conj}_p$.

*Proof sketch.* $A=A^{1/p}\otimes_kk[\xi_1,\dots,\xi_g]/(\xi_i^p)$ with $\xi_i=x_i^{1/p}$ and $\mathfrak a=(\xi_i)$; $I_1=\mathfrak a^p$ is Prop. 9.4. For the symbol, $\xi_i^p=x_i=d\,w_i$ with $\bar w_i$ the basis of $\operatorname{gr}^{\rm conj}_1$. $\square$

## 1.2 Proposition (symbol filtration for $n\ge2$)

For $i\ge0$ put $I_n^{(i)}=\{x\in I_n:\operatorname{ord}_{n-1}(x)\ge p^{n-1}-i\}$, so $I_n^{(0)}=K_{n-1,1}$ and $I_n^{(n)}=I_n$. For $1\le i\le n$ the map
$$\sigma_{n,i}\colon I_n^{(i)}/I_n^{(i-1)}\hookrightarrow F^{n-1}_*\big(B/d\big),\qquad x\mapsto z^{p^{n-1}}/d^{\,p^{n-1}-i}\bmod d,$$
is well defined, injective and $A$-linear. Its image lies in the image $\mathcal N_{pi}$ of $N_{pi}/p=\{y:y^p\in d^{pi}B\}$ in $B/d$, which under the de Rham comparison lies in $H_{pi}=\operatorname{Fil}^{pi}_{\rm Hod}D_{\rm cris}$.

*Proof sketch.* A change of lift $z\mapsto z+dz'$ changes $z^{p^{n-1}}$ by $d^{p^{n-1}}B$; the kernel is $\operatorname{ord}_{n-1}\ge p^{n-1}-i+1$; $y=z^{p^{n-1}}/d^{p^{n-1}-i}$ satisfies $y^p\in d^{pi}B$ because $x\in K_{n,1}$. $\square$

So $\operatorname{gr}_n$ is a successive extension of at most $\min(n,2g-1)$ pieces (Q2, 2.1), the $i$-th a Frobenius twist of a submodule of Hodge–Tate cohomology of Hodge level $pi$: these are the weights $L_1,\dots,L_n$, $H^0(L_i\otimes\mathbf F_p)=H_{pi}$, of Prop. 9.2.

## 1.3 Conjecture (comparison with the weight filtration of Prop. 9.2)

Under $\operatorname{gr}_n\hookrightarrow H^0(Q_n\otimes^L\mathbf F_p)$ (§9.5) the symbol filtration is induced by the weight filtration (8), step $i$ corresponding to the final segment $L_1,\dots,L_i$, and $\sigma_{n,i}$ is the induced map to $H^0(L_i\otimes^L\mathbf F_p)=H_{pi}$. The infinite tail $L_n,L_{n+1},\dots$ and $D_{\rm cris}[-2]$ contribute nothing to $\operatorname{gr}_n$, and $L_i$ contributes nothing for $i>2g-1$.

## 1.4 Conjecture (Sen congruence)

**Update 2026-12-08: proved for all $n$ and all $G$.** The reduction of the proof thread (Q1-proofs, Lemmas 5.1–5.2, branch `claude/project-thread-5zbz4q`) is completed in [Q1-sen-homogeneity.md](Q1-sen-homogeneity.md): the generators $\delta^k(F_i/E)$ of the envelope are homogeneous for the $\mathbf Z/p$-grading by $u$-degree, for every $k$.

$B$ has a $\mathbf Z/p$-grading with $d$ in degree $1$, $A$ in degree $0$ and $\operatorname{gr}^{\rm conj}_j$ in degree $-j$ (the Sen operator of [BL, 3.5.11], as in the proof of Prop. 9.1). Consequently the symbol $\sigma_{n,i}(x)$ has conjugate components only in degrees
$$j\equiv-i\pmod p .$$
**Evidence.** For monomials of $\mu^g$: $\operatorname{ord}_{n-1}(x^\lambda)=\sum_i\beta(M_i')=p\sum_ia_i+\sum_i(r_i+1)$ and the symbol is $\pm x^\rho\prod_i\bar w_i^{\,r_i+1}$, of conjugate degree $j=\sum(r_i+1)\equiv\operatorname{ord}_{n-1}=p^{n-1}-i$. Enumeration (`scripts/symbol_degrees.py`): the pairs $(i,j)$ that occur are $(1,p-1),(2,p-2),(3,p-3)$ and $(2,2p-2),(3,2p-3)$ for $p\in\{3,5,7\}$, $g\in\{2,3\}$; always $i+j\in\{p,2p\}$.

## 1.5 Theorem/Conjecture (dimension one)

Let $g=1$, $G$ of height $h$, $q=p^h$, and let $\mathfrak p\subset A$ be the ideal of $pT_pG_k\subset T_pG_k$ (so $\mathfrak p=(x^{1/q})$ in the coordinates of (7)). Then for $n\ge2$ only $i=1$ occurs and
$$\sigma_{n,1}\colon\operatorname{gr}_n\ \xrightarrow{\ \sim\ }\ F^{n-1}_*\Big(\operatorname{Ann}_A(\mathfrak p^{\,p-1})\otimes_A\Gamma^{p-1}_A(\omega\otimes A)\Big),$$
an invertible module over $A/F^{-(n-1)}(\mathfrak p^{p-1})=A/(x^{(p-1)/(qp^{n-1})})$; and $\operatorname{gr}_1=0$.

**Proved** for $\mu_{p^\infty}$ and for the law $[p](Y)=pY+Y^q$ by the existing notes: for $\lambda\in[c_n,c_{n-1})$ the leading term of $(x^\lambda)^{p^{n-1}}$ is $\pm x^{\rho}\bar w^{\,q-1}$ at order $p^{n-1}-1$ with $\rho\in[1/q,p/q)$, and $\bar w^{\,p}=-x^{p/q}$ gives $\pm x^{\rho+1-p/q}\bar w^{\,p-1}$, $\rho+1-p/q\in[1-(p-1)/q,1)$. **Conjecture:** the same for every one-dimensional $G$ over unramified $K$. The height enters only through $\mathfrak p$; the cotangent complex enters through $\Gamma^{p-1}(\omega)$.

## 1.6 Conjecture (first-order symbols are truncated powers), $g\ge2$

The leading conjugate component of $\sigma_{n,i}(x)$ lies in $A\otimes T^j(\omega)\subset\Gamma^j_A(\omega\otimes A)$ with $j=kp-i\le g(p-1)$, $k\ge1$.

**Proved for monomials of $\mu^g$:** the symbol of $x^\lambda$ is $\pm x^\rho\prod_i\bar w_i^{\nu_i}$ with $\nu\in\{0,\dots,p-1\}^g$, $\rho=\operatorname{frac}(p^{n-1}\lambda)$, subject to $\sum_i\beta(\nu_i+\lfloor p\rho_i\rfloor)\ge pi$. Monomials with the same $(\rho,\nu)$ are congruent modulo $I_n^{(i-1)}$; these are the binomial relations $x^\mu(x_1^{(p-1)/p^k}-x_2^{(p-1)/p^k})$ of the earlier notes.

**Not covered:** non-monomial classes, whose symbols are second-order terms. They exist: for $(p,N)=(3,3)$, $n=4$, the classes of level $3$ have $\rho=0$ and no monomial symbol satisfies the constraint, yet $\dim\operatorname{gr}^{(i)}=3,5,4$ for $i=1,2,3$.

## Log

* **Refuted.** "$\operatorname{im}\sigma_{n,i}$ is independent of $n$ in the range $n\ge2g-1$": at twisted level $0$ the dimensions are $(2,0,0)$ for $(p,N,n)=(3,2,3)$ and $(3,5,4)$ for $(3,3,4)$.
* **Remark.** Membership in $H_{pi}$ is not sharp: for monomials the sharp condition is $\sum_i\beta(\nu_i+\lfloor p\rho_i\rfloor)\ge pi$, while $H_{pi}$ only requires $p|\nu|+\sum_i\lfloor p\rho_i\rfloor\ge pi$.
