# Can a primitive equality generate others by multiplying its two terms?

Fix a putative primitive positive equality $X+Y=H$, where $X=A^r$, $Y=B^s$, $H=C^u$ and $r,s,u$ are independently 4 or odd primes. Write $d=\operatorname{lcm}(r,s)$ and
$$
 F(M,N)=XM^d+YN^d.
$$
A positive pair $(m,n)$ with $\gcd(Xm,Yn)=1$ gives two primitive powers with bases $A m^{d/r}$ and $B n^{d/s}$. The seed supplies $F(1,1)=C^u$. **No nonconstant polynomial substitution in the class below produces a second positive primitive pair from that seed**, even when its formulas use the third root and its output exponent is allowed to change.

## What would suffice for Beal

The bases of a counterexample exceed one by the consecutive-power theorem. Thus a prime dividing $X$ identifies $Xm^d$ in the unordered pair of summands, since it cannot divide $Yn^d$. The two term values then recover $m,n$ uniquely. For $m,n\le L$ the height is at most $HL^d$. Consequently $\gg L^\eta$ admissible pairs with an exact output power along an unbounded sequence, for any $\eta>0$ depending even on the seed, would give $\gg T^{\eta/d}$ distinct counterexamples at $T=HL^d$. This contradicts the uniform count. [Counting theorem and unit cases](PrimitiveEqualityCount.md)

Common rescaling gives exact powers $F(k^u,k^u)=(Ck^d)^u$. Every $k>1$ destroys primitivity. For **each fixed** output exponent $v\ge3$ there are only finitely many admissible pairs by Darmon–Granville for $(r,s,v)$, except when all three labels are 3, when Fermat's theorem applies. Thus infinitely many new pairs would require unbounded reduced output labels. These facts do not supply a second pair. [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)

## Polynomial substitutions using the third root

Work over $k=\overline{\mathbb Q}$ on the affine surface with coordinate ring
$$
 \mathcal A=k[M,N,Z]/(Z^u-F(M,N)).
$$
The seed is the point $(1,1,C)$. Consider nonzero regular functions $P,Q$ on this surface whose common zero set contains no curve. Allow their coefficients to depend on the starting equality. Suppose $P/Q$ is nonconstant and for some integer $v\ge3$ there is an identity
$$
                  F(P,Q)=W^v,\qquad W\in\operatorname{Frac}\mathcal A.
$$
The requirement about a common curve is a hypothesis on the **formulas**. Numerical primitivity at the seed alone does not imply it.

**Rigidity theorem.** For any nonzero coefficients $X,Y$ and reduced labels $r,s,u$ not all equal, if $(d,v)\ne(3,3)$, these functions are ordinary linear forms in $M,N$. Their ratio acts on $t=M/N$ by one of
$$
 t\longmapsto \alpha t,\quad \alpha^d=1,
 \qquad\text{or}\qquad
 t\longmapsto \beta/t,\quad \beta^d=(Y/X)^2.
$$
Necessarily $v\mid u$. In particular a reduced output label must equal the reduced input label. When $d=v=3$, both output summands are cubes, so no positive pair can give a cube. A seed with $r=s=u$ is already impossible by Fermat's theorem, including exponent 4.

