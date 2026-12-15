# The recovered trace as a simultaneous denominator

[Record](../research/results/phase.md#the-recovered-trace-as-a-simultaneous-denominator) · [Nine-orbit recovery](CubicTraceRecovery.md) · [Integral basis and parity](CubicReferenceDifference.md#two-small-integers-and-the-denominator) · [Replay](../scripts/verify_cubic_trace_denominator.py)

## A test on one candidate

Keep the [surviving inputs](CubicTraceRecovery.md#decision). Write $P=8388607$, $\theta=\sqrt[3]P$, $g=1+\theta$, $h=-\varepsilon P^j$ with $j\ge1$, $a=1+69j$. We use the primitive equation $Z^{23}=V^3+Ph^{69}$, the size gap $V^3>P^{2.01a}$ and the actual cubic representation
$$
 gc^{23}=V+h^{23}\theta,\qquad 2N(c)=Z.
$$
Take $m=1$ for even $Z$ and $m=2$ for odd $Z$ (a denominator multiplier only). Put
$$
 mc=x+y\theta+z\theta^2,\qquad q=|x|=m|T|/6,
$$
where $T=\operatorname{Tr}(2c)$ is the recovered trace. Then every prime dividing $q$ must admit a root of the fixed polynomial
$$
 F(X)=\sum_{\substack{0\le k\le23\\3\nmid23+k}}
 \binom{23}{k}P^{\lfloor(23+k)/3\rfloor-7}X^{23-k}.
$$
The primes forbidden by this root test have natural density
$\sum_{k=0}^{23}(-1)^k/k!>0.3678$. In fact the root modulo $q$ is prescribed by **two simultaneous continued fractions**. The same phase forces 20 convergents with exact denominators $q,q^2,\ldots,q^5$ and large next partial quotients. This tests an individual trace without comparing two hypothetical points.

## The arithmetic condition on the denominator

The coefficients are integers by the [denominator calculation](CubicReferenceDifference.md#two-small-integers-and-the-denominator). For odd $Z$ all three are odd. Also $x$ is a unit at both primes of $P$ since $V$ is. At any prime $p\mid x$ the multiplier $m$ and $P$ are units. Neither $y$ nor $z$ can vanish modulo $p$. Indeed if just one survives, the quadratic coefficient of $g(y\theta+z\theta^2)^{23}$ is respectively $P^7 y^{23}$ or $P^{15} z^{23}$, a unit. If both vanish the required linear coefficient $m^{23}h^{23}$ is a unit. The argument uses the free power basis, even at 3.

In particular $\gcd(x,yz)=1$. Let $u=yz^{-1}\bmod q$ and let $B(X)$ denote the coefficient of $\theta$ in $g(X\theta+\theta^2)^{23}$. Reducing the actual equation in the basis modulo $q$ gives
$$
 F(u)\equiv0,\qquad z^{23}B(u)\equiv(mh)^{23}\pmod q.             \tag{1}
$$
Indeed the term choosing $k$ copies of $\theta^2$ has exponent $23+k$ before multiplication by $g$, giving quadratic coefficient $P^7 F$. Both congruences use the full denominator. From the [previous coefficient notation](CubicTraceRecovery.md#what-the-reciprocal-identity-supplies), $3x^2-m^2 E/4=3Pyz$, so the product of the two numerators is already determined by the recovered coefficients.

### Why the excluded set has positive density

$F$ is monic of degree 23. Its squarefree factor degrees modulo 2 and 5 are $(1,22)$ and $(2,21)$ respectively. The [replay](../scripts/verify_cubic_trace_denominator.py) checks these by gcd with $X^{p^d}-X$ and the derivative. No proper nonempty subset sum agrees between the two lists, proving irreducibility over the rationals. Its transitive Galois group contains a 23-cycle by Cauchy's theorem and a transposition by raising the Frobenius at 5 to the 21st power. Translating the transposition around the cycle gives the edges of a connected graph since 23 is prime. Thus the group is $S_{23}$.

By [the Frobenius factorization rule and Chebotarev, Lenstra, Theorem 3.1](https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf#page=3), away from the finite discriminant support the primes with no root correspond to permutations without a fixed point. Inclusion-exclusion gives the stated proportion. In particular the possible $q$ form a set of natural density zero among integers. For any finite subset of forbidden primes the surviving proportion is the product of $1-1/p$, tending to zero by divergence of their reciprocal sum (partial summation from positive prime density). This says nothing by itself about density along convergent denominators.

## The archimedean condition on the same integers

Write $M=V^{1/23}$, so $M>10^{13}$ since $\log V>700$. For the phase selected by the previous trace test take $Y_i^{23}=1/(1+\theta_i)$ with real positive $Y_0$ and conjugate $Y_1,Y_2$. Write
$$
 Y_i=A_0+A_1\theta_i+A_2\theta_i^2,\qquad U=A_1/A_0,\quad W=A_2/A_0.
$$
These are real coefficients by conjugation. The [certified phase bounds](CubicTraceRecovery.md#two-coefficients-force-the-third) give $|A_0|>1/7500$ and $|c_i/M-Y_i|\le204 M^{-23/2}=\Delta$. Inverting the three equations with cube roots of unity gives $|A_l|\le\theta^{-l}$ and
$$
 |(x,y,z)_l/(mM)-A_l|\le\Delta/\theta^l.
$$
Thus $M/8000<q\le2M$, the four ratios $U,W,y/x,z/x$ have absolute values below 40, and each of $|U-y/x|,|W-z/x|$ is at most $8000(1/203+40)\Delta<7\cdot10^7 M^{-23/2}$.

For each $1\le d\le5$ and $0\le b\le d$ it follows by telescoping that
$$
 0<\left|U^bW^{d-b}-\frac{y^b z^{d-b}}{x^d}\right|
 <10^{15}M^{-23/2}<\frac1{2q^{2d}}.                           \tag{2}
$$
Here $5\cdot40^4\cdot7\cdot10^7<10^{15}$ and $2^{11}10^{15}<M^{3/2}$. The denominator after reduction is **exactly** $q^d$ by the simultaneous coprimality. We justify strict positivity below.

By Legendre's criterion the displayed fraction is a regular continued fraction convergent of the fixed real target, allowing signed numerators. To recall the criterion, a reduced rational $p/Q$ with $Q>1$ has two finite expansions differing by the last split $a\leftrightarrow a-1,1$. Their preceding convergents lie on opposite sides with denominators $Q'<Q$. Extending each expansion by a real tail greater than one covers the open interval from $p/Q$ to its mediant with that predecessor, of length $1/(Q(Q+Q'))>1/(2Q^2)$. Moreover the error of a convergent with next partial quotient $a_{\rm next}$ exceeds $1/((a_{\rm next}+2)Q^2)$ by the same tail formula. Consequently each of the 20 next partial quotients satisfies
$$
 a_{\rm next}>\frac{q^{23/2-2d}}{4\cdot10^{18}}-2.
$$
For $\log V\ge8\cdot10^{17}$ this exceeds $q^{11-2d}$ even at $d=5$. The two degree-one numerators, with positive denominator, give $u$ in (1) by dividing the first by the second modulo $q$.

### Irrationality for every phase

Over the splitting field of $T^3-P$ the three classes of $g_i=1+\theta_i$ modulo 23rd powers have precisely the constant relation line. Their product is $2^{23}$. The sum-zero plane is irreducible under $S_3$ by subtracting a transposition from any nonconstant vector and permuting the resulting difference. It cannot be in the kernel because the simple roots $6,129,142$ modulo 277 give distinct values among the 12th powers of $1+\theta_i$ at a split place. The relation space persists after adjoining the 23rd roots of unity by taking norms in a degree dividing 22.

Over this enlarged field the multipliers on the three $Y_i$ therefore form the whole plane of triples with product one. Indeed any smaller group would fix an additional monomial, giving an extra relation. Two distinct monomials in the $Y_i$ of equal degree $d\le5$ have distinct characters: the exponent difference would otherwise be constant modulo 23, hence zero by its sum and the degree bound. Eigenvectors of distinct characters are linearly independent. The invertible linear change to $A_0,A_1,A_2$ preserves independence of the degree-$d$ monomials. Therefore no $U^b W^{d-b}$ in (2) is rational.

## Scope

For each of the 23 phases the two convergents of denominator $q$ must pass (1) together. This gives a test using only the recovered trace, norm parity and phase, with $h$ needed for the second congruence. The higher convergents quantify the precision already forced by the equation. They are correlated, so multiplying independent probabilities would be unjustified. The density calculation does not show that the required simultaneous denominators avoid the allowed primes. No contradiction for an actual large candidate follows.
