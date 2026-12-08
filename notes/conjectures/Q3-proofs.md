# Q3 proofs: the reduced Katz kernel of $\mu_{p^\infty}^g$

Companion to [Q3](Q3-katz-kernel.md). Notation of [Q4](Q4-mod-p-fibre.md) and of [the Katz note](../katz-injectivity-check.md).

## Status

| Item of Q3 | Status here |
|---|---|
| 3.2 branch lower bound | **Proved** (Theorem 1.4). Input: Bhatt–Scholze surjectivity and Ishizuka's root-closure description of $C_{\rm perfd}$. |
| 3.2.1 monomials, socle classes, $J\ne0$ iff $g\ge2$ | **Proved** (Corollary 2.1), for every $p$ and $g\ge2$. |
| 3.2.2 $\bar J\not\subseteq I_1$ | **Proved** (Proposition 4.3, $c=1$); no chart input needed for $I_1$. |
| 3.3 dichotomy on $I_1$ | **Proved** (Theorem 3.3), with an elementary proof that $T^p(\mathbf F_p^g)$ is irreducible. Which alternative holds is **open**. |
| 3.4 $\bar J=\mathcal R^+$ | **Open; not decidable by the present methods** (§7). Proved: $\bar J\cap\mathcal R^+=F_A(\bar J)$ ([carry-sum note](Q3-carry-sum.md), checked here), so 3.4 $\iff[p]^*J=J\iff$ the strict symbols vanish exactly on $J$. All kernel elements constructed so far lie in $\ker[p]^*$, so they cannot test it. The obstruction to (a) is invisible modulo $p^2$ (§6). |
| 3.5 $\operatorname{gr}^J_n\ne0$ | **Partial.** $\bar J\not\subseteq I_c$ for every $c$ (Proposition 4.3), so $\operatorname{gr}^J_n\ne0$ for infinitely many $n$; uses the chart description (C1)–(C2). The exact stage of the elements used is open. |

## 0. Setting

$G=\mu_{p^\infty}^g$ over $\mathbf Z_p$, $g\ge1$, any prime $p$. Then $R=\mathbf Z_p\langle Z_1^{1/p^\infty},\dots,Z_g^{1/p^\infty}\rangle/(Z_i-1)$ is the $p$-completion of $A_\infty=\operatorname{colim}_NA_N$, $A_N=\mathbf Z_p[Z_i^{1/p^N}]/(Z_i-1)$, and $A=R/p=\mathbf F_p[x_i^{1/p^\infty}]/(x_i)$ with $x_i^{1/p^n}=Z_i^{1/p^n}-1$. Fix a compatible system $(\varepsilon_n)$ of primitive $p^n$-th roots of unity, $\zeta_p=\varepsilon_1$, and identify $T=\mathbf Z_p^g$, so that $\rho(Z_i^{k/p^n})(t)=\varepsilon_n^{kt_i}$. We write $f(t)=\rho(f)(t)$. $J=\ker\rho$ is $p$-saturated (Lemma 1.1 of the paper), so $J/pJ$ is identified with its image $\bar J\subset A$.

For $t\in\mathbf Z_p^g$ let $\iota_t^*\colon A_N\to A_N(\mu)$, $Z_i^{k/p^N}\mapsto Z^{kt_i/p^N}$; then $f(st)=(\iota_t^*f)(s)$ for $s\in\mathbf Z_p=T(\mu)$. On $A(\mu)=\mathbf F_p[y^{1/p^\infty}]/(y)$ let $\operatorname{ord}\in[0,1)\cup\{\infty\}$ be the least exponent. For a primitive linear form $a$ (a vector $a\in\mathbf Z_p^g\smallsetminus p\mathbf Z_p^g$, $t\mapsto a\cdot t$) put
$$T_a=\{t:\ a\cdot t\in\mathbf Z_p^\times\},\qquad w_a(F)=\inf_{t\in T_a}\operatorname{ord}(\iota_t^*F)\quad(F\in A),$$
$$W_a=\prod_iZ_i^{\bar a_i/p},\qquad y_a=W_a-1,\qquad \Phi_a=\Phi_p(W_a)=\sum_{j=0}^{p-1}W_a^j ,$$
where $\bar a_i\in\{0,\dots,p-1\}$ reduces $a_i$. Since $Z_i^{1/p}$ has order $p$ in $R$, these depend only on $a\bmod p$, and $\bar y_a=\prod_i(1+x_i^{1/p})^{\bar a_i}-1$. One has
$$\rho(W_a)(t)=\zeta_p^{a\cdot t},\qquad \rho(\Phi_a)=p\cdot\mathbf 1_{T\smallsetminus T_a},\qquad y_a\Phi_a=W_a^p-1=0 .\tag{0.1}$$
Every point of $T_a$ is primitive. $\operatorname{GL}_g(\mathbf Z_p)$ acts on $T$, hence on $R$ by $\gamma^*Z_i^\lambda=\prod_jZ_j^{\gamma_{ij}\lambda}$, compatibly with $\rho$; it preserves $J$, $M$, the $I_n$ and $\mathfrak a=(x_i^{1/p})$, and moves $(a,T_a,w_a,y_a)$ to $(a\gamma,T_{a\gamma},w_{a\gamma},y_{a\gamma})$. As every primitive $a$ extends to a basis, statements about one $a$ reduce to $a=e_1$.

## 1. The branch lower bound (Q3, 3.2)

Fix $a=e_1$ and put $\Phi=\Phi_{e_1}=\Phi_p(Z_1^{1/p})$, $\bar y=\bar y_{e_1}=x_1^{1/p}$, and $C=(R/\Phi R)^\wedge_p$.

**Lemma 1.1.** (i) $R\to C$ is surjective and $C/pC=A/\bar y^{\,p-1}A=A/x_1^{(p-1)/p}A$.
(ii) $C$ is $p$-torsion-free, classically $p$-complete, and isomorphic to $\big(\mathbf Z_p[\zeta_{p^\infty}]\otimes_{\mathbf Z_p}A_\infty(\mu^{g-1})\big)^\wedge_p$; in particular $C$ is semiperfectoid.
(iii) For $t\in T_a$, evaluation at $t$ factors through a continuous ring map $\operatorname{ev}_t\colon C\to\mathcal O_{\mathbf C_p}$.

