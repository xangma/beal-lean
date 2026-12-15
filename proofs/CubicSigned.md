# Signed products at the cubic denominator

[Research record](../research/results/cubic-residues.md#signed-products-at-the-cubic-denominator) · [Lean inequalities](../lean/CubicSigned.lean) · [Exact checks](../scripts/verify_cubic_signed.py)

## The kernel and its boundary

Take any primitive positive $X=A^r,Y=B^s,H=C^u=X+Y$ with nonunit bases and independent reduced labels $e=(r,s,u)$, each 4 or an odd prime. No minimality is needed. Set
$$
 G=X^2+XY+Y^2,\quad \mu=\langle-1,X/Y\rangle,\quad
 S=\langle[A],[B],[C]\rangle\le (\mathbb Z/G)^\times/\mu,\qquad M=|S|.
$$
Use the **single** global $\mu$. All bases are units modulo $G$. The homomorphism $v\mapsto[A^{v_1}B^{v_2}C^{v_3}]$ from $\mathbb Z^3$ onto $S$ has full-rank kernel $\Lambda$ of index and determinant $M$.

Write $v=v^+-v^-$ componentwise with disjoint nonnegative parts. Its numerator and denominator after cancellation are precisely the products on these parts, coprime since the bases are pairwise coprime. A prime on each nonunit base recovers the corresponding coordinate even for hidden powers. By the [short ratio theorem](../proofs/CubicCollisions.md#the-only-short-pair), if both products are below $H$ and $v\in\Lambda$, either both are 1 or they are $X,Y$ in either order. If one equals $H$ and the other is smaller, the other has class $[Y]=[H]$, hence is $Y$ or $X$ by the same theorem. Both cannot be $H$. Thus with both products **at most** $H$ the only kernel vectors are zero and the six ordered differences of
$$
 (r,0,0),\quad (0,s,0),\quad (0,0,u).
$$
All six occur since $[X]=[Y]=[H]$. This also covers inverse ratios and both signs in $\mu$.

## The two difference bodies

For positive weights $w_i$ let $K(w)$ be given by
$$
 \sum w_i v_i^+\le1,\qquad \sum w_i v_i^-\le1 .
$$
This is the difference of the closed nonnegative weighted simplex with itself, by disjoint decomposition in one direction and cancellation in the other. It is compact, convex, centrally symmetric and full dimensional. Its interior uses both strict inequalities. In an orthant with $j$ positive coordinates the two simplexes have independent coordinates, giving volume $1/(j!(3-j)!\prod w_i)$. The two unmixed orthants each contribute $1/6$ and the six mixed each $1/2$ in units of $1/\prod w_i$. Thus the total is $10/(3\prod w_i)$.

For $w_i=1/e_i$ both products are at most $H$ throughout the integer points of the body, since each whole term is at most $H$. Both are strictly smaller in the interior. All six nonzero vectors above have gauge one, including the two orientations of $X/Y$. Therefore Minkowski's convex body theorem gives $\operatorname{vol}K\le8M$ (otherwise shrink slightly and apply it). In particular
$$
 \boxed{M\ge\lceil5rsu/12\rceil}.
$$

For actual weights $w=(\log_H A,\log_H B,\log_H C)=(x/r,y/s,1/u)$, where $x=\log_H X$, $y=\log_H Y$, the two vectors $\pm(r,-s,0)$ are **interior**, with gauge $\max(x,y)<1$. Direct application of the empty-interior argument fails. Raise the weight of the larger summand's base to its label reciprocal. The new body lies inside the old one and puts the exceptional pair on the boundary. All four differences involving $H$ stay on the boundary. The same volume argument gives
$$
 M\ge\left\lceil\frac{5rsu}{12\min(x,y)}\right\rceil .
$$
Equivalently the original log body has first two successive minima $\max(x,y),1$ and third at least one. For exact comparison with any proposed integer bound one may clear the logarithms by taking integer powers of $H$ and the smaller term.

## A stronger bound from the known plane

Write $R=rsu$, $L=\operatorname{lcm}(r,s,u)$ and $T=R/L$. Scale $\Lambda$ coordinatewise by $1/e_i$ to $\Gamma$, of determinant $M/R$. The body is now $K(1,1,1)$. Its only nonzero lattice points are the six differences of standard unit vectors. They generate
$$
 P=\{n\in\mathbb Z^3:\textstyle\sum n_i=0\}\subset\Gamma .
$$
We show that $P$ is the entire horizontal lattice and bound the spacing in the coordinate sum.

Take $v\in\Gamma$ with $0\le z=\sum v_i\le1$. Put $f_i=v_i-\lfloor v_i\rfloor$ and $j=\sum f_i-z\in\{0,1,2\}$. Subtracting one from any $j$ distinct coordinates of $f$ gives another vector of $\Gamma$ at sum $z$, as the change from $v$ belongs to $P$.

* For $j=0$ the vector $f$ lies in the closed body, so is zero.
* For $j=2$ subtract on the first two axes. The positive sum is $f_3<1$ and the negative sum $2-f_1-f_2=f_3-z<1$. The vector is nonzero, impossible.
* For $j=1$ subtract on any axis $i$. The negative sum $1-f_i$ is at most one. The other two fractions must sum to **more** than one, since this vector is nonzero and cannot be a unit difference (no positive coordinate reaches one). Hence $f_i<z$ for every $i$, and the pair inequalities then give $1-z<f_i<z$ for every $i$.

In particular at $z=0$ only integral coordinates occur. The sum image of $\Gamma$ is a nonzero subgroup of $L^{-1}\mathbb Z$, say $(D/L)\mathbb Z$ with positive integer $D$. Take a lift of $h=D/L$. It and $(1,0,-1),(0,1,-1)$ form a lattice basis by the kernel just proved. Their determinant in absolute value is $h$, by taking the cross product of the latter two. Thus
$$
 M=TD,\qquad h=M/R .
$$
If $h\le1$, the last case above applies to the lift. Each $f_i$ is a multiple of $1/e_i$, so $\max(f_i,1-f_i)\ge\lceil e_i/2\rceil/e_i$. The resulting strict bound holds also for $h>1$. Writing $\beta=\max_i\lceil e_i/2\rceil/e_i$ gives
$$
 \boxed{M\ge T(\lfloor L\beta\rfloor+1),\qquad M>\beta R\ge R/2.}
$$
In particular a cube forces $M>2R/3$. Repeats cause no loss in the plane calculation. The [Lean checks](../lean/CubicSigned.lean) cover the fractional inequalities and the counting comparison below.

There is a further actual-size test. For $h\le1$ subtract on the third axis in the $j=1$ case. The denominator is below $H$ and the numerator $X^{f_1}Y^{f_2}$ must exceed $H$ by the closed classification. Hence $1<xf_1+yf_2<h(x+y)$. Since $XY>H$ for these nonunit powers, $x+y>1$, so $h>1/(x+y)$ also holds when $h>1$.

## Comparison and localization

Recall the [previous count](../proofs/CubicCollisions.md#counting-all-short-monomials) $N$ of closed label simplex points minus two. It can beat the first volume bound, for example $N(3,3,3)=18$ versus 12, while $N(3,5,7)=40$ versus 44. These are combinatorial comparisons. In fact the plane bound always covers $N$. Inside the half-open integer box $0\le i_j<e_j$ let $I$ count points of weighted sum at most one. Then $N=I+1$ since only three vertices were removed. Unless all labels are 3, $\sum 1/e_j<1$, and reflection $i_j\mapsto e_j-1-i_j$ sends these points to weighted sum greater than one. Thus $I\le\lfloor R/2\rfloor$. For three cubes the plane bound gives 27 directly.

Keep the actual count $|\mathcal B|-1$ of classes from nonnegative products below $H$. Combining all restrictions, define
$$
 D_0=\max\left\{
 \left\lceil\frac{|\mathcal B|-1}{T}\right\rceil,
 \left\lfloor L\beta\right\rfloor+1,
 \left\lfloor\frac{L}{x+y}\right\rfloor+1,
 \left\lceil\frac{5L}{12\min(x,y)}\right\rceil
 \right\}.
$$
The preceding bounds give $D\ge D_0$. Moreover the coordinate sum modulo $h$ induces a surjection from $S$ onto $(L^{-1}\mathbb Z)/(h\mathbb Z)$ of order $D$ (the scaled ambient grid has sum group $L^{-1}\mathbb Z$ by Bézout). Thus $D\mid E=\exp S$, also following from the earlier $M\mid TE$. For $(3,5,7)$ the new label-only lower bound is 71 and $S$ is cyclic.

Use the [prime-power quotients](../proofs/CubicCollisions.md#what-a-prime-can-see) of sizes $m_q$ at $q^a\parallel G$, $J=\operatorname{lcm}_q m_q$, $F=\prod_q|\mu_q|/6$ with $\mu_q$ the local image of $\mu$. At 3 the depth is one when present, $|\mu_3|=2$, $m_3=1$. Else $|\mu_q|=6$, $m_q\mid q^{a-1}(q-1)/6$. CRT gives
$$
 TD\mid F\prod m_q,\qquad D\mid E\mid\gcd(6,F)J .
$$
Consequently $T\mid F\prod m_q$ and
$$
 D_0\le\gcd\left(\frac{F\prod m_q}{T},\ \gcd(6,F)J\right).
$$
This also works replacing each $m_q$ by its stated capacity, by divisibility. With $w$ prime factors other than 3 some $m_q\ge(TD_0/F)^{1/w}$. A single prime power gives the whole bound there. Every prime-power divisor of $D$ away from 2 and 3 occurs in some $m_q$, with possible loss of a $q$-power on reduction to $q$. A lower bound on $D$ does not name those divisors or force one prime to carry them all.

[Exact replay](../scripts/verify_cubic_signed.py) checks the [earlier split controls](../proofs/CubicCollisions.md#split-controls-and-scope) even on the closed signed body. Each has exactly the six nonzero boundary relations. For $(4,4,7)$ and $(4,4,5)$ the plane bounds are 68 and 52, while the global orders are 360 and 504 and the largest local orders only 6 and 7. These controls have a modular third power only, so they test the label geometry and group inference without testing the actual logarithmic bound or refuting stronger localization from three integer powers.

The [short-root obstruction](../research/results/cubes.md#short-common-root-at-the-cubic-denominator) and [repeated-power detection](../research/results/cubes.md#repeated-power-torsion-at-the-cubic-denominator) remain separate. The gain here excludes additional small global orders and insufficient local order profiles across signatures. No contradiction for unrestricted Beal follows without forcing such a profile or another obstruction from the equality.
