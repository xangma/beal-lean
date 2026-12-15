# A finite exclusion for the simultaneous trace denominator

[Record](../research/results/phase.md#finite-exclusion-for-the-simultaneous-trace-denominator) · [Replay](../scripts/verify_cubic_denominator_cutoff.py) · [Denominator theorem](CubicTraceDenominator.md) · [Phase recovery](CubicTraceRecovery.md)

## Result

Take the [surviving exponent-23 inputs](CubicTraceDenominator.md#a-test-on-one-candidate). Thus $P=8388607$, $\theta=\sqrt[3]P$, $a=1+69j$, $j\ge1$, $h=-\varepsilon P^j$ for either sign, and $V^3-\varepsilon P^a=Z^{23}$ with $V,P,Z$ pairwise coprime positive integers. Use the review's size and class conclusions
$$
 V^3>P^{2.01a},\qquad (1+\theta)c^{23}=V+h^{23}\theta,
 \qquad c\in\mathbb Q(\theta),\quad 2N(c)=Z.
$$
For $m=1$ if $Z$ is even and $m=2$ otherwise, write $mc=x+y\theta+z\theta^2$ and $q=|x|$. Then
$$
 \boxed{q>2^{145000},\qquad V>2^{3334977}>10^{1000000}.}
$$
This is a lower bound conditional on the stated branch. No candidate beyond the endpoint is tested.

## Projecting the common denominator

Put $M=V^{1/23}$. The [archimedean estimate](CubicTraceDenominator.md#the-archimedean-condition-on-the-same-integers) gives $M>10^{13}$ and $M/8000<q\le2M$. For one of the 23 phases, both $|U-y/x|$ and $|W-z/x|$ are below $7\cdot10^7 M^{-23/2}$. The targets are $U=A_1/A_0$, $W=A_2/A_0$ where the real $A_i$ interpolate
$$
 A_0+A_1\theta_i+A_2\theta_i^2=Y_i,\qquad Y_i^{23}=(1+\theta_i)^{-1}.
$$
Here $\theta_i=\theta\zeta^i$ for $\zeta=(-1+\sqrt{-3})/2$ with positive imaginary part, $Y_0>0$ and $Y_2=\overline{Y_1}$. Summing the two approximations uses their **same** denominator. With $p=\operatorname{sgn}(x)(y+z)$ and $S=U+W$ we get
$$
 |qS-p|<2^{39}q^{-21/2},
$$
since $14\cdot10^7\cdot2^{23/2}<2^{39}$. We need no coprimality of $p,q$ and no assumption about the distribution of their primes.

## Four certificates per phase

For each closed band $2^l\le q\le2^u$, the replay finds integers $A,B,C,D$ satisfying
$$
 |AD-BC|=1,\quad 2^u<|A|<2^{\lfloor21l/2\rfloor-42},
 \qquad |AS+B|<2^{-u-2}.
$$
Consequently $Ap+Bq$ cannot vanish, since $\gcd(A,B)=1$ and $0<q<|A|$. But
$$
 |Ap+Bq|\le |A|\,|p-qS|+q|AS+B|<1/8+1/4.
$$
This excludes the entire band by one integer determinant.

| $l$ | $u$ | Phases checked | Observed multiplier bit lengths |
|---:|---:|---:|---:|
| 30 | 180 | 23 | 239–249 |
| 180 | 1600 | 23 | 1681–1698 |
| 1600 | 15500 | 23 | 15839–15900 |
| 15500 | 145000 | 23 | 148179–148351 |

The bands overlap at their endpoints and $q>10^{13}/8000>2^{30}$. Hence $M\ge q/2>2^{144999}$, giving the stated bound by raising to the 23rd power and using $2^{10}>10^3$.

## Verification and limits

Run `uv run scripts/verify_cubic_denominator_cutoff.py` with assertions enabled. The script pins python-flint 0.8.0 and uses 302000-bit Arb and Acb ball arithmetic. It takes a principal complex 23rd root for the first $Y_1$ and multiplies successively by $\exp(2\pi i/23)$. Inverse Fourier interpolation gives the enclosure
$$
 S=\frac{(Y_0+2\Re(\bar\zeta Y_1))/\theta+
 (Y_0+2\Re(\zeta Y_1))/\theta^2}{Y_0+2\Re Y_1}.
$$
The code checks the denominator is bounded away from zero. A recursive Euclidean reduction on leading bits of the rational midpoint only proposes the integers. Each determinant and multiplier comparison is checked exactly, and each residual inequality is checked against the **full ball**. The argument does not rely on the proposed fractions being convergents. The observed length ranges are diagnostic.

The exclusion is finite. It neither supplies a uniform upper bound for $q$ nor proves that higher simultaneous denominators must fail the earlier polynomial congruences. It also does not reach the separate nine-orbit uniqueness threshold $\log V\ge8\cdot10^{17}$.
