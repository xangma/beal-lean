# Bounded prime covers of complementary neighbors

[Cover alternative](../research/results/lattices.md#bounded-prime-covers-of-lattice-neighbors) · [Split controls](../research/results/lattices.md#persistent-split-witnesses-on-relaxed-grids) · [Replay](../scripts/verify_bounded_covers.py) · [Open forcing question](../research/results/lattices.md#forcing-a-three-power-lattice-neighbor)

## A bounded-order or split alternative

Take any primitive positive $X=A^r,Y=B^s,H=C^u=X+Y$ with nonunit bases and independent reduced labels (4 or odd primes). Fix one presentation. A cover across all presentations must in particular cover this one. Use the [signed rows](../proofs/LatticeNeighbors.md#the-two-candidates) $V_+,V_-$ of determinants $\pm D$, $D=A^i B^j C^k$ at strict positive depths. They sum to $O=(X,Y,H)$. A prime witnesses a positive row if **after division by its content** some entry has valuation one or two. Assume a set of at most $t$ primes witnesses every positive row. A unit or incompatible multiplicities can obstruct powerhood without any such witness, so this hypothesis is extra.

**Two primes.** If $\min(r,s,u)\ge138$, at least one of the following holds.

1. One covering prime outside $XYH$ has all three multiplicative orders at most 66.
2. There is a node and a later node along each of its three axes with the same ordered split $p$ on the upper sign and $q\ne p$ on the lower, with no covering prime witnessing both signs at any of these four nodes. Outside primes repeat their respective witness positions. Each step length is between 1 and 66. For each base $Z=A,B,C$ at its respective step $m$, the actual carries satisfy
$$
 Z^m-1=k_++k_-,\qquad p\mid k_+,\quad q\mid k_-,\quad k_+,k_-\ge0 .
$$
There are stronger prime powers for primes on the seed, given below. If the split is impossible under these conditions, the first conclusion follows.

**General threshold.** For $t\ge1$ take $n=6t+27t(t-1)+1$ and require $\min(r,s,u)\ge2(n+2)$. Replace 66 by $n-1$ throughout. For one prime the split is impossible and the [earlier sharper result](../proofs/NeighborCarries.md#restrictions-on-one-prime-spoiling-the-grid) already gives sixth roots for primes above 7 at minimum label 17.

### Proof and smaller boxes

Use depths $[3,n+2]^3$. Both rows are positive throughout by $k/u+\max(i/r,j/s)\le1$ and the [positivity criterion](../proofs/LatticeNeighbors.md#when-both-neighbors-exist). Call a prime on $XYH$ a seed prime. If $p$ divides the base $Z$ with selected depth $i_Z$, put $a_p=i_Z v_p(Z)$. The [retained depth](../proofs/NeighborCarries.md#what-can-propagate) on that term is $a_p-v_p(g)$ for row content $g$. If $a_p\ge3$, witnessing anywhere forces $p^{a_p-2}\mid g$: otherwise the matching entry has depth at least three and the other two are units there by primitivity. Complementary contents are coprime, so a seed prime cannot witness both signs in the box.

At a node covered on both signs by the same outside prime $p$, normalization is by units there. The two zero positions modulo $p$ must differ. Therefore
$$
 D\in\{\pm XY,\pm XH,\pm YH\}\pmod p
$$
by the [two-position determinant](../proofs/NeighborCarries.md#restrictions-on-one-prime-spoiling-the-grid). If some axis has order at least $n$ modulo $p$, its $n$ consecutive powers are distinct. The prime can witness both signs on at most $6n^2$ nodes. This uses no common choice of positions and no assumption that divisibility suffices for a witness.

Suppose the first conclusion fails. Delete **every** node with a common witness. At most $6tn^2$ are deleted. At each remaining node choose one witness per sign, and record its position for outside primes only. There are at most $9t(t-1)$ colors. For a color with no node having a later same-color point on each axis, every point is last on at least one of its three axis lines. Thus there are at most $3n^2$ points of that color. The stated threshold leaves more points than this allows in total. This proves the corner assertion. [Beal.BoundedCovers.returns](../lean/BoundedCovers.lean) verifies this counting step for an arbitrary retained subset and finite color set. The three steps need not be equal. There is no homothetic-grid assumption. Neither an order bound for $Z^m$ nor $Z^m=1$ modulo a prime would justify the same bound or equality for $Z$ without accounting for $m$.

More precisely, with $b$ outside and $a$ seed primes one can take any $n$ satisfying
$$
 n>6b+3\big(9b(b-1)+6ab+a(a-1)\big).
$$
One may start each axis at the smallest positive depth making all selected seed-prime depths there at least three. The only box requirement is strict allowed depths and the displayed positivity inequality at its far corner. With two outside primes start at 1, so minimum label 134 suffices. With two seed primes $n=7$ suffices for a split at minimum label 18. For any smaller box with lengths $n_i$, the same proof bounds common-witness nodes for an outside prime of order $o$ along axis $i$ by
$$
 \min(n_i,6\lceil n_i/o\rceil)\prod_{j\ne i}n_j.
$$
The bound on one color without such a corner is $\sum_i\prod_{j\ne i}n_j$. These tests may be vacuous for small labels. The carry tests apply even to individual repeated pairs. At selected seed depths below three, a seed prime may witness a retained shallow entry with no content loss, so the deletion argument for it is unavailable. Small outside primes already have orders bounded by $p-1$; 2 always lies on the seed. No conclusion for an empty box is used.

### What the split forces

On a repeated edge let $d=Z^m$. The [carry rule](../proofs/NeighborCarries.md#exact-carry-and-content) gives $V'_\pm=dV_\pm-k_\pm O$ with $k_\pm=\lfloor dh_\pm/H\rfloor$ and $k_++k_-=d-1$. If $p$ is an outside upper witness at the same position then $p\mid k_+$ by reduction there, since the seed entry is a unit. If $p$ is on the seed, both upper raw rows vanish in every position modulo $p^{a_p-2}$ using the initial depth. At least one seed entry is a unit, so $p^{a_p-2}\mid k_+$. The lower witness gives the corresponding restriction on $k_-$.

Write $P,Q$ for the two required prime powers. Thus $k_+$ belongs to the single CRT class $0\bmod P$, $d-1\bmod Q$ in $[0,d-1]$. This is a necessary test only. For an outside prime in position $i$ one must still have $v_p(dV_{+,i}-k_+O_i)\in\{1,2\}$, and for seed primes one must subtract the new content depth. A zero carry repeats a normalized row; the other carry is $d-1$. In particular $P\ge d$ forces $Q\mid Z^m-1$. Both powers cannot be at least $d$. If the upper prime is at least $\max(A,B,C)^{n-1}$ then all three upper carries vanish, so the lower prime is outside the seed and has all three orders at most $n-1$. The same holds with signs exchanged. For $t=2$ without a bounded-order prime this bounds **both** covering primes from above and requires one to be smaller than $\min(A,B,C)^{n-1}$. When both carries are positive, neither is forced to equal $d-1$.

## Persistent split with a missing whole power

The next result isolates the gap. **Relax only the third whole power requirement to $C^u\mid H$** in the depth construction. For every ordered reduced triple, every bound $K$ and every precision $N\ge2$, there are arbitrarily large prime bases $A,B,C$ and two distinct primes $p,q>K$ such that:

* $X=A^r,Y=B^s,H=X+Y$ are primitive, $C^u\mid H$ and $H\equiv C^u\pmod{(pq)^N}$, but $H\equiv2\pmod4$. The height has maximal exponent one.
* All three base orders exceed $K$ at **both** primes, outside the seed. All rows in the displayed grid are positive with nonunit normalized entries. Every upper first entry has depth one at $p$, every lower first entry depth one at $q$. Neither prime divides any entry of the opposite row.
* Both carries are positive along every strict single-axis increase. Thus the two-prime cover has no overlap within the covering set. Prime bases ensure that the three selected powers have no further reduced presentations.

This shows that even exact carry data obeying these split restrictions, partial third divisibility and arbitrary fixed precision at the witnesses do not force overlap or bounded base orders. It cannot disprove a theorem using $H=C^u$.

### Choosing local data

Increase $K$ beyond all three labels. Choose arbitrarily large primes $l=p,q$ with a unit $\lambda^u=2\bmod l^N$. Indeed infinitely many primes divide values of $z^u-2$: taking $z$ a multiple of 4 and all primes in any finite list gives an odd factor greater than one outside the list. Lift a simple root at a new prime larger than $u$ one digit at a time. Prescribe modulo $l^N$, with $R=rsu$,
$$
 A=t^{su},\qquad B=t^{ru},\qquad C=\lambda t^{rs}.
$$
This gives $X=Y=t^R$, $C^u=2t^R$ locally. Choose $t$ separately at each prime to give all orders greater than $K$ and to avoid $D=\pm XY,\pm XH,\pm YH$ modulo that prime at every node. These exclusions are finitely many nonzero polynomial tests in $t$ of bounded degrees. For $D$ the two monomial degrees can agree only when $i/r+j/s+k/u=2$. The forbidden coefficient equality would then give $2^k=(\pm1)^u$ or $(\pm2)^u$ modulo $l$, excluded at sufficiently large primes since $0<k<u$. The degree bound on the total number of roots proves the choice.

Choose a prime $C$ with the prescribed residues and $C\equiv1\pmod8$, larger than $4M$ for $M=p^2q^2$. Then choose an arbitrarily large prime $A$ with its prescribed residues and $A\equiv1\pmod{4C^u}$. Here and below we use CRT and [Dirichlet's theorem on primes in progressions](https://arxiv.org/abs/0808.1408).

### Prescribing the first coordinate

We claim that for all sufficiently large such $A$ a unit $w\bmod X$ can be chosen with
$$
 x_{ijk}=A^i\big(C^k w^{s-j}\bmod A^{r-i}\big)
 \equiv p\pmod{p^2},\qquad x_{ijk}\equiv X-q\pmod{q^2}
$$
simultaneously, using least nonnegative residues. The desired residue $x_*$ modulo $M$ and $X\bmod M$ are fixed.

Here is a proof of the needed distribution statement. Let $z$ range uniformly modulo $A^{r-1}$. For fixed $M,r,s$ the vector of fractional parts
$$
 \left(\left\{M^{v-1}z^v/A^d\right\}\right)_{1\le v<s,\ 1\le d<r}
$$
becomes uniform on the unit torus as the prime $A$ grows. For a fixed nonzero integer frequency array take the largest denominator depth $D_*$ with a nonzero frequency. The phase has denominator $A^{D_*}$ and numerator a polynomial $F$ whose reduction modulo $A$ is nonconstant for all sufficiently large $A$, since the top-depth monomials have distinct positive degrees. For $D_*\ge2$ sum first over shifts by $jA^{D_*-1}$, $0\le j<A$. The normalized inner sum vanishes unless $F'$ vanishes modulo $A$, giving a bound $(s-2)/A$ by root counting. For $D_*=1$ the linear case vanishes. For higher degree square the absolute normalized sum and average the sums of the differences $F(z+h)-F(z)$ over shifts $h$. Apart from $h=0$ these have degree one less. Induction gives a uniform bound tending to zero at every fixed degree, since the squared bound is at most $1/A$ plus the preceding bound. Hence all nonconstant Fourier averages vanish in the limit. By uniform approximation of continuous periodic functions by trigonometric polynomials, every fixed open box has positive limiting lower frequency (use a nonnegative continuous bump inside it). This suffices, and discarding multiples of $A$ costs only $1/A$.

Take $w=Mz$. For $v=s-j,d=r-i$, writing $\alpha$ for the corresponding fractional part, the first coordinate reduces modulo $M$ to
$$
 -X\lfloor M\{C^k\alpha\}\rfloor .
$$
Indeed reduction modulo $A^d$ subtracts $A^d\lfloor C^k w^v/A^d\rfloor$ before multiplication by $A^i$. Choose $b\in[0,M-1]$ integral with $-Xb\equiv x_*\pmod M$. The interval $(b/M,(b+1)/M)$ contains a point $j/(C-1)$ fixed modulo one by multiplication by $C$. A small open interval around that point stays in the same interval for all the finitely many iterates $C^k$. Use that interval in every coordinate of the box. This proves the simultaneous prescription.

### Completing the two-power control

Choose a prime $B>2X^2 C^u$ with the prescribed residues at $p,q$, $B\equiv1\pmod4$, $B\equiv w^{-1}\pmod X$, and $B^s\equiv-1\pmod{C^u}$. The last class exists by taking $-1$ for odd $s$ or an element of order eight for $s=4$. The height conditions now follow.

Set $x=x_{ijk}$ and $y=(xY-D)/X$. Then $0<x<X$, $xY\equiv D\pmod X$, $B^j\mid y$ and $C^k\mid x+y$ since $X(x+y)=xH-D$. Moreover $D<Y/2$, so $y>Y/(2X)>X$ and $Y-y>X$. These are the positive complementary candidates by uniqueness. The contents divide $D$ and are units at $p,q$. Thus $x$ and $X-x$ retain their specified depths after normalization, and the second entries remain nonunit. If the opposite row had any zero at the same prime, the excluded two-position determinant test would apply. Finally along any axis increase by $d$, the first entries modulo $p^2$ on the upper sign and $q^2$ on the lower sign give
$$
 k_+X\equiv(d-1)p\pmod{p^2},\qquad k_-X\equiv(d-1)q\pmod{q^2}.
$$
Since $d$ is a base power with exponent below its order at either prime, the respective carries have depth exactly one.

## Remaining gap

[Finite replay](../scripts/verify_bounded_covers.py) uses smaller CRT variants with possibly composite bases and checks the specified depths only. It checks actual normalized valuations and every adjacent carry, without using the distribution result. The [previous one-prime control](../proofs/NeighborCarries.md#an-unbounded-relaxed-grid-with-failure-everywhere) used a fixed pair of positions forbidden by the genuine equality already modulo its one prime. Here the split survives the equality at both witnesses to any prescribed finite precision in the written construction.

For genuine inputs the alternative forces a bounded-order prime when the split can be excluded, for example by ruling out all the required carry classes. A persistent split has not been excluded using the exact third power. Neither unconditional bounded order for a general two-prime cover nor impossibility of bounded covers is proved. Moreover failure of the [three-power descent](../research/results/lattices.md#forcing-a-three-power-lattice-neighbor) need not give a bounded cover at all.
