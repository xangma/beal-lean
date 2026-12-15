# The height exceeds the cube of the radical on the square branch

**Theorem.** Let $X+Y=H$ be positive and primitive, with each term a nonunit integer power of exponent at least three. Put $R=\operatorname{rad}(XYH)$. If every prime $\ell\ge5$ dividing $XYH$ has even multiplicity, then $H>R^3$. At every height this branch excludes a whole sixth power, a repeated reduced label, and the label set $\{3,5,7\}$. Thus a cube can occur only on the nonsquare even summand. [Height record](../research/results/squares.md#square-branch-height-exceeds-the-cube-of-the-radical) · [Label record](../research/results/squares.md#possible-prime-labels-on-the-square-branch)

The odd terms are coprime squares. Indeed their product is $1$ or $-1\bmod8$ since the even term is divisible by eight. Its only possible nonsquare class is $3$ times an odd square, which is $3\bmod8$. The odd squares cannot sum to a multiple of eight, so one is the height. The established fourth-power exclusion leaves only odd prime labels, and taking the positive square root of an odd prime power that is a square retains that label. Up to summand exchange the equation is therefore
$$
 A^{2r}+B^e=C^{2s}=H,\qquad B=dv^2,\qquad d\in\{1,2,3,6\},
$$
with $A,C>1$ odd, $B>1$ even and $A,B,C$ pairwise coprime. The bound on $d$ follows because $e$ is odd. All four values of $d$ are included. [Odd squares and repeated primes](SquareProductDescent.md#which-labels-remain) · [Fourth powers at arbitrary height](SquareBranchRationalPoints.md)

## Repeated cubes

If both odd terms are cubes, the even term is a signed sum of two coprime nonzero cubes with target base $B$. Chen–Siksek's Theorem 2 covers the prime labels $3,5,7,11,13$. For each prime $e\ge17$, Proposition 2.1(i) forces the target base odd. Its normalization that the product of the first cube base and the target base be even already holds here. [Chen–Siksek, Theorem 2 and Proposition 2.1](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3)

If the even term and an odd term are cubes, designate the latter as $u^6$. Write the other odd square as $t^2$. According to which odd term is the height, $t^2+\delta B^3=u^6$ for $\delta=\pm1$. Hence $(-\delta B/u^2,t/u^3)$ lies on $y^2=x^3+1$. Its rational group is cyclic of order six, with affine points $(-1,0),(0,\pm1),(2,\pm3)$. For example, clearing the reduced denominators $x=m/h^2$, $y=j/h^3$ gives $j^2-m^3=h^6$. Proposition 13 below at exponent three gives $(m,|j|,h)=(2,3,1)$ when $mj\ne0$; the two axes give the other affine points. The point $(2,3)$ has order six. In our equation $x=-1$ gives $t=0$, $x=0$ gives $B=0$, and $x=2$ requires $B=2u^2$, $t=3u^3$, $\delta=-1$. Primitivity forces $u=1$, giving $1+8=9$. [Rational group, 36.a4](https://www.lmfdb.org/EllipticCurve/Q/36/a/4) · [Independent PARI replay](../scripts/verify_square_branch_cube_radical.py)

## The signed power classifications

Bennett–Chen–Dahmen–Yazdani, Proposition 13, determine all coprime nonzero integers $j,b,c$ satisfying $j^2+\delta c^n=b^6$ for either sign and any integer $n\ge3$. The only case has $n=3$, $|j|=3$, $|b|=1$, $\delta c=-2$. An odd sixth power has the other odd square on the opposite side. An even sixth power has the odd height on the opposite side. In either case move the sixth power to the right. The square has positive sign and the third term keeps its whole power with sign $\delta$. The three roots are pairwise coprime and $|b|>1$. This excludes every sixth power, even when the original presentation used a different label there. A repeated cube would give a sixth power on an odd term. The Bennett–Skinner exclusion for repeated primes at least five then proves that every reduced presentation has distinct odd prime labels. [Bennett–Chen–Dahmen–Yazdani, §3.2, Proposition 13](https://personal.math.ubc.ca/~bennett/BeChDaYa-IJNT-2015.pdf#page=10) · [Bennett–Skinner application including exponent seven](SquareProductDescent.md#which-labels-remain)

For labels $\{3,5,7\}$, first suppose the fifth power is a square. This includes an even fifth power when $d=1$. The term is $K^{10}$ for $K>1$. Give its square positive sign, absorbing either remaining sign into the cube and seventh-power bases. This gives a primitive signed solution of $x^2+y^3=z^7$ with $|x|=K^5$. Poonen–Schaefer–Stoll's complete list has five possible $|x|$ when $xyz\ne0$, namely $3,71,2213459,15312283,21063928$. They lie strictly between consecutive fifth powers with lower bases $1,2,18,27,29$, respectively. [Poonen–Schaefer–Stoll, Theorem 1.1](https://math.mit.edu/~poonen/papers/pss.pdf#page=1)

If the fifth power is nonsquare, it is the even summand $(dv^2)^5$, where $d\in\{2,3,6\}$. The other terms are $U^6$ and $V^{14}$ for odd nonunits $U,V$. The two possible heights give
$$
\begin{aligned}
 U^6+(dv^2)^5=V^{14}&\quad\Longrightarrow\quad (V^7)^2+(-dv^2)^5=U^6,\\
 V^{14}+(dv^2)^5=U^6&\quad\Longrightarrow\quad (V^7)^2+(dv^2)^5=U^6.
\end{aligned}
$$
The full $dv^2$ stays inside the fifth power, so the integer roots $V^7,\pm dv^2,U$ remain pairwise coprime. Proposition 13 excludes both signs. In its proof at five, the finite test at 31 for equation (5) gives traces $-7,-4,2,8$ in the good case, or $\pm32\bmod5$ in the multiplicative case. The two level-54 newforms have trace $5$. The replay checks these finite data; the level lowering and the classification are the published theorem. The exclusion on the square branch is independent of Chocian's preprint on the unrestricted signed $(3,5,7)$ equation. [Bennett–Chen–Dahmen–Yazdani, §3.2](https://personal.math.ubc.ca/~bennett/BeChDaYa-IJNT-2015.pdf#page=8) · [Arithmetic replay](../scripts/verify_square_branch_cube_radical.py) · [Scope of the preprint](ReciprocalRadical.md)

## The radical inequality

Write $\sigma=1/r+1/e+1/s$. The same integer terms give $R=\operatorname{rad}(Ad v C)\le dAvC$. Since $A^{2r}<H$, $dv^2<H^{1/e}$ and $C^{2s}=H$, one has $R^2<dH^\sigma$ with arbitrary multiplicities, including at two and three. The only triple of distinct odd primes below eleven is $\{3,5,7\}$, with $\sigma=71/105$. For every other triple the sorted indices dominate $(3,5,11)$ coordinatewise. Thus
$$
 \sigma\le \frac{103}{165}=\frac23-\frac7{165},
 \qquad R^{330}<d^{165}H^{103}.
$$
Here $H\ge2^{80}$ by Sikora's verified range. Below that height every nonunit label is below 80, and none of the listed primitive Fermat–Catalan triples consists of three powers of exponents at least three. Distinct odd labels satisfy the required reciprocal-sum hypothesis. Hence $d^{165}\le6^{165}<2^{495}<2^{560}\le H^7$. This gives $R^{330}<H^{110}$ and therefore $R^3<H$. Equivalently, imposing $H\le R^3$ before the signed classifications would have forced precisely the candidate $\{3,5,7\}$, which they exclude in every placement. [Sikora, §2](https://arxiv.org/pdf/2410.21552#page=2) · [Height-floor application](FullConjecture.md#a-height-estimate-that-would-suffice) · [Formal arithmetic](../lean/SquareBranchCubeRadical.lean)

Consequently a primitive counterexample with $H\le R^3$ would have a prime $\ell\ge5$ of odd multiplicity in $XYH$. The branch with such a prime, and the even-multiplicity branch at $H>R^3$ under the proved label restrictions, remain open.
