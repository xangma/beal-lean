# Spectral losses for three power factors

[Record](../research/results/abc.md#spectral-loss-for-three-power-factors) · [Lean arithmetic](../lean/SpectralFactors.lean) · [Earlier factor bound](OrdinaryTest.md) · [Shared Bézout relation](AbcVanishing.md)

**Why count small prime orders?** A prime occurring to order one, two or three in a term cannot come from its fourth or higher power factor. It has to occur in the leftover factor. We use this observation to bound the cost in OpenAI’s comparison by the distinct primes in the leftovers. The application below depends on that comparison. Its arithmetic is separate from the earlier vanishing argument.

## A bound sensitive to low orders

Let $0<X\le Y$, $X+Y=H$ and $\gcd(X,Y)=1$. Use natural logarithms, $h=\log H$, $N=XYH$ and
$$
\Delta=0.10729-1/12=7187/300000,\qquad
e(1)=3/8,\quad e(2)=1/4,\quad e(3)=1/8,\quad e(m)=0\text{ otherwise}.
$$
Using the written spectral estimates specified below, we obtain
$$
 \Delta h < C+E,\qquad E=\sum_{p\ge5}e(v_p(N))\log p .
$$
Take $C=1.384$ in general, or $C=0.679$ if $v_2(N),v_3(N)\notin\{1,2\}$. This is a coarse inequality for rational triples. Its interest is the zero price from order four onwards.

Write $(X,Y,H)=(W_iU_i^{d_i})_{i=1}^3$ with positive integer factors and $d_i\ge1$. Put $r(n)=\log\operatorname{rad}(n)$ with $r(1)=0$. Then
$$
 E\le R=\tfrac38 r(W_1W_2W_3)+\sum_i e(d_i)r(U_i).
$$
Indeed each prime in $N$ occurs in only one term. If it divides $W_i$, the first price covers it. Otherwise its order is $d_i v_p(U_i)$ and $e$ is decreasing on positive integers. This needs no coprimality within a term. Lean checks the primewise inequality and its finite sum.

For instance, if all $d_i\ge4$ and $\operatorname{rad}(W_1W_2W_3)^{33}\le H$, then $h<110$, or **$h<54$** with the extra condition at 2 and 3. Subtract $3h/(8\cdot33)$ from the left. The latter bound lies below $80\log 2$ but the search for perfect powers does **not** exclude general factorizations. Neither conclusion needs the vanishing certificate. The Lean theorem `fourthOrHigher` proves both implications from the spectral inequality and the support sum, indexed by the primes at least five dividing the product.

## Source and extension

Equation and lemma numbers here refer to OpenAI, [*Beal's conjecture and primes of order three*](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf), in particular sections 3–7. Its global input is [*Absolute spectral height inequalities on the projective line*, Theorem 3.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf). The cover, flags, gain formulas, first-order calculus and high-order estimates belong to those authors. We apply them also to orders one and two on the degree-twelve cover. The following derivation is a written argument. External verification of Beal does not certify this extension.

Use the paper's $A=H,B=X,C'=Y$ (the prime on $C'$ distinguishes it from our constant). On its cover $\mathcal X$, take $t^4=-B/C'$ and $U^3=i(1+t)/(1-t)$. The marks from (3.2) are nonrational by Lemma 3.1 for any such sum. In (4.6) take the rate $G=0.10729$ on $A$. Write $\lambda$ for the mean loss, the target $Gv(A)$ less the mean gain **including** the finite height correction $\delta$. Equations (4.4), (4.6) and the $a_T=1$ calculation of Lemma 7.2 give
$$
 \Delta h < 0.368+\tfrac14\log3-0.31891+\sum_p\overline\lambda_p\log p ,
$$
with normalized place averages. The archimedean calculation only uses the normalized magnitudes. Lemma 7.1 itself assumes higher orders, so we return to (4.6).

### Primes greater than three

Take $p\ge5$ and $m=v_p(N)$. For $m=0$ or $m\ge3$ use Lemma 5.3 as in the proof of Lemma 7.1. The order-three loss is at most $3(G-0.10009)=0.0216$ on $A$ or $1/8$ elsewhere. For $m\ge4$ the incremental gain on $A$ exceeds $G$ and the other terms cost zero.

For $m=1,2$ all extensions used here are tame. If $p\mid BC'$, the argument in the last paragraph of Lemma 5.3 uses $T=t$ or $1/t$ of valuation $m/4$. Both $1\pm T$ are units and $v(\partial T)\ge m/4-1$ by Lemma 4.1. The unit cube root and an integral chart preserve this lower bound. Lemma 5.2 at weight zero costs at most $(4-m)/8$.

If $p\mid A$, half the points have $t$ near $1$ or $-1$. There $U$ or $1/U$ has valuation $m/3$, so the same argument costs at most $(1-m/3)/2$ on that half. On the other half $t$ approaches $\pm i$ and the contact with a flag is $m$ by (3.3). Tameness allows $d=m-1$ in (4.8). For $m=1$ use weight zero. For $m=2$ take $c=2,d=1,w=1/2$, giving $z_1=2,z_2=4$ in (5.3). Thus
$$
 3g_j/2=(\log2-S_j)/2+1/4>1/4
$$
since $S_j<0.622$. This saves at least $1/12$ in the whole mean. Consequently the loss is bounded by
$mG+(1-m/3)/4-\mathbf1_{m=2}/12\le e(m)$.

### The two small primes

For $m=0$ or $m\ge3$, Lemmas 6.2 and 6.5 give upper bounds $7/24$ and $5/36$ at 2 and 3 respectively. It remains to treat $m=1,2$. Use Lemma 4.1 throughout, with compatible brackets for products and integral errors for polynomial relations. In an integral chart write $v(\partial s)\ge-\ell$ and use Lemma 5.2 with zero weight.

**At 2**, if $2\mid BC'$, take $T$ as above. As in Lemma 6.2, $v(\partial T)\ge m/4-3$ from $T^4$. The factor 2 in the derivative of the fractional linear expression recovers one unit. Since $v(\partial i)\ge-1$, the cube root is a unit and the chart has unit determinant, we may take $\ell=2-m/4$. The loss is at most $\ell/2-1/3\le13/24$.

If $2\mid A$, $v(1\pm t)=a=m/4$. Indeed $t$ reduces to 1 and in the expansion of $(1+x)^4-1$ an order above $1/2$ for $x$ forces order above 2, while at or below $1/2$ the fourth power is uniquely minimal. The unit $t^4$ has integral logarithmic coefficient, so $v(\partial t)\ge-2$. In the difference of the logarithmic coefficients of $1+t$ and $1-t$, the main term is $2\partial t/(1-t^2)$ and errors have valuation at least $-a$. Hence $v(\partial\log U)\ge-1-2a$. Here $U$ is a unit, so take $\ell=1+2a$. The correction is $a/3$. The loss is at most $mG+1/6+m/6\le0.71458$.

**At 3**, if $3\mid BC'$, $v(\partial T)\ge m/4-1$ and $U^3$ reduces to $\pm i$. Taking the cube root costs one unit and (6.2) recovers half. Thus $\ell=3/2-m/4$, costing $\ell/2-1/9\le37/72$.

If $3\mid A$, $t$ lies in an unramified extension by simple-root lifting. On the half near $\pm1$, take $U_0=U$ or $1/U$ of valuation $m/3$. Its cube is unramified, so $v(\partial\log U_0)\ge-2$. Equation (6.2) gives $\ell=3/2-m/3$. On the other half $U^3$ is an unramified unit, so $v(\partial U)\ge-1$. On the quarter with $U$ reducing to $-1$, (6.2) gives $\ell=1/2$. On the last quarter the minimum row valuation is $b=e(U)$ in the paper's notation. Write the integral chart as $sD=F$ with $v(D)=b$. The polynomial rule and $v(\partial\zeta)\ge-1/2$ give $\ell=1+b$. The height correction $b$ reduces that quarter's net cost to at most $7/18$. The total loss is bounded by
$$
 mG+\tfrac14\left(2((3/2-m/3)/2-1/9)+5/36+7/18\right)<1/2 .
$$
Using $\log 2<0.693148$ and $\log 3<1.098613$ in the global inequality with the two pairs of bounds gives the stated constants. The [small-prime Lean module](../lean/SpectralSmallPrimes.lean) checks the arithmetic and logarithm bounds using mathlib. The logarithm bounds also follow for example by summing $2\sum_{j=0}^{11}x^{2j+1}/(2j+1)$ with $x=(n-1)/(n+1)$ and bounding the tail by $2x^{25}/(25(1-x^2))$.

## What combines with shared Bézout?

Use the same factors in [the vanishing construction](AbcVanishing.md#coordinates-chosen-after-the-auxiliary-prime). Its excluded integer $P_0=U_1U_2U_3YH$ ensures that $q$ is a unit at each prime of every active test. At any such prime $v_p(A_f/q^{b_f})=v_p(A_f)$ by `scaled`. Thus we can compute the prices of the $U_i$ from their scaled tests at these primes. Keep $W_i$ unscaled, including any factor of $q$ in $W_1$. Recover the original integers before forming the cover. The scaled coordinates by themselves need not sum to $H$.

Under the **additional** conditions $1\le d_i\le512$, $(\prod_i W_iU_i)^{105}\le H^{71}$ and the two [project 11 inputs](AbcPowerSlots.md#source-and-external-inputs) with the written specialization and transport of [the earlier argument](OrdinaryTest.md), both estimates apply. Thus
$$
 h < \min\left(2^{10603537275271177900005},(C+R)/\Delta\right).
$$
This is an intersection of bounds. The spectral estimate stands on its own. The Bézout identity makes the common denominator invertible in the auxiliary evaluation, but its rescaling leaves the prime orders unchanged. No extra spectral gain follows from counting those orders again. To improve the rational $abc$ exponent one would need, for example, a new global comparison that controls the order-one contribution at much lower cost. This calculation supplies no such comparison, and we make no claim of priority.
