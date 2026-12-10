# The image of the symbol maps $\sigma_{n,i}$ for a general $G$

Thread log and main note (started 2026-12-10). Question: give an intrinsic definition and a description of $\operatorname{im}\sigma_{n,i}$ for every connected $G$ (any dimension $g$, any height), where
$$\sigma_{n,i}\colon K_n^{(i)}/K_n^{(i-1)}\hookrightarrow F^{n-1}_*(B/d),\qquad x\mapsto z^{p^{n-1}}/d^{\,p^{n-1}-i}\bmod d$$
is the symbol map of [Q1-proofs](../conjectures/Q1-proofs.md), Proposition 2.1. Conventions are those of Q1-proofs: $K$ unramified with residue field $k$, $p$ odd, $R=\mathcal O(T_pG)$, $A=R/p=k[x^{1/p^\infty}]/(x_1,\dots,x_g)$, $\mathfrak a=\ker F_A$, the Breuil–Kisin chart $B=\Delta/p$ with $d=u$, $T_i=uw_i$, $w_i^p=u^pw_{i,1}+\bar f_i^{\,p}$ (Lemma 0.2), $\bar r_i=\overline{[x_i]/p}\in A$ the Bockstein of $x_i$, $\operatorname{Fil}_\bullet$ the conjugate filtration of $B/u$ with $\operatorname{gr}_j=\Gamma^j_A(\omega\otimes A)$, and $(B/u)^p\subseteq\operatorname{Fil}_0=A$ (Lemma 0.2(3)). $K_n^{(i)}=\{x\in K_{n,1}:\operatorname{ord}_{n-1}(x)\ge p^{n-1}-i\}$.

**Known before this thread.** $\sigma_{n,i}$ is injective and $F^{n-1}$-semilinear with image in $\bar N_{pi}\cap(B/u)_i$ (Prop. 2.1, Thm. 5.2). $n=2$: image $=$ $\mathfrak a$-adic symbols of $K_{2,1}\cap\mathfrak a^{p-i}$ in $A\otimes T^{p-i}(\omega)$ (Thm. 2.4). $g=1$: $\operatorname{im}\sigma_{n,1}=F^{n-1}_*(\operatorname{Ann}_A(\mathfrak p^{p-1})\,\bar w^{p-1})$ and $\sigma_{n,i}=0$ for $i\ge2$ (Thm. 4.2). $\mu^g$, monomials: $x^\rho\bar w^\nu$ occurs iff $\sum_k\beta(\nu_k+\lfloor p\rho_k\rfloor)\ge pi$. The image depends on $n$, and non-monomial classes with symbols outside $A\otimes T^\bullet(\omega)$ exist ($(p,N,n)=(3,3,4)$).

## 1. Intrinsic definition: the tilt of $B$ and two filtrations on it

**1.0 The tilt.** Let $A^\flat=\varprojlim_FA$, with projections $\theta_k\colon A^\flat\to A$, $\theta_k(a)=a_k$; so $\theta_{k}=\theta_0\circ F^{-k}$ and $\ker\theta_k=F^k(\ker\theta_0)$. On the chart $A^\flat$ is the $(T)$-adic completion $\varprojlim_mk[T^{1/p^\infty}]/(T^{p^m})$, with $T^\lambda=(x^{\lambda/p^k})_k$.

**Lemma 1.1.** $\varprojlim_FB\to\varprojlim_F(B/u)$ is bijective and $\varprojlim_F(B/u)=A^\flat$. Hence there is a canonical ring map
$$s\colon A^\flat\to B,\qquad s(a)\equiv z_k^{\,p^k}\pmod{u^{p^k}}\ \text{ for every }k\text{ and every }z_k\in B\text{ lifting }\theta_k(a)\in A\subseteq B/u .$$
On the chart $s(T^\lambda)=T^\lambda$, $s$ is continuous, and $s(A^\flat)$ lies in the Sen weight $0$ part $B_0$ of Theorem 5.1 of Q1-proofs.

