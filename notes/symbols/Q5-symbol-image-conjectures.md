# Q5. Conjectures on the image of the symbol maps $\sigma_{n,i}$

Companion to [symbol-image.md](symbol-image.md) (2026-12-10). That note proves the intrinsic formula
$$\operatorname{im}\sigma_{n,i}=F^{n-1}_*\,\mathcal M(p^{n-1}-i,\,pi),\qquad \mathcal M(m,j)=\operatorname{lt}_m\big(\operatorname{Fil}^mA^\flat\cap\mathcal N^{pm+j}A^\flat\big)\subseteq S_m\cap\bar N_j ,$$
the loss-one theorem $\mathcal M(m,j)=S_m\cap\bar N_j$ for $j\le p$, and the Bockstein character on the first-order part. The present note formulates six conjectures that together describe $\operatorname{im}\sigma_{n,i}$ for a general connected $G$. Each statement is self-contained, comes with the cases it recovers, the numerical evidence (script and exact command) and a refutation criterion. Nothing here is claimed as proved unless it is marked *Lemma* or *Proposition*; those carry a proof or a proof sketch whose missing steps are named. Section 7 is the log of refuted guesses and blocked routes.

**Status after the proofs (2026-12-10).** 5.1 proved ([Q5-proof-5.1](Q5-proof-5.1.md)); 5.2 proved ([Q5-proof-5.2](Q5-proof-5.2.md)); 5.3 false in general (first failure at $j=3p+2$), true for $j\le2p$ off the residue $-1$ and for $g=1$, 5.5(b) and the equality in 5.6(a) false ([Q5-proof-5.3](Q5-proof-5.3.md)); 5.4(a) "$\supseteq$" and (c) proved for every $G$, "$\subseteq$" except for $p^2\mid m\ge p^p$ ([Q5-proof-5.4ac](Q5-proof-5.4ac.md), [Q5-stuck-P](Q5-stuck-P.md)); 5.4(b) for $\mu^2$, $p\ge5$, and $\mu^g$, $p\ge g+2$, $t\ge g$; 5.4(d) and 5.6(d) proved ([Q5-proof-5.4bd](Q5-proof-5.4bd.md), [Q5-stuck-U](Q5-stuck-U.md)). Summary: [symbol-image.md](symbol-image.md), §2. Correction: in §0.7 the formula for $\beta$ was misprinted; it is $\beta(M)=M+\lfloor(M-1)/(p-1)\rfloor$.

| | statement (short) | status |
|---|---|---|
| 5.1 | $\varphi(B)\subseteq s(A^\flat)+u^pB$; the Bockstein character is a ring retraction $\Psi\colon B/u\to A/\mathfrak a^p$ with kernel $\bar N_p$; $\Psi(\bar w_{k,l})=\overline{\delta^l f_k}$ | (a),(b) proof sketch; (c) proved for $l\le1$, heuristic for $l\ge2$; numerics for $\mu$ |
| 5.2 | $\bar N_j$ is the $j$-th divided power of $\bar N_1=\ker F_{B/u}$; explicit basis; $\operatorname{gr}^j=\Gamma^j_{A/\mathfrak a}(\mathfrak a/\mathfrak a^2)$ | proof sketch (reduction to the crystalline comparison); numerics for $\mu$ |
| 5.3 | lift independence fails for $j>p$ (proved); the excess of a symbol does not depend on the level $m$ | numerical ($\mu^2$, $\mu^3$); proved for $j\le p$ |
| 5.4 | symbol modules: first-order part, eventual monotonicity $S_m\subseteq S_{m+tp}$ ($t\ge2$), Koszul–Bockstein classes in $S_{2p}$, the $\Delta$-rule for $\mu^2$ | numerical ($\mu^2$, $\mu^3$, LT-dual of dimension $1,2,3$); partial proofs |
| 5.5 | $\operatorname{im}\sigma_{n,i}$ increases with $n$ and $\operatorname{im}\sigma_{n,i}=\operatorname{im}\sigma_{n',i}\cap S_{p^{n-1}-i}$ | follows from 5.3 and 5.4(b); numerical |
| 5.6 | main conjecture: $\operatorname{im}\sigma_{n,i}=F^{n-1}_*(S_{p^{n-1}-i}\cap\mathcal J_i)$ with $\mathcal J_i$ independent of $n$; $\mathcal J_1=S_\infty\cap\ker\Psi$; closed formula for $\mu^2$, $i=1$ | follows from 5.1, 5.3, 5.4; numerical |

## 0. Setting, notation, three lemmas

**0.1 Conventions.** Those of [Q1-proofs](../conjectures/Q1-proofs.md) and of symbol-image.md, §1: $K$ unramified with residue field $k$, $p$ odd, $G$ connected of dimension $g$, $R=\mathcal O(T_pG)$, $A=R/p=k[x^{1/p^\infty}]/(x_1,\dots,x_g)$, $\mathfrak a=\ker F_A=(x_1^{1/p},\dots,x_g^{1/p})$, the Breuil–Kisin chart $B=\Delta/p$ with $d=u$, $T_k=uw_k$, $w_{k,l}=\delta^l(w_k)$, $w_k^p=u^pw_{k,1}+\bar f_k^{\,p}$, where $f_k\in P_0=W(k)\langle T^{1/p^\infty}\rangle$ lifts $r_k=[x_k]/p$ and $\bar r_k\in A$ is the reduction of $r_k$. $\operatorname{Fil}_\bullet$ is the conjugate filtration of $B/u=\bar\Delta_R/p$, with $\operatorname{gr}_j=\Gamma^j_A(\omega\otimes A)$; the digit monomials $x^\rho\prod_{k,l}\bar w_{k,l}^{\,e_{kl}}$ ($\rho\in[0,1)^g$, $0\le e_{kl}<p$) are a $k$-basis of $B/u$ adapted to it, of conjugate degree $\sum e_{kl}p^l$. $\Theta$ is the Sen derivation ($\Theta u=u$, $\Theta T^\alpha=0$, $\Theta w_{k,0}=-w_{k,0}$, $\Theta w_{k,l}=0$ for $l\ge1$, $\Theta^p=\Theta$) and $(\cdot)_e$ denotes its $e$-eigenspace, $e\in\mathbf F_p$. We write $\bar W_k=\bar w_{k,1}$ and $A[\bar w]=\bigoplus_{\nu\in[0,p)^g}A\bar w^\nu$ (the first-order part of $B/u$).

From symbol-image.md: $A^\flat=\varprojlim_FA=\varprojlim_FB$ with $\theta_0\colon A^\flat\to A$, $L=\ker\theta_0=(T_1,\dots,T_g)$; the ring map $s\colon A^\flat\to B$; $v(a)=\operatorname{ord}_us(a)$; $\operatorname{Fil}^m=\{v\ge m\}$; $\mathcal N^j=F^{-1}\operatorname{Fil}^j$; $\operatorname{lt}_m(a)=s(a)/u^m\bmod u$; $S_m=\operatorname{lt}_m(\operatorname{Fil}^m)\subseteq(B/u)_{-m}$; $N^jB=\{y\in B:y^p\in u^jB\}$ and $\bar N_j$ its image in $B/u$. All of these are independent of the chart.

**0.2 The Frobenius of $B/u$ modulo $u^p$.** For $\bar y\in B/u$ the element $\tilde F(\bar y)=y^p\bmod u^p\in B/u^p$ does not depend on the lift $y$, since $(y+ub)^p=y^p+u^pb^p$. $\tilde F\colon B/u\to B/u^p$ is a ring map with kernel $\bar N_p$, and $\bar N_j=\{\bar y:\tilde F(\bar y)\in u^j(B/u^p)\}$ for $j\le p$.

**0.3 The excess.** For $\bar y\in S_m$ put
$$e_m(\bar y)=\sup\{\,v(Fa)-pm\ :\ a\in\operatorname{Fil}^m,\ \operatorname{lt}_m(a)=\bar y\,\}\in\mathbf Z_{\ge0}\cup\{\infty\},$$
so that $\mathcal M(m,j)=\{\bar y\in S_m:e_m(\bar y)\ge j\}$ for every finite $j$, and $\operatorname{im}\sigma_{n,i}=F^{n-1}_*\{\bar y\in S_{p^{n-1}-i}:e_{p^{n-1}-i}(\bar y)\ge pi\}$. Since $\operatorname{Fil}^{m+c}\subseteq\mathcal N^{p(m+c)}$, the condition $e_m(\bar y)\ge j$ only involves $a$ modulo $\operatorname{Fil}^{m+\lceil j/p\rceil}$. $\mathcal M(m,j)$ is an $A$-submodule of $S_m$, and $\mathcal M(m,j)\mathcal M(m',j')\subseteq\mathcal M(m+m',j+j')$.

**0.4 The Bockstein ideal.** $\mathfrak b=(\bar r_1,\dots,\bar r_g)+\mathfrak a^p\subseteq A$ is the ideal generated by the image of the Bockstein $L/L^2=\omega\otimes A\to A/\mathfrak a^p$ of symbol-image.md, Proposition 1.6; it is intrinsic. So is $\mathfrak j=F(\mathfrak b)A=(\bar r_1^{\,p},\dots,\bar r_g^{\,p})$ (note $F(\mathfrak a^p)=0$). Where the ideal $\mathfrak p$ of $pT_pG_k$ in $T_pG_k$ has been computed, $\mathfrak b=\mathfrak p$: for $g=1$ of height $h$ (Q1-proofs, Lemma 4.1: $\bar r=-x^{1/q}\varepsilon$, $q=p^h$) and for $\mu^g$ ($\bar r_k=-\ell(x_k^{1/p})$, $\ell(X)=\sum_{i=1}^{p-1}(-1)^{i-1}X^i/i$, so $\mathfrak b=\mathfrak a$). For the Lubin–Tate dual of degree $d=g+1$ the model of [the LT-dual note](../lt-dual-diagonal-filtration.md) gives $\bar r_0=-x_{g-1}^{1/p^2}$, $\bar r_j=-x_{j-1}^{1/p}$ ($j\ge1$). Hence $\mathfrak j=0$ for $\mu^g$, $\mathfrak j=(x^{p/q})$ for $g=1$ (zero only for $h=1$), and $\mathfrak j=(x_{g-1}^{1/p})$ for the Lubin–Tate dual. Let $\tilde f_k\in A^\flat$ be the reduction of $f_k$; then $\theta_0(\tilde f_k)=\bar r_k$ and $s(F\tilde f_k)=\bar f_k^{\,p}$, so the relation of the chart reads
$$T_k^{\,p}=u^p\,s(F\tilde f_k)+u^{2p}\,w_{k,1}.\tag{0.1}$$

**Lemma 0.5 (Nygaard graded pieces by Sen weight).** For $j\ge0$ let $D_j\subseteq B/u$ be the image of $N^jB$ under the divided Frobenius $y\mapsto y^p/u^j\bmod u$. Then
$$N^jB/N^{j+1}B\ \xrightarrow{\ \sim\ }\ D_j=(\operatorname{Fil}_j^{\rm conj})_{-j}=(\operatorname{Fil}_{j+e}^{\rm conj})_{-j}\quad(0\le e\le p-1),\qquad S_j\subseteq D_j ,$$
and $S_j=D_j=\bigoplus_{|\nu|=j}A\,\bar w^\nu$ for $j<p$.

*Proof (sketch).* Let $B^{(1)}=B\otimes_{k[[u]],F}k[[u]]=\bigoplus_{e=0}^{p-1}B\otimes u^e$, with relative Frobenius $b\otimes u^e\mapsto b^pu^e$. By [BS, Thm. 12.2] applied to $\Delta^{(1)}=\varphi_{\mathfrak S}^*\Delta$ and reduced modulo $p$ (the graded pieces $\operatorname{Fil}_i^{\rm conj}\bar\Delta_R$ are $p$-torsion-free, so $\{x:\varphi(x)\in(E^i,p)\}=N^{\ge i}\Delta^{(1)}+p\Delta^{(1)}$ by induction on $i$), the Nygaard step is $N^{\ge i}B^{(1)}=\{x:\varphi_{\rm rel}(x)\in u^iB\}$ and $\varphi_{\rm rel}/u^i$ maps it onto $\operatorname{Fil}_i^{\rm conj}(B/u)$. Now $b^p\in B_0$ and $u^e\in B_e$, and $u^iB$ is $\Theta$-stable; so the condition splits into Sen weights, $N^{\ge i}B^{(1)}=\bigoplus_eN^{i-e}B\otimes u^e$, and the image is $\bigoplus_eD_{i-e}$ with $D_{i-e}\subseteq(B/u)_{-(i-e)}$. Comparing with $\operatorname{Fil}_i=\bigoplus_e(\operatorname{Fil}_i)_{e-i}$ gives $D_j=(\operatorname{Fil}_{j+e})_{-j}$. Injectivity on $N^j/N^{j+1}$ is the definition. If $a\in\operatorname{Fil}^j$, write $a=Fb$ ($A^\flat$ is perfect); then $s(b)\in N^jB$ and $\operatorname{lt}_j(a)=s(b)^p/u^j\bmod u\in D_j$. For $j<p$ the digit monomials of conjugate degree $\le j$ and weight $-j$ are the $x^\rho\bar w^\nu$ with $|\nu|=j$, and $a\bar w^\nu=\operatorname{lt}_j(\tilde aT^\nu)$. $\square$

So $S_m$ is the part of the $m$-th Nygaard graded piece of $B$ that is represented by perfect elements, $S_m=\{y^p/u^m\bmod u:y\in N^mB\cap s(A^\flat)\}$.

**Lemma 0.6 (periodicity; Koszul–Bockstein elements).** Let $J=(F\tilde f_1,\dots,F\tilde f_g)\subseteq A^\flat$.

1. If $a=\sum_kF\tilde f_k\cdot a_k'$ with $v(a_k')\ge v(a)-p+1$ for all $k$, then $a^+=\sum_kT_k^{\,p}a_k'$ satisfies $v(a^+)=v(a)+p$ and $\operatorname{lt}_{v(a)+p}(a^+)=\operatorname{lt}_{v(a)}(a)$.
2. If $\mathfrak b\supseteq\mathfrak a$ (true in all the cases of 0.4), then $L\subseteq J$. Consequently $A\bar w^\nu\subseteq S_{|\nu|+tp}$ for $\nu\ne0$, $0\le t\le p-1$, and $\mathfrak j\subseteq S_{tp}$ for $1\le t\le p$.
3. $b_{kl}=F\tilde f_k\cdot T_l^{\,p}-F\tilde f_l\cdot T_k^{\,p}$ has $s(b_{kl})=u^{2p}\big(s(F\tilde f_k)w_{l,1}-s(F\tilde f_l)w_{k,1}\big)$. Hence the *Koszul–Bockstein class* $\beta_{kl}=\bar r_k^{\,p}\bar W_l-\bar r_l^{\,p}\bar W_k$ lies in $S_{2p}$.
4. For $\mu^g$: $F\tilde f_k=-\ell(T_k)$, $\beta_{kl}=0$, $v(b_{kl})=2p+1$ and $\operatorname{lt}_{2p+1}(b_{kl})=-\Delta_{kl}$, where $\Delta_{kl}=\bar w_k\bar W_l-\bar W_k\bar w_l\in S_{2p+1}$.

