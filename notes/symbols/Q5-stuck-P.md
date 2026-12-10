# Q5, Conjecture 5.4(a): the open step (P), and the Verschiebung of $\operatorname{Spf}B$

This note treats the statement (P) of [Q5-proof-5.4ac](Q5-proof-5.4ac.md), §5.3, the only gap left there in Conjecture 5.4(a) of [Q5](Q5-symbol-image-conjectures.md):

> **(P)** For every connected $G$ and every $m\ge2p^2$ with $p\mid m$: $\pi_0(S_m)\subseteq\mathfrak j$, or at least $\pi_0(S_m\cap A[\bar w])\subseteq\mathfrak j$.

The second form is equivalent to 5.4(a) "$\subseteq$" at level $m$ (5.4ac, 0.4); we call it the *weak form* and the first one the *strong form*.

**Results.** $G$ is a connected $p$-divisible group over $W(k)$ of dimension $g$, $p$ odd. No counterexample was found; (P) is proved in the ranges below and reduced to one inequality in general.

| statement | status | where |
|---|---|---|
| $B$ is a flat commutative Hopf algebra over $k[[u]]$; its Verschiebung $\mathrm V_B\colon B\to B^{(1)}$ satisfies $\mathrm V_B(s(a))=s(\mathcal Va)\otimes1$, $\mathcal V$ the tilt of the Verschiebung of $T_pG_k$ | **proved**, every $G$ | 1.4, Proposition 1.6 |
| $\ker(V_A)=\mathfrak j$, i.e. $\mathfrak j$ is the ideal of $V(T_pG_k^{(p)})\subseteq T_pG_k$ | **proved**, every $G$ | Lemma 1.2 |
| $v(\mathcal Va)\ge v(a)/p$, and $\bar V(\operatorname{lt}_m(a))=\operatorname{lt}_{m/p}(\mathcal Va)$ or $0$ | **proved**, every $G$ | Theorem 2.1 |
| weak (P) at every level $m$ with $p^2\nmid m$ | **proved**, every $G$ | Corollary 2.4 |
| at every level, $\pi_0(S_m\cap A[\bar w])\subseteq\mathfrak j_{\operatorname{ord}_p(m)}$, $\mathfrak j_r=\ker(V_A^{\,r})$, $\mathfrak j_1=\mathfrak j$, $\mathfrak j_2=\mathfrak j+(\bar c_{k,1})_k$ | **proved**, every $G$ | Corollary 2.4, Proposition 2.3 |
| $u^{(l+1)p^l}w_{k,l}=\hat s(\phi_{k,l})$ with $\phi_{k,l}\in A^\flat[[u]]$, $\phi_{k,l}\equiv T_k^{\,p^l}\bmod u$; hence $v(a)\le\min_{T^\alpha\in\operatorname{supp}a}n(\lfloor\alpha\rfloor)$ | **proved**, every $G$ | Lemma 3.1, Proposition 3.2, Corollary 3.3 |
| **weak (P) for all $m<p^p$**; strong (P) for all $m<\min(3p^2,p^p)$; in particular the first open instance $m=2p^2$ (5.4ac, Proposition 5.5) | **proved**, every $G$ | Theorems 4.1, 4.2, Corollary 4.3 |
| weak (P) at all levels for $G$ with $\mathcal V=F^r\circ\tau$ ($\mu^g$, products of copies of one Lubin–Tate group) | **proved** | Proposition 5.2 |
| (P) at levels $m\ge p^p$ with $p^2\mid m$, general $G$ | **reduced** to (V): $v(\mathcal Va)>v(a)/p$ for $1\le v(a)<\infty$ | §5 |
| weak (P) for all $m<p^{l_1+1}$, $l_1\ge p-1$ depending on $G$; e.g. $m<p^{p+1}$ if all $\bar r_l^{\,p^{p-1}}=0$ | **proved** | Proposition 5.3 |
| $w_{k,1}^{\,p}$, hence $c_{k,1}$, explicitly | **proved**, every $G$ | Proposition 5.4 |
| (V) and strong (P) for $\mathrm{LT}_2\times\mu$, $\mathrm{LT}_2\times\mathrm{LT}_2$ ($m\le27$) and the Lubin–Tate dual of degree $3$ ($m\le18$), $p=3$ | **verified by machine** | §6 |

So Conjecture 5.4(a) now holds for every $G$ at all levels $m$ except possibly those with $p^2\mid m$ and $m\ge p^p$, and at those levels the pure coordinate lies in $\mathfrak j_{\operatorname{ord}_p(m)}$. The first case left open is $m=p^p$ for a group with $\omega_k^{\,p^{p-1}}\ne0$ for some $k$ (Proposition 5.3). The statement of 5.4(a) needs no correction on the present evidence.

**The idea.** $\operatorname{Spf}B$ is a commutative group scheme over $k[[u]]$, flat, and $s$ comes from a homomorphism to the constant group with fibre $\operatorname{Spf}A^\flat$. Its Verschiebung is $k[[u]]$-linear but takes values in the Frobenius twist $B\otimes_{k[[u]],\varphi}k[[u]]$, in which $u\otimes1=u^p$. This divides $u$-orders by $p$: an element $a\in\operatorname{Fil}^{pj}$ is sent to $\mathcal Va\in\operatorname{Fil}^j$, and its symbol to the symbol of $\mathcal Va$ at level $j$. The pure part of $S_m$ is detected by $V_A$, whose kernel is exactly $\mathfrak j$. Whenever the symbol of $\mathcal Va$ at level $j$ vanishes (for weight reasons if $p\nmid j$, or because $\operatorname{Fil}^{pj}\subseteq L^{j+1}$ if $j<p^{p-1}$), the pure part is in $\mathfrak j$.

## 0. Conventions

**0.1.** Notation is that of [Q5-proof-5.4ac](Q5-proof-5.4ac.md), §0, and of [symbol-image.md](symbol-image.md), §§1–2: $A$, $\mathfrak a=\ker F_A$, $A^\flat=\varprojlim_FA$, $\theta_0$, $L=\ker\theta_0=(T_1,\dots,T_g)$, $s\colon A^\flat\to B=\Delta/p$, $v$, $\operatorname{Fil}^m$, $\operatorname{lt}_m$, $S_m$; the chart $T_k=uw_k$, $w_{k,l}^{\,p}=c_{k,l}+u^{p^{l+1}}w_{k,l+1}$, $w_k^{\,p}=s(Y_k)+u^pw_{k,1}$, $\theta_0(Y_k)=\bar r_k^{\,p}$, $J=(Y_1,\dots,Y_g)$, $\bar W_k=\bar w_{k,1}$, $\bar c_{k,l}=\bar w_{k,l}^{\,p}\in A$; the digit basis $x^\rho\bar w^E$ of $B/u$, $E=(e_{k,l})$, $0\le e_{k,l}<p$, its lifts $T^\rho w^E$, the expansion $b=\sum_iu^i\beta_i(b)$ and the projections $\pi_0$ (onto $A$) and $\pi_{\rm fo}$ (onto $A[\bar w]$) of 5.4ac, 0.2. $\mathfrak p=\ker([p]^*\colon A\to A)$ is the ideal of $pT_pG_k$, and $\mathfrak j=F_A(\mathfrak p)A=(\bar r_1^{\,p},\dots,\bar r_g^{\,p})$ (5.4ac, Theorem 1.1). $\Delta=\mathfrak P\{F/E\}^\wedge$ with $\mathfrak P=\mathfrak S\langle T^{1/p^\infty}\rangle$, $Z_k=F_k/E$ and $w_{k,l}=\delta^l(Z_k)\bmod p$ ([Q1-proofs](../conjectures/Q1-proofs.md), Lemma 0.2, Theorem 5.1). We use from 5.4ac:

