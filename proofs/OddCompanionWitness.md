# An odd valuation away from a companion exponent

Let $X+Y=H$ be a positive primitive sum of three nonunit integer powers of exponents at least three. Put $T=XYH$ and $R=\operatorname{rad}(T)$. Call $(p,\ell)$ a witness if a whole term is a $p$-th power for a prime $p\ge5$, and $\ell\ge5$ is a prime on a different term with $\ell\ne p$ and $v_\ell(T)$ odd and indivisible by $p$.

**Theorem.** A witness exists whenever $H\le R^{11/6}$. If all three terms admit prime labels at least five, it exists through $H\le R^{25/8}$, in particular throughout $H\le R^3$. A presentation with a distinct large prime on each term suffices through $H\le R^4$. The table below gives the bounds for every remaining presentation. These conclusions hold at every height, with arbitrary base multiplicities and with the even term in any slot. [Proved ranges](../research/results/witness.md#joint-odd-witness-in-radical-and-large-label-ranges) · [Full cubic-range question](../research/results/squares.md#odd-multiplicity-witness-away-from-a-companion-exponent)

## Which valuations can escape

Let $I$ consist of **all** distinct primes at least five that label any whole term, and $K=\prod_{p\in I}p$. The signed small-signature exclusions below ensure $I$ is nonempty. Failure is equivalent to
$$
 \frac{K}{\gcd(K,\ell)}\ \bigm|\ v_\ell(T)
 \qquad\text{at every }\ell\ge5\text{ of odd multiplicity}.                 \tag{1}
$$
Indeed the term carrying $\ell$ is unique. If $p\nmid v_\ell(T)$, no $p$-th power can be that term. Every occurrence of the label $p$ is therefore on a companion. The only ineligible choice left is $p=\ell$. Taking the product over the other distinct primes proves both directions, including multiple presentations on one term.

Choose one reduced presentation $M_i=A_i^{e_i}$ of each positive term, with $e_i=4$ or an odd prime. Set $J(A)=\prod_{v_\ell(A)=1}\ell$. Prime by prime,
$$
                 \operatorname{rad}(A)^2\ \le\ A J(A).                  \tag{2}
$$
For an odd label $e$, a simple prime of its base has multiplicity exactly $e$ on the term. Under failure, for such a prime $\ell\ge5$, every $p\in I$ other than $e$ must equal $\ell$. With three distinct large labels in the chosen presentation every even multiplicity on an $e$-term is at least $2e$. At an odd multiplicity above three there is a companion label different from both $e$ and the prime being tested. Its product with $e$ divides that multiplicity, even if the tested prime equals the other companion label. Thus there are no simple base primes above three. With two distinct large labels $p,q$, the only possible ones on a $p$- or $q$-base are respectively $q$ and $p$, and a cube base has none. This remains true at a repeated label. With just $p$ in the chosen presentation, the only possible simple prime above three on a cube base is $p$. One must leave the radical of the $p$-base unrestricted in that case. A fourth-power term always contributes at most $M_i^{1/2}$ to $R^2$. The primes two and three, including simple primes, each occur on at most one base.

## Bounds from the three terms

In each row assume failure. The labels denoted by different letters are distinct primes at least five. The last column means that failure forces $H>R^\kappa$, so the witness exists on the closed range $H\le R^\kappa$.

| Reduced labels | Strict upper bound for $R^2$ | $\kappa$ |
| --- | --- | --- |
| $p,q,r$ | $6H^{1/p+1/q+1/r}$ | $4$ |
| $p,p,q$ | $6pqH^{2/p+1/q}$ | $25/8$ |
| $3,p,q$ | $6pqH^{1/3+1/p+1/q}$ | $5/2$ |
| $4,p,q$ | $6pqH^{1/2+1/p+1/q}$ | $2$ |
| $3,3,p$ | $2pH^{2/3+2/p}$ | $5/2$ |
| $3,4,p$ | $6pH^{5/6+2/p}$ | $11/6$ |

For the first four rows apply (2) to every odd-labelled base. For the last two apply it to each cube base and use $\operatorname{rad}(A_p)^2\le M_p^{2/p}$ on the designated power. In each row the prefactor may be replaced by the actual product $J$ of the $J(A_i)$ **only over bases on which (2) was used**. The possible simple primes just proved give its displayed upper bound, counting each prime once. The inequality is strict because both summands are less than $H$ and every term occurs with positive exponent. This calculation only uses the individual depths in (2).

The rows exhaust the presentations. Fermat excludes three equal odd primes. With $p,p$ and a cube or fourth power, isolate the latter, giving $x^p+y^p=z^3$ or $x^p+y^p=z^2$ with nonzero coprime roots. Either sign on a $p$-th power can be put in its root, and the square root in the fourth-power case is the square of the original base. The signed theorems exclude both equations. [Darmon–Merel, Main Theorem (2)–(3)](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2) · [Poonen, Theorems 1–2, with modularity now proved](https://doi.org/10.4064/aa-86-3-193-205)

Two fourth powers in any placement are already excluded. The all-small presentations left with at least two cubes are excluded by Chen–Siksek. The same theorem gives $p>10^9$ in the two-cube row. In the signed $a^3+b^3=Z^p$, interchange $a,b$ so $aZ$ is even. Proposition 2.1(i)–(iii) then gives $Z$ odd, $v_2(a)=1$ and $3\mid Z$. Thus $3\nmid ab$ and the exact simple-prime factor in that row is $2p^\delta$, where $\delta=1$ if $v_p(ab)=1$ and $\delta=0$ otherwise. With $3,4,p$ one has $p\ge11$ by the signed $(3,4,5)$ and $(2,3,7)$ classifications, the latter requiring the square coordinate to be a square in absolute value. These reductions treat every position of the height. [Both fourth-power placements](OddMultiplicityHeight.md#the-three-squarefree-parts) · [Chen–Siksek, Theorem 2 and Proposition 2.1](https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3) · [Signed reductions and two-cube exponent restrictions](ReciprocalRadical.md#the-partition)

Put $t=\log_2 H$. The established search gives $t\ge80$, and every label is at most $t$ since every base is at least two. For $k=5,7,11$ and $k\le x\le t$,
$$
                           xH^{1/x}\le k H^{1/k}.
$$
In $u=\log x$ the logarithm of the left side is $u+(\log H)e^{-u}$, a convex function. At $x=t$ the left side is $2t$, at most $k2^{t/k}$ since $t/k\ge2$ and $2^v\ge2v$ for $v\ge2$. Apply this to the smaller and larger of $p,q$ with $k=5,7$ respectively, including when the repeated prime is the larger one. Its extra reciprocal is at most $1/5$. For $3,4,p$ use $k=11$ and $1/p\le1/11$. [Sikora, §2](https://arxiv.org/pdf/2410.21552#page=2) · [Height-floor application](FullConjecture.md#a-height-estimate-that-would-suffice)

For rows one through four and the last row, the resulting bounds $CH^s$ have $(C,s)$ respectively $(6,167/385),(210,19/35),(210,71/105),(210,59/70),(66,67/66)$. Put $g=2/\kappa-s$. The five positive gaps are $51/770,17/175,13/105,11/70,5/66$. In each case $C^{\mathrm{den}(g)}<2^{80\mathrm{num}(g)}$, giving $R^2<H^{2/\kappa}$. In the two-cube row,
$$
 \frac{\log_2(2p)}t+\frac2p\ \le\ \frac{\log_2(8p)}p<\frac2{15}.
$$
The middle expression decreases for $p\ge128$, and at 128 it is $10/128$. This yields $R^2<H^{4/5}$, with the sharper exponent $2/3+\log_2(8p)/p$ tending to $2/3$ from above. [Lean depth and constant checks](../lean/OddCompanionWitness.lean) · [Exact arithmetic replay](../scripts/verify_odd_companion_witness.py)

## What remains in the cubic range

For the two mixed rows with distinct $p,q$ put $j=3$ on a cube and $j=2$ on a fourth power. At $H\le R^3$ a failure must satisfy
$$
            H^{g}<J\le6pq,\qquad g=2/3-1/j-1/p-1/q.                     \tag{3}
$$
Thus $2^{g\max(80,p,q)}\ge6pq$ with $g>0$ already guarantees a witness. In fact **all failures in these rows with $g>0$ have $H<2^{65536}$**. The established reciprocal-index bound gives $g\ge1/1806$. At $t=65536$, $2^{t/1806}>2^{35}>6t^2$. The ratio $2^{t/1806}/t^2$ increases thereafter, since $(\log 2)/1806>2/t$. This contradicts (3) using $p,q\le t$. This finite range has not been searched. The cases $g\le0$ are exactly $\{3,5,7\}$ for a cube and, for a fourth with $p<q$, $p=5$, $p=7$ with $q<42$, or $(p,q)=(11,13)$. These are conditions left by the inequality. [Uniform reciprocal gap](OddMultiplicityHeight.md#explicit-subranges)

There is an all-height consequence for large labels inside $H\le R^3$. Sort the three labels. **If the largest is at least 1024, failure requires the two smallest to be $(3,3),(3,4)$ or $(4,5)$.** The all-large rows are already settled. In the remaining mixed rows take $p<q$ with $q\ge1024$. For a cube, $2/3-1/j-1/p\ge2/15$. For a fourth with $p\ge7$ it is at least $1/42$. In both cases $g\ge g_0=1/42-1/1024$. At $t=1024$, $g_0t>23$ and $2^{23}>6t^2$. Since $g_0t>23$ thereafter and $\log 2>1/2$, the ratio $2^{g_0t}/t^2$ is increasing. This contradicts (3) at the actual $t\ge q$. The fourth with $p=5$ gives precisely the third pair in the statement.

Consequently there are **only finitely many distinct heights of failures** admitting even one presentation outside those three smallest-label pairs. Its largest label must be below 1024. Each remaining signature is hyperbolic, since the labels are at least three and one is at least five. Apply Darmon–Granville, Theorem 2, to each ordering with unit coefficients and the actual coprime roots. This step gives no search cutoff for the finitely many signatures not already bounded by (3). Along a sequence of failures with $H\to\infty$, eventually every presentation has one of the three indicated pairs. [Darmon–Granville, Theorem 2](https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3) · [Finiteness record](../research/results/witness.md#finite-odd-witness-failures-outside-three-small-label-pairs)

The two rows with only one large label in the presentation have a different obstruction. For each of their cube companions $A^3$, failure for $p$ is equivalent on that term to the existence of a decomposition
$$
         A=d u^2 v^p,\qquad d\mid 6p,\quad d\ \text{squarefree},
                  \qquad \gcd(v,6pu)=1.                                  \tag{4}
$$
Take $d$ from the odd depths of $A$ at $2,3,p$. At every other prime of odd depth $h$, (1) for $p$ gives $p\mid h$ since $p\ne3$. Put the full factor $\ell^{h/p}$ into $v$. All remaining depths after removing $d v^p$ are even. Conversely the coprimality in (4) gives $p$-divisible depths on $v$, even depths elsewhere outside $6p$. No condition on the primes of even depth has been imposed. If $I=\{p\}$, (4) on **each** cube companion is equivalent to failure on the entire equality, since the fourth power has even depths and the $p$-term has $p$-divisible depths. With additional whole labels the full condition (1) still applies.

The same proof of (4) works for a companion with any odd label prime to $p$. In the remaining $(4,5,q)$ family the signed equality would therefore have the form
$$
        a^4\ \pm (d u^2 v^q)^5 = \pm (f x^2 y^5)^q ,
        \qquad d\mid6q,\quad f\mid30,\quad
        \gcd(v,6qu)=\gcd(y,30x)=1 .
$$
Here $d,f$ are squarefree and the three term magnitudes remain pairwise coprime nonunits. When $I=\{5,q\}$ the two decompositions suffice for failure, since only $q$ needs testing on the fifth-power term and only five on the $q$-th power. The exceptional prime allowed on the fifth-power base is $q$, and the one allowed on the $q$-power base is five.

In particular the last row leaves the actual signed equation $a^4\ \pm(d u^2 v^p)^3=\pm Z^p$ with pairwise coprime term magnitudes and $\gcd(Z,6)=1$. Its cube base must be nonsquare. Otherwise write the cube as $b^6$. If it is opposite the fourth power, $(a^2)^2\pm Z^p=b^6$ contradicts Bennett–Chen–Dahmen–Yazdani, Proposition 13. If they are on the same side, $a^4+(b^3)^2=Z^p$ contradicts Bennett–Ellenberg–Ng, Theorem 1 with coefficient one. All roots used here are coprime nonunits. In particular the canonical $d,v$ cannot both be one. The two-cube row has two independently constrained bases (4) in a signed sum of cubes equal to $\pm Z^p$. [Cube and fourth-power placement](MixedPowerAssignments.md#a-cube-and-a-fourth-power) · [Bennett–Chen–Dahmen–Yazdani, Proposition 13](https://personal.math.ubc.ca/~bennett/BeChDaYa-IJNT-2015.pdf#page=10) · [Bennett–Ellenberg–Ng, Theorem 1](https://people.math.wisc.edu/~ellenberg/BeElNgdraftFINAL.pdf#page=1)

There is a further restriction on the two cubes. Let $v_1,v_2$ be their factors just constructed from odd depths outside $6p$. Each prime of depth $ph$ in a cube **base** contributes $ph-2\ge(p-2)h$ to the valuation of $A J(A)/\operatorname{rad}(A)^2$. Therefore
$$
 R^2(v_1v_2)^{p-2}\le 2p^\delta A_1 A_2\operatorname{rad}(Z)^2 < 2p^\delta H^{2/3}\operatorname{rad}(Z)^2 .
$$
At $H\le R^3$, failure requires $(v_1v_2)^{p-2}<2p^\delta\operatorname{rad}(Z)^2$. Either both cube bases are squares outside $2p$ (neither is divisible by 3), or $v_1v_2\ge5$ and $2p^\delta\operatorname{rad}(Z)^2>5^{p-2}$. This uses the actual base $Z$ in every placement. The comparison supplies no upper bound on its radical that contradicts this growth.

The radical comparisons in the single-label rows would need $2/3$ to exceed $5/6+2/p$ or $2/3+2/p$ to give a height cutoff by a positive gap. A prime of odd multiplicity may lie on $Z^p$, while an independently retained prime on a companion can have even multiplicity. Settling the full range would require an additional constraint on the points of these signed equations with (4), as well as the mixed cases left by (3). [Odd multiplicity](SquareBranchCubeRadical.md#the-radical-inequality) · [Reciprocal witnesses](ReciprocalWitnesses.md#two-ranges-with-a-reciprocal-pair)

At an actual witness $\ell$, the classical Frey curve has multiplicative reduction and minimal discriminant valuation $2v_\ell(T)$. Over the maximal unramified local extension it is a Tate curve. For $n=4,p$, its $n$-torsion inertia has order $n/\gcd(n,2v_\ell(T))$ since $\ell\nmid n$ and the units have $n$-th roots there. The orders are two and $p$ at the **same** place. The earlier quadratic-field test specifies the ramification of a particular field built from the odd terms. The present witness may be on the even term. On $H^{103}\le R^{156}$ the earlier cube-base theorem already gives witnesses of exact depth three. These results leave open whether the designated base has a divisor with the forbidden Frobenius condition. [Local Frey curve](FreyDivisionFields.md#the-equality-supplies-a-transvection) · [Quadratic-field comparison](FreyWitnessFrobenius.md#when-a-ramified-odd-prime-survives-level-lowering) · [Cube-base theorem](FreyWitnessFrobenius.md#a-cube-base-supplies-a-retained-prime)
