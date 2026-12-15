# Bounding exponents after failure at every disjoint label

Let $X+Y=H$ be a primitive positive equality of three nonunit powers. Its actual reduced labels on each term are the odd primes dividing the gcd of that term's prime multiplicities, together with $4$ if it divides that gcd. Put $T=XYH$, $D=\operatorname{sf}(T)$ and $E$ equal to the even term. Let $P$ be the largest prime divisor of $D$, taking $P=1$ for $D=1$. Write $d$ for the odd part of $D$. Define
$$
 L=32d^2,\qquad g=1+4(d-1)\prod_{\ell\mid d,\ \ell\ {\rm prime}}(\ell+1),
 \qquad M(D)=\max\{163,(4P)^g\}.
$$

**Theorem.** Suppose no prime at least five labels two distinct whole terms. Either some actual label $p\ge5$ has an odd companion prime $\ell\ne p$ with $p\nmid v_\ell(T)$, or two distinct terms have actual reduced labels at most $M(D)$. In the latter alternative under total witness failure, $E$ admits only labels $3$ or $4$, at least one odd term is nonsquare, and **every actual label on each nonsquare odd term** is at most $M(D)$. This holds at every height. Three is eligible as a witness. [Research record](../research/results/witness.md#two-bounded-exponents-after-disjoint-witness-failure)

## Where the exceptional characteristic must occur

Assume every test fails. For each actual prime label $p\ge5$, all odd valuations away from $p$ on all three terms are multiples of $p$. Primitivity keeps each full valuation on its unique owner. An odd term prime to $p$ is therefore a whole $p$th power, by prime factorization. If $p$ labelled $E$, at least one of the two coprime odd terms would be prime to $p$ and would share its label. Thus $E$ has a label $f\in\{3,4\}$ and none larger.

Fix any $p\ge5$ on an odd term $U$ and let $S$ be the other odd term. Since $S$ is not a whole $p$th power, necessarily
$$
 p\mid S,\qquad p\nmid v_p(S),\qquad p\nmid UE.
$$
In particular $p\mid D$ already bounds $p$ by $P$. For $p>\max(163,P)$ its depth on $S$ is positive and even, and every true label on $S$ divides that depth. The full odd part of $E$ is a $p$th power. In fact for each such $p$,
$$
 E=2^k z^{fp}=2^\rho y_0^p,\qquad
 k=v_2(E)\ge3,\quad f\mid k,\quad \rho=k\bmod p,\quad
 y_0=2^{\lfloor k/p\rfloor}z^f ,
$$
where $z$ is odd and may be one. Here $p\nmid k$ since otherwise $E$ would share $p$. This uses every odd depth of $E$, including its full depth at three. Knowing only that $p$ divides $S$ leaves the odd coefficient on $E$ uncontrolled. [Prime-factor lemmas](../lean/DisjointWitnessFailure.lean) · [Earlier divisibility-only conditions](CompanionExponentDivisors.md#what-remains-at-fixed-squarefree-product)

## A removed prime on the designated odd term

Take $p>\max(163,P)$ and write $S=Cv^2$ with $C=\operatorname{sf}(S)$, an odd divisor of $d$. Use $U$ and $E$ as the signed power inputs $I=x^p,\ J=2^\rho y^p$ with $|I|=U,\ |J|=E,\ I+J=Cv^2$. The signs of $(I,J)$ are $(+,+),(+,-),(-,+)$ when the height is $S,U,E$, respectively. Oddness of $p$ absorbs the signs in the roots. The coefficient-weighted roots are pairwise coprime. This also covers $|y|=1$.

The established Bennett–Skinner comparison for this ordering has weight two, trivial character and level $2^\nu C^2$ dividing $L$. Indeed the odd part of its minimal discriminant is the odd part of $C^3 I J^2$ in absolute value. Since $p\mid v$ and $p\nmid C I J$, the curve has good reduction at $p$. At an odd prime of $I J$ it is multiplicative and the discriminant depth is divisible by $p$, so that prime is removed. This includes three when it divides an input. An odd prime of $C$ has conductor exponent two. The full dyadic depths $k=3,4,6$ give $\nu=5,3,0$ respectively. Depth five is impossible since $f\mid k$. For $k\ge7$ the exponent is zero if $p\mid k-6$ and one otherwise. Absolute irreducibility holds for $p>163$ by the rational prime-isogeny bound. Modularity and weight-two level lowering apply over $\mathbb Q$, and $p\nmid\varphi(L)$ gives the trivial character. [Local models and lowering hypotheses](SquareTargetLevels.md#the-residual-conductor-and-the-weight) · [Bennett–Skinner, §§2–3](https://doi.org/10.4153/CJM-2004-002-2) · [Freitas–Siksek, Theorem 7](https://arxiv.org/pdf/1307.3162#page=7)

Every odd prime $t\mid UE$ is absent from this level and differs from $p$. For the resulting newform $F$, Tate uniformization at this same $t$ gives $a_t(F)\equiv\pm(t+1)$ at a prime above $p$. Each conjugate of $a_t(F)$ has absolute value at most $2\sqrt t<t+1$, so the corresponding nonzero norm is divisible by $p$. The conjugates of $F$ are linearly independent in $S_2(\Gamma_0(L))$, bounding the degree of $a_t(F)$ by its dimension $g$. At $32$ the index and cusp count are $48$ and $8$, with no elliptic points. Each coprime odd prime-square factor $\ell^2$ multiplies the index by $\ell(\ell+1)$ and the cusp count by $1+\varphi(\ell)+1=\ell+1$. The genus formula gives the displayed $g$. Thus even for nonrational comparison forms,
$$
                     p\le(t+1+2\sqrt t)^g\le(4t)^g.                 \tag{1}
$$
It matters that $t$ is on an input and is absent from the *actual* level, even when it divides the common level bound $L$. [Removed-prime estimate](SquareTargetLevels.md#a-bounded-label-from-a-removed-prime) · [Weight-two dimension formula](https://wstein.org/books/modform/modform/dimension_formulas.html)

Total failure excludes two whole odd squares by the all-height reciprocal-witness theorem. In particular it cannot occur at $D=1,2$. Choose **any** nonsquare odd term $U$. It has an odd prime $t\mid\operatorname{sf}(U)$, hence $t\le P$. For each of its actual prime labels $p>\max(163,P)$, this $t$ is on the designated input at its full $p$-divisible depth. Equation (1) gives $p\le M(D)$. All smaller labels satisfy the same bound, since $g\ge1$. Together $U$ and $E$ give the asserted two distinct terms. This proves the bound even when both exceptional characteristic depths are even and the base-two Wieferich congruences hold. [Two odd squares at every height](OddSquareWitnesses.md) · [Same-prime arithmetic check](../lean/DisjointWitnessFailure.lean)

## Bounding both odd labels on the residual system

If **both** odd terms have an actual prime label at least five, then every label on either odd term is at most $(4M(D))^g$ under the same total failure. Choose such a $p$ on the nonsquare odd term $U$. We just bounded $p\le M(D)$, and $p\mid S$ by the characteristic placement. For every actual $q>\max(163,P)$ on $S$, disjointness gives $q\ne p$. Designate $S$ at $q$ and again weight $E$. Now the true $q$th power on $S$ puts $q\mid v_p(S)$, while $p\mid S$ makes $p$ coprime to the new square coefficient $\operatorname{sf}(U)$. Consequently (1) for this second ordering at $t=p$ yields $q\le(4p)^g$. The prime exceptional for the first characteristic is removed in the second comparison. This accounts for every available label in the residual system with no small label on either odd term. [Linked result](../research/results/witness.md#both-odd-term-exponents-after-disjoint-witness-failure)

For fixed $D$, there are finitely many heights in the total-failure branch. Choose a bounded odd label $s$ on $U$ and $f=3$ or $4$ on $E$. Put $k_0=3$ or $2$, respectively. Then $E=(d_E u^2)^{k_0}$ and $U=(d_U w^2)^s$ with $d_i=\operatorname{sf}(T_i)$ and $d_E=1$ for $f=4$. There are finitely many coefficient allocations and exponent choices. Keeping the third square class gives signed equations of signature $(2k_0,2s,2)$ with reciprocal sum at most $1/4+1/6+1/2=11/12$. Their coordinates divide the respective original terms and are pairwise coprime, including unit coordinates. Darmon–Granville gives finitely many proper solutions per equation, each fixing the height. This use of finiteness supplies no effective height cutoff. Isolated equalities and varying $D$ remain possible. The shared-label branch retains its previous scope, and a retained prime still leaves the forbidden divisor on its designated base to be forced. [Fixed-signature reduction](ConicPowerFactors.md#the-radical-range-for-two-bounded-labels) · [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3)
