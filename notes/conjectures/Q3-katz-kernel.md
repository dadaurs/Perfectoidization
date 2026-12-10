# Q3. Seeing the kernel of the Katz map directly when $\dim G\ge2$

Status: **3.1–3.3 are proved, with full proofs in [Q3-proofs](Q3-proofs.md) (2026-12-08); 3.4 is open (partial results there); 3.5 is proved for infinitely many $n$ (all $n$ open).** $G=\mu_{p^\infty}^g$ over $\mathbf Z_p$, notation of [Q4](Q4-mod-p-fibre.md): $P$, $A=P/(x)$, $\iota_a$, $\operatorname{ord}_a$, $w$. $J=\ker\rho$, $\bar J=J/pJ\subset M\subset A$, $\mathfrak m\subset A$ the augmentation ideal, $T=\mathbf Z_p^g$.

The mechanism: for $g=1$ the Tate module is a single line and $J=0$. For $g\ge2$ the complement of a hyperplane $\{a\cdot t\in p\mathbf Z_p\}$ in $T$ is a tower over the *perfectoid* base $\mathbf Z_p^{\rm cyc}$, where every class of the mod $p$ fibre lifts to the kernel; multiplying by a function vanishing on the hyperplane glues such a kernel element to $0$.

## 3.1 Proposition (upper bound)

$J=\bigcap_{a\in\mathbf P^{g-1}(\mathbf Z_p)}\ker\big(\iota_a^*\colon R(\mu^g)\to R(\mu)\big)$. Consequently
$$\bar J\subseteq\mathcal R:=\bigcap_a\ker(\bar\iota_a^*)=\{w\ge1\}/(x).$$
*Proof.* $f\in J$ iff $f$ vanishes on $T$ iff $\iota_a^*f$ vanishes on $\mathbf Z_p$ for every $a$ iff $\iota_a^*f=0$, by injectivity of the Katz map of $\mu_{p^\infty}$ (Prop. 5.1 of the paper). $\square$

## 3.2 Theorem (branch lower bound)

For a primitive linear form $a\colon\mathbf Z_p^g\to\mathbf Z_p$ put $W_a=\prod_iZ_i^{a_i/p}$, $y_a=W_a-1\in R$, $T_a=\{t:a\cdot t\in\mathbf Z_p^\times\}$, and $w_a(F)=\min\{\operatorname{ord}_t(F):t\in T_a\}$. Then
$$\bar J\ \supseteq\ \mathfrak L:=\sum_{\bar a\in\mathbf P^{g-1}(\mathbf F_p)}\bar y_a\cdot\{F\in A:\ w_a(F)>1-\tfrac1p\}.$$

*Proof sketch.* Take $a=e_1$. (i) $C:=R/\Phi_p(Z_1^{1/p})\cong\mathbf Z_p^{\rm cyc}\widehat\otimes R(\mu^{g-1})$, since $\mathbf Z_p[Z^{1/p^n}]/\Phi_p(Z^{1/p})=\mathbf Z_p[\zeta_{p^n}]$. It is semiperfectoid, so $C\to C_{\rm perfd}$ is surjective with $p$-saturated kernel $J_C$, and $J_C/pJ_C=\ker(C/p\to C_{\rm perfd}/p)$. (ii) The geometric points of $C$ are $T_a$, and as in Prop. 10.1, $\bar F\in J_C/p$ iff $v_p(F(t))\ge1$ on $T_a$ with constant residue of $F(t)/p$. Along a line this reads $\operatorname{ord}_t\bar F\ge1-1/p$ with the coefficient of $y^{1-1/p}$ independent of $t$; as $C/p=A/(x_1^{(p-1)/p})$, this is the image of $\{w_a>1-1/p\}$. (iii) If $\tilde\jmath\in R$ maps into $J_C$, then $y_a\tilde\jmath$ vanishes on $T_a$ (through $\tilde\jmath$) and on $T\smallsetminus T_a$ (through $y_a$), so $y_a\tilde\jmath\in J$. Its reduction is $\bar y_a\bar{\tilde\jmath}$, well defined because $\bar y_a\cdot x_1^{(p-1)/p}=0$. $\square$