*Proof.* Put $X_i=Z_i^{1/p^N}$. Then $\Phi=\Phi_p(X_1^{p^{N-1}})=\Phi_{p^N}(X_1)$ divides $X_1^{p^N}-1$, so
$$C_N:=A_N/\Phi A_N=\mathbf Z_p[X_1]/(\Phi_{p^N}(X_1))\otimes\mathbf Z_p[X_2,\dots]/(X_i^{p^N}-1)=\mathbf Z_p[\zeta_{p^N}]\otimes A_N(\mu^{g-1}),$$
a finite free $\mathbf Z_p$-module, and the transition maps are the injections $\zeta_{p^N}\mapsto\zeta_{p^{N+1}}^p$ on the first factor. Hence $A_\infty/\Phi A_\infty=\operatorname{colim}C_N=\mathbf Z_p[\zeta_{p^\infty}]\otimes A_\infty(\mu^{g-1})$ is $p$-torsion-free. Since $R/p^n=A_\infty/p^n$, $C=\lim_nA_\infty/(\Phi,p^n)$ is the classical completion of this torsion-free module, hence torsion-free and complete [Stacks, 05GG], and $C/pC=A/\bar\Phi A$ with $\bar\Phi=\Phi_p(1+x_1^{1/p})=x_1^{(p-1)/p}$ in characteristic $p$. The maps $R/p^n\to A_\infty/(\Phi,p^n)$ are surjective with surjective transition maps on kernels, so $R\to C$ is surjective. The perfectoid ring $\mathbf Z_p^{\rm cyc}\langle Z_2^{1/p^\infty},\dots,Z_g^{1/p^\infty}\rangle$ maps onto $C$ (surjective modulo $p$, both sides complete), so $C$ is semiperfectoid. (iii) $\operatorname{ev}_t\colon R\to\mathcal O_{\mathbf C_p}$ is continuous and kills $\Phi$ by (0.1). $\square$

**Lemma 1.2 (line estimate).** Let $G\in A_N$ with $G(0)=0$ and let $t\in\mathbf Z_p^g$ be primitive. If $\operatorname{ord}(\iota_t^*\bar G)>1-\frac1p$, then $v_p(G(st))>1$ for every $s\in\mathbf Z_p$.

*Proof.* Put $H=\iota_t^*G\in A_N(\mu)$ and $m=p^N-p^{N-1}$. Write $\bar H=\sum_{k>m}d_kx^{k/p^N}$ and $H=H_0+pH_1$ with $H_0=\sum_{k>m}[d_k](Z^{1/p^N}-1)^k$. Then $H_1(0)=H(0)/p=0$. At $s$ with $\varepsilon_N^s$ of exact order $p^r$, $1\le r\le N$, one has $v_p(\varepsilon_N^s-1)=1/(p^{r-1}(p-1))\ge1/m$, so $v_p(H_0(s))\ge(m+1)/m>1$; and $H_1(s)\equiv H_1(0)=0$ modulo $(\varepsilon_N^s-1)$, so $v_p(pH_1(s))>1$. At $s\in p^N\mathbf Z_p$, $H(s)=H(0)=0$. $\square$

**Lemma 1.3 (lifting on the branch).** Let $F\in A$ with $w_{e_1}(F)>1-\frac1p$. There is $c\in C$ with $c\equiv F$ in $C/pC$ and $\operatorname{ev}_t(c)=0$ for every $t\in T_{e_1}$.

*Proof.* $\operatorname{ord}>0$ on one line forces augmentation $0$, so a lift $\tilde F\in A_N$ has $\tilde F(0)\in p\mathbf Z_p$. Put $G=\tilde F-\tilde F(0)$; then $\bar G=F$, $G(0)=0$, and $v_p(G(t))>1$ on $T_{e_1}$ by Lemma 1.2. Let $z$ be the image of $G/p$ in $C_N[1/p]$. The algebra $C_N[1/p]$ is a finite product of fields whose $\overline{\mathbf Q}_p$-points are the points of $T_{e_1}/p^N$, the normalisation $C_N^\nu=\{u:\operatorname{ev}_t(u)\in\mathcal O\ \forall t\}$ satisfies $p^bC_N^\nu\subseteq C_N$ for some $b$, and $\delta=\min_tv_p(\operatorname{ev}_t(z))>0$ (finitely many $t$). For $p^\ell\delta\ge b$ we get $z^{p^\ell}\in p^bC_N^\nu\subseteq C_N$. So the image of $z$ in $C[1/p]$ lies in the $p$-root closure
$$C^{\rm rc}=\{u\in C[1/p]:\ u^{p^\ell}\in C\text{ for some }\ell\}.$$
By Ishizuka [Ish, Cor. 5.9] (for $C$ $p$-torsion-free, classically complete and semiperfectoid), $C_{\rm perfd}\cong(C^{\rm rc})^\wedge_p$ as $C$-algebras, and by [BS, Thm. 7.4] $C\to C_{\rm perfd}$ is surjective. Choose $c_1\in C$ with the same image as $z$ in $(C^{\rm rc})^\wedge$. Then $z-c_1\in\ker\big(C^{\rm rc}\to(C^{\rm rc})^\wedge\big)=\bigcap_np^nC^{\rm rc}$. Each $\operatorname{ev}_t$ extends to $C^{\rm rc}\to\mathcal O_{\mathbf C_p}$ (if $u^{p^\ell}\in C$ then $\operatorname{ev}_t(u)$ is integral), so $\operatorname{ev}_t(z-c_1)\in\bigcap_np^n\mathcal O_{\mathbf C_p}=0$. Put $c=G-pc_1$. $\square$

**Theorem 1.4 (branch lower bound).** For every primitive $a$,
$$\bar y_a\cdot\{F\in A:\ w_a(F)>1-\tfrac1p\}\ \subseteq\ \bar J .$$
Hence $\bar J\supseteq\mathfrak L:=\sum_{\bar a\in\mathbf P^{g-1}(\mathbf F_p)}\bar y_a\{w_a>1-\frac1p\}$.

*Proof.* Reduce to $a=e_1$. Take $c$ from Lemma 1.3 and lift it to $\tilde c\in R$ (Lemma 1.1(i)). By (0.1), $\rho(y_{e_1}\tilde c)(t)=(\zeta_p^{t_1}-1)\operatorname{ev}_t(\tilde c)$ vanishes for $t\notin T_{e_1}$ through the first factor and for $t\in T_{e_1}$ through the second. So $y_{e_1}\tilde c\in J$. Its reduction is $\bar y\,\bar{\tilde c}$, and $\bar{\tilde c}-F\in\ker(A\to C/p)=\bar y^{\,p-1}A$, which $\bar y$ kills since $\bar y^{\,p}=0$. $\square$

*Remark.* For $g=1$ the theorem is empty: $\bar y\cdot x^{>1-1/p}=0$, consistent with $J=0$ (Prop. 5.1 of the paper).

## 2. Corollaries

**Corollary 2.1.** Let $g\ge2$.
1. If $|\lambda|>1$ and $\lambda_i\ge1/p$ for some $i$, then $x^\lambda\in\bar J$. For $g=2$ every monomial with $|\lambda|>1$ lies in $\bar J$.
2. $\mathfrak mI_1\subseteq\bar J$, where $I_1=\mathfrak a^p$ and $\mathfrak m=(x_i^{1/p^\infty})$.
3. The socle classes $s_r=\prod_ix_i^{1-p^{-r}}$ of Prop. 11.1 lie in $\bar J$ for **every** $r\ge1$, except $(g,p,r)=(2,2,1)$, where $s_1=x_1^{1/2}x_2^{1/2}$ generates $I_1/\mathfrak mI_1$ and lies in $\bar J$ iff alternative (a) of Theorem 3.3 holds.
4. $J\ne0$ if and only if $g\ge2$.

