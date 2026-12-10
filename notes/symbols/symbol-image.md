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

## 2. The answer for a general $G$ (status 2026-12-10)

The questions left open in §1 were turned into Conjectures 5.1–5.6 ([Q5-symbol-image-conjectures.md](Q5-symbol-image-conjectures.md)) and sent to provers ([5.1](Q5-proof-5.1.md), [5.2](Q5-proof-5.2.md), [5.3/5.5](Q5-proof-5.3.md), [5.4(a),(c)](Q5-proof-5.4ac.md), [5.4(b),(d)](Q5-proof-5.4bd.md)). What is now known, for every connected $G$ over $W(k)$, $p$ odd, unless stated otherwise:

**Theorem 2.1 (the two filtrations of $B/u$ that bound the image).**

1. *(Frobenius modulo $u^p$; Q5-proof-5.1, Thms. A, 2.1, 3.1.)* $\varphi(B)\subseteq s(A^\flat)+u^pB$, and there is a unique ring homomorphism $\Psi\colon B/u\to A/\mathfrak a^p$ with $y^p\equiv s(Fb)\pmod{u^p}$ whenever $\Psi(\bar y)=\theta_0(b)$. It is a retraction of $A\to B/u$ modulo $\mathfrak a^p$, $\ker\Psi=\bar N_p$, $\bar N_j=\mathfrak a^j+\bar N_p$ for $j\le p$, and on the chart $\Psi$ evaluates $\delta$-polynomials at $f$: $\Psi(\bar w_{k,l})=\overline{\delta^l(f_k)}$. On $\operatorname{gr}_1=\omega\otimes A$ it is the Bockstein $L/L^2\to A/\mathfrak a^p$.
2. *(Nygaard image; Q5-proof-5.2, Thms. 4.1, 4.4, Cor. 4.5.)* Under $B/u\cong A_{\rm crys}(A)/p$, $\bar N_j$ is the $j$-th divided power of $\bar N_1=\ker F_{B/u}$. With $\varpi_{k,0}=\bar w_k-\bar r_k$ and $\varpi_{k,l}=\gamma_{p^l}(\varpi_{k,0})$ the monomials $x^\rho\varpi^e$ form a $k$-basis of $B/u$, and
$$\bar N_j=\operatorname{span}_k\Big\{x^\rho\varpi^e:\ \textstyle\sum_k\lfloor p\rho_k\rfloor+p\sum_{k,l}e_{kl}p^l\ge j\Big\},\qquad \bar N_j/\bar N_{j+1}\cong\Gamma^j_{A/\mathfrak a}(\mathfrak a/\mathfrak a^2).$$
3. *(Bockstein ideal; Q5-proof-5.4ac, Thm. 1.1.)* The Bockstein of $\omega\otimes A$ generates the ideal $\mathfrak p$ of $pT_pG_k$ modulo $\mathfrak a^p$: $(\bar r_1,\dots,\bar r_g)+\mathfrak a^p=\mathfrak p\supseteq\mathfrak a$. Hence $\mathfrak j:=F(\mathfrak p)A=(\bar r_k^{\,p})$.

**Theorem 2.2 (symbol modules; Q5-proof-5.4ac, Thms. 4.3, 5.1, 5.4, Cor. 3.2).** Let $A[\bar w]\subseteq B/u$ be the subalgebra generated by $\omega\otimes A$ (free on $\bar w^\nu$, $\nu\in[0,p)^g$).

1. For every $m\ge1$, $S_m\cap A[\bar w]\supseteq\bigoplus_{\nu\ne0,\ |\nu|\le m,\ |\nu|\equiv m\,(p)}A\bar w^\nu\ \oplus\ (\mathfrak j\text{ if }p\mid m)$, with equality if $p\nmid m$, or $m<2p^2$, or $G=\mu^g$, or $g=1$. (Open: the pure part $\pi_0(S_m)\subseteq\mathfrak j$ for $p\mid m\ge2p^2$, general $G$.)
2. $S_{2p}=(S_{2p}\cap A[\bar w])\oplus\sum_{k<l}A\,(\bar r_k^{\,p}\bar w_{l,1}-\bar r_l^{\,p}\bar w_{k,1})$ (Koszul–Bockstein classes).
3. Beyond first order $S_m$ is not determined by $\omega$ and $\mathfrak p$ alone: for $\mu^2$ the classes $\Delta^\alpha\bar w^\nu$, $\Delta=\bar w_1\bar w_{2,1}-\bar w_{1,1}\bar w_2$, occur (Q5-proof-5.4bd, Thm. C), and $S_m\not\subseteq S_{m+p}$ in general.

