# Arithmetic derivatives of three exact powers

Suppose $X=A^r$, $Y=B^s$, $H=C^u=X+Y$, where $A,B,C>1$ are pairwise coprime and squarefree and $r,s,u>3$ are distinct primes. Put $R=ABC$ and $P=\max_{\ell\mid R}\ell$ over primes. The estimate below identifies the least norm at which the two summands have unequal relative derivatives. It applies with unrestricted prime support and without a balance assumption.

An arithmetic derivative assigns integers $\psi_\ell$ to the primes dividing $R$ and sends $n$ to
$$
d_\psi n=n\sum_{\ell\mid n}\frac{v_\ell(n)}{\ell}\psi_\ell .
$$
Use assignments additive on the given equality, so $d_\psi X+d_\psi Y=d_\psi H$. Define $\|\psi\|=\max|\psi_\ell|$, the Wronskian $W=X d_\psi Y-Y d_\psi X$, and $M=\min_{W\ne0}\|\psi\|$. For each pair $(e,V)=(r,A),(s,B),(u,C)$ put $S_V=e\sum_{\ell\mid V}1/\ell$. Write
$$
\begin{aligned}
\sigma&=\min\{S_A+S_B,\ (H/Y)(S_A+S_C),\ (H/X)(S_B+S_C)\},\\
\nu&=\prod_{(e,V):\,e\mid V} e,\qquad L=rsu/\nu,\qquad S_0=\min(S_A,S_B,S_C).
\end{aligned}
$$

**Theorem.** The exact image of $W$ is $(XYH\nu/R)\mathbb Z$. The least norm satisfies
$$
\frac{H\nu}{R\sigma}\ \le\ M\ \le\
\frac{H\nu}{R\sigma}+\frac{L}{2S_0}+P .
$$
In particular the relative error in approximating $M$ by its lower bound is $O(H^{-141/385}(\log H)^4)$ with an absolute constant.