*Proof.* (1) By (0.1), $s(a^+)=u^ps(a)+u^{2p}\sum_kw_{k,1}s(a_k')$, and the second term lies in $u^{v(a)+p+1}B$. (2) $x_k^{1/p}\in(\bar r_l)+\mathfrak a^p$ lifts to $T_k^{1/p}\in(\tilde f_l)+(T^{1/p})^p+L$; applying $F$ gives $T_k\in J+L^2$, so $L\subseteq J+L^2$ and $L\subseteq J$ by Nakayama ($L$ is finitely generated and $A^\flat$ is $L$-adically complete). Write $T_k=\sum_lF\tilde f_l\,c_{kl}$. For $a_0=\tilde aT^\nu$ with $a\bar w^\nu\ne0$ and $c=|\nu|$, splitting off one factor $T_{k_0}$ gives coefficients of valuation $\ge c-1$, so $a_1=a_0^+$ exists; inductively $a_t=\sum_lT_l^{\,p}a^{(t)}_l$ with $v(a^{(t)}_l)\ge c-1+(t-1)(p-1)$, and rewriting one factor $T_l$ of each $T_l^{\,p}$ through $J$ gives coefficients for $a_t$ of valuation $\ge c-1+t(p-1)$, which is $\ge v(a_t)-p+1=c+(t-1)p+1$ as long as $t\le p-2$; so $a_{t+1}$ exists for $t\le p-2$. The same argument starting from $\tilde aT_k^{\,p}$, whose symbol is $a\bar r_k^{\,p}$ by (0.1), gives the second claim. (3) is (0.1) applied twice; $\operatorname{lt}_{2p}$ of the right-hand side is $\beta_{kl}$ because $s(F\tilde f_k)\equiv\bar r_k^{\,p}\pmod u$. (4) $\ell(T_k)=uw_k\varepsilon(T_k)$ with $\varepsilon(0)=1$, so $s(b_{kl})=u^{2p+1}\big(w_l\varepsilon(T_l)w_{k,1}-w_k\varepsilon(T_k)w_{l,1}\big)$, and $\bar w_l\bar W_k-\bar w_k\bar W_l\ne0$ (digit monomials). $\square$

**0.7 The model for $\mu^g$ used by the scripts.** For $G=\mu_{p^\infty}^g$ let $P=k[[x_1,\dots,x_g]]\subseteq A^\flat$ ($x_k=T_k$; twisted level $0$) and let $C\subseteq B$ be the closed $k[[u]]$-subalgebra generated by the $T_k$ and the $w_{k,l}$; $C$ is the $g$-fold completed tensor power of the one-variable envelope computed exactly by [`scripts/beta.py`](../../scripts/beta.py), and $C/u=k[\bar w_{k,l}]/(\bar w_{k,l}^{\,p})$ with the digit monomials $b_N=\prod_{k,l}\bar w_{k,l}^{\,N_{k,l}}$ ($N_k=\sum_lN_{k,l}p^l$) as basis. Then $B=\widehat\bigoplus_{\rho}T^\rho C$ ($\rho\in[0,1)^g\cap\mathbf Z[1/p]^g$); every $a\in A^\flat$ is $\sum_\rho T^\rho h_\rho(x)$ with $h_\rho\in P$, $v(a)=\min_\rho v(h_\rho)$, $v(x^M)=\sum_k\beta(M_k)$ with $\beta(M)=M+\lfloor(M-1)/(p-1)\rfloor$ (corrected; previously misprinted as $\sum_{j\ge0}\lfloor M/p^j\rfloor$), and
$$S_m=A\otimes_k\Sigma_m,\qquad\Sigma_m=\operatorname{lt}_m(\operatorname{Fil}^mP)\subseteq C/u .$$
Frobenius couples the $p^g$ slots $\rho=(\tau+\nu)/p$, $\nu\in[0,p)^g$: the $T^\tau$-component of $F(a)$ is $H_\tau=\sum_\nu x^\nu h_{(\tau+\nu)/p}(x^p)$. Hence $\mathcal M(m,j)=\bigoplus_\tau x^{\tau/p}\mathcal M'(m,j)$ with
$$\mathcal M'(m,j)=\Big\{(\operatorname{lt}_mh_\nu)_\nu\ :\ h_\nu\in\operatorname{Fil}^mP,\ v\Big(\sum_\nu x^\nu h_\nu(x^p)\Big)\ge pm+j\Big\}\subseteq\Sigma'_m:=\bigoplus_{\nu\in[0,p)^g}y^\nu\,\Sigma_m,\qquad y_k=x_k^{1/p},$$
independent of $\tau$ ("one slot family"). All dimensions quoted below for $\mu^g$ are $\dim_k\mathcal M'(m,j)$ or $\dim_k\Sigma_m$; they are computed exactly (finite linear algebra over $\mathbf F_p$, since $\operatorname{Fil}^{m+i}P$ contributes nothing to $\mathcal M'(m,pi)$) by [`scripts/symbols/mu_engine.py`](../../scripts/symbols/mu_engine.py). For $g=2$ write $\Delta=\Delta_{12}$.