**Corollary 2.3 (loss one: the answer).** For every $G$ and $n\ge2$, with $m=p^{n-1}-1$,
$$\operatorname{im}\sigma_{n,1}=F^{n-1}_*\big(S_m\cap\ker\Psi\big),$$
and its first-order part is
$$\operatorname{im}\sigma_{n,1}\cap F^{n-1}_*A[\bar w]=F^{n-1}_*\Big\{\sum_{\substack{\nu\ne0,\ |\nu|\le m\\|\nu|\equiv-1\,(p)}}a_\nu\bar w^\nu\ :\ \sum_\nu a_\nu\bar r^{\,\nu}\in\mathfrak a^p\Big\},$$
i.e. the kernel of the Bockstein character on $\bigoplus_{j\equiv-1\,(p),\ j\le m}A\otimes T^j(\omega)$. This recovers $n=2$ (Thm. 2.4 of Q1-proofs, $i=1$), every one-dimensional $G$ ($\{a\bar w^{p-1}:a\bar r^{p-1}=0\}=\operatorname{Ann}(\mathfrak p^{p-1})\bar w^{p-1}$), and the sharp $\mu^g$ condition $\sum_k\beta(\nu_k+\lfloor p\rho_k\rfloor)\ge p$. (Here $p\nmid m$, so Theorem 2.2(1) is an equality.)

**Theorem 2.4 (loss $i\ge2$).**

1. $\operatorname{im}\sigma_{n,i}\subseteq F^{n-1}_*\big(S_{p^{n-1}-i}\cap\bar N_{pi}\cap(B/u)_i\big)$ with $\bar N_{pi}$ as in Theorem 2.1(2). The inclusion is strict in general: for every one-dimensional $G$, $p\ge5$, $n=2$, $i=2$ the image is $0$ and the right side is $\operatorname{Ann}(\bar r^{\,p-3})\bar w^{p-2}\ne0$ (Q5, Prop. 5.3.1; equality of that inclusion, Q5-proof-5.2, Rem. 4.8). The image is cut out by the *excess* $e_m(\bar y)=\sup\{v(Fa)-pm:\operatorname{lt}_m(a)=\bar y\}$: $\operatorname{im}\sigma_{n,i}=F^{n-1}_*\{\bar y\in S_m:e_m(\bar y)\ge pi\}$.
2. *(Level independence for $i=2$; Q5-proof-5.3, Thm. 3.2, whose hypothesis (H2) is Theorem 2.2(1) "$\supseteq$".)* For $m\equiv m'\not\equiv-1\pmod p$, $\min(e_m,2p)=\min(e_{m'},2p)$ on $S_m\cap S_{m'}$. Hence $\operatorname{im}\sigma_{n,2}=F^{n-1}_*(S_{p^{n-1}-2}\cap\mathcal J_2)$ with $\mathcal J_2=\bigcup_{m\equiv-2}\mathcal M(m,2p)$ independent of $n$.
3. *(Level dependence in general; Q5-proof-5.3, Thm. 2.1, Cor. 2.2.)* For $\mu^2$, $p=3$, $\bar y=x_1^{2/3}x_2^{2/3}\bar w_1^{\,2}\bar w_2^{\,2}\in S_4\cap S_7\cap S_{22}$: $e_4(\bar y)=14$, $e_7(\bar y)=e_{22}(\bar y)=16$. So $\bar y\notin\operatorname{im}\sigma_{3,5}=0$ although $\bar y\in S_4$ and $\bar y\in\operatorname{im}\sigma_{4,5}$ (untwisted): the image is not $S_m\cap(\text{a level-free set})$ for $i\ge5$. The first failure is always at $j=3p+2$ ($\mu^2$, $p=3,5$; $\mu^3$, $p=3$).

**Theorem 2.5 (complete answer for $g=1$; Q5-proof-5.3, Thm. 5.1).** $S_m=A\bar w^{m\bmod p}$ for $p\nmid m$, $S_m=(x^{p/q})$ for $p\mid m\ge p$, and $e_m(b\bar w^{s_0})=\big\lfloor\big(p(\lfloor q\operatorname{ord}_xb\rfloor+s_0)-1\big)/(q-1)\big\rfloor$. This gives Theorem 4.2 of Q1-proofs for all $i$.

**Theorem 2.6 ($\mu^g$; Q5-proof-5.4bd).** (A) $v(h)=\min_n(\operatorname{ord}_\varpi c_n(h)-|n|)/(p-1)$ in terms of the Mahler coefficients of $a\mapsto h(\epsilon^a-1)$ on $\mathbf Z_p^g$, and the symbol is the leading Mahler form under an injective ring map $C/u\hookrightarrow\Gamma_k(t_1,\dots,t_g)$. (B) $S_m\subseteq S_{m+tp}$ for $\mu^2$, $p\ge5$, $t\ge2$, and for $\mu^g$, $p\ge g+2$, $t\ge g$. (C) The lower half of the $\Delta$-rule, hence $\operatorname{im}\sigma_{n,1}\supseteq F^{n-1}_*\big(\ker\Psi\text{ on }\bigoplus_{\alpha\le\alpha(n)}A\otimes\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2)\big)$ for $\mu^2$, $\alpha(n)=\min(p-1,(p^{n-2}-1)/2)$; equality is Conjecture 5.6(d).

