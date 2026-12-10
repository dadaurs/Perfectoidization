# Q4. Proofs: the mod $p$ fibre of the Katz map

**Status (2026-12-08).** Statements 4.1–4.4 of [the conjectures note](Q4-mod-p-fibre.md) are proved here.

* 4.2 (tilted criterion) holds for every connected $G$ over unramified $K$. This is Proposition 1.1.
* 4.1 (line criterion) for $\mu_{p^\infty}^g$ is Corollary 1.3.
* 4.3 (line products) is Proposition 2.2.
* 4.4 (Dickson–line structure, $g=2$) is Theorem 3.2. It follows from the key inequality, Theorem 3.1:
$$w(f)\le\operatorname{ord}(f)+\gamma\big(v_{L_2}(\operatorname{in}f)\big).$$
The proof blows up the formal plane along the one-parameter subgroups and uses the proximity inequality. Lucas' theorem describes the tree of infinitely near points.

Statement 4.5 ($g\ge3$) is not treated here.

Notation follows the conjectures note and the paper (*Functions on Tate modules and their perfectizations*, §§1, 9, 10). For a nonzero power series $f$, $\operatorname{ord}(f)$ is its order and $\operatorname{in}(f)$ its form of lowest degree.

---

## 1. The tilted criterion (4.2)

Let $K/\mathbf Q_p$ be finite unramified with residue field $k$. Let $G$ be a connected $p$-divisible group over $\mathcal O_K$, with $R$, $A=R/p$ and $T=T_pG(\mathcal O_{\mathbf C_p})$ as in §1 of the paper, and put $M=M_K=\ker(A\to S_K/p)$. Write $\mathcal O=\mathcal O_{\mathbf C_p}$ and $\mathcal O^\flat=\varprojlim_{F}\mathcal O/p$, with $z\mapsto z^\sharp$ the usual multiplicative map. Normalise $v^\flat(z)=v_p(z^\sharp)$, so that $v^\flat(p^\flat)=1$. The projection $\mathrm{pr}_0\colon\mathcal O^\flat\to\mathcal O/p$ is $z\mapsto z^\sharp\bmod p$.

The ring $A$ is semiperfect (§9, (7)). Put $A^\flat=\varprojlim_FA$, a perfect ring, and let $\mathrm{pr}_0\colon A^\flat\to A$ be the surjective projection. A point $t\in T$ is a continuous homomorphism $t\colon R\to\mathcal O$. Its reduction $\bar t\colon A\to\mathcal O/p$ induces $t^\flat=\varprojlim_F\bar t\colon A^\flat\to\mathcal O^\flat$, and we write $F(t^\flat)=t^\flat(F)$. By construction,
$$F(t^\flat)^\sharp\equiv \bar t(\mathrm{pr}_0F)\pmod p\qquad(F\in A^\flat).\tag{1.1}$$
In the coordinates of (7), $A^\flat$ contains $k[x_1^{1/p^\infty},\dots,x_g^{1/p^\infty}]$, $t^\flat$ is the point $(x_i(t^\flat))_i\in(\mathfrak m^\flat)^g$ of the universal cover of the special fibre, and $F(t^\flat)$ is the value of $F$ at that point. For the zero point, $F(0)\in k$ is the image of $F$ under the augmentation.

**Proposition 1.1.** Let $F\in A^\flat$ and $\bar f=\mathrm{pr}_0F\in A$. Then
$$\bar f\in M\iff F(0)=0\ \text{ and }\ v^\flat\big(F(t^\flat)\big)>1\ \text{ for all }t\in T\smallsetminus\{0\}.$$

