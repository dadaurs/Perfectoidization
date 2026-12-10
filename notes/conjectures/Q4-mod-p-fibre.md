# Q4. A combinatorial description of the mod $p$ fibre of the Katz map

Status: **4.1–4.4 are proved** in [Q4-mod-p-fibre-proofs.md](Q4-mod-p-fibre-proofs.md) (4.2 for every connected $G$ over unramified $K$; 4.4 via the key inequality $w(f)\le\operatorname{ord}f+\gamma(v_{L_2}(\operatorname{in}f))$). 4.5 remains open. *Original status:* 4.1–4.3 easy statements to be written out; 4.4 the conjecture. Notation of the paper (§9–§11) and of [the Katz note](../katz-injectivity-check.md). Throughout $K=\mathbf Q_p$ and $G=\mu_{p^\infty}^g$ unless said otherwise; $M=H^0(\mathcal K\otimes^L\mathbf F_p)=\ker(A\to S/p)$ is the mod $p$ fibre.

## Setting

$P=\mathbf F_p[x_1^{1/p^\infty},\dots,x_g^{1/p^\infty}]$, $A=P/(x_1,\dots,x_g)$, $x_i^{1/p^n}=Z_i^{1/p^n}-1$. $P$ is graded by total degree $|\lambda|\in\mathbf Z[1/p]_{\ge0}$; $\operatorname{in}(f)$ denotes the form of lowest degree of $f$.

For $a\in\mathbf Z_p^g$ let $\iota_a\colon\mu_{p^\infty}\to\mu_{p^\infty}^g$, $z\mapsto(z^{a_1},\dots,z^{a_g})$. On functions,
$$\iota_a^*\colon P\to\mathbf F_p[y^{1/p^\infty}],\qquad x_i^{1/p^n}\mapsto(1+y^{1/p^n})^{a_i}-1 .$$
Put $\operatorname{ord}_a(f)=\operatorname{ord}_y\iota_a^*(f)\in\mathbf Z[1/p]_{\ge0}\cup\{\infty\}$ and
$$w(f)=\min_{a\in\mathbf P^{g-1}(\mathbf Z_p)}\operatorname{ord}_a(f).$$
Each $\operatorname{ord}_a$ is a valuation on $P$, so $w$ is a power-multiplicative, submultiplicative order function and $\{w\ge c\}$, $\{w>c\}$ are ideals of $P$. One has $w(x^\lambda)=|\lambda|$ and $w(f)\ge\deg\operatorname{in}(f)$.

## 4.1 Proposition (line criterion)

$$M=\{f\in P:\ w(f)>1-\tfrac1p\}\big/(x_1,\dots,x_g).$$
At level $N$ ($q=p^N$, $m=q-q/p$, $V_N=\mathbf F_p[(\mathbf Z/q)^g]$, $\Delta\subset\mathbf F_p[\mathbf Z/q]$ the augmentation ideal):
$$M\cap V_N=\bigcap_{a\colon(\mathbf Z/q)^g\twoheadrightarrow\mathbf Z/q}a_*^{-1}\big(\Delta^{m+1}\big),$$
i.e. $f=\sum_\lambda c_\lambda[\lambda]\in M$ iff $\sum_\lambda c_\lambda\binom{a\cdot\lambda}{i}=0$ in $\mathbf F_p$ for all primitive $a$ and all $0\le i\le m$.

*Proof sketch.* By Prop. 10.1, $\bar f\in M$ iff $f(0)\in p$ and $v_p(f(t)-f(0))>1$ for all $t\in T=\mathbf Z_p^g$. Every $t\ne0$ lies on a line $\mathbf Z_pa$, $a$ primitive, and $f(sa)=(\iota_a^*f)(s)$. Hence $\bar f\in M(\mu^g)$ iff $\iota_a^*\bar f\in M(\mu)$ for all $a$, and $M(\mu)=(x^{>1-1/p})$ (Prop. 2.1 of the Katz note). $\square$