**Corollary 3.2.1.** For $g=2$ every monomial $x^\lambda$ with $|\lambda|>1$ lies in $\bar J$. In particular $J\ne0$, and the socle classes $s_r=\prod_ix_i^{1-p^{-r}}$ of Prop. 11.1 lie in $\bar J$ for **every** $r\ge1$. For $g=1$ the same construction gives $x^{1/p}\cdot(x^{>1-1/p})=0$.

*Proof.* If $\lambda_1\ge1/p$, take $F=x_1^{\lambda_1-1/p}x_2^{\lambda_2}$, $w_{e_1}(F)=|\lambda|-1/p$. $\square$

**Corollary 3.2.2.** $\bar J\not\subseteq I_1$: with $F=\prod_{b\in\mathbf P^1(\mathbf Z/p^k),\,a\cdot b\ne0}\ell_b(x^{1/p^{k+c}})$ one has $\deg F=p^{-c}$ and $w_a(F)\ge(2p-1+(k-1)(p-1))/p^{c+1}$, so $\bar y_aF\in\bar J$ has degree $1/p+1/p^c<1$ for $k\gg0$, while $I_1=\mathfrak a^p\subseteq\mathfrak m^{\ge1}$. Hence $\operatorname{gr}^J_n\ne0$ for some $n\ge2$.

**Checked** (`scripts/branch_kernel.py`, `kernel_stages.py`, with $F$ restricted to level $N$): $\mathfrak L_N\subseteq\mathcal R$ always; $\dim\mathfrak L_N=1,39,384$ for $(p,N)=(3,1),(3,2),(5,2)$. For $(3,2)$: $\dim\mathfrak L_2\cap I_1=25$, $\dim\mathfrak L_2\cap I_2=39$, so $\operatorname{gr}_2^J$ has dimension $\ge14$ at level 2. For $(5,2)$: $\dim\mathfrak L_2\cap I_n=246,381,384$ for $n=1,2,3$ (against $\dim I_n\cap V_2=250,435,462$), so $\operatorname{gr}_2^J$ and $\operatorname{gr}_3^J$ are both nonzero. In both cases $\mathfrak L_N\cap I_1$ has codimension $p-1$ in $I_1\cap V_N$, the degree-one generators $x^{\nu/p}$.

## 3.3 Proposition (dichotomy on the first diagonal)

$I_1/\mathfrak mI_1$ has basis $x^{\nu/p}$, $\nu\in\{0,\dots,p-1\}^g$, $|\nu|=p$; as a $GL_g(\mathbf F_p)$-module it is the truncated symmetric power $T^p(\mathbf F_p^g)$, which is irreducible. By 3.2.1 (and its analogue for $g\ge3$) $\mathfrak mI_1\subseteq\bar J$, and $\beta$ is $GL_g(\mathbf Z_p)$-equivariant. Hence exactly one of the following holds:

* (a) $I_1\subseteq\bar J$, i.e. $\operatorname{gr}_1^\beta=0$;
* (b) $\bar J\cap I_1=\mathfrak mI_1$ and $\operatorname{gr}_1^\beta\cong T^p(\mathbf F_p^g)$ (for $g=2$: $\operatorname{Sym}^{p-2}\otimes\det$, of dimension $p-1$).

For $g=2$, (a) holds iff $x_1^{(p-1)/p}x_2^{1/p}\in\bar J$ iff the function $t\mapsto\mathbf 1_{p\mathbf Z_p}(t_1)(\zeta_p^{t_2}-1)$ lies in $\rho(R)$. This is the question left open after Prop. 11.1 of the paper.

## 3.4 Conjecture (the reduced kernel is the strict line ideal)

$$\bar J=\mathcal R^+:=\{f\in P:\ w(f)>1\}\big/(x).$$
In particular alternative (b) of 3.3 holds, and $\mathcal R/\bar J$ is the space of "order exactly one" symbols.