*Proof.* *Step 0: condition (11) does not depend on the lift.* Let $f,f'\in\mathcal O(G[p^n])$ with $f'=f+pg$. Since $G$ is connected, $\mathcal O(G[p^n])$ is local with residue field $k$, so all geometric points of $G[p^n]$ have the same reduction. Hence $g(t)-g(0)\in\mathfrak m_{\mathcal O}$ and $v_p\big((f'(t)-f'(0))-(f(t)-f(0))\big)>1$. Also $f'(0)\equiv f(0)\pmod p$. So (11) of Prop. 10.1, with $a=p$, holds for $f$ if and only if it holds for $f'$.

*Step 1: a lift adapted to $F$.* Put $H=F^{1/p}\in A^\flat$ and choose a finite-level $g\in\mathcal O(G[p^n])$ lifting $\mathrm{pr}_0H$. This is possible because $A=R/p$ is the reduction of $\varinjlim_n\mathcal O(G[p^n])$. Then $f:=g^p$ lifts $(\mathrm{pr}_0H)^p=\bar f$. For $t\in T$, (1.1) gives $g(t)\equiv H(t^\flat)^\sharp\pmod p$, hence
$$f(t)=g(t)^p\equiv\big(H(t^\flat)^\sharp\big)^p=F(t^\flat)^\sharp\pmod{p^2}.\tag{1.2}$$

*Step 2.* At $t=0$, (1.2) reads $f(0)\equiv[F(0)]\pmod{p^2}$, with $[\cdot]$ the Teichmüller lift. So $f(0)\in p\mathcal O_K$ if and only if $F(0)=0$, and in that case $f(0)\in p^2\mathcal O_K$. Assume $F(0)=0$. For $t\in T$, (1.2) and $f(0)\in p^2\mathcal O$ give
$$v_p(f(t)-f(0))>1\iff v_p\big(F(t^\flat)^\sharp\big)>1\iff v^\flat\big(F(t^\flat)\big)>1.$$

By Step 0, Prop. 10.1 may be applied to the lift $f$. Its condition runs over the geometric points of $G[p^n]$, and each of them is the image of some $t\in T$. This proves "$\Leftarrow$". For "$\Rightarrow$", the condition holds at every $t\in T$ whose image in $G[p^n]$ is nonzero. If $t\ne0$ maps to $0$, then $f(t)=f(0)\in p^2\mathcal O$, and (1.2) gives $v^\flat(F(t^\flat))\ge2$. $\square$

**Remark 1.2.** The right-hand side is a condition on $F$. The proposition shows that it depends only on $\bar f$. In particular $v^\flat(F(t^\flat))>1$ for all $t\ne0$ whenever $\mathrm{pr}_0F=0$, for example for $F=x_i$ in (7). Thus the criterion is well defined on $k[x_i^{1/p^\infty}]/(x_i)$, as stated in 4.2.

**Corollary 1.3 (= 4.1).** Let $G=\mu_{p^\infty}^g$ over $\mathbf Z_p$, $P=\mathbf F_p[x_1^{1/p^\infty},\dots,x_g^{1/p^\infty}]$ with $x_i^{1/p^n}=Z_i^{1/p^n}-1$. With $\operatorname{ord}_a$ and $w$ as in the conjectures note,
$$M=\{f\in P:\ w(f)>1-\tfrac1p\}\big/(x_1,\dots,x_g).$$
At level $N$ this is the binomial criterion stated in 4.1.