**Checked.** `scripts/radon.py` reproduces $\dim M\cap V_N=58,\,462$ for $(p,N)=(3,2),(5,2)$, in agreement with the two earlier independent computations.

## 4.2 Proposition (tilted form, any connected $G$ over unramified $K$)

Let $\tilde G_k=\operatorname{Spf}k[[x_i^{1/p^\infty}]]$ be the universal cover of the special fibre and $T\subset\tilde G(\mathcal O_{\mathbf C_p})=\tilde G_k(\mathcal O_{\mathbf C_p}^\flat)$ the Tate module. Then
$$M=\{f\in k[x_i^{1/p^\infty}]:\ f(0)=0,\ v^\flat(f(t))>1\ \ \forall\,t\in T\smallsetminus0\}\big/(x_i),\qquad v^\flat(p^\flat)=1 .$$
For $\mu^g$ this is 4.1, since $T=\{((\varepsilon^\flat)^{a_i}-1)_i\}$ and $v^\flat(\varepsilon^\flat-1)=p/(p-1)$. *To prove:* $S_{\mathcal O_{\mathbf C_p}}^\flat$ is the ring of continuous common-residue functions $T\to\mathcal O^\flat_{\mathbf C_p}$, $S/p=S^\flat/p^\flat$, and $A\to S/p$ is evaluation.

## 4.3 Proposition (line forms, $g=2$)

For $[a:b]\in\mathbf P^1(\mathbf Z/p^k)$ with representatives $(1,b)$, $0\le b<p^k$, and $(a,1)$, $a\in p\{0,\dots,p^{k-1}-1\}$, put
$$\ell_{[1:b]}=(1+x_1)^b-(1+x_2),\qquad \ell_{[a:1]}=(1+x_1)-(1+x_2)^a,\qquad \mathbb G_k=\prod_{[a:b]\in\mathbf P^1(\mathbf Z/p^k)}\ell_{[a:b]}\in\mathbf F_p[x_1,x_2].$$
Then $\deg\operatorname{in}(\mathbb G_k)=p^k+p^{k-1}$, $\operatorname{in}(\mathbb G_k)=\pm L_2^{\,p^{k-1}}$ with $L_2=x_1x_2^p-x_1^px_2$ the Dickson form, and
$$w(\mathbb G_k)=2p^k+(k-1)(p-1)p^{k-1}.$$
*Proof sketch.* On the line through a primitive $t$, $\ell_{[a:b]}$ has order $p^{v_p(bt_1-at_2)}$. Exactly $p^k$ points of $\mathbf P^1(\mathbf Z/p^k)$ are $\not\equiv t$ mod $p$, $(p-1)p^{k-1-j}$ agree with $t$ exactly mod $p^j$ for $1\le j<k$, and one agrees mod $p^k$. $\square$ (Machine-checked for $(p,k)=(3,1),(3,2),(2,1),(2,2),(2,3),(5,1)$ in `scripts/dickson_check.py`.)

So $\mathbb G_k^{1/p^n}$ has degree $(p+1)/p^{\,n-k+1}$, independent of $k$ for fixed $c=n-k$, while $w(\mathbb G_k^{1/p^n})=(2p+(k-1)(p-1))/p^{c+1}\to\infty$. In particular $M$ contains elements of arbitrarily small degree, with initial forms $\Theta_c=x_1^{1/p^c}x_2^{1/p^{c+1}}-x_1^{1/p^{c+1}}x_2^{1/p^c}$.

## 4.4 Conjecture (Dickson–line structure of $w$, $g=2$)

