# Large prime coordinates on Wronskian layers

[Reduction record](../research/results/polynomials.md#large-prime-lifts-on-wronskian-layers) · [Open estimate](../research/results/polynomials.md#uniform-integer-derivative-ratio) · [Lean checks](../lean/WronskianLifts.lean)

## Setting and result

Take any hypothetical least-height primitive positive $X=A^r,Y=B^s,H=C^u=X+Y$ with independent reduced labels (4 or odd primes). No minimality is used. The three nonunit terms $N_i=X,Y,H$ have disjoint prime supports. Use the [full derivative lattice](../proofs/PowerWronskian.md#the-full-lattice-and-its-zero-wronskian-sublattice). Put $R_i=\operatorname{rad}(N_i)$, $R=R_1R_2R_3$, $L=\log_2 H$, and $m_p=v_p(XYH)$. For prime coordinates $\psi_p$ put
$$
 z_i=\sum_{p\mid N_i}m_p\psi_p/p,\quad S_i=\sum_{p\mid N_i}m_p/p,
 \qquad Xz_1+Yz_2=Hz_3,\qquad W=XY(z_2-z_1).
$$
Use the sup norm. Let $M$ minimize it for integral additive coordinates with $W\ne0$. Here $\Delta$ is the **least positive integral Wronskian value attained**, distinct from the [base tangent spread](../proofs/TangentSpread.md). With
$$
 c_i=\gcd_{p\mid N_i}(N_i m_p/p),\qquad
 \Delta=\frac{\gcd(Hc_1c_2,Yc_1c_3,Xc_2c_3)}{\gcd(c_1,c_2,c_3)},\qquad
 \nu=R\Delta/(XYH),
$$
the full lattice result gives $W\in\Delta\mathbb Z$ with every layer attained and $\nu$ a positive integer. The real minimum at $W=\Delta$ is
$$
 M_*=\frac{H\nu}{R\sigma},\quad
 \sigma=\min\{S_1+S_2,(H/Y)(S_1+S_3),(H/X)(S_2+S_3)\},
 \qquad M_*\ge H/(RL).
$$
These formulas keep actual multiplicities and the additivity content throughout.

Write $P>Q$ for the two largest support primes. For $P\le H^{8/25}$ the earlier estimate gives
$$
 1\le M/M_*\le1+RPL^3/H<1+H^{-2/525}L^3
$$
using the [established bound](../proofs/FullConjecture.md#a-height-estimate-that-would-suffice) $R<H^{71/105}$. Thus even the part of $RPL^3\ge H$ below this cutoff causes no asymptotic loss. In that range $P>H^{34/105}/L^3$ directly, so eventually $P>H^{8/25}$. Conversely we treat **all** $P>H^{8/25}$, including any overlap with the earlier useful bound. Merely having $RPL^3<H$ does not by itself give a vanishing error.

For $P>H^{8/25}$ retain $P$ and also $Q$ if $Q>H^{3/10}$. For each $j\ge1$ let $T_j$ be the least maximum absolute value of the retained coordinates satisfying the explicit simultaneous congruences below. Put $K_j=\max(jM_*,T_j)$ and let $M_j$ be the integral minimum at $W=j\Delta$. Then
$$
 \boxed{K_j\le M_j\le(1+\epsilon)K_j,\qquad
 \epsilon=4H^{-1/50}+L^4 H^{-1/42}.}
$$
In particular the effective uniform estimate $M/M_*=1+o(1)$ is equivalent to $(T_1/M_*-1)_+=o(1)$ effectively in this remaining range. The latter is an arithmetic size condition, still open.

## Which primes need to be retained?

Every retained prime $p$ has $p^4>H$, so $m_p=3$ and it occurs once in the base of a cube. Two such primes cannot be in one block since their product cubed exceeds $H$. The other factors of that cube base are at most $H^{1/3}/p$. Neither the signs nor the size ordering prescribes the owner of $P$.

With one cube, $Q\le H^{1/4}$ by the cofactor bound and the other labels. With two cubes the [established partition](../proofs/ReciprocalRadical.md#the-partition) leaves a third prime label above $10^9$. Three cubes are excluded. Thus if $Q>H^{3/10}$ it is on the other cube, and **every remaining prime** is at most $H^{1/30}$ by the cofactor bounds and the third label. In this case one cube base is even by the [signed two-cube result](../proofs/CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes). Both retained primes are odd, so $Q\le H^{1/3}/2$ and at most one block consists solely of its retained prime. We do not infer $Q=o(M_*)$ in the two-cube case.

Let $p_0$ be the smallest retained prime and $B_0$ the largest remaining prime. Thus $B_0\le H^{3/10}$ and $B_0/p_0\le H^{-1/50}$ in both cases. By the [radical partition](../proofs/ReciprocalRadical.md#the-partition), outside $(3,5,7),(3,4,11)$ and the two-cube tail, even $RPL^3/H<H^{-1/156}L^3$ suffices.

## Residues and compatible lifts

Set $(b_1,b_2,b_3)=(0,H,Y)$. The two equations on layer $j$ say exactly
$$
 Rz_i=t+j\nu b_i,\qquad t=Rz_1\in\mathbb Z
$$
for integer coordinates. For $p$ retained on block $i$, subtract a different row and reduce modulo $p$. All other prime contributions vanish. Hence
$$
 \boxed{3(R/p)\psi_p\equiv j\nu
 \begin{cases}
 -H & p\mid X,\\
 H & p\mid Y,\\
 Y & p\mid H
 \end{cases}\pmod p .}
$$
The coefficient is invertible since $R$ is squarefree and $p>3$. In fact $p\nmid\nu$. To see this, write $c_i=(N_i/R_i)f_i'$ with $f_i'=\gcd_{q\mid R_i}(m_q R_i/q)$. For the owner, the coefficient at $p$ is prime to $p$. For each other block all coefficients are prime to $p$ since $m_q\le L<p$ (use $H\ge 2^{80}$ from the [height floor](../proofs/FullConjecture.md#a-height-estimate-that-would-suffice), so $H^{3/10}>L$). Substitution shows $\nu\gcd(c_1,c_2,c_3)=\gcd(R_3 f_1'f_2',R_2 f_1'f_3',R_1 f_2'f_3')$, prime to $p$. Thus $j=1$ fixes a nonzero residue. This gives neither smallness nor freedom to choose an arbitrary lift.

For any other support prime the same calculation uses its actual $m_p$ in place of 3. Outside the retained range the congruence need not be invertible. The complementary norm estimate does not require that inversion.

For block $i$ let $U_i$ be the product of its remaining primes and
$h_i=\gcd_{q\mid U_i}(m_q U_i/q)$, using $U_i=1,h_i=0$ for an empty block. Write $a_i=3(R/p)\psi_p$ if it has a retained prime, and zero otherwise. For proposed lifts on layer $j$ the **exact compatibility test** is
$$
 \exists t\in\mathbb Z:\qquad
 t+j\nu b_i-a_i\in (R/U_i)h_i\mathbb Z\quad(i=1,2,3).
$$
A zero modulus denotes equality. This follows in both directions by Bézout on each disjoint block. Equivalently check pairwise compatibility of the three residue classes by generalized CRT (or substitute a specified equality). Minimize the maximum lift size subject to this test to get $T_j$. There is no optimization over remaining derivative coordinates here.

**How to try the least absolute lift.** Start from any compatible lifts $f_p$ on layer one, obtainable by integral row reduction or finite search since this layer exists. On layer $j$ write $\psi_p=jf_p+p k_i$ in its block and set $k_i=0$ on unretained blocks. Put $D_i=h_i/\gcd(h_i,U_i)$, including $D_i=0$ for an empty remaining block. The exact condition on the changes is
$$
             \exists\tau\in\mathbb Z:\qquad \tau-3k_i\in D_i\mathbb Z\quad\text{for all }i.
$$
Indeed the three row changes are a common translation. Its reduced denominator divides each $R_i$, hence it is integral. Remaining coordinates contribute the group $(h_i/U_i)\mathbb Z$, whose integral part is $D_i\mathbb Z$. For nonempty blocks $D_i$ divides every remaining $m_q$ because $h_i\mid m_q U_i$, so $1\le D_i\le L$.

For $P$ alone on block $i$, let $J$ be the lcm of the other two $D$'s and $d=\gcd(D_i,J)$. The test becomes $d\mid3k_i$. Thus
$$
 T_j=\operatorname{dist}\big(jf_P,\ P[d/\gcd(d,3)]\mathbb Z\big).
$$
The centered residue modulo $P$ works exactly when its lift passes this test. For two retained primes take $D$ the lcm of the positive $D_i$, at most $L^3$. Enumerate $k_i$ on the retained blocks modulo $D$, retaining compatible pairs. Adding $D$ independently to either index preserves compatibility, since at most one row is an equality and its required translation can be shifted by $3D$. Minimize each absolute coordinate within its progression and then take the best maximum. This also yields $T_j\le PD/2$ in either case.

For clarity, the projection onto a **single** prime $P$ can also be computed without any size hypothesis. Temporarily retain only $P$ and use the same definitions of $U_i,h_i,J$ with all other coordinates free. An integer change $x$ at $P$ preserves the layer after adjustment exactly when
$$
 P U_i J a=m_P U_i x+P h_i b
$$
for some integers $a,b$. Indeed the other two blocks must make a common integral change, necessarily in $J\mathbb Z$, and the remaining part of this block ranges over $(h_i/U_i)\mathbb Z$. By Bézout the condition is $P\gcd(U_iJ,h_i)\mid m_P U_i x$. This decides whether a coordinate is fixed modulo $P$ even if the direct congruence degenerates. It does not replace joint compatibility when a second large prime is retained.

## Rounding with fixed lifts

Take compatible lifts attaining $T_j$, an integral completion, and a real minimizer of norm $jM_*$. Their relative rows differ by a common real translation $s$. If every block has remaining coordinates, the integral completion can be changed there to translate all rows by any multiple of $D$ without moving the lifts. Arrange $|s|\le D/2$. If one row has no remaining coordinate, that row gives $|s|\le 6K_j/p_0$ directly, since both values on its sole prime have magnitude at most $K_j$.

In the real minimizer replace the retained coordinates by the chosen lifts. This changes each row by at most $6K_j/p_0$. Restore the row values of the integral completion by adjusting a remaining pivot $q$ per nonempty block. Since $q/m_q\le B_0/3$, the adjustment costs at most
$$
          B_0D/6+2B_0 K_j/p_0
$$
when all blocks have remaining coordinates. With an empty row a direct triangle bound gives $4B_0 K_j/p_0$.

In each remaining block subtract the integral completion. The difference is in the real kernel of that single row. For pivot $q$ and every other prime $l$ in the block, use the vector with entries $l m_q$ at $l$ and $-q m_l$ at $q$. They span this kernel by their nonpivot entries. Round the expansion coefficients to nearest integers and add back the integral completion. The resulting integral point keeps all lifts, additivity and $W$. With at most $L$ primes, the extra norm is at most $B_0 L^2/2$.

Together these bounds give
$$
 0\le M_j-K_j\le 4B_0 K_j/p_0+B_0L^3
$$
since every integral point costs at least $K_j$. Now $K_j\ge M_*>H^{34/105}/L$ and $34/105-3/10=1/42$, proving the claimed effective error, uniformly in $j$.

## Higher layers and the gap

Negation handles negative layers. Put $K=\min_{j\ge1}K_j$. Then
$$
 K\le M\le(1+\epsilon)K,\qquad
 K=\min_{1\le j\le\lfloor K_1/M_*\rfloor}K_j.
$$
An actual minimizing layer must have $j\le(1+\epsilon)K_1/M_*$ and $T_j\le(1+\epsilon)K_1$. A higher layer certainly beats layer one if $(1+\epsilon)K_j<K_1$, and cannot tie it if $K_j>(1+\epsilon)K_1$. The estimate need not decide close races. In particular if $(1+\epsilon)K_1<2M_*$ only the first absolute layer can minimize. Conversely any ratio tending to one must eventually use this layer, by the lower bound $jM_*$. This proves the effective equivalence in the statement.

For example $PD\le2M_*$ suffices for $K_1=M_*$. In general the needed bound is
$$
 T_1\le (1+o(1))\frac{H\nu}{R\sigma}
$$
with effective error on the remaining inputs. The modular inverse in the forced coordinate and the compatibility test determine a number, without bounding it on this scale. No proof of that size condition or counterexample to it is given. This is a reduction for the derivative estimate only.
