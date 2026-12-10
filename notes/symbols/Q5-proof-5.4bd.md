# Q5, Conjecture 5.4 (b) and (d): a character formula for the symbol valuation of $\mu^g$, periodicity, and the $\Delta$-rule

This note works on parts (b) (eventual monotonicity) and (d) (the $\Delta$-rule for $\mu^2$) of Conjecture 5.4 of [Q5](Q5-symbol-image-conjectures.md). Parts (a), (c) are not used. Notation is that of Q5, §0, in particular 0.7 (the model $P\subseteq A^\flat$, $C\subseteq B$, $\Sigma_m=\operatorname{lt}_m(\operatorname{Fil}^mP)\subseteq C/u$, $S_m=A\otimes_k\Sigma_m$).

**Results.**

* **Theorem A (character formula).** For $h\in P=k[[x_1,\dots,x_g]]$ let $c_n(h)$, $n\in\mathbf Z_{\ge0}^g$, be the Mahler coefficients of the function $a\mapsto h(\epsilon^{a_1}-1,\dots,\epsilon^{a_g}-1)$ on $\mathbf Z_p^g$, with values in $\mathcal O_{\mathbf C}^\flat$ ($\epsilon=(1,\zeta_p,\zeta_{p^2},\dots)$, $\varpi=\epsilon^{1/p}-1$). Then $v(h)=\min_n\big(\operatorname{ord}_\varpi c_n(h)-|n|\big)/(p-1)$, and $\operatorname{lt}(h)$ is the leading form of the Mahler expansion, read in $C/u\hookrightarrow\Gamma_k(t_1,\dots,t_g)$ (divided powers). This turns the symbol valuation of $\mu^g$ into $p$-adic analysis on $\mathbf Z_p^g$.
* **Theorem B (periodicity).** For $\mu^g$ and $p\ge g+2$: $\Sigma_m\subseteq\Sigma_{m+tp}$ for all $m\ge1$, $t\ge g$. The shift is realized by multiplication by $R(X_1^{p-1},\dots,X_g^{p-1})$, $X_k=\ell(x_k)$, for any form $R$ of degree $t$ with $R(1_S)=1$ for all nonempty $S\subseteq\{1,\dots,g\}$; such forms exist exactly for $t\ge g$. **Hence Conjecture 5.4(b) holds for $\mu^2$ and $p\ge5$**, and for $\mu^1$ (also with $t=1$). For $\mu^2$, $p=3$ a second-order variant (Theorem B$'$) gives $\Sigma_m\subseteq\Sigma_{m+9j}$ ($m\ge1$, $j\ge1$).
* **Theorem C (lower bound in the $\Delta$-rule).** For $\mu^2$ and $p\ge5$: $\Delta^\alpha\bar w^\nu\in\Sigma_m$ whenever $t=m-(2p+1)\alpha-|\nu|\in p\mathbf Z_{\ge0}$ and $t\ne p$ if $\nu=0$. For $p=3$ the same holds, using in addition four explicit exact valuations (computer-assisted, exact by Theorem A).
* **Upper bounds in (d)** (that nothing else lies in $\Sigma_m\cap\mathcal R$, and $\Sigma_m\subseteq\mathcal R$ for $m\equiv-1$) are **not proved**. §5 rewrites them through Theorem A in the Mahler digits; the exact missing statement is (U) in §5.4.

Throughout, $p$ is odd, $g\ge1$, $v(\cdot)$ is the valuation of $\mathcal O^\flat_{\mathbf C}$ normalized by $v(p^\flat)=1$ (so $v(\varpi)=1/(p-1)$), and for a multi-index $n$, $|n|=\sum n_k$, $\binom an=\prod_k\binom{a_k}{n_k}$, $\gamma_n=\prod_k\gamma_{n_k}(t_k)$.

## 0. Setting and a correction

**0.1 The model.** $P=k[[x_1,\dots,x_g]]$, $C=\widehat\bigotimes_kC_1$ where $C_1=D_{\mathfrak S}/p$ and $D_{\mathfrak S}=\mathfrak S[Z]\{(Z-1)/E\}^\wedge$ is the prismatic envelope over the Breuil–Kisin prism $(\mathfrak S,E)=(W(k)[[u]],u-p)$, with $x=Z-1$, $w=w_0=(Z-1)/E$, $w_l=\delta^l(w)$ reduced mod $p$. This is the model of Q5, 0.7: [`scripts/mu_envelope.py`](../../scripts/mu_envelope.py) computes exactly $w_j=\delta^j((Z-1)/E)$ with $\varphi(x)=(1+x)^p-1$. The map $s\colon P\to C$ is $x_k\mapsto T_k=uw_{k,0}$; $v(h)=\operatorname{ord}_us(h)$, $\operatorname{lt}_m(h)=s(h)/u^m\bmod u$ for $v(h)\ge m$; $C/u=k[\bar w_{k,l}]/(\bar w_{k,l}^{\,p})$ with the digit monomials $b_N$ as basis. In $C_1$ (Q1-proofs, Lemma 0.2(1), with $\delta(E)\equiv-1$ and $\delta(Z-1)\equiv\ell(x)$):
$$w^p=u^pw_1-\ell(x),\qquad \ell(X)=\sum_{i=1}^{p-1}(-1)^{i-1}X^i/i. \tag{0.1}$$
$C$ is $u$-torsion free and $u$-adically complete, and $C/u$ has the $k$-basis $(b_N)$; hence $C=\widehat\bigoplus_Nk[[u]]\tilde b_N$ for any lifts $\tilde b_N$, and $\operatorname{ord}_u(\sum c_N\tilde b_N)=\min_N\operatorname{ord}_u c_N$.

**0.2 Correction to Q5, 0.7.** The formula $\beta(M)=\sum_{j\ge0}\lfloor M/p^j\rfloor$ stated there for $v(x^M)$ is a misprint. The correct value (diagonal-graded-pieces, Prop. 3.2, and `mu_engine.py`) is
$$v(x^M)=\beta(M)=M+\Big\lfloor\frac{M-1}{p-1}\Big\rfloor\quad(M\ge1),\qquad \operatorname{lt}(x^M)=\pm\bar w_0^{\,r+1}\ \text{ where } M-1=(p-1)a+r,\ 0\le r<p-1,$$
with sign $(-1)^a$. (The two agree for $M\le 2p-2$ and for $M=p^2$, but for instance $v(x^{2p-1})=2p+1$, while the misprinted formula gives $2p$.) This is also noted in [Q5-proof-5.3](Q5-proof-5.3.md).

## 1. Theorem A: the character formula

Let $\mathbf C$ be the completion of an algebraic closure of $W(k)[1/p]$, $\mathcal O^\flat=\mathcal O_{\mathbf C^\flat}$ (it contains $k$), $\mathfrak m^\flat$ its maximal ideal, $\bar k=\mathcal O^\flat/\mathfrak m^\flat$, $A_{\rm inf}=W(\mathcal O^\flat)$, $\epsilon=(1,\zeta_p,\zeta_{p^2},\dots)\in\mathcal O^\flat$, $\mu=[\epsilon]-1$, $\mu'=[\epsilon^{1/p}]-1$, $\xi=\mu/\mu'=\sum_{i=0}^{p-1}[\epsilon^{1/p}]^i$, $\varpi=\epsilon^{1/p}-1=\mu'\bmod p$. Then $\epsilon-1=\varpi^p$, $v(\varpi)=1/(p-1)$ and $\xi\equiv\mu'^{\,p-1}\pmod p$.

For a continuous function $f\colon\mathbf Z_p^g\to\mathcal O^\flat$ write $f(a)=\sum_nc_n(f)\binom an$ (Mahler expansion; $c_n(f)=(\nabla^nf)(0)$ with $\nabla_k$ the unit forward difference in $a_k$; $c_n\to0$) and put
$$v_M(f)=\inf_n\Big(v(c_n(f))-\frac{|n|}{p-1}\Big),\qquad \mathcal M=\{f:v_M(f)\ge0\}.$$
For $f\in\mathcal M$ let $\rho(f)=\sum_n\overline{c_n(f)/\varpi^{|n|}}\,\gamma_n\in\widehat\Gamma_{\bar k}(t_1,\dots,t_g)=\prod_n\bar k\gamma_n$ (bar = residue in $\bar k$).

**Lemma 1.1.** $\mathcal M$ is a ring, $v_M(fg)\ge v_M(f)+v_M(g)$, and $\rho\colon\mathcal M\to\widehat\Gamma_{\bar k}(t)$ is a ring homomorphism with kernel $\{f:c_n(f)\varpi^{-|n|}\in\mathfrak m^\flat\ \forall n\}$.

*Proof.* $\binom an\binom am=\sum_{\max(n,m)\le j\le n+m}e_{nmj}\binom aj$ with $e_{nmj}\in\mathbf Z$ and $e_{n,m,n+m}=\binom{n+m}n$ (compare leading coefficients in $a$). The coefficient of $\binom aj$ in $fg$ is a finite sum $\sum c_n(f)c_m(g)e_{nmj}$ over $n,m\le j\le n+m$, of valuation $\ge v_M(f)+v_M(g)+|n+m|/(p-1)\ge v_M(f)+v_M(g)+|j|/(p-1)$, and modulo $\varpi^{|j|}\mathfrak m^\flat$ only $j=n+m$ survives. So $\rho(fg)=\sum_{n,m}\bar c_n\bar c'_m\binom{n+m}n\gamma_{n+m}=\rho(f)\rho(g)$. $\square$

**1.2 The evaluation map.** The map $\mathfrak S\to A_{\rm inf}$, $u\mapsto[p^\flat]$, is a map of prisms $(\mathfrak S,(E))\to(A_{\rm inf},([p^\flat]-p))$, and $([p^\flat]-p)=(\xi)=\ker\theta$. Prismatic envelopes of regular sequences are flat and commute with base change of prisms [BS, Prop. 3.13], so $D:=D_{\mathfrak S}\widehat\otimes_{\mathfrak S}A_{\rm inf}=A_{\rm inf}[Z]\{(Z-1)/\xi\}^\wedge$ (the element $(Z-1)/([p^\flat]-p)$ is $\eta^{-1}(Z-1)/\xi$ with $\eta=([p^\flat]-p)/\xi\in A_{\rm inf}^\times$). Reducing mod $p$ and using that $k[[u]]\to\mathcal O^\flat$, $u\mapsto p^\flat$, is flat, $D/p=C_1\widehat\otimes_{k[[u]]}\mathcal O^\flat=\widehat\bigoplus_N\mathcal O^\flat\tilde b_N$; we extend $\operatorname{ord}_u$ to $v_C(\sum c_N\tilde b_N)=\min_Nv(c_N)$. For $a\in\mathbf Z_p$, $[\epsilon]^a-1=\mu\sum_{n\ge1}\binom an\mu^{n-1}\in\xi A_{\rm inf}$, so by the universal property of the envelope there is a unique $\delta$-$A_{\rm inf}$-algebra map $D\to A_{\rm inf}$ with $Z\mapsto[\epsilon]^a$. Together they give $\operatorname{ev}\colon D\to\operatorname{Map}(\mathbf Z_p,A_{\rm inf})$ (a map of $\delta$-rings, pointwise structure).

**Lemma 1.2 (the integral Mahler lattice).** $\mathcal M^A=\{f\colon\mathbf Z_p\to A_{\rm inf}\text{ continuous}:\ c_n(f)\in\mu'^{\,n}A_{\rm inf}\ \forall n\}$ is a closed $\delta$-subring of $\operatorname{Map}_{\rm cont}(\mathbf Z_p,A_{\rm inf})$ ($A_{\rm inf}$ with its $(p,\mu')$-adic topology), and $\operatorname{ev}(D)\subseteq\mathcal M^A$.

