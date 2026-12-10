# Q5, the stuck step (U)/(U$'$): the upper half of the $\Delta$-rule for $\mu^2$

Companion to [Q5-proof-5.4bd.md](Q5-proof-5.4bd.md) (quoted as **[bd]**), whose Theorem C proves the lower half of the $\Delta$-rule, Conjecture 5.4(d) of [Q5-symbol-image-conjectures.md](Q5-symbol-image-conjectures.md) (quoted as **[Q5]**), and whose §5.4 isolates the two missing statements (U) and (U$'$). Both are proved here, for every odd $p$.

**Results.**

* **Theorem 1 (cost bound; Theorem 1.3, Corollary 1.4).** The $\epsilon$-Pochhammer polynomials $\pi_j=\prod_k\prod_{l<j_k}(1+x_k-\epsilon^l)$ form an orthogonal basis for the symbol valuation of $\mu^g$: $v(\sum_jH_j\pi_j)=\min_j\big(d(j)+\tfrac p{p-1}\operatorname{ord}H_j\big)$, with leading form $\sum\operatorname{lc}(H_j)u_j\gamma_j$, where the **cost** of $j$ is $d(j)=\sum_k\sum_{e\ge0}p^e\lfloor j_k/p^e\rfloor$ (a digit of order $i$ costs $(i+1)p^i$: $1,2p,3p^2,\dots$). Hence $\Sigma_m\subseteq\operatorname{span}\{\gamma_n:d(n)\le m,\ d(n)\equiv m\ (p)\}$, and every $h\in\operatorname{Fil}^mP$ has no monomial $x^i$ with $d(i)<m$.
* **Theorem 2 ((U$'$); Theorem 2.3, Proposition 2.2, Corollary 2.4).** If $\sum\lambda_{\alpha,\nu}\Delta^\alpha\bar w^\nu\in\Sigma_m$ then $\lambda_{\alpha,\nu}=0$ unless $t=m-(2p+1)\alpha-|\nu|\in p\mathbf Z_{\ge0}$, and $\lambda_{\alpha,0}=0$ if $t=p$. In particular $\Delta\notin\Sigma_{3p+1}$. With Theorem C of [bd] this is the first assertion of Conjecture 5.4(d).
* **Theorem 3 (Sen equation on cosets; Theorem 3.4, Corollary 3.5).** For $m=pt'-1$ the leading coefficients $\kappa_{a;(b,c)}$ of every $h\in\operatorname{Fil}^mP$ satisfy $\kappa_{a-1;(b+1,c)}=\kappa_{a;(b,c+1)}$, $\kappa_{p-1;(b+1,c)}=0=\kappa_{0;(b,c+1)}$. This is (U)(a),(b): $\Sigma_m\subseteq\mathcal R$ for $m\equiv-1\pmod p$.
* **Theorem 4 (Theorem 4.1, Corollaries 4.2, 4.3).** $\Sigma_{pt'-1}=\mathcal R_{t'}=\bigoplus_{\alpha\le\min(p-1,(t'-1)/2)}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2)$ (without $\Delta^{p-1}$ if $t'=2p$) for every $t'\ge1$; that is, (U) holds. Consequently Conjecture 5.4(d) holds, and so does the closed formula of Conjecture 5.6(d) for $\operatorname{im}\sigma_{n,1}$ of $\mu^2$. The inclusions "$\subseteq$" are proved here for all odd $p$; "$\supseteq$" is Theorem C of [bd], which is a complete proof for $p\ge5$ and uses the exact machine valuations [bd, 4.3] for $p=3$.

All statements were tested numerically ($p=3,5,7$; §6). §5 records by-products (Sen derivations, commuting operators $t_l\partial_k^{\,p}\colon\Sigma_m\to\Sigma_{m+1}$, functoriality), §7 the routes that failed and what remains open.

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

## 1. The Pochhammer basis and the cost bound

**1.1 Definitions.** For $l\ge0$ let $\theta_l=\epsilon^l-1\in\mathbf F_p[[q]]$. Writing $l=p^el'$ with $p\nmid l'$, $\theta_l=(1+q^{p^e})^{l'}-1$, so
$$\operatorname{ord}_q\theta_l=p^{v_p(l)},\qquad\operatorname{lc}(\theta_l)=l/p^{v_p(l)}\in\mathbf F_p^\times\qquad(l\ge1).$$
In one variable put
$$\pi_j(x)=\prod_{l=0}^{j-1}(x-\theta_l)=\prod_{l=0}^{j-1}(Z-\epsilon^l)\quad(Z=1+x),\qquad A_j=\epsilon^{\binom j2}\prod_{l=1}^j\theta_l,\qquad u_j=\operatorname{lc}(A_j)=\prod_{l=1}^j\frac l{p^{v_p(l)}}\in\mathbf F_p^\times ,$$
so that $\operatorname{ord}_qA_j=\omega(j)$; for multi-indices $\pi_j=\prod_k\pi_{j_k}(x_k)$, $A_j=\prod_kA_{j_k}$, $u_j=\prod_ku_{j_k}$. Since $\pi_j=x^j+\sum_{i<j}a_{ji}x^i$ with $a_{ji}\in q^{|j-i|}\mathbf F_p[[q]]$ (sums over $i\le j$), every family $(H_j)_j$ in $k[[q]]$ gives a convergent series $\sum_jH_j\pi_j\in k[[q]][[x]]$, and every $h\in k[[q]][[x]]$ is uniquely of this form: the map $(H_j)_j\mapsto(h_i)_i=(H_i+\sum_{j>i}H_ja_{ji})_i$ is the identity modulo $q$ on the $q$-adically complete module $\prod_jk[[q]]$. Moreover
$$h_i\equiv H_i\pmod q,\qquad c_n\Big(\sum_jH_j\pi_j\Big)=\sum_jH_j\,c_n(\pi_j) \tag{1.1}$$
(the double series $\sum_{i\le j}H_ja_{ji}c_n(x^i)$ has terms of order $\ge|j-i|+|i|\ge|j|$ by (0.1), so it may be rearranged).

**Lemma 1.2.** In one variable, $c_n(\pi_j)=A_j\,h_{n-j}(\theta_1,\dots,\theta_j)$, with $h_r$ the complete homogeneous symmetric polynomial of degree $r$ ($h_r=0$ for $r<0$, $h_0=1$). Equivalently $\sum_nc_n(\pi_j)w^n=A_jw^j\prod_{r=1}^j(1-\theta_rw)^{-1}$. Hence $c_n(\pi_j)=0$ for $n<j$, $c_j(\pi_j)=A_j$, and $\operatorname{ord}_qc_n(\pi_j)\ge\omega(j)+n-j$.

*Proof.* Let $T$ be the operator $H(Z)\mapsto H(\epsilon Z)$ on $\mathbf F_p[[q]][Z]$. Then $f_{TH}(a)=f_H(a+1)$, so $c_n(H)=((T-1)^nH)(1)$. From $\pi_j(\epsilon Z)=\epsilon^j(Z-\epsilon^{-1})\pi_{j-1}(Z)$ and $\pi_j(Z)=(Z-\epsilon^{j-1})\pi_{j-1}(Z)$,
$$(T-1)\pi_j=(\epsilon^j-1)\,Z\,\pi_{j-1}=\theta_j\,\pi_j+\theta_j\epsilon^{j-1}\pi_{j-1}\qquad(j\ge1),\qquad(T-1)\pi_0=0 .$$
Since $\pi_i(1)=\delta_{i0}$, $c_n(\pi_j)$ is the coefficient of $\pi_0$ in $(T-1)^n\pi_j$. In the bidiagonal recursion a path from $j$ to $0$ in $n$ steps descends $j$ times, with weight $\prod_{l=1}^j\theta_l\epsilon^{l-1}=A_j$, and stays $n-j$ times at indices $i\in\{1,\dots,j\}$ with weight $\theta_i$ each (it cannot stay at $0$). Summing over paths gives $A_jh_{n-j}(\theta_1,\dots,\theta_j)$. Each $\theta_i$ has order $\ge1$. $\square$

**Theorem 1.3 (orthogonality).** Let $h=\sum_jH_j\pi_j\in k[[q]][[x_1,x_2]]$, $H_j\in k[[q]]$. Then
$$v(h)=\min_j\Big(d(j)+\frac p{p-1}\operatorname{ord}_qH_j\Big),$$
and for every $(n,o)$ of level $(po-|n|)/(p-1)=v(h)$,
$$[q^o]\,c_n(h)=u_n\,[q^{\,o-\omega(n)}]H_n ,\qquad o-\omega(n)=\frac{p-1}p\big(v(h)-d(n)\big),$$
where the right side is $0$ if $o-\omega(n)<0$. In words: $v(\pi_j)=d(j)$, the leading form of $\pi_j$ is $u_j\gamma_j$, and there is no cancellation between different $j$.

*Proof.* Let $m_0$ be the minimum on the right; it is attained since $d(j)\to\infty$. By (1.1) and Lemma 1.2 (applied in each variable), $c_n(h)=\sum_{j\le n}H_jc_n(\pi_j)$ and $\operatorname{ord}_qc_n(\pi_j)\ge\omega(j)+|n-j|$. So the term $(j,n)$ has level
$$\frac{p\operatorname{ord}_q\big(H_jc_n(\pi_j)\big)-|n|}{p-1}\ \ge\ \frac{p\operatorname{ord}_qH_j+p\,\omega(j)-|j|}{p-1}+|n-j|\ =\ \frac p{p-1}\operatorname{ord}_qH_j+d(j)+|n-j|\ \ge\ m_0+|n-j| .$$
Hence $v(h)\ge m_0$, and if $(po-|n|)/(p-1)=m_0$ then only $j=n$ contributes to $[q^o]c_n(h)$: $[q^o]c_n(h)=[q^o](H_nA_n)=u_n[q^{o-\omega(n)}]H_n$, because $\operatorname{ord}_q(H_nA_n)\ge o$ and $\operatorname{ord}_qA_n=\omega(n)$. For $n$ attaining $m_0$ and $o=\omega(n)+\operatorname{ord}_qH_n$ this is $u_n\operatorname{lc}(H_n)\ne0$, so $v(h)=m_0$. $\square$

**Corollary 1.4.** Let $h=\sum_ih_ix^i\in P$ and $m\ge0$.

1. $h_i=0$ for every $i$ with $d(i)<v(h)$. So $\operatorname{Fil}^m\subseteq\{h:h_i=0\text{ whenever }d(i)<m\}$.
2. If $h\in\operatorname{Fil}^m$ and $\lambda^{(m)}_n(h)\ne0$, then $d(n)\le m$ and $d(n)\equiv m\pmod p$. So
$$\Sigma_m\subseteq\operatorname{span}_k\{\gamma_n:\ d(n)\le m,\ d(n)\equiv m\ (p)\}.$$
3. If $h\in\operatorname{Fil}^m$ and $d(n)=m$, then $\lambda^{(m)}_n(h)=u_nh_n$.
4. If $h\in\operatorname{Fil}^m$, then for every $n$ with $|n|\equiv m\ (p)$
$$\lambda^{(m)}_n(h)=\sum_{i:\ d(i)\ge m}h_i\,[q^{o_m(n)}]\,c_n(x^i),$$
a finite sum (only $i$ with $i_k\le o_m(n)$ contribute, by (0.1)).

*Proof.* Write $h=\sum H_j\pi_j$; by (1.1), $h_i=H_i(0)$. (1) If $d(i)<v(h)$, Theorem 1.3 gives $\operatorname{ord}_qH_i>0$. (2), (3) If $v(h)>m$ all $\lambda^{(m)}_n(h)$ vanish, and $h_n=0$ for $d(n)=m$ by (1). If $v(h)=m$, Theorem 1.3 with $o=o_m(n)$ gives $\lambda^{(m)}_n(h)=u_n[q^{(p-1)(m-d(n))/p}]H_n$, which vanishes unless $(p-1)(m-d(n))/p\in\mathbf Z_{\ge0}$, and equals $u_nH_n(0)$ if $d(n)=m$. (4) $c_n(h)=\sum_ih_ic_n(x^i)$ and (1). $\square$

**Remarks 1.5.** (1) The bound of [bd, Theorem A(iii)] (equivalently the conjugate-filtration bound [Q5, Lemma 0.5]) is $|n|\le m$: there a second-order digit costs $p$. Corollary 1.4(2) is the sharpening asked for in (U)(c): it costs $2p$. Note $d(n)\equiv|n|\pmod p$, so the congruence is the Sen weight condition.
(2) Corollary 1.4(1) gives $v(x^i)\le d(i)$; indeed $v(x^i)=\sum_k\beta(i_k)$, $\beta(M)=M+\lfloor(M-1)/(p-1)\rfloor\le d(M)$.
(3) Parts (1) and (2) are dual to each other under the symmetric pairing (0.1): (2) bounds the Mahler index $n$ of a leading term by the level, (1) bounds the monomial index $i$. Part (4) uses both at once: a leading coefficient $\lambda^{(m)}_n$ can only be fed by monomials $x^i$ with $d(i)\ge m$, while (0.1) forces $i_k\le o_m(n)$ in each variable. When these two requirements are incompatible, $\lambda^{(m)}_n$ vanishes on $\operatorname{Fil}^m$ although $d(n)\le m$ and $d(n)\equiv m$. This is the mechanism of the exception $t=p$ (Proposition 2.3).
(4) Theorem 1.3 computes $v$ on all of $k[[q]][[x]]$, where it is "monomial" in the basis $\pi_j$. The difficulty of $\Sigma_m$ is the position of the subspace $P$ (constant coefficients in the basis $x^i$) relative to the basis $\pi_j$.

## 2. Proof of (U$'$)

**Lemma 2.1 (supports).** For $0\le\alpha\le p-1$ and $\nu\in[0,p)^2$,
$$\bar{\mathcal E}(\Delta^\alpha\bar w^\nu)=\sum_{c}(-1)^{|\nu|+c}\,\alpha!\,(\nu_1+\alpha-c)!\,(\nu_2+c)!\ \gamma_{(\nu_1+\alpha-c+pc,\ \nu_2+c+p(\alpha-c))},$$
the sum over $0\le c\le\alpha$ with $\nu_1+\alpha-c\le p-1$ and $\nu_2+c\le p-1$; all coefficients are units. Let $\operatorname{supp}(\alpha,\nu)$ be the set of these $n$. Then:

1. the sets $\operatorname{supp}(\alpha,\nu)$ are pairwise disjoint, so the nonzero $\Delta^\alpha\bar w^\nu$ (those with $\alpha+|\nu|\le2p-2$) are linearly independent and form a basis of $\mathcal R$;
2. $d(n)=(2p+1)\alpha+|\nu|$ for every $n\in\operatorname{supp}(\alpha,\nu)$;
3. $(\alpha,p\alpha)\in\operatorname{supp}(\alpha,0)$.

*Proof.* $\bar{\mathcal E}(\Delta)^\alpha=\sum_c(-1)^c\binom\alpha c\,t_1^{\alpha-c}t_2^{\,c}\,\gamma_p(t_1)^c\gamma_p(t_2)^{\alpha-c}$ and $\bar{\mathcal E}(\bar w^\nu)=(-1)^{|\nu|}t^\nu$. In $\Gamma_{\mathbf F_p}$: $t^j=j!\gamma_j$ (zero for $j\ge p$), $\gamma_p^{\,j}=j!\gamma_{pj}$ for $j<p$, and $\gamma_j\gamma_{pj'}=\gamma_{j+pj'}$ for $j<p$; this gives the formula. For $n$ in the support the base-$p$ digits are $n_1=(\nu_1+\alpha-c)+p\,c$, $n_2=(\nu_2+c)+p(\alpha-c)$, so $n$ determines $c=n_1^{(1)}$, $\alpha=n_1^{(1)}+n_2^{(1)}$ and then $\nu$: (1). The cost is $(\nu_1+\alpha-c)+2pc+(\nu_2+c)+2p(\alpha-c)$: (2). (3) is the term $c=0$. The support is nonempty iff $\max(0,\nu_1+\alpha-p+1)\le\min(\alpha,p-1-\nu_2)$, i.e. iff $\alpha+|\nu|\le2p-2$; $\Delta^p=0$ and $\bar w_k^{\,p}=0$, so these elements span $\mathcal R$. $\square$

**Proposition 2.2 (the exception).** Let $1\le\alpha\le p-1$ and $m=(2p+1)\alpha+p$. Then $\lambda^{(m)}_{(\alpha,p\alpha)}(h)=0$ for every $h\in\operatorname{Fil}^m$.

*Proof.* Put $n=(\alpha,p\alpha)$; then $o_m(n)=\big((p-1)(2p+1)\alpha+(p-1)p+(p+1)\alpha\big)/p=2p\alpha+p-1$. By Corollary 1.4(4),
$$\lambda^{(m)}_n(h)=\sum_{i:\ d(i)\ge m}h_i\,[q^{2p\alpha+p-1}]\big(c_\alpha(x^{i_1})\,c_{p\alpha}(x^{i_2})\big)$$
(one-variable coefficients on the right). By (F) for the monomial $x^{i_2}$, $c_{p\alpha}(x^{i_2})=c_\alpha(x^{i_2})^p$, which is the series $c_\alpha(x^{i_2})\in\mathbf F_p[[q]]$ evaluated at $q^p$. Hence
$$[q^{2p\alpha+p-1}]\big(c_\alpha(x^{i_1})\,c_{p\alpha}(x^{i_2})\big)=\sum_{j=0}^{2\alpha}\ [q^{\,p-1+pj}]c_\alpha(x^{i_1})\cdot[q^{\,2\alpha-j}]c_\alpha(x^{i_2}) .$$
By (0.1) the $j$-th term vanishes unless $p-1+pj\ge i_1$ and $2\alpha-j\ge\max(\alpha,i_2)$. So $j\le\alpha\le p-1$, and since $d$ is increasing,
$$d(i)\le d(p-1+pj)+d(2\alpha-j)=(p-1+2pj)+(2\alpha-j)+p\,\eta,\qquad\eta=\begin{cases}1&2\alpha-j\ge p\\0&\text{otherwise}\end{cases}$$
(note $2\alpha-j\le2p-2$). If $\eta=0$: $d(i)\le p-1+2\alpha+(2p-1)j\le p-1+(2p+1)\alpha=m-1$. If $\eta=1$: $j\le2\alpha-p$ and
$$m-d(i)\ \ge\ (2p+1)\alpha+p-(2p-1)-2\alpha-(2p-1)(2\alpha-p)=(2p-1)(p-\alpha)-(p-1)\ \ge\ p .$$
In both cases $d(i)<m$. So no $i$ with $d(i)\ge m$ contributes, and $\lambda^{(m)}_n(h)=0$. $\square$

*Example ($\alpha=1$, the first open instance).* $m=3p+1$, $n=(1,p)$, $o_m(n)=3p-1$. The only monomials $x^i$ that pair nontrivially with the functional $h\mapsto[q^{3p-1}]c_{(1,p)}(h)$ have $i\le(p-1,2)$ or $i\le(2p-1,1)$, of cost at most $p+1$ resp. $3p$; an element of $\operatorname{Fil}^{3p+1}$ has no monomial of cost $\le3p$. So $\gamma_{(1,p)}$ does not occur in $\Sigma_{3p+1}$, and $\Delta\notin\Sigma_{3p+1}$. (At the level $2p+1$ the same computation shows that $\lambda^{(2p+1)}_{(1,p)}$ is fed by $x_1^{\,p}x_2$ only, of cost exactly $2p+1$: $\lambda^{(2p+1)}_{(1,p)}(h)=h_{(p,1)}$ on $\operatorname{Fil}^{2p+1}$. With Corollary 1.4(3), $u_{(1,p)}=(p-1)!=-1$, this gives $h_{(p,1)}=-h_{(1,p)}$ on $\operatorname{Fil}^{2p+1}$, as for $K'=X_1^pX_2-X_1X_2^p$ of [bd, Proposition 4.1].)

**Theorem 2.3 ((U$'$)).** Let $m\ge1$ and $y=\sum_{\alpha,\nu}\lambda_{\alpha,\nu}\Delta^\alpha\bar w^\nu\in\Sigma_m$, the sum over $0\le\alpha\le p-1$, $\nu\in[0,p)^2$ with $\alpha+|\nu|\le2p-2$, $\lambda_{\alpha,\nu}\in k$. Then $\lambda_{\alpha,\nu}=0$ unless
$$t:=m-(2p+1)\alpha-|\nu|\in p\,\mathbf Z_{\ge0},$$
and moreover $\lambda_{\alpha,0}=0$ if $t=p$, and $\lambda_{0,0}=0$.

*Proof.* By Lemma 2.1(1) the coefficient of $\gamma_n$ in $\bar{\mathcal E}(y)$, $n\in\operatorname{supp}(\alpha,\nu)$, is a unit times $\lambda_{\alpha,\nu}$. Let $y=\operatorname{lt}_m(h)$, $h\in\operatorname{Fil}^m$; by (A) this coefficient is $\pm\lambda^{(m)}_n(h)$. If $\lambda_{\alpha,\nu}\ne0$, Corollary 1.4(2) and Lemma 2.1(2) give $(2p+1)\alpha+|\nu|=d(n)\le m$ and $\equiv m\pmod p$. If $\nu=0$, $\alpha\ge1$ and $t=p$, apply Proposition 2.2 to $n=(\alpha,p\alpha)\in\operatorname{supp}(\alpha,0)$. Finally $\operatorname{supp}(0,0)=\{0\}$ and $\lambda^{(m)}_0(h)=[q^{(p-1)m/p}]h(0)=0$ for $m\ge1$, because $c_0(h)=h(0)\in k$. $\square$

**Corollary 2.4 (first assertion of Conjecture 5.4(d)).** For every $m\ge1$, $\Sigma_m\cap\mathcal R$ has the basis $\{\Delta^\alpha\bar w^\nu:(\alpha,\nu)\ne(0,0),\ \alpha+|\nu|\le2p-2,\ t\in p\mathbf Z_{\ge0},\ t\ne p\text{ if }\nu=0\}$.

*Proof.* These elements lie in $\Sigma_m$ by (C). Conversely an element of $\Sigma_m\cap\mathcal R$ is a combination of the basis of Lemma 2.1(1), and Theorem 2.3 kills the other coefficients. $\square$

## 3. The Sen equation on cosets: $\Sigma_m\subseteq\mathcal R$ for $m\equiv-1$

The cost bound does not see the conditions (U)(a),(b): for $p=3$, $m=14$ the class $\gamma_{(0,5)}$ has cost $8\le14$, $8\equiv14$, and is not in $\Sigma_{14}$. These conditions come from the Galois action $\epsilon\mapsto\epsilon^{1+p}$, read on each coset $b+p\mathbf Z_p^2$ separately.

**3.1 The coarse lattice.** For $R\in\mathbf Z$ let $\mathcal L_R$ be the set of functions $G\colon\mathbf Z_p^2\to k[[q]]$ of the form $G=\sum_{n'}c_{n'}(G)\binom{a'}{n'}$ with $\operatorname{ord}_qc_{n'}(G)\ge R+|n'|$ for all $n'$ (in the notation of [bd, §2]: $v_{M'}(G)\ge\frac p{p-1}R$, with coefficients in $k[[q]]$). Let $\widehat\Gamma'=\prod_{n'}k\gamma'_{n'}$ be the completed divided power algebra in two variables $t'_1,t'_2$, with $\partial'_k\gamma'_{n'}=\gamma'_{n'-e_k}$, and put
$$g_R(G)=\sum_{n'}\big([q^{R+|n'|}]c_{n'}(G)\big)\gamma'_{n'}\in\widehat\Gamma'\qquad(G\in\mathcal L_R);$$
so $G\in\mathcal L_{R+1}$ iff $g_R(G)=0$. For $e\in\mathbf Z_p^2$ let $(\tau'^eG)(a')=G(a'+e)$, and for $c\in\mathbf Z_p$ let $(G\circ[c])(a')=G(ca')$. Bars denote reduction $\mathbf Z_p\to\mathbf F_p$.

**Lemma 3.1.** Let $G\in\mathcal L_R$.

1. $\tau'^eG\in\mathcal L_R$ and $c_{n'}(\tau'^eG-G)\equiv\sum_k\bar e_k\,c_{n'+e_k}(G)\pmod{q^{R+|n'|+2}}$. Hence $g_R(\tau'^eG)=g_R(G)$, $\tau'^eG-G\in\mathcal L_{R+1}$ and $g_{R+1}(\tau'^eG-G)=\sum_k\bar e_k\,\partial'_kg_R(G)$.
2. For $c\in\mathbf Z_p^\times$: $G\circ[c]\in\mathcal L_R$ and $c_{n'}(G\circ[c])\equiv\bar c^{\,|n'|}c_{n'}(G)\pmod{q^{R+|n'|+1}}$.
3. $G\circ[1+p]-G\in\mathcal L_{R+p-1}$.
4. Let $\gamma$ be a continuous $k$-algebra endomorphism of $k[[q]]$ with $\gamma(q)\equiv\zeta q\pmod{q^2}$, $\zeta\in k^\times$. Then $\gamma\circ G\in\mathcal L_R$ and $[q^{R+|n'|}]c_{n'}(\gamma\circ G)=\zeta^{R+|n'|}[q^{R+|n'|}]c_{n'}(G)$. If moreover $\gamma(q)\equiv q\pmod{q^p}$, then $\gamma\circ G-G\in\mathcal L_{R+p-1}$.

*Proof.* (1) By Vandermonde, $\binom{a'+e}{n'}=\sum_{i\le n'}\binom ei\binom{a'}{n'-i}$, so $c_j(\tau'^eG)=\sum_{i\ge0}\overline{\tbinom ei}\,c_{j+i}(G)$ (convergent, as $\operatorname{ord}_qc_{j+i}(G)\ge R+|j|+|i|$); the terms with $|i|\ge2$ lie in $q^{R+|j|+2}$.
(2) In one variable $\binom{ca'}{n'}$ is a polynomial of degree $n'$ in $a'$ with values in $\mathbf Z_p$ on $\mathbf Z_p$, so $\binom{ca'}{n'}=\sum_{j\le n'}e_{n'j}\binom{a'}j$ with $e_{n'j}\in\mathbf Z_p$, $e_{n'n'}=c^{n'}$. Taking products, $c_j(G\circ[c])=\sum_{n'\ge j}\bar e_{n'j}c_{n'}(G)$ with $\bar e_{jj}=\bar c^{\,|j|}$, and the terms with $n'\ne j$ lie in $q^{R+|j|+1}$.
(3) In $\mathbf F_p[[T]]$, $(1+T)^{(1+p)a'}=(1+T)^{a'}(1+T^p)^{a'}$ for $a'\in\mathbf Z_p$, hence in one variable $\binom{(1+p)a'}{n'}\equiv\sum_{i\ge0}\binom{a'}{n'-pi}\binom{a'}i\pmod p$. A product $\binom{a'}r\binom{a'}i$ is a $\mathbf Z$-combination of the $\binom{a'}j$ with $j\le r+i$ [bd, proof of Lemma 1.1]. So modulo $p$, $\binom{(1+p)a'}{n'}-\binom{a'}{n'}$ is a combination of the $\binom{a'}j$ with $j\le n'-(p-1)$, and in two variables a combination of the $\binom{a'}j$ with $j\le n'$, $|j|\le|n'|-(p-1)$. Therefore $c_j(G\circ[1+p]-G)$ is an $\mathbf F_p$-combination of the $c_{n'}(G)$ with $|n'|\ge|j|+p-1$, which lie in $q^{R+|j|+p-1}$.
(4) $c_{n'}(\gamma\circ G)=\gamma(c_{n'}(G))$, since $c_{n'}$ is a finite $\mathbf Z$-combination of values. If $z\in q^ok[[q]]$ then $\gamma(z)\equiv\zeta^o([q^o]z)q^o\pmod{q^{o+1}}$; and if $\gamma(q)=q(1+q^{p-1}w)$ then $\gamma(q^o)-q^o\in q^{o+p-1}k[[q]]$, so $\gamma(z)-z\in q^{o+p-1}k[[q]]$. $\square$

**Lemma 3.2 (Galois action).** For $c\in\mathbf Z_p^\times$ let $\gamma_c$ be the continuous $k$-algebra endomorphism of $k[[q]]$ with $\gamma_c(q)=(1+q)^c-1=\sum_{s\ge1}\overline{\tbinom cs}q^s$, i.e. $\gamma_c(\epsilon)=\epsilon^c$. Then $\gamma_c(q)\equiv\bar c\,q\pmod{q^2}$, $\gamma_{1+p}(q)=(1+q)(1+q^p)-1\equiv q\pmod{q^p}$, and for $h\in P$, $F=f_h$:
$$F(ca)=\gamma_c\big(F(a)\big)\qquad(a\in\mathbf Z_p^2).$$

*Proof.* $\gamma_c(\epsilon^{a_k})=(1+\gamma_c(q))^{a_k}=\epsilon^{ca_k}$, and $h$ has coefficients in $k$, so $\gamma_c(h(\epsilon^a-1))=h(\epsilon^{ca}-1)$. $\square$

**3.3 The fibres.** From now on $m=pt'-1$ with $t'\ge1$, $R=(p-1)t'$, $h\in\operatorname{Fil}^m$, $F=f_h$, and $F_b(a')=F(b+pa')$ for $b\in[0,p)^2$. For $n_0\in[0,p)^2$ with $|n_0|\le p-1$ put
$$\sigma_{n_0}=\sum_{n'}\big([q^{R+|n'|}]\,c_{n_0+pn'}(h)\big)\,\gamma'_{n'},\qquad\sigma_a:=\sigma_{(a,p-1-a)},\qquad\kappa_{a;(b,c)}:=\lambda^{(m)}_{(a+pb,\ p-1-a+pc)}(h).$$

**Proposition 3.3.**

1. $\operatorname{ord}_qc_{n_0+pn'}(h)\ge R+|n'|$ for all $n_0\in[0,p)^2$, and $\ge R+|n'|+1$ if $|n_0|\ge p$ or $n_0=0$. The sums $\sigma_{n_0}$ are finite ($|n'|<t'$), $\sigma_0=0$, and $\sigma_a=\sum_{b,c}\kappa_{a;(b,c)}\gamma'_{(b,c)}$.
2. $F_b\in\mathcal L_R$, and $g_b:=g_R(F_b)=\sum_{1\le|n_0|\le p-1}\binom b{n_0}\sigma_{n_0}$.
3. *(Homogeneity.)* $g_{b'}=g_b$ whenever $b'\equiv\zeta b\pmod p$ with $\zeta\in\mathbf F_p^\times$.
4. $g_b=Y(b):=\sum_{a=0}^{p-1}\dfrac{b_1^{\,a}b_2^{\,p-1-a}}{a!\,(p-1-a)!}\,\sigma_a$ for all $b\in[0,p)^2$.
5. *(Sen equation.)* $\tau'^bF_b-F_b\in\mathcal L_{R+p-1}$, and $\sum_kb_k\,\partial'_kg_b=0$, for all $b\in[0,p)^2$.

*Proof.* (1) $v(h)\ge m$ means $p\operatorname{ord}_qc_n(h)\ge(p-1)m+|n|$, i.e. $\operatorname{ord}_qc_{n_0+pn'}(h)\ge R+|n'|+\frac{|n_0|-(p-1)}p$. The order is an integer and $|n_0|-(p-1)>-p$; this gives the first two cases. For $n_0=0$, by (F), $\operatorname{ord}_qc_{pn'}(h)=p\operatorname{ord}_qc_{n'}(h')\ge(p-1)m+|n'|\ge R+|n'|+1$, because $(p-1)(m-t')\ge1$. Finiteness: $c_n(h)\in q^{|n|}k[[q]]$, so a nonzero coefficient needs $|n_0|+p|n'|\le R+|n'|$. If $|n_0|=p-1$ then $o_m(n_0+pn')=R+|n'|$, which gives the formula for $\sigma_a$.
(2) By (L), $c_{n'}(F_b)=\sum_{n_0}\binom b{n_0}c_{n_0+pn'}(h)$; apply (1).
(3) Choose $c\in\mathbf Z_p^\times$ with $\bar c=\zeta$ and write $cb=b'+pe$, $e\in\mathbf Z_p^2$. By Lemma 3.2, $\gamma_c(F_b(a'))=F(cb+pca')=F_{b'}(e+ca')$, i.e. $\gamma_c\circ F_b=(\tau'^eF_{b'})\circ[c]$. Take the coefficient of $q^{R+|n'|}$ in $c_{n'}$ of both sides: by Lemma 3.1(4) the left side gives $\zeta^{R+|n'|}$ times the coefficient of $\gamma'_{n'}$ in $g_b$, and $\zeta^R=1$; by Lemma 3.1(1),(2) the right side gives $\zeta^{|n'|}$ times the coefficient of $\gamma'_{n'}$ in $g_{b'}$.
(4) $\mathcal G(b):=\sum_{1\le|n_0|\le p-1}\binom b{n_0}\sigma_{n_0}$ is a polynomial in $b_1,b_2$ of total degree $\le p-1$ with coefficients in the finite-dimensional space $\bigoplus_{|n'|<t'}k\gamma'_{n'}$ (for $n<p$, $\binom{b_k}n$ is a polynomial over $\mathbf F_p$). Let $\mathcal G=\sum_{d=0}^{p-1}\mathcal G_d$ be its decomposition into homogeneous parts. By (2) and (3), $\mathcal G(\zeta b)-\mathcal G(b)=\sum_d(\zeta^d-1)\mathcal G_d(b)$ vanishes at every $b\in\mathbf F_p^2$; it has degree $<p$ in each variable, so it is the zero polynomial. With $\zeta$ a generator of $\mathbf F_p^\times$ we get $\mathcal G_d=0$ for $1\le d\le p-2$; also $\mathcal G_0=\mathcal G(0)=0$. So $\mathcal G=\mathcal G_{p-1}$, and the part of degree $p-1$ of $\mathcal G$ is $\sum_{|n_0|=p-1}\frac{b^{n_0}}{n_0!}\sigma_{n_0}=Y(b)$.
(5) Take $c=1+p$ in Lemma 3.2 and put $\gamma=\gamma_{1+p}$. Since $(1+p)b=b+pb$, we get $\gamma\circ F_b=(\tau'^bF_b)\circ[1+p]$. By Lemma 3.1(4), $\gamma\circ F_b-F_b\in\mathcal L_{R+p-1}$. By Lemma 3.1(1),(3), $\tau'^bF_b\in\mathcal L_R$ and $(\tau'^bF_b)\circ[1+p]-\tau'^bF_b\in\mathcal L_{R+p-1}$. Subtracting, $\tau'^bF_b-F_b\in\mathcal L_{R+p-1}\subseteq\mathcal L_{R+2}$, as $p\ge3$. Hence $0=g_{R+1}(\tau'^bF_b-F_b)=\sum_kb_k\partial'_kg_b$ by Lemma 3.1(1). $\square$

**Theorem 3.4 (Koszul equations).** Let $m=pt'-1$, $h\in\operatorname{Fil}^m$ and $\kappa_{a;(b,c)}=\lambda^{(m)}_{(a+pb,\,p-1-a+pc)}(h)$. Then for all $b,c\ge0$:
$$\text{(K1)}\ \ \kappa_{a-1;(b+1,c)}=\kappa_{a;(b,c+1)}\ \ (1\le a\le p-1),\qquad\text{(K2)}\ \ \kappa_{p-1;(b+1,c)}=0,\qquad\text{(K3)}\ \ \kappa_{0;(b,c+1)}=0 .$$

*Proof.* By Proposition 3.3(4),(5) the polynomial
$$\sum_kb_k\,\partial'_kY(b)=\sum_{a=0}^{p-1}\frac{b_1^{\,a+1}b_2^{\,p-1-a}\,\partial'_1\sigma_a+b_1^{\,a}b_2^{\,p-a}\,\partial'_2\sigma_a}{a!\,(p-1-a)!}$$
vanishes at every $b\in\mathbf F_p^2$. It is homogeneous of degree $p$. As functions on $\mathbf F_p^2$ its monomials $b_1^{\,a'}b_2^{\,p-a'}$, $0\le a'\le p$, are $b_2$ (for $a'=0$), $b_1$ (for $a'=p$) and $b_1^{\,a'}b_2^{\,p-a'}$ ($1\le a'\le p-1$): these are $p+1$ distinct monomials of degree $<p$ in each variable ($p\ge3$), hence linearly independent functions. So every coefficient vanishes: $\partial'_2\sigma_0=0$ ($a'=0$), $\partial'_1\sigma_{p-1}=0$ ($a'=p$), and for $1\le a'\le p-1$
$$\frac{\partial'_1\sigma_{a'-1}}{(a'-1)!\,(p-a')!}+\frac{\partial'_2\sigma_{a'}}{a'!\,(p-1-a')!}=0 .$$
In $\mathbf F_p$, $j!\,(p-1-j)!=(p-1)!/\binom{p-1}j=-(-1)^j$, so the two denominators are opposite and $\partial'_1\sigma_{a'-1}=\partial'_2\sigma_{a'}$. Finally $\partial'_1\sigma_a=\sum\kappa_{a;(b+1,c)}\gamma'_{(b,c)}$ and $\partial'_2\sigma_a=\sum\kappa_{a;(b,c+1)}\gamma'_{(b,c)}$. $\square$

**Corollary 3.5 ((U)(a),(b)).** For $m\equiv-1\pmod p$ the family $\kappa$ of Theorem 3.4 satisfies (a) and (b) of (R). Hence $\Sigma_m\subseteq\mathcal R^{(-1)}=\bigoplus_{\alpha=0}^{p-1}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2)$.

*Proof.* Fix $\delta\in\mathbf Z$ and $s\ge0$. The indices $(a;(b,c))$ with $a-c=\delta$, $b+c=s$ form the chain $(\delta+c;(s-c,c))$, $\max(0,-\delta)\le c\le\min(s,p-1-\delta)$. (K1) says that $\kappa$ takes the same value at two consecutive elements of a chain; this is (b). If the chain ends at $c=p-1-\delta<s$, its last element is $(p-1;(s-c,c))$ with $s-c\ge1$ and $\kappa$ vanishes there by (K2); if it begins at $c=-\delta>0$, its first element is $(0;(s-c,c))$ with $c\ge1$ and $\kappa$ vanishes there by (K3). So $\kappa$ vanishes on the chain unless $\delta\ge0$ and $\delta+s\le p-1$, i.e. unless $c\le a$ and $b\le p-1-a$ on it; this is (a). By (R) there is $y\in\mathcal R^{(-1)}$ with $\bar{\mathcal E}(y)=\sum\kappa_{a;(b,c)}\gamma_{(a+pb,p-1-a+pc)}$. By (A), $\bar{\mathcal E}(\operatorname{lt}_mh)=(-1)^m\sum_n\lambda^{(m)}_n(h)\gamma_n$ over $|n|\equiv-1\pmod p$; every such $n$ is $n_0+pn'$ with $|n_0|=p-1$ (as $|n_0|\le2p-2$), so $\bar{\mathcal E}(\operatorname{lt}_mh)=\bar{\mathcal E}((-1)^my)$, and $\bar{\mathcal E}$ is injective. $\square$

**Remark 3.6 (why the first-order Sen equation is not enough).** The equivariance under $1+p$ on all of $\mathbf Z_p^2$ gives $\mathcal D\,\Sigma_m=0$ with $\mathcal D=\sum_kt_k\partial_k^{\,p}$ (Proposition 5.1 below). On $\sum_a\gamma_{(a,p-1-a)}\sigma_a$ ($\gamma'_{n'}=\gamma_{pn'}$) this reads $\sum_{a,k}t_k\gamma_{(a,p-1-a)}\partial'_k\sigma_a=0$, which is (K1) only: the terms $t_1\gamma_{(p-1,0)}$ and $t_2\gamma_{(0,p-1)}$ vanish in $\Gamma$ because $t_k^{\,p}=0$. On the coset of $b$ the nilpotent $t_k$ is replaced by the number $b_k$, with $b_k^{\,p}=b_k\ne0$, and the two lost equations (K2), (K3) appear. For $p=3$, $m=14$ the space cut out by the cost bound, the Sen weight and $\mathcal D_j=\sum_kt_k\partial_k^{\,p^j}=0$ ($j\le3$) has dimension $12$, against $\dim\Sigma_{14}=6$ (`python3 cand3.py 3 30 14`): besides $\Sigma_{14}$ it contains $\gamma_{(0,5)},\gamma_{(0,8)}$ (excluded by (K3): $\kappa_{0;(0,1)}$, $\kappa_{0;(0,2)}$), $\gamma_{(5,0)},\gamma_{(8,0)}$ (excluded by (K2)), and $\gamma_{(1,7)}+\gamma_{(3,5)}$, $\gamma_{(5,3)}+\gamma_{(7,1)}$ (which satisfy (K1) and are excluded by (K3), (K2)). Adding stability under $M_2(\mathbf F_p)$ and the restrictions to lines (§5) still leaves dimension $7$ (`python3 cand2.py 3 30`).

## 4. Consequences: (U), Conjecture 5.4(d), Conjecture 5.6(d)

**Theorem 4.1.** For every $t'\ge1$,
$$\Sigma_{pt'-1}=\mathcal R_{t'}:=\bigoplus_{\substack{0\le\alpha\le\min(p-1,(t'-1)/2)\\(\alpha,t')\ne(p-1,2p)}}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2).$$
In particular statement (U) of [bd, §5.4] holds.

*Proof.* "$\subseteq$": by Corollary 3.5, $\Sigma_{pt'-1}\subseteq\mathcal R^{(-1)}$, which has the basis $\Delta^\alpha\bar w^\nu$, $\alpha+|\nu|=p-1$. For such $(\alpha,\nu)$, $t=pt'-1-(2p+1)\alpha-(p-1-\alpha)=p(t'-1-2\alpha)$. By Theorem 2.3 the coefficient of $\Delta^\alpha\bar w^\nu$ in an element of $\Sigma_{pt'-1}$ vanishes unless $\alpha\le(t'-1)/2$, and for $\nu=0$ (i.e. $\alpha=p-1$) also if $t=p$, i.e. $t'=2p$. "$\supseteq$" is (C). For (U): the family $\kappa_{a;(b,c)}$ of [bd, (U)] is $(-1)^m$ times the family $\lambda^{(m)}_{(a+pb,p-1-a+pc)}(h)$ of Theorem 3.4 (by [bd, Corollary 5.2] and (A)); (a), (b) are Corollary 3.5, and (c) is "$\subseteq$" read through the formula $\kappa_{a;(b,c)}=\pm(b+c)!\,\lambda_{b+c,(a-c,p-1-a-b)}$ of [bd, Lemma 5.3]. $\square$

(Part (c) can also be read off directly: for $b\le p-1-a$, $c\le a$ the index $n=(a+pb,p-1-a+pc)$ has cost $p-1+2p(b+c)$, and Corollary 1.4(2) gives $2(b+c)\le t'-1$.)

**Corollary 4.2 (Conjecture 5.4(d)).** Let $G=\mu^2$, $p$ odd, $m\ge1$.

1. $\Sigma_m\cap\mathcal R$ is spanned by the $\Delta^\alpha\bar w^\nu$, $(\alpha,\nu)\ne(0,0)$, with $t=m-(2p+1)\alpha-|\nu|\in p\mathbf Z_{\ge0}$ and $t\ne p$ if $\nu=0$.
2. $\Sigma_m\subseteq\mathcal R$ if $m\equiv-1\pmod p$.
3. $\Sigma_{pt'-1}=\bigoplus_{\alpha\le\min(p-1,\lfloor(t'-1)/2\rfloor)}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2)$, without $\Delta^{p-1}$ when $t'=2p$; and $\Sigma^{(-1)}_\infty=\bigcup_{t'}\Sigma_{pt'-1}=\bigoplus_{\alpha=0}^{p-1}\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}$, of dimension $p(p+1)/2$, equal to $\Sigma_{pt'-1}$ for every $t'\ge2p-1$, $t'\ne2p$.

*Proof.* Corollary 2.4, Corollary 3.5, Theorem 4.1. $\square$

**Corollary 4.3 (Conjecture 5.6(d): the loss-one image of $\mu^2$).** For $G=\mu_{p^\infty}^2$, $p$ odd, $n\ge2$,
$$\operatorname{im}\sigma_{n,1}=F^{n-1}_*\Big(\big(A\otimes\operatorname{Sym}^{p-1}(\bar w_1,\bar w_2)\big)\cap\ker\Psi\ \oplus\ \bigoplus_{\alpha=1}^{\alpha(n)}A\otimes\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}(\bar w_1,\bar w_2)\Big),\qquad\alpha(n)=\min\Big(p-1,\frac{p^{n-2}-1}2\Big).$$

*Proof.* By the loss-one theorem ([symbol-image.md](symbol-image.md), Theorem 1.5 and Corollary 2.3), $\operatorname{im}\sigma_{n,1}=F^{n-1}_*(S_m\cap\ker\Psi)$ with $m=p^{n-1}-1=pt'-1$, $t'=p^{n-2}$, and $S_m=A\otimes_k\Sigma_m$ [Q5, 0.7]. Here $t'$ is odd, so $t'\ne2p$ and $\lfloor(t'-1)/2\rfloor=(p^{n-2}-1)/2$; Theorem 4.1 gives $S_m=\bigoplus_{\alpha\le\alpha(n)}A\otimes\Delta^\alpha\operatorname{Sym}^{p-1-\alpha}$. $\Psi$ is a ring homomorphism with $\Psi(\bar w_k)=\Psi(\bar W_k)=\bar r_k$ ([Q5-proof-5.1.md](Q5-proof-5.1.md), Theorem 2.1 and Proposition 3.4: Conjecture 5.1(b),(c) for $\mu^g$), so $\Psi(\Delta)=0$ and $\Psi$ kills the summands with $\alpha\ge1$. $\square$

**Status of the hypotheses.** The inclusions "$\subseteq$" in 4.1–4.3 (the upper bounds, which were the stuck step) are proved above for every odd $p$, using from [bd] only Theorem A (with Proposition 1.5), Lemma 2.1 and Lemma 5.3. The inclusions "$\supseteq$" are Theorem C of [bd]: a complete proof for $p\ge5$; for $p=3$ its case $\nu=0$ (the classes $\Delta$, $\Delta^2$ at levels $t\ge2p$) rests on the exact machine valuations [bd, 4.3]. Corollary 4.3 further uses the loss-one theorem and Conjecture 5.1, both proved in this thread.

## 5. By-products

The following facts were found on the way. They are not used above; (3) is the "first-order" Sen equation of Remark 3.6. All four were checked on the computed $\Sigma_m$ (`check_sen.py`, §6). Let $\partial_k^{\,p^j}\gamma_n=\gamma_{n-p^je_k}$ (a derivation of $\Gamma$ in characteristic $p$) and note $t_l\gamma_n=(n_l+1)\gamma_{n+e_l}$. For $F\colon\mathbf Z_p^2\to k[[q]]$ of Mahler level $\ge m$ (i.e. $p\operatorname{ord}_qc_n(F)\ge(p-1)m+|n|$ for all $n$) write $\operatorname{LF}_m(F)=\sum_n([q^{o_m(n)}]c_n(F))\gamma_n$.

**Proposition 5.1.** Let $m\ge1$.

1. *(Frobenius.)* No $\gamma_{pn'}$ occurs in $\Sigma_m$.
2. *(Functoriality.)* For $g\in M_2(\mathbf Z_p)$ let $g^*h=h\big(\prod_l(1+x_l)^{g_{1l}}-1,\prod_l(1+x_l)^{g_{2l}}-1\big)$, so that $f_{g^*h}=f_h\circ g$. Then $g^*\operatorname{Fil}^m\subseteq\operatorname{Fil}^m$ and $\bar{\mathcal E}(\operatorname{lt}_m(g^*h))=\rho(\bar g)\,\bar{\mathcal E}(\operatorname{lt}_mh)$, where $\rho(\bar g)$ is the divided power endomorphism of $\Gamma$ with $t_k\mapsto\sum_l\bar g_{kl}t_l$. So $\Sigma_m\subseteq\Gamma$ is stable under $M_2(\mathbf F_p)$. (The same holds for homomorphisms between tori of different dimensions; for a map $\mu\to\mu^2$ this says that the restriction of $\Sigma_m$ to a line lies in the one-variable $\Sigma_m=k\gamma_{m\bmod p}$, resp. $0$ if $p\mid m$.)
3. *(Sen derivations.)* $\mathcal D_j\Sigma_m=0$ for all $j\ge1$, where $\mathcal D_j=\sum_kt_k\partial_k^{\,p^j}$.
4. *(Raising operators.)* $t_l\partial_k^{\,p}$ maps $\Sigma_m$ into $\Sigma_{m+1}$, for all $k,l\in\{1,2\}$. These four operators commute pairwise ($\partial_k^{\,p}$ is a derivation killing $t_l$); they are the action of $(1+pM_2(\mathbf Z_p))/(1+p^2M_2(\mathbf Z_p))\cong M_2(\mathbf F_p)$ on $\operatorname{gr}\,P$, and their trace $\mathcal D_1$ acts by zero.

*Proof.* (1) By (F), $\operatorname{ord}_qc_{pn'}(h)=p\operatorname{ord}_qc_{n'}(h')\ge(p-1)m+|n'|>o_m(pn')=\frac{p-1}pm+|n'|$.
(2) $\binom{ga}n$ is a polynomial of degree $|n|$ in $a$ with values in $\mathbf Z_p$, so $\binom{ga}n=\sum_{|j|\le|n|}e_{nj}\binom aj$ with $e_{nj}\in\mathbf Z_p$, and comparing the parts of degree $|n|$: $\prod_k(\sum_lg_{kl}a_l)^{n_k}/n!=\sum_{|j|=|n|}e_{nj}a^j/j!$, i.e. $\rho(\bar g)\gamma_n=\sum_{|j|=|n|}\bar e_{nj}\gamma_j$. A term $c_n(F)\bar e_{nj}$ of $c_j(F\circ g)$ has level $\ge m+(|n|-|j|)/(p-1)$. Hence $F\circ g$ has level $\ge m$ and $\operatorname{LF}_m(F\circ g)=\rho(\bar g)\operatorname{LF}_m(F)$; apply (A).
(3), (4) Let $g=1+p^jE$, $E\in M_2(\mathbf Z_p)$. In $\mathbf F_p[[T]]$, $(1+T)^{(ga)_k}=(1+T)^{a_k}(1+T^{p^j})^{(Ea)_k}$, so
$$\binom{(ga)_k}{n_k}\equiv\sum_{i\ge0}\binom{a_k}{n_k-p^ji}\binom{(Ea)_k}i\pmod p .$$
The term $i$ is an integer-valued polynomial of degree $\le n_k-(p^j-1)i$. So modulo $p$, $\binom{ga}n-\binom an$ is a combination of $\binom a{j'}$ with $|j'|\le|n|-(p^j-1)$, and its part of degree $|n|-(p^j-1)$ is that of $\sum_{k,l}E_{kl}\,a_l\binom a{n-p^je_k}$, namely $\sum_{k,l}\bar E_{kl}(n_l-p^j\delta_{kl}+1)\binom a{n-p^je_k+e_l}$. A coefficient $c_n(F)$ contributes to $c_{j'}(F\circ g-F)$ at level $\ge m+(|n|-|j'|)/(p-1)$. Hence, with $r_j=(p^j-1)/(p-1)$, $F\circ g-F$ has level $\ge m+r_j$ and
$$\operatorname{LF}_{m+r_j}(F\circ g-F)=\sum_{k,l}\bar E_{kl}\,t_l\partial_k^{\,p^j}\operatorname{LF}_m(F).$$
For $j=1$ and $F=f_h$: $F\circ g-F=f_{g^*h-h}$, so $g^*h-h\in\operatorname{Fil}^{m+1}$ and $\sum\bar E_{kl}t_l\partial_k^{\,p}\,\bar{\mathcal E}(\operatorname{lt}_mh)=-\bar{\mathcal E}(\operatorname{lt}_{m+1}(g^*h-h))\in\Sigma_{m+1}$: (4). For $E=1$: $F\circ g=\gamma_{1+p^j}\circ F$ by Lemma 3.2 and $\gamma_{1+p^j}(q)=q+q^{p^j}+q^{p^j+1}$, so $\gamma_{1+p^j}(z)-z\in q^{\operatorname{ord}z+p^j-1}k[[q]]$ and $F\circ g-F$ has level $\ge m+p\,r_j>m+r_j$; so $\mathcal D_j\operatorname{LF}_m(F)=0$: (3). $\square$

**Remark 5.2.** For $p=3$ the conditions of Corollary 1.4(2) and Proposition 5.1(1)–(3) cut out $\Sigma_m$ exactly for $m\le9$ and $m=11,12,13,16,18,19$, and a strictly larger space for every other $m\le50$ (dimensions $6,7,9,7$ against $\dim\Sigma_m=5,6,7,5$ at $m=10,14,15,17$; `python3 cand2.py 3 54`): they see neither the exception $t=p$ ($\Delta\notin\Sigma_{10}$, $\Delta^2\notin\Sigma_{17}$) nor (K2), (K3). In the residues $m\not\equiv-1$ the full structure of $\Sigma_m$ (which is not contained in $\mathcal R$ from $m=18$ on for $p=3$) remains open; Theorem 1.3, Corollary 1.4(4) and the coset Sen equation $\tau'^bF_b-F_b\in\mathcal L_{R+p-1}$ (Proposition 3.3(5); its proof does not use the residue of $m$) are the available tools.

## 6. Numerical evidence and commands

Scripts are in [`scripts/symbols/stuckU/`](../../scripts/symbols/stuckU/) (Python 3 with numpy; run from that directory). The engine [`dual.py`](../../scripts/symbols/stuckU/dual.py) is an independent implementation of (A): it computes the functionals $h\mapsto[q^o]c_n(h)$ on monomials through (0.1) and obtains $\operatorname{Fil}^m$ and $\Sigma_m$ ($\mu^2$ over $\mathbf F_p$, all $m<T$) by exact linear algebra over $\mathbf F_p$. `python3 dual.py 3 40` and `python3 dual.py 5 30` reproduce the dimensions $\dim\Sigma_m$ of the tables of [Q5, §4].

| command | what is tested | result |
|---|---|---|
| `python3 check_cost.py 3 70`, `... 5 50`, `... 7 36` | (A) Lemma 1.2, $\operatorname{ord}_qA_j=\omega(j)$, $\operatorname{lc}A_j=u_j$, the three formulas for $d(j)$, exactly in $\mathbf F_p[[q]]$ for $j,n\le20$, $52$, $58$; (B) Corollary 1.4(1),(2),(3) on a basis of $\operatorname{Fil}^m$ for all $m<T$; (C) Proposition 2.2 for all $\alpha$ with $(2p+1)\alpha+p<T$ | no violation; 30, 189, 193 nonzero instances of 1.4(3); $\lambda_{(\alpha,p\alpha)}$ vanishes on $\operatorname{Fil}^{(2p+1)\alpha+p}$ and not on $\operatorname{Fil}^{(2p+1)\alpha}$, for $\alpha=1,2$ ($p=3$), $\alpha=1,\dots,4$ ($p=5$), $\alpha=1$ ($p=7$) |
| `python3 check_rule.py 3 90`, `... 5 80`, `... 7 50` | Lemma 2.1; Corollary 2.4 ($\Sigma_m\cap\mathcal R$ = span of the rule) for all $1\le m<T$; Theorem 4.1 ($\Sigma_{pt'-1}=\mathcal R_{t'}$) for all $pt'-1<T$; the solution space of (K1)–(K3) is $\bar{\mathcal E}(\mathcal R^{(-1)})$, of dimension $p(p+1)/2$ | no violation ($30$, $16$, $7$ levels $m\equiv-1$; $48$ s, $60$ s, $7$ s) |
| `python3 check_fiber.py 3 64 6`, `... 5 52 4`, `... 7 44 3` | Proposition 3.3(1)–(5) and Theorem 3.4 on random $h\in\operatorname{Fil}^m$, all $m=pt'-1\le T-2p-2$: orders of $c_{n'}(F_b)$, $\sigma_0=0$, $g_{\zeta b}=g_b$, $g_b=Y(b)$, $\tau'^bF_b-F_b\in\mathcal L_{R+p-1}$, $\sum b_k\partial'_kg_b=0$, (K1)–(K3) | no violation ($114$, $32$, $12$ elements, all but one of exact valuation $m$) |
| `python3 check_sen.py 3 60`, `... 5 45` | Proposition 5.1 on bases of $\Sigma_m$, $m<T$: $\mathcal D_j\Sigma_m=0$ ($j\le3$), no $\gamma_{pn'}$, stability under generators of $M_2(\mathbf F_p)$, $t_l\partial_k^{\,p}\Sigma_m\subseteq\Sigma_{m+1}$ | no violation ($618$, $746$ nonzero images $t_l\partial_k^{\,p}y$) |
| `python3 cand2.py 3 54`, `python3 cand3.py 3 30 14` | Remarks 3.6, 5.2: the space cut out by the cost bound and Proposition 5.1(1)–(3) | equal to $\Sigma_m$ for $m\le9$, $m=11,12,13,16,18,19$; larger otherwise |
| `python3 show.py 5 40 16`, `python3 show.py 3 30 10` | bases of $\Sigma_{3p+1}$ in the basis $\gamma_n$ | $\gamma_{(1,p)},\gamma_{(p,1)}$ do not occur |
| `python3 cert.py 3 1 3 8 14`, `python3 cert.py 5 1 5 14 20` | the functional $[q^{3p-1}]c_{(1,p)}$, of weight $3p+1$, is a combination of functionals of weight $\le3p$ (dual form of Proposition 2.2, $\alpha=1$) | yes; the term of weight $3p$ is $[q^{3p-1}]c_{(2p-1,1)}$ |

The tables of [Q5, §4] (`sigma_table.py`, `delta_rule.py`; $(p,T)=(3,90),(5,126)$) are a further independent confirmation of Corollaries 2.4, 4.2: they were computed with the envelope engine `mu_engine.py`, not with Mahler coefficients.

## 7. Log

**What worked.**

* *Pochhammer basis (Theorem 1.3).* The step operator $T-1$ (difference in $a$) is bidiagonal on $\pi_j=\prod_{l<j}(Z-\epsilon^l)$, so the matrix of Mahler coefficients $c_n(\pi_j)$ is triangular with diagonal $A_j$, $\operatorname{ord}_qA_j=\omega(j)$. This gives $v$ on $k[[q]][[x]]$ in closed form and the cost $d$; it replaces the bound $|n|\le m$ by $d(n)\le m$, which is the factor $2p$ per $\Delta$ of (U)(c).
* *Both sides of the pairing (Corollary 1.4(4), Proposition 2.2).* The exception $t=p$ is not visible on the leading forms alone ($d(n)\le m$, $d(n)\equiv m$ hold for $\Delta^\alpha$ at $m=(2p+1)\alpha+p$). It follows from the cost bound on the monomials of $h$ together with the trivial bound $c_n(x^i)\in q^{\max(n,i)}$ and the Frobenius $c_{pn}(x^i)(q)=c_n(x^i)(q^p)$: the functional $\lambda^{(m)}_{(\alpha,p\alpha)}$ only meets monomials of cost $<m$. The dual certificates of `cert.py` suggested this.
* *Sen equation on cosets (§3).* The equivariance under $\epsilon\mapsto\epsilon^{1+p}$ gains $p$ levels, while on the coset $b+p\mathbf Z_p^2$ the substitution $a'\mapsto(1+p)a'+b$ moves the coarse leading form by $\sum b_k\partial'_k$ at the cost of one level. With the homogeneity under $\mu_{p-1}\subseteq\mathbf Z_p^\times$ this is a polynomial identity of degree $p$ in $b\in\mathbf F_p^2$, whose coefficients are (K1)–(K3).

**What failed or was abandoned.**

* F1. *The invariant derivations.* (D): "$\delta_k=(1+x_k)\partial_{x_k}$ maps $\operatorname{Fil}^m$ into $\operatorname{Fil}^{m-p}$, with $\operatorname{lt}(\delta_kh)=\pm\partial_k^{\,p}\operatorname{lt}(h)$". Numerically true on $P$: the largest drop of $v$ under $\delta_k$ on bases of $\operatorname{Fil}^m$ is exactly $p$ in every residue class (`python3 test_delta.py 3 40 22`, `... 5 40 24`). It would give $\partial_k^{\,p}\Sigma_m\subseteq\Sigma_{m-p}$, a lowering operator complementary to the raising operators of Proposition 5.1(4), but I found no proof. Its natural extension (D$^+$) to $k[[q]][[x]]$, $v(\delta\pi_j)\ge d(j)-p$, is false: the drop is $p^e$ for $p^e\le j<p^{e+1}$ (`python3 poch1.py 3 40`: drop $9$ for $9\le j<27$, $27$ at $j\ge27$; `python3 poch1.py 5 60`: $25$ for $j\ge25$). So (D) is a property of the subspace $P$, and remains open.
* F2. *Translations.* $\tau_k\colon x_k\mapsto\epsilon(1+x_k)-1$ acts on $k[[q]][[x]]$ and $(\tau_k-1)$ raises the level by $1/(p-1)$ with symbol $\partial/\partial t_k$, but it does not preserve $P$ ([bd], B3); an attempt to recover $\delta_k$ from $\tau_k^{\,p}$ by interpolation was circular.
* F3. *Leading forms over $k[[q]]$.* The guess that the leading forms of elements of $k[[q]][[x]]$ (or $\mathcal O^\flat[[x]]$) of level $r$ lie in $\sum_m\Sigma_m$ is false: there is cancellation against powers of $q$, and by Theorem 1.3 every $\gamma_j$ is a leading form over $k[[q]]$.
* F4. *First-order constraints.* The Sen derivations $\mathcal D_j$, the Frobenius vanishing, $M_2(\mathbf F_p)$-stability and the restrictions to lines (Proposition 5.1), even with the cost bound, do not cut out $\Sigma_m$ (Remark 5.2): they miss (K2), (K3) and the exception $t=p$. A second-order consequence of the scalar Sen equation ($\kappa_{p-1;(b,c)}=\kappa_{0;(b,c)}$ for $b,c\ge1$) was found first and is superseded by Theorem 3.4.
* F5. *Division by $x_l^{\,p}$.* Trying to peel off factors $x_l^{\,p}$ (inverse of the periodicity operator of [bd, Theorem B]) is not controlled by $v$.
* F6. *Restriction to lines with $p$-adic refinement* (pulling back along $a\mapsto(c_1a,c_2a)$, $c\in\mathbf Z_p^2$, and expanding in $c$) gave nothing beyond Proposition 5.1.

**Corrections made on the way.** The sign of the level shift of $\tau_k-1$ (it raises the level); $\gamma_n\mapsto\gamma_{n-pe_k}$ is the derivation $\partial_k^{\,p}$, not a divided power of $\partial_k$; $g_b$ equals $Y(b)$ only after the homogeneity argument (Proposition 3.3(3),(4)), since the terms with $1\le|n_0|\le p-2$ have non-integral level in $(m,m+1)$ and are not zero a priori.

**Open.** (i) (D) on $P$ (F1). (ii) The structure of $\Sigma_m$ outside $\mathcal R$ in the residues $m\not\equiv-1$; the coset Sen equation $\tau'^bF_b-F_b\in\mathcal L_{R+p-1}$ (Proposition 3.3(5), whose proof does not use the residue of $m$) and Corollary 1.4(4) apply there as well. (iii) A machine-free proof of [bd, Theorem C] for $p=3$, $\nu=0$. (iv) The analogue for $\mu^g$, $g\ge3$, where the $\Delta$-rule is false as stated [Q5, R6]: Theorem 1.3, Corollary 1.4 and Proposition 3.3 hold verbatim, but for $m\equiv-1$ the leading form then also has components with $|n_0|=2p-1,3p-1,\dots$, which $g_b$ does not see.
