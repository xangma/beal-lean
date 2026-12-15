# One simultaneous denominator per cubic phase

[Record](../research/results/phase.md#one-simultaneous-denominator-per-cubic-phase) · [Finite certificates](CubicDenominatorCutoff.md) · [Trace denominators](CubicTraceDenominator.md) · [Replay](../scripts/verify_cubic_phase_uniqueness.py)

## Uniform decision

For each of the 23 fixed pairs $(U,W)$ in the [denominator theorem](CubicTraceDenominator.md#the-archimedean-condition-on-the-same-integers), there is **at most one** primitive integer triple $(q,p,r)$ with
$$
 q\ge 2^{30},\qquad
 \max(|U-p/q|,|W-r/q|)<2^{38}q^{-23/2}.                         \tag{1}
$$
Here primitive means $\gcd(q,p,r)=1$. No upper bound on $q$ or ratio of successive heights is assumed. This is an explicit count, independent of ineffective finiteness theorems. It does not locate the possible exception.

In particular take $P=8388607$, $\theta=\sqrt[3]P$, $a=1+69j$, $j\ge1$, $h=-\varepsilon P^j$. Use the surviving primitive branch
$$
 Z^{23}=V^3+Ph^{69},\quad V^3>P^{2.01a},\quad
 (1+\theta)c^{23}=V+h^{23}\theta,\quad c\in\mathbb Q(\theta),\quad 2N(c)=Z.
$$
There are **at most 22 candidates in total** across all $j$ and both signs on this branch. This uses neither prescribed orbit data nor any upper cutoff.

## A degree-23 target at every embedding

Write $\theta_i=\zeta^i\theta$ with $\zeta$ a primitive cube root of unity, $K=\mathbb Q(\theta,\zeta)$ and $g_i=1+\theta_i$. For the fixed phase, $Y_i^{23}=1/g_i$, $Y_0>0$, $Y_2=\overline{Y_1}$, and
$$
 Y_i=A_0(1+\theta_i U+\theta_i^2 W).
$$
We have $1/2<|Y_i|<1$, $|A_0|\le1$ by averaging, and $|U|,|W|<40$ by the [previous bounds](CubicTraceDenominator.md#the-archimedean-condition-on-the-same-integers).

The [four determinant bands](CubicDenominatorCutoff.md#four-certificates-per-phase) apply to (1) directly since $|q(U+W)-(p+r)|<2^{39}q^{-21/2}$. Thus $q>2^{145000}$. Put
$$
 L_i=q+p\theta_i+r\theta_i^2,\qquad u=L_0/L_1,\qquad B=g_1/g_0 .
$$
At every embedding of $K$, indices 0 and 1 go to distinct indices $i,j$. We have
$$
 |L_i|<2^{21}q,\qquad |u^{(i,j)}-\beta|<q^{-11},\qquad
 \beta=Y_i/Y_j,\qquad \beta^{23}=g_j/g_i.
$$
Indeed $|L_i/q-Y_i/A_0|<2^{54}q^{-23/2}$ since $\theta+\theta^2<2^{16}$. Thus $|L_j/q|>1/4$ and $|\beta|<2$, giving the ratio estimate. The point is that **two** triples for this pair approach the same root at each embedding, though the chosen root varies with the embedding.

Also $B$ is not a 23rd power in $K$. At 277 the three simple cubic residues $6,129,142$ give 12th powers $236,175,236$ of the $g_i$. Choose an embedding into $\mathbb Q_{277}$ with the first two assigned to $\theta_0,\theta_1$ by simple lifting (their ratio is a primitive cube root). A unit 23rd power would have 12th power one modulo 277. Thus $u^{23}\ne B$.

## An auxiliary polynomial with a controlled derivative

For each integer $n\ge1$ put $D=23n+3$ and let
$$
 I=\{23l+s:0\le l\le n,\ 0\le s\le3\},\quad
 d_i=\prod_{j\in I,\ j\ne i}(i-j),\quad
 a_i=\operatorname{lcm}_{j\in I}|d_j|/d_i .
$$
The $a_i$ are signed integers of absolute value at most $2^{16D}$. In fact for $p^k\le D$, counts of indices congruent to $i$ modulo $p^k$ vary by at most four as $i$ varies. For $p\ne23$ this follows from the four progressions. For $p=23$ only the progression of $i$ contributes, giving variation at most one after dividing the differences by 23. Subtracting one for the index itself and summing over $k$ proves $|a_i|\mid\operatorname{lcm}(1,\ldots,D)^4$. The latter lcm before taking its fourth power is at most $2^{4D}$ by rounding $D$ up to a power of two and iterating
$\operatorname{lcm}(1,\ldots,2m)\mid\operatorname{lcm}(1,\ldots,m)\binom{2m}m$.
Each prime power in $(m,2m]$ supplies a carry in the binomial valuation.

Form the integral polynomial over $K$
$$
 F(X,Y)=\sum_{i=23l+s\in I} a_i g_0^l g_1^{n-l} X^i Y^{3-s}
       =\sum_{s=0}^3 P_s(X)Y^{3-s}.
$$
For each $\beta^{23}=B$, $F(X,\beta)$ vanishes to order $4n+3$ at $X=\beta$. Substituting $X=\beta(1+t)$ leaves the common factor $g_1^n\beta^3$ times $\sum_i a_i(1+t)^i$. The coefficients through order $4n+2$ vanish and the next is nonzero by Lagrange interpolation since $\sum_i f(i)/d_i$ extracts the leading coefficient in degree $|I|-1$ for $\deg f\le |I|-1$. Apply it to $f(i)=\binom{i}{k}$.

The determinant of the four columns $P_s$ with rows of divided derivatives of orders 0 through 3 is a nonzero constant times $(X^{23}-B)^{4n}$. Its degree is $\sum_s(23n+s)-6=92n$ with nonzero leading coefficient by the Vandermonde on the four distinct degrees. At each root $\beta$ replace the last column by the corresponding combination $F(X,\beta)$, preserving the determinant. Each entry of that column vanishes to order at least $4n$. This accounts for the entire degree. Consequently for **any** $v\in K$, one of $F_t(u,v)$ for $0\le t\le3$ is nonzero, where $F_t=\partial_X^t F/t!$.

## Comparing two arbitrary heights

Suppose two distinct triples satisfy (1), with denominators $q\le Q$. They differ as rational pairs by primitivity. In a differing coordinate
$$
 (qQ)^{-1}\le |p/q-p'/Q|<2^{39}q^{-23/2}
$$
using $r$ instead if necessary. Thus $R=\log Q/\log q>10$. Let $v=L'_0/L'_1$ be the second ratio and choose $n=\lceil R/5\rceil\ge3$. Then $5(n-1)<R\le5n$.

Take the nonzero derivative above. At any embedding, translate both variables by its $\beta$. The sum of absolute coefficients of $F_t(\beta+X,\beta+Y)$ is at most $2^{22D}$. Indeed the original sum is bounded by $(4n+4)2^{16D}205^n\le2^{18D}$, divided differentiation costs at most $2^D$, and translation costs $3^{D+3}\le2^{3D}$. Terms independent of the second variable have first degree at least $4n$ by contact. All other terms gain at least one factor of the second error. Hence
$$
 |F_t(u,v)|\le2^{22D}\max(q^{-44n},Q^{-11})
$$
at **every** embedding, interpreting all quantities there. Clearing denominators gives the nonzero algebraic integer $L_1^D (L'_1)^3 F_t(u,v)$ with each absolute value at most
$$
 2^{50D}q^{D+3R-\min(44n,11R)}\le 2^{1200n}q^{-2n}<1 .
$$
Here $D\le24n$, $44n-D-3R\ge6n-3$ and $11R-D-3R>17n-43\ge2n$. This contradicts the nonzero integral norm, proving the count in (1).

## Application and the single-point barrier

The [normalized triple](CubicTraceDenominator.md#the-archimedean-condition-on-the-same-integers) of a candidate is $(|x|,\operatorname{sgn}(x)y,\operatorname{sgn}(x)z)$, primitive by the coefficient congruence. It satisfies (1) since $7\cdot10^7\,2^{23/2}<2^{38}$. A rational pair fixes $c$ up to rational scale. The ratio of the constant and linear coefficients of $gc^{23}$ then fixes $V/h^{23}$, recovering $j$ and the sign by coprimality and positivity, hence $V,Z$. The [centered phase](CubicPadeInfinity.md#gain-when-t-is-zero) is excluded because it would give $H=\log V\le1.31X+72$ for $X=a\log P/3$, whereas $H>2.01X$ and $X\ge70\cdot5.314$. Thus at most 22 remain.

The argument requires two distinct triples. On reusing one point, either a comparison polynomial restricts to zero on the diagonal, or its diagonal restriction $G(X)\in K[X]$ of degree $d$ has contact at most $d/23$ at $\beta$. Indeed $X^{23}-B$ is irreducible by taking norms and using Bézout in any purported smaller root degree. Contact $k$ forces divisibility by $(X^{23}-B)^k$. Against the direct cost $q^d$ even the full exponent $23/2$ furnished by (1) credits at most $q^{-d/2}$ in the leading power comparison. The ceiling is attained by powers of the minimal polynomial. This limitation concerns that diagonal contact estimate, leaving additional cancellations and arithmetic conditions open. The explicit count gives no effective upper bound for a lone denominator and no all-denominator exclusion.
