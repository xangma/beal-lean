# Which reductions must occur on the two terms?

[Record](../research/results/binomial.md#required-binomial-reductions-on-both-terms) · [Checks](../scripts/verify_binomial_chords.py) · [Cubic reference argument](CubicSplitMass.md)

## A prime for every configuration without reflection symmetry

Use exactly the hypotheses, both rows and $Y$ of [the two discriminants](TwoBinomialDiscriminants.md#one-extraction-gives-two-discriminants). In particular $m>k+1$ is prime and all the binomial roots are in $K$. Put
$$
 n=m^{k-1},\qquad r=8kn,\qquad J=\log(2mnr),\qquad
 Y_0=100n^2r^2J.
$$
This is a large explicit threshold for the **logarithmic** size $Y$. There is no bound on $k,m$ in this result.

A configuration is a multiset of $k$ elements of $\mathbb F_m$, identified up to $x\mapsto ax+b$ with $a\ne0$. Say it admits a reflection if some $x\mapsto b-x$ preserves the multiset. For $q\mid L$, $q\ne m$, reduce the $c_i$ at a place over $q$. Their $m$th powers reduce to the same nonzero value. Write their ratios to $c_0$ as powers of a primitive $m$th root $\xi$. The exponent list starts with zero and defines the configuration. Changing the place, common normalization or $\xi$ gives the same configuration by the Galois action in the two rows. At $q=m$ assign all zeros.

**Theorem.** Let $\mathcal A$ be any configuration admitting no reflection and let $u$ be its number of ordered exponent lists starting with zero. In **each** row, if $Y\ge Y_0$ then
$$
 \boxed{\sum_{\substack{q\mid L\\ \text{configuration }\mathcal A}}
 \frac{v_q(L)}k\log q\ \ge\ \frac{u}{2n}Y.}                             \tag{1}
$$
In particular every such configuration occurs, on separate primes for different configurations.

* The multiset of $k-1$ zeros and one 1 admits no reflection. Frobenius must fix its two values individually as they have different multiplicities. Thus **both $U$ and $V$ have a prime $q\equiv1\bmod m$ with partial coincidence**. In particular (2) of [the two discriminants](TwoBinomialDiscriminants.md) applies with $R_L>1$ in both rows, including nonsplit fields.
* Every $k$-element subset with trivial affine stabilizer forces a distinct prime $q\equiv1\bmod km$ per affine orbit on each side. Indeed the [Frobenius actions](TwoBinomialDiscriminants.md#finite-places) in exponent coordinates are affine of slope $q$ on both rows. Trivial stabilizer makes this action the identity, and distinct reductions force the action on indices to be trivial too. Those indices have slope $q$ modulo $k$.
* For $k=3$ the number of these last orbits is $(m-5)/6-\mathbf1_{3\mid m-1}/3$. Among the triples of distinct elements there are $m(m-1)/2$ arithmetic progressions, with unique center since $m>3$. A remaining symmetry has order three and fixes the centroid. If $3\mid m-1$, the $m$ possible centroids each give $(m-1)/3$ orbits of size three around the center. These triples cannot also have a reflection since the stabilizer fixes the centroid and hence is cyclic, acting faithfully on three elements. Divide the remaining count by $m(m-1)$. For example at $m=23$ this forces three distinct primes $1\bmod69$ and an additional partial coincidence prime on each base, subject to the height and extraction assumptions. This application is separate from the [twisted cubic class at 23](CubicSplitMass.md).

## A concrete consequence at degrees 7 and 73

Take a primitive equality in the theorem with $k=7$, $m=73$, $N=73^e d^7$, $e\ge3$, $7\nmid e$, $73\nmid d$. The [ramification certificate](RamifiedBinomialClasses.md#reducing-the-global-class-to-a-matrix) supplies extraction in this family. Indeed $\alpha=\varepsilon d\theta^e$ with $\theta^7=73$, and $\mathbb Q(\alpha)=\mathbb Q(\theta)$ by Bézout. Thus the conclusion needs no extra root assumption here.

If $Y=\log\max(V,N^{1/7})\ge10^{52}$, **each of $d$ and $V$ has at least 309,895 distinct prime divisors congruent to 1 modulo 511**, plus a separate prime congruent to 1 modulo 73. The threshold is on the natural logarithm of the size. The [exact checks](../scripts/verify_binomial_chords.py) bound $\log(2mnr)<303/5$ by the first 111 terms of the exponential series, giving $Y_0<10^{52}$.

To count the free orbits, the stabilizer of a seven-element subset of $\mathbb F_{73}$ fixes its centroid, hence is cyclic of order dividing 72. Each nontrivial subgroup order must divide seven or six, since away from the center the action is free. The possibilities are 2, 3 and 6. For each center there are $\binom{36}3$ subsets invariant under the order-two subgroup (the center and three pairs), $\binom{24}2$ invariant under order three, and 12 invariant under both. Their centroid determines the center uniquely. Inclusion and exclusion give
$
 \frac{\binom{73}7-73\big(\binom{36}3+\binom{24}2-12\big)}{73\cdot72}
 =309895.
$
Different configurations require different primes. On the first row none can be 73, so they divide $d$. For instance the result applies to Beal terms $N=(73^u t^7)^a$ with $u\ge1$, $a>2$, $7\nmid au$ and $73\nmid t$ by taking $d=t^a$.

## Contact at all other lists

Work over $E=K(\xi)$. Put $T=Q/(P-Q)$ at the candidate and $y_i=c_i/c_0$ for $1\le i<k$. We have
$$
 y_i^m=1+(1-\zeta^i)T,\qquad h(T)\ge Y-\log2
$$
for absolute logarithmic height $h$, since $1+1/T=P/Q$ has height $Y$ by coprimality. First use $T$ as an indeterminate. The radicals have joint degree $n$ over $E(T)$ by taking valuations at the distinct zeros of the linear factors. Indeed a proper subgroup of the rotation group would fix a nonconstant monomial of exponents between 0 and $m-1$, impossible by those valuations.

Let $S$ be the other $s=n-u$ lists, omitting the initial zero in the indices. Set
$$
 D=(k-1)(m-1)+\lceil msr/n\rceil.
$$
The monomials $T^j\prod y_i^{b_i}$ with $0\le b_i<m$, $j\ge0$, $mj+\sum b_i\le D$ are independent over $E$. There are at least $n(1+\lfloor(D-(k-1)(m-1))/m\rfloor)>sr$. Choose $sr+1$ and impose contact of order $r$ at $T=0$ on each list $a\in S$ by substituting
$$
 y_i=\xi^{a_i}(1+(1-\zeta^i)T)^{1/m}
$$
with the branch of constant term $\xi^{a_i}$. Killing the first $r$ coefficients gives a nonzero linear combination $F$.

Its coefficients can be algebraic integers of modulus at most $\exp B$ everywhere at infinity, with $B=10nr^2J$. Indeed scaling the row of order $d<r$ by $m^d d!$ clears denominators by the binomial formula. Before scaling, the coefficient bound is $4^d2^k$ by Cauchy's inequality on the circle of radius $1/4$, where each fractional power in the monomial has modulus at most 2. After scaling the log bound is at most $4rJ$. Signed maximal minors on independent rows with one extra column suffice, as $sr\le nr$ and $\log(nr)\le J$. Use a coordinate vector in rank zero.

## Specialization and the infinite places

The product of $F$ over all $n$ independent rotations is a nonzero polynomial in $T$ with integral algebraic coefficients. Only powers of the $y_i$ divisible by $m$ survive before substitution. Its coefficient sum in absolute value at any embedding is at most
$$
 \exp\{n(B+\log(nr+1)+D\log3)\}\le \exp(20n^2r^2J)
$$
since each substituted linear factor has coefficient sum at most three and $D\le2mr$. An algebraic root has height at most this last **logarithmic** bound plus $\log2$, by the local polynomial root bound and the product formula on the leading coefficient. At finite places the maximum coefficient norm is at most one. Hence $Y\ge Y_0$ guarantees nonvanishing at the actual $T$.

Now $A=c_0^D F(T,(y_i))$ is a nonzero algebraic integer since $T=Q/c_0^m$. At every embedding the individual cleared monomials have modulus at most $\exp(D(Y+\log2)/m)$. Write $X=\log|Q|$. If $Y-X>\log8$, then $|T|\le 2\exp(X-Y)<1/4$ at every embedding. At each one, the actual list of branches admits a reflection. To see this, write the embedded $c_i$ as
$$
 P^{1/m}\xi^{a_i}(1-(Q/P)\zeta^i)^{1/m}
$$
with the analytic root near one and one fixed choice of $P^{1/m}$. Here the letters denote embedded values. Conjugation permutes the $c_i$ up to a common root of unity, and sends the ratios $(Q/P)\zeta^i$ to the corresponding permuted ratios by the power equations (the common multiplier to power $m$ is $\bar P/P$, by summing). Therefore the exponents transform by $a_i\mapsto b-a_i$ for a common $b$. Dividing by $c_0$ translates the list and gives exactly the analytic branches in $T$, by continuity from zero. This is a list in $S$, also after any embedding of the coefficients.

The first $r$ Taylor coefficients therefore vanish. The maximum modulus principle applied after division by $T^r$ on the disk of radius $1/4$ bounds $|F|$ by $(nr+1)e^B 2^k(4|T|)^r$. Combining with the ordinary bound for $Y-X\le\log8$ gives at every embedding
$$
 \log |A|\le (D/m)(Y+\log2)+B+\log(nr+1)+k\log2-r(Y-X-\log8).
$$

## Finite depths and the missing mass

For $q\mid L$ we have $v_q(T)=w_q=v_q(L)/k$. At $q\ne m$ the binomial series have integral coefficients locally (the exponents are $q$-adic integers) and the prescribed residues pick out the branches by simple lifting. Thus at primes in $S$ the depth of $A$ is at least $rw_q$. At $m\mid L$ the all-zero list lies in $S$. The estimate $rw_m-2r$ suffices. It is automatic for $w_m\le2$. Otherwise the series converge, losing at most $d+v_m(d!)\le2d$ digits at order $d$. They give the actual roots because both the series and $y_i$ lie in $K$ locally and reduce to one, and the local ramification index is at most $k<m-1$, excluding nontrivial $m$th roots of unity there. The same coefficient bound applies to each monomial, so contact gives the claimed depth.

Write $M$ for the sum on the left of (1). Taking the norm of $A$ and dividing logs by $[E:\mathbb Q]$ gives
$$
 r(Y-M)\le (D/m)Y+
 \underbrace{(D/m)\log2+B+\log(nr+1)+k\log2+r\log8+2r\log m}_{\le 20nr^2J}.
$$
As $D/m\le sr/n+k$ and $k/r=1/(8n)$, this yields $M\ge(u/n-1/(8n)-1/(5nr))Y\ge uY/(2n)$. The contribution at infinity is essential when the term under study is small. The theorem supplies necessary divisors, with no upper bound on how many different primes either base may carry.