* (0.2 there) $u$ is regular on $B$, $B$ is $u$-complete, and for $y\in S_m$ every digit monomial of $y$ has Sen weight $\equiv-m$; in particular $\pi_0(S_m)=0$, hence $S_m\cap A=0$, if $p\nmid m$;
* (0.3 there) $L^n$ is the closed span of the $T^\alpha$ with $|\lfloor\alpha\rfloor|\ge n$, and $s(L^n)\subseteq u^nB$;
* (Corollary 1.2 there) $L\subseteq J$; hence $J=\theta_0^{-1}(\mathfrak j)$.

**0.2 Twists.** For a $k$-algebra $H$ put $H^{(p)}=H\otimes_{k,\sigma}k$. For a $k[[u]]$-algebra $C$ put $C^{(1)}=C\otimes_{k[[u]],\varphi}k[[u]]$, $\varphi(\sum c_iu^i)=\sum c_i^{\,p}u^{pi}$, a $k[[u]]$-algebra through the second factor, and $x^{(1)}=x\otimes1$. So $u^{(1)}=u^p$ in $C^{(1)}$, the map $x\mapsto x^{(1)}$ is a ring homomorphism, and $C^{(1)}=\bigoplus_{r=0}^{p-1}u^r\,(C\otimes1)$. If $u$ is regular on $C$ and $C$ is $u$-adically separated, the same holds for $C^{(1)}$, $C^{(1)}/u=(C/u)^{(p)}$, and
$$\operatorname{ord}_u\big(x^{(1)}\big)=p\cdot\operatorname{ord}_u(x)\qquad(x\in C).\tag{0.1}$$
Indeed, if $x=u^ny$ with $y\notin uC$, then $x^{(1)}=u^{pn}y^{(1)}$ and $y^{(1)}\ne0$ in $C^{(1)}/u=(C/u)\otimes_{k,\sigma}k$.

**0.3 Verschiebung.** Let $\Lambda$ be an $\mathbf F_p$-algebra and $H$ a commutative, cocommutative Hopf algebra, flat over $\Lambda$. The Verschiebung of $\operatorname{Spec}H$ [SGA 3, VII$_A$, 4.2–4.3] is a homomorphism of Hopf $\Lambda$-algebras
$$\mathrm V_H\colon H\to H\otimes_{\Lambda,\mathrm{Frob}}\Lambda ,$$
natural in $H$, compatible with base change $\Lambda\to\Lambda'$, with $F_{H/\Lambda}\circ\mathrm V_H=[p]^*_H$, where $F_{H/\Lambda}(h\otimes\lambda)=h^p\lambda$. (It is the composite of the iterated comultiplication $H\to(H^{\otimes p})^{S_p}$ with the map $(H^{\otimes p})^{S_p}\to H\otimes_{\Lambda,\mathrm{Frob}}\Lambda$ that kills norms and sends $h^{\otimes p}$ to $h\otimes1$.)

## 1. The Verschiebung of $A$, of $A^\flat$ and of $B$

**1.1 The Verschiebung of $T_pG_k$.** $A=\varinjlim_n\mathcal O(G_k[p^n])$ is a Hopf algebra over $k$. Since $k$ is perfect, $a\mapsto a\otimes1$ is a ring isomorphism $A\to A^{(p)}$, and we put
$$V_A\colon A\to A,\qquad \mathrm V_A(a)=V_A(a)\otimes1 .$$
$V_A$ is a ring endomorphism, $\sigma^{-1}$-semilinear, and 0.3 gives
$$F_A\circ V_A=V_A\circ F_A=[p]^* .\tag{1.1}$$
(The second equality holds because ring endomorphisms commute with the absolute Frobenius.)

**Lemma 1.2.** $V_A$ is surjective and $\ker V_A=\mathfrak j$. More generally put $\mathfrak j_r=\ker(V_A^{\,r})$; then $0=\mathfrak j_0\subseteq\mathfrak j_1=\mathfrak j\subseteq\mathfrak j_2\subseteq\cdots$ and $\mathfrak j_{r+1}=V_A^{-1}(\mathfrak j_r)$.

*Proof.* $[p]^*$ is surjective on $A$ (multiplication by $p$ is a closed immersion of $T_pG_k$), so $V_A$ is surjective by (1.1). Let $z\in A$ and write $z=F_A(y)$ ($A$ is semiperfect). Then $V_A(z)=V_AF_A(y)=[p]^*(y)$, which is $0$ iff $y\in\mathfrak p$. Hence $\ker V_A=F_A(\mathfrak p)$, and this set is an ideal, so it equals $F_A(\mathfrak p)A=\mathfrak j$. The rest is formal. $\square$

Geometrically: $V\colon T_pG_k^{(p)}\to T_pG_k$ is a closed immersion, $\mathfrak j$ is the ideal of its image, and $\mathfrak j_r$ that of $V^r(T_pG_k^{(p^r)})$.

**The tilt.** $V_A$ commutes with $F_A$, so it induces a ring endomorphism of $A^\flat=\varprojlim_FA$,
$$\mathcal V=\varprojlim V_A\colon A^\flat\to A^\flat,\qquad \theta_0\circ\mathcal V=V_A\circ\theta_0,\qquad F\circ\mathcal V=\mathcal V\circ F=[p]^\flat:=\varprojlim[p]^* .\tag{1.2}$$

**Lemma 1.3.** $\mathcal V$ is an automorphism of the ring $A^\flat$, $\mathcal V(L)\subseteq L$, and $\mathcal V(J)=L$.

*Proof.* $[p]^*\colon A\to A$ is surjective with kernel $\mathfrak p$, a finitely generated nil ideal, so $\mathfrak p^N=0$ for some $N$. A surjective endomorphism of an $\mathbf F_p$-algebra with nilpotent kernel induces a bijection on $\varprojlim_F$: if $(a_i)_i$ has all $a_i\in\mathfrak p$, then $a_i=a_{i+n}^{\,p^n}=0$ for $p^n\ge N$; and given $(a_i)$, lifts $b_i'$ of $a_i$ give the compatible system $b_i=\lim_n(b_{i+n}')^{p^n}$ (eventually constant) with image $(a_i)$. So $[p]^\flat$ is bijective, $F$ is bijective, and $\mathcal V=[p]^\flat F^{-1}$ is bijective. By (1.2), $a\in L$ implies $\theta_0(\mathcal Va)=V_A(0)=0$, and $\mathcal Va\in L$ iff $V_A\theta_0(a)=0$ iff $\theta_0(a)\in\mathfrak j$ iff $a\in J$ (0.1). $\square$

