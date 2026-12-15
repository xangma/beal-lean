# Mixed finite and infinite contact at 23

[Record](../research/results/phase.md#mixed-finite-and-infinite-contact-at-23) · [Pair inequality and conjugates](CubicCrossPhase.md) · [Replay](../scripts/verify_cubic_mixed_contact.py)

## What the comparison can certify

Take two distinct phases on the [same branch](CubicCrossPhase.md#one-candidate-in-a-common-size-interval). Thus $P=8388607$, $\theta=\sqrt[3]P$, $a=1+69j$ with $j\ge1$, $h=\pm P^j$, $V^3+Ph^{69}=Z^{23}$ with positive pairwise coprime $V,P,Z$, and
$(1+\theta)c^{23}=V+h^{23}\theta$ in $\mathbb Q(\theta)$ with $2N(c)=Z$.
Use $H=\log V>2.01X$, $X=a\log P/3$, $T=H/23$, ordered by $T_1\le T_2$.
For this limitation impose the extra condition **on both candidates**
$$
 H_i\ge5X_i \quad\text{or equivalently}\quad V_i^3\ge P^{5a_i}.
$$

Use the same orientation $u=c/\sigma c$, $K=\mathbb Q(\theta,\zeta)$, $\sigma\theta=\zeta\theta$ for a primitive cube root $\zeta$, $\sigma\zeta=\zeta$, $B=(1+\zeta\theta)/(1+\theta)$. Compare any nonzero polynomial $F(L,Y)$ over $K$ at $(u_1,u_2)$. We test the leading log saving supplied by **termwise Taylor orders** against the direct bidegree cost $dT_1+eT_2$, where $(d,e)=\deg_{L,Y}F$ denotes the two separate degrees. A product comparison adds these quantities.

* After removing factors $L-Y,L^{23}-B,Y^{23}-B$, every nonconstant remainder earns **less than 99.9%** of its cost, including both sets of places together.
* The binomials earn exactly their cost. Each $L-Y$ earns at most its cost plus 3 by the earlier difference inequality. Thus any excess in this model comes entirely from a previously tested factor. The bound of one times cost for the binomials is attained as a contact identity.

This is a limitation on the specified product-formula estimate. It does not rule out extra coefficient divisibility, cancellation between leading terms, sharper denominator estimates, or comparisons using other variables. It leaves the overall count at 22.

## The weighted orders

Divide log sizes by $T_1$ and set
$$
 R=T_2/T_1\ge1,\qquad m_i=X_i/T_i\in(0,4.6],\qquad n_i=23-m_i,\qquad C=d+Re.
$$
At a point define the order with weights $(s,t)$ as the minimum $si+tj$ over nonzero Taylor terms of exponents $(i,j)$. It adds on products because initial forms multiply in a domain. Define

* $G$ as the order with weights $(m_1,Rm_2)$ at a diagonal pair of roots of $L^{23}=B$,
* $I$ as the order with weights $(n_1,Rn_2)$ at an ordered distinct pair.

These numbers are constant on the respective sets of 23 and 506 pairs by [conjugacy over K](CubicCrossPhase.md#why-different-phases-cost-more-at-infinity). Conjugating the coefficients and targets together preserves the same orders at other embeddings. The [common finite roots](CubicCrossPhase.md#common-finite-roots) give precisely the weights for $G$ after summing over 47 and 178481, since the two local weight vectors are proportional. The [infinite errors](CubicPadeInfinity.md#one-phase-determines-all-embeddings) are at most $\exp(-(H_i-X_i))$ with distinct target roots at every embedding. Thus the combined order credit is $G+I$. Coefficient sizes and the difference between $T_i$ and actual ratio heights are outside this leading comparison.

The only further numerical inputs are $T_1>100000$ and
$$
 \min(m_1,Rm_2)\le 1+R+3/T_1                                      \tag{1}
$$
from the [previous comparison](CubicCrossPhase.md#a-pair-inequality). Hence the proof also works for abstract weights satisfying these conditions. Real simultaneous approximation alone does not give the finite weights or (1).

## Two constraints on the same degrees

Factor over $K$. For each nonconstant irreducible factor other than the three listed exceptions, reuse $F,d,e,C,G,I$ for that factor. Restricting to either coordinate equal to a target root gives a nonzero polynomial, by irreducibility of the binomial. Counting one diagonal and 22 other roots on each slice gives
$$
 d\ge \lceil G/m_1\rceil+22\lceil I/n_1\rceil,\qquad
 e\ge \lceil G/(Rm_2)\rceil+22\lceil I/(Rn_2)\rceil.                  \tag{2}
$$
In particular $G,I>0$ forces $d,e\ge23$. If $G>0$ and $I=0$, then $d+e\ge23$ since $F(L,L)$ is nonzero and vanishes on all 23 roots.

For $G>m_1$ we also have
$$
 23G(G-m_1)\le 2deR m_1m_2\le C^2m_1m_2/2.                         \tag{3}
$$
Here is an elementary intersection argument. The polynomials $F,F_L$ are coprime in characteristic zero since $d>0$ and $F$ is irreducible. Over an algebraic closure their quotient ring by the two equations has dimension at most $(2d-1)e$. Indeed in the box of degrees $(M,N)$ subtract multiples of $F$ and $F_L$ fitting the box and add back multiples of their product, exactly the overlap by coprimality. For large $M,N$ this leaves
$$
 (M+1)(N+1)-(M-d+1)(N-e+1)-(M-d+2)(N-e+1)
 +(M-2d+2)(N-2e+1)=(2d-1)e.
$$
The boxes exhaust the ring. Coprimality persists under scalar extension, for example by taking products of conjugate common irreducible factors after making them monic in a fixed term order.

At each diagonal root the weighted orders of the two equations are at least $G,G-m_1$. For rational weights first scale them to positive integers $s,t$ and denote the corresponding integer order bounds by $b,c$ (use the actual order of $F$ and subtract $s$). Substitute the two local increments by $x^s,y^t$. The local length multiplies by $st$, since the formal power series extension is free with basis $x^i y^j$ for $0\le i<s,0\le j<t$. The substituted equations have ordinary orders at least $b,c$. Modulo terms of degree $\ge b+c$, their multiples span at most $c(c+1)/2+b(b+1)/2$ dimensions, leaving at least $bc$. Dividing by $st$ gives local length at least $G(G-m_1)/(m_1 Rm_2)$ in the original weights. Equivalently one can take the truncated local quotients before substitution, since the finite-dimensional local algebra has nilpotent maximal ideal. The local lengths sum to at most the global dimension by the Chinese remainder theorem. Approximate real weights by rational ones and use continuity of the finite Taylor minima. Summing over 23 points proves (3).

## The numerical margin

Suppose $G+I\ge0.999C$. From (2) and Cauchy applied separately to each coordinate,
$$
 C\ge G(1/m_1+1/m_2)+22I(1/n_1+1/n_2)
 \ge 2(\sqrt G+\sqrt{22I})^2/23.
$$
Thus $I<0.297C$ and $G>0.702C$. Indeed for $I\le0.999C$ just reduce $G$ to $0.999C-I$. On $0.297\le x\le0.999$ the concave function $2(\sqrt{0.999-x}+\sqrt{22x})^2$ exceeds 23 at both ends. Larger $I$ alone is impossible.

If $I=0$, then $G\ge0.999C$ and $C\ge23$, so (3) requires
$23(0.999)(0.999-4.6/23)\le4.6^2/2$, false.
Otherwise $C\ge23(1+R)\ge46$. If $m_2\le2.001$, (3) requires
$23(0.702)(0.702-4.6/46)\le4.6(2.001)/2$, false.
For $m_2>2.001$, (1) forces $m_1\le1+R+3/T_1$, so $m_1/C<0.044$. Now (3) requires
$23(0.702)(0.702-0.044)\le4.6^2/2$, again false. All these uses have $G>m_1$.

Finally $L-Y$ contributes exactly the left side of (1), and each coordinate binomial contributes its two weights summing to its cost by simplicity of the roots. Additivity proves the product statement, including arbitrary multiplicities. This gives no exclusion for an individual solution and no conclusion about a mixed comparison in the intermediate range between the earlier count and this limitation.