**Image.** On the block $V$ the possible values of $d_\psi(V^e)$ form $g_V\mathbb Z$, with $g_V=eV^{e-1}$ because $\gcd_{\ell\mid V}(V/\ell)=1$. The three $g_V$ have gcd one. A prime can divide at most one base and cannot equal the other two distinct exponents. Apply the integer minor formula for $W$ on the kernel of the additivity relation. It gives $\gcd(Hg_Ag_B,Yg_Ag_C,Xg_Bg_C)=(XYH/R)\gcd(rsC,ruB,suA)$. The final gcd equals $\nu$ since a prime outside the three exponents cannot divide all three entries, and each exponent contributes exactly once if it divides its own base. In particular an exponent dividing another base adds no factor. [Laniewski–Müller, Lemma 4.1](https://arxiv.org/html/2610.26490v1#S4)

**Norm.** Write $z_A=d_\psi X/X$, $z_B=d_\psi Y/Y$, $z_C=d_\psi H/H$. Then $z_B-z_A=W/(XY)$ and $z_C=(Xz_A+Yz_B)/H$. The three bounds $|z_V|\le\|\psi\|S_V$ give the stated lower bound. For the upper bound take the least positive image value, and put $D=H\nu/R$. The offsets of $z_A,z_B,z_C$ from $z_A$ are $0,D,(Y/H)D$. Over the reals the least possible $\max_V |z_V|/S_V$ is $D/\sigma$. Each coordinate bounds the common translation to an interval. The three intervals intersect exactly when each pair intersects.

Each $z_V$ ranges over $(e/V)\mathbb Z$. At the chosen value of $W$ at least one triple is attainable, and the allowable common translations of it form
$$
(r/A)\mathbb Z\cap(s/B)\mathbb Z\cap(u/C)\mathbb Z=L\mathbb Z .
$$
This follows prime by prime by taking the maximum of the three valuations. Rounding the optimal real translation to the nearest admissible one increases the weighted maximum by at most $L/(2S_0)$.

To recover actual integer coordinates with bounded norm, set $m=Vz_V/e$ in each block. We need $\sum_{\ell\mid V}(V/\ell)\psi_\ell=m$. For each $\ell$ round $z_V/S_V$ down to the residue class $m(V/\ell)^{-1}\bmod\ell$. Then $z_V/e-\sum\psi_\ell/\ell$ is an integer by squarefreeness and lies in $[0,\omega(V))$, where $\omega(V)$ counts distinct prime factors. If the gap is $k$, add $\ell$ to the coordinate at each of any $k$ distinct primes. This realizes $z_V$ exactly and gives $|\psi_\ell|\le |z_V|/S_V+P$. This proves the upper bound.

To see uniformity, $P\le H^{1/5}$, $S_0\ge5/P$, $L\le(\log_2 H)^3$ and $\sigma\le S_A+S_B\le\log_2 H$ using $1/\ell\le(\log_2\ell)/2$. Also $R<H^{1/5+1/7+1/11}=H^{167/385}$. Thus the main term is at least $H^{218/385}/\log_2 H$ and the additive error is at most $H^{1/5}(1+(\log_2 H)^3/10)$.

**Consequence for a height bound.** Pastén's unconditional small-derivative theorem gives a derivative of norm $<H^{1/2+\epsilon}$ for all but finitely many triples, with at least one nonzero evaluation. In this power regime there is always an explicit derivative with all three evaluations nonzero, $W=0$, and norm at most $PL$. In each block choose the prime $\ell=e$ if $e\mid V$, and any prime $\ell\mid V$ otherwise. Assign $\psi_\ell=L\ell/e$ there and zero at the other primes. These integers give the same relative derivative $L$ in all three blocks. A derivative with $W\ne0$ forces the larger norm above. The known small-derivative estimate is already met by the explicit $W=0$ assignment, so it gives no upper bound for $M$. A bound $M\le K H^\eta$ with an explicit $K$ and $\eta<218/385$ would give an effective finite height range for these exponents. Establishing such a bound and discharging that range remain open. [Pastén, Theorems 2.8 and 3.3](https://arxiv.org/pdf/2106.16165#page=5) · [Laniewski–Müller, Corollary 4.3](https://arxiv.org/html/2610.26490v1#S4)

## The full lattice and its zero-Wronskian sublattice

Let $N_1=X,N_2=Y,N_3=H=X+Y$ be pairwise coprime, all greater than one. Write $R_i=\operatorname{rad}(N_i)$, $R=R_1R_2R_3$, $n=\omega(R)$, $P=\max_{p\mid R}p$ and $L_H=\log_2 H$. Set the derivative coordinates outside these prime supports to zero as in Pastén's lattice. A primitive Beal counterexample satisfies the hypotheses at any height. The calculation uses the actual multiplicities $v_p(N_i)$, allowing repeated exponents, fourth powers and arbitrary bases.

**The two covolumes.** On the $n$ prime coordinates let $z_i$ be the row with entries $v_p(N_i)/p$ on its block and zero elsewhere. Define the integral rows $a=Xz_1+Yz_2-Hz_3$ and $w=XY(z_2-z_1)$. The additive lattice is $T=\ker(a)\cap\mathbb Z^n$ and its zero-Wronskian sublattice is $K=T\cap\ker(w)$. Their ranks are $m=n-1$ and $m-1$, since the three blocks are nonempty and disjoint. Set
\[
 c_i=\gcd_{p\mid N_i}\frac{N_i v_p(N_i)}p,\qquad
 g=\gcd(c_1,c_2,c_3),\qquad G=\gcd(Hc_1c_2,Yc_1c_3,Xc_2c_3).
\]
For $N_i=B_i^{e_i}$ the exact block content is $c_i=(N_i/R_i)e_i\gcd_{p\mid B_i}(v_p(B_i)R_i/p)$. In particular the additivity row can have content $g>1$. The gcd of the two-row minors is $G$, by taking the three pairs of blocks. An integral unimodular column change taking $a$ to $(g,0,\ldots,0)$ shows that $w(T)=\Delta\mathbb Z$ for $\Delta=G/g$. Also $N_i/R_i$ divides every $w(x)$ on $T$, using $X dY-Y dX=X dH-H dX=H dY-Y dH$. Hence $\nu=R\Delta/(XYH)$ is a positive integer. [Laniewski–Müller, Lemma 4.1](https://arxiv.org/html/2610.26490v1#S4)

Give each real span its induced Euclidean volume. If $s_i=\|z_i\|_2$, the covolumes are
\[
 \det T=\frac{\sqrt{X^2s_1^2+Y^2s_2^2+H^2s_3^2}}g,\qquad
 \det K=\frac{XYH}{G}\sqrt{s_1^2s_2^2+s_1^2s_3^2+s_2^2s_3^2}.
\]
Indeed the primitive row $a/g$ gives $\det T=\|a\|_2/g$ by the base-times-height formula. In $T_{\mathbb R}$ the Euclidean spacing of consecutive $w$-layers is $h=\Delta\|a\|_2/\|a\wedge w\|_2$. Extending a basis of $K$ by one vector with $w=\Delta$ gives $\det T=h\det K$. The three disjoint pairs of blocks give the displayed wedge norm.

**Cancellation in the actual norm.** Put $S_i=\|z_i\|_1$ and
\[
 \sigma=\min\{S_1+S_2,(H/Y)(S_1+S_3),(H/X)(S_2+S_3)\},\qquad
 M_* =\frac{\Delta}{XY\sigma}=\frac{H\nu}{R\sigma}.
\]
The real minimum of $\|x\|_\infty$ on $a(x)=0,w(x)=\Delta$ is exactly $M_*$. At norm at most $t$ each relative derivative varies independently in $[-tS_i,tS_i]$ before imposing the two equations. The offsets from the first relative derivative are $0,\Delta/(XY),\Delta/(XH)$. Their three translated intervals intersect exactly when they meet pairwise, which gives the formula. Thus $M\ge M_*\ge H/(R L_H)$ for the integer minimum $M$ outside $K$. [Laniewski–Müller, Corollary 4.3 and Proposition 4.4](https://arxiv.org/html/2610.26490v1#S4)

For either lattice $F$, let $V_F$ be the volume of $F_{\mathbb R}\cap[-1,1]^n$, $\Pi_F$ the product of its sup-norm successive minima, and $U_F=2^{\operatorname{rk}F}\det F/V_F$. Minkowski's second theorem gives $U_F/(\operatorname{rk}F)!\le\Pi_F\le U_F$. Write $b$ for the maximum Euclidean distance to $K_{\mathbb R}$ in the unit cube section of $T_{\mathbb R}$. Scaling to the layer $w=\Delta$ gives $h/b=M_*$. The central slice has maximal volume by Brunn–Minkowski applied to opposite slices. The section also contains the two cones from that slice to opposite points at distance $b$. Therefore
\[
 \frac{2bV_K}{m}\le V_T\le 2bV_K,\qquad
 \boxed{\ M_*\le \frac{U_T}{U_K}=2h\frac{V_K}{V_T}\le m M_*\ } .
\]
In particular **even the exact product $\Pi_K$ fits the full product bound with the real cost $M_*$**, since $M_*\Pi_K\le U_T$. Replacing $U_K$ by $\Pi_K$ in the ratio gives an upper factor of $m!$, which grows with the support. The obstruction uses the lower side and incurs no such loss. Slicing the ambient cube normally to $a$ also gives $2^n\le 2(\|a\|_1/\|a\|_2)V_T$. Hence $U_T\le\|a\|_1/g\le H L_H/g$, using $S_i\le(\log_2 N_i)/2$. This already sharpens the product allowance $nH L_H/2$ in Pastén's Theorem 2.6. [Henk–Hernández Cifre, Minkowski's second theorem](https://page.math.tu-berlin.de/~henk/preprints/henk%20hernandez%26successive%20minima%20and%20radii.pdf#page=2) · [Pastén, Theorem 2.6 and Lemma 3.5](https://arxiv.org/pdf/2106.16165#page=5)

**Where the first nonzero Wronskian enters.** Denote the successive minima of $K$ by $\mu_1,\ldots,\mu_{m-1}$. If $M\ge\mu_{m-1}$, all vectors of norm less than $M$ belong to $K$, and a vector of norm $M$ completes a full independent set attaining $\Pi_T=M\Pi_K$, including ties. If $M<\mu_{m-1}$, at least the last two minima of $T$ are $\ge M$, giving $M^2\le U_T$. Here $M_*^2\le M_*\Pi_K\le U_T$ already, since $\mu_{m-1}>M_*$ and every integer minimum is at least one. In every ordering, for $j<m$ the $j$th minimum of $T$ is at least $\min(M_*,\mu_j)$, and its last is at least $M_*$. The resulting lower product is at most $M_*\Pi_K$, which the boxed inequality always admits.

There is an integral check on how close $M$ comes to $M_*$. In each block pick a pivot prime $q_i$. Write $m_p=v_p(XYH)$. At each other prime $p$ of that block, take the vector with coordinates $p m_{q_i}$ at $p$ and $-q_i m_p$ at $q_i$. These $n-3$ independent vectors annihilate all three rows $z_i$ and have norm $\le P L_H$. A final vector, with coordinate $q_i\prod_{j\ne i}m_{q_j}$ at each pivot and zero elsewhere, has common relative derivative $\prod_i m_{q_i}>0$ and norm $\le P L_H^2$. These vectors span $K_{\mathbb R}$, so $\mu_{m-1}\le P L_H^2$. Subtract an integral point of the layer $w=\Delta$ from its real minimizer and round the coefficients in this spanning set to the nearest integers. This yields an integral point in the same layer. For three powers of exponents at least three, $2^n\le R\le(XYH)^{1/3}<H$, giving
\[
 0\le M-M_*\le\tfrac P2\big((n-3)L_H+L_H^2\big)\le P L_H^2,
 \qquad \frac{M}{M_*}\le 1+\frac{RP}{H}L_H^3 .
\]

**Reach for Beal.** If $RP L_H^3<H$, the nonzero Wronskian necessarily enters last. When all three exponents are at least four, $P\le H^{1/4}$ and the established $R^{105}<H^{71}$ give $M/M_*\le1+H^{-31/420}L_H^3$, uniformly in all base multiplicities. With a cube, an earlier entry can occur only if $R>H^{2/3}/L_H^3$, since $P\le H^{1/3}$. In that ordering $M< P L_H^2$ itself gives the same radical threshold on comparison with $M_*$. The interval up to $H^{71/105}$ remains open. No reduced signature is eliminated by the product comparison. An independent effective bound $M\le C H^{34/105-\epsilon}$ would bound $H$, since $M_*>H^{34/105}/L_H$. The ratio of covolumes already contains this height dependence. [Full-conjecture radical bound](FullConjecture.md#a-height-estimate-that-would-suffice)

Lean verifies the primitive-row minor criterion in arbitrary finite dimension, the three-block Gram determinant and the algebraic section ratio. The convex-body argument, successive-minimum ordering and integral rounding are written proofs. [Lean certificates](../lean/ThreePowers.lean)