## 1. Conjecture 5.1: the Frobenius image and the Bockstein character

**Conjecture 5.1.** Let $G$ be any connected $p$-divisible group over $W(k)$, $p$ odd.

* **(a)** $\varphi(B)\subseteq s(A^\flat)+u^pB$. Equivalently: $\tilde F(B/u)=\tilde F(A)$ in $B/u^p$; equivalently $B/u=A+\bar N_p$.
* **(b)** Consequently there is a unique ring homomorphism
$$\Psi\colon B/u\longrightarrow A/\mathfrak a^p,\qquad\Psi(\bar y)=\theta_0(b)\bmod\mathfrak a^p\ \text{ for any }b\in A^\flat\text{ with }y^p\equiv s(Fb)\pmod{u^p},$$
it extends the Bockstein character of symbol-image.md, Proposition 1.6, it is a retraction of $A\to B/u$ modulo $\mathfrak a^p$, $\ker\Psi=\bar N_p$, $\bar N_j=\mathfrak a^j+\bar N_p$ for $j\le p$, and $\tilde F=\iota\circ\Psi$ with $\iota\colon A/\mathfrak a^p\hookrightarrow B/u^p$, $\iota(c)=s(F\tilde c)\bmod u^p$. With the loss-one theorem,
$$\operatorname{im}\sigma_{n,1}=F^{n-1}_*\big(S_{p^{n-1}-1}\cap\ker\Psi\big)\qquad\text{for every }G\text{ and }n\ge2 .$$
* **(c)** On the generators of the chart, $\Psi(\bar w_{k,l})=\overline{\delta^l(f_k)}$, the image of $\delta^l(f_k)\in P_0$ in $A/\mathfrak a^p$, for all $l\ge0$.

**What it recovers.** $l=0$ in (c) is $\Psi(\bar w_k)=\bar r_k$ (Proposition 1.6). For $g=1$, (b) with $S_{p^{n-1}-1}=A\bar w^{p-1}$ is Theorem 4.2 of Q1-proofs. For $n=2$, $S_{p-1}=A\otimes\operatorname{Sym}^{p-1}$ and (b) is Theorem 2.4 with $i=1$. For $\mu^g$ monomials it is the condition $\sum_k\beta(\nu_k+\lfloor p\rho_k\rfloor)\ge p$.

**Proof sketch of (a), (b).** Let $y\in B$. Put $y_0=y$. Suppose $y_i\in N^iB$ with $y-y_i\in s(A^\flat)$ and $i<p$. By Lemma 0.5, $y_i^{\,p}/u^i\bmod u\in D_i=S_i$, so there is $a_i\in\operatorname{Fil}^i$ with $y_i^{\,p}-s(a_i)\in u^{i+1}B$; with $a_i=Fb_i$ put $y_{i+1}=y_i-s(b_i)\in N^{i+1}B$. After $p$ steps $y^p=s\big(F(b_0+\dots+b_{p-1})\big)+y_p^{\,p}$ with $y_p^{\,p}\in u^pB$. This is (a). For (b): if $s(Fb)\in u^pB$ then $b\in\mathcal N^p=\theta_0^{-1}(\mathfrak a^p)$ (symbol-image.md, Proposition 1.3 with $n=1$, and $K_{1,1}=\mathfrak a^p$), so $\Psi$ is well defined; it is a ring map because $\tilde F$ and $s\circ F$ are; $\ker\Psi=\ker\tilde F=\bar N_p$; on $a\in A$ take $b=\tilde a$. The only step not written out is the reduction modulo $p$ of [BS, Thm. 12.2] used in Lemma 0.5. A second route to (a) is Conjecture 5.2: in the divided-power basis there, $B/u=A\oplus(\text{span of }x^\rho\varpi^e,\ e\ne0)$ and the second summand lies in $\bar N_p$.

**(c) for $l=1$ (computation).** Apply $\delta$ to $\varphi(E)w_{k,1}=\delta(F_k)-w_k^{\,p}\delta(E)$ (the relation $\delta(Ew_k)=\delta(F_k)$), using $\delta(E)\equiv-1+pu^{p-1}$, $\delta(F_k)\equiv-\varphi(f_k)+pT_k^{\,p-1}f_k\pmod{p^2}$ and $\delta(a+pb)\equiv\delta(a)+\varphi(b)\pmod p$. Modulo $(p,u^p)$ one has $\delta(F_k)\equiv-f_k^{\,p}$ and $w_k^{\,p}\equiv f_k^{\,p}$, the binomial cross terms cancel ($\sum_{i=1}^{p-1}\tfrac1p\binom pi(-1)^i=0$), $\delta(w_k^{\,p}(1-pu^{p-1}))\equiv-u^{p(p-1)}w_k^{\,p^2}\equiv0$ and $T_k^{\,p(p-1)}\equiv0$; what remains is
$$w_{k,1}^{\,p}\equiv\varphi(\delta f_k)\equiv(\delta f_k)^p\pmod{(p,u^p)},$$
i.e. $\Psi(\bar w_{k,1})=\overline{\delta f_k}$. Replacing $f_k$ by $f_k-h(T_k-pf_k)$ changes both sides by the same amount, as it must. For $\mu$ one may take $F=[1+T]-1=\lim_j(1+T^{1/p^j})^{p^j}-1$ and $f=(T-F)/p$, so that $\delta(F)=\Lambda(F)$ with $\Lambda(X)=\sum_{i=1}^{p-1}\tfrac1p\binom piX^i$; the formula above then gives $\overline{\delta f}=\bar r+(\delta_X\Lambda)(x^{1/p})=\bar r$ in $A$ (all terms of $\delta_X\Lambda=(\Lambda(X)^p-\Lambda(X^p))/p$ have degree $\ge p$). So $\Psi(\bar w_1)=\Psi(\bar w_0)=\bar r$ for $\mu$, which is what the machine finds. For $l\ge2$ the statement is the natural extrapolation and is not derived.

**Evidence.**

| command | result |
|---|---|
| `python scripts/symbols/nygaard_image.py 3 20 15` | $F(C')\subseteq P+u^pC$: True (all digit monomials of conjugate degree $\le20$, $g=1$, $p=3$); $\Psi(\bar w_0)=\Psi(\bar w_1)=\Psi(\bar w_2)=2y+2y^2=-\ell(y)$ |
| `python scripts/symbols/nygaard_image.py 5 24 15` | True for conjugate degree $\le24$, $p=5$; $\Psi(\bar w_0)=\Psi(\bar w_1)=4y+3y^2+3y^3+4y^4=-\ell(y)$ |
| `python scripts/symbols/symbol_image.py 3 2 8 1`, `... 3 2 26 1`, `... 5 2 24 1` | $\dim\mathcal M'=42$, $51$, $295$: equal to $\dim(\Sigma'_m\cap\ker\Psi)$ computed from (c) with $\Psi(\Delta)=0$ (see Conjecture 5.6(d)) |

For $\mu^g$, (a) follows from the case $g=1$ because $C$ is a completed tensor product and $P+u^pC$ is multiplicatively closed in the relevant sense: $(P_1+u^pC_1)(P_2+u^pC_2)\subseteq P+u^pC$. The Lubin–Tate dual engine is exact only modulo $u^{p^2}$ and does not know $v_j^{\,p}$, so (a) cannot be tested there beyond the first-order part, where it is Proposition 1.6.

**Refutation.** (a) fails if for some $G$ and some digit monomial $\bar b$ the coefficient of $u^s$ ($0<s<p$) in $b^p$ is not the symbol of an element of $\operatorname{Fil}^sA^\flat$ after subtracting the lower terms; the first place to look is $\bar b=\bar w_{k,1}$ in a non-product group. (c) fails if $\Psi(\bar w_{k,2})\ne\overline{\delta^2f_k}$ in some chart; for $\mu$ this needs $f$ modulo $p^3$, which the scripts do not compute.

## 2. Conjecture 5.2: the Nygaard image is the divided-power filtration

By Lemma 0.2(3) of Q1-proofs, $B/u=\Delta_{A/W(k)}/p$ is, up to a Frobenius twist of the $k$-structure, $A_{\rm crys}(A)/p$, i.e. the divided-power envelope $\mathcal D$ of $L=(T_1,\dots,T_g)$ in $A^\flat$. In these terms $\operatorname{Fil}_0=A$ is the image $A^\flat/(T_1^{\,p},\dots,T_g^{\,p})$ of $A^\flat$, with $x^\rho\leftrightarrow T^{p\rho}$ (so $A\to\mathcal D$ is $a\mapsto\tilde a^p$), and $\mathcal D$ has the $k$-basis $T^\lambda\prod_k\gamma_{pn_k}(T_k)$, $\lambda\in[0,p)^g\cap\mathbf Z[1/p]^g$, $n\in\mathbf N^g$.

**Conjecture 5.2.** Let $G$ be any connected $p$-divisible group over $W(k)$, $p$ odd.

