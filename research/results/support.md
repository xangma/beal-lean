# Radicals and prime support

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

The radical is the product of the distinct primes dividing a positive integer. The bounds vary according to which primes, multiplicities or squarefree parts are held fixed. A finite bound depending on that information is different from a uniform cutoff.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [When can the exponents at all the base primes give a uniform height cutoff while the primes themselves vary?](#height-from-three-prime-supports) · proved
- [How much of a term must come from large primes when the other two exponents grow?](#large-prime-factors-with-varying-companion-exponents) · proved
- [Can divisibility by the three whole bases bound one exponent at fixed squarefree part?](#one-exponent-from-divisibility-by-the-three-bases) · open
- [Can small-prime factors in a left base lead to a finite search?](#what-small-primes-contribute-to-the-left-bases) · proved
- [How much of the even term belongs to both ordinary trace cofactors when the two odd-term ratios have roots?](#common-cofactor-mass-on-the-even-term) · proved
- [Does adjoining the missing roots preserve both rational prime congruences?](#common-trace-norm-after-adjoining-the-unit-roots) · refuted
- [Must the target of a sum of two cubes itself have a fourth-power-free prime beyond three?](#a-fourth-power-free-prime-on-the-two-cube-target) · proved
- [Must the cube and fourth-power tests succeed on the same term?](#both-power-tests-on-one-term-at-every-height) · inconclusive
- [When does the radical force a prime that survives removal of both powers?](#common-power-free-prime-from-the-radical) · proved
- [Can each term be a cube or fourth power outside fixed primes at infinitely many primitive heights?](#finiteness-with-cubes-or-fourths-outside-fixed-primes) · proved
- [Do two primes forced by the equality bound the largest exponent?](#largest-exponent-from-two-forced-primes) · inconclusive
- [For given right-base primes, how many exponents can survive the depth test?](#possible-exponents-for-a-given-set-of-base-primes) · proved
- [Can three genuine powers at squarefree part ten pass all the joint tests with unbounded least-label product relative to log height?](#fixed-ten-family-passing-the-combined-exponent-tests) · proved
- [Does a rational half force a uniform radical bound below two thirds?](#radical-bound-on-the-rational-half-branch) · proved
- [Can the marked point of a primitive three-power equality have a rational half when two actual terms are cubes?](#two-cube-terms-exclude-a-rational-half) · proved
- [Can the large exponent force a prime of prescribed order on the selected base?](#orders-from-binomial-factor-ratios-at-the-selected-base) · open
- [Can exact divisibility at the selected base improve the prime bound?](#simultaneous-binomial-approximation-at-the-selected-base) · open
- [What uniform height rate follows from a single base when both companion exponents may vary?](#triple-log-height-from-the-least-largest-base-prime) · proved
- [Does every fixed positive radical exponent give the requested linear bound for the median largest prime?](#median-base-prime-at-positive-radical-exponent) · proved
- [Can the height bound use only the large primes whose multiplicities are coprime to six?](#median-height-from-primes-of-multiplicity-coprime-to-six) · inconclusive
- [How quickly must the median largest base prime grow using the signed power and both smooth supports?](#triple-logarithmic-height-from-two-smooth-terms) · proved
- [Can class-group localization eliminate primitive solutions for infinitely many whole middle bases?](#an-infinite-family-excluded-by-the-class-group-test) · proved
- [Can a fourth power and a square occur on different terms of a primitive Beal equality?](#a-fourth-power-and-a-square-on-different-terms) · open
- [Can two whole terms of a primitive three-power equality be fourth powers at any height?](#at-most-one-whole-fourth-power) · proved
- [Does a positive reciprocal gap give an effective height bound from the primes of odd multiplicity?](#effective-height-below-two-thirds-for-square-root-indices) · proved
- [Are there finitely many heights in the cubic radical range for each bound on the primes of odd multiplicity?](#finite-heights-with-bounded-odd-multiplicity-primes) · proved
- [Can the largest prime of odd multiplicity give a computable height bound in the cubic radical range?](#height-from-the-largest-odd-multiplicity-prime) · open
- [Can the squarefree part of the product bound two of the three exponents at every height?](#two-exponents-from-the-squarefree-part-of-the-product) · open
- [When does one unbounded prime on a summand give an effective cutoff at odd prime-power height?](#height-from-a-sparse-summand-at-odd-prime-power-height) · proved
- [How many distinct large summand primes follow from the divisors of an actual odd height index?](#large-primes-on-each-summand-from-divisors-of-an-odd-height-index) · proved
- [Does the squarefree part bound two exponents when every large exponent divides another term?](#two-exponents-when-every-large-label-divides-a-companion) · open
- [When are both outside primes forced into an even base of common odd multiplicity?](#both-outside-exponents-must-divide-the-even-base) · proved
- [Must both outside primes divide the even base when its exponent grows?](#both-outside-primes-divide-the-even-base-at-large-exponents) · proved
- [In which prime progressions does a large exponent also have to divide the even base?](#three-exponents-divide-even-base-in-density-one-progressions) · proved
- [Can a power S-unit equation bound the height as the base primes vary?](#height-from-a-power-s-unit-equation) · inconclusive
- [How many places and how large a regulator does each signed power S-unit normalization force?](#power-s-unit-place-and-regulator-bounds) · proved
- [Can several retained odd primes exclude all choices of their nonzero multiplicities?](#several-exceptional-primes-in-the-first-base) · proved
- [Can a retained prime bound the exponent of the term it divides?](#companion-exponent-from-a-retained-prime) · proved
- [Can the exponent and the largest retained prime give a computable height bound?](#effective-height-with-bounded-retained-primes) · open
- [How large a prime of p-divisible multiplicity must occur on each term when retained primes at p are bounded?](#prime-size-in-each-term-with-bounded-retained-primes) · proved
- [Can three genuine powers with bounded retained primes pass simultaneous addition congruences with large primes in every denominator?](#three-large-denominators-with-bounded-retained-primes) · proved
- [Which divisors may occur in the unmatched exponent when the other two powers have exponent p?](#which-exponents-can-occur-when-the-right-term-is-a-matching-power) · proved
- [Can two pair gcds have bounded reduced divisors along a sequence whose heights tend to infinity?](#bounded-divisors-on-two-shared-exponent-pairs) · proved
- [If two terms are squares outside 2 and 3, must some pair have multiplicity gcd at most two?](#detecting-pair-when-two-terms-are-squares-outside-six) · inconclusive
- [Can heights be bounded effectively when all three pairs fail and the height is at most a fixed power of the radical?](#effective-height-for-bounded-radical-quality) · inconclusive
- [Can simultaneous congruences on both whole summands transfer a shared exponent to a whole pair?](#full-summand-congruences-with-no-shared-exponent) · proved
- [Which pair gcds can survive when two and three occupy different terms?](#whole-pair-restrictions-in-the-split-placement) · proved
- [What effective exponent bound follows at a divisor meeting the two simultaneous order tests?](#exponent-bound-at-an-admissible-base-divisor) · proved
- [Can all three whole-base order tests fail on an exact primitive sum with the requested powers at the tested places?](#three-whole-base-order-obstructions-at-fixed-squarefree-part) · proved

## Statements and arguments

<a name="height-from-three-prime-supports"></a>

### When can the exponents at all the base primes give a uniform height cutoff while the primes themselves vary?

- **Setting** · Let Z1+Z2=Z3=H be a primitive positive equality of three powers with exponents e&#95;i≥3. The bases exceed one. Set R&#95;i=rad(Z&#95;i), k&#95;i=ω(R&#95;i), R=R1R2R3, T=1+log R, V=∏(1+e&#95;i)^k&#95;i and E=Σk&#95;i+2Σ&#95;{i&lt;j}k&#95;i k&#95;j. The support sets are disjoint. No prime divisor, multiplicity, size ordering or least-height hypothesis is prescribed.
- **Additional condition** · For the effective finiteness conclusion assume V≥R T^((1+η)E) for fixed rational η&gt;0. The alternative cutoff assumes V≥R^(8/3+η). The underlying divisor-count comparison has neither restriction.
- **Input** · Stewart–Yu Theorem 1 gives log H≤c₀ R^(1/3)(log R)^3 with effective absolute c₀ for any primitive positive sum. [uwaterloo.ca](<https://uwaterloo.ca/pure-mathematics/sites/default/files/uploads/documents/s0012-7094-01-10815-6.pdf#page=2>)

**Conclusion under these assumptions**

For an effective absolute K, the first family has 1+log R≤K^(1/η) and an effective height bound depending only on η. The second has R≤K&#95;(η/2)^(2/η) in terms of Pastén's divisor-count constant. In the balanced range (6) also bounds (log H)^3 by 4τ(Z1Z2Z3)∏log(R&#95;i)/∏(1+e&#95;i)^(k&#95;i−1).

**Argument**

At each actual base prime apply the unrestricted degree-one p-adic logarithm estimate to the squared ratio of the two other terms. Use Stewart–Yu on the same equality for the coefficient parameter and multiply the bounds with their actual generator counts. Lower-bound the divisor count at every prime using its assigned power and retain the mean valuation on each base. Compare independently with Pastén's whole divisor count.

**Why it mattered in the search**

A counterexample above the associated height cutoffs must fail the support thresholds, even when every exponent, prime factor and base multiplicity varies. The bounds apply with a fourth power or a repeated exponent and at every size of the smaller summand for the finiteness conclusions.

**What this argument left unresolved**

No proof forces V above either threshold for an unrestricted equality. The constants and finite remainders have not been numerically evaluated. When the prime divisors are large compared with their labels, neither the divisor count nor the gap and local share estimates supply the height bound for full Beal.

**Sources cited in the record** · [S165](../sources/s151.md#s165) [S195](../sources/s151.md#s195) [S675](../sources/s601.md#s675)

[Read the note](../../proofs/BalancedOutsidePrimes.md#height-from-all-three-prime-supports) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/height-from-three-prime-supports.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#height-from-all-three-prime-supports) — Proves (5) and both uniform finiteness implications. Proves (6) whenever both summands are at least the square root of H and gives a subrange with an improved exponent for log H.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.support_squared_differences, Beal.support_weighted_divisor_product, Beal.support_local_divisor_product, Beal.support_weight_height_cutoff` — Checks the difference-of-squares divisibilities in all three positions, the lower bound on one support, multiplication of local bounds with their generator counts, and the uniform cutoff deduction. The analytic estimates are published inputs.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2209.00275#page=4>) — The first inequality of Theorem 1.3 has a factor c^n times the rational prime, modified generator heights and log of the maximum coefficient. No valuation restriction on the coefficients enters this inequality.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1705.09251#page=9>) — Pastén's Theorem 1.11 bounds τ of the product in a coprime sum by K&#95;ε R^(8/3+ε), with no restriction on the number of primes.

Recorded checks from the repository root

```sh
ssh len 'cd /opt/lean/mathlib && PATH=/opt/lean/bin:$PATH lake env lean -j1 --stdin' < lean/ThreePowers.lean
```

</details>

**Extends**

- [Which unconditional height and radical restrictions apply to every primitive counterexample?](strategy.md#height-and-radical)

**See also**

- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](strategy.md#height-bound-for-three-exact-powers)

<a name="large-prime-factors-with-varying-companion-exponents"></a>

### How much of a term must come from large primes when the other two exponents grow?

- **Setting** · Choose any term N=U^a of a primitive positive equality A^r+B^s=C^u=H. Reduced labels independently range over 4 and the odd primes. Denote the other terms by V^k,Y^m and put T=km/log H. Define N&#95;{&gt;y} as the product of ℓ^vℓ(N) over primes ℓ&gt;y dividing N. Allow arbitrary base multiplicities, either radical regime and every placement.
- **Additional condition** · Take 0&lt;ε&lt;1 and T at least the effective threshold T₀(ε). The equality supplies T but need not make it large.

**Conclusion under these assumptions**

For every 0&lt;ε&lt;1 there is an effective T₀(ε) such that N&#95;{&gt;T^(1/4)}≥H^(1−ε) whenever T≥T₀(ε), uniformly over all three choices of N and all prime supports.

**Argument**

Over Q, Bugeaud's local cost at ℓ is linear in ℓ times (log V)(log Y) times a squared logarithm in t=log H/((log V)(log Y))≥T. The real bound controls log(H/N) in the small-summand placement with the same factors. Sum ℓ log ℓ up to y, bound the sum by 4y² using dyadic binomial coefficients, and put y=T^(1/4). One may take T₀(ε)=max(2,500K/ε)^4, with K=max(35,c/(log 2)^2) and c the effective absolute constant in Bugeaud, Theorem 1.4.

**Why it mattered in the search**

Above the threshold, (H/N) times the small-prime part of N is at most H^ε even if all supports grow. Each qualifying term supplies a base prime greater than T^(1/4). With T&#42;=min(rs,ru,su)/log H above threshold, the three disjoint parts above the common cutoff T&#42;^(1/4) have product at least H^(3(1−ε)).

**What this argument left unresolved**

The primitive equality alone gives no large lower bound here for any of the three ratios T. Even above threshold a few large prime powers per base can supply all the required size. No absolute height bound or exclusion of all primitive triples follows.

**Sources cited in the record** · [S161](../sources/s151.md#s161) [S195](../sources/s151.md#s195)

[Read the note](../../proofs/BalancedOutsidePrimes.md#large-prime-powers-when-the-companion-exponents-vary) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/large-prime-factors-with-varying-companion-exponents.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#large-prime-powers-when-the-companion-exponents-vary) — Proves (7) at each term with full prime powers, for all placements, supports and reduced labels. Identifies the one-term two-power input and the simultaneous common-cutoff consequence of three powers. No finite computation or balance assumption enters.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.support_squared_differences, Beal.moving_prime_log_loss, Beal.moving_prime_fourth_root_bound, Beal.moving_prime_common_cutoff` — Checks the three integer divisibilities, aggregation of pointwise costs, the real inequality with constant 500 for t=w^8 and y≤w², and the sum of the individual lower bounds at a common cutoff. The logarithmic-forms inputs and the elementary prime-sum bound are in the written proof.
- **Written argument · support** · [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#testing-what-the-estimates-leave-open) — Earlier fixed-support estimates and controls allow balanced candidates with all three exponents growing. The control bases need not give exact three-power equalities.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2209.00275#page=5>) — Bugeaud, Theorem 1.4, gives the effective bound for the valuation of a difference of powers of two multiplicatively independent units, with explicit dependence on the prime and the two exponents.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1702.03424#page=2>) — Hu–Le, Lemma 2.1 and its application in (2.7), use the corresponding real estimate to bound how close two rational integer powers can be.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**See also**

- [Can small-prime factors in a left base lead to a finite search?](support.md#what-small-primes-contribute-to-the-left-bases)
- [When can the exponents at all the base primes give a uniform height cutoff while the primes themselves vary?](support.md#height-from-three-prime-supports)
- [Can the primes of one base bound the height when both companion exponents grow?](gaps.md#height-from-one-base-with-varying-companion-exponents)

<a name="one-exponent-from-divisibility-by-the-three-bases"></a>

### Can divisibility by the three whole bases bound one exponent at fixed squarefree part?

- **Setting** · Let X+Y=H be any primitive positive equality in three nonunit whole powers. With the least reduced label (4 or an odd prime) on each term, write X=A^r, Y=B^s, H=C^u. Put D=sf(XYH). In particular, the test applies to a possible counterexample of least height. There is no bound on the primes of A, B or C, no prescribed parity and no assumption that two labels coincide.
- **Input** · Bugeaud's simultaneous logarithm estimate for a composite modulus has congruence hypotheses H1 and H2 on its two rational units and conditions on their exponent coefficients. Whether a useful modulus and suitable orders follow at any placement of an actual equality is part of this test. [doi.org](<https://doi.org/10.1023/A:1015825809661>)

**Unproved target**

There is a computable function F of the positive squarefree integer D such that min(r,s,u)≤F(D) in every equality above. The proposed proof uses the powers of A, B and C dividing the three differences of companion powers on the same point.

**Route considered**

Compare the whole-modulus depths ν&#95;A(C^u−B^s)=r, ν&#95;B(C^u−A^r)=s, and ν&#95;C(A^(2r)−B^(2s))≥u. Start with the largest base to control the heights of its companion roots. Track a simultaneous logarithm estimate's precise order, coefficient, dyadic and height costs at all three placements. Normalize the explicit bound using Hu–Le. Compute the minimal Bézout-generator order for distinct labels and the divisor and height cost in all rotations. Test both the full radical and its divisors on primitive fixed-D controls with exactly identified global and local powers.

**Why it mattered in the search**

This would give a first bounded label for every primitive candidate at fixed D, including disjoint odd exponents above all existing cutoffs. A second bounded label would reduce the remaining heights at each fixed D to a finite set. Excluding its members for every D would still be required for Beal.

**What this argument left unresolved**

Above the automatically bounded labels 3 and 4, even for three distinct odd labels, no bound in D has been proved for the minimum admissible order times the normalized height cost after division by the modulus-depth gain. The exact controls lose two global labels and the three-label controls lose exact addition. A global restriction coupling the two missing powers to addition at the actual base primes, or an independent argument, remains necessary for this approach.

**Sources cited in the record** · [S280](../sources/s226.md#s280)

[Catalogue entry](../../research/catalogue/part-02.md#divisibility-by-the-three-whole-bases) · [Related note](../../proofs/BalancedOutsidePrimes.md) · [Source record (JSON)](../records/one-exponent-from-divisibility-by-the-three-bases.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-02.md](../../research/catalogue/part-02.md#divisibility-by-the-three-whole-bases) — The two differences equal the summands. The squared difference is nonzero by primitivity and has the height as one factor. This proves the three divisibilities for nonunit bases.
- **Reference** · [doi.org](<https://doi.org/10.1023/A:1015825809661>) — Bugeaud gives effective upper bounds for the depth of a difference of powers at several prime valuations of one modulus under explicit hypotheses. Their parameters vary with the two units and the modulus.
- **Written argument · support** · [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#large-prime-powers-when-the-companion-exponents-vary) — Earlier individual-prime estimates place a large part of each term at large primes when the two companion exponents have large product relative to log H. All three prime supports can grow within those bounds.
- **Written argument · support** · [WholeBaseLogarithms.md](../../proofs/WholeBaseLogarithms.md#the-exact-test-on-a-divisor) — The linked result proves a bound at every admissible divisor including the common-order, coefficient, dyadic and repeated-factor costs.
- **Written argument · support** · [WholeBaseLogarithms.md](../../proofs/WholeBaseLogarithms.md#an-exact-fixed-squarefree-part-control) — All three radical order tests can fail in one D=2 primitive exact square sum even with the required higher roots at all seven test places. A complementary CRT construction has three genuine least labels and fails exact addition.
- **Written argument · support** · [WholeBaseLogarithms.md](../../proofs/WholeBaseLogarithms.md#the-cost-of-restricting-the-modulus) — Optimizing over divisors on the D=2 square-sum specialization can still leave an unbounded order or height cost, including the gain from prime multiplicities.

</details>

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [How much of a term must come from large primes when the other two exponents grow?](support.md#large-prime-factors-with-varying-companion-exponents)
- [Can the height bound the product of the two smallest exponents?](gaps.md#least-exponent-product-against-height)
- [Can the three powers force a forbidden Frobenius at a prime of the height base?](lehmer.md#height-base-frobenius-from-the-squarefree-parts)

<a name="what-small-primes-contribute-to-the-left-bases"></a>

### Can small-prime factors in a left base lead to a finite search?

- **Setting** · Let A^r+B^s=C^u=H be primitive and positive with exponents at least three.
- **Additional condition** · Fix finite S containing the prime support of C and, for the displayed bound, take A^r≥√H and s≥17.

**Conclusion under these assumptions**

The logarithmic share of A at primes q≤√s prime to s is at most 8K&#95;S/log(s), for effective K&#95;S. A fixed positive lower share bounds s, after which the fixed-exponent estimates bound H.

**Argument**

Apply the p-adic logarithm estimate at each small prime dividing A and sum its contribution. Handle the smaller summand by the existing gap bound.

**Why it mattered in the search**

This gives an effective search under an explicit support and concentration condition, with all other factors of both bases free.

**What this argument left unresolved**

The right support and a positive share in small left-base primes are not forced by the equality.

**Possible sources in related files** · [S161](../sources/s151.md#s161) [S165](../sources/s151.md#s165) [S195](../sources/s151.md#s195) [S309](../sources/s301.md#s309) [S311](../sources/s301.md#s311) [S458](../sources/s451.md#s458) [S616](../sources/s601.md#s616) [S675](../sources/s601.md#s675) [S835](../sources/s826.md#s835)

[Catalogue entry](../../research/catalogue/part-09.md#what-small-primes-contribute-to-the-left-bases) · [Related note](../../proofs/BalancedOutsidePrimes.md) · [Source record (JSON)](../records/what-small-primes-contribute-to-the-left-bases.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#the-estimate-at-an-outside-prime) — The logarithmic share of A at primes q≤√s prime to s is at most 8K&#95;S/log(s), for effective K&#95;S. A fixed positive lower share bounds s, after which the fixed-exponent estimates bound H.

</details>

<a name="common-cofactor-mass-on-the-even-term"></a>

### How much of the even term belongs to both ordinary trace cofactors when the two odd-term ratios have roots?

- **Setting** · Take any positive primitive M₁+M₂=M₃ in three nonunit whole powers, with Mₐ=dₐzₐ², A=(d₁,d₂,−d₃), D=d₁d₂d₃ and unique even E=wˢ, s independently 4 or an odd prime. Prime supports, valuations and summand ordering are free.
- **Additional condition** · The two odd terms have selected distinct prime labels p,q&gt;max(5,3D). At odd height call the summand label p and the height label q. Each nonsplit real odd summand has zero intrinsic ordinary unit residue at its own label. This last hypothesis is satisfied if the fundamental unit is a local nonpower over any actual companion prime for each such field.
- **Input** · An odd isolated term has trivial dyadic multiplier. The height ratio then has only torsion left, the rational split ratio is automatically a power, and the companion powers force the ratio to be a local power on their full support at labels ≥5. [IntrinsicFactorMultipliers.md](../../proofs/IntrinsicFactorMultipliers.md#what-the-two-companion-powers-impose)

**Conclusion under these assumptions**

Let εᵣ=&#91;r|E&#93;, μ=lcm(2,s), ρᵣ=1+2εᵣ/(μ−2), E&#95;{2D} the full 2D-supported part of E, and τ=1 at even height or p/(p−1) at odd height. The product G on primes common to both corrected trace cofactors, counted at their original valuations in E, satisfies G≥E&#95;{2D} E^(1−ρ&#95;p/p−τρ&#95;q/q)&gt;1 and is a μth power. Each ℓ|G lies outside 2Dpq, has both signed order conditions, and gives exact depth vℓ(E)/2 on both trace-generator ratios raised to their respective group orders. At every ℓ|E outside 2D the signs multiply to (−1/ℓ). The cofactor estimate itself holds for p,q≥5 prime to D whenever both actual generators have roots.

**Argument**

Pass from each ratio class to the integral generator using the signed power norm. Write the same E=Nᵣ&#42; (Tᵣ&#42;)² with coprime factors in both descents, retaining 2,D and the separate corrections at p and q. Their exact common part is E/lcm(Nₚ&#42;,N&#95;q&#42;). Bound Nᵣ before correction by the real power mean, the real difference trace, and the imaginary prefactor sum. Use the original even exponent at a corrected characteristic. Compare the two residue-group orders and their first valuations at each remaining prime.

**Why it mattered in the search**

On this branch a counterexample at any height requires a divisor of the even base meeting both signed congruences. The original even exponent forces joint depth a positive multiple of s/gcd(2,s). No bounded support, least-height descent or preassigned prime is used. The order condition concerns a companion of the two isolated odd bases.

**What this argument left unresolved**

At least one real term may have nonzero unit residue. After principalization its twisted binomial is irreducible of degree its label over the intrinsic field. It remains open whether the global powers force the prime congruences in these cases. Supports and label sizes remain free even when a common prime is forced.

**Sources cited in the record** · [S725](../sources/s676.md#s725)

[Read the note](../../proofs/CommonEvenOrderPrimes.md) · [Lean (supporting steps)](../../lean/CommonEvenOrderPrimes.lean) · [Source record (JSON)](../records/common-cofactor-mass-on-the-even-term.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CommonEvenOrderPrimes.md](../../proofs/CommonEvenOrderPrimes.md) — All-height proof for the stated real unit hypotheses or the two actual trace roots. Gives exact common-part identity, correction cost, odd-height size comparison at every summand proportion, the sign product, simultaneous valuations, and the precise nonzero-unit obstruction.
- **Lean · support** · [CommonEvenOrderPrimes.lean](../../lean/CommonEvenOrderPrimes.lean) `Beal.CommonEvenOrderPrimes.common_cofactor` — For arbitrary divisors a,b of E, proves gcd(E/a,E/b)=E/lcm(a,b).
- **Lean · support** · [CommonEvenOrderPrimes.lean](../../lean/CommonEvenOrderPrimes.lean) `Beal.CommonEvenOrderPrimes.height_from_difference_trace` — For natural B≥2 and 2Bᵏ≤E, proves (E+B^(k+1))ᵏ&lt;E^(k+1). The real trace supplies this input for k=p−1.
- **Lean · support** · [CommonEvenOrderPrimes.lean](../../lean/CommonEvenOrderPrimes.lean) `Beal.CommonEvenOrderPrimes.mixed_mass_margin` — Cleared-denominator 1/10 lower bound for the mixed exponent for all integers p,q≥5 at the maximum correction cost.
- **Lean · support** · [CommonEvenOrderPrimes.lean](../../lean/CommonEvenOrderPrimes.lean) `Beal.CommonEvenOrderPrimes.sign_product` — Exact conic identity proving the sign-product congruence after reduction. The norm-one group and its valuations are handled in the written proof.
- **Reference** · [jmilne.org](<https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=72>) — Theorem 4.3 gives the ordinary ideal-class representative norm bound. The proof note counts ideals to obtain h(K)≤3D for all signed quadratic radicands from this allocation.
- **Written argument · support** · [RealQuadraticTraces.md](../../proofs/RealQuadraticTraces.md#varying-even-right-bases) — Earlier inequality (5) for the even-height square coordinate under both injective localizations. The mixed-signature estimate and the exact overlap after both characteristic corrections are proved here.

Recorded checks from the repository root

```sh
lean lean/CommonEvenOrderPrimes.lean
```

</details>

**Uses**

- [What exactly remains after principalizing the three cyclic factor ratios, and when do the companion powers remove it?](covers.md#ordinary-unit-criterion-for-the-intrinsic-factor-ratios)
- [Can a rational change of parameter descend using only the three prescribed multiplicities?](strategy.md#when-changing-the-isolated-term-can-lower-height)
- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)

**Extends**

- [Do both odd-term exponents constrain the same prime of the even term?](covers.md#a-common-order-prime-on-the-even-term)

**See also**

- [Can quadratic descent bound the height exponent when each summand has one obstructing prime?](squares.md#exponent-bound-after-quadratic-descent-with-one-obstruction-per-summand)

<a name="common-trace-norm-after-adjoining-the-unit-roots"></a>

### Does adjoining the missing roots preserve both rational prime congruences?

- **Setting** · Take any primitive positive equality M₁+M₂=M₃ in three nonunit whole powers with reduced labels 4 or odd primes. Write Mₐ=dₐzₐ² with dₐ squarefree, D=d₁d₂d₃, A=(d₁,d₂,−d₃) and E=Mₖ=wˢ the unique even term. Heights, prime supports and the label s are free.
- **Setting** · The inference being tested uses the local reductions, full power depths and missing-unit radical algebras at an individual good prime. A compatible completed configuration tests this inference. The claim that every genuine equality has a rational common divisor is recorded separately.
- **Additional condition** · The two odd slots i,j have distinct prime labels rᵢ=p and rⱼ=q greater than max(5,3D). For either slot a with other odd slot b, put Kₐ=ℚ(√(−A&#95;b Aₖ)) and Rₐ=(A&#95;b z&#95;b+√(−A&#95;b Aₖ)zₖ)/(A&#95;b z&#95;b−√(−A&#95;b Aₖ)zₖ). Use a root xₐ in Kₐ when available. Otherwise adjoin a root xₐ of Xʳᵃ−Rₐ. Let L=KᵢKⱼ(xᵢ,xⱼ).
- **Input** · Above each ℓ|E outside 2Dpq, Rₐ reduces to 1 and v(Rₐ−1)=vℓ(E)/2. The original even power makes this depth divisible by s/gcd(2,s). At an odd height its imaginary root is automatic. Missing roots can occur on nonsplit real summands with a nonzero ordinary unit residue. [CommonEvenOrderPrimes.md](../../proofs/CommonEvenOrderPrimes.md#splitting-signs-depths-and-the-surviving-unit)

**Statement refuted**

Positivity of the normalized common trace-norm exponent nℓ forces both rational signed order conditions by the local data at ℓ supplied by the equality, including when a nonzero ordinary real unit class requires a root extension. The test concerns this deduction from local data.

**How the test fails**

Count the nonidentity residues with their Frobenius orbit lengths after each missing radical extension, then impose rational Frobenius on the same residues. Construct a primitive fixed-D conic control at which all three local power tests pass, a split ratio has its actual global qth root and the missing real slot has the same completed algebra as a nonpower ordinary-unit radical.

**Why it mattered in the search**

A positive lower bound for the rational common divisor in every missing-root case would extend the established restriction on the even base to all candidates in this large, distinct odd-label range. A prime satisfying both orders can grow with the labels, so such a bound alone would still leave the exponents unbounded.

**What this argument left unresolved**

The norm inference at an individual prime is closed. For a genuine three-power equality, the global ordinary unit class and the two companion powers may still constrain which rational primes actually divide E. A positive signed contribution would require at least one good intrinsic cofactor divisor satisfying every missing signed congruence. The control makes no assertion on all other divisors even of its own E. The unconditional existence of a rational common prime remains open.

**Possible sources in related files** · [S491](../sources/s451.md#s491) [S493](../sources/s451.md#s493) [S572](../sources/s526.md#s572) [S580](../sources/s526.md#s580) [S677](../sources/s676.md#s677) [S725](../sources/s676.md#s725)

[Catalogue entry](../../research/catalogue/part-03.md#the-common-trace-norm-after-adjoining-unit-roots) · [Related note](../../proofs/CommonEvenOrderPrimes.md) · [Source record (JSON)](../records/common-trace-norm-after-adjoining-the-unit-roots.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [CommonEvenOrderPrimes.md](../../proofs/CommonEvenOrderPrimes.md#the-two-factorizations-on-the-same-integer) — When both roots are intrinsic, the trace factorizations on the same even integer yield the exact common divisor after corrections at the labels.
- **Written argument · support** · [CommonEvenOrderPrimes.md](../../proofs/CommonEvenOrderPrimes.md#splitting-signs-depths-and-the-surviving-unit) — Gives the two signed rational orders at common ordinary cofactor primes under intrinsic extraction and identifies the real-unit obstruction.
- **Written argument · support** · [IntrinsicFactorMultipliers.md](../../proofs/IntrinsicFactorMultipliers.md#ordinary-units-and-the-exact-finite-list-criterion) — Identifies the ordinary real unit class modulo each label that remains after ideal extraction.
- **Written argument · support** · [IntrinsicFactorMultipliers.md](../../proofs/IntrinsicFactorMultipliers.md#what-the-two-companion-powers-impose) — Gives the fixed valuations and the local power conditions on the companion support.
- **Written argument · claim** · [CommonTraceNorm.md](../../proofs/CommonTraceNorm.md#a-fixed-conic-with-the-wrong-rational-sign) — At fixed D=7 and arbitrary distinct p,q&gt;21 the same primitive conic sum realizes two good primes, with positive unsigned contribution, wrong rational p sign and exact prescribed local fourth-power depths. The q label is global. The other two maximal global exponents are two. A genuine nonzero ordinary unit class gives identical local radical algebras at the tested primes, with local scalars only.
- **Counterexample · claim** · [verify_common_trace_norm.py](../../scripts/verify_common_trace_norm.py) — Counterexample to the inference from completed data. The even term is locally fourth-powered and the first odd term locally 23rd-powered at both primes. Globally v₃(u²)=v₁₁(z²)=2; the ratio’s ideal obstruction there comes from 3. The proof also realizes the local unit-radical condition at both primes. This is not a primitive three-power counterexample.
  - D=7, p=23, q=29, a=1362637736464146204810552803539306213615633999, z=((7a²)^29+1)/2, u=z−1. In u²+(7a²)^29=z², ℓ=46691 has nℓ=88/23, χᵢ=−1, ℓ≡1 mod 23 and signed contribution zero. All relative residue degrees are one. At 166867 the nonidentity degrees are 11 and nℓ=176/23, again signed zero.

</details>

**Uses**

- [How much of the even term belongs to both ordinary trace cofactors when the two odd-term ratios have roots?](support.md#common-cofactor-mass-on-the-even-term)
- [What exactly remains after principalizing the three cyclic factor ratios, and when do the companion powers remove it?](covers.md#ordinary-unit-criterion-for-the-intrinsic-factor-ratios)

**Extends**

- [Do both odd-term exponents constrain the same prime of the even term?](covers.md#a-common-order-prime-on-the-even-term)

**See also**

- [How does a prime-power right base split in the field of a lifted point?](covers.md#how-a-prime-dividing-the-right-base-splits)
- [Can full local tests on both companion supports leave every ordinary unit residue on a genuine summand?](covers.md#free-real-unit-residue-on-a-primitive-pell-sum)

<a name="a-fourth-power-free-prime-on-the-two-cube-target"></a>

### Must the target of a sum of two cubes itself have a fourth-power-free prime beyond three?

- **Setting** · Take a signed primitive equality x³+y³=cᵖ with |x|,|y|,c&gt;1 and prime p≥5. A permutation and sign change on the cube roots gives this form from every placement of two cubes and an odd-prime power.
- **Input** · For prime p≥17, Chen–Siksek give c odd and divisible by 3, the specified coprime factors c₁,c₂ and the bound p≤(√q+1)² for q≥5 dividing c. Their Theorem 2 covers p≤10^9, and Theorem 1(I) applies to every even exponent n≥3 by taking the divisor 2. [samirsiksek.github.io](<https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf>)

**Conclusion under these assumptions**

The base c has a prime q≥5 with 3∤v&#95;q(c) and a prime ℓ≥5 with 4∤v&#95;ℓ(c). If no prime has both properties, the two primes are distinct and q⁴ℓ³ divides c. Both are at least (√p−1)². Thus at most one prime of c outside six with multiplicity indivisible by twelve suffices to force a common prime, at every height.

**Argument**

Use Chen–Siksek's coprime factors from the signed sum. If c has fourth-power valuations outside six, split the product of two positive odd coprime factors of 3^(2pα−3)u^(8p). Their sum modulo 16 forces α even. Then c is square and the same signed sum would have exponent 2p.

**Why it mattered in the search**

The earlier fourth-power witness could occur on an odd cube. This puts both types of prime on the actual high-labelled target and excludes, for unrestricted p, the entire target family c=3^αv⁴. It furnishes an overlap on the stated sparse part of the base.

**What this argument left unresolved**

If different primes supply the two multiplicities, their simultaneous presence on c still gives no overlap. This does not exclude the whole two-cube prime-exponent tail.

**Sources cited in the record** · [S645](../sources/s601.md#s645)

[Catalogue entry](../../research/catalogue/part-06.md#one-prime-in-both-power-free-parts) · [Related note](../../proofs/CommonPowerFreePrimes.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_common_power_free_primes.py) · [Source record (JSON)](../records/a-fourth-power-free-prime-on-the-two-cube-target.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes) — The signed factorization, odd coprime factors, contradiction at even exponent 2p, location and sizes of both witnesses.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.common_power_free_cube_pair` — Polynomial identity for the two cofactors with arbitrary signed integer cube roots.
- **Computation · support** · [verify_common_power_free_primes.py](../../scripts/verify_common_power_free_primes.py) — Checks the parity constraint obtained from the coprime factorization.
  - All odd residues modulo sixteen and the four possible exponents of 3 modulo its order.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product) — The existing cube-free witness lies on c because the other two terms are cubes.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
python3 -B scripts/verify_common_power_free_primes.py
```

</details>

**Uses**

- [Does every counterexample have a prime at least five left after removing cubes?](cubes.md#prime-beyond-three-in-the-cube-free-product)

**See also**

- [Must one prime survive removal of both cubes and fourth powers?](cubes.md#one-prime-in-the-cube-free-and-fourth-power-free-parts)
- [Which primitive sums can have all fourth-power witnesses away from six on the even term?](division.md#fourth-power-witness-on-an-odd-term)

<a name="both-power-tests-on-one-term-at-every-height"></a>

### Must the cube and fourth-power tests succeed on the same term?

- **Setting** · Let X+Y=H be any positive primitive equality in three nonunit powers. Each reduced exponent is 4 or an odd prime. Allow every height, placement, repeated label, prime support and multiplicity. For each term T remove its full factors of 2 and 3 to obtain T₀.
- **Input** · The cube-free and fourth-power-free parts of XYH each have a prime divisor at least five. Outside a finite set of heights, both tests already succeed on a single term. [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#what-must-grow-on-one-term)

**Proposed statement left undecided**

In every such equality some T₀ is neither a cube nor a fourth power. Equivalently there exist primes q,ℓ≥5 on one term T with 3 not dividing v&#95;q(T) and 4 not dividing v&#95;ℓ(T), possibly with q=ℓ.

**What was tried**

Reduce all 435 mixed ordered coefficient assignments using the genuine exponents. For a genuine cube and fourth power compare the (2,3,p) Frey curve at 7 or 17 and its pairing type at 2 and 3. For the remaining coefficients use the signs modulo 3 or 9, the quartic factorization and published signed equations. Keep both full prime-power depths and lift at 2 and 3.

**Why it mattered in the search**

A proof would exclude all exceptional primitive heights at which every term is separately a cube or fourth power outside 2 and 3. Every individual counterexample would then supply one term of genuine prime exponent at least five with both kinds of prime. Distinct primes on that term and the equalities that meet this requirement would still remain.

**What this argument left unresolved**

In the 51 surviving signed coefficient equations, exclude global primitive nonunit points with distinct genuine prime exponents on the terms divisible by 2 and 3. Each remaining height placement meets the two local depth conditions for every allowed prime pair. The earlier finiteness theorem leaves a possible isolated counterexample. Even success here would allow distinct primes on the witnessing term.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-06.md#both-power-tests-on-one-term-at-every-height) · [Related note](../../proofs/CommonPowerFreePrimes.md) · [Computation (supporting steps)](../../scripts/verify_mixed_power_assignments.py) · [Source record (JSON)](../records/both-power-tests-on-one-term-at-every-height.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#what-must-grow-on-one-term) — With S={2,3}, only finitely many heights can fail the proposed statement. The proof gives no list of these heights. The all-cube and all-fourth assignments are already impossible.
- **Written argument · support** · [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes) — For a genuine signed sum of two cubes equalling cᵖ with p≥5 prime, both kinds of prime occur on c at every height. The mixed coefficient assignments are possible descriptions of terms and do not require two genuine cube labels.
- **Written argument · support** · [part-06.md](../../research/catalogue/part-06.md#both-power-tests-on-one-term-at-every-height) — Three placements of each mixed tuple and 8 or 9 choices independently for each of 2 and 3 give 192+243 formal assignments. The coordinate variables in each equation are still unrestricted.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Theorem 2 gives finite proper integral solutions for each fixed mixed coefficient equation since the three reciprocals sum to less than one.
- **Written argument · support** · [MixedPowerAssignments.md](../../proofs/MixedPowerAssignments.md#a-cube-and-a-fourth-power) — A primitive signed fourth power plus cube equalling a nonunit pth power, p≥5 prime, forces its target prime to six and gives both tests on the target itself.
- **Written argument · support** · [MixedPowerAssignments.md](../../proofs/MixedPowerAssignments.md#the-remaining-coefficient-equations) — At every possible failure the even term and odd multiple of three carry distinct prime labels at least five. Exactly one term is a genuine cube or fourth power. The three degree patterns and all placements are explicit.
- **Computation · support** · [verify_mixed_power_assignments.py](../../scripts/verify_mixed_power_assignments.py) — 108 ordered assignments remain after the initial tests, or 54 signed rows modulo exchange of summands. Local lifts illustrate the full-depth argument at 2 and 3.
  - All 435 ordered assignments and the complete residue fields at 7 and 17 for the indicated comparisons.
- **Written argument · support** · [MixedPrimitiveLists.md](../../proofs/MixedPrimitiveLists.md#the-three-exclusions) — The primitive list in Jaswal's Theorem 1.1(e) excludes all placements of 2x³, 3y³, z⁴ with the original depths and nonunits, leaving 51 signed equations. The necessary rank-two branch of the preprint proof was replayed.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_mixed_power_assignments.py --list
```

</details>

**Uses**

- [Can each term be a cube or fourth power outside fixed primes at infinitely many primitive heights?](support.md#finiteness-with-cubes-or-fourths-outside-fixed-primes)
- [Where must 2, 3 and the original exponents occur if both prime tests fail to meet on one term?](covers.md#mixed-power-assignments-on-three-primitive-terms)

**See also**

- [Must one prime survive removal of both cubes and fourth powers?](cubes.md#one-prime-in-the-cube-free-and-fourth-power-free-parts)
- [Must the target of a sum of two cubes itself have a fourth-power-free prime beyond three?](support.md#a-fourth-power-free-prime-on-the-two-cube-target)
- [When does the radical force a prime that survives removal of both powers?](support.md#common-power-free-prime-from-the-radical)

<a name="common-power-free-prime-from-the-radical"></a>

### When does the radical force a prime that survives removal of both powers?

- **Setting** · Take any primitive positive equality X+Y=H in three nonunit integer powers. The reduced labels 4 and odd primes may vary, repeat, or occupy any term. Write V=XYH and R=rad(V). Each divisor prime belongs to just one term.
- **Additional condition** · The first threshold applies when the presentation has at most one cube label. The simple-prime consequences assume R^156≥H^103 and, in the two-cube row, bound the smaller cube for the stated sufficient criterion.
- **Input** · All primitive three-power heights satisfy H≥2^80. The published signature partition eliminates (3,4,5), (3,4,7) and all presentations using only 3 and 4. Under R^156≥H^103 it leaves (3,5,7), (3,4,11) and a specified tail (3,3,p), p&gt;10^9. [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition)

**Conclusion under these assumptions**

If every prime q≥5 has multiplicity in V divisible by three or four and there is at most one cube label, then R^11&lt;H^7. Under R^156≥H^103 each 5- and 7-labelled base at (3,5,7) and the 11-labelled base at (3,4,11) has a simple prime q outside 6rsu. The p-labelled base at (3,3,p) also has one when the smaller cube is at most H^(49/50). Each such prime has v&#95;q(V)=p for its own label p.

**Argument**

Bound rad(U)^3 prime by prime on a high-labelled base when every multiplicity away from six is at least three. For the simple-prime conclusion retain rad(U)^2 and its simple-prime product away from all labels. On the eleven-labelled base exploit the second copy of the entire support outside 66. On the two-cube row keep the smaller term in the bound.

**Why it mattered in the search**

These hypotheses force a common prime on the actual designated term. Each simple-prime conclusion gives an ordinary removed prime different from every exponent label, including when the designated base is even. A comparison bound still depends on that prime and the companion coefficients.

**What this argument left unresolved**

The bounds permit small radicals or two large cubes. The modular comparison still has no unconditional contradiction on these families merely from the existence of a target prime.

**Possible sources in related files** · [S125](../sources/s076.md#s125) [S152](../sources/s151.md#s152) [S211](../sources/s151.md#s211) [S218](../sources/s151.md#s218) [S226](../sources/s226.md#s226) [S270](../sources/s226.md#s270) [S316](../sources/s301.md#s316) [S325](../sources/s301.md#s325) [S336](../sources/s301.md#s336) [S339](../sources/s301.md#s339) [S341](../sources/s301.md#s341) [S597](../sources/s526.md#s597) [S603](../sources/s601.md#s603) [S613](../sources/s601.md#s613) [S645](../sources/s601.md#s645) [S769](../sources/s751.md#s769) [S789](../sources/s751.md#s789)

[Catalogue entry](../../research/catalogue/part-06.md#one-prime-in-both-power-free-parts) · [Related note](../../proofs/CommonPowerFreePrimes.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_common_power_free_primes.py) · [Source record (JSON)](../records/common-power-free-prime-from-the-radical.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#a-size-test-on-the-actual-bases) — The uniform weight inequality, the 7/11 threshold and all three simple-prime results, including every ordering and repeated prime factors.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.common_power_free_simple` — The valuation of a power at a simple prime of its base and its indivisibility by three and four.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.common_power_free_eleven` — The eleven-labelled base inequality from d≤66, s≥5 and ds²≤U.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.common_power_free_margins` — Exact numerical margins for the radical-exception estimates.
- **Computation · support** · [verify_common_power_free_primes.py](../../scripts/verify_common_power_free_primes.py) — Checks the arithmetic of the inequalities and the two-cube logarithm comparison at the start of the allowed range.
  - The rational weights and constants in the proof, including the three label rows left by the published partition.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
python3 -B scripts/verify_common_power_free_primes.py
```

</details>

**Uses**

- [Does one radical bound with exponent below two thirds cover every reduced signature?](witness.md#radical-below-two-thirds)

**See also**

- [Must one prime survive removal of both cubes and fourth powers?](cubes.md#one-prime-in-the-cube-free-and-fourth-power-free-parts)
- [Does failure of the radical estimate force a prime that survives level lowering?](witness.md#cubic-primes-retained-on-the-radical-exceptions)

<a name="finiteness-with-cubes-or-fourths-outside-fixed-primes"></a>

### Can each term be a cube or fourth power outside fixed primes at infinitely many primitive heights?

- **Setting** · Take any primitive positive equality X+Y=H in three nonunit integer powers. The reduced labels 4 and odd primes may vary, repeat, or occupy any term. Write V=XYH and R=rad(V). Each divisor prime belongs to just one term.
- **Additional condition** · Fix a finite set S of rational primes containing 2 and 3. Each term separately admits a single choice d=3 or 4 dividing every valuation of that term outside S. The three choices may differ. No base support, original exponent or coefficient at a prime of S is fixed.

**Conclusion under these assumptions**

Only finitely many primitive three-power heights meet the stated condition. Consequently, for each finite S and outside finitely many heights, disjointness forces two distinct primes outside S on the same high-labelled base, one of multiplicity divisible only by 3 among {3,4} and the other only by 4. At every height, if on each high-labelled base the valuations at 2,3 are multiples of 12 and at most one outside prime has multiplicity indivisible by 12, a common prime exists.

**Argument**

Extract cubes or fourth powers separately and retain the signed additive equation and pairwise primitivity. A fourth-power choice makes the signature hyperbolic. When all choices are cubes, use finiteness for the fixed cube-free product at its finitely many values supported on S. For the all-height corollary all three coefficients can be taken equal to one and the known signed exclusions apply.

**Why it mattered in the search**

The two formerly separate compulsory primes must escape fixed sets together on one base along every disjoint sequence whose height tends to infinity. This covers arbitrary additional primes of multiplicity divisible by twelve. The all-height subcase gives an exclusion of disjointness for independently varying high exponents.

**What this argument left unresolved**

The finite set is ineffective and can contain a least counterexample. When both exclusive kinds grow together on one base, the coefficient support in this proof grows too.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-06.md#one-prime-in-both-power-free-parts) · [Related note](../../proofs/CommonPowerFreePrimes.md) · [Source record (JSON)](../records/finiteness-with-cubes-or-fourths-outside-fixed-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#what-must-grow-on-one-term) — Finite choices of coefficients, all-cube and hyperbolic proofs, qualitative simultaneous growth, and all-height small-prime corollary.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville Theorem 2 gives finiteness of proper integer solutions at fixed nonzero coefficients and fixed hyperbolic signature.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#finiteness-at-fixed-cube-free-product) — Finiteness for each of the finitely many all-cube coefficient products, using the original three powers.
- **Written argument · support** · [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition) — The signed small-label results rule out all coefficient-one presentations with labels in {3,4}.

</details>

**Uses**

- [Does fixing the cube-free part of the product leave only finitely many heights?](cubes.md#finiteness-at-fixed-cube-free-product)

**See also**

- [Must one prime survive removal of both cubes and fourth powers?](cubes.md#one-prime-in-the-cube-free-and-fourth-power-free-parts)
- [Does one radical bound with exponent below two thirds cover every reduced signature?](witness.md#radical-below-two-thirds)

<a name="largest-exponent-from-two-forced-primes"></a>

### Do two primes forced by the equality bound the largest exponent?

- **Setting** · Consider any positive primitive equality X+Y=H of three nonunit powers, in any presentation with labels 4 or odd primes. Let P be the largest of its three labels and V=XYH.
- **Input** · Some prime q≥5 satisfies 3∤v&#95;q(V). Take the least such q. [CubicSupport.md](../../proofs/CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product)
- **Input** · Some prime ℓ≥5 on an odd term satisfies 4∤v&#95;ℓ(V). Take the least such ℓ and put Q=max(q,ℓ). The primes can coincide or lie on different terms. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term)

**Proposed statement left undecided**

There is a computable nondecreasing function F on the positive integers such that every such equality and presentation satisfies P≤F(Q), uniformly over all heights, other prime divisors, multiplicities and labels.

**What was tried**

Compare at both least witnesses on a single classical Frey curve and a single coefficient prime. Compare the fixed cubic and square-plus-cube levels. Construct actual primitive two-power sums at fixed least witnesses with either removal status and a third local power through Q.

**Why it mattered in the search**

A bound would leave finitely many exponent triples whenever the two least witnesses are bounded. The fixed-signature theorem would then give finitely many heights in that range. A proof of Beal would still need to exclude isolated heights and the case of unbounded witnesses.

**What this argument left unresolved**

Use the third global power to control a usable comparison at a witness, including the cases of two retained witnesses or arbitrarily large trace degrees when both are removed. The control proves a limitation of classical lowering with two global powers. No unrestricted F(Q) or counterexample to that assertion follows.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-07.md#the-largest-exponent-from-two-forced-primes) · [Related note](../../proofs/CommonPowerFreePrimes.md) · [Source record (JSON)](../records/largest-exponent-from-two-forced-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes) — For a signed sum of two cubes equal to c^p with p≥5, the cube witness divides c and gives p≤(1+√q)². The rational comparison curve is specific to this family.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#the-comparison-at-a-divisor-of-the-designated-power) — The trace norm bounds a target label at a removed prime different from that label when the companion coefficients are fixed. Its degree can depend on those coefficients.
- **Written argument · support** · [JointFreyComparisons.md](../../proofs/JointFreyComparisons.md#the-two-lowered-levels) — Gives the levels attached to the original equality and distinguishes primes retained at each label from those removed.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville, Theorem 2, gives finite proper integral solutions at each fixed hyperbolic signature. The only remaining nonhyperbolic possibility with all labels at least three is the all-cube signature, excluded by Fermat.
- **Written argument · support** · [TwoWitnessExponents.md](../../proofs/TwoWitnessExponents.md#when-the-companions-put-a-bound-on-the-target) — Uniform bound for companions cubical outside six, and the square-and-cube bound when a witness divides the designated target. Specifies the only placement left above the bound in the 3,4,P family.
- **Written argument · support** · [TwoWitnessExponents.md](../../proofs/TwoWitnessExponents.md#what-the-classical-comparison-gives-at-both-primes) — Above an explicit function of Q, either both witnesses are retained or the lowered level has a retained prime larger than Q. Each omitted witness t has a norm bound with its own trace degree.
- **Written argument · support** · [TwoWitnessExponents.md](../../proofs/TwoWitnessExponents.md#fixed-least-witnesses-and-unbounded-trace-degrees) — Both trace degrees can be unbounded simultaneously even with the two least primes fixed, for additive controls keeping two global powers and a third local power. A prime of valuation one rules out the third global power in these controls.

</details>

**Uses**

- [Does every counterexample have a prime at least five left after removing cubes?](cubes.md#prime-beyond-three-in-the-cube-free-product)
- [Which primitive sums can have all fourth-power witnesses away from six on the even term?](division.md#fourth-power-witness-on-an-odd-term)
- [When do cubical or fourth-power companions give an exponent cutoff from the least witnesses?](witness.md#largest-exponent-with-cubic-or-quartic-companions)

**See also**

- [Must the cube and fourth-power tests succeed on the same term?](support.md#both-power-tests-on-one-term-at-every-height)
- [Can a minimal-level target have bounded trace degree as the even exponent grows?](modular.md#finiteness-when-one-lowered-form-has-bounded-trace-degree)
- [Can every classical comparison form require unbounded trace degrees at two fixed least witnesses?](witness.md#unbounded-trace-degrees-at-two-fixed-witnesses)

<a name="possible-exponents-for-a-given-set-of-base-primes"></a>

### For given right-base primes, how many exponents can survive the depth test?

- **Setting** · Fix r,s≥3, put m=lcm(r,s) and take prime ℓ&gt;m+1. Use coprime nonzero outside bases in a signed sum ±a^r±c^s=(2^kℓ)^p, k,p≥1.

**Conclusion under these assumptions**

The possible p lie in an effectively computable set of size O&#95;{r,s}(log ℓ), uniform over k, the bases and all four signs. The source extends the count to larger supports.

**Argument**

Place the point on the Jacobian of the fixed signed curve and use its exact position in the local group filtration at ℓ together with its height.

**Why it mattered in the search**

This produces an explicit candidate count even with moving multiplicity at 2.

**What this argument left unresolved**

The candidate set depends on the support. Its size does not determine whether any surviving exponent gives a solution.

**Possible sources in related files** · [S206](../sources/s151.md#s206) [S214](../sources/s151.md#s214) [S730](../sources/s676.md#s730) [S731](../sources/s676.md#s731) [S827](../sources/s826.md#s827)

[Catalogue entry](../../research/catalogue/part-10.md#possible-exponents-for-a-given-set-of-base-primes) · [Related note](../../proofs/ExponentDepths.md) · [Source record (JSON)](../records/possible-exponents-for-a-given-set-of-base-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ExponentDepths.md](../../proofs/ExponentDepths.md) — The possible p lie in an effectively computable set of size O&#95;{r,s}(log ℓ), uniform over k, the bases and all four signs. The source extends the count to larger supports.

</details>

<a name="fixed-ten-family-passing-the-combined-exponent-tests"></a>

### Can three genuine powers at squarefree part ten pass all the joint tests with unbounded least-label product relative to log height?

- **Setting** · The relaxed data are positive nonunit powers on pairwise coprime bases, with the least actual reduced labels. A primitive equality supplies all the tests of the predecessor record with defect zero.
- **Additional condition** · For this family the even term is a summand X=(10Q^4)^k, the other terms are Y=b^(2s), H=a^(2r), and the allowed defect is positive. The fixed allocation (10,1,1) admits 40+81=121 on the conic. The construction does not require a Beal equality.
- **Input** · For each fixed modulus every reduced residue class has primes in intervals between fixed positive multiples of a growing endpoint, by Theorem 1.3. [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf#page=5>)
- **Input** · For all sufficiently large x the interval &#91;x−x^0.525,x&#93; contains a prime, by Baker–Harman–Pintz, Theorem 1. [cs.umd.edu](<https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1>)

**Conclusion under these assumptions**

For every sufficiently large prime k there are such triples with distinct unique reduced labels k&lt;s&lt;r and D=10, with Y&lt;H/2&lt;X&lt;H, Y/(8k)&lt;X+Y−H&lt;Y/(4k), and 10^(k+1)|X+Y−H. Along the construction ks/(sqrt(k) log H) tends to 1/(4 log 2). Both inequalities (1), the full divisor comparisons (5) and (7)–(8) for all three terms at every cutoff in their domains hold on the same family with their original constants. All three companion-label products divided by log H tend to infinity.

**Argument**

Prime squares a²,b² generate the same prescribed subgroups at 2 and 5. Synchronize both exponent residues modulo the product of their coprime orders. At fixed k choose r and s in the required real ranges before increasing k. The factor Q^4 removes the residue dependence on Q, allowing the short-interval prime theorem to choose the even root. Compare the loss below and above the actual moving prime at each term, and use the complete prime factorizations for the divisor count.

**Why it mattered in the search**

This refutes the linear product bound inferred from these necessary conditions alone, even at the fixed squarefree part ten. A linear bound for exact equalities would still allow both labels to grow with height.

**What this argument left unresolved**

The third prime-power divisibility at the even base fails. No conclusion bounds exponents on exact primitive equalities of fixed squarefree part. The family has a small odd summand relative to H, although its logarithm is asymptotic to log H.

**Sources cited in the record** · [S611](../sources/s601.md#s611) [S708](../sources/s676.md#s708)

[Catalogue entry](../../research/catalogue/part-02.md#the-two-smallest-exponents-at-fixed-squarefree-part) · [Related note](../../proofs/FixedSquarefreeExponentProduct.md) · [Lean (supporting steps)](../../lean/FixedSquarefreeExponentProduct.lean) · [Computation (supporting steps)](../../scripts/verify_fixed_squarefree_exponent_product.py) · [Source record (JSON)](../records/fixed-ten-family-passing-the-combined-exponent-tests.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FixedSquarefreeExponentProduct.md](../../proofs/FixedSquarefreeExponentProduct.md) — Unbounded prime stages at fixed D, synchronization of the full plus-one precision at both coefficient primes, positive real sizes, least labels and the asymptotic ratio. Checks the two dyadic/real comparisons, both divisor bounds and the weighted lower comparison, and every moving concentration cutoff uniformly.
- **Lean · support** · [FixedSquarefreeExponentProduct.lean](../../lean/FixedSquarefreeExponentProduct.lean) `Beal.FixedSquarefreeExponentProduct.unit_fourth_mod_ten` — Every integer base in the positive construction coprime to 2 and 5 has fourth power one modulo ten.
- **Lean · support** · [FixedSquarefreeExponentProduct.lean](../../lean/FixedSquarefreeExponentProduct.lean) `Beal.FixedSquarefreeExponentProduct.fifth_power_lift` — Exact binomial factorization giving one additional 5-adic digit of depth on taking the fifth power of a nontrivial positive principal unit.
- **Lean · support** · [FixedSquarefreeExponentProduct.lean](../../lean/FixedSquarefreeExponentProduct.lean) `Beal.FixedSquarefreeExponentProduct.missing_prime_power` — A positive defect divisible by the fixed part d and smaller than d&#42;q misses the coprime factor q. Apply with d=10^(k+1) and q=Q^(4k).
- **Computation · support** · [verify_fixed_squarefree_exponent_product.py](../../scripts/verify_fixed_squarefree_exponent_product.py) — On this one triple checks all least labels, exact factorization, defect, failed moving-prime divisibility and the complete numerical inequalities. T≥16 at the even term. The checker also tests (7) and every jump of (8) at both other terms. The simultaneous large-T limit and prime choices have written proofs.
  - One D=10 triple with the given factor shapes, a=11, b=2040138366011, k=7, s=101, r=1201, and the exact 90-digit Q in the checker. FLINT primality and 192-bit Arb enclosures through python-flint 0.9.0.

Recorded checks from the repository root

```sh
lean lean/FixedSquarefreeExponentProduct.lean
uv run scripts/verify_fixed_squarefree_exponent_product.py
```

</details>

**Extends**

- [Does the full congruence at 2 bound the two smallest exponents?](gaps.md#least-exponent-product-at-full-dyadic-precision)

**See also**

- [Can the height bound the product of the two smallest exponents?](gaps.md#least-exponent-product-against-height)
- [How much of a term must come from large primes when the other two exponents grow?](support.md#large-prime-factors-with-varying-companion-exponents)
- [When can the exponents at all the base primes give a uniform height cutoff while the primes themselves vary?](support.md#height-from-three-prime-supports)

**Refutes**

- [Do the combined estimates bound the two smallest exponents at fixed squarefree part?](covers.md#two-smallest-exponents-from-combined-tests-at-fixed-squarefree-part)

<a name="radical-bound-on-the-rational-half-branch"></a>

### Does a rational half force a uniform radical bound below two thirds?

- **Setting** · Consider any least-height primitive positive A^r+B^s=C^u=H. The labels independently range over 4 and the odd primes. Allow every placement, repetition and prime multiplicity. Set R=rad(ABC) and let P be the marked rational point attached to the three terms.
- **Additional condition** · Assume P has a rational half, meaning P=2Q for a rational point Q. This restricts the proposed bound to one branch of the full problem. When there is no rational half the classical Frey curve has full mod-3 image. [part-08.md](../../research/catalogue/part-08.md#the-four-halves-determine-the-frey-mod-3-image)
- **Input** · The bound R^156&lt;H^103 holds outside three explicit sets of reduced labels. Another presentation of the same terms on the complement suffices. [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition)

**Conclusion under these assumptions**

Every such equality satisfies R^105 &lt; 2^60·3^18 H^53 and R^35 &lt; H^22. This proves the requested R^156 &lt; H^103 without a numerical height search. The established H≥2^80 yields R^840 &lt; H^433, a margin of 127/840 below two thirds.

**Argument**

Use the two-cube dyadic exclusion and the earlier fourth-power and repeated-label exclusions. The smaller products J&#95;i=i F&#95;i satisfy J&#95;a+J&#95;c=J&#95;b and J&#95;i²&lt;3H in every placement. At labels p≥5 every odd prime of J&#95;i occurs there to multiplicity divisible by p. At two the one even product has valuation at least three. Combine the bounds for the radicals of the three genuine powers using their sorted labels.

**Why it mattered in the search**

Every least counterexample failing R^156&lt;H^103 must have full classical Frey mod-3 image and be in the exceptional signature sets of the reciprocal partition. An independent effective H≤K R^(3/2) would give H&lt;K^(560/127) on the rational-half branch.

**What this argument left unresolved**

The full mod-3 image branch still admits the exceptional signature sets of the general partition. On the half branch neither an independent height upper bound nor exclusion of the remaining distinct odd prime signatures is established.

**Possible sources in related files** · [S115](../sources/s076.md#s115) [S125](../sources/s076.md#s125) [S126](../sources/s076.md#s126) [S152](../sources/s151.md#s152) [S211](../sources/s151.md#s211) [S218](../sources/s151.md#s218) [S226](../sources/s226.md#s226) [S246](../sources/s226.md#s246) [S270](../sources/s226.md#s270) [S285](../sources/s226.md#s285) [S293](../sources/s226.md#s293) [S316](../sources/s301.md#s316) [S325](../sources/s301.md#s325) [S332](../sources/s301.md#s332) [S336](../sources/s301.md#s336) [S339](../sources/s301.md#s339) [S341](../sources/s301.md#s341) [S468](../sources/s451.md#s468) [S484](../sources/s451.md#s484) [S489](../sources/s451.md#s489) [S579](../sources/s526.md#s579) [S580](../sources/s526.md#s580) [S597](../sources/s526.md#s597) [S603](../sources/s601.md#s603) [S605](../sources/s601.md#s605) [S613](../sources/s601.md#s613) [S621](../sources/s601.md#s621) [S645](../sources/s601.md#s645) [S647](../sources/s601.md#s647) [S653](../sources/s601.md#s653) [S676](../sources/s676.md#s676) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S789](../sources/s751.md#s789)

[Read the note](../../proofs/HalfRadical.md) · [Lean (supporting steps)](../../lean/Beal.lean) · [Computation (supporting steps)](../../scripts/verify_cubic_halving.py) · [Source record (JSON)](../records/radical-bound-on-the-rational-half-branch.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [HalfRadical.md](../../proofs/HalfRadical.md) — Uniform bound in all placements and multiplicities, unconditional elimination of the two-cube half case, absorption of the constant and the full-image consequence.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.half_noncubic_valuation` — Transfers divisibility from the output valuation to iF&#95;i at a prime supported on just one factor. Beal.half&#95;factor&#95;radical combines the valuations with the dyadic correction.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.half_radical_product` — Combines the three radical inequalities to give the constant 2^60·3^18. Beal.half&#95;linear&#95;product&#95;sum and Beal.half&#95;linear&#95;product&#95;size verify the size identities.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.half_radical_uniform_exponents` — Deduces both pure-power bounds from their respective height floors. The geometric and published signature results are inputs to the written proof.
- **Computation · support** · [verify_cubic_halving.py](../../scripts/verify_cubic_halving.py) — Checks the normalized group-law outputs, linear-product identity, all three square bounds and the factor eight across 12 parity and normalization cases. These doubles need not be three powers.
  - All 1,101 coprime pairs 0&lt;a&lt;b≤60. The inverse test also covers all 8,771 primitive unordered positive sums with 3≤H≤240.
- **Written argument · support** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#rational-halving-at-least-height) — The normalized half gives the factorizations for both odd outputs, their coprimality and the exact coefficient at two in the even output.
- **Written argument · support** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#the-shared-gap-for-an-even-power-of-prime-exponent) — An existing no-half result covers all fourth powers and all repeated prime exponents at least five at least height.
- **Written argument · support** · [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition) — The elementary radical comparison and published signature exclusions give 103/156 outside the three listed sets of signatures, independently of rational halving.

Recorded checks from the repository root

```sh
lake env lean lean/Beal.lean
python3 -B scripts/verify_cubic_halving.py
```

</details>

**Uses**

- [Which reduced signatures can escape the radical margin 1/156?](witness.md#reciprocal-radical-partition)
- [Can the marked point of a primitive three-power equality have a rational half when two actual terms are cubes?](support.md#two-cube-terms-exclude-a-rational-half)
- [What does a rational half of the marked point force in a least-height counterexample?](cubes.md#what-rational-halving-forces-at-least-height)
- [Which exponent labels preclude a rational half of the marked cubic point?](cubes.md#fourth-powers-and-repeated-exponents-rule-out-rational-halves)
- [How do rational halves of the marked point determine the Frey mod-3 action?](modular.md#the-four-halves-determine-the-frey-mod-3-image)

**See also**

- [What denominator and multiple do the two isogenies actually supply on the Fermat cubic?](cubes.md#fermat-cubic-denominator-and-lift)

<a name="two-cube-terms-exclude-a-rational-half"></a>

### Can the marked point of a primitive three-power equality have a rational half when two actual terms are cubes?

- **Setting** · Take any primitive positive three-power equality, at any height, with labels independently 4 or odd primes and with arbitrary multiplicities.
- **Additional condition** · Two distinct terms are actual integer cubes. The equality then supplies a signed primitive x³+y³=z^q by isolating the third positive term, with q one of its reduced exponents.
- **Input** · At a rational half the even original term equals 16uv³ with u,v coprime and of opposite parity. [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#rational-halving-at-least-height)

**Conclusion under these assumptions**

Whenever two terms are cubes the marked point has no rational half. This holds in every placement and throughout the unbounded two-cube exponent family.

**Argument**

For the third label below 17 use the signed two-cube theorem. Otherwise use Kraus's valuation at two for every remaining prime label, after putting the even factor in xz. It gives v₂(XYH)=3, while a rational half gives v₂(XYH)≥5.

**Why it mattered in the search**

Removes all repeated cube labels from the half branch. The four-point correspondence then forces full Frey mod-three image at any such equality.

**What this argument left unresolved**

Primitive solutions with one even cube of valuation three, an odd cube and an odd third power in the surviving exponent set are still open. They must be on the branch without a rational half.

**Sources cited in the record** · [S645](../sources/s601.md#s645)

[Read the note](../../proofs/HalfRadical.md#two-cube-terms-at-any-height) · [Source record (JSON)](../records/two-cube-terms-exclude-a-rational-half.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [HalfRadical.md](../../proofs/HalfRadical.md#two-cube-terms-at-any-height) — Verifies primitivity, signs, the exchange of the cubes and the valuation incompatibility for every reduced exponent of the third term.
- **Reference** · [samirsiksek.github.io](<https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3>) — Chen–Siksek, Theorem 2, excludes 3≤q≤10^9. Their Proposition 2.1 gives Kraus's prime-q≥17 conclusion that z is odd and v₂(x)=1 when xz is even.

</details>

**Uses**

- [What does a rational half of the marked point force in a least-height counterexample?](cubes.md#what-rational-halving-forces-at-least-height)

**Extends**

- [Which reduced signatures can escape the radical margin 1/156?](witness.md#reciprocal-radical-partition)

**See also**

- [How do rational halves of the marked point determine the Frey mod-3 action?](modular.md#the-four-halves-determine-the-frey-mod-3-image)

<a name="orders-from-binomial-factor-ratios-at-the-selected-base"></a>

### Can the large exponent force a prime of prescribed order on the selected base?

- **Setting** · Any least-height primitive three-power equality with independent reduced labels. Choose U^a attaining the least largest base prime P&#42;. Order companions V^k,Z^m by k≤m, focusing on m an odd prime greater than k. Write V^k−εU^a=±Z^m with the actual signs. Take α^k=εU^a and a primitive kth root ζ. Work in K=ℚ(ζ,α).

**Unproved target**

For the ratio (V−α)/(V−ζα), can the equality force an actual prime ℓ of U with m dividing ℓ^f−1 for a residue degree f in K, or bound precisely what prevents this?

**Route considered**

Choose α real for odd k and use the specified adjacent pair for k=4. Compute the ideal at every prime, then test the ideal class and ordinary units. If R=(V−α)/(V−ζα)=t^m in K, use inertia and the product formula on t−1 and on t times its complex conjugate minus one. The second comparison accounts for small N=U^a by retaining at least 1/k of the embeddings.

**Why it mattered in the search**

A forced divisor would constrain the unbounded companion exponent in terms of actual primes of the selected base. It would still require a quantitative comparison with the desired height rate.

**What this argument left unresolved**

An actual prime of prescribed order is not proved unconditionally. At gcd(k,Z)&gt;1 the canonical ratio has a valuation obstruction, and at gcd(k,Z)=1 a class or unit obstruction could still survive. Even with a root and an order prime, the direct substitution m≤2P&#42;^(k−1) into the cubic cost does not give the desired linear dependence on P&#42; when the order primes can carry nearly all the height.

**Possible sources in related files** · [S207](../sources/s151.md#s207) [S506](../sources/s451.md#s506) [S508](../sources/s451.md#s508) [S510](../sources/s451.md#s510)

[Catalogue entry](../../research/catalogue/part-04.md#simultaneous-approximation-at-the-selected-base) · [Related note](../../proofs/LeastBasePrime.md) · [Source record (JSON)](../records/orders-from-binomial-factor-ratios-at-the-selected-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [LeastBasePrime.md](../../proofs/LeastBasePrime.md#the-cost-of-the-other-exponent) — The height estimate still contains m cubed. It gives no global root of a factor ratio.
- **Written argument · support** · [BinomialFactorOrders.md](../../proofs/BinomialFactorOrders.md#ideal-and-element-tests) — For this choice (R) is an ideal mth power exactly for gcd(k,Z)=1. The further ordinary class and unit tests are necessary and sufficient. Includes different orientations in the split case.
- **Written argument · support** · [BinomialFactorOrders.md](../../proofs/BinomialFactorOrders.md#product-formula-including-a-small-selected-term) — With a global root, primes of U at which that root reduces to order m carry at least H^(1−4k²/m) in N. This forces a prime for m&gt;4k² at any height. Adjoining a missing root divides the normalized finite contribution by m.

</details>

**See also**

- [What precision and size would a second fraction need in the simultaneous diagonal binomial determinant test?](binomial.md#determinant-cost-of-the-simultaneous-binomial-approximations)
- [What uniform height rate follows from a single base when both companion exponents may vary?](support.md#triple-log-height-from-the-least-largest-base-prime)
- [What exactly obstructs a p-th root of the primitive cubic norm-one factor?](cubes.md#ideal-and-unit-criterion-for-the-cubic-factor)
- [What exactly remains after principalizing the three cyclic factor ratios, and when do the companion powers remove it?](covers.md#ordinary-unit-criterion-for-the-intrinsic-factor-ratios)
- [Do both odd-term exponents constrain the same prime of the even term?](covers.md#a-common-order-prime-on-the-even-term)

<a name="simultaneous-binomial-approximation-at-the-selected-base"></a>

### Can exact divisibility at the selected base improve the prime bound?

- **Setting** · Any least-height primitive sum of three nonunit powers with independent reduced labels. Select N=U^a with least largest base prime P&#42;. Order the companions V^k,Z^m with k≤m. Use the signs from the equality, m=bk+j with 0≤j&lt;k, and ρ=log rad(XYH)/log H. No restriction on which term is the height.

**Unproved target**

Can simultaneous approximation of the signed kth roots of ±Z^j by V/Z^b at primes dividing U, with the real place where applicable, give log log H ≤ C ρ^(−A) P&#42; with effective absolute constants in the remaining concentration case?

**Route considered**

Choose the local root at V/Z^b with depth a vℓ(U)−vℓ(k) at every ℓ|U, using the unramified quadratic extension at the exceptional dyadic depth. Combine with the real precision in the difference placements. Compare homogeneous diagonal binomial Padé pairs by one integer determinant with explicit credits for factors shared with V and Z^b. Test both formal monomial lifts and a new fraction from lattice area.

**Why it mattered in the search**

This would recover an estimate for the third base when the other two numerical height bounds lose a logarithm. Even that estimate permits all three largest primes to grow.

**What this argument left unresolved**

The target remains open. The previous height estimate still costs m³ when nearly all of the log radical lies on V^k. A different fraction beating the area guarantee with sufficient precision on the same local branches, new common factors or a sharper estimate would need a further arithmetic argument.

**Possible sources in related files** · [S207](../sources/s151.md#s207)

[Catalogue entry](../../research/catalogue/part-04.md#prime-growth-on-all-three-bases) · [Related note](../../proofs/LeastBasePrime.md) · [Source record (JSON)](../records/simultaneous-binomial-approximation-at-the-selected-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [LeastBasePrime.md](../../proofs/LeastBasePrime.md#a-control-for-the-numerical-inequalities) — The control fails addition modulo the selected prime. It does not test the full simultaneous valuations.
- **Written argument · support** · [SimultaneousBinomial.md](../../proofs/SimultaneousBinomial.md#what-the-test-needs) — The product of available precisions, the varying radicand cost and the exact remaining overlap threshold. Neither the given point, monomial substitutions nor the usual plane area guarantee makes this diagonal estimate strict. The argument applies to actual equalities and does not assert impossibility of a stronger approximation.

</details>

**Uses**

- [What uniform height rate follows from a single base when both companion exponents may vary?](support.md#triple-log-height-from-the-least-largest-base-prime)

**See also**

- [How large must the largest prime of each base be in terms of the radical exponent?](abc.md#least-largest-base-prime-at-positive-radical-exponent)
- [How large is the gap below a power of h^r+1?](gaps.md#the-gap-below-a-right-hand-power)
- [Can simultaneous congruences on both whole summands transfer a shared exponent to a whole pair?](support.md#full-summand-congruences-with-no-shared-exponent)

<a name="triple-log-height-from-the-least-largest-base-prime"></a>

### What uniform height rate follows from a single base when both companion exponents may vary?

- **Setting** · A positive primitive sum X+Y=H of three nonunit integer powers of arbitrary exponents ≥3. Set R=rad(XYH), ρ=log R/log H and Δ=1−max&#95;{T=X,Y,H} log rad(T)/log R. Let P&#42; be the least of the three largest base primes and logⱼ the j-fold natural logarithm. Neither ρ nor Δ has an assumed positive lower bound.

**Conclusion under these assumptions**

For every term U^a, d=log rad(U) gives log₃ H ≤ 32768 ρ^(−2)d and log₂ H ≤ 36288 Δ^(−3)ρ^(−7)d at every height. Thus log₃ H ≤ 65536 ρ^(−2)P&#42; and log₂ H ≤ 65536 Δ^(−3)ρ^(−7)P&#42;.

**Argument**

For each U^a, use the actual primes of U to normalize the signed polynomial of companion degree k with other exponent m≥k. Factorial support bounds give log m≤680 k²d and log₂ H≤56m³k⁴d. If U contributes little to the log radical, its complement bounds k, and the share Δ bounds m as well. Otherwise log H itself is bounded directly.

**Why it mattered in the search**

Every base must have a growing prime along any sequence with ρ² log₃ H tending to infinity. The double-log rate polynomial in 1/ρ follows whenever Δ≥cρ^b for fixed effective c&gt;0 and b≥0, including ρ≥γ&gt;1/3 for fixed γ.

**What this argument left unresolved**

The double-log argument still pays Δ^(−3) when one companion supplies almost the entire log radical. The rates allow isolated solutions, growing primes and small radical exponents.

**Sources cited in the record** · [S207](../sources/s151.md#s207)

[Read the note](../../proofs/LeastBasePrime.md#what-holds-at-all-heights) · [Lean (supporting steps)](../../lean/LeastBasePrime.lean) · [Source record (JSON)](../records/triple-log-height-from-the-least-largest-base-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [LeastBasePrime.md](../../proofs/LeastBasePrime.md) — All placements, support estimates, logarithmic constants, two radical splits, elementary primorial bound and consequences. No height or size-ratio restrictions.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704v1#page=4>) — Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha, v1, Theorems 2.2 and 2.1(ii), (2.9), supply the exponent and height bounds for the signed polynomial over the actual rational S-integers.
- **Lean · support** · [LeastBasePrime.lean](../../lean/LeastBasePrime.lean) `Beal.LeastBasePrime.exponent_cost` — The algebraic estimate for log J from elementary support and logarithm bounds.
- **Lean · support** · [LeastBasePrime.lean](../../lean/LeastBasePrime.lean) `Beal.LeastBasePrime.height_cost` — The cubic cost in m for the height after the logarithm bounds.
- **Lean · support** · [LeastBasePrime.lean](../../lean/LeastBasePrime.lean) `Beal.LeastBasePrime.triple_rate` — The split at half the log radical giving 32768, assuming the companion and logarithmic inequalities.
- **Lean · support** · [LeastBasePrime.lean](../../lean/LeastBasePrime.lean) `Beal.LeastBasePrime.spread_rate` — The split at Δ/2 of the log radical giving 36288, assuming both companion and logarithmic inequalities.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.power_gap_signed_normalization` — The signed polynomial normalization for nonzero denominator. Focused replay of the two relevant declarations.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.power_gap_signed_height_recovery` — The inequality recovering H in all three placements. Focused replay of the two relevant declarations.

Recorded checks from the repository root

```sh
lake env lean lean/LeastBasePrime.lean
{ printf 'import Mathlib.Tactic\nnamespace Beal\n'; sed -n '/^theorem power_gap_signed_normalization /,/^$/p; /^theorem power_gap_signed_height_recovery /,/^$/p' lean/ThreePowers.lean; printf '#print axioms power_gap_signed_normalization\n#print axioms power_gap_signed_height_recovery\nend Beal\n'; } | lake env lean --stdin
```

</details>

**Uses**

- [Does bounding the median label give an effective height cutoff from the prime divisors of any one base?](gaps.md#height-from-any-base-with-bounded-median)

**See also**

- [How large must the largest prime of each base be in terms of the radical exponent?](abc.md#least-largest-base-prime-at-positive-radical-exponent)
- [Does every fixed positive radical exponent give the requested linear bound for the median largest prime?](support.md#median-base-prime-at-positive-radical-exponent)
- [How large a prime divisor must each base have when the radical estimate fails?](gaps.md#prime-divisor-growth-on-the-radical-exceptions)

<a name="median-base-prime-at-positive-radical-exponent"></a>

### Does every fixed positive radical exponent give the requested linear bound for the median largest prime?

- **Setting** · Take a positive primitive A^r+B^s=C^u=H with all bases nonunit and labels independently 4 or odd primes. Let R=rad(ABC), Q the median largest prime and m the label on the base with the prime above Q. All prime supports, their cardinalities and multiplicities are free.
- **Additional condition** · For the linear-in-Q conclusion fix any real 0&lt;γ≤1 and assume R≥H^γ.
- **Input** · The signed binomial height estimate gives log₂H≤C₀m²Q with an effective absolute constant. [MedianBasePrime.md](../../proofs/MedianBasePrime.md#recovering-the-height-in-every-placement)

**Conclusion under these assumptions**

There is an effective absolute C such that log₂H≤Cγ⁻²Q for all such equalities at every height. Equivalently Q≫(log₂H)(log R/log H)² without fixing γ. If γ&gt;1/3 then log H≤ϑ(Q)/(γ−1/3).

**Argument**

Use disjointness and the m-th power to get R≤exp(ϑ(Q))H^(1/m). Absorb the last factor when m≥2/γ and otherwise apply the signed height estimate. The three actual powers imply R≤H.

**Why it mattered in the search**

Gives an effective linear double-logarithmic rate for the median largest prime below the previous 103/156 radical threshold on each fixed positive radical-exponent range. Labels and primes may all grow.

**What this argument left unresolved**

No fixed positive lower bound for log R/log H is supplied by an unrestricted equality. The effective constants for fixed γ do not settle uniformity as γ tends to zero.

**Sources cited in the record** · [S208](../sources/s151.md#s208)

[Read the note](../../proofs/MedianBasePrime.md#a-linear-bound-at-positive-radical-exponent) · [Source record (JSON)](../records/median-base-prime-at-positive-radical-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MedianBasePrime.md](../../proofs/MedianBasePrime.md#a-linear-bound-at-positive-radical-exponent) — Gives the all-height bound, dependence on γ, the stronger single-log bound above 1/3 and the comparison with the old radical exceptions.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2312.03566#page=2>) — Pasten’s Theorem 1.4(2) supplies the additional small-radical restriction on any violating sequence in the unrestricted question.

</details>

**Uses**

- [How quickly must the median largest base prime grow using the signed power and both smooth supports?](support.md#triple-logarithmic-height-from-two-smooth-terms)

**See also**

- [Must two different bases have prime factors at least a constant times log log of the height?](gaps.md#median-largest-base-prime-and-height)
- [How large a prime divisor must each base have when the radical estimate fails?](gaps.md#prime-divisor-growth-on-the-radical-exceptions)

<a name="median-height-from-primes-of-multiplicity-coprime-to-six"></a>

### Can the height bound use only the large primes whose multiplicities are coprime to six?

- **Setting** · Let A^r+B^s=C^u=H be positive and primitive with nonunit bases and each exponent independently 4 or an odd prime. Q is the median of the three largest base primes. Write N for the unique term with a prime above Q and D₁,D₂ for the other terms. For d=2,3, let E&#95;d be the product of all primes ℓ&gt;Q on N with d not dividing v&#95;ℓ(N), counted once. Set J=gcd(E₂,E₃), with empty product one. All placements, supports and multiplicities vary.
- **Input** · Writing N=V^m, the effective inequality log(log H)≪m²Q holds at every height. A sequence with log(log H)/Q tending to infinity would have m,Q tending to infinity, log(rad(ABC))/log H tending to zero, and log(rad(V))/Q tending to infinity. [MedianBasePrime.md](../../proofs/MedianBasePrime.md#a-linear-bound-at-positive-radical-exponent)

**Proposed statement left undecided**

There is an effectively computable absolute K&gt;0 such that log(log H)≤K(Q+log J) for every equality in the setting. Logarithms are natural and the multiplicities are taken on the full term N.

**What was tried**

Extract two cubes in a signed binomial. Bound a two-unit equation in each of the quadratic and cubic splitting fields, accounting for support and discriminants. Then test products of the same radicals after adjoining the actual smooth-power roots and compare with primitive two-power differences of prescribed depth.

**Why it mattered in the search**

The claim would prove the double-logarithmic rate for two different bases whenever log J≤cQ, with a constant depending only on c. It would require log J/Q to tend to infinity along any sequence with log(log H)/Q tending to infinity. It would still permit equalities with large J.

**What this argument left unresolved**

For a possible violation the label m on N is an unbounded prime ≥5. Both exclusive products on the same base must grow, with liminf log(E₂/J)/(log log H)≥2 and liminf log(E₃/J)/(log log H)≥1/2 along a sequence with (log log H)/(Q+log J) tending to infinity. A uniform bound on the smaller exclusive product in terms of exp(Q)J, or a direct height bound when both grow, is missing. No counterexample to the gcd estimate or to Beal is exhibited.

**Sources cited in the record** · [S443](../sources/s376.md#s443)

[Catalogue entry](../../research/catalogue/part-01.md#large-primes-of-multiplicity-coprime-to-six) · [Related note](../../proofs/MedianBasePrime.md) · [Source record (JSON)](../records/median-height-from-primes-of-multiplicity-coprime-to-six.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [MedianBasePrime.md](../../proofs/MedianBasePrime.md#recovering-the-height-in-every-placement) — Supplies a signed binomial height inequality with the coefficient and prime-support costs displayed. Its proved application uses the exponent on N.
- **Reference** · [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/BuKa1.pdf#page=4>) — Bugeaud–Győry, Proposition 3, applies to binomial Thue–Mahler equations of degree at least three with the stated coefficient and support conditions.
- **Written argument · support** · [PowerSUnitHeight.md](../../proofs/PowerSUnitHeight.md#comparison-with-the-height-estimates) — Identifies the effective bounds and field invariants for equations in two S-units. Its application is to a different equation and field.
- **Written argument · support** · [MedianPowerRemainders.md](../../proofs/MedianPowerRemainders.md) — At every height log log H≤402Q+5log J+5min(log(E₂/J),log(E₃/J)); no power hypothesis is needed for this estimate. Gives the requested rate if either exclusive product has log size O(Q+log J).
- **Written argument · support** · [MedianPowerRemainders.md](../../proofs/MedianPowerRemainders.md#what-the-three-actual-roots-change) — On the coprime-label branch, concurrent order-two and order-three inertia preclude any new subfield of the tested radicals that removes both exclusive products, even with the genuine smooth roots available.
- **Written argument · support** · [MedianPowerRemainders.md](../../proofs/MedianPowerRemainders.md#an-additive-control-for-the-exclusive-primes) — Actual primitive addition and two global powers permit arbitrarily assigned finite sets of both exclusive types at local m-th-power depths. The third global power fails and the common product outside the test is uncontrolled.

</details>

**See also**

- [Must two different bases have prime factors at least a constant times log log of the height?](gaps.md#median-largest-base-prime-and-height)
- [How quickly must the median largest base prime grow using the signed power and both smooth supports?](support.md#triple-logarithmic-height-from-two-smooth-terms)
- [Does every fixed positive radical exponent give the requested linear bound for the median largest prime?](support.md#median-base-prime-at-positive-radical-exponent)
- [Can a power S-unit equation bound the height as the base primes vary?](support.md#height-from-a-power-s-unit-equation)
- [Must the cube and fourth-power tests succeed on the same term?](support.md#both-power-tests-on-one-term-at-every-height)
- [How much of the height can the square or cube remainder of the rough term bound separately?](remainders.md#median-height-from-either-power-remainder)
- [Can a subfield of the auxiliary radicals remove ramification at both exclusive types?](remainders.md#exclusive-inertia-in-the-two-remainder-fields)
- [Can both exclusive types occur at arbitrary prescribed primes after exact addition with two genuine smooth powers?](remainders.md#two-smooth-powers-with-prescribed-exclusive-depths)

<a name="triple-logarithmic-height-from-two-smooth-terms"></a>

### How quickly must the median largest base prime grow using the signed power and both smooth supports?

- **Setting** · In a positive primitive sum of three nonunit integers let Q be the median largest prime divisor. The term N on the base with the largest prime above Q is V^m, m≥3. Let n₁,n₂ count the distinct primes on the two other terms, and w=min(n₁,n₂). Primitivity gives nonempty disjoint supports with 2w≤π(Q). The two other terms may be any integers subject to these conditions. A three-power equality satisfies them in every placement.
- **Input** · Quantitative archimedean and prime-adic bounds for a nonzero multiplicative linear form apply to positive rational generators, also at 2. [doi.org](<https://doi.org/10.5486/pmd.2004.3312>)
- **Input** · Proposition 3 bounds log log of the larger term of a signed binomial with primitive integer inputs, degree at least three and value supported on actual primes prime to the coefficients. [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/BuKa1.pdf#page=4>)

**Conclusion under these assumptions**

At every height log₂H≤C₀m²Q and log₃H≤2w log₂Q+O(w+log(2Q)), with effective absolute constants. Hence for each 0&lt;c&lt;1 and H sufficiently large effectively in c, two different terms each have a prime exceeding c log₃H log₄H/log₅H. The finite envelope and the sparse-support linear subrange are given in the proof.

**Argument**

Divide smooth valuations by m and absorb the quotients into one rational generator of height at most (log H)/m. Use the real place when the omitted smooth term is below √H and sum over its actual prime divisors otherwise. Minimize over the two orientations. Apply the signed binomial height theorem then an explicit prime-counting bound. For actual exact powers on the smooth terms there are also two-generator bounds.

**Why it mattered in the search**

This rules out unbounded three-power heights at slower simultaneous growth of the largest primes in two bases, uniformly across all labels, signs of normalization and multiplicities. A fixed list of supports is unnecessary.

**What this argument left unresolved**

The exponent estimate still allows exp((1/2+o(1))Q log₂Q/log Q) growth. The height estimate depends quadratically on m. An effective absolute linear bound for log₂H including the low-radical regime remains open.

**Sources cited in the record** · [S344](../sources/s301.md#s344) [S443](../sources/s376.md#s443)

[Read the note](../../proofs/MedianBasePrime.md) · [Computation (supporting steps)](../../scripts/verify_median_base_prime.py) · [Source record (JSON)](../records/triple-logarithmic-height-from-two-smooth-terms.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MedianBasePrime.md](../../proofs/MedianBasePrime.md) — Proves the signed exponent and height estimates, their inversion, the effective initial range, and the conditional estimates retaining each smooth base as a generator. The analytic inequalities are written, with primary sources.
- **Computation · support** · [verify_median_base_prime.py](../../scripts/verify_median_base_prime.py) — Exact replay of primitive normalization, positive output for all three sign pairs, height and valuation checks, both analytic branches and the label-remainder diagnostic. These are arithmetic controls.
  - Both orientations and both regroupings in 243+100=343, 125+3=128, 2187+10=2197 and 49+28512=28561. All seven label remainders for labels 5 and 11 modulo 7.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_median_base_prime.py
```

</details>

**Extends**

- [Must two different bases have prime factors at least a constant times log log of the height?](gaps.md#median-largest-base-prime-and-height)

<a name="an-infinite-family-excluded-by-the-class-group-test"></a>

### Can class-group localization eliminate primitive solutions for infinitely many whole middle bases?

- **Setting** · Fix distinct odd primes d,e≥7 and take the explicitly constructed even B in the proof.
- **Additional condition** · The positive-summand result requires gcd(p,de)=1. For signed summands take a prime p above the effective fixed-pair cutoff.

**Conclusion under these assumptions**

For infinitely many such B there are no positive primitive solutions to a^d+c^e=B^p at any positive p prime to de. The same bases exclude signed primitive solutions for sufficiently large prime p.

**Argument**

Construct a base and a companion base with matching local norm-cover data, then show the required equivariant quotient disappears on localization.

**Why it mattered in the search**

This rules out all outside bases for these middle bases even when the earlier local comparisons pass.

**What this argument left unresolved**

A general even base, including one divisible by all three exponents, need not lie in the constructed family.

**Possible sources in related files** · [S281](../sources/s226.md#s281) [S727](../sources/s676.md#s727) [S819](../sources/s751.md#s819)

[Catalogue entry](../../research/catalogue/part-09.md#an-infinite-family-excluded-by-the-class-group-test) · [Related note](../../proofs/MiddleBaseLocalization.md) · [Source record (JSON)](../records/an-infinite-family-excluded-by-the-class-group-test.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MiddleBaseLocalization.md](../../proofs/MiddleBaseLocalization.md) — For infinitely many such B there are no positive primitive solutions to a^d+c^e=B^p at any positive p prime to de. The same bases exclude signed primitive solutions for sufficiently large prime p.

</details>

<a name="a-fourth-power-and-a-square-on-different-terms"></a>

### Can a fourth power and a square occur on different terms of a primitive Beal equality?

- **Setting** · Take any primitive positive X+Y=H of three nonunit powers, with exponents independently at least three. Any actual fourth power or square of a whole term may be used, regardless of its originally displayed exponent. There is no height, radical, support or parity-placement restriction.
- **Additional condition** · Consider the case in which one term is a fourth power and a second, distinct term is a square. The equality itself requires that second term to be a whole power with exponent above two as well.
- **Input** · Two actual fourth powers are excluded at all heights. [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#the-three-squarefree-parts)
- **Input** · A least counterexample cannot have all three terms square. [SquareProductDescent.md](../../proofs/SquareProductDescent.md#the-split-descent)
- **Input** · The two positive summands cannot be a fourth power and another square. The still-relevant orderings place those two terms on opposite sides of the equality. [part-02.md](../../research/catalogue/part-02.md#a-fourth-power-and-a-square-on-distinct-terms)

**Unproved target**

In every primitive Beal equality with a whole fourth-power term, both remaining terms are nonsquares. Equivalently, no pair as in the extra hypothesis occurs in any placement.

**Route considered**

Factor the signed difference (a²−b^m)(a²+b^m) with its exact power of two. Apply the primitive square-target theorems and their exceptions. For an odd cube use both cubic identities and the actual power b^m in the same (2,3,m) equation. For an even cube reconstruct both heights and use the published local conditions on this same equation.

**Why it mattered in the search**

This would remove the overlap between a genuine fourth power and any second whole square at every height, including on the nonsquare-product branch of a least counterexample. Cases with no fourth power, or with just the fourth-power term square, would remain.

**What this argument left unresolved**

Exclude coprime signed v,2u with |u|,|v|&gt;1 and 3|uv for which v³+2u³=a² and |v³−2u³|=b^m with a,b&gt;1 and prime m≥11. If u is even it must be divisible by four and m must be 2 modulo three. Both choices of the height remain. The explicit control has only a square on the second odd term. At least height a descent would in particular suffice if 2|u|³ were forced to be a third or higher power.

**Possible sources in related files** · [S125](../sources/s076.md#s125) [S200](../sources/s151.md#s200) [S226](../sources/s226.md#s226) [S279](../sources/s226.md#s279) [S292](../sources/s226.md#s292) [S293](../sources/s226.md#s293) [S316](../sources/s301.md#s316) [S325](../sources/s301.md#s325) [S332](../sources/s301.md#s332) [S358](../sources/s301.md#s358) [S596](../sources/s526.md#s596) [S597](../sources/s526.md#s597) [S609](../sources/s601.md#s609) [S610](../sources/s601.md#s610) [S613](../sources/s601.md#s613) [S614](../sources/s601.md#s614) [S703](../sources/s676.md#s703) [S769](../sources/s751.md#s769) [S789](../sources/s751.md#s789)

[Catalogue entry](../../research/catalogue/part-02.md#a-fourth-power-and-a-square-on-distinct-terms) · [Related note](../../proofs/OddMultiplicityHeight.md) · [Source record (JSON)](../records/a-fourth-power-and-a-square-on-different-terms.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-02.md](../../research/catalogue/part-02.md#a-fourth-power-and-a-square-on-distinct-terms) — The square root of a square term is itself a proper power. The two-summand placement is completely excluded. The signed factorization covers the two remaining choices of the largest term.
- **Written argument · support** · [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#the-three-squarefree-parts) — The earlier result excludes two actual fourth powers in any position.
- **Written argument · support** · [SquareProductDescent.md](../../proofs/SquareProductDescent.md#the-split-descent) — Eliminates three squares in a least counterexample and, at any height, three squares when one is a fourth power.
- **Written argument · support** · [SquareBranchRationalPoints.md](../../proofs/SquareBranchRationalPoints.md#companion-and-scope) — Excludes a fourth power when all prime factors above three in the product of the three terms have even multiplicity. The new question permits arbitrary such multiplicities.
- **Written argument · support** · [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md) — Every reduced third exponent at least five and the odd-cube placement are excluded at all heights. The even cube gives a necessary and sufficient signed pair of equations, with restrictions on both integer roots, the depths at two and three, all unit factors, and a conditional least-height descent.

</details>

**Uses**

- [Can the two summands of a primitive Beal equality be a fourth power and a square?](squares.md#a-fourth-power-and-a-square-as-summands)

**See also**

- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)
- [Can two whole terms of a primitive three-power equality be fourth powers at any height?](support.md#at-most-one-whole-fourth-power)
- [Can a primitive Beal equality in three squares have minimum height?](squares.md#descent-from-a-primitive-equality-in-three-squares)
- [Can a fourth power occur on the square branch at any height?](squares.md#fourth-power-on-the-square-branch-at-any-height)

<a name="at-most-one-whole-fourth-power"></a>

### Can two whole terms of a primitive three-power equality be fourth powers at any height?

- **Setting** · Let X+Y=H be a positive primitive equality in three nonunit integer powers with exponents at least three. All heights, original exponents and placements are allowed. A whole fourth power is any one of the three term magnitudes that is a fourth power as an integer.

**Conclusion under these assumptions**

At most one of X,Y,H can be a fourth power.

**Argument**

On opposite sides use the fourth-power difference theorem. For two summands use the classical fourth-power sum equal to a cube, then place the second fourth power in the square slot of the published fourth-power-plus-square theorem for every remaining exponent.

**Why it mattered in the search**

Known equations exclude every hypothetical Beal counterexample containing two actual fourth powers, including those with different chosen labels. In the finiteness proof this ensures that the second-smallest square-root index is at least three.

**What this argument left unresolved**

Equalities with exactly one fourth power and equalities with no fourth power remain outside this exclusion.

**Sources cited in the record** · [S325](../sources/s301.md#s325) [S597](../sources/s526.md#s597) [S613](../sources/s601.md#s613)

[Read the note](../../proofs/OddMultiplicityHeight.md#the-three-squarefree-parts) · [Source record (JSON)](../records/at-most-one-whole-fourth-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#the-three-squarefree-parts) — Deduces the exclusion directly from the published theorems below. Primitivity makes the relevant roots coprime, and positivity and nonunit roots exclude the trivial solutions.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/Bennett-BullAusMS-2021.pdf#page=1>) — Bennett's introduction records the unconditional fourth-power difference theorem for positive coprime roots and a nonzero proper power.
- **Reference** · [doi.org](<https://doi.org/10.4064/aa-86-3-193-205>) — Lucas's fourth-power sum equal to a cube is a historical unconditional case of Poonen's Theorem 2.
- **Reference** · [people.math.wisc.edu](<https://people.math.wisc.edu/~ellenberg/BeElNgdraftFINAL.pdf#page=1>) — Bennett–Ellenberg–Ng Theorem 1, equation (1), coefficient one and exponent at least four. Use the square of the second fourth root in the square slot.

</details>

**See also**

- [Are there finitely many heights in the cubic radical range for each bound on the primes of odd multiplicity?](support.md#finite-heights-with-bounded-odd-multiplicity-primes)

<a name="effective-height-below-two-thirds-for-square-root-indices"></a>

### Does a positive reciprocal gap give an effective height bound from the primes of odd multiplicity?

- **Setting** · Take a positive primitive equality X+Y=H in three nonunit powers, with any reduced labels, supports and multiplicities. Put D equal to the product of the three positive squarefree parts of the terms, and R=rad(XYH).
- **Additional condition** · Assume H≤R³. For one genuine presentation use root index 2 for a fourth power and the actual odd prime index otherwise. Assume the sum σ of the three index reciprocals is below 2/3.

**Conclusion under these assumptions**

Always H&lt;D^1806. If the median root index is at least 13, then H&lt;D^78. Both are effective bounds in the largest prime P≥5 of odd multiplicity, since D divides the primorial of P.

**Argument**

The true terms imply H^(2/3−σ)&lt;D. Bound the whole large-median tail symbolically. For each of the fourteen bounded smaller-index pairs, the gap increases with the largest index, so one exact rational endpoint per pair suffices.

**Why it mattered in the search**

These cutoffs hold with no a priori bound on the labels or any even-multiplicity prime. The only pairs of small original labels allowing an unbounded largest label with no reciprocal gap are (4,3), (4,5) and (3,3).

**What this argument left unresolved**

The reciprocal comparison does not give a computable cutoff when all actual presentations have reciprocal sum above 2/3. Finiteness for each bounded P on that complement is proved in the linked record.

**Possible sources in related files** · [S325](../sources/s301.md#s325) [S597](../sources/s526.md#s597) [S613](../sources/s601.md#s613) [S769](../sources/s751.md#s769)

[Read the note](../../proofs/OddMultiplicityHeight.md#explicit-subranges) · [Lean (supporting steps)](../../lean/OddMultiplicityHeight.lean) · [Computation (supporting steps)](../../scripts/verify_odd_multiplicity_height.py) · [Source record (JSON)](../records/effective-height-below-two-thirds-for-square-root-indices.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#explicit-subranges) — Combines the squarefree normalization in the preceding section with the minimum positive gap 1/1806, including one possible fourth power and repeated odd labels. Identifies the no-gap range of the inequality without asserting that its candidate indices occur.
- **Lean · support** · [OddMultiplicityHeight.lean](../../lean/OddMultiplicityHeight.lean) `Beal.OddMultiplicityHeight.height_below_gap` — For nonnegative integers n,m with 2n=3m+1, clears the inequalities H≤R³ and R^(2n)&lt;D^n H^m to give H&lt;D^(3n). Applies to (26,17) and (602,401).
- **Computation · support** · [verify_odd_multiplicity_height.py](../../scripts/verify_odd_multiplicity_height.py) — Exact fractions certify the smallest positive gap 1/1806 at (2,7,43), the large-median gap 1/78, and all pairs permitting a nonpositive gap. No integer-solution search is involved.
  - All fourteen nondecreasing pairs from {2,3,5,7,11} except (2,2), using the first possible integer above the reciprocal threshold for the unbounded third index; the median-at-least-13 tail is handled analytically.

Recorded checks from the repository root

```sh
lean lean/OddMultiplicityHeight.lean
python3 -B scripts/verify_odd_multiplicity_height.py
```

</details>

**See also**

- [Can the largest prime of odd multiplicity give a computable height bound in the cubic radical range?](support.md#height-from-the-largest-odd-multiplicity-prime)
- [Are there finitely many heights in the cubic radical range for each bound on the primes of odd multiplicity?](support.md#finite-heights-with-bounded-odd-multiplicity-primes)

<a name="finite-heights-with-bounded-odd-multiplicity-primes"></a>

### Are there finitely many heights in the cubic radical range for each bound on the primes of odd multiplicity?

- **Setting** · X+Y=H is a positive primitive equality of three nonunit powers, with reduced labels independently 4 or an odd prime, in any placement. R=rad(XYH).
- **Additional condition** · Fix an integer L≥5. Require H≤R³ and every prime above three of odd multiplicity in XYH to be at most L. All even multiplicities and their primes are free.
- **Input** · At H≤R³ the set of primes above three of odd multiplicity is nonempty, so it has a largest element P. [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md)

**Conclusion under these assumptions**

For every L there are only finitely many distinct heights with P≤L under these hypotheses. Consequently P tends to infinity whenever H tends to infinity in the range, across all signatures. This finiteness assertion is ineffective.

**Argument**

Exclude two actual fourth powers in both placements using the published unweighted equations. Write each term as (d&#95;i u&#95;i²)^{k&#95;i}, so the product of d&#95;i divides the primorial D&#95;L. When the median index is at least 13 the radical gives H&lt;D&#95;L^78. Otherwise retain the two smaller indices, and keep the fixed squarefree coefficient on the remaining square. The resulting proper solutions have fixed signature (2a,2b,2) of reciprocal sum at most 11/12; each fixes the original height.

**Why it mattered in the search**

Any unbounded sequence of increasing counterexample heights with H≤R³ must introduce unbounded primes of odd multiplicity. An isolated least counterexample is compatible with the result.

**What this argument left unresolved**

The finitely many eligible heights at fixed L can include isolated points. Computing a bound in L alone still requires an effective height argument on the residual equations. H&gt;R³ and sequences with P growing lie outside this finiteness conclusion.

**Sources cited in the record** · [S325](../sources/s301.md#s325) [S597](../sources/s526.md#s597) [S613](../sources/s601.md#s613) [S769](../sources/s751.md#s769)

[Read the note](../../proofs/OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff) · [Lean (supporting steps)](../../lean/OddMultiplicityHeight.lean) · [Source record (JSON)](../records/finite-heights-with-bounded-odd-multiplicity-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md) — All positive primitive placements and choices of reduced label, including repeated odd labels, arbitrary primes above L of even multiplicity, possible unit projected roots and all locations of 2 and 3. Gives at most 42·4^π(L) fixed signed equations outside the effective height box.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville Theorem 2 for nonzero fixed integral coefficients, proper roots of gcd one and reciprocal sum strictly below one. The proof uses Faltings.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/Bennett-BullAusMS-2021.pdf#page=1>) — The introduction records the unconditional impossibility of a nonzero positive difference x⁴−y⁴=z^n with coprime x,y and n≥2. Here both fourth roots and the third term are nonunit.
- **Reference** · [doi.org](<https://doi.org/10.4064/aa-86-3-193-205>) — Poonen Theorem 2 includes x⁴+y⁴=z³. The paper identifies the classical Lucas case n=4, independent of its general modularity assumption.
- **Reference** · [people.math.wisc.edu](<https://people.math.wisc.edu/~ellenberg/BeElNgdraftFINAL.pdf#page=1>) — Bennett–Ellenberg–Ng Theorem 1, coefficient one at all n≥4, applied to coprime nonzero x,y² in x⁴+(y²)²=z^n. The exceptional solution belongs to coefficient two.
- **Lean · support** · [OddMultiplicityHeight.lean](../../lean/OddMultiplicityHeight.lean) `Beal.OddMultiplicityHeight.odd_coordinate` — Checks the exact square coordinate for every odd label. The same file proves the large-median inequality (median&#95;tail) and uniform projected-signature bound (projected&#95;reciprocals). The rational-point finiteness theorem is a cited input.

Recorded checks from the repository root

```sh
lean lean/OddMultiplicityHeight.lean
```

</details>

**Uses**

- [Can the square branch be ruled out whenever the height is at most the cube of the radical?](squares.md#square-branch-height-exceeds-the-cube-of-the-radical)

**See also**

- [Are there finitely many square-branch heights at each fixed radical quality below six?](squares.md#finite-square-norm-heights-below-radical-quality-six)
- [Can the largest prime of odd multiplicity give a computable height bound in the cubic radical range?](support.md#height-from-the-largest-odd-multiplicity-prime)

<a name="height-from-the-largest-odd-multiplicity-prime"></a>

### Can the largest prime of odd multiplicity give a computable height bound in the cubic radical range?

- **Setting** · Take any primitive positive X+Y=H in three nonunit powers of independently varying reduced exponents, each 4 or an odd prime. R is the product of the distinct primes dividing XYH. All term placements and all prime supports are allowed.
- **Additional condition** · Consider H≤R³. To test a uniform bound, fix an integer L≥5 and allow every equality for which all primes at least five of odd multiplicity in XYH are at most L. Primes of even multiplicity are unrestricted.
- **Input** · At H≤R³ a prime at least five of odd multiplicity in XYH necessarily exists. Denote the largest by P. [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md#the-radical-inequality)

**Unproved target**

There is an algorithm which, given L alone, returns an upper bound for every height H with H≤R³ and P≤L. In particular one may set L=P for any such equality.

**Route considered**

Write the actual terms as (d&#95;i u&#95;i²)^{k&#95;i} with squarefree d&#95;i, taking k&#95;i=2 for a fourth power. The radical estimate gives a height bound if the reciprocal sum is below 2/3. Otherwise two indices are bounded. Project to proper fixed hyperbolic equations and test the denominator support needed to turn finiteness into a height calculation.

**Why it mattered in the search**

An effective bound would allow a finite search for every fixed L, across all reduced exponents and without any restriction on the larger even-multiplicity primes. Qualitative finiteness alone would force P to grow along any sequence of unbounded heights in the range. Neither conclusion on its own excludes an isolated least counterexample or treats H&gt;R³.

**What this argument left unresolved**

The full effective question stays open. The proper-point finiteness theorem supplies no stopping height for the computable list. An effective bound for the eligible points, or another argument using their original powers, would suffice. Odd-multiplicity support controls the twists but leaves even-multiplicity denominator primes above L free.

**Possible sources in related files** · [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S309](../sources/s301.md#s309) [S325](../sources/s301.md#s325) [S326](../sources/s301.md#s326) [S443](../sources/s376.md#s443) [S530](../sources/s526.md#s530) [S597](../sources/s526.md#s597) [S610](../sources/s601.md#s610) [S613](../sources/s601.md#s613) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626) [S645](../sources/s601.md#s645) [S739](../sources/s676.md#s739) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-01.md#height-from-the-largest-prime-of-odd-multiplicity) · [Related note](../../proofs/OddMultiplicityHeight.md) · [Source record (JSON)](../records/height-from-the-largest-odd-multiplicity-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md) — At fixed L all eligible heights form a finite set. On the subrange where a presentation has reciprocal root-index sum below 2/3 the proof gives an explicit height cutoff. In the residual two-cube chart the reduced denominators show where effectiveness is lost.
- **Written argument · support** · [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md) — Excludes the case of an empty odd-multiplicity support above three under H≤R³, at arbitrary height and across all original labels.
- **Written argument · support** · [part-01.md](../../research/catalogue/part-01.md#finite-heights-on-the-square-branch-below-radical-quality-six) — Gives a finite hyperbolic cover with only primes two and three in the squarefree parts, for fixed radical quality below six. Recovering the heights requires more than finiteness.
- **Written argument · support** · [MedianPowerRemainders.md](../../proofs/MedianPowerRemainders.md) — Bounds use the median largest base prime as well as a power remainder. The median can depend on primes of even multiplicity above L.

</details>

**Uses**

- [Can the square branch be ruled out whenever the height is at most the cube of the radical?](squares.md#square-branch-height-exceeds-the-cube-of-the-radical)

**See also**

- [Are there finitely many heights in the cubic radical range for each bound on the primes of odd multiplicity?](support.md#finite-heights-with-bounded-odd-multiplicity-primes)
- [Does a positive reciprocal gap give an effective height bound from the primes of odd multiplicity?](support.md#effective-height-below-two-thirds-for-square-root-indices)
- [Are there finitely many square-branch heights at each fixed radical quality below six?](squares.md#finite-square-norm-heights-below-radical-quality-six)
- [How much of the height can the square or cube remainder of the rough term bound separately?](remainders.md#median-height-from-either-power-remainder)

<a name="two-exponents-from-the-squarefree-part-of-the-product"></a>

### Can the squarefree part of the product bound two of the three exponents at every height?

- **Setting** · Take every primitive positive X+Y=H in three nonunit whole powers with independently reduced exponents (4 or odd primes). For each T write T=d&#95;T x&#95;T² with d&#95;T positive and squarefree. Pairwise coprimality makes D=d&#95;X d&#95;Y d&#95;H the squarefree part of XYH, including D=1.
- **Setting** · Allow every allocation of the primes of D, every prime support in the square factors, all placements and all heights. The claim applies to arbitrary equalities and in particular to a counterexample of least height.
- **Input** · At most one whole term is a fourth power. A bound on two actual labels at fixed D leaves finitely many equations of reciprocal sum at most 11/12 after retaining the square class on the third term. [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff)

**Unproved target**

There is an unconditionally computable function M of the positive squarefree integer D such that every equality in the setting admits a choice of reduced labels on two distinct terms, both at most M(D). The choice of terms and labels may depend on the equality.

**Route considered**

First compare the radical with the median root index on H≤R^K. At arbitrary heights factor the three integral quadratic coordinate forms at the same primitive parameter and determine which prime powers transfer among the six lines. Compute the pole ideals of the six tangent charts. In a chart with bounded denominator primes, apply explicit S-integer estimates to one genuine odd-labelled companion and recover the original height.

**Why it mattered in the search**

For each fixed D this would give finitely many primitive Beal equalities at every height by Darmon–Granville. Every hypothetical counterexample determines a D. A proof would still have to exclude isolated equalities and handle D as it varies.

**What this argument left unresolved**

The unrestricted claim remains open. With no shared prime label ≥5, the total-failure branch of the retained-prime test has an explicit two-label bound at every height. Outside the proved branches and radical ranges, the support in the conic denominators, the moving poles and the unit exponents remain uncontrolled.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-02.md#two-exponents-from-the-squarefree-part-of-the-product) · [Related note](../../proofs/OddMultiplicityHeight.md) · [Lean (supporting steps)](../../lean/ConicPowerFactors.lean) · [Computation (supporting steps)](../../scripts/verify_conic_power_factors.py) · [Source record (JSON)](../records/two-exponents-from-the-squarefree-part-of-the-product.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff) — Once two indices are bounded at fixed squarefree coefficients, the third square class completes a finite collection of fixed hyperbolic equations. The earlier unconditional finiteness at bounded odd-multiplicity primes assumes H≤rad(XYH)³.
- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-radical-range-for-two-bounded-labels) — With unrestricted support, two labels have an effective bound at fixed D on H≤R^K for every fixed K&lt;4, or K&lt;6 in an all-odd presentation. K=7/2 gives median root index below 56 or H&lt;D^28. Fixed-equation height finiteness in the bounded-index branch is qualitative.
- **Written argument · support** · [LeastHeightDescent.md](../../proofs/LeastHeightDescent.md#descent-on-the-conic-of-the-three-square-classes) — Gives a rational conic parametrization and primitive points preserving any fixed congruences while each term acquires a prime of multiplicity two. A smaller conic point need not retain the three powers.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Theorem 2 establishes finiteness for fixed signed coefficients and a fixed exponent triple with reciprocal sum below one.
- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md) — Proves effective height at fixed D with one bounded denominator support, including a split family permitting a prime of arbitrary size. Gives the exact pole cost and the generic obstruction to transferring a unique prime index to a third linear factor.
- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#which-exponents-the-linear-relations-transfer) — At fixed soluble D, CRT can put large poles on all six charts while all whole powers fail. A separate CRT construction retains exact addition, primitivity and two genuine whole powers of independent labels, places large poles on all six charts, and certifies valuation one on the third term. Its D may vary.
- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#which-exponents-the-linear-relations-transfer) — At D=2, (k−1)²+(8u²)^p=(k+1)² with k=2^(3p−2)u^(2p) gives all odd primes p. One can prescribe any divisor of u and ensure that both odd terms have maximal exponent two, by making k&gt;9 a proper power and applying Mihăilescu. This positive primitive control lacks both required companion powers.
- **Lean · support** · [ConicPowerFactors.lean](../../lean/ConicPowerFactors.lean) `Beal.ConicPowerFactors.power_at_one` — The exact first-order expansion for every nonnegative exponent used in the two-whole-power CRT construction. The file also checks the neighboring-square identity.
- **Computation · support** · [verify_conic_power_factors.py](../../scripts/verify_conic_power_factors.py) — Checks exact cube and square identities, primitivity, the prescribed divisor of u and failure of every proper power on the two odd square roots with PARI ispower. The all-p statement uses the written argument.
  - The D=2 neighboring-square control with p=3, M=15, h=5 and least nonnegative t solving 7+6t≡0 mod 5.
- **Written argument · support** · [DisjointWitnessFailure.md](../../proofs/DisjointWitnessFailure.md) — Without a shared prime label ≥5, total failure at every retained odd prime yields an explicit two-label bound at fixed D at all heights. The proof needs full multiplicity divisibility outside the characteristic, beyond the condition that each label merely divides a companion.

Recorded checks from the repository root

```sh
lean lean/ConicPowerFactors.lean
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_conic_power_factors.py
```

</details>

**Extends**

- [Are there finitely many heights in the cubic radical range for each bound on the primes of odd multiplicity?](support.md#finite-heights-with-bounded-odd-multiplicity-primes)

**See also**

- [Does minimising height within the three square classes preserve the three powers?](strategy.md#the-smallest-sum-in-the-three-square-classes)
- [Do the squarefree parts of the two summands bound the exponent on an odd right base?](squares.md#right-exponent-from-two-squarefree-summand-parts)
- [Is there an effective upper bound on the prime exponent of the complementary cubic power?](squares.md#uniform-exponent-bound-for-the-complementary-cubic-power)
- [How far does the radical inequality bound two whole labels at fixed squarefree product?](covers.md#two-bounded-labels-below-the-square-class-radical-threshold)
- [Does bounded prime support in one of the six conic charts bound the height at fixed squarefree product?](covers.md#height-from-one-conic-denominator-at-fixed-squarefree-product)
- [Which ratios of linear forms become prime powers after extracting all six labelled conic factors?](covers.md#power-ratios-of-lines-on-the-six-factor-conic-cover)

<a name="height-from-a-sparse-summand-at-odd-prime-power-height"></a>

### When does one unbounded prime on a summand give an effective cutoff at odd prime-power height?

- **Setting** · Take a primitive positive X+Y=H in three nonunit powers. Write X=A^r=Fx² and Y=Z^s=Gy² with signed-coordinate squares and positive squarefree F,G, and J=sf(H), D=FGJ. The labels r,s can independently be 4 or any odd prime, including the same label. Primitivity makes the squarefree parts pairwise coprime.
- **Additional condition** · The designated term X is a summand, of either parity. Fix squarefree D≥1 and B≥1 and allow at most one distinct prime q&gt;B outside 2D on X. All prime multiplicities and the supports of Y and H are unrestricted. The height has an actual presentation H=C^p with C odd, p≥5 prime.
- **Additional condition** · Assume this class is principal. With K₀=max(30,B,2D,max&#95;{m|D} h(Q(√(−m)))), require at least one of p≤K₀, p∤Y, or C being a whole nonunit power of exponent at least three. For p&gt;K₀ the principal-class assumption follows automatically.
- **Input** · In K=Q(√(−FG)), the oriented ideal class &#91;𝔞𝔧&#93; of Fx+y√(−FG) is killed by p. If principal, there is an integral common generator with C=L+M, L=Ff², M=Gg², X=L V&#95;p², Y=M U&#95;p² and the exact power conditions including the p² corrections. [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#a-common-integral-generator)

**Conclusion under these assumptions**

Under these hypotheses a computable G&#95;sum(D,B) bounds H, uniformly in q,C and all three labels. For p&gt;K₀, X has a unique prime q&gt;K₀, p∤X, L is supported below the cutoff, and |V&#95;p|=q^(h r/gcd(r,2)) for h≥1. These latter conclusions from sparsity hold even if p|Y.

**Argument**

At unbounded p a primitive divisor of the complementary Lehmer number has order 2p for the norm-one ratio, spending the sole moving prime on that factor and leaving its rational prefactor smooth. At bounded p the alternative is a primitive S-unit value of a binary form with p−1 distinct zeros, giving an effective three-root unit equation. Use the smooth coordinate in a quadratic with an S-unit multiplier and true power value. Bound C, then bound H by a second such quadratic on the original equality. The s=4, unit-root and ramified cases are included.

**Why it mattered in the search**

For large prime labels at odd height, each summand whose opposite summand is prime to the height label must acquire two distinct large primes outside 2D along any fixed-D sequence with height tending to infinity. The result bounds a family at every height while allowing isolated equalities below the bound.

**What this argument left unresolved**

For a large corrected p on Y with C having no further power of exponent at least three, a global use of both exact cofactor powers or a different estimate is needed. Sparse heights, even heights and cases outside the principal prime-height range remain under the broader question, beyond earlier split or smooth-term results.

**Sources cited in the record** · [S206](../sources/s151.md#s206) [S313](../sources/s301.md#s313) [S342](../sources/s301.md#s342)

[Read the note](../../proofs/OnePrimeOnASummand.md#an-effective-bound-at-odd-height) · [Lean (supporting steps)](../../lean/OnePrimeOnASummand.lean) · [Computation (supporting steps)](../../scripts/verify_complementary_lehmer.py) · [Source record (JSON)](../records/height-from-a-sparse-summand-at-odd-prime-power-height.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OnePrimeOnASummand.md](../../proofs/OnePrimeOnASummand.md#an-effective-bound-at-odd-height) — Gives the terminating height construction both above and below the class-number and primitive-divisor cutoff, under the stated class hypothesis. Bounds the original height for unbounded p. Enumerating allocations and the bounded forms uses only D,B.
- **Written argument · support** · [OnePrimeOnASummand.md](../../proofs/OnePrimeOnASummand.md#the-remaining-correction) — The p² correction at p|Y leaves a valuation −2 modulo s in the fixed-S chart. For sparse H the two conjugates separate q but both Lehmer factors are q-units.
- **Lean · support** · [OnePrimeOnASummand.lean](../../lean/OnePrimeOnASummand.lean) `Beal.OnePrimeOnASummand.corrected_quadratic` — Checks the normalized quadratic after clearing its denominator. The same file proves three&#95;root&#95;relation for the unit equation and correction&#95;survives for every integer label at least three. Effectivity, primitivity and order selection are in the written proof.
- **Computation · support** · [verify_complementary_lehmer.py](../../scripts/verify_complementary_lehmer.py) — Checks the first norm’s single large real-coordinate prime 7974687379 and its order. At the second norm the corrected prefactor is 31⁴ and the normalized quadratic has depth two at 31. A residue of 3 modulo 16 excludes the required cofactor square. Both summands have maximal exponent two in both controls. The second control assumes only a smooth prefactor.
  - The primitive norms of (2+i)^31 and (22+31i)^31. In the latter case F=G=1, C=5·17² and B=11.
- **Reference** · [doi.org](<https://doi.org/10.1515/crll.2001.080>) — Bilu–Hanrot–Voutier guarantees a primitive divisor of the actual nondegenerate Lehmer sequence at index p&gt;30.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=4>) — Bérczes et al., Theorems 2.1(ii) and 2.2. The multiplier has S-norm one and the latter theorem is invoked only on a nonunit base. For a unit base (2.9) applies at exponent three.
- **Reference** · [doi.org](<https://doi.org/10.5486/PMD.2019.8557>) — Győry, Theorem 1 bounds the heights of the two units adding to one in each bounded-index splitting field with a fixed finite set of places.

Recorded checks from the repository root

```sh
lean lean/OnePrimeOnASummand.lean
python3 -I -B scripts/verify_complementary_lehmer.py
```

</details>

**Uses**

- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)
- [Does bounded prime support in one of the six conic charts bound the height at fixed squarefree product?](covers.md#height-from-one-conic-denominator-at-fixed-squarefree-product)

**Extends**

- [Can one term have a prime of unrestricted size and still give a height bound?](covers.md#height-with-one-unrestricted-prime-on-a-term)

<a name="large-primes-on-each-summand-from-divisors-of-an-odd-height-index"></a>

### How many distinct large summand primes follow from the divisors of an actual odd height index?

- **Setting** · Take a primitive positive Fx²+Gy²=C^n, with F,G the squarefree parts of the nonzero summands, C&gt;1 odd and D the squarefree part of the three-term product. The base and its exponent are from this same height. The count requires only the two square coordinates, so it applies to any genuine whole powers there.
- **Additional condition** · Assume gcd(n,6h(Q(√(−FG))))=1, and let B≥1 be arbitrary. All prime divisors and multiplicities may vary.
- **Input** · For every index m&gt;30 both nondegenerate Lehmer pairs with coprime squared sum and product have primitive divisors. [doi.org](<https://doi.org/10.1515/crll.2001.080>)

**Conclusion under these assumptions**

Each summand has at least #{m|n : m&gt;30 and 2m−1&gt;B} distinct primes ℓ&gt;B outside 2D. In particular, any upper limit on their number at one summand restricts how many such divisors the height index can have.

**Argument**

Extract one integral generator at the whole index n using the class-number, unit and dyadic conditions. Apply the primitive divisor theorem there at the odd divisors m of n. The norm-one residue orders are m and 2m on the two sides, and the sign persists on passing to the odd multiple n. Distinct indices on one summand have distinct orders.

**Why it mattered in the search**

This extends the forced-prime step to more than one exceptional prime on a summand when the actual height index has several eligible divisors. An arbitrarily large single prime index contributes just one by this count.

**What this argument left unresolved**

For a single large prime height label this count leaves the one-prime case possible. It neither bounds first valuations nor supplies an extra divisor of the actual height index.

**Sources cited in the record** · [S313](../sources/s301.md#s313)

[Read the note](../../proofs/OnePrimeOnASummand.md#several-divisors-of-the-height-index) · [Lean (supporting steps)](../../lean/OnePrimeOnASummand.lean) · [Source record (JSON)](../records/large-primes-on-each-summand-from-divisors-of-an-odd-height-index.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OnePrimeOnASummand.md](../../proofs/OnePrimeOnASummand.md#several-divisors-of-the-height-index) — Establishes principality and the integral generator simultaneously over all these indices. Excludes 2, all discriminant primes and all primes of C from the primitive divisors and proves the lower bounds, distinctness and persistence on the actual summand.
- **Lean · support** · [OnePrimeOnASummand.lean](../../lean/OnePrimeOnASummand.lean) `Beal.OnePrimeOnASummand.odd_multiple_preserves_sign` — In a commutative ring, if (t^m)²=1 then t^(m(2k+1))=t^m for every k. The existence of first primes and their exact multiplicative orders use the written proof.

Recorded checks from the repository root

```sh
lean lean/OnePrimeOnASummand.lean
```

</details>

**Extends**

- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)

**See also**

- [Can one term have a prime of unrestricted size and still give a height bound?](covers.md#height-with-one-unrestricted-prime-on-a-term)
- [When does one unbounded prime on a summand give an effective cutoff at odd prime-power height?](support.md#height-from-a-sparse-summand-at-odd-prime-power-height)

<a name="two-exponents-when-every-large-label-divides-a-companion"></a>

### Does the squarefree part bound two exponents when every large exponent divides another term?

- **Setting** · Take every positive primitive equality X+Y=H of three nonunit powers with independently reduced exponents, each 4 or an odd prime. Set D to the positive squarefree part of XYH. There is no restriction on the prime divisors, parity or height. A hypothetical least-height counterexample is one of the inputs.
- **Setting** · Let L(D)=K₀(D,1), the maximum of 30, 2D and the class numbers of the imaginary quadratic fields Q(√−m) for positive m dividing D.
- **Additional condition** · For every term and every actual prime exponent p&gt;L(D) on that term, p divides a different term. If p is available on two terms the condition applies to each occurrence. This is one side of a dichotomy whose other side is the existence of a large label avoiding both companions.
- **Input** · Two bounded actual labels on distinct terms give finitely many heights at fixed D, by projection to finitely many signed hyperbolic equations. [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff)

**Unproved target**

There is a computable function M(D), independent of all prime supports, such that every equality on the indicated divisibility branch admits two distinct terms with actual reduced labels both at most M(D). The terms and labels may be chosen after the entire equality is known.

**Route considered**

Use all actual exponents on each term and lift the signed addition to the exact depth at each prime. Factor the even term as the norm of a half-integral quadratic element, or as coprime rational halves, and specialize at its own exponent primes. At odd prime-power height compare both signed Lehmer factor tests at incoming summand labels. Test the depth conditions jointly on primitive Gaussian norms, with a second globalization preserving the two summand powers.

**Why it mattered in the search**

Success would reduce unrestricted inputs to finitely many heights per D on this branch or an actual large prime exponent dividing neither companion. At an odd height the latter choice supplies the known quadratic descent without either p² correction. It does not put a bound on the prime support of a summand, force a generator in a real quadratic field, or guarantee another higher power on the smaller height. Excluding individual equalities remains necessary.

**What this argument left unresolved**

The stronger disjoint-label case with total failure at every retained odd prime has a bound at every height. Divisibility of the companion alone leaves its other odd multiplicities free. The fixed-element Wieferich congruence has no effective prime bound, a free norm-one unit occurs in a real field, and the fixed-D local controls leave the two global summand powers unproved. A bound on the remaining genuine equalities beyond the known ranges is open.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S206](../sources/s151.md#s206) [S263](../sources/s226.md#s263) [S313](../sources/s301.md#s313) [S316](../sources/s301.md#s316) [S317](../sources/s301.md#s317) [S325](../sources/s301.md#s325) [S332](../sources/s301.md#s332) [S574](../sources/s526.md#s574) [S597](../sources/s526.md#s597) [S613](../sources/s601.md#s613) [S626](../sources/s601.md#s626) [S688](../sources/s676.md#s688) [S725](../sources/s676.md#s725) [S767](../sources/s751.md#s767) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-02.md#when-every-large-exponent-divides-another-term) · [Related note](../../proofs/OnePrimeOnASummand.md) · [Source record (JSON)](../records/two-exponents-when-every-large-label-divides-a-companion.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [OnePrimeOnASummand.md](../../proofs/OnePrimeOnASummand.md#the-remaining-correction) — In the particular odd-height norm, a prime on the opposite summand causes valuation −2 modulo that summand's label. This identifies the multiplier that motivates checking other designations.
- **Written argument · support** · [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#the-exact-power-test) — In the principal odd-height norm, the two p² corrections occur exactly on the sides divisible by p. The smaller norm keeps two power labels when p divides neither summand.
- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-radical-range-for-two-bounded-labels) — Two labels already have an effective bound on H≤R^K for fixed K&lt;4, or K&lt;6 in an all-odd presentation. These estimates do not require the cross-divisibilities.
- **Written argument · support** · [CompanionExponentDivisors.md](../../proofs/CompanionExponentDivisors.md) — The even height and split even summand give coefficient-only depth tests; the nonsplit difference retains one common unit exponent. At odd height two large incoming labels obey simultaneous Fermat quotient conditions. A term carrying only small labels still allows the other two labels to divide it, each other, or form a chain. All conclusions on equalities concern the very same primitive integers.
- **Written argument · support** · [CompanionCarrierControls.md](../../proofs/CompanionCarrierControls.md) — Primitive exact sums can pass all three local power tests and realize every permitted placement of the incident primes at fixed D=17 with a genuine global height power. In these controls the summand exponents are two. Alternatively both summand powers can be imposed globally while a fresh height prime defeats the global target and changes D.
- **Written argument · support** · [DisjointWitnessFailure.md](../../proofs/DisjointWitnessFailure.md) — Without a shared prime label ≥5, total failure at every retained odd prime yields an explicit two-label bound at fixed D at all heights. The proof needs full multiplicity divisibility outside the characteristic, beyond the condition that each label merely divides a companion.

</details>

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [When does one unbounded prime on a summand give an effective cutoff at odd prime-power height?](support.md#height-from-a-sparse-summand-at-odd-prime-power-height)
- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)
- [Can choosing among the three exponent primes always produce an unramified product for a primitive equality?](strategy.md#three-designated-exponents)

<a name="both-outside-exponents-must-divide-the-even-base"></a>

### When are both outside primes forced into an even base of common odd multiplicity?

- **Setting** · Fix distinct primes d,e≥7 in a primitive signed a^d+c^e=B^p.
- **Additional condition** · Require |B|=2^kL^m with odd square-free L, gcd(m,2de)=1 and p above the computable P(d,e).

**Conclusion under these assumptions**

Both d and e divide B. The conclusion is independent of the number and size of its odd prime divisors.

**Argument**

At an outside prime missing from the middle base compare potentially good reduction and Frobenius eigenvalue bounds against the required residual character.

**Why it mattered in the search**

For the stated multiplicities this gives an effective cutoff whenever either outside prime is absent.

**What this argument left unresolved**

The middle exponent need not be forced into B by this theorem. The branch where all three divide B and the bounded p still require work.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S043](../sources/s001.md#s043) [S103](../sources/s076.md#s103) [S146](../sources/s076.md#s146) [S249](../sources/s226.md#s249) [S282](../sources/s226.md#s282) [S733](../sources/s676.md#s733) [S769](../sources/s751.md#s769) [S771](../sources/s751.md#s771) [S798](../sources/s751.md#s798) [S830](../sources/s826.md#s830)

[Catalogue entry](../../research/catalogue/part-10.md#both-outside-exponents-must-divide-the-even-base) · [Related note](../../proofs/OutsidePowerPrimes.md) · [Source record (JSON)](../records/both-outside-exponents-must-divide-the-even-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OutsidePowerPrimes.md](../../proofs/OutsidePowerPrimes.md) — Both d and e divide B. The conclusion is independent of the number and size of its odd prime divisors.

</details>

<a name="both-outside-primes-divide-the-even-base-at-large-exponents"></a>

### Must both outside primes divide the even base when its exponent grows?

- **Setting** · Fix distinct primes d,e≥7 on the odd terms of a primitive signed equality with even base B&gt;1. Let p vary through the prime exponents.

**Conclusion under these assumptions**

For p above an ineffective bound depending on d,e, de divides B without any restriction on its prime multiplicities. Only finitely many equalities for the pair miss either divisor.

**Argument**

Use the two fixed-reference marked-line covers and large-p residual comparison, then apply fixed-signature finiteness at bounded p.

**Why it mattered in the search**

The original equation eventually supplies the two divisors needed by more specialized arguments.

**What this argument left unresolved**

Neither a uniform cutoff over d,e nor an exclusion when both divide B is obtained.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S043](../sources/s001.md#s043) [S103](../sources/s076.md#s103) [S146](../sources/s076.md#s146) [S249](../sources/s226.md#s249) [S282](../sources/s226.md#s282) [S733](../sources/s676.md#s733) [S769](../sources/s751.md#s769) [S771](../sources/s751.md#s771) [S798](../sources/s751.md#s798) [S830](../sources/s826.md#s830)

[Catalogue entry](../../research/catalogue/part-08.md#both-outside-primes-divide-the-even-base-at-large-exponents) · [Related note](../../proofs/OutsidePowerPrimes.md) · [Source record (JSON)](../records/both-outside-primes-divide-the-even-base-at-large-exponents.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OutsidePowerPrimes.md](../../proofs/OutsidePowerPrimes.md#arbitrary-multiplicities-in-the-even-base) — For p above an ineffective bound depending on d,e, de divides B without any restriction on its prime multiplicities. Only finitely many equalities for the pair miss either divisor.

</details>

<a name="three-exponents-divide-even-base-in-density-one-progressions"></a>

### In which prime progressions does a large exponent also have to divide the even base?

- **Setting** · Fix distinct primes d,e≥7, set N=de, M=lcm((d−1)/2,(e−1)/2) and K=Q(ζ&#95;d)⁺Q(ζ&#95;e)⁺. Let a^d+c^e=B^p be primitive and signed, with |B|=2^k L^m, k,m≥1, L odd squarefree, gcd(m,2de)=1 and p&gt;P(d,e) prime.
- **Additional condition** · Fix an invertible residue class modulo lcm(N,2M) with residue degree f&#95;p in K equal to 1 or 2 and p^(f&#95;p)≡−1 modulo N.

**Conclusion under these assumptions**

Within each such progression, p that can occur with p not dividing B have relative natural density zero. Thus dep divides B for a relative density-one set in that progression.

**Argument**

Apply both orientations to the finite list of roots of unity that can be parameters at p. Use the fixed good fibres and Chebotarev to bound the exceptional primes.

**Why it mattered in the search**

An exclusion of dep dividing B in this family would exclude those exponents under the stated hypotheses.

**What this argument left unresolved**

The three divisibilities remain compatible with several necessary tests. Other progressions, the density-zero exceptions, other multiplicities and other signatures still require control.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S043](../sources/s001.md#s043) [S103](../sources/s076.md#s103) [S146](../sources/s076.md#s146) [S249](../sources/s226.md#s249) [S282](../sources/s226.md#s282) [S733](../sources/s676.md#s733) [S769](../sources/s751.md#s769) [S771](../sources/s751.md#s771) [S798](../sources/s751.md#s798) [S830](../sources/s826.md#s830)

[Catalogue entry](../../research/catalogue/part-10.md#both-outside-exponents-must-divide-the-even-base) · [Related note](../../proofs/OutsidePowerPrimes.md) · [Source record (JSON)](../records/three-exponents-divide-even-base-in-density-one-progressions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OutsidePowerPrimes.md](../../proofs/OutsidePowerPrimes.md#a-fixed-good-fibre-when-the-exponent-is-absent-from-the-even-base) — Proves the relative density bound in the specified degree-one and degree-two progressions, using the finite-field test and the earlier divisibility of B by both outside exponents.

</details>

**Uses**

- [When are both outside primes forced into an even base of common odd multiplicity?](support.md#both-outside-exponents-must-divide-the-even-base)

<a name="height-from-a-power-s-unit-equation"></a>

### Can a power S-unit equation bound the height as the base primes vary?

- **Setting** · Take a least-height positive primitive equality A^r+B^s=C^u=H with each label either 4 or an odd prime and with arbitrary base primes and multiplicities. Put R=rad(ABC).
- **Input** · Győry and Le Fourn bound solutions of x^n+y=1 in S-units under the field and support hypotheses of their theorem. [doi.org](<https://doi.org/10.4064/aa230530-24-8>)

**Proposed statement left undecided**

For each such equality outside the three exceptional sets in the reciprocal partition, some ordering and an original exponent n on the numerator give x^n+y=1 for which the published height estimate implies H≤K R^(3/2), with a single effective K independent of the equality. Here x is an n-th root of the chosen signed ratio and the other signed ratio is y.

**What was tried**

For the admissible signed normalizations determine the root field, its archimedean places, the prime ideals above the support of the ratios and the Galois orbits of the roots of unity. Check the small-support height bound and the dependence of the general estimate on the ordered prime norms and the S-regulator. Compare with the exact height of the same ratios and the known finite search for two specified prime supports.

**Why it mattered in the search**

On the proved complement this would bound H by K^104. Any finite range beyond the published search and the three exceptional sets would still require separate treatment. An effective slope below 105/71 on all signatures would give a finite search on the full domain.

**What this argument left unresolved**

The tested comparison supplies no uniform slope. Its full regulator is already too large in the balanced squarefree test, and the coauthor's statement leaves the field-dependent prefactor symbolic. Bounded Q was already effectively covered by the two-support theorem. An independent effective upper bound for unrestricted Q remains open. No new equality was excluded.

**Sources cited in the record** · [S329](../sources/s301.md#s329) [S564](../sources/s526.md#s564)

[Read the note](../../proofs/PowerSUnitHeight.md#comparison-with-the-height-estimates) · [Source record (JSON)](../records/height-from-a-power-s-unit-equation.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Reference** · [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-independent-height-estimate) — The radical margin on the complement gives the target slope and the conditional finite cutoff.
- **Reference** · [ExponentGap.md](../../proofs/ExponentGap.md#using-the-primes-of-the-other-summands) — A previously established superelliptic argument gives an effective search when the primes of two bases belong to specified finite sets.
- **Written argument · support** · [PowerSUnitHeight.md](../../proofs/PowerSUnitHeight.md) — Every minimal root field misses the strict place-count condition. On the same balanced squarefree equality the normalized logarithmic height is at most log R+(log 3)/n, while the regulator is at least a positive absolute constant times (log Q)log R for the second-largest rational support prime Q.
- **Reference** · [ntrg.math.unideb.hu](<https://ntrg.math.unideb.hu/SLF2022Talk.pdf#page=14>) — The coauthor states the normalized power height, ordered prime norm, regulator dependence and strict small-support alternative. The numerical constant in the final 2024 article was not independently verified.

</details>

**Uses**

- [Which reduced signatures can escape the radical margin 1/156?](witness.md#reciprocal-radical-partition)

**See also**

- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](strategy.md#height-bound-for-three-exact-powers)

<a name="power-s-unit-place-and-regulator-bounds"></a>

### How many places and how large a regulator does each signed power S-unit normalization force?

- **Setting** · Let A^r+B^s=C^u=H be primitive and positive, with exponents independently 4 or odd primes. Put R=rad(ABC) and let Q be its second-largest rational prime. Primitivity and the consecutive-power theorem give three disjoint nonempty supports.
- **Setting** · Permute the terms of A^r+B^s-C^u=0, keeping their signs. Divide by the negative of any term to obtain U+y=1 and take any root x of x^n=U for the numerator's original exponent n. In K=Q(x), take the minimal S containing all infinite places for which x,y are both S-units.

**Conclusion under these assumptions**

For every such choice, |S| is at least the number of K-orbits on {0,infinity} union the n-th roots of unity. The S-regulator is at least ((log 2)^4/20)(log Q)log R. The normalized height is exactly (log H)/n. If the numerator is at least H/3 in absolute value and its base is squarefree, it is at most log R+(log 3)/n.

**Argument**

Determine the root fields of the signed binomials and their archimedean places. When extra roots of unity are present, factor the original companion to force split primes. Count norm-two primes via local degree and separable reduction. Apply Győry (5.11) to the minimal support and compare the product of prime logarithms with its second-largest factor and log R.

**Why it mattered in the search**

All signed orderings miss the strict small-support criterion. On balanced squarefree candidates the full regulator cost exceeds the normalized height once Q is sufficiently large, before the ordered-prime and field factors are used. This tests an input to the proposed height comparison without assuming an unbounded sequence of solutions exists.

**What this argument left unresolved**

The independent uniform upper bound for H and the resulting finite checks remain open. The argument about the full regulator does not bound all possible smaller multiplicative subgroups.

**Sources cited in the record** · [S342](../sources/s301.md#s342)

[Read the note](../../proofs/PowerSUnitHeight.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_power_s_unit.gp) · [Source record (JSON)](../records/power-s-unit-place-and-regulator-bounds.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PowerSUnitHeight.md](../../proofs/PowerSUnitHeight.md) — All signed permutations, every actual root field, all reduced signatures and all multiplicities. Only the final same-height comparison uses squarefreeness of the numerator and its H/3 size.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.power_sunit_product_card` — The product of m real numbers at least 5/4 is at least 1+m/4. This is the support-cardinality estimate in the regulator proof.
- **Computation · support** · [verify_power_s_unit.gp](../../scripts/verify_power_s_unit.gp) — PARI/GP 2.15.4 verifies all place, orbit and norm-two inequalities on the fixtures and three exact splitting counts. These primitive additive controls test only the number-field computations.
  - The twelve explicit (n,a,D,sign) controls in check&#95;all, over all eighteen irreducible factors of their signed root polynomials, including the dyadic split at 81/49 and the Gaussian factorization at -81/64.
- **Reference** · [doi.org](<https://doi.org/10.5486/PMD.2019.8557>) — Győry, Lemma 1 and (5.11), bound the product of finite prime logarithms by five times the S-regulator in the normalization used.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
gp -q -f scripts/verify_power_s_unit.gp
```

</details>

**Extends**

- [Can a power S-unit equation bound the height as the base primes vary?](support.md#height-from-a-power-s-unit-equation)

<a name="several-exceptional-primes-in-the-first-base"></a>

### Can several retained odd primes exclude all choices of their nonzero multiplicities?

- **Setting** · Fix p≥5 prime, m≥2 and a dyadic right side 2^n.
- **Additional condition** · Use one of the constructed m-element sets Q and A=a^p times the product of q^{e&#95;q} over Q, with p dividing none of r e&#95;q.

**Conclusion under these assumptions**

Infinitely many Q force p² to divide n and 2^{p−1}≡1 modulo p² in every primitive A^r+B^p=2^n of this shape, simultaneously for every allowed multiplicity.

**Argument**

Allocate the retained primes among the cyclotomic factors and combine their residue conditions around a cycle.

**Why it mattered in the search**

Every such base pattern is excluded at all heights for any base-two non-Wieferich p.

**What this argument left unresolved**

The exceptional support is prescribed. At Wieferich primes local lifts can survive, while the global cofactor condition remains.

**Possible sources in related files** · [S719](../sources/s676.md#s719) [S725](../sources/s676.md#s725) [S728](../sources/s676.md#s728) [S776](../sources/s751.md#s776) [S818](../sources/s751.md#s818)

[Catalogue entry](../../research/catalogue/part-09.md#several-exceptional-primes-in-the-first-base) · [Related note](../../proofs/RetainedPrimeAllocations.md) · [Source record (JSON)](../records/several-exceptional-primes-in-the-first-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RetainedPrimeAllocations.md](../../proofs/RetainedPrimeAllocations.md) — Infinitely many Q force p² to divide n and 2^{p−1}≡1 modulo p² in every primitive A^r+B^p=2^n of this shape, simultaneously for every allowed multiplicity.

</details>

<a name="companion-exponent-from-a-retained-prime"></a>

### Can a retained prime bound the exponent of the term it divides?

- **Setting** · Take any primitive positive equality X+Y=H of three nonunit powers, in any placement, with reduced exponents 4 or odd primes. For any actual prime exponent p≥5 on one whole term, retain the odd primes ℓ≠p with p∤v&#95;ℓ(XYH). Each lies on exactly one companion.
- **Additional condition** · Consider a choice with a retained prime ℓ. Let L≥3 bound all retained primes for this p. One may take their actual maximum. Write the companion containing ℓ as z^r for any of its reduced labels r. No particular ℓ, third label, squarefree part or denominator support is imposed.
- **Input** · The third term is a y^p with a positive pth-power-free coefficient a supported on p and the primes at most L. The designated term is x^p. Primitivity gives ℓ∤2paxy, while ℓ divides z and r divides v&#95;ℓ(XYH). [RetainedPrimeHeight.md](../../proofs/RetainedPrimeHeight.md#the-primitive-coordinates)

**Conclusion under these assumptions**

There is a terminating algorithm returning B(p,L) such that every such r on each companion carrying a retained prime satisfies r≤B(p,L).

**Argument**

Make one weight-two comparison at r over K=Q(ζ&#95;p)⁺. For a&gt;1 use the rationally twisted Dickson model. The retained prime gives Legendre residual irreducibility at p. A coefficient prime, even 2 or p, forces potentially good reduction via the Newton polygon, two-torsion and the period lattice, giving effective irreducibility at r. At the moving target primes the node lengths are multiples of r. For a=1 use the cyclotomic elliptic curve through a factor vanishing over the chosen ℓ. In both cases lower away from ℓ and bound r by the norm of a nonzero trace difference in the bounded Hilbert space.

**Why it mattered in the search**

The equation supplies a second bounded exponent in terms of p and the largest retained prime, on each companion containing such a prime. For fixed p, unbounded reduced labels on those terms would require unbounded largest retained primes. No new prime on the designated base is assumed or deduced.

**What this argument left unresolved**

A designation with no retained prime gives no trace here. Neither p nor the maximum retained prime is bounded absolutely. Even fixing both does not turn the known finiteness of heights into an effective height bound by this argument. A forbidden divisor on the designated base and Beal remain open.

**Sources cited in the record** · [S138](../sources/s076.md#s138) [S183](../sources/s151.md#s183) [S194](../sources/s151.md#s194)

[Catalogue entry](../../research/catalogue/part-03.md#companion-exponent-from-a-retained-prime) · [Related note](../../proofs/RetainedPrimeHeight.md) · [Lean (supporting steps)](../../lean/CompanionExponent.lean) · [Source record (JSON)](../records/companion-exponent-from-a-retained-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [RetainedPrimeHeight.md](../../proofs/RetainedPrimeHeight.md#the-primitive-coordinates) — The coefficient and valuation identities hold for all placements. They supply the signed form and its bounded coefficient. They do not supply a modular comparison at r.
- **Written argument · support** · [RetainedPrimeHeight.md](../../proofs/RetainedPrimeHeight.md#three-large-denominators-in-one-congruence-control) — With sole retained prime 3, the exponent on its term can grow at fixed p through any prescribed finite addition test. The integer defect is positive, so this does not refute the claim for exact equalities.
- **Written argument · claim** · [CompanionExponent.md](../../proofs/CompanionExponent.md) — All label choices and signed placements in the claim, including ℓ=3, shared labels, primes common to a,y and r dividing a base. Constructs B(p,L) from the irreducibility bounds, narrow ray class numbers and dimensions of Hilbert cusp form spaces. The third exponent is unused once its signed term is written as a y^p. No condition on the squarefree part, height or other base primes.
- **Written argument · support** · [CompanionExponent.md](../../proofs/CompanionExponent.md#potentially-good-reduction-at-a-bounded-place) — For a&gt;1, the Newton denominator at every prime of a forces a single orbit on the finite branch points. The resulting absence of fixed two-torsion contradicts positive potential toric rank. This includes the two exceptional residue characteristics 2 and p.
- **Written argument · support** · [CompanionExponent.md](../../proofs/CompanionExponent.md#unit-coefficient) — For a=1, choose the actual vanishing cyclotomic factor at the supplied place above ℓ, including the index-zero factor. Elliptic modularity and effective irreducibility over the real cyclotomic field give the same lowering hypotheses.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2205.15861v5#page=18>) — BCDF Theorem 2.38, equation (4.2) with its generic specialization argument, and Theorem 2.8 supply the real multiplication, Legendre congruence and determinant. No assumption that a has a rational pth root.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1308.3864#page=5>) — Baker–Rabinoff Theorem 2.9 and §4.1 identify the period pairing with the integral cycle length pairing and give the split semistable uniformization. The node lengths and local two-torsion obstruction are proved in the note.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1910.12303v2#page=11>) — Baldi–Grossi Proposition 3.2.3 and Theorem 3.2.4 give the wild conductor bound and the weight and level statement for modular residual representations under the specified local and irreducibility conditions.
- **Lean · support** · [CompanionExponent.lean](../../lean/CompanionExponent.lean) `Beal.CompanionExponent.dickson_sum` — The Dickson substitution from the recurrence, in all degrees.
- **Lean · support** · [CompanionExponent.lean](../../lean/CompanionExponent.lean) `Beal.CompanionExponent.twist_coefficients` — Both coefficient identities of the rational twist for signed nonzero roots with nonzero sum, in odd degree 2g+1.
- **Lean · support** · [CompanionExponent.lean](../../lean/CompanionExponent.lean) `Beal.CompanionExponent.critical_product` — The integral product (4) controlling the two critical values, in all odd degrees.
- **Lean · support** · [CompanionExponent.lean](../../lean/CompanionExponent.lean) `Beal.CompanionExponent.newton_strict` — The strict inequality putting every intermediate coefficient above the Newton side.
- **Lean · support** · [CompanionExponent.lean](../../lean/CompanionExponent.lean) `Beal.CompanionExponent.newton_denominator` — The numerator of the slope after ramification is prime to p for positive g,e,m below p.
- **Lean · support** · [CompanionExponent.lean](../../lean/CompanionExponent.lean) `Beal.CompanionExponent.fixed_even_subset` — An invariant even subset of a single odd orbit is empty, given the orbit implication. The two-torsion description is written.
- **Lean · support** · [CompanionExponent.lean](../../lean/CompanionExponent.lean) `Beal.CompanionExponent.elliptic_relation` — The three signed elliptic factors sum to zero for every choice of the parameters.
- **Lean · support** · [CompanionExponent.lean](../../lean/CompanionExponent.lean) `Beal.CompanionExponent.trace_gap` — The real Hasse interval for norm greater than one omits both signed multiplicative traces.

Recorded checks from the repository root

```sh
lake env lean lean/CompanionExponent.lean
```

</details>

**See also**

- [Can the exponent and the largest retained prime give a computable height bound?](support.md#effective-height-with-bounded-retained-primes)
- [Can three genuine powers with bounded retained primes pass simultaneous addition congruences with large primes in every denominator?](support.md#three-large-denominators-with-bounded-retained-primes)
- [Does every primitive equality supply a retained prime or two bounded exponents?](witness.md#two-bounded-exponents-after-total-witness-failure)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)
- [Which prime divisors can disappear from the rational comparison at a large common exponent?](modular.md#omitted-primes-in-a-bounded-conductor-frey-comparison)

<a name="effective-height-with-bounded-retained-primes"></a>

### Can the exponent and the largest retained prime give a computable height bound?

- **Setting** · Take any primitive positive equality X+Y=H of three nonunit powers and any actual prime exponent p≥5 on one complete term. All reduced exponents, placements, heights and squarefree parts D=sf(XYH) are allowed.
- **Additional condition** · Fix an integer L≥2. Every odd prime ℓ≠p for which p does not divide v&#95;ℓ(XYH) is at most L. The designated term is a pth power and the three terms are pairwise coprime, so each such prime lies on a companion. The case L=2 means this test has no retained prime.

**Unproved target**

A single terminating algorithm takes p and L and outputs an integer F(p,L) such that every equality in the setting has H≤F(p,L).

**Route considered**

Strip the three coefficients at p and keep the reduced denominators in all three orderings. Apply the signed binomial Thue–Mahler estimate with exactly the value primes of one term. Track the common prime multiplicities given by its original exponent. Test what survives rational rescaling and simultaneous finite-precision addition on three genuine powers.

**Why it mattered in the search**

For each bounded range of actual prime labels and each witness threshold, heights above a computable cutoff would have a larger retained companion prime for every such label, with no bound on D. An effectively bounded failure range could be searched. A large companion prime still leaves the comparison on the designated base open.

**What this argument left unresolved**

For arbitrary primitive exact equalities, no computable upper bound for Q in terms of p,L has been obtained. Large p-divisible depths can occur in every denominator under the tested local conditions. To finish this route one must use exact global addition on those same three whole powers to bound the outside support of at least one term. General failure at the single label (L=2) also remains open.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-03.md#effective-height-with-bounded-retained-primes) · [Related note](../../proofs/RetainedPrimeHeight.md) · [Source record (JSON)](../records/effective-height-with-bounded-retained-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-03.md](../../research/catalogue/part-03.md#effective-height-with-bounded-retained-primes) — The pth-power-free coefficients are supported on 2, p and the primes at most L. For fixed p,L their exponents are less than p, and pairwise coprimality of the original terms gives proper triples. This yields qualitative finiteness.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Theorem 2 establishes finiteness of proper solutions for fixed nonzero coefficients and hyperbolic signature. It supplies no algorithm for the largest height.
- **Written argument · support** · [RetainedPrimeHeight.md](../../proofs/RetainedPrimeHeight.md#the-primitive-coordinates) — For S consisting of p and the primes at most L, every affine chart has denominator equal to its omitted pth-root coordinate. A change of S-unit coefficients and common scaling preserves all outside denominator depths. The number of coefficient assignments is at most (2p−1)^|S| for a given designation.
- **Written argument · support** · [RetainedPrimeHeight.md](../../proofs/RetainedPrimeHeight.md#an-effective-bound-in-terms-of-one-denominator) — Writing Q for the least of the three largest outside primes (one for empty support), the effective upper bound log log H &lt; Cp max{Q,p(L+log p)} forces large primes of high multiplicity on each term. A companion lacking label p whose maximal root is pth-power-free gives Q=1. The unrestricted height cutoff is equivalent in effectivity to bounding Q at genuine points.
- **Written argument · support** · [RetainedPrimeHeight.md](../../proofs/RetainedPrimeHeight.md#three-large-denominators-in-one-congruence-control) — For fixed p and L=3 all three denominators can have large primes on one primitive triple with distinct true power labels and any prescribed finite addition modulus. The integer defect is nonzero. This tests normalization and finite congruences.

</details>

**See also**

- [Does every primitive equality supply a retained prime or two bounded exponents?](witness.md#two-bounded-exponents-after-total-witness-failure)
- [Does failure of every retained-prime test bound an exponent on all three terms?](witness.md#all-three-exponents-after-total-witness-failure)
- [When must a prime away from the largest reduced exponent survive level lowering?](modular.md#odd-witness-away-from-exponent)
- [Can the height be bounded effectively from the cube-free part of the product?](cubes.md#effective-height-at-fixed-cube-free-product)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="prime-size-in-each-term-with-bounded-retained-primes"></a>

### How large a prime of p-divisible multiplicity must occur on each term when retained primes at p are bounded?

- **Setting** · Let X+Y=H be any primitive positive equality of three nonunit integer powers and let p≥5 be any actual prime exponent on a whole term. Each term may carry any actual reduced label r, an odd prime or 4, including p.
- **Additional condition** · Let L≥2 be an integer bounding every odd companion prime t≠p with p∤v&#95;t(XYH). Set S={p} ∪ {primes ≤L}. Write Q for the least of the three largest outside-S primes on the individual terms, with 1 for empty outside support.

**Conclusion under these assumptions**

There is an effective absolute C with log log H &lt; Cp max{Q,p(L+log p)}. If log log H ≥ Cp²(L+log p), each of the three terms has its own prime outside S greater than (log log H)/(Cp), with depth divisible by lcm(p,r) for each actual label r there. An effective height ceiling depending only on p,L follows, in particular, when a companion with label r≠p has a pth-power-free base outside S.

**Argument**

Choose the term attaining Q as the positive value of a signed binomial of degree p. Its actual value primes avoid both input coefficients by primitivity. Apply Bugeaud–Győry, bound the coefficient heights using S and the count of value primes using Rosser–Schoenfeld, and compare v&#95;t at both original integer roots.

**Why it mattered in the search**

At any height above the stated threshold a candidate with these bounded retained primes requires three distinct large primes. A prime-power companion lacking label p, or more generally a nonshared companion with pth-power-free maximal root, already gives a computable finite height range, uniformly in its support and all other exponents.

**What this argument left unresolved**

The primes forced by this estimate have p-divisible multiplicity. The full question needs an upper bound depending on p,L for the largest outside prime on at least one term. It would still leave p,L free and isolated candidates possible.

**Sources cited in the record** · [S309](../sources/s301.md#s309) [S443](../sources/s376.md#s443)

[Catalogue entry](../../research/catalogue/part-03.md#effective-height-with-bounded-retained-primes) · [Related note](../../proofs/RetainedPrimeHeight.md) · [Lean (supporting steps)](../../lean/RetainedPrimeHeight.lean) · [Source record (JSON)](../records/prime-size-in-each-term-with-bounded-retained-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RetainedPrimeHeight.md](../../proofs/RetainedPrimeHeight.md#an-effective-bound-in-terms-of-one-denominator) — Gives C=1+10c₇, both choices of sign, each ordering, the strict prime lower bound, an integer double-exponential height bound at bounded Q, and the sufficient hypothesis on one original companion root.
- **Lean · support** · [RetainedPrimeHeight.lean](../../lean/RetainedPrimeHeight.lean) `Beal.RetainedPrimeHeight.outside_root_depth` — At a prime absent from the coefficient, two integer-power representations give equality of the products of their exponents and respective root depths.
- **Lean · support** · [RetainedPrimeHeight.lean](../../lean/RetainedPrimeHeight.lean) `Beal.RetainedPrimeHeight.common_root_depth` — For coprime labels p,r, the corresponding depths on the two roots are r times and p times one common integer.
- **Lean · support** · [RetainedPrimeHeight.lean](../../lean/RetainedPrimeHeight.lean) `Beal.RetainedPrimeHeight.chart_depth_invariant` — A common additive shift of the term valuations after multiplication by the exponent preserves the differences of the root valuations.
- **Reference** · [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/BuKa1.pdf#page=4>) — Bugeaud–Győry, Proposition 3. For nonzero signed coefficients, coprime integers x,y and primes of the binomial value avoiding both coefficients, the printed bound has terms s log(ns), n log P, s log log P and log A inside an effective absolute factor c₇n. No restriction to irreducible binomials is imposed.
- **Reference** · [doi.org](<https://doi.org/10.1215/ijm/1255631807>) — Rosser–Schoenfeld, Theorem 1 and Corollary 1 imply π(x) log x &lt; 2x for x≥2.

Recorded checks from the repository root

```sh
lake env lean lean/RetainedPrimeHeight.lean
```

</details>

**See also**

- [Can the exponent and the largest retained prime give a computable height bound?](support.md#effective-height-with-bounded-retained-primes)
- [Must two different bases have prime factors at least a constant times log log of the height?](gaps.md#median-largest-base-prime-and-height)

<a name="three-large-denominators-with-bounded-retained-primes"></a>

### Can three genuine powers with bounded retained primes pass simultaneous addition congruences with large primes in every denominator?

- **Setting** · Let p≥5 be prime, B≥p an integer cutoff, and m≥1 any prescribed integer modulus. Set m₀=lcm(p², the largest divisor of m coprime to 6). Let r,s be any distinct odd primes coprime to lcm(p,φ(m₀)).
- **Additional condition** · The triples in this construction have nonzero integer defect. Addition is imposed modulo m and at the specified prime powers only.

**Conclusion under these assumptions**

There are positive pairwise coprime nonunit terms with maximal power exponents p,r,s, pth-power-free coefficients 1,8,9, and one distinct prime qᵢ&gt;B in each root denominator. Their defect T₃−T₁−T₂ is positive, divisible by m and divisible by one power beyond the full occupied depth at each of 2,3,q₁,q₂,q₃. The sole odd prime different from p at p-indivisible depth is 3.

**Argument**

Use the identity 1+8=9 away from 6, invert the relevant power maps on local units at 2,3 and at three coprime auxiliary primes, then lift by the Chinese remainder theorem while enforcing pairwise coprimality. The exact depths give the three maximal exponents.

**Why it mattered in the search**

At fixed p and L=3 these triples retain all three genuine powers, coefficient bounds and all prescribed finite congruences while every ordering has a large denominator prime. Exact addition is the extra global condition a height argument may still use.

**What this argument left unresolved**

No triple produced here has exact global addition. The full height statement for primitive equalities, including the separate L=2 case, remains open.

**Possible sources in related files** · [S309](../sources/s301.md#s309) [S443](../sources/s376.md#s443) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-03.md#effective-height-with-bounded-retained-primes) · [Related note](../../proofs/RetainedPrimeHeight.md) · [Computation (supporting steps)](../../scripts/verify_retained_prime_charts.py) · [Source record (JSON)](../records/three-large-denominators-with-bounded-retained-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RetainedPrimeHeight.md](../../proofs/RetainedPrimeHeight.md#three-large-denominators-in-one-congruence-control) — For every p,m,B and all indicated r,s, Dirichlet supplies three primes, the simultaneous congruences are soluble, and the last integral lift can make the defect positive. Large denominators survive all reorderings and rational coefficient normalizations supported on S.
- **Computation · support** · [verify_retained_prime_charts.py](../../scripts/verify_retained_prime_charts.py) — The CRT triple has depths 63 and 442 at 2 and 3, and depths 5,35,65 at its three selected odd primes. The checker verifies the positive defect, six simultaneous moduli, coprimality, coefficients and all three maximal exponents. The separate exact sum has only two nonunit powers and checks signs, reduced denominators, a unit coordinate and characteristic 5 in a coefficient.
  - One triple with p=5, L=3, r=7, s=13, m=10800, qᵢ=103,107,109, and the three charts on the exact sum 32+243=275.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_retained_prime_charts.py
```

</details>

**See also**

- [Can the exponent and the largest retained prime give a computable height bound?](support.md#effective-height-with-bounded-retained-primes)

<a name="which-exponents-can-occur-when-the-right-term-is-a-matching-power"></a>

### Which divisors may occur in the unmatched exponent when the other two powers have exponent p?

- **Setting** · Let A^r+B^p=z^p be primitive and positive, with p≥5 prime and r≥3. For each ℓ≠p dividing z use the least s&#95;ℓ with ℓ^{s&#95;ℓ}≡±1 modulo p and set m&#95;ℓ=ℓ^{s&#95;ℓ} minus that sign.

**Conclusion under these assumptions**

The exponent r is coprime to 6p and divides the relative cyclotomic class number h&#95;p⁻ times the lcm of the m&#95;ℓ. For z a power of two only m₂ enters.

**Argument**

Factor the difference of pth powers in the cyclotomic field, separate the class-group contribution and apply the product formula to the remaining residue orders.

**Why it mattered in the search**

This restricts the unmatched exponent using the factorization of the actual right base.

**What this argument left unresolved**

Repeated p is an additional signature condition. With arbitrary right support the lcm and the surviving exponents vary.

**Possible sources in related files** · [S005](../sources/s001.md#s005) [S006](../sources/s001.md#s006) [S072](../sources/s001.md#s072) [S092](../sources/s076.md#s092) [S095](../sources/s076.md#s095) [S098](../sources/s076.md#s098) [S196](../sources/s151.md#s196) [S247](../sources/s226.md#s247) [S539](../sources/s526.md#s539) [S770](../sources/s751.md#s770)

[Catalogue entry](../../research/catalogue/part-09.md#which-exponents-can-occur-when-the-right-term-is-a-matching-power) · [Related note](../../proofs/SharedPowerCofactor.md) · [Source record (JSON)](../records/which-exponents-can-occur-when-the-right-term-is-a-matching-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SharedPowerCofactor.md](../../proofs/SharedPowerCofactor.md#proof-of-the-exponent-divisor-test) — The exponent r is coprime to 6p and divides the relative cyclotomic class number h&#95;p⁻ times the lcm of the m&#95;ℓ. For z a power of two only m₂ enters.

</details>

<a name="bounded-divisors-on-two-shared-exponent-pairs"></a>

### Can two pair gcds have bounded reduced divisors along a sequence whose heights tend to infinity?

- **Setting** · In a primitive positive three-nonunit-power equality with freely varying reduced labels, let a,b,c be its three pair gcds of multiplicities outside two and three.
- **Additional condition** · In the split placement with all three pair gcds greater than two, fix a bound D and require two distinct pair gcds to have reduced divisors (4 or odd primes) at most D.
- **Input** · The total gcd is one in this branch, so the three pair gcds are pairwise coprime. [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#the-remaining-global-equation)

**Conclusion under these assumptions**

For every fixed D there are only finitely many possible heights under these assumptions, without bounding any original label, base support or depth at two or three.

**Argument**

Two coprime divisors d,f give exponent df on their common term outside six. Reduce coefficient depths modulo d,f,df and apply the proper-solution theorem to finitely many signed equations of signature (d,f,df).

**Why it mattered in the search**

On any sequence in this branch with heights tending to infinity, the median of the least reduced divisors of the three pair gcds must tend to infinity.

**What this argument left unresolved**

The argument supplies no computable maximum, excludes no isolated height by itself, and does not prevent the auxiliary divisors from growing together.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Read the note](../../proofs/SharedWholeTerms.md#two-fixed-divisors) · [Source record (JSON)](../records/bounded-divisors-on-two-shared-exponent-pairs.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SharedWholeTerms.md](../../proofs/SharedWholeTerms.md#two-fixed-divisors) — All three choices of common vertex and output. The two bounded divisors apply to the stripped terms, so the original whole-term labels and any extra powers may vary.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville, Theorem 2 on finitely many proper solutions for fixed nonzero coefficients and a fixed reciprocal sum below one.

</details>

**Extends**

- [Must a shared exponent survive when the factors of 2 and 3 are restored?](remainders.md#shared-exponent-on-two-whole-terms)

<a name="detecting-pair-when-two-terms-are-squares-outside-six"></a>

### If two terms are squares outside 2 and 3, must some pair have multiplicity gcd at most two?

- **Setting** · A least-height primitive positive equality X+Y=H in three nonunit powers with independent reduced labels, each 4 or an odd prime. Put R=rad(XYH) and m&#95;N=gcd of v&#95;ℓ(N) above 3 on each term, with empty gcd zero. All prime supports are unrestricted.
- **Additional condition** · At least two terms become squares on removing their full factors at 2 and 3. This case split is testable on the equality. There is no upper bound on H/R or on the labels.
- **Input** · G=gcd(m&#95;X,m&#95;Y,m&#95;H) is one or two. At G=2 a pair gcd equals two at every height. In any failure all pair gcds exceed two, G=1, and those pair gcds are pairwise coprime. All supports above three are nonempty. [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#proof-for-the-two-values-of-the-total-gcd)
- **Input** · If all three pairs fail, H&gt;R^5 and R&lt;6H^(1/6). [BoundedRadicalQuality.md](../../proofs/BoundedRadicalQuality.md#the-fifth-power-exclusion)

**Proposed statement left undecided**

Whenever at least two stripped terms in such a least equality are squares, some pair has multiplicity gcd at most two. Equivalently, if all three pair gcds exceed two, then all three pair gcds are odd.

**What was tried**

If an even pair gcd and failure coexist, choose a prime p≥5 from one of the other two pair gcds. The other term is square outside six. Isolate this square term as d z² and retain the actual depths at 2 and 3 on the two terms that are pth powers away from six to obtain a signed primitive equation of signature (p,p,2). Test both the published binary-power theorems and the remaining original whole-power and pair-gcd constraints, for every placement. The chosen p need not be an exponent of a whole term. An admissible modular target in a residual placement must be distinguished from an integer solution. At the two exceptional reciprocal sums also apply the mixed-power assignment theorem to the same three terms. For the two remaining depths, write the even term as (2w)^4 or (2w)^5. Factor the signed expression for the two stripped squares as a quadratic norm, or as rational factors in the split case. Carry the coprime factors, the primes over 2 and 3, units and signs, together with the whole-power labels and the exact outside multiplicities. Test for an exclusion or a strictly smaller primitive three-power sum in each surviving placement.

**Why it mattered in the search**

This would give a detecting pair whenever two terms are square outside six, on the entire height range and with all labels free. In any remaining all-pairs failure the three pair gcds would be odd. The sixth-power radical range is already proved for every parity. A contradiction from a detecting pair would still be needed.

**What this argument left unresolved**

Decide (2) in ShallowSquarePairs.md with its genuine label and exact edge conditions, or force a smaller primitive three-power equality. The reduced norm has 3-depth β/s and the factor powers away from three do not supply a whole height exponent. The value β=s would leave depth one. The calculation does not exclude a point in this one split depth-five placement. A detecting pair still needs a further contradiction for Beal.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S155](../sources/s151.md#s155) [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S231](../sources/s226.md#s231) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S473](../sources/s451.md#s473) [S484](../sources/s451.md#s484) [S545](../sources/s526.md#s545) [S597](../sources/s526.md#s597) [S599](../sources/s526.md#s599) [S603](../sources/s601.md#s603) [S609](../sources/s601.md#s609) [S645](../sources/s601.md#s645) [S695](../sources/s676.md#s695) [S744](../sources/s676.md#s744) [S745](../sources/s676.md#s745) [S748](../sources/s676.md#s748) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-05.md#two-terms-that-are-squares-outside-two-and-three) · [Related note](../../proofs/SharedWholeTerms.md) · [Source record (JSON)](../records/detecting-pair-when-two-terms-are-squares-outside-six.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-05.md](../../research/catalogue/part-05.md#two-terms-that-are-squares-outside-two-and-three) — Quantified branch selection and the conditional implication from odd pair gcds to the threshold H≤R^6. The disputed even-gcd branch is not excluded here.
- **Reference** · [SharedWholeTerms.md](../../proofs/SharedWholeTerms.md#an-exclusion-at-every-height) — When 2 and 3 are on different terms, the odd-term pair gcd is odd, and if the odd multiple of three has even m&#95;N, another pair gcd must be a power of five. This covers specified placements.
- **Reference** · [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#what-the-two-halves-detect) — The earlier pair proof treats both odd terms square and identifies the exception at dyadic depth five with three on the even term.
- **Written argument · support** · [SquarePairDetection.md](../../proofs/SquarePairDetection.md) — The direct radical theorem and the remaining even-edge equations. In the deep split case the small level forces reducibility at five; the shallow odd-square comparison can require the unique level-24 form. Whole-label and sign conditions are retained.
- **Written argument · support** · [MarkedTenSquare.md](../../proofs/MarkedTenSquare.md) — The subsequently proved marked-isogeny exclusion covers every height at dyadic depth at least six.
- **Written argument · support** · [ShallowSquarePairs.md](../../proofs/ShallowSquarePairs.md) — Both depth-four orientations and the depth-five co-owned case are excluded at every height. The remaining signed equation is positive, with the depth-five even summand twice a square, an odd square prime to six, and an odd power height divisible by three of prime label at least seven. The conductor, two norm coordinates, exceptional primes and limitation of descent are checked on those terms.

</details>

**Uses**

- [Must a counterexample on which every pair fails have height strictly above the fifth power of its radical?](strategy.md#fifth-power-height-exclusion-when-all-three-pairs-fail)

**Extends**

- [Can two terms already rule out every common exponent above two after removing 2 and 3?](squares.md#two-terms-detect-common-exponents-outside-two-and-three)

**See also**

- [Which pair gcds can survive when two and three occupy different terms?](support.md#whole-pair-restrictions-in-the-split-placement)
- [Can the three powers force a prime on the designated base that its Frey curve rules out?](witness.md#forced-base-prime-incompatible-with-modular-comparison)
- [Which even pair gcds and dyadic depths survive the square-target comparison?](squares.md#square-pair-restrictions-at-the-two-small-primes)
- [Must a failure of all three pair tests have height above the sixth power of its radical?](squares.md#sixth-power-height-exclusion-when-all-three-pairs-fail)
- [If two terms are squares outside 2 and 3 and the even term is divisible by 64, must some pair detect both labels?](squares.md#detecting-pair-at-high-dyadic-depth-with-two-stripped-squares)
- [Which dyadic depths and signed placements can survive failure of all three pairs with two stripped squares?](squares.md#single-split-fifth-power-for-a-failed-square-pair)

<a name="effective-height-for-bounded-radical-quality"></a>

### Can heights be bounded effectively when all three pairs fail and the height is at most a fixed power of the radical?

- **Setting** · Let X+Y=H be a primitive positive equality in three nonunit powers with independently chosen reduced exponents, each 4 or an odd prime. Put R=rad(XYH) and m&#95;N=gcd of the valuations of N at its prime factors above 3, with empty gcd zero.
- **Additional condition** · Each of the three pair gcds gcd(m&#95;I,m&#95;J) is greater than two. For a given rational K≥5 require H≤R^K. The equation itself supplies neither restriction.
- **Input** · The three pair gcds a,b,c are pairwise coprime and R&lt;6H^(1/(ab)+1/(ac)+1/(bc)). [part-01.md](../../research/catalogue/part-01.md#the-radical-when-all-three-pairs-fail)

**Proposed statement left undecided**

There is an algorithm which, given any rational K≥5, outputs a finite F(K) such that every equality in the stated branch has H≤F(K), independent of the original labels, depths, placements and prime supports.

**What was tried**

Use the original labels as well as the pair gcds in the radical bound. Clear the rational gap when σ&lt;1/K. On the remaining finite list of bounded pairs, restore coefficient depths and normalize the proper solution to a rational point. Apply a simple-root S-integral height theorem with its actual primes.

**Why it mattered in the search**

A computable F(K) would permit an exhaustive search on this height-to-radical range of the nonsquare branch. A proof of Beal would also have to address other height-to-radical ratios, cases passing a pair test and any unchecked finite range.

**What this argument left unresolved**

For arbitrary K≥385/23 in the range σ≥1/K, hence ab&lt;3K, it suffices and is necessary to bound effectively in K the largest prime of the common denominator root on eligible points of the finite menu. The primitive numerators retain their genuine powers, but no such upper bound is established. In particular the fixed-signature finiteness theorem gives no search cutoff.

**Sources cited in the record** · [S206](../sources/s151.md#s206) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-01.md#effective-height-when-all-three-pairs-fail) · [Related note](../../proofs/SharedWholeTerms.md) · [Source record (JSON)](../records/effective-height-for-bounded-radical-quality.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-01.md](../../research/catalogue/part-01.md#the-radical-when-all-three-pairs-fail) — Exact reciprocal radical estimate at all heights; for K=4 the published height search already excludes every equality in this branch.
- **Written argument · support** · [SharedWholeTerms.md](../../proofs/SharedWholeTerms.md#two-fixed-divisors) — For two bounded reduced pair divisors in the split placement, coefficient reduction gives finitely many fixed-signature proper equations. The cited finiteness theorem gives no effective maximum.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville, Theorem 2 proves finiteness of the proper solutions of a fixed hyperbolic generalized Fermat equation.
- **Written argument · support** · [BoundedRadicalQuality.md](../../proofs/BoundedRadicalQuality.md) — H&gt;R^5, an effective cutoff for 5≤K&lt;6 and for σ&lt;1/K at any K, and finiteness for every rational K≥5. All original label and small-prime placements are allowed. The two outside numerator parts are c-th powers and the common denominator still has an unbounded input to the proposed height estimate.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=19>) — Bérczes et al., Proposition 4.3. Its explicit bound for the rational S-integral point depends on rad(6z), even with fixed coefficients and exponents.
- **Written argument · support** · [part-01.md](../../research/catalogue/part-01.md#effective-height-when-all-three-pairs-fail) — Combining the seventh-root estimate with H≤R^K gives H&lt;6^(7K/(7-K)) for 5≤K&lt;7. The support bound excludes failures through K=6.
- **Written argument · support** · [part-01.md](../../research/catalogue/part-01.md#effective-height-when-all-three-pairs-fail) — For 5≤K&lt;385/23 the exclusion of two stripped cubes gives H&lt;6^(385K/(385-23K)) by substitution into R&lt;6H^(23/385). The complete support bound excludes failures through K=14.

</details>

**Uses**

- [How large can the radical be if all three pairs fail the multiplicity test outside two and three?](remainders.md#radical-when-all-three-pairs-fail)
- [Must a failure of all three pair tests have height above the sixth power of its radical?](squares.md#sixth-power-height-exclusion-when-all-three-pairs-fail)
- [Must failure of all three pair tests put the height above the fourteenth power of the radical?](cubes.md#fourteenth-power-height-exclusion-when-all-three-pairs-fail)

**Extends**

- [Can two pair gcds have bounded reduced divisors along a sequence whose heights tend to infinity?](support.md#bounded-divisors-on-two-shared-exponent-pairs)

**See also**

- [Can two terms already rule out every common exponent above two after removing 2 and 3?](squares.md#two-terms-detect-common-exponents-outside-two-and-three)

<a name="full-summand-congruences-with-no-shared-exponent"></a>

### Can simultaneous congruences on both whole summands transfer a shared exponent to a whole pair?

- **Setting** · Choose six distinct primes a,b,c,r,s,t above eleven, and positive α,β with α≡3 mod ab, r|α, β≡2 mod ac, s|β. Use U=2^α u^(abr), V=3^β v^(acs), W=w^(bct).
- **Additional condition** · These are control data. Require primitive positivity and all three global powers, but allow the intended right side H to strictly exceed X+Y. Choose any of the three right-side placements, any fixed M≥1 and any k≥1.

**Conclusion under these assumptions**

For every such choice, the signed equation is primitively soluble at every completion and there are globally primitive controls with H≡X+Y mod M(XY)^k, H&gt;X+Y, outside pair gcds exactly a,b,c, and all three whole-pair gcds one. Arbitrarily many prime divisors on each term are possible. At H=W the same two roots of W pass both signed tests on the full U,V.

**Argument**

The integral identity 8L+L=9L supplies unit local solutions away from six, including at every exponent prime. Hensel lifting handles two, three and three markers. CRT and Dirichlet give summands with controlled new prime factors. Lift the same right-side root at every new summand prime, then choose it large.

**Why it mattered in the search**

The two genuine companion powers, a compatible root of W, full summand congruences and local primitive solubility still permit simultaneous loss. A proof for a genuine equality must use more than these conditions.

**What this argument left unresolved**

These controls cannot refute transfer for an exact equality. With X,Y&lt;H, testing the actual defect modulo the largest term itself already forces equality. A rational point with global primitivity, the exact numerator powers and the prescribed valuations is still required.

**Possible sources in related files** · [S332](../sources/s301.md#s332) [S473](../sources/s451.md#s473) [S769](../sources/s751.md#s769)

[Read the note](../../proofs/SharedWholeTerms.md#what-simultaneous-congruences-allow) · [Lean (supporting steps)](../../lean/PairedMultiplicities.lean) · [Computation (supporting steps)](../../scripts/verify_shared_whole_terms.py) · [Source record (JSON)](../records/full-summand-congruences-with-no-shared-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SharedWholeTerms.md](../../proofs/SharedWholeTerms.md#what-simultaneous-congruences-allow) — Uniform construction for every stated modulus, depth, orientation and tuple of labels. The exact identity is imprimitive at two and three. The global primitive controls have a certified nonzero defect.
- **Lean · support** · [PairedMultiplicities.lean](../../lean/PairedMultiplicities.lean) `Beal.PairedMultiplicities.common_pole_depth` — At a common pole, b·i=c·j for coprime b,c gives one depth k with i=c·k and j=b·k. The written proof supplies the rational reconstruction.
- **Computation · support** · [verify_shared_whole_terms.py](../../scripts/verify_shared_whole_terms.py) — Checks the imprimitive scaling in valuations, local roots at 2,3,5,7,11 and the six label primes, and global primitive controls with M=97³ and k=2. The full moduli have bit lengths 129098, 96446 and 86966. For largest W it also verifies both signed unit ratios at the complete U,V on the same root.
  - One tuple (13,17,19,23,29,31) with (α,β)=(1771,6177), all three sign placements.

Recorded checks from the repository root

```sh
lean lean/PairedMultiplicities.lean
python3 -B scripts/verify_shared_whole_terms.py
```

</details>

**Extends**

- [Must a shared exponent survive when the factors of 2 and 3 are restored?](remainders.md#shared-exponent-on-two-whole-terms)

**See also**

- [Can two terms already rule out every common exponent above two after removing 2 and 3?](squares.md#two-terms-detect-common-exponents-outside-two-and-three)

<a name="whole-pair-restrictions-in-the-split-placement"></a>

### Which pair gcds can survive when two and three occupy different terms?

- **Setting** · Take a primitive positive equality of three nonunit powers with independently reduced labels 4 or odd primes. Let m&#95;N be the gcd of prime multiplicities above three on N, with empty gcd zero.
- **Additional condition** · All three pair gcds exceed two. Two and three occur on different terms U,V, respectively, and W is prime to six. Write a,b,c for the pair gcds on UV,UW,VW.
- **Input** · The total gcd is one here, the m&#95;N are positive, and two odd squares cannot occur in this split placement with all three pair gcds above two. [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#proof-for-the-two-values-of-the-total-gcd)

**Conclusion under these assumptions**

At every height and in all three positive orderings, c is odd, 3 does not divide m&#95;U, and if m&#95;V is even then b is a positive power of five. If additionally no whole pair shares a reduced label in this last case, then five does not divide v₂(U).

**Argument**

Compare the odd terms modulo eight, apply the even-term cube-free criterion, and isolate the square class of V in the b-binomial. Its only possible squarefree coefficients are one and three.

**Why it mattered in the search**

Excludes a square away from three on V whenever b has a prime factor other than five. It also rules out the proposed outside multiplicities 165,21,35 by the earlier cubic criterion.

**What this argument left unresolved**

The split case can have m&#95;V odd, and the power-of-five possibility for b when m&#95;V is even is not eliminated.

**Sources cited in the record** · [S332](../sources/s301.md#s332)

[Read the note](../../proofs/SharedWholeTerms.md#an-exclusion-at-every-height) · [Lean (supporting steps)](../../lean/PairedMultiplicities.lean) · [Source record (JSON)](../records/whole-pair-restrictions-in-the-split-placement.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SharedWholeTerms.md](../../proofs/SharedWholeTerms.md#an-exclusion-at-every-height) — All signs, nonunit roots and small-prime depths. At exponent seven the presence of an odd divisor of the inputs outside 2C gives the required pole of the Frey j-invariant.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>) — Bennett–Skinner, Theorem 1.2 with C=1 or 3, coefficient exponent at least three, prime exponent at least seven and pairwise coprime signed inputs with |ij|&gt;1.
- **Lean · support** · [PairedMultiplicities.lean](../../lean/PairedMultiplicities.lean) `Beal.PairedMultiplicities.split_odd_squares` — Complete signed square-residue comparison modulo eight, for either parity of the triadic valuation.

Recorded checks from the repository root

```sh
lean lean/PairedMultiplicities.lean
```

</details>

**Uses**

- [Which small cube-free or squarefree parts of the even power force the two odd terms to detect the partner's exponent?](remainders.md#odd-pair-detection-from-the-even-term)
- [Do the two coprime halves of the odd square roots force a pair of terms with multiplicity gcd at most two?](remainders.md#pair-detection-from-the-two-odd-squares)

**Extends**

- [Must a shared exponent survive when the factors of 2 and 3 are restored?](remainders.md#shared-exponent-on-two-whole-terms)

<a name="exponent-bound-at-an-admissible-base-divisor"></a>

### What effective exponent bound follows at a divisor meeting the two simultaneous order tests?

- **Setting** · At any height let A^r+B^s=C^u be primitive in three positive nonunit whole powers, in any reduced presentation. Designate W^k with companion bases U,V and labels i,j. Let N=max(A,B,C), 1&lt;m|W, z=log N/log m and ν&#95;m(W) be the integer m-adic depth.
- **Additional condition** · For the ordered squared roots, define m1=m, m2=rad(m), taking the lcm of each with 4 if m is even. Require gcd(g,m)=1 for g=lcm(ord&#95;m1(U²),ord&#95;m2(V²)). The direct Theorem 2 version also requires gcd(m,i,j)=1. None of the roots, labels, prime supports or heights is fixed.
- **Input** · Bugeaud's Theorem 2 bounds simultaneous composite depth under H1–H2 and collective coefficient coprimality. Theorem 3 handles a prime-power modulus without the coefficient restriction. [doi.org](<https://doi.org/10.1023/A:1015825809661>)
- **Input** · Hu–Le give max(r,s,u)&lt;6500(log N)³ for any one genuine positive solution on coprime integer bases exceeding one. [arxiv.org](<https://arxiv.org/pdf/1702.03424#page=2>)

**Conclusion under these assumptions**

For each direct admissible choice, k ν&#95;m(W)≤90000 g z²(1+log z)². For m=W=N≥64 this gives k≤3430.4g, sharpened to 857.6g for signed unsquared roots giving the difference and passing the order test. If the coefficient gcd is nontrivial one can use a divisor m′≥√m, constant 110000, z′=log N/log m′ and the inherited order. For distinct labels the precise order is given by the Bézout generator in the proof.

**Argument**

Compute the signed difference at each prime of W, including the extra factor at two when both roots are squared. Normalize Bugeaud's logarithms by log m and absorb the coefficient logarithm using Hu–Le. Split off a common coefficient prime if necessary. Use the unimodular Bézout change to express the minimal simultaneous order.

**Why it mattered in the search**

This gives an effective bound on a genuine exponent across signatures when one rotation has bounded order and sufficient modulus size or multiplicity. A D-only bound for such a cost on every genuine equality would settle the standing one-label question.

**What this argument left unresolved**

The original equality has not been shown to bound the order and divisor cost in terms of D at any one placement. The theorem alone excludes no full fixed-D branch.

**Sources cited in the record** · [S161](../sources/s151.md#s161) [S280](../sources/s226.md#s280)

[Catalogue entry](../../research/catalogue/part-02.md#divisibility-by-the-three-whole-bases) · [Related note](../../proofs/WholeBaseLogarithms.md) · [Lean (supporting steps)](../../lean/WholeBaseLogarithms.lean) · [Source record (JSON)](../records/exponent-bound-at-an-admissible-base-divisor.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [WholeBaseLogarithms.md](../../proofs/WholeBaseLogarithms.md#the-exact-test-on-a-divisor) — All three placements, repeated labels and fourth powers, exact prime depths, dyadic sign choices, logarithm and divisor cost, a common coefficient prime, and explicit constants.
- **Written argument · claim** · [WholeBaseLogarithms.md](../../proofs/WholeBaseLogarithms.md#what-the-congruence-fixes) — Derives the minimal common order from the cyclic subgroup for distinct labels and bounds the cost of replacing the generators.
- **Lean · support** · [WholeBaseLogarithms.lean](../../lean/WholeBaseLogarithms.lean) `Beal.WholeBaseLogarithms.order_from_coprime_powers` — In exponent coordinates of a cyclic residue image, one integer killing both coprime powers kills their generator.
- **Lean · support** · [WholeBaseLogarithms.lean](../../lean/WholeBaseLogarithms.lean) `Beal.WholeBaseLogarithms.index_on_residue_exponents` — The determinant times an annihilating exponent for two transformed residues annihilates both original residues. The height estimate and the analytic theorem remain written inputs.

Recorded checks from the repository root

```sh
lean lean/WholeBaseLogarithms.lean
```

</details>

**Extends**

- [Can divisibility by the three whole bases bound one exponent at fixed squarefree part?](support.md#one-exponent-from-divisibility-by-the-three-bases)

**See also**

- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](cubes.md#base-divisor-congruent-to-one-modulo-its-exponent)

<a name="three-whole-base-order-obstructions-at-fixed-squarefree-part"></a>

### Can all three whole-base order tests fail on an exact primitive sum with the requested powers at the tested places?

- **Setting** · For the controls take any three distinct primes r,p,s&gt;113. Start with D=2. The same cross-prime construction covers D=2f for positive squarefree f≡1 modulo 2·3·5·7·17·41·73·89·113. The primitive exact family has one global reduced label p on the even term. The odd terms are squares. The second family requires three globally exact least reduced labels and imposes the signed addition only locally at seven stated places.
- **Additional condition** · Use the explicit quadratic identity of the proof and choose coprime odd parameters by CRT. These restrictions define comparison families and are not requirements on Beal equalities.

**Conclusion under these assumptions**

There are arbitrarily large primitive exact sums of the form A²+B^p=C² with D=2, v₂(B)=1, maximal exponent two on each odd term, and respective local r-th and s-th powers on the odd terms at 2,3,5,7,41,73,113. Every base radical contains a prime dividing the order of a companion unit at another prime of that radical. This precludes H1 even after a unimodular change. On a separate D=2 family of positive primitive candidates with the three genuine least labels r,p,s the same order obstructions and signed congruences persist to any prescribed finite depths at those places, with nonzero global defect. Both cross-prime controls extend to the stated D=2f. For f&gt;1 the exact sum has collective multiplicity gcd one above 3. At D=2 a specialization of the exact square sums also has unbounded minimum direct estimate cost even when all base divisors are considered.

**Argument**

In a primitive square identity prescribe simple binomial roots and scale both local parameters to place a cross-prime order at each of the three base radicals. Two depth-one valuations distinguish the missing global roots. Approximate the actual local roots by CRT for the complementary control. In the specialization with 2^h±1 use their entire divisor ranges, logarithmic heights and LTE.

**Why it mattered in the search**

It exhibits where the composite-modulus approach requires global information from all three powers in one exact sum. Neither control is a counterexample to the fixed-D exponent claim or to Beal.

**What this argument left unresolved**

The control with exact addition lacks two global Beal powers. The globally three-power control lacks exact addition. A true sum could satisfy a further order or generator-height relation absent from these tests.

**Possible sources in related files** · [S161](../sources/s151.md#s161) [S280](../sources/s226.md#s280)

[Catalogue entry](../../research/catalogue/part-02.md#divisibility-by-the-three-whole-bases) · [Related note](../../proofs/WholeBaseLogarithms.md) · [Lean (supporting steps)](../../lean/DyadicQuadraticMoves.lean) · [Computation (supporting steps)](../../scripts/verify_whole_base_logarithms.py) · [Source record (JSON)](../records/three-whole-base-order-obstructions-at-fixed-squarefree-part.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [WholeBaseLogarithms.md](../../proofs/WholeBaseLogarithms.md#an-exact-fixed-squarefree-part-control) — Uniform CRT proof for all distinct r,p,s&gt;113, both families, all seven local places, primitivity, true global power depths and the three cross-prime obstructions. Proves the extension to infinitely many eligible squarefree parts 2f. The arithmetic replay uses f=1.
- **Written argument · claim** · [WholeBaseLogarithms.md](../../proofs/WholeBaseLogarithms.md#the-cost-of-restricting-the-modulus) — On (2^(p−2)−1)²+2^p=(2^(p−2)+1)² the actual direct estimate, even divided by the full real multiplicity gain, has unbounded cost over all placements and all divisor choices as p tends to infinity. This only concerns the indicated generators and squared or signed forms.
- **Lean · support** · [DyadicQuadraticMoves.lean](../../lean/DyadicQuadraticMoves.lean) `Beal.DyadicQuadraticMoves.raw_identity` — Earlier formal identity with difference square, product and sum square. The order, lifting, depth and global power statements have written proofs.
- **Computation · support** · [verify_whole_base_logarithms.py](../../scripts/verify_whole_base_logarithms.py) — Uses exact modular lifting and integer arithmetic to check signed addition, primitive depths, local roots, all three cross-prime orders including the 3-primary part at 73, and the complementary nonzero defect by size. Checks both odd-base orders and the whole dyadic depth in the specialization. No search over exponent triples.
  - One exact CRT construction and its complementary three-power lift at (r,p,s)=(127,131,137), plus the specialization h=17, p=19.

Recorded checks from the repository root

```sh
lean lean/DyadicQuadraticMoves.lean
python3 -B scripts/verify_whole_base_logarithms.py
```

</details>

**Uses**

- [What effective exponent bound follows at a divisor meeting the two simultaneous order tests?](support.md#exponent-bound-at-an-admissible-base-divisor)

**Extends**

- [Can divisibility by the three whole bases bound one exponent at fixed squarefree part?](support.md#one-exponent-from-divisibility-by-the-three-bases)

**See also**

- [Can all base primes admit a local power at full depth on a composite designated summand when every eligible base misses the required divisor?](witness.md#simultaneous-power-congruences-at-the-primes-of-three-bases)