*Proof.* $B$ is $u$-complete of characteristic $p$, so a compatible system $(\bar y_k)$ of $p$-power roots in $B/u$ lifts uniquely to $B$ by $y_k=\lim_j\tilde y_{k+j}^{\,p^j}$ (lifts of $\bar y_{k+j}$ differ by $uB$, so their $p^j$-th powers differ by $u^{p^j}B$). If $(\bar y_k)\in\varprojlim_F(B/u)$ then $\bar y_k=\bar y_{k+1}^{\,p}\in(B/u)^p\subseteq A$; so $\varprojlim_F(B/u)=\varprojlim_FA$. The congruence for $s$ is the construction. $T^{\lambda/p^k}\in B$ lifts $x^{\lambda/p^k}$, so $s(T^\lambda)\equiv T^\lambda$ modulo $u^{p^k}$ for all $k$. Continuity: $s(T_i)=uw_i$. Weight: $\Theta(T^\alpha)=0$ and $\Theta$ is continuous. $\square$

**Definition 1.2.** For $a\in A^\flat$ put $v(a)=\sup\{m:s(a)\in u^mB\}$, and
$$\operatorname{Fil}^mA^\flat=\{v\ge m\},\qquad\mathcal N^jA^\flat=\{a:s(a)^p\in u^jB\}=F^{-1}\operatorname{Fil}^j,$$
$$\operatorname{lt}_m\colon\operatorname{Fil}^m\to B/u,\ a\mapsto s(a)/u^m\bmod u,\qquad S_m=\operatorname{lt}_m(\operatorname{Fil}^m),\qquad \mathcal M(m,j)=\operatorname{lt}_m\big(\operatorname{Fil}^m\cap\mathcal N^{pm+j}\big).$$
$\operatorname{Fil}^\bullet$ is a multiplicative filtration by ideals, $F(\operatorname{Fil}^m)\subseteq\operatorname{Fil}^{pm}$, $\operatorname{Fil}^1=\ker\theta_0$ (as $A\hookrightarrow B/u$), and $\ker\theta_k\subseteq\operatorname{Fil}^{p^k}$. $\operatorname{lt}_m$ induces $\operatorname{Fil}^m/\operatorname{Fil}^{m+1}\hookrightarrow B/u$ ($u$ is regular); $S_m$ and $\mathcal M(m,j)$ are $A$-submodules ($b\cdot\operatorname{lt}_m(a)=\operatorname{lt}_m(\tilde ba)$ for $\tilde b$ with $\theta_0(\tilde b)=b$), $S_0=A$, $S_mS_{m'}\subseteq S_{m+m'}$, and $S_m\subseteq(B/u)_{-m}$ (Sen weight, Lemma 1.1).

**Proposition 1.3 (the diagonal filtration on the tilt).** Let $n\ge1$, $x\in A$, and $a\in A^\flat$ with $\theta_{n-1}(a)=x$ (such $a$ exist, and are unique modulo $\ker\theta_{n-1}\subseteq\operatorname{Fil}^{p^{n-1}}$). Then
$$\operatorname{ord}_{n-1}(x)=\min\big(p^{n-1},v(a)\big),\qquad\operatorname{ord}_n(x)=\min\big(p^n,v(Fa)\big).$$
Consequently, for $0\le i\le p^{n-1}$ and $m=p^{n-1}-i$,
$$K_{n,1}=\theta_{n-1}(\mathcal N^{p^n}),\qquad K_n^{(i)}=\theta_{n-1}\big(\operatorname{Fil}^m\cap\mathcal N^{p^n}\big),\qquad I_n=\theta_{n-1}\big(\operatorname{Fil}^{p^{n-1}-n}\cap\mathcal N^{p^n}\big),$$
and for $i\ge1$, $a\in\operatorname{Fil}^m\cap\mathcal N^{p^n}$: $\ \sigma_{n,i}(\theta_{n-1}(a))=\operatorname{lt}_m(a)$.

*Proof.* Let $z$ lift $x$. By Lemma 1.1 with $k=n-1$, $s(a)\equiv z^{p^{n-1}}\pmod{u^{p^{n-1}}}$, hence $s(Fa)=s(a)^p\equiv z^{p^n}\pmod{u^{p^n}}$; capping gives the two formulas. If $x\in K_n^{(i)}$ then $\min(p^{n-1},v(a))\ge m$ with $m\le p^{n-1}$, so $v(a)\ge m$, and $v(Fa)\ge p^n$; the converse is the same computation. Finally $z^{p^{n-1}}/u^m\equiv s(a)/u^m$ modulo $u^{p^{n-1}-m}=u^i$, and $i\ge1$. $\square$

