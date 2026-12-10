# The radical of a primitive equality admitting a rational half

Let $A^r+B^s=C^u=H$ be a least-height positive primitive Beal equality, with each label independently $4$ or an odd prime. Write $R=\operatorname{rad}(ABC)$. If the marked point $P$ has a rational half, then

$$
 R^{105}<2^{60}3^{18}H^{53},\qquad R^{35}<H^{22}.
$$

In particular $R^{156}<H^{103}$. Using the recorded height floor $H\ge2^{80}$ also gives $R^{840}<H^{433}$. All bounds allow unbalanced summands, either position for the even term and arbitrary prime multiplicities in the bases. [Marked point and half](PrimitiveCubicPoint.md#rational-halving-at-least-height) · [Height floor](FullConjecture.md#a-height-estimate-that-would-suffice)

## Two cube terms at any height

If two of the three terms are cubes, isolate the remaining positive term as $x^3+y^3=z^q$, where $q$ is its reduced label. If that term was a summand, use the difference of the other two cubes. Thus $x,y$ are signed, $z>0$, and all three bases are nonzero and pairwise coprime. Chen–Siksek's Theorem 2 excludes the small labels $q<17$, including $4$. For every prime $q\ge17$ exchange the cubes if necessary so that $xz$ is even. Kraus's theorem gives $z$ odd and $v_2(x)=1$. In particular two odd cubes opposite the even $q$-th power are impossible. In every remaining placement the unique even term has valuation exactly three. [Chen–Siksek, Theorem 2](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3) · [Proposition 2.1](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=4) · [Kraus, Théorème 6.1](https://doi.org/10.1080/10586458.1998.10504355)

A rational half gives even term $16UV^3$ with $U,V$ of opposite parity, hence valuation at least five. This excludes a half whenever two actual terms are cubes, even if their chosen labels differ and even without least height. It covers every exponent in the unbounded two-cube family. [Exact even factor](PrimitiveCubicPoint.md#rational-halving-at-least-height)

At least height the earlier no-half theorem also excludes every fourth-power term and every repeated prime label at least five. Thus a half leaves three distinct odd prime labels, with sorted labels at least $3,5,7$ respectively. The bases exceed one since the only consecutive nontrivial powers are $8,9$, and $9$ has no reduced label. Of the three exceptional sets in the reciprocal-sum partition, $(3,4,11)$ and the two-cube family have been accounted for. The argument below includes $(3,5,7)$ in every placement. [Fourth powers and repetitions](PrimitiveCubicPoint.md#the-shared-gap-for-an-even-power-of-prime-exponent) · [Radical partition and exclusion of unit bases](ReciprocalRadical.md#the-partition)

## The sizes and prime factors of the three products

The half gives coprime $0<a<b$, $c=a+b$, and $\delta=\gcd(3,b-a)$. Put

$$
 F_a=(a+2b)/\delta,\quad F_b=(2a+b)/\delta,\quad F_c=(b-a)/\delta,\qquad J_i=iF_i.
$$

Up to exchanging the summands, the original equality is $aF_a^3+cF_c^3=bF_b^3=H$. The smaller products also satisfy $J_a+J_c=J_b$, by expanding after multiplication by $\delta$. Since $b<2a+b=\delta F_b\le3F_b$, every $J_i$ satisfies $J_i^2\le (bF_b)^2<3H$. This also covers $F_c=1$ and $a$ arbitrarily small relative to $b$. [Primitive normalization](PrimitiveCubicPoint.md#rational-halving-at-least-height)

Write $D_i=\operatorname{rad}(iF_i^3)=\operatorname{rad}(J_i)$. If the term has prime label $p\ge5$, each odd prime $\ell\mid J_i$ divides exactly one of $i,F_i$, since $\gcd(i,F_i)=\gcd(i,2)$. The output valuation $v_\ell(i)+3v_\ell(F_i)$ is divisible by $p$, so $p\mid v_\ell(J_i)$. In particular a prime in $F_i$ occurs in the original $p$-th root with multiplicity divisible by three. This includes $\ell=3$ on the normalized forms. If $\delta=1$, three divides one coordinate and none of the forms. If $\delta=3$, removing the common factor $27$ from the outputs leaves three in exactly one form and in no coordinate. For label $3$, cubicality forces $i$ to be a cube but places no such requirement on $F_i$.

The unique even coordinate and its form are $2U,2V$ as above, so $8\mid J_i=4UV$. For $m=5$ or $7$ with $m\le p$ this proves

$$
 D_i^m\mid c_m J_i,\qquad c_m=
 \begin{cases}1 &\text{at an odd output},\\2^{m-3}&\text{at the even output}.\end{cases}
$$

Order the three radicals as $D_1,D_2,D_3$ by increasing **label** and denote their products $iF_i$ by $J_1,J_2,J_3$. Primitivity gives $R=D_1D_2D_3$. The first output is a power of exponent at least three, so $D_1^3\le H$. Use $m=5,7$ on the second and third outputs. At most one is even, giving $c_5^{42}c_7^{30}\le\max(1,2^{84},2^{120})=2^{120}$. Consequently

$$
 R^{210}\le H^{70}c_5^{42}c_7^{30}(J_2^2)^{21}(J_3^2)^{15}
 <2^{120}3^{36}H^{106}.
$$

Taking square roots gives the first bound. As $2^{60}3^{18}<2^{90}$ and the base of the largest label is at least two, $H\ge2^7$ and $2^{90}\le H^{13}$. This gives $R^{35}<H^{22}$, with $22/35<103/156$. Using instead $2^{80}\le H$, the eighth power of $2^{90}$ is at most $H^9$, giving $R^{840}<H^{433}$. This last exponent is $2/3-127/840$. [Lean valuation and size inequalities](../lean/Beal.lean) · [Sikora's height search, §2](https://arxiv.org/pdf/2410.21552#page=2)

Every least counterexample failing the requested bound must therefore have classical Frey mod-three image $\mathrm{GL}_2(\mathbb F_3)$ and lie in one of the exceptional sets of the general partition. The half branch still needs an independent upper bound on height. For example, $H\le K R^{3/2}$ with effective uniform $K\ge1$ would give $H<K^{560/127}$ there and leave that finite interval to check. This rules out a least counterexample that both admits a rational half and fails the target radical bound. The existence of a primitive equality remains open. [Four-point correspondence](ModularDegree.md#the-four-frey-lines-and-the-four-marked-halves) · [General partition](ReciprocalRadical.md#the-partition)