**1.4 The group structure of $B$.** For a bounded prism $(C,EC)$ over $(\mathfrak S,E)$ one has $\operatorname{Hom}_{\mathfrak S,\delta}(\Delta,C)=\operatorname{Hom}_{W(k)}(R,C/E)=T_pG(C/E)$ [BS, Prop. 3.13], functorially in $C$. As $\Delta$ is $(p,E)$-completely flat over $\mathfrak S$ ($\Delta$ is $p$-torsion-free and $u$ is regular on $B$), $\Delta\hat\otimes_{\mathfrak S}\Delta$ is again a bounded prism and represents the product functor. So $\Delta$ is a commutative cogroup object, and the universal point $R\to\Delta/E$ is a homomorphism of Hopf algebras. Reducing modulo $(p,u^n)$: $B_n=B/u^n$ is a commutative, cocommutative Hopf algebra, flat over $\Lambda_n=k[u]/u^n$, compatibly in $n$, and
$$A=R/p\longrightarrow B/u\quad\text{is a homomorphism of Hopf algebras over }k .\tag{1.3}$$
By 0.3 the $\mathrm V_{B_n}$ are compatible and define a homomorphism of $k[[u]]$-algebras
$$\mathrm V_B=\varprojlim_n\mathrm V_{B_n}\colon B\longrightarrow B^{(1)},\qquad \mathrm V_B\bmod u=\mathrm V_{B/u}\colon B/u\to(B/u)^{(p)} .$$
As in 1.1 we write $\mathrm V_{B/u}(y)=\bar V(y)\otimes1$ with a ring endomorphism $\bar V$ of $B/u$. By (1.3) and naturality,
$$\bar V|_A=V_A .\tag{1.4}$$

**Lemma 1.5 (uniqueness of lifts).** Let $P$ be a perfect $\mathbf F_p$-algebra and $C$ an $\mathbf F_p$-algebra with an element $u$ such that $\bigcap_nu^nC=0$. Two ring homomorphisms $f,g\colon P\to C$ that agree modulo $u$ are equal. In particular $s$ is the unique ring homomorphism $A^\flat\to B$ with $s\equiv\theta_0\pmod u$.

*Proof.* $f(a)-g(a)=\big(f(a^{1/p^n})-g(a^{1/p^n})\big)^{p^n}\in u^{p^n}C$ for all $n$. $\square$

**Proposition 1.6 (Verschiebung and $s$).** For every $a\in A^\flat$,
$$\mathrm V_B\big(s(a)\big)=s(\mathcal Va)\otimes1\quad\text{in }B^{(1)} .$$

*Proof.* Both sides are ring homomorphisms $A^\flat\to B^{(1)}$, and $B^{(1)}$ is $u$-adically separated (0.2). By Lemma 1.5 it suffices to compare them modulo $u$. The left side becomes $\mathrm V_{B/u}(\theta_0(a))=V_A(\theta_0(a))\otimes1$ by (1.4), the right side $\theta_0(\mathcal Va)\otimes1$, and these agree by (1.2). $\square$

## 2. The Verschiebung on symbols

**Theorem 2.1.** Let $m\ge0$ and $a\in\operatorname{Fil}^m$. Then $v(\mathcal Va)\ge m/p$, and
$$\bar V\big(\operatorname{lt}_m(a)\big)=\begin{cases}\operatorname{lt}_{m/p}(\mathcal Va)&\text{if }p\mid m\text{ and }v(\mathcal Va)=m/p,\\0&\text{otherwise.}\end{cases}$$
In particular $\bar V(S_m)\subseteq S_{m/p}$ if $p\mid m$, and $\bar V(S_m)=0$ if $p\nmid m$.

*Proof.* Write $s(a)=u^mb$ and $s(\mathcal Va)=u^nb_1$ with $n=v(\mathcal Va)$, $b_1\notin uB$ (if $s(\mathcal Va)=0$, the computation below gives $\mathrm V_B(b)=0$; in fact $s$ is injective by Corollary 3.3). $\mathrm V_B$ is $k[[u]]$-linear, so by Proposition 1.6 and (0.1)
$$u^m\,\mathrm V_B(b)=\mathrm V_B(s(a))=s(\mathcal Va)^{(1)}=u^{pn}\,b_1^{(1)},\qquad b_1^{(1)}\notin uB^{(1)} .$$
As $u$ is regular on $B^{(1)}$, $pn\ge m$ and $\mathrm V_B(b)=u^{pn-m}b_1^{(1)}$. Reducing modulo $u$ gives $\mathrm V_{B/u}(\bar b)=\bar b_1\otimes1$ if $pn=m$ and $0$ otherwise; and $\bar b=\operatorname{lt}_m(a)$, $\bar b_1=\operatorname{lt}_n(\mathcal Va)$. $\square$

**Corollary 2.2.** $\mathcal V(\operatorname{Fil}^m)\subseteq\operatorname{Fil}^{\lceil m/p\rceil}$ for all $m\ge0$.

**Proposition 2.3 (values on the chart).** By Lemma 1.3 we can write $\mathcal VT_k=\sum_l\epsilon_{kl}T_l$ and $\mathcal VY_k=\sum_l\eta_{kl}T_l$ with $\epsilon_{kl},\eta_{kl}\in A^\flat$. Put $\bar\eta_{kl}=\theta_0(\eta_{kl})$.

1. $\mathrm V_B(w_k)=u^{p-1}\big(\sum_ls(\epsilon_{kl})w_l\big)^{(1)}$ and $\mathrm V_B(w_{k,1})=-\big(\sum_ls(\eta_{kl})w_l\big)^{(1)}+u^{p^2-2p}\big((\sum_ls(\epsilon_{kl})w_l)^p\big)^{(1)}$.
2. $\bar V(\bar w_k)=0$ and $\bar V(\bar W_k)=-\sum_l\bar\eta_{kl}\bar w_l$; the matrix $\bar\eta$ is invertible over $A$.
3. $V_A(\bar c_{k,1})=-\sum_l\bar\eta_{kl}^{\,p}\,\bar r_l^{\,p}$. Hence $\bar c_{k,1}\in\mathfrak j_2$, and $\mathfrak j_2=\mathfrak j+(\bar c_{1,1},\dots,\bar c_{g,1})$.
4. $\bar V$ kills the ideal $(\bar w_1,\dots,\bar w_g)$ of $B/u$ (which contains $\mathfrak j$, as $\bar w_k^{\,p}=\bar r_k^{\,p}$), and $\bar V(y)=V_A(\pi_0(y))$ for $y\in A[\bar w]$.

*Proof.* (1) Apply $\mathrm V_B$ to $uw_k=s(T_k)$: $u\,\mathrm V_B(w_k)=s(\mathcal VT_k)^{(1)}=\sum_l\big(s(\epsilon_{kl})\,u\,w_l\big)^{(1)}=u^p\big(\sum_ls(\epsilon_{kl})w_l\big)^{(1)}$. Apply it to $u^{2p}w_{k,1}=s(T_k)^p-u^ps(Y_k)$: the right side becomes $u^{p^2}\big((\sum_ls(\epsilon_{kl})w_l)^p\big)^{(1)}-u^p\cdot u^p\big(\sum_ls(\eta_{kl})w_l\big)^{(1)}$. Divide by $u$, resp. $u^{2p}$.

(2) Reduce (1) modulo $u$ ($p\ge3$, so $p^2-2p>0$). Let $\mathfrak m$ be the maximal ideal of the local ring $A^\flat$. $L/\mathfrak mL$ has $k$-basis $T_1,\dots,T_g$ (since $L/L^2=\bigoplus_lA\,T_l$ by 0.1). $\mathcal V$ is an automorphism with $\mathcal V(J)=L$ and $\mathcal V(\mathfrak m)=\mathfrak m$, so the $\mathcal VY_k$ generate $L$; hence $(\eta_{kl}\bmod\mathfrak m)$ is invertible, and so is $\bar\eta$.