*Proof.* (1) With $a=e_i$, $\bar y_a=x_i^{1/p}$; put $F=x^{\lambda-e_i/p}$. For $t\in T_{e_i}$, $\operatorname{ord}\iota_t^*(x_j^\mu)=\mu p^{v_p(t_j)}$ (or the restriction vanishes), so $\operatorname{ord}\iota_t^*F\ge|\lambda|-\frac1p>1-\frac1p$. For $g=2$, $|\lambda|>1$ forces $\max\lambda_i>1/2\ge1/p$. (2) $\mathfrak mI_1$ is spanned by monomials $x^\lambda$ with $\lambda\ge\nu/p$, $|\nu|=p$, $\lambda\ne\nu/p$; then $|\lambda|>1$ and $\lambda_i\ge1/p$ whenever $\nu_i\ge1$. (3) $|s_r|=g(1-p^{-r})>1$ except in the listed case, and $1-p^{-r}\ge1/p$. (4) For $g\ge2$, $x_1^{1-p^{-2}}x_2^{1-p^{-2}}\in\bar J$ is nonzero, so $J\ne pJ$. For $g=1$ use Prop. 5.1 of the paper. $\square$

Item 4 reproves Example 5.3 / Cor. 8.2 of the paper for $\mu^g$ without the cotangent-complex argument, and item 3 removes the "$r\gg0$" of Prop. 11.1.

**Remark 2.2 (passing to larger $g$).** Let $\pi\colon\mu^g\to\mu^2$ be a coordinate projection and $s$ the corresponding section. Then $\pi^*$ maps $J(\mu^2)$ into $J(\mu^g)$ and $I_n(\mu^2)$ into $I_n(\mu^g)$, and $s^*\pi^*=\mathrm{id}$. So an element of $\bar J(\mu^2)\smallsetminus I_c(\mu^2)$ gives one of $\bar J(\mu^g)\smallsetminus I_c(\mu^g)$, and every result of §4 holds for all $g\ge2$.

## 3. The dichotomy on the first diagonal (Q3, 3.3)

Let $V=\mathbf F_p^g$ with basis $u_1,\dots,u_g$, and let $T^p(V)$ be the degree-$p$ part of $\mathbf F_p[u_1,\dots,u_g]/(u_1^p,\dots,u_g^p)$; the ideal $(u_i^p)$ is $\operatorname{GL}(V)$-stable because $(\sum_j\gamma_{ij}u_j)^p=\sum_j\gamma_{ij}u_j^p$.

**Lemma 3.1.** $u_i\mapsto x_i^{1/p}$ induces an isomorphism $T^p(V)\cong I_1/\mathfrak mI_1$, under which $\gamma\in\operatorname{GL}_g(\mathbf Z_p)$ acts through $\bar\gamma\in\operatorname{GL}_g(\mathbf F_p)$ by linear substitution.

*Proof.* $I_1=\mathfrak a^p$ is a monomial ideal with minimal monomials $x^{\nu/p}$, $\nu\in\{0,\dots,p-1\}^g$, $|\nu|=p$ (Prop. 2.1 of the graded-pieces note), and $\mathfrak mI_1$ is spanned by the non-minimal monomials of $I_1$; this gives the basis. Next $\gamma^*x_i^{1/p}=\prod_j(1+x_j^{1/p})^{\gamma_{ij}}-1\equiv\sum_j\bar\gamma_{ij}x_j^{1/p}\pmod{\mathfrak a^2}$, and in $\gamma^*x^{\nu/p}=\prod_i(\gamma^*x_i^{1/p})^{\nu_i}$ every term containing a factor from $\mathfrak a^2$ lies in $\mathfrak a^{p+1}\subseteq\mathfrak mI_1$. Monomials with an exponent $\ge p$ vanish in $A$ since $x_j=0$. $\square$

**Proposition 3.2.** For $g\ge2$, $T^p(V)$ is an irreducible $\operatorname{GL}_g(\mathbf F_p)$-module.

*Proof.* For $i\ne j$ and $c\in\mathbf F_p$ let $x_{ij}(c)$ be the transvection $u_j\mapsto u_j+cu_i$. On monomials,
$$x_{ij}(c)\,u^\nu=\sum_{k=0}^{\nu_j}c^k\,E^{(k)}_{ij}u^\nu,\qquad E^{(k)}_{ij}u^\nu=\tbinom{\nu_j}{k}u^{\nu+k(e_i-e_j)},$$
where the right side is $0$ if $\nu_i+k\ge p$. As $\nu_j\le p-1$, the $c$-degree is $<p$, so by Vandermonde each $E^{(k)}_{ij}v$ lies in the span of $\{x_{ij}(c)v\}_{c\in\mathbf F_p}$: every submodule is stable under all $E^{(k)}_{ij}$.

*Generation.* Since $\binom{\nu_j}{k}\in\mathbf F_p^\times$ for $k\le\nu_j<p$, one can pass from any monomial of $T^p(V)$ to any other by moving one unit of exponent at a time from a coordinate where it is too large to one where it is too small, staying in $\{0,\dots,p-1\}^g$. So each monomial generates $T^p(V)$.

*A monomial in every nonzero submodule $U$.* The upper unitriangular group $N$ is a $p$-group, so $U^N\ne0$. Let $f=\sum c_\nu u^\nu\in U^N$, $f\neq0$. For $i<j$, invariance under $x_{ij}(c)$ for all $c$ gives $E^{(1)}_{ij}f=0$. Since $\nu\mapsto\nu+e_i-e_j$ is injective, the coefficient of $u^{\nu+e_i-e_j}$ in $E^{(1)}_{ij}f$ is $\nu_jc_\nu$. Hence every $\nu$ in the support satisfies: for all $i<j$, $\nu_j=0$ or $\nu_i=p-1$. With $|\nu|=p$ and $\nu_i\le p-1$ this forces $\nu=(p-1,1,0,\dots,0)$. So $f$ is a multiple of $u_1^{p-1}u_2$, which generates. $\square$

**Theorem 3.3 (dichotomy).** Let $g\ge2$. Exactly one of the following holds:
* (a) $I_1\subseteq\bar J$, i.e. $\operatorname{gr}_1^\beta=0$;
* (b) $\bar J\cap I_1=\mathfrak mI_1$, and $\operatorname{gr}_1^\beta=I_1/\mathfrak mI_1\cong T^p(\mathbf F_p^g)$, of dimension $\#\{\nu\in\{0,\dots,p-1\}^g:|\nu|=p\}$ ($=p-1$ for $g=2$).

Moreover (a) holds iff $x_1^{(p-1)/p}x_2^{1/p}\in\bar J$, iff the function $h(t)=\mathbf 1_{p\mathbf Z_p}(t_1)\,(\zeta_p^{t_2}-1)$ lies in $\rho(R)$.

*Proof.* $\mathfrak mI_1\subseteq\bar J\cap I_1\subseteq I_1$ by Corollary 2.1(2), and $(\bar J\cap I_1)/\mathfrak mI_1$ is stable under $\operatorname{GL}_g(\mathbf Z_p)$. By Lemma 3.1 and Proposition 3.2 it is $0$ or everything. As $I_0=0$, $\operatorname{gr}_1^\beta=\beta(I_1)\cong I_1/(\bar J\cap I_1)$. For the criterion, $x_1^{(p-1)/p}x_2^{1/p}$ is a nonzero element of the irreducible quotient, and it is the reduction of $f_0=\Phi_p(Z_1^{1/p})(Z_2^{1/p}-1)$ with $\rho(f_0)=p\,h$. By (13), $\bar f_0\in\bar J$ iff $\beta(\bar f_0)=[h]$ vanishes in $S/\rho(R)$. $\square$