*Proof.* Ring: as in Lemma 1.1, since $j\le n+m$. Closed: each $c_n$ is a finite combination of values. $\delta$-stable: $c_j(f)$ only depends on $f(0),\dots,f(j)$, which agree with those of the finite sum $f_{\le j}=\sum_{n\le j}c_n\binom an$; so it suffices to treat finite sums, and since $\delta(x+y)=\delta(x)+\delta(y)-\sum_{0<i<p}p^{-1}\binom pix^iy^{p-i}$ and $\mathcal M^A$ is a ring, single terms $c\binom an$, $c=\mu'^{\,n}b$. Pointwise, $\delta(c\binom an)=\delta(c)\binom an+c^p\,\big(\binom an-\binom an^p\big)/p$. First, $\delta(\mu'^{\,n}b)=\mu'^{\,n}\big(\xi^n\varphi(b)-\mu'^{\,n(p-1)}b^p\big)/p\in\mu'^{\,n}A_{\rm inf}$ because $\varphi(\mu')=\mu=\mu'\xi$ and $\xi^n\varphi(b)\equiv\mu'^{\,n(p-1)}b^p\pmod p$. Second, $(\binom an-\binom an^p)/p$ is an integer-valued polynomial of degree $\le np$, i.e. $\sum_{j\le np}d_j\binom aj$ with $d_j\in\mathbf Z_p$, and $c^p=\mu'^{\,np}b^p\in\mu'^{\,j}A_{\rm inf}$ for $j\le np$. Generators: constants lie in $\mathcal M^A$; $[\epsilon]^{\pm a}=\sum\binom an([\epsilon^{\pm1}]-1)^n$ and $[\epsilon^{\pm1}]-1\in\mu A_{\rm inf}\subseteq\mu'A_{\rm inf}$; $([\epsilon]^a-1)/\xi=\sum_{n\ge1}\binom an\mu^n/\xi$ with $\mu^n/\xi=\mu'^{\,n}\xi^{n-1}$. So the $\delta$-$A_{\rm inf}$-subalgebra generated by $Z^{\pm1}$ and $(Z-1)/\xi$ maps into $\mathcal M^A$, and so does its completion $D$, because $\mathcal M^A\cong\prod_n\mu'^{\,n}A_{\rm inf}$ is $(p,\mu')$-adically complete and $(p,\xi)=(p,\mu'^{\,p-1})$ up to radical. $\square$

Reducing mod $p$ ($\mathcal M^A/p=\prod\varpi^n\mathcal O^\flat$), and taking the completed tensor product over the $g$ variables, we get a ring map
$$\operatorname{ev}\colon C\widehat\otimes_{k[[u]]}\mathcal O^\flat\longrightarrow\mathcal M\qquad(\text{functions on }\mathbf Z_p^g),\qquad \operatorname{ev}(s(h))(a)=h(\epsilon^{a_1}-1,\dots,\epsilon^{a_g}-1)\ \ (h\in P),$$
since $s(x_k)=Z_k-1\mapsto\epsilon^{a_k}-1$. We write $f_h=\operatorname{ev}(s(h))$.

**Lemma 1.3 (the unit).** $\eta=([p^\flat]-p)/\xi$ satisfies $\eta\equiv-1$ modulo $(p,\mathfrak m^\flat)$; equivalently $p^\flat=-\varpi^{p-1}(1+z)$ with $z\in\mathfrak m^\flat$.

*Proof.* Mod $p$, $\eta=p^\flat/\varpi^{p-1}$, a unit of $\mathcal O^\flat$. Its $p$-th root $p^{\flat1/p}/\varpi^{(p-1)/p}$ is a ratio of elements of valuation $1/p<1$, so its residue can be computed after $x\mapsto x^\sharp\bmod p\in\mathcal O_{\mathbf C}/p$: $(p^{\flat})^{1/p}\mapsto p^{1/p}$, $\varpi^{1/p}=\epsilon^{1/p^2}-1\mapsto\zeta_{p^2}-1$. Hence $\bar\eta=\overline{(\zeta_{p^2}-1)^{p(p-1)}/p}^{\,-1}$. Now $(\zeta_{p^2}-1)^p=(\zeta_p-1)(1+O(p^{1-1/(p-1)}\cdot))$, so $\bar\eta^{-1}=\overline{(\zeta_p-1)^{p-1}/p}$, and $p=\prod_{i=1}^{p-1}(\zeta_p^i-1)\equiv(p-1)!(\zeta_p-1)^{p-1}$ modulo higher order, so $\overline{(\zeta_p-1)^{p-1}/p}=1/(p-1)!=-1$. $\square$

**Lemma 1.4 (reduced $\delta$).** For $f\in\mathcal M^A$ with $f(0)=0$ write $c_n(f)=\mu'^{\,n}\beta_n$ and $\rho(f)=\sum_{n\ge1}\bar\beta_n\gamma_n\in\widehat\Gamma_{\bar k}(t)$ (one variable). Then $\rho(\delta f)$ only depends on $\rho(f)$:
$$\rho(\delta f)=\bar\beta_1^{\,p}\gamma_1-\sum_{n\ge1}\bar\beta_n^{\,p}\,\overline{N'_n}\,\gamma_{pn}+Q\big((\bar\beta_n\gamma_n)_n\big),\qquad N'_n=\frac{(pn)!}{p\,(n!)^p},$$
where $Q((y_n))=\big(\sum y_n^p-(\sum y_n)^p\big)/p\in\mathbf Z[(y_n)]$ (evaluated in $\Gamma_{\bar k}(t)$). Moreover $\overline{N'_n}\ne0$ iff $n$ is a power of $p$.

*Proof.* Again reduce to finite sums $f=\sum_nx_n$, $x_n=\mu'^{\,n}\beta_n\binom an$, and $\delta(\sum x_n)=\sum\delta(x_n)+Q((x_n))$. By the proof of Lemma 1.2, $\delta(x_n)=\mu'^{\,n}\beta'_n\binom an+\mu'^{\,np}\beta_n^p(\binom an-\binom an^p)/p$ with $\beta'_n=(\xi^n\varphi(\beta_n)-\mu'^{\,n(p-1)}\beta_n^p)/p$. Write $\xi=\mu'^{\,p-1}+p\nu$, $\nu=\sum_{j<p-1}p^{-1}\binom p{j+1}\mu'^{\,j}\equiv1\bmod\mu'$; then $\beta'_n\equiv n\nu\mu'^{\,(n-1)(p-1)}\beta_n^p+\mu'^{\,n(p-1)}\delta(\beta_n)\pmod p$, whose residue is $\bar\beta_1^p$ for $n=1$ and $0$ for $n\ge2$. In the second term only $\binom a{np}$ survives $\rho$, with coefficient $-\beta_n^p$ times the leading coefficient ratio $(pn)!/(p\,n!^p)$. Products of $p$ terms $x_{n_1}\cdots x_{n_p}$ reduce, by Lemma 1.1, to $\prod\bar\beta_{n_i}\gamma_{n_i}$. Finally $v_p\big((pn)!/n!^p\big)=s_p(n)$ (Legendre), so $v_p(N'_n)=s_p(n)-1$. $\square$

**Proposition 1.5.** Let $\mathcal E=\rho\circ\operatorname{ev}$. It kills $\mathfrak m^\flat(C\widehat\otimes\mathcal O^\flat)$, and the induced $\bar{\mathcal E}\colon C/u\otimes_k\bar k\to\widehat\Gamma_{\bar k}(t_1,\dots,t_g)$ is the ring map with
$$\bar{\mathcal E}(\bar w_{k,0})=-t_k,\qquad\bar{\mathcal E}(\bar w_{k,1})=-t_k-\gamma_p(t_k),\qquad \bar{\mathcal E}(\bar w_{k,l})=c_l\gamma_{p^l}(t_k)+(\text{terms }\gamma_j(t_k),\ j<p^l),\ c_l\in\mathbf F_p^\times .$$
It is defined over $\mathbf F_p$, and it is injective: $\bar{\mathcal E}(b_N)=(\text{unit})\gamma_N+\sum_{N'<N}(\cdot)\gamma_{N'}$ (componentwise order on $N\in\mathbf Z_{\ge0}^g$, digit expansion $N_k=\sum_le_{kl}p^l$).

*Proof.* $\mathcal E$ kills $\mathfrak m^\flat$-multiples because $\operatorname{ev}$ is $\mathcal O^\flat$-linear (for an infinite sum $\sum c_N\tilde b_N$ with all $v(c_N)>0$, $\min v(c_N)$ is attained). One variable: $\operatorname{ev}(w)=\eta^{-1}([\epsilon]^a-1)/\xi=\eta^{-1}\sum_n\mu'^{\,n}\xi^{n-1}\binom an$, so $\rho=\bar\eta^{-1}\gamma_1=-\gamma_1$ (Lemma 1.3). Since $\operatorname{ev}$ is a $\delta$-map, $\operatorname{ev}(w_{l+1})=\delta(\operatorname{ev}(w_l))$, all vanish at $a=0$, and Lemma 1.4 gives $\rho(\operatorname{ev}w_1)=(-1)^p\gamma_1-(-1)^p\overline{(p-1)!}\gamma_p=-\gamma_1-\gamma_p$. Inductively, if $\rho(\operatorname{ev}w_l)=c_l\gamma_{p^l}+(\text{lower})$, then in Lemma 1.4 the term $-c_l^p\overline{N'_{p^l}}\gamma_{p^{l+1}}$ is nonzero, and every other term has index $<p^{l+1}$ (the products in $Q$ are not pure $p$-th powers, so their total index is $<p\cdot p^l$). Multiplicativity: $\gamma_{p^l}^{\,e}=\frac{(ep^l)!}{(p^l!)^e}\gamma_{ep^l}$ with a unit coefficient for $e<p$, and $\prod_l\gamma_{e_lp^l}=\binom{N}{e_0,e_1p,\dots}\gamma_N$ with a unit multinomial (no carries, Lucas). Lower terms have smaller total index. Tensor products of injective maps of $\bar k$-vector spaces are injective. $\square$

**Theorem A.** (i) For every $c\in C\widehat\otimes_{k[[u]]}\mathcal O^\flat$, $v_M(\operatorname{ev}c)=v_C(c)$, and if $v_C(c)=m$ then $\bar{\mathcal E}\big(\overline{c/(p^\flat)^m}\big)=\rho\big(\operatorname{ev}(c)/(p^\flat)^m\big)$.
(ii) For $h\in P$ let $H(Z)=h(Z-1)=\sum_iH_iZ^i$ ($h$ a polynomial; in general truncate in degree $>v(h)$). Then $c_n(h):=c_n(f_h)=\sum_iH_i\prod_k(\epsilon^{i_k}-1)^{n_k}=\varpi^{p|n|}S_n(h)$ with $S_n(h)=\sum_iH_i\prod_k[i_k]_\epsilon^{\,n_k}\in k[[\varpi^p]]$, $[i]_\epsilon=\sum_{s\ge0}\binom i{s+1}(\epsilon-1)^s$, and
$$v(h)=\min_n\frac{\operatorname{ord}_\varpi c_n(h)-|n|}{p-1}=\min_n\Big(|n|+\frac{\operatorname{ord}_\varpi S_n(h)}{p-1}\Big),\qquad \bar{\mathcal E}(\operatorname{lt}_mh)=(-1)^m\sum_{n}\operatorname{lc}_\varpi\big(c_n(h)\big)\,\gamma_n ,$$
the last sum over the $n$ attaining the minimum $m=v(h)$, $\operatorname{lc}_\varpi$ = leading coefficient in $k[[\varpi]]$.
(iii) In particular $\gamma_n$ occurs in $\bar{\mathcal E}(\Sigma_m)$ only if $|n|\le m$ and $|n|\equiv m\pmod p$ (because $\operatorname{ord}_\varpi c_n\in p\mathbf Z$ and $\operatorname{ord}_\varpi c_n\ge p|n|$).

*Proof.* (i) $v_M(\operatorname{ev}c)\ge v_C(c)$ since $\operatorname{ev}$ is $\mathcal O^\flat$-linear and lands in $\mathcal M$. If $v_C(c)=r$, pick $\lambda\in\mathcal O^\flat$ with $v(\lambda)=r$ and $c=\lambda c'$; the reduction of $c'$ in $C/u\otimes\bar k$ is nonzero, so by Proposition 1.5 $\rho(\operatorname{ev}c')\ne0$, i.e. some $c_n(\operatorname{ev}c')$ has valuation exactly $|n|/(p-1)$, and $v_M(\operatorname{ev}c)=r$. The second claim is Proposition 1.5 applied to $c'=c/(p^\flat)^m$. (ii) $h(\epsilon^a-1)=H(\epsilon^a)=\sum_iH_i\prod_k(1+(\epsilon^{i_k}-1))^{a_k}$ and expand binomially; $\epsilon^i-1=(\epsilon-1)[i]_\epsilon$ and $\epsilon-1=\varpi^p$. With (i): $v(h)=v_M(f_h)$, $v(c_n)=\operatorname{ord}_\varpi(c_n)/(p-1)$. For the leading term, $(p^\flat)^m=(-1)^m\varpi^{(p-1)m}(1+z)$ (Lemma 1.3), so $\rho(f_h/(p^\flat)^m)=(-1)^m\sum_n\overline{c_n/\varpi^{|n|+(p-1)m}}\gamma_n$. $\square$

**1.6 Examples.** (a) $g=1$, $h=x^M$: $c_n(x^M)=\sum_i\binom Mi(-1)^{M-i}(\epsilon^i-1)^n$ is the $M$-th finite difference at $0$ of $i\mapsto(\epsilon^i-1)^n$; the formula of 0.2 is recovered by the engine of 1.7 for all $M<60$, $p=3,5$. (b) $\bar{\mathcal E}(\Delta)=\bar{\mathcal E}(\bar w_1\bar W_2-\bar W_1\bar w_2)=t_1\gamma_p(t_2)-\gamma_p(t_1)t_2=\gamma_{(1,p)}-\gamma_{(p,1)}$. (c) $\bar{\mathcal E}(\bar w^\nu)=(-1)^{|\nu|}\nu!\,\gamma_\nu$ for $\nu\in[0,p)^g$.

**1.7 Numerical confirmation.** [`scripts/symbols/p54bd/mahler.py`](../../scripts/symbols/p54bd/mahler.py) implements (ii) (functionals $h\mapsto$ coefficient of $\varpi^{po}$ in $S_n(h)$, filtration by Gaussian elimination). Its tables of $\dim\Sigma_m$ coincide with those of the independent envelope engine `mu_engine.py` for $(p,g,T)=(3,1,20),(3,2,32),(5,2,24)$ (all $m<T$).

## 2. Coset calculus

For a continuous $F\colon\mathbf Z_p^g\to\mathcal O^\flat$ put, besides $v_M$,
$$v_{M'}(F)=\inf_n\Big(v(c_n(F))-\frac{p|n|}{p-1}\Big)\qquad(\text{the coarse lattice: weights }(\epsilon-1)^{|n|}=\varpi^{p|n|}),$$
and for $b\in[0,p)^g$ let $F_b(a')=F(b+pa')$ be the restriction to the coset $b+p\mathbf Z_p^g$, viewed as a function of $a'$.

**Lemma 2.1.** (1) $v_M(FG)\ge v_M(F)+v_M(G)$ and $v_{M'}(FG)\ge v_{M'}(F)+v_{M'}(G)$; $\{v_{M'}\ge0\}$ is a complete ring, in which $1+z$ is a unit if $v_{M'}(z)>0$, with $v_{M'}((1+z)^{-1})\ge0$.
(2) $c_{n'}(F_b)=\sum_{n_0\in[0,p)^g}\binom b{n_0}c_{n_0+pn'}(F)$; hence $v_{M'}(F_b)\ge v_M(F)$.
(3) $c_{n_0+pn'}(F)=\sum_{b\le n_0}(-1)^{|n_0-b|}\binom{n_0}bc_{n'}(F_b)$; hence $v_M(F)\ge\min_bv_{M'}(F_b)-\max_{n_0}\frac{|n_0|}{p-1}=\min_bv_{M'}(F_b)-g$. More precisely $v(c_{n_0+pn'}(F))-\frac{|n_0+pn'|}{p-1}\ge\min_{b\le n_0}v_{M'}(F_b)-\frac{|n_0|}{p-1}$.
(4) $c_n(F^p)=c_n(F)^p$; hence $v_{M'}(F^p)=p\,v_M(F)$.
(5) For $h\in P$: $(f_h)_0=(f_{h'})^p$ with $h'=\sigma^{-1}(h)$ (inverse Frobenius on the coefficients), so $v_{M'}((f_h)_0)=p\,v(h)$.

*Proof.* (1) As in Lemma 1.1, using $j\le n+m$ for the products and $pj/(p-1)\le p(n+m)/(p-1)$. Completeness: $\{v_{M'}\ge0\}\cong\prod_n\varpi^{p|n|}\mathcal O^\flat$; the geometric series converges. (2) Lucas: $\binom{b+pa'}{n_0+pn'}\equiv\binom b{n_0}\binom{a'}{n'}\pmod p$ for $b,n_0\in[0,p)^g$; and $v(c_{n_0+pn'})\ge v_M(F)+(|n_0|+p|n'|)/(p-1)$. (3) Invert the unipotent matrix $(\binom b{n_0})_{b,n_0\in[0,p)^g}$. (4) $\binom an^p=\binom an$ in $\mathbf F_p$, and Frobenius is additive. (5) $(f_h)_0(a')=h(\epsilon^{pa'}-1)=h((\epsilon^{a'}-1)^p)=h'(\epsilon^{a'}-1)^p$; by (4), $v_{M'}((f_h)_0)=p\,v_M(f_{h'})=p\,v(h')$, and $v(h')=v(h)$ because $\sigma$ acts on $C=C_{\mathbf F_p}\widehat\otimes_{\mathbf F_p}k$ through $k$, preserving $\operatorname{ord}_u$. $\square$

**Lemma 2.2 (the linearizing coordinate).** In one variable let $X=\ell(x)\in P$ and $A=X^{p-1}$. Then:
(1) $X^p+u^pX=u^{2p}Y$ in $C$, with $Y=w_1+\sum_{i=2}^{p-1}(-1)^{i-1}i^{-1}u^{p(i-2)}(u^pw_1-X)^i\in C$, and $X/u\in C$, $X/u\equiv w_0$, $Y\equiv w_1\pmod u$.
(2) For $b\in\{1,\dots,p-1\}$, $(f_X)_b$ is a unit of $\{v_{M'}\ge0\}[\varpi^{-1}]$ with $v_{M'}\big((f_X)_b^{-1}\big)\ge-p/(p-1)$.
(3) For $b\ne0$, $(f_A)_b=-(p^\flat)^p+\alpha_b$ with $v_{M'}(\alpha_b)\ge2p-1-\frac1{p-1}$.
(4) $v_{M'}((f_A)_0)=p(p-1)$, and $v_{M'}((f_A)_b)\ge p$ for all $b$.

*Proof.* (1) From (0.1), $x^p=u^p w^p=u^{2p}w_1-u^pX$. Since $\ell$ has coefficients in $\mathbf F_p$, $X^p=\ell(x^p)=x^p+\sum_{i=2}^{p-1}(-1)^{i-1}x^{pi}/i$, and $x^{pi}=u^{pi}(u^pw_1-X)^i$. Adding $u^pX=u^{2p}w_1-x^p$ gives the identity. $X=x\cdot(1+O(x))$ and $x=uw$ give $X/u\in C$, $X/u\equiv w$; then $u^pw_1-X\equiv0\pmod u$, so $Y\equiv w_1$. (2) $y:=\epsilon^{b+pa'}-1=(\epsilon^b-1)+\epsilon^b(\epsilon^{pa'}-1)$ and $\epsilon^{pa'}-1=\sum_{n\ge1}\binom{a'}n(\epsilon^p-1)^n$ has $v_{M'}\ge\min_n(p^2n-pn)/(p-1)=p$. $\epsilon^b-1=(\epsilon-1)[b]_\epsilon$ with $[b]_\epsilon\equiv b\not\equiv0$, so $y=(\epsilon^b-1)(1+z)$, $v_{M'}(z)\ge p-p/(p-1)>0$, and $\ell(y)=y(1+z')$ with $v_{M'}(z')\ge v_{M'}(y)>0$. Use Lemma 2.1(1). (3) Apply $\operatorname{ev}$ to (1), restrict to the coset, divide by $(f_X)_b$: $(f_X)_b^{p-1}=-(p^\flat)^p+(p^\flat)^{2p}(f_Y)_b(f_X)_b^{-1}$, and $v_{M'}((f_Y)_b)\ge v_M(f_Y)\ge0$ by Lemma 2.1(2) since $Y\in C$. (4) By Lemma 2.1(5), $v_{M'}((f_A)_0)=p\,v(X^{p-1})=p\,\beta(p-1)=p(p-1)$; for $b\ne0$ use (3). $\square$

In $g$ variables, $X_k=\ell(x_k)$ and $A_k=X_k^{p-1}$ depend on $a_k$ only, so Lemma 2.2 applies on every coset $b$, according to whether $b_k\ne0$ or $b_k=0$.

## 3. Theorem B: periodicity

**Definition.** For $S\subseteq\{1,\dots,g\}$ let $1_S\in\mathbf F_p^g$ be its indicator vector. A form $R\in\mathbf F_p[A_1,\dots,A_g]$ homogeneous of degree $t\ge1$ is *admissible* if $R(1_S)=1$ for every nonempty $S$, and *strongly admissible* if moreover $\partial_kR(1_S)=0$ for all $S\ne\emptyset$ and $k\in S$.

**Lemma 3.1.** (1) Admissible forms of degree $t$ exist iff $t\ge g$; for $g=2$ they are $R=A_1^t+A_2^t-A_1A_2Q$ with $Q$ of degree $t-2$, $Q(1,1)=1$, e.g. $A_1^2-A_1A_2+A_2^2$, $A_1^3-A_1A_2^2+A_2^3$. Products of (strongly) admissible forms are (strongly) admissible.
(2) A strongly admissible form has $p\mid t$. For $g=2$, $p=3$: $R^{(3)}=A_1^3+A_1^2A_2+A_1A_2^2+A_2^3$ is strongly admissible.

*Proof.* (1) For $R=\sum_\mu r_\mu A^\mu$, on $0/1$-vectors $R(1_S)=\sum_{T\subseteq S}\rho_T$ with $\rho_T=\sum_{\operatorname{supp}\mu=T}r_\mu$. Möbius inversion with $R(1_\emptyset)=0$ and $R(1_S)=1$ otherwise gives $\rho_T=(-1)^{|T|+1}$ for $T\ne\emptyset$; in particular $\rho_{\{1,\dots,g\}}\ne0$, so some monomial has full support and $t\ge g$. Conversely, for $t\ge g$ choose for each $T\ne\emptyset$ a monomial $A^{\mu_T}$ of degree $t$ with support $T$ and put $R=\sum_T(-1)^{|T|+1}A^{\mu_T}$. The description for $g=2$ is the case $T=\{1\},\{2\},\{1,2\}$. Products: $(RR')(1_S)=1$, and $\partial_k(RR')=R\,\partial_kR'+R'\partial_kR$. (2) For $S=\{k\}$, $R(xe_k)=x^t$ and $\partial_k$ gives $t$. For $R^{(3)}$: $R^{(3)}(1,0)=1$, $R^{(3)}(1,1)=4=1$, $\partial_1R^{(3)}=3A_1^2+2A_1A_2+A_2^2$ takes the values $3=0$ at $(1,0)$ and $6=0$ at $(1,1)$; symmetric. $\square$

**Theorem B.** Let $G=\mu^g$, $h\in P$ with $v(h)=m\ge1$, $R$ of degree $t$, $U=u^p$. Then
$$s\big(R(A)h\big)-(-1)^tU^t s(h)\in u^{m+tp+1}C,\qquad\text{so } v(R(A)h)=m+tp,\ \ \operatorname{lt}_{m+tp}(R(A)h)=(-1)^t\operatorname{lt}_m(h),$$
in each of the following cases:
(i) $R$ admissible and $p\ge g+2$;
(ii) $R$ strongly admissible, $2p-2-\frac2{p-1}>g$, $p(p-2)>g$ and $(p-1)m>g$ (e.g. $g=2$, $p=3$, $R=R^{(3)}$ or its powers, $m\ge2$).

*Proof.* Put $\Phi=f_{R(A)}-(-1)^t(p^\flat)^{tp}$, a function on $\mathbf Z_p^g$; the element $c=s(R(A)h)-(-1)^tu^{tp}s(h)\in C$ has $\operatorname{ev}(c)=\Phi f_h$. By Theorem A(i) it suffices to show $v_M(\Phi f_h)>m+tp$; $\operatorname{ord}_uc$ is then an integer $\ge m+tp+1$. Fix a coset $b$ with support $S=\{k:b_k\ne0\}$, and write $(f_{A_k})_b=-(p^\flat)^p(1-\beta_k)$ for $k\in S$, $v_{M'}(\beta_k)\ge p-1-\frac1{p-1}$ (Lemma 2.2(3)).

*Case $S\ne\emptyset$.* Split $R(A)=R(A_S,0)+R_1$ where every monomial of $R_1$ contains some $A_k$, $k\notin S$. By Lemma 2.2(4) each factor $(f_{A_j})_b$ has $v_{M'}\ge p$ and the factors with $j\notin S$ have $v_{M'}\ge p(p-1)$, so $v_{M'}((f_{R_1})_b)\ge(t-1)p+p(p-1)=tp+p(p-2)$. Next $R(A_S,0)_b=(-1)^t(p^\flat)^{tp}R_S(1-\beta)$, $R_S=R(\,\cdot\,,0)$, and the Taylor expansion of the polynomial $R_S$ at $1_S$ has integral coefficients. In case (i), $R_S(1_S)=1$ gives $v_{M'}\big(R_S(1-\beta)-1\big)\ge p-1-\frac1{p-1}$; in case (ii) the linear term vanishes too and the bound is $2(p-1-\frac1{p-1})$. Hence $v_{M'}(\Phi_b)\ge tp+\min\big(p(p-2),\ p-1-\frac1{p-1}\big)=tp+p-1-\frac1{p-1}$ in case (i), and $\ge tp+\min\big(p(p-2),2p-2-\frac2{p-1}\big)$ in case (ii). With $v_{M'}((f_h)_b)\ge m$ (Lemma 2.1(2)) and Lemma 2.1(1) we get the bound for $\Phi_b(f_h)_b$.

*Case $S=\emptyset$.* $v_{M'}((f_{R(A)})_0)\ge tp(p-1)$ and $v((p^\flat)^{tp})=tp$, so $v_{M'}(\Phi_0)\ge tp$, while $v_{M'}((f_h)_0)=pm$ by Lemma 2.1(5).

By Lemma 2.1(3), $v_M(\Phi f_h)\ge\min_b v_{M'}(\Phi_b(f_h)_b)-g$, i.e.
$$v_M(\Phi f_h)\ge tp+m+\min\Big(\underbrace{p-1-\tfrac1{p-1}}_{\text{(i)}}\ \text{resp.}\ \underbrace{\min(p(p-2),2p-2-\tfrac2{p-1})}_{\text{(ii)}}-g,\ \ (p-1)m-g\Big).$$
In case (i), $p\ge g+2$ gives $p-1-\frac1{p-1}-g\ge1-\frac1{p-1}>0$ and $(p-1)m-g\ge p-1-g>0$. In case (ii) the hypotheses say exactly that both are positive. $\square$

**Corollary 3.2 (Conjecture 5.4(b) for $\mu^g$).** Let $G=\mu^g$.
(1) If $p\ge g+2$, then $\Sigma_m\subseteq\Sigma_{m+tp}$ and $S_m\subseteq S_{m+tp}$ for all $m\ge1$ and all $t\ge g$. In particular **Conjecture 5.4(b) holds for $\mu^2$ when $p\ge5$**, and for $\mu_{p^\infty}$ even with $t\ge1$ (consistent with [Q5-proof-5.3](Q5-proof-5.3.md), Theorem 5.1, which proves 5.4(a),(b) for all one-dimensional $G$).
(2) For $\mu^2$ and $p=3$: $\Sigma_m\subseteq\Sigma_{m+9j}$ for all $m\ge1$, $j\ge1$.

*Proof.* (1) Lemma 3.1(1) and Theorem B(i): if $y=\operatorname{lt}_m(h)$ then $(-1)^ty=\operatorname{lt}_{m+tp}(R(A)h)$. $S_m=A\otimes_k\Sigma_m$ (Q5, 0.7). (2) Theorem B(ii) with $R=(R^{(3)})^j$ ($t=3j$; for $g=2$, $p=3$: $2p-2-\frac2{p-1}=3>2$, $p(p-2)=3>2$, $2m>2$) for $m\ge2$. For $m=1$, $\Sigma_1=k\bar w_1\oplus k\bar w_2$ and $\bar w_k=\pm\operatorname{lt}(x_k^{1+(p-1)s})\in\Sigma_{1+ps}$ for every $s\ge0$ by 0.2 ($\beta(1+(p-1)s)=1+ps$). $\square$

**Remarks 3.3.** (a) *Why $t=1$ fails for $g\ge2$.* There is no admissible linear form (Lemma 3.1), and the proof shows what goes wrong: on the cosets $b$ with $S=\{k\}$ the factor $A_k$ behaves like $-u^p$, on the others like $0$; a degree-one combination cannot be $-u^p$ on all nonzero cosets. The classes for which $\Sigma_m\not\subseteq\Sigma_{m+p}$ are the $\Delta^\alpha$ at $m=(2p+1)\alpha$ (Q5, R2), i.e. exactly the classes with $\nu=0$ of §4, for which no factor $X_k$ supplies the missing vanishing on the cosets with $b_k=0$ (compare Proposition 4.2).
(b) *$g\ge3$.* Theorem B gives $t\ge g$ only, for $p\ge g+2$; the conjectured range $2\le t<g$ is not reached by this method, since admissible forms need $t\ge g$ (Lemma 3.1) and a strongly admissible one needs $p\mid t$.
(c) *$p=3$, $g=2$, $t=2$.* The bound of Theorem B(i) is then $v_M(\Phi f_h)\ge tp+m-\frac12$, so by integrality $v\big(R(A)h-u^{2p}h\big)\ge m+2p$: $\operatorname{lt}_{m+6}(R(A)h)=\operatorname{lt}_m(h)+\varepsilon(\operatorname{lt}_mh)$ for a linear map $\varepsilon\colon\Sigma_m\to(C/u)_{-m}$. Numerically ($m\le21$, `periodicity_check.py 3 22 1,-1,1`) $\varepsilon\ne0$ exactly on the classes $\bar w_1,\bar w_2$ at $m\equiv1\pmod3$, $m\ge4$, where it adds $\bar{\mathcal E}^{-1}(\gamma_{(5,2)})$ resp. $\bar{\mathcal E}^{-1}(\gamma_{(2,5)})$; these classes lie in every $\Sigma_{m+3s}$ anyway (proof of 3.2(2)). So for $p=3$ the case $t\in\{2,4,5,7,8,\dots\}$ of 5.4(b) is reduced to: $\varepsilon(\Sigma_m)\subseteq\Sigma_{m+6}$. It is open.
(d) *Numerical check of Theorem B.* `python scripts/symbols/p54bd/periodicity_check.py p T0 R` verifies $v(R(A)h)=m+tp$ and $\operatorname{lt}=(-1)^t\operatorname{lt}(h)$ on a basis of every $\Sigma_m$, $m<T_0$: $p=5$, $R=A_1^2-A_1A_2+A_2^2$, $m\le15$: $81$ classes, no failure; $p=7$, same $R$, $m\le14$: $81$ classes, no failure; $p=3$, $R=R^{(3)}$, $m\le21$: $110$ classes, failures only at $m=1$ (the two classes $\bar w_k$, where (ii) does not apply); $p=3$, $R=A_1^3-A_1A_2^2+A_2^3$ (admissible, not strongly): $17$ failures.

## 4. The $\Delta$-rule: lower bounds (Theorem C)

From now on $g=2$, $X_k=\ell(x_k)$, $A_k=X_k^{p-1}$, and
$$K'=X_1^pX_2-X_1X_2^p\in P .$$
For $\alpha\ge0$ and $\nu\in[0,p)^2$ put $m(\alpha,\nu)=(2p+1)\alpha+|\nu|$. Recall $\Delta^p=0$ and $\bar w_k^{\,p}=0$, so only $\alpha\le p-1$ matter.

**Proposition 4.1.** $s(K')=u^{2p+1}(Y_1w'_2-w'_1Y_2)$ with $w'_k=X_k/u$, so $v(K')=2p+1$ and $\operatorname{lt}(K')=-\Delta$. Consequently, for all $\alpha,\nu$: either $\Delta^\alpha\bar w^\nu=0$, or $v(K'^\alpha X^\nu)=m(\alpha,\nu)$ and $\operatorname{lt}(K'^\alpha X^\nu)=(-\Delta)^\alpha\bar w^\nu$. In particular $\Delta^\alpha\bar w^\nu\in\Sigma_{m(\alpha,\nu)}$.

*Proof.* By Lemma 2.2(1), $X_k^p=u^{2p}Y_k-u^pX_k$, so $K'=(u^{2p}Y_1-u^pX_1)X_2-X_1(u^{2p}Y_2-u^pX_2)=u^{2p}(Y_1X_2-X_1Y_2)$, and $Y_k\equiv\bar W_k$, $w'_k\equiv\bar w_k\pmod u$. Since $s$ is a ring map, $s(K'^\alpha X^\nu)=u^{m(\alpha,\nu)}\cdot(\text{element reducing to }(-\Delta)^\alpha\bar w^\nu)$. (This is Lemma 0.6(4) of Q5 in the coordinate $X$.) $\square$

**Proposition 4.2 (shifting by $-A_1$).** Let $h=X_1b$ with $b\in P$, $v(h)=m$, $v(b)\ge m-1$. Then for $0\le s\le p-1$: $v((-A_1)^sh)=m+sp$ and $\operatorname{lt}((-A_1)^sh)=\operatorname{lt}(h)$. If $p\ge5$ and $h=K'^\alpha X^\nu$ with $\nu_1\ge1$, $\Delta^\alpha\bar w^\nu\ne0$, the same holds for every $s\ge0$.

*Proof.* Put $\Pi=-A_1$. From $X_1^p=u^{2p}Y_1-u^pX_1$: $\Pi\cdot X_1c=u^pX_1c-u^{2p}Y_1c$ for every $c$. By induction,
$$\Pi^s(X_1b)=u^{sp}X_1b-u^{2p}Y_1\sum_{j=0}^{s-1}u^{jp}\,\Pi^{s-1-j}b .$$
Since $v(\Pi)=v(x_1^{p-1})=p-1$, the $j$-th term has order $\ge2p+jp+(s-1-j)(p-1)+m-1=sp+m+(p-s)+j$, which is $>sp+m$ for $s\le p-1$. For the second claim (any $s$) use the coset method: on cosets with $b_1\ne0$, $(f_\Pi)_b^s-(p^\flat)^{sp}$ has $v_{M'}\ge sp+p-1-\frac1{p-1}$ (Lemma 2.2(3)); on cosets with $b_1=0$ it has $v_{M'}\ge sp$, and there $v_{M'}((f_h)_b)\ge v_{M'}((f_{X_1})_b^{\nu_1})+v_{M'}((f_{K'^\alpha X_1^{0}X_2^{\nu_2}})_b)\ge p\nu_1+(m-\nu_1)$ by Lemma 2.1(1),(2),(5) (with $v(X_1)=1$). Lemma 2.1(3) gives $v_M\big((f_\Pi^s-(p^\flat)^{sp})f_h\big)\ge sp+m+\min\big(p-3-\frac1{p-1},(p-1)\nu_1-2\big)>sp+m$ for $p\ge5$, $\nu_1\ge1$. $\square$

**Theorem C.** Let $G=\mu^2$, $(\alpha,\nu)\ne(0,0)$, $t\in p\mathbf Z_{\ge0}$, and assume $t\ne p$ if $\nu=0$. Then $\Delta^\alpha\bar w^\nu\in\Sigma_{m(\alpha,\nu)+t}$. That is, "$\supseteq$" holds in the first assertion of Conjecture 5.4(d), and consequently, for $m=pt'-1$,
$$\Sigma_m\ \supseteq\ \bigoplus_{\alpha=0}^{\min(p-1,\lfloor(t'-1)/2\rfloor)}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2)\quad\text{(without }\Delta^{p-1}\text{ when }t'=2p).$$
For $p\ge5$ this is proved; for $p=3$ it uses in addition the four exact valuations (4.3) below.

*Proof.* Write $t=pt''$. By the symmetry $x_1\leftrightarrow x_2$ (which preserves $v$ and maps $\Delta\mapsto-\Delta$) we may assume $\nu_1\ge1$ if $\nu\ne0$. If $\Delta^\alpha\bar w^\nu=0$ there is nothing to show.
*$p\ge5$.* $\nu\ne0$: Proposition 4.2 with $h=K'^\alpha X^\nu$, $b=K'^\alpha X_1^{\nu_1-1}X_2^{\nu_2}$ ($v(b)\ge m(\alpha,\nu)-1$ since $v$ is superadditive), all $t''\ge0$. $\nu=0$: $t''=0$ is Proposition 4.1, and $t''\ge2$ follows from Corollary 3.2(1) applied to $\operatorname{lt}(K'^\alpha)=(-\Delta)^\alpha$ at $m=(2p+1)\alpha\ge1$.
*$p=3$.* $\nu\ne0$: Proposition 4.2 gives $t''\in\{0,1,2\}$, and Theorem B(ii) with $(R^{(3)})^j$ adds $3j$ (the level is $\ge2$ unless $(\alpha,\nu,t'')=(0,e_k,0)$, which is the monomial case of the proof of 3.2(2)). $\nu=0$, $\alpha\in\{1,2\}$: $t''=0$ by 4.1; $t''\in\{2,3,4\}$ by (4.3); then $+3j$ by Theorem B(ii).
*The formula.* For $m=pt'-1$ the elements of $\mathcal R$ of Sen weight $-m\equiv1$ are spanned by the $\Delta^\alpha\bar w^\nu$ with $\alpha+|\nu|\equiv-1$; those with $\alpha+|\nu|\ge2p-1$ vanish (some exponent of $\bar w_1$ or $\bar w_2$ is $\ge p$ in every term), so $\alpha+|\nu|=p-1$, and then $t=m-m(\alpha,\nu)=p(t'-1-2\alpha)$; $t\ge0$ iff $\alpha\le(t'-1)/2$, and for $\nu=0$ ($\alpha=p-1$) $t=p$ iff $t'=2p$. Directness of the sum is Lemma 5.3 below. $\square$

**4.3 Exact valuations for $p=3$.** With $R_2=A_1^2-A_1A_2+A_2^2$ and $R^{(3)}$ as in Lemma 3.1, `python scripts/symbols/p54bd/delta_lower.py 3 2 1,-1,1 1,1,1,1` computes, exactly by Theorem A (the minimum over $n$ is taken over all $|n|<T$ with $T$ above the value found):
$$v(K'^\alpha R_2^{\,j}(R^{(3)})^{i})=(2p+1)\alpha+p(2j+3i),\qquad \operatorname{lt}=(-1)^{\alpha+i}\Delta^\alpha\qquad(\alpha\in\{1,2\},\ (j,i)\in\{(1,0),(2,0),(1,1),(0,1),(0,2)\}).$$
The cases $(j,i)=(1,0),(2,0)$ give $t''=2,4$, $(0,1)$ gives $t''=3$. (The same script for $p=5$, $R_2$ and $A_1^3-A_1A_2^2+A_2^3$, $\alpha\le2$, $t''\le6$, confirms Theorem B: all as predicted.)

## 5. The $\Delta$-rule: upper bounds, reformulated

### 5.1 What Theorem A gives directly

By Theorem A(iii), $\bar{\mathcal E}(\Sigma_m)\subseteq\operatorname{span}\{\gamma_n:|n|\le m,\ |n|\equiv m\ (p)\}$. Since $\bar{\mathcal E}(b_N)=(\text{unit})\gamma_N+(\text{lower})$, this is the bound $\Sigma_m\subseteq(\operatorname{Fil}^{\rm conj}_m)_{-m}$ of Q5, Lemma 0.5. For $\Delta^\alpha\bar w^\nu$, whose image involves $\gamma_n$ with $|n|=(p+1)\alpha+|\nu|$ (Lemma 5.3), it only gives $\Delta^\alpha\bar w^\nu\notin\Sigma_m$ for $m<(p+1)\alpha+|\nu|$, short of the conjectured threshold $(2p+1)\alpha+|\nu|$ by $p\alpha$.

### 5.2 The digit recursion

For $h'\in\mathcal O^\flat[[x_1,x_2]]$ (bounded coefficients) the series $s(h')$ converges in $C\widehat\otimes\mathcal O^\flat$; put $v(h')=v_C(s(h'))$ and $f_{h'}(a)=h'(\epsilon^a-1)$, so $v(h')=v_M(f_{h'})$ by Theorem A(i). For $r\in\mathbf Q$ and $v(h')\ge r$ define the leading form $\operatorname{LF}_r(h')=\sum_n\overline{c_n(f_{h'})/\varpi^{|n|+(p-1)r}}\,\gamma_n$ (nonzero iff $v(h')=r$). Let $\tau_k$ be the translation $h'(x)\mapsto h'(x)|_{x_k\mapsto\epsilon(1+x_k)-1}$, $D^{n_0}=\prod_k(\tau_k-1)^{n_{0,k}}$, and for $h\in P$, $n_0\in[0,p)^2$,
$$h_{n_0}=\sigma^{-1}\big(D^{n_0}h\big)\in\mathcal O^\flat[[x_1,x_2]]\qquad(\sigma^{-1}\text{ on coefficients}).$$
Let $V\colon\widehat\Gamma_{\bar k}(t)\to\widehat\Gamma_{\bar k}(t)$, $\sum\beta_n\gamma_n\mapsto\sum\beta_n^p\gamma_{pn}$.

**Proposition 5.1.** For $h\in P$: $c_{n_0+pn'}(f_h)=c_{n'}(f_{h_{n_0}})^p$. Hence
$$v(h)=\min_{n_0\in[0,p)^2}\Big(p\,v(h_{n_0})-\frac{|n_0|}{p-1}\Big),\qquad \bar{\mathcal E}(\operatorname{lt}_mh)=(-1)^m\sum_{n_0}\gamma_{n_0}\,V\big(\operatorname{LF}_{r(n_0)}(h_{n_0})\big),\ \ r(n_0)=\frac{m+|n_0|/(p-1)}p .$$

*Proof.* $c_n(F)=(\nabla^nF)(0)$, and $\nabla_k^p=\tau_k^p-1$ in characteristic $p$ is the difference with step $p$; so $c_{n_0+pn'}(F)=c_{n'}\big(a'\mapsto(\nabla^{n_0}F)(pa')\big)$. For $F=f_h$, $(\nabla^{n_0}f_h)(a)=(D^{n_0}h)(\epsilon^a-1)$, and at $a=pa'$ this is $(D^{n_0}h)((\epsilon^{a'}-1)^p)=f_{h_{n_0}}(a')^p$; Lemma 2.1(4). Then $\frac{\operatorname{ord}_\varpi c_{n_0+pn'}-|n_0+pn'|}{p-1}=p\,\frac{\operatorname{ord}_\varpi c_{n'}(f_{h_{n_0}})-|n'|}{p-1}-\frac{|n_0|}{p-1}$, and $|n|+(p-1)m=p\big(|n'|+(p-1)r(n_0)\big)$ for $n=n_0+pn'$; finally $\gamma_{n_0+pn'}=\gamma_{n_0}\gamma_{pn'}$ (Lucas). $\square$

**Corollary 5.2.** Let $m=pt'-1$ and $v(h)=m$. Then only $|n_0|=p-1$ contributes, $r(n_0)=t'$, and
$$\bar{\mathcal E}(\operatorname{lt}_mh)=(-1)^{t'+1}\sum_{a=0}^{p-1}\gamma_{(a,p-1-a)}\,V(\sigma_a(h)),\qquad\sigma_a(h)=\operatorname{LF}_{t'}\big(h_{(a,p-1-a)}\big)\in\operatorname{span}\{\gamma_{n'}:|n'|\le t'-1\}.$$

*Proof.* By Theorem A(iii) every $n=n_0+pn'$ occurring has $|n|\equiv-1$, so $|n_0|\equiv-1$ and $|n_0|\le2p-2$ force $|n_0|=p-1$. By Proposition 5.1 and Theorem A(ii), $c_{n'}(f_{h_{n_0}})^p=c_{n_0+pn'}(h)\in\varpi^{p|n_0+pn'|}k[[\varpi^p]]$, so $\operatorname{ord}_\varpi c_{n'}(f_{h_{n_0}})\ge|n_0|+p|n'|$; a term of $\operatorname{LF}_{t'}$ needs $\operatorname{ord}_\varpi=|n'|+(p-1)t'$, whence $(p-1)|n'|\le(p-1)t'-|n_0|$. $\square$

### 5.3 The target in the same coordinates

**Lemma 5.3.** Let $y=\sum_{\alpha+|\nu|=p-1}\lambda_{\alpha,\nu}\Delta^\alpha\bar w^\nu$ ($\lambda\in\bar k$). Then
$$\bar{\mathcal E}(y)=\sum_{a=0}^{p-1}\ \sum_{b\le p-1-a,\ c\le a}\kappa_{a;b,c}\ \gamma_{(a+pb,\ p-1-a+pc)},\qquad \kappa_{a;b,c}=-(-1)^{a-c}\,(b+c)!\ \lambda_{b+c,\,(a-c,\ p-1-a-b)} .$$
The map $\lambda\mapsto\bar{\mathcal E}(y)$ is injective; so the $\Delta^\alpha\bar w^\nu$ with $\alpha+|\nu|=p-1$ are linearly independent, $\mathcal R^{(-1)}:=\mathcal R\cap(C/u)_{1}=\bigoplus_{\alpha=0}^{p-1}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}$ has dimension $p(p+1)/2$, and a family $(\kappa_{a;b,c})$ comes from $\mathcal R^{(-1)}$ iff (a) $\kappa_{a;b,c}=0$ unless $b\le p-1-a$ and $c\le a$, and (b) $\kappa_{a;b,c}$ depends only on $(a-c,b+c)$.

*Proof.* $\bar{\mathcal E}(\bar w^\nu)=(-1)^{|\nu|}\nu!\gamma_\nu$, $\bar{\mathcal E}(\Delta)=t_1\gamma_p(t_2)-\gamma_p(t_1)t_2$, $t^j=j!\gamma_j$, $\gamma_p^{\,j}=\frac{(pj)!}{p!^j}\gamma_{pj}=j!\gamma_{pj}$ in $\mathbf F_p$, and $\gamma_j\gamma_{pj'}=\gamma_{j+pj'}$ for $j<p$. Expanding, $\bar{\mathcal E}(\Delta^\alpha\bar w^\nu)=(-1)^{|\nu|}\alpha!\sum_{c=0}^\alpha(-1)^{\alpha-c}(\nu_1+c)!(\nu_2+\alpha-c)!\,\gamma_{(\nu_1+c+p(\alpha-c),\ \nu_2+\alpha-c+pc)}$. Put $a=\nu_1+c$, $b=\alpha-c$; then $p-1-a=\nu_2+b$, and $a!(p-1-a)!=(p-1)!/\binom{p-1}a=-(-1)^a$, $|\nu|+\alpha=p-1$ even. The term $c=0$ of $\Delta^\alpha\bar w^\nu$ sits at $(a;b,c)=(\nu_1;\alpha,0)$, which no other $(\alpha',\nu')$ reaches; this gives injectivity. (a), (b) describe the image: given (a), (b), set $\lambda_{\alpha,\nu}=-(-1)^{\nu_1}\kappa_{\nu_1;\alpha,0}/\alpha!$. $\square$

### 5.4 The missing step

Let $\mathcal R_{t'}=\bigoplus_{\alpha\le\min(p-1,(t'-1)/2),\ (\alpha,t')\ne(p-1,2p)}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2)$. By Theorem C, $\mathcal R_{t'}\subseteq\Sigma_{pt'-1}$. By Corollary 5.2 and Lemma 5.3, the reverse inclusion — which is the closed formula of 5.4(d), and contains its assertion $\Sigma_m\subseteq\mathcal R$ for $m\equiv-1$ — is equivalent to the following statement, which I could not prove.

> **(U)** For every $t'\ge1$ and every $h\in P$ with $v(h)=pt'-1$, the coarse leading forms $\sigma_a(h)=\operatorname{LF}_{t'}\big(\sigma^{-1}D^{(a,p-1-a)}h\big)=\sum_{n'}s_{a,n'}\gamma_{n'}$ ($0\le a\le p-1$) satisfy, with $\kappa_{a;n'}:=(-1)^{t'+1}s_{a,n'}^{\,p}$:
> (a) $\kappa_{a;(b,c)}=0$ unless $b\le p-1-a$ and $c\le a$;
> (b) $\kappa_{a;(b,c)}$ depends only on $(a-c,\,b+c)$;
> (c) $\kappa_{a;(b,c)}=0$ if $b+c>(t'-1)/2$, and also if $b+c=p-1$ and $t'=2p$.

(U) holds for $t'=1$ (then $n'=0$ by Corollary 5.2, and (a)–(c) are automatic), and for all $t'$ with $pt'-1<126$ ($p=5$) resp. $<90$ ($p=3$) by the tables of Q5, §4. (a)+(b) alone are equivalent to $\Sigma_{pt'-1}\subseteq\mathcal R$. Corollary 5.2 only gives $|n'|\le t'-1$; (a) asks for the box $n'\le(p-1-a,a)$ and (c) for $|n'|\le(t'-1)/2$, i.e. that each unit of $|n'|$ (one factor $\Delta$) costs $2p$ in the level rather than $p$.

For the first assertion of 5.4(d) in residues $m\not\equiv-1$, the missing statement is the corresponding upper bound

> **(U$'$)** If $\sum\lambda_{\alpha,\nu}\Delta^\alpha\bar w^\nu\in\Sigma_m$, then $\lambda_{\alpha,\nu}=0$ whenever $m-(2p+1)\alpha-|\nu|\notin p\mathbf Z_{\ge0}$, or $\nu=0$ and $m=(2p+1)\alpha+p$.

Its simplest instance, $\Delta\notin\Sigma_{3p+1}$, is the failure of $\Sigma_m\subseteq\Sigma_{m+p}$ recorded in Q5, R2; it is verified for $p=3,5$ but not proved here. Given Theorem C, (U$'$) is the only missing ingredient of the first assertion of (d) (the "$\supseteq$" half is Theorem C).

## 6. Numerical evidence and commands

All scripts are in [`scripts/symbols/p54bd/`](../../scripts/symbols/p54bd/); run them from that directory.

* `mahler.py`: the engine of Theorem A (`Engine(p,g,T).val(h)` returns $v(h)$ and $\bar{\mathcal E}(\operatorname{lt}h)$ as a dictionary $n\mapsto$ coefficient of $\gamma_n$, exactly when $v(h)<T$; `filtration` computes bases of all $\Sigma_m$, $m<T$, for the span of given polynomials). Agreement with `mu_engine.py` on $\dim\Sigma_m$: $(3,1,20)$, $(3,2,32)$, $(5,2,24)$, all levels.
* `periodicity_check.py p T0 R`: Theorem B on bases of all $\Sigma_m$, $m<T_0$. Results: $(5,16,A_1^2-A_1A_2+A_2^2)$: 81 classes, 0 failures (1m42s); $(7,15,\text{same})$: 81 classes, 0 failures; $(3,22,R^{(3)})$: 110 classes, 2 failures, both at $m=1$ (outside the hypothesis $m\ge2$ of Theorem B(ii)); $(3,22,A_1^2-A_1A_2+A_2^2)$: 12 failures, all of the form described in Remark 3.3(c) (valuation correct, extra term $\gamma_{(5,2)}$ or $\gamma_{(2,5)}$ on the classes $\bar w_1,\bar w_2$ at $m\equiv1\bmod3$); $(3,22,A_1^3-A_1A_2^2+A_2^3)$: 17 failures (admissible but not strongly admissible, $p=3$).
* `delta_lower.py p amax R1 R2`: the valuations of 4.3 ($p=3$, 3 s) and the analogous table for $p=5$ (3 min).
* Q5, §4 tables (`sigma_table.py`, `delta_rule.py`): (b) and (d) hold for $(3,2,m<90)$ and $(5,2,m<126)$; they are exact for these $m$, hence (U), (U$'$) hold there.

## 7. Log

**Proved.**
* Theorem A: for $\mu^g$, $v(h)=\min_n(\operatorname{ord}_\varpi c_n(h)-|n|)/(p-1)$ with $c_n(h)$ the Mahler coefficients of $a\mapsto h(\epsilon^a-1)$ on $\mathbf Z_p^g$, and the symbol is the leading Mahler form, via an injective ring map $\bar{\mathcal E}\colon C/u\hookrightarrow\Gamma_k(t_1,\dots,t_g)$, $\bar w_{k,0}\mapsto-t_k$, $\bar w_{k,1}\mapsto-t_k-\gamma_p(t_k)$. Key inputs: base change of the envelope to $A_{\rm inf}$, evaluation at $Z\mapsto[\epsilon]^a$, $\delta$-stability of the Mahler lattice $\{c_n\in\mu'^nA_{\rm inf}\}$, the unit $p^\flat/\varpi^{p-1}\equiv-1$, and unitriangularity of $\bar{\mathcal E}$ on digit monomials.
* Coset calculus (Lemmas 2.1, 2.2), in particular $\ell(x)^{p-1}\approx-u^p$ on the cosets $b\ne0$ of $p\mathbf Z_p$ and $\approx0$ on $p\mathbf Z_p$.
* Theorem B and Corollary 3.2: for $\mu^g$, $p\ge g+2$, $S_m\subseteq S_{m+tp}$ for all $m\ge1$, $t\ge g$; **Conjecture 5.4(b) for $\mu^2$, $p\ge5$**, and for $\mu_{p^\infty}$ (all $t\ge1$). For $\mu^2$, $p=3$: $S_m\subseteq S_{m+9j}$.
* Lemma 3.1: the multiplier method needs degree $t\ge g$ (and $p\mid t$ in the second-order version); this explains the exception $t=1$ for $g\ge2$.
* Theorem C: "$\supseteq$" in Conjecture 5.4(d) (all $(\alpha,\nu,t)$ allowed by the rule) for $p\ge5$; for $p=3$ with the four exact valuations of 4.3. In particular $\Sigma_{pt'-1}\supseteq\mathcal R_{t'}$, the conjectured value.
* Lemma 5.3: $\dim\mathcal R^{(-1)}=p(p+1)/2$, the $\Delta^\alpha\bar w^\nu$ ($\alpha+|\nu|=p-1$) are independent.
* Correction: the formula for $\beta$ in Q5, 0.7 (§0.2).

**Reduced.**
* The upper bounds of 5.4(d) for $m\equiv-1$ (that is, $\Sigma_m\subseteq\mathcal R$ and the closed formula) are equivalent to statement (U) of §5.4 about the coarse leading forms $\sigma_a(h)$ of the digit recursion (Proposition 5.1, Corollary 5.2). The first assertion of 5.4(d) is equivalent, given Theorem C, to (U$'$).
* 5.4(b) for $\mu^2$, $p=3$, $t\not\equiv0\pmod3$: reduced to $\varepsilon(\Sigma_m)\subseteq\Sigma_{m+6}$ for the correction map $\varepsilon$ of Remark 3.3(c), which is nonzero only on $\bar w_1,\bar w_2$ in the range computed.

**Refuted.** Nothing in (b), (d). (The admissible cubic $A_1^3-A_1A_2^2+A_2^3$ does not realize the shift $3p$ for $p=3$: Remark 3.3(d).)

**Blocked routes.**
* B1. First-order coset estimates for $p=3$: the error of Theorem B(i) is $tp+m-\frac12$, one half short; second-order cancellation (strong admissibility) needs $p\mid t$.
* B2. $\mu^g$, $g\ge3$, $2\le t<g$: no admissible form of degree $<g$ (Lemma 3.1), even allowing all linear forms in $X_1,\dots,X_g$ over $\mathbf F_p$: the indicator of $\mathbf F_p^g\smallsetminus0$ is not a form of degree $<g$ in the $(p-1)$-st powers.
* B3. A derivation/Sen-operator route to (U): the translations $\tau_k$ act on $C\widehat\otimes\mathcal O^\flat$ and $(\tau_k-1)/\varpi$ induces $\partial/\partial t_k$ on $\Gamma(t)$, but they do not preserve $P$, and the invariant derivation $(1+x_k)\partial_{x_k}$ of $P$ lowers $v$ by $1$ or $2$ irregularly ($v(x^{2p-1})-v(x^{2p-2})=2$); no constraint on $\Sigma_m$ came out.
* B4. A second-level additive coordinate (an element of $P$ linearizing $w_1^p$ as $X$ linearizes $w_0^p$): the natural candidate $(\Phi^p+u^{2p^2}X)/u^{3p^2}$ is not integral (minimal $u$-order $-4$ for $p=3$).
* B5. General $G$ (not $\mu^g$): Theorem A uses the $\mathbf Z_p^g$-points $\epsilon^a$ of $\widehat{\mathbf G}_m^g$; for other $G$ the analogous evaluation at points of $T_pG(\mathcal O^\flat)$ was not set up, so (b) is not proved beyond $\mu^g$ (for $g=1$ see Q5-proof-5.3).

**Stuck step.** Statement (U) of §5.4 (equivalently, for $m\equiv-1$: $\Sigma_m\subseteq\mathcal R_{(m+1)/p}$), and (U$'$) for the other residues; the first open instance of (U$'$) is $\Delta\notin\Sigma_{3p+1}$ for general $p$.