(3) $V_A(\bar c_{k,1})=\bar V(\bar W_k^{\,p})=\big(-\sum_l\bar\eta_{kl}\bar w_l\big)^p=-\sum_l\bar\eta_{kl}^{\,p}\bar r_l^{\,p}\in\mathfrak j$, so $\bar c_{k,1}\in V_A^{-1}(\mathfrak j)=\mathfrak j_2$. Since $(\bar\eta_{kl}^{\,p})$ is invertible, the $V_A(\bar c_{k,1})$ generate $\mathfrak j$; as $V_A$ is surjective with kernel $\mathfrak j$, $\mathfrak j_2=\mathfrak j+(\bar c_{k,1})_k$.

(4) By (2) and (1.4): for $y=\sum_{\nu\in[0,p)^g}b_\nu\bar w^\nu$, $\bar V(y)=\sum_\nu V_A(b_\nu)\bar V(\bar w)^\nu=V_A(b_0)$. $\square$

*Example.* For $\mathrm{LT}_2$, $[p](X)=pX+X^{p^2}$: $[p]^\flat=F^2$, $\mathcal V=F$, $Y=-T^{1/p}$, $\eta=-1$, so $\bar V(\bar W)=\bar w$ and $V_A(\bar c_1)=\bar r^{\,p}=-x^{1/p}$, in accordance with $\bar c_1=-x^{1/p^2}$ (5.4ac, §5.3). So $\bar c_1\in\mathfrak j_2\smallsetminus\mathfrak j$: this is the obstruction met in 5.4ac, and (3) identifies it for every $G$.

**Corollary 2.4.** For every $G$ and every $m\ge1$:

1. if $p\mid m$, then $V_A\big(\pi_0(S_m\cap A[\bar w])\big)\subseteq S_{m/p}\cap A$;
2. $\pi_0(S_m\cap A[\bar w])\subseteq\mathfrak j_{\operatorname{ord}_p(m)}$;
3. if $\operatorname{ord}_p(m)=1$, then $\pi_0(S_m\cap A[\bar w])\subseteq\mathfrak j$: the weak form of (P), hence Conjecture 5.4(a), holds at every level $m$ with $p\mid m$, $p^2\nmid m$.

*Proof.* (1) Let $y=\operatorname{lt}_m(a)\in S_m\cap A[\bar w]$. By Proposition 2.3(4), $\bar V(y)=V_A(\pi_0(y))\in A$, and by Theorem 2.1, $\bar V(y)\in S_{m/p}$. (2) Put $Q_n=S_n\cap A$. If $p\nmid n$ then $Q_n=0=\mathfrak j_0$ (0.1). By induction on $\operatorname{ord}_p(n)$, using $Q_n\subseteq\pi_0(S_n\cap A[\bar w])$ and (1): $V_A(\pi_0(S_m\cap A[\bar w]))\subseteq Q_{m/p}\subseteq\mathfrak j_{\operatorname{ord}_p(m)-1}$, so $\pi_0(S_m\cap A[\bar w])\subseteq\mathfrak j_{\operatorname{ord}_p(m)}$ by Lemma 1.2. (3) is (2) with $\mathfrak j_1=\mathfrak j$. $\square$

Corollary 2.4(2) is a level-dependent refinement of the bound $\pi_0(S_m)\subseteq\mathfrak i$, $\mathfrak i\supseteq\mathfrak j+(\bar c_{k,l})$, of 5.4ac, Proposition 5.3.

## 3. Adapted elements and an upper bound for $v$

Put $n_l=(l+1)p^l$. For a digit array $E=(e_{k,l})$ let $N(E)\in\mathbf Z_{\ge0}^g$, $N(E)_k=\sum_le_{k,l}p^l$, and
$$n(E)=\sum_{k,l}e_{k,l}\,n_l ,\qquad n(N):=n(E)\ \text{ for the digit array }E\text{ of }N\in\mathbf Z_{\ge0}^g .$$
Thus $|N|\le n(N)$, and $n(N)\le(l_0+1)|N|$ if all $N_k<p^{l_0+1}$. Let $\hat s\colon\mathfrak P/p=k[T^{1/p^\infty}][[u]]\to B$ be the reduction of $\mathfrak P\to\Delta$; it is $\sum_iu^ic_i\mapsto\sum_iu^is(c_i)$.

**Lemma 3.1.** Let $E_l=\prod_{i=0}^l\varphi^i(E)^{p^{l-i}}\in\mathfrak S$, so $E_l\equiv u^{n_l}\pmod p$. For all $k$ and $l\ge0$ there is $P_{k,l}\in\mathfrak P$ with
$$E_l\cdot\delta^l(Z_k)=P_{k,l}\ \text{ in }\Delta,\qquad P_{k,0}=F_k,\qquad P_{k,l+1}\equiv P_{k,l}^{\,p}\pmod{(p,u)} .$$
Consequently $\phi_{k,l}:=P_{k,l}\bmod p$ satisfies
$$\hat s(\phi_{k,l})=u^{n_l}w_{k,l},\qquad \phi_{k,l}\equiv T_k^{\,p^l}\pmod u .$$

*Proof.* Induction on $l$; $l=0$ is $EZ_k=F_k$. Drop $k$ and put $\zeta_l=\delta^l(Z)$. Note $E_{l+1}=E^{p^{l+1}}\varphi(E_l)=\varphi^{l+1}(E)\,E_l^{\,p}$. Multiplying $p\,\zeta_{l+1}=\varphi(\zeta_l)-\zeta_l^{\,p}$ by $E_{l+1}$ gives, in $\Delta$,
$$p\,E_{l+1}\zeta_{l+1}=E^{p^{l+1}}\varphi(P_l)-\varphi^{l+1}(E)\,P_l^{\,p}=:N_{l+1}\in\mathfrak P .$$
Modulo $p$, $E^{p^{l+1}}\equiv u^{p^{l+1}}\equiv\varphi^{l+1}(E)$ and $\varphi(P_l)\equiv P_l^{\,p}$, so $N_{l+1}\in p\mathfrak P$; $\mathfrak P$ is $p$-torsion-free, so $N_{l+1}=pP_{l+1}$ with a unique $P_{l+1}\in\mathfrak P$, and $E_{l+1}\zeta_{l+1}=P_{l+1}$ because $\Delta$ is $p$-torsion-free. Modulo $u$, $E\equiv-p\equiv\varphi^{l+1}(E)$, so $pP_{l+1}\equiv-p^{p^{l+1}}\varphi(P_l)+pP_l^{\,p}$, and as $\mathfrak P/u$ is $p$-torsion-free, $P_{l+1}\equiv P_l^{\,p}-p^{p^{l+1}-1}\varphi(P_l)\pmod u$. Finally $F_k\equiv T_k\pmod p$. $\square$

For instance $\phi_{k,0}=T_k$ and $\phi_{k,1}=T_k^{\,p}-u^pY_k$.

**Proposition 3.2 (adapted basis).** Let $M\ge1$ and $Q_M=k[T^{1/p^\infty}][u]/(T_1,\dots,T_g,u)^M$, with $k$-basis $u^iT^\alpha$, $i+|\lfloor\alpha\rfloor|<M$; $\hat s$ induces $s_M\colon Q_M\to B/u^M$. Write $\phi^E=\prod_{k,l}\phi_{k,l}^{\,e_{k,l}}$.