*The order function $w$ is monomial in $x_1,x_2$ and the line products.* Precisely, for every $N$ and every $c$, with $\xi_i=x_i^{1/p^N}$ and orders counted in units of $1/p^N$, the ideal $\{w\ge c\}\cap\mathbf F_p[\xi_1,\xi_2]$ is spanned by the products
$$\xi^\mu\prod_{k\ge1}\mathbb G_k(\xi)^{e_k},\qquad |\mu|+\sum_ke_k\big(2p^k+(k-1)(p-1)p^{k-1}\big)\ \ge\ c .$$
Equivalently, with $\gamma(E)=(p-1)\sum_kk\,e_kp^{k-1}$ for $E=\sum_ke_kp^{k-1}$ in base $p$, and $E_c(d)=\min\{E\ge0:d+\gamma(E)\ge c\}$,
$$\operatorname{in}\{w\ge c\}_d=L_2(\xi)^{E_c(d)}\cdot\mathbf F_p[\xi]_{d-(p+1)E_c(d)},\qquad h_d:=\dim\big(\mathbf F_p[\xi]/\{w\ge c\}\big)_d=\min\big(d+1,\ (p+1)E_c(d)\big).$$
Taking $c=m+1$ gives $M\cap V_N$; taking $c=q$ gives the mod $p$ Radon kernel $\mathcal R=\bigcap_a\ker(\bar\iota_a^*)\subset A$.

**Evidence.** The Hilbert function formula holds in all 18 computed cases (`scripts/dickson_check.py`): for $M$ and for $\mathcal R$ at $(p,N)=(3,1),(3,2),(5,1),(5,2),(7,1),(2,2),(2,3),(2,4),(2,5)$. Sample: $(5,2)$, $V_N/M$: $h=(1,\dots,13,12,12,12,12,6,6,6,6)$, total $163=625-462$. The predicted total for $(3,3)$ is $138=729-591$, the known codimension. The five non-monomial classes of §5 of the Katz note have initial forms $L_2\cdot\{\xi_1,\xi_2\}$ (degree $5$, entering at $I_3$) and $L_2\cdot\{\xi_1^2,\xi_1\xi_2,\xi_2^2\}$ (degree $6$, in $I_2$).

**What a proof needs.** The inclusion $\supseteq$ is 4.3. For $\subseteq$: if $w(f)\ge c>\deg\operatorname{in}(f)=d$, then $\operatorname{in}(f)$ vanishes on $\mathbf P^1(\mathbf F_p)$, so $L_2\mid\operatorname{in}(f)$; one has to show $L_2^{E_c(d)}\mid\operatorname{in}(f)$ and then subtract a multiple of $\prod\mathbb G_k^{e_k}$ and induct on $d$. The step from $L_2^{p-1}$ to $L_2^p$ (where $\mathbb G_2$ replaces $\mathbb G_1^p$) is the first non-formal case.

## 4.5 Open: $g\ge3$

The initial forms should lie in the ideal of the union of the $\mathbf F_p$-rational lines, generated by the $2\times2$ minors $\xi_i\xi_j^p-\xi_i^p\xi_j$; the analogue of $\mathbb G_k$ is not yet identified. No numerical data.

## Log

* **Dead end.** The guess $\operatorname{codim}\mathcal R\cap V_N=\binom{p+1}2^N$ (true for $N\le2$, $p$ odd) fails: for $p=2$ the codimensions are $3,9,30,96,318$, and for $(3,3)$ it is $240\ne216$, as 4.4 predicts. For $(3,3)$ both Hilbert functions agree with 4.4 as well: $V_3/M$ has $h=(1,\dots,12,12,12,12,8,8,4,4)$ and $V_3/\mathcal R$ has $h=(1,\dots,15,12^{8},8,8,4,4)$, which brings the count to 20 cases.
* **Dead end.** $\{w\ge c_n\}$ with $c_n=1-1/p+1/p^n$ is not the Frobenius stage $K_{n,1}$: for $(p,N)=(3,2)$, $\dim\{w\ge c_2\}\cap V_2=58$ but $\dim K_{2,1}\cap V_2=56$. Only $K_{n,1}\subseteq\{w\ge c_n\}$ holds (functoriality along $\iota_a$).