**Corollary 1.4 (intrinsic image).** For $n\ge2$, $1\le i\le p^{n-1}$, $m=p^{n-1}-i$:
$$\operatorname{im}\sigma_{n,i}=F^{n-1}_*\,\mathcal M(m,pi),\qquad \mathcal M(m,pi)=\operatorname{lt}_m\big(\operatorname{Fil}^m\cap\mathcal N^{p(m+i)}\big)\subseteq S_m\cap\bar N_{pi}\cap(B/u)_i .$$
So the image, as a subset of $B/u$, is the $m$-th graded piece for $v$ of the Nygaard step $\mathcal N^{p^n}$ of $A^\flat$. It depends on $n$ only through $m=p^{n-1}-i$. The inclusion in $\bar N_{pi}$: $y=s(a)/u^m$ lifts $\operatorname{lt}_m(a)$ and $y^p=s(Fa)/u^{pm}\in u^{pi}B$.

*Remark (independence of the chart).* $A^\flat=\varprojlim_F(\Delta_R/p)$ and $s$ are defined from the prismatic cohomology of $R$ alone; the base change of Remark 1.2 of the graded-pieces note to $A_{\inf}$ is faithfully flat and sends $u$ to a generator of the Hodge–Tate ideal mod $p$, so $v$, $\operatorname{Fil}^\bullet$, $\mathcal N^\bullet$ and $\mathcal M(m,j)$ do not depend on the chart.

**Theorem 1.5 (loss one).** $\mathcal M(m,j)=S_m\cap\bar N_j$ for $j\le p$. In particular, for every $G$ and $n\ge2$,
$$\operatorname{im}\sigma_{n,1}=F^{n-1}_*\big(S_{p^{n-1}-1}\cap\bar N_p\big).$$
*Proof.* "$\subseteq$" is Corollary 1.4. If $\bar y=\operatorname{lt}_m(a)\in\bar N_j$, some lift $y$ has $y^p\in u^jB$; as $(y+ub)^p=y^p+u^pb^p$ and $j\le p$, every lift does, in particular $s(a)/u^m$. So $s(Fa)\in u^{pm+j}B$. $\square$

**Proposition 1.6 (the Bockstein character on the first-order part).** Let $A[\bar w]\subseteq B/u$ be the $A$-subalgebra generated by $\operatorname{gr}_1=\omega\otimes A$. It is $A$-free on $\bar w^\nu$, $\nu\in\{0,\dots,p-1\}^g$, with $\bar w_k^{\,p}=\bar r_k^{\,p}\in A$. The rule $a\mapsto a\bmod\mathfrak a^p$, $\bar w_k\mapsto\bar r_k$ defines a ring map
$$\Psi\colon A[\bar w]\to A/\mathfrak a^p,$$
and $\bar N_p\cap A[\bar w]=\ker\Psi$. Intrinsically, $\Psi(\bar y)=\theta_0(b)\bmod\mathfrak a^p$ for any $b\in A^\flat$ with $y^p\equiv s(Fb)\pmod{u^p}$; on $\operatorname{gr}_1$ it is the Bockstein $L/L^2=\omega\otimes A\to A/\mathfrak a^p$, $\ell\mapsto\theta(\left[\ell\right])/p\bmod(p,\mathfrak a^p)$, $L=\ker(A^\flat\to A)$, which is $A$-linear.

