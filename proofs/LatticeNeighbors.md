# Nearest fractions with three base divisibilities

[Proved criterion](../research/results/lattices.md#nearest-fractions-with-three-base-divisibilities) · [Open descent](../research/results/lattices.md#forcing-a-three-power-lattice-neighbor) · [Lean inequalities](../lean/LatticeNeighbors.lean) · [Exact replay](../scripts/verify_lattice_neighbors.py)

## The two candidates

Start with a hypothetical least-height primitive positive $X=A^r,Y=B^s,H=C^u=X+Y$ in nonunit powers with independent reduced labels (4 or odd primes). All calculations use the actual integer third root and work without minimality. No ordering of the summands is assumed. Fix
$$
 1\le i<r,\quad 1\le j<s,\quad 1\le k<u,\qquad
 (a,b,c)=(A^i,B^j,C^k),\quad (P,Q,R)=(A^{r-i},B^{s-j},C^{u-k}).
$$
Thus $aP+bQ=cR$. Distinct whole terms are coprime in pairs and each residual integer exceeds one and has the full prime support of its own base.

The lattice $a\mid x,b\mid y,c\mid x+y$ has index $abc$: after the first two conditions the sum still maps onto residues modulo $c$. Write $h=x+y$. The determinant $xY-yX=xH-hX$ is divisible by $ab$ and by $c$, hence by $abc$. Its kernel consists of integral multiples of $(X,Y)$ by primitivity. For sign $e=+1$ (above $X/H$) or $-1$ (below), set
$$
 l_e\equiv-e bP^{-1}\pmod R,\quad 0<l_e<R,\qquad
 m_e=\frac{l_e P+e b}{R},\qquad n_e=\frac{l_e Q-e a}{R}.
$$
The residue is a unit and the second numerator is divisible by $R$ since $aP+bQ=cR$ and $b$ is invertible modulo $R$. Suppressing subscripts, put
$$
 (x,y,h)=(am,bn,cl).
$$
Then $x+y=h$ and
$$
 mQ-nP=e c,\qquad mR-lP=e b,\qquad lQ-nR=e a.                 \tag{1}
$$
In particular the determinant is exactly $eabc$. This proves attainment of the spacing. The seed and this point form a lattice basis. Each sign has exactly one candidate in $0<h<H$ by the kernel description. Since $l_++l_-=R$, the two rows sum to $(X,Y,H)$ even before checking positivity.

**Exact sizes.** We have
$$
 x=\frac{hX+eabc}{H},\qquad y=\frac{hY-eabc}{H},\qquad
 \frac{x}{h}-\frac XH=\frac{eabc}{hH}.
$$
The upper row is positive exactly for $l_+Y>ab$, and the lower exactly for $l_-X>ab$. Equality in either test is impossible since (1) gives $\gcd(m,P)=\gcd(n,Q)=\gcd(l,R)=1$. A failed row therefore has a negative coordinate. The two displayed tests decide whether zero, one or both sides occur.

**Nearest fractions.** A point on the same side has determinant $deabc$ with $d\ge1$, so is $d$ times the candidate plus $v(X,Y)$ for integral $v$. Its height $h'=dh+vH$ in $(0,H)$ forces $v\le0$. The absolute error $dabc/(h'H)$ is at least the candidate's, with equality just for $v=0$. If the candidate fails positivity then the fraction is already outside $(0,1)$ in that direction and there is no positive point on that side. Otherwise the nearest **fraction** is unique, with exactly the multiples $1\le d\le\lfloor(H-1)/h\rfloor$ representing it. Only $d=1$ has the prescribed determinant. When both sides exist the width between them is $abc/(h_+h_-)$ by complementation.

## When both neighbors exist

There is a criterion involving just the two residual summands and the third divisor:
$$
 \boxed{\text{Both positive}\quad\Longleftrightarrow\quad
 c\notin Q\mathbb Z_{>0}+P\mathbb Z_{>0}.}