**Open.** (P) $\pi_0(S_m)\subseteq\mathfrak j$ for $p\mid m\ge2p^2$; the upper half of the $\Delta$-rule ((U), (U$'$) of Q5-proof-5.4bd); eventual monotonicity $S_m\subseteq S_{m+tp}$ beyond $\mu^g$; monotonicity of $\operatorname{im}\sigma_{n,i}$ in $n$ (reduced to Conjecture 4.1 of Q5-proof-5.3 and 5.4(b)); level independence of the excess for $j\le2p$ in the residue $m\equiv-1$; a closed form of the excess for $i\ge3$.

## 3. Log

* **2026-12-10.** Branch `claude/project-thread-ubh643` (from `claude/project-thread-5zbz4q`, with the branches `9woyke`, `fdk2w9`, `vymhh9`, `e8bdqj`, `i9i9lz` merged in so that all notes and scripts are available). Proved: Lemma 1.1, Proposition 1.3, Corollary 1.4 (intrinsic definition through the tilt $A^\flat=\varprojlim_F(\Delta_R/p)$), Theorem 1.5 (loss one: image $=S_m\cap\bar N_p$), Proposition 1.6 (Bockstein character on the first-order part; recovers Thm. 4.2's upper bound and the $\mu^g$ condition at $i=1$).
* **2026-12-10 (later).** Conjectures 5.1–5.6 on $\operatorname{im}\sigma_{n,i}$ (Frobenius image and Bockstein character, Nygaard image as divided-power filtration, excess and the failure of lift independence for $i\ge2$, symbol modules, dependence on $n$, main conjecture), with numerical evidence and the log of refuted guesses, are in [Q5-symbol-image-conjectures.md](Q5-symbol-image-conjectures.md); scripts in `scripts/symbols/`.
* **2026-12-10 (evening).** Provers: 5.1 proved in full (Q5-proof-5.1); 5.2 proved in full (Q5-proof-5.2); 5.3 refuted ($\mu^2$, $p=3$, $j=3p+2$), proved for $j\le2p$ off the residue $-1$ and for $g=1$, 5.5(b) and the equality in 5.6(a) refuted (Q5-proof-5.3); 5.4(a) "$\supseteq$" and (c) proved for every $G$, "$\subseteq$" below $2p^2$ and for $\mu^g$, $g=1$, $\mathfrak b=\mathfrak p$ (Q5-proof-5.4ac); 5.4(b) for $\mu^2$, $p\ge5$, Mahler formula for $\mu^g$, lower half of the $\Delta$-rule (Q5-proof-5.4bd). Summary in §2. The $\beta$ formula in Q5 §0.7 is a misprint for $\beta(M)=M+\lfloor(M-1)/(p-1)\rfloor$. Stuck steps (P) and (U) sent to Fable.
