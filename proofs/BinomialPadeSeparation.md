# When two large binomial ratios cannot coexist

[Comparison record](../research/results/binomial.md#pade-comparison-in-one-power-class) · [Counting record](../research/results/binomial.md#uniqueness-of-large-binomial-ratios) · [Earlier height gap](BinomialHeightGap.md) · [One-point question](SingleBinomialApproximation.md)

## Result

Keep the [parts of the earlier count](BinomialHeightGap.md#local-comparisons-within-a-class). These fix signs, the remainder of $N$ modulo $k$th powers, the class of $A=(w-\zeta)/(w-1)$ modulo $m$th powers, local residue and argument labels, and rounded proportions of the height of $w$. Here $w=V/\alpha$, $\alpha^k=\varepsilon N$ and $V^k-\varepsilon N=\delta Z^m$. As before $N,V,Z>1$ are pairwise coprime, $\operatorname{rad}N$ divides a fixed squarefree $D$, and $3\le k\le m$ are arbitrary integers.

Put
$$
 E=\log(2^{14}m^4),\qquad H_*=\log\max(N,V^k)/k=h(w).
$$
**For $m\ge6$ at most one triple in each part has $H_*\ge64E$.** For $m=5$ the same conclusion holds if the rounding denominator is doubled. For all $m\ge3$ at most eight such triples occur per original part. This needs no prior ceiling on the heights, even an ineffective one.

We first prove a comparison that permits an auxiliary element in place of the smaller triple. Its existence with the required local data is an extra condition.

## A comparison inside one power class

Let $K$ be a number field and $A,B\in K^\times\setminus\{1\}$ distinct, with $u^m=B/A$ for some $u\in K$. Write $H_A\ge H_B\ge64E$, where $h(A)\le H_A+\log2$ and $h(B)\le H_B+\log2$. At finitely many places choose nonnegative numbers $a_v,b_v$ with sums weighted by $\lambda_v=[K_v:\mathbb Q_p]/[K:\mathbb Q]$ at most $H_A,H_B$ respectively. Elsewhere use zeros. At places with both numbers positive require the following.

* At finite places $|1-A|_v\le e^{-a_v}$, $|1-B|_v\le e^{-b_v}$ and $|1-u|_v<|m|_v$.
* At infinity fix an embedding, require $|\arg u|<\pi/m$ and, when $\min(a_v,b_v)\ge\log 4$, require $|1-A|_v\le4 e^{-a_v}$ and $|1-B|_v\le4 e^{-b_v}$.

Write
$$
 R=H_A/H_B,\qquad
 \theta=\sum_v\lambda_v\min(a_v/H_A,b_v/H_B).
$$
Then
$$
 \boxed{R\ge m(\theta-1/64)-1,\qquad
 \theta\le\tfrac12+\tfrac1m+\tfrac1{64}
    +\frac{1/2+1/m+3/64}{R}.}                                      \tag{1}
$$
The second inequality is most useful for large $R$. For example, if $m\ge6$ and $\theta\ge7/8$ then the two inequalities contradict each other. No independent height limit on $A$ enters this test.

For the first inequality let $l=\min(a_v,b_v)$. At a finite place with $l>0$ the linear term in the expansion of $u^m-1$ strictly dominates the higher terms, so $|u-1|_v\le e^{-l}/|m|_v$. At infinity for $l\ge\log64$ we have $|B/A-1|\le 9e^{-l}$. Taking the principal logarithm using the argument condition gives $|\log u|\le18e^{-l}/m$, hence $|u-1|\le36e^{-l}/m$. Thus
$$
 \theta H_B-\log(64m)\le h(1-u)\le h(u)+\log2,\qquad
 m h(u)\le H_A+H_B+2\log2 .
$$
Indeed $\sum\lambda_v l\ge\theta H_B$, and the loss above primes dividing $m$ is at most $\log m$. Now $\log(128m)+2(\log2)/m\le E$.

## A local Padé estimate

Use the [diagonal polynomials and determinant identity](BinomialPowerGap.md#the-approximation-with-the-prescribed-denominator) with exponent $1/m$. Explicitly,
$$
 P_j(X)=\sum_{i=0}^j {2j-i\choose j}{j+1/m\choose i}X^i,\qquad
 Q_j(X)=\sum_{i=0}^j {2j-i\choose j}{j-1/m\choose i}X^i .
$$
The Taylor identity $Q_j(X)(1+X)^{1/m}-P_j(X)=O(X^{2j+1})$ follows at zero from the cited real remainder. In particular the polynomial
$$
 TQ_j(T^m-1)-P_j(T^m-1)
$$
is divisible by $(T-1)^{2j+1}$ over $\mathbb Q$. Consecutive determinants are nonzero multiples of $X^{2j+1}$ by the same identity and its nonzero first omitted coefficient. The common multiplier $D_j=m^j\prod_{p\mid m}p^{v_p(j!)}\le m^{2j}$ clears all denominators by the block argument in the linked proof. Each unscaled coefficient sum in absolute value is at most $16^j$, using $\binom{2j-i}j\le4^j$ and $\binom{j\pm1/m}i\le\binom{j+1}i$ for $0\le i\le j$.

Put $X=B-1$, $X'=u^m-1$ and $F_j=D_j(uQ_j(X)-P_j(X))$. Whenever $F_j\ne0$ we claim
$$
 \sum_v\lambda_v\min\{a_v,(2j+1)b_v\}
 \le h(u)+j H_B+(2j+1)E.                                        \tag{2}
$$
For each place start with the trivial bound for $|F_j|_v$ given by $\max(1,|u|_v)\max(1,|X|_v)^j$ times $2D_j16^j$ at infinity and one elsewhere. The following gains apply when both weights are positive.

**Finite places.** Here $|u|_v=1$, $|X|_v,|X'|_v<1$ and $|X-X'|_v\le e^{-a_v}$. Substituting $X'$ for $X$ costs at most $e^{-a_v}$ in absolute value. At $X'$ the scaled polynomial is divisible over $\mathbb Z$ by the monic $(T-1)^{2j+1}$, giving a bound $|u-1|_v^{2j+1}$. Together these give the factor
$$
 |m|_v^{-(2j+1)}\exp(-\min\{a_v,(2j+1)b_v\})
$$
on the trivial bound.

**Infinite places.** If $l<\log 256$, a factor $256^{2j+1}$ pays for the entire requested gain. Otherwise $|X|,|X'|\le1/2$ and $|X-X'|\le 8 e^{-a_v}$. On this disk $|x^i-y^i|\le 2|x-y|$ for $i\ge1$. Replacing $X$ by $X'$ therefore costs at most $48 D_j16^j e^{-a_v}$ since $|u|\le2$. On $|T-1|=1/(2m)$ we have $|T^m-1|\le e^{1/2}-1<1$. Divide the scaled polynomial by $(T-1)^{2j+1}$ and use the maximum modulus principle on this circle. Since $|u-1|\le36e^{-l}/m$, its value before division at $T=u$ is bounded by
$$
 3 D_j16^j (72e^{-l})^{2j+1}.
$$
Combining the bounds gives a factor at most $512^{2j+1}\exp(-\min\{a_v,(2j+1)b_v\})$ on the trivial bound.

Finally sum the logs using the product formula, $h(X)\le H_B+2\log2$ and
$$
 2j\log2+\log(2D_j16^j)+(2j+1)\log(512m)\le(2j+1)E .
$$
This proves (2), including $j=0$.

## Choosing the degree

Take $n=\lfloor(R-1)/2\rfloor$. For one of $j=n,n+1$ we have $F_j\ne0$ by the determinant at $X\ne0$. The left side of (2) is at least $\theta H_B\min(R,2j+1)$. For either index
$$
 \theta\min(R,2j+1)-j\ \ge\ (\theta-1/2)R-1/2.
$$
For $j=n+1$ use $j\le(R+1)/2$. For $j=n$ subtract $(\theta-1/2)(R-2n-1)$ from $(\theta-1/2)R+1/2$ and use $0\le\theta\le1$. Hence
$$
 (\theta-1/2)R-1/2
 \le (R+1)/m+(R+3)/64
$$
by (2) and the height of $u$. This is the second inequality in (1).

## Consequences for the parts

For two distinct triples order the heights $H_A\ge H_B$ and use their corresponding factor ratios. The setup of [the gap proof](BinomialHeightGap.md#binomial-classes) makes $A,B$ distinct since each determines the triple at the fixed signs. Take $u=q_B/q_A$ in the notation there. Set $a_v,b_v$ equal to the respective $\log^+|w|_v$. Each weighted sum is exactly its height. The identity $1-A=(\zeta-1)/(w-1)$ and its analogue for $B$ give the local inequalities. The matching residue labels and sectors give the two conditions on $u$, including over primes dividing $m$.

With $s$ primes allowed in $N$, the [rounded proportions](BinomialHeightGap.md#recovering-the-height-gap) with denominator $8(s+1)$ imply $\theta\ge7/8$. Consequently
$$
 m(7/8-1/64)-1\le R\le
 \frac{1/2+1/m+3/64}{7/8-1/2-1/m-1/64}.
$$
The left side increases and the right side decreases with $m$. At $m=6$ these are $133/32$ and $137/37$, incompatible. At $m=5$ replacing 8 by 16 in the rounding gives $\theta\ge15/16$, hence $231/64\le R\le239/71$, again impossible. For the original parts at all $m\ge3$, the two sides at $m=3$ give $101/64\le R\le169/5$. Nine heights would contradict $(101/64)^8>169/5$ by comparing consecutive heights and then the extremes.

In particular the fixed-$(k,m)$ count now follows without a height ceiling. For the original parts the previous label counts give the bound
$$
 3\big(\exp(128 k E)+
 8 k^s (8Dk^3 m^3)^{k^2}(2D m^2)^{k^2} 2^{9(s+1)}\big).
$$
Indeed below $64E$ both $N$ and $V^k$ are smaller than $\exp(64 k E)$. This version uses a larger threshold than the earlier count. Summing it over unbounded $m$ would still require additional input.

## What is needed for one point

For a candidate $A$ alone, an auxiliary $B$ need not come from a triple. Suppose one has a bound $H_B\ge64E$ with $h(B)\le H_B+\log2$, and the stated local comparison with $H_A=h(w)$ and $\theta\ge7/8$ whenever $H_A\ge H_B$. For $m\ge6$ either $A=B$ or $H_A<H_B$. Even in the equality case $h(w)\le H_B+2\log2$ by inversion. A supply of such representatives at the desired scale would therefore suffice. The [fractional ideal construction](SingleBinomialApproximation.md) bounds a representative's height but gives no matching local precision. The [exponent-23 example](CubicPade23.md) obtains a comparison from a separate norm equation and sharpens the constants for its two finite primes.
