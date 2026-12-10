# A detecting pair from two cubes outside six

Let $X+Y=H$ be a primitive positive sum of three nonunit powers, with each reduced label independently $4$ or an odd prime. For each term $T$ let $m_T$ be the gcd of its multiplicities at primes above three, zero for empty support. A pair detects if its two $m$-values have gcd at most two.

**Theorem.** If two terms are cubes after removing the factors at 2 and 3, some pair detects, at every height. Consequently the proposed bound on the smallest prime on a second pair holds vacuously with $B=5$. The simultaneous failure has no solutions.

## Choosing the whole cubic target

Assume all pairs fail. The established pair theorem gives three nonempty outside supports, collective gcd one and pairwise coprime pair gcds. The two stripped cubes $L,M$ account for the unique pair gcd divisible by three. Each other pair gcd has a prime factor at least five. Indeed an odd one is greater than two and prime to three, and an even one is twice an odd integer greater than one and prime to three. The primes chosen from the two pairs are distinct. They apply to multiplicities outside six regardless of the original labels. [Pair reduction](../Results.md#two-cubic-targets-in-the-same-equality) · [Even pair gcd](ShallowSquarePairs.md#the-one-remaining-norm)

Write $E$ for the unique even term. Two established tests determine the placements.

* If $E$ is a stripped cube and $3\nmid E$, its cube-free part is $1,2$ or $4$, forcing the odd pair to detect. The same criterion applies when $2,3\mid E$ and its cube-free part is in $\{1,2,3,4,9\}$. It uses Bennett–Vatsal–Yazdani (BVY), Theorem 1.5 with $C=2$ or $3$. The coefficient depth at three on an odd input is zero or at least three. The possible depth-one exception for $C=2$ is absent, and the exceptional target $125$ is odd. [Odd-pair proof](PairedMultiplicities.md#when-the-two-odd-terms-suffice) · [BVY, Theorem 1.5](https://doi.org/10.1112/S0010437X04000983)
* Two odd whole cubes would give a primitive signed sum of two cubes equal to the even whole power, also when the latter is a summand. Chen–Siksek's Theorem 2 covers the small labels, including four, and Proposition 2.1(i) forces an odd target base for a prime label at least 17. The even target already gives their parity normalization. [Chen–Siksek, Theorem 2 and Proposition 2.1](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3)

If three is absent, these tests exhaust the choices. If two and three have different owners, both odd terms must be the stripped cubes. If the even term owns three, that term must be one of the stripped cubes. In either surviving placement there is a **whole cube** $W=c^3$ prime to six, and the **other stripped cube** owns three. Give the latter the signed value $J$ and the third term the signed value $I$ so that

$$ I+J=W=c^3,\qquad W-I=J=Ck^3. $$

Here $C>0$ is cube-free and $k$ is signed. These identities cover the height on any of the three terms. Put $\alpha=v_2(E)$ and $\beta=v_3(J)$. Both are at least three because their owners are genuine whole powers. With different owners $2\mid I$ and $C=3^j$, $j\in\{1,2\}$, since otherwise both odd terms are cubes. With the same owner $2\mid J$ and $C=2^i3^j$, $i,j\in\{1,2\}$, by the odd-pair test. The indices are the respective depths modulo three.

Choose $p\ge5$ from the $|I|,|J|$ pair and $q\ge5$ from the $|I|,W$ pair. Write each signed input as $A x^p$ in the first equation or $A x^q$ in the second, reducing the valuations at 2 and 3 modulo the respective exponent. Each $A$ is positive and power-free for that exponent. The signs go into the odd-degree roots. The three weighted roots in each equation are pairwise coprime. Each input root contains a prime above three, so the absolute product of the two roots exceeds two. For each original label $e_T$, all valuations of its term, including the full depths on $E$ and $|J|$, are still multiples of $e_T$.

## The two levels on the same terms

For signed inputs $U+V=Dz^3$ use BVY's curve $y^2+3Dzxy+D^2Vy=x^3$. Take $(U,V,D,z)=(I,J,1,c)$ at $p$, and $(W,-I,C,k)$ at $q$. In the second orientation one may negate $U,V,z$ together to arrange $V\not\equiv2\bmod3$ as in BVY. This gives a rationally isomorphic curve by negating $y$. Both first inputs are units at three. The affine point $(0,0)$ has order three. [BVY, §2](https://personal.math.ubc.ca/~bennett/paper33.pdf#page=3)

On the first curve $t=J/27$ is integral. The change $(x,y)=(9x',27y')$ gives

$$ y'^2+cx'y'+ty'=x'^3,\qquad \Delta=t^3 I,\qquad c_4=c(c^3-24t)=cI+3ct. $$

At primes of $t$ the invariant $c_4$ is a unit, and the node has tangents $y'(y'+cx')=0$. At primes of $I$, the last expression for $c_4$ is a unit since $3\nmid I$ and $\gcd(I,ct)=1$. Thus the model is minimal and semistable. At three it has good reduction for $\beta=3$ and split multiplicative reduction of minimal discriminant depth $3(\beta-3)$ for $\beta>3$. The displayed type in BVY's §2 Case 4 omits the factor three on $\beta$. The value from $\Delta$ agrees with their residual conductor in Corollary 3.3. At two the curve is split multiplicative if $2\mid J$, and nonsplit multiplicative if $2\mid I$. In the latter case $c,t$ are odd and the reduced nodal cubic is $y'^2+x'y'+y'=x'^3$ with tangent cone $v^2+uv+u^2$ at $(1,1)$.

At every $\ell\ge5$ dividing $IJ$ the minimal discriminant depth is $v_\ell(I)$ or $3v_\ell(J)$, a multiple of $p$. At the characteristic $p$ itself a multiplicative Tate parameter is therefore a unit modulo $p$th powers, giving finite flatness also after the unramified splitting twist. In the good case finite flatness follows from good reduction. In BVY Lemma 3.4, $p$ divides none of the three normalized coefficients, so the characteristic contributes no level factor. The same coefficient check holds at $q$ for the second curve. In **both** orientations BVY Lemma 3.1 gives absolute irreducibility for every comparison prime at least five. Its nonunit exceptions at five and seven have absolute input-root product two. [BVY, Lemmas 3.1 and 3.4](https://personal.math.ubc.ca/~bennett/paper33.pdf#page=6)

Writing $[S]$ for the indicator of $S$, the required weight-two, trivial-character levels are as follows. The second column uses the actual full depths in the first model. For the third column, $3\mid C$ contributes $3^5$. If $2\mid C$ the additive conductor contributes $2^2$, and if $2\mid I$ the even second input gives split multiplicative reduction and contributes $2$ precisely when $q\nmid\alpha$. [BVY, Lemma 2.1, Corollary 3.3 and Lemma 3.4](https://doi.org/10.1112/S0010437X04000983)

| Owners | Level at $p$, target $W$ | Level at $q$, target $J$ |
| --- | --- | --- |
| $2\mid I,\ 3\mid J$ | $2^{[p\nmid\alpha]}3^{[p\nmid(\beta-3)]}$ | $2^{[q\nmid\alpha]}3^5$ |
| $6\mid J$ | $2^{[p\nmid\alpha]}3^{[p\nmid(\beta-3)]}$ | $2^2 3^5$ |

For $\ell\ge5$ different from $p,q$, both models are multiplicative if $\ell\mid I$. At a prime of $J$ only the first is multiplicative, and at a prime of $W$ only the second is. Removed multiplicative primes allow the corresponding signed trace $\pm(\ell+1)$ modulo the respective coefficient prime. Even allowing both signs and arbitrary coefficient fields, the first level divides six. The curve $X_0(6)$ has index 12, four cusps and zero elliptic points, hence genus zero. Pullback gives zero weight-two cusp space at every divisor of six. BVY Proposition 4.1 gives precisely this contradiction under the verified root hypotheses. Thus the joint comparison is empty for either ownership. [BVY, Proposition 4.1](https://personal.math.ubc.ca/~bennett/paper33.pdf#page=8) · [Level-six counts](../lean/SquarePairDetection.lean)

## The radical in every remaining failure

Let $a<b<c$ here denote the three sorted pair gcds in any failure. None is divisible by three, by the theorem. Each has a prime divisor at least five, using the even-edge result, and the three prime divisors are distinct. Hence $a\ge5,\ b\ge7,\ c\ge11$. In particular a possible edge ten cannot lower the third bound, since only two primes at least five are smaller than eleven.

On the three terms the outside multiplicities are divisible by $ab,ac,bc$ respectively, up to permutation. Their coprime outside radicals are bounded by the corresponding roots. All three terms are at most $H$, with both summands strictly smaller. Therefore, for $R=\operatorname{rad}(XYH)$,

$$ R < 6H^{1/(ab)+1/(ac)+1/(bc)}\ \le\ 6H^{23/385}. $$

The established support floor $R>10^7$ gives $R^{63}>6^{385}$. As $385-14\cdot23=63$, the displayed inequality implies **$H>R^{14}$**. Thus every primitive three-power sum with $H\le R^{14}$ has a detecting pair, for every reduced signature and placement. Above this range failure requires at most one stripped cube as well as the radical inequality. The existence of the pair supplies reciprocal multiplicity witnesses and leaves a contradiction from those witnesses open. [Earlier radical argument](BoundedRadicalQuality.md#the-fifth-power-exclusion) · [Verified support floor](FullConjecture.md#what-the-complete-support-tables-decide) · [Lean arithmetic and placement checks](../lean/CubicPairDetection.lean)
