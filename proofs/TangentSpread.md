# Exact spread of integer tangents

[Research record](../research/results/lattices.md#exact-spread-of-integer-tangents) · [Lean checks](../lean/TangentSpread.lean) · [Small heights](../scripts/verify_tangent_spread.py)

## The minimum

Take a hypothetical least-height primitive positive equality
$$
 X=A^r,\qquad Y=B^s,\qquad H=C^u=X+Y
$$
with independent labels 4 or odd primes. The argument works at every height. Primitivity and addition give pairwise coprimality. We have $A,B,C>1$ by the [unit reduction](../proofs/PrimitiveEqualityCount.md) (two units give 2, and the only consecutive nonunit perfect powers are 8 and 9, with 9 inadmissible).

Set $L=\operatorname{lcm}(r,s,u)$ and define
$$
 E=(LA/r,LB/s,LC/u),\qquad G=(rA^{r-1},sB^{s-1},-uC^{u-1}).
$$
Let $d$ and $g$ be the positive gcds of the entries of $E$ and $G$ respectively. Write $E_0=E/d$ and $G_0=G/g$. For $v=(x,y,z)\in\mathbb Z^3$ with $G\cdot v=0$, let $S(v)$ be the range (maximum minus minimum) of
$$
 \alpha=rx/A,\qquad \beta=sy/B,\qquad \gamma=uz/C.
$$
Then
$$
 \boxed{\min_{v\notin\mathbb Q E,\ G\cdot v=0} S(v)
 =\Delta=\frac{rsu}{L}\frac{d}{g}\frac{H}{ABC}.}
$$
In fact $\alpha-\beta$ takes exactly the values $\Delta\mathbb Z$. A transverse tangent exists, but none can be obtained by rounding any real multiple of $E$ coordinatewise to floors or ceilings.

**Lattice proof.** Addition gives $G\cdot E=L(X+Y-H)=0$. For an integral tangent, $E_0\times v$ is parallel to $G_0$ or zero. Its coefficient is an integer since $G_0$ is primitive (dot with an integer Bézout vector for $G_0$). Conversely choose $w\in\mathbb Z^3$ with $E_0\cdot w=1$. For every $n\in\mathbb Z$,
$$
 v=G_0\times(nw),\qquad E_0\times v=nG_0
$$
by the vector triple product. This proves attainment, including $n=1$. The zero layer consists precisely of $\mathbb Z E_0$, by primitivity.

Tangency reads $H\gamma=X\alpha+Y\beta$, so $S(v)=|\alpha-\beta|$. The third cross-product coordinate gives
$$
 \frac{LAB}{drs}(\beta-\alpha)=-\frac{nuH}{gC}.
$$
Thus $S(v)=|n|\Delta$. This measures relative changes of the three terms for arbitrary integer **base** directions. The [arithmetic derivative problem](../proofs/PowerWronskian.md) instead assigns integers to primes and studies their norm. In particular we impose no squarefree condition or representation of $x,y,z$ by such assignments.

## The two gcds

The factor $rsu d/(Lg)$ is a positive integer. Here are the exact cases, permuting base-label pairs together and ignoring gradient signs for gcds.

* For distinct labels, $L=rsu$ and $g=1$. A prime misses at least two bases and cannot divide their two distinct labels. Also $d=\gcd(A,r)\gcd(B,s)\gcd(C,u)$. Indeed a prime outside $L$ cannot divide all three coordinates. At a prime dividing $r$, the first coordinate has the depth of $A$, and the minimum depth on the other two is that of $r$ when the prime divides $A$. Use the same argument at $s,u$.
* For labels $k,k,m$ with $k\ne m$, write the corresponding bases as $P,Q,R$. Then $L=km$, $d=\gcd(m,R)$ and $g=\gcd(k,R^{m-1})$. The first two Euler entries have gcd $m$ and the corresponding gradient entries have gcd $k$. Thus the factor is $kd/g$. In particular, for $k=4$ and $R$ even, $g=4$ even when $2\parallel R$.
* For three labels $k$, $d=1$, $g=k$ and the factor is $k$. No all-equal exclusion is needed.

Consequently $\Delta\ge H/(ABC)>H^{1-1/r-1/s-1/u}\ge1$, strictly since both summands are below $H$. For mixed reduced labels the exponent on $H$ is at least $1/12$.

## Neighbouring integers

Suppose each coordinate of $v$ is either the floor or the ceiling of the corresponding coordinate of $\lambda E$, independently. Both $\alpha$ and $\beta$ differ from $\lambda L$ by strictly less than $r/A$ and $s/B$ respectively. Only **if** $v$ is tangent can we now conclude
$$
 S(v)=|\alpha-\beta|< r/A+s/B.
$$
For $H\ge2^{15}$ take $n=\lfloor\log_2 H\rfloor$. All three labels are at most $n$. For $n\ge15$, $(2n)^3<2^n$ by induction from $30^3<32768$ and $(1+1/n)^3<2$. Therefore
$$
 rB+sA\le 2nH^{1/3}<H^{2/3}\le H/C,
 \qquad r/A+s/B < H/(ABC)\le\Delta.
$$
Below $2^{15}$, every nonunit power has base between 2 and 31 and exponent between 3 and 14 when its exponent is at least three. The [exhaustive integer check](../scripts/verify_tangent_spread.py) takes all such values below the cutoff, including composite exponents. Of 52 distinct values there are 737 unordered coprime pairs with sum below the cutoff. No sum belongs to the set. This uses all three powers and discards no admissible small input.

Thus every exact tangent produced by the rounding rule lies in $\mathbb Z E_0$. The obstruction is specific to this rounding rule. The equality itself supplies the radial direction and the lattice proof supplies transverse vectors of the stated spacing. Neither requires a transverse vector inside the rounding error, nor converts an infinitesimal direction into another integral equality. This gives no height descent or exclusion of a signature. The [universal rational-map test](../proofs/BaseRatioDescent.md) and [Euclidean split test](../proofs/EuclideanSplits.md) concern different constructions.

The lattice and comparison arguments are written proofs with Lean checks of the cross-product image given the two Bézout identities, the cleared signed-spacing identity and the exponential cutoff. The finite check is separate.