1. The elements $u^iT^\rho\phi^E$ with $\rho\in[0,1)^g$ and $i+|N(E)|<M$ form a $k$-basis of $Q_M$.
2. $s_M(u^iT^\rho\phi^E)=u^{i+n(E)}\,T^\rho w^E$.
3. Let $x=\sum\lambda_{i,\rho,E}\,u^iT^\rho\phi^E\in Q_M$ and $m<M$. Then $s_M(x)\in u^m(B/u^M)$ if and only if $\lambda_{i,\rho,E}=0$ whenever $i+n(E)<m$, and in that case $s_M(x)\equiv u^m\sum_{i+n(E)=m}\lambda_{i,\rho,E}\,T^\rho w^E\pmod{u^{m+1}}$.

*Proof.* (1) $Q_M$ is graded by the degree in $u$, with finitely many degrees, and by Lemma 3.1 $u^iT^\rho\phi^E=u^iT^{\rho+N(E)}+(\text{terms of }u\text{-degree}>i)$. The leading terms $u^iT^{\rho+N(E)}$ are exactly the basis $u^iT^\alpha$, $i+|\lfloor\alpha\rfloor|<M$ (digit expansion of $\lfloor\alpha\rfloor$). A family that is unitriangular with respect to a finite grading is a basis. (2) is Lemma 3.1. (3) By (2), $s_M(x)=\sum_ju^j\sum_{i+n(E)=j}\lambda_{i,\rho,E}T^\rho w^E$, and the $T^\rho w^E$ are the lifts of the digit basis; the claim is the uniqueness of the expansion $b=\sum_ju^j\beta_j(b)$ in $B$ (5.4ac, 0.2). $\square$

**Corollary 3.3.** Let $m\ge1$ and $a=\sum_\alpha c_\alpha T^\alpha\in\operatorname{Fil}^m$.

1. $c_\alpha=0$ for every $\alpha$ with $n(\lfloor\alpha\rfloor)<m$. Hence for every $0\ne a\in A^\flat$
$$\operatorname{ord}_L(a)\ \le\ v(a)\ \le\ \nu(a):=\min\{\,n(\lfloor\alpha\rfloor):c_\alpha\ne0\,\}.$$
2. Every digit monomial $x^\rho\bar w^E$ occurring in $\operatorname{lt}_m(a)$ has $n(E)\le m$. In particular, for $m<3p^2$ the elements of $S_m$ involve no digit $\bar w_{k,l}$ with $l\ge2$.