*Proof.* Freeness: the $\bar w^\nu$ are digit monomials (Q1-proofs, proof of Thm. 5.2). $\bar w_k^{\,p}=\bar f_k^{\,p}\bmod u=\bar r_k^{\,p}$ by Lemma 0.2(1), so $A[\bar w]=A[W]/(W_k^p-\bar r_k^{\,p})$ and $\Psi$ is well defined. For $\bar y=\sum a_\nu\bar w^\nu$ take $y=\sum s(\tilde a_\nu)w^\nu$; then $y^p=\sum s(F\tilde a_\nu)\prod_k(\bar f_k^{\,p}+u^pw_{k,1})^{\nu_k}\equiv s\big(F(\textstyle\sum\tilde a_\nu\tilde f^\nu)\big)\pmod{u^p}$ with $s(\tilde f_k)=\bar f_k$. So $\bar y\in\bar N_p$ iff $b=\sum\tilde a_\nu\tilde f^\nu\in\mathcal N^p=\theta_0^{-1}(K_{1,1})$ (Proposition 1.3 with $n=1$, and $\operatorname{Fil}^1\subseteq\mathcal N^p$), i.e. iff $\theta_0(b)=\sum a_\nu\bar r^\nu\in\mathfrak a^p$ (Thm. 1.1 of Q1-proofs). The Bockstein: for $\ell,\ell'\in L$, $[\ell]+[\ell']-[\ell+\ell']\equiv p[s_1]\pmod{p^2}$ with $\theta_0(s_1)\in\theta_0(F^{-1}L)^p\subseteq\mathfrak a^p$; $[\ell\ell']=[\ell][\ell']\in p^2W$ after $\theta$; and $[c\ell]=[c][\ell]$. $\square$

So for $g=1$, where $S_m\subseteq A\bar w^{\,m\bmod p}$, Theorem 1.5 and Proposition 1.6 give $\operatorname{im}\sigma_{n,1}\subseteq F^{n-1}_*\{a\bar w^{p-1}:a\bar r^{p-1}=0\}=F^{n-1}_*(\operatorname{Ann}(\mathfrak p^{p-1})\bar w^{p-1})$, and Theorem 4.2 of Q1-proofs says this is an equality. For $\mu^g$ ($\bar r_k=-x_k^{1/p}\cdot$unit) the condition $\Psi(x^\rho\bar w^\nu)=0$, $|\nu|=p-1$, is $x^{\rho+\nu/p}\in\mathfrak a^p$, i.e. $\sum_k\beta(\nu_k+\lfloor p\rho_k\rfloor)\ge p$: the sharp monomial condition for $i=1$.

## 2. What remains (to be made precise by conjectures)

1. **Lift independence for $i\ge2$:** is $\mathcal M(m,pi)=S_m\cap\bar N_{pi}$?
2. **The Nygaard image $\bar N_j\subseteq B/u$:** an intrinsic description for all $j$ (conjugate filtration, $\mathfrak a$-adic filtration, Bockstein, and the higher relations $\bar w_{k,j}^{\,p}=\bar c_{k,j}$), refining $H_j$.
3. **The symbol modules $S_m$:** first-order part $S_m\cap A[\bar w]$ (not only monomials: binomials $x^\mu(x_1^{(p-1)/p^k}-x_2^{(p-1)/p^k})$ give non-monomial first-order symbols) and the second-order part (symbols involving $\bar w_{k,1},\bar w_{k,2},\dots$).
4. **Dependence on $n$:** monotonicity of $\mathcal M(p^{n-1}-i,pi)$ in $n$ as subsets of $B/u$, and the limit.

## 3. Log

* **2026-12-10.** Branch `claude/project-thread-ubh643` (from `claude/project-thread-5zbz4q`, with the branches `9woyke`, `fdk2w9`, `vymhh9`, `e8bdqj`, `i9i9lz` merged in so that all notes and scripts are available). Proved: Lemma 1.1, Proposition 1.3, Corollary 1.4 (intrinsic definition through the tilt $A^\flat=\varprojlim_F(\Delta_R/p)$), Theorem 1.5 (loss one: image $=S_m\cap\bar N_p$), Proposition 1.6 (Bockstein character on the first-order part; recovers Thm. 4.2's upper bound and the $\mu^g$ condition at $i=1$).
* **2026-12-10 (later).** Conjectures 5.1–5.6 on $\operatorname{im}\sigma_{n,i}$ (Frobenius image and Bockstein character, Nygaard image as divided-power filtration, excess and the failure of lift independence for $i\ge2$, symbol modules, dependence on $n$, main conjecture), with numerical evidence and the log of refuted guesses, are in [Q5-symbol-image-conjectures.md](Q5-symbol-image-conjectures.md); scripts in `scripts/symbols/`.
