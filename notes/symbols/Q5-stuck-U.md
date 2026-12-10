# Q5, the stuck step (U)/(U$'$): the upper half of the $\Delta$-rule for $\mu^2$

Companion to [Q5-proof-5.4bd.md](Q5-proof-5.4bd.md) (quoted as **[bd]**), whose Theorem C proves the lower half of the $\Delta$-rule, Conjecture 5.4(d) of [Q5-symbol-image-conjectures.md](Q5-symbol-image-conjectures.md) (quoted as **[Q5]**), and whose §5.4 isolates the two missing statements (U) and (U$'$). Both are proved here, for every odd $p$.

**Results.**

* **Theorem 1 (cost bound, §1).** The $\epsilon$-Pochhammer polynomials $\pi_j=\prod_k\prod_{l<j_k}(1+x_k-\epsilon^l)$ form an orthogonal basis for the symbol valuation of $\mu^g$: $v(\sum_jH_j\pi_j)=\min_j\big(d(j)+\tfrac p{p-1}\operatorname{ord}H_j\big)$, with leading form $\sum\operatorname{lc}(H_j)u_j\gamma_j$, where the **cost** of $j$ is $d(j)=\sum_k\sum_{e\ge0}p^e\lfloor j_k/p^e\rfloor$ (a digit of order $i$ costs $(i+1)p^i$: $1,2p,3p^2,\dots$). Hence $\Sigma_m\subseteq\operatorname{span}\{\gamma_n:d(n)\le m,\ d(n)\equiv m\ (p)\}$, and every $h\in\operatorname{Fil}^mP$ has no monomial $x^i$ with $d(i)<m$.
* **Theorem 2 ((U$'$), §2).** If $\sum\lambda_{\alpha,\nu}\Delta^\alpha\bar w^\nu\in\Sigma_m$ then $\lambda_{\alpha,\nu}=0$ unless $t=m-(2p+1)\alpha-|\nu|\in p\mathbf Z_{\ge0}$, and $\lambda_{\alpha,0}=0$ if $t=p$. In particular $\Delta\notin\Sigma_{3p+1}$. With Theorem C of [bd] this is the first assertion of Conjecture 5.4(d).
* **Theorem 3 (Sen equation on cosets, §3).** For $m=pt'-1$ the leading coefficients $\kappa_{a;(b,c)}$ of every $h\in\operatorname{Fil}^mP$ satisfy $\kappa_{a-1;(b+1,c)}=\kappa_{a;(b,c+1)}$, $\kappa_{p-1;(b+1,c)}=0=\kappa_{0;(b,c+1)}$. This is (U)(a),(b): $\Sigma_m\subseteq\mathcal R$ for $m\equiv-1\pmod p$.
* **Theorem 4 (§4).** $\Sigma_{pt'-1}=\mathcal R_{t'}=\bigoplus_{\alpha\le\min(p-1,(t'-1)/2)}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2)$ (without $\Delta^{p-1}$ if $t'=2p$) for every $t'\ge1$; that is, (U) holds. Consequently Conjecture 5.4(d) holds, and so does the closed formula of Conjecture 5.6(d) for $\operatorname{im}\sigma_{n,1}$ of $\mu^2$. The inclusions "$\subseteq$" are proved here for all odd $p$; "$\supseteq$" is Theorem C of [bd], which is a complete proof for $p\ge5$ and uses the exact machine valuations [bd, 4.3] for $p=3$.

All statements were tested numerically ($p=3,5,7$; §6). §5 records by-products (Sen derivation, a $\mathfrak{gl}_2$-action raising the level by one, functoriality), §7 the routes that failed.

## 0. Setting and notation

**0.1 The model.** As in [bd, §0–§1]: $p$ odd, $k$ perfect of characteristic $p$, $P=k[[x_1,x_2]]$, $C$ the envelope of $\mu^2$ modulo $p$, $s\colon P\to C$, $v(h)=\operatorname{ord}_us(h)$, $\operatorname{Fil}^m=\{v\ge m\}$, $\operatorname{lt}_m\colon\operatorname{Fil}^m\to C/u$, $\Sigma_m=\operatorname{lt}_m(\operatorname{Fil}^m)$. Further $\epsilon=(1,\zeta_p,\dots)\in\mathcal O^\flat$, $\varpi=\epsilon^{1/p}-1$, and we put
$$q:=\epsilon-1=\varpi^p,\qquad\text{so that }k[[q]]\subseteq\mathcal O^\flat,\quad v(q)=\tfrac p{p-1},\quad\operatorname{ord}_\varpi=p\operatorname{ord}_q .$$
(Everything below takes place in $k[[q]]$; $q$ can be read as a formal variable and $\epsilon$ as $1+q$.) For $z\in k[[q]]$, $[q^o]z$ is the coefficient of $q^o$ and $\operatorname{lc}(z)$ the leading coefficient. Multi-indices: $n=(n_1,n_2)$, $|n|=n_1+n_2$, $\binom an=\prod_k\binom{a_k}{n_k}$, $n\le n'$ componentwise, $e_1,e_2$ the unit vectors. Statements and proofs of §1 hold verbatim for $\mu^g$, any $g$.

For $h\in k[[q]][[x_1,x_2]]$ let $f_h\colon\mathbf Z_p^2\to k[[q]]$, $f_h(a)=h(\epsilon^{a_1}-1,\epsilon^{a_2}-1)$, with Mahler coefficients
$$c_n(h):=c_n(f_h)=(\nabla^nf_h)(0)=\sum_{l\le n}(-1)^{|n-l|}\binom nl\,h(\epsilon^{l}-1)\in k[[q]],$$
and put $v(h):=\min_n\big(p\operatorname{ord}_qc_n(h)-|n|\big)/(p-1)$. Write $h=\sum_ih_ix^i$ ($h_i\in k[[q]]$; $h_i\in k$ for $h\in P$). Then $c_n(h)=\sum_ih_ic_n(x^i)$, where $c_n(x^i)=\prod_kc_{n_k}(x_k^{i_k})$ and, in one variable,
$$c_n(x^i)=\sum_{l,s}(-1)^{n-l}(-1)^{i-s}\binom nl\binom is\epsilon^{ls}=c_i(x^n)\ \in\ q^{\max(n,i)}\mathbf F_p[[q]] \tag{0.1}$$
(each $(\epsilon^l-1)^i$ lies in $q^i\mathbf F_p[[q]]$, and the expression is symmetric in $(n,i)$). In particular $c_n(h)\in q^{|n|}k[[q]]$, and $c_n$ is continuous for the coefficientwise $q$-adic topology.

**0.2 What is used from [bd].**

* **(A)** [bd, Theorem A, Proposition 1.5]. For $h\in P$ the two definitions of $v(h)$ agree. There is an injective ring homomorphism $\bar{\mathcal E}\colon C/u\hookrightarrow\Gamma_k(t_1,t_2)$ into the divided power algebra (basis $\gamma_n=\gamma_{n_1}(t_1)\gamma_{n_2}(t_2)$), with $\bar{\mathcal E}(\bar w_k)=-t_k$ and $\bar{\mathcal E}(\Delta)=t_1\gamma_p(t_2)-\gamma_p(t_1)t_2$, such that for $h\in\operatorname{Fil}^m$
$$\bar{\mathcal E}(\operatorname{lt}_mh)=(-1)^m\sum_{|n|\le m,\ |n|\equiv m\,(p)}\lambda^{(m)}_n(h)\,\gamma_n,\qquad\lambda^{(m)}_n(h):=[q^{o_m(n)}]\,c_n(h),\quad o_m(n):=\frac{(p-1)m+|n|}p .$$
Here $o_m(n)$ is the exponent at which the term $n$ has level exactly $m$: $(p\,o_m(n)-|n|)/(p-1)=m$. We identify $C/u$ with its image and write $\Sigma_m\subseteq\Gamma_k(t)$.
* **(F)** [bd, Lemma 2.1(4),(5), Proposition 5.1]. $c_{pn}(h)=c_n(h')^p$ for $h\in P$, where $h'=\sigma^{-1}(h)$ (inverse Frobenius on the coefficients) and $v(h')=v(h)$.
* **(L)** [bd, Lemma 2.1(2)]. For a continuous $F\colon\mathbf Z_p^2\to k[[q]]$ and $b\in[0,p)^2$ let $F_b(a')=F(b+pa')$. Then $c_{n'}(F_b)=\sum_{n_0\in[0,p)^2}\binom b{n_0}c_{n_0+pn'}(F)$.
* **(R)** [bd, Lemma 5.3]. For $y=\sum_{\alpha+|\nu|=p-1}\lambda_{\alpha,\nu}\Delta^\alpha\bar w^\nu$: $\bar{\mathcal E}(y)=\sum_{a=0}^{p-1}\sum_{b,c}\kappa_{a;(b,c)}\gamma_{(a+pb,\,p-1-a+pc)}$, and a family $(\kappa_{a;(b,c)})$ arises in this way iff **(a)** $\kappa_{a;(b,c)}=0$ unless $b\le p-1-a$ and $c\le a$, and **(b)** $\kappa_{a;(b,c)}$ depends only on $(a-c,b+c)$. The elements $\Delta^\alpha\bar w^\nu$, $\alpha+|\nu|=p-1$, form a basis of $\mathcal R^{(-1)}=\bigoplus_{\alpha=0}^{p-1}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2)$, of dimension $p(p+1)/2$.
* **(C)** [bd, Theorem C]. $\Delta^\alpha\bar w^\nu\in\Sigma_{(2p+1)\alpha+|\nu|+t}$ for $(\alpha,\nu)\ne(0,0)$, $t\in p\mathbf Z_{\ge0}$, $t\ne p$ if $\nu=0$ (for $p=3$ using the exact valuations [bd, 4.3]).

**0.3 The cost.** For an integer $j\ge0$ with digits $j=\sum_ij^{(i)}p^i$ put
$$\omega(j)=\sum_{l=1}^jp^{v_p(l)},\qquad d(j)=\frac{p\,\omega(j)-j}{p-1}=\sum_{e\ge0}p^e\Big\lfloor\frac j{p^e}\Big\rfloor=\sum_{i\ge0}(i+1)\,j^{(i)}p^i,$$
and $d(j)=\sum_kd(j_k)$, $\omega(j)=\sum_k\omega(j_k)$ for multi-indices. (Counting the $l\le j$ with $v_p(l)\ge e$: $\omega(j)=j+\sum_{e\ge1}(p^e-p^{e-1})\lfloor j/p^e\rfloor$, which gives the second formula; the third follows from $\lfloor j/p^e\rfloor=\sum_{i\ge e}j^{(i)}p^{i-e}$.) So $d(j)=j$ for $j<p$, $d(p)=2p$, $d(p^2)=3p^2$; $d$ is strictly increasing and $d(j)\ge j$. In terms of the digit monomials $\prod_{k,i}\gamma_{p^i}(t_k)^{n_k^{(i)}}=(\text{unit})\cdot\gamma_n$: a first-order digit costs $1$, a second-order digit costs $2p$.
