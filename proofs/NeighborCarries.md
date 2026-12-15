# Carries across complementary lattice neighbors

[Grid theorem](../research/results/lattices.md#carries-across-complementary-lattice-neighbors) · [Relaxed controls](../research/results/lattices.md#two-power-grids-with-simultaneous-neighbor-failure) · [Open forcing question](../research/results/lattices.md#forcing-a-three-power-lattice-neighbor) · [Lean](../lean/NeighborCarries.lean) · [Replay](../scripts/verify_neighbor_carries.py)

## One grid for all presentations

Suppose a least-height primitive positive $O=(X,Y,H)=(A^r,B^s,C^u)$ exists with $X+Y=H$, nonunit bases and independent reduced labels (4 or odd primes). No minimality is used in the arithmetic.

For each term $Z=z^m$, take $m$ to be the gcd of its positive prime multiplicities. Use the sorted union of the divisors $z^{jm/e}$ for reduced $e\mid m$, $1\le j<e$. Each axis is a divisibility chain, and independent choices give exactly the full grid, including hidden powers. For each node $(a,b,c)$ set $D=abc$. The node is recoverable from $D$ by gcds with the three terms. The coordinatewise minimum corresponds to the gcd of the products. Each residual $X/a,Y/b,H/c$ still contains its term's entire prime support.

Use the [unique signed candidates](../proofs/LatticeNeighbors.md#the-two-candidates) $V_e(D)=(x,y,h)$ with $x+y=h$, $0<h<H$, $xY-yX=eD$ for $e=\pm1$. The rows add to $O$. The argument includes negative summands until a positivity test is made.

## Exact carry and content

Choose the ordinary determinant-one row $W=(w_1,w_2,w_3)$ with $w_1Y-w_2X=1$, $w_3=w_1+w_2$ in $(0,H)$ by Bézout and a seed shift. Set $\theta=w_3/H$. Then
$$
 V_e(D)=N W-K O,\qquad N=eD,\quad K=\lfloor N\theta\rfloor,\quad
 g=\gcd(x,y)=\gcd(D,K).
$$
The determinant and height give the first identity by uniqueness since $\gcd(w_3,H)=1$ and $H\nmid D$ ($\gcd(H,D)=c<H$). The first two coordinates of $W,O$ form a unimodular basis, giving the content identity. Complementary contents are coprime since the seed is primitive.

For any increase $D\to dD$ in the grid, including jumps between presentations,
$$
 V_e(dD)=dV_e(D)-q_e O,\qquad q_e=\lfloor dh/H\rfloor,\qquad
 q_++q_-=d-1 .
$$
Indeed the new floor is $dK+q_e$, and neither height remainder is zero. Successive multipliers $d,f$ with carries $q,q'$ have combined carry $fq+q'$, independent of the path for fixed endpoints. Positivity is downward closed on each sign because the carries are nonnegative. Writing $g'$ for the next content gives
$$
 g'=\gcd(dD,dK+q_e),\quad
 \gcd(g,g')=\gcd(g,q_e),\quad \gcd(d,g')=\gcd(d,q_e).
$$
In particular a zero carry scales the content by $d$ and repeats the primitive row exactly. A positive carry changes that row since the determinant with the old row is nonzero.

More generally the primitive rows $U=V_e(D)/g$ are identical exactly when the fractions $K/N$ agree, since the unimodular coordinates are proportional and both heights are positive. Equal rows must have the same sign by the seed determinant. They then agree also at the meet: the reduced denominator divides $D_* =\gcd(D,D')$, and the old height remainder divided by $D/D_*$ lies strictly between zero and $H$. Hence the corresponding integer at the meet is its floor. Both paths up from the meet have zero total carry and therefore zero carries throughout. Consequently each distinct positive primitive row has **one least node** across all presentations. Testing only the positive rows with no zero-carry immediate predecessor on their sign tests every distinct output exactly once.

## What can propagate

Write $Z_i$ for a seed entry and $a_i$ for the selected divisor there. For a positive primitive output $U$ the [surviving divisor and cofactor](../proofs/LatticeNeighbors.md#exactly-what-survives) are
$$
 d_i=\gcd(U_i,Z_i)=a_i/\gcd(a_i,g),\qquad f_i=U_i/d_i,\qquad \gcd(f_i,Z_i)=1.
$$
At a prime $p\mid Z_i$ the surviving depth is $v_p(a_i)-v_p(g)$. In the next row replace these by the new selected depth and $\min(v_p(dD),v_p(dK+q_e))$ for the loss. At most one sign loses depth there at a node. If $p$ is on another seed term it can enter $f_i$ only when the selected depth on that term is entirely canceled.

There is an exact restriction even between incomparable nodes or opposite signs. For two primitive rows with floor data $(N,K,g),(N',K',g')$ put
$$
 \Delta=|KN'-NK'|/(gg').
$$
This is the absolute determinant in **any** two positions since the third is the sum of the first two. For every position
$$
 \gcd(U_i,U'_i)=\gcd(U_i,\Delta)=\gcd(U'_i,\Delta).
$$
Reduce that determinant modulo $U_i$ and use coprimality within the first row, then exchange rows. For a same-sign increase $\Delta=Dq_e/(gg')$. Thus for a prime off $XYH$, the shared depth in the same position is exactly $\min(v_p(U_i),v_p(q_e))$ with $v_p(0)=\infty$. In particular any such prime at least $d$ is lost there on a positive carry. Conversely a **new** prime off the seed occurs to exact depth $j>0$ in the next position precisely when $dV_e(D)_i-q_e Z_i$ vanishes modulo $p^j$ but not $p^{j+1}$ and the old entry is a unit there. Neither losing a shallow prime nor keeping a selected divisor certifies a power.

At one least node on one sign, success still requires
$$
 \gcd(\nu(d_i),\nu(f_i))\ge3\quad\text{for every }i,
$$
where $\nu$ is the gcd of positive prime multiplicities, with $\nu(1)=0$. A different exponent may be chosen in each position. This is exact by unique factorization. Failure may use units, a depth one or two, or incompatible higher depths. Mixed successes across nodes or signs do not suffice.

## Restrictions on one prime spoiling the grid

Call a prime a witness on a positive row if some **normalized** entry has depth one or two there. The next restrictions concern a single prime witnessing failure on every positive row. They do not assume that all failures have such a witness.

First take $p\nmid XYH$. At any node with both signs positive, if $p$ witnesses both, each row has exactly one zero position modulo $p$ and they differ by complementation. The content is a unit there. The two specified positions determine the entire raw upper row modulo $p$: one coordinate is zero, another equals the corresponding seed coordinate. Taking the determinant gives
$$
 D\in\{\pm XY,\pm XH,\pm YH\}\pmod p.
$$
In particular **no fixed ordered pair of zero positions** can work even on the root node and its three single-axis increases to depths $(2,1,1),(1,2,1),(1,1,2)$. All four nodes have both signs positive by the [residual size bound](../proofs/LatticeNeighbors.md#when-both-neighbors-exist), including labels 3 and 4. A fixed pair makes all four products equal modulo $p$, forcing $A=B=C=1$ there, contrary to $A^r+B^s=C^u$. This holds for every reduced presentation.

There is a further restriction allowing the positions to vary. If some presentation has all labels at least 17, a common witness on the entire grid must be off $XYH$. Indeed use depth three at the term supporting a proposed seed prime and depth one elsewhere. Both signs are positive and at least one retains depth at least three, so its other entries are units there. Now **any common witness $p>7$ must satisfy**
$$
 p\mid X^2+XY+Y^2,\qquad A^6=B^6=C^6=1\pmod p .
$$
To see this, all nodes in $[1,7]^3$ have both signs positive since $14/17<1$. Each axis takes at most six product residues, so each base has order at most six. The box therefore covers the subgroup generated by the bases. Adjoining $-1$ still leaves this subgroup inside the displayed six signed products. Its even order is 2, 4 or 6. Both $t=X/Y$ and $1+t$ belong to it. Order dividing four is impossible: $t=-1$ is excluded, $t=1$ would give $2^4=1$, and $t^2=-1$ gives $(1+t)^4=-4$, impossible for $p>7$. For order dividing six, $t=1$ would give $2^6=1$ and order six gives $(1+t)^2=3t$, hence $(1+t)^6=-27$. Only order three remains. The six products then are distinct (divide by $Y^2$ and use $1+t=-t^2$), so each residue fixes the ordered pair. This leaves a necessary pattern, without showing that its carries or exact depths occur. The argument uses the small box only, not an order-size estimate.

## An unbounded relaxed grid with failure everywhere

Keep the first two powers and exact primitive addition. **Replace the third power by a divisor $C^u\mid H$** and keep $c=C^k$ at every strict depth. For every independent reduced $r,s,u$ the following construction makes all rows positive and all normalized entries nonunit. One prime blocks both signs at every node, even though the upper first entry is always a cube after normalization.

Choose a prime $p>\max(r,s,u)$, put $w=(1+p^2)^3$, and take a prime $C\equiv1\pmod{8p^2}$. Choose arbitrarily large primes
$$
 A\equiv1\pmod{4wC^u},\quad A\equiv1+p\pmod{p^2},\qquad A>2C^u w^s .
$$
With $X=A^r$, choose a prime $B>X$ satisfying
$$
 B\equiv w^{-1}\pmod X,\quad B\equiv1\pmod{4w},\quad
 B\equiv1+p\pmod{p^2},\qquad B^s\equiv-1\pmod{C^u}.
$$
The last residue is $-1$ for odd $s$ and an element of order eight for $s=4$ by cyclicity. CRT and [Dirichlet's theorem](https://arxiv.org/abs/0808.1408) apply to these reduced classes. Thus $Y=B^s$ gives $C^u\mid H=X+Y$ but $H\equiv2\pmod4$, so the entire height has maximal exponent one. The three selected powers $X,Y,C^u$ have prime bases. For a fourth power there is no extra reduced presentation, and likewise for an odd prime exponent.

At every depth write $a=A^i,b=B^j,c=C^k,P=A^{r-i},v=s-j$. The upper row is
$$
 x=acw^v,\qquad y=ac B^j\frac{(wB)^v-1}{X}.
$$
Indeed $X\mid(wB)^v-1$, $c$ divides both entries, and $xY-yX=abc$. Also $x<X/2$ and $0<y<xY/X<Y/2$, so the complement is positive. Its height and the upper height are in the required strip, proving these are the actual candidates. The carry rule applies unchanged since $H/c$ is divisible by $C$ and the seed is primitive.

The upper content is $ac$ since $w$ is coprime to $B$ and $(wB)^v-1$. Its first primitive entry is $w^v$, and the second has $p$-depth exactly one: $wB\equiv1+p\pmod{p^2}$ and $0<v<p$. The lower content divides $b$ by coprimality of the two contents and the determinant. It is one since $0<X-x<B$. Its first entry is $a(P-cw^v)$, of $p$-depth exactly one since $P-cw^v\equiv(r-i)p\pmod{p^2}$. All entries after division exceed one. Increases by one in $i,k$ have zero upper carry and maximal lower carry. Increasing $j$ shrinks $x$ by a factor $w$, so the upper carry is positive and below $B/2$, giving a positive lower carry too. This covers nontrivial transitions in all three directions.

The fixed pattern exposes where the missing third equality was used. Here $A,B,C\equiv1\pmod p$ but $H\equiv2\pmod p$. The controls refute forcing by these carries and partial divisibilities alone. They do not refute forcing with $H=C^u$.

## Scope and checks

[Lean](../lean/NeighborCarries.lean) checks carry complementation and composition, the determinant in the unimodular basis and the final field contradiction for fixed positions. [Replay](../scripts/verify_neighbor_carries.py) tests generalized divisor grids, small residue fields and finite relaxed constructions. The finite construction allows composite $A,B$ satisfying the same congruences and requires $B$ coprime to $w$ and every $P-cw^v$ in place of primality. It tests the displayed grid only. The written family uses primes.

For the genuine input neither the shared-prime restrictions nor the transition formulas exclude changing witnesses, units or incompatible multiplicities across all distinct rows. Forcing one simultaneous success remains [open](../research/results/lattices.md#forcing-a-three-power-lattice-neighbor). The missing implication must exploit the actual third equality beyond the fixed-position obstruction.