$$
Indeed both positive means the upper row has $0<m<P,0<n<Q$. Let $M,N$ be the least positive residues of $c/Q$ modulo $P$ and $-c/P$ modulo $Q$. They are nonzero. Write
$$
 c=MQ-NP+tPQ
$$
by coprimality. Since $c>0$ and $MQ-NP<PQ$, $t\ge0$. If $t=0$, $aM+bN$ is divisible by $c$ (multiply by $Q$ and use $aP+bQ=cR$), and it lies strictly between zero and $H$. This gives the upper row and its positive complement. Conversely both positive require $m=M,n=N$, hence $t=0$. For $t\ge1$ use $c=MQ+(tQ-N)P$. For $t=0$ a positive representation would require a coefficient of $Q$ congruent to $M$ modulo $P$, thus at least $M$, impossible.

In particular $c<P+Q$ suffices. This holds whenever $k/u\le\min(1-i/r,1-j/s)$ by strict subadditivity of the power $k/u$ on positive arguments. It always holds at $(1,1,1)$. Also if neither side is positive, adding $l_+<ab/Y$ and $l_-<ab/X$ gives $c>PQ$. These are size tests only.

## Exactly what survives

Fix a positive row. Write $g=\gcd(x,y)=\gcd(x,y,h)$ and
$$
 g_a=\gcd(n,l),\quad g_b=\gcd(m,l),\quad g_c=\gcd(m,n).
$$
Equation (1) gives $g_a\mid a,g_b\mid b,g_c\mid c$. Conversely $g\mid abc$ by the determinant. At a prime on $a$, the entries $b,c$ are units, so the depth of $g$ is the minimum of the depths in $n,l$ because $x=h-y$. Similarly at the other two supports. Hence $g=g_ag_bg_c$ and $g_a=\gcd(g,a)$, cyclically. The contents of the complementary rows are coprime since any shared prime divides $X,Y$. In particular at least one row keeps each prime's full selected depth when both are positive.

For the normalized row $(U,V,W)=(x,y,h)/g$ define
$$
 (d_A,d_B,d_C)=(a/g_a,b/g_b,c/g_c),\qquad
 (f_A,f_B,f_C)=\left(\frac{m}{g_bg_c},\frac{n}{g_ag_c},\frac{l}{g_ag_b}\right).
$$
These are positive integers and
$$
 U=d_A f_A,\quad V=d_B f_B,\quad W=d_C f_C,\qquad
 (d_A,d_B,d_C)=(\gcd(U,X),\gcd(V,Y),\gcd(W,H)).
$$
Indeed $m$ is a unit on $P$ and therefore on all of $A$, by strict depth. Thus $\gcd(f_A,X)=1$, and likewise in the other positions. At $p\mid A$ the depth in $U$ is exactly $i v_p(A)-v_p(g_a)$. A cofactor prime may come from another old base only if its selected depth there was entirely canceled, by coprimality of the normalized row. No coprimality with all old bases is assumed.

This also gives the normalized determinant and the new residuals:
$$
 |UY-VX|=d_A d_B d_C,\qquad
 (X/d_A,Y/d_B,H/d_C)=(P g_a,Q g_b,R g_c).
$$
Equation (1) still holds with $(m,n,l)$ replaced by the $f$'s, the residuals by these new residuals and $(a,b,c)$ by the $d$'s, by cancellation. In particular if all three cofactors are one, the residuals satisfy $Q g_b-P g_a=e d_C$, $R g_c-P g_a=e d_B$, $Q g_b-R g_c=e d_A$. A second additive triple of divisors is not automatic.

## Exact descent criterion and inverse test

Put $\nu(t)=\gcd_{p\mid t}v_p(t)$ for $t>1$ and $\nu(1)=0$. For a fixed presentation there is a smaller primitive three-power equality by this construction **if and only if** at some allowed depth triple on either side with positive entries,
$$
 \boxed{\min_{I=A,B,C}\gcd(\nu(d_I),\nu(f_I))\ge3.}           \tag{2}
