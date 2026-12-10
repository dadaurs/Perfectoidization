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

*Example ($\alpha=1$, the first open instance).* $m=3p+1$, $n=(1,p)$, $o_m(n)=3p-1$. The only monomials $x^i$ that pair nontrivially with the functional $h\mapsto[q^{3p-1}]c_{(1,p)}(h)$ have $i\le(p-1,2)$ or $i\le(2p-1,1)$, of cost at most $p+1$ resp. $3p$; an element of $\operatorname{Fil}^{3p+1}$ has no monomial of cost $\le3p$. So $\gamma_{(1,p)}$ does not occur in $\Sigma_{3p+1}$, and $\Delta\notin\Sigma_{3p+1}$. (At the level $2p+1$ the same functional index is fed by $x_1^{\,p}x_2$ and $x_1x_2^{\,p}$, of cost exactly $2p+1$: this is $K'$ of [bd, Proposition 4.1].)

**Theorem 2.3 ((U$'$)).** Let $m\ge1$ and $y=\sum_{\alpha,\nu}\lambda_{\alpha,\nu}\Delta^\alpha\bar w^\nu\in\Sigma_m$, the sum over $0\le\alpha\le p-1$, $\nu\in[0,p)^2$ with $\alpha+|\nu|\le2p-2$, $\lambda_{\alpha,\nu}\in k$. Then $\lambda_{\alpha,\nu}=0$ unless
$$t:=m-(2p+1)\alpha-|\nu|\in p\,\mathbf Z_{\ge0},$$
and moreover $\lambda_{\alpha,0}=0$ if $t=p$, and $\lambda_{0,0}=0$.

*Proof.* By Lemma 2.1(1) the coefficient of $\gamma_n$ in $\bar{\mathcal E}(y)$, $n\in\operatorname{supp}(\alpha,\nu)$, is a unit times $\lambda_{\alpha,\nu}$. Let $y=\operatorname{lt}_m(h)$, $h\in\operatorname{Fil}^m$; by (A) this coefficient is $\pm\lambda^{(m)}_n(h)$. If $\lambda_{\alpha,\nu}\ne0$, Corollary 1.4(2) and Lemma 2.1(2) give $(2p+1)\alpha+|\nu|=d(n)\le m$ and $\equiv m\pmod p$. If $\nu=0$, $\alpha\ge1$ and $t=p$, apply Proposition 2.2 to $n=(\alpha,p\alpha)\in\operatorname{supp}(\alpha,0)$. Finally $\operatorname{supp}(0,0)=\{0\}$ and $\lambda^{(m)}_0(h)=[q^{(p-1)m/p}]h(0)=0$ for $m\ge1$, because $c_0(h)=h(0)\in k$. $\square$

**Corollary 2.4 (first assertion of Conjecture 5.4(d)).** For every $m\ge1$, $\Sigma_m\cap\mathcal R$ has the basis $\{\Delta^\alpha\bar w^\nu:(\alpha,\nu)\ne(0,0),\ \alpha+|\nu|\le2p-2,\ t\in p\mathbf Z_{\ge0},\ t\ne p\text{ if }\nu=0\}$.

*Proof.* These elements lie in $\Sigma_m$ by (C). Conversely an element of $\Sigma_m\cap\mathcal R$ is a combination of the basis of Lemma 2.1(1), and Theorem 2.3 kills the other coefficients. $\square$