**Remark 3.4 (gluing form of the question).** Put $C'=R/(Z_1^{1/p}-1)\cong R$ (coordinates $Z_1'=Z_1^{1/p}$; its points form $H=\{t_1\in p\mathbf Z_p\}$). Since $\mathbf Z_p[W]/(W^p-1)=\mathbf Z_p\times_{\mathbf F_p}\mathbf Z_p[\zeta_p]$ and $R$ is flat over it, $R=C'\times_{A'}C$ with $A'=A/x_1^{1/p}$. Thus (a) holds iff there is $g\in R$ vanishing on $T_{e_1}$ whose image in $C'\cong R$ is $-(Z_2^{1/p}-1)$ modulo $J(C')$, i.e. iff $x_2^{1/p}\in\mathcal J_C+\bar J'$ in $A'$, where $\mathcal J_C$ is the image of $\ker(C\to C_{\rm perfd})$ in $C/y\,C=A'$ and $\bar J'$ is $\bar J$ in the primed coordinates. By Lemma 1.3, $\mathcal J_C$ contains the image of $\{w_{e_1}>1-\frac1p\}$.

## 4. Unbounded stages (toward Q3, 3.5)

This section uses the chart description (C1)–(C2) of the Katz note (§3) through Lemma 1.1 of the graded-pieces note ($I_n\subseteq K_{n,1}=\{\operatorname{ord}_n\ge p^n\}$), the slot decomposition $B=\widehat\bigoplus_\rho y_\rho\,B_0^{\widehat\otimes g}$, and the order function $\beta$ of $x^M$ in $B_0$ (Prop. 3.2 there; for $p=2$, $\beta(M)=2M-1$). Only two properties of $\beta$ are used: it is strictly increasing, and $\beta(M)\ge p^k\iff M\ge p^k-p^{k-1}+1$.

**Lemma 4.1 (axis lemma).** Let $g=2$, $k\ge1$, and $x=\sum_\lambda c_\lambda x^\lambda\in A$ in the monomial basis ($\lambda\in[0,1)^2$). Then
$$\operatorname{ord}_k(x)\le\beta(\lfloor p^k\lambda_1\rfloor)\quad\text{for every }\lambda\in\operatorname{supp}(x)\text{ with }\lambda_2<p^{-k},$$
and symmetrically. In particular, if $x\in K_{k,1}$ (e.g. $x\in I_k$), every such $\lambda$ has $\lambda_1\ge c_k=1-\frac1p+\frac1{p^k}$.

*Proof.* With $z=\sum_\lambda c_\lambda\tilde x^\lambda$ (canonical lifts), $z^{p^k}=\sum_\lambda c_\lambda^{p^k}\,y_{\rho(\lambda)}\,x_1^{M_1}x_2^{M_2}$, where $p^k\lambda=M+\rho(\lambda)$, $M\in\mathbf N^2$, $\rho(\lambda)\in[0,1)^2$; this uses $(Z^{1/q}-1)^q=Z-1$ in characteristic $p$. The augmentation $\epsilon\colon B_0\to k[[u]]$ ($Z\mapsto1$, $w_j\mapsto0$) is the map of prisms attached to the origin, hence a $k[[u]]$-algebra map. Fix $\lambda^*\in\operatorname{supp}(x)$ with $\lambda^*_2<p^{-k}$ and let $\Pi=\operatorname{pr}_{\rho_1}\otimes(\epsilon\circ\operatorname{pr}_{\rho_2})\colon B\to B_0$ with $\rho=\rho(\lambda^*)$. It is $k[[u]]$-linear and continuous, so it maps $u^jB$ into $u^jB_0$. Now $\Pi(z^{p^k})=\sum c_\lambda^{p^k}x_1^{M_1}$ over $\lambda$ with $\rho(\lambda)=\rho$ and $M_2=0$. These $\lambda$ have pairwise distinct $M_1$, so the orders $\beta(M_1)$ are distinct and the $u$-order of the sum is $\min\beta(M_1)\le\beta(\lfloor p^k\lambda_1^*\rfloor)$. Hence the raw order of $z^{p^k}$ is at most this, and so is $\operatorname{ord}_k(x)$. $\square$

**Checked** (`scripts/axis_lemma_check.py`): for bases of $I_n\cap V_N$, $(p,N)=(3,2),(3,3),(5,2)$, all $n\le N+1$, no violation of the last assertion.

**Definition 4.2.** For $c\ge1$ put $K=p^c-1$, $\xi_i=x_i^{1/p^{K+c}}$, $\ell_b=(1+\xi_1)^b-1-\xi_2$ ($0\le b<p^K$), and
$$F_c=\prod_{b=0}^{p^K-1}\ell_b,\qquad j_c=x_1^{1/p}F_c\in A .$$

**Proposition 4.3.** $j_c\in\bar J$ and $j_c\notin I_c$ (for $c=1$ the second assertion needs no chart input). Consequently $\bar J\not\subseteq I_c$ for every $c$, and $\operatorname{gr}^J_n\ne0$ for infinitely many $n$, for every $g\ge2$ and every $p$.

*Proof.* *Membership.* Let $t\in T_{e_1}$ and $s=t_2/t_1$. Then $\iota_t^*\ell_b=(1+\eta)^{t_2}\big((1+\eta)^{bt_1-t_2}-1\big)$ with $\eta=y^{1/p^{K+c}}$, of $\eta$-order $p^{v_p(b-s)}$. Among $0\le b<p^K$ exactly $p^{K-j}-p^{K-j-1}$ have $v_p(b-s)=j$ for $j<K$, and one has $v_p(b-s)\ge K$, so
$$\operatorname{ord}\iota_t^*F_c\ \ge\ \frac{K(p^K-p^{K-1})+p^K}{p^{K+c}}=\frac{p+K(p-1)}{p^{c+1}}>\frac{p-1}{p}$$
because $K>p^c-\frac p{p-1}$. Theorem 1.4 gives $j_c\in\bar J$.

*Non-membership.* $P=\mathbf F_p[x_1^{1/p^\infty},x_2^{1/p^\infty}]$ is a graded domain, so the initial form of $j_c$ is $x_1^{1/p}\prod_b(\bar b\,\xi_1-\xi_2)=\pm x_1^{1/p}(\xi_2^p-\xi_1^{p-1}\xi_2)^{p^{K-1}}$. It contains the monomial $x^{\lambda^*}$, $\lambda^*=\big(\frac1p+\frac{p-1}{p^{c+1}},\,\frac1{p^{c+1}}\big)$, which has exponents $<1$ and cannot cancel against higher-degree terms, so $\lambda^*\in\operatorname{supp}(j_c)$. As $\lambda^*_2<p^{-c}$ and $\lambda^*_1<c_c$ (for $p\ge3$, $\lambda_1^*\le\frac{2p-1}{p^2}<1-\frac1p$; for $p=2$, $\frac{1}{2^{c+1}}<\frac1{2^c}$), Lemma 4.1 gives $j_c\notin K_{c,1}\supseteq I_c$. For $c=1$ directly: $I_1=\mathfrak a^p$ is a monomial ideal and $\lfloor p\lambda^*_1\rfloor+\lfloor p\lambda^*_2\rfloor=1<p$.

Finally $j_c\in\bar J\subseteq M=\bigcup_nI_n$; if $n_c$ is its stage, its class in $\operatorname{gr}^J_{n_c}$ is nonzero and $n_c>c$. Remark 2.2 gives $g\ge3$. $\square$

**Checked** (`scripts/branch_element_stage.py 3 2 1`): for $p=3$, $c=1$ (level $3$): $w_{e_1}(F_1)=21/27$ (the bound is attained), $j_1$ lies in the Radon kernel, $j_1\notin I_1$, $j_1\in I_2$. So $n_1=2$ here.

**What is missing for 3.5.** An upper bound for the stage of $j_c$ (or of other elements of $\bar J$). Monomial lower bounds for $\operatorname{ord}_k$ are useless here, since every monomial of $j_c$ is far from $K_{k,1}$ and membership of $j_c$ in $M$ comes from cancellation. Note also that for $p=3$ the whole level-$3$ branch space $\mathfrak L_3$ ($\dim 458$) lies in $I_2$ (`kernel_stages.py 3 3`: $\dim\mathfrak L_3\cap I_n=241,458,458,458$), so at $p=3$ the first element of $\bar J$ provably outside $I_2$ found so far is $j_2$, at level $10$.

## 5. The strict symbol (toward Q3, 3.4)

**5.1.** Let $\mathcal R=\{w\ge1\}/(x)$ be the mod $p$ Radon kernel. For $f\in\mathcal R$ with canonical representative $\tilde f\in P$ (exponents in $[0,1)$) and $t$ primitive, $\iota_t^*\tilde f\in y\,\mathbf F_p[[y^{1/p^\infty}]]$; put $\sigma_f(t)=[y^1]\,\iota_t^*\tilde f$, the *strict symbol*. Changing $\tilde f$ by $\sum_ix_ie_i$ changes $\sigma_f(t)$ by $\sum_it_ie_i(0)$, and $\operatorname{ord}>1$ means $\sigma=0$. Hence
$$\mathcal R^+=\{w>1\}/(x)=\{f\in\mathcal R:\ \sigma_f\text{ is the restriction of an }\mathbf F_p\text{-linear form in }t\bmod p\}.$$
Example: $\sigma(x_1^{(p-1)/p}x_2^{1/p})(t)=t_1^{p-1}t_2$, which is not linear, so Conjecture 3.4 implies alternative (b).

**Proposition 5.2 (integral formula).** Let $j=\sum_{\gamma}c_\gamma Z^{\gamma}\in J$, $\gamma\in(\mathbf Q_p/\mathbf Z_p)^g$, $c_\gamma\to0$, and let $\tilde\gamma\in[0,1)^g$ be the canonical representative. For $t\in\mathbf Z_{\ge0}^g$ primitive,
$$\sigma_{\bar j}(t)\equiv\Lambda_j(t):=\sum_\gamma c_\gamma\,\lfloor t\cdot\tilde\gamma\rfloor\pmod p .$$
The same congruence holds for any $c\in R$ whose line sums vanish modulo $p$.

*Proof.* Put $\tilde j=\sum c_\gamma Z^{\tilde\gamma}\in\mathbf Z_p\langle Z^{1/p^\infty}\rangle$. Then $\iota_t^*\tilde j=\sum_\rho Z^\rho\sum_{\{t\cdot\tilde\gamma\}=\rho}c_\gamma Z^{\lfloor t\cdot\tilde\gamma\rfloor}$, the slot decomposition over $\mathbf Z_p\langle Z\rangle$. The line sums $\sum_{t\cdot\gamma=\rho}c_\gamma$ vanish, so each slot equals $(Z-1)\sum c_\gamma(Z^{n_\gamma}-1)/(Z-1)$ with $n_\gamma=\lfloor t\cdot\tilde\gamma\rfloor$. Hence $\iota_t^*\tilde j=(Z-1)h_t$ with $h_t(1)=\Lambda_j(t)$, and modulo $p$, $\sigma_{\bar j}(t)=[y^1](y\bar h_t)=\bar h_t(0)$. Modulo $p$ only the vanishing of the line sums mod $p$ was used. $\square$

**Proposition 5.3.** For $j\in J$ and $s,t,t'\in\mathbf Z_{\ge0}^g$:
$$\Lambda_j(st)=s\Lambda_j(t),\qquad \Lambda_j(t+t')-\Lambda_j(t)-\Lambda_j(t')=\sum_\gamma c_\gamma\,\mathbf 1\big[\{t\cdot\tilde\gamma\}+\{t'\cdot\tilde\gamma\}\ge1\big].$$
*Proof.* $\lfloor su\rfloor=s\lfloor u\rfloor+\lfloor s\{u\}\rfloor$, and $\sum_\gamma c_\gamma\lfloor s\{t\cdot\tilde\gamma\}\rfloor$ regroups (bounded coefficients, unconditional convergence) into $\sum_\rho\lfloor s\tilde\rho\rfloor\cdot(\text{line sum})=0$. The second identity is $\lfloor u+v\rfloor-\lfloor u\rfloor-\lfloor v\rfloor=\lfloor\{u\}+\{v\}\rfloor$. $\square$

So 3.4 ($\subseteq$) is equivalent to the vanishing modulo $p$ of the **carry sums** on the right for all $j\in J$. By the last sentence of Proposition 5.2 these do not vanish for all $c$ with line sums $\equiv0\pmod p$ (take $x_1^{(p-1)/p}x_2^{1/p}$); exact vanishing of the line sums must enter.

**Proposition 5.4 (moderate decay).** If $j\in J$ and $|c_\gamma|\le p^{-N-1}$ for all $\gamma\notin\Gamma_N=(p^{-N}\mathbf Z/\mathbf Z)^g$, for some $N$ (equivalently $j\in A_N+p^{N+1}R$), then $\bar j\in\mathcal R^+$.

*Proof.* The terms with $\gamma\notin\Gamma_N$ contribute $0$ modulo $p^{N+1}$. With $m_N=\sum_{\gamma\in\Gamma_N}c_\gamma\tilde\gamma\in p^{-N}\mathbf Z_p^g$,
$$\sum_{\gamma\in\Gamma_N}c_\gamma\lfloor t\cdot\tilde\gamma\rfloor=t\cdot m_N-\sum_{\rho\in p^{-N}\mathbf Z/\mathbf Z}\tilde\rho\sum_{\gamma\in\Gamma_N,\,t\cdot\gamma=\rho}c_\gamma ,$$
and each inner sum equals minus the tail $\sum_{\gamma\notin\Gamma_N,\,t\cdot\gamma=\rho}c_\gamma\in p^{N+1}\mathbf Z_p$. So $\Lambda_j(t)\equiv t\cdot m_N\pmod p$. Taking $t=e_i$ shows $m_N\in\mathbf Z_p^g$, so $\Lambda_j\bmod p$ is linear. $\square$

**The precise missing step for 3.4 ($\subseteq$).** Show that $\sum_\gamma c_\gamma\mathbf 1[\tilde\gamma_1+\tilde\gamma_2\ge1]\equiv0\pmod p$ for every $c\in J(\mu^2)$, without a decay hypothesis. This is the general case: every primitive $t\in\mathbf Z^2_{\ge0}$ is a sum $u+v$ of a $\mathbf Z$-basis with nonnegative entries (Farey mediants), so by induction on $t_1+t_2$ and Proposition 5.3, $\Lambda_j\bmod p$ is linear as soon as the carry sum vanishes for all such bases $(u,v)$. For a basis, the substitution $\gamma\mapsto(u\cdot\gamma,v\cdot\gamma)$ is an automorphism of $\Gamma$ preserving $J$, and it turns the carry sum of $(u,v)$ into the displayed one. Equivalently: give a meaning modulo $p$ to the divergent "first moment" $\sum_\gamma c_\gamma\tilde\gamma$ of a Katz-kernel element. Elements of $J$ cannot have arbitrarily fast decay ($J\cap A_N=0$ and inverse Fourier transform on $\Gamma_N$ give $|c_\gamma|\le p^{gM}\sup_{\gamma'\notin\Gamma_M}|c_{\gamma'}|$ for $\gamma\in\Gamma_N$, $M\ge N$), but nothing known excludes the decay of Proposition 5.4. By §7, this congruence for all $j\in J$ is equivalent to the exact vanishing $\Lambda_j=0$ for all $j\in J$.

## 6. The obstruction to (a) modulo $p^2$

$\bar J\subseteq\operatorname{Im}(M(p^s)\to M(p))$ for every $s$, and $x\in\operatorname{Im}(M(p^s)\to M)$ iff $\beta(x)\in p^{s-1}(S/\rho(R))$. So (b) would follow if $\bar x=x_1^{(p-1)/p}x_2^{1/p}$ did not lift to $M(p^2)$.

**Lemma 6.1.** $\bar x$ lifts to $M(p^2)$ iff there is $\bar g\in A$ with (α) $\operatorname{ord}\iota_t^*\bar g>1-\frac1p$ for $t_1\in\mathbf Z_p^\times$, and (β) $\operatorname{ord}\iota_t^*(\bar g+x_2^{1/p})>1-\frac1p$ for $t_1\in p\mathbf Z_p$, $t_2\in\mathbf Z_p^\times$.

*Proof.* Lifts are $f=f_0+pg$, and by Prop. 10.1 ($a=p^2$), $f\in M(p^2)$ iff, after subtracting the constant $pg(0)$, $v_p(h+G)>1$ on $T$ with $G=g-g(0)$. On a line through primitive $t$, $h(st)=0$ if $t_1$ is a unit, and $h(st)=\rho_\mu(Z^{t_2/p}-1)(s)$ if $t_1\in p\mathbf Z_p$. Apply Prop. 10.1 and Prop. 2.1 of the Katz note on each line. The condition depends only on $\bar g$, because changing $g$ by $pg_1$ changes $G(t)$ by $p(g_1(t)-g_1(0))\in p\mathfrak m$. $\square$

**Computed** (`scripts/bockstein_divisibility.py`): a solution $\bar g$ exists at level $N=3$ for $p=3$ and at level $N=2$ for $p=2$, but not at level $N\le2$ for $p=3,5$. The same pattern holds for the two elements $x_1^{(p-1)/p}x_2^{1/p+1/p^2}$ and $x_1^{(p-1)/p+1/p^2}x_2^{1/p}$, which lie in $\mathfrak mI_1\subseteq\bar J$. **So $\beta(\bar x)$ is divisible by $p$: the dichotomy is not decided modulo $p^2$**, and the lifts need a higher level than the element itself.

## 7. Frobenius reformulation of 3.4 (from [Q3-carry-sum](Q3-carry-sum.md))

The carry-sum note proves the following; I checked each step against §§1, 3, 5 here.

* **Scaling.** For $j\in J$, $\Lambda_{[p]^*j}=p\Lambda_j$, and $\Lambda_{\pi_1j}(t_1,t_2)=\Lambda_j(pt_1,t_2)$, where $\pi_1\colon Z_1^{\gamma_1}Z_2^{\gamma_2}\mapsto Z_1^{p\gamma_1}Z_2^{\gamma_2}$ is restriction to $H=\{t_1\in p\mathbf Z_p\}$. Proof: $\widetilde{p\gamma}=p\tilde\gamma-\lfloor p\tilde\gamma\rfloor$, and the correction is a ridge function summed against vanishing line sums.
* **Gluing (its Prop. 2.2).** $\pi_1(J)=\{j'\in J:\ \Lambda_{j'}(1,pu)\equiv0\ (p)\ \forall u\}$. This is Remark 3.4 made exact. Through $R=C'\times_{A'}C$, $j'$ extends to $J$ iff its $C$-component has the form $\varpi\psi$ with $\psi$ of constant residue, and $\psi(u)\equiv\Lambda_{j'}(1,pu)$ by Proposition 5.2. The input beyond §1 is $C_{\rm perfd}=\{\psi\in C(\mathbf Z_p,\mathcal O_\infty):\psi\bmod\mathfrak m\ \text{constant}\}$. Surjectivity and the root-closure description are as in Lemma 1.3. Injectivity into functions follows as in Lemma 1.1 of the paper, after base change along the faithfully flat $\mathcal O_\infty\to\mathcal O_{\mathbf C_p}$.
* **Theorem.** $[p]^*J=J^{\rm lin}:=\{j:\Lambda_j\equiv0\ (p)\}$, hence
$$F_A(\bar J)=\bar J\cap\mathcal R^+ ,\qquad \bar J/(\bar J\cap\mathcal R^+)\cong J/[p]^*J\cong\{\phi\in\rho(R):\phi|_{pT}=0\}/\rho(y_{e_1}R+y_{e_2}R).$$
* **Equivalences.** $\bar J\subseteq\mathcal R^+$ $\iff$ $F_A(\bar J)=\bar J$ $\iff$ $[p]^*J=J$ $\iff$ $\Lambda_j=0$ in $\mathbf Z_p$ for all $j\in J$. Alternative (a) holds iff some $j'\in J$ has $\Lambda_{j'}(1,pu)\equiv-u\pmod p$.