* **(a)** $\bar N_1=\ker F_{B/u}$ is the divided-power ideal $\bar L$ of $\mathcal D$ generated by $L$, and $\bar N_j=\bar L^{[j]}$ (the $j$-th divided power) for every $j\ge0$. In particular $\bar N_j\bar N_{j'}\subseteq\bar N_{j+j'}$, $\bar N_j\cap A=\mathfrak a^j$, and $\bigcap_j\bar N_j=0$.
* **(b)** There are elements $\varpi_{k,l}\in B/u$ ($1\le k\le g$, $l\ge0$) with
$$\varpi_{k,0}=\bar w_k-\bar r_k,\qquad\varpi_{k,l}\equiv c_l\,\bar w_{k,l}\ \bmod\operatorname{Fil}^{\rm conj}_{p^l-1}\ \ (c_l\in\mathbf F_p^\times),\qquad\varpi_{k,l}^{\,p}=0,\qquad\varpi_{k,l}\in\bar N_{p^{l+1}},$$
such that the monomials $x^\rho\varpi^e$ ($\rho\in[0,1)^g$, $0\le e_{kl}<p$) are a $k$-basis of $B/u$ and
$$\bar N_j=\operatorname{span}_k\Big\{x^\rho\varpi^e\ :\ \sum_k\lfloor p\rho_k\rfloor+p\sum_{k,l}e_{kl}p^l\ \ge j\Big\}.$$
* **(c)** Consequently
$$\bar N_j\cap A[\bar w]=\bigoplus_{\nu\in[0,p)^g}\mathfrak a^{(j-p|\nu|)_+}\,(\bar w-\bar r)^\nu,\qquad\bar N_j/\bar N_{j+1}\cong\Gamma^j_{A/\mathfrak a}\big(\mathfrak a/\mathfrak a^2\big),$$
where $\mathfrak a/\mathfrak a^2$ is free over $A/\mathfrak a=(B/u)/\bar N_1$ on the classes of $x_k^{1/p}$; one may take $\varpi_{k,l}=\gamma_{p^l}(\varpi_{k,0})$, the divided power in $\mathcal D$.

**What it recovers.** $\bar N_p\cap A[\bar w]=\ker\Psi$ (Proposition 1.6) is (c) with $j=p$: $\sum a_\nu\bar w^\nu=\sum_\mu\big(\sum_{\nu\ge\mu}\tbinom\nu\mu a_\nu\bar r^{\nu-\mu}\big)(\bar w-\bar r)^\mu$ lies in $\bar N_p$ iff the coefficient of $\mu=0$, which is $\Psi$, lies in $\mathfrak a^p$. The inclusion $\operatorname{im}\sigma_{n,i}\subseteq\bar N_{pi}\cap(B/u)_i$ (Q1-proofs, Theorem 5.2) becomes explicit. Conjecture 5.1(a),(b) follows: $B/u=A\oplus\operatorname{span}\{x^\rho\varpi^e,e\ne0\}$ and the second summand is in $\bar N_p$. Earlier descriptions of $\bar N_j$ through the generators $\bar w_{k,l}$ have to be read with $\varpi_{k,l}$ in place of $\bar w_{k,l}$: already $\bar w_k\notin\bar N_1$ when $\bar r_k^{\,p}\neq0$, while $\varpi_{k,0}\in\bar N_p$ always.

**Proof sketch.** (a) The Nygaard filtration of the crystalline prism, $N^{\ge j}A_{\rm crys}(A)=\{x:\varphi(x)\in p^jA_{\rm crys}(A)\}$, has image in $A_{\rm crys}(A)/p$ equal to the Hodge (divided-power) filtration [BMS2, §8]. The base change $u\mapsto0$ from $(\mathfrak S,(E))$ to $(W(k),(p))$ identifies $\operatorname{gr}^j_N$ on both sides with $\operatorname{Fil}^{\rm conj}_j$ of the same ring $B/u$ (the conjugate filtration is compatible with base change), so by induction on $j$ the image of $N^{\ge j}\Delta^{(1)}$ in $B/u$ is the image of $N^{\ge j}A_{\rm crys}(A)$. Finally $N^jB$ and $N^{\ge j}\Delta^{(1)}/p$ have the same image in $B/u$ by the weight splitting in the proof of Lemma 0.5. Two points are not written out: the compatibility of the Frobenius twists in the two comparisons, and the statement of [BMS2] in the form used. (b), (c) then follow from the structure of the divided-power envelope of a regular sequence: $\bar L^{[j]}$ is spanned by the $T^\lambda\gamma_{pn}(T)$ with $\sum_k\lfloor\lambda_k\rfloor+p|n|\ge j$; $\gamma_{p^{l+1}}(T_k)^p=0$; and $\bar w_k-\bar r_k\in\bar N_p\cap\operatorname{Fil}_1=\mathfrak a^p\oplus\bigoplus_lA\gamma_p(T_l)$ with $(\bar w_k-\bar r_k)^p=0$ by Proposition 1.6, the matrix of coefficients being invertible because the $\bar w_k$ are a basis of $\operatorname{gr}_1$.

**Evidence.** `python scripts/symbols/nygaard_image.py p cmax jmax` computes $\bar N_j\cap\operatorname{Fil}_c$ for $\mu$, $g=1$, by brute force from the definition (unknown lifts $y_0+uy_1+u^2y_2+\dots$, so that $y^p=\sum_tu^{pt}y_t^{\,p}$; one slot family) and compares its codimension in $\operatorname{Fil}_c$ with the count $\#\{(\nu,n):0\le\nu<p,\ n\le c,\ \nu+pn<j\}$ predicted by (b).

| command | result |
|---|---|
| `python scripts/symbols/nygaard_image.py 3 20 15` | codimension $=$ prediction for all $1\le j\le15$, $0\le c\le20$ |
| `python scripts/symbols/nygaard_image.py 5 24 15` | codimension $=$ prediction for all $1\le j\le15$, $0\le c\le24$ |

For $p=3$, $c\ge2$ the codimensions are $1,2,3,4,5,6,7,8,9$ for $j=1,\dots,9$, and for $c=0$ they are $1,2,3,3,\dots$ ($\bar N_j\cap A=\mathfrak a^j$, $\mathfrak a^3=0$).

