# The Jacobi kernel at the cubic denominator

[Research record](../research/results/cubic-residues.md#jacobi-kernel-at-the-cubic-denominator) · [Exact checks](../scripts/verify_cubic_jacobi.py)

## Global sign

Let $X=A^r,Y=B^s,H=C^u=X+Y$ be primitive positive with nonunit bases and independently reduced labels (4 or odd primes). Write $G=H^2-XY=X^2+XY+Y^2$, $U=(\mathbb Z/G)^\times$, $t=X/Y$, $\mu=\langle-1,t\rangle$ and $S=\langle[A],[B],[C]\rangle\le U/\mu$. We use the [single global orientation](../proofs/CubicCollisions.md#the-only-short-pair), with $|\mu|=6$ and $t$ of order three.

Exactly one term is even and it is divisible by 8. If it is a summand then $G\equiv H^2\equiv1\pmod8$. If it is $H$ then $Y\equiv-X$ and $G\equiv X^2\equiv1\pmod8$. At primes on $X,Y,H$ respectively, $G$ reduces to $Y^2,X^2,X^2$, all nonzero by primitivity. Consequently for every odd prime $p\mid ABC$, quadratic reciprocity gives $(p/G)=(G/p)=1$, and $(2/G)=1$ by the supplement. Hence
$$
 (A/G)=(B/G)=(C/G)=1.
$$
The Jacobi character $\chi$ kills $-1$ since $G\equiv1\pmod4$, and kills $t$ by odd order. Thus $S\subset K=\ker(\chi:U/\mu\to\{\pm1\})$. This requires one product of signs to be positive. Individual local signs can be negative. For square $G$ the character is trivial (value one on units).

## Exact order and exponent at two

Index the $n$ distinct prime powers $q_i^{a_i}\parallel G$. Initially set
$$
 b_i=v_2(q_i-1),\qquad I=\{i:a_i\text{ odd}\}.
$$
This includes 3 when present, with $a_i=b_i=1$ by the [denominator calculation](../proofs/FermatCubicDenominator.md#the-forward-denominator). Let $B_*=\max b_i$, $P=\sum b_i-1$, $Q=B_*-\mathbf1_{n=1}$, $\epsilon=\mathbf1_{I\ne\varnothing}$. Define $\delta=1$ in exactly the following cases and zero otherwise.

* $n=1$ and $I\ne\varnothing$.
* $n\ge2$, the maximum is unique and $I$ consists precisely of that maximizer.
* $n=2$, both depths are equal and both indices belong to $I$.

Then
$$
 \boxed{v_2(|K|)=P-\epsilon,\qquad v_2(\exp K)=Q-\delta.}
$$
An odd multiplicity somewhere always halves the order. The exponent drops only in the listed cases.

**Proof.** In local cyclic unit groups take exponent coordinates on the Sylow 2-subgroups. Their product is $V=\prod_i\mathbb Z/2^{b_i}$, and the two-part of the orientation is the single diagonal $d=(2^{b_i-1})_i$. The local Legendre sign is parity in that coordinate since reduction has odd kernel and the odd part consists of squares. Thus the kernel at two is
$$
 \{v\in V:\sum_{i\in I}v_i=0\pmod2\}/\langle d\rangle .
$$
The parity condition kills $d$ by descent. This gives the order, and for one factor the quotient is cyclic, proving the exponent too.

For $n\ge2$ the unrestricted quotient has exponent $2^{B_*}$ since a single top generator reaches a sign supported on one factor at its last doubling. The kernel contains all doubles, so its exponent can fall by at most a factor of two. At multiplication by $2^{B_*-1}$ only parity bits on the maximal coordinates remain. With a lower coordinate present, any nonzero top pattern survives modulo $d$. Such a pattern is impossible precisely if the only top coordinate is forced even by itself. Indeed a lower active bit can correct parity, an inactive top bit is free, and two active top bits may be set together. When all coordinates tie, a pattern survives precisely if it is nonconstant. An inactive bit alone suffices. If all bits are active then two ones give a nonconstant pattern for $n>2$, while for $n=2$ only constant patterns are allowed. This proves the list, including $B_*=1$.

## Applying the capacities

Use the [previous CRT notation](../proofs/CubicCollisions.md#what-a-prime-can-see). For local projection sizes $m_i$ modulo the local $\mu_i$, let
$$
 F=\prod_i|\mu_i|/6,\quad J=\operatorname{lcm}_i m_i,\quad
 O=F\prod_i m_i,\quad W=\gcd(6,F)J .
$$
For full capacities use $m_i=q_i^{a_i-1}(q_i-1)/6$ away from 3 and $m_i=1$ at 3. Here $|\mu_i|=6$ away from 3 and 2 at 3. Thus $O=\varphi(G)/6$ and $v_2(O),v_2(W)=P,Q$ respectively. We keep the previous odd-part bounds unchanged.

**If actual projection sizes are known**, use the same formulas with those $m_i$ and recompute
$$
 b_i=1+v_2(m_i),\qquad I=\{i:a_i\text{ odd and } b_i=v_2(q_i-1)\}.
$$
Indeed the inverse image of each cyclic projection in local units has order $|\mu_i|m_i$, contains $-1$ and consists of local squares if its two-part is proper. Otherwise its two-part is the full local one. The preceding proof applies verbatim to this product modulo the global orientation, and $v_2(O)=P$, $v_2(W)=Q$ again. These are capacities of the containing group, not necessarily the size or exponent of $S$. With actual projections **a singleton $I$ is impossible**. The one active component would have to be square on every generator despite requiring full local two-part in the inverse image. The projection of the global preimage of $S$ contains the entire local orientation, hence equals that inverse image. For full capacities alone a singleton instead forces a smaller projection there.

Put $L=\operatorname{lcm}(r,s,u)$ and $T=rsu/L$. By the [signed product bound](../proofs/CubicSigned.md#comparison-and-localization), $M=|S|=TD$, $D\mid E=\exp S$ and $D\ge D_0$ with all four terms of that bound retained. Therefore set
$$
 O'=O/2^\epsilon,\qquad W'=W/2^\delta .
$$
Necessary conditions are
$$
 T\mid O',\quad TD\mid O',\quad D\mid E\mid W',\qquad
 D_0\le D\mid\gcd(O'/T,W').
$$
With actual projections also $J\mid E$. The old repeated-label constraints remain, in particular each repeated label divides $E$ by the exact ratio order. A repeated 4 thus needs $Q-\delta\ge2$. Repeated cubes and the [prime detection for shared labels at least five](../proofs/FermatCubicDenominator.md#simultaneous-roots-at-the-cubic-denominator) retain their odd-order restrictions.

**Exact comparison with the old divisibility test.** Put $t_2=v_2(T)$, equal to zero with at most one 4, two with exactly two and four with three. Assume the old test passed. A new failure of $T\mid O'$ occurs exactly for $P=t_2$ and $\epsilon=1$. Otherwise the two-depth of the bound on $D$ goes from
$$
 \min(P-t_2,Q)\quad\text{to}\quad\min(P-t_2-\epsilon,Q-\delta).
$$
It drops by one exactly when $\delta=1$ or when $\epsilon=1$ and $P-t_2\le Q$. Here $\delta\le\epsilon$. In all other cases there is no gain in the combined divisor, even if the order capacity halved. When it drops the old gcd is halved, so the lower cutoff alone newly fails exactly if $D_0$ exceeds that half. For a specified profile the separate divisibilities still apply, including the singleton check. These comparisons concern the displayed numerical tests and do not assert realizability of surviving profiles.

## Controls

[Exact replay](../scripts/verify_cubic_jacobi.py) includes both [earlier split controls](../proofs/CubicCollisions.md#split-controls-and-scope).

* For $G=616161=3\cdot7\cdot13\cdot37\cdot61$, the signs of base 5 are $(-,-,-,-,+)$. All three Jacobi signs are positive. Full $(P,Q)=(7,2)$ becomes $(6,2)$ and actual projection capacities $(6,2)$ become $(5,2)$. With $T=4$ the combined depth remains two in both tests.
* For $G=447811=7^2\cdot13\cdot19\cdot37$, the modular third power stands for $H=706\equiv2\pmod8$. Here $G\equiv3\pmod8$, $\chi(-1)=-1$ and there is no descent. This control fails the even-term premise.

Two further controls have $X=A^5,Y=B^7,H=X+Y$ and a coprime **modular** fourth root $c$ with $c^4\equiv H\pmod G$, $c^4>H$. Both have $(\chi(A),\chi(B),\chi(c))=(1,1,-1)$.

| $(A,B,H,c)$ | $G$ | orders of $[A],[B],[c]$ | full $(P,Q)$ before and after |
|---|---|---|---|
| $(4,3,3211,254185)$ | $8071033$ prime | $336293,336293,1345172$ | $(2,2)\to(1,1)$ |
| $(3,4,16627,567031979)$ | $349\cdot780733$ | $5660307,5660307,22641228$ | $(3,2)\to(2,1)$ |

The distinct-label presentation gives cyclicity from the modular relations alone, so $M=E=D$ is the last order in each row. Both profiles pass the previous capacities. They even have just the six nonzero signed boundary relations when tested using the formal third size $H^{1/4}$, by exact fourth-power comparisons. Indeed $X^2,Y^2>H$ put the closed log test within coordinate limits $10,14,4$ and the formal short count below or equal to $10\cdot14\cdot4$ (strict products). Thus the formal $D_0$ is at most 560. In the second row the old full $O=45282456$ and $W=22641228$. Halving $O$ alone still admits $D=22641228$. The tied exponent loss excludes it. The actual projections there have sizes 58 and 65061, also exhibiting the forbidden singleton.

These are genuine new exclusions of order profiles under the character requirement. Neither row is a primitive three-power solution. No proof forces such an excluded profile or an upper capacity below $D_0$ for unrestricted Beal.
