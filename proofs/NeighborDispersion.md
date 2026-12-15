# Dispersion of primitive lattice neighbors

[Record](../research/results/lattices.md#dispersion-of-normalized-lattice-neighbors) · [Inverse criterion](../proofs/LatticeNeighbors.md#exact-descent-criterion-and-inverse-test) · [Meets and carries](../proofs/NeighborCarries.md#exact-carry-and-content) · [Earlier normalization question](../proofs/MinimumCovers.md#the-genuine-grid) · [Replay](../scripts/verify_neighbor_dispersion.py)

Take any primitive positive $X=A^r,Y=B^s,H=C^u=X+Y$ in nonunit integer bases with independent reduced labels (4 or odd primes). Order the summands so $X<Y$, swapping $r,s$ and reversing the sign if necessary. Both conclusions hold **on each sign separately**. No minimality, balance, common growth rate or absence of hidden powers is assumed.

Write $I=\lfloor r/2\rfloor,J=\lfloor s/2\rfloor,K=\lfloor u/2\rfloor$. In the box $[1,I]\times[1,J]\times[1,K]$ both candidates are positive by [the residual size test](../proofs/LatticeNeighbors.md#when-both-neighbors-exist). One output occupies at most
$$
 1-\frac43\left(\frac12-\frac7{2m}\right)_+^3,
 \qquad m=\min(r,s,u),
$$
of the box, hence at most $5/6+O(1/m)$. Here $t_+=\max(t,0)$. Moreover there are at least $(m/1344)^2$ distinct ordered primitive outputs on each sign. The constants are sufficient bounds only.

## Counting a fixed target

Fix positive coprime $U,V$ with $W=U+V<H$. Then $d=|UY-VX|>0$ by primitivity and height. Use the sign of $UY-VX$ only. At a strict node $(a,b,c)=(A^i,B^j,C^k)$ put $D=abc$. By the inverse criterion require
$$
 d=d_1d_2d_3,\quad(d_1,d_2,d_3)=(\gcd(U,X),\gcd(V,Y),\gcd(W,H)).
$$
Otherwise the count is zero. Let $(i_0,j_0,k_0)$ select the first powers divisible by the respective $d_l$, returning zero if any is unavailable. The exact count in a rectangle starting at depth one is
$$
 \sum_{i\ge i_0,j\ge j_0,k\ge k_0}^{\text{within rectangle}}
 [A^iB^jC^k W<dH].
$$
Indeed the raw row is $(D/d)(U,V,W)$ by its determinant, and these conditions suffice by uniqueness in the height strip. This includes the full strict grid, even where the opposite sign fails positivity. In a nonempty set of occurrences the least node is their coordinatewise meet. For raw height $h_0$ there, the log span from the meet is exactly cut off by
$$
 (i-i_0)\log A+(j-j_0)\log B+(k-k_0)\log C<\log(H/h_0).
$$
The same description applies on increasing subchains using their own first admissible powers. For hidden presentations of a term $z^l$ with maximal exponent $l$ (gcd of prime multiplicities), take the sorted union of $z^{fl/e}$ for reduced $e\mid l$, $1\le f<e$. The count on the product of these chains uses the same product test once per node. The proportion bound below concerns each presentation separately. The union retains at least the largest individual distinct-count lower bound.

## A missing corner

At the meet the three positive raw entries are multiples of $a_0,b_0,c_0$, respectively. In particular $h_0\ge\max(c_0,a_0+b_0)$. Throughout the two-positive box the complementary row is positive, so the raw first entry is strictly below $X$. Scaling the meet's first entry, at least $a_0$, gives
$$
 A^i B^{j-j_0} C^{k-k_0}<X.
$$
The second entry similarly gives $A^{i-i_0} B^j C^{k-k_0}<Y$. Write $\lambda=\log_H X,\ \mu=\log_H Y$. Already at fixed $i$ the offsets $v=j-j_0,w=k-k_0$ satisfy
$$
 \mu v/s+w/u<\lambda(1-i/r).
$$
Thus at this depth the count is at most
$\min(J,\lceil s\lambda(1-i/r)/\mu\rceil)\min(K,\lceil u\lambda(1-i/r)\rceil)$.
A very small summand tightens the restriction.

Since $\lambda\le\mu\le1$, every occurrence maps injectively to
$1\le i\le I,0\le v<J,0\le w<K$ with $i/r+v/s+w/u<1$.
Put $R=I/r+(J-1)/s+(K-1)/u-1$. For $R>0$ the omitted corner contains at least $rsu R^3/6$ nodes. In fact round each coordinate of the nonnegative real simplex $x+y+z\le R$ down in steps $1/r,1/s,1/u$ to obtain deficits from $(I,J-1,K-1)$. Each cell has volume at most $1/(rsu)$ and all indices fit since $R$ is strictly below each of the three top fractions. Divide by $IJK\le rsu/8$ and use $R\ge1/2-7/(2m)$. This proves the stated gap, including the trivial bound when the corner is empty.

## Quadratically many outputs

We count first occurrences on a subgrid. Assume $m\ge64$, and take
$$
 n=\left\lfloor\min(s,u,r\mu/\lambda)\right\rfloor\ge m.
$$
Keep every $i$, and take $j,k$ starting at one with strides $\lceil s/n\rceil,\lceil u/n\rceil$ within the box. Write $\alpha,\beta,\gamma$ for the three increments in $\log_H D$. Then
$$
 \alpha=\lambda/r\le\mu/n,\qquad
 63/(64n)\le\mu/n\le\beta,\gamma\le2/n,
$$
since $Y>H/2$ and $H\ge2^u$. On the face $i=1$ mark nodes with $(j-1)/s,(k-1)/u\le1/16$. Each of these two axes has at least $1+\lfloor n/32\rfloor$ marked levels by the stride bound. Their depth fractions are at most $5/64$.

For each output meeting the marks its least subgrid node is itself marked. Put $T=\log_H(H/h_0)>0$ there. We have $T\le\lambda$. Indeed $x_0=(h_0 X\pm a_0 b_0 c_0)/H\ge a_0$ and $b_0 c_0/H\le H^{-27/32}<1/2$, giving $h_0 X/H\ge a_0/2\ge1$. The number of its marks is at most $(1+64nT/63)^2$ by the exact span.

* If $nT<40$, assign the marks to their own output, at most $42^2$ marks.
* Otherwise choose independently positive subgrid offsets on the second and third axes whose log increments $b,c$ each lie in $[3T/10,2T/5]$. There are at least $nT/40$ choices on each axis, since an interval of length $T/10$ contains at least $\lfloor nT/20\rfloor$ multiples of either step. They fit because $5/64+(2/5)/\mu<1/2$. Increase the first depth from one by $l=\lceil(T-b-c)/\alpha\rceil$. This is positive and fits since $(1+l)/r\le2/r+2T/(5\lambda)<1/2$.

Each resulting node has total log increment in $[T,T+\alpha)$. It has lost the old output, yet **all three immediate predecessors still have it**. Each step is at least $\alpha$, and each predecessor remains above or at the meet. Consequently the new node is the least subgrid occurrence of its own output. If its meet were smaller, a predecessor between them would have that same output by the inverse criterion. Distinct such nodes therefore give distinct outputs, even across different old outputs, since the predecessors uniquely identify the old output. None is a small-case assigned output since its first depth exceeds one.

Thus in the second case at least $(nT/40)^2$ distinct new outputs account for at most $(1+64nT/63)^2$ marks, fewer than $42^2$ marks per new output on average. Summing both cases gives at least $(n/1344)^2$ outputs. For $m<64$ one output already proves the weaker stated bound in $m$. If the second and third labels are much larger than the first, the refined $n$ depends on the actual log ratio, with no assumed relation between the labels.

## Scope

Run `python3 -B scripts/verify_neighbor_dispersion.py` for arithmetic controls. The written argument is uniform and has no new Lean formalization. Distinctness supplies no simultaneous multiplicity test on a single row. [Forcing a smaller three-power neighbor](../research/results/lattices.md#forcing-a-three-power-lattice-neighbor) remains open.
