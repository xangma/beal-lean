# Gaps between powers

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

An unusually small difference can force information about valuations or an exponent. The comparison may need a second candidate or a height assumption, both of which limit its use on a single equality.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [How large is the gap below a power of h^r+1?](#the-gap-below-a-right-hand-power) · proved
- [Do the first two Cohn doublings above the cutoff pass the proposed height bound?](#cohn-first-two-doublings) · bounded
- [What prime growth would the proposed height bound force on the Cohn orbit?](#cohn-necessary-prime-product) · proved
- [How close can the smallest and largest bases of a primitive three-power equality be?](#base-sizes-and-balanced-powers) · proved
- [How many exponents can give a power within a square-root gap below C^u?](#how-many-right-exponents-can-leave-a-small-gap) · proved
- [Must two different bases have prime factors at least a constant times log log of the height?](#median-largest-base-prime-and-height) · inconclusive
- [What prime support is necessary when one of the two summands is a square?](#square-summand-forces-prime-above-eleven) · proved
- [Does one smooth coordinate of the extracted sum bound the original height effectively?](#effective-height-from-a-smooth-descended-gap-coordinate) · proved
- [When can the larger summand's prime reach the smaller prefactor at the original gap invariant?](#signed-gap-quotient-and-ordering-after-height-extraction) · proved
- [Does extracting the height power give a smaller sum where the exponent bound applies?](#the-gap-invariant-after-extracting-the-height-power) · open
- [When do the same signed roots require different absolute traces at conjugate places?](#different-trace-magnitudes-at-conjugate-gap-primes) · proved
- [Where does the squarefree gap invariant force an odd prime above three?](#odd-primes-of-the-gap-invariant-in-every-placement) · proved
- [Which actual endpoint primes can match the four dyadic reference twists?](#the-endpoint-trace-test-for-the-dyadic-twist) · proved
- [Does bounding the median label give an effective height cutoff from the prime divisors of any one base?](#height-from-any-base-with-bounded-median) · proved
- [When do the two normalized Catalan roots give a uniform height cutoff?](#height-from-one-base-at-bounded-catalan-degree) · proved
- [Can the prime factors of any one base bound the height when the radical estimate fails?](#height-from-one-base-on-the-radical-exceptions) · proved
- [Do the primes of one base give a height cutoff when the other two exponents coincide?](#height-from-one-base-opposite-equal-exponents) · proved
- [Can the primes of one base bound the height when both companion exponents grow?](#height-from-one-base-with-varying-companion-exponents) · inconclusive
- [How large a prime divisor must each base have when the radical estimate fails?](#prime-divisor-growth-on-the-radical-exceptions) · proved
- [Does the squarefree part bound two exponents when two terms share an odd prime exponent?](#two-bounded-exponents-when-a-prime-label-is-shared) · open
- [When does the radical of the right base bound the height effectively?](#when-the-right-hand-primes-give-a-finite-search) · proved
- [Which rational classes give a height-independent even depth on a fixed gap curve?](#first-dyadic-digit-on-the-summand-gap-curve) · proved
- [Can a two-torsion translate of the detecting point be a rational double?](#no-rational-half-on-the-summand-gap-curve) · proved
- [Does one bounded label give finitely many primitive heights at a fixed gap square class?](#one-bounded-label-gives-finite-heights-on-the-summand-gap-curve) · proved
- [Can the three square roots bound the smaller summand’s exponent at fixed N?](#the-smaller-summand-exponent-from-three-square-roots) · open
- [Which odd terms supply their own fixed-N prime for the gap-curve valuation bound?](#nonsquare-odd-term-exponents-on-the-summand-gap-curve) · proved
- [Can rational doubling bound the even exponent independently of height?](#rational-doubling-and-the-even-exponent-on-the-gap-curve) · open
- [Do a bounded inverse denominator and any bounded power exponent give a height cutoff?](#bounded-power-at-a-bounded-inverse-denominator) · proved
- [Does the inverse denominator alone bound the height when two terms share a power exponent?](#common-powers-at-a-bounded-inverse-denominator) · proved
- [Can the summand difference give a double-logarithmic bound for the even exponent?](#even-term-valuation-on-the-summand-gap-curve) · proved
- [How do the three exponent pairs and their remainders restrict nearly equal summands?](#exponent-remainders-for-near-equal-summands) · proved
- [Can an exact difference of one bound the height?](#height-from-the-least-inverse-denominator) · inconclusive
- [Do nearly equal summands bound the product of the two largest exponents?](#largest-exponent-pair-near-equal-summands) · inconclusive
- [Can the height bound the product of the two smallest exponents?](#least-exponent-product-against-height) · inconclusive
- [How does the common dyadic depth of the odd bases restrict the two smallest exponents?](#least-exponent-product-at-common-dyadic-depth) · proved
- [Does the full congruence at 2 bound the two smallest exponents?](#least-exponent-product-at-full-dyadic-precision) · refuted

## Statements and arguments

<a name="the-gap-below-a-right-hand-power"></a>

### How large is the gap below a power of h^r+1?

- **Setting** · Take h≥2, reduced r, C=h^r+1, u≥3 and an integer A≥1 with A^r&lt;C^u=H.

**Conclusion under these assumptions**

The gap H−A^r exceeds 10^−15 H^(1/12). For prime r≥11 it exceeds √H for every u≥3.

**Argument**

Use explicit binomial approximation and separation estimates, separating divisibility cases in u. The proof also treats controlled offsets from h^r.

**Why it mattered in the search**

For the stated family this excludes any small complementary perfect power independently of its exponent.

**What this argument left unresolved**

Arbitrary C and comparable summands fall outside this gap argument.

**Possible sources in related files** · [S093](../sources/s076.md#s093) [S191](../sources/s151.md#s191)

[Catalogue entry](../../research/catalogue/part-09.md#the-gap-below-a-right-hand-power) · [Related note](../../proofs/BinomialPowerGap.md) · [Source record (JSON)](../records/the-gap-below-a-right-hand-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BinomialPowerGap.md](../../proofs/BinomialPowerGap.md) — The gap H−A^r exceeds 10^−15 H^(1/12). For prime r≥11 it exceeds √H for every u≥3.

</details>

<a name="cohn-first-two-doublings"></a>

### Do the first two Cohn doublings above the cutoff pass the proposed height bound?

- **Setting** · Use the marked point (919:−271:438) on U^3 + V^3 = 9W^3, the stated doubling formula and primitive normalization. [CohnHeight.md](../../proofs/CohnHeight.md)

**Finite result**

At doublings 1 and 2, the resulting coprime sums have two cubes, are cube-full above the cutoff, and satisfy H^6 ≤ 2^96 R^7.

**Calculation**

Certify all listed prime factors, reconstruct each sum and its radical, and compare the integers exactly.

**Why it mattered in the search**

These are two genuine inputs above the cutoff against which proposed height inequalities can be tested.

**What this argument left unresolved**

Every later doubling and every other primitive family still requires an argument.

**Possible sources in related files** · [S025](../sources/s001.md#s025) [S266](../sources/s226.md#s266) [S302](../sources/s301.md#s302) [S562](../sources/s526.md#s562) [S565](../sources/s526.md#s565) [S621](../sources/s601.md#s621)

[Read the note](../../proofs/CohnHeight.md#exact-checks-and-scope) · [Computation (claim)](../../scripts/verify_cohn_height.py) · [Source record (JSON)](../records/cohn-first-two-doublings.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Computation · claim** · [verify_cohn_height.py](../../scripts/verify_cohn_height.py) — The (H,R) bit lengths are (119,116) and (474,470). Both exact comparisons pass.
  - Only doubling indices n = 1 and n = 2 from the specified seed.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cohn_height.py
```

</details>

**See also**

- [Does the wider height estimate hold for cube-full coprime sums with two exact powers?](strategy.md#two-power-height-bound)
- [What prime growth would the proposed height bound force on the Cohn orbit?](gaps.md#cohn-necessary-prime-product)

<a name="cohn-necessary-prime-product"></a>

### What prime growth would the proposed height bound force on the Cohn orbit?

- **Setting** · Start at n = 0 on Nitaj’s primitive sum and use Cohn doubling on U^3 + V^3 = 9W^3. Let H&#95;n and R&#95;n be the height and radical.
- **Setting** · Let Q&#95;n be the product of the new odd primes that occur exactly once in the next step’s three linear factors. The note identifies them by two reduction conditions. [CohnHeight.md](../../proofs/CohnHeight.md)

**Conclusion under these assumptions**

For every n ≥ 0, H&#95;(n+1)^6 ≤ 2^96 R&#95;(n+1)^7 implies H&#95;n^13 ≤ 2^192 Q&#95;n^7.

**Argument**

Track primitive normalization, how each new factor changes the radical, and the order and lifting of the marked point at the corresponding primes.

**Why it mattered in the search**

Any proof of the wider estimate already needs a growing product of qualifying primes on this one admissible family.

**What this argument left unresolved**

Show enough such primes occur. A bound on this orbit would still cover only one family.

**Possible sources in related files** · [S025](../sources/s001.md#s025) [S266](../sources/s226.md#s266) [S302](../sources/s301.md#s302) [S562](../sources/s526.md#s562) [S565](../sources/s526.md#s565) [S621](../sources/s601.md#s621)

[Catalogue entry](../../research/catalogue/part-07.md#prime-divisors-required-by-the-wider-height-estimate) · [Related note](../../proofs/CohnHeight.md) · [Lean (supporting steps)](../../lean/Beal.lean) · [Source record (JSON)](../records/cohn-necessary-prime-product.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CohnHeight.md](../../proofs/CohnHeight.md) — The orbit and reduction arguments identify Q&#95;n and give the necessary prime-product implication.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.cohn_simple_prime_product` — The conditional integer inequality supplies the numerical step of the orbit argument.

Recorded checks from the repository root

```sh
lake env lean lean/Beal.lean
```

</details>

**Extends**

- [Does the wider height estimate hold for cube-full coprime sums with two exact powers?](strategy.md#two-power-height-bound)

<a name="base-sizes-and-balanced-powers"></a>

### How close can the smallest and largest bases of a primitive three-power equality be?

- **Setting** · Take a primitive equality in reduced powers and write L and N for its smallest and largest bases, with L&gt;1.

**Conclusion under these assumptions**

Every such equality satisfies 6500(log N)^3 log(N/L)≥log(L/2), with natural logarithms.

**Argument**

Compare the sizes, gaps and possible ratios of the three integer exponents against the closeness of the bases.

**Why it mattered in the search**

This excludes some close-base configurations uniformly in all exponents.

**What this argument left unresolved**

A general equality can have well-separated bases. Passing congruences on balanced candidates is still insufficient.

**Possible sources in related files** · [S010](../sources/s001.md#s010) [S161](../sources/s151.md#s161) [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S320](../sources/s301.md#s320) [S321](../sources/s301.md#s321) [S397](../sources/s376.md#s397) [S444](../sources/s376.md#s444) [S612](../sources/s601.md#s612)

[Catalogue entry](../../research/catalogue/part-11.md#base-sizes-and-balanced-powers) · [Related note](../../proofs/ExponentGap.md) · [Source record (JSON)](../records/base-sizes-and-balanced-powers.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ExponentGap.md](../../proofs/ExponentGap.md#a-range-excluded-for-every-reduced-triple) — Every such equality satisfies 6500(log N)^3 log(N/L)≥log(L/2), with natural logarithms.

</details>

<a name="how-many-right-exponents-can-leave-a-small-gap"></a>

### How many exponents can give a power within a square-root gap below C^u?

- **Setting** · Fix r≥3 and C≥2. Seek u≥3 and A&gt;0 with C not dividing A and 0&lt;C^u−A^r≤√(C^u).

**Conclusion under these assumptions**

At most 2^40 r² exponents u meet this condition. In one residue class modulo r successive such exponents satisfy u₂&gt;(r/2)u₁.

**Argument**

Reduce to rational approximations to C^{j/r} with denominators supported on the primes of C and apply a quantitative subspace bound.

**Why it mattered in the search**

The count is uniform in C and covers every smaller summand that is an sth power in the stated range.

**What this argument left unresolved**

The positions of the exceptional exponents are not located, and the bound does not address two comparable summands.

**Possible sources in related files** · [S010](../sources/s001.md#s010) [S161](../sources/s151.md#s161) [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S320](../sources/s301.md#s320) [S321](../sources/s301.md#s321) [S397](../sources/s376.md#s397) [S444](../sources/s376.md#s444) [S612](../sources/s601.md#s612)

[Catalogue entry](../../research/catalogue/part-09.md#how-many-right-exponents-can-leave-a-small-gap) · [Related note](../../proofs/ExponentGap.md) · [Source record (JSON)](../records/how-many-right-exponents-can-leave-a-small-gap.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ExponentGap.md](../../proofs/ExponentGap.md#a-uniform-count-for-every-right-base) — At most 2^40 r² exponents u meet this condition. In one residue class modulo r successive such exponents satisfy u₂&gt;(r/2)u₁.

</details>

<a name="median-largest-base-prime-and-height"></a>

### Must two different bases have prime factors at least a constant times log log of the height?

- **Setting** · Take any positive primitive equality A^r+B^s=C^u=H with nonunit bases and r,s,u independently 4 or odd primes. For each actual base n take its largest prime divisor P(n), and set Q to the median of P(A), P(B), P(C). Pairwise coprimality puts the three primes on different bases. Any of the three can lie on the right.
- **Input** · Two of the bases have prime divisors at most Q. Taking their terms as the signed companions in V^m=±Ez²±Fx² gives an effective cutoff for fixed Q via an exponent bound followed by a height bound. [ExponentGap.md](../../proofs/ExponentGap.md#using-the-primes-of-the-other-summands)
- **Input** · Under the additional radical inequality H^103≤rad(ABC)^156, a separate theorem gives a stronger asymptotic lower bound on each P(n). The present question includes the complementary range. [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#prime-growth-in-each-base-on-the-radical-exceptions)

**Proposed statement left undecided**

There is an effectively computable absolute K&gt;0 such that log(log H)≤K Q for every such primitive equality. The logarithms are natural. All labels, prime supports, base multiplicities and the placement of the largest base prime vary.

**What was tried**

Quantify the earlier square-part exponent and height inequalities with the two disjoint smooth supports. Divide the multiplicities in either smooth term by the actual exponent m on the third term, and use signed real and finite logarithmic forms and a binomial Thue–Mahler height estimate. Test the separate two-generator representation using each actual smooth base and combine the height estimate with the radical.

**Why it mattered in the search**

Every primitive counterexample, including a least-height one, supplies Q itself. The proposed rate would require two distinct bases each to contain a prime at least (log log H)/K for every height. It would still permit counterexamples at growing Q and would give a finite range at bounded Q that would need to be searched for exclusions.

**What this argument left unresolved**

A single absolute K for arbitrary equalities remains open. With m growing on the base carrying the largest prime, the signed height comparison retains m² log P&#95;j and the coefficient cost m log A&#95;i. Independent labels on the other bases allow arbitrary multiplicity remainders when coprime to m. A further implication from exact addition and all the powers is needed in the surviving radical range. No equality contradicting the claim is known here.

**Sources cited in the record** · [S217](../sources/s151.md#s217)

[Catalogue entry](../../research/catalogue/part-01.md#the-middle-of-the-three-largest-base-primes) · [Related note](../../proofs/ExponentGap.md) · [Source record (JSON)](../records/median-largest-base-prime-and-height.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ExponentGap.md](../../proofs/ExponentGap.md#using-the-primes-of-the-other-summands) — Explicit upper bounds on the remaining exponent and on the height for both signs, in terms of the squarefree parts and primes of the companion terms. These give effective finiteness for two fixed supports.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2604.27490#page=2>) — Bugeaud's Theorem 1.1 bounds the greatest prime factor of the difference of a power and a positive integer supported on a fixed prime set. Its effective constants depend on the set. The dependence as the set varies is part of the present question.
- **Written argument · support** · [MedianBasePrime.md](../../proofs/MedianBasePrime.md) — An effective unconditional triple-logarithmic rate and an all-height double-logarithmic estimate with cost m². Tracks both orientations, signs, clear constants in the exponent estimate and the remaining growth of the coefficient or base heights.
- **Written argument · support** · [MedianBasePrime.md](../../proofs/MedianBasePrime.md#a-linear-bound-at-positive-radical-exponent) — Proves the proposed linear rate on every fixed positive radical-exponent range. A violating sequence would have Q and m growing, log R/log H tending to zero and (log R)log₂R/Q² tending to infinity.

</details>

**See also**

- [Can a power S-unit equation bound the height as the base primes vary?](support.md#height-from-a-power-s-unit-equation)
- [How large a prime divisor must each base have when the radical estimate fails?](gaps.md#prime-divisor-growth-on-the-radical-exceptions)
- [Does bounding the median label give an effective height cutoff from the prime divisors of any one base?](gaps.md#height-from-any-base-with-bounded-median)
- [How quickly must the median largest base prime grow using the signed power and both smooth supports?](support.md#triple-logarithmic-height-from-two-smooth-terms)
- [Does every fixed positive radical exponent give the requested linear bound for the median largest prime?](support.md#median-base-prime-at-positive-radical-exponent)

<a name="square-summand-forces-prime-above-eleven"></a>

### What prime support is necessary when one of the two summands is a square?

- **Setting** · Assume a primitive positive Beal equality with all bases greater than one and either summand a square.
- **Input** · The complete restricted-support list used in the proof is the Bennett–Siksek classification. [ExponentGap.md](../../proofs/ExponentGap.md#using-the-primes-of-the-other-summands)

**Conclusion under these assumptions**

The base of the other summand has a prime factor greater than 11.

**Argument**

Filter the Bennett–Siksek classification of exponents at least three with restricted difference support. Each of the twelve classified surviving differences has a prime of multiplicity two in the square.

**Why it mattered in the search**

The theorem excludes the entire small-prime support range on that other summand at arbitrary height.

**What this argument left unresolved**

An outside prime greater than 11 is compatible with many bases.

**Possible sources in related files** · [S010](../sources/s001.md#s010) [S161](../sources/s151.md#s161) [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S320](../sources/s301.md#s320) [S321](../sources/s301.md#s321) [S397](../sources/s376.md#s397) [S444](../sources/s376.md#s444) [S612](../sources/s601.md#s612)

[Catalogue entry](../../research/catalogue/part-11.md#base-sizes-and-balanced-powers) · [Related note](../../proofs/ExponentGap.md) · [Source record (JSON)](../records/square-summand-forces-prime-above-eleven.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ExponentGap.md](../../proofs/ExponentGap.md#using-the-primes-of-the-other-summands) — The base of the other summand has a prime factor greater than 11.

</details>

<a name="effective-height-from-a-smooth-descended-gap-coordinate"></a>

### Does one smooth coordinate of the extracted sum bound the original height effectively?

- **Setting** · Take a primitive positive X+Y=C^p, X&gt;Y&gt;1, N=sf(XY C^p (X−Y)), at odd C with the integral principal descent at prime p≥5. Write C=L+M, X=LV², Y=MU². The two summand labels and their supports are free; the proof even permits the norm identity without their higher powers.
- **Additional condition** · Fix a finite set S of rational primes. Require either p∤(X−Y) and at least one of L,M,C,|L−M| supported in S, or |L−M| supported in S with no restriction on p dividing the gap. A unit satisfies the support condition.

**Conclusion under these assumptions**

There is an effectively computable bound for the original height C^p depending only on N and S on this domain, with p and both original cofactors unrestricted.

**Argument**

The square-class identity leaves a computable finite set of new invariants here. Apply the explicit S-integral height bound for y²=x³−n²x on the gap chart with smooth denominator, then invert the fractional linear chart to recover the primitive pair and bound C. Repeat on the original chart with denominator C^p at invariant N using the primes of the possible C.

**Why it mattered in the search**

Along any unbounded fixed-N sequence on the unindexed principal branch, every one of the four descended coordinates must acquire arbitrarily large prime divisors (eventually exceeding each bound). On the indexed branch this consequence holds for the descended gap.

**What this argument left unresolved**

A fixed support on any of the four descended coordinates has yet to follow from the three powers. The unindexed case with all four supports growing, the general indexed case, the separate even-height correction, varying N and isolated equalities remain.

**Sources cited in the record** · [S206](../sources/s151.md#s206)

[Catalogue entry](../../research/catalogue/part-03.md#the-gap-invariant-after-extracting-the-height-power) · [Related note](../../proofs/ExtractedHeightGap.md) · [Computation (supporting steps)](../../scripts/verify_extracted_height_gap.gp) · [Source record (JSON)](../records/effective-height-from-a-smooth-descended-gap-coordinate.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ExtractedHeightGap.md](../../proofs/ExtractedHeightGap.md#effective-subrange-with-a-smooth-descended-coordinate) — Terminating construction at fixed N and S using the four rational abscissae in both orderings, the square class of the quotient and two height bounds. Includes unit coordinates and p on a smooth gap.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=4>) — Bérczes et al., Theorem 2.1(i), bounds the abscissa effectively over the rational S-integers, with the archimedean place adjoined, coefficient one and three reduced multiplicities equal to two.
- **Computation · support** · [verify_extracted_height_gap.gp](../../scripts/verify_extracted_height_gap.gp) — Checks the elliptic ordinate square, the denominator divisibility and the exact inverse to the primitive ratio.
  - All four charts on each of the original and extracted sums for the seven fixed norm controls.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_extracted_height_gap.gp")'
```

</details>

**Uses**

- [When can the larger summand's prime reach the smaller prefactor at the original gap invariant?](gaps.md#signed-gap-quotient-and-ordering-after-height-extraction)

**Extends**

- [Does extracting the height power give a smaller sum where the exponent bound applies?](gaps.md#the-gap-invariant-after-extracting-the-height-power)

<a name="signed-gap-quotient-and-ordering-after-height-extraction"></a>

### When can the larger summand's prime reach the smaller prefactor at the original gap invariant?

- **Setting** · X=A^r&gt;Y=B^s&gt;1, gcd(X,Y)=1, X+Y=C^p; g=X−Y and N=sf(XY C^p g). The equality supplies the primes and multiplicities. All three labels are independently 4 or odd primes. No minimality, rank, shared exponent or prime-support bound.
- **Additional condition** · For the three-row classification take odd C and p&gt;P₀(N)=max(7,P(N),max&#95;{d|rad(2N)} h(Q(√−d))), P(1)=1. The general cofactor formula needs just a principal odd-height descent at prime p≥5. The separate dyadic obstruction applies to even C and every prime p≥5.
- **Input** · In the odd principal case the oriented integral pair gives C=L+M, X=LV², Y=MU² and the exact p²-prefactor corrections. Its ratio is a unit of order p or 2p at ordinary primes of the respective complementary factors. [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md)

**Conclusion under these assumptions**

Put h=L−M, g=hW, δ=&#91;p|h&#93;=&#91;p|g&#93;. The exact squarefree part of |W| is p^δ J with J the product of odd-multiplicity primes of g outside ph, and N'=sf(N p^δ J). Above P₀(N), W≡1 mod 8 and J=1. If δ=0 then W=w², L&gt;M and N'=N. If δ=1 then N'=Np and only (p=1 mod 8,W=pw²,L&gt;M) or (p=7 mod 8,W=−pw²,L&lt;M) can occur. Each ordinary prime of W has exact order 4p for α/β, even depth at least two in the large-index range, and at least one such prime exists there. Primes of h in the unindexed row, and all primes of LMC in the indexed rows, are squares modulo p. A bounded odd divisor on X transfers with full depth to L once p&gt;q+1. Above the cutoff the sign reversal and an unchanged invariant cannot coincide. At even C the oriented ratio has opposite dyadic depths indivisible by p, precluding the same extraction.

**Argument**

Compute the signed trace quotient and its valuations at 2,p, primes of both prefactors, the original cofactors and C. Use the norm-one reduction order, the fixed gap square class, and the binomial mod-eight residue. Apply Bilu–Hanrot–Voutier at index 4p to the actual pair; combine the signed square with quadratic reciprocity. Restore both original prefactor powers and compare the root fields. Separately take the ratio of the oriented ideals at even height.

**Why it mattered in the search**

Excludes indexed odd-height configurations with p=3 or 5 mod 8 above the cutoff, enforces a large square divisor on the gap in the remaining odd-height cases, and determines exactly where the larger input's prime can enter the smaller-summand theorem.

**What this argument left unresolved**

The candidate rows are necessary. When N'=N the smaller side inherits primes from the already smaller Y. When the old larger term supplies the new smaller prime and exponent, the field ramifies at p and its bound uses Np. A further original power on C, smoothness of a descended coordinate, or another uniform height argument remains unforced.

**Sources cited in the record** · [S313](../sources/s301.md#s313)

[Catalogue entry](../../research/catalogue/part-03.md#the-gap-invariant-after-extracting-the-height-power) · [Related note](../../proofs/ExtractedHeightGap.md) · [Lean (supporting steps)](../../lean/ExtractedHeightGap.lean) · [Computation (supporting steps)](../../scripts/verify_extracted_height_gap.gp) · [Source record (JSON)](../records/signed-gap-quotient-and-ordering-after-height-extraction.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ExtractedHeightGap.md](../../proofs/ExtractedHeightGap.md) — Proof of the formulas, all prime exceptions, reduction orders and full depths, signed ordering, ownership of powers and primes, ramification in the reversed ordering and dyadic obstruction.
- **Lean · support** · [ExtractedHeightGap.lean](../../lean/ExtractedHeightGap.lean) `Beal.ExtractedHeightGap.trace_factor` — Odd trace factorization over a commutative ring at every index. The same file checks odd&#95;trace&#95;mod&#95;eight, sign&#95;classes, product&#95;square&#95;class and dyadic&#95;obstruction. Orders and the arithmetic descent are proved in the written argument.
- **Computation · support** · [verify_extracted_height_gap.gp](../../scripts/verify_extracted_height_gap.gp) — Verifies exact orders and first depths at all ordinary primes of the seven cofactors. The order-28 control has v&#95;29(g)=v&#95;29(W)=2, a seventh-power height, and maximal exponent two on both summands. The independent dyadic control gives valuations ±5 in Q(√−15) with a cubed summand and height label seven; the summand 3 lacks a Beal label.
  - Seven specified primitive norms (p,L,M), the norm of (4618+i)^7, and the even height 125+3=2^7. PARI/GP 2.15.4.
- **Reference** · [doi.org](<https://doi.org/10.1515/crll.2001.080>) — Bilu–Hanrot–Voutier, Theorem 1.4, supplies a primitive divisor of the 4p-th term once 4p&gt;30. It supplies no valuation-one conclusion.

Recorded checks from the repository root

```sh
lake env lean lean/ExtractedHeightGap.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_extracted_height_gap.gp")'
```

</details>

**Uses**

- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)

**Extends**

- [Does extracting the height power give a smaller sum where the exponent bound applies?](gaps.md#the-gap-invariant-after-extracting-the-height-power)

**See also**

- [Does an odd divisor of the smaller summand bound its exponent at fixed gap squarefree part?](remainders.md#an-odd-prime-bounds-the-smaller-summand-exponent)

<a name="the-gap-invariant-after-extracting-the-height-power"></a>

### Does extracting the height power give a smaller sum where the exponent bound applies?

- **Setting** · Take a primitive X+Y=H=C^p in three nonunit whole powers, X&gt;Y&gt;1. Set g=X−Y and N=sf(XYHg). Fix N with all ranks, supports and placements allowed and with independent reduced exponents (4 or odd primes). The question includes a least-height counterexample, without requiring minimality for an exponent bound.
- **Additional condition** · The simple principal factorization is used first on the odd-height branch above the class-number cutoff. Oddness is a case restriction. For even C the ideal factor at 2 must be included before drawing any corresponding conclusion.
- **Input** · For odd C and large prime p, the oriented class is principal if p does not divide the class number of Q(√(−sf(X)sf(Y))). Its conjugate pair gives α^p=√X+i√Y, β=conjugate(α), C=L+M, X=LV², Y=MU². The known tests identify when p² corrects an original exponent on a prefactor. The possible quadratic fields are finite at fixed N. [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#a-common-integral-generator)
- **Input** · In any coprime positive sum, an actual odd divisor of a nonunit smaller summand that is a whole power bounds its exponent in terms of that divisor and the gap invariant of that sum. The height consequence applies to the original three-power input if one of its own labels is thereby bounded. [SmallerSummandRoots.md](../../proofs/SmallerSummandRoots.md#lowering-at-the-actual-prime)

**Unproved target**

Determine whether the height-root factorization produces a smaller coprime sum with gap invariant bounded in terms of the original N, a nonunit smaller summand retaining an original exponent and an actual odd divisor bounded in terms of N. Identify which of these conditions can hold together, including when the prime is supplied by the squarefree part of the original larger summand. Account for the separate even-height correction.

**Route considered**

Use the existing two complementary Lehmer power factors on the same integer point. On the odd principal branch factor g through L−M and the signed quotient (α^(2p)+β^(2p))/(α²+β²). Determine its primes, their full multiplicities using the squarefree g, its sign, and corrections at the index p and at 2. Recover sf(LMC|L−M|) and the ordering of L,M together, then test the actual whole exponent and its actual prime. At even height examine the known dyadic ideal correction.

**Why it mattered in the search**

A transfer at bounded invariant and bounded divisor would bound the surviving original exponent, hence give finitely many original heights for each fixed N on the covered placements. The smaller-summand exponent theorem uses only that one power. A descent by minimality requires three actual nonunit powers in the smaller sum. Finiteness at one N still allows isolated equalities and varying N.

**What this argument left unresolved**

For unbounded p, extracting the odd height cannot transfer a given bounded divisor on X to the smaller prefactor at bounded N'. At N'=N an independent bounded divisor of the smaller M already divides Y, and p|M can lose its original exponent. When L is smaller the available estimate uses Np. The true powers have yet to exclude these regimes, supply smoothness, or control a different corrected sum for even C. Uniform fixed-N finiteness and Beal remain open.

**Sources cited in the record** · [S575](../sources/s526.md#s575)

[Catalogue entry](../../research/catalogue/part-03.md#the-gap-invariant-after-extracting-the-height-power) · [Related note](../../proofs/ExtractedHeightGap.md) · [Source record (JSON)](../records/the-gap-invariant-after-extracting-the-height-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ExtractedHeightGap.md](../../proofs/ExtractedHeightGap.md) — The ordering and invariant are classified at every height above an effective p threshold. The only reversed ordering has p|g, p=7 mod 8 and N'=Np. The comparison field then ramifies at p. The odd-height extraction is obstructed at a split dyadic prime for even C.
- **Written argument · support** · [ExtractedHeightGap.md](../../proofs/ExtractedHeightGap.md#effective-subrange-with-a-smooth-descended-coordinate) — A fixed support on one descended coordinate gives an effective original height bound at bounded new invariant. Smoothness of the descended gap also controls the exceptional index.
- **Written argument · support** · [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#the-exact-power-test) — Determines the powers on both original prefactors and their complementary Lehmer factors for the odd principal height. It does not determine the gap class or the smaller prefactor for this transfer.
- **Written argument · support** · [QuadraticPowerDescent.md](../../proofs/QuadraticPowerDescent.md#even-right-base) — Gives the dyadic correction to the oriented height ideal and the distinct class-number alternative at even height.
- **Written argument · support** · [CompanionGapDenominators.md](../../proofs/CompanionGapDenominators.md#effective-cutoff-and-outstanding-case) — The controlled-second-denominator result identifies the new obstruction on g at large exponents and leaves the case of uncontrolled primes on both denominators.
- **Written argument · support** · [SmallerSummandRoots.md](../../proofs/SmallerSummandRoots.md) — Bounds the exponent of the smaller whole power using an actual odd divisor and the gap invariant. Only this one whole power is needed for the exponent estimate.
- **Reference** · [oskar-bordeaux.fr](<https://oskar-bordeaux.fr/handle/20.500.12278/166397?show=full>) — Bilu–Hanrot–Voutier give primitive divisors beyond index 30 for eligible Lehmer pairs. The order, index-prime exceptions and parity of every multiplicity used in the proposed transfer need separate checks.

</details>

**Uses**

- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)
- [Does an odd divisor of the smaller summand bound its exponent at fixed gap squarefree part?](remainders.md#an-odd-prime-bounds-the-smaller-summand-exponent)

**Extends**

- [Can an odd prime in the squarefree part of the larger summand or the height bound its exponent?](remainders.md#a-companion-exponent-from-the-gap-curve-denominators)

**See also**

- [Does one controlled second denominator give an effective companion exponent bound at fixed gap squarefree part?](remainders.md#a-companion-label-bound-with-a-controlled-second-pole)
- [Does one bounded label give finitely many primitive heights at a fixed gap square class?](gaps.md#one-bounded-label-gives-finite-heights-on-the-summand-gap-curve)
- [Do the squarefree parts of the two summands bound the exponent on an odd right base?](squares.md#right-exponent-from-two-squarefree-summand-parts)

<a name="different-trace-magnitudes-at-conjugate-gap-primes"></a>

### When do the same signed roots require different absolute traces at conjugate places?

- **Setting** · Take a positive primitive equality X=x^r&gt;Y=w^s&gt;1, X+Y=H=h^u. The three actual labels range independently over 4 and the odd primes. Set g=X−Y, N=sf(XYHg), d&#95;T=sf(T) and L=Q(√g,√X,√H). All heights, ranks, parity placements and base supports are permitted.
- **Additional condition** · Assume δ=sf(Y) is 1 or 2 and 3∤Y. An eligible prime is any rational ℓ≥5 dividing N. Each has exactly one owner among g,X,H at odd multiplicity.
- **Additional condition** · For the uniform sufficient condition assume an eligible endpoint prime ℓ≡7 mod 16 and s&gt;4P(N) in the rational-comparison range. For the individual-sign conclusion require B/C irrational on g or B/A irrational on H. The latter is automatic at such a height prime, and the gap condition follows at least height if δ=1.
- **Input** · Above the preceding fixed-N threshold each sign of the raw cubic on ±√g,√X,±√H admits a dyadic-level rational-eigenvalue Hilbert comparison. The modularity exception bound can be ineffective. [SquareSummandThree.md](../../proofs/SquareSummandThree.md#dyadic-level-and-rational-eigenvalues)

**Conclusion under these assumptions**

At that prime the four comparisons require at least two quadratic-twist classes. Under the irrationality condition, each individual sign has different absolute traces at two conjugate places of L over the same ℓ, so its comparison cannot even have Galois-invariant quadratic-twist class. More generally the individual conclusion holds at any eligible endpoint where √2 is in Fℓ and the two endpoint traces over the actual residue field differ in absolute value, with the same irrationality hypothesis.

**Argument**

The two prime-field endpoint traces are 0 and 4 mod 8 in some order. Their absolute values also differ after quadratic base change. An automorphism negating the nonvanishing root ratio exchanges the residues ±√2 at conjugate places for a fixed mark. Absolute traces of good quadratic twists coincide. Primitivity converts rationality of a root ratio to simultaneous integer squares; the least-height three-square descent handles δ=1.

**Why it mattered in the search**

A single qualifying divisor on a least input on the matched placement excludes all rational base changes up to quadratic twist for every sign. It can require targets native to L without assuming that rational Hilbert systems are elliptic.

**What this argument left unresolved**

An eligible prime 7 mod 16 is an extra hypothesis. On a surviving input the local calculations allow independent noninvariant Hilbert twist classes. They give no contradiction with the existence of a global three-power equality.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S057](../sources/s001.md#s057) [S085](../sources/s076.md#s085) [S137](../sources/s076.md#s137) [S141](../sources/s076.md#s141) [S160](../sources/s151.md#s160) [S279](../sources/s226.md#s279) [S291](../sources/s226.md#s291) [S295](../sources/s226.md#s295) [S301](../sources/s301.md#s301) [S316](../sources/s301.md#s316) [S332](../sources/s301.md#s332) [S452](../sources/s451.md#s452) [S596](../sources/s526.md#s596) [S613](../sources/s601.md#s613) [S614](../sources/s601.md#s614) [S631](../sources/s601.md#s631)

[Catalogue entry](../../research/catalogue/part-03.md#a-forced-odd-prime-in-the-global-gap-curve-comparison) · [Related note](../../proofs/GapPrimeTraces.md) · [Lean (supporting steps)](../../lean/GapPrimeTraces.lean) · [Computation (supporting steps)](../../scripts/verify_gap_prime_traces.gp) · [Source record (JSON)](../records/different-trace-magnitudes-at-conjugate-gap-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [GapPrimeTraces.md](../../proofs/GapPrimeTraces.md#when-the-comparison-must-vary-over-conjugate-places) — Proves the twist-class and conjugation implications, with the scope of the square descent.
- **Written argument · support** · [GapPrimeTraces.md](../../proofs/GapPrimeTraces.md#a-restriction-from-rational-halves-over-the-residue-field) — Proves the distinct absolute traces for every 7 mod 16 endpoint prime in both residue degrees.
- **Lean · support** · [GapPrimeTraces.lean](../../lean/GapPrimeTraces.lean) `Beal.GapPrimeTraces.conjugate_trace_magnitudes` — Proves the integer inequality of absolute quadratic-base-change traces in the indicated residue classes.
- **Written argument · support** · [SquareProductDescent.md](../../proofs/SquareProductDescent.md#the-split-descent) — Rules out simultaneous integer squareness of all three whole powers at least height by a strict descent or an all-height fourth-power exclusion.
- **Computation · support** · [verify_gap_prime_traces.gp](../../scripts/verify_gap_prime_traces.gp) — Replays the traces −4,8,4 at the actual gap prime 23, and shows that native forms can match all primes on a separate purely dyadic two-power family.
  - The existing matched-placement input X=6^13,Y=5^14 and the r=13,s=17 CRT control with v₁₁(H)=2. The family does not fix N or realize the third global power.

Recorded checks from the repository root

```sh
lake env lean lean/GapPrimeTraces.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_gap_prime_traces.gp")'
```

</details>

**Uses**

- [Which actual endpoint primes can match the four dyadic reference twists?](gaps.md#the-endpoint-trace-test-for-the-dyadic-twist)
- [Can a primitive Beal equality in three squares have minimum height?](squares.md#descent-from-a-primitive-equality-in-three-squares)

**Extends**

- [Can an odd prime forced by the squarefree parts distinguish the global comparisons?](squares.md#a-forced-odd-prime-in-the-global-gap-curve-comparison)

**See also**

- [Which elliptic targets can realize the marked trace and the dyadic inertia?](squares.md#elliptic-targets-for-the-marked-trace-at-three)

<a name="odd-primes-of-the-gap-invariant-in-every-placement"></a>

### Where does the squarefree gap invariant force an odd prime above three?

- **Setting** · Take a positive primitive equality X=x^r&gt;Y=w^s&gt;1, X+Y=H=h^u. The three actual labels range independently over 4 and the odd primes. Set g=X−Y, N=sf(XYHg), d&#95;T=sf(T) and L=Q(√g,√X,√H). All heights, ranks, parity placements and base supports are permitted.
- **Additional condition** · Assume δ=sf(Y) is 1 or 2 and 3∤Y. An eligible prime is any rational ℓ≥5 dividing N. Each has exactly one owner among g,X,H at odd multiplicity.

**Conclusion under these assumptions**

At every height there is an eligible prime. Even X supplies one on g, and if 6|X one there is 3 mod 4. Even H supplies one on X and also one on g for v₂(H)≥4. No eligible endpoint in the even-height case requires v₂(H)=3, d&#95;g=6, d&#95;H=2. For even Y the unique odd radicand 2 mod 3 supplies a prime 2 mod 3. If the common residue of the radicands modulo 8 is 5 or 7 all three supply primes; for residue 3 at least two do. Absence of an eligible prime on both endpoints for even Y is equivalent to g,H both being squares.

**Argument**

Use the dyadic depth of the unique even whole power, residues of an odd integer and its squarefree part modulo 8, the complete progression modulo 3 and primitivity at every odd prime.

**Why it mattered in the search**

The equality gives an actual good prime among the divisors of fixed N for the signed modular comparison, in every placement. This need not be a gap or height prime when Y is even.

**What this argument left unresolved**

The least prime of a particular finer residue class is not supplied. Whether the trace at an actual forced prime distinguishes a particular target requires its marked point count.

**Possible sources in related files** · [S057](../sources/s001.md#s057) [S085](../sources/s076.md#s085) [S160](../sources/s151.md#s160)

[Catalogue entry](../../research/catalogue/part-03.md#a-forced-odd-prime-in-the-global-gap-curve-comparison) · [Related note](../../proofs/GapPrimeTraces.md) · [Lean (supporting steps)](../../lean/GapPrimeTraces.lean) · [Source record (JSON)](../records/odd-primes-of-the-gap-invariant-in-every-placement.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [GapPrimeTraces.md](../../proofs/GapPrimeTraces.md#which-radicand-supplies-a-prime) — Gives the full placement argument, the exceptional depth-three square classes and the independent modulo-three proof for even Y.
- **Lean · support** · [GapPrimeTraces.lean](../../lean/GapPrimeTraces.lean) `Beal.GapPrimeTraces.odd_square_at_twenty_four` — Checks the two residues ±1 of an odd square unit and its negative modulo 24 in the placement 6|X.

Recorded checks from the repository root

```sh
lake env lean lean/GapPrimeTraces.lean
```

</details>

**Extends**

- [Can an odd prime forced by the squarefree parts distinguish the global comparisons?](squares.md#a-forced-odd-prime-in-the-global-gap-curve-comparison)

**See also**

- [Can a two-torsion translate of the detecting point be a rational double?](gaps.md#no-rational-half-on-the-summand-gap-curve)

<a name="the-endpoint-trace-test-for-the-dyadic-twist"></a>

### Which actual endpoint primes can match the four dyadic reference twists?

- **Setting** · Take a positive primitive equality X=x^r&gt;Y=w^s&gt;1, X+Y=H=h^u. The three actual labels range independently over 4 and the odd primes. Set g=X−Y, N=sf(XYHg), d&#95;T=sf(T) and L=Q(√g,√X,√H). All heights, ranks, parity placements and base supports are permitted.
- **Additional condition** · Assume δ=sf(Y) is 1 or 2 and 3∤Y. An eligible prime is any rational ℓ≥5 dividing N. Each has exactly one owner among g,X,H at odd multiplicity.
- **Input** · With d=−(A+C)/2 and τ=B/d, F is the d-twist of Gτ. If 6|X and v₂(X)≥8, the d-twist of E₀:y²=x³+2x²+2x already matches the conductor and full local s-torsion at 2 and 3 in the published range. This last placement is an extra condition for using that same candidate at all primes. [SquareSummandThree.md](../../proofs/SquareSummandThree.md#a-twist-supplied-by-the-integer-point)

**Conclusion under these assumptions**

At X-primes the marked traces and their respective reference traces agree. At an eligible endpoint prime the four specified twists pass at all places and signs exactly when a₀(k)=aₜ(k)=a₋ₜ(k), t²=2, with k=Fℓ(√2) on g and Fℓ(√2,√−1) on H. This forces ℓ≡±1 mod 16 and 2 to be a fourth power modulo ℓ. Thus on 6|X, v₂(X)≥8, large s, survival of the whole reference tuple requires d&#95;g≡47 and d&#95;H≡1 mod 48, and an actual 15 mod 16 prime of odd multiplicity on g with all three traces equal over Fℓ. For s&gt;4P(N) these exact trace tests equal the residual tests at the primes in question.

**Argument**

Determine the unramified and ramified parts of the multiquadratic local field. Cancel the same unit twist in each trace comparison. Use the square criterion for halving a rational 2-point, the norm on units of Fℓ², eighth and sixteenth roots of unity, and the quadratic base-change formula for Frobenius.

**Why it mattered in the search**

This removes an explicit modular comparison tuple on a range of genuine three-power inputs selected by their own squarefree allocations. The test at every qualifying prime is computable for each allocation. Other tuples remain.

**What this argument left unresolved**

Passing the mod-16 and fourth-power filter does not establish trace equality. Passing all the exact finite tests does not establish a global residual isomorphism. The owner arithmetic and the higher powers have not forced every possible comparison to fail.

**Sources cited in the record** · [S160](../sources/s151.md#s160)

[Catalogue entry](../../research/catalogue/part-03.md#a-forced-odd-prime-in-the-global-gap-curve-comparison) · [Related note](../../proofs/GapPrimeTraces.md) · [Lean (supporting steps)](../../lean/GapPrimeTraces.lean) · [Computation (supporting steps)](../../scripts/verify_gap_prime_traces.gp) · [Source record (JSON)](../records/the-endpoint-trace-test-for-the-dyadic-twist.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [GapPrimeTraces.md](../../proofs/GapPrimeTraces.md) — Proves the exact criterion including both signs, residue degrees, twisting characters, congruence restrictions and joint squarefree consequence.
- **Lean · support** · [GapPrimeTraces.lean](../../lean/GapPrimeTraces.lean) `Beal.GapPrimeTraces.endpoint_parameter` — The progression identity at a vanishing endpoint gives τ²=2.
- **Lean · support** · [GapPrimeTraces.lean](../../lean/GapPrimeTraces.lean) `Beal.GapPrimeTraces.endpoint_cubic` — Specializes the family to x(x+2)(x−t).
- **Lean · support** · [GapPrimeTraces.lean](../../lean/GapPrimeTraces.lean) `Beal.GapPrimeTraces.split_edge` — Checks the identity giving the square class of 2+t at a prime split in the eighth cyclotomic field.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1702.02255#page=2>) — Bekker–Zarhin, Theorem 2.1 on halving points over a field of characteristic different from two, including 2-torsion on a split cubic.
- **Computation · support** · [verify_gap_prime_traces.gp](../../scripts/verify_gap_prime_traces.gp) — Checks the trace and twist formula on the entire eligible support of this two-power input. No prime passes all four twists in this particular control.
  - X=6^13, Y=5^14, all six eligible primes and eight root sign choices at each. The height has 31-adic valuation one.

Recorded checks from the repository root

```sh
lake env lean lean/GapPrimeTraces.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_gap_prime_traces.gp")'
```

</details>

**Uses**

- [Can the actual roots supply a non-CM target matching at two and three for every sign?](squares.md#a-matching-twist-for-the-even-larger-summand)

**Extends**

- [Can an odd prime forced by the squarefree parts distinguish the global comparisons?](squares.md#a-forced-odd-prime-in-the-global-gap-curve-comparison)

**See also**

- [Where does the squarefree gap invariant force an odd prime above three?](gaps.md#odd-primes-of-the-gap-invariant-in-every-placement)

<a name="height-from-any-base-with-bounded-median"></a>

### Does bounding the median label give an effective height cutoff from the prime divisors of any one base?

- **Setting** · Take any primitive positive A^r+B^s=C^u=H with integer labels ≥3. Primitivity and the unit cases give pairwise coprime bases greater than one.
- **Additional condition** · Fix integers K≥3 and B₀≥2. The median label is at most K and at least one base is supported on primes ≤B₀. Multiplicities and the other two supports are free.

**Conclusion under these assumptions**

Under these hypotheses H is bounded by an explicit integer function of K and B₀ for every placement of the chosen base, with no size or radical condition on the equality.

**Argument**

Write the chosen term as WD^k with k≤K a companion label and W≤rad(U)^(k−1). Over the rational S-integers for the actual primes of U the polynomial ±W±T^k has k simple roots and the right side is a unit multiplier times a nonunit mth power. The exponent bound followed by the reduced-fraction height bound controls the original largest term for every sign choice.

**Why it mattered in the search**

The fixed-right-base height theorem extends to a smooth summand even when the bounded companion label is odd. This gives an effective finite search while the third label and both companion prime supports vary.

**What this argument left unresolved**

Neither K nor the least largest base prime has a known absolute bound for all Beal equalities. The indicated finite searches have not been performed.

**Sources cited in the record** · [S206](../sources/s151.md#s206)

[Read the note](../../proofs/PerfectPowerGap.md#a-height-cutoff-from-any-one-base) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/height-from-any-base-with-bounded-median.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-height-cutoff-from-any-one-base) — Gives a computable integer cutoff for every K and B₀, with the actual prime support used before monotone enlargement of the numerical constants.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=4>) — Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha, Theorem 2.1(ii), formula (2.9), and Theorem 2.2 supply the bounds on h(x) and m. The multiplier enters through its S-norm, which is one here.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.power_gap_signed_normalization` — The signed polynomial identity for arbitrary rational coefficients and nonzero denominator.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.power_gap_signed_height_recovery` — Bounds H by (1+W)max(V,D)^k for each possible largest term.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Extends**

- [When does the radical of the right base bound the height effectively?](gaps.md#when-the-right-hand-primes-give-a-finite-search)

**See also**

- [Can the prime factors of any one base bound the height when the radical estimate fails?](gaps.md#height-from-one-base-on-the-radical-exceptions)

<a name="height-from-one-base-at-bounded-catalan-degree"></a>

### When do the two normalized Catalan roots give a uniform height cutoff?

- **Setting** · Choose any term N=U^a in a primitive positive reduced equality of height H and write the companions as V^k,Y^m. All multiplicities and placements are free. Put b=gcd of vℓ(N) over ℓ|U and d(i,j)=lcm(i,j)/gcd(lcm(i,j),b).
- **Additional condition** · For fixed integers B₀≥2,D₀≥1, every prime of U is at most B₀ and d(p,q)≤D₀, where p=k and q=m with each label 4 replaced by 2. The case of two fourth powers needs only the prime cutoff.
- **Input** · The signed superelliptic bound at a bounded companion label handles two fourth powers without reducing both indices to 2. [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-height-cutoff-from-any-one-base)

**Conclusion under these assumptions**

The height H is bounded by a computable function of B₀,D₀, with no restriction on the radical or the companion supports. In particular, when lcm(k,m) divides b there is a B₀-only cutoff even when all three labels are independently large. The least degree for the two literal normalized roots is d(k,m).

**Argument**

Recover N^(1/lcm(k,m)) by Bézout and use both norm divisibilities at all denominator primes. Reduce the radicand prime by prime and bound the discriminant, archimedean places, prime norms and their product. Apply Koymans (1.2)–(1.3) to the nontorsion S-integers and use exact rational heights. Use the earlier bound separately if prime reduction would yield (2,2).

**Why it mattered in the search**

This gives a finite search on a family beyond the bounded-median hypothesis. For two distinct companion primes above max(4,D₀), bounded degree occurs precisely when N is a power of both indices. An unbounded-height sequence with one uniformly smooth base must have unbounded degree there, with an effective threshold for each degree bound.

**What this argument left unresolved**

The finite range has not been evaluated or discharged. No bound for the joint degree in terms of B₀ alone is supplied in the distinct-prime case. All three base supports may grow in the full conjecture.

**Sources cited in the record** · [S091](../sources/s076.md#s091)

[Read the note](../../proofs/PerfectPowerGap.md#a-catalan-cutoff-when-both-companion-exponents-vary) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/height-from-one-base-at-bounded-catalan-degree.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-catalan-cutoff-when-both-companion-exponents-vary) — Proves the sharp degree formula for the specified radicals in every placement and gives the uniform majorants and height recovery for all reduced labels in the theorem, including the rational-field case with unbounded companion primes.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.catalan_joint_norm_degree, Beal.catalan_unabsorbed_prime` — For any finite valuation set, verifies that the two per-place norm divisibilities are equivalent to the predicted degree divisor. Also proves that a prime factor of the lcm absent from the multiplicity gcd divides the residual degree.
- **Reference** · [arxiv.org](<https://arxiv.org/html/1610.06440v1#S1>) — Koymans, Theorem 1.1, inequalities (1.2) and (1.3) for prime indices and (4.1) for the signed S-integral equation with nonzero nontorsion coordinates and product of the indices greater than four.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Does bounding the median label give an effective height cutoff from the prime divisors of any one base?](gaps.md#height-from-any-base-with-bounded-median)

**See also**

- [Can the primes of one base bound the height when both companion exponents grow?](gaps.md#height-from-one-base-with-varying-companion-exponents)

<a name="height-from-one-base-on-the-radical-exceptions"></a>

### Can the prime factors of any one base bound the height when the radical estimate fails?

- **Setting** · Consider any primitive positive A^r+B^s=C^u=H with integer labels r,s,u≥3 and R=rad(ABC). Allow all placements, heights and base multiplicities. Each base exceeds one. Write P(D) for the largest prime divisor of D and put P&#42;=min(P(A),P(B),P(C)).
- **Additional condition** · Test the implication on candidates that fail R^156&lt;H^103. There is no a priori upper bound on P&#42;. For a chosen threshold B₀, the additional hypothesis P&#42;≤B₀ means at least one base uses only primes ≤B₀.
- **Input** · For the original application to least-height candidates with reduced labels, failure requires one of three exceptional sets of sorted labels and rules out a rational half. The height proof also applies directly before exponent reduction and at any height. [part-06.md](../../research/catalogue/part-06.md#the-radical-on-the-rational-half-branch)

**Conclusion under these assumptions**

For every primitive positive equality of height H with integer labels ≥3 and H^103≤R^156, H≤F(P&#42;), where the written proof gives an explicit integer function. For each chosen base U whose two companions are not both labelled 3, H&lt;rad(U)^13. Both conclusions allow every placement, all prime multiplicities and unrestricted companion bases.

**Argument**

For a chosen base U, the two companion roots contribute at most H^(7/12) to the radical, strictly, whenever one label exceeds three. Subtract 7/12 from 103/156. For two cube labels write U^a=WD³. Apply the published simple-root height bound over the rationals to ±W±(V/D)³=D^(−3)Y³. Primitivity makes V/D reduced. Its numerator and denominator recover H in each signed placement.

**Why it mattered in the search**

For each cutoff on P&#42; there are only effectively finitely many radical exceptions to check. Along any sequence of exceptions whose heights tend to infinity, the largest prime in each of the three bases must tend to infinity.

**What this argument left unresolved**

No absolute bound on P&#42; is known. Growing primes in all three bases, the unsearched finite ranges for a fixed P&#42;, and the complementary radical regime remain unresolved.

**Sources cited in the record** · [S206](../sources/s151.md#s206)

[Read the note](../../proofs/PerfectPowerGap.md#a-height-cutoff-from-any-one-base) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/height-from-one-base-on-the-radical-exceptions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-height-cutoff-from-any-one-base) — Gives the polynomial cutoff and a separate explicit integer F for arbitrary placements of the two cube companions. Includes the unbounded label on the smooth term, every choice attaining P&#42;, and the finite-search implication.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.power_gap_radical_exception_cutoff` — Derives H&lt;ρ^13 over the naturals from H^103≤R^156, R≤ρVY and the strict/nonstrict cube and fourth-power companion bounds in either order.
- **Written argument · support** · [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition) — The three exceptional sets yield the two bounded labels without choosing a numerical signature or capping the third exponent.
- **Written argument · support** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#bounding-the-height-from-the-right-base) — For fixed degree of a summand, the radical of the right base bounds the height effectively via a polynomial with simple roots and an S-unit multiplier.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=4>) — Bérczes–Bugeaud–Győry–Mello–Ostafe–Sha, Theorems 2.1 and 2.2, give bounds for solutions and exponents of superelliptic equations over S-integers under their stated hypotheses.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Extends**

- [When does the radical of the right base bound the height effectively?](gaps.md#when-the-right-hand-primes-give-a-finite-search)

**See also**

- [Which reduced signatures can escape the radical margin 1/156?](witness.md#reciprocal-radical-partition)
- [Does a rational half force a uniform radical bound below two thirds?](support.md#radical-bound-on-the-rational-half-branch)
- [What are the height, ideal norms and rational-prime contributions of the smaller products at the four conjugate halves?](cubes.md#quartic-half-norms-and-ramification)

<a name="height-from-one-base-opposite-equal-exponents"></a>

### Do the primes of one base give a height cutoff when the other two exponents coincide?

- **Setting** · Take any primitive positive reduced equality A^r+B^s=C^u=H. Choose a term N=U^a whose companions have equal reduced labels t, so they are V^t and Y^t. All placements, base prime multiplicities and labels a are allowed.
- **Additional condition** · Fix B₀≥2 and suppose every prime divisor of U is at most B₀. No restriction is placed on the other two prime supports or the radical of ABC.

**Conclusion under these assumptions**

If t is odd, an actual prime divisor of U exceeds t. There is an effective F(B₀) with H≤F(B₀) for every common reduced label t, including 4.

**Argument**

For an odd t use a primitive divisor of V^(2t)−Y^(2t) in the sum case and of V^t−Y^t in the difference case, interchanging the distinct bases if necessary. Its order is 2t or t and it divides U. The bases are coprime and both exceed one. The median of the three labels is t, so use the bounded-median theorem with K=max(4,B₀).

**Why it mattered in the search**

On this family the equation supplies the bound on the common exponent needed for the one-base height theorem. The cutoff requires no bound on the degree of the two Catalan roots.

**What this argument left unresolved**

The finite search has not been carried out. The other two labels may be distinct, and the largest prime of U has no absolute upper bound.

**Sources cited in the record** · [S842](../sources/s826.md#s842)

[Read the note](../../proofs/PerfectPowerGap.md#a-catalan-cutoff-when-both-companion-exponents-vary) · [Source record (JSON)](../records/height-from-one-base-opposite-equal-exponents.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-catalan-cutoff-when-both-companion-exponents-vary) — The coverage and obstruction paragraph proves the prime-divisor conclusion in both signed placements and applies the preceding height cutoff. The fourth-power case is included directly at median four.
- **Written argument · support** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-height-cutoff-from-any-one-base) — Supplies an explicit height cutoff for bounded median and bounded primes of any chosen base, independently of its placement.
- **Reference** · [zenodo.org](<https://zenodo.org/records/2131326>) — Zsigmondy's primitive-divisor theorem for the difference of coprime powers. The index is at least three and both bases exceed one, excluding its exceptional cases.

</details>

**Uses**

- [Does bounding the median label give an effective height cutoff from the prime divisors of any one base?](gaps.md#height-from-any-base-with-bounded-median)

**See also**

- [Can the primes of one base bound the height when both companion exponents grow?](gaps.md#height-from-one-base-with-varying-companion-exponents)

<a name="height-from-one-base-with-varying-companion-exponents"></a>

### Can the primes of one base bound the height when both companion exponents grow?

- **Setting** · Take any primitive positive A^r+B^s=C^u=H. The three reduced labels independently range over 4 and the odd primes. Choose any term N=U^a, write the other two as V^k and Y^m and allow every placement and all prime multiplicities.
- **Additional condition** · Fix B₀≥2 and suppose each prime dividing the chosen U is at most B₀. No bound is imposed on k, m, the other bases, the radical of ABC or the degree of a number field.
- **Input** · The one-base cutoff holds at any radical for bounded median label, and holds for unrestricted labels on the branch H^103≤rad(ABC)^156. [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-height-cutoff-from-any-one-base)

**Proposed statement left undecided**

There is an effectively computable F such that every equality under these hypotheses has H≤F(B₀). Test whether exact normalization to a Catalan equation over S-integers supplies this bound.

**What was tried**

Use norms at every divisor of N to compute the minimum joint field degree. Apply Koymans's signed equation (4.1) with the actual places over U and recover the largest original term from the heights of the reduced rational powers. Test the discriminant and local solubility at two on a family with all three prime labels varying.

**Why it mattered in the search**

This would give an effective finite search from the primes of a single base with both companion labels free, including the complementary radical regime. No absolute bound on the least of the largest primes of the three bases is known.

**What this argument left unresolved**

For distinct unbounded companions the equality supplies the common denominator N, but there is no bound here on the uncancelled degree at that same smooth base. A uniform estimate for these special Catalan points, or independent control of the degree or labels, would be needed. The rational case has an effective cutoff even for unbounded companion labels. If all three bases acquire larger primes that cutoff also varies.

**Sources cited in the record** · [S158](../sources/s151.md#s158)

[Read the note](../../proofs/PerfectPowerGap.md#a-catalan-cutoff-when-both-companion-exponents-vary) · [Source record (JSON)](../records/height-from-one-base-with-varying-companion-exponents.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-catalan-cutoff-when-both-companion-exponents-vary) — With n=lcm(k,m) and b=gcd of the prime valuations of N, the positive roots attain degree d=n/gcd(n,b), which divides the degree of every choice of roots. At U=2 and three distinct odd prime labels the exact degree is km, the prime norm parameters are both two, and the discriminant is divisible by 2^(km−1). The size inequalities and the local equation at two permit these parameters to grow. No global integer root is asserted on this control.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1610.06440#page=2>) — Koymans, Theorem 1.1, bounds prime exponents and heights of nontorsion solutions of the Catalan equation in a fixed ring of S-integers. Applying the result here requires tracking the field, places, signs and the fourth-power label.
- **Written argument · support** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-height-cutoff-from-any-one-base) — The earlier signed rational normalization recovers H from reduced fractions when a companion label is controlled.

</details>

**Extends**

- [Does bounding the median label give an effective height cutoff from the prime divisors of any one base?](gaps.md#height-from-any-base-with-bounded-median)
- [Can the prime factors of any one base bound the height when the radical estimate fails?](gaps.md#height-from-one-base-on-the-radical-exceptions)

**See also**

- [Can a power S-unit equation bound the height as the base primes vary?](support.md#height-from-a-power-s-unit-equation)

<a name="prime-divisor-growth-on-the-radical-exceptions"></a>

### How large a prime divisor must each base have when the radical estimate fails?

- **Setting** · Take any positive primitive A^r+B^s=C^u=H with all integer labels ≥3. For each base U write P for its largest prime divisor and w for its number of distinct prime divisors. Allow all three supports, all exponent labels and every multiplicity to vary.
- **Additional condition** · The equality satisfies H^103≤rad(ABC)^156.
- **Input** · The primes in any one base bound the height effectively on this branch. In particular H&lt;rad(U)^13 whenever either of the two companion labels is at least four. [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-height-cutoff-from-any-one-base)

**Conclusion under these assumptions**

An effective absolute D≥2 gives log H≤D^w(P∏&#95;{ℓ|U}log ℓ)² for every base U. Hence the proposed log log H inequality holds with K=2+log D/log 2. For every 0&lt;c&lt;1/2 all three P exceed c log₂H log₃H/log₄H above an effective height depending only on c. Here logⱼ denotes j-fold natural logarithm. With w≤W the bound strengthens to P≫&#95;W √(log H)/(log₂H)^W. If a companion label exceeds three then P&gt;max{H^(1/(13w)),log H/14} at every height.

**Argument**

For a companion label above three, use H&lt;rad(U)^13. Otherwise represent U^a by x³+y³ at coprime signed integers. For a difference of cubes the represented value exceeds H^(2/3). Apply the fixed binary form theorem with splitting degree two to its entire set of prime divisors. The product bound handles small heights. An explicit prime-counting estimate and monotone inversion yield the unrestricted coefficient, and keeping w in the product yields the sparse-support rate.

**Why it mattered in the search**

Even one base growing below the stated rate prevents unbounded radical-exception heights in that range. The bounds hold simultaneously in all three bases while every prime, multiplicity and exponent is free.

**What this argument left unresolved**

The inequalities permit all three largest primes to grow together. Existence of any such equality remains open. No absolute height cutoff or exclusion of an entire Beal signature follows. The effective constants have not been evaluated numerically. The statement about every base requires the radical hypothesis. The binary form estimate on a chosen base opposite two cubes holds independently of it.

**Sources cited in the record** · [S309](../sources/s301.md#s309) [S442](../sources/s376.md#s442)

[Read the note](../../proofs/PerfectPowerGap.md#prime-growth-in-each-base-on-the-radical-exceptions) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/prime-divisor-growth-on-the-radical-exceptions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#prime-growth-in-each-base-on-the-radical-exceptions) — Proves the product inequality, the proposed all-height bound, the effective large-height threshold for each c&lt;1/2 and the stronger estimates for sparse prime factors. Checks the signed primitive representations, splitting field, threshold transfer and constants independently of all supports and labels.
- **Written argument · support** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-height-cutoff-from-any-one-base) — An explicit cutoff depending on P and a separate elementary bound involving rad(U) when a companion label exceeds three.
- **Reference** · [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/BuEvGy-AAdef.pdf#page=34>) — Bugeaud–Evertse–Győry, Acta Arithmetica 184 (2018), Theorem 2.10 (2.14) and Corollary 7.1 (7.1)–(7.2). The effective constants depend only on the fixed form x³+y³. The sharper product estimate (2.14) applies at every nonzero primitive value.
- **Reference** · [doi.org](<https://doi.org/10.1215/ijm/1255631807>) — Rosser–Schoenfeld, Theorems 1 and 9. Bounds (3.2) and (3.32) give the leading large-height comparison and the all-height noncubic-companion estimate.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.prime_growth_cube_form_split` — The three linear factors multiply to the binary cubic over any commutative ring at a root of Φ₃.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.prime_growth_cube_value_height` — For natural inputs, H²≤N³ both when N=H≥1 and when N is the positive difference of two cubes with larger cube H.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.prime_growth_few_factors` — The real inequality replacing log P by log log H in the square-root bound, retaining the actual number w of prime factors. The published arithmetic estimates and unrestricted inversion are in the written proof.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Extends**

- [Can the prime factors of any one base bound the height when the radical estimate fails?](gaps.md#height-from-one-base-on-the-radical-exceptions)

**See also**

- [Does bounding the median label give an effective height cutoff from the prime divisors of any one base?](gaps.md#height-from-any-base-with-bounded-median)

<a name="two-bounded-exponents-when-a-prime-label-is-shared"></a>

### Does the squarefree part bound two exponents when two terms share an odd prime exponent?

- **Setting** · Let X+Y=H be any primitive positive equality of three nonunit whole powers of exponents greater than two, including a hypothetical least-height counterexample. Let D be the positive squarefree part of XYH. All actual reduced labels, positions, prime supports and heights are allowed.
- **Additional condition** · At least two distinct terms admit the same odd prime exponent p. They may supply other exponents. The complementary term has its own actual reduced exponent s, either 4 or an odd prime. There is no requirement that p divides a companion base.
- **Input** · Two bounded labels on distinct terms imply finitely many heights per fixed D by projection to signed hyperbolic equations. [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff)

**Unproved target**

There is a computable function M(D) such that each equality on the shared-exponent branch admits reduced labels at most M(D) on two distinct terms. The two labels need not coincide or be the largest labels on their terms.

**Route considered**

Normalize the equation on the original integers to W^s=a^p−b^p. For a large shared p, require the true s-th power on p^epsilon(a−b) and the true lcm(2,s)-th power on Φ&#95;p(a,b)/p^epsilon simultaneously. Test whether Gauss's quadratic conjugate factors yield a uniform bound or an additional global obstruction after common ideals, units and signs are accounted for. Check whether adjoining a missing root on a pair with disjoint labels gives new rational information.

**Why it mattered in the search**

Bounding any one shared prime proves the two-label conclusion for that input. This would give fixed-D finiteness for the entire shared-odd-exponent branch, including pairs across opposite sides and any independently varying third label. An isolated equality inside a finite family and equalities with no shared odd exponent remain possible.

**What this argument left unresolved**

Above both cutoffs every odd prime on the shared inputs exceeds max(163,P(D)). The earlier cofactor restrictions also hold. If the third term is even, the shared p≥5 must divide it. For an odd third term it must avoid that term and its even shared root is divisible by 8. The signed squarefree residue tests must hold for p≡3 mod 4. Independent odd third labels s≥5 distinct from p remain. Even after principalization, there is no bound here uniform in p,s for the same integral Gauss generator with p^ε(a−b)=u^s and the fixed square classes. The universal two-label question stays open, as does the branch with no shared odd exponent.

**Sources cited in the record** · [S547](../sources/s526.md#s547)

[Catalogue entry](../../research/catalogue/part-02.md#two-exponents-when-a-prime-label-is-shared) · [Related note](../../proofs/PerfectPowerGap.md) · [Source record (JSON)](../records/two-bounded-exponents-when-a-prime-label-is-shared.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-02.md](../../research/catalogue/part-02.md#two-exponents-when-a-prime-label-is-shared) — For every signed placement with a shared odd prime p&gt;2D, gives the simultaneous exact powers with prime correction epsilon determined by p dividing a−b. The proof uses both global powers, the third whole-power exponent, and even valuation away from D.
- **Reference** · [maths-people.anu.edu.au](<https://maths-people.anu.edu.au/~brent/pd/rpb135.pdf#page=1>) — Gauss's polynomial identity, homogenized in the two integer bases, gives the two conjugate quadratic factors. The identity by itself gives no upper bound for p or s.
- **Written argument · support** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-catalan-cutoff-when-both-companion-exponents-vary) — The previous height cutoff opposite two equal exponents assumes a bound on all primes of the remaining base. The present question leaves those primes unrestricted.
- **Written argument · support** · [SharedPrimeGauss.md](../../proofs/SharedPrimeGauss.md#an-odd-multiplicity-prime-on-the-third-term) — An odd-multiplicity prime on the third term gives p≤(P(D)−1)/2 on the proved parity, depth, common-index and coefficient-residue ranges. This bounds two genuine labels at all heights on this union.
- **Written argument · support** · [SharedPrimeGauss.md](../../proofs/SharedPrimeGauss.md#what-remains-with-or-without-the-shared-root) — The normalized Gauss ideals are conjugate tth powers and the elements are signed squares. A nonprincipal higher ideal root or a real unit can remain. Both norm projections of an adjoined missing root duplicate the third power.
- **Written argument · support** · [SharedPrimeGauss.md](../../proofs/SharedPrimeGauss.md#residues-from-both-integer-factors) — Using the true third exponent s on the linear and cyclotomic factors gives an sth-power test for p on the whole |ab| whenever p|W and s≠p. The two-power control distinguishes all the tested modular roots from the third integer power.
- **Written argument · support** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#a-bounded-label-from-a-removed-prime) — A different effective bound for the shared label holds whenever either shared term has an odd prime divisor at most max(163,P(D)). The multiplicative trace at that divisor bounds p on a minimal square-target level dividing 2^8 D&#95;odd².

</details>

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Does the squarefree part bound two exponents when every large exponent divides another term?](support.md#two-exponents-when-every-large-label-divides-a-companion)
- [What prime divisor congruence is forced when an odd prime divides both left exponents?](signatures.md#two-right-base-primes-at-a-shared-odd-exponent)
- [Do the primes of one base give a height cutoff when the other two exponents coincide?](gaps.md#height-from-one-base-opposite-equal-exponents)
- [Must a shared exponent survive when the factors of 2 and 3 are restored?](remainders.md#shared-exponent-on-two-whole-terms)

<a name="when-the-right-hand-primes-give-a-finite-search"></a>

### When does the radical of the right base bound the height effectively?

- **Setting** · Write A^r+B^s=C^u=H for a positive primitive equality with all exponents at least three and R=rad(C).
- **Additional condition** · Fix one left exponent, or fix a rational δ in (0,1) and require the smaller summand to be at most H^(1−δ).

**Conclusion under these assumptions**

In the first case log H is explicitly bounded by L&#95;r(R) after exchanging summands if needed. In the second it is bounded by U(R,δ) while all three exponents vary.

**Argument**

Extract an rth power from H in the S-integer equation for fixed r and use explicit gap and superelliptic bounds in the two regimes.

**Why it mattered in the search**

These conditions reduce the problem to an effective finite search for the specified parameters.

**What this argument left unresolved**

The right radical is free in the full conjecture, and summands of comparable size need not meet a fixed gap condition.

**Possible sources in related files** · [S091](../sources/s076.md#s091) [S206](../sources/s151.md#s206) [S269](../sources/s226.md#s269) [S316](../sources/s301.md#s316) [S442](../sources/s376.md#s442) [S456](../sources/s451.md#s456) [S618](../sources/s601.md#s618) [S725](../sources/s676.md#s725) [S791](../sources/s751.md#s791)

[Catalogue entry](../../research/catalogue/part-09.md#when-the-right-hand-primes-give-a-finite-search) · [Related note](../../proofs/PerfectPowerGap.md) · [Source record (JSON)](../records/when-the-right-hand-primes-give-a-finite-search.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md) — In the first case log H is explicitly bounded by L&#95;r(R) after exchanging summands if needed. In the second it is bounded by U(R,δ) while all three exponents vary.

</details>

<a name="first-dyadic-digit-on-the-summand-gap-curve"></a>

### Which rational classes give a height-independent even depth on a fixed gap curve?

- **Setting** · For every positive squarefree N with positive rational rank ρ, take the rational subgroup Γ of {O}∪{|x|₂&gt;2} on y²=x³−N²x. Define μ as the least valuation of a nonzero elliptic logarithm on Γ, and χ as its first normalized binary digit on Γ/2Γ. For an application take the detecting point of an actual primitive equality with any even power E=w^s.
- **Input** · The local logarithm maps this subgroup over ℚ₂ isomorphically to 2ℤ₂, with twice its valuation equal to the abscissa pole depth. [arxiv.org](<https://arxiv.org/pdf/1208.2693#page=8>)
- **Input** · Every such detecting point is outside twice the rational group even after any rational two-torsion translation. [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#rational-halves)

**Conclusion under these assumptions**

Every representative of χ=1 has pole depth 2μ. Each χ=0 class attains every logarithm valuation h≥μ+1. All 2^(ρ−1)−1 nonzero χ=0 classes are outside 2G+G&#91;2&#93;. For an equality with χ=1, automatically so at rank one, v₂(E)=2μ+v₂(N)+1&#95;{E=H}.

**Argument**

Use density of integer multiples of a minimally valued logarithm. A local half in the dyadic subgroup of a rational double is rational because all geometric two-torsion is rational. Nonzero rational two-torsion has no local half. In rank one remove factors of two within Γ until the point is an odd multiple of a generator.

**Why it mattered in the search**

This bounds s independently of H for every fixed N of rank one and every first-digit-one placement at higher rank, independent of the other labels and supports. Rank one is an extra hypothesis. It can be used as an algorithmic promise for computing μ.

**What this argument left unresolved**

The larger summand 49 in the control is only a square. The coset construction preserves the four squarefree parts but supplies no new global roots. It leaves open a bound on the actual even depth for three genuine powers in nonzero kernel classes.

**Sources cited in the record** · [S130](../sources/s076.md#s130)

[Catalogue entry](../../research/catalogue/part-03.md#rational-doubling-and-the-even-exponent-on-the-gap-curve) · [Related note](../../proofs/SummandGapDoubling.md) · [Lean (supporting steps)](../../lean/SummandGapDoubling.lean) · [Computation (supporting steps)](../../scripts/verify_summand_gap_doubling.gp) · [Source record (JSON)](../records/first-dyadic-digit-on-the-summand-gap-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#the-first-dyadic-digit) — Complete proof of both coset depths, the distinction between 2Γ and Γ∩2G, the translated test, rank-one exactness and its promise-relative computation. The next section reconstructs primitive sums with the same squarefree allocation at deeper ordinary points.
- **Lean · support** · [SummandGapDoubling.lean](../../lean/SummandGapDoubling.lean) `Beal.SummandGapDoubling.lift_local_half` — Lean 4.36.0, pinned Mathlib. Proves abstractly that a specified local half of a global double lifts through an injective group homomorphism with rational two-torsion in the target, in the precise sense that every target element killed by two has a preimage.
- **Computation · support** · [verify_summand_gap_doubling.gp](../../scripts/verify_summand_gap_doubling.gp) — PARI 2.15.4 verifies the square classes (17,1,17), the four specified depths, their term and gap squarefree parts, the even fifth power and fourth-power height at the seed, and an example of a shallow full-group double outside 2Γ.
  - N=34 and the Q from 49+32=81, with explicitly given minimal-depth P. For each h=2,...,5 test Q+2jP for 0≤j&lt;2^(h−1) until a point of depth 2h is found. Also test 2(−3,9) at N=6.

Recorded checks from the repository root

```sh
lake env lean lean/SummandGapDoubling.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_summand_gap_doubling.gp")'
```

</details>

**Uses**

- [Can a two-torsion translate of the detecting point be a rational double?](gaps.md#no-rational-half-on-the-summand-gap-curve)

**Extends**

- [Can rational doubling bound the even exponent independently of height?](gaps.md#rational-doubling-and-the-even-exponent-on-the-gap-curve)

<a name="no-rational-half-on-the-summand-gap-curve"></a>

### Can a two-torsion translate of the detecting point be a rational double?

- **Setting** · Take coprime positive X&gt;Y with H=X+Y and even term E=w^s, s=4 or an odd prime. Set g=X−Y and NV²=XYHg with N squarefree and V&gt;0. Use the actual point P and detecting translate Q from SummandGapValuation.md. All placements and heights are allowed. The two odd terms may carry arbitrary independent whole-power labels.
- **Input** · On a split nonsingular Weierstrass cubic, rational halving is equivalent to the three root differences of the abscissa being squares. [arxiv.org](<https://arxiv.org/pdf/1702.02255#page=2>)
- **Input** · Darmon–Merel exclude primitive nontrivial signed x^n+y^n=2z^n for n≥3. Fermat excludes positive square area for a rational right triangle. [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#rational-halves)

**Conclusion under these assumptions**

The detecting point Q lies outside 2G+G&#91;2&#93; for G=E&#95;N(ℚ), using only primitivity, exact addition and the whole even power.

**Argument**

Compute every Kummer class using NA/B=CD(A/V)² for the four factors A,B,C,D of the product. Resolve the two negative charts by sign, the extra positive chart by dyadic parity, and a half at even Y by a primitive Pythagorean triangle. Its two signs give a nontrivial like-power progression for odd s, and its area is square for s=4.

**Why it mattered in the search**

Every primitive counterexample supplies this indivisibility at its own N. At rank one it forces an odd multiple in the rational local subgroup and makes its dyadic depth independent of height.

**What this argument left unresolved**

In higher rank nondivisibility also holds for whole nonzero classes of arbitrarily deep ordinary points. Bounding depth there requires further information from the three integer powers.

**Sources cited in the record** · [S160](../sources/s151.md#s160)

[Catalogue entry](../../research/catalogue/part-03.md#rational-doubling-and-the-even-exponent-on-the-gap-curve) · [Related note](../../proofs/SummandGapDoubling.md) · [Lean (supporting steps)](../../lean/SummandGapDoubling.lean) · [Source record (JSON)](../records/no-rational-half-on-the-summand-gap-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#rational-halves) — All three even placements and all four torsion translates, including unit parameters, signed roots, gcds and label four.
- **Lean · support** · [SummandGapDoubling.lean](../../lean/SummandGapDoubling.lean) `Beal.SummandGapDoubling.ratio_square_class, Beal.SummandGapDoubling.progression_gap, Beal.SummandGapDoubling.signed_progressions` — Lean 4.36.0 and pinned Mathlib. Proves the common square-class identity, both Pythagorean gap identities, and both signed odd-power progressions. The primitive parametrization and application of Darmon–Merel and Fermat are in the written proof.

Recorded checks from the repository root

```sh
lake env lean lean/SummandGapDoubling.lean
```

</details>

**Uses**

- [Can the summand difference give a double-logarithmic bound for the even exponent?](gaps.md#even-term-valuation-on-the-summand-gap-curve)

**Extends**

- [Can rational doubling bound the even exponent independently of height?](gaps.md#rational-doubling-and-the-even-exponent-on-the-gap-curve)

<a name="one-bounded-label-gives-finite-heights-on-the-summand-gap-curve"></a>

### Does one bounded label give finitely many primitive heights at a fixed gap square class?

- **Setting** · Take any primitive positive three-power equality X&gt;Y, H=X+Y, N=sf(XYH(X−Y)), with independently chosen reduced labels and unrestricted base supports. Fix N.
- **Additional condition** · Some term has an actual label in a fixed finite set. This is automatic for the even term at rank one and on the first-digit-one branch at any positive rank, using a set depending only on N.
- **Input** · Everest–Reynolds–Stevens Theorem 0.1 gives finiteness on each fixed integral Weierstrass model when the reduced abscissa denominator root is a fixed fth power, f&gt;1, allowing arbitrary integer roots. [arxiv.org](<https://arxiv.org/pdf/math/0606003#page=2>)

**Conclusion under these assumptions**

For each fixed N and finite set of labels, only finitely many primitive heights have a term carrying a label in that set. In particular there are finitely many heights at each rank-one N with every label free, and in first-digit-one classes at any rank.

**Argument**

In the chart for term T, the reduced denominator is B&#95;T²=T/(2^{1&#95;{T=H, 2|H}} gcd(T,N)). For a fixed label s the index f=s/gcd(2,s)&gt;1 divides v&#95;l(B&#95;T) for l outside 2N. Write B&#95;T=b u^f with b supported on 2N and each exponent below f. Scaling by (b²,b³) gives an integral model with denominator root u^f even if gcd(b,u)&gt;1. Recover X/Y in lowest terms to retrieve the primitive sum.

**Why it mattered in the search**

A sequence with H tending to infinity at fixed N needs all three least labels tending to infinity and rank at least two. This gives no absolute exclusion of a single equality, and the squarefree contribution from the gap can vary.

**What this argument left unresolved**

The fixed-power theorem invokes Faltings and supplies no computable height cutoff here. In higher-rank nonzero first-digit-zero classes the three actual labels can still be unbounded as far as this argument shows.

**Sources cited in the record** · [S229](../sources/s226.md#s229)

[Catalogue entry](../../research/catalogue/part-03.md#rational-doubling-and-the-even-exponent-on-the-gap-curve) · [Related note](../../proofs/SummandGapDoubling.md) · [Lean (supporting steps)](../../lean/SummandGapDoubling.lean) · [Computation (supporting steps)](../../scripts/verify_summand_gap_doubling.gp) · [Source record (JSON)](../records/one-bounded-label-gives-finite-heights-on-the-summand-gap-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#finiteness-from-one-bounded-label) — All three charts, all coefficient primes and dyadic cancellation, fixed models and exponents, integral normalized denominator, reconstruction and the ineffective finiteness deduction.
- **Lean · support** · [SummandGapDoubling.lean](../../lean/SummandGapDoubling.lean) `Beal.SummandGapDoubling.denominator_multiplicities, Beal.SummandGapDoubling.scaled_abscissa` — Lean 4.36.0, pinned Mathlib. Proves the valuation transfer for an odd label and for four, and the scaling identity for every exponent with no coprimality condition on b and u.
- **Computation · support** · [verify_summand_gap_doubling.gp](../../scripts/verify_summand_gap_doubling.gp) — PARI 2.15.4 checks the scaled point is on the integral model and that the reduced abscissa has denominator u^(2f) for both genuine powers of this control.
  - At 49+32=81 and N=34, take the even chart with (b,u,f)=(4,1,5) and the height chart with (b,u,f)=(1,3,2).

Recorded checks from the repository root

```sh
lake env lean lean/SummandGapDoubling.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_summand_gap_doubling.gp")'
```

</details>

**Uses**

- [Which rational classes give a height-independent even depth on a fixed gap curve?](gaps.md#first-dyadic-digit-on-the-summand-gap-curve)

**Extends**

- [Can rational doubling bound the even exponent independently of height?](gaps.md#rational-doubling-and-the-even-exponent-on-the-gap-curve)

<a name="the-smaller-summand-exponent-from-three-square-roots"></a>

### Can the three square roots bound the smaller summand’s exponent at fixed N?

- **Setting** · Start with any primitive positive equality X+Y=H in three nonunit whole powers. Order X&gt;Y, put g=X−Y and fix N=sf(XYHg). The smaller summand has an actual reduced exponent s, either 4 or an odd prime. All three exponents, supports, heights, dyadic classes and positive ranks are allowed.
- **Setting** · The equality gives three positive integers g,X,H in arithmetic progression with step Y. An odd prime cannot divide two of g,X,Y,H. The squarefree parts of g,X,H are supported on 2N, so their positive square roots lie in a totally real field fixed by N.
- **Additional condition** · For the first test fix an odd rational prime q and assume q divides the smaller summand Y. If sf(Y) has an odd factor, the equality itself supplies such a q among the divisors of N. A bounded odd q is an additional assumption on the other square classes.
- **Input** · At fixed N a finite set containing any one actual label gives finitely many heights, at every rank, by applying a fixed-power denominator theorem on finitely many integral models. [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#finiteness-from-one-bounded-label)

**Unproved target**

For every fixed N, can the square roots of g,X,H and their differences give a height-independent bound for the exponent of the smaller summand Y? Test first whether one actual odd prime divisor q gives a bound in terms of N and q, then determine which inputs supply the required prime or admit a dyadic replacement.

**Route considered**

Normalize the signed roots by √X and pass to the degree-at-most-four ratio field. Keep a chosen odd divisor of Y outside the conductor after global ideal normalization. Compare the weight-two trace there. Compute the dyadic j-invariant for every sign and apply the inertia criteria.

**Why it mattered in the search**

At fixed N every odd prime on Y gives a height-independent exponent bound in terms of N and that prime. Fixed-N height finiteness follows when one such prime belongs to a fixed finite set, at every rank. The full question would also cover smaller summands with squarefree part one or two and all odd divisors growing.

**What this argument left unresolved**

For sf(Y)=1 or 2, all odd divisors of Y have even multiplicity and are prime to N. The pure dyadic and other smooth-term cases already have height bounds. In the remaining higher-rank cases the three powers have yet to bound an odd divisor of Y or independently bound a label. Every mixed dyadic pole at large s retains residual inertia. A computable exponent cutoff on all fields also needs effective control of exceptional nonmodular j-invariants or independent modularity. Fixed-N finiteness does not eliminate isolated counterexamples or varying N.

**Sources cited in the record** · [S209](../sources/s151.md#s209)

[Catalogue entry](../../research/catalogue/part-03.md#the-smaller-summands-exponent-from-three-square-roots) · [Related note](../../proofs/SummandGapDoubling.md) · [Source record (JSON)](../records/the-smaller-summand-exponent-from-three-square-roots.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#what-survives-at-higher-rank) — Identifies the squarefree allocations and the higher-rank classes where rational nondivisibility permits unbounded ordinary dyadic depths. The concrete N=34 point has two global powers and a failed third.
- **Written argument · support** · [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#finiteness-from-one-bounded-label) — Gives the height-finiteness implication once an exponent bound is established, for any one actual term.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2312.08997#page=6>) — Nowroozi–Siksek construct a Frey curve from three square-root differences over a totally real field and compare traces at an auxiliary prime. Their elliptic divisibility sequence supplies a fixed prime using a generator. The present question asks whether the actual smaller summand supplies a place with the required reduction and conductor behavior.
- **Written argument · support** · [SmallerSummandRoots.md](../../proofs/SmallerSummandRoots.md) — Proves the exponent inequality over the normalized ratio fields for every odd divisor of Y. Covers ideal normalization avoiding the chosen prime, level lowering at all residue characteristics, nonzero trace norm, effectivity cases and the fixed-label height implication.
- **Written argument · support** · [SmallerSummandRoots.md](../../proofs/SmallerSummandRoots.md#all-signs-at-two) — Classifies all sign choices for either parity, computes the exact j-valuations and uses the potentially multiplicative and potentially good inertia criteria at large s.

</details>

**Uses**

- [Does one bounded label give finitely many primitive heights at a fixed gap square class?](gaps.md#one-bounded-label-gives-finite-heights-on-the-summand-gap-curve)

**Extends**

- [Can rational doubling bound the even exponent independently of height?](gaps.md#rational-doubling-and-the-even-exponent-on-the-gap-curve)

**See also**

- [Which rational classes give a height-independent even depth on a fixed gap curve?](gaps.md#first-dyadic-digit-on-the-summand-gap-curve)
- [Which odd terms supply their own fixed-N prime for the gap-curve valuation bound?](gaps.md#nonsquare-odd-term-exponents-on-the-summand-gap-curve)
- [What point on the four-factor twist and which exact valuations does the original primitive equality supply?](covers.md#twist-from-four-marked-conic-factors)
- [Does bounded prime support in one of the six conic charts bound the height at fixed squarefree product?](covers.md#height-from-one-conic-denominator-at-fixed-squarefree-product)
- [Does an odd divisor of the smaller summand bound its exponent at fixed gap squarefree part?](remainders.md#an-odd-prime-bounds-the-smaller-summand-exponent)
- [Can the prime two be removed at large exponent on a signed three-root Frey curve?](remainders.md#dyadic-conductor-of-the-three-root-differences)

<a name="nonsquare-odd-term-exponents-on-the-summand-gap-curve"></a>

### Which odd terms supply their own fixed-N prime for the gap-curve valuation bound?

- **Setting** · Take any primitive positive equality of three nonunit powers with X&gt;Y, H=X+Y and N=sf(XYH(X−Y)). For an odd term T=u^a use any actual reduced label a. Heights, supports and other power choices are free.
- **Additional condition** · For the odd term in the conclusion assume that T is nonsquare. Then some odd prime t|T has odd valuation and t|N by the same primitivity and addition.
- **Input** · Bosser–Surroca Proposition 4.3 holds at every finite place for nontorsion points of the fixed curve. Lemmas 4.8 and 4.9 control the basis index and height. [arxiv.org](<https://arxiv.org/pdf/1208.2693#page=7>)

**Conclusion under these assumptions**

For each positive squarefree N one constant C&#42;(N) bounds the even label and the label of every nonsquare odd term in the same equality by C&#42;(N)(1+log log(3H)). It is computable given a certified basis. More generally every odd prime t actually dividing a term gives a valuation bound with constant depending on N and t.

**Argument**

For t dividing T use P, P+(0,0) or P+(−N,0) for T=Y,X,H. Its exact pole depth at t is v&#95;t(T)−v&#95;t(N), since the gap is a t-unit in the height row. The nontorsion argument at 2 also applies to P and all translates. Take a maximum over 2 and odd divisors of N.

**Why it mattered in the search**

At every even height at least two actual labels obey this rate, since two odd squares cannot sum to zero modulo four. If both odd terms are nonsquare, all three labels obey the rate, at each height and with independently varying labels.

**What this argument left unresolved**

Every square odd term is coprime to N by primitivity. Bounding its label this way would need a separately supplied prime on that same term. A divisor confined to X−Y gives no term label. Height-free bounds and control of the squarefree part of the gap remain open.

**Sources cited in the record** · [S130](../sources/s076.md#s130)

[Catalogue entry](../../research/catalogue/part-03.md#the-even-exponent-on-the-curve-from-the-summand-difference) · [Related note](../../proofs/SummandGapValuation.md) · [Source record (JSON)](../records/nonsquare-odd-term-exponents-on-the-summand-gap-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SummandGapValuation.md](../../proofs/SummandGapValuation.md#what-follows-for-the-actual-labels) — At every actual odd prime detects the full term depth up to v&#95;t(N), then shows that any nonsquare odd term supplies its own odd prime divisor of N. Applies the same fixed-curve height comparison at these places. At even height the parity of the two odd summands guarantees at least one such term.

</details>

**Extends**

- [Can the summand difference give a double-logarithmic bound for the even exponent?](gaps.md#even-term-valuation-on-the-summand-gap-curve)

<a name="rational-doubling-and-the-even-exponent-on-the-gap-curve"></a>

### Can rational doubling bound the even exponent independently of height?

- **Setting** · Take any primitive positive equality X+Y=H of three nonunit whole powers with X&gt;Y, even term E=w^s and N=sf(XYH(X−Y)). Each selected exponent is 4 or an odd prime. All placements, prime supports and heights are allowed, including the least counterexample if one exists.
- **Additional condition** · The rank-one conclusion assumes rank one. The unrestricted question includes every positive rank. The actual point has infinite order.
- **Input** · The detecting point Q on the curve y²=x³−N²x has dyadic pole depth v₂(E)−v₂(N)−1&#95;{E=H} and lies in the local exponential subgroup. Its depth grows by two on doubling. For each N the existing bound for v₂(E) depends doubly logarithmically on H. [SummandGapValuation.md](../../proofs/SummandGapValuation.md)

**Unproved target**

For each squarefree N, is v₂(E) bounded independently of height for every such three-power equality, and can nondivisibility of its detecting point establish the bound?

**Route considered**

Use the three rational square classes and the primitive progression forced by a positive rational double. Compute the first binary digit of the elliptic logarithm in the rational local subgroup. Separate full-group doubles from doubles within that subgroup. Recover a fixed power denominator on finitely many scaled integral models whenever a label is bounded.

**Why it mattered in the search**

The even power unconditionally rules out a rational half, including for all rational two-torsion translates. At rank one the resulting exact depth bounds the even exponent and gives finitely many heights at fixed N. Ranks above one and varying N remain possible at least height.

**What this argument left unresolved**

For rank ρ≥2, an unbounded even depth would have to occur in one of the 2^(ρ−1)−1 nonzero classes with first digit zero. All these classes pass the rational nondivisibility tests and have ordinary representatives at every deeper logarithm valuation, preserving the chart and squarefree allocation. A uniform height-independent bound or exclusion still needs the three global roots on those representatives. The two-power control makes no claim of a Beal counterexample. Fixed-label denominator finiteness is ineffective, and N includes the squarefree contribution of X−Y.

**Sources cited in the record** · [S229](../sources/s226.md#s229) [S603](../sources/s601.md#s603)

[Catalogue entry](../../research/catalogue/part-03.md#rational-doubling-and-the-even-exponent-on-the-gap-curve) · [Related note](../../proofs/SummandGapValuation.md) · [Computation (supporting steps)](../../scripts/verify_summand_gap_doubling.gp) · [Source record (JSON)](../records/rational-doubling-and-the-even-exponent-on-the-gap-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [SummandGapValuation.md](../../proofs/SummandGapValuation.md#which-translate-records-the-even-term) — For each placement supplies the exact rational coordinates and the pole depth of Q at 2, proves infinite order, and gives the change of depth upon doubling.
- **Reference** · [perso.imj-prg.fr](<https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=1>) — Darmon–Merel treat primitive progressions of three like powers. Applying their theorem requires producing such a progression from a proposed half.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/math/0606003#page=2>) — Everest–Reynolds–Stevens give finiteness for a fixed power denominator on a fixed integral model. The possible exponents and the factors above 2N would have to be controlled first.
- **Written argument · support** · [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md) — Proves nondivisibility in all placements, exact rank-one and first-digit-one depths, the complete ordinary depth classification, and fixed-label finiteness at any rank. Identifies the remaining high-rank root conditions.
- **Computation · support** · [verify_summand_gap_doubling.gp](../../scripts/verify_summand_gap_doubling.gp) — PARI 2.15.4 checks the two genuine powers and the missing exponent at 7, four realized coset depths and their square classes, and the abscissa 25/4 of the N=6 double. Arbitrarily deep representatives are proved in the written argument.
  - The precise 49+32=81 control on N=34, points Q+2jP for 0≤j&lt;2^(h−1) through h=2,3,4,5, and the single shallow full-group double at N=6.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_summand_gap_doubling.gp")'
```

</details>

**Extends**

- [Can the summand difference give a double-logarithmic bound for the even exponent?](gaps.md#even-term-valuation-on-the-summand-gap-curve)

**See also**

- [Which odd terms supply their own fixed-N prime for the gap-curve valuation bound?](gaps.md#nonsquare-odd-term-exponents-on-the-summand-gap-curve)
- [What does a rational half of the marked point force in a least-height counterexample?](cubes.md#what-rational-halving-forces-at-least-height)
- [Does a Beal power survive as the denominator of a multiple on the Fermat cubic?](cubes.md#perfect-power-denominator-on-the-fermat-cubic)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)

<a name="bounded-power-at-a-bounded-inverse-denominator"></a>

### Do a bounded inverse denominator and any bounded power exponent give a height cutoff?

- **Setting** · Take any primitive positive equality X=A^r, Y=B^s, X+Y=H=C^u. The bases exceed one and are pairwise coprime. Each reduced label is 4 or an odd prime. The equation supplies a least positive q with qX≡±1 mod H and a signed difference of one on each pair of terms with both coefficients between 1 and q.
- **Additional condition** · Assume integers Q,E≥2, q≤Q and that some term equals V^k with integer V≥2 and 2≤k≤E. The exponent k can come from the base's actual multiplicities or from its displayed label. No prime support or placement is prescribed.

**Conclusion under these assumptions**

Write M=(10E²)^(40E) Q^(11E) and J=(6E)^(14M³E³) Q^(8M²E³). Then H≤F(Q,E)=1+Q·3^(EJ). In particular a bounded least label suffices. For each actual power exponent k≥2 on any term, log log log H≤280k log(2kq) when H&gt;exp(exp(1)).

**Argument**

Orient a unit difference with V^k first. The integral polynomial αZ^k−η has simple roots for η=±1. Apply the exponent bound to f(V)=βW^m, with the other term in its original presentation m≥3, followed by the fixed-exponent height bound over Q with only its real place. Recover H≤1+qV^k and take logarithms for the growth estimate.

**Why it mattered in the search**

At bounded q this gives a finite effective range for every fixed exponent on any term, including a square with all displayed labels free. All three base supports and multiplicities may grow. The result applies at any height, including to a least counterexample.

**What this argument left unresolved**

F depends on the available exponent k as well as q. No finite remainder was enumerated. For unbounded q and k the theorem gives a growth constraint and no absolute height bound.

**Sources cited in the record** · [S625](../sources/s601.md#s625)

[Read the note](../../proofs/ThreePowers.md#height-from-the-least-inverse-denominator) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/bounded-power-at-a-bounded-inverse-denominator.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ThreePowers.md](../../proofs/ThreePowers.md#height-from-the-least-inverse-denominator) — Derives all three coefficient pairs and signs, checks the simple roots and heights over Z, gives explicit M,J,F, the triple logarithm inequality and the finite range of all original variables.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.inverse_unit_differences, Beal.inverse_unit_height, Beal.inverse_binomial_root_simple` — Checks the signed identities, height recovery from a summand, and nonzero derivative at a binomial root in characteristic zero. The two published superelliptic inequalities and their specialization have written proofs or citations.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf#page=4>) — Theorems 2.3 and 2.1, equations (2.7) and (2.4), respectively. They apply to f with distinct roots, degree at least two and W neither zero nor torsion for the exponent bound. The fixed output exponent is at least three.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**See also**

- [Can an exact difference of one bound the height?](gaps.md#height-from-the-least-inverse-denominator)

<a name="common-powers-at-a-bounded-inverse-denominator"></a>

### Does the inverse denominator alone bound the height when two terms share a power exponent?

- **Setting** · A primitive positive three-power equality with nonunit bases supplies three signed unit differences, one at each pair, with coefficients at most its least signed inverse denominator q. All reduced labels and prime supports are free.
- **Additional condition** · Two different terms admit presentations V^k,W^k with the same integer k≥2, V,W&gt;1. This can hold with all three displayed labels distinct and unbounded. For the uniform height bound assume q≤Q with Q≥2.

**Conclusion under these assumptions**

Every such k satisfies k≤(5040 max(1,log q))². If q≤Q then H≤F(Q,(5040Q)²), where F is explicit in the bounded-exponent theorem. In particular, every sequence with H→∞ and bounded q eventually has pairwise coprime maximal power exponents.

**Argument**

Compare the consecutive weighted k-th powers. Multiplicative dependence of the two rational logarithms would give a nonzero integer multiple of log(N/D)≥1/max(V,W), exceeding the unit-difference upper bound. The two-logarithm estimate then cancels log max(V,W) from the comparison. Its explicit common-exponent cutoff feeds the bounded-exponent theorem.

**Why it mattered in the search**

The equal-exponent binomial Thue theorem, applied to a pair actually supplied by the equality, gives a q-only height bound even for hidden shared powers. The result also covers every repeated reduced label. The third term retains unrestricted prime factors and exponent.

**What this argument left unresolved**

At fixed q this leaves a finite unsearched range for pairs with a common power. If the three maximal power exponents are pairwise coprime and their least prime factors are unbounded, the common-exponent hypothesis is unavailable.

**Sources cited in the record** · [S438](../sources/s376.md#s438) [S441](../sources/s376.md#s441)

[Read the note](../../proofs/ThreePowers.md#when-two-terms-share-a-power-exponent) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/common-powers-at-a-bounded-inverse-denominator.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ThreePowers.md](../../proofs/ThreePowers.md#when-two-terms-share-a-power-exponent) — Checks arbitrary positive coefficients from either ordering, both signs of the difference, dependent as well as independent logarithms, the explicit constant, and height recovery.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.inverse_shared_exponent_cutoff` — Deduces k≤(5040U)² from k−1≤2520U√k at k≥2. The preceding two-logarithm estimate and the rational dependence argument are written.
- **Reference** · [hrj.episciences.org](<https://hrj.episciences.org/6458/pdf#page=5>) — Tijdeman gives the effective common-exponent argument for fixed coefficients. The proof note derives a numerical bound for their present range from the two-logarithm theorem.
- **Reference** · [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/BBM-Cambridge.pdf#page=3>) — Theorem 4 applies to the two multiplicatively independent positive rationals with coefficients k and 1.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Do a bounded inverse denominator and any bounded power exponent give a height cutoff?](gaps.md#bounded-power-at-a-bounded-inverse-denominator)

**See also**

- [Can an exact difference of one bound the height?](gaps.md#height-from-the-least-inverse-denominator)

<a name="even-term-valuation-on-the-summand-gap-curve"></a>

### Can the summand difference give a double-logarithmic bound for the even exponent?

- **Setting** · For every primitive positive equality X+Y=H in three nonunit whole powers, order the summands X&gt;Y. Each selected exponent is independently 4 or an odd prime. Take any placement of the unique even term E=wˢ, with all prime supports, heights and multiplicities free. This includes a counterexample of least height.
- **Setting** · Put N=sf(XYH(X−Y)) and define V&gt;0 by NV²=XYH(X−Y). The squarefree part includes the gap between the two summands. Its value is determined by the equality and can vary across the problem.
- **Input** · A local elliptic logarithm estimate bounds log|x(Q)|₂ for a nontorsion rational point in terms of its Mordell–Weil coefficients on the fixed curve. The constants involve the chosen curve, rank and generators. The canonical height pairing controls the coefficient size. [arxiv.org](<https://arxiv.org/pdf/1208.2693#page=7>)

**Conclusion under these assumptions**

For every positive squarefree N there exists C(N)&gt;0 such that v₂(E)=s v₂(w)≤C(N)(1+log log(3H)) at all heights for each primitive equality in the setting. A certified rational Mordell–Weil basis of y²=x³−N²x suffices to compute the constant.

**Argument**

Translate the marked point by the identity, (0,0) or (−N,0) as the even term is Y, X or H. The pole depth equals v₂(E)−v₂(N)−1&#95;{E=H}. Repeated doubling increases that depth by two. Apply the local estimate on the integral short model at 2, bound the largest basis coefficient using the positive height pairing and use h&#95;x(P)≤log(NH).

**Why it mattered in the search**

At fixed N the height is at least exp(exp(s v₂(w)/C(N)−1))/3. A rank-zero gap curve excludes a primitive three-power equality with that N. Minimality and both companion power conditions are unnecessary. The dependence on height and on the squarefree part of X−Y persists.

**What this argument left unresolved**

No unconditional algorithm producing this constant from N alone is obtained. Proposition 4.3 uses basis heights and the conversion to H uses a positive lower bound for the least height-pairing eigenvalue. The equation gives a nontorsion point, without certifying a basis. Neither H nor sf(X−Y) is bounded here in terms of sf(XYH).

**Sources cited in the record** · [S130](../sources/s076.md#s130)

[Catalogue entry](../../research/catalogue/part-03.md#the-even-exponent-on-the-curve-from-the-summand-difference) · [Related note](../../proofs/ThreePowers.md) · [Lean (supporting steps)](../../lean/SummandGapValuation.lean) · [Computation (supporting steps)](../../scripts/verify_summand_gap_valuation.gp) · [Source record (JSON)](../records/even-term-valuation-on-the-summand-gap-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#the-two-smallest-exponents-and-the-height) — Earlier height estimates use the original dyadic valuation with unrestricted exponents. They bound a product of labels using log H and the actual depths. They do not establish the proposed fixed-N estimate.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1208.2693#page=7>) — Bosser–Surroca Proposition 4.3 gives the local estimate on a fixed elliptic curve for a nontorsion point. Lemmas 4.8 and 4.9 compare the basis coefficients, the canonical height and the height of the abscissa.
- **Written argument · claim** · [SummandGapValuation.md](../../proofs/SummandGapValuation.md) — All positive squarefree N, all primitive sums X&gt;Y&gt;0, and all dyadic depths. Proves the exact cancellations for depths at least three, infinite order and the rank-zero case, verifies the bad dyadic place including the exponential disk and local quotient, gives a basis-effective constant and the fixed-N height consequence.
- **Lean · support** · [SummandGapValuation.lean](../../lean/SummandGapValuation.lean) `Beal.SummandGap.marked_point, Beal.SummandGap.translated_abscissae, Beal.SummandGap.even_height_gap, Beal.SummandGap.signed_depth, Beal.SummandGap.dyadic_poles, Beal.SummandGap.doubling_at_pole` — Lean 4.36.0 with the pinned Mathlib. Verifies the rational point identity, three translation expressions from the chord formula, X−Y≡2 mod 4 at even height, both dyadic depth parities and lower bounds, the signed valuation of a quotient and the two-unit gain of the duplication function at every dyadic pole. The elliptic logarithm and global height comparison are written arguments.
- **Computation · support** · [verify_summand_gap_valuation.gp](../../scripts/verify_summand_gap_valuation.gp) — PARI 2.15.4 independently checks all six point constructions, all three group translations, the selected dyadic pole and the extra two units of depth after doubling. These controls make no assertion of three global powers.
  - For k=3,4, the three ordered pairs (2^k+1,2^k), (2^k,2^k−1), (2^(k−1)+1,2^(k−1)−1). These are primitive ordinary sums testing chart arithmetic.

Recorded checks from the repository root

```sh
lake env lean lean/SummandGapValuation.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_summand_gap_valuation.gp")'
```

</details>

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Do the combined estimates bound the two smallest exponents at fixed squarefree part?](covers.md#two-smallest-exponents-from-combined-tests-at-fixed-squarefree-part)
- [Which residue degrees and rational signs contribute to the common trace norm?](traces.md#residue-degree-weights-in-the-common-trace-norm)

<a name="exponent-remainders-for-near-equal-summands"></a>

### How do the three exponent pairs and their remainders restrict nearly equal summands?

- **Setting** · Let A^r+B^s=C^u=H be primitive and positive, with pairwise coprime nonunit bases. Each reduced label is independently 4 or an odd prime. Write e₁≤e₂≤e₃ for the sorted labels and L=log H. The equality gives the same D=|A^r−B^s|=|H−2A^r|=|H−2B^s|&gt;0. The support, multiplicities and even-term placement are arbitrary.
- **Additional condition** · Fix 0&lt;ε&lt;1 and impose D≤H^(1−ε). A linear estimate for a pair via the remainder requires a fixed upper bound on that remainder.

**Conclusion under these assumptions**

In the stated range rs≤10^9 ε^(−2)L and e₂e₃≤10^12 ε^(−2)L(1+log e₂). For a pair (k,u) involving H write n=max(k,u), m=min(k,u), b=dist(n,mℤ). Then ku≤C(ε)L(1+log(3+b)) with an effective base-independent constant. The largest pair admits a linear bound in L if both labels are on the left, if u/min(r,s) is bounded, if a label repeats, if a base is a power of two, or if b is bounded for a largest pair involving H. Constants in the restricted statements can also depend on the indicated fixed bounds.

**Argument**

Bound all three nonzero logarithms by 4D/H. Apply the two-logarithm theorem to the two left bases and to each comparison with a pure power of two. On an independent pair involving H put the larger root height first in Matveev's bound. Replacing Q by Q/P^j for the nearest integer j to n/m preserves its height within a factor of three and exposes n−jm in Bugeaud's coefficient parameter. Treat zero remainder and repeated left labels separately.

**Why it mattered in the search**

A prospective primitive counterexample with a larger exponent product than the corresponding cutoff must have |A^r−B^s|&gt;H^(1−ε). The claim also applies beyond least height. It leaves possible near-equalities below the cutoff and the whole range with a larger summand gap.

**What this argument left unresolved**

When the pair involving H has an unbounded remainder and u/min(r,s) grows, the general estimate still contains a logarithm. The actual equality would need a further restriction to yield the unrestricted linear cutoff. This argument supplies no absolute height bound.

**Sources cited in the record** · [S192](../sources/s151.md#s192) [S195](../sources/s151.md#s195) [S441](../sources/s376.md#s441)

[Read the note](../../proofs/ThreePowers.md#the-two-largest-exponents-near-equal-summands) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/exponent-remainders-for-near-equal-summands.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ThreePowers.md](../../proofs/ThreePowers.md#the-two-largest-exponents-near-equal-summands) — Proves both explicit bounds and the effective remainder bound, at all heights and for both signs of the shift. Includes the linear cases, the numerical control on the three exponent inequalities, and the remaining dependence.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.close_summand_logs, Beal.shifted_exponent_parameter, Beal.exponent_remainder_log_cutoff` — Checks the real bounds for log(1±t) and their difference when |t|≤1/2, the upper estimate for B′ from the modified heights, and the scalar cutoff after absorbing log(4x). The analytic inputs and their number theoretic hypotheses are treated in the written proof.
- **Reference** · [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/BBM-Cambridge.pdf#page=3>) — Theorem 4, a two-logarithm estimate on multiplicatively independent positive rationals, with h=max(1,log numerator,log denominator).
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2205.08899#page=6>) — Theorem 3.1 of Mignotte–Voutier states Matveev's explicit three-logarithm bound with a coefficient parameter weighted by the heights. The independent positive rational case has D=χ=1.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2209.00275#page=2>) — Bugeaud, Theorem 1.1, (1.3) retains the separate ratios of coefficients and modified heights. Its rational constant depends only on degree one and the number of logarithms.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**See also**

- [Do nearly equal summands bound the product of the two largest exponents?](gaps.md#largest-exponent-pair-near-equal-summands)
- [How does the common dyadic depth of the odd bases restrict the two smallest exponents?](gaps.md#least-exponent-product-at-common-dyadic-depth)

<a name="height-from-the-least-inverse-denominator"></a>

### Can an exact difference of one bound the height?

- **Setting** · Take a positive primitive equality X=Aʳ, Y=Bˢ, X+Y=H=Cᵘ on pairwise coprime bases greater than one. Each label is independently 4 or an odd prime, and all prime factors and multiplicities are free.
- **Setting** · Let q be the least positive integer with qX≡±1 modulo H. Since X and H are coprime there are integers 1≤a&lt;q≤H/2 and δ∈{−1,1} with qX−aH=δ. The same q works for Y with the opposite sign. The equation supplies q for every summand size.
- **Additional condition** · For the uniform cutoff fix Q₀≥2 and take q≤Q₀. The checkpoint should test bounded least exponent as an intermediate case and identify any remaining dependence upon it.

**Proposed statement left undecided**

There is an effectively computable function F such that H≤F(Q₀) for every equality in the stated family with q≤Q₀, independently of all three labels and base primes.

**What was tried**

Use the simultaneous unit differences qAʳ−aCᵘ=δ, qBˢ−(q−a)Cᵘ=−δ and (q−a)Aʳ−aBˢ=δ. First test a uniform height cutoff when any one label and Q₀ are bounded, in all three placements, using an integral polynomial with simple roots. Then test whether the two signed differences on the same terms force a bound on the least label depending only on Q₀. Distinguish an exponent estimate involving log H from a height cutoff.

**Why it mattered in the search**

A proof would give a finite computable search for every fixed Q₀. In an unbounded-height sequence of counterexamples, the least inverse denominator would then have to tend to infinity effectively. A finite search for the full conjecture would still need a bound on that denominator or a separate argument for large values.

**What this argument left unresolved**

At fixed q≥3, any sequence with H→∞ would eventually require pairwise coprime maximal power exponents with all their prime divisors tending to infinity. Bounded q leaves unknown whether the two further integer powers can occur at such heights on the original affine progression, before imposing the control’s valuation-one conditions. The exact field-degree calculation obstructs the fixed-field Catalan application. The local examples test fewer conditions than a counterexample. Unbounded q is outside the proposed implication.

**Sources cited in the record** · [S625](../sources/s601.md#s625)

[Read the note](../../proofs/ThreePowers.md#what-the-three-unit-differences-leave-open) · [Source record (JSON)](../records/height-from-the-least-inverse-denominator.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#height-from-the-least-inverse-denominator) — Primitivity gives the least signed inverse and three unit differences at every placement. An explicit height follows at bounded denominator and bounded exponent on any term, including 2.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/1797/download/10_5486_PMD_2013_5748.pdf#page=4>) — Bérczes, Evertse and Győry, Theorems 2.1 and 2.3 give effective height and exponent bounds for f(x)=b yᵐ with f separable. Their bounds depend on the polynomial degree and coefficients.
- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#when-two-terms-share-a-power-exponent) — A common power exponent admits an explicit upper bound depending only on q. In this branch the bounded-exponent height theorem gives the desired cutoff with all original labels free.
- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#what-the-three-unit-differences-leave-open) — For distinct large prime labels the smallest field absorbing the two pair coefficients has degree equal to the product of the labels on its nonunit coefficients. At q≥3 each pair has such a coefficient. The three real comparisons retain log H. For any q,a,sign and prescribed finite set of places, all determinant identities and local powers coexist with an exact global right power and arbitrarily large distinct prime labels. Fresh valuation-one primes certify failure of both global left powers in these controls.

</details>

**See also**

- [How do the three exponent pairs and their remainders restrict nearly equal summands?](gaps.md#exponent-remainders-for-near-equal-summands)
- [When do the two normalized Catalan roots give a uniform height cutoff?](gaps.md#height-from-one-base-at-bounded-catalan-degree)
- [Does bounding the median label give an effective height cutoff from the prime divisors of any one base?](gaps.md#height-from-any-base-with-bounded-median)

<a name="largest-exponent-pair-near-equal-summands"></a>

### Do nearly equal summands bound the product of the two largest exponents?

- **Setting** · Take any primitive positive equality X=Aʳ, Y=Bˢ, X+Y=H=Cᵘ, with pairwise coprime bases greater than one and each reduced exponent independently 4 or an odd prime. Write e₁≤e₂≤e₃ for the labels with multiplicity, L=log H, and D=|X−Y|. The equation gives D=|H−2X|=|H−2Y|&gt;0. There are no assumptions on placement, prime factors or least height.
- **Additional condition** · Fix a rational 0&lt;ε&lt;1. Test the range D≤H^(1−ε). Exact addition supplies the three expressions for D. Only summands sufficiently close in real size satisfy this extra inequality.
- **Input** · The unrestricted exponent–height theorem bounds the two smallest exponents using the even term. The two-logarithm estimate in its proof compares two exact powers with their own base heights. [ThreePowers.md](../../proofs/ThreePowers.md#the-two-smallest-exponents-and-the-height)

**Proposed statement left undecided**

For each rational 0&lt;ε&lt;1 there is an effectively computable C(ε) such that every equality in the stated range satisfies e₂e₃≤C(ε) log H, uniformly over all three varying bases and labels.

**What was tried**

Compare X/Y, 2X/H and 2Y/H using the same nonzero D. Track the dependence on both moving bases and on the coefficient 2 in the latter two comparisons. First test an effective bound with an extra factor 1+log L for each pair. Determine whether that factor can be removed for the pairs involving H and specify the exact loss if it persists. Include either placement of the even term and multiplicative dependence involving the base 2.

**Why it mattered in the search**

This would exclude any equality with both D≤H^(1−ε) and e₂e₃&gt;C(ε) log H, including when the largest label is on the right or when the third label is small. Heights at fixed labels and equalities with larger summand difference would remain open.

**What this argument left unresolved**

For distinct labels, no pure dyadic base and a largest pair involving H, its exponent remainder and u/min(r,s) can both grow in these inequalities. The bound for integer equalities with no residual logarithm still needs an independent restriction or a stronger estimate. Equalities with D&gt;H^(1−ε) are outside the question.

**Sources cited in the record** · [S791](../sources/s751.md#s791)

[Read the note](../../proofs/ThreePowers.md#the-two-largest-exponents-near-equal-summands) · [Source record (JSON)](../records/largest-exponent-pair-near-equal-summands.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#a-height-restriction-from-the-even-term) — Gives the effective archimedean two-logarithm inequality used when a ratio of two independent powers is close to one. The comparisons with 2X/H or 2Y/H also contain the fixed factor two.
- **Reference** · [mathnet.ru](<https://www.mathnet.ru/eng/im314>) — Matveev gives an effective bound for a nonzero linear form in logarithms. The sharper placement of the coefficient height yields the logarithm of the smaller label for a pair involving H.
- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#the-two-largest-exponents-near-equal-summands) — A change of the rational generators reduces the residual logarithm to that of an exponent remainder. Cancelling log 2 between the two shifted forms cancels u log C as well. A family of prime labels and real scales verifies that all three resulting exponent inequalities together permit unbounded e₂e₃/L. This is a control on those inequalities only.

</details>

**See also**

- [How does the common dyadic depth of the odd bases restrict the two smallest exponents?](gaps.md#least-exponent-product-at-common-dyadic-depth)
- [For fixed bases how many balanced exponent triples survive the half-depth congruence?](congruences.md#four-balanced-exponent-triples-for-fixed-bases)
- [Does the full congruence at 2 bound the two smallest exponents?](gaps.md#least-exponent-product-at-full-dyadic-precision)

<a name="least-exponent-product-against-height"></a>

### Can the height bound the product of the two smallest exponents?

- **Setting** · Let A^r+B^s=C^u=H be a primitive positive integer equality. Each reduced exponent is 4 or an odd prime. Let e₁≤e₂≤e₃ be r,s,u in increasing order, including repetitions, and put T&#42;=e₁e₂/log H. Allow all three labels, all base primes and all their multiplicities to vary.
- **Input** · For sufficiently large T&#42; depending only on ε, the prime powers above (T&#42;)^(1/4) in each term have product at least H^(1−ε). [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#large-prime-powers-when-the-companion-exponents-vary)

**Proposed statement left undecided**

There is an effectively computable absolute constant K such that every equality in the stated domain satisfies e₁e₂≤K log H.

**What was tried**

Apply the real and dyadic logarithm estimates to the same signed pair. Compare their normalized bounds with Hu–Le's exponent estimate and the three simultaneous prime-power comparisons. At equal shallow depths use a short-interval prime theorem to construct balanced coprime controls with all labels growing. Distinguish fixed-base counts and determinant bounds that require two solutions.

**Why it mattered in the search**

A proof excludes the entire range T&#42;&gt;K across varying signatures and heights. The range T&#42;≤K and arbitrarily large heights at any fixed signature remain open.

**What this argument left unresolved**

A large T&#42; can still have both odd bases at the same shallow dyadic depth, log(w)/v₂(w) large, and large prime factors carrying nearly all three terms. No single-solution estimate tested here excludes that configuration uniformly. A second exponent vector on the same bases is not supplied. The unrestricted claim is neither proved nor refuted.

**Possible sources in related files** · [S013](../sources/s001.md#s013) [S015](../sources/s001.md#s015) [S119](../sources/s076.md#s119) [S158](../sources/s151.md#s158) [S161](../sources/s151.md#s161) [S165](../sources/s151.md#s165) [S192](../sources/s151.md#s192) [S195](../sources/s151.md#s195) [S309](../sources/s301.md#s309) [S311](../sources/s301.md#s311) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S437](../sources/s376.md#s437) [S438](../sources/s376.md#s438) [S441](../sources/s376.md#s441) [S458](../sources/s451.md#s458) [S539](../sources/s526.md#s539) [S568](../sources/s526.md#s568) [S569](../sources/s526.md#s569) [S572](../sources/s526.md#s572) [S607](../sources/s601.md#s607) [S611](../sources/s601.md#s611) [S616](../sources/s601.md#s616) [S617](../sources/s601.md#s617) [S625](../sources/s601.md#s625) [S671](../sources/s601.md#s671) [S675](../sources/s601.md#s675) [S690](../sources/s676.md#s690) [S708](../sources/s676.md#s708) [S742](../sources/s676.md#s742) [S791](../sources/s751.md#s791) [S835](../sources/s826.md#s835)

[Read the note](../../proofs/ThreePowers.md#what-the-estimates-allow-at-equal-depths) · [Source record (JSON)](../records/least-exponent-product-against-height.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#large-prime-powers-when-the-companion-exponents-vary) — At a growing cutoff the large prime powers in the three terms contribute on disjoint supports. The size estimates allow the contribution to concentrate in one prime power per term.
- **Written argument · support** · [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#the-complementary-height-range) — The earlier divisor-count comparison allows balanced coprime powers on squarefree bases at the level of its numerical inequalities. The control triples do not solve the addition equation.
- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#the-two-smallest-exponents-and-the-height) — An explicit bound involving log(w)/(v₂(w)E) for the even base w and common odd-base depth E yields an absolute linear bound on a restricted family. The unrestricted bound still grows as a power of log H.
- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#what-the-estimates-allow-at-equal-depths) — At equal depths three, positive powers on pairwise coprime squarefree bases meet the numerical single-solution, prime-mass and divisor-count estimates with e₁e₂ of order (log H)^(4/3). Both summands are below H/2. The construction tests these inequalities and gives no equality.
- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#the-full-congruence-at-two-and-the-real-sizes) — Near sums at equal shallow depth satisfy the full congruence at 2, the real size conditions and the earlier numerical estimates with unbounded ratio. Their nonzero error fails divisibility by the odd prime power in the even term. The construction leaves exact addition open.

</details>

**See also**

- [How much of a term must come from large primes when the other two exponents grow?](support.md#large-prime-factors-with-varying-companion-exponents)
- [When can the exponents at all the base primes give a uniform height cutoff while the primes themselves vary?](support.md#height-from-three-prime-supports)
- [When do large exponent products force a prime that survives level lowering?](witness.md#retained-primes-from-large-exponent-products)

<a name="least-exponent-product-at-common-dyadic-depth"></a>

### How does the common dyadic depth of the odd bases restrict the two smallest exponents?

- **Setting** · Take one primitive positive equality A^r+B^s=C^u=H, all three labels independently 4 or an odd prime. Order them as e₁≤e₂≤e₃. The equation supplies one even term w^k and two odd terms a^m,b^n on pairwise coprime bases greater than one. Define L=log H, β=v₂(w), E=min(v₂(a²−1),v₂(b²−1))≥3, and G=max(1,log(w)/(βE)).
- **Additional condition** · For the absolute linear subrange assume kG(1+log G)²≤e₃, in particular if log(w)≤βE. The general bounds impose no such restriction.
- **Input** · Miyazaki–Pink's signed two-adic bound applies at depth E to coprime odd units with a controlled nonzero difference of powers. [preprint.press.jhu.edu](<https://preprint.press.jhu.edu/ajm/sites/default/files/AJM-miyazaki-pink-FINAL.pdf#page=7>)
- **Input** · The real two-logarithm bound controls a small even summand. The earlier unrestricted even-term comparison is linear in D(1+log D) for D=max(1,log(w)/β). [ThreePowers.md](../../proofs/ThreePowers.md#a-height-restriction-from-the-even-term)

**Conclusion under these assumptions**

The same equality satisfies e₁e₂/L &lt; 400000(k/e₃)G(1+log G)² and β(e₁e₂)^(3/2) &lt; 6000000 L²(1+log L). Thus it is impossible to have e₁e₂≥400000 L in the indicated linear subrange, including for unbounded log(w)/β when the odd-base depths grow.

**Argument**

Use g=2 in Proposition 3.1, insert the true common depth E and control the two logarithmic heights by twice the root logarithms. Exact addition identifies the signed difference with w^k and controls the real loss at a small even summand. Resolve the implicit bound at 400000G(1+log G)² and use e₁e₂=kmn/e₃. For the second inequality multiply the earlier unrestricted estimate by βk and use the ordered labels.

**Why it mattered in the search**

This excludes actual equality throughout a range of exponent products with all labels and supports free and gives an absolute linear cutoff under an additional condition on the actual bases. It applies with the even power on either side and includes least-height counterexamples.

**What this argument left unresolved**

The ratio G can grow when the odd parts of the even base grow and the two odd bases have equal shallow depth. Even the linear subrange permits arbitrarily large heights below its exponent-product cutoff. No individual primitive equality or full signature has been resolved by this comparison.

**Sources cited in the record** · [S617](../sources/s601.md#s617)

[Read the note](../../proofs/ThreePowers.md#the-two-smallest-exponents-and-the-height) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/least-exponent-product-at-common-dyadic-depth.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ThreePowers.md](../../proofs/ThreePowers.md#the-two-smallest-exponents-and-the-height) — Checks both signed placements, all height parameters and constants, the linear range, the unrestricted power bound and the elementary bound when the two odd-base depths differ.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.least_exponent_depth_saving, Beal.least_exponent_depth_cutoff, Beal.least_exponent_pair_cube` — Checks cancellation of the depth in the local numerical estimate, the effective logarithmic cutoff, and the ordered-label product inequality. The published analytic inputs, valuation argument and control construction are used in the written proof.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**See also**

- [Can the height bound the product of the two smallest exponents?](gaps.md#least-exponent-product-against-height)
- [How much of a term must come from large primes when the other two exponents grow?](support.md#large-prime-factors-with-varying-companion-exponents)

<a name="least-exponent-product-at-full-dyadic-precision"></a>

### Does the full congruence at 2 bound the two smallest exponents?

- **Setting** · Consider triples X=A^r, Y=B^s, H=C^u on pairwise coprime integer bases greater than one, with exactly one even term w^k. The exponents are each 4 or an odd prime. Order them as e₁≤e₂≤e₃ and put β=v₂(w). Allow every placement, every prime support and arbitrary multiplicities.
- **Setting** · Require X,Y&lt;H, min(X,Y)≤H/2≤max(X,Y), and twice the absolute difference between X+Y and H to be at most min(X,Y). Require 2^(kβ+1) to divide X+Y−H. All these conditions follow from exact addition. In the test, X+Y may differ from H.
- **Additional condition** · Restrict to equal values of v₂(a²−1) and v₂(b²−1) for the two odd bases a,b. The common value can vary. An actual equality with unequal values already satisfies an absolute linear bound.

**Statement refuted**

An effective absolute K bounds e₁e₂/log H for every triple satisfying the stated size, depth and congruence conditions.

**How the test fails**

For each sufficiently large prime k and each sign, choose prime odd bases a,b with logarithms asymptotic to √k log 2 and 2√k log 2 at depth three. In the group of units congruent to one modulo four choose prime exponent classes modulo 2^(k−1) giving v₂(a^r±b^s)=k. With k fixed the prime number theorem in progressions places the smaller power in a prescribed logarithmic interval. The Baker–Harman–Pintz theorem places the even base 2Q so the nonzero defect is less than 1/(4k) of the smaller summand. Check both placements, the prime-power bounds (7)–(8) and the divisor count.

**Why it mattered in the search**

A positive result would transfer to actual equalities. The refutation proves that the forced dyadic valuation, the stated real sizes and the published numerical concentration bounds together permit unbounded ratios. The exponent-product conjecture for exact addition remains open.

**What this argument left unresolved**

The examples have nonzero defect, Z/H→0 for the smaller summand, and r/k→∞. A linear bound for genuine equalities, or for the stricter relaxation with comparable labels and both summands in the middle third, remains open here. When min(X,Y)&lt;2^(kβ+2), size and divisibility force exact equality and give no independent contradiction.

**Sources cited in the record** · [S611](../sources/s601.md#s611) [S708](../sources/s676.md#s708)

[Read the note](../../proofs/ThreePowers.md#the-full-congruence-at-two-and-the-real-sizes) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/least-exponent-product-at-full-dyadic-precision.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ThreePowers.md](../../proofs/ThreePowers.md#the-full-congruence-at-two-and-the-real-sizes) — For each placement an infinite sequence has k&lt;s&lt;r all prime, pairwise coprime squarefree bases, β=1, equal depths three, all the required real and congruence conditions, and e₁e₂/(√k log H)→1/(2 log 2). The proof also checks the previous numerical bounds and proves that Q^k does not divide the defect.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.full_dyadic_generator_squares, Beal.full_dyadic_signed_residue, Beal.full_dyadic_exact_part, Beal.full_dyadic_small_defect` — Checks the exact depth of successive squares of a 5 mod 8 residue, the signed residue, equivalence with the exact 2-part, and the size-to-zero threshold. Prime distribution, the size intervals and the infinite construction are in the written proof.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf#page=5>) — Theorem 1.3 supplies primes in the required reduced progressions in intervals of positive relative width, for each fixed modulus and width.
- **Reference** · [cs.umd.edu](<https://www.cs.umd.edu/~gasarch/BLOGPAPERS/BakerHarmanPintz.pdf#page=1>) — Theorem 1 supplies a prime in &#91;x−x^0.525,x&#93; for every sufficiently large x. The root interval has length ≫&#95;k x^(3/4).
- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#the-two-smallest-exponents-and-the-height) — Exact addition makes the signed odd-power sum or difference have valuation kβ. Unequal odd-base depths or a label at most four bound the ratio on genuine equalities.
- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#what-the-estimates-allow-at-equal-depths) — The earlier squarefree examples have equal depth three, unbounded exponent product divided by log H, and both summands strictly below H/2. Their construction establishes a residue modulo eight and leaves the full dyadic valuation unchecked.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [How does the common dyadic depth of the odd bases restrict the two smallest exponents?](gaps.md#least-exponent-product-at-common-dyadic-depth)

**See also**

- [Can the height bound the product of the two smallest exponents?](gaps.md#least-exponent-product-against-height)