**Evidence.** (i) $\mathfrak L\subseteq\mathcal R^+\subseteq\mathcal R$ (direct). (ii) $\dim\mathcal R^+\cap V_N=1,39,384$ for $(p,N)=(3,1),(3,2),(5,2)$ (`scripts/strict_radon.py`), equal to $\dim\mathfrak L_N$: at these levels the proved lower bound already fills $\mathcal R^+$. (iii) For $p=2$, $N=3,4$: $\dim\mathfrak L_N=27,143<30,150=\dim\mathcal R^+_N$; the deeper branches $\{v_p(a\cdot t)=r\}$, $r\ge1$, and $F$ of level $>N$ are not yet included in $\mathfrak L_N$. (iv) No monomial of degree exactly $1$ lies in $\mathfrak L_N$ in any computed case.

**What a proof needs.** ($\supseteq$) Show $\mathcal R^+$ is generated by the branch ideals of all depths $r\ge0$; with Conjecture 4.4 of Q4 this is a statement about the products $\mathbb G_k$. ($\subseteq$) For $j\in J$ with a lift $\tilde\jmath\in\mathbf Z_p\langle Z_i^{1/p^\infty}\rangle$, $\iota_a^*\tilde\jmath=(Z-1)h_a$; show that $a\mapsto h_a(1)\bmod p$ is linear in $a$. The function $t=sa\mapsto s\,h_a(s)$ is the normal derivative of $\tilde\jmath$ along $T$, well defined modulo $\sum_it_i\rho(R)$; it should be compared with the Hodge–Tate map $\omega_G\otimes S\to S\{1\}$. **This half has no numerical support yet** and is the riskier one.

**Update 2026-12-08.** See [Q3-carry-sum.md](Q3-carry-sum.md): $F_A(\bar J)=\bar J\cap\{w>1\}$ is proved there, so this half is equivalent to $F_A(\bar J)=\bar J$ (and to $[p]^*J=J$). It is still open, and classes with nonlinear symbol lift to the mod $p^n$ Radon kernel for the $n$ computed, so it may fail.

## 3.5 Conjecture (every stage sees the kernel)

For $g\ge2$, $\operatorname{gr}_n^J\ne0$ for every $n\ge1$; for $g=1$, $\operatorname{gr}_n^J=0$ for all $n$. Known, granting 3.2: $n=1$ (Prop. 11.1, 3.2.1); $n=2$ for $p=3,5$ and $n=3$ for $p=5$ (computations above). The elements of 3.2.2 with $c\to\infty$ are the candidates for large $n$.

## Log

* **Blocked.** Deciding 3.3(a)/(b) by restriction to lines: all restrictions of $\mathbf 1_{p\mathbf Z_p}(t_1)(\zeta_p^{t_2}-1)$ to lines lie in $\rho(R(\mu))$, so lines give no obstruction.
* **Blocked.** Conditional expectation $R\to A_N$ (restriction of coefficients) does not commute with $\rho$ on $J$ (Haar averages are unbounded), so finite-level truncation cannot decide membership in $\rho(R)$.
* **Remark.** $J=(J_{\mathcal O_{\mathbf C_p}})^{G_{\mathbf Q_p}}$ and $S/\rho(R)$ is, up to bounded torsion, $H^1(G_{\mathbf Q_p},J_{\mathcal O_{\mathbf C_p}})$. For $g=1$ the module $J_{\mathcal O_{\mathbf C_p}}\ne0$ has no invariants under any open subgroup.
* **2026-12-08 ([Q3-proofs](Q3-proofs.md)).** 3.2 proved (input: [BS, Thm. 7.4] and Ishizuka's description $C_{\rm perfd}=(C^{\rm rc})^\wedge$). Socle classes $s_r\in\bar J$ for all $r\ge1$ except $(g,p,r)=(2,2,1)$. 3.3 proved, with an elementary irreducibility proof. Axis lemma: $\bar J\not\subseteq I_c$ for all $c$. Strict symbol of $j\in J$ is the floor sum $\sum c_\gamma\lfloor t\cdot\tilde\gamma\rfloor$, linear under moderate decay. $\beta(x_1^{(p-1)/p}x_2^{1/p})$ is divisible by $p$ (computed), so (a)/(b) is not decided modulo $p^2$.