**Additions.**

1. Every element $y_a\tilde c$ of Theorem 1.4 satisfies $[p]^*(y_a\tilde c)=(W_a^p-1)[p]^*\tilde c=0$, so $\Lambda=0$ and $\mathfrak L\subseteq F_A(\bar J)$. The ideal generated by these elements is again killed by $[p]^*$. So **every kernel element constructed so far lies in $J\cap\ker[p]^*=J\cap(y_{e_1},y_{e_2})$**, and 3.4 is equivalent to $J=(J\cap\ker[p]^*)+[p]^*J$. A refutation needs a construction of kernel elements that is not killed by $[p]^*$. A proof must show that such elements generate $J$ modulo $[p]^*J$.
2. **The case $r=1$ of the socle, integrally.** $\Phi_{e_1}\Phi_{e_2}$ reduces to $s_1=x_1^{(p-1)/p}x_2^{(p-1)/p}$, and $\rho(\Phi_{e_1}\Phi_{e_2})=p^2\mathbf 1_{pT}$. For $p$ odd, $s_1\in\mathfrak mI_1\subseteq\bar J$ (Corollary 2.1), hence **$p\cdot\mathbf 1_{pT}\in\rho(R)$ for $p$ odd**. For $p=2$, $s_1=x_1^{1/2}x_2^{1/2}$ generates $I_1/\mathfrak mI_1$. Since $\rho(1+Z_1^{1/2})=2\cdot\mathbf 1_{\{t_1\ \rm even\}}$ and $\operatorname{GL}_2(\mathbf Z_2)$ permutes the nonzero cosets of $2T$:
$$p=2:\qquad\text{(a)}\iff 2\cdot\mathbf 1_{2T}\in\rho(R)\iff 2\cdot\mathbf 1_{c+2T}\in\rho(R)\ \text{for one (every) coset }c .$$