**Ramification on a scaling orbit.** The binomial in $Z$ is Eisenstein at any of the $d$ distinct lines $F=0$. The surface is a hypersurface smooth away from its vertex, hence normal. In particular $W$ is regular by integrality. Put $g=\gcd(d,u)$ and assign weights $(u/g,u/g,d/g)$ to $(M,N,Z)$. This positive grading implies that every unit of $\mathcal A$ is constant, by taking highest degrees in a product equal to 1. [Serre's normality criterion](https://stacks.math.columbia.edu/tag/031O)

The zero set common to $P,Q$ is finite. A general orbit of the weighted scaling action avoids it, since the union of orbits through those finitely many points has dimension at most one. On such an orbit let $\lambda\in\mathbb G_m$ be the scaling parameter. If $P/Q$ is nonconstant there, it gives a map $\psi:\mathbb P^1_\lambda\to\mathbb P^1$ of degree $j\ge1$. Above the $d$ roots of $F(t,1)$, every local degree at $\lambda\ne0,\infty$ is divisible by $v$, since at such a preimage $Q$ is nonzero and $F(P,Q)=W^v$ with a simple target root.

Write $c=1-1/v$. At a preimage of local degree $e$ its contribution $e-1$ to ramification is at least $ce$ when $v\mid e$, and always at least $ce-c$. With $b$ possible exceptions in those fibres the total contribution is at least $c(dj-b)$. Here $b\le2$. Riemann–Hurwitz gives
$$
                     2j-2\ \ge\ c(dj-2).
$$
This is impossible since $dc\ge2$ and $c<1$. Thus $P/Q$ is invariant under scaling on the surface. For each scalar the scaled pair differs from $(P,Q)$ by a common rational factor. Both pairs have minimum valuation zero at every prime divisor, so that factor has zero valuation everywhere. Normality makes it a unit, hence a constant. Decomposing by weights now shows that $P,Q$ are homogeneous of the same positive weight $h$. Their nonzero output root $W$ is homogeneous as well, by comparing lowest and highest degrees in $W^v$. [Riemann–Hurwitz in characteristic zero](https://stacks.math.columbia.edu/tag/0C1B)

**Removing the input root from the multipliers.** For reduced labels either $g=1$ or $g=u$.

- If $g=1$, use the unique expansion in $1,Z,\ldots,Z^{u-1}$ over $k[M,N]$. All terms of weight $h$ have the same exponent $i$ of $Z$, because $di\equiv h\bmod u$. The same $i$ occurs in $P$ and $Q$. If $i>0$, the two functions vanish on the curves $Z=0$. Hence $i=0$ and they are binary forms of equal ordinary degree.
- If $g=u$, then $u\mid d$. The case $r=s$ would give $r=s=u$ and is already excluded. Otherwise $r,s$ are coprime, $d=rs\ge12$ and $d/u\ge3$. The scaling quotient away from the vertex is the smooth projective cyclic curve $D$ of the equation $z^u=Xt^d+Y$. Its projection to the $t$-line has degree $u$ and total ramification $d(u-1)$, since the simple roots are totally ramified and infinity is unramified. The charts $M\ne0$ and $N\ne0$ give the curve directly, using weights $(1,1,d/u)$. On $D$, $P,Q$ are sections of the $h$-th power of the pullback of $\mathcal O(1)$. They have no common zero, since such a zero would give a common curve on the cone. Therefore their ratio has degree $hu$. In either chart divide each function by the nonzero coordinate to its weight. The identity with $W$ shows that **all** local degrees above the $d$ roots are multiples of $v$. Riemann–Hurwitz for this map gives
  $$
      h\,[d(1-1/v)-2]\le d(1-1/u)-2.
  $$
  For $d>6$ one has $2[d(1-1/v)-2]\ge4d/3-4>d-2$. Thus $h=1$. Since $Z$ has weight $d/u>1$, the two functions are linear in $M,N$.

**The binary map and its value at the seed.** The resulting binary forms have no common projective root, since any such line pulls back to a curve on the surface. Let $j$ be the degree of their map on $\mathbb P^1_{M/N}$, and let $S$ be the $d$ roots of $F$. Along a line outside $S$ the extension adjoining $Z$ is unramified at the generic point, since $F$ is a unit there and $Z^u-F$ has unit derivative at its roots. The order of vanishing of $F(P,Q)$ along any such line mapping into $S$ is the local degree of the binary map. Hence it is divisible by $v$, even though $W$ was allowed in the extension. There are at most $d$ exceptional source points. The same ramification estimate gives
$$
                      2(j-1)\ge d(1-1/v)(j-1).
$$
Outside $d=v=3$ the coefficient on the right exceeds 2. Thus $j=1$, and every preimage of $S$ must lie in $S$. The linear map permutes $S$ and $F(P,Q)$ is a constant multiple of $F(M,N)$. Along each simple original line the radical extension has ramification index $u$. The valuation of $F(P,Q)=W^v$ there is exactly $u$, so $v\mid u$.

Over $\mathbb C$, $S$ is a regular $d$-gon. A Möbius map preserving it preserves the circle through any three vertices, so its permutation preserves or reverses cyclic order. The displayed rotations and inversions realize all these permutations, and three points determine a Möbius map. At $t=1$ the only positive rotation gives ratio 1, which normalizes to $(1,1)$. The positive inversion would give $m/n=(Y/X)^{2/d}$. If this is rational, every prime of $Y$ divides the numerator in lowest terms, contradicting $\gcd(Xm,Yn)=1$. This proves the obstruction even allowing a common scalar normalization at evaluation. A constant ratio with the stated common-zero condition gives two constants, so its output power would have to be supplied independently.

## What the seed supplies locally

For any finite set of rational primes $S_0$, put $K=\prod_{\ell\in S_0}\ell^{1+2v_\ell(uC^{u-1})}$. Every pair $m=1,\ n=1+XKj$ for $j\ge0$ is admissible. The value of $F(1,n)$ differs from $C^u$ by a multiple of $K$, so Hensel's lemma at $C$ makes it an actual $u$-th power in every $\mathbb Q_\ell$ for $\ell\in S_0$, including primes dividing $uC$. Yet along this entire line only finitely many values are integral powers of any exponent above two. The established one-parameter result applies to the coprime polynomial bases $A$ and $B(1+XKj)^{d/s}$ and gives effective finiteness. This uses the same seed and distinguishes its local lifts from a second global power. [One-parameter theorem and its inputs](MovingPrimeRunge.md#an-independent-restriction-from-the-two-outside-bases)

There is a reason for removing common divisors in a formula. Given any pair $P_0,Q_0$, write $D=F(P_0,Q_0)$. When $\gcd(d,v)=1$, choose $b\ge1$ with $db+1=vh$. Then $F(D^bP_0,D^bQ_0)=(D^h)^v$ identically. At a positive integer pair with $D>1$ this introduces common content. Removing the factor $D^b$ returns the original question whether $D$ is a power.

The obstruction allows both multipliers to vary on the surface and the output exponent to vary between formulas. It leaves open constructions using arithmetic of a particular integer point, including exact powers after specialization, formulas with poles or common divisors taking a unit value at the seed, and additional covers. The unrestricted pairs could contain isolated further powers. The only general lower bound established here is the seed itself, also for a least-height counterexample. Lean verifies the three numerical implications of Riemann–Hurwitz used above. The geometry and specialization arguments are written proofs. [Lean declarations](../lean/ThreePowers.lean)
