# The search for a global bound

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

A primitive counterexample would give coprime positive X + Y = H. The aim was to force H into an existing verified range. The search and unit tables are external inputs. The archive applies filters and compares the resulting thresholds.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Does the external theorem resolve the exact local goal and where did the methods diverge?](#beal-statement-and-height-comparison) · proved
- [Which unconditional height and radical restrictions apply to every primitive counterexample?](#height-and-radical) · proved
- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](#height-bound-for-three-exact-powers) · proved
- [Do the height and radical conditions alone imply the proposed bound?](#height-bound-without-power-hypotheses) · refuted
- [Can the three-inertia rational-cover argument for (3,5,p) transfer to arbitrary reduced signatures?](#rational-cover-transfer-from-three-five-p) · proved
- [Does the wider height estimate hold for cube-full coprime sums with two exact powers?](#two-power-height-bound) · open
- [When is at least one radical at a largest prime exponent globally nontrivial?](#specified-radicals-at-the-largest-exponent) · proved
- [Must a counterexample on which every pair fails have height strictly above the fifth power of its radical?](#fifth-power-height-exclusion-when-all-three-pairs-fail) · proved
- [Are there only finitely many heights of bounded radical quality on which all three pairs fail?](#finiteness-at-bounded-radical-quality) · proved
- [How many primitive representations by two fixed powers can have their signed sum supported on the primes of R?](#counting-diagonal-sums-on-prime-support) · proved
- [How many primitive three-power equalities can occur up to a given height?](#counting-primitive-equalities-by-height) · proved
- [Would one primitive counterexample force polynomially many others?](#primitive-counterexample-amplification) · inconclusive
- [Can a polynomial identity on the surface of the input root give a second primitive multiplier pair?](#primitive-multiplier-substitutions) · proved
- [Can a quadratic identity always produce a larger primitive equality in the same finite family?](#larger-primitive-equality-in-the-same-finite-prime-family) · open
- [Does minimising height within the three square classes preserve the three powers?](#the-smallest-sum-in-the-three-square-classes) · proved
- [Can a rational change of parameter descend using only the three prescribed multiplicities?](#when-changing-the-isolated-term-can-lower-height) · proved
- [Can choosing among the three exponent primes always produce an unramified product for a primitive equality?](#three-designated-exponents) · inconclusive
- [What decides whether the weighted product at a repeated largest exponent gives an unramified extension?](#an-unramified-extension-at-a-repeated-largest-exponent) · proved
- [Can the two radical orderings cancel their ramification at the largest prime?](#ramification-for-three-distinct-exponents) · proved
- [Can every exponent be covered when all three bases are at most six?](#all-exponents-through-base-six) · proved
- [What did the exhaustive bounded search of power values find?](#finite-search-through-base-256) · bounded

## Statements and arguments

<a name="beal-statement-and-height-comparison"></a>

### Does the external theorem resolve the exact local goal and where did the methods diverge?

- **Setting** · All positive integer bases and integer exponents at least three.
- **Input** · OpenAI common-prime theorem. [github.com](<https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Main.lean#L31-L44>)
- **Input** · MIT checks and target match. [math.mit.edu](<https://math.mit.edu/~drew/beal/index.html>)

**Conclusion under these assumptions**

The common-prime statement at d8a83e95f278 is definitionally equivalent to the local goal. The paper’s rational bound for at most one cube exponent lies inside the existing search.

**Argument**

Compare the pinned theorem with the local definition, then compare the separate paper’s two height reductions with the search and known two-cube range.

**Attribution and scope**

OpenAI supplied the proof and MIT reported its verification. The local Lean declaration compares the transcribed proposition with our goal. It would do so even if the proof were absent.

**Why it mattered in the search**

The external proof settles the target. Our own methods did not prove the spectral estimate.

**What this argument left unresolved**

The external project was not replayed locally. The paper takes a different route from Lean.

**Sources cited in the record** · [S392](../sources/s376.md#s392) [S522](../sources/s451.md#s522)

[Read the note](../../proofs/BealComparison.md) · [Lean (supporting steps)](../../lean/BealComparison.lean) · [Source record (JSON)](../records/beal-statement-and-height-comparison.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BealComparison.md](../../proofs/BealComparison.md) — Compare the pinned theorem with the local definition, then compare the separate paper’s two height reductions with the search and known two-cube range.
- **Lean · support** · [BealComparison.lean](../../lean/BealComparison.lean) `Beal.Comparison.sameGoal` — Definitional equivalence of the transcribed statement and Beal.Conjecture.
- **Lean · support** · [BealComparison.lean](../../lean/BealComparison.lean) `Beal.Comparison.heightOverlap` — Comparison of the powers of two in the two search ranges.

Recorded checks from the repository root

```sh
lake build BealComparison
```

</details>

**Extends**

- [What uniform cutoff follows from the rational abc statement checked at MIT?](abc.md#rational-abc-cutoff-for-beal)

<a name="height-and-radical"></a>

### Which unconditional height and radical restrictions apply to every primitive counterexample?

- **Setting** · Take any positive primitive counterexample A^r+B^s=C^u=H with reduced exponents and R=rad(ABC).
- **Input** · The published bounded search places H at least at 2^80. Completeness of the two S-unit tables in the support ranges is an external input. [FullConjecture.md](../../proofs/FullConjecture.md)

**Conclusion under these assumptions**

Every such equality has H≥2^80, R^105&lt;H^71, R&gt;10^7, and a prime divisor of R at least 59.

**Argument**

Combine the published bounded search, the reciprocal-exponent estimate after the resolved small signatures, and filtering of the two complete S-unit tables.

**Attribution and scope**

Sikora supplied the search threshold. Von Känel and Matschke supplied the unit tables. The local work filters those tables for three powers and combines the surviving restrictions with the signature estimates. See the [source comparison](../PRIOR-ART.md#fixed-signatures-covers-and-search).

**Why it mattered in the search**

These restrictions place every hypothetical counterexample in the specified height and support ranges.

**What this argument left unresolved**

A uniform upper bound such as H^6≤2^96 R^7 on the remaining three-power domain would bridge to the certified search. The present bounds allow much larger heights.

**Possible sources in related files** · [S020](../sources/s001.md#s020) [S101](../sources/s076.md#s101) [S103](../sources/s076.md#s103) [S155](../sources/s151.md#s155) [S208](../sources/s151.md#s208) [S211](../sources/s151.md#s211) [S226](../sources/s226.md#s226) [S235](../sources/s226.md#s235) [S302](../sources/s301.md#s302) [S325](../sources/s301.md#s325) [S348](../sources/s301.md#s348) [S597](../sources/s526.md#s597) [S613](../sources/s601.md#s613) [S620](../sources/s601.md#s620) [S621](../sources/s601.md#s621) [S645](../sources/s601.md#s645) [S661](../sources/s601.md#s661) [S722](../sources/s676.md#s722)

[Catalogue entry](../../research/catalogue/part-10.md#height-and-radical) · [Related note](../../proofs/FullConjecture.md) · [Source record (JSON)](../records/height-and-radical.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FullConjecture.md](../../proofs/FullConjecture.md) — Every such equality has H≥2^80, R^105&lt;H^71, R&gt;10^7, and a prime divisor of R at least 59.
- **Reference** · [FullConjecture.md](../../proofs/FullConjecture.md#what-the-complete-support-tables-decide) — The published complete tables exclude the two entire ranges of prime support.

</details>

<a name="height-bound-for-three-exact-powers"></a>

### Can the three exact powers bound the height uniformly as the exponents and primes vary?

- **Setting** · Let A^r+B^s=C^u=H be a primitive positive integer equality with reduced exponents r,s,u, each 4 or an odd prime. Put R=rad(ABC).
- **Input** · A counterexample would have H≥2^80 and R^105&lt;H^71. The published search covers every candidate below that height. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)
- **Input** · The externally checked Beal theorem excludes any such primitive equality. [github.com](<https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal/Main.lean#L31-L44>)

**Conclusion under these assumptions**

Every such equality with H≥2^80 satisfies H^6≤2^96 R^7. All exponent labels, base prime divisors and their multiplicities are allowed to vary.

**Argument**

Apply the existing height, gap and prime-support estimates to the same putative least-height triple. Track the constants when the right radical, largest prime and all three exponent labels vary. Test whether the exact third power controls a parameter on which the other estimates depend. On 15 December 2026 the pinned external theorem was compared to the local target. It makes this implication vacuous.

**Attribution and scope**

This was the numerical target for a proof. The archive explains why the target would suffice. The independent derivation of that inequality was missing.

**Why it mattered in the search**

The estimate and R^105&lt;H^71 would give H^19&lt;2^1440, contradicting H≥2^80. A weaker effective estimate with slope below 105/71 would leave an explicit finite range to discharge.

**What this argument left unresolved**

No primitive examples exist by the external theorem. A direct height argument and a broader hypothesis on the factors are separate questions.

**Sources cited in the record** · [S392](../sources/s376.md#s392)

[Read the note](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice) · [Source record (JSON)](../records/height-bound-for-three-exact-powers.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Reference** · [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice) — The conditional height calculation gives the sufficient numerical threshold.
- **Reference** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md) — For fixed right radical the available bounds cover a fixed left exponent or a power-saving gap.
- **Reference** · [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md) — The small-prime share estimate depends on the chosen support of the right base.
- **Reference** · [height-from-three-prime-supports.json](../../research/records/height-from-three-prime-supports.json) — The narrower result bounds height when the product of (exponent+1) over the actual base primes exceeds its stated threshold. It permits moving supports and gives a stronger subexponential estimate on part of the balanced range.
- **Written argument · support** · [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#the-complementary-height-range) — For genuine squarefree-base equalities the exact divisor count cancels out of the balanced height inequality (6). Balanced triples of coprime powers satisfy the numerical upper estimates while log H/log R grows without bound. Their left sum is strictly below H, so they leave the claim for equalities open.
- **Reference** · [even-base-superelliptic-height-comparison.json](../../research/records/even-base-superelliptic-height-comparison.json) — For fixed distinct outside primes at least seven, every rational diagonal rescaling in the tested superelliptic theorem incurs the even-base radical. The squarefree-even-base height comparison is automatic, and the earlier exponent product V stays below R even for arbitrary multiplicities at large p.
- **Reference** · [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-independent-height-estimate) — The radical partition gives R^156&lt;H^103 outside two individual signatures and a specified family with two cubes. On that complement an independent effective H≤K R^(3/2) would bound H by K^104.
- **Reference** · [PowerSUnitHeight.md](../../proofs/PowerSUnitHeight.md) — Every signed power S-unit normalization misses the strict place-count test. In the balanced squarefree range the full S-regulator alone exceeds the normalized height when the second-largest prime is sufficiently large.
- **Written argument · support** · [ThreeContact.md](../../proofs/ThreeContact.md) — For the specified three simultaneous divisibilities, the successive coefficient minima have exact ratio H/R in every degree. Positive-degree sharpness also holds for the stated root blocks above the crossing. This identifies a limitation of a single weighted degree.
- **Reference** · [mixed-weights-and-transverse-orders.json](../../research/records/mixed-weights-and-transverse-orders.json) — The minimum persists across weights in the stated norm, with an extra moment bound for cancellation.
- **Reference** · [three-inverses-for-a-unit-transverse-derivative.json](../../research/records/three-inverses-for-a-unit-transverse-derivative.json) — The minimum for a unit transverse differential is within fixed factors of Dⁿ times the largest of three centered modular inverses.
- **Reference** · [height-from-the-three-inverse-residues.json](../../research/records/height-from-the-three-inverse-residues.json) — Effective height in the primes left in an inverse and its shifted product, even for varying labels. The squarefree factor in the shifted product is uncontrolled.
- **Reference** · [prime-sharing-among-six-shifts.json](../../research/records/prime-sharing-among-six-shifts.json) — For bounded coefficients three distinct outside primes are needed in the generic case. The full lifted product is a negative square.
- **Reference** · [six-shifts-at-arbitrary-local-depth.json](../../research/records/six-shifts-at-arbitrary-local-depth.json) — All six centered shifts can meet the prime tests separately with moving supports at arbitrary local depth and real precision. The defect is positive.
- **Reference** · [AbcExplicit.md](../../proofs/AbcExplicit.md) — The rational abc input gives an explicit uniform cutoff and the desired slope with an excessively large multiplier.
- **Reference** · [AbcPowerSlots.md](../../proofs/AbcPowerSlots.md) — With the project 11 intermediate statements, eight variables and depth 512 suffice for a smaller absolute cutoff. No small multiplier follows.
- **Reference** · [AbcVanishing.md](../../proofs/AbcVanishing.md) — With the intermediate project 11 inputs, log H &lt; 2^10603537275271177900005 and H &lt; 2^(2^(2^74)).
- **Reference** · [CoupledSiegel.md](../../proofs/CoupledSiegel.md) — With the effective Siegel input and C=3^(2^420), r≤5C, s≤20C^3 and u≤400C^6, independently of the prime supports.
- **Written argument · claim** · [BealComparison.md](../../proofs/BealComparison.md) — Vacuity using the externally checked common-prime theorem. This is not an independent height proof.

</details>

**Uses**

- [Which unconditional height and radical restrictions apply to every primitive counterexample?](strategy.md#height-and-radical)

**See also**

- [Does the wider height estimate hold for cube-full coprime sums with two exact powers?](strategy.md#two-power-height-bound)
- [When does the radical of the right base bound the height effectively?](gaps.md#when-the-right-hand-primes-give-a-finite-search)
- [Can small-prime factors in a left base lead to a finite search?](support.md#what-small-primes-contribute-to-the-left-bases)
- [What is the least coefficient size at each order of vanishing under simultaneous divisibility at all three terms?](polynomials.md#three-divisibilities-in-every-degree)
- [Can distinct weighted degrees reduce the minimum cost at a prescribed order of vanishing?](polynomials.md#mixed-weights-and-transverse-orders)
- [What controls the cost of prescribing one unit transverse derivative?](polynomials.md#three-inverses-for-a-unit-transverse-derivative)
- [Can the three inverse residues give a height estimate with no bound on the exponents?](lattices.md#height-from-the-three-inverse-residues)
- [How many of the six inverse shifts can one prime divide?](lattices.md#prime-sharing-among-six-shifts)
- [Can all six shifts acquire separate odd-order primes at arbitrary fixed support depth and real accuracy?](lattices.md#six-shifts-at-arbitrary-local-depth)
- [What uniform cutoff follows from the rational abc statement checked at MIT?](abc.md#rational-abc-cutoff-for-beal)
- [How much can three exact powers reduce the rational abc transfer threshold?](abc.md#eight-variables-for-three-powers)
- [Can a shared Bézout relation lower the rational vanishing threshold for three perfect powers?](abc.md#shared-bezout-for-rational-vanishing)
- [Can three Siegel inequalities bound the largest exponent independently of all three bases?](abc.md#coupled-siegel-exponent-bounds)

<a name="height-bound-without-power-hypotheses"></a>

### Do the height and radical conditions alone imply the proposed bound?

- **Setting** · Consider any positive coprime sum X + Y = H with H ≥ 2^80, R = rad(XYH) and R^105 &lt; H^71. No perfect-power conditions are imposed in this relaxation.

**Statement refuted**

Every sum satisfying just those height and radical conditions has H^6 ≤ 2^96 R^7.

**How the test fails**

Compute the height and prime support of Rubin’s coprime equality and compare the powers as integers.

**Why it mattered in the search**

This tests whether a proof of the height estimate could dispense with the power hypotheses.

**What this argument left unresolved**

The first summand has valuation one at 79. The proposed estimate on cube-full sums with two perfect powers remains open.

**Possible sources in related files** · [S020](../sources/s001.md#s020) [S101](../sources/s076.md#s101) [S103](../sources/s076.md#s103) [S155](../sources/s151.md#s155) [S208](../sources/s151.md#s208) [S211](../sources/s151.md#s211) [S226](../sources/s226.md#s226) [S235](../sources/s226.md#s235) [S302](../sources/s301.md#s302) [S325](../sources/s301.md#s325) [S348](../sources/s301.md#s348) [S597](../sources/s526.md#s597) [S613](../sources/s601.md#s613) [S620](../sources/s601.md#s620) [S621](../sources/s601.md#s621) [S636](../sources/s601.md#s636) [S645](../sources/s601.md#s645) [S661](../sources/s601.md#s661) [S722](../sources/s676.md#s722)

[Read the note](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice) · [Computation (supporting steps)](../../scripts/verify_full_support.py) · [Source record (JSON)](../records/height-bound-without-power-hypotheses.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Counterexample · claim** · [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice) — Rubin’s equality satisfies the stated hypotheses and gives R = 638585132439633990 and H^6 &gt; 2^96 R^7.
  - 5^22 · 79 · 45949 + 3^2 · 13^18 · 61^3 = 2^23 · 17^4 · 251^2 · 1733^3.
- **Computation · support** · [verify_full_support.py](../../scripts/verify_full_support.py) — The checker verifies the equality, coprimality, prime support and strict height comparisons.
  - The single displayed Rubin triple.

Recorded checks from the repository root

```sh
PYTHONPATH=scripts python3 -B -c 'from verify_full_support import verify_height_inputs; verify_height_inputs()'
```

</details>

<a name="rational-cover-transfer-from-three-five-p"></a>

### Can the three-inertia rational-cover argument for (3,5,p) transfer to arbitrary reduced signatures?

- **Setting** · Take the fixed-signature rational-cover transfer that cancels the three marked inertia groups using the source exponents, with p≥11 prime.

**Conclusion under these assumptions**

The transfer only permutes 3,5,p. The reduced signature (3,4,11), for example, is outside its scope.

**Argument**

Compare the three marked multiplicities in the rational cover against its ramification budget.

**Why it mattered in the search**

The transfer alone cannot turn the fixed-family results into a general Beal proof.

**What this argument left unresolved**

A global approach with a different invariant or additional arithmetic input is required for other signatures.

**Possible sources in related files** · [S020](../sources/s001.md#s020) [S101](../sources/s076.md#s101) [S103](../sources/s076.md#s103) [S155](../sources/s151.md#s155) [S208](../sources/s151.md#s208) [S211](../sources/s151.md#s211) [S226](../sources/s226.md#s226) [S235](../sources/s226.md#s235) [S302](../sources/s301.md#s302) [S325](../sources/s301.md#s325) [S348](../sources/s301.md#s348) [S597](../sources/s526.md#s597) [S613](../sources/s601.md#s613) [S620](../sources/s601.md#s620) [S621](../sources/s601.md#s621) [S645](../sources/s601.md#s645) [S661](../sources/s601.md#s661) [S722](../sources/s676.md#s722)

[Catalogue entry](../../research/catalogue/part-11.md#fixed-exponent-families) · [Related note](../../proofs/FullConjecture.md) · [Source record (JSON)](../records/rational-cover-transfer-from-three-five-p.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FullConjecture.md](../../proofs/FullConjecture.md#how-far-the-existing-covers-reach) — The transfer only permutes 3,5,p. The reduced signature (3,4,11), for example, is outside its scope.

</details>

<a name="two-power-height-bound"></a>

### Does the wider height estimate hold for cube-full coprime sums with two exact powers?

- **Setting** · Take positive coprime X + Y = H, H ≥ 2^80 and R = rad(XYH). Every prime in the product has multiplicity at least three, and at least two terms are perfect powers with exponent ≥ 3.
- **Input** · A primitive Beal counterexample has H ≥ 2^80 and R^105 &lt; H^71. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)

**Unproved target**

Every sum in this domain satisfies H^6 ≤ 2^96 R^7.

**Route considered**

Test actual sums in the wider domain, derive necessary growth along the Cohn doubling orbit and seek a uniform upper bound.

**Why it mattered in the search**

Combining this estimate with the strict height–radical inequality for a Beal counterexample would force H &lt; 2^80.

**What this argument left unresolved**

Prove the inequality on the entire stated domain or exhibit an admissible counterexample. The bound on the doubling orbit itself remains open.

**Possible sources in related files** · [S020](../sources/s001.md#s020) [S025](../sources/s001.md#s025) [S101](../sources/s076.md#s101) [S103](../sources/s076.md#s103) [S155](../sources/s151.md#s155) [S208](../sources/s151.md#s208) [S211](../sources/s151.md#s211) [S226](../sources/s226.md#s226) [S235](../sources/s226.md#s235) [S266](../sources/s226.md#s266) [S302](../sources/s301.md#s302) [S325](../sources/s301.md#s325) [S348](../sources/s301.md#s348) [S562](../sources/s526.md#s562) [S565](../sources/s526.md#s565) [S597](../sources/s526.md#s597) [S613](../sources/s601.md#s613) [S620](../sources/s601.md#s620) [S621](../sources/s601.md#s621) [S645](../sources/s601.md#s645) [S661](../sources/s601.md#s661) [S722](../sources/s676.md#s722)

[Read the note](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice) · [Lean (supporting steps)](../../lean/Beal.lean) · [Source record (JSON)](../records/two-power-height-bound.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.height_lt_of_radical_bound` — The implication from the proposed radical inequality to the height cutoff is formalized.
- **Reference** · [CohnHeight.md](../../proofs/CohnHeight.md#exact-checks-and-scope) — Two admissible iterates pass the bound. This is finite evidence.

Recorded checks from the repository root

```sh
lake env lean lean/Beal.lean
```

</details>

**See also**

- [Do the height and radical conditions alone imply the proposed bound?](strategy.md#height-bound-without-power-hypotheses)

<a name="specified-radicals-at-the-largest-exponent"></a>

### When is at least one radical at a largest prime exponent globally nontrivial?

- **Setting** · Write B^p as the absolute difference of A^r and a signed C^s with reduced labels r,s≤p.
- **Additional condition** · For the two-ordering criterion assume r,s&lt;p, r&gt;2⌊p/r⌋+1 and p² does not divide AC.

**Conclusion under these assumptions**

Under the two-ordering criterion some specified factor has nonzero class modulo roots of unity and pth powers. When r=p, s&lt;p and s v&#95;p(C)≤p, every factor in that ordering has nonzero class.

**Argument**

Descend roots to individual factor fields and test the resulting polynomial identities modulo p², using valuations in the tied case.

**Why it mattered in the search**

A nonzero class supplies a degree-p Kummer extension attached to those actual bases.

**What this argument left unresolved**

Ramification and the class group must still exclude the resulting extension. Outside the stated ranges the factors can pass the tests.

**Possible sources in related files** · [S005](../sources/s001.md#s005) [S175](../sources/s151.md#s175) [S316](../sources/s301.md#s316) [S653](../sources/s601.md#s653) [S725](../sources/s676.md#s725)

[Catalogue entry](../../research/catalogue/part-07.md#specified-radicals-at-the-largest-exponent) · [Related note](../../proofs/PowerRadicals.md) · [Source record (JSON)](../records/specified-radicals-at-the-largest-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PowerRadicals.md](../../proofs/PowerRadicals.md) — Under the two-ordering criterion some specified factor has nonzero class modulo roots of unity and pth powers. When r=p, s&lt;p and s v&#95;p(C)≤p, every factor in that ordering has nonzero class.

</details>

<a name="fifth-power-height-exclusion-when-all-three-pairs-fail"></a>

### Must a counterexample on which every pair fails have height strictly above the fifth power of its radical?

- **Setting** · Let X+Y=H be primitive in three nonunit positive powers of reduced labels 4 or odd primes, freely and independently chosen. Put R=rad(XYH), and on each term take the gcd of its prime multiplicities above 3, with empty gcd zero.
- **Additional condition** · All three pair gcds exceed two.
- **Input** · The ordered pair gcds a&lt;b&lt;c are pairwise coprime, and stripping 2 and 3 leaves powers of the three incident products ab,ac,bc. [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#the-remaining-global-equation)
- **Input** · Every counterexample has H≥2^80 and reciprocal sum of its original labels at most 71/105. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)
- **Input** · The complete support-table power test gives R&gt;10^7. [FullConjecture.md](../../proofs/FullConjecture.md#what-the-complete-support-tables-decide)

**Conclusion under these assumptions**

At every height on this branch R&lt;6H^(1/6) and H&gt;R^5. More precisely log H/log R&gt;6(1−log(6)/log(10^7)). For every rational 5≤K&lt;6, the additional condition H≤R^K yields H&lt;6^(6K/(6−K)).

**Argument**

Use the lcm of each original label and its incident pair-gcd product. The raw reciprocal sum is at most 1/6 except at the edge triple (3,4,5). There, at least one actual prime label is at least seven and is coprime to all three incident products. Its saving gives an exponent at most 11/70.

**Why it mattered in the search**

This excludes the whole H≤R^5 range of a hypothetical least counterexample failing all three pairs, previously excluded up to R^4. Every prime support, multiplicity and placement of two and three is allowed.

**What this argument left unresolved**

Above the excluded quality threshold and below K=6 the effective interval can still contain unchecked heights. A computable cutoff for arbitrary fixed K≥6 remains open. Equalities passing a pair test are outside the claim.

**Sources cited in the record** · [S211](../sources/s151.md#s211) [S603](../sources/s601.md#s603)

[Read the note](../../proofs/BoundedRadicalQuality.md#the-fifth-power-exclusion) · [Lean (supporting steps)](../../lean/BoundedRadicalQuality.lean) · [Computation (supporting steps)](../../scripts/verify_full_support.py) · [Source record (JSON)](../records/fifth-power-height-exclusion-when-all-three-pairs-fail.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BoundedRadicalQuality.md](../../proofs/BoundedRadicalQuality.md#the-fifth-power-exclusion) — All edge sizes, actual label placements and signs, including exclusion of small labels using the signed fifth-power equation. The effective range and height-search comparison follow.
- **Lean · support** · [BoundedRadicalQuality.lean](../../lean/BoundedRadicalQuality.lean) `Beal.BoundedRadicalQuality.six_times_edge_sum` — Cleared reciprocal inequality off the exceptional edge triple for arbitrary ordered integers under the stated coprimality.
- **Lean · support** · [BoundedRadicalQuality.lean](../../lean/BoundedRadicalQuality.lean) `Beal.BoundedRadicalQuality.extra_label_gain` — Cleared inequality (3p+1)/(20p)≤11/70 for every p≥7.
- **Lean · support** · [BoundedRadicalQuality.lean](../../lean/BoundedRadicalQuality.lean) `Beal.BoundedRadicalQuality.fifth_power_search_range` — Exact comparison 6^30&lt;2^80.
- **Reference** · [perso.imj-prg.fr](<https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2>) — Darmon–Merel, Main Theorem (2), signed nontrivial primitive n-th powers summing to a square, n≥4. Applied with n=5 when the third term is a fourth power.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2410.21552#page=2>) — Sikora, §2, published height range. Every nonunit base below height 2^80 has label below 80 and falls within the reported exponent and height limits.
- **Computation · support** · [verify_full_support.py](../../scripts/verify_full_support.py) — Replays the height-input arithmetic and filters all 2,045,231 distinct table triples. Zero products were cube-full. The first table gives R&gt;10^7 using von Känel–Matschke's completeness theorem. Sikora's published search is a separate input.
  - Existing reduced-label arithmetic below 105, ten published square-term witnesses, and the two pinned support tables with 432,408 and 1,663,449 rows.

Recorded checks from the repository root

```sh
lean lean/BoundedRadicalQuality.lean
python3 -B scripts/verify_full_support.py
```

</details>

**Uses**

- [Which unconditional height and radical restrictions apply to every primitive counterexample?](strategy.md#height-and-radical)

**Extends**

- [How large can the radical be if all three pairs fail the multiplicity test outside two and three?](remainders.md#radical-when-all-three-pairs-fail)

**See also**

- [Can heights be bounded effectively when all three pairs fail and the height is at most a fixed power of the radical?](support.md#effective-height-for-bounded-radical-quality)

<a name="finiteness-at-bounded-radical-quality"></a>

### Are there only finitely many heights of bounded radical quality on which all three pairs fail?

- **Setting** · Start from any primitive positive X+Y=H in three nonunit powers with independently reduced labels, and put R=rad(XYH). The pair gcds are taken on the three within-term gcds of valuations at primes above three, with empty gcd zero.
- **Additional condition** · All three pair gcds exceed two. Fix a rational K=u/v≥5 in lowest terms and impose H≤R^K. Supports, depths and placement of the small primes remain free.
- **Input** · The ordered pair gcds a&lt;b&lt;c are pairwise coprime and R&lt;6H^σ with σ=(a+b+c)/(abc). [part-01.md](../../research/catalogue/part-01.md#the-radical-when-all-three-pairs-fail)

**Conclusion under these assumptions**

For each K there are only finitely many such heights. In the strict case σ&lt;1/K one has H&lt;6^(6u²(1+6u²)). Any sequence on the all-pairs-failing branch whose heights tend to infinity must have log H/log R tending to infinity.

**Argument**

Bound ab via the exact reciprocal sum and clear the positive rational gap on its strict side. In the other case ab&lt;3K. For each such pair, reduce the depths at 2 and 3 modulo a,b,ab and apply Darmon–Granville to the finitely many proper signed hyperbolic equations. The largest pair gcd c may remain unbounded in this reduction.

**Why it mattered in the search**

Arbitrarily large counterexamples from this branch cannot keep R≥H^η for any fixed η&gt;0. The remaining finite set at each K may contain an isolated least counterexample.

**What this argument left unresolved**

For σ≥1/K with ab&lt;3K the fixed curves have no computable eligible-point height bound from this proof. The actual denominator support and the two numerator powers are retained. The proof also permits both H and its radical quality to grow without bound.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Read the note](../../proofs/BoundedRadicalQuality.md#proper-solutions-on-fixed-curves) · [Lean (supporting steps)](../../lean/BoundedRadicalQuality.lean) · [Source record (JSON)](../records/finiteness-at-bounded-radical-quality.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BoundedRadicalQuality.md](../../proofs/BoundedRadicalQuality.md) — Uniform strict-gap cutoff, bounded two-edge product, all small-prime and height placements, fixed-divisor reduction including composite edges, properness and the limit along sequences.
- **Lean · support** · [BoundedRadicalQuality.lean](../../lean/BoundedRadicalQuality.lean) `Beal.BoundedRadicalQuality.positive_gap` — For a positive integer numerator D with wc=D+t and w&gt;0, c≤D(1+t). This controls the reciprocal gap independently of c.
- **Lean · support** · [BoundedRadicalQuality.lean](../../lean/BoundedRadicalQuality.lean) `Beal.BoundedRadicalQuality.restore_depth` — The exact integer coefficient and root reconstruction after retaining a divisor of the exponent at one prime, for every depth including zero.
- **Lean · support** · [BoundedRadicalQuality.lean](../../lean/BoundedRadicalQuality.lean) `Beal.BoundedRadicalQuality.height_from_chart` — For each positive placement the maximum of the original terms is at most (|A|+C) max(x,z^b)^a.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville, Theorem 2 and its proof in §3. Finiteness of proper integer solutions for each fixed nonzero signed coefficient triple and hyperbolic signature.
- **Written argument · support** · [BoundedRadicalQuality.md](../../proofs/BoundedRadicalQuality.md#the-denominator-in-an-effective-height-bound) — Both rational numerators and denominators are in lowest terms. The effective S-integral bound recovers the original height once the denominator primes are bounded.

Recorded checks from the repository root

```sh
lean lean/BoundedRadicalQuality.lean
```

</details>

**Uses**

- [How large can the radical be if all three pairs fail the multiplicity test outside two and three?](remainders.md#radical-when-all-three-pairs-fail)

**Extends**

- [Can two pair gcds have bounded reduced divisors along a sequence whose heights tend to infinity?](support.md#bounded-divisors-on-two-shared-exponent-pairs)

**See also**

- [Can heights be bounded effectively when all three pairs fail and the height is at most a fixed power of the radical?](support.md#effective-height-for-bounded-radical-quality)

<a name="counting-diagonal-sums-on-prime-support"></a>

### How many primitive representations by two fixed powers can have their signed sum supported on the primes of R?

- **Setting** · Fix arbitrary integers r,s≥3, independent signs sigma,tau=±1 and a squarefree integer R≥1. Count ordered positive coprime a,b with W=sigma a^r+tau b^s&gt;0 and rad(W) dividing R. Use rad(1)=1.

**Conclusion under these assumptions**

The number of these pairs, with no bound on the valuations of W or support of ab, is at most C&#95;(r,s) R^E&#95;(r,s) with explicit constants depending on r,s alone.

**Argument**

Write W=Dw^lcm(r,s) and scale the remaining coordinates. Coprimality makes the reduced denominator of x recover w. Use Evertse–Silverman's Theorem 1(a) on each D, bound the splitting-field discriminant via a binomial after stripping r-th powers and use Minkowski and the ideal zeta function to bound its class number. Sum over valuation vectors modulo lcm(r,s).

**Why it mattered in the search**

Every primitive three-power equality with two given labels supplies such a pair by isolating the third term in its actual signed position. For W=z^p its support product is at most T^(1/p) below height T. The same estimate covers every p on that support.

**What this argument left unresolved**

The exponent and prefactor depend on r,s. The estimate bounds a count and does not decide whether even one of the isolated terms is the third required perfect power.

**Sources cited in the record** · [S440](../sources/s376.md#s440)

[Read the note](../../proofs/PrimitiveEqualityCount.md#counting-the-other-two-powers-on-a-prescribed-support) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/counting-diagonal-sums-on-prime-support.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimitiveEqualityCount.md](../../proofs/PrimitiveEqualityCount.md#counting-the-other-two-powers-on-a-prescribed-support) — Explicit constants for all r,s≥3, all signs and every squarefree R. The proof includes R=1, reducible binomials and the genus-one case of two cubes.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.primitive_count_scaled_equation` — Signed rational scaling by compatible powers of w gives the diagonal equation of right side D.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.primitive_count_coordinate_injective` — When numerators are coprime to their denominator roots, equality of the scaled rational coordinates recovers both the denominator root and numerator.
- **Reference** · [ir.cwi.nl](<https://ir.cwi.nl/pub/1788/1788D.pdf#page=2>) — Evertse–Silverman, Theorem 1(a) and Lemma 1, bound the number of admissible S-integers x via the degree of a field containing two roots, the size of S and a class-group factor.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

<a name="counting-primitive-equalities-by-height"></a>

### How many primitive three-power equalities can occur up to a given height?

- **Setting** · For real T≥2, count distinct triples of positive coprime terms X≤Y with X+Y=H≤T, in which each of X,Y,H has an exponent equal to 4 or an odd prime. All bases, labels and multiplicities are free. Count a triple with several power representations only once.

**Conclusion under these assumptions**

For every real epsilon&gt;0 there exists C&#95;epsilon&gt;0 such that N(T)≤C&#95;epsilon T^epsilon for all T≥2, with one constant for the full domain.

**Argument**

Choose k with 1/k≤epsilon and L=max(5,4k). Two labels at least L give at most 3 T^(2/L)(log&#95;2 T)^2 possibilities. Only then maximize the two-power support exponents E over pairs below L and set P=max(L,k(E+1)). For a unique large label p≥P, sum the support bound over squarefree R≤T^(1/P), already allowing all p on each support. The remaining finite box uses fixed-signature finiteness, or effective bounded-height packing on fixed lifted curves for a computable C&#95;k.

**Why it mattered in the search**

This rules out growth of the counterexample count as a fixed positive power of the height limit, including along subsequences. It is compatible with an isolated counterexample or a sufficiently sparse infinite collection.

**What this argument left unresolved**

The bound gives neither emptiness nor finiteness across all signatures. It gives no largest possible height and excludes no individual equality beyond the unit and three-cube cases already known. The effective constant has not been evaluated.

**Sources cited in the record** · [S007](../sources/s001.md#s007) [S303](../sources/s301.md#s303) [S340](../sources/s301.md#s340) [S440](../sources/s376.md#s440)

[Read the note](../../proofs/PrimitiveEqualityCount.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/counting-primitive-equalities-by-height.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimitiveEqualityCount.md](../../proofs/PrimitiveEqualityCount.md) — Counts distinct term triples for every reduced signature and height, all multiplicities and signed placements. The two thresholds are fixed in order before T. The fixed-cover and fixed-field construction also gives a computable C&#95;k for exponent 1/k without finding all points on any of the fixed curves.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.primitive_count_exponent_cutoff` — For z&gt;0 and k(E+1)≤p, z^p≤H implies (z^(E+1))^k≤H. This is the integer exponent inequality for summing the support bound.
- **Reference** · [doi.org](<https://doi.org/10.5281/zenodo.24700489>) — Yi Yu, November 30, 2026, Theorem 1 and p. 4, already states the sub-power count for the broader Fermat–Catalan domain. The preprint proves an effective large-label estimate by a unit equation at a fixed base and invokes fixed-signature finiteness for the rest. The present proof uses Evertse–Silverman on a whole prime support and separately makes the full count constant computable. The primary PDF checked has SHA-256 e3275779efe50d94a526b8d41c1824626d1078d491d1481eb35c06108cf46b39.
- **Reference** · [doi.org](<https://doi.org/10.1112/blms/27.6.513>) — Darmon and Granville, Theorem 2 and §3. The finitely many hyperbolic signatures below the second cutoff contribute finitely many primitive solutions. Their cover and specialization supply a separate way to count up to T effectively.
- **Reference** · [ir.cwi.nl](<https://ir.cwi.nl/pub/1788/1788D.pdf#page=2>) — Evertse–Silverman, Theorem 1(a), counts rational S-integral x with f(x) a nonzero rational s-th power. The signed support lemma applies this to every bounded pair before the sum over R.
- **Reference** · [annals.math.princeton.edu](<https://annals.math.princeton.edu/2021/194-1/p04>) — Alternative considered. Their Theorem 1.1 retains the Jacobian rank and requires genus at least two. The moving-support proof uses the S-integral theorem instead.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [How many primitive representations by two fixed powers can have their signed sum supported on the primes of R?](strategy.md#counting-diagonal-sums-on-prime-support)

**See also**

- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](strategy.md#height-bound-for-three-exact-powers)
- [Which reduced signatures can escape the radical margin 1/156?](witness.md#reciprocal-radical-partition)

<a name="primitive-counterexample-amplification"></a>

### Would one primitive counterexample force polynomially many others?

- **Setting** · Assume X=A^r, Y=B^s and H=C^u are positive, X+Y=H and gcd(X,Y)=1. The reduced exponents r,s,u can each be 4 or any odd prime. All bases, their prime divisors and their multiplicities are free.
- **Input** · For every epsilon&gt;0 the number N(T) of distinct primitive three-power sums of height at most T is at most C&#95;epsilon T^epsilon, with one constant over all signatures. [PrimitiveEqualityCount.md](../../proofs/PrimitiveEqualityCount.md)

**Proposed statement left undecided**

From every such starting equality one can deduce constants c,delta&gt;0 and arbitrarily large T with N(T)≥c T^delta. The constants may depend on that equality.

**What was tried**

For d=lcm(r,s), study the actual root at (1,1,C) on Z^u=XM^d+YN^d. A prime of X identifies the first term, so distinct admissible multiplier pairs give distinct term triples of height at most H L^d. Test whether polynomial multipliers on the surface with no common divisor can propagate the power identity, allowing the output exponent to change. Compare exact local roots near the seed with the one-parameter finiteness result.

**Why it mattered in the search**

Taking epsilon smaller than delta contradicts the counting theorem. Proving this implication for an arbitrary starting equality would therefore prove the full Beal conjecture.

**What this argument left unresolved**

No second primitive global power follows from the tested identities. The lower bound for unrestricted integer pairs, other arithmetic operations on a seed, and Beal itself remain open. The conditional amplification claim is not refuted.

**Sources cited in the record** · [S303](../sources/s301.md#s303)

[Read the note](../../proofs/PrimitivePowerAmplification.md) · [Source record (JSON)](../records/primitive-counterexample-amplification.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [PrimitivePowerAmplification.md](../../proofs/PrimitivePowerAmplification.md) — The target lower bound would contradict the count even if its positive exponent depended on the seed. The classified polynomial identities give only the original positive primitive pair. The seed also gives whole arithmetic progressions with prescribed local roots but only finitely many global powers on the tested line.
- **Written argument · support** · [PrimitiveEqualityCount.md](../../proofs/PrimitiveEqualityCount.md) — Gives the upper bound against which a lower bound from one starting equality could be compared.
- **Written argument · support** · [MovingPrimeRunge.md](../../proofs/MovingPrimeRunge.md#an-independent-restriction-from-the-two-outside-bases) — For one integer parameter and two fixed coprime polynomial bases with fixed exponents the existing argument gives an effective finite list. It does not treat both free coprime multipliers in this test.
- **Reference** · [doi.org](<https://doi.org/10.1112/blms/27.6.513>) — For each fixed hyperbolic target signature there are finitely many primitive triples. Any proposed lower bound in this family must account for the varying output exponent. The all-cube target is excluded by Fermat's theorem for cubes.

</details>

**Uses**

- [How many primitive three-power equalities can occur up to a given height?](strategy.md#counting-primitive-equalities-by-height)

<a name="primitive-multiplier-substitutions"></a>

### Can a polynomial identity on the surface of the input root give a second primitive multiplier pair?

- **Setting** · Over the algebraic closure of Q take nonzero X,Y, reduced labels r,s,u not all equal, d=lcm(r,s), F(M,N)=XM^d+YN^d and A the affine coordinate ring of Z^u=F(M,N). Take an integer v≥3 with (d,v) different from (3,3).
- **Setting** · For the consequence at a seed take coprime positive X=A&#95;0^r, Y=B&#95;0^s, X+Y=C^u, and require positive integer multipliers m,n with gcd(Xm,Yn)=1. The unit cases and all-equal input labels are already excluded. If d=v=3, a positive output is excluded by Fermat's theorem for cubes.
- **Additional condition** · The two nonzero multipliers P,Q are regular on this surface, have nonconstant ratio and no common curve of zeros, and F(P,Q) is a v-th power in its function field. These are properties of the proposed operation. The integer seed only supplies one point with coprime positive multipliers.

**Conclusion under these assumptions**

P,Q are ordinary linear forms in M,N. Their ratio is alpha&#42;(M/N) with alpha^d=1 or beta&#42;(N/M) with beta^d=(Y/X)^2, and v divides u. At the seed their only positive admissible projective value normalizes to (1,1). Thus no operation in this class gives a second pair, across all reduced signatures.

**Argument**

Use Riemann–Hurwitz along the scaling orbits of the normal surface, which have at most two exceptional places. This makes both multipliers homogeneous. For gcd(d,u)=1 their weights eliminate Z. For u dividing d use the cyclic projective curve and its root orders to force weight one. The binary map permutes the roots of F, and the positive reciprocal puts a prime of Y into m.

**Why it mattered in the search**

This rules out a class of operations that would start an amplification of a hypothetical counterexample. The obstruction allows both multipliers to use the third root and allows an arbitrary output exponent. It excludes no primitive equality.

**What this argument left unresolved**

A power occurring only at a special integer point, a formula with a common curve of zeros, a formula with a pole, or an operation on a further cover need not satisfy the hypotheses. There is no general lower bound exceeding the original seed.

**Sources cited in the record** · [S661](../sources/s601.md#s661)

[Read the note](../../proofs/PrimitivePowerAmplification.md#polynomial-substitutions-using-the-third-root) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/primitive-multiplier-substitutions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimitivePowerAmplification.md](../../proofs/PrimitivePowerAmplification.md#polynomial-substitutions-using-the-third-root) — The geometric classification holds for arbitrary nonzero coefficients under the stated labels and regularity assumptions. The positive conclusion uses a primitive Beal seed and the two exceptional cases explained in the hypotheses.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.amplification_scaling_orbit` — The two-exception ramification inequality is impossible for positive degree and d(1-1/v)≥2.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.amplification_tied_weight` — The tied-curve inequality forces weight less than two for d&gt;6 and v≥3.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.amplification_binary_degree` — When d(1-1/v)&gt;2, the d-exception ramification inequality forces degree one.
- **Reference** · [stacks.math.columbia.edu](<https://stacks.math.columbia.edu/tag/0C1B>) — The Riemann–Hurwitz formula in characteristic zero gives the exact total ramification for each of the three maps in the argument.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Extends**

- [Would one primitive counterexample force polynomially many others?](strategy.md#primitive-counterexample-amplification)

<a name="larger-primitive-equality-in-the-same-finite-prime-family"></a>

### Can a quadratic identity always produce a larger primitive equality in the same finite family?

- **Setting** · Let S be any finite set of rational primes containing 2. Take a primitive positive X+Y=H in three nonunit whole powers of exponent greater than two. Each whole term supplies its own exponent.
- **Additional condition** · Every prime of odd multiplicity in XYH belongs to S, and one or more whole terms have all prime factors in S. The set stays fixed during a move. Every hypothetical counterexample qualifies for at least one such S.
- **Input** · At fixed squarefree part D of XYH and fixed B, having only primes at most B outside 2D on at least one term bounds the height effectively at every signature. [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#effective-height-in-a-chart-with-bounded-denominator-primes)

**Unproved target**

For every such S and equality, choose two signed terms U,V whose sum is the signed third, and weights (a,b)=(1,2^k) or (2^k,1) for an integer k≥0. Some choice makes the normalized identity (aU−bV)²+4abUV=(aU+bV)² a primitive positive equality of strictly greater height in the same family. Move negative terms across and remove the common gcd. All output terms must be nonunit whole powers of independently chosen exponents greater than two, all odd-multiplicity primes must belong to S, and at least one output term must have all its prime factors in S.

**Route considered**

Normalize the two actual signed terms at their relative dyadic depth and retain the square height and square summand for the next step. Use the three actual powers, the odd squarefree part and signed generalized Fermat classifications to bound the length of every path, allowing each weight and pair to depend on its integer point.

**Why it mattered in the search**

Given a counterexample, take S to include 2 and every prime factor of its three terms. The resulting family has a computable height ceiling by the one-term height theorem and the finitely many squarefree D supported on S. A largest member could have no larger member, so the claimed implication would prove Beal for every exponent and every height.

**What this argument left unresolved**

The universal successor claim requires the absence of every terminal counterexample, which here is equivalent to the absence of all counterexamples. The chain bound closes this iteration as an amplification mechanism. It leaves single moves possible and supplies no proof that the finite families are empty.

**Possible sources in related files** · [S206](../sources/s151.md#s206) [S293](../sources/s226.md#s293) [S316](../sources/s301.md#s316) [S317](../sources/s301.md#s317) [S332](../sources/s301.md#s332) [S463](../sources/s451.md#s463) [S484](../sources/s451.md#s484) [S603](../sources/s601.md#s603) [S610](../sources/s601.md#s610) [S648](../sources/s601.md#s648) [S661](../sources/s601.md#s661) [S767](../sources/s751.md#s767) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-05.md#a-larger-equality-in-the-same-finite-prime-family) · [Related note](../../proofs/LeastHeightDescent.md) · [Source record (JSON)](../records/larger-primitive-equality-in-the-same-finite-prime-family.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-05.md](../../research/catalogue/part-05.md#a-larger-equality-in-the-same-finite-prime-family) — Derives the finite height ceiling for each S and the implication for Beal. The quadratic identity automatically preserves the restriction on primes of odd multiplicity outside 2 after primitive normalization.
- **Written argument · support** · [LeastHeightDescent.md](../../proofs/LeastHeightDescent.md#rational-changes-of-parameter) — Classifies rational changes transferring all three powers from the marked multiplicities on the parameter line. Arithmetic at the particular integer point is an additional input in the proposed test.
- **Written argument · support** · [DyadicQuadraticMoves.md](../../proofs/DyadicQuadraticMoves.md) — Necessary and sufficient single-step conditions, allowing any original S-supported term to change. At most four successive moves can preserve the three whole powers even without growth or fixed support. Any nonempty fixed family therefore contains a terminal member for the proposed growing moves.

</details>

**Uses**

- [Does bounded prime support in one of the six conic charts bound the height at fixed squarefree product?](covers.md#height-from-one-conic-denominator-at-fixed-squarefree-product)

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Would one primitive counterexample force polynomially many others?](strategy.md#primitive-counterexample-amplification)
- [Which descent conditions follow from a single rational parameter of a full-image marked cover?](congruences.md#what-one-rational-parameter-forces)
- [How many consecutive dyadic quadratic moves can preserve three nonunit whole powers?](congruences.md#at-most-four-dyadic-moves-between-three-power-equalities)

<a name="the-smallest-sum-in-the-three-square-classes"></a>

### Does minimising height within the three square classes preserve the three powers?

- **Setting** · Start with a positive primitive Beal counterexample of height H and retain the ordered square-free parts of its terms.

**Conclusion under these assumptions**

A positive primitive sum in those classes has height below H^(71/105). Every minimum-height sum in the classes has a prime of multiplicity one or two in some term.

**Argument**

Use a small lattice point on the diagonal conic, handle zero coordinates explicitly, and compare the minimum with the cube of the largest square-free part.

**Why it mattered in the search**

This constructs smaller sums for every counterexample and shows exactly why the proposed minimum-height descent loses a power.

**What this argument left unresolved**

A smaller three-power point strictly above the conic minimum is still possible and has not been forced.

**Possible sources in related files** · [S316](../sources/s301.md#s316) [S463](../sources/s451.md#s463) [S648](../sources/s601.md#s648) [S661](../sources/s601.md#s661) [S767](../sources/s751.md#s767) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-08.md#the-smallest-sum-in-the-three-square-classes) · [Related note](../../proofs/LeastHeightDescent.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/the-smallest-sum-in-the-three-square-classes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [LeastHeightDescent.md](../../proofs/LeastHeightDescent.md#descent-on-the-conic-of-the-three-square-classes) — A positive primitive sum in those classes has height below H^(71/105). Every minimum-height sum in the classes has a prime of multiplicity one or two in some term.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.conic_no_power_below_cube` — The lower bound for an individual power with the given squarefree part is formalized.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

<a name="when-changing-the-isolated-term-can-lower-height"></a>

### Can a rational change of parameter descend using only the three prescribed multiplicities?

- **Setting** · Take a primitive counterexample of least height and its parameter t=X/H.
- **Additional condition** · Assume at least two reduced exponents differ and require a universal transfer based on those multiplicities alone.

**Conclusion under these assumptions**

Every such nonconstant rational change is one of the six permutations of the marked points. Each preserves the primitive height, even when the target signature may depend on the source.

**Argument**

Count ramification in the three marked fibres and bound the degree using Riemann–Hurwitz.

**Why it mattered in the search**

This removes the proposed height descent by a rational change of parameter for mixed signatures.

**What this argument left unresolved**

The separate real quadratic descent requires an actual root in the relevant number field. The multiplicities do not supply that root.

**Possible sources in related files** · [S316](../sources/s301.md#s316) [S463](../sources/s451.md#s463) [S648](../sources/s601.md#s648) [S661](../sources/s601.md#s661) [S767](../sources/s751.md#s767) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-09.md#when-changing-the-isolated-term-can-lower-height) · [Related note](../../proofs/LeastHeightDescent.md) · [Source record (JSON)](../records/when-changing-the-isolated-term-can-lower-height.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [LeastHeightDescent.md](../../proofs/LeastHeightDescent.md#rational-changes-of-parameter) — Every such nonconstant rational change is one of the six permutations of the marked points. Each preserves the primitive height, even when the target signature may depend on the source.

</details>

<a name="three-designated-exponents"></a>

### Can choosing among the three exponent primes always produce an unramified product for a primitive equality?

- **Setting** · Assume a primitive positive equality with three distinct odd prime exponents. Each designation chooses one prime p and tests the two companion orderings.
- **Additional condition** · The selection bound assumes no exponent divides another base and no base is a rational power of either companion exponent. [RadicalOrientations.md](../../proofs/RadicalOrientations.md)

**Proposed statement left undecided**

For every such primitive equality, at least one designation yields a nontrivial product of the indicated classes unramified above the designated exponent.

**What was tried**

Test all three designations, derive the degree bound and construct balanced nonprimitive controls with the same six product identities.

**Why it mattered in the search**

A successful selection would supply an unramified class to the proposed descent for these signatures.

**What this argument left unresolved**

Distinguish actual primitive equalities using information beyond the six identities and avoidance of finitely many chosen primes.

**Possible sources in related files** · [S653](../sources/s601.md#s653) [S725](../sources/s676.md#s725)

[Catalogue entry](../../research/catalogue/part-07.md#testing-all-three-choices-of-exponent) · [Related note](../../proofs/RadicalOrientations.md) · [Source record (JSON)](../records/three-designated-exponents.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [RadicalOrientations.md](../../proofs/RadicalOrientations.md) — The degree bound limits which orderings can work. The controls can fail all three tests while satisfying the identities, but have a common base divisor.
- **Reference** · [RadicalOrientations.md](../../proofs/RadicalOrientations.md#a-positive-integer-control-with-all-six-norm-identities) — The (7,3,5) example has a common divisor. Cancelling it loses a required perfect power.

</details>

<a name="an-unramified-extension-at-a-repeated-largest-exponent"></a>

### What decides whether the weighted product at a repeated largest exponent gives an unramified extension?

- **Setting** · Write a primitive equality as A^p+b^p=±C^s with signed b. In the product test Q=(A^p+b^p)/((A+b)p^δ), with δ=1 when p divides C and 0 otherwise.
- **Additional condition** · The largest prime p≥5 occurs twice and s&lt;p.

**Conclusion under these assumptions**

The weighted product gives a nontrivial class precisely when its normalized cyclotomic cofactor Q is not a pth power. Splitting above p is decided by p dividing AbC or, on units, by a vanishing finite dilogarithm.

**Argument**

Factor the signed sum over the Kummer field and compute inertia and splitting of the weighted product at each possible ramified place.

**Why it mattered in the search**

When both tests pass, the ordinary class group has a quotient of order p in which the indicated base primes split.

**What this argument left unresolved**

The field depends on the bases. An independent obstruction to that quotient or a proof for the cases failing a test is still required.

**Possible sources in related files** · [S005](../sources/s001.md#s005) [S486](../sources/s451.md#s486) [S653](../sources/s601.md#s653) [S727](../sources/s676.md#s727) [S804](../sources/s751.md#s804)

[Catalogue entry](../../research/catalogue/part-07.md#an-unramified-extension-at-a-repeated-largest-exponent) · [Related note](../../proofs/RadicalInertia.md) · [Source record (JSON)](../records/an-unramified-extension-at-a-repeated-largest-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RadicalInertia.md](../../proofs/RadicalInertia.md#a-weighted-product-when-the-largest-exponent-occurs-twice) — The weighted product gives a nontrivial class precisely when its normalized cyclotomic cofactor Q is not a pth power. Splitting above p is decided by p dividing AbC or, on units, by a vanishing finite dilogarithm.

</details>

<a name="ramification-for-three-distinct-exponents"></a>

### Can the two radical orderings cancel their ramification at the largest prime?

- **Setting** · Isolate the largest prime power B^p between A^r and C^s.
- **Additional condition** · For the combined result take distinct odd prime labels, irreducible outside binomials, and a ramified factor above p in each ordering.

**Conclusion under these assumptions**

Under these hypotheses no globally nontrivial product in the combined span is unramified everywhere above p, even allowing a cyclotomic multiplier. The individual splitting tests are recorded separately in the proof.

**Argument**

Calculate local inertia at p and compare the two simple permutation-module quotients of dimensions r−1 and s−1.

**Why it mattered in the search**

This rules out obtaining the desired unramified extension by cancellation of the two ramified orderings in this range.

**What this argument left unresolved**

Reducible or unramified orderings and the other signatures require their own tests. A local splitting decision alone does not give a nontrivial global class.

**Possible sources in related files** · [S005](../sources/s001.md#s005) [S486](../sources/s451.md#s486) [S653](../sources/s601.md#s653) [S727](../sources/s676.md#s727) [S804](../sources/s751.md#s804)

[Catalogue entry](../../research/catalogue/part-07.md#ramification-for-three-distinct-exponents) · [Related note](../../proofs/RadicalInertia.md) · [Source record (JSON)](../records/ramification-for-three-distinct-exponents.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RadicalInertia.md](../../proofs/RadicalInertia.md#when-both-outside-degrees-are-prime-to-the-largest-exponent) — Under these hypotheses no globally nontrivial product in the combined span is unramified everywhere above p, even allowing a cyclotomic multiplier. The individual splitting tests are recorded separately in the proof.

</details>

<a name="all-exponents-through-base-six"></a>

### Can every exponent be covered when all three bases are at most six?

- **Setting** · Take positive A,B,C≤6 and arbitrary integer exponents r,s,u≥3 satisfying A^r+B^s=C^u.

**Conclusion under these assumptions**

Some prime divides all three bases.

**Argument**

Lean’s bounded-base theorem combines the modular cases while leaving the exponents unbounded.

**Attribution and scope**

The earlier unit tables of von Känel and Matschke already imply this conclusion. The work here is a separate Lean proof by modular cases. See [the comparison of arguments](../METHODS.md#existing-results-and-independent-checks).

[Precedents and comparison](../METHODS.md#existing-results-and-independent-checks)

**Why it mattered in the search**

This proves Beal for the entire six-base range, including exponents beyond the numerical search.

**What this argument left unresolved**

The base bound is essential to this proof.

**Sources cited in the record** · [S038](../sources/s001.md#s038)

[Catalogue entry](../../research/catalogue/part-11.md#bounded-verification) · [Lean (claim)](../../lean/Beal.lean) · [Source record (JSON)](../records/all-exponents-through-base-six.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Lean · claim** · [Beal.lean](../../lean/Beal.lean) `Beal.commonPrime_of_bases_le_six` — The stated common-prime conclusion holds for all the quantified exponents.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/1605.06079>) — Earlier unit-equation enumeration by von Känel and Matschke for support in {2,3,5}. See the method review for its implication for this range. The Lean argument uses a separate modular calculation.

Recorded checks from the repository root

```sh
lake env lean lean/Beal.lean
```

</details>

<a name="finite-search-through-base-256"></a>

### What did the exhaustive bounded search of power values find?

- **Setting** · Take integer bases 1 through 256 and exponents 3 through 1024 inclusive. Count an equality of values once across all its representations.

**Finite result**

There are 2,535 distinct equalities of power values and zero primitive solutions in this box.

**Calculation**

Enumerate distinct powers exactly and test candidate sums using the Lean search program. The archived run tested 8,266,536 pairs from 249,006 powers.

**Attribution and scope**

The local program and its reproducible counts are the contribution here. Earlier searches reached much larger ranges. See [search precedents](../METHODS.md#existing-results-and-independent-checks).

[Precedents and comparison](../METHODS.md#existing-results-and-independent-checks)

**Why it mattered in the search**

This exhausts the stated finite box. It is independent of the formal result covering bases through six at every exponent.

**What this argument left unresolved**

Larger bases and exponents outside the box are outside this computation.

[Catalogue entry](../../research/catalogue/part-11.md#bounded-verification) · [Computation (claim)](../../data/search.log) · [Source record (JSON)](../records/finite-search-through-base-256.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Computation · claim** · [search.log](../../data/search.log) — The archived run with Lean 4.36.0 reports 249,006 power values, 8,266,536 candidate pairs, 2,535 equalities and no primitive witness.
  - All bases in &#91;1,256&#93; with all integer exponents in &#91;3,1024&#93; inclusive, counting distinct power values.
- **Computation · claim** · [Search.lean](../../lean/Search.lean) — The 2 December 2026 supervisor replay with Lean 4.36.0 reproduced all four archived counts and returned no primitive witness.
  - All integer bases 1–256 and exponents 3–1024 inclusive, counting each equality of power values once.
- **Reference** · [Search.lean](../../lean/Search.lean) — Exact integer enumeration, ordering and deduplication of the power values.

Recorded checks from the repository root

```sh
lake env lean -j1 --run lean/Search.lean 256 3 1024
lean -j1 --run lean/Search.lean 256 3 1024
```

</details>
