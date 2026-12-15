# Rational abc and power factors

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

For the bounds based on Alpöge, Anonymous and Claude’s project 11, compare a direct substitution with two changes to the proof. We first reduce the number of variables and then share a denominator relation across five tests. The probe calculation separately studies OpenAI’s method. The spectral estimate was developed after the Beal proof. Its local weights and the Witt transport have different hypotheses.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [What uniform cutoff follows from the rational abc statement checked at MIT?](#rational-abc-cutoff-for-beal) · proved
- [Can effective abc reach the verified search range for three powers?](#effective-abc-at-the-beal-search-threshold) · open
- [Can the signed integer replacements and Taylor probes meet the transfer budgets near the search threshold?](#minimum-size-for-the-one-target-abc-probes) · proved
- [How far can one lower the published logarithmic cutoff by fitting the intermediate one-target parameters?](#smaller-conditional-abc-cutoff-for-three-powers) · proved
- [How much can three exact powers reduce the rational abc transfer threshold?](#eight-variables-for-three-powers) · proved
- [Can a shared Bézout relation lower the rational vanishing threshold for three perfect powers?](#shared-bezout-for-rational-vanishing) · proved
- [What height bound follows for three power factors of small total cost?](#height-for-three-power-factors) · proved
- [What is the minimum weight in the ordinary intersection of three divisibility tests?](#ordinary-test-minimum) · proved
- [Can a single numerator over the original ring clear a polynomial of Witt ratios with the predicted weighted denominator?](#witt-ratio-polynomial-clearance) · proved
- [How much does low-order prime support cost on the degree-twelve cover for a sum with three power factors?](#spectral-loss-for-three-power-factors) · proved
- [Can three Siegel inequalities bound the largest exponent independently of all three bases?](#coupled-siegel-exponent-bounds) · proved
- [Can the support and tame discriminant be charged jointly?](#shared-local-siegel-cost) · proved
- [How large must the largest prime of each base be in terms of the radical exponent?](#least-largest-base-prime-at-positive-radical-exponent) · proved
- [What height estimate does effective Mordell give for the even quartic descent?](#mordell-for-quartic-traces) · proved
- [Does effective Shafarevich apply directly to the four-point construction?](#shafarevich-for-the-cyclic-curve) · inconclusive
- [Can we bound the difference ratio when the binomial root is missing?](#uniform-height-for-binomial-difference-units) · proved

## Statements and arguments

<a name="rational-abc-cutoff-for-beal"></a>

### What uniform cutoff follows from the rational abc statement checked at MIT?

- **Setting** · Positive coprime X,Y with X+Y=H and R=rad(XYH). Write T₀(t)=t and Tⱼ₊₁(t)=2^Tⱼ(t).
- **Input** · R^105&lt;H^71 for every surviving primitive Beal equality. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)
- **Input** · Alpöge–Anonymous–Claude rational abc statement, checked as w072955.w765667 by MIT project 11. Used as an explicit premise. [math.mit.edu](<https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html#AbcInequalityRationalsProved>)

**Conclusion under these assumptions**

Given the rational abc statement and R^105&lt;H^71, H^31&lt;T₃(114)^315.

**Argument**

Specialize to n=2, raise the resulting bound to power 315 and use the fourth power of the radical restriction.

**Attribution and scope**

Alpöge, Anonymous and Claude supplied the rational abc statement. Our Lean theorem assumes that statement and the radical restriction. It checks the exponent arithmetic that eliminates the radical.

**Why it mattered in the search**

This supplies a uniform effective cutoff for all remaining signatures. Its size leaves the finite remainder unresolved.

**What this argument left unresolved**

The external proof is not linked locally. Its constant is too large to discharge the interval above 2^80 by the existing search.

**Sources cited in the record** · [S518](../sources/s451.md#s518) [S519](../sources/s451.md#s519)

[Read the note](../../proofs/AbcExplicit.md) · [Lean (claim)](../../lean/AbcExplicit.lean) · [Source record (JSON)](../records/rational-abc-cutoff-for-beal.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [AbcExplicit.md](../../proofs/AbcExplicit.md) — Uniform implication, logarithmic comparison and the constant at exponent 7/6.
- **Reference** · [math.mit.edu](<https://math.mit.edu/~drew/alpoge-anon-claude/project-11/logs/AbcInequalityRationals.lean>) — Published specification of the rational inequality, prime product and recursive tower.
- **Lean · claim** · [AbcExplicit.lean](../../lean/AbcExplicit.lean) `Beal.AbcExplicit.cutoff` — Deduction from the local restatement of rational abc and the explicit radical restriction.

Recorded checks from the repository root

```sh
lake env lean lean/AbcExplicit.lean
```

</details>

**Uses**

- [Which unconditional height and radical restrictions apply to every primitive counterexample?](strategy.md#height-and-radical)

**Extends**

- [How far can one lower the published logarithmic cutoff by fitting the intermediate one-target parameters?](abc.md#smaller-conditional-abc-cutoff-for-three-powers)

<a name="effective-abc-at-the-beal-search-threshold"></a>

### Can effective abc reach the verified search range for three powers?

- **Setting** · Any primitive positive X+Y=H in three whole powers with independently reduced exponents 4 or odd primes. R=rad(XYH). No large or small prime is prescribed.
- **Input** · A counterexample requires H≥2^80 and R^105&lt;H^71. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)
- **Input** · The December 11 OpenAI preprint reports effective abc for positive coprime sums. Its theorem is an external input, not independently verified here. [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L123-L136>)

**Unproved target**

Can the effective abc argument specialized to three powers give log R ≥ (71/105) log H for every such equality with H≥2^80?

**Route considered**

Compare Theorem A at increment 1/3 with the separate strict logarithmic theorem at η=34/105 and invert the intermediate Case inequalities. Independently bound the saving and the allowed integer base coordinates of the replacement labels using the constant Taylor rows. Count their joint prime-power divisibility. Allow arbitrary grouping, including all three actual power labels.

**Why it mattered in the search**

This would contradict the strict radical bound for any surviving primitive counterexample at every reduced signature.

**What this argument left unresolved**

The log-radical inequality from H=2^80 stays open. The substantial gap below the conditional cutoff needs a different proof input or changes to the comparison requirements. This investigation covers the stated construction only.

**Sources cited in the record** · [S366](../sources/s301.md#s366) [S389](../sources/s376.md#s389)

[Catalogue entry](../../research/catalogue/part-03.md#effective-abc-at-the-beal-search-threshold) · [Related note](../../proofs/AbcProbeBudget.md) · [Source record (JSON)](../records/effective-abc-at-the-beal-search-threshold.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L123-L136>) — Theorem A gives a six-level tower cutoff for the rational abc inequality.
- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L20-L28>) — The formal log&#95;radical&#95;bound uses an explicit threshold. Source inspected, external library not replayed.
- **Written argument · support** · [part-03.md](../../research/catalogue/part-03.md#effective-abc-at-the-beal-search-threshold) — Conditional finite reduction at every signature. No enumeration or exclusion of the finite remainder.
- **Written argument · support** · [AbcProbeBudget.md](../../proofs/AbcProbeBudget.md#the-conditional-interval) — The linked result smaller-conditional-abc-cutoff-for-three-powers gives a smaller conditional tower. The stated numerical entry conditions remain prohibitive even with the actual deficit.
- **Written argument · support** · [AbcProbeBudget.md](../../proofs/AbcProbeBudget.md#a-necessary-cost-even-without-the-tower-parameters) — The linked result minimum-size-for-the-one-target-abc-probes rules out reaching 2^80 by tuning parameters with these integer probe and replacement conditions. It supplies no new exclusion of primitive triples.

</details>

**See also**

- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](strategy.md#height-bound-for-three-exact-powers)
- [Which unconditional height and radical restrictions apply to every primitive counterexample?](strategy.md#height-and-radical)
- [Can the primes left after removing fourth powers bound exponents on both odd terms?](division.md#two-odd-term-exponents-from-the-fourth-power-free-part)

<a name="minimum-size-for-the-one-target-abc-probes"></a>

### Can the signed integer replacements and Taylor probes meet the transfer budgets near the search threshold?

- **Setting** · Pairwise coprime positive X+Y=H with X≤Y, including any three actual powers. Use arbitrary finite positive-power groupings with ordinary integer digits of common base 2≤b≤H.
- **Additional condition** · Use the quota caps, row limits, nonzero integer labels, column-zero saving T(log H)/s, helper congruences modulo ℓ^s and helper entry bounds exp(3T(log H)/Λ) specified in the proof. These are requirements of a proof construction. Their existence is not asserted for small heights. [AbcProbeBudget.md](../../proofs/AbcProbeBudget.md#the-target-rows-limit-the-saving)
- **Additional condition** · Keep positive integers s,T with T≥s⁶+2, separation Λ≥64s and at least 6010 T log H distinct helper primes, or the stated weaker budgets for the second conclusion. [AbcProbeBudget.md](../../proofs/AbcProbeBudget.md#applying-the-actual-comparison-budgets)

**Conclusion under these assumptions**

The specified necessary probe and comparison conditions imply H&gt;2^5376 without any of the outer tower floors. With the separation reduced to at least 3s and only total helper prime log at least T log H, the remaining conditions still imply H&gt;2^108.

**Argument**

Read the constant Taylor column on the target and replacements. The available saving forces s(K+2)&gt;24 for weighted digit budget K. The signed base coordinates of the helpers are small. Their prime powers jointly divide a single nonzero product over all possible lifts, forcing the height floor even under arbitrary regrouping into actual powers.

**Why it mattered in the search**

This excludes applying those conditions throughout the gap from 2^80. It gives no counterexample, no larger verified search range and no lower bound for different proof mechanisms.

**What this argument left unresolved**

A successful proof near 2^80 must change one or more retained conditions or supply a different argument for the interval. The theorem says nothing against another use of the exact powers. It assumes neither abc nor the validity of the external comparison theorem.

**Sources cited in the record** · [S369](../sources/s301.md#s369) [S370](../sources/s301.md#s370) [S375](../sources/s301.md#s375) [S380](../sources/s376.md#s380) [S386](../sources/s376.md#s386) [S390](../sources/s376.md#s390)

[Read the note](../../proofs/AbcProbeBudget.md#a-necessary-cost-even-without-the-tower-parameters) · [Lean (supporting steps)](../../lean/AbcProbeBudget.lean) · [Source record (JSON)](../records/minimum-size-for-the-one-target-abc-probes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [AbcProbeBudget.md](../../proofs/AbcProbeBudget.md) — Derives the height constraints directly from constant rows and a product over all signed lifts, including zero, without a bound on the number of digits, any particular prime interval or the preset length floors. Checks the paper's different helper interval separately.
- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Rational/Form.lean#L34-L86>) — The quota caps, degree budgets, constant Taylor column and rows used in the proof.
- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Rational/Saving.lean#L25-L36>) — Target product of common divisors compared with all entries of block zero.
- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Rational/Estimates.lean#L67-L91>) — Congruence of base coordinates and entry upper bound for each replacement.
- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Price/Budget.lean#L21-L50>) — Required comparison between label heights and the number of prime replacements.
- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Price/RepeatedTarget.lean#L132-L170>) — Use of the separation and count inequalities at the prescribed label.
- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8180-L8186>) — The Appendix A helper-prime interval and count in the paper are separate from the formal replacement family.
- **Lean · support** · [AbcProbeBudget.lean](../../lean/AbcProbeBudget.lean) `Beal.AbcProbeBudget.helper_product` — For any finite set of primes with signed congruent lifts in &#91;−Z,Z&#93; and b&gt;Z, the product of their sth powers is at most b^(2Z+1).
- **Lean · support** · [AbcProbeBudget.lean](../../lean/AbcProbeBudget.lean) `Beal.AbcProbeBudget.saving_cap` — The normalized log-saving inequality from the first column bounds and Y&lt;H.
- **Lean · support** · [AbcProbeBudget.lean](../../lean/AbcProbeBudget.lean) `Beal.AbcProbeBudget.digit_trade` — The base cost and saving cap imply s≥3 and s(K+2)&gt;24 for positive integral s,K.
- **Lean · support** · [AbcProbeBudget.lean](../../lean/AbcProbeBudget.lean) `Beal.AbcProbeBudget.height_floor` — Real inequality combining separation and log cost once s(K+2)&gt;24.
- **Lean · support** · [AbcProbeBudget.lean](../../lean/AbcProbeBudget.lean) `Beal.AbcProbeBudget.scale_arithmetic` — Numerical lower bounds using 3⁶+2, with exponents 5376 and 108.

Recorded checks from the repository root

```sh
lake env lean lean/AbcProbeBudget.lean
```

</details>

**Extends**

- [Can effective abc reach the verified search range for three powers?](abc.md#effective-abc-at-the-beal-search-threshold)

<a name="smaller-conditional-abc-cutoff-for-three-powers"></a>

### How far can one lower the published logarithmic cutoff by fitting the intermediate one-target parameters?

- **Setting** · Primitive positive X+Y=H in three nonunit powers, all independent reduced labels and supports. Write R=rad(XYH).
- **Additional condition** · For the upper bound assume the pinned OpenAI intermediate implications from Rational.Case to an Example by line nonvanishing, and exclusion of every Example by one&#95;target. The lower bounds on the parameter domain use only explicit inequalities. [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Rational/Deduction.lean#L101-L147>)
- **Input** · A counterexample must satisfy R^105&lt;H^71 and H≥2^80. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)

**Conclusion under these assumptions**

Conditional on the indicated external implications, log H &lt; T₃(5346615) for every such equality, where T₀(u)=u and Tᵢ₊₁(u)=2^Tᵢ(u). The numerical Case conditions at ε=(34/105)/100 require log H &gt; T₃(5346300), and even with any admissible ε they require log H &gt; T₃(1731000).

**Argument**

Use η=34/105 in the strict log theorem. Then bypass its sufficient parameter choices and meet the intermediate hypotheses with s=2^17822, k=2^(2s^300), q=s³⌈(log H)³⌉ and T=k⁶⌈(log H)³⌉. For the converse numerical floors use ε log s≥40 and the lower bounds on k and the auxiliary scale.

**Why it mattered in the search**

This lowers the formal sufficient cutoff simultaneously at all signatures. Even granting the entire actual radical deficit to the parameter choice cannot make this a practical search.

**What this argument left unresolved**

The full external proof has not been replayed here. The much smaller tower is still out of search range. No heights in the finite remainder are discharged by parameter fitting.

**Sources cited in the record** · [S365](../sources/s301.md#s365) [S367](../sources/s301.md#s367) [S368](../sources/s301.md#s368) [S372](../sources/s301.md#s372) [S374](../sources/s301.md#s374)

[Read the note](../../proofs/AbcProbeBudget.md#the-conditional-interval) · [Lean (supporting steps)](../../lean/AbcProbeBudget.lean) · [Source record (JSON)](../records/smaller-conditional-abc-cutoff-for-three-powers.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [AbcProbeBudget.md](../../proofs/AbcProbeBudget.md) — Written derivation of the two published conditional reductions, a smaller all-signature cutoff using the intermediate statements, and necessary numerical entry conditions. The sources were inspected without an external build.
- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Rational/Case.lean#L22-L30>) — Log-height and deficit conditions for a Case.
- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Params.lean#L13-L35>) — Numerical constraints on the parameters inherited by Case.
- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Rational/Deduction.lean#L101-L147>) — Private construction from any Case using line nonvanishing. The sharper cutoff uses this implication before the standard outer parameter conversion.
- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Line/Nonvanishing.lean#L13-L26>) — The external line result required by the construction.
- **Reference** · [github.com](<https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/OneTarget.lean#L10-L12>) — External criterion ruling out the constructed example by simultaneous transport and price obstruction.
- **Lean · support** · [AbcProbeBudget.lean](../../lean/AbcProbeBudget.lean) `Beal.AbcProbeBudget.log_scales` — Logarithmic comparisons specifying the dyadic length and necessary smaller lengths, and the ceiling 197648.
- **Lean · support** · [AbcProbeBudget.lean](../../lean/AbcProbeBudget.lean) `Beal.AbcProbeBudget.scale_arithmetic` — Finite integer arithmetic for the nested exponents and constants, without evaluating a tower.

Recorded checks from the repository root

```sh
lake env lean lean/AbcProbeBudget.lean
```

</details>

**Uses**

- [Which unconditional height and radical restrictions apply to every primitive counterexample?](strategy.md#height-and-radical)

**Extends**

- [Can effective abc reach the verified search range for three powers?](abc.md#effective-abc-at-the-beal-search-threshold)

<a name="eight-variables-for-three-powers"></a>

### How much can three exact powers reduce the rational abc transfer threshold?

- **Setting** · Any positive primitive X+Y=H in powers of labels pᵢ≥3 with reciprocal sum at most 71/105. No upper limit on labels, bases or prime multiplicities.
- **Input** · The surviving reduced signatures have this reciprocal sum restriction. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)
- **Input** · Use the intermediate project 11 results w794403 in P/M51623 and the two certificate statements w834351 and w747859 of P/M41697 instantiated as in P/M51623. [math.mit.edu](<https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html>)

**Conclusion under these assumptions**

Given those inputs, log H &lt; 2^566650160705141222176432 and H &lt; 2^(2^(2^79)). At the same numerical parameters, log₂ of the sufficient transfer threshold exceeds 2^82 before variable compression and lies between 2^75 and 2^79 afterwards.

**Argument**

Factor each term as W U^d with d≤512. Specialize unused Witt variables to 1 after obtaining the certificate. Check both stages with eight live variables at depth 512 and bound the unrounded transfer formula.

**Attribution and scope**

The polynomial certificate and volume argument come from project 11. This specialization retains the large source space until membership has been obtained. It then specializes unused variables to reduce the cost of transfer.

**Why it mattered in the search**

This lowers the earlier all-signature cutoff from the rational abc statement. The argument uses the exact power on each term.

**What this argument left unresolved**

The Witt specialization remains a written deduction. The finite interval starting at 2^80 is far beyond the published search.

**Sources cited in the record** · [S520](../sources/s451.md#s520) [S521](../sources/s451.md#s521)

[Read the note](../../proofs/AbcPowerSlots.md) · [Lean (supporting steps)](../../lean/AbcPowerSlots.lean) · [Source record (JSON)](../records/eight-variables-for-three-powers.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [AbcPowerSlots.md](../../proofs/AbcPowerSlots.md) — Conditional specialization including the submodule map, height contradiction and conversion to height.
- **Reference** · [math.mit.edu](<https://math.mit.edu/~drew/alpoge-anon-claude/source/tarballs.sha256>) — Parts 10 and 11 of the 12 December 2026 release, both SHA-256 sums verified. Source inspection of project 11 without a local build.
- **Lean · support** · [AbcPowerSlots.lean](../../lean/AbcPowerSlots.lean) `Beal.AbcPowerSlots.slot` — Integer factor allocation and remainder estimate for arbitrary labels.
- **Lean · support** · [AbcPowerSlots.lean](../../lean/AbcPowerSlots.lean) `Beal.AbcPowerSlots.split` — Power identity.
- **Lean · support** · [AbcPowerSlots.lean](../../lean/AbcPowerSlots.lean) `Beal.AbcPowerSlots.sumCost` — Total cost over all patterns of long labels.
- **Lean · support** · [AbcPowerSlots.lean](../../lean/AbcPowerSlots.lean) `Beal.AbcPowerSlots.stageZero` — First normalized inequality.
- **Lean · support** · [AbcPowerSlots.lean](../../lean/AbcPowerSlots.lean) `Beal.AbcPowerSlots.stageOne` — Second normalized inequality.
- **Lean · support** · [AbcPowerSlots.lean](../../lean/AbcPowerSlots.lean) `Beal.AbcPowerSlots.volume` — Harmonic and exponential inequality for the certificate.
- **Lean · support** · [AbcPowerSlots.lean](../../lean/AbcPowerSlots.lean) `Beal.AbcPowerSlots.budget` — Integer arithmetic for the last exponent.
- **Lean · support** · [AbcPowerSlots.lean](../../lean/AbcPowerSlots.lean) `Beal.AbcPowerSlots.auxiliaryK` — Dyadic bound for k including the factorial.
- **Lean · support** · [AbcPowerSlots.lean](../../lean/AbcPowerSlots.lean) `Beal.AbcPowerSlots.logarithms` — Two small logarithm parameters.
- **Lean · support** · [AbcPowerSlots.lean](../../lean/AbcPowerSlots.lean) `Beal.AbcPowerSlots.transferBound` — Symbolic bound of the expanded transfer formula.
- **Lean · support** · [AbcPowerSlots.lean](../../lean/AbcPowerSlots.lean) `Beal.AbcPowerSlots.height` — Last logarithmic step conditional on the transfer contradiction.
- **Lean · support** · [AbcPowerSlots.lean](../../lean/AbcPowerSlots.lean) `Beal.AbcPowerSlots.lowerCosts` — Numerical lower products for the fixed transfer formula at eight and 1541 variables.

Recorded checks from the repository root

```sh
lake build AbcPowerSlots
```

</details>

**Extends**

- [What uniform cutoff follows from the rational abc statement checked at MIT?](abc.md#rational-abc-cutoff-for-beal)

<a name="shared-bezout-for-rational-vanishing"></a>

### Can a shared Bézout relation lower the rational vanishing threshold for three perfect powers?

- **Setting** · Every primitive positive sum X+Y=H of powers with nonunit bases, labels at least 3 and reciprocal sum at most 71/105. Order the summands X≤Y.
- **Input** · Eight-variable certificate at depth 512 with the volume and membership inputs of project 11. [AbcPowerSlots.md](../../proofs/AbcPowerSlots.md)
- **Input** · Intermediate scaled vanishing statement w157367 via M86123.w244005, M95433.w586686 inputs and M12451.w269760 in the 12 December 2026 source. The published theorem alone does not state this specialization. [math.mit.edu](<https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html>)

**Conclusion under these assumptions**

With the intermediate project 11 inputs, log H &lt; 2^10603537275271177900005 and H &lt; 2^(2^(2^74)).

**Argument**

Raise the smaller weight to at least 1/10000, homogenize the certificate and cancel the excess power at each stage using a single identity for all tests. Apply scaled vanishing with 21 symbols and parameter 2^60 k.

**Attribution and scope**

The external vanishing theorem is an input. Our proposed modification makes five tests share one equation for the auxiliary denominator. The relevant comparison is with the eight-variable specialization, at the same certificate depth. See [the sequence of estimates](../CONTEXT.md#sums-with-large-power-factors).

**Why it mattered in the search**

Improves the uniform absolute height cutoff for all surviving reduced signatures.

**What this argument left unresolved**

The general polynomial clearance and scaling lemma is now in WittTransport.lean. The support bound in this application, the two-stage induction and the external inputs have not been checked together in Lean. The numerical cutoff left a large interval above the search range.

**Sources cited in the record** · [S520](../sources/s451.md#s520)

[Read the note](../../proofs/AbcVanishing.md) · [Lean (supporting steps)](../../lean/AbcVanishing.lean) · [Source record (JSON)](../records/shared-bezout-for-rational-vanishing.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [AbcVanishing.md](../../proofs/AbcVanishing.md) — Conditional argument including substitution on Witt coordinates, preservation of the lower degree restriction, and the vanishing contradiction.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.sharedDivision` — Shared quotient and remainder with bounded quotient.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.splitUnity` — Polynomial decomposition of unity with bounded coefficient degrees for arbitrary powers of a test and the scale.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.cancelScale` — Weighted cancellation in a filtered span. The cofactor bound is N+6L(i+j) in the integer weight, with no additional scale factor.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.clearance` — Rounding and clearing cost given the bound on ordinary degree.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.price` — Scaled threshold with rounding and strictness allowance.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.stageZero` — Stage zero with minimum weight.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.stageOne` — Stage one after rescaling.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.degrees` — Cofactor budgets.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.primeCost` — Auxiliary prime estimate above the stated threshold.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.logarithms` — Logarithm and square root parameters at c=147.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.transferBound` — Symbolic upper bound for the transfer constant given the auxiliary k bound.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.budget` — Numerical exponent and tower comparison.
- **Lean · support** · [AbcVanishing.lean](../../lean/AbcVanishing.lean) `Beal.AbcVanishing.height` — Final logarithmic bound conditional on the obstruction from the written proof.

Recorded checks from the repository root

```sh
lake build AbcVanishing
```

</details>

**Extends**

- [How much can three exact powers reduce the rational abc transfer threshold?](abc.md#eight-variables-for-three-powers)

**See also**

- [Can a single numerator over the original ring clear a polynomial of Witt ratios with the predicted weighted denominator?](abc.md#witt-ratio-polynomial-clearance)

<a name="height-for-three-power-factors"></a>

### What height bound follows for three power factors of small total cost?

- **Setting** · Coprime X+Y=H with 0&lt;X≤Y, L=(X,Y,H), L&#95;i=W&#95;i U&#95;i^{d&#95;i} for positive integers with 1≤d&#95;i≤512 and (∏ W&#95;i U&#95;i)^105≤H^71.
- **Input** · The certificate and scaled vanishing inputs from project 11 as identified there. [AbcVanishing.md](../../proofs/AbcVanishing.md)

**Conclusion under these assumptions**

Given the project 11 inputs, H&lt;2^(2^(2^74)) for all such factorizations.

**Argument**

Derive the same aggregate stage-zero inequality directly from the total cost and apply the scaled Witt argument.

**Attribution and scope**

The change is from three exact powers to three terms with a controlled product of bases and residual factors. The same two external inputs are needed. Reyssat’s example illustrates the wider domain and predates this work.

**Why it mattered in the search**

The factors W&#95;i allow examples outside the scope of the Beal theorem.

**What this argument left unresolved**

The general polynomial clearance and scaling lemma is now in WittTransport.lean. The support bound in this application, the two-stage induction and the external inputs have not been checked together in Lean. No claim for arbitrary rational abc triples.

**Possible sources in related files** · [S427](../sources/s376.md#s427) [S518](../sources/s451.md#s518) [S520](../sources/s451.md#s520) [S684](../sources/s676.md#s684)

[Read the note](../../proofs/OrdinaryTest.md) · [Lean (supporting steps)](../../lean/OrdinaryTest.lean) · [Source record (JSON)](../records/height-for-three-power-factors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OrdinaryTest.md](../../proofs/OrdinaryTest.md) — Derive the same aggregate stage-zero inequality directly from the total cost and apply the scaled Witt argument.
- **Lean · support** · [OrdinaryTest.lean](../../lean/OrdinaryTest.lean) `Beal.OrdinaryTest.contribution` — Test contribution from the logarithms of W and U.
- **Lean · support** · [OrdinaryTest.lean](../../lean/OrdinaryTest.lean) `Beal.OrdinaryTest.reyssat` — Reyssat’s example satisfies the integer cost bound.

Recorded checks from the repository root

```sh
lake build OrdinaryTest
```

</details>

**Extends**

- [Can a shared Bézout relation lower the rational vanishing threshold for three perfect powers?](abc.md#shared-bezout-for-rational-vanishing)

**See also**

- [Can a single numerator over the original ring clear a polynomial of Witt ratios with the predicted weighted denominator?](abc.md#witt-ratio-polynomial-clearance)

<a name="ordinary-test-minimum"></a>

### What is the minimum weight in the ordinary intersection of three divisibility tests?

- **Setting** · Over any field take W&#95;i U&#95;i^{d&#95;i}=L&#95;i for L=(X,Y,X+Y), d&#95;i≥1, g&#95;i≥0. Give X,Y weights 0≤x′≤y≤1 and W,U weight one.

**Conclusion under these assumptions**

The exact minimum for a nonzero class divisible by each U&#95;i^{g&#95;i} is the sum of wt(L&#95;i) ceil(g&#95;i/d&#95;i).

**Argument**

Reduce monomials, separate their Laurent exponents and force linear factors in each coefficient. Exhibit a product attaining the minimum.

**Attribution and scope**

The normal form uses a standard leading-monomial argument. The exact weight formula and the example attaining it are the calculations here. They apply to these ideals and this weight function. See [the algebraic precedent](../PRIOR-ART.md#direct-overlaps-and-attribution-corrections).

**Why it mattered in the search**

This rules out a direct ordinary-polynomial replacement of the two Witt stages at the given parameters for H≥2^1000 under the factor-cost condition.

**What this argument left unresolved**

The normal-form argument is written. Other choices of tests or auxiliary spaces are unrestricted.

**Possible sources in related files** · [S427](../sources/s376.md#s427) [S684](../sources/s676.md#s684)

[Read the note](../../proofs/OrdinaryTest.md) · [Lean (supporting steps)](../../lean/OrdinaryTest.lean) · [Source record (JSON)](../records/ordinary-test-minimum.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OrdinaryTest.md](../../proofs/OrdinaryTest.md) — Reduce monomials, separate their Laurent exponents and force linear factors in each coefficient. Exhibit a product attaining the minimum.
- **Lean · support** · [OrdinaryTest.lean](../../lean/OrdinaryTest.lean) `Beal.OrdinaryTest.packet` — Weight cost per surviving packet.
- **Lean · support** · [OrdinaryTest.lean](../../lean/OrdinaryTest.lean) `Beal.OrdinaryTest.witness` — The power of each linear form is divisible by the test.
- **Lean · support** · [OrdinaryTest.lean](../../lean/OrdinaryTest.lean) `Beal.OrdinaryTest.discrepancy` — Loss when replacing the third test by its weight.
- **Lean · support** · [OrdinaryTest.lean](../../lean/OrdinaryTest.lean) `Beal.OrdinaryTest.impossibleZero` — Stage zero margin.
- **Lean · support** · [OrdinaryTest.lean](../../lean/OrdinaryTest.lean) `Beal.OrdinaryTest.impossibleOne` — Second stage margin.

Recorded checks from the repository root

```sh
lake build OrdinaryTest
```

</details>

**Extends**

- [Can a shared Bézout relation lower the rational vanishing threshold for three perfect powers?](abc.md#shared-bezout-for-rational-vanishing)

<a name="witt-ratio-polynomial-clearance"></a>

### Can a single numerator over the original ring clear a polynomial of Witt ratios with the predicted weighted denominator?

- **Setting** · Prime p, characteristic-p commutative ring R, length m+1, Witt vectors Z and X&#95;i over R and weights w&#95;i≥0. The polynomial has coefficients mapping to R and every support exponent d satisfies Σ(w&#95;i+m)p^j d&#95;ij≤L. Fix a commutative target S.

**Conclusion under these assumptions**

Some b in R evaluates under every f:R→S to f(Z₀)^L times the polynomial at any ratios satisfying f(Z)^w&#95;i Y&#95;i=f(X&#95;i) at length m+1. For S of characteristic p this b scales by t^L under simultaneous Teichmüller rescaling when the maps agree on coefficients and f(Z₀) is a unit.

**Argument**

Use nilpotence of the first-coordinate error in the binomial expansion of the Teichmüller power. Multiply the coordinate numerators and pad monomials to a common exponent.

**Attribution and scope**

The proof uses mathlib’s Witt vector identities. The local lemma constructs one numerator before choosing a target ring, then proves its behaviour under a change of scale. It still takes a monomial bound as input.

**Why it mattered in the search**

Provides the clearance bound used in the two-stage vanishing argument for three power factors, independently of the external certificate.

**What this argument left unresolved**

Identifying homogeneous support in the application and transporting the source relation subspace through the two vanishing stages remain written arguments.

**Possible sources in related files** · [S361](../sources/s301.md#s361) [S362](../sources/s301.md#s362) [S363](../sources/s301.md#s363) [S520](../sources/s451.md#s520)

[Read the note](../../proofs/WittTransport.md) · [Lean (claim)](../../lean/WittTransport.lean) · [Source record (JSON)](../records/witt-ratio-polynomial-clearance.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [WittTransport.md](../../proofs/WittTransport.md) — Direct binomial divisibility in the truncated Witt ring, polynomial clearance and scaling for the same numerator.
- **Lean · support** · [WittTransport.lean](../../lean/WittTransport.lean) `Beal.WittTransport.scaleCoeff` — The jth coordinate of a Teichmüller product over a commutative ring.
- **Lean · support** · [WittTransport.lean](../../lean/WittTransport.lean) `Beal.WittTransport.nilpotentTail` — An element of zero constant coordinate has (m+1)st power zero at length m+1.
- **Lean · support** · [WittTransport.lean](../../lean/WittTransport.lean) `Beal.WittTransport.scaleDivides` — Divisibility of the Teichmüller power by the vector power in the original truncated Witt ring.
- **Lean · support** · [WittTransport.lean](../../lean/WittTransport.lean) `Beal.WittTransport.clearRatio` — One numerator for all coordinates of a ratio under base change.
- **Lean · claim** · [WittTransport.lean](../../lean/WittTransport.lean) `Beal.WittTransport.transport` — Polynomial clearance over arbitrary target rings.
- **Lean · claim** · [WittTransport.lean](../../lean/WittTransport.lean) `Beal.WittTransport.homogeneousTransport` — Clearance and scaling under two base changes in characteristic p with the first constant coefficient invertible.

Recorded checks from the repository root

```sh
lake build WittTransport
```

</details>

**Extends**

- [Can a shared Bézout relation lower the rational vanishing threshold for three perfect powers?](abc.md#shared-bezout-for-rational-vanishing)

<a name="spectral-loss-for-three-power-factors"></a>

### How much does low-order prime support cost on the degree-twelve cover for a sum with three power factors?

- **Setting** · Positive coprime X≤Y, X+Y=H. Write the three terms as W&#95;i U&#95;i^{d&#95;i} with arbitrary positive integers W&#95;i,U&#95;i,d&#95;i. Define r(n)=log rad(n) and e(1,2,3)=(3/8,1/4,1/8), zero otherwise.
- **Additional condition** · Only the intersection with the vanishing estimate requires d&#95;i≤512, (∏W&#95;iU&#95;i)^105≤H^71, the external project 11 inputs and the written specialization and transfer.
- **Input** · Use the written spectral height comparison (4.6), first-order rules, local gain formulas and archimedean bound as specified in the note. [github.com](<https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf>)

**Conclusion under these assumptions**

(0.10729−1/12) log H &lt; C + Σ&#95;{p≥5} e(v&#95;p(XYH)) log p ≤ C + (3/8)r(∏W&#95;i) + Σ&#95;i e(d&#95;i)r(U&#95;i). Use C=1.384, or 0.679 if neither order at 2 or 3 is one or two. For all d&#95;i≥4 and 33 r(∏W&#95;i)≤log H this gives log H&lt;110 or &lt;54 respectively.

**Argument**

Measure H, extend the local analysis to orders one and two, sum the losses and preserve active prime orders under the shared scaling. On the common domain take the smaller of the two bounds.

**Attribution and scope**

This was derived after the Beal proof. OpenAI supplied the degree-twelve cover, spectral inequality and local gain formulas. The calculation here treats orders one and two, charges the remaining prime support and compares the two bounds. The global analytic argument has not been formalized here.

**Why it mattered in the search**

This applies to general factors outside the Beal statement. It uses OpenAI’s estimates after the solution of Beal.

**What this argument left unresolved**

Written local analysis depends on external spectral results. Lean checks components only. Rescaling alone gives no extra spectral saving or sharp rational abc exponent.

**Sources cited in the record** · [S394](../sources/s376.md#s394) [S395](../sources/s376.md#s395)

[Read the note](../../proofs/SpectralFactors.md) · [Lean (supporting steps)](../../lean/SpectralFactors.lean) · [Source record (JSON)](../records/spectral-loss-for-three-power-factors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SpectralFactors.md](../../proofs/SpectralFactors.md) — All local estimates, factor pricing, small remainder consequence and the conditional comparison.
- **Reference** · [github.com](<https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf>) — OpenAI, Beal’s conjecture and primes of order three, &#96;&#96;3–7.
- **Reference** · [github.com](<https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf>) — OpenAI, Absolute spectral height inequalities on the projective line, Theorem 3.3.
- **Lean · support** · [SpectralFactors.lean](../../lean/SpectralFactors.lean) `Beal.SpectralFactors.scaled` — Prime orders under division by powers of a local unit.
- **Lean · support** · [SpectralFactors.lean](../../lean/SpectralFactors.lean) `Beal.SpectralFactors.measured` — Orders one and two at the measured term after the local gain estimates.
- **Lean · support** · [SpectralFactors.lean](../../lean/SpectralFactors.lean) `Beal.SpectralFactors.measuredThree` — Order three at the measured term.
- **Lean · support** · [SpectralFactors.lean](../../lean/SpectralFactors.lean) `Beal.SpectralFactors.other` — Unmeasured loss arithmetic.
- **Lean · support** · [SpectralFactors.lean](../../lean/SpectralFactors.lean) `Beal.SpectralFactors.localCharge` — Primewise charge for the two factors.
- **Lean · support** · [SpectralFactors.lean](../../lean/SpectralFactors.lean) `Beal.SpectralFactors.totalCharge` — Sum of the local charges with nonnegative weights.
- **Lean · support** · [SpectralFactors.lean](../../lean/SpectralFactors.lean) `Beal.SpectralFactors.combine` — Minimum of the two supplied bounds.
- **Lean · support** · [SpectralFactors.lean](../../lean/SpectralFactors.lean) `Beal.SpectralFactors.smallRemainder` — Numerical log-height bounds after the remainder inequality.
- **Lean · support** · [SpectralSmallPrimes.lean](../../lean/SpectralSmallPrimes.lean) `Beal.SpectralSmallPrimes.atTwo` — Arithmetic of the two branches at 2.
- **Lean · support** · [SpectralSmallPrimes.lean](../../lean/SpectralSmallPrimes.lean) `Beal.SpectralSmallPrimes.atThree` — Arithmetic of the two branches at 3.
- **Lean · support** · [SpectralSmallPrimes.lean](../../lean/SpectralSmallPrimes.lean) `Beal.SpectralSmallPrimes.general` — Universal constant using the local loss bounds and log estimates.
- **Lean · support** · [SpectralSmallPrimes.lean](../../lean/SpectralSmallPrimes.lean) `Beal.SpectralSmallPrimes.highOrder` — Smaller constant when valuations one and two at 2 and 3 are absent.
- **Lean · support** · [SpectralFactors.lean](../../lean/SpectralFactors.lean) `Beal.SpectralFactors.fourthOrHigher` — From the spectral sum inequality and the remainder support sum to both height cutoffs for d&#95;i≥4.

Recorded checks from the repository root

```sh
lake build SpectralFactors
lake build SpectralSmallPrimes
```

</details>

**Extends**

- [What height bound follows for three power factors of small total cost?](abc.md#height-for-three-power-factors)

<a name="coupled-siegel-exponent-bounds"></a>

### Can three Siegel inequalities bound the largest exponent independently of all three bases?

- **Setting** · Any primitive positive three-power sum of nonunit bases with reduced labels 4 or odd primes, sorted as r≤s≤u.
- **Input** · Siegel in EffectiveMordellSharp.AllDegrees. The additional fixed-signature observation also uses Mordell. [math.mit.edu](<https://math.mit.edu/~drew/alpoge-anon-claude/project-06/index.html#EffectiveMordellSharpProvedB>)
- **Input** · Cubic S-unit estimate, two-unit transform, field discriminant and height recovery for the third application. [MordellUnits.md](../../proofs/MordellUnits.md)

**Conclusion under these assumptions**

With the effective Siegel input and C=3^(2^420), r≤5C, s≤20C^3 and u≤400C^6, independently of the prime supports.

**Argument**

Pass from the rational fraction to a binomial quotient and then to a transformed root of a binomial quotient. Absorb the extension costs successively using the preceding exponent estimates.

**Why it mattered in the search**

Bounds all labels in a potential reduced counterexample without rational abc, even when base primes vary freely.

**What this argument left unresolved**

The unit and field calculations are written proofs. The finite set of signatures is enormous and an exponent bound alone does not exclude isolated solutions.

**Sources cited in the record** · [S516](../sources/s451.md#s516)

[Read the note](../../proofs/CoupledSiegel.md) · [Lean (supporting steps)](../../lean/CoupledSiegel.lean) · [Source record (JSON)](../records/coupled-siegel-exponent-bounds.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CoupledSiegel.md](../../proofs/CoupledSiegel.md) — Three unit inequalities, field costs and exponent bounds. A separate fixed-signature observation uses a monic plane model of the marked cover.
- **Lean · support** · [CoupledSiegel.lean](../../lean/CoupledSiegel.lean) `Beal.CoupledSiegel.overhead` — Absorption of the field terms up to C^5.
- **Lean · support** · [CoupledSiegel.lean](../../lean/CoupledSiegel.lean) `Beal.CoupledSiegel.couple` — Eliminate the common logarithmic height from the three estimates.
- **Lean · support** · [CoupledSiegel.lean](../../lean/CoupledSiegel.lean) `Beal.CoupledSiegel.exponentBounds` — Full exponent conclusion from the three scalar Siegel inequalities for the specified constants.

Recorded checks from the repository root

```sh
lake build CoupledSiegel
```

</details>

**Extends**

- [Can we bound the difference ratio when the binomial root is missing?](abc.md#uniform-height-for-binomial-difference-units)

<a name="shared-local-siegel-cost"></a>

### Can the support and tame discriminant be charged jointly?

- **Setting** · The setting of CoupledSiegel with reduced exponents r≤s≤u, C=3^(2^420), E=2^55 and B=2^(426E+1).
- **Input** · Three Siegel applications and bounds on the first two exponents. [CoupledSiegel.md](../../proofs/CoupledSiegel.md)

**Conclusion under these assumptions**

The joint local cost gives u≤150 C^4 B from the three unit estimates.

**Argument**

Charge support and the tame part together at every place, keeping the same height in the final two inequalities.

**Attribution and scope**

The effective Siegel estimate is external. This calculation counts two contributions together at a prime, reducing the constant in our earlier three applications of that estimate.

**Why it mattered in the search**

An improvement within the separate Siegel argument, superseded for Beal by the external proof.

**What this argument left unresolved**

No independent height bound on the bases follows. Number field inputs are written.

**Possible sources in related files** · [S516](../sources/s451.md#s516) [S517](../sources/s451.md#s517)

[Read the note](../../proofs/JointSiegel.md) · [Lean (supporting steps)](../../lean/JointSiegel.lean) · [Source record (JSON)](../records/shared-local-siegel-cost.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [JointSiegel.md](../../proofs/JointSiegel.md) — Charge support and the tame part together at every place, keeping the same height in the final two inequalities.
- **Lean · support** · [JointSiegel.lean](../../lean/JointSiegel.lean) `Beal.JointSiegel.localCost` — Local tame and support arithmetic.
- **Lean · support** · [JointSiegel.lean](../../lean/JointSiegel.lean) `Beal.JointSiegel.twoRows` — Determinant identities for a separated product equation.
- **Lean · support** · [JointSiegel.lean](../../lean/JointSiegel.lean) `Beal.JointSiegel.sharedHeight` — Elimination under the refined scalar inequalities.

Recorded checks from the repository root

```sh
lake build JointSiegel
```

</details>

**Extends**

- [Can three Siegel inequalities bound the largest exponent independently of all three bases?](abc.md#coupled-siegel-exponent-bounds)

<a name="least-largest-base-prime-at-positive-radical-exponent"></a>

### How large must the largest prime of each base be in terms of the radical exponent?

- **Setting** · Any least-height primitive three-power sum X+Y=H with independent reduced labels and nonunit bases. Write ρ=log rad(XYH)/log H and P&#42; for the least of the three largest base primes. Use the actual ρ, with no positive lower bound assumed.
- **Input** · Use the Siegel clause of EffectiveMordellSharp.AllDegrees, checked in MIT project 06, as an external premise. [math.mit.edu](<https://math.mit.edu/~drew/alpoge-anon-claude/project-06/index.html#EffectiveMordellSharpProvedB>)
- **Input** · The signed exponent bound gives log m≤680 k²d. [LeastBasePrime.md](../../proofs/LeastBasePrime.md#the-cost-of-the-other-exponent)
- **Input** · For the alternative bound use log m≤300 k(d+log k). [PrimeDegreeLattice.md](../../proofs/PrimeDegreeLattice.md#consequence-for-the-triple-logarithm)

**Conclusion under these assumptions**

Under these inputs log log H ≤ 2^429 ρ^(−2) P&#42; for any such equation, even without minimality. Also log log H ≤ 2^423 + 2^70 ρ^(−1)(P&#42;+log(4/ρ)).

**Argument**

Use R₀=rad U for a chosen term U^a. Either log R₀≥(ρ/2)log H or the smaller companion degree k is below 4/ρ. In the latter case the signed superelliptic estimates control log m for the other companion exponent m, and their log log H estimate costs m³. The field of two roots gives a separate cost of m² times a logarithm. Measure the fraction Δ of the log radical outside its largest contributor to identify when m can also be bounded. Compare two conjugates of a single trace unit using the smaller field for the generating group and the ramification restriction for the regulator. Apply the Siegel estimate to the invertible fractional linear transform of x and recover V/α. Use the earlier exponent bounds to eliminate log m.

**Why it mattered in the search**

This would force large primes on every term where discarding primes fails at positive radical exponent. It would bound height for bounded P&#42; and ρ bounded below, leaving simultaneous growth and small ρ open.

**What this argument left unresolved**

The external theorem and number field steps have not been linked in Lean. P&#42; may grow and ρ may tend to zero.

**Sources cited in the record** · [S516](../sources/s451.md#s516)

[Read the note](../../proofs/MordellUnits.md#the-least-of-the-largest-base-primes) · [Lean (supporting steps)](../../lean/MordellUnits.lean) · [Source record (JSON)](../records/least-largest-base-prime-at-positive-radical-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [MedianBasePrime.md](../../proofs/MedianBasePrime.md#a-linear-bound-at-positive-radical-exponent) — The estimate for the median of the largest base primes. It does not control their minimum.
- **Written argument · support** · [LeastBasePrime.md](../../proofs/LeastBasePrime.md#what-holds-at-all-heights) — Explicit triple-log estimate for the minimum and double-log estimate with factor Δ⁻³. The target follows when Δ≥cρ^b for fixed effective c&gt;0, b≥0.
- **Written argument · support** · [LeastBasePrime.md](../../proofs/LeastBasePrime.md#a-control-for-the-numerical-inequalities) — An infinite control with three pairwise coprime whole powers, positive relative defect tending to zero and all numerical bounds (4) in every ordering violates any proposed double-log rate. Exact addition already fails modulo the prime on the height, so this tests only those inequalities.
- **Written argument · support** · [GlobalRootHeight.md](../../proofs/GlobalRootHeight.md) — At a minimizing U, for m&gt;k prime, three factors in one class modulo mth powers imply log log H ≤ 2^17 ρ^(−3)P&#42; even for concentrated radicals.
- **Written argument · support** · [BinomialDifferenceUnits.md](../../proofs/BinomialDifferenceUnits.md) — Without the specified root the same two units still have support over kU. Their field degree and height determine the remaining quantitative requirement.
- **Written argument · support** · [BinomialUnitHeight.md](../../proofs/BinomialUnitHeight.md) — All reduced labels give log(1+h(t))≤248 k²m²(d+log(km)) and log log H≤2^27 Δ^(−2)ρ^(−6)d. A cost in m or in radical concentration Δ is still present.
- **Written argument · support** · [TraceUnitHeight.md](../../proofs/TraceUnitHeight.md) — All reduced labels give log log H≤2^10 k²m(d+log(km)) and the cost of radical concentration is now inverse linear. The full group retains a rank cost growing with m.
- **Written argument · claim** · [MordellUnits.md](../../proofs/MordellUnits.md) — Height recovery and both prime bounds for all reduced signatures using the indicated inputs.
- **Lean · support** · [MordellUnits.lean](../../lean/MordellUnits.lean) `Beal.MordellUnits.transform` — Complement and inverse of the fractional linear transform.
- **Lean · support** · [MordellUnits.lean](../../lean/MordellUnits.lean) `Beal.MordellUnits.recover` — Recover the parameter from the factor ratio.
- **Lean · support** · [MordellUnits.lean](../../lean/MordellUnits.lean) `Beal.MordellUnits.primeBound` — Small companion case of the double logarithm.
- **Lean · support** · [MordellUnits.lean](../../lean/MordellUnits.lean) `Beal.MordellUnits.linearCost` — Numerical alternative from the linear exponent estimate.

Recorded checks from the repository root

```sh
lake build MordellUnits
```

</details>

**See also**

- [How small must the original radical be for the weighted support test to work?](division.md#radical-cost-of-the-weighted-support-test)
- [Does every fixed positive radical exponent give the requested linear bound for the median largest prime?](support.md#median-base-prime-at-positive-radical-exponent)
- [Does bounding the median label give an effective height cutoff from the prime divisors of any one base?](gaps.md#height-from-any-base-with-bounded-median)
- [How large a prime divisor must each base have when the radical estimate fails?](gaps.md#prime-divisor-growth-on-the-radical-exceptions)
- [Can the primes of one base bound the height when both companion exponents grow?](gaps.md#height-from-one-base-with-varying-companion-exponents)

<a name="mordell-for-quartic-traces"></a>

### What height estimate does effective Mordell give for the even quartic descent?

- **Setting** · Positive V⁴+WY²=Z^m=H with Z even, W squarefree, gcd(V,WY)=1 and m≥7 an odd prime. No condition on the class number.
- **Input** · Use EffectiveMordellSharp.Special, Superelliptic clause. [math.mit.edu](<https://math.mit.edu/~drew/alpoge-anon-claude/project-03/index.html#EffectiveMordellSharpProvedA>)

**Conclusion under these assumptions**

Given the stated theorem, log H is bounded by the explicit affine function of log W in the note for each m. The squarefree polynomial has degree m−1 and the field degree is at most 2m.

**Argument**

Use the real trace and a fractional linear variable. Adjoin a square root of twice the trace, bound ramification and apply the superelliptic estimate.

**Why it mattered in the search**

Includes a sextic over a field of degree at most 14 for m=7. It also applies to relaxed solutions missing W∣Y.

**What this argument left unresolved**

Growing m or W is uncontrolled. The field and external curve height statements are written inputs.

**Sources cited in the record** · [S514](../sources/s451.md#s514)

[Read the note](../../proofs/MordellUnits.md#a-smaller-field-for-the-quartic-descent) · [Lean (supporting steps)](../../lean/MordellUnits.lean) · [Source record (JSON)](../records/mordell-for-quartic-traces.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MordellUnits.md](../../proofs/MordellUnits.md#a-smaller-field-for-the-quartic-descent) — Field, discriminant, squarefree curve, and explicit height estimate for every indicated m.
- **Lean · support** · [MordellUnits.lean](../../lean/MordellUnits.lean) `Beal.MordellUnits.sextic` — Even terms of the seventh-power sum.
- **Lean · support** · [MordellUnits.lean](../../lean/MordellUnits.lean) `Beal.MordellUnits.seventh` — Point identity for the seventh-power specialization.

Recorded checks from the repository root

```sh
lake build MordellUnits
```

</details>

**See also**

- [Which companions detect the forced input in the higher-dimensional common septic Selmer spaces?](descent.md#detecting-companions-on-the-septic-quotients)
- [Can the quadratic character from a doubled quartic trace be obstructed on global units before the unknown bases are fixed?](quartic.md#unit-obstruction-in-even-quartic-sums)

<a name="shafarevich-for-the-cyclic-curve"></a>

### Does effective Shafarevich apply directly to the four-point construction?

- **Setting** · Use the primitive Jacobian factor of the four-point cyclic family over the rationals with the stated good reduction outside 2rsu.
- **Input** · EffectiveShafarevich.Statement is a small model theorem for smooth proper curves of genus at least two. [math.mit.edu](<https://math.mit.edu/~drew/alpoge-anon-claude/project-02/index.html#EffectiveShafarevichProved>)

**Proposed statement left undecided**

Test whether the known reduction data directly yield a height bound for the marked parameter via this model theorem.

**What was tried**

Compare the exact reduction hypotheses and unmarked output with the abelian factor and parameter in the existing proof.

**Why it mattered in the search**

A positive result could allow a fixed-signature search without the earlier endomorphism hypotheses.

**What this argument left unresolved**

Good reduction of the full curve and recovery from unmarked models have not been established.

**Sources cited in the record** · [S512](../sources/s451.md#s512) [S513](../sources/s451.md#s513)

[Read the note](../../proofs/MordellUnits.md#what-shafarevich-controls) · [Source record (JSON)](../records/shafarevich-for-the-cyclic-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Reference** · [math.mit.edu](<https://math.mit.edu/~drew/alpoge-anon-claude/project-02/logs/EffectiveShafarevich.lean>) — Definitions of SmoothCurve, IsGoodOutside and SmallModel.
- **Reference** · [CyclicCoverReduction.md](../../proofs/CyclicCoverReduction.md) — The abelian factor with controlled reduction.
- **Reference** · [MordellUnits.md](../../proofs/MordellUnits.md#what-shafarevich-controls) — Hypothesis mismatch and a fixed genus-two example.

</details>

**See also**

- [What height estimate does effective Mordell give for the even quartic descent?](abc.md#mordell-for-quartic-traces)

<a name="uniform-height-for-binomial-difference-units"></a>

### Can we bound the difference ratio when the binomial root is missing?

- **Setting** · Any primitive positive three-power sum with terms N=U^a, V^k, Z^m, height H, nonunit bases and independent reduced labels 4 or odd primes. Use m&gt;k prime and V^k−εN=δZ^m with the actual signs. Take α^k=εN, ζ primitive of order k as in BinomialFactorOrders, K=ℚ(ζ,α), M=K(μ&#95;m), F&#95;i=V−ζ^i α, A=F&#95;1/F&#95;0, B=F&#95;2/F&#95;0.
- **Setting** · Choose x^m=A, y^m=B in an algebraic closure. Put L=M(x,y), t=(y−1)/(x−1), λ=1+ζ, w=V/α and d=log rad U. Use absolute logarithmic heights h.
- **Additional condition** · For the degree and lower height estimates assume F&#95;0/F&#95;1 has no mth root in K. No order condition, condition on ramification at m, or restriction on the relative size of a is imposed.
- **Input** · The elementary reduction and signed superelliptic estimate give log m≤680 k²d for the same U. [LeastBasePrime.md](../../proofs/LeastBasePrime.md#the-cost-of-the-other-exponent)
- **Input** · Use the Siegel clause of EffectiveMordellSharp.AllDegrees, checked in MIT project 06, as an external premise. [math.mit.edu](<https://math.mit.edu/~drew/alpoge-anon-claude/project-06/index.html#EffectiveMordellSharpProvedB>)

**Conclusion under these assumptions**

Under the stated inputs every choice of roots satisfies log(1+h(t))≤2^422+2^57(d+log(km)), hence the requested bound with b=1, C₀=2^425. No missing-root assumption is needed.

**Argument**

See proofs/BealStrategyReview.md for the comparison with other approaches. Test whether one can bound the height of these particular S-units in fields of growing degree. In rank two the normalized trace recovers w and both norms are constant in the bases. Track the dependence on m before substituting the bound on log m. In degree m test the unit P^m−(P−1)^m, with P=1/(1−x), using the exact denominator U^a of the rational kth power recovered from its normalized trace. The partial norms of t,1−t are proportional in rank two. Compare two conjugates of a single trace unit using the smaller field for the generating group and the ramification restriction for the regulator. Project a single quotient by the quadratic character modulo m to reduce the local prime norm, then compare arbitrary generators and project their orbit using the stabilizer of x. Test the exact inverse trace relation together with the unit constraints since the ambient regulator comparison fails on relaxed inputs. Compare triples in the same binomial class. For an isolated candidate use a scaled fractional ideal to select a small approximation target and seek a saving in the coefficient of the approximant height. Test the joint phase product on cubic ratios. In one power class compare two representatives by consecutive Padé forms and try to supply the second one using a separate norm equation. Compare unit generators from pure cubic fields across m. Use the special case m dividing the radicand to force the trivial class, and use split prime characters to restrict other classes. The effective Siegel clause applies to the cubic X(X−1)Y=1. Work over K(x,y) to control the normalized discriminant and the support contribution.

**Why it mattered in the search**

This would give log log H ≪ k^max(b,2) d. At a minimizing base it would imply the desired estimate polynomial in 1/ρ and linear in P&#42;, where ρ=log rad(UVZ)/log H. Even this would allow unbounded P&#42; and isolated counterexamples.

**What this argument left unresolved**

The external theorem and number field steps have not been replayed locally. This estimate allows growth of all three prime supports.

**Sources cited in the record** · [S516](../sources/s451.md#s516) [S517](../sources/s451.md#s517)

[Read the note](../../proofs/MordellUnits.md#a-genus-zero-application) · [Lean (supporting steps)](../../lean/MordellUnits.lean) · [Source record (JSON)](../records/uniform-height-for-binomial-difference-units.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [BinomialDifferenceUnits.md](../../proofs/BinomialDifferenceUnits.md) — Height comparison in both directions, field generation and the precise numerical implication of the proposed estimate. No independent upper estimate at this scale.
- **Written argument · support** · [GlobalRootHeight.md](../../proofs/GlobalRootHeight.md) — In the presence of three equal power classes the two units can instead be formed over K, giving the desired height rate on that branch.
- **Written argument · support** · [BinomialUnitHeight.md](../../proofs/BinomialUnitHeight.md) — All reduced labels give log(1+h(t))≤248 k²m²(d+log(km)) and log log H≤2^27 Δ^(−2)ρ^(−6)d. A cost in m or in radical concentration Δ is still present.
- **Written argument · support** · [TraceUnitHeight.md](../../proofs/TraceUnitHeight.md) — All reduced labels give log log H≤2^10 k²m(d+log(km)) and the cost of radical concentration is now inverse linear. The full group retains a rank cost growing with m.
- **Written argument · support** · [CubicTraceUnit.md](../../proofs/CubicTraceUnit.md) — When the companion power is relaxed, the exact denominator and unit data admit unbounded height at fixed m and d. The controls ramify at extra primes.
- **Written argument · support** · [SmallTraceGroups.md](../../proofs/SmallTraceGroups.md) — Any proposed generators give a bound with their product of heights and a rank cost. No independent small generators are supplied.
- **Written argument · support** · [RankOneCubicRatio.md](../../proofs/RankOneCubicRatio.md) — A Frobenius lift bounds extraction independently of H in the irrational cubic case.
- **Written argument · support** · [TraceOrbit.md](../../proofs/TraceOrbit.md) — Every nontorsion element of the saturated orbit controls P up to explicit costs. For odd k the height question can be expressed via the normalized covolume in the orbit span.
- **Written argument · support** · [TraceOrbit.md](../../proofs/TraceOrbit.md#fixed-ambient-regulator-and-growing-orbit-covolumes) — The ambient regulator and finite data alone leave the orbit covolume unbounded. The exact inverse trace can fail.
- **Written argument · support** · [InverseTraceLine.md](../../proofs/InverseTraceLine.md) — On a fixed cubic unit line the count is at most m(q−1) at the stated unramified place. The square control gives at most 434 after the separate dyadic analysis.
- **Written argument · support** · [InverseTraceCount.md](../../proofs/InverseTraceCount.md) — A multiplicative group bound counts all units with the inverse trace and given norm per field.
- **Written argument · support** · [BinomialHeightGap.md](../../proofs/BinomialHeightGap.md) — Two sufficiently large candidates in the same part separate in logarithmic height. Across m there are at most D^(100000 k⁴) triples with one support restricted to primes of D and fixed companion k.
- **Written argument · support** · [SingleBinomialApproximation.md](../../proofs/SingleBinomialApproximation.md) — Even an isolated point gives a simultaneous approximation to a target of height at most 4(d+log k). The local proximity sum differs from h(w) by at most log(16m).
- **Written argument · support** · [CubicPhaseContact.md](../../proofs/CubicPhaseContact.md) — For an irrational cubic the full phase product admits no strict saving from polynomial contact and coefficient heights alone.
- **Written argument · support** · [BinomialPadeSeparation.md](../../proofs/BinomialPadeSeparation.md) — Two-sided inequalities on the relative height and the common local precision. A representative with sufficient matching precision would bound an isolated point.
- **Written argument · support** · [BinomialPadeSeparation.md](../../proofs/BinomialPadeSeparation.md#consequences-for-the-parts) — At most one large point per original part for m≥6. The refined labels give the same conclusion at m=5.
- **Written argument · support** · [CubicPade23.md](../../proofs/CubicPade23.md) — The cubic field of ∛(2^23−1) supplies the comparison through a unit class. The result excludes a range for N=(2^23−1)^a d³ at m=23, without an upper bound on larger cubes.
- **Written argument · support** · [CubicPadeInfinity.md](../../proofs/CubicPadeInfinity.md) — At 23 the centered phase has an upper bound. Exact nonzero twists lose a factor of 22 in the tested comparison.
- **Written argument · support** · [CubicClassSieve.md](../../proofs/CubicClassSieve.md) — When N=(2^23−1)^a and 3∤a, a≥2, only a≡1 mod 69 with nonzero phase can remain.
- **Written argument · support** · [CubicUnitFamily.md](../../proofs/CubicUnitFamily.md) — A norm-one element yields lower bounds for the cube on a positive lower density set of parameters b, with at most six exponent exceptions in the stated interval.
- **Written argument · support** · [CubicRamifiedExclusion.md](../../proofs/CubicRamifiedExclusion.md) — If m divides the radicand and the stated conditions hold, the trivial class is forced and all cube sizes are excluded.
- **Written argument · support** · [CubicPade23Sharp.md](../../proofs/CubicPade23Sharp.md) — The sharper coefficient comparison gives exponent 201/100 at 23.
- **Written argument · claim** · [MordellUnits.md](../../proofs/MordellUnits.md#a-genus-zero-application) — All choices of roots, pole count and field bounds.
- **Reference** · [math.mit.edu](<https://math.mit.edu/~drew/alpoge-anon-claude/project-06/logs/EffectiveMordellSharp.lean>) — Definitions of Siegel, fieldTerm and Type' used in the proof.
- **Lean · support** · [MordellUnits.lean](../../lean/MordellUnits.lean) `Beal.MordellUnits.cubic` — Point on the affine cubic.
- **Lean · support** · [MordellUnits.lean](../../lean/MordellUnits.lean) `Beal.MordellUnits.differences` — Complement of the difference ratio.
- **Lean · support** · [MordellUnits.lean](../../lean/MordellUnits.lean) `Beal.MordellUnits.compression` — Taking the logarithm of the resulting explicit estimate.

Recorded checks from the repository root

```sh
lake build MordellUnits
```

</details>

**Uses**

- [What field and height does the difference ratio retain when the binomial root is missing?](binomial.md#height-of-the-binomial-difference-ratio)

**See also**

- [How large must the largest prime of each base be in terms of the radical exponent?](abc.md#least-largest-base-prime-at-positive-radical-exponent)
- [What uniform height rate follows from a single base when both companion exponents may vary?](support.md#triple-log-height-from-the-least-largest-base-prime)
- [How much does the larger companion exponent cost when the two binomial roots may require a field extension?](binomial.md#quadratic-companion-cost-for-three-powers)
- [Can the degree-m trace unit save a factor m in the double logarithm for the larger companion exponent?](traces.md#linear-companion-cost-from-conjugate-trace-units)
- [Can a change of generators alone remove the factor m from the conjugate quotient comparison?](traces.md#rank-cost-of-the-trace-unit-quotient)
- [Do the degree-m trace, unit and denominator data alone yield a subquadratic height estimate on the irrational cubic branch?](cubic-units.md#relaxed-controls-for-the-cubic-trace-unit)
- [What must arbitrary generators containing a power of one trace quotient pay in height?](division.md#small-groups-for-one-trace-quotient)
- [How deep a power modulo torsion can the single conjugate quotient of the norm-one unit be on the irrational cubic missing-root branch?](cubic-units.md#rank-one-exponent-of-the-cubic-unit-ratio)
- [Can recombining and extracting roots of the conjugates produce a substantially shorter element than the trace unit?](traces.md#heights-in-the-saturated-trace-orbit)
- [Do the fixed ambient regulators, finite valuations and bounded power depth bound the normalized covolume of one trace orbit?](traces.md#fixed-field-controls-for-the-orbit-regulator)
- [How many integer exponents on one fixed relative unit line preserve the inverse trace, and can a computable power isolate zero?](traces.md#inverse-trace-count-on-one-unit-line)
- [How many relative units in one field can have the prescribed inverse trace?](traces.md#inverse-trace-on-the-relative-unit-group)
- [How rapidly must two triples in one binomial power class and the same local cells separate in height?](binomial.md#height-gap-for-two-binomial-ratios)
- [Can a single missing-root candidate be expressed as a simultaneous approximation to conjugates of a target of bounded height?](binomial.md#small-targets-for-one-binomial-ratio)
- [Can contact at the simultaneous near-one branches of two cubic factor roots beat the height cost of their full phase product for a single candidate?](phase.md#contact-after-clearing-both-cubic-root-phases)
- [How large can two elements of the same power class be when they approach one at matching places?](binomial.md#pade-comparison-in-one-power-class)
- [Can two large triples lie in the same part of the binomial count?](binomial.md#uniqueness-of-large-binomial-ratios)
- [Can the norm identity 1+(2^23−1)=2^23 supply an auxiliary representative and exclude a range of genuine cubic triples?](phase.md#cubic-pade-exclusion-at-23)
- [Which infinite places match a centered analytic branch in the cubic Padé comparison at 23, and can correcting the phase recover a height saving?](phase.md#infinite-places-of-the-cubic-comparison-at-23)
- [Which exponents of 2^23−1 survive the cubic class and phase tests at arbitrary height?](cubes.md#surviving-cubic-class-at-23)
- [Can a cubic norm-one element supply a comparison simultaneously for many different bases and companion exponents?](cubic-units.md#cubic-unit-family-with-moving-exponent)
- [Can inertia at the companion exponent remove the restriction on cube size?](cubic-units.md#ramified-cubic-unit-exclusions)