**Can 3.4 be settled with these reformulations? No, not as they stand.** The reasons:
* The gluing criterion is self-similar. Deciding whether a symbol of level $k$ occurs reduces to the same question at level $k+1$, so no finite stage terminates the argument.
* $J=T_p(Q_\infty)$ sees only the divisible part of the countable $p$-group $Q_\infty$. Any finite computation (mod $p^n$, level $N$) sees at best the Ulm subgroups. The carry-sum note's numerics show that classes with nonlinear symbol do lift to the mod $p^n$ Radon kernels for the $n$ reached. A proof would need an exact (not mod $p^n$) identity on $J$; a disproof would need a new source of kernel elements outside $\ker[p]^*$.

The precise open statement is: *is every $\phi\in\rho(R)$ vanishing on $pT$ of the form $\rho(y_{e_1}a+y_{e_2}b)$?* For $p=2$, alternative (a) is the special question *is $2\cdot\mathbf 1_{2T}\in\rho(R)$?*

### 7.1 The numerical check at $p=2$

The carry-sum note (§4, commit a31fa48) records $\dim\big(F_A(\mathcal R_{N'})\cap\mathbf F_2[\Gamma_2]\big)=0,1,3,3,3$ for $N'=3,\dots,7$. Here $\dim\mathcal R_2^+=\dim\mathfrak L_2=5$ (`branch_kernel.py 2 2`, `strict_radon.py 2 2`). Since $\mathfrak L\subseteq\bar J\cap\mathcal R^+$, the theorem gives $\mathcal R_2^+\subseteq F_A(\bar J)\subseteq F_A(\mathcal R)$, so the count must eventually reach $5$. The question was whether the stall at $3$ contradicts the theorem.

**Answer: no.** The proof is correct as far as I can check, the count is correct, and the expectation that $5$ is reached by $N'\approx6$–$7$ was unfounded.

**Recheck of the proof.** I went through each step again, with $p=2$ in mind (there $\varpi=\zeta_2-1=-2$).
* The scaling and transport identities hold coefficientwise. The correction term is a ridge function summed against vanishing line sums; this is valid for infinite sums because $c_\gamma\to0$.
* The fibre product $R=R/yR\times_{A'}C$. Levelwise, in $\mathbf Z_p[T]/(T^{p^n}-1)$, one has $yR\cap\Phi R=(y\Phi)=0$ and $(y)+(\Phi)=(y,p)$. Moreover $R_1/\Phi R_1=\mathcal O_\infty$ is already complete, so no completion is needed in the second factor.
* $J=J\times_{A'}J_C$. The image of $J_C$ in $C/\varpi C$ is $\ker(C/\varpi\to C_{\rm perfd}/\varpi)$, by surjectivity of $C\to C_{\rm perfd}$.
* $\psi(u)\equiv\Lambda_{j'}(1,pu)$ by Proposition 5.2: evaluating at $Z^{1/p^n}=\zeta_{p^{n+1}}$ and at $Z^{1/p^n}=1$ agree modulo $\mathfrak m$.
* Lemma 2.1: $C_N$ is local with residue field $\mathbf F_p$, and the root closure of $C_N$ in $C_N[1/p]=\prod_u\mathbf Q_p(\zeta_{p^N})$ consists of the constant-residue functions.

No gap appeared.

**No level bound.** The theorem gives no bound on the level of a preimage $\bar\jmath$. The preimage comes from two gluings. Their $C$-components are preimages under $C\to C_{\rm perfd}$ of functions $\psi$, which are themselves known only through $j'$ modulo $p^2$; at $p=2$ the $C$-component is needed modulo $4$ to obtain $j\bmod2$.

Truncation does not give a bound either. The map $E_K\colon\sum c_\gamma Z^\gamma\mapsto\sum_{\gamma\in\Gamma_K}c_\gamma Z^\gamma$ satisfies $E_K[p]^*=[p]^*E_{K+1}$, but it does not preserve $J$: one has $J\cap\mathbf Z_p[\Gamma_K]=0$, since $\rho$ is injective on finite group rings. So "5 by $N'\approx7$" was a heuristic, not a consequence of the theorem.

**Lemma 7.1 (reduction).** Let $c$ be a class of level $k$, and let $b_0$ be its Frobenius root with all exponents $<\frac12$. Then $c\in F_A(\mathcal R_{N'})$ iff there are $f',g'\in\mathbf F_2[\Gamma_{N'-1}]$ with
$$[t_1\ \text{odd}]\;t_*f'+[t_2\ \text{odd}]\;t_*g'=\Theta_c(t)\quad\text{in }\mathbf F_2[\mathbf Q_2/\mathbf Z_2]\ \text{for all primitive }t,\qquad \Theta_c(t)(\delta)=(t_*b_0)(\delta/2),\ \ \delta/2\in[0,\tfrac12).$$

*Proof.* $F_A^{-1}(c)=b_0+\mathfrak a$ with $\mathfrak a=(y_1,y_2)$, $y_i=Z_i^{1/2}-1$, and $t_*(y_1f+y_2g)=(Z^{1/2}-1)\big([t_1\text{ odd}]t_*f+[t_2\text{ odd}]t_*g\big)$. In $\mathbf F_2[\mathbf Q_2/\mathbf Z_2]$, the equation $(Z^{1/2}-1)h=v$ is solvable iff $F(v)=0$. Its solution $h$ is unique modulo $\operatorname{Ann}(Z^{1/2}-1)=\ker F$, and $F(h)(\delta)=v(\delta/2)$. Apply $F$, which commutes with $t_*$ and maps $\mathbf F_2[\Gamma_{N'}]$ onto $\mathbf F_2[\Gamma_{N'-1}]$. $\square$

The reduced system at $N'$ has the size of the Radon system at $N'-1$, so $N'=8$ takes 26 s. It reproduces the carry-sum values for $N'\le7$.

**Computed** (`scripts/frobenius_reduced.py`, `scripts/frobenius_tail.py`).
1. For $5\le N'\le8$, $F_A(\mathcal R_{N'})\cap\mathbf F_2[\Gamma_2]$ is the span of the three monomials of degree $>1$: $x_1^{1/2}x_2^{3/4}$ and $x_1^{3/4}x_2^{1/2}$ from $N'=5$, and $x_1^{3/4}x_2^{3/4}$ from $N'=4$. **The count at $N'=8$ is still $3$.**
2. The two missing classes are
   $$m=x_1^{1/4}x_2^{3/4}+x_1^{1/2}x_2^{1/2}=\bar y_{e_2}\cdot x_1^{1/4}\big(x_1^{1/4}+x_2^{1/4}\big)\in\mathfrak L_2$$
   and its mirror. Both are of degree $1$ with zero symbol.
3. $m$ is tied to one monomial of level $3$. Indeed $m=e+x_1^{2/8}x_2^{7/8}+x_1^{3/8}x_2^{7/8}+\big(x_1^{4/8}x_2^{6/8}+x_1^{6/8}x_2^{6/8}+x_1^{6/8}x_2^{7/8}+x_1^{7/8}x_2^{7/8}\big)$ with $e\in F_A(\mathcal R_7)$. The bracket lies in $F_A(\mathcal R_5)$, and $x_1^{3/8}x_2^{7/8}\in F_A(\mathcal R_8)$. Hence, **for $N'\ge8$: $m\in F_A(\mathcal R_{N'})\iff x_1^{1/4}x_2^{7/8}\in F_A(\mathcal R_{N'})$.** That monomial lies in $\bar J\cap\mathcal R^+$ by Corollary 2.1, independently of the theorem.
4. Level-3 monomials of degree $>1$ (21 of them, all in $\bar J\cap\mathcal R^+$ by Corollary 2.1) enter $F_A(\mathcal R_{N'})$ in three groups:
   * at $N'=5$: the twelve with both exponents $\ge\frac12$ and one of them $\ge\frac34$;
   * at $N'=8$: $(3,7),(5,5),(7,3)$;
   * not by $N'=8$: the six of degree $9/8$, i.e. $(2,7),\dots,(7,2)$.

   So the entry level grows as $|\lambda|-1$ decreases, and the level-2 test inherits the slowest case. The same holds for degree-one classes at other levels: their first entries are at level $5$ for $N'=6$, level $4$ for $N'=6$, and level $3$ for $N'=7$ (`scripts/frobenius_profile.py`).
5. (`scripts/frobenius_partial.py`) The partial Frobenius $F_1\colon Z_1^{\gamma_1}Z_2^{\gamma_2}\mapsto Z_1^{2\gamma_1}Z_2^{\gamma_2}$ behaves as Proposition 2.2 predicts already at small $N'$: from $N'=5$ on, $F_1(\mathcal R_{N'})\cap\mathbf F_2[\Gamma_2]$ is the span of the six monomials of degree $\ge1$, i.e. the part of $\mathcal R_2$ with $\sigma(1,2u)\equiv0$. The count is $5$ at $N'=3,4$.

**Conclusion.** The level-7 count does not contradict Theorem 3.1. The test measures the depth of Frobenius preimages. From $N'=8$ on it is equivalent to the same test for $x_1^{1/4}x_2^{7/8}$, an element of $\bar J\cap\mathcal R^+$ by Corollary 2.1, which is not yet in $F_A(\mathcal R_8)$. To refute the theorem numerically one would need an obstruction valid at every level, namely functions $G$ on $\Gamma_{N'-1}$ with $G\circ[2]$ in the span of line indicators of $\Gamma_{N'}$ and $\langle G,m\rangle\ne0$, for all $N'$. None is known. Theorem 3.1 therefore rests on its proof, which survives the recheck above.

## Log

* **Done.** Theorem 1.4 written out. The sketch's step "(ii) as in Prop. 10.1" was replaced by Lemma 1.2 together with the root-closure argument of Lemma 1.3. Only the inclusion $\{w_a>1-\frac1p\}\subseteq J_C/p$ is needed, not its converse.
* **Done.** Irreducibility of $T^p(\mathbf F_p^g)$ by a self-contained $N$-fixed-vector argument (no appeal to Doty–Walker or Steinberg restriction).
* **Done.** Socle classes $s_r\in\bar J$ for all $r\ge1$ (except $(2,2,1)$), improving "$r\gg0$" in Prop. 11.1.
* **Blocked (3.4).** The strict symbol of $j\in J$ is a floor sum whose linearity is a statement about a divergent first moment (§5). The decay criterion covers only $j\in A_N+p^{N+1}R$.
* **Blocked ((a)/(b) via $M(p^2)$).** The obstruction vanishes modulo $p^2$ (§6). Testing modulo $p^3$ needs linear algebra over $\mathbf Z/p^3$ in $\mathbf Z_p[\zeta_{p^N}]$ at level $N\ge4$ ($6561$ unknowns for $p=3$); not attempted.
* **Blocked (3.5, all $n$).** No upper bound on the stage of $j_c$; numerically $\mathfrak L_3\subseteq I_2$ at $p=3$.
* **2026-12-08, evening.** Incorporated the carry-sum note (§7). Its Theorem 3.1 ($F_A(\bar J)=\bar J\cap\mathcal R^+$) and the equivalences were checked; the one extra input (constant-residue description of $C_{\rm perfd}$) is justified as in Lemma 1.1 of the paper. New here: all constructed kernel elements lie in $\ker[p]^*$. For $p$ odd, $p\mathbf 1_{pT}\in\rho(R)$. For $p=2$, the dichotomy is the question $2\mathbf 1_{2T}\in\rho(R)$.
* **Blocked (3.4), final for now.** The question is self-similar under gluing along $H$, and only the divisible part of $Q_\infty$ matters, so neither finite computation nor the reformulations decide it. It is recorded as open, not as a missing lemma.
* **2026-12-08, night (§7.1).** Rechecked Theorem 3.1 of the carry-sum note against the level-7 count ($3$, not $5$). There is no contradiction.
  * The proof survives a second step-by-step check.
  * The theorem gives no level bound for preimages.
  * The test reduces exactly to a branch-Radon system one level lower (Lemma 7.1), which reached $N'=8$; the count is still $3$.
  * From $N'=8$ on, the missing class $x_1^{1/4}x_2^{3/4}+x_1^{1/2}x_2^{1/2}$ enters exactly when the monomial $x_1^{1/4}x_2^{7/8}$ does. That monomial is in $\bar J\cap\mathcal R^+$ by Corollary 2.1 and is not in $F_A(\mathcal R_8)$.
  * Verdict: inconclusive at accessible levels.
* **Open dependency.** §4 uses (C1)–(C2) of the Katz note, which are derived there from §9.1–9.3 of the paper; §§1–3, 5, 6 do not.

## References

* [BS] B. Bhatt, P. Scholze, *Prisms and prismatic cohomology*, Ann. of Math. 196 (2022), Theorem 7.4.
* [Ish] R. Ishizuka, *A calculation of the perfectoidization of semiperfectoid rings*, Nagoya Math. J. (2024), arXiv:2305.07916, Corollary 5.9 (Theorem 1.3).
* [Stacks] The Stacks Project, Tag 05GG.
