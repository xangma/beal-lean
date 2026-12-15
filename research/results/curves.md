# Curves for the (3, 5, p) equation

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

A modular restriction can leave a curve whose rational points still have to be determined. At 11, 19 and 31 the roles of the curve, the rank calculation and the local exclusion differ. The proof directory also lists intermediate constructions.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Does the divisibility branch at exponent 11 contain any primitive solution?](#three-five-eleven-divisibility-branch) · proved
- [What would a solution force on the genus-four Jacobian at exponent 19?](#rank-required-at-exponent-nineteen) · proved
- [What Mordell–Weil rank would the exponent-31 branch require?](#rank-required-at-exponent-thirty-one) · proved
- [Does the divisibility branch at exponent 19 contain any primitive solution?](#three-five-nineteen-divisibility-branch) · proved
- [How often do the fixed Jacobians force the varying exponent to divide C?](#density-of-the-forced-right-divisibility) · proved
- [How many full division fields survive the comparisons at 31 and 683?](#division-fields-at-exponent-thirty-one) · proved
- [Can a bound for an even base with one odd divisor be uniform in that divisor?](#joint-covers-for-an-even-base-with-one-odd-prime-divisor) · proved
- [Does every primitive Beal equality with all prime exponents at most 3510 have a retained odd witness?](#retained-witness-through-exponent-3510) · proved

## Statements and arguments

<a name="three-five-eleven-divisibility-branch"></a>

### Does the divisibility branch at exponent 11 contain any primitive solution?

- **Setting** · Take positive coprime A,B,C satisfying A³+B⁵=C^11.
- **Additional condition** · Require 3 dividing BC and 5 dividing AC.

**Conclusion under these assumptions**

There are no solutions in this branch.

**Argument**

Pass from the forced stable line to a genus-two curve, then use 2-descent and Chabauty over the real quadratic field Q(√5).

**Why it mattered in the search**

This excludes an entire specified branch at all heights for exponent 11.

**What this argument left unresolved**

The argument addresses these divisibilities and this fixed signature.

**Possible sources in related files** · [S018](../sources/s001.md#s018) [S250](../sources/s226.md#s250) [S699](../sources/s676.md#s699)

[Catalogue entry](../../research/catalogue/part-11.md#exponent-11) · [Related note](../../proofs/CuspExclusion.md) · [Source record (JSON)](../records/three-five-eleven-divisibility-branch.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CuspExclusion.md](../../proofs/CuspExclusion.md) — There are no solutions in this branch.

</details>

<a name="rank-required-at-exponent-nineteen"></a>

### What would a solution force on the genus-four Jacobian at exponent 19?

- **Setting** · Take positive coprime A³+B⁵=C^19 with 3 dividing BC and 5 dividing AC.

**Conclusion under these assumptions**

A solution would force Mordell–Weil rank at least three on the genus-four Jacobian.

**Argument**

Use the logarithms of the known cuspidal divisors and the noncuspidal point predicted by the equality.

**Why it mattered in the search**

It gives an independent rank criterion for the branch also excluded by the class-number proof.

**What this argument left unresolved**

This argument still needs an upper bound of two to exclude the branch on its own.

**Possible sources in related files** · [S018](../sources/s001.md#s018) [S082](../sources/s076.md#s082) [S188](../sources/s151.md#s188) [S580](../sources/s526.md#s580) [S724](../sources/s676.md#s724) [S727](../sources/s676.md#s727)

[Catalogue entry](../../research/catalogue/part-11.md#exponent-19) · [Related note](../../proofs/CuspLog19.md) · [Source record (JSON)](../records/rank-required-at-exponent-nineteen.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CuspLog19.md](../../proofs/CuspLog19.md) — A solution would force Mordell–Weil rank at least three on the genus-four Jacobian.
- **Reference** · [MiddleReciprocity19.md](../../proofs/MiddleReciprocity19.md#the-remaining-pairing-can-be-evaluated-at-2) — The descent identifies a residual pairing condition for a Selmer upper bound.

</details>

<a name="rank-required-at-exponent-thirty-one"></a>

### What Mordell–Weil rank would the exponent-31 branch require?

- **Setting** · Take a positive coprime A³+B⁵=C^31 with 3 dividing BC and 5 dividing AC.

**Conclusion under these assumptions**

A solution would give a fourth independent divisor class on the Jacobian used in the exponent-31 descent.

**Argument**

Compute independence of the class supplied by a hypothetical noncuspidal point from the three known classes. Compare with the Selmer and localization ranks.

**Why it mattered in the search**

An independent rank upper bound of three would exclude this branch.

**What this argument left unresolved**

The necessary fourth class has not been contradicted by an upper bound.

**Possible sources in related files** · [S027](../sources/s001.md#s027) [S082](../sources/s076.md#s082) [S248](../sources/s226.md#s248) [S305](../sources/s301.md#s305) [S347](../sources/s301.md#s347) [S436](../sources/s376.md#s436) [S531](../sources/s526.md#s531) [S554](../sources/s526.md#s554) [S580](../sources/s526.md#s580) [S582](../sources/s526.md#s582) [S630](../sources/s601.md#s630) [S697](../sources/s676.md#s697) [S727](../sources/s676.md#s727) [S731](../sources/s676.md#s731) [S784](../sources/s751.md#s784) [S833](../sources/s826.md#s833)

[Catalogue entry](../../research/catalogue/part-11.md#exponent-31) · [Related note](../../proofs/CuspLog31.md) · [Source record (JSON)](../records/rank-required-at-exponent-thirty-one.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CuspLog31.md](../../proofs/CuspLog31.md) — A solution would give a fourth independent divisor class on the Jacobian used in the exponent-31 descent.
- **Reference** · [Dyadic31.md](../../proofs/Dyadic31.md#ordinary-classes-and-nine-dyadic-relations) — The dyadic relations constrain the remaining rank-three descent.

</details>

<a name="three-five-nineteen-divisibility-branch"></a>

### Does the divisibility branch at exponent 19 contain any primitive solution?

- **Setting** · Take positive coprime A,B,C satisfying A³+B⁵=C^19.
- **Additional condition** · Require 3 dividing BC and 5 dividing AC.
- **Input** · The automorphy input is Wang’s theorem as cited in the class-number proof. It is used to control the Artin L-functions. [TorusClass19.md](../../proofs/TorusClass19.md#holomorphy-and-the-euler-factors)

**Conclusion under these assumptions**

There are no solutions in this branch, using Wang’s cited automorphy result and the certified Artin L-value bound.

**Argument**

Associate a nonzero strict ideal character to the candidate, inject it into a torus class group and compute that its ordinary class number is one.

**Why it mattered in the search**

This gives a second all-heights exclusion within the (3,5,p) programme.

**What this argument left unresolved**

The class-number calculation is specific to exponent 19 and the stated divisibilities.

**Possible sources in related files** · [S051](../sources/s001.md#s051) [S108](../sources/s076.md#s108) [S159](../sources/s151.md#s159)

[Catalogue entry](../../research/catalogue/part-11.md#exponent-19) · [Related note](../../proofs/TorusClass19.md) · [Source record (JSON)](../records/three-five-nineteen-divisibility-branch.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TorusClass19.md](../../proofs/TorusClass19.md) — There are no solutions in this branch, using Wang’s cited automorphy result and the certified Artin L-value bound.

</details>

**See also**

- [What would a solution force on the genus-four Jacobian at exponent 19?](curves.md#rank-required-at-exponent-nineteen)

<a name="density-of-the-forced-right-divisibility"></a>

### How often do the fixed Jacobians force the varying exponent to divide C?

- **Setting** · Take positive coprime A³+B⁵=C^p, p≥13 prime, 3 dividing BC and 5 dividing AC.

**Conclusion under these assumptions**

A computable trace test forces p dividing C for a set of primes of natural density 5/8.

**Argument**

Compare reductions of two fixed genus-two Jacobians and count the relevant Frobenius classes.

**Why it mattered in the search**

This removes the p coprime to C branch for those p at arbitrary height.

**What this argument left unresolved**

Solutions with p dividing C and primes outside the detected set are unresolved by the test.

**Possible sources in related files** · [S052](../sources/s001.md#s052) [S277](../sources/s226.md#s277) [S428](../sources/s376.md#s428) [S480](../sources/s451.md#s480) [S727](../sources/s676.md#s727) [S790](../sources/s751.md#s790) [S808](../sources/s751.md#s808) [S822](../sources/s751.md#s822)

[Catalogue entry](../../research/catalogue/part-11.md#varying-the-right-exponent) · [Related note](../../proofs/VaryingPrime.md) · [Source record (JSON)](../records/density-of-the-forced-right-divisibility.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [VaryingPrime.md](../../proofs/VaryingPrime.md) — A computable trace test forces p dividing C for a set of primes of natural density 5/8.

</details>

<a name="division-fields-at-exponent-thirty-one"></a>

### How many full division fields survive the comparisons at 31 and 683?

- **Setting** · Use the normalized plus Frey Jacobian attached to the same exponent-31 branch, with positive coprime bases, 3 dividing BC and 5 dividing AC.

**Conclusion under these assumptions**

Fifteen full 31-division fields survive the preceding tests. For a specified permissible cubic base modulo 683 the joint test selects one or seven. Each of the fifteen passes for some base.

**Argument**

Compare the line characters and the Frobenius data for the actual cubic base at 31 and 683.

**Why it mattered in the search**

The test gives explicit restrictions at exponent 31 and permits disjoint choices for different bases.

**What this argument left unresolved**

The comparisons leave candidates. A global field or point obstruction is still required.

**Possible sources in related files** · [S052](../sources/s001.md#s052) [S277](../sources/s226.md#s277) [S428](../sources/s376.md#s428) [S480](../sources/s451.md#s480) [S727](../sources/s676.md#s727) [S790](../sources/s751.md#s790) [S808](../sources/s751.md#s808) [S822](../sources/s751.md#s822)

[Catalogue entry](../../research/catalogue/part-11.md#exponent-31) · [Related note](../../proofs/VaryingPrime.md) · [Source record (JSON)](../records/division-fields-at-exponent-thirty-one.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [VaryingPrime.md](../../proofs/VaryingPrime.md#a-condition-on-the-actual-cubic-base-at-31-and-683) — Fifteen full 31-division fields survive the preceding tests. For a specified permissible cubic base modulo 683 the joint test selects one or seven. Each of the fifteen passes for some base.

</details>

**See also**

- [What Mordell–Weil rank would the exponent-31 branch require?](curves.md#rank-required-at-exponent-thirty-one)

<a name="joint-covers-for-an-even-base-with-one-odd-prime-divisor"></a>

### Can a bound for an even base with one odd divisor be uniform in that divisor?

- **Setting** · Fix distinct primes d,e≥7 and a primitive signed equality with B=2^kℓ^m, ℓ any odd prime, k,m≥1.
- **Additional condition** · Assume gcd(m,2de)=1.

**Conclusion under these assumptions**

The prime exponent p is bounded by a computable P(d,e) independent of ℓ,k,m and both outside bases.

**Argument**

Obtain a modular reference in one ordering and apply the joint covers at the dyadic and odd cusps, treating the residual alternatives.

**Why it mattered in the search**

This handles a moving odd divisor throughout the fixed outside-pair family.

**What this argument left unresolved**

The bound has not been evaluated. Several odd divisors and other outside signatures require additional arguments.

**Possible sources in related files** · [S023](../sources/s001.md#s023) [S096](../sources/s076.md#s096) [S097](../sources/s076.md#s097) [S103](../sources/s076.md#s103) [S105](../sources/s076.md#s105) [S134](../sources/s076.md#s134) [S146](../sources/s076.md#s146) [S168](../sources/s151.md#s168) [S212](../sources/s151.md#s212) [S769](../sources/s751.md#s769) [S802](../sources/s751.md#s802) [S816](../sources/s751.md#s816)

[Catalogue entry](../../research/catalogue/part-10.md#joint-covers-for-an-even-base-with-one-odd-prime-divisor) · [Related note](../../proofs/JointCuspRunge.md) · [Source record (JSON)](../records/joint-covers-for-an-even-base-with-one-odd-prime-divisor.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [JointCuspRunge.md](../../proofs/JointCuspRunge.md) — The prime exponent p is bounded by a computable P(d,e) independent of ℓ,k,m and both outside bases.

</details>

<a name="retained-witness-through-exponent-3510"></a>

### Does every primitive Beal equality with all prime exponents at most 3510 have a retained odd witness?

- **Setting** · Consider every primitive positive integer equality X+Y=H in three nonunit powers, with actual reduced labels 4 or odd primes on each complete term. Write I for the set of distinct actual prime labels ≥5, E for the even term, and T&#95;p={ℓ|XYH odd prime : p∤v&#95;ℓ(XYH)} for p∈I.
- **Input** · Under total witness failure with max I ≤ 6.7×10^{15}, E has label 3 or 4, no prime ≥5 is shared, I⊆{1093, 3511}, and p∤v&#95;2(E) for every p∈I (with no p∈I dividing E by Darmon–Merel). [WieferichTotalFailure.md](../../proofs/WieferichTotalFailure.md)
- **Input** · For any nontrivial primitive solution to a²+b³=c^p (p≥17 prime), Freitas–Naskręcki–Stoll (Lemma 2.1, Proposition 2.2, Tables 1–4, Lemma 6.1) match a twist E&#95;{(a,b,c)}^{(d)} (d∈{±1,±2,±3,±6}) modulo p with one of the seven elliptic curves 27a1, 54a1, 96a1, 288a1, 864a1, 864b1, 864c1 of conductor supported on {2,3}, eliminating CM curves when p≡1 (mod 3 or 4) via Bilu–Parent–Rebolledo. [mathe2.uni-bayreuth.de](<https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf>)
- **Input** · If two elliptic curves over ℚ&#95;p have good reduction at an odd prime p and isomorphic p-torsion over G&#95;{ℚ&#95;p}, then their Frobenius traces agree modulo p (Serre 1972, Propositions 11–12); Chen–Siksek Theorem 2 excludes primitive x³+y³=z^p for 3≤p≤10⁹, and FourthPowerAndSquare.md excludes two fourth powers at any height. [doi.org](<https://doi.org/10.1007/BF01405086>)

**Conclusion under these assumptions**

At every height and every squarefree part D: (1) on any nontrivial primitive solution to a²+b³=c^p with p≥17 and p|ab, both E&#95;{(a,b,c)}^{(d)} and its matched FNS curve E' have good reduction at p and satisfy exact trace equality a&#95;p(E&#95;{(a,b,c)}^{(d)})=a&#95;p(E'); (2) a²+b³=c^{1093} has no nontrivial primitive solution with 1093|a or with 4|a and 1093|b, ruling out (3,4,1093) completely under total witness failure, while a²+b³=c^{3511} has no nontrivial primitive solution with 3511|b (leaving only 288a1 symplectically with b≡−2 mod 8, c≡1 mod 8, and 3∤c when 3511|a); (3) every primitive positive Beal equality with max I ≤ 3510 unconditionally admits a retained odd companion witness (T&#95;p≠{p} for some p∈I); and (4) through max I ≤ 6.7×10^{15}, total witness failure forces 3511∈I and leaves only three rigid configurations: (3,4,3511) on X&#95;{288a1}(3511), (3,1093,3511) with 3511|A, 1093|C, 1093∤v&#95;2(E), 3511∤v&#95;2(E), and (4,1093,3511) with the same divisibilities.

**Argument**

For p≥17 and p|ab in a²+b³=c^p, primitivity ensures p∤c, so both E&#95;{(a,b,c)}^{(d)} and the seven FNS curves (discriminants supported on {2,3}) have good reduction at p. Serre's Propositions 11–12 and Hasse's bound |a&#95;p|≤2√p (giving 4√p&lt;p for p≥17) force exact equality a&#95;p(E&#95;{(a,b,c)}^{(d)})=a&#95;p(E'), restricting a&#95;p(E') to the j=0 trace set when p|b and the j=1728 trace set when p|a. Direct evaluation at p=1093 and p=3511 together with FNS Table 4 rules out 1093|a, (4|a ∧ 1093|b), and 3511|b, and isolates 288a1 (i&#95;2=6, i&#95;3∈{2,6,8}) for 3511|a. Combining with WieferichTotalFailure.md, Chen–Siksek Theorem 2, and FourthPowerAndSquare.md proves the max I ≤ 3510 witness theorem and the three-case classification below 6.7×10^{15}.

**Why it mattered in the search**

Closes every failure mode below exponent 3511 unconditionally at arbitrary height and squarefree part D, shrinking total witness failure across &#91;5, 6.7×10^{15}&#93; from unrestricted D-dependent families down to three explicit exponent-3511 configurations.

**What this argument left unresolved**

Eliminating the three surviving configurations involving exponent 3511 below 6.7×10^{15}—specifically Case 1 on X&#95;{288a1}(3511) (non-split Cartan at 3511≡3 mod 4) and Cases 2–3 of signatures (3,1093,3511) and (4,1093,3511) with 1093,3511∤v&#95;2(E)—remains open, as do witness existence beyond 3510, bounding D, and forcing a forbidden divisor on the retained-prime branch.

**Sources cited in the record** · [S252](../sources/s226.md#s252) [S789](../sources/s751.md#s789)

[Catalogue entry](../../research/catalogue/part-05.md#retained-witnesses-through-exponent-3510) · [Related note](../../proofs/WitnessThrough3510.md) · [Lean (supporting steps)](../../lean/WitnessThrough3510.lean) · [Computation (supporting steps)](../../scripts/verify_witness_through_3510.py) · [Source record (JSON)](../records/retained-witness-through-exponent-3510.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [WitnessThrough3510.md](../../proofs/WitnessThrough3510.md) — Proves the good-reduction trace equality for p≥17 and p|ab, the exclusions of 1093|a, (4|a ∧ 1093|b), and 3511|b, the 288a1 characterization for 3511|a, unconditional witness existence through max I≤3510, and the exact three-case classification through max I≤6.7×10^{15}.
- **Computation · support** · [verify_witness_through_3510.py](../../scripts/verify_witness_through_3510.py) — Verifies W&#95;2∩&#91;5,3510&#93;={1093}, {2,3}-supported discriminants, all 14 FNS trace values, and disjointness eliminating 1093|a, (4|a ∧ 1093|b), and 3511|b.
  - Base-two Wieferich primes in &#91;5, 3510&#93;, exact discriminants of all seven FNS curves, Frobenius traces a&#95;{1093} and a&#95;{3511} by both Euler criterion and direct point counting, j=0 and j=1728 trace sets over 𝔽&#95;{1093} and 𝔽&#95;{3511}, and mod-4/8/9 residue checks.
- **Lean · support** · [WitnessThrough3510.lean](../../lean/WitnessThrough3510.lean) `Beal.WitnessThrough3510.hasse_forces_exact_trace_eq` — Formally proves hasse&#95;forces&#95;exact&#95;trace&#95;eq (for p≥17), mod&#95;24&#95;and&#95;cm&#95;identities, square&#95;mod&#95;4&#95;ne&#95;two, survivor&#95;3511&#95;c&#95;mod&#95;8, trace&#95;disjointness&#95;1093, and trace&#95;disjointness&#95;3511 with standard axioms only.
- **Written argument · support** · [WieferichTotalFailure.md](../../proofs/WieferichTotalFailure.md) — Supplies the collapse of total witness failure for max I≤6.7×10^{15} to E of label 3 or 4, no shared primes ≥5, I⊆{1093,3511}, and p∤v&#95;2(E).
- **Written argument · support** · [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md) — Excludes two fourth powers at every height.
- **Reference** · [mathe2.uni-bayreuth.de](<https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf>) — Freitas–Naskręcki–Stoll (Compositio Math. 156, 2020) Lemma 2.1, Proposition 2.2, Tables 1–4, and Lemma 6.1 (via Bilu–Parent–Rebolledo) for x²+y³=z^p.
- **Reference** · [doi.org](<https://doi.org/10.1007/BF01405086>) — Serre (Invent. Math. 15, 1972) Propositions 11–12 give residual Frobenius trace equality at primes of good reduction ≥3.

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_witness_through_3510.py
lake env lean lean/WitnessThrough3510.lean
```

</details>

**Extends**

- [What does verifying C(1093) and C(3511) force under total witness failure?](witness.md#wieferich-restrictions-on-total-witness-failure)
- [Can all eligible exponents fail the prime-divisor test at once?](modular.md#simultaneous-singleton-witnesses)