**Refutation.** A single $G$, $j$ and first-order class with $a(\bar w-\bar r)^\nu\in\bar N_j$ but $a\notin\mathfrak a^{j-p|\nu|}$ refutes (c); for $\mu^2$ this can be tested with `symbol_image.py --nyg` (which computes $\Sigma'_m\cap\bar N_{2p}$ assuming 5.1). (b) is refuted if the codimension count fails for some $c$, $j$ in the brute-force script with $g=1$ and larger $c$.

## 3. Conjecture 5.3: the excess (and the failure of lift independence)

The first open question of symbol-image.md asked whether $\mathcal M(m,pi)=S_m\cap\bar N_{pi}$ for $i\ge2$. It is false.

**Proposition 5.3.1 (lift independence fails).** Let $g=1$ (any height) and $p\ge5$. Then $\operatorname{im}\sigma_{2,2}=0$, i.e. $\mathcal M(p-2,2p)=0$, while
$$S_{p-2}\cap\bar N_{2p}\ \supseteq\ \operatorname{Ann}_A(\bar r^{\,p-3})\cdot\bar w^{\,p-2}\ \ne0 .$$
*Proof.* $\sigma_{n,i}=0$ for $i\ge2$ by Theorem 4.2 of Q1-proofs, and $S_{p-2}=A\bar w^{p-2}$ (Lemma 0.5). Put $\varpi=\bar w-\bar r\in\bar N_p$ (Proposition 1.6). If $a\bar r^{\,p-3}=0$ then $a\bar w^{p-2}=a\sum_{c\ge2}\binom{p-2}c\bar r^{\,p-2-c}\varpi^c$, and $\varpi^c\in\bar N_{2p}$ for $c\ge2$ because $\bar N_p\bar N_p\subseteq\bar N_{2p}$ (multiply lifts). Since $\bar r=-x^{1/q}\varepsilon$, the element $x^{1-(p-3)/q}\ne0$ annihilates $\bar r^{\,p-3}$. $\square$

By Conjecture 5.2(c) the inclusion is an equality. The machine confirms it and shows the same phenomenon for $g=2$ (one slot family; `--nyg` computes $\Sigma'_m\cap\bar N_{2p}$):

| command | $\dim\mathcal M'(m,2p)$ | $\dim\Sigma'_m\cap\bar N_{2p}$ |
|---|---|---|
| `python scripts/symbols/symbol_image.py 5 1 3 2 [--nyg]` | $0$ | $2$ (the classes $y^3\bar w^3$, $y^4\bar w^3$) |
| `python scripts/symbols/symbol_image.py 5 2 3 2 [--nyg]` | $65$ | $72$ |
| `python scripts/symbols/symbol_image.py 3 2 1 2 [--nyg]` | $5$ | $5$ |
| `python scripts/symbols/symbol_image.py 3 2 4 2 [--nyg]` | $14$ | $14$ |
| `python scripts/symbols/symbol_image.py 3 2 7 2 [--nyg]` | $23$ | $23$ |
| `python scripts/symbols/symbol_image.py 3 3 1 2 [--nyg]` | $42$ | $42$ |

So for $p=3$ no failure occurs at $j=2p$ in the range computed; for $p\ge5$ it occurs already for $n=2$.

**Proposition 5.3.2 (the obstruction class).** Let $\bar y\in\mathcal M(m,p)=S_m\cap\bar N_p$ and $a\in\operatorname{Fil}^m$ with $\operatorname{lt}_m(a)=\bar y$. Then $v(Fa)\ge pm+p$; put $\kappa(a)=s(Fa)/u^{p(m+1)}\bmod u^p\in B/u^p$. For $a'\in\operatorname{Fil}^{m+1}$, $\kappa(a+a')=\kappa(a)+\tilde F(\operatorname{lt}_{m+1}a')$, and for $0\le j'\le p$
$$\bar y\in\mathcal M(m,p+j')\iff\kappa(a)\in\tilde F(S_{m+1})+u^{j'}(B/u^p),\qquad\bar y\in\bar N_{p+j'}\iff\kappa(a)\in\tilde F(B/u)+u^{j'}(B/u^p).$$
*Proof.* $s(F(a+a'))=s(Fa)+s(a')^p$ and $s(a')^p/u^{p(m+1)}=(s(a')/u^{m+1})^p$. $\bar y\in\mathcal M(m,p+j')$ iff $v(F(a+a'))\ge pm+p+j'$ for some $a'\in\operatorname{Fil}^{m+1}$; $\bar y\in\bar N_{p+j'}$ iff $(s(a)/u^m+ub)^p=s(Fa)/u^{pm}+u^pb^p\in u^{p+j'}B$ for some $b\in B$. $\square$

So lift independence at level $2p$ fails exactly when some $\kappa(a)$ lies in $\tilde F(B/u)$ but not in $\tilde F(S_{m+1})$ modulo $u^p$; under Conjecture 5.1 these are $\iota(A/\mathfrak a^p)$ and $\iota(\Psi(S_{m+1}))$, and in Proposition 5.3.1 $\Psi(S_{p-1})=(\bar r^{\,p-1})\subsetneq A$. Iterating, $\mathcal M(m,j)$ is determined by $\operatorname{Fil}^m/\operatorname{Fil}^{m+\lceil j/p\rceil}$ and $F$; in particular $\operatorname{im}\sigma_{n,i}$ only involves the symbol modules $S_{p^{n-1}-i},\dots,S_{p^{n-1}-1}$. What replaces lift independence is the following.

**Conjecture 5.3 (the excess is intrinsic).** For every connected $G$, all $m,m'\ge0$ and all $j\ge0$,
$$\mathcal M(m,j)\cap S_{m'}=\mathcal M(m',j)\cap S_m\qquad\text{inside }B/u .$$
Equivalently: $e_m(\bar y)=e_{m'}(\bar y)$ for $\bar y\in S_m\cap S_{m'}$, so the excess is a function $e\colon\bigcup_mS_m\to\mathbf Z_{\ge0}\cup\{\infty\}$. Equivalently: for $\bar y\in S_m$, $e_m(\bar y)\ge j$ if and only if $\bar y$ has a lift $y\in N^jB$ with $u^{m'}y\in s(A^\flat)$ for some $m'$.

**What it recovers.** For $j\le p$ it is the loss-one theorem (both sides are $S_m\cap S_{m'}\cap\bar N_j$). For $g=1$ and the stage levels $m=p^{n-1}-i$, $j=pi$, $i\ge2$, both sides vanish by Theorem 4.2. It does not say that $e$ is computed by $\bar N_\bullet$ (Proposition 5.3.1), nor that $S_m\subseteq S_{m'}$ (Conjecture 5.4(b)).

**Evidence** ($\mu^g$, one slot family, all $p^g$ slots; only $m\equiv m'\pmod p$ is relevant, by Sen weights). Stage pairs with `python scripts/symbols/n_dependence.py p g i n n+1`, which tests $\mathcal M'(m_n,pi)=\mathcal M'(m_{n+1},pi)\cap\Sigma'_{m_n}$ for $m_n=p^{n-1}-i$:

| $(p,g)$ | $i$ | $(m_n,m_{n+1})$ | $\dim\mathcal M'(m_n,pi)$, $\dim\mathcal M'(m_{n+1},pi)$ | result |
|---|---|---|---|---|
| $(3,2)$ | 1 | $(2,8)$, $(8,26)$ | $24,42$; $42,51$ | equal |
| $(3,2)$ | 2 | $(1,7)$, $(7,25)$ | $5,23$; $23,68$ | equal |
| $(3,2)$ | 3 | $(0,6)$, $(6,24)$ | $0,10$; $10,73$ | equal |
| $(3,2)$ | 4 | $(5,23)$ | $0,24$ | equal |
| $(5,2)$ | 1, 2, 3, 4 | $(4,24)$, $(3,23)$, $(2,22)$, $(1,21)$ | $120,295$; $65,265$; $16,216$; $0,176$ | equal |
| $(3,3)$ | 1, 2, 3 | $(2,8)$, $(1,7)$, $(0,6)$ | $156,453$; $42,285$; $0,161$ | equal |

General pairs with `python scripts/symbols/excess_pairs.py p g i m m'` ($j=pi$), which tests the displayed identity; the last column is the common dimension of $\mathcal M'(m)\cap\Sigma'_{m'}$, $\mathcal M'(m')\cap\Sigma'_m$ and $\mathcal M'(m)\cap\mathcal M'(m')$:

| $(p,g)$ | $j$ | pairs $(m,m')$ | common dimension |
|---|---|---|---|
| $(3,2)$ | 3 | $(2,5)$, $(8,11)$, $(5,14)$, $(11,17)$ | $24$, $42$, $24$, $42$ |
| $(3,2)$ | 6 | $(1,4)$, $(4,7)$, $(7,10)$, $(4,10)$, $(7,13)$, $(10,16)$ | $5$, $14$, $14$, $14$, $23$, $32$ |
| $(3,2)$ | 9 | $(3,6)$, $(6,9)$, $(6,12)$, $(9,15)$ | $10$, $10$, $10$, $37$ |
| $(3,2)$ | 12 | $(5,8)$, $(8,11)$, $(8,14)$ | $0$, $15$, $15$ |
| $(5,2)$ | 5 | $(4,9)$, $(11,16)$ | $120$, $111$ |
| $(5,2)$ | 10 | $(3,8)$, $(6,11)$, $(8,13)$ | $65$, $89$, $90$ |
| $(5,2)$ | 15 | $(2,7)$ | $16$ |
| $(3,3)$ | 3 | $(2,5)$, $(5,8)$ | $156$, $237$ |
| $(3,3)$ | 6 | $(1,4)$, $(4,7)$, $(7,10)$ | $42$, $204$, $204$ |

All 28 general pairs and all 14 stage pairs pass. The pairs $(7,10)$ for $(p,g)=(3,2)$ and $(3,3)$ and $(11,16)$ for $(5,2)$ are ones with $\Sigma_m\not\subseteq\Sigma_{m'}$ (the intersections $\Sigma'_m\cap\Sigma'_{m'}$ have dimension $27<36$, $243<324$ and $125<150$), so the identity is tested where it is not a statement about an inclusion. The Lubin–Tate dual engine (exact modulo $u^{p^2}$) cannot reach $j>p$ beyond $n=2$, so there is no evidence outside $\mu^g$ and $g=1$.

**Refutation.** One pair $m\equiv m'$, one $j>p$ and one class $\bar y\in S_m\cap S_{m'}$ with $\bar y\in\mathcal M(m',j)\smallsetminus\mathcal M(m,j)$; `excess_pairs.py` prints "NO" in that case. The cheapest untested region is $p=3$, $g=2$, $j\ge15$ and $p=5$, $g=2$, $j\ge15$ with $m'\ge m+2p$.

## 4. Conjecture 5.4: the symbol modules $S_m$

$S=\bigoplus_mS_m=\operatorname{gr}_v(A^\flat)$ is a graded ring with $S_0=A$, and Lemma 0.5 bounds it from above: $S_m\subseteq D_m=(\operatorname{Fil}^{\rm conj}_m)_{-m}$, with equality for $m<p$. Lemma 0.6 gives lower bounds. The conjecture describes what is in between.

**Conjecture 5.4.** Let $G$ be connected, $p$ odd.

* **(a) First-order part.** For every $m\ge1$,
$$S_m\cap A[\bar w]\ =\ \bigoplus_{\substack{\nu\in[0,p)^g\smallsetminus\{0\}\\ |\nu|\le m,\ |\nu|\equiv m\ (p)}}A\,\bar w^\nu\ \ \oplus\ \ \begin{cases}\mathfrak j&\text{if }p\mid m\\0&\text{otherwise,}\end{cases}\qquad\mathfrak j=(\bar r_1^{\,p},\dots,\bar r_g^{\,p}) .$$
In particular the first-order symbols are monomial with unrestricted coefficients, and $S_m\cap A[\bar w]$ depends only on $m\bmod p$ once $m\ge g(p-1)$.
* **(b) Eventual monotonicity.** $S_m\subseteq S_{m+tp}$ for all $m\ge1$ and all $t\ge2$. (For $t=1$ this is false, see below.) Hence for each residue $c$ modulo $p$ the union $S^{(c)}_\infty=\bigcup_{m\equiv c}S_m$ is a directed union, an $A$-submodule of $(B/u)_{-c}$, and $S_\infty=\bigoplus_{c\in\mathbf F_p}S_\infty^{(c)}$ is a subring of $B/u$.
* **(c) The second-order part of $S_{2p}$.** $S_{2p}=\big(S_{2p}\cap A[\bar w]\big)\oplus\sum_{k<l}A\,\beta_{kl}$, with the Koszul–Bockstein classes $\beta_{kl}=\bar r_k^{\,p}\bar W_l-\bar r_l^{\,p}\bar W_k$ of Lemma 0.6. In particular $S_{2p}\subseteq A[\bar w]$ when $\mathfrak j=0$.
* **(d) $G=\mu^2$: the $\Delta$-rule.** Let $\Delta=\bar w_1\bar W_2-\bar W_1\bar w_2$ and let $\mathcal R\subseteq C/u$ be the $k$-subalgebra generated by $\bar w_1,\bar w_2,\Delta$. For $m\ge1$, $\Sigma_m\cap\mathcal R$ is spanned by the elements $\Delta^\alpha\bar w^\nu$, $(\alpha,\nu)\ne(0,0)$, such that
$$t:=m-(2p+1)\alpha-|\nu|\ \in\ p\,\mathbf Z_{\ge0},\qquad\text{and}\quad t\ne p\ \text{ if }\nu=0 .$$
Moreover $\Sigma_m\subseteq\mathcal R$ whenever $m\equiv-1\pmod p$. Consequently, for $m=pt'-1$,
$$\Sigma_m=\bigoplus_{\alpha=0}^{\min(p-1,\lfloor(t'-1)/2\rfloor)}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2)\quad\text{except that }\Delta^{p-1}\text{ is missing when }t'=2p,$$
and $\Sigma^{(-1)}_\infty=\bigoplus_{\alpha=0}^{p-1}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2)$ has dimension $p(p+1)/2$.

**What it recovers.** For $m<p$, (a) is $S_m=\bigoplus_{|\nu|=m}A\bar w^\nu$ (Lemma 0.5), the statement behind Theorem 2.4. For $g=1$, where $S_m\subseteq A\bar w^{m\bmod p}$, (a) says $S_m=A\bar w^{m\bmod p}$ for $p\nmid m$ and $S_m=\mathfrak j=(x^{p/q})$ for $p\mid m$, $m\ge p$; the first is what makes the bound of symbol-image.md, §1, an equality in Theorem 4.2. The monomial classes $x^\rho\bar w^\nu$ of the $\mu^g$ tables are first-order classes in the sense of (a).

**What is proved.** "$\supseteq$" in (a) for $|\nu|\le m\le|\nu|+p(p-1)$ and for $\mathfrak j$ with $p\le m\le p^2$, when $\mathfrak b\supseteq\mathfrak a$ (Lemma 0.6(2)). $\beta_{kl}\in S_{2p}$ and, for $\mu^g$, $\Delta_{kl}\in S_{2p+1}$ (Lemma 0.6(3),(4)). (b) for those classes of $S_m$ to which Lemma 0.6(1) applies. Everything else is numerical. The mechanism behind the exception $t=1$ in (b) and $t\ne p$ in (d) is visible in Lemma 0.6: the classes $\beta_{kl}$, $\Delta_{kl}$ are symbols of the Koszul syzygies $b_{kl}$ of the regular sequence $(F\tilde f_k)$, and the periodicity operator $a\mapsto a^+$ needs a presentation $a=\sum F\tilde f_ka_k'$ with $v(a_k')\ge v(a)-p+1$, which the defining presentation $b_{kl}=F\tilde f_kT_l^{\,p}-F\tilde f_lT_k^{\,p}$ does not provide.

**Evidence.** Tables of $\Sigma_m$ for $\mu^g$: `python scripts/symbols/sigma_table.py p g T out.pkl`, then `python scripts/symbols/analyze_sigma.py out.pkl` and `python scripts/symbols/delta_rule.py out.pkl`.

| $(p,g,T)$ | $\dim\Sigma_m$, $0\le m<T$ | (a) | $\Sigma_m\not\subseteq\Sigma_{m+p}$ at | (b) | (d) |
|---|---|---|---|---|---|
| $(3,2,90)$ | 1,2,3,2,3,3,2,4,5,5,5,5,5,6,6,7,9,5,9,9,6,9,9,6,9,9,6,9,9,6,10,11,6,12,13,6,13,14,6,15,16,6,17,17,6,18,19,6,20,21,6,21,21,6,21,21,6,21,21,6,21,22,6,23,24,6,25,25,6,26,27,6,28,29,6,29,30,6,31,32,6,33,33,6,33,33,6,33,33,6 | holds, all $m$ | $m=7,14,30,37,45,61,69,76$ | holds: every $\Sigma_m$ is in $\Sigma_{m'}$ for all $m'\equiv m$, $m+2p\le m'<T$ | holds, all $m$ |
| $(5,2,126)$ | 1,2,3,4,5,4,5,5,5,5,4,6,7,8,9,9,9,10,10,9,9,10,11,12,12,13,15,14,15,12,15,15,15,16,14,18,19,20,19,14,21,21,20,20,15,23,24,24,25,14,27,27,26,25,15,27,27,26,25,15,27,27,26,25,15,27,27,26,25,15,27,27,26,25,15,27,27,26,25,15,28,29,29,29,15,32,33,32,31,15,33,34,34,34,15,37,38,38,37,15,39,39,39,39,15,42,43,43,43,15,45,45,44,44,15,47,48,48,48,15,51,51,50,49,15,52 | holds, all $m$ | $m=11,22,33,44,80,91,102,113$ | holds | holds, all $m$ |
| $(3,3,27)$ | 1,3,6,7,9,9,8,12,17,23,24,25,26,27,31,42,54,40,56,54,46,66,69,64,71,70,65 | holds, all $m$ | $m=7,14,21$ | holds | not applicable ($g=3$; the naive extension fails at $m=24$, see R6) |

In the class $m\equiv-1$ the dimensions for $(3,2)$ are $3,3,5,5,6,5,6,6,\dots$ ($m=2,5,\dots$; the dip at $m=17=2p^2-1$ is the missing $\Delta^2$, where $t=p$), and for $(5,2)$ they are $5,5,9,9,12,12,14,14,15,14$ and then $15$ throughout ($m=4,\dots,124$; the dip at $m=49=2p^2-1$ is the missing $\Delta^4$); in both cases $\Sigma_m\subseteq\mathcal R$ for every $m\equiv-1$ in range. In particular $\Sigma_{124}=\bigoplus_{\alpha=0}^4\Delta^\alpha\operatorname{Sym}^{4-\alpha}$ for $p=5$ (the stage level of $n=4$, $i=1$). The first four failures of $\Sigma_m\subseteq\Sigma_{m+p}$ for $(5,2)$ are at $m=(2p+1)\alpha$, the first appearance of $\Delta^\alpha$. The table $(5,2,126)$ takes 8 minutes and about 8 GB of memory; $(3,2,90)$ takes 41 seconds. In the other residue classes the dimensions grow, and classes outside $\mathcal R$ occur from $m=18$ on for $p=3$ and from $m=30$ on for $p=5$ (for instance $\bar w_1\bar w_2^{\,2}\bar W_2^{\,2}=\Delta\,\bar w_2^{\,2}\bar W_2\in\Sigma_{18}$ for $p=3$; digits $\bar w_{k,2}$ occur from $m=33$).

Lubin–Tate dual of degree $d$ (so $g=d-1$; $d=3$ is a non-product group of dimension $2$), twisted level $K$, all $m<p^2$: `python scripts/symbols/lt_symbols.py p d K [mmax]`.

| $(p,d,K)$ | (a) for | (c) at $m=2p$ | inclusions |
|---|---|---|---|
| $(3,2,2)$ | $m\le8$: holds | holds (no $\beta$) | $S_m\subseteq S_{m+p}$ for $m+p\le8$ |
| $(3,3,1)$, $(3,3,2)$ | $m\le8$: holds | holds: $S_6=$ first order $\oplus\ x_1^{1/p}A\,\bar v_1$ (dimensions $24+6$, $216+54$) | $S_m\subseteq S_{m+p}$ for $m+p\le8$ |
| $(3,4,1)$ | $m\le8$: holds | holds: $234+36$ | $S_m\subseteq S_{m+p}$ for $m+p\le8$ |
| $(5,3,1)$ | $m\le24$: holds | holds: $120+20$ | $S_{10}\not\subseteq S_{15}$, $S_{10}\subseteq S_{20}$; all other $S_m\subseteq S_{m+p}$, $S_m\subseteq S_{m+2p}$ in range hold |

Here the coordinates are indexed by $0,\dots,g-1$ and $\bar v_l=\bar W_l$ in the notation of the LT-dual note; $\beta_{0l}=-x_{g-1}^{1/p}\bar v_l$ and $\beta_{kl}=0$ for $1\le k<l$; the failure $S_{10}\not\subseteq S_{15}$ is the class $\beta_{01}$, the analogue for $\mathfrak j\ne0$ of $\Delta\in\Sigma_{2p+1}\smallsetminus\Sigma_{3p+1}$.

**Refutation.** (a): a non-monomial first-order symbol, or a monomial $a\bar w^\nu$ with $|\nu|\le m$ missing from $S_m$, in any of the three engines at larger $m$ (the scripts print "MISMATCH" or a non-empty list). (b): some $m$ and $t\ge2$ with $S_m\not\subseteq S_{m+tp}$; the table for $(3,2)$ with $T>90$ is the cheapest test. (c): a class of $S_{2p}$ involving $\bar W$ outside $\sum A\beta_{kl}$, e.g. for a product $\mathrm{LT}_h\times\mu$. (d): a failure of the rule for $(3,2)$, $m\ge90$ or $(5,2)$, $m\ge126$.

## 5. Conjecture 5.5: dependence on $n$

By Corollary 1.4 of symbol-image.md the untwisted image $\mathcal M(p^{n-1}-i,pi)\subseteq B/u$ depends on $n$ only through the level $m_n=p^{n-1}-i$. It does depend on $n$, and it does not stabilise at $n=2g-1$ (for $\mu^2$, $p=3$, $i=1$ the dimensions per slot family are $24,42,51$ for $n=2,3,4$).

**Conjecture 5.5.** Let $G$ be connected, $i\ge1$ and $n'\ge n\ge2$ with $p^{n-1}\ge i$. Then, as subsets of $B/u$,

* **(a) monotonicity:** $\mathcal M(p^{n-1}-i,pi)\subseteq\mathcal M(p^{n'-1}-i,pi)$;
* **(b) the growth comes from the symbol module only:** $\mathcal M(p^{n-1}-i,pi)=\mathcal M(p^{n'-1}-i,pi)\cap S_{p^{n-1}-i}$.

In terms of the graded pieces: $\operatorname{gr}^{(i)}_n:=K_n^{(i)}/K_n^{(i-1)}\cong F^{n-1}_*\mathcal M(m_n,pi)$ embeds into $\operatorname{gr}^{(i)}_{n'}$ after untwisting, with image the classes whose symbol already exists at level $m_n$.

**Reduction.** (a) and (b) follow from Conjectures 5.3 and 5.4(b): $m_{n'}-m_n=p\cdot p^{n-2}(p^{n'-n}-1)$ and $p^{n-2}(p^{n'-n}-1)\ge2$ for $n'>n$, so $S_{m_n}\subseteq S_{m_{n'}}$ by 5.4(b), and then $\mathcal M(m_n,pi)=\mathcal M(m_n,pi)\cap S_{m_{n'}}=\mathcal M(m_{n'},pi)\cap S_{m_n}$ by 5.3. For $i=1$ only 5.4(b) is needed (loss-one theorem). Monotonicity in $m$ along a residue class is false in general: for $\mu^2$, $p=3$, $\dim\mathcal M'(m,3)=24,24,42,42,51,42$ for $m=2,5,8,11,14,17$, because $\Delta^2\in\Sigma_{14}\smallsetminus\Sigma_{17}$; the stage levels $m_n$ avoid the exceptional step $t=1$ of 5.4(b).

**What it recovers.** $g=1$: $\mathcal M(m_n,p)=\operatorname{Ann}(\mathfrak p^{p-1})\bar w^{p-1}$ for all $n\ge2$ and $\mathcal M(m_n,pi)=0$ for $i\ge2$ (Theorem 4.2), so both statements hold with equality. $n=2$ versus $n=3$: the image of Theorem 2.4 persists at all higher $n$.

**Evidence.** The table of stage pairs in Section 3 (`python scripts/symbols/n_dependence.py p g i n n+1` prints "monotone: yes" and "intrinsic excess: yes" in all 14 cases: $(p,g)=(3,2)$, $i\le4$, $n\le4$; $(5,2)$, $i\le4$, $n\le3$; $(3,3)$, $i\le3$, $n\le3$). For $\mu^2$, $p=3$, $i=1$, $n=5$: $\Sigma_{80}=\Sigma_{26}$ by the table of Section 4, hence $\mathcal M(80,3)=\mathcal M(26,3)$ by the loss-one theorem.

**Refutation.** A stage pair with "monotone: NO" or "intrinsic excess: NO" in `n_dependence.py`; the first untested ones are $(p,g,i,n)=(3,2,i,4\to5)$ and $(5,2,i,3\to4)$, which need $u$-adic precision $p^n$ and are out of reach of the present engine for $i\ge2$.

## 6. Conjecture 5.6: the main conjecture

Let $B^\natural=\{y\in B:u^my\in s(A^\flat)\text{ for some }m\ge0\}=\{s(a)/u^m:a\in\operatorname{Fil}^m\}$, a multiplicatively closed subset of $B$ containing $s(A^\flat)$ (it is not obviously closed under addition, because $u\notin s(A^\flat)$), and for $i\ge1$ let
$$\mathcal J_i=\text{image in }B/u\text{ of }\ N^{pi}B\cap B^\natural\cap B_i\ =\bigcup_{m\equiv-i\ (p)}\mathcal M(m,pi)\ \subseteq\ S_\infty^{(-i)}\cap\bar N_{pi} .$$
$\mathcal J_i$ is defined by $\Delta_R/p$, its Frobenius and the Sen weight alone; there is no $n$ in it. The two descriptions agree: $y=s(a)/u^m$ has weight $-m$, and $y\in N^{pi}B$ means $v(Fa)\ge pm+pi$. As a union of the $A$-modules $\mathcal M(m,pi)$ it is stable under $A$, and $\mathcal J_i\mathcal J_{i'}\subseteq\mathcal J_{i+i'}$.

**Conjecture 5.6 (main conjecture).** Let $G$ be a connected $p$-divisible group over $W(k)$, $p$ odd, $n\ge2$ and $1\le i\le p^{n-1}$.

* **(a)** $\ \operatorname{im}\sigma_{n,i}=F^{n-1}_*\big(S_{p^{n-1}-i}\cap\mathcal J_i\big)$, and $\mathcal J_i$ is an $A$-submodule of $B/u$ (the union defining it is directed).
* **(b)** $\ \mathcal J_1=S^{(-1)}_\infty\cap\ker\Psi$, with $\Psi\colon B/u\to A/\mathfrak a^p$ the Bockstein character of Conjecture 5.1.
* **(c)** The first-order part of $\mathcal J_1$ is
$$\mathcal J_1\cap A[\bar w]=\Big\{\sum_{\nu\in[0,p)^g,\ |\nu|\equiv-1\ (p)}a_\nu\bar w^\nu\ :\ \sum_\nu a_\nu\bar r^\nu\in\mathfrak a^p\Big\},$$
and its part with $|\nu|\le p^{n-1}-1$ is the first-order part of $\mathcal M(p^{n-1}-1,p)$, the untwisted image of $\sigma_{n,1}$ (all $\nu$ occur as soon as $p^{n-1}-1\ge g(p-1)$).
* **(d)** For $G=\mu^2$ (notation of Conjecture 5.4(d); $\Psi(\Delta)=0$):
$$\operatorname{im}\sigma_{n,1}=F^{n-1}_*\Big(\big(A\otimes\operatorname{Sym}^{p-1}(\bar w_1,\bar w_2)\big)\cap\ker\Psi\ \oplus\ \bigoplus_{\alpha=1}^{\alpha(n)}A\otimes\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2)\Big),\qquad\alpha(n)=\min\Big(p-1,\frac{p^{n-2}-1}2\Big).$$
So the loss-one image of $\mu^2$ is constant for $n\ge4$ and equal to $F^{n-1}_*\mathcal J_1$, with $\mathcal J_1=\ker\Psi$ on the free $A$-module $A\otimes\bigoplus_{\alpha=0}^{p-1}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}$ of rank $p(p+1)/2$.

**Logical status.** The formula in (a) follows from Conjecture 5.3 with $j=pi$: if $\bar y\in S_m\cap\mathcal M(m',pi)$ then $\bar y\in\mathcal M(m,pi)$. Conversely it implies 5.3 for the pairs (stage level, any level) and $j=pi$. The module property follows from 5.3 and 5.4(b), which make the union directed. (b) follows from the loss-one theorem and Conjecture 5.1(a),(b). (c) follows from (b) and 5.4(a) by Proposition 1.6. (d) follows from (b), 5.4(d) and 5.1(c) for $l=1$ (which gives $\Psi(\bar W_k)=\bar r_k$, hence $\Psi(\Delta)=\bar r_1\bar r_2-\bar r_2\bar r_1=0$). For $i\ge2$ the conjecture does not give $\mathcal J_i$ in closed form: by Proposition 5.3.1 it is strictly smaller than $S_\infty^{(-i)}\cap\bar N_{pi}$ in general, and by R3 below its first-order part is not given by the Bockstein lift. The first-order Koszul classes show why: $\kappa_{kl}=\bar r_l\bar w_k-\bar r_k\bar w_l\in S_1\cap\ker\Psi$ has $\Psi$-lift identically zero, but for $\mu^2$ its excess is finite ($p+1\le e<2p$ for $p=3$: it is the symbol of $x_1^{\,p}\ell(x_2)-\ell(x_1)x_2^{\,p}$, of valuation $2p+1$ at level $m=1$, and it is not in $\mathcal M'(1,6)$).

**What it recovers.** $g=1$: $S_\infty^{(-1)}=A\bar w^{p-1}$ and $\ker\Psi=\{a\bar w^{p-1}:a\bar r^{\,p-1}=0\}=\operatorname{Ann}(\mathfrak p^{p-1})\bar w^{p-1}$, which is Theorem 4.2; $\mathcal J_i=0$ for $i\ge2$. $n=2$: $S_{p-i}=A\otimes\operatorname{Sym}^{p-i}$ and (a) says that the image of Theorem 2.4 is $\mathcal J_i\cap(A\otimes\operatorname{Sym}^{p-i})$. $\mu^g$, $i=1$, monomial first-order classes: (c) is the condition $\sum_k\beta(\nu_k+\lfloor p\rho_k\rfloor)\ge p$. The non-monomial classes with symbols outside $A\otimes T^\bullet(\omega)$ recorded in symbol-image.md are of the type in (d): at twisted level $0$, $p=3$, $n=4$ the images have dimension $3,5,4$ for $i=1,2,3$, and for $i=1$ the image is spanned by $\Delta\bar w_2=b_{(1,4)}-b_{(3,2)}$, $\Delta\bar w_1=b_{(2,3)}-b_{(4,1)}$ and $\Delta^2=b_{(2,6)}+b_{(4,4)}+b_{(6,2)}$ (`python scripts/symbols/symbol_image.py 3 2 26 1 --level0 --show`; for $n=3$, `... 3 2 8 1 --level0 --show` gives $\Delta\bar w_1,\Delta\bar w_2$).

**Evidence for (d).** `python scripts/symbols/mu2_loss_one.py p n` compares $\mathcal M'(p^{n-1}-1,p)$ with the right-hand side as subspaces of $\Sigma'_m$ (one slot family).

| $(p,n)$ | $m$ | $\alpha(n)$ | $\dim\mathcal M'(m,p)$ | prediction | result |
|---|---|---|---|---|---|
| $(3,2)$ | 2 | 0 | 24 | $24+0$ | EQUAL |
| $(3,3)$ | 8 | 1 | 42 | $24+18$ | EQUAL |
| $(3,4)$ | 26 | 2 | 51 | $24+27$ | EQUAL |
| $(5,2)$ | 4 | 0 | 120 | $120+0$ | EQUAL |
| $(5,3)$ | 24 | 2 | 295 | $120+175$ | EQUAL |

For $(3,5)$ the equality holds by Section 5 ($\Sigma_{80}=\Sigma_{26}$). For $(5,4)$ it holds by the loss-one theorem and the table $(5,2,126)$ of Section 4: $\Sigma_{124}=\bigoplus_{\alpha\le4}\Delta^\alpha\operatorname{Sym}^{4-\alpha}$, $\Psi(\bar W_k)=\bar r_k$ by the machine (Section 1), hence $\dim\mathcal M'(124,5)=120+250=370$ as predicted. So (d) is confirmed for $p=3$, $n\le5$ and $p=5$, $n\le4$, which includes the stable range $n\ge4$.

**Evidence for (c).** For $\mu^g$ only the constant terms of the coefficients $a_\nu$, $|\nu|=p-1$, enter the condition, so (c) predicts first-order parts of dimension $27-3$, $125-5$ and $243-6$ per slot family for $(p,g)=(3,2)$, $(5,2)$, $(3,3)$ and $n\ge3$. These are the bracketed numbers $24$, $120$, $237$ in the column $i=1$ of the next table.

**Data for $i\ge2$** (targets for a closed formula; $\dim\mathcal M'(p^{n-1}-i,pi)$ per slot family, in brackets its first-order part; from `symbol_image.py p g m i`):

| $(p,g)$ | $n$ | $i=1$ | $i=2$ | $i=3$ | $i=4$ |
|---|---|---|---|---|---|
| $(3,2)$ | 2 | 24 [24] | 5 [5] | 0 | |
| $(3,2)$ | 3 | 42 [24] | 23 [14] | 10 [10] | 0 |
| $(3,2)$ | 4 | 51 [24] | 68 [14] | 73 [10] | 24 [0] |
| $(5,2)$ | 2 | 120 [120] | 65 [65] | 16 [16] | 0 |
| $(5,2)$ | 3 | 295 [120] | 265 [90] | 216 [66] | 176 [54] |
| $(3,3)$ | 2 | 156 [156] | 42 [42] | 0 | |
| $(3,3)$ | 3 | 453 [237] | 285 [204] | 161 [161] | |

The first-order parts are constant in $n$ once all monomials of 5.4(a) are present ($14$ and $10$ for $(3,2)$, $i=2,3$), in agreement with 5.3; for $(3,2)$, $i=2$, $n\ge3$ the $14$ first-order classes are $y^\mu\bar w_1^{\,2}\bar w_2^{\,2}$ ($\mu\ne0$; $8$ classes), the $5$ classes of $n=2$ ($y^{(1,2)}\bar w_2$, $y^{(2,1)}\bar w_1$, $y^{(1,2)}\bar w_1-y^{(2,1)}\bar w_2$, $y^{(2,2)}\bar w_1$, $y^{(2,2)}\bar w_2$) and $\bar w_1^{\,2}\bar w_2^{\,2}+y^{(2,1)}\bar w_2$.

**Refutation.** (a): the same as for 5.3 and 5.5. (b): a class of $S_{p^{n-1}-1}\cap\ker\Psi$ outside $\operatorname{im}\sigma_{n,1}$ would contradict the loss-one theorem, so only 5.1 can fail. (d): a stage level $m=p^{n-1}-1$ with $\Sigma_m\ne\bigoplus_{\alpha\le\alpha(n)}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}$; the first untested ones are $m=242$ for $p=3$ and $m=624$ for $p=5$, and $p=7$, $n=3$ ($m=48$).

## 7. Log of refuted guesses and blocked routes

**Refuted guesses.**

* **R1. Lift independence, $\mathcal M(m,pi)=S_m\cap\bar N_{pi}$ for $i\ge2$** (question 1 of symbol-image.md, §2). False: Proposition 5.3.1 (every one-dimensional $G$, $p\ge5$, $n=2$, $i=2$); machine: $0$ against $2$ for $\mu$, $p=5$, and $65$ against $72$ for $\mu^2$, $p=5$, $m=3$. Not refuted for $p=3$, $j=2p$ in the range computed. Replaced by Conjecture 5.3.
* **R2. $S_m\subseteq S_{m+p}$.** False: $\mu^2$ at $m=7,14,30,37,45,61,69,76$ ($p=3$, $m<90$) and $m=11,22,33,44,80,91,102,113$ ($p=5$, $m<126$); $\mu^3$ at $m=7,14,21$; Lubin–Tate dual, $p=5$: $S_{10}\not\subseteq S_{15}$. The classes responsible for the first failures are $\Delta^\alpha$ (at $m=(2p+1)\alpha$) and $\beta_{01}$. Replaced by Conjecture 5.4(b) (step $tp$, $t\ge2$).
* **R3. The Bockstein-lift formula for the first-order part of $\mathcal M(m,j)$:** "$\sum a_\nu\bar w^\nu\in\mathcal M(m,j)$ iff $v\big(F\sum\tilde a_\nu\tilde f^\nu\big)\ge j$ for suitable lifts $\tilde a_\nu$". Correct for $j=p$ (Proposition 1.6). False for $j\ge2p$: `python scripts/symbols/first_order_excess.py 3 2 1 2` gives $5$ against $8$, `... 3 2 7 2` gives $14$ against $17$, `... 3 2 6 3` gives $10$ against $9$ with neither space containing the other (sum $13$). Two causes: the Koszul classes $\bar r_l\bar w_k-\bar r_k\bar w_l$ have zero lift but finite excess, and corrections from $\operatorname{Fil}^{m+1}$ in other slots raise the excess of classes whose obvious lift is bad (the class $y^{(1,2)}\bar w_2$ of $\mathcal M'(1,6)$ is the symbol of $T_1^{1/3}T_2^{5/3}-T_1T_2$).
* **R4. $\bar N_j$ in terms of the generators $\bar w_{k,l}$**, i.e. $\bar N_j\cap A[\bar w]=\bigoplus_\nu\mathfrak a^{(j-p|\nu|)_+}\bar w^\nu$. False as soon as $\bar r_k\notin\mathfrak a^p$: $\Psi(\bar w_k)=\bar r_k$, so $\bar w_k\notin\bar N_p$. Correct with $\varpi_{k,0}=\bar w_k-\bar r_k$ (Conjecture 5.2(c)).
* **R5. $v$ is monomial on $P=k[[x_1,x_2]]$** ($\operatorname{Fil}^mP$ spanned by the $x^M$ with $\sum\beta(M_k)\ge m$). False: $x_1^{\,p}\ell(x_2)-\ell(x_1)x_2^{\,p}$ has monomials of valuation $p+2$ and valuation $2p+1$; its symbol is $-\Delta$. Consequently the set of monomial symbols in $\operatorname{im}\sigma_{n,i}$ is larger than the set of symbols of monomials: the rule $\sum_k\beta(\nu_k+\lfloor p\rho_k\rfloor)\ge pi$ describes the latter only (for $p=3$, $n=2$, $i=2$ the symbol $y^{(1,2)}\bar w_2$ occurs although $\beta(1)+\beta(3)=5<6$).
* **R6. The $\Delta$-rule for $g=3$** (Conjecture 5.4(d) with $\Delta_{kl}$ and $|\alpha|$). False at $p=3$, $m=24$: $\dim\Sigma_{24}=71$, $\dim(\Sigma_{24}\cap\mathcal R)=61$, predicted $54$ (`delta_rule.py` on the table $(3,3,27)$). Stated for $g=2$ only.
* **R7. Symbols in $\Sigma_m$ have conjugate degree $\le m/2$.** False: $\Delta^2\bar w^\nu\in\Sigma_{16}$ ($p=3$, $|\nu|=2$) has conjugate degree $10$. The correct bound is $m$ (Lemma 0.5).
* **R8. $\Psi(\bar w_{k,l})=\bar r_k$ for all $l$.** True for $\mu$ (machine, and Section 1 for $l=1$); not chart-independent when $\mathfrak j\ne0$: $f_k\mapsto f_k-h(T_k-pf_k)$ changes $\Psi(\bar w_{k,1})$ by $\bar h^p\bar r_k^{\,p}$ and leaves $\bar r_k$ unchanged. Replaced by Conjecture 5.1(c).
* **R9. Coefficients of first-order symbols at higher levels lie in powers of $\mathfrak j$** ($S_m\cap A[\bar w]=\sum_b\mathfrak j^b\otimes\operatorname{Sym}^{m-pb}$). False for the Lubin–Tate dual and for $\mathrm{LT}_2$: the coefficients of $\bar w^\nu$, $\nu\ne0$, are unrestricted for all $m<p^2$; $\mathfrak j$ only occurs in degree $\nu=0$ (Conjecture 5.4(a)).
* **R10. Monotonicity of $\mathcal M(m,p)$ in $m$ along a residue class.** False: $\dim\mathcal M'(14,3)=51>42=\dim\mathcal M'(17,3)$ for $\mu^2$, $p=3$. Only the stage levels are monotone (Conjecture 5.5).
* **R11. Stabilisation at $n=2g-1$** (refuted before this thread) is confirmed false for $\mu^2$: $42\ne51$ between $n=3$ and $n=4$ at $i=1$. For $\mu^2$ and $i=1$ the image is constant from $n=4$ on (Conjecture 5.6(d)); for $i\ge2$ the symbol modules at the stage levels keep growing ($\dim\Sigma_m=2,4,9,32$ for $m=1,7,25,79$, $p=3$).

**Blocked routes.**

* **B1.** The Lubin–Tate dual engine (`scripts/lt_dual/envelope.py`) is exact only modulo $u^{p^2}$, since $v_j^{\,p}$ needs the second Witt components of the generators. So for a non-product group only $S_m$, $m<p^2$, and $n=2$ are reachable; Conjectures 5.1(a), 5.3 and 5.5 have no numerical support outside $\mu^g$ and $g=1$.
* **B2.** $n=5$ for $p=3$ and $n=4$ for $p=5$ need the one-variable envelope to $u$-adic precision $p^n$ with all $p^g$ slots; not attempted for $i\ge2$. The table of $\Sigma_m$ alone is cheaper (41 s for $(3,2,90)$, 8 min for $(5,2,126)$) and gives $i=1$ through the loss-one theorem.
* **B3.** A closed formula for $\mathcal J_i$, $i\ge2$. Tried: the Bockstein lift (R3); a crystalline lifting of symbols through $B/u\cong A_{\rm crys}(A)/p$; a $q$-de Rham model in which $\operatorname{Fil}^m$ is cut out by $q$-divided differences at the nodes $q^j-1$. The last two stayed heuristic and were not validated against the tables.
* **B4.** A proof of 5.4(a),(b) by the periodicity operator alone: Lemma 0.6(1) needs presentations through $J$ with coefficients of valuation $\ge v(a)-p+1$; the crude induction stops at $t=p-1$, and the operator is not defined on Koszul syzygies.
* **B5.** $\Psi(\bar w_{k,l})$ for $l\ge2$ (Conjecture 5.1(c)): the computation of Section 1 has not been pushed to $\delta^3$; a machine test for $\mu$ needs $f$ modulo $p^{l+1}$.
* **B6.** $\mathfrak b=\mathfrak p$ (the Bockstein ideal is the ideal of $pT_pG_k$) is known for $g=1$ and $\mu^g$ only; Lemma 0.6(2) and the statements using $\mathfrak j$ are formulated with $\mathfrak b$ for that reason.

## References

* [BS] B. Bhatt, P. Scholze, *Prisms and prismatic cohomology*.
* [BMS2] B. Bhatt, M. Morrow, P. Scholze, *Topological Hochschild homology and integral $p$-adic Hodge theory*, §8.
* [symbol-image.md](symbol-image.md); [Q1-proofs](../conjectures/Q1-proofs.md); [LT-dual note](../lt-dual-diagonal-filtration.md).
