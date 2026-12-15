# Three equal predecessors of a primitive neighbor

[Record](../research/results/lattices.md#common-incoming-carries-at-a-new-neighbor) · [Dispersion](../proofs/NeighborDispersion.md#quadratically-many-outputs) · [Carries](../proofs/NeighborCarries.md#exact-carry-and-content) · [Inverse test](../proofs/LatticeNeighbors.md#exact-descent-criterion-and-inverse-test) · [Replay](../scripts/verify_incoming_carries.py)

Let $O=(X,Y,H)=(A^r,B^s,C^u)$ be a hypothetical least-height primitive positive sum $X+Y=H$ of nonunit powers with independent reduced labels (4 or odd primes). The argument needs no minimality. Use either sign, either summand order and a product of increasing depth subchains in the half-depth box. Both signed candidates there are positive. All calculations apply separately to each presentation, including hidden ones.

## Crossing the height cutoff

Suppose all three immediate predecessors of a node have one normalized output $U$, and the node itself has a different output $U'$. Write $V_0=g_0U$ for the old raw row at its **least subgrid node**, of height $h_0$. Call the selected divisors there $a_i$, the new divisors $S_i=a_i L_i$, and the three final step multipliers $d_i$ for $i=1,2,3$. Put
$$
 D_0=\prod a_i,\qquad d=\prod L_i,\qquad D=dD_0.
$$
The least node lies below all three predecessors by the inverse test. Thus $d_i\mid L_i$, all $L_i>1$, and the predecessor omitting step $i$ is exactly $(d/d_i)V_0$ before normalization. The three incoming carries therefore coincide and
$$
 q=\lfloor d h_0/H\rfloor,\qquad 1\le q<\min_i d_i,\qquad V'=dV_0-qO.
$$
Indeed the three previous heights are below $H$ and zero carry would repeat $U$. Conversely, for a node strictly above the old least node in every axis, these bounds on the floor suffice. All three scaled predecessors fit and the new output differs by the nonzero carry (the seed and $V_0$ are independent). Its least subgrid node is the new node since otherwise some predecessor between the two would repeat the new output. A skipped ordinary depth can still give an earlier occurrence outside the subgrid.

## Exact content even at a tie

Use the **old primitive** determinant $F=D_0/g_0$. Define
$$
 \delta=\gcd(dg_0,q),\quad M=dg_0/\delta,\quad Q=q/\delta,\quad
 E=\gcd(F,MU_1-QX,MU_2-QY).
$$
Then
$$
 g'=\gcd(V'_1,V'_2)=\delta E,\qquad
 E\mid F,\quad \gcd(E,MQ)=1,\qquad E U'=MU-QO.
$$
In fact $M,Q$ are coprime. A common prime of the entries of $MU-QO$ dividing either multiplier would contradict primitivity of $U$ or $O$. Taking determinants against $O$ shows that the content divides $MF$, hence $F$. This proves the formula and $g'\le qD_0/g_0$. Also
$\gcd(g',d_i)=\gcd(q,d_i)$ for **all three** incoming steps, directly from $V'$ and primitive $O$.

For $p\mid S_i$ let $h=v_p(S_i)$, $t=v_p(dg_0)\le h$ and $v=v_p(q)$. The raw matching entry has exact depth $h$ by the determinant and strict depth. The retained depth in $U'_i$ is $h-\ell_p$, where
$$
 \ell_p=v_p(g')=
 \begin{cases}
 \min(t,v)&t\ne v,\\
 t+\min\{h-t,v_p(MU_j-QO_j)\}&t=v,\quad j\ne i.
 \end{cases}
$$
Indeed $v_p(F)=h-t$, and at a tie the matching entry of $MU-QO$ already has depth $h-t$. Any other coordinate suffices by addition. Equivalently, retaining the extra loss of at least $b$ beyond $t$ requires $b\le h-t$ and $Q\equiv MU_j/O_j\pmod{p^b}$ at the tie. The denominator is a unit. In particular $v\ge v_p(d)$ alone does not decide the loss. Dropping the old content from $t$ or discarding $E$ can change the answer.

## Forced factors and a carry test for powers

Write $R_i=\gcd(U'_i,O_i)=S_i/\gcd(S_i,g')$ and $M_i=\gcd(M,S_i)$. The determinant gives
$$
 \prod R_i=D/g'=M(F/E),\qquad
 \frac{d_i}{\gcd(d_i,q)}\mid M_i\mid R_i.
$$
For the second assertion compare prime depths in $dg_0/\delta$ and use the disjoint seed supports. In particular $R_i>1$ on **every axis**, even after extra cancellation. At least one prime per axis has $v_p(q)<v_p(d_i)$ and retains $h-v_p(q)$. This excludes unit entries here. Also $\prod R_i\ge d g_0/q$.

Fix independent proposed output labels $e_i$ (4 or odd primes). Before factoring any new cofactors, a necessary cost in the one carry is
$$
 \mathcal B=\prod_i\prod_{p\mid S_i}p^{\min(t,\ h\bmod e_i)}
 \quad\mid\quad q<\min_i d_i .
$$
Indeed $\ell_p\equiv h\pmod{e_i}$ is necessary. For $v<t$ this requires $v\ge h\bmod e_i$, and otherwise $v\ge t$. The cost uses all three supports at once. If $\mathcal B\ge\min d_i$ these labels fail for every carry in the allowed interval. For a squarefree base at final depth $k_i$, even one axis with $e_i\nmid k_i$ and **unit depth stride** rules out the proposed labels, since its entire base must divide $q$. For stride $b_i$ on a squarefree base $P_i$ the contribution is divisible by $P_i^{\min(b_i,k_i\bmod e_i)}$, so the same exclusion does not automatically extend to jumps.

There is a second obstruction even if all retained depths pass. For each $i$ the unit class
$$
 -Q O_i E^{-1}\pmod{M/M_i}
$$
must be an $e_i$-th power there. Indeed $EU'=MU-QO$, and the modulus consists of the two other forced factors, coprime to $E Q O_i$. This uses the *same* reduced carry $Q$ for all positions. It tests more than the matching depths.

For an exact decision compute the losses above and put $m_i=V_{0,i}/a_i$. The remaining positive integer is
$$
 f_i=\frac{(d/L_i)m_i-q(O_i/S_i)}{g'/\gcd(g',S_i)}.
$$
This follows by dividing $V'_i$ by $S_i$ and then removing the content on the other supports. Thus $U'_i=R_i f_i$ with $\gcd(f_i,O_i)=1$ by exact raw depth. Success with the proposed labels is equivalent to $e_i\mid h-\ell_p$ for every matching prime and $f_i$ an $e_i$-th power (possibly 1), simultaneously for all three positions. Only reduced divisors of the gcd of the positive retained depths on each axis need be tried. A success gives height $(dh_0-qH)/g'<H$ directly. The carry cost and unit classes are necessary filters, with no assertion that they ensure the cofactor powers.

## Which transitions are supplied

In the [dispersion proof](../proofs/NeighborDispersion.md#quadratically-many-outputs), order $X<Y$, exchanging summands and reversing signs as needed. For $m=\min(r,s,u)\ge64$ put $n=\lfloor\min(s,u,r\log Y/\log X)\rfloor$. The three last multipliers are
$$
 A,\quad B^{\lceil s/n\rceil},\quad C^{\lceil u/n\rceil},
$$
and the minimum is $A$ by the log step bounds. For each output meeting the marked face $i=1$, $(j-1)/s,(k-1)/u\le1/16$, use its least subgrid height and $T=\log_H(H/h_0)$. If $nT\ge40$, the proof constructs at least $(nT/40)^2$ distinct transitions of this kind for that output. The two other log increments each lie in $[3T/10,2T/5]$, and rounding up in the first direction crosses $T$ by less than the smallest log step. This guarantees all three predecessors.

For $nT<40$ the count can use the marked output itself. It guarantees no such crossing from that output. More precisely, writing $\alpha\le\beta,\gamma$ for the three log steps (first, second, third), a crossing requires a sum of positive integer multiples of the three steps in $[T,T+\alpha)$ within the available box, exactly by the floor test. In particular $T\le\beta+\gamma$ excludes it. Neither a large-span output nor this three-predecessor property for every first occurrence follows from dispersion. Smaller labels have the conditional transition formulas without the large-box guarantee.

## Checks and gap

Run `python3 -B scripts/verify_incoming_carries.py`. The arithmetic controls retain exact primitive addition and replace the three whole powers by divisors $S_i^2\mid O_i$. The grid uses just two levels per axis. The matching depth argument still applies since the selected primes remain in the residuals. The replay checks actual extra cancellation and failures of the cube residue test even with cube retained factors. These controls do not give three-power inputs. The written argument above keeps all three whole powers and has no new Lean formalization.

Two explicit controls illustrate the distinction. In both the last multipliers are $(6,5,7)$.

* At $O=(23328,103226875,103250203)$ with first divisors $(6,5,7)$, the positive determinant sign gives $V_0=(246,1088555,1088801)$ and $q=2$. Here $g_0=1$, $\delta=2$, $E=2$, and $V'=(5004,22142800,22147804)$ has content 4.
* At $O=(93312,142856734375,142856827687)$ with first divisors $(36,25,49)$, the negative determinant sign gives $V_0=(612,936946175,936946787)$ and $q=1$. Both contents are one. The retained factors $(216,125,343)$ force label 3 in every position. The first unit class is $33$ modulo $35$, reducing to $5$ modulo 7, outside the cubes $0,1,6$. Thus even allowing independent relabelling gives no success on this row.

No argument forces one crossing to pass all cofactor tests or excludes the original equality. The [simultaneous descent question](../research/results/lattices.md#forcing-a-three-power-lattice-neighbor) remains open.
