# Binomial factors and missing roots

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

Factoring a difference of powers leads to ratios in a number field. When a ratio has a power root one can exploit it directly. When it does not, trace or approximation arguments replace that step. The root hypothesis is essential.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [What field and height does the difference ratio retain when the binomial root is missing?](#height-of-the-binomial-difference-ratio) · proved
- [At which largest exponents can all rectangles be pth powers when p divides neither outside base?](#finite-logarithm-test-for-rectangles) · proved
- [Can combining the two binomial factorizations force more distinct rational primes when both radicals are irrational?](#independence-in-a-binomial-factor-grid) · proved
- [How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?](#mass-of-order-primes-from-a-binomial-factor-root) · proved
- [If the factor ratio has no root, can its conjugates give an unramified extension?](#unramified-combinations-of-binomial-factor-ratios) · open
- [Do rectangle roots alone give a double logarithmic height bound even without either ordinary ratio root?](#height-from-binomial-rectangle-roots) · proved
- [Can rectangle roots force completely split prime divisors on each outside base?](#prime-divisors-from-binomial-rectangle-roots) · proved
- [How rapidly must two triples in one binomial power class and the same local cells separate in height?](#height-gap-for-two-binomial-ratios) · proved
- [How large can two elements of the same power class be when they approach one at matching places?](#pade-comparison-in-one-power-class) · proved
- [Can two large triples lie in the same part of the binomial count?](#uniqueness-of-large-binomial-ratios) · proved
- [How much of the canonical binomial ratio span survives all inertia restrictions?](#global-rank-and-inertia-of-the-binomial-ratio-span) · proved
- [How much does the larger companion exponent cost when the two binomial roots may require a field extension?](#quadratic-companion-cost-for-three-powers) · proved
- [Can counting normalized lists alone force different primes when the irrational odd prime binomial has no ratio root?](#full-phase-fibres-at-irrational-prime-degree) · proved
- [Does the specified global binomial ratio root give the double-logarithmic height bound without any order-prime mass restriction?](#double-log-height-from-three-binomial-factors) · proved
- [How far does the reduced-degree exponent cutoff improve the triple logarithm of the height at every base?](#linear-degree-cost-for-the-triple-logarithm) · proved
- [Can the cubic exponent cutoff be extended to four and all odd prime degrees with log m bounded linearly in k times d+log k?](#prime-exponent-cutoff-in-reduced-degrees) · proved
- [Does ramification force a global root in degrees beyond three, and how much of a multiplier must support distinct reductions?](#ramified-binomial-classes-and-distinct-reductions) · proved
- [Can the same candidate be forced to realize every reduction configuration without reflection symmetry on both terms?](#required-binomial-reductions-on-both-terms) · proved
- [What precision and size would a second fraction need in the simultaneous diagonal binomial determinant test?](#determinant-cost-of-the-simultaneous-binomial-approximations) · proved
- [Can a single missing-root candidate be expressed as a simultaneous approximation to conjugates of a target of bounded height?](#small-targets-for-one-binomial-ratio) · proved
- [For two equal prime labels, must a conjugate pair of differences have unequal valuations on each base?](#asymmetric-coincidences-at-equal-exponents) · proved
- [How much of each term forces distinct reductions, and which primes enter the difference ratio height?](#two-discriminants-and-partial-coincidences) · proved
- [When m exactly divides V and the binomial root is integral, what must the signed equality force modulo m² independently of the ratio class?](#shallow-congruence-for-an-integral-binomial-root) · proved

## Statements and arguments

<a name="height-of-the-binomial-difference-ratio"></a>

### What field and height does the difference ratio retain when the binomial root is missing?

- **Setting** · Any primitive positive three-power sum with terms N=U^a, V^k, Z^m, height H, nonunit bases and independent reduced labels 4 or odd primes. Use m&gt;k prime and V^k−εN=δZ^m with the actual signs. Take α^k=εN, ζ primitive of order k as in BinomialFactorOrders, K=ℚ(ζ,α), M=K(μ&#95;m), F&#95;i=V−ζ^i α, A=F&#95;1/F&#95;0, B=F&#95;2/F&#95;0.
- **Setting** · Choose x^m=A, y^m=B in an algebraic closure. Put L=M(x,y), t=(y−1)/(x−1), λ=1+ζ, w=V/α and d=log rad U. Use absolute logarithmic heights h.
- **Additional condition** · For the degree and lower height estimates assume F&#95;0/F&#95;1 has no mth root in K. No order condition, condition on ramification at m, or restriction on the relative size of a is imposed.

**Conclusion under these assumptions**

Both t and 1−t are units outside kU and infinity. L is unramified outside kmU. Under the missing-root hypothesis L=M(t) has degree m^r over M, with r the dimension of the span of A,B modulo mth powers in K. The height inequalities (2) hold for every choice of roots. For r=2 the norms are λ^m and (1−λ)^m, the trace divided by m² is (w−1)/(ζ−1), and (4) gives the height up to 3 log 2. Odd prime k with irrational α forces r=2 on this branch. In degree m over K the intermediate parameter P=1/(1−x) has equal norm and normalized trace C. The polynomial value P^m−(P−1)^m is a unit outside kU with norm one. In rank two the partial norms of t,1−t are proportional to this unit.

**Argument**

Factor integral differences in a common extension. Use valuations of the signed product for ramification and the Kummer action for the degree and reconstruction from a second conjugate. In rank two take all pairs of conjugates, isolate the nearest roots at each place and use the product formula.

**Why it mattered in the search**

The two units have no support over Z away from k, even on the branch without a global root. The price of extracting both roots can be a field of relative degree m². Bounding the height of either ratio uniformly enough would control the original height.

**What this argument left unresolved**

Estimate h(t) independently with at most polynomial dependence on m for fixed k and d. The norms at rank two are independent of the bases. The square control lacks a third reduced power and the inequalities provide no new Beal exclusion.

**Sources cited in the record** · [S728](../sources/s676.md#s728)

[Read the note](../../proofs/BinomialDifferenceUnits.md#degree-and-recovery-under-a-missing-root) · [Computation (supporting steps)](../../scripts/verify_binomial_difference_units.py) · [Source record (JSON)](../records/height-of-the-binomial-difference-ratio.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BinomialDifferenceUnits.md](../../proofs/BinomialDifferenceUnits.md) — The two units, degree, support, ramification, recovery, trace, norms and height bounds at ranks one and two as stated. The full affine action is used only for the rank-two criterion. Also the degree-m parameter, minimal polynomial, local valuations over U away from km and recovery of the exact denominator.
- **Reference** · [jmilne.org](<https://www.jmilne.org/math/CourseNotes/FT.pdf#page=75>) — Kummer theory for fields containing all mth roots of unity gives the size and action of the group over M.
- **Computation · support** · [verify_binomial_difference_units.py](../../scripts/verify_binomial_difference_units.py) — The square control gives independent classes by two residue tests. The full and intermediate norm, trace and cross-multiplied recovery identities pass for 60 split pairs and 4,044 root choices. These checks do not prove a number-field height bound.
  - The relaxed equality 17^3+2^7=71² at all three choices of α modulo 211 with ζ=14. For (k,m,p)=(3,7,211),(4,5,241),(5,7,211),(7,11,463), every primitive kth root and every w mod p with 1,A,B distinct nonzero and A,B mth powers. All m² root pairs in each fiber.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_difference_units.py
```

</details>

**Uses**

- [How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?](binomial.md#mass-of-order-primes-from-a-binomial-factor-root)

**Extends**

- [Does the specified global binomial ratio root give the double-logarithmic height bound without any order-prime mass restriction?](binomial.md#double-log-height-from-three-binomial-factors)

**See also**

- [If the factor ratio has no root, can its conjugates give an unramified extension?](binomial.md#unramified-combinations-of-binomial-factor-ratios)

<a name="finite-logarithm-test-for-rectangles"></a>

### At which largest exponents can all rectangles be pth powers when p divides neither outside base?

- **Setting** · For distinct odd primes r&lt;s&lt;p let B^s−A^r=C^p with pairwise coprime signed integers of absolute value above one. Write n=rs, D=(r−1)(s−1), X^s=A, Y^r=B with real radicals, K=Q(μ&#95;n,X,Y), M=K(μ&#95;p). Put T&#95;ij=ω^iY−η^jX with ω,η primitive of orders r,s. Rectangles are T&#95;ij T&#95;hl/(T&#95;il T&#95;hj) for distinct rows i,h and columns j,l.
- **Additional condition** · All rectangle ratios have pth roots in K. This is an additional hypothesis, without assuming that any margin has a root or that either radical is irrational.

**Conclusion under these assumptions**

If p divides A then v&#95;p(A)≥s+1, and if p divides B then v&#95;p(B)≥r+1. Otherwise with p=hn+t the sums of w^j/(a+jn) for 0≤j and a+jn&lt;p must vanish modulo p at w=A^r/B^s for all 1≤a&lt;n with gcd(a(a−t),n)=1. In particular (r−2)(s−2)≤2h−1. There is no such rectangle extraction for p≤3000 with p∤AB.

**Argument**

Apply the Frobenius logarithm modulo p to the grid after removing valuations. Interpolate in the residue field to eliminate row and column terms, count admissible frequencies and compute exact polynomial gcds.

**Why it mattered in the search**

This separates the case of independent rectangle classes from one in which their roots could bound the height. Excluding extraction leaves the primitive equality open.

**What this argument left unresolved**

Larger p beyond the counting inequality and deep divisibility of either outside base remain. This test is necessary only.

**Possible sources in related files** · [S653](../sources/s601.md#s653)

[Read the note](../../proofs/BinomialFactorGrid.md#a-local-test-independent-of-irreducibility) · [Computation (claim)](../../scripts/verify_binomial_grid.py) · [Source record (JSON)](../records/finite-logarithm-test-for-rectangles.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BinomialFactorGrid.md](../../proofs/BinomialFactorGrid.md#a-local-test-independent-of-irreducibility) — Necessary conditions for all triples including p|C and the exceptional coefficient comparison at (3,5,7). The finite conclusion also uses the replay.
- **Computation · claim** · [verify_binomial_grid.py](../../scripts/verify_binomial_grid.py) — 429 odd primes, 3654 triples after the counts and no common nonzero residue. Checks the exceptional pair of coefficient equations at p=7.
  - All distinct odd primes r&lt;s&lt;p≤3000. Use both frequency counts to prune, then test the common polynomials at nonzero residues by gcd and root evaluation.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_grid.py
```

</details>

**Extends**

- [When is at least one radical at a largest prime exponent globally nontrivial?](strategy.md#specified-radicals-at-the-largest-exponent)

**See also**

- [Can combining the two binomial factorizations force more distinct rational primes when both radicals are irrational?](binomial.md#independence-in-a-binomial-factor-grid)
- [Can the two radical orderings cancel their ramification at the largest prime?](strategy.md#ramification-for-three-distinct-exponents)

<a name="independence-in-a-binomial-factor-grid"></a>

### Can combining the two binomial factorizations force more distinct rational primes when both radicals are irrational?

- **Setting** · For distinct odd primes r&lt;s&lt;p let B^s−A^r=C^p with pairwise coprime signed integers of absolute value above one. Write n=rs, D=(r−1)(s−1), X^s=A, Y^r=B with real radicals, K=Q(μ&#95;n,X,Y), M=K(μ&#95;p). Put T&#95;ij=ω^iY−η^jX with ω,η primitive of orders r,s. Rectangles are T&#95;ij T&#95;hl/(T&#95;il T&#95;hj) for distinct rows i,h and columns j,l.
- **Additional condition** · A is not an sth power and B is not an rth power. The assertion about all local lists also requires nonzero classes in each of the three summands.

**Conclusion under these assumptions**

In K modulo pth powers the row, column and rectangle classes are independent summands of dimensions zero or respectively r−1, s−1, D. Any one rectangle generates the third under conjugation. When nonzero its roots have degree p^D over M with both sets of margin roots adjoined. If all summands are nonzero, above one place at any q|AB away from p all p^D rectangle lists occur even after fixing both margin lists.

**Argument**

Separate translation characters into three orbits under the affine multipliers. Use Kummer theory and simple local lifting for the ratios to the first entry.

**Why it mattered in the search**

Counting the two ordinary reductions together with their common refinement cannot separate rational primes in the full degree case.

**What this argument left unresolved**

The equality does not yet force a relation in this grid. The list calculation gives no height bound when every summand has full dimension.

**Possible sources in related files** · [S653](../sources/s601.md#s653)

[Read the note](../../proofs/BinomialFactorGrid.md#independence-when-both-radicals-are-irrational) · [Computation (supporting steps)](../../scripts/verify_binomial_grid.py) · [Source record (JSON)](../records/independence-in-a-binomial-factor-grid.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BinomialFactorGrid.md](../../proofs/BinomialFactorGrid.md#independence-when-both-radicals-are-irrational) — All distinct odd prime triples with irrational radicals. Includes norm descent and the full degree local splitting statement.
- **Computation · support** · [verify_binomial_grid.py](../../scripts/verify_binomial_grid.py) — Three full ranks and 71 checks of the margins and determinants on finite grids. The field degree proof is separate.
  - For (r,s,p,q)=(3,5,7,31),(3,7,11,43),(5,7,11,71) take Y=1 and every nonzero X in F&#95;q with X^n≠1. Also evaluate the phase coordinate maps on standard bases over F&#95;p.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_grid.py
```

</details>

**Extends**

- [Can counting normalized lists alone force different primes when the irrational odd prime binomial has no ratio root?](binomial.md#full-phase-fibres-at-irrational-prime-degree)

**See also**

- [Can choosing among the three exponent primes always produce an unramified product for a primitive equality?](strategy.md#three-designated-exponents)
- [Can the two radical orderings cancel their ramification at the largest prime?](strategy.md#ramification-for-three-distinct-exponents)

<a name="mass-of-order-primes-from-a-binomial-factor-root"></a>

### How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?

- **Setting** · Any primitive positive sum with nonunit terms N=U^a,V^k,Z^m, independently reduced labels and m&gt;k prime. In V^k−εN=±Z^m use the actual signs. Take α^k=εN, α real for odd k. For k=4 use ζ=i and arg α equal to 0 for ε=1 and π/4 for ε=−1. In general ζ is a primitive kth root. Set K=ℚ(ζ,α), R=(V−α)/(V−ζα), H the largest term.
- **Additional condition** · For the order and height conclusions assume R=t^m with t in K. No restriction on the relative size of N is needed for the order estimate.
- **Additional condition** · Only for the linear height corollary, choose U attaining P&#42;, assume Nₒ≤H^θ for fixed 0≤θ&lt;1 and write ρ=log rad(UVZ)/log H.
- **Input** · For k=4 the other term N cannot be a square because the third term has label m≥5. [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md)

**Conclusion under these assumptions**

The ideal (R) is an mth power exactly for gcd(k,Z)=1. In that case root extraction is equivalent to the two ordinary class and unit tests in the proof. If the root exists, let Nₒ contain the full prime powers of N where t has order m at some place above the prime. Then Nₒ≥H^(1−4k²/m). Each such ℓ is prime to km, rad(k)|vℓ(N), and m|ℓ^f−1 for the actual residue degree f≤k. Under the extra share condition, log log H≤2^33(1−θ)^(−3)ρ^(−10)P&#42;.

**Argument**

At a divisor of gcd(k,Z) compare the unique deeper factor with adjacent and opposite factors at all places. At primes of U, inertia excludes full translation orbits from the order set. The product formula on t−1 measures the other finite depths, with a correction at m. Apply it also to t times its complex conjugate minus one, using commuting embeddings to recover the missing real size. Combine via the original mth power.

**Why it mattered in the search**

The condition m&gt;4k² now forces an order prime on the selected base in the global-root case, even with a small selected summand. Controls the double logarithm linearly in the least largest base prime when that prime mass is limited. Neither extraction nor the share condition is assumed for an unrestricted candidate.

**What this argument left unresolved**

The equation supplies the ideal valuations but has not been shown to force the global root. The residue order alone bounds m by 2P&#42;^(k−1), which still allows a nonlinear power of P&#42; in the signed height estimate. The proof gives no contradiction for all heights.

**Sources cited in the record** · [S506](../sources/s451.md#s506) [S508](../sources/s451.md#s508) [S510](../sources/s451.md#s510)

[Read the note](../../proofs/BinomialFactorOrders.md#statement-at-every-height) · [Lean (supporting steps)](../../lean/BinomialFactorOrders.lean) · [Source record (JSON)](../records/mass-of-order-primes-from-a-binomial-factor-root.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BinomialFactorOrders.md](../../proofs/BinomialFactorOrders.md) — All signed placements, actual and alternate root choices, ideal and unit criteria, inertia, characteristic valuations, product formula including the small-term bound, height implications and the degree loss for an adjoined root.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2025/LectureNotes7.pdf#page=4>) — Corollary 7.11 and Proposition 7.12 on decomposition, inertia and residue groups.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2025/LectureNotes13.pdf#page=7>) — Theorem 13.21 on product formula normalization.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2025/LectureNotes15.pdf#page=8>) — Theorem 15.12 on ordinary unit groups.
- **Lean · support** · [BinomialFactorOrders.lean](../../lean/BinomialFactorOrders.lean) `Beal.BinomialFactorOrders.inversion_commutator` — The affine commutator identity used to bound the residue degree over the prime of k.
- **Lean · support** · [BinomialFactorOrders.lean](../../lean/BinomialFactorOrders.lean) `Beal.BinomialFactorOrders.characteristic_depth` — Algebraic depth lower bound at m after the binomial calculation.
- **Lean · support** · [BinomialFactorOrders.lean](../../lean/BinomialFactorOrders.lean) `Beal.BinomialFactorOrders.conjugate_error` — The real error estimate for |τR|^(2/m) from the two ratio bounds.
- **Lean · support** · [BinomialFactorOrders.lean](../../lean/BinomialFactorOrders.lean) `Beal.BinomialFactorOrders.mass_budget` — Combination of the finite and archimedean contributions given their displayed local bounds and the global height budget.
- **Lean · support** · [BinomialFactorOrders.lean](../../lean/BinomialFactorOrders.lean) `Beal.BinomialFactorOrders.order_mass` — Conversion to the exponent 1−4k²/m via log H≥m log 2.
- **Lean · support** · [BinomialFactorOrders.lean](../../lean/BinomialFactorOrders.lean) `Beal.BinomialFactorOrders.share_cutoff` — Given the mass estimate, the height-share hypothesis and the signed height cost, gives the exponent cutoff and coefficient 3584.
- **Written argument · support** · [LeastBasePrime.md](../../proofs/LeastBasePrime.md#the-cost-of-the-other-exponent) — Signed superelliptic height cost and radical split.
- **Lean · support** · [LeastBasePrime.lean](../../lean/LeastBasePrime.lean) `Beal.LeastBasePrime.height_cost` — Earlier coefficient calculation for the cubic dependence on m.

Recorded checks from the repository root

```sh
lake env lean lean/BinomialFactorOrders.lean
lake env lean lean/LeastBasePrime.lean
```

</details>

**Uses**

- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)
- [What uniform height rate follows from a single base when both companion exponents may vary?](support.md#triple-log-height-from-the-least-largest-base-prime)

**See also**

- [Can the large exponent force a prime of prescribed order on the selected base?](support.md#orders-from-binomial-factor-ratios-at-the-selected-base)
- [What exactly obstructs a p-th root of the primitive cubic norm-one factor?](cubes.md#ideal-and-unit-criterion-for-the-cubic-factor)
- [What exactly remains after principalizing the three cyclic factor ratios, and when do the companion powers remove it?](covers.md#ordinary-unit-criterion-for-the-intrinsic-factor-ratios)
- [How much of the even term belongs to both ordinary trace cofactors when the two odd-term ratios have roots?](support.md#common-cofactor-mass-on-the-even-term)

<a name="unramified-combinations-of-binomial-factor-ratios"></a>

### If the factor ratio has no root, can its conjugates give an unramified extension?

- **Setting** · Any least-height primitive equality in three nonunit powers with independent reduced labels. Select U^a attaining the least largest base prime. Write V^k−εU^a=±Z^m with m&gt;k prime and actual signs. Take K, ζ, α and R=(V−α)/(V−ζα) as in BinomialFactorOrders.
- **Additional condition** · Test the unresolved alternative R not in K raised to mth powers. Do not assume gcd(k,Z)=1, full translations, m maximal among all labels, or local splitting at m.

**Unproved target**

In the span of the conjugates of R modulo mth powers over K(μ&#95;m), must some nonzero class give an everywhere unramified extension on adjoining its mth root? Determine the global rank and the kernel after imposing local unramifiedness.

**Route considered**

Compare the permutation action on the factors with the local ramification maps at primes above km. Account for the product relation, smaller Galois actions and persistence after adjoining roots of unity.

**Why it mattered in the search**

A forced nonzero kernel would give a class-group constraint in the missing-root case. It would not itself force the prime on U or exclude a primitive equality.

**What this argument left unresolved**

The kernel is now computable at the point. For example full translations with gcd(k,Z)&gt;1 force zero kernel, whereas gcd(k,Z)=1 with a v&#95;m(U)&gt;k or m² dividing V leaves the whole nonzero span. No proof forces a nonzero kernel in general, or exhibits a primitive three-power equality with zero kernel. In the smaller modules the global activity of the locally surviving constituents still matters.

**Possible sources in related files** · [S506](../sources/s451.md#s506) [S508](../sources/s451.md#s508) [S510](../sources/s451.md#s510) [S603](../sources/s601.md#s603) [S727](../sources/s676.md#s727)

[Catalogue entry](../../research/catalogue/part-04.md#order-primes-from-a-binomial-factor-root) · [Related note](../../proofs/BinomialFactorOrders.md) · [Source record (JSON)](../records/unramified-combinations-of-binomial-factor-ratios.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [BinomialFactorOrders.md](../../proofs/BinomialFactorOrders.md#ideal-and-element-tests) — The ideal and ordinary-unit tests for the canonical ratio. They do not decide the inertia kernel on its full orbit.
- **Written argument · support** · [BinomialRatioInertia.md](../../proofs/BinomialRatioInertia.md) — Galois span of the single canonical ratio, local inertia kernels over K(μ&#95;m) above k and m, split places, ranks and class-group quotient. The missing-root branch is conditional. No assertion that an equality realizes or avoids all zero-kernel cases.

</details>

**Uses**

- [How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?](binomial.md#mass-of-order-primes-from-a-binomial-factor-root)

**See also**

- [Can the large exponent force a prime of prescribed order on the selected base?](support.md#orders-from-binomial-factor-ratios-at-the-selected-base)
- [When is at least one radical at a largest prime exponent globally nontrivial?](strategy.md#specified-radicals-at-the-largest-exponent)
- [Can the two radical orderings cancel their ramification at the largest prime?](strategy.md#ramification-for-three-distinct-exponents)

<a name="height-from-binomial-rectangle-roots"></a>

### Do rectangle roots alone give a double logarithmic height bound even without either ordinary ratio root?

- **Setting** · For distinct odd primes r&lt;s&lt;p let B^s−A^r=C^p with pairwise coprime signed integers of absolute value above one. Write n=rs, D=(r−1)(s−1), X^s=A, Y^r=B with real radicals, K=Q(μ&#95;n,X,Y), M=K(μ&#95;p). Put T&#95;ij=ω^iY−η^jX with ω,η primitive of orders r,s. Rectangles are T&#95;ij T&#95;hl/(T&#95;il T&#95;hj) for distinct rows i,h and columns j,l.
- **Additional condition** · All rectangle ratios have pth roots in K. This is an additional hypothesis, without assuming that any margin has a root or that either radical is irrational.
- **Input** · The explicit S-unit height calculation applies with the indicated degree, discriminant and support bounds. [GlobalRootHeight.md](../../proofs/GlobalRootHeight.md#explicit-height-of-the-difference-ratio)
- **Input** · Choosing the term |B|^s gives log p≤680 r² log rad |B|. [LeastBasePrime.md](../../proofs/LeastBasePrime.md#the-cost-of-the-other-exponent)

**Conclusion under these assumptions**

For H=max(|A|^r,|B|^s,|C|^p) one has log log H≤1024 (rs)^3 log rad |rsAB| at every height.

**Argument**

Form a cross-ratio of roots at four columns. Cancellation removes all primes outside rsAB from both complementary units. Bound their heights and recover X/Y by a nonzero polynomial from independent formal rotations.

**Why it mattered in the search**

The cost of the largest exponent is absorbed under a relation involving both factorizations. The support still contains both outside bases.

**What this argument left unresolved**

No uniform bound in the least of the largest base primes follows here. Extraction is not guaranteed and is obstructed in a large range.

**Sources cited in the record** · [S626](../sources/s601.md#s626)

[Read the note](../../proofs/BinomialGridHeight.md#four-points-suffice-for-the-height) · [Computation (supporting steps)](../../scripts/verify_binomial_grid.py) · [Source record (JSON)](../records/height-from-binomial-rectangle-roots.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BinomialGridHeight.md](../../proofs/BinomialGridHeight.md#four-points-suffice-for-the-height) — All signs and reducible or irreducible radicals. Includes the possible pole at a prime of C and the coefficient heights after clearing denominators.
- **Computation · support** · [verify_binomial_grid.py](../../scripts/verify_binomial_grid.py) — 71 grids satisfy the determinant, rectangle and complementary cross-ratio identities in finite fields. The height estimate is a written argument.
  - For (r,s,p,q)=(3,5,7,31),(3,7,11,43),(5,7,11,71) take Y=1 and every nonzero X in F&#95;q with X^n≠1.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3>) — Győry, Theorem A (2.1), the explicit Győry–Yu estimate used in the unit argument.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_grid.py
```

</details>

**Uses**

- [What uniform height rate follows from a single base when both companion exponents may vary?](support.md#triple-log-height-from-the-least-largest-base-prime)

**Extends**

- [Does the specified global binomial ratio root give the double-logarithmic height bound without any order-prime mass restriction?](binomial.md#double-log-height-from-three-binomial-factors)

**See also**

- [At which largest exponents can all rectangles be pth powers when p divides neither outside base?](binomial.md#finite-logarithm-test-for-rectangles)

<a name="prime-divisors-from-binomial-rectangle-roots"></a>

### Can rectangle roots force completely split prime divisors on each outside base?

- **Setting** · For distinct odd primes r&lt;s&lt;p let B^s−A^r=C^p with pairwise coprime signed integers of absolute value above one. Write n=rs, D=(r−1)(s−1), X^s=A, Y^r=B with real radicals, K=Q(μ&#95;n,X,Y), M=K(μ&#95;p). Put T&#95;ij=ω^iY−η^jX with ω,η primitive of orders r,s. Rectangles are T&#95;ij T&#95;hl/(T&#95;il T&#95;hj) for distinct rows i,h and columns j,l.
- **Additional condition** · All rectangle ratios have pth roots in K. This is an additional hypothesis, without assuming that any margin has a root or that either radical is irrational.
- **Additional condition** · Set N=p^(n−1), R=8nN and assume log max(|X|,|Y|)≥100 N² R² log(2pNR).
- **Input** · The contact construction for distinct slopes provides coefficient estimates, nonvanishing and local depth bounds. [RequiredBinomialReductions.md](../../proofs/RequiredBinomialReductions.md#contact-at-all-other-lists)

**Conclusion under these assumptions**

Each of A and B has at least ceil(p^(D−1)/(2nD))−1 distinct prime divisors q≡1 mod np splitting completely in K. For these divisors of A the valuation is divisible by s, and for those of B by r.

**Argument**

Project phase lists modulo row and column functions. Contact and the norm force all nonzero orbits except possibly one per side. Count lines with trivial affine stabilizer and use the decomposition group.

**Why it mattered in the search**

Any large primitive equality satisfying the rectangle hypothesis has large support on each outside base.

**What this argument left unresolved**

Neither an upper bound for the available primes nor an unconditional rectangle relation has been proved.

**Possible sources in related files** · [S626](../sources/s601.md#s626)

[Read the note](../../proofs/BinomialGridHeight.md#projecting-away-both-margins) · [Computation (supporting steps)](../../scripts/verify_binomial_grid.py) · [Source record (JSON)](../records/prime-divisors-from-binomial-rectangle-roots.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BinomialGridHeight.md](../../proofs/BinomialGridHeight.md#projecting-away-both-margins) — Both outside bases, the loss at infinity, the p-adic comparison and splitting for free orbits. No restriction that n&lt;p.
- **Computation · support** · [verify_binomial_grid.py](../../scripts/verify_binomial_grid.py) — 238 checks of the eigenspace and union bounds on formal phase spaces. No solutions of the primitive equality assumed in these tests.
  - All 119 nonidentity affine pairs at (r,s)=(3,5), each over F&#95;7 and F&#95;11, and every nonzero eigenvalue in the corresponding field.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_grid.py
```

</details>

**Uses**

- [Can the same candidate be forced to realize every reduction configuration without reflection symmetry on both terms?](binomial.md#required-binomial-reductions-on-both-terms)

**Extends**

- [Which phase orbits force distinct rational primes on equal prime bases even without full extraction?](traces.md#projected-phases-on-equal-prime-bases)

**See also**

- [Can combining the two binomial factorizations force more distinct rational primes when both radicals are irrational?](binomial.md#independence-in-a-binomial-factor-grid)
- [Do rectangle roots alone give a double logarithmic height bound even without either ordinary ratio root?](binomial.md#height-from-binomial-rectangle-roots)

<a name="height-gap-for-two-binomial-ratios"></a>

### How rapidly must two triples in one binomial power class and the same local cells separate in height?

- **Setting** · Integers 3≤k≤m, pairwise coprime positive N,V,Z&gt;1 with V^k−εN=δZ^m in any placement. No power condition on N.
- **Additional condition** · Fix a finite nonempty rational prime set T of product D with rad N dividing D. Compare distinct triples in the same part defined in the proof by signs, N modulo kth powers, ratio class, local labels and rounded height proportions.
- **Input** · The signed estimates give log m≤680 k² log D and log log H≤56m³k⁴ log D. The proof checks the normalization for arbitrary N. [LeastBasePrime.md](../../proofs/LeastBasePrime.md#the-cost-of-the-other-exponent)

**Conclusion under these assumptions**

For h&#42;=log max(N,V^k)/k above 8 log(128m), in each part successive h&#42; increase by a factor at least 3m/4−1. Across all parts and placements at most (Dkm)^(64 k²) triples occur for fixed k,m. At fixed k even summing over m≥k gives at most D^(100000 k⁴) triples with label m.

**Argument**

Classify factor ratios modulo mth powers by ideal and unit classes. Compare the quotient of two roots in the smaller field at every place carrying height. Use the product formula and then the existing signed height ceiling.

**Why it mattered in the search**

Controls the number of possible three-power equalities with one prescribed prime support and one prescribed companion label. This also covers both branches of the binomial root test.

**What this argument left unresolved**

A first or isolated point has no comparator. The sharper uniform height estimate and the case of unrestricted supports remain open.

**Sources cited in the record** · [S207](../sources/s151.md#s207)

[Read the note](../../proofs/BinomialHeightGap.md) · [Computation (supporting steps)](../../scripts/verify_binomial_height_gap.py) · [Source record (JSON)](../records/height-gap-for-two-binomial-ratios.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BinomialHeightGap.md](../../proofs/BinomialHeightGap.md) — Height separation, bounds for class and residue counts, and both counts across all fields. The separation itself uses no height ceiling.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704v1#page=4>) — Theorems 2.1(ii) and 2.2 provide the two superelliptic estimates used to sum the separated heights.
- **Computation · support** · [verify_binomial_height_gap.py](../../scripts/verify_binomial_height_gap.py) — 1,482 exact finite comparisons, 9,936 numerical sector tests, 19,596 rounding checks and 6,444 estimates of constants. Tests concern inequalities only.
  - Finite local tests at 2,3,5,7,11 with 3≤m≤40. Archimedean grid 3≤k≤8 and k≤m≤16. Weight vectors in {0,…,6} of lengths 2 through 5 excluding zero. Constant checks 3≤k≤20 with k≤m≤100 on four supports.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_height_gap.py
```

</details>

**Uses**

- [What uniform height rate follows from a single base when both companion exponents may vary?](support.md#triple-log-height-from-the-least-largest-base-prime)

**See also**

- [Can the degree-m trace unit save a factor m in the double logarithm for the larger companion exponent?](traces.md#linear-companion-cost-from-conjugate-trace-units)

<a name="pade-comparison-in-one-power-class"></a>

### How large can two elements of the same power class be when they approach one at matching places?

- **Setting** · Number field K, m≥3 an integer, distinct A,B in K outside 0,1 with u^m=B/A in K for u∈K. Use H&#95;A≥H&#95;B≥64 log(2^14 m^4), h(A)≤H&#95;A+log 2 and h(B)≤H&#95;B+log 2.
- **Additional condition** · Local depths have weighted sums bounded by the corresponding H. On their common positive support assume the depth inequalities and residue and sector conditions of the proof. θ is the sum of the local minima of the normalized depths.

**Conclusion under these assumptions**

With R=H&#95;A/H&#95;B, one has R≥m(θ−1/64)−1 and θ≤1/2+1/m+1/64+(1/2+1/m+3/64)/R.

**Argument**

Use the product formula on u−1 for the lower bound, then on one of two consecutive scaled Padé forms with degree chosen from R. Compare at all matched places, including those over m.

[Precedents and comparison](../METHODS.md#padé-bounds-radicals-and-cubic-trace-units)

**Why it mattered in the search**

A separate representative with enough common precision would give an upper bound for one candidate even on the missing-root branch.

**What this argument left unresolved**

No matching representative is guaranteed by a small height alone.

[Read the note](../../proofs/BinomialPadeSeparation.md) · [Computation (supporting steps)](../../scripts/verify_binomial_pade.py) · [Source record (JSON)](../records/pade-comparison-in-one-power-class.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BinomialPadeSeparation.md](../../proofs/BinomialPadeSeparation.md) — Both inequalities for arbitrary number fields and all m≥3, including the vanishing of one candidate form.
- **Computation · support** · [verify_binomial_pade.py](../../scripts/verify_binomial_pade.py) — Checks homogeneous coefficients, formal contact, consecutive determinants, the choices of degree and three threshold calculations. The written proof handles unrestricted degrees.
  - 42 distinct exponents ±i/23 for 1≤i≤11 and 1/m for 3≤m≤23, degrees 0 through 8. Ratios 1 to 100 in steps of 1/16 and four overlaps.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_pade.py
```

</details>

**Uses**

- [How large is the gap below a power of h^r+1?](gaps.md#the-gap-below-a-right-hand-power)

**Extends**

- [How rapidly must two triples in one binomial power class and the same local cells separate in height?](binomial.md#height-gap-for-two-binomial-ratios)

**See also**

- [Can a single missing-root candidate be expressed as a simultaneous approximation to conjugates of a target of bounded height?](binomial.md#small-targets-for-one-binomial-ratio)

<a name="uniqueness-of-large-binomial-ratios"></a>

### Can two large triples lie in the same part of the binomial count?

- **Setting** · Fixed integers 3≤k≤m and squarefree D&gt;1. Pairwise coprime N,V,Z&gt;1 with rad N dividing D and V^k−εN=δZ^m. Group triples by the signs, remainder of N modulo kth powers, ratio class, residue, argument and height labels from the earlier gap proof.
- **Additional condition** · Count only H&#42;=log max(N,V^k)/k≥64 log(2^14 m^4). Use denominator 8(s+1) in rounding, or 16(s+1) in the stated refinement, with s the number of primes in D.

**Conclusion under these assumptions**

Each original part contains at most eight such triples and at most one for m≥6. For m=5 the refined parts also contain at most one.

**Argument**

Use both inequalities of the Padé comparison at normalized overlap at least 7/8 or 15/16. Compare endpoints and successive heights for the smallest exponents.

[Precedents and comparison](../METHODS.md#padé-bounds-radicals-and-cubic-trace-units)

**Why it mattered in the search**

For fixed companion labels and one prescribed support this removes reliance on a prior height bound in the count.

**What this argument left unresolved**

A unique large point in a part can still have uncontrolled height. The count alone does not bound m.

[Read the note](../../proofs/BinomialPadeSeparation.md#consequences-for-the-parts) · [Computation (supporting steps)](../../scripts/verify_binomial_pade.py) · [Source record (JSON)](../records/uniqueness-of-large-binomial-ratios.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BinomialPadeSeparation.md](../../proofs/BinomialPadeSeparation.md#consequences-for-the-parts) — Application to every part and the new count including the elementary small-height range.
- **Computation · support** · [verify_binomial_pade.py](../../scripts/verify_binomial_pade.py) — Checks homogeneous coefficients, formal contact, consecutive determinants, the choices of degree and three threshold calculations. The written proof handles unrestricted degrees.
  - 42 distinct exponents ±i/23 for 1≤i≤11 and 1/m for 3≤m≤23, degrees 0 through 8. Ratios 1 to 100 in steps of 1/16 and four overlaps.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_pade.py
```

</details>

**Uses**

- [How large can two elements of the same power class be when they approach one at matching places?](binomial.md#pade-comparison-in-one-power-class)

**Extends**

- [How rapidly must two triples in one binomial power class and the same local cells separate in height?](binomial.md#height-gap-for-two-binomial-ratios)

<a name="global-rank-and-inertia-of-the-binomial-ratio-span"></a>

### How much of the canonical binomial ratio span survives all inertia restrictions?

- **Setting** · Any primitive equality in three nonunit powers V^k−εU^a=δZ^m with the actual signs, reduced labels a,k each four or an odd prime, and m&gt;k prime. No height or ordering restriction on a. Set α^k=εU^a, ζ a primitive kth root, with the canonical choices of BinomialFactorOrders. Write K=ℚ(ζ,α), M=K(μ&#95;m), F&#95;i=V−ζⁱα, R=F&#95;0/F&#95;1.
- **Additional condition** · R has no mth root in K. Consider only the span W of its conjugates modulo mth powers over M.

**Conclusion under these assumptions**

W equals the span of all factors. For odd k with irrational α its dimension is k−1, and the unramified kernel is all of W exactly if k∤Z and all characteristic tests pass, zero otherwise. At k=4 use the opposite plane and alternating line separately. At rational α use the squarefree cyclic polynomial P&#95;G for global activity, removing lcm(P&#95;k,P&#95;m) for the local losses. These give exact ranks in all cases. Every surviving class splits above kmUV and the dual of the kernel is a quotient of the class group with those primes inverted.

**Argument**

Use the connected affine orbit of edges and the signed product, then the multiplicity-free constituent decomposition. Test each global component by an element power test and its inertia by integral valuations above k and Frobenius digits or exact lifting depths at m. Include reducible actions, m dividing Z, and the local quartic exception without ordering a below m.

**Why it mattered in the search**

With gcd(k,Z)=1 and either a v&#95;m(U)&gt;k or m² dividing V the missing root forces a nonzero unramified quotient. With full translations and gcd(k,Z)&gt;1 even the entire conjugate span supplies none. The alternatives constrain this construction at every height.

**What this argument left unresolved**

A nonzero kernel on every actual input would require excluding the zero-kernel patterns or forcing an active passing component in the reducible cases. This gives neither the realization of any such pattern by a counterexample nor a class number bound, an order prime on U or an exclusion of Beal equalities.

**Sources cited in the record** · [S603](../sources/s601.md#s603) [S727](../sources/s676.md#s727)

[Read the note](../../proofs/BinomialRatioInertia.md#exact-test-at-every-height) · [Lean (supporting steps)](../../lean/BinomialRatioInertia.lean) · [Source record (JSON)](../records/global-rank-and-inertia-of-the-binomial-ratio-span.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BinomialRatioInertia.md](../../proofs/BinomialRatioInertia.md) — Galois span of the single canonical ratio, local inertia kernels over K(μ&#95;m) above k and m, split places, ranks and class-group quotient. The missing-root branch is conditional. No assertion that an equality realizes or avoids all zero-kernel cases.
- **Written argument · support** · [BinomialFactorOrders.md](../../proofs/BinomialFactorOrders.md#ideal-and-element-tests) — Canonical affine action, common prime depths and ordinary ideal and unit test.
- **Written argument · support** · [RadicalInertia.md](../../proofs/RadicalInertia.md#when-both-outside-degrees-are-prime-to-the-largest-exponent) — Earlier local splitting and irreducible-module tests with both outside degrees below m. The new proof handles the independent label and component tests.
- **Written argument · support** · [PowerRadicals.md](../../proofs/PowerRadicals.md#an-integral-polynomial-test) — Finite logarithm and partial fractions for the one-ordering obstruction when m is prime to UV.
- **Reference** · [perso.imj-prg.fr](<https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2>) — Darmon–Merel, Main Theorem part 2, excludes the primitive nontrivial signed fifth powers summing to a square at k=4 and m=a v&#95;m(U)=5.
- **Reference** · [jmilne.org](<https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=235>) — Milne, Kummer theory appendix, for duality with the abelian extension over the field containing μ&#95;m.
- **Reference** · [jmilne.org](<https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=168>) — Milne, Hilbert class field and the ideal class group for the unramified quotient.
- **Lean · support** · [BinomialRatioInertia.lean](../../lean/BinomialRatioInertia.lean) `Beal.BinomialRatioInertia.span_of_differences` — Recovers every class from differences when the total is zero and the number of factors is invertible.
- **Lean · support** · [BinomialRatioInertia.lean](../../lean/BinomialRatioInertia.lean) `Beal.BinomialRatioInertia.cyclic_kernel` — Computes the annihilator modulo a polynomial after a common factor is cancelled, given coprimality of the remaining factors.
- **Lean · support** · [BinomialRatioInertia.lean](../../lean/BinomialRatioInertia.lean) `Beal.BinomialRatioInertia.quartic_projections` — Recovers four times the first class from the opposite difference and alternating sum when the four classes total zero.
- **Lean · support** · [BinomialRatioInertia.lean](../../lean/BinomialRatioInertia.lean) `Beal.BinomialRatioInertia.quartic_depths` — Arithmetic of the two projected valuations at a high dyadic index, given the local depths.
- **Lean · support** · [BinomialRatioInertia.lean](../../lean/BinomialRatioInertia.lean) `Beal.BinomialRatioInertia.quartic_logs` — Both quartic logarithmic combinations from the product and adjacent entries when m divides Z.
- **Lean · support** · [BinomialRatioInertia.lean](../../lean/BinomialRatioInertia.lean) `Beal.BinomialRatioInertia.deep_threshold` — Strict local lifting inequality d/k &gt; m/(m−1) when d ≥ k+1 and k+1 &lt; m.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.radical_partial_fraction_bound` — Earlier numerator zero bound for a sum of simple fractions. The recorded command replays only that declaration.

Recorded checks from the repository root

```sh
lake env lean lean/BinomialRatioInertia.lean
{ printf 'import Mathlib.Tactic\nnamespace Beal\nopen Polynomial\n'; sed -n '/^theorem radical_partial_fraction_bound /,/^$/p' lean/ThreePowers.lean; printf '#print axioms radical_partial_fraction_bound\nend Beal\n'; } | lake env lean --stdin
```

</details>

**Uses**

- [How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?](binomial.md#mass-of-order-primes-from-a-binomial-factor-root)
- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)
- [When is at least one radical at a largest prime exponent globally nontrivial?](strategy.md#specified-radicals-at-the-largest-exponent)
- [Can the two radical orderings cancel their ramification at the largest prime?](strategy.md#ramification-for-three-distinct-exponents)

**See also**

- [If the factor ratio has no root, can its conjugates give an unramified extension?](binomial.md#unramified-combinations-of-binomial-factor-ratios)

<a name="quadratic-companion-cost-for-three-powers"></a>

### How much does the larger companion exponent cost when the two binomial roots may require a field extension?

- **Setting** · Any primitive positive sum of nonunit powers N=U^a,V^k,Z^m in any placement with exponents independently reduced to four or odd primes, k≤m. Let H be the largest term, d=log rad U, ρ=log rad(UVZ)/log H and Δ the fraction of log rad(UVZ) outside its largest contributor.
- **Setting** · Take the actual signs V^k−εN=δZ^m, α^k=εN, a primitive kth root ζ, K=ℚ(ζ,α) and F&#95;i=V−ζ^i α. For any x^m=F&#95;1/F&#95;0, y^m=F&#95;2/F&#95;0 let E=K(x,y), n=&#91;E:ℚ&#93; and t=(y−1)/(x−1). Neither a common class nor a bound on the support, exponents or height is assumed.
- **Input** · The corollaries in (2) also use log m≤680 k²d. The main inequality (1) is independent of this input. [LeastBasePrime.md](../../proofs/LeastBasePrime.md#the-cost-of-the-other-exponent)

**Conclusion under these assumptions**

With g=d+log(km), log(1+h(t))≤248 n g for absolute logarithmic height h and log log H≤256 n g≤256 k²m²g. Consequently log log H≤2^18 k⁴m²d and log log H≤2^27 Δ^(−2)ρ^(−6)d.

**Argument**

Take the field of two roots without requiring the mth roots of unity. Use the signed product for ramification, the different bound at the two possible wild primes, and uniqueness of the pair of simple lifts reducing to one to control the number of small places. Apply the explicit S-unit bound and recover the scale by the binomial polynomial.

**Why it mattered in the search**

The explicit dependence on m in the double logarithm improves from cubic to m² log m at fixed k and base support. The power of the inverse fraction Δ improves from three to two with a larger constant. It gives no contradiction for an isolated equality.

**What this argument left unresolved**

Relative degree m² is possible on the relaxed square control. The proof uses the support of the selected power but needs no lower bound on a. A uniform estimate avoiding positive powers of m in the double logarithm and an argument when all supports grow are missing.

**Sources cited in the record** · [S207](../sources/s151.md#s207) [S497](../sources/s451.md#s497) [S626](../sources/s601.md#s626)

[Read the note](../../proofs/BinomialUnitHeight.md) · [Computation (supporting steps)](../../scripts/verify_binomial_difference_units.py) · [Source record (JSON)](../records/quadratic-companion-cost-for-three-powers.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BinomialUnitHeight.md](../../proofs/BinomialUnitHeight.md) — All reduced labels including equal companions and fourth powers, every choice of the selected term and all sign placements. Includes the discriminant, place count, constants and the two radical estimates.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2019fa/LectureNotes12.pdf#page=9>) — Sutherland, Theorem 12.26 on the exponent of the local different in a separable extension.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3>) — Győry, Theorem A (2.1) and Lemma 1 for the S-unit equation and S-regulator.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704v1#page=7>) — Bérczes et al., Lemma 3.1 on class number times regulator.
- **Computation · support** · [verify_binomial_difference_units.py](../../scripts/verify_binomial_difference_units.py) — 28,149 orbits for 834 pairs (m,q) satisfy the order and residue size inequalities. Includes formal multipliers q that are not prime powers. These controls do not prove the number-field estimates.
  - For m in 3,4,5,7,11,13,17,19 and each integer q from 2 to 128 coprime to m, every nonzero orbit under multiplication by q on (ℤ/mℤ)². Also the arithmetic combining the constants in (1), (2) and (4).

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_difference_units.py
```

</details>

**Uses**

- [Does the specified global binomial ratio root give the double-logarithmic height bound without any order-prime mass restriction?](binomial.md#double-log-height-from-three-binomial-factors)

**Extends**

- [What uniform height rate follows from a single base when both companion exponents may vary?](support.md#triple-log-height-from-the-least-largest-base-prime)
- [What field and height does the difference ratio retain when the binomial root is missing?](binomial.md#height-of-the-binomial-difference-ratio)

<a name="full-phase-fibres-at-irrational-prime-degree"></a>

### Can counting normalized lists alone force different primes when the irrational odd prime binomial has no ratio root?

- **Setting** · Primitive signed equality V^k−εN=δZ^m in nonunit positive powers, k&lt;m odd primes. Real α^k=εN, K=Q(ζ,α), ζ primitive of order k. Write F&#95;i=V−ζ^i α, M=K(μ&#95;m) and L=M((F&#95;i/F&#95;0)^(1/m):1≤i&lt;k).
- **Additional condition** · α is irrational and F&#95;1/F&#95;0 is not an mth power in K. The finite-place assertion concerns q|NV away from m.

**Conclusion under these assumptions**

L/M has degree m^(k−1). Above every place of M over a single q|N away from m all normalized lists occur once on the extensions to L. The same holds for the rotated ratios over q|V away from m. Counting the occurrence of lists over these lifts alone gives no distinct rational prime count.

**Argument**

Use simplicity of the affine permutation module modulo constants, then independent Kummer rotations and simple lifting at every base place. Average indicators over the extensions.

[Precedents and comparison](../METHODS.md#padé-bounds-radicals-and-cubic-trace-units)

**Why it mattered in the search**

Locates the obstruction to applying the equal-exponent projection or the earlier extraction-based count on the general irrational odd prime branch.

**What this argument left unresolved**

The result leaves open methods correlating distinct primes or using information beyond the residue list.

[Read the note](../../proofs/FullPhaseFibres.md) · [Computation (supporting steps)](../../scripts/verify_projected_phases.py) · [Source record (JSON)](../records/full-phase-fibres-at-irrational-prime-degree.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FullPhaseFibres.md](../../proofs/FullPhaseFibres.md) — Full orbit and local splitting for all such primes, both orientations, and the precise limitation for labels depending only on the list.
- **Computation · support** · [verify_projected_phases.py](../../scripts/verify_projected_phases.py) — 2475 lifted lists, including the unique branch reducing to one on each coordinate. These model a local fibre only.
  - Local model F&#95;i=1−qζ^i modulo q² for (k,m,q)=(3,5,31),(3,7,211),(5,7,71).

Recorded checks from the repository root

```sh
python3 -B scripts/verify_projected_phases.py
```

</details>

**Uses**

- [What field and height does the difference ratio retain when the binomial root is missing?](binomial.md#height-of-the-binomial-difference-ratio)

**Extends**

- [Can contact at the simultaneous near-one branches of two cubic factor roots beat the height cost of their full phase product for a single candidate?](phase.md#contact-after-clearing-both-cubic-root-phases)

**See also**

- [Which phase orbits force distinct rational primes on equal prime bases even without full extraction?](traces.md#projected-phases-on-equal-prime-bases)

<a name="double-log-height-from-three-binomial-factors"></a>

### Does the specified global binomial ratio root give the double-logarithmic height bound without any order-prime mass restriction?

- **Setting** · Any primitive positive sum of nonunit powers N=U^a,V^k,Z^m with height H and independently reduced labels 4 or odd primes, m&gt;k prime. Use V^k−εN=δZ^m in any placement, K=Q(ζ,α), ζ primitive of order k, α^k=εN, F&#95;i=V−ζ^i α. Put d=log rad U, ρ=log rad(UVZ)/log H and P&#42; the least largest base prime.
- **Additional condition** · F&#95;0/F&#95;1 is an mth power in K with the orientation in BinomialFactorOrders.md, or more generally any three distinct factors share one class modulo K^{×m}. The bound in terms of P&#42; uses the hypothesis at a minimizing U.
- **Input** · The equality gives log m≤680 k²d independently of order-prime mass. [LeastBasePrime.md](../../proofs/LeastBasePrime.md#the-cost-of-the-other-exponent)

**Conclusion under these assumptions**

Under the extra class condition log log H≤2^10 k³d. If U minimizes the largest prime factor then log log H≤2^17 ρ^(−3)P&#42;. No restriction on the ordering of a, the radical concentration or the mass of order primes is needed.

**Argument**

Use the conjugate edge action and signed product, or take relative roots of three factors and normalize at each place. A difference ratio and its complement are S-units over kU. Bound their heights by Győry–Yu with explicit regulator, discriminant and place costs. Recover the scale by a nonzero binomial polynomial and use primitivity and the logarithmic bound on m.

**Why it mattered in the search**

Proves the requested double logarithm throughout the specified global-root branch and on any three-factor coincidence. It does not prove universal extraction or the unrestricted estimate.

**What this argument left unresolved**

The equality has not supplied a common class for three factors. In particular the double logarithm without any global class hypothesis at the minimizing base remains open.

**Sources cited in the record** · [S206](../sources/s151.md#s206) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626)

[Read the note](../../proofs/GlobalRootHeight.md) · [Computation (supporting steps)](../../scripts/verify_global_root_height.py) · [Source record (JSON)](../records/double-log-height-from-three-binomial-factors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [GlobalRootHeight.md](../../proofs/GlobalRootHeight.md) — All heights and sign placements. Includes the specified split odd orientation, fourth powers, the wider three-class hypothesis, rank zero, exceptional leading cancellation and explicit constants. No assertion that an arbitrary split conjugate pair connects three factors.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3>) — Győry, Theorem A (Győry–Yu) equation (2.1) and Lemma 1 on page 515, for the explicit S-unit and S-regulator upper bounds.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/load_doc.php?p=2418&t=abs#page=1>) — The 2020 corrigendum fixes the sign in Proposition 5 and preserves the conclusions.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=7>) — Bérczes et al., Lemma 3.1, bound on the class number times ordinary regulator.
- **Computation · support** · [verify_global_root_height.py](../../scripts/verify_global_root_height.py) — 17142 field triples verified the normalized scale equation and recovery. Algebra controls only, no number-field height search.
  - Finite fields for (k,m,p)=(3,5,13),(4,7,17),(5,7,31),(7,11,29),(11,13,23). Every nonzero V outside the kth roots of unity, α=1, every ordered triple of distinct roots, and separate t=λ checks. Translation and split edge orbits and arithmetic constants.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_global_root_height.py
```

</details>

**Uses**

- [What uniform height rate follows from a single base when both companion exponents may vary?](support.md#triple-log-height-from-the-least-largest-base-prime)
- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)

**Extends**

- [How large must the largest prime of each base be in terms of the radical exponent?](abc.md#least-largest-base-prime-at-positive-radical-exponent)
- [How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?](binomial.md#mass-of-order-primes-from-a-binomial-factor-root)

**See also**

- [If the factor ratio has no root, can its conjugates give an unramified extension?](binomial.md#unramified-combinations-of-binomial-factor-ratios)
- [How many places and how large a regulator does each signed power S-unit normalization force?](support.md#power-s-unit-place-and-regulator-bounds)

<a name="linear-degree-cost-for-the-triple-logarithm"></a>

### How far does the reduced-degree exponent cutoff improve the triple logarithm of the height at every base?

- **Setting** · Any primitive positive sum of three nonunit powers with exponents at least three. Choose any term N, let d=log rad N, and order the independently reduced companion labels k≤m, each four or an odd prime. Let H₀ be the largest term, ρ the log radical of the product divided by log H₀, and P&#95;&#42; the least of the three largest base primes.
- **Input** · The conjugate trace estimate gives log log H₀≤1024 k² m(d+log(km)). [TraceUnitHeight.md](../../proofs/TraceUnitHeight.md)
- **Input** · For m&gt;k prime, log m≤300k(d+log k), using the fourth-power and square theorem at k=4. [PrimeDegreeLattice.md](../../proofs/PrimeDegreeLattice.md#exponent-bound)

**Conclusion under these assumptions**

With log₃ denoting three iterated natural logarithms, log₃ H₀≤512 k(d+log k) and log₃ H₀≤2048 ρ⁻¹(d+log(4/ρ)). In particular log₃ H₀≤4096 ρ⁻¹(P&#95;&#42;+log(4/ρ)).

**Argument**

Take logarithms of the trace estimate. Either the selected support supplies half the log radical or the smaller companion degree is below 4/ρ. Use the elementary primorial estimate at a minimizing base.

**Why it mattered in the search**

Improves the quadratic dependence on the smaller companion degree for the triple logarithm without a distribution assumption on the radical.

**What this argument left unresolved**

The factor m in the double logarithm estimate remains. At fixed radical share the new result still permits P&#95;&#42; to grow without bound.

**Possible sources in related files** · [S014](../sources/s001.md#s014) [S150](../sources/s076.md#s150) [S206](../sources/s151.md#s206) [S560](../sources/s526.md#s560) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626)

[Read the note](../../proofs/PrimeDegreeLattice.md#consequence-for-the-triple-logarithm) · [Computation (supporting steps)](../../scripts/verify_prime_degree_lattice.py) · [Source record (JSON)](../records/linear-degree-cost-for-the-triple-logarithm.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimeDegreeLattice.md](../../proofs/PrimeDegreeLattice.md#consequence-for-the-triple-logarithm) — Equations (7) and (8) for all stated triples and placements, including equal labels and m=4.
- **Computation · support** · [verify_prime_degree_lattice.py](../../scripts/verify_prime_degree_lattice.py) — Checks 3489 discriminant exponents, 1944 residue order bounds, the numerical coefficients through degree 101 and 115 exact lattices with successive minima, primitive lifts and vertical coefficients. These finite checks support the exponent argument only.
  - All k=4 or odd primes through 101, depths 1..3k, and single-place models for all g|k, f|g and odd primes through 97. Ranks 2..6 for m=5,7,11 with diagonal m, final spacing 1 and shifts (s i²+i−1) mod m, 0≤s&lt;m and 1≤i&lt;rank.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_prime_degree_lattice.py
```

</details>

**Uses**

- [Can the cubic exponent cutoff be extended to four and all odd prime degrees with log m bounded linearly in k times d+log k?](binomial.md#prime-exponent-cutoff-in-reduced-degrees)
- [Can the degree-m trace unit save a factor m in the double logarithm for the larger companion exponent?](traces.md#linear-companion-cost-from-conjugate-trace-units)
- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)

**Extends**

- [What uniform height rate follows from a single base when both companion exponents may vary?](support.md#triple-log-height-from-the-least-largest-base-prime)

<a name="prime-exponent-cutoff-in-reduced-degrees"></a>

### Can the cubic exponent cutoff be extended to four and all odd prime degrees with log m bounded linearly in k times d+log k?

- **Setting** · Pairwise coprime integers N,V,Z&gt;1 satisfy V^k−εN=δZ^m with ε,δ signs, k four or an odd prime, m&gt;k prime. No perfect power condition is required on N.
- **Setting** · Over primes q|N put g&#95;q=gcd(k,v&#95;q(N)), D=∏ q^((k−g&#95;q)/2), L=max q^(g&#95;q−1) and d=log rad N.
- **Additional condition** · When k=4 require N nonsquare. In a primitive sum of three nonunit powers the preceding fourth-power theorem supplies this restriction for m&gt;4. [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md)

**Conclusion under these assumptions**

m≤(100k)^(50k) D L (1+d)^(k+1), hence log m≤300k(d+log k) without excluding class number divisors, primes on k or kth powers of N in odd degree.

**Argument**

Bound the discriminant with an integral lattice. Use successive minima to control the product of generator heights at the same time as the coefficients. Apply Yu with the norm restriction on residue groups and sum over the support. For a split binomial use a cyclotomic ratio and complex conjugation.

**Why it mattered in the search**

Controls the larger companion exponent using one term’s support and the smaller reduced companion degree, in every placement.

**What this argument left unresolved**

The bound grows with k and with the prime support. It does not give an absolute exponent cutoff or exclude any whole reduced signature by itself.

**Sources cited in the record** · [S014](../sources/s001.md#s014) [S150](../sources/s076.md#s150) [S206](../sources/s151.md#s206) [S560](../sources/s526.md#s560)

[Read the note](../../proofs/PrimeDegreeLattice.md) · [Computation (supporting steps)](../../scripts/verify_prime_degree_lattice.py) · [Source record (JSON)](../records/prime-exponent-cutoff-in-reduced-degrees.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimeDegreeLattice.md](../../proofs/PrimeDegreeLattice.md) — All indicated inputs, including a target supported on the prime of k and the separate cyclotomic case. Uses external height, regulator and logarithmic form estimates.
- **Computation · support** · [verify_prime_degree_lattice.py](../../scripts/verify_prime_degree_lattice.py) — Checks 3489 discriminant exponents, 1944 residue order bounds, the numerical coefficients through degree 101 and 115 exact lattices with successive minima, primitive lifts and vertical coefficients. These finite checks support the exponent argument only.
  - All k=4 or odd primes through 101, depths 1..3k, and single-place models for all g|k, f|g and odd primes through 97. Ranks 2..6 for m=5,7,11 with diagonal m, final spacing 1 and shifts (s i²+i−1) mod m, 0≤s&lt;m and 1≤i&lt;rank.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1511.00607#page=2>) — Blanksby and Montgomery height bound in (2).
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=7>) — Bérczes et al., Lemma 3.1 on class number and regulator.
- **Reference** · [archive.ymsc.tsinghua.edu.cn](<https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6782-11511_2013_Article_106.pdf#page=8>) — Yu, Theorem 1, formulas (1.6), (1.9), (1.22)–(1.24), and tables (1.28) and (1.30).
- **Reference** · [msp.org](<https://msp.org/ant/2025/19-4/ant-v19-n4-s.pdf#page=69>) — Gherga and Siksek, Theorems 5.4 and 5.5 for the ordinary local and archimedean estimates.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_prime_degree_lattice.py
```

</details>

**Extends**

- [Can the cubic exponent be bounded only by the prime support of the selected noncube term, including targets divisible by three?](cubic-units.md#cubic-exponent-from-the-base-radical)
- [Can one avoid paying twice for the height of a generator when using the cubic norm at one ramified prime?](cubic-units.md#linear-unit-cost-for-the-cubic-exponent)

**See also**

- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)

<a name="ramified-binomial-classes-and-distinct-reductions"></a>

### Does ramification force a global root in degrees beyond three, and how much of a multiplier must support distinct reductions?

- **Setting** · Pairwise coprime positive integers N,V,Z satisfying V^k−εN=δZ^m with either sign in each position.
- **Setting** · D is the product of full prime powers of d at q∤k for which the factor degrees of x^k−sm modulo q are all 1 if r=ord&#95;m(q)=1, or all r apart from at most one linear factor if r&gt;1. B=d/D, b=k(k−1)/2.
- **Additional condition** · N=m^e d^k with integers e≥3, d≥1, gcd(e,k)=1 and m∤d. Prime m in &#91;19,101&#93;, &#91;29,101&#93;, &#91;37,101&#93;, &#91;53,73&#93; for k=3,4,5,7 respectively. Put s=1 for odd k and s=ε otherwise.

**Conclusion under these assumptions**

Necessarily e≥k+1 and D&gt;m^(1/7+(m−k−1)(e−k−1)/k) B^((m−2k)/b−1). In fact this holds with D restricted to the primes where all conjugates of the resulting integral root have distinct reductions, and B adjusted accordingly.

**Argument**

Project logarithmic derivatives of S-units modulo m. Use dyadic valuation rows and a split test at 389 for exceptional quartics. Bound the discriminant from coincident reductions and compare conjugate moduli at infinity.

**Why it mattered in the search**

Excludes N=m^e in all placements for the 57 pairs under the exponent assumptions, without bounding V. Also excludes N=(m^u t^k)^a with a&gt;2, u≥1, au coprime to k and m∤t whenever the necessary inequality fails at e=au and d=t^a.

**What this argument left unresolved**

The table does not establish the rank or class hypotheses for arbitrary primes. Multipliers with enough prime powers passing the factor test remain possible. This does not treat general selected bases.

**Possible sources in related files** · [S550](../sources/s526.md#s550) [S588](../sources/s526.md#s588)

[Read the note](../../proofs/RamifiedBinomialClasses.md) · [Computation (supporting steps)](../../scripts/verify_ramified_classes.gp) · [Source record (JSON)](../records/ramified-binomial-classes-and-distinct-reductions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RamifiedBinomialClasses.md](../../proofs/RamifiedBinomialClasses.md) — Class reduction, both quartic signs and parities, local coefficient and Frobenius tests, the discriminant and norm inequalities, and the application of the finite certificates to unbounded e,d,V,Z.
- **Computation · support** · [verify_ramified_classes.gp](../../scripts/verify_ramified_classes.gp) — Certifies class number multiples coprime to m, ideal support, requisite ranks, the two exceptional character vectors with no survivors and the strict integer inequality at e=k+1.
  - PARI/GP 2.15.4 over all 57 pairs in the four prime intervals, 74 fields including both quartic signs, all permitted projections, eight dyadic systems and 390 projective choices per surviving class modulo 389.

Recorded checks from the repository root

```sh
gp -fq -s 128M scripts/verify_ramified_classes.gp
```

</details>

**Extends**

- [Can inertia at the companion exponent remove the restriction on cube size?](cubic-units.md#ramified-cubic-unit-exclusions)
- [How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?](binomial.md#mass-of-order-primes-from-a-binomial-factor-root)

<a name="required-binomial-reductions-on-both-terms"></a>

### Can the same candidate be forced to realize every reduction configuration without reflection symmetry on both terms?

- **Setting** · Primitive positive equality V^k−εN=δZ^m in nonunit terms N=U^a,V^k,Z^m with signs in any placement, a&gt;2, k four or an odd prime, m&gt;k+1 prime, H the largest term. Put α^k=εN, ζ primitive of order k, K=Q(ζ,α) and Y=log max(V,|α|).
- **Setting** · For q|L take the multiset of exponents of the reductions of c&#95;i/c&#95;0 in μ&#95;m, up to common affine change over F&#95;m, with all zeros at m. For a configuration without a reflection x↦b−x write u for its number of ordered lists starting with zero.
- **Additional condition** · The binomial factors V−ζ^i α have mth roots β&#95;i in K. For L=N use c&#95;i=β&#95;i and for L=V^k use c&#95;i=ζ^(li)β&#95;{−i}, lm≡1 mod k.
- **Additional condition** · n=m^(k−1), r=8kn and Y≥100 n² r² log(2mnr).
- **Input** · For the example at k=7,m=73, N=73^e d^7, e≥3, 7∤e, 73∤d, the existing class certificate gives extraction. [RamifiedBinomialClasses.md](../../proofs/RamifiedBinomialClasses.md)

**Conclusion under these assumptions**

On each row each such configuration has sum of (v&#95;q(L)/k) log q at least uY/(2n). Both bases require a partial coincidence prime 1 mod m, and one distinct prime 1 mod km per orbit of k-element subsets with trivial affine stabilizer. In that example Y≥10^52 forces at least 309895 distinct primes 1 mod 511 on each of d and V, plus a separate prime 1 mod 73.

**Argument**

Impose Taylor contact on all other lists in the simultaneous radical function field. Use a rotation product to protect specialization by height. Complex conjugation forces a reflection when the parameter is small at infinity, so those places contribute the missing size in the norm comparison.

**Why it mattered in the search**

Forces partial coincidences beyond the split case at explicit large height, so the reduced support bound absorbs log m. Also forces many distinct prime divisors as m grows at fixed k.

**What this argument left unresolved**

Requires extraction in the original field and a large height. No bound is obtained on the available number of primes of the prescribed types.

**Possible sources in related files** · [S550](../sources/s526.md#s550) [S588](../sources/s526.md#s588)

[Read the note](../../proofs/RequiredBinomialReductions.md) · [Computation (supporting steps)](../../scripts/verify_binomial_chords.py) · [Source record (JSON)](../records/required-binomial-reductions-on-both-terms.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RequiredBinomialReductions.md](../../proofs/RequiredBinomialReductions.md) — All stated labels and both rows, finite and infinite places, the explicit threshold, distinct prime implications and count for triples. Includes the seven-element stabilizer count at m=73.
- **Computation · support** · [verify_binomial_chords.py](../../scripts/verify_binomial_chords.py) — 6100 dimension and degree bounds, singleton reflection checks and affine orbit enumeration including three free orbits at (3,23). The auxiliary polynomials are constructed in the proof only. Verifies 309895 orbits by the formula and Y₀&lt;10^52.
  - All k-element subsets for k=3 with primes 5≤m≤31 and (k,m)=(4,7),(5,7). All 0≤s≤m^(k−1) for each pair. Also the inclusion-exclusion formula and a rational exponential estimate at (7,73).

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_chords.py
```

</details>

**Uses**

- [How much of each term forces distinct reductions, and which primes enter the difference ratio height?](binomial.md#two-discriminants-and-partial-coincidences)
- [Does ramification force a global root in degrees beyond three, and how much of a multiplier must support distinct reductions?](binomial.md#ramified-binomial-classes-and-distinct-reductions)

**Extends**

- [How large can the completely split part G of the cubic reference difference be under the simultaneous coefficient equations and the actual archimedean size gap?](phase.md#size-of-the-cubic-reference-split-part)

**See also**

- [For two equal prime labels, must a conjugate pair of differences have unequal valuations on each base?](binomial.md#asymmetric-coincidences-at-equal-exponents)

<a name="determinant-cost-of-the-simultaneous-binomial-approximations"></a>

### What precision and size would a second fraction need in the simultaneous diagonal binomial determinant test?

- **Setting** · Any positive primitive sum of three nonunit powers with independently reduced labels, at any height. Choose any term U^a with companions V^k and Z^m, k≤m. Let σ=−1 when U^a is the height and +1 otherwise. For m=bk+j put Q=Z^b, w=Z^(j/k), T=max(V,wQ) and κ=∏&#95;{ℓ|U}ℓ^vℓ(k).
- **Setting** · The approximation test concerns m&gt;k and Z^j not a rational kth power. In the complementary cases the companion labels can both be taken to be k. Use the homogeneous diagonal Padé bound (4), including the gcd credits Gₙ, and for the area test only the precision and size certified by the specified symmetric lattice region and prescribed coordinate factors.

**Conclusion under these assumptions**

The combined precision for V/Q lies in &#91;T^k/κ,kT^k/κ&#93;. An independent fraction matching all of it has weighted size at least w G₀ T^(k−1)/(2κ). At every positive degree the strict test (6) fails for the original fraction and all signed Laurent monomials solving the formal root congruence. It fails also for any new numerator with denominator divisible by Q when Z^m≥H/2. A pure area guarantee cannot certify (6) even granting primitivity, the prescribed powers absorbed from Z^j and divisor credits from both V and Q.

**Argument**

Choose roots at every selected prime and record the real contribution in both difference orderings. Homogenize the Taylor identity to keep integrality at primes of k. Compare the product of the local precision overlaps with the cleared determinant cost. Formal substitution forces reduced argument height ≥T^k. In the plane area test the exponent margin is (k−2)(n(k−2)−1), nonnegative for every k≥3 and n≥1.

**Why it mattered in the search**

The full selected-base divisibilities give an explicit separation bound for of distinct approximations. The tested uses of them do not remove the m³ cost from the double-logarithmic height estimate for the least largest base prime. No Beal equality is excluded by this limitation.

**What this argument left unresolved**

The area estimate allows individual lattice points of smaller size. A better second approximation, unexpected common factors or a different construction may still yield a height estimate. The unrestricted double-log rate and Beal remain open.

**Possible sources in related files** · [S093](../sources/s076.md#s093) [S191](../sources/s151.md#s191)

[Read the note](../../proofs/SimultaneousBinomial.md#decision) · [Lean (supporting steps)](../../lean/SimultaneousBinomial.lean) · [Computation (supporting steps)](../../scripts/verify_binomial_gap.py) · [Source record (JSON)](../records/determinant-cost-of-the-simultaneous-binomial-approximations.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SimultaneousBinomial.md](../../proofs/SimultaneousBinomial.md) — All signs and selected primes including the extension at k=4 and v₂(U^a)=3. Derives (1)–(10), proves the formal and area limitations and states which additional arithmetic information is outside them.
- **Written argument · support** · [BinomialPowerGap.md](../../proofs/BinomialPowerGap.md#the-approximation-with-the-prescribed-denominator) — Diagonal Taylor identity and adjacent determinant for exponent 1/k, and integral scaling of the binomial coefficients. The near-power offset hypothesis of the earlier height application is unused.
- **Lean · support** · [SimultaneousBinomial.lean](../../lean/SimultaneousBinomial.lean) `Beal.SimultaneousBinomial.fourth_correction` — The integer identity giving the exceptional dyadic polynomial after scaling at depth three.
- **Lean · support** · [SimultaneousBinomial.lean](../../lean/SimultaneousBinomial.lean) `Beal.SimultaneousBinomial.real_overlap` — Real determinant bound from the two real error bounds and sizes.
- **Lean · support** · [SimultaneousBinomial.lean](../../lean/SimultaneousBinomial.lean) `Beal.SimultaneousBinomial.first_step` — Exact first diagonal determinant for the original fraction.
- **Lean · support** · [SimultaneousBinomial.lean](../../lean/SimultaneousBinomial.lean) `Beal.SimultaneousBinomial.full_seed` — Failure of the strict numerical comparison when the starting weighted size and reduced height are at least T and T^k, given the available precision and factor bounds.
- **Lean · support** · [SimultaneousBinomial.lean](../../lean/SimultaneousBinomial.lean) `Beal.SimultaneousBinomial.seed_threshold` — Logarithmic elimination of log T in the second necessary condition of (7).
- **Lean · support** · [SimultaneousBinomial.lean](../../lean/SimultaneousBinomial.lean) `Beal.SimultaneousBinomial.area_cost` — Algebraic lower cost after the lattice area requirement and the prescribed factor credits.
- **Lean · support** · [SimultaneousBinomial.lean](../../lean/SimultaneousBinomial.lean) `Beal.SimultaneousBinomial.area_margin` — The degree inequality and its unique equality case k=3 and n=1.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.pade_adjacent_separation` — Focused replay. A nonzero adjacent determinant ensures one of the two comparisons with the given fraction is independent.
- **Computation · support** · [verify_binomial_gap.py](../../scripts/verify_binomial_gap.py) — Checks the inherited Padé identities, scalings and signed remainders on this finite domain. The uniform argument and new local precision estimates are written proofs.
  - Inherited exact check for degrees 0 through 7, all 0&lt;j&lt;r for r=3,4,5,7,11,13 and offsets −3,1,2 at 3^r.

Recorded checks from the repository root

```sh
lake env lean lean/SimultaneousBinomial.lean
{ printf 'import Mathlib.Tactic\nnamespace Beal\n'; sed -n '/^theorem pade_adjacent_separation /,/^$/p' lean/ThreePowers.lean; printf '#print axioms pade_adjacent_separation\nend Beal\n'; } | lake env lean --stdin
python3 -B scripts/verify_binomial_gap.py
```

</details>

**Uses**

- [How large is the gap below a power of h^r+1?](gaps.md#the-gap-below-a-right-hand-power)

**See also**

- [Can exact divisibility at the selected base improve the prime bound?](support.md#simultaneous-binomial-approximation-at-the-selected-base)
- [What uniform height rate follows from a single base when both companion exponents may vary?](support.md#triple-log-height-from-the-least-largest-base-prime)
- [Can simultaneous congruences on both whole summands transfer a shared exponent to a whole pair?](support.md#full-summand-congruences-with-no-shared-exponent)

<a name="small-targets-for-one-binomial-ratio"></a>

### Can a single missing-root candidate be expressed as a simultaneous approximation to conjugates of a target of bounded height?

- **Setting** · Pairwise coprime N,V,Z&gt;1 with V^k−εN=δZ^m, any placement, m&gt;k≥3 with m prime. Take α^k=εN, ζ primitive of order k, K=ℚ(ζ,α), w=V/α, A=(w−ζ)/(w−1), G=log(k rad N). Use all places over N and infinity with normalized weights.
- **Additional condition** · A is not an mth power in K.

**Conclusion under these assumptions**

There exist y in K and β of degree m over K with β^m=y^m/A, h(β)≤4G and |h(w)−m h(y)|≤4mG+log 2. The sum L of the weighted positive log inverse distances |1−y/η| to the best local roots η of β^m lies between h(w)−log(16m) and h(w)+log(12m).

**Argument**

Remove multiples of m from the ideal valuations. Apply Minkowski in disks scaled by |A|^(1/m) to choose a small target. Compare all local roots by the derivative product and the principal logarithm.

**Why it mattered in the search**

For Beal, an effective upper bound L≤(m−1)h(y)+exp(C k^c log rad N+C log m) would give the requested height rate even for an isolated candidate.

**What this argument left unresolved**

The direct comparison gives coefficient m on h(y). An effective saving with the required error is open.

**Sources cited in the record** · [S507](../sources/s451.md#s507)

[Read the note](../../proofs/SingleBinomialApproximation.md) · [Source record (JSON)](../records/small-targets-for-one-binomial-ratio.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SingleBinomialApproximation.md](../../proofs/SingleBinomialApproximation.md) — Uniform target height, both proximity inequalities, and the conditional implication for one point. No saving in the leading coefficient is claimed.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2025/LectureNotes14.pdf#page=3>) — Minkowski's lattice theorem and the ideal covolume, Theorem 14.13 and Corollary 14.17.

</details>

**Uses**

- [How rapidly must two triples in one binomial power class and the same local cells separate in height?](binomial.md#height-gap-for-two-binomial-ratios)

**See also**

- [What field and height does the difference ratio retain when the binomial root is missing?](binomial.md#height-of-the-binomial-difference-ratio)

<a name="asymmetric-coincidences-at-equal-exponents"></a>

### For two equal prime labels, must a conjugate pair of differences have unequal valuations on each base?

- **Setting** · Odd primes k&lt;m, nonzero pairwise coprime rational integers V,U,Z with V^k−U^k=Z^m. Write ζ for a primitive kth root of unity.
- **Additional condition** · All V−Uζ^i have mth roots in Q(ζ). This is automatic for k=3 and 3∤Z.

**Conclusion under these assumptions**

Each of |U| and |V| has a prime q∤km with f=ord&#95;k(q) odd and m|q^f−1. In the corresponding orientation some pair of extracted roots coincides but its conjugate pair does not at a place over q. If k−1 is a power of two, each base has its own q≡1 mod km.

**Argument**

Assuming every conjugate quotient is a unit forces it to be a root of unity. First-order reduction at ζ−1 fixes all phases. A congruence at m rules out the collinear case and a missing binomial coefficient class rules out a regular polygon.

**Why it mattered in the search**

Gives an all-height necessary condition on two equal labels. For two cubes with 3∤Z it is independent of the preprint claiming the full signature.

**What this argument left unresolved**

No upper bound on the forced primes. Extraction is not automatic for general k. The cubic application here assumes 3∤Z.

**Possible sources in related files** · [S479](../sources/s451.md#s479) [S546](../sources/s526.md#s546)

[Read the note](../../proofs/SplitBinomialChords.md) · [Computation (supporting steps)](../../scripts/verify_binomial_chords.py) · [Source record (JSON)](../records/asymmetric-coincidences-at-equal-exponents.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SplitBinomialChords.md](../../proofs/SplitBinomialChords.md) — All odd prime pairs under extraction, both base orientations, exceptional straight line, rational coefficient obstruction and automatic cubic extraction away from 3.
- **Computation · support** · [verify_binomial_chords.py](../../scripts/verify_binomial_chords.py) — 7150 first-order slope checks and finite coefficient identities. The uniform proof uses the valuation inequality for arbitrary j.
  - All b≠0 and u modulo k, all index pairs for (k,m)=(3,5),(5,7),(7,11),(11,13). Interior binomial coefficients, missing residue classes and coefficient ratios for these labels.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_chords.py
```

</details>

**Uses**

- [How much of each term forces distinct reductions, and which primes enter the difference ratio height?](binomial.md#two-discriminants-and-partial-coincidences)

**Extends**

- [How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?](binomial.md#mass-of-order-primes-from-a-binomial-factor-root)

<a name="two-discriminants-and-partial-coincidences"></a>

### How much of each term forces distinct reductions, and which primes enter the difference ratio height?

- **Setting** · Primitive positive equality V^k−εN=δZ^m in nonunit terms N=U^a,V^k,Z^m with signs in any placement, a&gt;2, k four or an odd prime, m&gt;k+1 prime, H the largest term. Put α^k=εN, ζ primitive of order k, K=Q(ζ,α) and Y=log max(V,|α|).
- **Setting** · For q|L count coincident pairs among the c&#95;i at any place above q. G&#95;L contains full prime powers with no coincidence and R&#95;L is the radical on primes with some but not all coincidences. W is the product of primes where v&#95;q(N) is not divisible by k. Put b=k(k−1)/2, T=(Y+log 2)/m, C=log(k)/(k−1), d&#95;L=log(2 W R&#95;L).
- **Additional condition** · The binomial factors V−ζ^i α have mth roots β&#95;i in K. For L=N use c&#95;i=β&#95;i and for L=V^k use c&#95;i=ζ^(li)β&#95;{−i}, lm≡1 mod k.
- **Input** · The existing difference ratio bound and recovery apply once the field discriminant and the set of places are bounded. [GlobalRootHeight.md](../../proofs/GlobalRootHeight.md#explicit-height-of-the-difference-ratio)

**Conclusion under these assumptions**

For each L, log(G&#95;L)/k ≥ Y−(b+2k)T−bC−(k+2)log 2−1&#95;{m|L}log m. Both G&#95;L≥√H if m≥16k² log₂(k) with base two. Also log log H≤100k³d&#95;L+log(25k)+3 log m, hence ≤128k³d&#95;L if R&#95;L&gt;1.

**Argument**

Rotate and reindex the extracted roots. Compare the two Vandermonde determinants with pairwise depths at finite places and conjugate moduli at infinity. Common depths cancel from the normalized difference ratios.

**Why it mattered in the search**

On the root branch this forces prime powers with prescribed Frobenius types on both terms. Only the field support and partial coincidences enter the unit bound, independent of the 57-pair table.

**What this argument left unresolved**

The root condition can fail. The inequalities alone do not force partial coincidences or prohibit large products of primes with permitted splitting.

**Possible sources in related files** · [S206](../sources/s151.md#s206) [S326](../sources/s301.md#s326) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626)

[Read the note](../../proofs/TwoBinomialDiscriminants.md) · [Computation (supporting steps)](../../scripts/verify_binomial_chords.py) · [Source record (JSON)](../records/two-discriminants-and-partial-coincidences.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TwoBinomialDiscriminants.md](../../proofs/TwoBinomialDiscriminants.md) — Both rows for every stated label and sign, including characteristic m, the factor degree tests, explicit mass and reduced support estimates.
- **Computation · support** · [verify_binomial_chords.py](../../scripts/verify_binomial_chords.py) — 156 finite-field rows check the rotation, nonzero determinants and normalization. These do not certify any candidate equality.
  - Every nonzero V outside the kth roots of unity at (k,m,p)=(3,5,13),(4,7,17),(5,7,31),(7,11,29),(11,13,23), α=1. All affine index shifts and invertible slopes modulo these k.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_chords.py
```

</details>

**Uses**

- [Does the specified global binomial ratio root give the double-logarithmic height bound without any order-prime mass restriction?](binomial.md#double-log-height-from-three-binomial-factors)
- [How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?](binomial.md#mass-of-order-primes-from-a-binomial-factor-root)

**Extends**

- [Does ramification force a global root in degrees beyond three, and how much of a multiplier must support distinct reductions?](binomial.md#ramified-binomial-classes-and-distinct-reductions)

<a name="shallow-congruence-for-an-integral-binomial-root"></a>

### When m exactly divides V and the binomial root is integral, what must the signed equality force modulo m² independently of the ratio class?

- **Setting** · For all integers V,U,Z and signs ε,δ in {1,−1}, take V^k−εU^a=δZ^m with gcd(V,U)=1 as supplied by primitivity. Allow every natural a.
- **Additional condition** · Restrict to odd primes k&lt;m, an integer α with α^k=εU^a, and m dividing V but m² not dividing V. No assumption on R or on height.

**Conclusion under these assumptions**

For every such input k divides Z and some integer A satisfies k(V−α)=A^m. Modulo m² one has A^m ≡ k(V−α), (−α)^m ≡ −α and V ≡ α(1−k^(m−1)).

**Argument**

Absorb δ into Z. Put x=−α. Modulo m², x^k is an mth power and hence fixed by raising to m. Expand at x and cancel the unit kx^(k−1) to get x^m ≡ x. If k does not divide F=V−α, the two factors of the difference are coprime, making F an mth power. The congruence lemma with multiplier 1 contradicts m² not dividing V. Thus k divides F and Z. The quadratic expansion gives a product kF times a cofactor congruent to α^(k−1) modulo F, coprime to kF. Extract the signed power and apply the lemma with multiplier k.

**Attribution and scope**

We use the factorisation of a difference of powers and reduction modulo m². The formal result selects a residue class under the integral root and exact divisibility assumptions. It does not supply those assumptions.

[Precedents and comparison](../METHODS.md#local-lifting-and-congruence-controls)

**Why it mattered in the search**

This restricts primitive Beal equalities in the shallow integral-root case to one residue of V for each α, without invoking the conditional inertia classification.

**What this argument left unresolved**

Whether a primitive nonunit three-power equality can realize the surviving residue class remains open. This gives no general unramified class.

[Catalogue entry](../../research/catalogue/part-11.md#shallow-congruence-for-an-integral-binomial-root) · [Lean (claim)](../../lean/ShallowRatio.lean) · [Source record (JSON)](../records/shallow-congruence-for-an-integral-binomial-root.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Lean · claim** · [ShallowRatio.lean](../../lean/ShallowRatio.lean) `Beal.ShallowRatio.primitive_shallow_ratio` — Full implication for both independent signs and arbitrary natural a, deriving coprimality of V and α from that of V and U.
- **Lean · support** · [ShallowRatio.lean](../../lean/ShallowRatio.lean) `Beal.ShallowRatio.shallow_signed` — Divisibility, exact signed factor, fixed power of −α and final residue from V^k−α^k=z^m and gcd(V,α)=1 under the same prime and depth hypotheses.
- **Lean · support** · [ShallowRatio.lean](../../lean/ShallowRatio.lean) `Beal.ShallowRatio.shallow_ratio_congruence` — For prime m dividing V and any integer multiplier k coprime to m, deduces the residue from A^m ≡ k(V−α) and B^m ≡ −α modulo m².

Recorded checks from the repository root

```sh
lake env lean lean/ShallowRatio.lean
```

</details>

**See also**

- [How much of the canonical binomial ratio span survives all inertia restrictions?](binomial.md#global-rank-and-inertia-of-the-binomial-ratio-span)
- [If the factor ratio has no root, can its conjugates give an unramified extension?](binomial.md#unramified-combinations-of-binomial-factor-ratios)