*Proof.* Let $a'=\sum_{|\lfloor\alpha\rfloor|\le m}c_\alpha T^\alpha$ (a finite sum). Then $a-a'\in L^{m+1}$, so $s(a)\equiv s(a')\pmod{u^{m+1}}$. Let $x$ be the image of $a'$ in $Q_{m+1}$ and $x=\sum\lambda_{i,\rho,E}u^iT^\rho\phi^E$ as in Proposition 3.2(1). Comparing the parts of $u$-degree $0$ gives $\lambda_{0,\rho,E}=c_{\rho+N(E)}$ for $|N(E)|\le m$. By Proposition 3.2(3), $\lambda_{i,\rho,E}=0$ for $i+n(E)<m$; for $i=0$ this is (1) (note $|N|\le n(N)<m$), and $\operatorname{lt}_m(a)=\sum_{i+n(E)=m}\lambda_{i,\rho,E}\,x^\rho\bar w^E$ gives (2), as $n_2=3p^2$. The inequality $\operatorname{ord}_L\le v$ is 0.1. $\square$

Corollary 3.3(2) refines the bound by the conjugate filtration (conjugate degree $|N(E)|\le m$), and extends the last statement of 5.4ac, Theorem 5.1 from $m<2p^2$ to $m<3p^2$.

## 4. (P) at all levels below $p^p$

**Theorem 4.1.** For $1\le j<p^{p-1}$: $\operatorname{Fil}^{pj}\subseteq L^{j+1}$ and $\mathcal V(\operatorname{Fil}^{pj})\subseteq\operatorname{Fil}^{j+1}$. Consequently $\bar V(S_m)=0$ for all $1\le m<p^p$.

*Proof.* Let $a\in\operatorname{Fil}^{pj}$ and let $T^\alpha$ occur in $a$, $N=\lfloor\alpha\rfloor$. By Corollary 3.3(1), $n(N)\ge pj$. If $|N|\le j<p^{p-1}$, then all $N_k<p^{p-1}$, so $n(N)\le(p-1)|N|\le(p-1)j<pj$, a contradiction. Hence $|N|\ge j+1$ for all monomials of $a$, i.e. $a\in L^{j+1}$ (0.1). By Lemma 1.3, $\mathcal Va\in L^{j+1}\subseteq\operatorname{Fil}^{j+1}$, and Theorem 2.1 gives $\bar V(\operatorname{lt}_{pj}(a))=0$. For $p\nmid m$, $\bar V(S_m)=0$ by Theorem 2.1. $\square$

**Theorem 4.2 ((P) below $p^p$).** Let $G$ be connected, $p$ odd.

1. For $1\le m<p^p$: $\pi_0(S_m\cap A[\bar w])\subseteq\mathfrak j$. Hence Conjecture 5.4(a) holds at every level $m<p^p$:
$$S_m\cap A[\bar w]=\bigoplus_{\substack{\nu\in[0,p)^g\smallsetminus\{0\}\\|\nu|\le m,\ |\nu|\equiv m\ (p)}}A\,\bar w^\nu\ \oplus\ \begin{cases}\mathfrak j&p\mid m\\0&p\nmid m.\end{cases}$$
2. For $1\le m<\min(3p^2,p^p)$ every $y\in S_m$ has the form $y=\sum_{\nu,\mu\in[0,p)^g}b_{\nu\mu}\bar w^\nu\bar W^\mu$ with $b_{0\mu}\in\mathfrak j$ for all $\mu$. In particular $\pi_0(S_m)\subseteq\mathfrak j$ (the strong form of (P)).

*Proof.* (1) For $y\in S_m\cap A[\bar w]$, $V_A(\pi_0(y))=\bar V(y)=0$ by Proposition 2.3(4) and Theorem 4.1, so $\pi_0(y)\in\ker V_A=\mathfrak j$. The displayed equality follows with 5.4ac, 0.4 and Theorem 4.3 there.

(2) The form of $y$ is Corollary 3.3(2). By Proposition 2.3(2) and Theorem 4.1,
$$0=\bar V(y)=\sum_\mu V_A(b_{0\mu})\,\ell^\mu,\qquad \ell_k=-\sum_l\bar\eta_{kl}\bar w_l .$$
$A[\bar w]\cong A[X_1,\dots,X_g]/(X_l^{\,p}-\bar r_l^{\,p})$ is free over $A$ on the $\bar w^\nu$, $\nu\in[0,p)^g$. Since $\bar\eta$ is invertible, $\ell$ is another system of coordinates, $\ell_k^{\,p}=-\sum_l\bar\eta_{kl}^{\,p}\bar r_l^{\,p}=:\rho_k\in A$, and the ideal $(X_l^{\,p}-\bar r_l^{\,p})_l$ equals $(\ell_k^{\,p}-\rho_k)_k$ because $(\bar\eta_{kl}^{\,p})$ is invertible. So $A[\bar w]$ is also free on the $\ell^\mu$, $\mu\in[0,p)^g$, and $V_A(b_{0\mu})=0$ for all $\mu$. $\square$

**Corollary 4.3 (the first instance; 5.4ac, Proposition 5.5).** For every connected $G$ and every $a\in\operatorname{Fil}^{2p^2}$,
$$\sum_{l=1}^g\bar c_{l,1}\,\theta_0(a_{l^p})\in\mathfrak j .$$

*Proof.* $2p^2<\min(3p^2,p^p)$ for $p\ge3$, so $\pi_0(\operatorname{lt}_{2p^2}(a))\in\mathfrak j$ by Theorem 4.2(2); by 5.4ac, Proposition 5.5 this pure part is $\theta_0(\mathcal T^{2p}a)+\sum_l\bar c_{l,1}\theta_0(a_{l^p})$ with $\theta_0(\mathcal T^{2p}a)\in\mathfrak j$. $\square$

**Remark 4.4 (where the argument stops).** For $j=p^{p-1}$ the monomials $T^\alpha$ with $\lfloor\alpha\rfloor=p^{p-1}e_k$ have $n=p\cdot p^{p-1}=pj$, so Corollary 3.3 allows $a\in\operatorname{Fil}^{p^p}$ with $a\equiv\sum_kT_k^{\,p^{p-1}}[b_k]\pmod{L^{j+1}}$, and then $\operatorname{lt}_{p^p}(a)$ contains $\sum_kb_k\bar w_{k,p-1}$. Whether such $a$ exist with $\bar V(\operatorname{lt}_{p^p}(a))\ne0$ is the first case of the question of §5. The bound $v\le\nu$ is far from sharp for large exponents (for $\mu$, $v(T^{p^l})<2p^l$ while $n_l=(l+1)p^l$), so a sharper upper bound for $v$ would extend the range.

## 5. All levels: the property (V)

**5.1 The reduction.** Consider, for a connected $G$:

> **(V)** For every $a\in A^\flat$ with $1\le v(a)<\infty$: $\ v(\mathcal Va)>v(a)/p$.

By Theorem 2.1, (V) is equivalent to each of

* $\bar V(S_m)=0$ for all $m\ge1$;
* $\mathcal V(\operatorname{Fil}^{pj})\subseteq\operatorname{Fil}^{j+1}$ for all $j\ge1$;

it holds at all levels $m=v(a)$ with $p\nmid m$ (Theorem 2.1) or $m<p^p$ (Theorem 4.1), and it is implied by $S_m\subseteq(\bar w_1,\dots,\bar w_g)$ for all $m\ge1$ (Proposition 2.3(4)). The proof of Theorem 4.2(1) shows:

$$\text{(V) at level }m\ \Longrightarrow\ \pi_0(S_m\cap A[\bar w])\subseteq\mathfrak j,\ \text{ i.e. Conjecture 5.4(a) at level }m .$$

So (P) is reduced to (V) at the levels $m\ge p^p$, $p^2\mid m$. Note that (V) only concerns $s$, $v$ and the automorphism $\mathcal V$ of $A^\flat$; the inequality $v(\mathcal Va)\ge v(a)/p$ is Theorem 2.1, and (V) asks that it be strict away from $v=0$.

**Proposition 5.2 (groups of Frobenius type).** Suppose $\mathcal V=F^r\circ\tau$ with $r\ge0$ and a ring automorphism $\tau$ of $A^\flat$ such that $v(\tau a)\ge v(a)$ for all $a$. Then (V) holds, hence the weak form of (P) and Conjecture 5.4(a) hold at all levels. This applies to

1. $G=\mu_{p^\infty}^g$ ($r=0$; $\mathfrak j=0$), recovering 5.4ac, Theorem 5.4;
2. $G=H^g$ for the Lubin–Tate group $H$ of height $h$ with $[p](X)=pX+X^{p^h}$ ($r=h-1$).

*Proof.* $v(F^rb)=v(b^{p^r})\ge p^rv(b)$, so $v(\mathcal Va)\ge p^rv(\tau a)\ge v(a)>v(a)/p$ if $v(a)\ge1$. In (1) and (2) $G$ and the chart are defined over $\mathbf Z_p$, so $B=B_0\otimes_{\mathbf F_p[[u]]}k[[u]]$ and $A^\flat=A_0^\flat\hat\otimes_{\mathbf F_p}k$, and every $\mathrm{id}\otimes\sigma^n$ preserves $v$. For $\mu^g$ the Verschiebung of $\mu_{p^n}$ over $\mathbf F_p$ is the identity, so $\mathcal V=\mathrm{id}\otimes\sigma^{-1}=:\tau$. For $H^g$, $[p]^*=F^h$ on $A_0$ (multiplication by $p$ sends the level-$n$ coordinate $x^{1/q^n}$ to the level-$(n-1)$ coordinate $x^{1/q^{n-1}}$, $q=p^h$), so $[p]^\flat=F^h$ and $\mathcal V=[p]^\flat F^{-1}=F^{h-1}$ on $A_0^\flat$; as $\mathcal V$ is $\sigma^{-1}$-semilinear, $\mathcal V=F^{h-1}\circ\tau$ on $A^\flat$ with $\tau=\mathrm{id}\otimes\sigma^{-h}$. $\square$

For a product of groups of different types, e.g. $\mathrm{LT}_2\times\mu$ where $\mathcal V=F\otimes\mathrm{id}$, (V) is not a formal consequence: there $v(\mathcal Va)\ge v(a)$ fails (§6: $\min\{v(\mathcal Va):a\in\operatorname{Fil}^6\}=5$).

**Proposition 5.3 (extending the range).** Let $t_l=\min_kv\big((\mathcal VT_k)^{p^l}\big)$, and let $l_1\le\infty$ be such that $t_l>(l+1)p^{l-1}$ for all $l<l_1$. Then (V), hence Conjecture 5.4(a), holds at all levels $m<p^{l_1+1}$. One can always take $l_1=p-1$ (as $t_l\ge p^l$), and

1. $l_1=p$ if $\omega_k^{\,p^{p-1}}=0$ for all $k$, where $\omega_k=\operatorname{lt}_1(\mathcal VT_k)=\sum_l\bar\epsilon_{kl}\bar w_l$ and $\omega_k^{\,p^n}=\sum_l\bar\epsilon_{kl}^{\,p^n}\bar r_l^{\,p^n}$; for instance if $\bar r_l^{\,p^{p-1}}=0$ for all $l$;
2. $l_1=\kappa p-1$ if $v(\mathcal VT_k)\ge\kappa$ for all $k$.

*Proof.* Let $1\le j<p^{l_1}$, $a\in\operatorname{Fil}^{pj}$, and write $a=a'+a''$ with $a''\in L^{j+1}$ and $a'$ a finite sum of monomials $T^\alpha$ with $|N|\le j$, $N=\lfloor\alpha\rfloor$. Then $\mathcal Va''\in L^{j+1}\subseteq\operatorname{Fil}^{j+1}$. For a monomial of $a'$, the digits $e_{k,l}$ of $N$ vanish for $l\ge l_1$, $n(N)\ge pj$ by Corollary 3.3, and
$$\mathcal V(T^\alpha)=\mathcal V(T^{\{\alpha\}})\prod_{k,l}\big((\mathcal VT_k)^{p^l}\big)^{e_{k,l}},\qquad v\big(\mathcal V(T^\alpha)\big)\ \ge\ \sum_{k,l}e_{k,l}t_l\ >\ \sum_{k,l}e_{k,l}\frac{n_l}p=\frac{n(N)}p\ \ge\ j .$$
So $\mathcal Va\in\operatorname{Fil}^{j+1}$. For (1): $t_{p-1}>p^{p-1}=n_{p-1}/p$ iff $\operatorname{lt}_{p^{p-1}}\big((\mathcal VT_k)^{p^{p-1}}\big)=\omega_k^{\,p^{p-1}}$ vanishes for all $k$. For (2): $t_l\ge\kappa p^l>(l+1)p^{l-1}$ iff $l+1<\kappa p$. $\square$

So the first case in which Conjecture 5.4(a) is open is the level $m=p^p$ for a group $G$ with $\omega_k^{\,p^{p-1}}\ne0$ for some $k$; the question there is whether an element $a\equiv\sum_kT_k^{\,p^{p-1}}[b_k]\pmod{L^{p^{p-1}+1}}$ of $\operatorname{Fil}^{p^p}$ can have $\sum_kV_A(b_k)\,\omega_k^{\,p^{p-1}}\ne0$ (Remark 4.4). For $p=3$ this needs $\bar r_l^{\,9}\ne0$ for some $l$, which excludes $\mu^g$, $\mathrm{LT}_2$-factors and the Lubin–Tate duals; we have no explicit chart of such a group with $g\ge2$ in which to test it.

**Proposition 5.4 (the element $c_{k,1}$).** Write $F_k=T_k-pf_k$ with $f_k$ in the $u$-free part of $\mathfrak P$, so that $Y_k=(f_k\bmod p)^p$, and put $Z_k=(\delta(f_k)\bmod p)^p\in A^\flat$. Then in $B$
$$w_{k,1}^{\,p}=s(Z_k)-\sum_{i=1}^{p-1}\frac1p\binom pi\,s(Y_k)^i\,u^{p(p-i)}\,w_{k,1}^{\,p-i}+u^{p^2}\,w_k^{\,p(p-1)}\,w_{k,1}+u^{p^2}\,w_{k,2} .$$
In particular $c_{k,1}=w_{k,1}^{\,p}-u^{p^2}w_{k,2}$ is given by the first three terms, $\bar c_{k,1}=\theta_0(Z_k)$, and by Proposition 2.3(3) $\ V_A(\theta_0(Z_k))=-\sum_l\bar\eta_{kl}^{\,p}\,\theta_0(Y_l)$.

*Proof.* Drop $k$, write $\zeta_l=\delta^l(Z)$, and use $\delta(xy)=\delta(x)y^p+\varphi(x)\delta(y)$. From $E\zeta_0=F$: $\varphi(E)\zeta_1=\delta(F)-\delta(E)\zeta_0^{\,p}$. Applying $\delta$ and reducing modulo $p$, with $\delta(E)\equiv-1$, $\delta(\varphi E)\equiv-1$, $\delta(-\delta E)\equiv-u^{p(p-1)}$ and $\delta(\zeta_0^{\,p})\equiv0$:
$$-w_1^{\,p}+u^{p^2}w_2=\overline{\delta^2F}-u^{p(p-1)}w^{p^2}-\sum_{i=1}^{p-1}\frac1p\binom pi\big(\overline{\delta F}\big)^i\,w^{p(p-i)} .$$
Here $\overline{\delta F}=-Y$ (this is $w^p=s(Y)+u^pw_1$). With $X=u^pw_1=w^p-Y$, $\sum_{i=1}^{p-1}\frac1p\binom pi(-Y)^i(Y+X)^{p-i}=\frac1p\big(X^p-(Y+X)^p+Y^p\big)=-\sum_{i=1}^{p-1}\frac1p\binom piY^iX^{p-i}$. Next $\delta F=-\varphi(f)+pG$ with $G\equiv T^{p-1}f\pmod p$, so $\overline{\delta^2F}=-\overline{\delta f}^{\,p}+T^{p(p-1)}\bar f^{\,p}=-Z+T^{p(p-1)}Y$. Finally $-T^{p(p-1)}Y+u^{p(p-1)}w^{p^2}=u^{p(p-1)}w^{p(p-1)}(w^p-Y)=u^{p^2}w^{p(p-1)}w_1$. $\square$

For $\mathrm{LT}_2$: $Y=-T^{1/p}$, $Z=-T^{1/p^2}$. For $\mu$: $Y=-\lambda(T)$ and $Z=-H(1+T)-T^{p(p-1)}\lambda(T)$ with $\lambda(T)=((1+T)^p-1-T^p)/p$, $G(e)=-((e-1)^p-e^p+1)/p$, $H(e)=(G(e^p)-G(e)^p)/p$; the formula was checked symbolically in this case (`check_w1p.py`, §6). Proposition 5.4 is not used in §§1–4; it makes the engine of §6 exact modulo $u^{3p^2+1}$.

**Remark 5.5 (structure, not proved and not used).** The following picture is suggested by the computations. (a) $\ker\bar V=(\bar w_1,\dots,\bar w_g)$ and $\bar V$ is surjective, with $\bar V(\bar w_{k,l+1})\equiv-\sum_i\bar\eta_{ki}\bar w_{i,l}$ modulo terms of lower $n$-degree; then (V) is equivalent to $S_m\subseteq(\bar w_1,\dots,\bar w_g)$ for $m\ge1$, and it implies the strong form $\pi_0(S_m)\subseteq\mathfrak j$ at all levels. (b) $\mathrm V\colon\mathcal G^{(1)}\to\mathcal G=\operatorname{Spf}B$ is a closed immersion with cokernel a finite flat group scheme $\mathcal H$ of order $p^h$ over $k[[u]]$ killed by Verschiebung, whose coordinate ring is generated by primitive elements of $B$ (the mod $p$ prismatic logarithms; for $\mu$, $p=3$: $\ell=w+uw^2-u^2w_1-\cdots$ with $\ell^3=-u\ell$), and whose special fibre is $\operatorname{Spec}k[\bar w_1,\dots,\bar w_g]$, of order $p^g\cdot p^{h-g}$ ($\bar w_k^{\,p}=\bar r_k^{\,p}$ generate the coordinate ring of $T_pG_k/V$). In these terms (V) says that the functions $u^{-m}s(a)$, $a\in\operatorname{Fil}^m$, $m\ge1$, vanish on the special fibre of $\mathrm V(\mathcal G^{(1)})$.

## 6. Numerical checks

Scripts are in `scripts/symbols/stuckP/` (Python 3 with numpy; `check_w1p.py` needs sympy). All runs are for $p=3$ and take less than $20$ s, except where stated. The computations are exact in $B$ modulo the stated power of $u$, on the span of a family of monomials (exponents $n/p^2$ on a Lubin–Tate factor, integers on a $\mu$ factor), so they test the statements on that span.

* `python3 check_w1p.py 3` — Proposition 5.4 for $\mu$: $E_2\cdot(w_1^{\,p}-\text{rhs})$, computed in $\mathbf Q(\epsilon,u)$ with $\varphi(\epsilon)=\epsilon^p$, $\varphi(u)=u^p$, is a polynomial with $264$ terms, all divisible by $3$. PASS. (For $p=5$ the computation did not finish in $7$ minutes.)
* `python3 symbols_3p2.py 3 LT2 mu 27` — $G=\mathrm{LT}_2\times\mu$, exact modulo $u^{28}$ (rules of Proposition 5.4). Valuations of all monomials with $v\le27$ agree with $v(T^e)=\lfloor(p\lfloor pe\rfloor-1)/(p^2-1)\rfloor$ ($\mathrm{LT}_2$; Q5-proof-5.3, (F1)) and $v(T^M)=M+\lfloor(M-1)/(p-1)\rfloor$ ($\mu$): $0$ mismatches. $2358$ monomials, $3517$ basis elements. For $m=1,\dots,27$:
  $\dim S_m=18,27,24,27,27,30,42,51,48,54,51,54,66,72,75,78,75,78,81,75,78,81,75,78,81,75,78$;
  the pure part $S_m\cap A$ is $0$ modulo $\mathfrak j$ for every $m$; the projection of $S_m$ to the digit monomials without $\bar w_1,\bar w_2$ and with coefficient $x^\rho\notin\mathfrak j$ is $0$ for every $m$, i.e. $S_m\subseteq(\bar w_1,\bar w_2)$, which gives (V) and the strong form of (P); and $\min\{v(\mathcal Va):a\in\operatorname{Fil}^m\}=1,2,4,4,5,5,6,8,9,9,10,10$ for $m=1,\dots,12$ and $\ge11$ for $13\le m\le27$ (here $\mathcal V=F\otimes\mathrm{id}$).
* `python3 symbols_3p2.py 3 LT2 LT2 27` — $26892$ monomials, $31408$ basis elements ($20$ s, about $2$ GB): same three tests, all $0$ for $m\le27$ ($\dim S_{18}=720$, $\dim S_{27}=747$). Here (V) is Proposition 5.2.
* `python3 ltdual_2p2.py 3 3 1` — Lubin–Tate dual of degree $3$ ($g=2$; model of [lt-dual-diagonal-filtration](../lt-dual-diagonal-filtration.md), $\mathcal V\colon T_0\mapsto T_1\mapsto T_0^{\,p}$), modulo $u^{19}$, with $\bar c_{0,1}\equiv-x_0^{1/p}$, $\bar c_{1,1}\equiv0$ modulo $\mathfrak j$ from Proposition 2.3(3). $1167$ monomials, $1619$ basis elements; $\dim S_m$ ($m\le13$) reproduces the table of 5.4ac, §6; pure symbols modulo $\mathfrak j$: $0$ for all $m\le18$; $S_m\subseteq(\bar w_0,\bar w_1)+\mathfrak j$: yes for all $m\le18$.
* `python3 symbols_prod.py 3 LT2 mu 18`, `python3 vmin.py 3 LT2 mu`, `python3 ordL.py 3 LT2 mu` — the first versions (modulo $u^{19}$), with the same results; `ordL.py` gives $\min\{\operatorname{ord}_L(a):a\in\operatorname{Fil}^m\}=1,2,3,3,3,3,4,5,6,6,6,6,7,8,9,9,9,9$ for $m=1,\dots,18$, always $\ge\lfloor m/p\rfloor+1$ (Theorem 4.1), with equality only at $m=1$ and $m=6$.

All these groups have $\bar r_l^{\,p^2}=0$, so for $p=3$ they are covered by Proposition 5.3(1) up to $m<81$: the runs at $18<m\le27$ check the engine and the theory, not the open case.

## 7. Log

* **Proved.** Verschiebung of $B$ and its compatibility with $s$ (1.4, Proposition 1.6); $\ker V_A=\mathfrak j$ (Lemma 1.2); $\bar V(\operatorname{lt}_m a)=\operatorname{lt}_{m/p}(\mathcal Va)$ or $0$ (Theorem 2.1); $\bar V$ on $\bar w_k,\bar W_k$, and $\mathfrak j_2=\mathfrak j+(\bar c_{k,1})$ (Proposition 2.3); weak (P) for $p^2\nmid m$ and the bound $\mathfrak j_{\operatorname{ord}_p(m)}$ (Corollary 2.4); the adapted elements $\phi_{k,l}$ for all $l$ and $\operatorname{ord}_L\le v\le\nu$ (§3); weak (P) for $m<p^p$, strong (P) for $m<\min(3p^2,p^p)$, the instance $m=2p^2$ (§4); Frobenius type, the extension of Proposition 5.3, the formula for $c_{k,1}$ (§5).
* **Open.** (V) at levels $m\ge p^{l_1+1}$ ($l_1\ge p-1$ as in Proposition 5.3) with $p^2\mid m$; first case $m=p^p$ for a group with some $\omega_k^{\,p^{p-1}}\ne0$. The strong form of (P) for $3p^2\le m<p^p$ (needs $\bar V(\bar w_{k,l})$ for $l\ge2$, cf. Remark 5.5(a)).
* **Routes tried for (V) beyond $p^p$, without success.**
  1. *Sharper upper bounds for $v$.* The bound $v\le\nu$ is attained on mixed monomials in the range computed, but it is superlinear in the exponent, whereas $v\le v_{\rm sp}$ (the minimum of $\operatorname{ord}_ua(x^\flat)$ over $x\in T_pG(\mathcal O_C)$) is linear. For $g=1$ the spectral bound suffices; for $g\ge2$ a general $a$ can cancel on all points and I have no control of $v_{\rm sp}(a)$ in terms of $\operatorname{ord}_J(a)$. A sufficient condition would be $\operatorname{Fil}^{pj}\subseteq J^{j+1}$ for all $j\ge1$ (then $\mathcal V(\operatorname{Fil}^{pj})\subseteq L^{j+1}$), weaker than $\operatorname{Fil}^{pj}\subseteq L^{j+1}$.
  2. *$[p]^*=F\circ\bar V$ on $B/u$.* (V) implies $[p]^*(S_m)=0$ for $m\ge1$, but not conversely, because $v(b^p)\ge p\,v(b)$ can be strict ($B/u$ is not reduced).
  3. *Induction along the comultiplication.* If the filtration $\operatorname{Fil}$ were strictly compatible with $A^\flat\to A^\flat\hat\otimes A^\flat$, then $\bar V(S_m)$ would be primitive on the kernel of $\operatorname{Spec}B/u\to T_pG_k$ once (V) holds below $m$; this does not give $0$, and the strictness is not known.
  4. *The full prismatic stratification.* Besides the Sen derivation $\Theta$ there should be a locally nilpotent derivation $N$ of $B/u$ (the unipotent part of the $\mathbf G_m^\sharp$-action coming from the descent datum over $\mathfrak S\hat\otimes\mathfrak S\{(u-v)/E\}$), with $N(A)=0$, $N(\bar w_k)=0$, $N(\bar W_k)=\pm\bar r_k^{\,p}$, and $N(S_m)=0$. This would explain the Koszul–Bockstein classes of $S_{2p}$, but it gives no condition on $A[\bar w]$, so nothing for (P). Heuristic computation only, not verified.
* **Routes tried for (P) before the Verschiebung, dead.**
  1. *Test maps to crystalline $\delta$-rings* (the augmentation used for $\mu^g$ in 5.4ac, Theorem 5.4): for $\mathrm{LT}_2$ every such map factors through the zero section, so it sees nothing.
  2. *Perfectoid points:* they give only the spectral valuation and the Sen weight.
  3. *The quotient $B/W$* by the ideal of all $w_{k,l}$ (5.4ac, §5.2): not flat over $k[[u]]$; its bound $\mathfrak i$ contains all $\bar c_{k,l}$, which are not in $\mathfrak j$.
  4. *Hasse derivatives $\partial_u^{[p^n]}$* on $A^\flat[[u]]$: not compatible with the filtration induced from $B$ ($\partial_u^{[p]}\phi_{k,1}=-Y_k$).
  5. *Injectivity of $\mathrm V_B$:* false; its kernel contains the primitive elements of $B$ (Remark 5.5(b)). Only $\ker\bar V\supseteq(\bar w_1,\dots,\bar w_g)$ and $\ker V_A=\mathfrak j$ are used.
* **Counterexample search.** None found: $\mathrm{LT}_2\times\mu$, $\mathrm{LT}_2\times\mathrm{LT}_2$ ($m\le27$) and the Lubin–Tate dual of degree $3$ ($m\le18$), $p=3$ (§6).