*Proof.* Fix a generator $\varepsilon=(\varepsilon_n)$ of $\mathbf Z_p(1)$ and put $\varepsilon^\flat=(\varepsilon_n\bmod p)_n\in\mathcal O^\flat$. Then $v^\flat(\varepsilon^\flat-1)=\lim_np^n\,v_p(\varepsilon_n-1)=p/(p-1)$. A point of $T$ is $t=(\varepsilon^{a_1},\dots,\varepsilon^{a_g})$ with $a\in\mathbf Z_p^g$, and $\bar t(x_i^{1/p^n})=\varepsilon_n^{a_i}-1\bmod p$. Hence
$$t^\flat(x_i^{1/p^n})=\big((\varepsilon^\flat)^{a_i}-1\big)^{1/p^n}\quad\text{and}\quad F(t^\flat)=(\iota_a^*F)(\varepsilon^\flat-1).$$
For $F\in P$, $\iota_a^*F$ is a power series in some $y^{1/p^n}$ with coefficients in $\mathbf F_p$. So
$$v^\flat(F(t^\flat))=\tfrac p{p-1}\operatorname{ord}_a(F).$$
If $a=p^ja'$ with $a'$ primitive, then $\iota_a^*=[p^j]^*\iota_{a'}^*$ with $[p^j]^*y=y^{p^j}$, so $\operatorname{ord}_a\ge\operatorname{ord}_{a'}$. Therefore the condition of Proposition 1.1 reads $\operatorname{ord}_{a}(F)>1-1/p$ for all primitive $a$. This condition depends only on $[a]\in\mathbf P^{g-1}(\mathbf Z_p)$, since $\iota_{ua}^*=[u]^*\iota_a^*$ and $[u]^*$ preserves $\operatorname{ord}_y$ for $u\in\mathbf Z_p^\times$. It implies $F(0)=0$.

At level $N$, $f=\sum_\lambda c_\lambda[\lambda]$ with $[\lambda]=\prod_i(1+\xi_i)^{\lambda_i}$, $\xi_i=x_i^{1/q}$, and
$$\iota_a^*f=\sum_\lambda c_\lambda(1+\eta)^{a\cdot\lambda},\qquad\eta=y^{1/q}.$$
Its coefficient of $\eta^i$ is $\sum_\lambda c_\lambda\binom{a\cdot\lambda}{i}$, and the condition is the vanishing of these coefficients for $i\le m=q-q/p$. $\square$

The direct proof sketched in the conjectures note is also complete. It restricts Prop. 10.1 to lines, applies Prop. 2.1 of [the Katz note](../katz-injectivity-check.md), and uses $f(\iota_a(z))=(\iota_a^*f)(z)$ with the decomposition $t=\iota_a(\zeta^{p^v})$ of a nonzero point of $\mu_{p^N}^g$.

---

## 2. Line products (4.3)

From now on $g=2$. Let $\mathcal P=\mathbf F_p[[x_1,x_2]]$ be the completed group algebra of $\mathbf Z_p^2$, with $1+x_i$ the basis vectors. For $f\in\mathcal P$ and primitive $a\in\mathbf Z_p^2$ put
$$\operatorname{ord}_a(f)=\operatorname{ord}_y f\big((1+y)^{a_1}-1,(1+y)^{a_2}-1\big)\in\mathbf Z_{\ge0}\cup\{\infty\},\qquad w(f)=\min_{[a]\in\mathbf P^1(\mathbf Z_p)}\operatorname{ord}_a(f).$$
In this section and the next, orders are counted in units of $1/q$: for a polynomial $f$, the value $w(f(\xi))$ of the conjectures note, with $\xi_i=x_i^{1/q}$, equals $w(f)/q$. So $w(f)$ is the order of $f(\xi)$ in units of $1/q$, and both 4.3 and 4.4 are statements about $\mathcal P$ and $\mathbf F_p[x_1,x_2]$. Each $\operatorname{ord}_a$ is additive on products and satisfies the ultrametric inequality, so
$$w(fg)\ge w(f)+w(g),\qquad w(f+g)\ge\min(w(f),w(g)),$$
and $w(x^\mu)\ge|\mu|$. Geometrically, $\operatorname{ord}_a(f)$ is the intersection multiplicity of $f$ with the formal one-parameter subgroup $C_a=\iota_a(\widehat{\mathbf G}_m)\subset\widehat{\mathbf G}_m^2$.

**Lemma 2.1.** (i) For $c\in\mathbf Z_p$, $\operatorname{ord}_y\big((1+y)^c-1\big)=p^{v_p(c)}$. (ii) For primitive $u,t\in\mathbf Z_p^2$, $v_p(\det(u,t))\ge j$ if and only if $[u]=[t]$ in $\mathbf P^1(\mathbf Z/p^j)$.