$$
Indeed the two factors within each term are coprime. Both must be powers of one common exponent within that position, with a unit factor permitted but two units rejected. The exponent can differ between positions and can always be reduced to 4 or an odd prime. For retention of the original labels, each product must exceed one and both multiplicities must be divisible by its own label. This includes hidden powers. For all presentations take the union over reduced divisors of $\nu(X),\nu(Y),\nu(H)$ and their corresponding roots.

Thus any cofactor with a prime of depth one or two obstructs that row. Even when all depths are large the gcd within the position must pass (2). Equivalently for a candidate exponent $v$, all depths on $A$ must satisfy $v_p(g_a)\equiv i v_p(A)\pmod v$ and every prime depth in $m/(g_bg_c)$ must be divisible by $v$, with the nonunit check. The other two conditions use $n,l$ separately. Success gives $W=h/g<H$ without a minimality argument.

**Inverse criterion across all depths.** For any proposed primitive positive $U+V=W<H$ in this orientation compute the three diagonal gcds $d_I$ above. For each position let $a_0,b_0,c_0$ respectively be the *least* allowed base power divisible by its diagonal gcd (including the root as the first choice when the gcd is one). If any is absent the target is unreachable. Otherwise the target is a normalized neighbor for some depths exactly when
$$
 |UY-VX|=d_A d_B d_C,\qquad
 W\frac{a_0 b_0 c_0}{d_A d_B d_C}<H .                       \tag{3}
$$
Necessity follows from the normalized determinant and the content formula since all larger selections increase the lift. Conversely multiply $(U,V,W)$ by $a_0b_0c_0/(d_A d_B d_C)$. It lies in the required lattice, has height below $H$, and has determinant of absolute value $a_0b_0c_0$, so is the unique candidate of its sign. The same test works for any specified larger depths with the corresponding product. Exchange the two target summands to test the other matching. In particular **one extra prime or one extra valuation in the determinant beyond the three diagonal gcds precludes every lift**. Their product always divides the determinant by the three expressions for it and disjoint supports.

For example if all three bases are squarefree and all depths at most two, (2) forces all $d_I=1$. Thus across these depths a successful target must already be an ordinary determinant-one neighbor, and by (3) must occur at the root depths with $ABC\,W<H$. At most one such target can occur since the ordinary complementary heights sum to $H$ and $ABC>2$. The same obstruction holds at **all** strict depths for retaining original labels on squarefree bases. With general bases and labels the exact tests are (2) and (3).

## Scope

This construction uses all three moduli at once. The [one-modulus split](../proofs/EuclideanSplits.md#exact-test) has no content to remove. The [Laurent identity classification](../Results.md#unit-solutions-in-the-group-generated-by-the-three-bases) does not classify these inverse residues at a point. The [simultaneous determinant estimate](../proofs/SimultaneousBinomial.md#decision) concerns a different approximation problem, and [formal third-base controls](../proofs/CubicProfiles.md) supply no integer residual $R$ here.

[Lean](../lean/LatticeNeighbors.lean) checks the three cleared minors, the nearest-height inequality with equality case and the obstruction to a positive representation from the congruence. [Replay](../scripts/verify_lattice_neighbors.py) checks the lattice statements on generalized proper divisors with full support left in each residual, allowing smaller exponents. For instance $9+16=25$ at $(3,4,5)$ has rows $(6,4,10)$ and $(3,12,15)$, normalizing to $(3,2,5)$ and $(1,4,5)$. For $4+121=125$ at $(2,11,25)$ the lower row is $(-2,77,75)$. For $32+49=81$ at $(16,7,27)$ the rows are $(48,-21,27)$ and $(-16,70,54)$. These examples illustrate cancellation and failed positivity. Each uses at least one square label outside the question.

No argument forces (2) at any depth of an unrestricted three-power input. Proving that such a neighbor must exist for every hypothetical least-height input would settle Beal by descent. The arithmetic gap is to force simultaneous compatible prime multiplicities in the surviving factors and all three new cofactors at one positive row, or to prove that their simultaneous failure is impossible.
