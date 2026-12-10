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
| (V) and strong (P) for $\mathrm{LT}_2\times\mu$ and for the Lubin–Tate dual of degree $3$, $p=3$, all $m\le18=2p^2$ | **verified by machine** | §6 |

So Conjecture 5.4(a) now holds for every $G$ at all levels $m$ except possibly those with $p^2\mid m$ and $m\ge p^p$, and at those levels the pure coordinate lies in $\mathfrak j_{\operatorname{ord}_p(m)}$. The statement of 5.4(a) needs no correction on the present evidence.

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