*Proof.* (i) If $c=p^vc'$ with $c'$ a unit, then $(1+y)^c-1=(1+y^{p^v})^{c'}-1=c'y^{p^v}+\cdots$. (ii) Complete $u$ to a basis $(u,u')$ of $\mathbf Z_p^2$ and write $t=\alpha u+\beta u'$. Then $\det(u,t)=\beta\det(u,u')$, with $\det(u,u')$ a unit. $\square$

**Proposition 2.2 (= 4.3).** With $\ell_{[a:b]}$ and $\mathbb G_k$ as in the conjectures note,
$$\operatorname{in}(\mathbb G_k)=\big((-1)^pL_2\big)^{p^{k-1}},\qquad w(\mathbb G_k)=2p^k+(k-1)(p-1)p^{k-1}=:\gamma_k .$$

*Proof.* Note that $(1+x_1)^b-1=bx_1+\cdots$ and, for $p\mid a$, $(1+x_2)^a-1=(1+x_2^p)^{a/p}-1$ has order at least $p$. Hence $\operatorname{in}\ell_{[1:b]}=bx_1-x_2$ and $\operatorname{in}\ell_{[a:1]}=x_1$. Taking the product,
$$\operatorname{in}\mathbb G_k=\Big(x_1\prod_{c\in\mathbf F_p}(cx_1-x_2)\Big)^{p^{k-1}}=\big((-1)^p(x_1x_2^p-x_1^px_2)\big)^{p^{k-1}}.$$

For primitive $t$, $\iota_t^*\ell_{[1:b]}=(1+y)^{t_2}\big((1+y)^{bt_1-t_2}-1\big)$ and $\iota_t^*\ell_{[a:1]}=(1+y)^{at_2}\big((1+y)^{t_1-at_2}-1\big)$. By Lemma 2.1(i),
$$\operatorname{ord}_t\ell_{[a:b]}=p^{v_p(at_2-bt_1)}.$$
By Lemma 2.1(ii), $v_p(at_2-bt_1)=j$ exactly when $[a:b]$ and $[t]$ agree in $\mathbf P^1(\mathbf Z/p^j)$ but not in $\mathbf P^1(\mathbf Z/p^{j+1})$, for $j<k$. The fibres of $\mathbf P^1(\mathbf Z/p^k)\to\mathbf P^1(\mathbf Z/p^j)$ have $p^{k-j}$ elements. Hence:

* $p^k$ classes contribute $1$;
* for $1\le j<k$, $(p-1)p^{k-1-j}$ classes contribute $p^j$;
* the class of $[t]$ contributes $p^{v}$ with $v\ge k$.

The minimum over $t$ is attained exactly when $v=k$, for example $t=(1,b+p^k)$ for the class of $(1,b)$. It equals $p^k+(k-1)(p-1)p^{k-1}+p^k$. $\square$

---

## 3. The Dickson–line theorem (4.4)

For a nonzero binary form $\Phi$ over $\mathbf F_p$ and $\tau\in\mathbf P^1(\mathbf F_p)$, let $v_\tau(\Phi)$ be the exponent of the linear form vanishing at $\tau$ in $\Phi$. Since $L_2$ is, up to a unit, the product of these $p+1$ pairwise coprime linear forms,
$$v_{L_2}(\Phi)=\min_{\tau\in\mathbf P^1(\mathbf F_p)}v_\tau(\Phi).$$
For $e=\sum_{k\ge1}e_kp^{k-1}$ in base $p$ put
$$\gamma(e)=(p-1)\sum_{k\ge1}k\,e_kp^{k-1}=(p-1)\sum_{j\ge0}p^j\Big\lfloor\frac e{p^j}\Big\rfloor .$$
The two expressions agree because $\lfloor e/p^j\rfloor=\sum_{k>j}e_kp^{k-1-j}$. The function $\gamma$ is strictly increasing, by the second expression or by the carry computation $\gamma(e+1)-\gamma(e)=p^{j+1}-1>0$, where $j$ is the number of trailing digits $p-1$ of $e$. A product $x^\mu\prod_k\mathbb G_k^{e_k}$ with digits $e_k\in[0,p-1]$ and $E=\sum e_kp^{k-1}$ has order $|\mu|+(p+1)E$ and $w\ge|\mu|+\sum_ke_k\gamma_k$, and
$$\sum_ke_k\gamma_k=(p+1)E+\gamma(E).\tag{3.1}$$
To check (3.1), note that $\gamma_k-(p+1)p^{k-1}=k(p-1)p^{k-1}$.

**Theorem 3.1 (key inequality).** For every nonzero $f\in\mathcal P$,
$$w(f)\le\operatorname{ord}(f)+\gamma\big(v_{L_2}(\operatorname{in}f)\big).$$
Equality holds for $f=x^\mu\prod_k\mathbb G_k^{e_k}$ with digits $e_k\in[0,p-1]$.

The equality case follows from Proposition 2.2 and (3.1), since $v_{L_2}(x^\mu L_2^E)=E$. The proof of the inequality needs two lemmas.

**Lemma 3.3 (blowing up along the curves $C_{(1,b)}$).** Fix $0\ne f\in\mathcal P$. For a finite sequence $\beta=(\beta_1,\dots,\beta_j)\in\mathbf F_p^j$ define $f_\beta\in\mathbf F_p[[x,u]]$ and $m(\beta)=\operatorname{ord}(f_\beta)$ recursively by
$$f_\varnothing(x,u)=f(x,u),\qquad f_{(\beta,\beta')}(x,u)=x^{-m(\beta)}f_\beta\big(x,x(\beta'+u)\big).$$
Then:

1. $f_\beta$ is a nonzero power series, and $f_{(\beta,\beta')}(0,u)=\operatorname{in}(f_\beta)(1,\beta'+u)$.
2. $m(\beta,\beta')$ is at most the multiplicity of $\beta'$ as a root of the nonzero polynomial $\operatorname{in}(f_\beta)(1,X)$, which has degree at most $m(\beta)$. Hence
$$\sum_{\beta'\in\mathbf F_p}m(\beta,\beta')\le m(\beta),$$
and in particular $m(\beta,\beta')\le m(\beta)$. Also $m(\varnothing)=\operatorname{ord}f$ and $m(t)\le v_{[1:t]}(\operatorname{in}f)$.
3. For $b\in\mathbf Z_p$ put $\beta_k(b)=\binom bk\bmod p$ and $\beta_{\le j}(b)=(\beta_1(b),\dots,\beta_j(b))$. If $m(\beta_{\le J}(b))=0$, then
$$\operatorname{ord}_{(1,b)}(f)=\sum_{j<J}m(\beta_{\le j}(b)).$$

*Proof.* (1) A monomial $x^\alpha u^\delta$ of $f_\beta$, with $\alpha+\delta\ge m(\beta)$, becomes $x^{\alpha+\delta-m(\beta)}(\beta'+u)^\delta$. For fixed $r=\alpha+\delta-m(\beta)$ only finitely many monomials contribute, so the sum converges in $\mathbf F_p[[x,u]]$. Setting $x=0$ keeps exactly the terms with $\alpha+\delta=m(\beta)$. The resulting polynomial is nonzero, since a nonzero form $\Phi$ has $\Phi(1,X)\ne0$. So $f_{(\beta,\beta')}\ne0$.

(2) We have $\operatorname{ord}(h)\le\operatorname{ord}_u h(0,u)$ for any $h$. Summing root multiplicities over the distinct elements of $\mathbf F_p$ gives at most the degree. The multiplicity of $t$ as a root of $\operatorname{in}(f)(1,X)$ is the exponent of $x_2-tx_1$ in $\operatorname{in}(f)$.

(3) Put $u_j(s)=\sum_{k>j}\beta_k(b)s^{k-j}$. Then $u_0(s)=(1+s)^b-1$ and $u_j(s)=s\big(\beta_{j+1}(b)+u_{j+1}(s)\big)$. The recursion gives
$$f_{\beta_{\le j}}(s,u_j(s))=s^{m(\beta_{\le j})}f_{\beta_{\le j+1}}(s,u_{j+1}(s)),$$
so that
$$\operatorname{ord}_{(1,b)}f=\operatorname{ord}_sf(s,u_0(s))=\sum_{j<J}m(\beta_{\le j})+\operatorname{ord}_sf_{\beta_{\le J}}(s,u_J(s)).$$
If $m(\beta_{\le J})=0$, then $f_{\beta_{\le J}}$ is a unit and the last term vanishes. $\square$

In geometric terms, $f_\beta$ is the strict transform of $f$ at the infinitely near point $\beta$. Item 3 is Noether's formula for the smooth curve $C_{(1,b)}$, and item 2 is the proximity inequality.

**Lemma 3.4 (Lucas).** Let $r\ge1$ and $p^{r-1}\le j<p^r$. Then $b\mapsto\beta_{\le j}(b)$ factors through $\mathbf Z_p/p^r$ and is injective on $\mathbf Z_p/p^r$. More precisely, $\beta_{p^i}(b)$ is the $i$-th $p$-adic digit of $b$ for $i<r$.

*Proof.* For integers $n\ge0$ and $k<p^r$, Lucas' theorem gives $\binom nk\equiv\prod_i\binom{n_i}{k_i}\pmod p$, which involves only the digits $n_0,\dots,n_{r-1}$. Taking $k=p^i$ gives $n_i$. The map $b\mapsto\binom bk$ is continuous on $\mathbf Z_p$ and $\mathbf N$ is dense, so both statements extend to $b\in\mathbf Z_p$. $\square$

Thus the points $\beta_{\le j}(b)$, $b\equiv t\pmod p$, form a rooted tree. Its nodes at depth $j\in[p^{r-1},p^r)$ are the classes $b\bmod p^r$. It has a single chain of length $(p-1)p^{r-1}$ above each class, and it branches $p$-fold from depth $p^r-1$ to depth $p^r$, the $p$ branches being distinguished by $\beta_{p^r}=b_r$. This is the tree of infinitely near points shared by the curves $C_{(1,b)}$, consistent with $i(C_a,C_{a'})=p^{v_p\det(a,a')}$ from Lemma 2.1.

*Proof of Theorem 3.1.* Let $d=\operatorname{ord}f$ and $e=v_{L_2}(\operatorname{in}f)=\min_\tau v_\tau(\operatorname{in}f)$, and pick $\tau$ with $v_\tau(\operatorname{in}f)=e$. Exchanging $x_1$ and $x_2$ preserves $w$, $\operatorname{ord}$ and $v_{L_2}\circ\operatorname{in}$, since $L_2\mapsto-L_2$. So we may assume $\tau=[1:t]$ with $t\in\mathbf F_p$.

Choose the digits of $b=\sum_{k\ge0}b_kp^k\in\mathbf Z_p$ inductively. Put $b_0=t$. Having chosen $b_0,\dots,b_{k-1}$, choose $b_k\in\{0,\dots,p-1\}$ minimising $m(\beta_{\le p^k}(b))$. By Lemma 3.4 this quantity depends only on $b_0,\dots,b_k$, and the $p$ choices give the $p$ distinct values $\beta_{p^k}=b_k$ with the same $\beta_{<p^k}$. Write $\mu_j=m(\beta_{\le j}(b))$. Lemma 3.3(2) gives:

* $\mu_0=d$ and $\mu_1\le v_\tau(\operatorname{in}f)=e$;
* $\mu_{j+1}\le\mu_j$ for all $j$;
* $\mu_{p^k}\le\frac1p\sum_{\beta'\in\mathbf F_p}m(\beta_{<p^k},\beta')\le\mu_{p^k-1}/p$, by the choice of $b_k$.

By induction on $k$, $\mu_j\le\lfloor e/p^k\rfloor$ for $p^k\le j<p^{k+1}$, using $\lfloor\lfloor e/p^{k-1}\rfloor/p\rfloor=\lfloor e/p^k\rfloor$. In particular $\mu_j=0$ once $p^k>e$. Lemma 3.3(3) then gives
$$w(f)\le\operatorname{ord}_{(1,b)}(f)=\sum_{j\ge0}\mu_j\le d+\sum_{k\ge0}(p^{k+1}-p^k)\Big\lfloor\frac e{p^k}\Big\rfloor=d+\gamma(e).\qquad\square$$

**Theorem 3.2 (= Conjecture 4.4).** For an integer $c\ge0$ put $W_c=\{f\in\mathbf F_p[x_1,x_2]:w(f)\ge c\}$, an ideal, and $E_c(d)=\min\{E\ge0:d+\gamma(E)\ge c\}$.

1. $W_c$ is spanned by the products $x^\mu\prod_{k\ge1}\mathbb G_k^{e_k}$ with $|\mu|+\sum_ke_k\gamma_k\ge c$. Already the products with digits $e_k\in[0,p-1]$ suffice.
2. $\operatorname{in}(W_c)_d=L_2^{E_c(d)}\cdot\mathbf F_p[x_1,x_2]_{d-(p+1)E_c(d)}$, which is zero if $d<(p+1)E_c(d)$.
3. $h_d:=\dim\big(\mathbf F_p[x]/W_c\big)_d=\min\big(d+1,(p+1)E_c(d)\big)$, and $\operatorname{codim}W_c=\sum_{d<c}h_d$.

For $c=m+1$, $m=q-q/p$, this gives $M\cap V_N=W_{m+1}/(\xi_1^q,\xi_2^q)$ via Corollary 1.3. For $c=q$ it gives the mod $p$ Radon kernel $\mathcal R\cap V_N$. Hence
$$\dim V_N/(M\cap V_N)=\sum_{d\le m}\min\big(d+1,(p+1)E_{m+1}(d)\big).$$
The same formula holds over any field $k\supseteq\mathbf F_p$, with the same proof.

*Proof.* The products lie in $W_c$ by Proposition 2.2, $w(x_i)\ge1$ and supermultiplicativity.

Conversely, let $0\ne f\in W_c$ with $d=\operatorname{ord}f<c$. By Theorem 3.1, $d+\gamma(v_{L_2}(\operatorname{in}f))\ge c$. Since $\gamma$ is increasing, $E:=E_c(d)\le v_{L_2}(\operatorname{in}f)$, so $\operatorname{in}f=L_2^E\sum_{|\mu|=d-(p+1)E}c_\mu x^\mu$. Let $e_k$ be the digits of $E$ and put
$$g=\pm\sum_\mu c_\mu x^\mu\prod_k\mathbb G_k^{e_k},$$
with the sign of Proposition 2.2 chosen so that $\operatorname{in}g=\operatorname{in}f$. By (3.1), $w(g)\ge d-(p+1)E+(p+1)E+\gamma(E)\ge c$. Hence $f-g\in W_c$ and either $f-g=0$ or $\operatorname{ord}(f-g)>d$. Monomials of degree at least $c$ lie in the span, so induction on $c-d$ proves (1).

The same argument gives "$\subseteq$" in (2), and the products give "$\supseteq$". For (3), $W_c$ contains every monomial of degree at least $c$, so $\dim\mathbf F_p[x]/W_c=\sum_d\big(\dim\mathbf F_p[x]_d-\dim\operatorname{in}(W_c)_d\big)$, and (2) gives $h_d=d+1-\max(0,d-(p+1)E_c(d)+1)$. For the level-$N$ statements, $W_c\supseteq(x_1^q,x_2^q)$ for $c\le q$. $\square$

**Corollary 3.5.** In units of $1/q$, $w(f)=\max\{c:\ f\in\operatorname{span}\{x^\mu\textstyle\prod\mathbb G_k^{e_k}:\ |\mu|+\sum e_k\gamma_k\ge c\}\}$. Thus $w$ is the monomial order function in $x_1,x_2,\mathbb G_1,\mathbb G_2,\dots$ with weights $1,1,\gamma_1,\gamma_2,\dots$. In particular, for $f\in A$ in level $N$,
$$f\in M\iff f\equiv\sum c_{\mu,e}\,\xi^\mu\prod_k\mathbb G_k(\xi)^{e_k}\pmod{\xi_1^q,\xi_2^q}\quad\text{with}\quad|\mu|+\sum_ke_k\gamma_k>q-q/p .$$

---

## 4. Checks

| check | result |
|---|---|
| `scripts/dickson_check.py`: $\operatorname{in}\mathbb G_k$ and $w(\mathbb G_k)$ for $(p,k)=(3,1),(3,2),(2,1),(2,2),(2,3),(5,1)$ | all agree with Prop. 2.2 |
| same script: Hilbert functions of $V_N/M$ and $V_N/\mathcal R$ for $(p,N)=(3,1),(3,2),(5,1),(5,2),(7,1),(2,2),(2,3),(2,4),(2,5)$ | all 18 agree with Thm. 3.2 |
| $(p,N)=(3,3)$, run 2026-12-08 | $h$ agrees; codim $M=138=729-591$, matching the independent count in [the Katz note](../katz-injectivity-check.md) §5; codim $\mathcal R=240$ |
| `scripts/key_inequality.py`: Theorem 3.1, and its local form at each $\tau=[1:t]$, on 288 random $f$ with prescribed $v_{L_2}(\operatorname{in}f)\le3$ at $(p,N)=(2,4),(2,5),(3,3),(5,2)$ | no failures |

Values from Theorem 3.2 that have not been computed independently:

| $(p,N)$ | $q^2$ | codim $M$ | codim $\mathcal R$ |
|---|---|---|---|
| $(2,6)$ | 4096 | 336 | 1086 |
| $(3,4)$ | 6561 | 875 | 1782 |
| $(5,3)$ | 15625 | 2689 | 4050 |
| $(7,2)$ | 2401 | 613 | 784 |

---

## Log

* **4.1.** The direct proof sketched in the conjectures note is complete as written. It is also a special case of 4.2 (Corollary 1.3).
* **4.2.** Proved in general (Proposition 1.1). The key point is to lift $\bar f$ as the $p$-th power $g^p$ of a lift of $\mathrm{pr}_0F^{1/p}$. Then $f(t)\equiv F(t^\flat)^\sharp\pmod{p^2}$, which is fine enough to read off the threshold $v>1$ of Prop. 10.1. Lift-independence of (11) uses the connectedness of $G$. We did not need to identify $S^\flat$.
* **4.3.** Elementary (Proposition 2.2).
* **4.4.** Proved (Theorem 3.2). The suggested route was induction on the degree of the initial form, with the hard step from $L_2^{p-1}$ to $L_2^p$. It is replaced by one inequality, Theorem 3.1, which handles all $L_2$-adic orders at once. Theorem 3.1 holds because, along the tree of infinitely near points shared by the subgroups $C_{(1,b)}$, the multiplicities can only drop by a factor of $p$ at each $p$-fold branching. The greedy branch then realises $\gamma$. The step $L_2^{p-1}\to L_2^p$ is the first branching at depth $p$.
* **Not addressed:** 4.5 ($g\ge3$).
