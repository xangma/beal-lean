# Witness primes and failures of detection

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

A witness is a prime satisfying the detection condition in a particular test. Distinguish what follows if one exists from an argument forcing one. Failure of a test can be informative even when no Beal equality realizes that failure.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Can the curves from the two halves bound the exponent on the even term?](#even-exponent-from-the-two-signed-half-curves) · open
- [Which of the 52 compressed reciprocal-witness equations force a prime onto the designated base by reduction at one prime?](#forced-divisors-on-the-reciprocal-witness-equations) · bounded
- [Can two terms detect each other’s exponents with a witness away from its prime label?](#off-diagonal-witness-on-a-mutually-detecting-pair) · inconclusive
- [When does a height-to-radical bound force reciprocal witnesses on one pair with the forward witness away from its label?](#reciprocal-witnesses-at-bounded-radical-quality) · proved
- [Does every least counterexample on the square branch supply reciprocal prime witnesses?](#reciprocal-witnesses-on-the-square-branch-at-every-height) · proved
- [Are all 52 residual reciprocal-witness equations A^p+p^i B^p=2^j 3^k C^p (p∈{5,7}, 1≤i,j&lt;p, k≡2j mod p, gcd(A, p^i B, 2^j 3^k C)=1) with v₂(2^j 3^k C^p)≥5 impossible unconditionally, yielding all-height off-diagonal reciprocal witnesses whenever H≤R⁵?](#reciprocal-witnesses-v2-ge-5) · proved
- [Does one radical bound with exponent below two thirds cover every reduced signature?](#radical-below-two-thirds) · open
- [Which reduced signatures can escape the radical margin 1/156?](#reciprocal-radical-partition) · proved
- [Does failure of every retained-prime test bound an exponent on all three terms?](#all-three-exponents-after-total-witness-failure) · proved
- [When both odd terms carry a prime label at least five, does disjoint witness failure bound every label on them?](#both-odd-term-exponents-after-disjoint-witness-failure) · proved
- [Does failure of every retained-prime test bound two exponents when no large exponent is shared?](#two-bounded-exponents-after-disjoint-witness-failure) · proved
- [Does every primitive equality supply a retained prime or two bounded exponents?](#two-bounded-exponents-after-total-witness-failure) · proved
- [What does verifying C(1093) and C(3511) force under total witness failure?](#wieferich-restrictions-on-total-witness-failure) · proved
- [Which orders do the companion roots and the two quadratic norm ratios supply on the designated base?](#companion-root-subgroup-in-the-two-square-norms) · proved
- [Can the prime support be moved away from one modulo the witnessed exponent while preserving the global norm-generator class?](#ray-replacement-for-the-witnessed-norm-generator) · proved
- [When do cubical or fourth-power companions give an exponent cutoff from the least witnesses?](#largest-exponent-with-cubic-or-quartic-companions) · proved
- [Can every classical comparison form require unbounded trace degrees at two fixed least witnesses?](#unbounded-trace-degrees-at-two-fixed-witnesses) · proved
- [Do the companion-power Hilbert symbols impose a nontrivial product above an individual base prime?](#companion-reciprocity-at-each-base-prime) · proved
- [Does failure of the radical estimate force a prime that survives level lowering?](#cubic-primes-retained-on-the-radical-exceptions) · proved
- [Can the three powers force a forbidden prime to divide a base?](#force-forbidden-base-divisor) · open
- [Which primes can a retained odd prime forbid from dividing a designated power base?](#frey-forbidden-base-divisors) · proved
- [Does the Frey curve modulo three give a new test at the forced cube-base primes?](#mod-three-frobenius-at-the-forced-cube-primes) · proved
- [On the radical exceptions, exactly which placements give a ramified odd prime retained at an actual label?](#ramified-retained-primes-on-the-radical-exceptions) · proved
- [When do large exponent products force a prime that survives level lowering?](#retained-primes-from-large-exponent-products) · proved
- [What can the independent companion roots change in a forced-divisor test modulo a prime?](#companion-power-rescalings-at-a-base-prime) · proved
- [Does the forced prime 11 eliminate the signed fifth-power row at its original depths?](#fifth-power-row-at-the-forced-prime-eleven) · proved
- [Can one prime force and contradict divisibility on the same base with three unbounded prime labels?](#forced-divisors-for-three-varying-prime-labels) · proved
- [Which unit supplies the p-part of the two companion roots at a p-labelled base?](#companion-root-orders-at-a-designated-base) · proved
- [Can the three powers force a prime on the designated base that its Frey curve rules out?](#forced-base-prime-incompatible-with-modular-comparison) · inconclusive
- [On the square branch, must a base with reciprocal witnesses have a prime divisor congruent to one modulo its exponent?](#order-prime-on-a-reciprocally-witnessed-square-branch-base) · inconclusive
- [Can all base primes admit a local power at full depth on a composite designated summand when every eligible base misses the required divisor?](#simultaneous-power-congruences-at-the-primes-of-three-bases) · proved
- [Which pairs of smallest labels can occur along unbounded heights without a companion witness of odd multiplicity?](#finite-odd-witness-failures-outside-three-small-label-pairs) · proved
- [In which height ranges do the three powers force one off-characteristic prime of odd multiplicity indivisible by a companion label?](#joint-odd-witness-in-radical-and-large-label-ranges) · proved
- [Must some base with a shared witness have a prime divisor congruent to one modulo its exponent?](#order-prime-on-a-base-with-a-shared-multiplicity-witness) · open
- [Which residue determines the symplectic Frey Frobenius at each eligible divisor of the height base?](#frey-tate-digits-at-primes-of-the-height-base) · proved
- [What global reciprocity law do the oriented primes on the actual height base satisfy?](#oriented-reciprocity-on-the-height-order-prime-product) · proved

## Statements and arguments

<a name="even-exponent-from-the-two-signed-half-curves"></a>

### Can the curves from the two halves bound the exponent on the even term?

- **Setting** · Start with a hypothetical least-height positive primitive equality X+Y=H in three nonunit powers. Allow every reduced presentation and set D=sf(XYH).
- **Additional condition** · Select the branch G=2, where the multiplicities at all primes above three in XYH are even. No restriction is imposed on the height, radical, ordering or prime support.
- **Input** · The equality takes the form a²+E=c² with a=Aʳ, c=Cˢ and E=(Db²)ᵉ. The labels r,e,s are distinct odd primes with r,s≥5. [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md)
- **Input** · Of the four possible squarefree parts 1, 2, 3 and 6, D=1 gives a strictly smaller equality and is ruled out at least height. [SquareProductDescent.md](../../proofs/SquareProductDescent.md#the-split-descent)
- **Input** · The odd and even halves O,K of c±a are coprime and satisfy 4OK=E, O+K=c and |O−K|=a. For e≥7 the dyadic depth of E is at least seven. Each odd term then has a prime at least five of multiplicity indivisible by e. At least one of those primes differs from e, and E detects both odd labels. [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#all-heights-on-the-square-branch)

**Unproved target**

Prove a computable B(D) such that every such least equality in every reduced presentation satisfies e≤B(D), by using the two signed equations on O,K and both global odd powers. The primes in the witnesses, the other two labels and the levels of the comparison forms can vary independently of the proposed bound.

**Route considered**

Compute the simultaneous signed reductions, including the full depth of each true root in the good curve's j−1728. Use both forward and reverse witnesses to compute the joint image at e,r,s and the minimal levels at those characteristics. Test the common removed prime 3 on the same inputs, keeping the degree of each comparison trace.

**Why it mattered in the search**

This would bound a specific label on the entire least-height square branch, where only three values of D survive. A second bounded label would imply finitely many candidate heights there. One would still have to exclude those heights and treat G=1.

**What this argument left unresolved**

The normalized e-levels are twice disjoint nonempty odd products on C and A, each containing a prime above 3 outside D. At s or r the retained odd primes move to E. Formula (3) still needs one bounded trace degree when 3 is removed. When D=2, 3∤E and e∤v₃(C), 3 is retained on the plus curve and the other trace is zero. The global equalities O+K=Cˢ and |O−K|=Aʳ would need to restrict separate targets or their primes beyond these local conditions. No D-only bound or exclusion of a Beal equality follows.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S145](../sources/s076.md#s145) [S151](../sources/s151.md#s151) [S164](../sources/s151.md#s164) [S184](../sources/s151.md#s184) [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S279](../sources/s226.md#s279) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S316](../sources/s301.md#s316) [S317](../sources/s301.md#s317) [S332](../sources/s301.md#s332) [S442](../sources/s376.md#s442) [S465](../sources/s451.md#s465) [S481](../sources/s451.md#s481) [S484](../sources/s451.md#s484) [S530](../sources/s526.md#s530) [S539](../sources/s526.md#s539) [S595](../sources/s526.md#s595) [S596](../sources/s526.md#s596) [S603](../sources/s601.md#s603) [S609](../sources/s601.md#s609) [S610](../sources/s601.md#s610) [S613](../sources/s601.md#s613) [S614](../sources/s601.md#s614) [S645](../sources/s601.md#s645) [S692](../sources/s676.md#s692) [S739](../sources/s676.md#s739) [S764](../sources/s751.md#s764) [S766](../sources/s751.md#s766) [S767](../sources/s751.md#s767) [S769](../sources/s751.md#s769) [S803](../sources/s751.md#s803) [S828](../sources/s826.md#s828)

[Catalogue entry](../../research/catalogue/part-03.md#the-even-exponent-from-the-two-signed-half-curves) · [Related note](../../proofs/ReciprocalWitnesses.md) · [Source record (JSON)](../records/even-exponent-from-the-two-signed-half-curves.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#all-heights-on-the-square-branch) — Provides the half factorizations and the actual witness primes for the two signed odd roots at e≥7. Its conclusion has no height or radical restriction.
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-common-exponent-outside-two-and-three) — Gives the semistable normalization and conductor reasoning at dyadic depth at least four used on primitive signed half sums.
- **Written argument · support** · [PairedSquareTargetCurves.md](../../proofs/PairedSquareTargetCurves.md#the-two-models-on-the-same-integers) — For the distinct earlier Bennett–Skinner curves on the original terms, describes the two actual twists and moving conductors. An intersection or trace statement for those curves cannot simply be transferred to F±.
- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-radical-range-for-two-bounded-labels) — Bounds two labels on stated height-to-radical ranges. The unrestricted question on fixed D requires further control.
- **Written argument · support** · [SignedHalfCurves.md](../../proofs/SignedHalfCurves.md#joint-image-and-the-limit-of-the-trace-comparison) — For all e≥7 the four representations on these two curves have only the common determinant relation at e. An actual companion prime separates the e-representations. A good CM fibre has the same trace even at the full power depth. At 3|E an upper bound for either trace degree would bound e. The remaining least-height case D=2, 3∤E places 3 on C; the two e-curves can then give a retained prime and a good zero trace.
- **Written argument · support** · [SignedHalfCurves.md](../../proofs/SignedHalfCurves.md#a-fixed-square-class-with-unbounded-trace-degrees) — Without either higher power on the odd roots, both e-comparison trace degrees actually grow on a primitive family with G=2, D=6, even term of maximal exponent e and the same fixed removed prime 3. This does not refute the bound in the question.

</details>

**Uses**

- [Does every least counterexample on the square branch supply reciprocal prime witnesses?](witness.md#reciprocal-witnesses-on-the-square-branch-at-every-height)
- [Can a sixth power, a repeated reduced label, or the label set {3,5,7} occur on the square branch at any height?](squares.md#possible-prime-labels-on-the-square-branch)

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [What field do the two square-target curves share when each weighted input obstructs the bounded level?](squares.md#joint-image-of-two-square-target-curves)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="forced-divisors-on-the-reciprocal-witness-equations"></a>

### Which of the 52 compressed reciprocal-witness equations force a prime onto the designated base by reduction at one prime?

- **Setting** · Consider the reduced equations A^p+p^i B^p=2^j 3^k C^p with p=5 or 7, 1≤i,j&lt;p, and k the least positive residue of 2j modulo p. These are 16 quintic and 36 septic rows.
- **Additional condition** · Test each prime s≡1 modulo p, p&lt;s&lt;p^4. Mark it as forcing A only if a nonzero projective solution with A=0 exists modulo s and every projective solution there has A=0.
- **Input** · These equations include every possible failure of the reciprocal test in the established height range H≤rad(XYH)^5, with additional original whole-power and valuation requirements on eligible integer points. [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#the-remaining-signed-equation)

**Finite result**

A prime in this test forces s|A on exactly four quintic and six septic coefficient rows. For p=5 the pairs (i,j) and primes are (2,4):11, (3,1):11 and 41, (4,1):61, (4,3):11. For p=7 they are (1,3):29, (3,2):29, (3,4):127, (5,1):29, (6,3):71, (6,4):29.

**Calculation**

Enumerate nonzero p-th power residues J over each candidate prime field. Verify that the axis has a point using the coefficient ratio in J. Then scale A to one and test disjointness of the two resulting sets of powers, including zero in each.

**Why it mattered in the search**

The equality supplies an actual prime divisor of the designated base on ten candidate rows with the original hypotheses. One row has an established trace contradiction. The computation supplies no modular contradiction on the other nine and no conclusion about an arbitrary exponent or coefficient.

**What this argument left unresolved**

To exclude any further row one must show that an actual forced base prime is incompatible with every target allowed by the original equality. The other rows, higher height ranges and unrestricted coefficient problem remain.

**Possible sources in related files** · [S539](../sources/s526.md#s539) [S603](../sources/s601.md#s603) [S609](../sources/s601.md#s609) [S614](../sources/s601.md#s614) [S645](../sources/s601.md#s645) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-05.md#forced-divisors-on-the-52-reciprocal-witness-equations) · [Related note](../../proofs/ReciprocalWitnesses.md) · [Computation (claim)](../../scripts/verify_forced_frey_divisor.py) · [Source record (JSON)](../records/forced-divisors-on-the-reciprocal-witness-equations.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Computation · claim** · [verify_forced_frey_divisor.py](../../scripts/verify_forced_frey_divisor.py) — Exact finite-field test for a forced prime dividing A. It verifies every row-prime entry and the absence of further entries in this range.
  - All 52 coefficient rows; all primes p&lt;s&lt;p^4 with s≡1 modulo p; every p-th power residue including zero.
- **Written argument · support** · [part-05.md](../../research/catalogue/part-05.md#forced-divisors-on-the-52-reciprocal-witness-equations) — The axis and A=1 tests are equivalent to the asserted local condition.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_forced_frey_divisor.py
```

</details>

**Uses**

- [When does a height-to-radical bound force reciprocal witnesses on one pair with the forward witness away from its label?](witness.md#reciprocal-witnesses-at-bounded-radical-quality)
- [What can the independent companion roots change in a forced-divisor test modulo a prime?](witness.md#companion-power-rescalings-at-a-base-prime)

**Extends**

- [Does the forced prime 11 eliminate the signed fifth-power row at its original depths?](witness.md#fifth-power-row-at-the-forced-prime-eleven)

<a name="off-diagonal-witness-on-a-mutually-detecting-pair"></a>

### Can two terms detect each other’s exponents with a witness away from its prime label?

- **Setting** · Take any least-height primitive positive Beal equality in three nonunit powers over all independent reduced labels, each 4 or an odd prime. Put R=rad(XYH) and m&#95;N=gcd of the valuations at primes above 3 on the term N, with empty gcd zero.
- **Additional condition** · Some two terms I,J have gcd(m&#95;I,m&#95;J) equal to one or two. The chosen pair in the conclusion can be any pair of terms that gives both actual witnesses.
- **Input** · The pair hypothesis holds at every height for a product square outside 2 and 3. Each member of such a pair supplies a prime of multiplicity indivisible by the partner's label. [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#proof-for-the-two-values-of-the-total-gcd)
- **Input** · The pair hypothesis also holds at every height if H≤R^5, since all three pair gcds exceeding two imply H&gt;R^5. [BoundedRadicalQuality.md](../../proofs/BoundedRadicalQuality.md#the-fifth-power-exclusion)

**Proposed statement left undecided**

In each such equality there exist two distinct whole terms U=w^p and V=t^e, with p a prime at least five and e either 4 or an odd prime, and primes ℓ|V and q|U both at least five, such that ℓ≠p, p∤v&#95;ℓ(V) and e∤v&#95;q(U). Only reduced labels actually supplied by the whole terms may be selected.

**What was tried**

Test an ordered pair by deleting p only from its partner's valuation gcd. Track off-p witnesses on the three terms and use the height and radical floors to exclude incompatible exponent products. In the remaining case reduce the same signed equation modulo p² and test every whole-term relabelling.

**Why it mattered in the search**

The prime on V would survive in the prime-to-p conductor when U is designated, with a witness on U for the reverse multiplicity test. The modular argument additionally needs a divisor of w in its particular forbidden set. Cases where all three pairs fail at unrestricted heights remain.

**What this argument left unresolved**

Above R³, any unresolved case has a nonsquare odd term and G=1. Through R⁵ the possible failures obey the 52-equation classification with label 5 or 7. At unrestricted height an ordinary pair on this remaining geometry can lose its only forward witness at its own characteristic or carry only small labels. Even a reciprocal pair leaves the forbidden base divisor unforced.

**Possible sources in related files** · [S155](../sources/s151.md#s155) [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S273](../sources/s226.md#s273) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S484](../sources/s451.md#s484) [S539](../sources/s526.md#s539) [S603](../sources/s601.md#s603) [S608](../sources/s601.md#s608) [S609](../sources/s601.md#s609) [S610](../sources/s601.md#s610) [S614](../sources/s601.md#s614) [S645](../sources/s601.md#s645) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S818](../sources/s751.md#s818)

[Catalogue entry](../../research/catalogue/part-01.md#a-witness-away-from-the-prime-label-on-a-detecting-pair) · [Related note](../../proofs/ReciprocalWitnesses.md) · [Source record (JSON)](../records/off-diagonal-witness-on-a-mutually-detecting-pair.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#all-heights-on-the-square-branch) — Discharges the G=2 branch for every height and every reduced presentation. The G=1 implication retains its earlier scope.
- **Written argument · support** · [BoundedRadicalQuality.md](../../proofs/BoundedRadicalQuality.md#the-fifth-power-exclusion) — Ensures the pair hypothesis in a uniform height-to-radical range without specifying labels, base primes or dyadic depths.
- **Written argument · support** · [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md) — Supplies reciprocal multiplicity witnesses on a pair in the square branch. A witness may equal the tested label.
- **Written argument · support** · [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) — Restricts the situation in which the only odd witness is the characteristic for each eligible label. An odd witness may be 3 and need not occur on the chosen partner.
- **Written argument · support** · [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md) — Proves the pair exists for H≤R³, also for G=2 and H≤R⁵. For H≤R⁵ all failures lie on 52 fixed proper equations with further restrictions (4)–(6). At unrestricted height the fixed-pair criterion (1), the three-large-label argument under the pair hypothesis and the repeated-label cofactor consequence still apply.
- **Written argument · support** · [OddSquareWitnesses.md](../../proofs/OddSquareWitnesses.md) — Subsequent proof gives a reciprocal pair for two whole odd squares at every height, with a choice among whole labels. Any still-uncovered equality has a nonsquare odd term.

</details>

**Uses**

- [Can two terms already rule out every common exponent above two after removing 2 and 3?](squares.md#two-terms-detect-common-exponents-outside-two-and-three)
- [Must a counterexample on which every pair fails have height strictly above the fifth power of its radical?](strategy.md#fifth-power-height-exclusion-when-all-three-pairs-fail)

**See also**

- [When must a prime away from the largest reduced exponent survive level lowering?](modular.md#odd-witness-away-from-exponent)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="reciprocal-witnesses-at-bounded-radical-quality"></a>

### When does a height-to-radical bound force reciprocal witnesses on one pair with the forward witness away from its label?

- **Setting** · Any primitive positive X+Y=H in three nonunit powers. Every reduced label of each whole integer, either 4 or an odd prime, may be chosen. Put R=rad(XYH), m&#95;N the gcd of v&#95;q(N) for q≥5 dividing N (empty gcd zero), and G=gcd(m&#95;X,m&#95;Y,m&#95;H).
- **Additional condition** · H≤R⁵ for the classification. H≤R³ or G=2 gives the two fully proved ranges within it.
- **Input** · G is one or two and H≤R⁵ supplies a pair with multiplicity gcd at most two. [BoundedRadicalQuality.md](../../proofs/BoundedRadicalQuality.md#the-fifth-power-exclusion)
- **Input** · Every such equality has H≥2^80 and R&gt;10^7. [FullConjecture.md](../../proofs/FullConjecture.md#what-the-complete-support-tables-decide)

**Conclusion under these assumptions**

If H≤R³ or both G=2 and H≤R⁵, distinct terms U,V have actual labels p≥5 prime and e, with primes ℓ|V, q|U both ≥5, ℓ≠p, p∤v&#95;ℓ(V), e∤v&#95;q(U). At H≤R⁵ any failure has G=1. Its three terms and all available labels obey (4)–(6) in the proof, with p=5 or 7, its prime on the small-labelled odd term, and both 2 and 3 on the remaining even term. Such failures have only finitely many possible heights.

**Argument**

Analyze the directions of actual witnesses and distinguish a single partner from all three terms. Bound outside radicals by their powered roots with the exceptional prime factors retained. When a label has only itself as a witness above 3, the signed Fermat-quotient congruence fixes both small-prime placements. Account for every whole-term presentation, restore the small-labelled term's actual p-adic depth in the radical, and reduce to proper signed fixed-coefficient equations for finiteness.

**Why it mattered in the search**

Supplies an odd retained prime away from the characteristic on the same partner that has the reciprocal multiplicity witness in the proved ranges. The stage that forces a forbidden divisor of the designated base remains independent. Even in the possible residual family, each prime label of the even term has an off-characteristic witness above 3 on the odd p-term, where the reverse for p fails.

**What this argument left unresolved**

The 52 equations give qualitative finiteness only. Within R³&lt;H≤R⁵ the remaining failures would have a nonsquare odd term and all three original powers. At greater height the case with a nonsquare odd term stays open in general. The subsequent all-height proof for two odd squares includes every G=2 equality. A forbidden base divisor remains unforced.

**Sources cited in the record** · [S539](../sources/s526.md#s539) [S603](../sources/s601.md#s603) [S645](../sources/s601.md#s645) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-01.md#a-witness-away-from-the-prime-label-on-a-detecting-pair) · [Related note](../../proofs/ReciprocalWitnesses.md) · [Lean (supporting steps)](../../lean/ReciprocalWitnesses.lean) · [Computation (supporting steps)](../../scripts/verify_full_support.py) · [Source record (JSON)](../records/reciprocal-witnesses-at-bounded-radical-quality.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md) — Written proof of both all-height witness ranges, the whole-label classification of failure at H≤R⁵ in (4)–(6), and finiteness by reduction to at most 52 fixed coefficient equations.
- **Lean · support** · [ReciprocalWitnesses.lean](../../lean/ReciprocalWitnesses.lean) `Beal.ReciprocalWitnesses.dvd_gcdAway` — For every finite support list, divisibility of the gcd after deleting p is exactly divisibility of all remaining valuations, including the empty list.
- **Lean · support** · [ReciprocalWitnesses.lean](../../lean/ReciprocalWitnesses.lean) `Beal.ReciprocalWitnesses.detects_both_on_a_pair` — At any height a pair of positive gcd at most two has a member whose multiplicity gcd is divisible by neither of the other two designated labels. An actual retained prime above 3 for that member can therefore be used on whichever companion contains it.
- **Lean · support** · [ReciprocalWitnesses.lean](../../lean/ReciprocalWitnesses.lean) `Beal.ReciprocalWitnesses.residual_depths_five` — Full Fermat-quotient equivalence for both depth residues at p=5.
- **Lean · support** · [ReciprocalWitnesses.lean](../../lean/ReciprocalWitnesses.lean) `Beal.ReciprocalWitnesses.residual_depths_seven` — Full Fermat-quotient equivalence for both depth residues at p=7.
- **Lean · support** · [ReciprocalWitnesses.lean](../../lean/ReciprocalWitnesses.lean) `Beal.ReciprocalWitnesses.radical_endpoints` — Exact cleared integer comparisons used at the corners, large-label cutoff, height floor, and growing-index estimate. The convexity and valuation argument are written.
- **Lean · support** · [ReciprocalWitnesses.lean](../../lean/ReciprocalWitnesses.lean) `Beal.ReciprocalWitnesses.coefficient_count` — The 16 and 36 choices of coefficient residues give 52 equations.
- **Written argument · support** · [MixedPowerAssignments.md](../../proofs/MixedPowerAssignments.md#a-cube-and-a-fourth-power) — For one cube and one fourth power the signed p-th power target is prime to six, in all placements.
- **Written argument · support** · [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition) — Published signed small-label exclusions for the two cubes, the cube with a fourth power, and the two fourth powers used at 5 or 7.
- **Reference** · [perso.imj-prg.fr](<https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2>) — Darmon–Merel, Main Theorem (2)–(3). Primitive nontrivial signed sums of two p-th powers equal to a square or a cube are excluded for p≥5, with modularity for the cube.
- **Reference** · [math.stanford.edu](<https://math.stanford.edu/~conrad/papers/tswfinal.pdf>) — Modularity of elliptic curves over Q supplies the modularity hypothesis in the cube comparison.
- **Reference** · [samirsiksek.github.io](<https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=2>) — Chen–Siksek, Theorem 2. The signed two-cube exclusion includes p=5,7,11,13.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville, Theorem 2, proper solutions to fixed-coefficient generalized Fermat equations with reciprocal sum below one. Here 3/p&lt;1.
- **Computation · support** · [verify_full_support.py](../../scripts/verify_full_support.py) — Replays the known R&gt;10^7 input at every height. Neither table contains a triple with cube-full product. Completeness uses von Känel–Matschke's Theorem B. The H≥2^80 input uses Sikora's independent published search.
  - The two hash-pinned published support tables with 432,408 and 1,663,449 ordered triples.
- **Written argument · support** · [OddSquareWitnesses.md](../../proofs/OddSquareWitnesses.md) — Subsequent proof gives a reciprocal pair for two whole odd squares at every height, with a choice among whole labels. Any still-uncovered equality has a nonsquare odd term.

Recorded checks from the repository root

```sh
lean lean/ReciprocalWitnesses.lean
python3 -B scripts/verify_full_support.py
```

</details>

**Uses**

- [Can two terms already rule out every common exponent above two after removing 2 and 3?](squares.md#two-terms-detect-common-exponents-outside-two-and-three)
- [Must a counterexample on which every pair fails have height strictly above the fifth power of its radical?](strategy.md#fifth-power-height-exclusion-when-all-three-pairs-fail)
- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)

**Extends**

- [Can two terms detect each other’s exponents with a witness away from its prime label?](witness.md#off-diagonal-witness-on-a-mutually-detecting-pair)

**See also**

- [When do large exponent products force a prime that survives level lowering?](witness.md#retained-primes-from-large-exponent-products)

<a name="reciprocal-witnesses-on-the-square-branch-at-every-height"></a>

### Does every least counterexample on the square branch supply reciprocal prime witnesses?

- **Setting** · Start with a hypothetical least-height primitive positive equality X+Y=H in three nonunit powers. Allow independent reduced whole-term exponents, each 4 or an odd prime. Define R=rad(XYH) and D=sf(XYH).
- **Additional condition** · Select the branch G=2, where G is the gcd of the multiplicities of the primes at least five in XYH. Impose no bound on H in terms of R and prescribe no prime on a base.
- **Input** · The odd terms are squares. Every surviving presentation has three distinct odd prime exponents, and the only possible cube is the even summand. [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md)
- **Input** · The possible squarefree parts on this branch are 1, 2, 3 and 6. Extracting a smaller primitive three-power equality excludes D=1 at least height. [SquareProductDescent.md](../../proofs/SquareProductDescent.md)

**Conclusion under these assumptions**

For every such least equality, there are distinct terms U=w^p and V=z^f, with actual reduced labels p and f, p prime at least five, and primes ℓ|V, q|U both at least five such that ℓ≠p, p∤v&#95;ℓ(V) and f∤v&#95;q(U). The reverse prime q may equal f.

**Argument**

Use the two coprime halves of the odd roots. At depth at least six the smaller signed sums exclude every shared multiplicity prime at least five on an even-odd pair. When the even term is a cube use its twice-cube half as a Bennett–Vatsal–Yazdani target, keeping the full depth at three on the odd half. At depth five apply the two-prime theorem at D=2 and separate the two placements of three at D=6 using the actual square classes. Choose between coprime companions before deleting the designated prime, retaining the reverse witness for the selected companion.

**Why it mattered in the search**

The forward and reverse primes exist on the same pair at all heights on G=2, in every actual reduced presentation. This removes H≤rad(XYH)^5 on this branch. If the even label is at least five the pair can include the even term. Its forward witness supplies the retained prime for the chosen designation.

**What this argument left unresolved**

A reciprocal pair does not yet force an actual prime divisor of the chosen base w into its forbidden set. The reverse prime has no prescribed Frobenius or residue modulo p and may equal f. The all-height reciprocal-pair question for G=1 remains open outside the previously established ranges. The witnesses alone exclude no primitive Beal equality.

**Sources cited in the record** · [S609](../sources/s601.md#s609) [S614](../sources/s601.md#s614)

[Catalogue entry](../../research/catalogue/part-03.md#reciprocal-witnesses-on-the-square-branch-at-every-height) · [Related note](../../proofs/ReciprocalWitnesses.md) · [Lean (supporting steps)](../../lean/SquareBranchWitnesses.lean) · [Computation (supporting steps)](../../scripts/verify_common_multiplicity.py) · [Source record (JSON)](../records/reciprocal-witnesses-on-the-square-branch-at-every-height.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#all-heights-on-the-square-branch) — Covers every height, both orders of the halves, every surviving choice of the three original labels and D=1,2,3,6. Selects an actual forward prime at least five distinct from the designated label with a reverse witness on that same pair. Only the earlier removal of D=1 at least height uses minimality.
- **Lean · support** · [SquareBranchWitnesses.lean](../../lean/SquareBranchWitnesses.lean) `Beal.SquareBranchWitnesses.choose_coprime_partner` — For actual integer multiplicities on two coprime companions, selects a forward witness away from p together with the correct reverse witness. The other three declarations check the depth-five parameter reduction, the signed unit-cube residues modulo nine and both D=6 coefficient identities. The modular exclusions and their applications are written proofs.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/paper33.pdf#page=2>) — Theorem 1.5 rules out the signed xᵗ+3^γ yᵗ=2z³ here for every prime t≥5. The full γ is zero or at least three, |xy|&gt;1, and the right side is even.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/BS.pdf#page=2>) — At D=6 and dyadic depth five, Theorem 1.1 applies at square coefficient six when three lies on the even half. Theorem 1.2 applies at square coefficient three and dyadic coefficient eight when three lies on the odd half. Both odd labels are at least seven, and an odd divisor of the nonunit original root gives nonintegral j at index seven by Corollary 2.2.
- **Written argument · support** · [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#what-the-two-halves-detect) — At v₂(E)≥6 no prime t≥5 divides both outside-six multiplicity gcds of E and either odd square, even when t divides a term. The result uses one primitive signed sum of the halves per odd root.
- **Computation · support** · [verify_common_multiplicity.py](../../scripts/verify_common_multiplicity.py) — Checks the universal invariant identities by interpolation and genus zero for the four modular curves used at deep dyadic places. The level-lowering and signed Diophantine theorems are separate inputs.
  - The dyadic Frey model with a=4h−1, b=16t, and the four levels 1,2,3,6.
- **Written argument · support** · [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#proof-for-the-two-values-of-the-total-gcd) — At every height G=2 guarantees two terms with joint multiplicity gcd two outside 2 and 3. The witness for a prime label may equal the label.
- **Written argument · support** · [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#two-ranges-with-a-reciprocal-pair) — Both required witnesses occur on the same pair if G=2 and H≤R⁵. Without the G=2 assumption the established range is H≤R³.
- **Written argument · support** · [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#which-term-supplies-each-witness) — Gives the unrestricted test on an ordered pair and the selection rule involving an eligible label whose witness set outside six is not the singleton containing that label.
- **Written argument · support** · [TwiceSquareHalfPowers.md](../../proofs/TwiceSquareHalfPowers.md#the-two-square-targets) — For D=2 each coprime half contains an odd prime at every height. If eight divides the even half, the larger odd-root label has two odd witnesses on the even term. One witness can be 3, and an individual witness can equal the label.

Recorded checks from the repository root

```sh
lake env lean lean/SquareBranchWitnesses.lean
python3 -I -B scripts/verify_common_multiplicity.py
```

</details>

**Uses**

- [When does a height-to-radical bound force reciprocal witnesses on one pair with the forward witness away from its label?](witness.md#reciprocal-witnesses-at-bounded-radical-quality)
- [Do the two coprime halves of the odd square roots force a pair of terms with multiplicity gcd at most two?](remainders.md#pair-detection-from-the-two-odd-squares)
- [Can a sixth power, a repeated reduced label, or the label set {3,5,7} occur on the square branch at any height?](squares.md#possible-prime-labels-on-the-square-branch)
- [Which odd prime multiplicities must occur in each half when the squarefree part of the product is two?](squares.md#odd-prime-multiplicities-on-both-twice-square-halves)

**Extends**

- [Can two terms detect each other’s exponents with a witness away from its prime label?](witness.md#off-diagonal-witness-on-a-mutually-detecting-pair)

**See also**

- [Do the two odd powers force a smaller equality when the squarefree part of the product is two?](squares.md#descent-from-the-two-odd-powers-at-squarefree-part-two)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="reciprocal-witnesses-v2-ge-5"></a>

### Are all 52 residual reciprocal-witness equations A^p+p^i B^p=2^j 3^k C^p (p∈{5,7}, 1≤i,j&lt;p, k≡2j mod p, gcd(A, p^i B, 2^j 3^k C)=1) with v₂(2^j 3^k C^p)≥5 impossible unconditionally, yielding all-height off-diagonal reciprocal witnesses whenever H≤R⁵?

- **Setting** · Theorem A: p∈{5,7}, i,j∈{1,...,p-1}, k∈{1,...,p-1} with k≡2j mod p (52 triples), and integers A,B,C with ABC≠0, gcd(A,p^i B,2^j 3^k C)=1, and v₂(2^j 3^k C^p)=j+p v₂(C)≥5. Corollary B: positive coprime nonunit powers X+Y=H with each reduced label 4 or an odd prime and H≤rad(XYH)⁵.
- **Input** · Wiles (1995, Main Thm &amp; Thm. 2.14) and Taylor–Wiles (1995) supply semistable modularity and level lowering including p∥N for ordinary modular odd irreducible representations at p&gt;3; Mazur (1978) &amp; Kenku (1982) exclude rational cyclic isogenies of degrees 20 and 28; Serre (1972, Prop. 15), Shimura (1971, Props. 1.40, 1.43, Thm. 2.24), Diamond–Shurman (2005, Thm. 5.8.3), Silverman (GTM 151, Ch. V Thm. 5.3), and Kraus–Oesterlé (1992, Prop. 2) supply GL₂(𝔽&#95;p) image, S₂(Γ₀(N)) dimension/decompositions, and multiplicative Tate Weil-pairing signs. [annals.math.princeton.edu](<https://annals.math.princeton.edu/1995/141-3/p01>)
- **Input** · Corollary B additionally stacks the reduction from H≤R⁵ failure to one of the 52 equations with v₂≥t≥5 established in ReciprocalWitnesses.md (and its repository prerequisites, including Sikora arXiv:2410.21552). [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md)

**Conclusion under these assumptions**

Unconditionally (Theorem A), no integers A,B,C with ABC≠0 and gcd(A,p^i B,2^j 3^k C)=1 satisfy A^p+p^i B^p=2^j 3^k C^p with v₂(2^j 3^k C^p)≥5 across all 52 triples (p∈{5,7}, 1≤i,j&lt;p, k≡2j mod p); the dyadic bound v₂≥5 is sharp because (-1)^7+7²·1^7=2⁴·3·1^7 (v₂=4) and (-1)^5+5²·1^5=2³·3·1^5 (v₂=3) exist. Stacking onto ReciprocalWitnesses.md (Corollary B), whenever X+Y=H is a primitive positive equality of nonunit powers with H≤R⁵, distinct terms U,V carry reduced labels p,e (p≥5 prime) and primes ℓ|V, q|U (ℓ,q≥5, ℓ≠p) with p∤v&#95;ℓ(V) and e∤v&#95;q(U) (removing the G=2 and H≤R³ caveats of reciprocal-witnesses-at-bounded-radical-quality).

**Argument**

For v₂(2^j 3^k C^p)≥5, the Frey curve E: y²=x(x-a)(x+b) (a=σA^p≡-1 mod 4, b=-σ 2^j 3^k C^p, c=σp^i B^p) is everywhere semistable with multiplicative reduction at 2, 3, p (conductor N(E)=rad(abc)). Rational 4-isogeny on E/&lt;P₁&gt; plus Mazur–Kenku (excluding degrees 4p∈{20,28}) and Serre Prop. 15 prove ρ̄&#95;{E,p}(G&#95;ℚ)=GL₂(𝔽&#95;p). Wiles modularity and Wiles Theorem 2.14 lower level to a unique 1-dimensional rational newform space S₂^{new}(Γ₀(N)) for N∈{15,30,21,42} (Shimura genus 1, no oldforms in levels 15,21 or in prime-to-3/2 quotients matching p∥N / p∤N), giving E&#91;p&#93;≅F&#95;N&#91;p&#93; for N∈{15 (p=5,j=4), 30 (p=5,j∈{1,2,3}), 21 (p=7,j=4), 42 (p=7,j≠4)}. Kraus–Oesterlé tame Weil-pairing determinant comparisons at ℓ=2 and ℓ=3 eliminate j=4 (10 cases) directly via d(φ), j≠4 for p=7 (26 cases: 3j/(2(j-4)) fails legendre=-1 mod 7, plus j=6 multiplier test), and for p=5, j∈{1,2,3} rule out j∈{1,3} via Δ/a&#95;43 mod 43 (12 cases), j=2, i∈{2,4} via mod-11 solubility, j=2, i=3 via Kraus trace at q=11 (a₁₁(F₃₀)=0 vs ±4 mod 5), and j=2, i=1 via Kraus trace at q=61 (a₆₁(F₃₀)=-10≡0 vs ±6,±2 mod 5).

**Why it mattered in the search**

Eliminates the entire 52-equation residual family left at finiteness in reciprocal-witnesses-at-bounded-radical-quality (without ineffective Thue–Siegel–Roth or Darmon–Granville bounds whenever v₂≥5, which holds automatically via v₂≥t≥5 on the H≤R⁵ residual branch), completing off-diagonal reciprocal witnesses across the full H≤R⁵ range.

**What this argument left unresolved**

Equations in the 52-parameter family with v₂(2^j 3^k C^p)≤4 (where (-1)^5+5²·1^5=2³·3 and (-1)^7+7²·1^7=2⁴·3 are actual solutions) and the regime H&gt;R⁵ (where forced-divisor / height-bound reductions require sharper radical bounds) remain open; Corollary B also inherits the bounded search and small-exponent prerequisites of ReciprocalWitnesses.md.

**Sources cited in the record** · [S005](../sources/s001.md#s005) [S254](../sources/s226.md#s254)

[Catalogue entry](../../research/catalogue/part-01.md#elimination-of-all-52-reciprocal-witness-equations-at-dyadic-depth-at-least-5) · [Related note](../../proofs/ReciprocalWitnessesV2.md) · [Lean (supporting steps)](../../lean/ReciprocalWitnessesV2.lean) · [Computation (supporting steps)](../../scripts/verify_reciprocal_witnesses_v2.py) · [Source record (JSON)](../records/reciprocal-witnesses-v2-ge-5.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ReciprocalWitnessesV2.md](../../proofs/ReciprocalWitnessesV2.md) — Complete unconditional proof of Theorem A (all 52 equations with v₂≥5) and Corollary B (H≤R⁵ off-diagonal reciprocal witnesses).
- **Computation · support** · [verify_reciprocal_witnesses_v2.py](../../scripts/verify_reciprocal_witnesses_v2.py) — All 8 check suites pass with zero anomalies.
  - Pure-stdlib zero-float verification of all 52 triples (10+26+12+4 partition), Frey minimal models, Shimura genera of Γ₀(M) for M|210, curves F₁₅, F₃₀, F₂₁, F₄₂, all tame Weil-pairing Legendre evaluations, exhaustive mod-43 and mod-11/mod-61 point counts, and sharpness/Diophantine controls.
- **Lean · support** · [ReciprocalWitnessesV2.lean](../../lean/ReciprocalWitnessesV2.lean) `Beal.ReciprocalWitnessesV2.all52_partition_exhaustive` — Formally certifies count&#95;all52, nonzero&#95;k&#95;all52, target&#95;curves&#95;minimal&#95;and&#95;semistable, target&#95;curve&#95;traces, case1&#95;eliminated, case2&#95;multiplier&#95;eliminated, case3&#95;mod43&#95;eliminated, case4&#95;mod11&#95;mod61&#95;eliminated, and all52&#95;partition&#95;exhaustive with zero sorry and standard axioms only.
- **Reference** · [annals.math.princeton.edu](<https://annals.math.princeton.edu/1995/141-3/p01>) — Wiles (Ann. of Math. 141, 1995), Main Theorem and Theorem 2.14 (semistable modularity and level lowering including p∥N).
- **Reference** · [doi.org](<https://doi.org/10.1007/BF01444643>) — Kraus–Oesterlé (Math. Ann. 293, 1992), Proposition 2 (multiplicative Tate Weil-pairing determinant condition).

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_reciprocal_witnesses_v2.py
lake env lean lean/ReciprocalWitnessesV2.lean
```

</details>

**Extends**

- [When does a height-to-radical bound force reciprocal witnesses on one pair with the forward witness away from its label?](witness.md#reciprocal-witnesses-at-bounded-radical-quality)

**See also**

- [Which of the 52 compressed reciprocal-witness equations force a prime onto the designated base by reduction at one prime?](witness.md#forced-divisors-on-the-reciprocal-witness-equations)

<a name="radical-below-two-thirds"></a>

### Does one radical bound with exponent below two thirds cover every reduced signature?

- **Setting** · Let A^r+B^s=C^u=H be a positive primitive Beal equality, with each exponent either 4 or an odd prime. Set R=rad(ABC) and allow every ordering of the exponents, with unrestricted base primes and multiplicities.
- **Input** · The established reciprocal-exponent bound gives R&lt;H^(71/105) on this domain. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)

**Unproved target**

There is an explicit absolute delta&gt;0 such that R&lt;H^(2/3-delta) for every primitive Beal counterexample.

**Route considered**

Use R&lt;H^(1/r+1/s+1/u) to classify the reduced exponent triples near the threshold, including unbounded families. Match each exceptional family to the precise signed equations and hypotheses in primary sources. Give the margin on the covered complement and identify any stronger bound that depends on a recent preprint.

**Why it mattered in the search**

Such a margin, combined with an independently proved upper estimate H≤K R^(3/2) for an effective absolute K, would give H^(3 delta/2)&lt;K and a finite range to check. The uniform height estimate is open.

**What this argument left unresolved**

The established sources leave (3,5,7), (3,4,11), and (3,3,q) for primes q&gt;10^9 congruent to 1 modulo 3 outside the four Chen–Siksek lists. A radical improvement on those cases or verified exclusions of them would complete this step. Even a uniform 1/156 margin still needs an independent effective height estimate and the remaining finite check.

**Possible sources in related files** · [S020](../sources/s001.md#s020) [S101](../sources/s076.md#s101) [S103](../sources/s076.md#s103) [S125](../sources/s076.md#s125) [S152](../sources/s151.md#s152) [S155](../sources/s151.md#s155) [S208](../sources/s151.md#s208) [S211](../sources/s151.md#s211) [S218](../sources/s151.md#s218) [S226](../sources/s226.md#s226) [S235](../sources/s226.md#s235) [S270](../sources/s226.md#s270) [S302](../sources/s301.md#s302) [S316](../sources/s301.md#s316) [S325](../sources/s301.md#s325) [S336](../sources/s301.md#s336) [S339](../sources/s301.md#s339) [S341](../sources/s301.md#s341) [S348](../sources/s301.md#s348) [S597](../sources/s526.md#s597) [S603](../sources/s601.md#s603) [S613](../sources/s601.md#s613) [S620](../sources/s601.md#s620) [S621](../sources/s601.md#s621) [S645](../sources/s601.md#s645) [S661](../sources/s601.md#s661) [S722](../sources/s676.md#s722) [S789](../sources/s751.md#s789)

[Read the note](../../proofs/ReciprocalRadical.md#what-the-newer-inputs-would-change) · [Source record (JSON)](../records/radical-below-two-thirds.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice) — The elementary radical comparison and the established exclusions give the starting exponent 71/105.
- **Written argument · support** · [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition) — The unconditional margin 1/156 holds off (3,5,7), (3,4,11), and the remaining prime labels with two cubes. The narrower theorem has record reciprocal-radical-partition.
- **Written argument · support** · [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#what-the-newer-inputs-would-change) — Implications of the specific signed preprint conclusions, the published GRH alternative at 11, and the extra class-number assumptions for the stronger margin. Their new external proofs are not certified by the signature check.

</details>

**Uses**

- [Which unconditional height and radical restrictions apply to every primitive counterexample?](strategy.md#height-and-radical)

**See also**

- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](strategy.md#height-bound-for-three-exact-powers)

<a name="reciprocal-radical-partition"></a>

### Which reduced signatures can escape the radical margin 1/156?

- **Setting** · Take a primitive positive A^r+B^s=C^u=H with each label 4 or an odd prime. Let R=rad(ABC). There are no restrictions on primes, multiplicities, orderings, or height.
- **Input** · Use the established signed small-signature exclusions and Chen–Siksek's Theorems 1–2 and Freitas's Theorem 3 for a sum of two cubes. [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition)

**Conclusion under these assumptions**

Either R^156&lt;H^103, or the sorted labels are (3,5,7), (3,4,11), or (3,3,q) with q prime above 10^9, congruent to 1 modulo 3 and outside Chen–Siksek's four lists. Among the complementary labels left by the established inputs the maximum reciprocal sum is 103/156 at (3,4,13).

**Argument**

Bound the unbounded largest label symbolically, partition the remaining sorted labels, and check the signed hypotheses of each small-signature result. Use R≤ABC&lt;H^(1/r+1/s+1/u) for the actual equality.

**Why it mattered in the search**

This gives a uniform radical bound below two thirds on the complement. There an independent bound H≤K R^(3/2) with effective uniform K would leave only H&lt;K^104. This classification excludes no previously open signature.

**What this argument left unresolved**

The three exceptional sets prevent this reciprocal-sum argument from giving the asserted margin globally. The preprint-dependent conclusions and any stronger GRH-dependent margin are separate from the proved claim. An independent height upper bound remains necessary even on the complement.

**Possible sources in related files** · [S125](../sources/s076.md#s125) [S152](../sources/s151.md#s152) [S211](../sources/s151.md#s211) [S218](../sources/s151.md#s218) [S226](../sources/s226.md#s226) [S270](../sources/s226.md#s270) [S316](../sources/s301.md#s316) [S325](../sources/s301.md#s325) [S336](../sources/s301.md#s336) [S339](../sources/s301.md#s339) [S341](../sources/s301.md#s341) [S597](../sources/s526.md#s597) [S603](../sources/s601.md#s603) [S613](../sources/s601.md#s613) [S645](../sources/s601.md#s645) [S789](../sources/s751.md#s789)

[Read the note](../../proofs/ReciprocalRadical.md#the-partition) · [Lean (supporting steps)](../../lean/Beal.lean) · [Computation (supporting steps)](../../scripts/verify_reciprocal_radical.py) · [Source record (JSON)](../records/reciprocal-radical-partition.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition) — All reduced labels, signatures with fourth powers in each possible position, signed conversions, unit bases, and the explicit two-cube prime filters.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.reduced_reciprocal_partition` — For all sorted reduced labels, the reciprocal sum is at most 103/156 or there are two cubes or one of eight explicit triples. The existing Beal.radical&#95;pow&#95;lt&#95;of&#95;exponent&#95;sum proves the radical comparison for positive powers.
- **Computation · support** · [verify_reciprocal_radical.py](../../scripts/verify_reciprocal_radical.py) — Exact extremizers and margins, nonsquare checks, first prime label passing the published uniform tests and common period, and height cutoff powers. The external arithmetic theorems are inputs.
  - Reduced labels below 29, exact boundary triples for the monotone tails, the five nonzero absolute square-coordinates at exponent 7, the stated residue lists and all integers 10^9&lt;q≤1000000009.

Recorded checks from the repository root

```sh
ssh len 'cd /opt/lean/physlib && /opt/lean/bin/lake env /opt/lean/bin/lean -j1 --stdin' < lean/Beal.lean
python3 -B scripts/verify_reciprocal_radical.py
```

</details>

**Extends**

- [Which unconditional height and radical restrictions apply to every primitive counterexample?](strategy.md#height-and-radical)

**See also**

- [Does one radical bound with exponent below two thirds cover every reduced signature?](witness.md#radical-below-two-thirds)

<a name="all-three-exponents-after-total-witness-failure"></a>

### Does failure of every retained-prime test bound an exponent on all three terms?

- **Setting** · Consider every primitive positive integer equality X+Y=H in three nonunit powers, with actual reduced labels 4 or odd primes on each complete term. Put T=XYH, D=sf(T), d=D&#95;odd, P=P(D) with P(1)=1, Q=∏&#95;{ℓ|d}(ℓ+1), g=1+4(d−1)Q, h&#95;D=1+4(8d−3)Q, M(D)=max(163,(4P)^g), B(D)=max(163,(4P)^{h&#95;D}), and B&#95;3(D)=max(B(D),(4M(D))^g)=(4M(D))^g.
- **Additional condition** · Assume total witness failure: for every actual prime label p≥5 on any term, every odd prime ℓ≠p dividing T satisfies p|v&#95;ℓ(T) (the prime 3 participates).
- **Input** · Total witness failure excludes D∈{1,2} by OddSquareWitnesses.md, so d≥3, P≥3, and at least one odd term U is nonsquare. [TotalWitnessFailure.md](../../proofs/TotalWitnessFailure.md)
- **Input** · If a fourth power and a second square occur on distinct terms of a primitive Beal equality, the third term must be an even cube. [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md)

**Conclusion under these assumptions**

Under total witness failure: (1) every actual reduced label on the even term E is at most max(4,⌊(P−1)/2⌋); (2) every actual reduced label on every nonsquare odd term is at most B(D); (3) all three whole terms admit actual reduced labels at most (4M(D))^g; and (4) whenever no prime p≥5 labels two distinct whole terms, every actual reduced label on all three terms is at most (4M(D))^g. Even with shared labels, an extra label q&gt;(4M(D))^g can occur only on a square odd term S (with 3∤S) that already admits a bounded shared prime label ≤B(D). Hence each fixed D admits only finitely many bounded reduced Beal signatures (r₁,r₂,r₃)≤(4M(D))^g under total failure.

**Argument**

For any prime label r≥5 on E, coprimality and failure force one odd term to share r, so Fermat's Last Theorem plus SharedPrimeGauss.md give r≤⌊(P−1)/2⌋. Every label on any nonsquare odd term U is at most B(D) by TotalWitnessFailure.md and DisjointWitnessFailure.md. For the remaining odd term S when S is a square with all labels unshared primes q≥5: if U has a prime label p≥5, then p≤M(D) and p|S, so designating S at q with weighted companion E removes p from level dividing 32d² and bounds q≤(4p)^g≤(4M(D))^g; if U=A³ is an odd cube, FourthPowerAndSquare.md forces E=B³ to be an even cube, Chen–Siksek Proposition 2.1(iii) forces 3|S for q&gt;163, and removing t=3 bounds q≤12^g≤M(D).

**Why it mattered in the search**

Strengthens the two-term bound on total witness failure to all three terms, closes the both-odd-large-labels gap in the disjoint branch, and produces a finite explicit list of unit-coefficient Darmon–Granville signatures per fixed D without projecting away the third exponent.

**What this argument left unresolved**

At fixed D, Darmon–Granville Theorem 2 on the bounded signatures (r₁,r₂,r₃)≤(4M(D))^g still yields no effective height cutoff or exclusion of isolated equalities, D may vary, and the complementary retained-prime branch still needs a forbidden divisor forced onto the designated base.

**Sources cited in the record** · [S645](../sources/s601.md#s645)

[Catalogue entry](../../research/catalogue/part-05.md#all-three-exponents-after-failure-at-every-label) · [Related note](../../proofs/AllThreeTotalFailure.md) · [Lean (supporting steps)](../../lean/AllThreeTotalFailure.lean) · [Source record (JSON)](../records/all-three-exponents-after-total-witness-failure.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [AllThreeTotalFailure.md](../../proofs/AllThreeTotalFailure.md) — Proves the elementary even-term bound, the all-labels bound on nonsquare odd terms, the third-term bound across both subcases (including Chen–Siksek Proposition 2.1(iii) and FourthPowerAndSquare.md), the all-labels disjoint corollary, the characterization of the sole doubly-shared square-S exception, and the bound comparisons h&#95;D≤g² and B(D)≤(4M(D))^g.
- **Lean · support** · [AllThreeTotalFailure.lean](../../lean/AllThreeTotalFailure.lean) `Beal.AllThreeTotalFailure.even_label_forces_shared_odd` — Formally proves even&#95;label&#95;forces&#95;shared&#95;odd, not&#95;dvd&#95;totient&#95;32&#95;level, shared&#95;genus&#95;le&#95;disjoint&#95;genus&#95;sq (h&#95;D≤g² and 33≤g for d≥3, Q≥4), two&#95;cube&#95;trace&#95;bound&#95;le&#95;M, and unified&#95;bound&#95;le&#95;three&#95;term&#95;bound with standard axioms only.
- **Written argument · support** · [TotalWitnessFailure.md](../../proofs/TotalWitnessFailure.md) — Supplies the unified shared-plus-disjoint two-term theorem, impossibility of D∈{1,2}, and the shared odd-W and even-W bounds.
- **Written argument · support** · [DisjointWitnessFailure.md](../../proofs/DisjointWitnessFailure.md) — Supplies the nonsquare odd-term bound M(D) and level-32d² comparison in the unshared case.
- **Written argument · support** · [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md) — Excludes a fourth power on E opposite a square S and an odd cube U at every height.
- **Reference** · [samirsiksek.github.io](<https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3>) — Chen–Siksek Theorem 2 and Proposition 2.1(iii) force 3|S in A³+(±B)³=(C₀²)^q with B even and prime q≥17.

Recorded checks from the repository root

```sh
lake env lean lean/AllThreeTotalFailure.lean
```

</details>

**Uses**

- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)
- [Does failure of every retained-prime test bound two exponents when no large exponent is shared?](witness.md#two-bounded-exponents-after-disjoint-witness-failure)
- [Which shared-label placements force an odd-multiplicity cofactor prime on the third term?](congruences.md#odd-multiplicity-divisor-at-a-shared-prime-exponent)
- [When does a prime on a power input bound an actual label in terms of the squarefree part?](squares.md#bounded-label-from-an-omitted-square-target-input-prime)
- [Do two odd square terms force reciprocal prime witnesses at every height?](squares.md#reciprocal-witnesses-with-two-odd-square-terms)

**Extends**

- [Does every primitive equality supply a retained prime or two bounded exponents?](witness.md#two-bounded-exponents-after-total-witness-failure)
- [When both odd terms carry a prime label at least five, does disjoint witness failure bound every label on them?](witness.md#both-odd-term-exponents-after-disjoint-witness-failure)

**See also**

- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="both-odd-term-exponents-after-disjoint-witness-failure"></a>

### When both odd terms carry a prime label at least five, does disjoint witness failure bound every label on them?

- **Setting** · Any primitive positive equality in three nonunit powers at any height. D=sf(XYH), d is its odd part, P is its largest prime factor with P(1)=1, g is the genus of X₀(32d²), and M=max(163,(4P)^g). Allow all actual reduced labels and all supports.
- **Additional condition** · No prime exponent at least five is shared by distinct whole terms. For every such actual label p, p divides every multiplicity at an odd prime other than p in XYH.
- **Additional condition** · Each odd term admits at least one prime label at least five. Other labels on those terms may also occur.
- **Input** · Total failure supplies a nonsquare odd term, every label on which is at most M. Every label p at least five there divides the opposite odd term. [DisjointWitnessFailure.md](../../proofs/DisjointWitnessFailure.md#a-removed-prime-on-the-designated-odd-term)

**Conclusion under these assumptions**

Every actual reduced label on either odd term is at most (4M)^g. Each prime label q&gt;max(163,P) on the other odd term is bounded pointwise by (4p)^g for every eligible p on the nonsquare odd term.

**Argument**

Choose a bounded actual label p≥5 on the nonsquare odd term. The opposite odd q-power has p on its base, now at depth divisible by q. Weight the even term at q, so the level divides 32d² and omits this input prime p. Apply the removed-prime norm bound a second time on the same equality.

**Why it mattered in the search**

In the residual configuration where the exceptional characteristics have even depths and both odd labels are large, both odd-term exponents are effectively bounded at fixed D. The two comparisons may use different newforms.

**What this argument left unresolved**

This strengthens the exponent bound in the stated residual system. The fixed-D height projection is qualitative. Neither comparison forces a classical forbidden divisor or excludes a primitive equality.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S332](../sources/s301.md#s332) [S688](../sources/s676.md#s688) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-03.md#two-bounded-exponents-after-failure-at-every-disjoint-label) · [Related note](../../proofs/DisjointWitnessFailure.md) · [Lean (supporting steps)](../../lean/DisjointWitnessFailure.lean) · [Source record (JSON)](../records/both-odd-term-exponents-after-disjoint-witness-failure.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [DisjointWitnessFailure.md](../../proofs/DisjointWitnessFailure.md#bounding-both-odd-labels-on-the-residual-system) — Bounds every eligible q on the second odd term using the first bounded p as an actual removed prime. Treats p≤max(163,P), any size of v&#95;p and arbitrary signs. Small labels are already bounded.
- **Lean · support** · [DisjointWitnessFailure.lean](../../lean/DisjointWitnessFailure.lean) `Beal.DisjointWitnessFailure.characteristic_on_opposite_root` — At a failing p the unshared odd q-power has p on its actual base, with multiplicity indivisible by p and divisible by q. The modular trace deduction at q is written.

Recorded checks from the repository root

```sh
lake env lean lean/DisjointWitnessFailure.lean
```

</details>

**Uses**

- [When does a prime on a power input bound an actual label in terms of the squarefree part?](squares.md#bounded-label-from-an-omitted-square-target-input-prime)

**Extends**

- [Does failure of every retained-prime test bound two exponents when no large exponent is shared?](witness.md#two-bounded-exponents-after-disjoint-witness-failure)

<a name="two-bounded-exponents-after-disjoint-witness-failure"></a>

### Does failure of every retained-prime test bound two exponents when no large exponent is shared?

- **Setting** · Let X+Y=H be any primitive positive equality in three nonunit powers. Write V=XYH, D=sf(V), and E for the even term. Use every actual reduced label on each complete term, either 4 or an odd prime. Height, ordering, squarefree part and prime supports are unrestricted.
- **Additional condition** · No prime p≥5 is an exponent of two distinct complete terms. For every actual prime label p≥5 and every odd prime ℓ≠p, the depth vℓ(V) is divisible by p. The prime 3 participates in this test. A reverse witness is not required.
- **Input** · Two whole odd squares supply a retained odd prime at every height with all squarefree parts allowed, as well as a reverse witness on the same pair. A total failure therefore has a nonsquare odd term. [OddSquareWitnesses.md](../../proofs/OddSquareWitnesses.md)
- **Input** · Given two bounded labels on different terms, fixing D yields finitely many primitive heights by the fixed-signature argument with the third square class. [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-radical-range-for-two-bounded-labels)

**Conclusion under these assumptions**

Two distinct whole terms admit reduced labels at most M(D)=max(163,(4P)^g), where P is the largest prime divisor of D, P(1)=1, d is its odd part, and g=1+4(d−1) times the product of (t+1) over primes t dividing d. Indeed the even term has only labels 3 or 4, and every label of each nonsquare odd term is bounded by M(D).

**Argument**

Failure at p forces the opposite odd term S to contain p, since otherwise S would share the label. The entire odd part of E is a pth power. For p&gt;max(163,P), put S=Cv² on the square side and weight E, obtaining good reduction at p and level 2^ν C² dividing 32d². The two-odd-square theorem supplies a nonsquare odd input U in total failure. Its odd prime of odd depth t divides D and is removed at p because the designated input is a genuine pth power. The nonzero trace norm at that same t bounds p by (4t)^g. Keep that label and the small even label for the fixed-D height projection.

**Why it mattered in the search**

Proves the disjoint-label disjunction at all heights, including a globally least equality. At fixed D there are only finitely many heights where all retained-prime tests fail, by the proper hyperbolic projection after two exponents are bounded.

**What this argument left unresolved**

The fixed-D finiteness argument supplies no effective height ceiling or exclusion of isolated heights. D may vary. The shared-prime-exponent branch retains its prior scope, and the complementary retained-prime branch still needs a forbidden prime divisor on the same designated base.

**Possible sources in related files** · [S089](../sources/s076.md#s089) [S099](../sources/s076.md#s099) [S137](../sources/s076.md#s137) [S157](../sources/s151.md#s157) [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S273](../sources/s226.md#s273) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S316](../sources/s301.md#s316) [S317](../sources/s301.md#s317) [S331](../sources/s301.md#s331) [S332](../sources/s301.md#s332) [S453](../sources/s451.md#s453) [S457](../sources/s451.md#s457) [S459](../sources/s451.md#s459) [S466](../sources/s451.md#s466) [S484](../sources/s451.md#s484) [S538](../sources/s526.md#s538) [S539](../sources/s526.md#s539) [S590](../sources/s526.md#s590) [S595](../sources/s526.md#s595) [S608](../sources/s601.md#s608) [S610](../sources/s601.md#s610) [S618](../sources/s601.md#s618) [S688](../sources/s676.md#s688) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S764](../sources/s751.md#s764) [S767](../sources/s751.md#s767) [S768](../sources/s751.md#s768) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S818](../sources/s751.md#s818) [S828](../sources/s826.md#s828) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-03.md#two-bounded-exponents-after-failure-at-every-disjoint-label) · [Related note](../../proofs/DisjointWitnessFailure.md) · [Lean (supporting steps)](../../lean/DisjointWitnessFailure.lean) · [Computation (supporting steps)](../../scripts/verify_square_target_levels.py) · [Source record (JSON)](../records/two-bounded-exponents-after-disjoint-witness-failure.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [DisjointWitnessFailure.md](../../proofs/DisjointWitnessFailure.md) — Gives the explicit D-only function, covers all actual labels, parities, sign placements, exceptional characteristic depths and dyadic levels, and proves fixed-D finiteness. A characteristic of odd depth already divides D. For the large characteristics of even depth the actual bounded prime comes from the nonsquare marked input.
- **Lean · support** · [DisjointWitnessFailure.lean](../../lean/DisjointWitnessFailure.lean) `Beal.DisjointWitnessFailure.characteristic_on_odd_companion` — The file proves inheritance of full prime depths by a coprime factor, the location and indivisible depth of p on an unshared odd companion, the recovered dyadic coefficient, and the odd-depth, p-divisible prime on a nonsquare actual input. The level, trace norm and height finiteness are written proofs.
- **Written argument · support** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#a-bounded-label-from-a-removed-prime) — At an odd removed input prime the norm of ±(t+1)−a&#95;t is nonzero and divisible by the residual characteristic. The sum supplies the removal here even if t divides the common level bound. The odd square target sharpens the dyadic upper exponent to five.
- **Computation · support** · [verify_square_target_levels.py](../../scripts/verify_square_target_levels.py) — Replays model and conductor arithmetic for the local input theorem. Its D=2 controls lack two whole powers and do not test the present disjunction.
  - The existing exact checks of both input roles at 167, a square-side root there, and dyadic input depths 3, 4, 5, 6, 7, 167, 173.
- **Computation · support** · [verify_common_multiplicity.py](../../scripts/verify_common_multiplicity.py) — Checks local indices 48,12,30, cusp counts 8,4,6 and the absence of elliptic fixed points at 32. These give genus 1345 at d=15. The written genus formula covers arbitrary odd squarefree d.
  - The projective-line actions at 32, 9 and 25, the coprime components of 32 times 15 squared.
- **Written argument · support** · [OddSquareWitnesses.md](../../proofs/OddSquareWitnesses.md) — Finishes the retained-prime alternative whenever both odd terms are squares, at every height, including unrestricted squarefree part and disjoint actual labels.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#can-the-two-companion-powers-force-a-forbidden-divisor) — The classical forbidden-divisor comparison applies to any actual prime label at least five as soon as a different odd prime of indivisible depth exists. It does not assume a reverse witness.
- **Written argument · support** · [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) — Tracks the unique prime of indivisible odd depth at a failing label and the dyadic and characteristic-prime restrictions across a presentation. The Wieferich congruence alone yields no bound.
- **Written argument · support** · [CompanionExponentDivisors.md](../../proofs/CompanionExponentDivisors.md#what-remains-at-fixed-squarefree-product) — Earlier divisibility restrictions permit exceptional unit congruences. These do not impose indivisibility at just one odd prime for each characteristic.
- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-radical-range-for-two-bounded-labels) — Proves two-label bounds in specified radical ranges and gives fixed-D finiteness once two labels on distinct terms are bounded.

Recorded checks from the repository root

```sh
lake env lean lean/DisjointWitnessFailure.lean
python3 -I -B scripts/verify_square_target_levels.py
PYTHONPATH=scripts python3 -B -c "from verify_common_multiplicity import modular_curve_data as f; print([f(n) for n in (32,9,25)])"
```

</details>

**Uses**

- [Do two odd square terms force reciprocal prime witnesses at every height?](squares.md#reciprocal-witnesses-with-two-odd-square-terms)
- [Which signed orderings give a weight-two comparison at a level supported on the squarefree part and two?](squares.md#exact-square-target-level-at-the-squarefree-part)
- [When does a prime on a power input bound an actual label in terms of the squarefree part?](squares.md#bounded-label-from-an-omitted-square-target-input-prime)

**See also**

- [Can all eligible exponents fail the prime-divisor test at once?](modular.md#simultaneous-singleton-witnesses)
- [Does the squarefree part bound two exponents when every large exponent divides another term?](support.md#two-exponents-when-every-large-label-divides-a-companion)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="two-bounded-exponents-after-total-witness-failure"></a>

### Does every primitive equality supply a retained prime or two bounded exponents?

- **Setting** · Consider every primitive positive integer equality X+Y=H in three nonunit powers. Allow all reduced labels 4 or odd primes on each complete term, including all shared labels and the choices obtained by relabelling. Put T=XYH and D=sf(T). Impose no height, radical, sign-placement or prime-support restriction.
- **Input** · If no prime p≥5 is an actual exponent on two distinct terms, then a retained odd companion prime exists for some such p, or two distinct terms admit labels at most the explicit M(D) in the disjoint-exponent theorem. [DisjointWitnessFailure.md](../../proofs/DisjointWitnessFailure.md)
- **Input** · If both odd terms are squares, there exists an eligible label p with a retained odd companion prime and a reverse witness at every height, even when labels may be reselected. [OddSquareWitnesses.md](../../proofs/OddSquareWitnesses.md)

**Conclusion under these assumptions**

Put d=sf(T)&#95;odd, P=P(D) with P(1)=1, h&#95;D=1+4(8d−3)∏&#95;{ℓ|d}(ℓ+1)=dim S&#95;2(Γ&#95;0(256d^2)), and B(D)=max(163,(4P)^{h&#95;D}). In every primitive equality above, either some actual prime label p≥5 has an odd prime ℓ≠p dividing T to multiplicity indivisible by p (necessarily on a companion, with ℓ=3 allowed), or two distinct whole terms admit actual reduced labels at most B(D), never both 4. Under total witness failure, every shared prime label p≥5 satisfies p≤B(D), the even term has only labels 3 or 4 when no prime ≥5 is shared, and only finitely many heights occur at each fixed D.

**Argument**

Handle D∈{1,2} (d=1) via OddSquareWitnesses.md, which rules out total failure whenever both odd terms are squares. When no prime ≥5 is shared, DisjointWitnessFailure.md bounds two distinct terms by M(D)≤B(D). When a prime p≥5 is shared, write W^s=a^p−b^p&gt;0 with coprime |a|,|b|&gt;1. For odd W, total failure at p plus Wiles's Fermat's Last Theorem excludes p∤W (since otherwise W^s is a pth power), so SharedPrimeGauss.md#an-odd-multiplicity-prime-on-the-third-term gives p≤(P−1)/2≤B(D). For even W=E, OddSquareWitnesses.md gives a nonsquare shared odd term U with an odd prime t|sf(U)|d, t≤P, p|v&#95;t(U). Either p≤max(163,P)≤B(D) or SquareTargetLevels.md#a-bounded-label-from-a-removed-prime applies with trivial character (p∤φ(256d^2)) and removed multiplicative prime t to give p≤(4t)^{h&#95;D}≤B(D). Extracting square classes gives reciprocal sum at most 11/12&lt;1 and fixed-D finiteness by Darmon–Granville Theorem 2.

**Why it mattered in the search**

Covers every primitive counterexample with freely varying exponents, signs, prime supports and heights. At each fixed D only finitely many heights can miss the classical retained-prime test at every eligible label, by Darmon–Granville Theorem 2 on the extracted signed equations. The retained-prime branch still needs a forbidden divisor on the designated base, and the finite failure heights at fixed D remain ineffective.

**What this argument left unresolved**

Fixed-D finiteness on the total-failure branch provides no effective height cutoff or exclusion of isolated equalities, D may vary, and the complementary retained-prime branch still needs an actual forbidden divisor forced onto the designated base.

**Possible sources in related files** · [S120](../sources/s076.md#s120) [S137](../sources/s076.md#s137) [S172](../sources/s151.md#s172) [S206](../sources/s151.md#s206) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S316](../sources/s301.md#s316) [S317](../sources/s301.md#s317) [S320](../sources/s301.md#s320) [S332](../sources/s301.md#s332) [S484](../sources/s451.md#s484) [S538](../sources/s526.md#s538) [S539](../sources/s526.md#s539) [S595](../sources/s526.md#s595) [S603](../sources/s601.md#s603) [S610](../sources/s601.md#s610) [S688](../sources/s676.md#s688) [S720](../sources/s676.md#s720) [S725](../sources/s676.md#s725) [S764](../sources/s751.md#s764) [S767](../sources/s751.md#s767) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S828](../sources/s826.md#s828)

[Catalogue entry](../../research/catalogue/part-03.md#a-retained-prime-or-two-bounded-exponents-for-every-equality) · [Related note](../../proofs/TotalWitnessFailure.md) · [Lean (supporting steps)](../../lean/TotalWitnessFailure.lean) · [Computation (supporting steps)](../../scripts/verify_common_multiplicity.py) · [Source record (JSON)](../records/two-bounded-exponents-after-total-witness-failure.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TotalWitnessFailure.md](../../proofs/TotalWitnessFailure.md) — Proves the unified disjunction with explicit B(D)=max(163,(4P)^{h&#95;D}) across disjoint and shared labels, both parities of the third term, D∈{1,2}, the genus formula dim S&#95;2(Γ&#95;0(256d^2))=h&#95;D, and qualitative fixed-D height finiteness.
- **Lean · support** · [TotalWitnessFailure.lean](../../lean/TotalWitnessFailure.lean) `Beal.TotalWitnessFailure.not_dvd_totient_level` — Formally proves odd&#95;companion&#95;char&#95;dvd&#95;of&#95;misses&#95;and&#95;not&#95;pow, odd&#95;square&#95;of&#95;no&#95;odd&#95;sqfree&#95;prime, nonsquare&#95;odd&#95;input&#95;prime, not&#95;dvd&#95;totient&#95;level (p∤φ(256d^2) when p&gt;max(2,P(d))), disjoint&#95;genus&#95;le&#95;shared&#95;genus, trace&#95;factor&#95;le&#95;four&#95;mul, unified&#95;bound&#95;dominates (comparing B(D) with (P−1)/2, M(D), (4t)^{h&#95;D}, and K(D)), and reciprocal&#95;sum&#95;le&#95;eleven&#95;twelfths.
- **Lean · support** · [DisjointWitnessFailure.lean](../../lean/DisjointWitnessFailure.lean) `Beal.TotalWitnessFailure.odd_third_cofactor_bound` — For a signed difference of two nonzero pth powers equal to an odd third power, takes FermatLastTheoremFor p and the cofactor alternative as hypotheses. Failure at p forces p into the third base with depth indivisible by p and gives 2p+1≤P. The even-third-term bound and the fixed-D finiteness theorem have written proofs.
- **Computation · support** · [verify_common_multiplicity.py](../../scripts/verify_common_multiplicity.py) — Checks local indices 384, 12, 30, cusp counts 24, 4, 6, and elliptic-point counts 0 at 256, giving genus 21 at level 256 and genus 11233 at level 256&#42;15^2 matching h&#95;{15}.
  - The projective-line actions at 256, 9 and 25, the coprime components of 256 times 15 squared.
- **Written argument · support** · [DisjointWitnessFailure.md](../../proofs/DisjointWitnessFailure.md) — Proves the alternative and fixed-D finiteness at every height if no prime ≥5 labels two whole terms, including the placement of the even small label and a bound on all labels of any nonsquare odd term under total failure.
- **Written argument · support** · [SharedPrimeGauss.md](../../proofs/SharedPrimeGauss.md#an-odd-multiplicity-prime-on-the-third-term) — For a shared prime p, an odd-multiplicity prime of order p on the third term is at least 2p+1 and divides D. Without that prime, an odd third base must avoid p.
- **Written argument · support** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#a-bounded-label-from-a-removed-prime) — Bounds a shared large prime label on both terms by a computable K(D) if either shared input contains an odd divisor at most max(163,P(D)). Allows an even square target with dyadic exponent up to eight.
- **Written argument · support** · [OddSquareWitnesses.md](../../proofs/OddSquareWitnesses.md) — Rules out total witness failure if both odd terms are squares, without restricting prime supports or exponents.
- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-radical-range-for-two-bounded-labels) — Two bounded terms at fixed D yield a finite list of proper hyperbolic equations, and hence qualitatively finitely many heights.

Recorded checks from the repository root

```sh
lake env lean lean/TotalWitnessFailure.lean
lake env lean lean/DisjointWitnessFailure.lean
PYTHONPATH=scripts python3 -B -c "from verify_common_multiplicity import modular_curve_data as f; print([f(n) for n in (256, 9, 25)])"
```

</details>

**Uses**

- [Which shared-label placements force an odd-multiplicity cofactor prime on the third term?](congruences.md#odd-multiplicity-divisor-at-a-shared-prime-exponent)
- [When does a prime on a power input bound an actual label in terms of the squarefree part?](squares.md#bounded-label-from-an-omitted-square-target-input-prime)
- [Do two odd square terms force reciprocal prime witnesses at every height?](squares.md#reciprocal-witnesses-with-two-odd-square-terms)

**Extends**

- [Does failure of every retained-prime test bound two exponents when no large exponent is shared?](witness.md#two-bounded-exponents-after-disjoint-witness-failure)

**See also**

- [Does the squarefree part bound two exponents when two terms share an odd prime exponent?](gaps.md#two-bounded-exponents-when-a-prime-label-is-shared)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="wieferich-restrictions-on-total-witness-failure"></a>

### What does verifying C(1093) and C(3511) force under total witness failure?

- **Setting** · Consider every primitive positive integer equality X+Y=H in three nonunit powers, with actual reduced labels 4 or odd primes on each complete term. Put T=XYH, D=sf(T), d=D&#95;odd, P=P(D), Q=∏&#95;{ℓ|d}(ℓ+1), g=1+4(d−1)Q, and M(D)=max(163,(4P)^g). Write E for the even term, I for the set of distinct actual prime labels ≥5, and W₂={w≥5 prime : 2^(w−1)≡1 mod w²}.
- **Additional condition** · Assume total witness failure: for every p∈I, every odd prime ℓ≠p dividing T satisfies p|v&#95;ℓ(T) (the prime 3 participates).
- **Input** · If a prime label p≥5 has T&#95;p={p} and satisfies C(p), namely p∤h⁺(ℚ(ζ&#95;p)) and p³∤num(B&#95;{2jp}) for 1≤j≤(p−3)/2, then p∤v&#95;2(E). Moreover, every non-Wieferich prime label p≥5 must label E (putting w∈W₂ on E), and if E has label 3 or 4 then every p∈I belongs to W₂. [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md#using-all-labels-on-the-same-equality)
- **Input** · No base-two Wieferich prime other than 1093 and 3511 exists below 6.7×10^{15} (Dorais–Klyve, J. Integer Seq. 14 (2011), Art. 11.9.2), and Chen–Siksek Theorem 2 excludes primitive signed x³+y³=z^q for 3≤q≤10⁹. [doi.org](<https://doi.org/10.1016/j.jalgebra.2009.03.010>)

**Conclusion under these assumptions**

Both 1093 and 3511 satisfy C(p), so under total witness failure neither can divide v&#95;2(E) or label E. Hence every prime label w≥5 on E satisfies w∈W₂&#92;{1093,3511}, forcing w&gt;6.7×10^{15} and P(D)≥2w+1&gt;1.34×10^{16}; likewise any shared prime label p≥5 forces P(D)&gt;1.34×10^{16}. For every D with P(D)≤1.34×10^{16} (and likewise whenever max I≤6.7×10^{15}): E admits only label 3 or 4, no prime ≥5 is shared, every p∈I belongs to W₂ (with p∤v&#95;2(E) for p∈{1093,3511}), every reduced label on all three terms is at most (4M(D))^g, and the two-cube subcase U=A³, E=B³, S=C₀^{2q} forces 6.7×10^{15}&lt;q≤M(D) with q∈W₂ (impossible when max I≤6.7×10^{15}). Even at P(D)&gt;1.34×10^{16}, an extra label q&gt;(4M(D))^g on the sole square-S exception requires two distinct unknown Wieferich primes r,q∈W₂ with 6.7×10^{15}&lt;r&lt;q.

**Argument**

Power-series inversion over 𝔽&#95;p shows 1093 is regular (so C(1093) holds by Kummer's criterion and Kummer's congruence) and finds {1416,1724} as the sole irregular indices of 3511. For those two indices, the Faulhaber congruence Σ&#95;{a=1}^{p−1} a^{2jp} ≡ pB&#95;{2jp} (mod p⁴) yields v&#95;{3511}(B&#95;{2j·3511})=2&lt;3, while Vandiver's real-cyclotomic-unit test at q=21067 (supported by Buhler–Crandall–Sompolski for p&lt;10⁶) shows 3511∤h⁺(ℚ(ζ&#95;{3511})), establishing C(3511). Combining C(1093), C(3511), BGMP Theorem 4.2, Dorais–Klyve, AllThreeTotalFailure.md, Darmon–Merel, and Chen–Siksek Theorem 2 yields the even-term cutoff, the structural collapse for P(D)≤1.34×10^{16} and max I≤6.7×10^{15}, and the double-Wieferich obstruction.

**Why it mattered in the search**

Uses BGMP's cyclotomic criterion and Dorais–Klyve's Wieferich bound to collapse total witness failure below P(D)=1.34×10^{16} completely onto the disjoint all-Wieferich branch, removing the shared-label level-256d² genus h&#95;D and the square-S extra-label exception below that cutoff and requiring two unknown Wieferich primes &gt;6.7×10^{15} for any extra-label survival above it.

**What this argument left unresolved**

Unshared odd-term labels p∈{1093,3511} with p∤v&#95;2(E) and even label 3 or 4 remain open under total witness failure even at small D (e.g. D∈{3,6}). Making the fixed-D Darmon–Granville height ceiling effective, allowing D to vary, and forcing a forbidden prime divisor on the complementary retained-prime branch also remain open.

**Sources cited in the record** · [S270](../sources/s226.md#s270) [S273](../sources/s226.md#s273) [S322](../sources/s301.md#s322)

[Catalogue entry](../../research/catalogue/part-05.md#wieferich-restrictions-on-total-witness-failure) · [Related note](../../proofs/WieferichTotalFailure.md) · [Lean (supporting steps)](../../lean/WieferichTotalFailure.lean) · [Computation (supporting steps)](../../scripts/verify_wieferich_even_label.py) · [Source record (JSON)](../records/wieferich-restrictions-on-total-witness-failure.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [WieferichTotalFailure.md](../../proofs/WieferichTotalFailure.md) — Proves C(1093) and C(3511), the even-label and shared-label cutoff P(D)&gt;1.34×10^{16}, the complete disjoint all-Wieferich collapse for P(D)≤1.34×10^{16} and max I≤6.7×10^{15} (including two-cube elimination via Chen–Siksek Theorem 2), and the two-unknown-Wieferich obstruction on the extra-label configuration.
- **Computation · support** · [verify_wieferich_even_label.py](../../scripts/verify_wieferich_even_label.py) — Verifies 1093 is regular, 3511 has irregular indices {1416, 1724} with v&#95;{3511}(B&#95;{2j·3511})=2&lt;3, and η&#95;{2j}⁶≢1 (mod 21067) at both irregular indices of 3511.
  - Base-two Wieferich primes in &#91;5, 10000&#93;, all even Bernoulli indices B&#95;{2j} mod p for p∈{37, 59, 67, 1093, 3511}, exact rational Faulhaber checks for p∈{5, 7, 11, 13}, Faulhaber sum mod 3511⁴ at 2j∈{1416, 1724}, and Vandiver cyclotomic-unit residues mod 21067 at 2j∈{1416, 1724}.
- **Lean · support** · [WieferichTotalFailure.lean](../../lean/WieferichTotalFailure.lean) `Beal.WieferichTotalFailure.faulhaber_padic_lower_bound` — Formally proves primality of 1093, 3511, 21067, base-two Wieferich congruences for 1093 and 3511, the Dorais–Klyve cutoff implications, faulhaber&#95;padic&#95;lower&#95;bound for all primes p≥5 and t≥5, chen&#95;siksek&#95;excludes&#95;known&#95;wieferich, and extra&#95;label&#95;exceeds&#95;even&#95;label with standard axioms only.
- **Written argument · support** · [AllThreeTotalFailure.md](../../proofs/AllThreeTotalFailure.md) — Supplies the elementary bound 2r+1≤P(D) on even prime labels, the all-three-terms bound (4M(D))^g in the disjoint case, and the characterization of the sole extra-label square-S configuration.
- **Written argument · support** · [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) — Supplies the BGMP Theorem 4.2 application excluding p|v&#95;2(E) under C(p) and T&#95;p={p}, the forcing of non-Wieferich singleton labels onto E, and the reciprocity exclusion for odd-term singleton labels.
- **Reference** · [doi.org](<https://doi.org/10.1017/S0010437X06002181>) — Bennett–Győry–Mignotte–Pintér Theorem 4.2 supplies the cyclotomic criterion C(p) excluding x^p+y^p=p^a w^p with a≥4.
- **Reference** · [doi.org](<https://doi.org/10.2307/2153086>) — Buhler–Crandall–Sompolski (1992) independently verifies Vandiver's conjecture p∤h⁺(ℚ(ζ&#95;p)) for all primes p&lt;10⁶.

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_wieferich_even_label.py
lake env lean lean/WieferichTotalFailure.lean
```

</details>

**Extends**

- [Does failure of every retained-prime test bound an exponent on all three terms?](witness.md#all-three-exponents-after-total-witness-failure)
- [Can all eligible exponents fail the prime-divisor test at once?](modular.md#simultaneous-singleton-witnesses)

<a name="companion-root-subgroup-in-the-two-square-norms"></a>

### Which orders do the companion roots and the two quadratic norm ratios supply on the designated base?

- **Setting** · Take a primitive positive equality of three nonunit whole powers, with reduced labels independently 4 or odd primes.
- **Additional condition** · Use the shape a²+E=c², E=Bᵉ=db², d=2,3,6, with a,c odd, and choose any genuine prime designation wᵖ, p≥5. The height, other labels, prime supports and multiplicities are unrestricted within this shape.
- **Input** · At least height this shape follows from G=2. No prime p≥5 labels two terms in this shape at any height. The reciprocal pair exists in the stated G=2, H≤R⁵ range. [WitnessedBaseOrders.md](../../proofs/WitnessedBaseOrders.md)

**Conclusion under these assumptions**

At every modulus dividing the p-free part of w raised to p, the companion roots generate the same Sylow p-subgroup as c for even designation, or B for odd designation. At t≥5 on b the two conjugate ratios are 1. On a or c the ratio from the corresponding norm has opposite nonzero split valuations and the other is −1. The first p-layer test on each placement has the scalar, half or real-unit correction given in the proof. The exact odd-target norm family passes the local power and witness-depth tests with trivial full base p-torsion. One control satisfies G=2 and H&lt;R⁵. The controls relax global companion powers.

**Argument**

Use Bennett–Skinner to remove p from both maximal companion exponents, compare their p-primary projections by exact addition, and reduce both norm ratios in the same residue algebras. Construct controls by powering one primitive norm with exact depth calculations; at the height-range point certify a lower divisor of the radical and exhibit roots over the whole target modulus.

**Why it mattered in the search**

Gives an explicit all-placement order test on each genuine reciprocal designation, including its reverse witness. At a prime on the even half with p exactly dividing t−1 the companion subgroup necessarily misses an existing p in the full unit group. The norm calculations alone supply no forbidden divisor.

**What this argument left unresolved**

The order of the scalar, and even the occurrence of p-torsion elsewhere in the full unit group of the base, remains unforced in a genuine least equality. The controls do not refute the existential same-base claim.

**Sources cited in the record** · [S332](../sources/s301.md#s332)

[Read the note](../../proofs/WitnessedBaseOrders.md) · [Lean (supporting steps)](../../lean/WitnessedBaseOrders.lean) · [Computation (supporting steps)](../../scripts/verify_witnessed_base_orders.py) · [Source record (JSON)](../records/companion-root-subgroup-in-the-two-square-norms.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [WitnessedBaseOrders.md](../../proofs/WitnessedBaseOrders.md) — Proves the scalar equality, the split and unit reductions and the residual first-layer criteria. The norm family has independent distinct primes p,e,r&gt;31260, exact dyadic depth e, tests at 2,3,5,31259 and failure at 7. Its radical quality is unrestricted. The single height-range control checks the two witness places and fails the global powers elsewhere.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>) — Bennett–Skinner, Theorem 1.1 on signed coprime xⁿ+yⁿ=Cz², with C=1,2,3,6 here. The odd-prime exception at C=2 has a unit input. The exponent-seven correction is addressed in SquareProductDescent.md.
- **Lean · support** · [WitnessedBaseOrders.lean](../../lean/WitnessedBaseOrders.lean) `Beal.WitnessedBaseOrders.order_divisor_iff` — Proves divisibility of the two element orders is equivalent given the order divisibilities for taking a power of index coprime to p. The group and norm interpretations have written proofs.
- **Computation · support** · [verify_witnessed_base_orders.py](../../scripts/verify_witnessed_base_orders.py) — Checks the global norm and real square, multiplicities, local scalar and quadratic powers, all four complementary power tests including the correction at seven, global cofactor failures at 13 and 281, and H&lt;R⁵. The depth formula at variable indices is proved in the note.
  - The seed (3+125√−2)². Height-range member p=7,J=1,e=3,r=11; all factors in a certified lower divisor of the radical, exact integer valuations, and local roots modulo 5¹² and 31259¹⁴.

Recorded checks from the repository root

```sh
lean lean/WitnessedBaseOrders.lean
python3 -B scripts/verify_witnessed_base_orders.py
```

</details>

**Uses**

- [Which unit supplies the p-part of the two companion roots at a p-labelled base?](witness.md#companion-root-orders-at-a-designated-base)
- [Which repeated prime and fourth-power placements can occur when all multiplicities above three are even?](squares.md#label-restrictions-with-even-multiplicities-above-three)

**Extends**

- [On the square branch, must a base with reciprocal witnesses have a prime divisor congruent to one modulo its exponent?](witness.md#order-prime-on-a-reciprocally-witnessed-square-branch-base)

**See also**

- [Which primitive divisors does the square norm place on the two halves and the odd leg?](squares.md#three-orders-in-a-square-norm-lehmer-pair)

<a name="ray-replacement-for-the-witnessed-norm-generator"></a>

### Can the prime support be moved away from one modulo the witnessed exponent while preserving the global norm-generator class?

- **Setting** · Let au^p+bv^p=w^p with p≥5 prime, w&gt;1, signed nonzero u,v, coprime positive p-th-power-free a,b and gcd(a|u|,b|v|)=1. For an actual three-power equality the two companion magnitudes carry independently chosen reduced labels. The replacement uses only the displayed signed binomial equality.
- **Setting** · Choose any finite set S of primes ≥5 containing p and any finite local precision over rational primes away from w/p^k. The real place, p and all coefficient primes may be specified. No hypothesis on the class group or on the heights is made.
- **Additional condition** · There is a companion prime ℓ≥5, ℓ≠p, of odd depth indivisible by p, ordered on the a-side. Then ℓ divides a. Take θ the positive root of θ^p=ab^(p−1), K=Q(θ), α=bv+uθ, k=v&#95;p(w) and j the gcd of the depths in w.

**Conclusion under these assumptions**

There are infinitely many disjoint fresh prime pairs Q₁,Q₂ both missing 1 modulo each h in S, and integral γ=απ^(pj) in K of norm b^(p−1)(w′)^p, w′=p^k(Q₁Q₂)^j. Write the selected ideal of norm w/p^k as 𝔚₁^j. The product of the new degree-one primes represents the ray class of 𝔚₁. The sign, prescribed precision, wild ideal correction and maximal exponent pj of the target are preserved. Only finitely many such pairs admit a replacement γ in Q+Qθ.

**Argument**

Compute the ideal of α in the maximal order at every divisor of abw. Split the required ray Artin class into two Frobenius elements with nonidentity projections in each cyclotomic component, in the actual compositum over K. Degree-one prime ideals realize both elements by Chebotarev. Their product supplies a totally positive ray generator π. Apply fixed-signature Darmon–Granville finiteness to the diagonal plane curve to test whether γ can retain only two coefficients.

**Why it mattered in the search**

This proves a limitation of the norm test on the field of each actual seed. The global p-th-power class, ray class and finite local tests of both companions permit every divisor of the new base to miss 1 modulo p. Recovering the two integer coefficients in a genuine primitive counterexample would supply additional information.

**What this argument left unresolved**

The replacement element generally has higher θ-coefficients. A proof on the actual equality must use the vanishing of all of them together with the two global companion powers on the same sparse element. This theorem does not construct a new three-power equality, yield a height cutoff or place an incompatible Frobenius on an actual divisor.

**Sources cited in the record** · [S503](../sources/s451.md#s503) [S769](../sources/s751.md#s769)

[Read the note](../../proofs/WitnessedNormIdeals.md#replacing-the-primes-while-keeping-the-global-power-class) · [Computation (supporting steps)](../../scripts/verify_witnessed_norm_ideals.py) · [Source record (JSON)](../records/ray-replacement-for-the-witnessed-norm-generator.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [WitnessedNormIdeals.md](../../proofs/WitnessedNormIdeals.md#replacing-the-primes-while-keeping-the-global-power-class) — Arbitrary seed, finite congruences, cyclotomic label set, coefficient primes and base depths, including w a pure p-power. Checks intersections and absolute residue degrees, the norm and target exponent. Disjoint supports force infinitely many projective points if infinitely many replacements have two terms.
- **Written argument · support** · [WitnessedNormIdeals.md](../../proofs/WitnessedNormIdeals.md#selected-primes-of-the-actual-element) — Gives the corrected ideal in both orderings, the original depth at ℓ, total ramification at all coefficient primes, the selected tame primes and the two valuations pk−1,1 when p divides w.
- **Written argument · support** · [WitnessedNormIdeals.md](../../proofs/WitnessedNormIdeals.md#what-both-integer-roots-add) — For a genuine triple with b&gt;1, both companion roots generate the same nonzero global Kummer line. Its extension over K(μ&#95;p) is unramified away from p and splits at all coefficient primes away from p and all tame base primes outside 1 mod p. For b=1 the witnessed root class vanishes and a repeated p on the other companion is allowed.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6>) — Ray Artin map and positive density of prime ideals in each abelian Frobenius class.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville Theorem 2 gives finiteness of proper integral solutions for fixed nonzero a,b,1 at (p,p,p), since 3/p&lt;1. It is used only after clearing common projective denominators and content.
- **Computation · support** · [verify_witnessed_norm_ideals.py](../../scripts/verify_witnessed_norm_ideals.py) — PARI 2.15.4 checks the two full corrected ideal identities on both seeds, degree and depth over 5 and 13 in degree seven, depth three at 101, and depths 4,1 over 5 in degree five. The signed control distinguishes odd original depth from the even coefficient residue. These computations check the formulas on two-global-power data.
  - The two maximal orders for 1414³+2213459²=65⁷ and 7³+2782=5⁵. Both orderings, all coefficient/base primes and the signed control (p,r)=(17,19).

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_witnessed_norm_ideals.py
```

</details>

**See also**

- [Must some base with a shared witness have a prime divisor congruent to one modulo its exponent?](witness.md#order-prime-on-a-base-with-a-shared-multiplicity-witness)
- [Do the companion-power Hilbert symbols impose a nontrivial product above an individual base prime?](witness.md#companion-reciprocity-at-each-base-prime)
- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](cubes.md#base-divisor-congruent-to-one-modulo-its-exponent)

<a name="largest-exponent-with-cubic-or-quartic-companions"></a>

### When do cubical or fourth-power companions give an exponent cutoff from the least witnesses?

- **Setting** · Choose a term of largest label P in any primitive positive nonunit three-power equality. Use q for the least cube-free witness beyond three, ℓ for the least odd-term fourth-power-free witness beyond three and Q=max(q,ℓ). All placements and actual multiplicities are permitted.
- **Additional condition** · For the first bound both companions are cubes outside 2 and 3, without restricting their original exponents. For the second bound one companion is a square and the other a cube. Specialize the square to the term labelled 4 for the placement conclusion.
- **Input** · Both least witnesses exist, and with labels 3,4,P, P≥5 prime, the P-labelled target is prime to six. [MixedPowerAssignments.md](../../proofs/MixedPowerAssignments.md#a-cube-and-a-fourth-power)

**Conclusion under these assumptions**

If both companions are cubes outside six, P≤(1+√q)^248832. If the companions are a square and a cube, every prime t≥5 on the target gives P≤(1+√t)². Consequently a 3,4,P equality with P&gt;(1+√Q)² must have an even fourth power containing q and an odd cube containing ℓ distinct from q.

**Argument**

The cubic covariant has level dividing 2^8 3^5 in the first family and q divides the target. In the second, the twist for the signed 2,3,P equation has a rational elliptic comparison good at t. Bound the nonzero trace norm and then locate both least witnesses using the actual multiplicities.

**Why it mattered in the search**

Bounded q bounds all three labels when the two companions are cubes outside six. With square and cube companions the bound uses a prime on the target. In the 3,4,P signature it excludes an even cube or coincident witnesses above the explicit threshold in Q. The least witnesses may both miss the target in the surviving placement.

**What this argument left unresolved**

The two least primes can both miss the target when the cube and fourth power are in the surviving placement. With arbitrary companions the level or the trace degree can grow. A bounded exponent gives fixed-signature finiteness and leaves isolated points open.

**Sources cited in the record** · [S009](../sources/s001.md#s009) [S789](../sources/s751.md#s789)

[Read the note](../../proofs/TwoWitnessExponents.md#when-the-companions-put-a-bound-on-the-target) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/largest-exponent-with-cubic-or-quartic-companions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TwoWitnessExponents.md](../../proofs/TwoWitnessExponents.md#when-the-companions-put-a-bound-on-the-target) — Proves the two inequalities and all signed placements, with small labels and characteristic equal to a witness included.
- **Reference** · [mathe2.uni-bayreuth.de](<https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=5>) — Freitas–Naskręcki–Stoll, Lemma 2.3 and Proposition 2.4, compare the signed 2,3,P equation for P≥11 to one of seven rational curves after the specified twist.
- **Reference** · [annals.math.princeton.edu](<https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=25>) — Bennett–Dahmen's cubic covariant level lowering as specialized in CubicSupport.md gives the bounded level including nonrational forms.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.removed_trace_norm_bound` — Integer norm divisibility and Weil bounds on all signed conjugates imply the numerical bound for any real prime parameter t&gt;1. The modularity, local comparisons and embedding hypotheses are written inputs.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Can the prime-power target of a signed cube plus a fourth power be divisible by 2 or 3?](covers.md#target-coprime-to-six-for-a-cube-and-a-fourth)
- [Does every counterexample have a prime at least five left after removing cubes?](cubes.md#prime-beyond-three-in-the-cube-free-product)
- [Which primitive sums can have all fourth-power witnesses away from six on the even term?](division.md#fourth-power-witness-on-an-odd-term)

<a name="unbounded-trace-degrees-at-two-fixed-witnesses"></a>

### Can every classical comparison form require unbounded trace degrees at two fixed least witnesses?

- **Setting** · Prescribe any ordered primes q,ℓ≥5, allowing coincidence. Set Q=max(q,ℓ) and prescribe any additional prime m&gt;Q, and choose a prime s&gt;m.
- **Additional condition** · Use primitive additive controls with two actual nonunit prime powers and a third term W. Demand an h-th power for W in each local unit group through Q. The third global power condition on a genuine equality is relaxed.
- **Input** · The normalized classical Frey curve for a primitive additive triple of dyadic depth at least three has an irreducible representation and a weight-two comparison at the exact level specified by the valuations, at each prime P≥5. [JointFreyComparisons.md](../../proofs/JointFreyComparisons.md#the-two-lowered-levels)

**Conclusion under these assumptions**

There are such positive primitive sums with q and ℓ exactly the least witnesses of the stated types, both on the P-labelled term, P tending to infinity, and m retained. Every matching minimal-level form for the same curve and coefficient prime has trace degree at each t in {q,ℓ} at least log(P)/log((1+√t)²). The P-th power can be the height with both summands in its middle third. The third term is an h-th power at m with valuation h, but has valuation one at s.

**Argument**

Construct the two integer powers by the Chinese remainder theorem. Fix the exact witness depths and v&#95;m(W)=h and v&#95;s(W)=1, keeping W a unit at every prime through Q. Apply the exact-level theorem to the resulting actual Frey curve, then take the nonzero norm at the same coefficient prime for both removed traces.

**Why it mattered in the search**

Even simultaneous removal of the two prescribed least witnesses cannot bound a trace degree using only exact addition, two global powers and the third local power through Q. An equation-specific implication from its third global power would be needed.

**What this argument left unresolved**

Every constructed triple fails the third global power at s. No example here refutes a bound for actual primitive Beal equalities or decides whether their own trace degrees can grow this way.

**Possible sources in related files** · [S009](../sources/s001.md#s009) [S109](../sources/s076.md#s109) [S178](../sources/s151.md#s178) [S271](../sources/s226.md#s271) [S331](../sources/s301.md#s331) [S346](../sources/s301.md#s346) [S429](../sources/s376.md#s429) [S470](../sources/s451.md#s470) [S482](../sources/s451.md#s482) [S539](../sources/s526.md#s539) [S629](../sources/s601.md#s629) [S645](../sources/s601.md#s645) [S789](../sources/s751.md#s789) [S837](../sources/s826.md#s837)

[Read the note](../../proofs/TwoWitnessExponents.md#fixed-least-witnesses-and-unbounded-trace-degrees) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_two_witness_exponents.py) · [Source record (JSON)](../records/unbounded-trace-degrees-at-two-fixed-witnesses.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TwoWitnessExponents.md](../../proofs/TwoWitnessExponents.md#fixed-least-witnesses-and-unbounded-trace-degrees) — Uniform CRT construction, least-witness verification, Hensel lifting, balanced positive ordering, and divergence of both trace degrees on every matching minimal-level form.
- **Written argument · support** · [TwoWitnessExponents.md](../../proofs/TwoWitnessExponents.md#what-the-classical-comparison-gives-at-both-primes) — Exact level, signed trace, nonzero algebraic integer norm and a support-dependent cutoff applying also to genuine equalities.
- **Computation · support** · [verify_two_witness_exponents.py](../../scripts/verify_two_witness_exponents.py) — 60 signed and 10 middle-third controls check addition, primitivity, exact least witnesses, retained multiplicities and h-th roots of the local units modulo t⁴ at all t≤Q and at m. No modular forms or Beal solutions were enumerated.
  - Ordered pairs (5,5),(7,7),(5,7),(7,5),(7,11),(11,7), m=13, s=17, h=19. Together or separate as defined, exponent pairs (29,23),(23,29),(29,29) with either sign, and (1009,23) in the middle third.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.removed_trace_norm_bound` — The Weil bounds and nonzero norm divisibility imply the uniform conductor-independent lower constraint on trace degree. Full ThreePowers.lean checked on len with Lean 4.36.0, SHA-256 4f5409a965ec0ca5d335d486f1afaa1db6acb4836d9cce16787b4e0e0fceebd4. The application to the Frey curves is written.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_two_witness_exponents.py
lake env lean lean/ThreePowers.lean
```

</details>

**Extends**

- [Can a minimal-level target have bounded trace degree as the even exponent grows?](modular.md#finiteness-when-one-lowered-form-has-bounded-trace-degree)

<a name="companion-reciprocity-at-each-base-prime"></a>

### Do the companion-power Hilbert symbols impose a nontrivial product above an individual base prime?

- **Setting** · Write the coprime signed companion powers as x^r−y^s=±w^p in a primitive equality, with p≥5 prime and coprime reduced labels r,s.
- **Additional condition** · For orbit cancellation assume p does not divide rs. Put D=Q(μ&#95;lcm(r,s),x^(1/s),y^(1/r)).

**Conclusion under these assumptions**

For every finite place v of D and all γ,η in D×, the product of their p-Hilbert symbols over all places of D(μ&#95;p) above v is 1, including at primes dividing the actual base w.

**Argument**

Identify the common root modulo |w|^p by Bézout. The nontrivial cyclotomic action fixes the product of the local symbols, forcing that product to equal one.

**Why it mattered in the search**

The equality specifies a common root to full precision at w. Its full orbit in this construction cannot force a forbidden prime divisor of w.

**What this argument left unresolved**

A partial orbit would need a global relation selecting its places. If p divides rs the per-place proof does not apply. The existence of a forbidden divisor and an unconditional height bound both remain open.

**Possible sources in related files** · [S089](../sources/s076.md#s089) [S099](../sources/s076.md#s099) [S157](../sources/s151.md#s157) [S211](../sources/s151.md#s211) [S331](../sources/s301.md#s331) [S453](../sources/s451.md#s453) [S457](../sources/s451.md#s457) [S459](../sources/s451.md#s459) [S466](../sources/s451.md#s466) [S590](../sources/s526.md#s590) [S618](../sources/s601.md#s618) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S768](../sources/s751.md#s768) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-07.md#what-companion-reciprocity-at-a-base-prime-decides) · [Related note](../../proofs/FreyWitnessFrobenius.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/companion-reciprocity-at-each-base-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#can-the-two-companion-powers-force-a-forbidden-divisor) — The companion field omits μ&#95;p. Equivariance of the full orbit of local Hilbert symbols gives separate cancellation above every finite place of that field.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.companion_common_root_iff` — Uniqueness of the common root in a commutative group with coprime labels.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.companion_symbol_orbit` — The algebraic cancellation identity for the orbit of symbol exponents.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Which primes can a retained odd prime forbid from dividing a designated power base?](witness.md#frey-forbidden-base-divisors)

**See also**

- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="cubic-primes-retained-on-the-radical-exceptions"></a>

### Does failure of the radical estimate force a prime that survives level lowering?

- **Setting** · Start from any least-height primitive positive A^r+B^s=C^u=H with r,s,u independently 4 or an odd prime. Write R=rad(ABC) and M=A^r B^s C^u. Allow any prime support, multiplicities and ordering of the terms.
- **Additional condition** · Consider the branch H^103≤R^156. No base, prime divisor, exponent or bound on their size is prescribed.
- **Input** · Failure of the radical target forces at least one term labelled three and a largest prime label of at least five. [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition)
- **Input** · The established signature exclusions give 1/r+1/s+1/u≤71/105, and the published exhaustive range gives H≥2^80. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)

**Conclusion under these assumptions**

On the stated radical branch a cube label exists. For each such U³, the product J(U) over primes ℓ with vℓ(U)=1 and ℓ∤6rsu exceeds H^(1/10) for every H≥2^80. Each has vℓ(M)=3 and survives at every prime label ≥5. For L the largest prime of J(U) and p=max(r,s,u), L/p&gt;(log log H)/(11K) with one effectively computable absolute K. Thus the ratio tends uniformly to infinity.

**Argument**

Use rad(U)²≤UQ for the unfiltered multiplicity-one product Q. The companion reciprocal sum is at most 12/35, which gives Q&gt;H^(3/10). Removing primes of 6rsu costs at most 6p²&lt;H^(1/5) throughout H≥2^80. The Chebyshev bound gives L&gt;(log H)/11. Apply the earlier prime-product height inequality to the actual base Z of Z^p to bound log H by Z^K. The two companion terms are units at each resulting witness, giving exact valuation three.

**Why it mattered in the search**

Either the radical estimate holds or the equality supplies actual witnesses for the Frey forbidden-divisor theorem, including when the largest label is Wieferich to base two. This discharges the retained-prime hypothesis for the whole radical-exception branch with unrestricted bases.

**What this argument left unresolved**

There is no implication here forcing a prime divisor q of the designated base into its forbidden set. The witness ℓ divides a companion coefficient, so it is distinct from every such q. The complementary small-radical branch still needs an effective height bound or a separate exclusion.

**Sources cited in the record** · [S211](../sources/s151.md#s211) [S309](../sources/s301.md#s309)

[Read the note](../../proofs/FreyWitnessFrobenius.md#a-cube-base-supplies-a-retained-prime) · [Lean (supporting steps)](../../lean/Beal.lean) · [Source record (JSON)](../records/cubic-primes-retained-on-the-radical-exceptions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#a-cube-base-supplies-a-retained-prime) — Every cube-labelled term in each radical exception, including a cube on the right or two cube labels. Gives the product bound from the height floor, the uniform ratio, K in terms of the effective constant in (P1), an effective threshold for L/p&gt;T, and the implication for the actual Frey curve.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.cubic_companion_product_bound` — For a pair of positive labels with reciprocal sum at most 12/35, their two actual roots V,W satisfy (VW)^35≤H^12 whenever their powers are at most H.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.cubic_simple_prime_mass` — Derives H³&lt;Q^10 for the unfiltered multiplicity-one product from the radical exception, U³≤H and the companion product bound. Uses the existing primewise radical-square lemma.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.cubic_removed_label_bound` — Proves (6p²)^5&lt;H for all natural p,H with 2^80≤H and 2^p≤H, including the endpoint.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.cubic_retained_prime_product` — For any positive N≤6p², discards exactly the primes of N from the multiplicity-one product and proves H&lt;J^10 under the stated bounds. The proof note takes N=6ab, which has exactly the prime support of 6rsu.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.cubic_retained_multiplicity` — For positive U,T and a prime occurring once in U but absent from T, its valuation in U³T is exactly three.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2410.21552#page=2>) — Sikora, §2, reports the exhaustive range with height below 2^80 and minimum exponent three. Together with the recorded exclusion of the ten listed triples this supplies the lower endpoint.
- **Reference** · [doi.org](<https://doi.org/10.1215/ijm/1255631807>) — Rosser–Schoenfeld, Theorem 9 (3.32), bounds θ(x) by 1.01624x and turns log J(U) into an all-height lower bound on the largest retained prime.
- **Written argument · support** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#prime-growth-in-each-base-on-the-radical-exceptions) — Formula (P1) with its effective absolute D gives log H≤Z^(4+log D/log 2) at the base Z of any term with a largest label. It allows all multiplicities and growing prime support.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#what-the-equality-supplies-at-two-places) — An odd ℓ distinct from the largest prime label p and satisfying p∤vℓ(M) supplies the retained prime for the inertia and Frobenius comparison. The set of excluded divisors depends on the equality and the witness.

Recorded checks from the repository root

```sh
lake env lean lean/Beal.lean
```

</details>

**Uses**

- [How large a prime divisor must each base have when the radical estimate fails?](gaps.md#prime-divisor-growth-on-the-radical-exceptions)
- [Which reduced signatures can escape the radical margin 1/156?](witness.md#reciprocal-radical-partition)

**See also**

- [When must a prime away from the largest reduced exponent survive level lowering?](modular.md#odd-witness-away-from-exponent)
- [Can all eligible exponents fail the prime-divisor test at once?](modular.md#simultaneous-singleton-witnesses)
- [Which primes can a retained odd prime forbid from dividing a designated power base?](witness.md#frey-forbidden-base-divisors)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="force-forbidden-base-divisor"></a>

### Can the three powers force a forbidden prime to divide a base?

- **Setting** · Assume a least-height primitive positive Beal equality X + Y = H with all three terms perfect powers of reduced exponents (4 or an odd prime).
- **Input** · A distinct odd witness ℓ with p ∤ vℓ(XYH) exists for some eligible prime label p≥5 if no eligible label is Wieferich to base two. The theorem gives additional cases and guarantees a witness specifically at the even label whenever that label is a non-Wieferich prime p≥5. [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md#using-all-labels-on-the-same-equality)
- **Input** · When the odd terms have distinct prime labels d,e≥7, every sufficiently large even exponent p for that pair has a distinct witness on an outside base, including Wieferich p. All prime factors and multiplicities are free. [ExactTracePrimes.md](../../proofs/ExactTracePrimes.md#a-distinct-witness-at-the-even-exponent)
- **Input** · Given such a witness and a choice of w^p, the forbidden set depends on p, ℓ and the extracted coefficients of the companion terms. [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md)

**Unproved target**

Every least-height counterexample admits a choice of designated term and witness for which a prime in the associated forbidden set divides the actual base w.

**Route considered**

Use the three perfect-power conditions simultaneously to force an actual divisor. Check proposed implications on the two-power control and identify how the third power enters.

**Why it mattered in the search**

This would contradict the forbidden-divisor theorem for that same choice and exclude the least counterexample.

**What this argument left unresolved**

The Frobenius condition is open even where the odd height base has a proved divisor one modulo its exponent and the companions supply retained witnesses. Throughout H≤rad(XYH)^5 a retained witness is guaranteed, but a suitable residue on that same base is open in general, including the reciprocal-witness ranges. At greater radical quality the earlier exponent-product tests cover additional cases. The companion orbit product cancels in its coprime range.

**Possible sources in related files** · [S089](../sources/s076.md#s089) [S099](../sources/s076.md#s099) [S103](../sources/s076.md#s103) [S137](../sources/s076.md#s137) [S157](../sources/s151.md#s157) [S211](../sources/s151.md#s211) [S273](../sources/s226.md#s273) [S297](../sources/s226.md#s297) [S298](../sources/s226.md#s298) [S331](../sources/s301.md#s331) [S332](../sources/s301.md#s332) [S453](../sources/s451.md#s453) [S457](../sources/s451.md#s457) [S459](../sources/s451.md#s459) [S464](../sources/s451.md#s464) [S466](../sources/s451.md#s466) [S539](../sources/s526.md#s539) [S574](../sources/s526.md#s574) [S590](../sources/s526.md#s590) [S603](../sources/s601.md#s603) [S608](../sources/s601.md#s608) [S609](../sources/s601.md#s609) [S614](../sources/s601.md#s614) [S618](../sources/s601.md#s618) [S645](../sources/s601.md#s645) [S686](../sources/s676.md#s686) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S768](../sources/s751.md#s768) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S810](../sources/s751.md#s810) [S818](../sources/s751.md#s818) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-07.md#what-companion-reciprocity-at-a-base-prime-decides) · [Related note](../../proofs/FreyWitnessFrobenius.md) · [Source record (JSON)](../records/force-forbidden-base-divisor.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Reference** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#scope-at-moving-levels-and-an-exact-check) — In 3 + 125 = 2^7 the designated base is 2 and avoids every forbidden odd prime. Only two terms are perfect powers of exponent greater than two.
- **Reference** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#can-the-two-companion-powers-force-a-forbidden-divisor) — The companion-power orbit and the disjointness of the solvable fields explain why these specifications do not force a divisor of the designated base.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#a-cube-base-supplies-a-retained-prime) — On every least counterexample with H^103≤rad(ABC)^156, each cube-labelled term supplies retained primes for the largest prime exponent p, including Wieferich p. These primes divide a companion to the term labelled p.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#retained-primes-from-large-exponent-products) — For any designated prime label p≥5, let h be the least different label. The retained witness exists if ph≥10000 log H, or if p occurs twice and ph log p≥log H. The prime divides a companion term and supplies the input to the forbidden-divisor theorem.
- **Written argument · support** · [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#two-ranges-with-a-reciprocal-pair) — For every H≤rad(XYH)^5 there is a choice of prime label p≥5 and retained companion prime ℓ≥5 different from p. If H≤rad(XYH)^3, or if the stripped product is square and H≤rad(XYH)^5, the same pair also supplies an actual prime q≥5 on the designated base whose multiplicity is indivisible by the companion label. Its congruence and Frobenius at p are undetermined.
- **Counterexample · support** · [part-01.md](../../research/catalogue/part-01.md#a-witness-away-from-the-prime-label-on-a-detecting-pair) — With a square allowed on the third term, H≤R³ and the same pair has reciprocal witnesses ℓ=101 and q=5. Neither prime of the seventh-power base is one modulo seven. The example tests the inference from the pair alone and fails the third-power hypothesis.
  - 1414³+2213459²=65⁷ with 1414=2·7·101, 2213459=479·4621 and 65=5·13.
- **Written argument · support** · [DescendedLehmerObstructions.md](../../proofs/DescendedLehmerObstructions.md#an-order-prime-divisor-of-the-height-base) — On the uncorrected odd-height branch with one obstruction on each prefactor, the height designation supplies both tame companion witnesses and an actual q|C with q≡1 mod 2p. Its membership in a forbidden set remains open.
- **Written argument · support** · [HeightBaseFrobenius.md](../../proofs/HeightBaseFrobenius.md#what-the-witness-comparison-would-require) — Above the square-class cutoff the norm determines the symplectic Frey class at each eligible actual height-base prime for either parity. On the odd branch with two signed cofactor powers the oriented sum has an additional term at primes outside the equality. The action of every comparison target at an actual divisor remains to be constrained.

</details>

**Uses**

- [Which primes can a retained odd prime forbid from dividing a designated power base?](witness.md#frey-forbidden-base-divisors)

**See also**

- [When must a prime away from the largest reduced exponent survive level lowering?](modular.md#odd-witness-away-from-exponent)
- [When do large exponent products force a prime that survives level lowering?](witness.md#retained-primes-from-large-exponent-products)
- [When does a height-to-radical bound force reciprocal witnesses on one pair with the forward witness away from its label?](witness.md#reciprocal-witnesses-at-bounded-radical-quality)

<a name="frey-forbidden-base-divisors"></a>

### Which primes can a retained odd prime forbid from dividing a designated power base?

- **Setting** · In a primitive positive Beal equality choose any term w^p of largest reduced exponent p ≥ 5. Write a u^p + b v^p = w^p with signed u,v and positive, coprime, pth-power-free coefficients a,b.
- **Additional condition** · Assume an odd ℓ ≠ p with p ∤ vℓ(XYH), and order the companions so that ℓ divides a. [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md)

**Conclusion under these assumptions**

For each such p,a,b,ℓ there is a positive-density set of primes q ≡ 1 (mod p), outside 2pab, such that no q in the set divides w. The primes pass the elementary pth-power residue test on a/b.

**Argument**

Compare inertia at ℓ with Frobenius at a possible divisor q on the same Frey p-torsion. The construction selects Frobenius classes by Chebotarev.

**Why it mattered in the search**

This excludes all designated bases containing a prime in the specified set, at any height and with arbitrary other prime divisors.

**What this argument left unresolved**

A particular w can avoid the whole set. The three powers would have to force some forbidden divisor to occur to give a contradiction.

**Possible sources in related files** · [S089](../sources/s076.md#s089) [S099](../sources/s076.md#s099) [S157](../sources/s151.md#s157) [S211](../sources/s151.md#s211) [S331](../sources/s301.md#s331) [S453](../sources/s451.md#s453) [S457](../sources/s451.md#s457) [S459](../sources/s451.md#s459) [S466](../sources/s451.md#s466) [S590](../sources/s526.md#s590) [S618](../sources/s601.md#s618) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S768](../sources/s751.md#s768) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-07.md#prime-divisors-excluded-from-the-designated-base) · [Related note](../../proofs/FreyWitnessFrobenius.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_witness_frobenius.gp) · [Source record (JSON)](../records/frey-forbidden-base-divisors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#forcing-the-incompatibility-for-every-target) — The local comparison and density argument give the full conditional exclusion, including the exceptional coefficient case.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.frey_removed_prime_unit` — The reciprocal-j unit identity is one algebraic step of the local calculation.
- **Computation · support** · [verify_witness_frobenius.gp](../../scripts/verify_witness_frobenius.gp) — At level 30 the trace passes at 9157, but the local pairing classes are incompatible. The catalogue reports this check at the cited worker revision.
  - p = 7, ℓ = 3, q = 9157 and a = 3, b = 125, with w even.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
gp -q -f scripts/verify_witness_frobenius.gp
```

</details>

**See also**

- [When must a prime away from the largest reduced exponent survive level lowering?](modular.md#odd-witness-away-from-exponent)

<a name="mod-three-frobenius-at-the-forced-cube-primes"></a>

### Does the Frey curve modulo three give a new test at the forced cube-base primes?

- **Setting** · Start with a least-height primitive positive X+Y=H with all three terms powers of independently reduced exponents r,s,u. Set R=rad(XYH) and use the classical Frey curve E. Allow all placements and prime multiplicities.
- **Additional condition** · Take the branch H^103≤R^156.
- **Input** · This branch supplies a cube U³ and primes ℓ∤6rsu occurring once in U with product exceeding H^(1/10). Each has vℓ(XYH)=3. The 3-torsion is unramified at ℓ by the multiplicative Tate description. [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#a-cube-base-supplies-a-retained-prime)
- **Input** · Every least radical exception has full Frey mod-three image. [part-06.md](../../research/catalogue/part-06.md#the-radical-on-the-rational-half-branch)
- **Input** · The cubic resolvent of the four projective lines is Q(∛(4XYH)). [ConjugateHalfNorms.md](../../proofs/ConjugateHalfNorms.md#residue-degrees-at-the-actual-base-primes)

**Conclusion under these assumptions**

For every supplied ℓ, the oriented mod-three Frobenius comparison imposes no independent restriction after projective splitting, the multiplicative sign and the elementary cubic residues. In a x³+b y³=U³ the common field of Q(E&#91;3&#93;) and K(∛2,∛a,∛b) is K(∛(4ab)), K=Q(ζ₃). At ℓ≡1 mod 3 the signed transvection digit is −Lℓ(4ab), including zero, with Lℓ the cubic residue character at the same place. At ℓ≡2 mod 3 there is a single symplectic conjugacy class with eigenvalues 1,−1.

**Argument**

Use the quaternion fixed field and the Weil-pairing identification of the three partitions with the cube roots of the discriminant to orient the common quotient. Independently compute the arithmetic Frobenius digit in a Tate basis and use a/b being a local cube. For inert primes diagonalize with a symplectic eigenbasis and track restriction to the three reflections.

**Why it mattered in the search**

The intersection prevents prescribing an opposite transvection on the actual Frey field while keeping the companion characters fixed. This closes the proposed transfer at three for all least radical exceptions, including two cube labels and a fourth-power companion. No primitive equality is excluded by the extra comparison.

**What this argument left unresolved**

The product bound selects no class modulo three. Compatibility in the joint field gives no new elimination of an actual cube-base prime. At every prime label p≥5 the same ℓ is still a retained witness. A contradiction there requires a different prime divisor of the p-labelled base in the forbidden set for the actual coefficients. No absolute height bound follows.

**Sources cited in the record** · [S089](../sources/s076.md#s089) [S453](../sources/s451.md#s453)

[Read the note](../../proofs/FreyWitnessFrobenius.md#mod-three-frobenius-at-a-prime-of-the-cube-base) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/mod-three-frobenius-at-the-forced-cube-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#mod-three-frobenius-at-a-prime-of-the-cube-base) — Computes the exact intersection, its globally oriented quotient and the local conjugacy classes for every primitive signed cubic normalization with full GL₂(F₃) image and ℓ&gt;3 dividing U, of any multiplicity. The published hypotheses supply each of these conditions at all the primes in J(U).
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cube_frobenius_digit, Beal.cube_frobenius_quaternion_coset` — Checks the sign for every triple of cubic character values with equal companion digits, and the quaternion-coset criterion for symplectic conjugacy to U(h) for all h and all determinant-one trace-two matrices over F₃. Multiplying by the central sign gives the other trace.
- **Reference** · [arxiv.org](<https://arxiv.org/html/1503.06449v1#S5>) — Fukuda–Yoshikawa, Proposition 3.10, Remark 3.13 and Theorem 5.1. With e₃(P,Q)=ζ₃, the shear Q↦Q+P acts on a cube root of the discriminant by multiplication by ζ₃.
- **Written argument · support** · [ConjugateHalfNorms.md](../../proofs/ConjugateHalfNorms.md#residue-degrees-at-the-actual-base-primes) — At a prime ℓ&gt;3 of valuation three the quartic projective field has a rational root locally. The other three local factors are given by the cubic resolvent.
- **Reference** · [kclpure.kcl.ac.uk](<https://kclpure.kcl.ac.uk/portal/files/100287607/2018_Bisatt_Matthew_David_1681190_ethesis.pdf#page=94>) — Bisatt, Lemmas 6.3.2–6.3.3, identifies the quaternion subgroup and the quotient field given by the cube roots of the elliptic discriminant for surjective mod-three image.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#forcing-the-incompatibility-for-every-target) — For p≥5 the proof can prescribe Kummer and residual Frobenius independently using the composition factors of SL₂(Fₚ). The argument at three requires a separate field-intersection check.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Does failure of the radical estimate force a prime that survives level lowering?](witness.md#cubic-primes-retained-on-the-radical-exceptions)
- [Does a rational half force a uniform radical bound below two thirds?](support.md#radical-bound-on-the-rational-half-branch)

**See also**

- [How do rational halves of the marked point determine the Frey mod-3 action?](modular.md#the-four-halves-determine-the-frey-mod-3-image)
- [What are the height, ideal norms and rational-prime contributions of the smaller products at the four conjugate halves?](cubes.md#quartic-half-norms-and-ramification)
- [Which primes can a retained odd prime forbid from dividing a designated power base?](witness.md#frey-forbidden-base-divisors)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="ramified-retained-primes-on-the-radical-exceptions"></a>

### On the radical exceptions, exactly which placements give a ramified odd prime retained at an actual label?

- **Setting** · Take any primitive A^r+B^s=C^u=H with positive nonunit bases and independently reduced labels (4 or an odd prime). Put R=rad(ABC), V=A^r B^s H and let M be the product of the two odd terms. Put δ=1 for nonsquare M and δ=2 for square M, and D=ℚ(√(M^(1/δ))). All placements, multiplicities and prime supports are allowed.
- **Additional condition** · For the exact classification assume H^103≤R^156. The auxiliary product and label-size criteria in the proof hold without this inequality.
- **Input** · Every counterexample has H≥2^80. On the specified radical branch the established partition leaves (3,5,7), (3,4,11) and the stated two-cube tail. [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition)
- **Input** · D is a real quadratic field in the Frey 8-division field. Some ℓ≥5 ramifies, and its odd ramified primes have multiplicity δ times an odd integer in M. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-quadratic-field-from-the-two-odd-terms)

**Conclusion under these assumptions**

On the radical branch, there are a prime ℓ≥5 dividing disc(D) and an actual prime label p≥5 with ℓ≠p and p∤vℓ(V) if and only if the presentation is outside the placement with even cube and odd labels 4 and 11. When the cube is even in (3,5,7), each odd power supplies such a prime at the other odd power's label.

**Argument**

For an odd-labelled odd term U^a=T^(δa), bound rad(T)^2 by T times the product of its simple primes. Remove 3 and the designated prime p and bound the other two actual bases by their powers of H. Use the cube-base theorem for an odd cube, the resulting quantitative bound in both orderings for the even cube in (3,5,7), and the exact support of D for odd fourth powers.

**Why it mattered in the search**

In the covered placements the same prime witnesses quadratic ramification and nontrivial residual inertia away from the designated characteristic. This supplies the companion-prime hypothesis of the existing forbidden-divisor theorem.

**What this argument left unresolved**

The result classifies a modular input, without proving existence or exclusion of a three-power equality in any placement. A forbidden divisor of the designated base and a universal overlap or a different argument outside the proved ranges remain open.

**Possible sources in related files** · [S089](../sources/s076.md#s089) [S099](../sources/s076.md#s099) [S125](../sources/s076.md#s125) [S137](../sources/s076.md#s137) [S151](../sources/s151.md#s151) [S152](../sources/s151.md#s152) [S157](../sources/s151.md#s157) [S164](../sources/s151.md#s164) [S184](../sources/s151.md#s184) [S211](../sources/s151.md#s211) [S218](../sources/s151.md#s218) [S226](../sources/s226.md#s226) [S270](../sources/s226.md#s270) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S316](../sources/s301.md#s316) [S325](../sources/s301.md#s325) [S331](../sources/s301.md#s331) [S332](../sources/s301.md#s332) [S336](../sources/s301.md#s336) [S339](../sources/s301.md#s339) [S341](../sources/s301.md#s341) [S442](../sources/s376.md#s442) [S453](../sources/s451.md#s453) [S457](../sources/s451.md#s457) [S459](../sources/s451.md#s459) [S465](../sources/s451.md#s465) [S466](../sources/s451.md#s466) [S484](../sources/s451.md#s484) [S539](../sources/s526.md#s539) [S590](../sources/s526.md#s590) [S595](../sources/s526.md#s595) [S597](../sources/s526.md#s597) [S603](../sources/s601.md#s603) [S613](../sources/s601.md#s613) [S618](../sources/s601.md#s618) [S645](../sources/s601.md#s645) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S766](../sources/s751.md#s766) [S768](../sources/s751.md#s768) [S769](../sources/s751.md#s769) [S789](../sources/s751.md#s789) [S803](../sources/s751.md#s803) [S837](../sources/s826.md#s837)

[Read the note](../../proofs/FreyWitnessFrobenius.md#when-a-ramified-odd-prime-survives-level-lowering) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/ramified-retained-primes-on-the-radical-exceptions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#when-a-ramified-odd-prime-survives-level-lowering) — Exhausts the radical placements. In the even-cube (3,5,7) case the products on the 5- and 7-terms exceed H^(153/910)/21 and H^(101/910)/15. In the exceptional placement every ramified prime lies on the 11-term. The odd-term product is nonsquare throughout the radical branch. Includes sufficient criteria without a radical restriction and the even-cube obstruction for variable p.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#a-cube-base-supplies-a-retained-prime) — On the radical branch each cube base supplies a product &gt; H^(1/10) of simple prime divisors away from 6rsu. When the cube is odd these primes also ramify in D.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.ramified_retained_simple_prime` — A simple factor of T has exact valuation δa in its term and this is prime to each distinct prime label p≥5, for δ=1,2.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.ramified_retained_radical_margins` — Checks the two rational margins for (3,5,7) and the constants at height 2^80.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.ramified_retained_fourth_mask` — Covers both possible ramified multiplicities in the fourth-power obstruction.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Must a quadratic subfield of the Frey 8-division field ramify at a prime at least five?](division.md#quadratic-ramification-at-a-forced-fourth-power-prime)
- [Which reduced signatures can escape the radical margin 1/156?](witness.md#reciprocal-radical-partition)
- [Does failure of the radical estimate force a prime that survives level lowering?](witness.md#cubic-primes-retained-on-the-radical-exceptions)

**Extends**

- [Must one ramified prime also survive level lowering at an exponent of the same equality?](division.md#ramified-quadratic-prime-retained-at-an-exponent)

<a name="retained-primes-from-large-exponent-products"></a>

### When do large exponent products force a prime that survives level lowering?

- **Setting** · Take any primitive positive A^r+B^s=C^u=H with reduced labels independently 4 or an odd prime. Choose any label p≥5 that is prime, write h for the least label different from p, and set λ&#95;p=ph/log H. The all-equal case is covered by Fermat. Allow repeated labels, all placements, all prime multiplicities and either radical regime.
- **Additional condition** · Take λ&#95;p≥10000 for existence of one witness. For the quantitative refinement take 0&lt;ε&lt;1 and λ&#95;p≥max(T₀(ε),32/ε²), where T₀ is the absolute threshold in the large-prime theorem. The equality determines λ&#95;p but need not make it large.
- **Input** · For each term with companion labels k,m, putting T=km/log H above an effective threshold forces the product of its prime powers at primes above T^(1/4) to be at least H^(1−ε). [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#large-prime-powers-when-the-companion-exponents-vary)

**Conclusion under these assumptions**

At λ&#95;p≥10000 a term N with label different from p supplies an odd prime ℓ≠p with p not dividing vℓ(N). For all sufficiently large λ&#95;p in terms of ε, some such N satisfies ∏ ℓ^vℓ(N)≥H^(1−ε), where the product is over primes ℓ dividing N with ℓ&gt;λ&#95;p^(1/4), ℓ∤2p and p not dividing vℓ(N).

**Argument**

The inequality vℓ(U)≤p/(λ&#95;p log ℓ) prevents cancellation in a vℓ(U) for a≠p. For a single p, witness failure would place the two other terms on the disjoint supports {2} and {p}, contradicting the strict dyadic bound. Choose a companion coprime to p for the large-prime theorem. For two occurrences factor x^p−z^p with z=±y. The cofactor is odd, has p-valuation at most one, and every other divisor prime is 1 mod p. These primes carry at least H^(1−1/p)/(2p) in full multiplicities when λ&#95;p log p≥1, since they exceed p.

**Why it mattered in the search**

The retained-prime hypothesis of the forbidden-divisor comparison holds at the designated exponent whenever ph≥10000 log H, with growing supports, arbitrary multiplicities and no radical or Wieferich condition. The product estimate uses the full valuations. Each such prime occurs once in the prime-to-p residual conductor.

**What this argument left unresolved**

For a single occurrence and 2≤λ&#95;p&lt;10000, failure requires exactly the two companion supports {2} and {p}. Smaller λ&#95;p can evade the valuation ceiling. For a repeated p, failure requires λ&#95;p log p&lt;1. Even when the witness is guaranteed, the designated base must avoid the resulting forbidden primes q. No divisor q of that base has been forced into this set. The full-multiplicity lower bound is not a lower bound of the same size for the squarefree conductor.

**Possible sources in related files** · [S013](../sources/s001.md#s013) [S015](../sources/s001.md#s015) [S089](../sources/s076.md#s089) [S091](../sources/s076.md#s091) [S099](../sources/s076.md#s099) [S119](../sources/s076.md#s119) [S157](../sources/s151.md#s157) [S158](../sources/s151.md#s158) [S161](../sources/s151.md#s161) [S165](../sources/s151.md#s165) [S192](../sources/s151.md#s192) [S195](../sources/s151.md#s195) [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S269](../sources/s226.md#s269) [S309](../sources/s301.md#s309) [S311](../sources/s301.md#s311) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S437](../sources/s376.md#s437) [S438](../sources/s376.md#s438) [S441](../sources/s376.md#s441) [S442](../sources/s376.md#s442) [S453](../sources/s451.md#s453) [S456](../sources/s451.md#s456) [S457](../sources/s451.md#s457) [S458](../sources/s451.md#s458) [S459](../sources/s451.md#s459) [S466](../sources/s451.md#s466) [S539](../sources/s526.md#s539) [S568](../sources/s526.md#s568) [S569](../sources/s526.md#s569) [S572](../sources/s526.md#s572) [S590](../sources/s526.md#s590) [S607](../sources/s601.md#s607) [S611](../sources/s601.md#s611) [S616](../sources/s601.md#s616) [S617](../sources/s601.md#s617) [S618](../sources/s601.md#s618) [S625](../sources/s601.md#s625) [S671](../sources/s601.md#s671) [S675](../sources/s601.md#s675) [S690](../sources/s676.md#s690) [S708](../sources/s676.md#s708) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S742](../sources/s676.md#s742) [S768](../sources/s751.md#s768) [S791](../sources/s751.md#s791) [S835](../sources/s826.md#s835) [S837](../sources/s826.md#s837)

[Read the note](../../proofs/FreyWitnessFrobenius.md#retained-primes-from-large-exponent-products) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/retained-primes-from-large-exponent-products.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#retained-primes-from-large-exponent-products) — Both thresholds for every choice and placement of the prime label, including the endpoint 10000, the signed sum and difference, and the single-label equivalence at λ&#95;p≥2 and the stronger existence result at λ&#95;p log p≥1 for a repeated p. Separates the original product, conductor exponents and the distinct prime forbidden from the designated base.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.retained_prime_valuation_ceiling, Beal.retained_prime_dyadic_threshold, Beal.retained_prime_signed_cofactor, Beal.retained_prime_cofactor_log_loss` — Checks indivisibility from the size ceiling, the strict dyadic contradiction, the exact p-valuation of the cyclotomic cofactor with either sign and the logarithmic loss bound 4/√p. The order-of-residue argument, cofactor size and application to the residual conductor are in the written proof.
- **Written argument · support** · [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#large-prime-powers-when-the-companion-exponents-vary) — Controls size with multiplicity at a growing prime cutoff in every placement. It makes no assertion about the valuations modulo a chosen label.
- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#a-height-restriction-from-the-even-term) — When the even base is a power of two, log H is less than 10000 times the product of the logarithms of the two odd bases, in either placement.
- **Written argument · support** · [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-catalan-cutoff-when-both-companion-exponents-vary) — The equal-companion case supplies a prime larger than the repeated odd exponent, by the sum or difference factorization and the primitive-divisor theorem.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#can-the-two-companion-powers-force-a-forbidden-divisor) — At any designated prime label at least five, an odd prime away from that label with indivisible multiplicity suffices as a witness for the forbidden-divisor theorem.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [How much of a term must come from large primes when the other two exponents grow?](support.md#large-prime-factors-with-varying-companion-exponents)

**See also**

- [Can all eligible exponents fail the prime-divisor test at once?](modular.md#simultaneous-singleton-witnesses)
- [Do the primes of one base give a height cutoff when the other two exponents coincide?](gaps.md#height-from-one-base-opposite-equal-exponents)
- [Does failure of the radical estimate force a prime that survives level lowering?](witness.md#cubic-primes-retained-on-the-radical-exceptions)
- [Which primes can a retained odd prime forbid from dividing a designated power base?](witness.md#frey-forbidden-base-divisors)

<a name="companion-power-rescalings-at-a-base-prime"></a>

### What can the independent companion roots change in a forced-divisor test modulo a prime?

- **Setting** · Choose a prime label p and positive companion base remainders k₁,k₂ after extracting pth powers. At a prime q≡1 mod p away from k₁k₂, compare signed wᵖ=A₁x^(pr)+A₂y^(ps) with A₁hᵖ+A₂kᵖ=wᵖ, Aᵢ the signed rth or sth power of the corresponding remainder.
- **Additional condition** · The two companion labels r,s are coprime for equality of all possible zero-coordinate patterns. The value of the designated unit mod q is allowed to vary.

**Conclusion under these assumptions**

The powered and compressed reductions have the same possible sets of vanishing coordinates. A primitive axis point w=0 exists exactly for equal coefficient cosets D modulo J=(Fq×)ᵖ. In that case all primitive points have w=0 exactly when D avoids &#91;(1+h)⁻¹&#93; for h∈J∪{0}, h≠−1. For arbitrary r,s the extra condition to scale two nonzero compressed roots h,k is h/k∈(Fq×)^gcd(r,s). In the coprime case every good q≥p⁴ admits an all-unit point over ℚ&#95;q, so a local forced q≡1 mod p satisfies p&lt;q&lt;p⁴.

**Argument**

Scale both compressed roots and the designated root by one finite-field unit, using CRT in the exponents. Classify the axis and unit cases by the ratio of the companions. Apply the curve Weil bound to the smooth compressed plane curve and Hensel in w at an all-unit point.

**Why it mattered in the search**

Locates exactly which information from the outside powers can force divisibility uniformly from the coefficients. A same-prime exclusion still needs the actual modular comparison.

**What this argument left unresolved**

A common finite-field scaling may change a specified unit w and need not preserve global primitivity. The exact integer norm keeps only the even Beal power globally. The exact sum with a genuine reciprocal pair has the square norm locally at the tested places and multiplicity gcd one globally; no quality bound is asserted on these controls.

**Possible sources in related files** · [S283](../sources/s226.md#s283) [S331](../sources/s301.md#s331) [S481](../sources/s451.md#s481) [S487](../sources/s451.md#s487) [S539](../sources/s526.md#s539) [S695](../sources/s676.md#s695) [S747](../sources/s676.md#s747) [S797](../sources/s751.md#s797)

[Read the note](../../proofs/ForcedFreyDivisor.md#which-coefficients-force-a-divisor) · [Computation (supporting steps)](../../scripts/verify_forced_frey_divisor.py) · [Source record (JSON)](../records/companion-power-rescalings-at-a-base-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ForcedFreyDivisor.md](../../proofs/ForcedFreyDivisor.md#which-coefficients-force-a-divisor) — Zero-coordinate criterion including an outside base divisible by q, signs, fourth-power companions, and the repeated-label qualification. The genus and the three coordinate lines give the finite p⁴ cutoff.
- **Written argument · support** · [ForcedFreyDivisor.md](../../proofs/ForcedFreyDivisor.md#what-a-finite-local-test-can-miss-on-the-square-branch) — For every p&gt;11 and every prescribed finite test set, primitive exact square norms admit both intended power tests and reciprocal valuations on the same terms. An exact perturbation retains two global powers and their two witnesses with no order-class divisor on either genuine base; the third term has maximal exponent one.
- **Computation · support** · [verify_forced_frey_divisor.py](../../scripts/verify_forced_frey_divisor.py) — All common cosets in one field, coprime and repeated exponents in a cyclic group, and a certified square-norm and exact two-power control.
  - F₄₇, a cyclic group of order 84, and p=13, r=59, s=61 with test primes 2,3,5,7,11,13,53 and the constructed prime V; valuation checks at 17 and 41.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_forced_frey_divisor.py
```

</details>

**See also**

- [Can the three powers force a prime on the designated base that its Frey curve rules out?](witness.md#forced-base-prime-incompatible-with-modular-comparison)
- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](cubes.md#base-divisor-congruent-to-one-modulo-its-exponent)

<a name="fifth-power-row-at-the-forced-prime-eleven"></a>

### Does the forced prime 11 eliminate the signed fifth-power row at its original depths?

- **Setting** · Nonzero signed integers A,B,C with A⁵+125B⁵=18C⁵, pairwise coprime terms, and 2|C. In a primitive Beal placement the even term's original label forces this last condition and its depth at 3 forces 3|C.
- **Input** · Weight-two level lowering for an odd modular absolutely irreducible ordinary or flat residual representation, including the extra characteristic factor when it is nonflat. [mat.puc-rio.br](<https://mat.puc-rio.br/~nicolau/olimp/Wiles.pdf#page=61>)

**Conclusion under these assumptions**

There is no such signed solution, in any height placement. The same 11 forced to divide A by addition gives a trace incompatible with every target at the exact level 30 in characteristic five.

**Argument**

Normalize the Frey curve at 2, retain 3 and treat multiplicative nonflat 5 at the characteristic. Prove new dimension one with the genus and oldspace formulas. Count on the conductor-30 reference at 11.

**Why it mattered in the search**

Eliminates this coefficient row, at all heights and for every original companion label it admits. Its tame multiplier tests at 2 and 3 also disagree.

**What this argument left unresolved**

The bare equation with C odd has dyadic depth one. Other rows and unrestricted Beal equalities are outside this calibration.

**Sources cited in the record** · [S481](../sources/s451.md#s481)

[Read the note](../../proofs/ForcedFreyDivisor.md#the-level-and-the-fifth-power-calibration) · [Lean (supporting steps)](../../lean/ForcedFreyDivisor.lean) · [Computation (supporting steps)](../../scripts/verify_forced_frey_divisor.py) · [Source record (JSON)](../records/fifth-power-row-at-the-forced-prime-eleven.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ForcedFreyDivisor.md](../../proofs/ForcedFreyDivisor.md#the-level-and-the-fifth-power-calibration) — All signs, all extra multiples of five in the depths, irreducibility, finite flatness criterion, character and exact level, and ordinary trace contradiction.
- **Lean · support** · [ForcedFreyDivisor.lean](../../lean/ForcedFreyDivisor.lean) `Beal.ForcedFreyDivisor.calibration` — All 11³ signed residue triples for the displayed row.
- **Lean · support** · [ForcedFreyDivisor.lean](../../lean/ForcedFreyDivisor.lean) `Beal.ForcedFreyDivisor.calibration_affine_count` — The reference has eleven affine points at 11.
- **Lean · support** · [ForcedFreyDivisor.lean](../../lean/ForcedFreyDivisor.lean) `Beal.ForcedFreyDivisor.calibration_trace` — Both traces ±12 differ from zero modulo five.
- **Computation · support** · [verify_forced_frey_divisor.py](../../scripts/verify_forced_frey_divisor.py) — Genus at all divisors of 30, the old contribution, residues and the reference point count.
  - All positive divisors of 30 and all residues and affine pairs modulo 11.

Recorded checks from the repository root

```sh
lean lean/ForcedFreyDivisor.lean
python3 -B scripts/verify_forced_frey_divisor.py
```

</details>

**Uses**

- [Can the three powers force a prime on the designated base that its Frey curve rules out?](witness.md#forced-base-prime-incompatible-with-modular-comparison)

**See also**

- [When does a height-to-radical bound force reciprocal witnesses on one pair with the forward witness away from its label?](witness.md#reciprocal-witnesses-at-bounded-radical-quality)

<a name="forced-divisors-for-three-varying-prime-labels"></a>

### Can one prime force and contradict divisibility on the same base with three unbounded prime labels?

- **Setting** · Signed additive relations among pairwise coprime positive nonunit terms, in any height placement.
- **Additional condition** · The base on the p-labelled term is w. The two other bases are 2ᵗ·3·xᵖ and 5·yᵖ. All other primes, their number and their valuations in x,y,w are unrestricted subject to primitivity. The companion prime labels belong to the selected residue classes.
- **Input** · A positive lower proportion of primes q have largest prime factor of q−1 greater than q^(3/5). [numdam.org](<https://www.numdam.org/article/AST_1987__147-148__79_0.pdf#page=10>)
- **Input** · Bounded index for the torsion images of a fixed non-CM elliptic curve, used with Chebotarev. [wstein.org](<https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf#page=2>)

**Conclusion under these assumptions**

For infinitely many distinct p one can enumerate q≡1 mod p, 1≤t&lt;p and nonzero r₀,s₀ mod p such that for all independently chosen distinct primes r,s&gt;q in those classes, the terms wᵖ,(2ᵗ3xᵖ)ʳ,(5yᵖ)ˢ admit no primitive signed equality. The coefficients pass the three-place multiplier equalities, have primitive q-adic points, and force q|w whereas the sole modular target excludes q there. With t=0 an analogous choice works with fixed coefficients 3,5 and the even term in any position, without the multiplier-passage assertion. At the successful p, any distinct prime labels 7≤r,s&lt;p can instead be prescribed by choosing the three coefficient multiplicities at 2,3,5 to have the same powered residues.

**Argument**

Combine the shifted-prime lower bound, elementary order estimates and the density-zero fixed traces of one curve. Choose a coefficient coset outside the sums permitted for w a unit. A quadratic character sum selects depth residues passing the three tame comparisons. At the same q the Tate trace contradicts the unique level-30 form. For a prescribed p the selection can be checked over the finite range 4q&lt;(p−2)².

**Why it mattered in the search**

Gives an all-height ordinary-trace contradiction with three varying prime labels and arbitrary additional prime factors in the underlying roots. The general retained witness in H≤R⁵ does not specify these coefficients.

**What this argument left unresolved**

General inputs may have different coefficient cosets or additional retained level primes. The method gives neither such a q at every prescribed p nor a contradiction for arbitrary H≤R⁵. At large p the radical size alone already prevents (3) in that quality range. Pairing-defined forbidden-set membership is not needed for the ordinary trace contradiction.

**Sources cited in the record** · [S695](../sources/s676.md#s695) [S797](../sources/s751.md#s797)

[Read the note](../../proofs/ForcedFreyDivisor.md#a-family-with-three-varying-prime-labels) · [Computation (supporting steps)](../../scripts/verify_forced_frey_divisor.py) · [Source record (JSON)](../records/forced-divisors-for-three-varying-prime-labels.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ForcedFreyDivisor.md](../../proofs/ForcedFreyDivisor.md#a-family-with-three-varying-prime-labels) — Positive-proportion supply of auxiliary primes q, unbounded characteristic p, nonempty label progressions and the complete trace contradiction on (3) and the fixed-coefficient variant. The retained split signs admit local matches with the common multiplier, and matching coefficient residues also permits p to be largest.
- **Reference** · [JointMultiplicities.md](../../proofs/JointMultiplicities.md#why-one-isomorphism-constrains-three-primes) — Exact three-place multiplier condition at level 30.
- **Computation · support** · [verify_forced_frey_divisor.py](../../scripts/verify_forced_frey_divisor.py) — One finite-field replay of the variable construction, including all common coefficient cosets, the three multiplier classes, and the trace.
  - q=47, p=23, t=17, (r₀,s₀)=(6,1) modulo 23; all 23 common cosets.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_forced_frey_divisor.py
```

</details>

**Uses**

- [What can the independent companion roots change in a forced-divisor test modulo a prime?](witness.md#companion-power-rescalings-at-a-base-prime)

**Extends**

- [Can the three powers force a prime on the designated base that its Frey curve rules out?](witness.md#forced-base-prime-incompatible-with-modular-comparison)

**See also**

- [Does the forced prime 11 eliminate the signed fifth-power row at its original depths?](witness.md#fifth-power-row-at-the-forced-prime-eleven)

<a name="companion-root-orders-at-a-designated-base"></a>

### Which unit supplies the p-part of the two companion roots at a p-labelled base?

- **Setting** · In any primitive positive three-nonunit-power equality, designate any term w^p for any prime p≥5 dividing its maximal exponent. Write the two companions as u^a,v^b with maximal exponents, put h=gcd(a,b), n=w/p^v&#95;p(w), and choose bi+aj=h.
- **Input** · Fermat's last theorem excludes p dividing both a and b. [annals.math.princeton.edu](<https://annals.math.princeton.edu/1995/141-3/p01>)

**Conclusion under these assumptions**

Put U=u^(a/h) and V=v^(b/h). For either η=±1 the gcd of w^p and Φ&#95;p(U,ηV) is p exactly when p divides w and U≡ηV mod p, and is one otherwise. In the units modulo n^p the Sylow p-subgroup of ⟨−1,u,v⟩ equals that of ⟨u^i v^j⟩. It is nontrivial exactly when p divides the order of that unit modulo rad(n). Rational pth roots of the same unit coincide on each generic component and at any order to which their pth powers agree. A homogeneous Φ&#95;p of two coprime Laurent polynomials has no common component with the signed binomial. Both formula obstructions persist with the extra square classes on G=2.

**Argument**

Use a unimodular change of exponents. Its first coordinate has order dividing 2h. With the optional square classes its gth power is a signed {2,3}-unit, with p prime to g. The component constants split a separable binomial over an unramified extension at p, excluding primitive pth roots of unity. Simple-root uniqueness handles finite thickenings.

**Why it mattered in the search**

Specifies what a global argument using the companion roots must prove at the actual base. It applies at every height, including a least counterexample, to every sign and every available prime label.

**What this argument left unresolved**

The order of the Bézout unit at the integer specialization can acquire a p-factor. The full unit group can also contain p-torsion outside the subgroup generated by the companion roots. A forced occurrence of either kind remains open.

**Sources cited in the record** · [S005](../sources/s001.md#s005)

[Read the note](../../proofs/BaseDivisorOrders.md#the-order-supplied-by-the-companion-roots) · [Source record (JSON)](../records/companion-root-orders-at-a-designated-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BaseDivisorOrders.md](../../proofs/BaseDivisorOrders.md#the-order-supplied-by-the-companion-roots) — Proves both signed integer gcds, including the exact first valuation at p, computes the subgroup on the actual prime-to-p modulus, and proves the rational-function obstruction component by component. After the extra square extractions the p-parts of the coefficient and of the new Bézout unit generate the corresponding subgroup.

</details>

**Extends**

- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](cubes.md#base-divisor-congruent-to-one-modulo-its-exponent)

<a name="forced-base-prime-incompatible-with-modular-comparison"></a>

### Can the three powers force a prime on the designated base that its Frey curve rules out?

- **Setting** · A least-height primitive positive equality X+Y=H in three nonunit whole powers, with every available reduced label (4 or an odd prime) and unrestricted prime support. R=rad(XYH). Each choice w^p uses an actual label on a whole term.
- **Additional condition** · For the first test assume H≤R^5. No general bound of this form has been established.
- **Input** · In this range some p≥5 has a retained companion prime ℓ≥5 away from p. When H≤R³, or G=2 and H≤R⁵, the same pair supplies a prime on w of multiplicity indivisible by the companion label. A retained odd prime at 3 is also permitted for the modular comparison. [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#two-ranges-with-a-reciprocal-pair)

**Proposed statement left undecided**

For every such least equality in the stated range, some designation w^p with p≥5 prime and an odd retained ℓ≠p on a companion admits an auxiliary prime q≡1 mod p. For that choice the three whole powers force q|w, and every modular target for that equality is incompatible at q by its trace or by comparison of the pairing multiplier there and at ℓ.

**What was tried**

Audit the exact level of the signed fifth-power row, then characterize which reductions of the compressed coefficients force a designated base divisor. Select infinitely many auxiliary primes and independent companion label progressions for the unique level-30 target. Test the scope on exact primitive square norms and sums retaining a genuine reciprocal pair.

**Why it mattered in the search**

Such a contradiction would exclude every least counterexample with H≤R⁵. A result restricted to an explicit family of coefficient patterns would exclude only that family. Larger H relative to R would still require an argument.

**What this argument left unresolved**

H≤R⁵ supplies a witness. No argument forces the two actual coefficient cosets into the required relation at a prime whose trace excludes every target for the same designation when the retained level varies. Formula (1) explains why reinstating coprime companion labels in the same residue test cannot supply that step. The proved trace exclusion does not imply pairing-defined forbidden-set membership.

**Possible sources in related files** · [S005](../sources/s001.md#s005) [S015](../sources/s001.md#s015) [S283](../sources/s226.md#s283) [S331](../sources/s301.md#s331) [S481](../sources/s451.md#s481) [S487](../sources/s451.md#s487) [S539](../sources/s526.md#s539) [S603](../sources/s601.md#s603) [S609](../sources/s601.md#s609) [S614](../sources/s601.md#s614) [S645](../sources/s601.md#s645) [S695](../sources/s676.md#s695) [S747](../sources/s676.md#s747) [S769](../sources/s751.md#s769) [S797](../sources/s751.md#s797)

[Catalogue entry](../../research/catalogue/part-01.md#a-forced-prime-on-the-designated-base) · [Related note](../../proofs/BaseDivisorOrders.md) · [Source record (JSON)](../records/forced-base-prime-incompatible-with-modular-comparison.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-01.md](../../research/catalogue/part-01.md#a-forced-prime-on-the-designated-base) — The initial residue and point-count observations for p=5, q=11. The exact level and all original placements are now proved in the linked calibration.
- **Counterexample · support** · [part-01.md](../../research/catalogue/part-01.md#a-witness-away-from-the-prime-label-on-a-detecting-pair) — Both witnesses and H≤R³ hold while 5 and 13 both miss the residue condition modulo 7. The third term is a square of maximal exponent two.
  - 1414³+2213459²=65⁷, with ℓ=101 on the cube and q=5 on 65.
- **Reference** · [BaseDivisorOrders.md](../../proofs/BaseDivisorOrders.md#the-order-supplied-by-the-companion-roots) — The signed cyclotomic companion factors meet w^p only in 1 or p.
- **Written argument · support** · [ForcedFreyDivisor.md](../../proofs/ForcedFreyDivisor.md#the-level-and-the-fifth-power-calibration) — A⁵+125B⁵=18C⁵ with pairwise coprime terms and 2|C is impossible at every height. The original power requires 2|C; nonflat 5 gives exact level 30, with a single rational form.
- **Written argument · support** · [ForcedFreyDivisor.md](../../proofs/ForcedFreyDivisor.md#a-family-with-three-varying-prime-labels) — At infinitely many distinct p, a coset forces q|w in specified whole-power families with arbitrary additional factors. At the same q every minimal target has incompatible trace. A version passes the three-place multiplicity test. The conclusion uses the coefficient placement and level.
- **Written argument · support** · [ForcedFreyDivisor.md](../../proofs/ForcedFreyDivisor.md#which-coefficients-force-a-divisor) — For coprime companion labels the extra roots do not change which coordinates can vanish modulo q. The surviving test is an explicit condition on the common coefficient coset. Weil's bound on the compressed curve restricts locally forced primes to p&lt;q&lt;p⁴.
- **Written argument · support** · [ForcedFreyDivisor.md](../../proofs/ForcedFreyDivisor.md#what-a-finite-local-test-can-miss-on-the-square-branch) — On exact primitive square norms at any p&gt;11, both intended odd power tests and reciprocal valuations can hold at a prescribed finite set, although both odd terms have maximal global exponent two. The perturbed exact primitive sum retains a genuine reciprocal pair and misses only the third global power, at multiplicity gcd one. Neither construction assumes H≤R⁵.

</details>

**Uses**

- [When does a height-to-radical bound force reciprocal witnesses on one pair with the forward witness away from its label?](witness.md#reciprocal-witnesses-at-bounded-radical-quality)

**See also**

- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)
- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](cubes.md#base-divisor-congruent-to-one-modulo-its-exponent)

<a name="order-prime-on-a-reciprocally-witnessed-square-branch-base"></a>

### On the square branch, must a base with reciprocal witnesses have a prime divisor congruent to one modulo its exponent?

- **Setting** · Choose a primitive positive equality X+Y=H in nonunit whole powers of least height among all such equalities over all independently varying reduced exponents, each 4 or an odd prime. Put R=rad(XYH) and G equal to the gcd of the valuations of XYH at its prime factors above three.
- **Additional condition** · Assume G=2 and H≤R^5. No prescribed coefficient, prime divisor of a base, label, norm orientation or modular target is part of the setting.
- **Input** · Some two terms w^p and U^e admit primes ℓ,t≥5 with ℓ|U, ℓ≠p, p∤v&#95;ℓ(U^e), t|w and e∤v&#95;t(w^p), where p≥5 is an actual prime label. This holds at every height in the stated radical range. [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md)

**Proposed statement left undecided**

For every such least equality, there exists a designation w^p with a reciprocal pair as specified, and a prime d dividing that same w with d≡1 mod p. The prime d may coincide with its reverse witness t.

**What was tried**

Test whether the two simultaneous global companion power identities in an applicable quadratic norm factorization force p-torsion in the units modulo the prime-to-p part of w. Track the explicit Bézout unit from the companion roots, all placements and signs, and which integer each primitive divisor actually divides. A result for a special choice of principal generator or base must state how that choice is obtained.

**Why it mattered in the search**

This would force the necessary residue class on a base with a retained companion prime and both original powers on the companions. A contradiction needs the Frobenius at an actual divisor of that base to exclude every allowed modular target. The nonsquare case and heights outside the stated range still require arguments.

**What this argument left unresolved**

At some genuine reciprocal designation, force p to divide the order of the computed scalar at a prime of the base, or force that prime to be one modulo p independently of the subgroup. The missing input must use the global coordinate powers beyond the local norm comparisons. No counterexample to the stated existential claim was obtained. Even a qualifying base divisor would need forbidden Frobenius for the same designation.

**Possible sources in related files** · [S005](../sources/s001.md#s005) [S015](../sources/s001.md#s015) [S263](../sources/s226.md#s263) [S283](../sources/s226.md#s283) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S332](../sources/s301.md#s332) [S481](../sources/s451.md#s481) [S487](../sources/s451.md#s487) [S539](../sources/s526.md#s539) [S574](../sources/s526.md#s574) [S603](../sources/s601.md#s603) [S609](../sources/s601.md#s609) [S614](../sources/s601.md#s614) [S645](../sources/s601.md#s645) [S695](../sources/s676.md#s695) [S747](../sources/s676.md#s747) [S769](../sources/s751.md#s769) [S797](../sources/s751.md#s797)

[Catalogue entry](../../research/catalogue/part-01.md#an-order-condition-on-a-base-with-reciprocal-witnesses) · [Related note](../../proofs/BaseDivisorOrders.md) · [Computation (supporting steps)](../../scripts/verify_witnessed_base_orders.py) · [Source record (JSON)](../records/order-prime-on-a-reciprocally-witnessed-square-branch-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [BaseDivisorOrders.md](../../proofs/BaseDivisorOrders.md#the-order-supplied-by-the-companion-roots) — Existence of a divisor in the required residue class is equivalent to p-torsion in the full unit group modulo the prime-to-p part of w. The generated subgroup has an explicit unit controlling its p-part. Its order after specialization is unknown.
- **Written argument · support** · [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#the-exact-power-test) — In the principal quadratic descent the two higher powers impose simultaneous exact conditions on the complementary factors. Primitive divisors in the norm-one group need not belong to the designated base.
- **Written argument · support** · [ForcedFreyDivisor.md](../../proofs/ForcedFreyDivisor.md#what-a-finite-local-test-can-miss-on-the-square-branch) — The exact square norms can pass any prescribed finite tests for the two extra odd powers while the even base avoids the desired residue class. These controls do not have all three global powers or a stipulated height-to-radical bound.
- **Written argument · support** · [WitnessedBaseOrders.md](../../proofs/WitnessedBaseOrders.md) — Computes the companion-root p-subgroup and both conjugate ratios in each possible designation. The same primitive norm seed passes both local companion powers on its whole odd designated base, with the two numerical witness depths, for independently varying intended labels. The even term fails globally.
- **Computation · support** · [verify_witnessed_base_orders.py](../../scripts/verify_witnessed_base_orders.py) — Checks G=2, H&lt;R⁵, depths 6 and 14, both local powers, their four adjusted complementary factors, the real norm root and global cofactor failures at 13 and 281. Only the designated power is globally genuine.
  - γ=(3+125√−2)², index 7, intended companion labels 3 and 11, modulus 5¹² and the complete term 31259¹⁴.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_witnessed_base_orders.py
```

</details>

**Uses**

- [When does a height-to-radical bound force reciprocal witnesses on one pair with the forward witness away from its label?](witness.md#reciprocal-witnesses-at-bounded-radical-quality)

**See also**

- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](cubes.md#base-divisor-congruent-to-one-modulo-its-exponent)
- [Which unit supplies the p-part of the two companion roots at a p-labelled base?](witness.md#companion-root-orders-at-a-designated-base)
- [Can the three powers force a prime on the designated base that its Frey curve rules out?](witness.md#forced-base-prime-incompatible-with-modular-comparison)
- [If every pair test fails, does a term prime to six have a prime exponent with a different witness prime?](modular.md#retained-companion-prime-when-all-three-pair-tests-fail)
- [Which orders do the companion roots and the two quadratic norm ratios supply on the designated base?](witness.md#companion-root-subgroup-in-the-two-square-norms)

<a name="simultaneous-power-congruences-at-the-primes-of-three-bases"></a>

### Can all base primes admit a local power at full depth on a composite designated summand when every eligible base misses the required divisor?

- **Setting** · Take any prime p≥7 other than 11 and 37, any integer k≥3, and W=92=2²·23. These are control inputs. They are not imposed on a hypothetical counterexample.

**Conclusion under these assumptions**

There are arbitrarily large distinct primes r,s&gt;max(37,p,k) with M=37^r−5^s&gt;W^p, M≡W^p mod W^p(2·5·23·37)^k, and v&#95;11(M)=1. The maximal exponents of 5^s,W^p,37^r are s,p,r and each base misses the one residue class modulo its own exponent. The exact primitive sum 5^s+M=37^r has two global powers and M is locally a pth power at all four prescribed primes, including 23 when p=23.

**Argument**

Compute the orders of 5,37 and the signed coefficient at the four base primes. Their discrete logarithms give compatible reduced progressions on r and s. Dirichlet supplies primes in both, with the required real ordering. Impose an exponent residue modulo five that forces exactly one factor of eleven in M.

**Why it mattered in the search**

Even with multiplicity gcd one, the full designated summand and an arbitrarily prescribed finite precision at the other base primes are compatible with the absence of all three desired divisors. This establishes a limit of the residue test on a weaker class than genuine three-power equalities.

**What this argument left unresolved**

The even summand of the exact sum has maximal exponent one. The construction leaves the assertion for three global powers, and the additional retained-prime and Frobenius conditions, undecided.

**Sources cited in the record** · [S015](../sources/s001.md#s015)

[Read the note](../../proofs/BaseDivisorOrders.md#a-simultaneous-integer-control) · [Computation (supporting steps)](../../scripts/verify_base_divisor_orders.py) · [Source record (JSON)](../records/simultaneous-power-congruences-at-the-primes-of-three-bases.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BaseDivisorOrders.md](../../proofs/BaseDivisorOrders.md#a-simultaneous-integer-control) — Lifts the four congruences for every stated p,k, verifies the exponent overlaps and computes v&#95;11(M) and the local pth roots.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/0808.1408>) — Dirichlet's theorem gives arbitrarily large primes in each reduced progression for fixed p,k.
- **Computation · support** · [verify_base_divisor_orders.py](../../scripts/verify_base_divisor_orders.py) — Proves primality of both 387-bit companion labels using the factor 7^72 of each label minus one. Replays the simultaneous congruence modulo 2^49·5³·23^26·37³ and obtains M≡110 mod 121. Also checks the base-65 factorization and retained prime.
  - Group generators at 2,5,23,37 and the first valuation test at 11. One complete specialization p=23,k=3 and the earlier signed example with base 65.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_base_divisor_orders.py
```

</details>

**Extends**

- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](cubes.md#base-divisor-congruent-to-one-modulo-its-exponent)

<a name="finite-odd-witness-failures-outside-three-small-label-pairs"></a>

### Which pairs of smallest labels can occur along unbounded heights without a companion witness of odd multiplicity?

- **Setting** · X+Y=H is positive, primitive and in three nonunit powers. Put T=XYH, R=rad(T). A witness pairs a whole prime label p≥5 with a prime ℓ≥5 on another term such that ℓ≠p and vℓ(T) is odd and indivisible by p.
- **Additional condition** · Assume H≤R³, no such witness for any actual whole-power designation, and the availability of a reduced presentation whose two smallest labels are outside (3,3), (3,4), (4,5). Allow all other labels, supports and placements.
- **Input** · All-large presentations supply the witness at H≤R³. In the mixed (3,p,q), (4,p,q) rows failure requires H^g&lt;6pq, with g=2/3−1/j−1/p−1/q, and j respectively 3, 2. [OddCompanionWitness.md](../../proofs/OddCompanionWitness.md#bounds-from-the-three-terms)

**Conclusion under these assumptions**

Every such presentation has largest label below 1024. Only finitely many distinct heights of such failures exist. Equivalently, if failure persists along heights tending to infinity in H≤R³, eventually every reduced presentation has smallest pair (3,3), (3,4) or (4,5).

**Argument**

Order the two distinct large labels p&lt;q in a mixed row. For a cube with p≥5 or a fourth with p≥7, g≥1/42−1/1024 once q≥1024. At t=log₂H≥q the exponential 2^(tg) exceeds 6t². This excludes failure there. Apply fixed-signature Darmon–Granville finiteness to the finitely many smaller labels and all three height placements, using their actual coprime roots and coefficient one.

**Why it mattered in the search**

Outside these three smallest-label pairs the common-inertia prime is guaranteed for a single equality whenever the largest label is at least 1024, and at all but finitely many heights even with bounded labels. This allows isolated failures and leaves the three indicated families open.

**What this argument left unresolved**

The finite set can contain an isolated least counterexample. Fixed-signature finiteness supplies no effective maximum height for the outstanding nonpositive-gap signatures. The (3,3), (3,4), (4,5) families with a growing third label remain subject to the signed restrictions in the proof.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Read the note](../../proofs/OddCompanionWitness.md#what-remains-in-the-cubic-range) · [Computation (supporting steps)](../../scripts/verify_odd_companion_witness.py) · [Source record (JSON)](../records/finite-odd-witness-failures-outside-three-small-label-pairs.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OddCompanionWitness.md](../../proofs/OddCompanionWitness.md#what-remains-in-the-cubic-range) — Uniform largest-label cutoff and finite-height corollary for any presentation outside the three exceptional pairs. Hyperbolicity and properness use the actual three powers. The proof gives an effective exceptional-height bound in the positive-gap rows and qualitative finiteness on the complement.
- **Computation · support** · [verify_odd_companion_witness.py](../../scripts/verify_odd_companion_witness.py) — Checks t(1/42−1/t)&gt;23 and 2^23&gt;6t² at 1024. The written monotonicity argument accounts for all larger t.
  - The rational lower bound 1/42 before subtracting 1/q and the single endpoint t=1024.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville Theorem 2 for proper integer solutions of a fixed hyperbolic signature with fixed nonzero coefficients. Each ordering here has coefficient magnitudes one and pairwise coprime roots.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_odd_companion_witness.py
```

</details>

**Uses**

- [In which height ranges do the three powers force one off-characteristic prime of odd multiplicity indivisible by a companion label?](witness.md#joint-odd-witness-in-radical-and-large-label-ranges)

**See also**

- [Can one prime satisfy both multiplicity tests when the height is at most the cube of the radical?](squares.md#odd-multiplicity-witness-away-from-a-companion-exponent)

<a name="joint-odd-witness-in-radical-and-large-label-ranges"></a>

### In which height ranges do the three powers force one off-characteristic prime of odd multiplicity indivisible by a companion label?

- **Setting** · X+Y=H is a positive primitive sum in three nonunit integer powers. Write T=XYH and R=rad(T). Allow any reduced presentation and all signs upon rearrangement. Supports, depth, the even term's location and the number of presentations are free.
- **Additional condition** · For the existence conclusion take the stated relation between H and R for any one available presentation. The necessary inequalities under failure have no added height assumption.
- **Input** · The verified height floor is H≥2^80. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)
- **Input** · At most one whole term is fourth. Published signed classifications remove all-small presentations, repeated large primes with a cube or fourth companion, and force p≥11 at (3,4,p) and p&gt;10^9 at (3,3,p). [OddCompanionWitness.md](../../proofs/OddCompanionWitness.md#bounds-from-the-three-terms)

**Conclusion under these assumptions**

Some whole prime label p≥5 and a prime ℓ≥5 on another term have ℓ≠p, vℓ(T) odd, and p∤vℓ(T) whenever H≤R^(11/6). For presentations with three large prime labels the range extends to H≤R^(25/8), and for three distinct ones to H≤R^4. For (3,p,q), (4,p,q), (3,3,p) the respective exponents are 5/2, 2 and 5/2, with p,q distinct large primes when both are shown. At H≤R³ any failure in a mixed row with distinct p,q and 1/j+1/p+1/q&lt;2/3 has H&lt;2^65536, with j=3 or 2 for a cube or fourth respectively. In the two-cube row failure there implies (v₁v₂)^(p−2)&lt;2p rad(Z)², where Z^p is the third term and v&#95;i contains the entire p-th root of the odd depths on cube base i outside 6p.

**Argument**

At each prime of odd valuation, every eligible prime label other than the residue characteristic must divide its valuation under failure. In rad(A)²≤A J(A), keep each prime dividing the base A exactly once in J. A simple prime above three cannot avoid two distinct large labels different from the base label. Bound the remaining actual simple-prime product by 6, 6pq, 2p or 6p as appropriate and use the height floor with moving p,q≤log₂H. Use 3|Z and exact dyadic depth one on one cube base to give the two-cube prefactor 2p^δ, where δ=1 precisely if p divides a cube base exactly once. Retain the full depth from the p-power components on both cubes.

**Why it mattered in the search**

In these ranges an individual Beal equality supplies one place with inertia of orders two and p on the classical Frey curve's 4- and p-torsion. In particular a least counterexample through cubic radical height with three large prime labels supplies it even if a label repeats. Further input would be needed to exclude the equality.

**What this argument left unresolved**

Outside these ranges the exact simple-prime inequality can lack the positive reciprocal gap needed at H≤R³. Finite mixed height ranges remain unchecked. In the single-eligible-label case the odd multiplicities on a cube base away from 6p can themselves be multiples of p, with all remaining multiplicities there even. The signed equalities with these restrictions and freely varying Z have not been excluded. No forbidden base divisor is forced by the two inertia calculations.

**Sources cited in the record** · [S270](../sources/s226.md#s270) [S603](../sources/s601.md#s603)

[Read the note](../../proofs/OddCompanionWitness.md#bounds-from-the-three-terms) · [Lean (supporting steps)](../../lean/OddCompanionWitness.lean) · [Computation (supporting steps)](../../scripts/verify_odd_companion_witness.py) · [Source record (JSON)](../records/joint-odd-witness-in-radical-and-large-label-ranges.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OddCompanionWitness.md](../../proofs/OddCompanionWitness.md) — Exact divisibility criterion for all whole labels, all six possible presentation types, strict inequalities, absorption of moving-label factors, the mixed cutoff and the sharper condition on both cube bases. Includes every placement and arbitrary extra powers in the bases.
- **Lean · support** · [OddCompanionWitness.lean](../../lean/OddCompanionWitness.lean) `Beal.OddCompanionWitness.two_labels` — Checks incompatibility of two distinct exceptional labels, the valuation doubling step, the disjoint local square and p-power decomposition, the five height-floor margins and the saving for each prime in the two-cube condition. The global radical proof and the signed classification inputs are written.
- **Computation · support** · [verify_odd_companion_witness.py](../../scripts/verify_odd_companion_witness.py) — Exact integer and fraction comparisons certify the constants after the written monotonicity reductions. No candidate heights or exponent signatures were searched.
  - The five rational height-floor margins, analytic endpoint at 128 for the two-cube row, exact mixed-pair boundaries and the endpoints t=65536 and 1024.
- **Written argument · support** · [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#explicit-subranges) — For every positive subcritical reciprocal gap with the permitted root indices the gap is at least 1/1806.
- **Reference** · [perso.imj-prg.fr](<https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2>) — Darmon–Merel Main Theorem (2)–(3), including Poonen's small cases and the now-proved modularity hypothesis for a cube. Apply to two like signed odd powers with square or cube target.
- **Reference** · [doi.org](<https://doi.org/10.1016/j.jalgebra.2009.03.010>) — Chen–Siksek Theorem 2 excludes the signed primitive two-cube equation when the remaining exponent is between 3 and 10^9 inclusive. Proposition 2.1(i)–(iii) forces 3|Z, odd Z and exact even cube-base depth one when p≥17 after exchanging the cube terms.

Recorded checks from the repository root

```sh
lean lean/OddCompanionWitness.lean
python3 -B scripts/verify_odd_companion_witness.py
```

</details>

**Uses**

- [Can two whole terms of a primitive three-power equality be fourth powers at any height?](support.md#at-most-one-whole-fourth-power)
- [Does a positive reciprocal gap give an effective height bound from the primes of odd multiplicity?](support.md#effective-height-below-two-thirds-for-square-root-indices)

**See also**

- [Can one prime satisfy both multiplicity tests when the height is at most the cube of the radical?](squares.md#odd-multiplicity-witness-away-from-a-companion-exponent)
- [Does failure of the radical estimate force a prime that survives level lowering?](witness.md#cubic-primes-retained-on-the-radical-exceptions)
- [Must one ramified prime also survive level lowering at an exponent of the same equality?](division.md#ramified-quadratic-prime-retained-at-an-exponent)

<a name="order-prime-on-a-base-with-a-shared-multiplicity-witness"></a>

### Must some base with a shared witness have a prime divisor congruent to one modulo its exponent?

- **Setting** · Suppose X+Y=H is a least-height primitive positive equality of three nonunit integer powers of exponents at least three, minimizing over all signatures. All actual reduced labels of the whole terms are available. Prime factors, multiplicities and placements are unrestricted. Put T=XYH and R=rad(T).
- **Additional condition** · Assume the equality admits some term w^p with p≥5 prime and a prime ℓ≥5 on a companion with ℓ≠p and vℓ(T) odd and indivisible by p. Allow every pair satisfying this definition. No bound on H relative to R is assumed.
- **Input** · Existence of such a pair follows for every signature through H≤R^(11/6), for three labels at least five through H≤R^(25/8), and for three distinct such labels through H≤R⁴. The field of 4-torsion and the field of p-torsion both ramify at the same ℓ. [OddCompanionWitness.md](../../proofs/OddCompanionWitness.md)
- **Input** · The classical forbidden-divisor comparison at a retained prime for w^p excludes a set of primes q≡1 mod p from the prime divisors of w. [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#forcing-the-incompatibility-for-every-target)

**Unproved target**

At least one admissible pair (p,ℓ) on this least equality has a prime q dividing its own designated base w with q≡1 mod p. The choice may use any actual prime exponent p of a whole term and any companion carrying a shared witness.

**Route considered**

Factor the ideal of the actual generator α=bv+uθ at the primes of abw in Q(θ), where θ^p=ab^(p−1) and ℓ divides a. Translate each integral companion root into a condition on the coefficient of that same element and into the corresponding ideal relation. In the compositum of the narrow ray field and the cyclotomic field, replace the prime-to-p support while preserving the full class of α modulo p-th powers. Test whether the resulting integral generators can still have the required two-term shape.

**Why it mattered in the search**

This would put an actual divisor of the witnessed base in the residue class needed for the modular obstruction. Excluding the counterexample would still require incompatibility for every allowed target at an actual divisor. Least equalities without any shared witness require separate treatment.

**What this argument left unresolved**

The missing implication is from the sparse generator bv+uθ with both of its integer coordinates in their prescribed global power classes. The ray class, the class of the full element modulo p-th powers and the coefficient-prime tests survive support replacement. Almost all replacements leave the required rational two-dimensional space. No example here has three genuine powers. Neither least height nor a change of designation is shown to force the wanted divisor. Its forbidden Frobenius condition and equalities without a shared witness remain separate.

**Possible sources in related files** · [S005](../sources/s001.md#s005) [S015](../sources/s001.md#s015) [S089](../sources/s076.md#s089) [S099](../sources/s076.md#s099) [S157](../sources/s151.md#s157) [S211](../sources/s151.md#s211) [S325](../sources/s301.md#s325) [S331](../sources/s301.md#s331) [S453](../sources/s451.md#s453) [S456](../sources/s451.md#s456) [S457](../sources/s451.md#s457) [S459](../sources/s451.md#s459) [S466](../sources/s451.md#s466) [S503](../sources/s451.md#s503) [S509](../sources/s451.md#s509) [S590](../sources/s526.md#s590) [S597](../sources/s526.md#s597) [S603](../sources/s601.md#s603) [S610](../sources/s601.md#s610) [S618](../sources/s601.md#s618) [S645](../sources/s601.md#s645) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S768](../sources/s751.md#s768) [S769](../sources/s751.md#s769) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-02.md#a-divisor-on-the-base-with-a-shared-witness) · [Related note](../../proofs/OddCompanionWitness.md) · [Source record (JSON)](../records/order-prime-on-a-base-with-a-shared-multiplicity-witness.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [OddCompanionWitness.md](../../proofs/OddCompanionWitness.md#bounds-from-the-three-terms) — Supplies shared pairs in the stated ranges, including repeated labels on large-prime presentations. The companion prime is disjoint from the designated base.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#what-the-equality-supplies-at-two-places) — Explains the distinct roles of the retained ℓ and the base divisor q and the additional local comparison used for a contradiction.
- **Counterexample · support** · [part-01.md](../../research/catalogue/part-01.md#a-witness-away-from-the-prime-label-on-a-detecting-pair) — This primitive sum has a shared witness for p=7 and H≤R³, yet neither divisor of 65 is one modulo seven. The middle square has maximal exponent two, so this example tests only the implication after weakening the third whole-power hypothesis.
  - 1414³+2213459²=65⁷, with v101(T)=3 and 65=5·13.
- **Written argument · support** · [BaseDivisorOrders.md](../../proofs/BaseDivisorOrders.md#the-order-supplied-by-the-companion-roots) — The full unit group of the part of w prime to p detects the desired divisor. Specializing the companion-root subgroup leaves its p-part undetermined.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#can-the-two-companion-powers-force-a-forbidden-divisor) — In the earlier companion radical field, cyclotomic conjugation cancels full orbits of p-Hilbert symbols place by place when p is prime to the coprime companion labels. A new ideal argument must specify any partial ideal and the global relation on it.
- **Written argument · support** · [WitnessedNormIdeals.md](../../proofs/WitnessedNormIdeals.md#selected-primes-of-the-actual-element) — Both companion orderings select the same primes over w. The actual witness measures the original odd depth m of a local principal unit even if m modulo p is even. A nonprincipal coefficient ideal gives a class of order p², without prescribing the selected rational primes modulo p.
- **Written argument · support** · [WitnessedNormIdeals.md](../../proofs/WitnessedNormIdeals.md#what-both-integer-roots-add) — For gcd(r,p)=1 the first integral coefficient has exactly |u|=u₀xʳ with u₀ determined by a,p,r. The second obeys the same restriction for s different from p, including s=4 or s=r. Choosing s=p forces b=1. Both ideal roots depend on the same p-torsion class. When b&gt;1 the actual roots generate the same nonzero Kummer line. Its extension splits above ℓ. A place over q|w, q≠p, is nonsplit exactly when q≡1 mod p and b^((q−1)/p) is not one modulo q. The equation has yet to locate such a place.
- **Written argument · support** · [WitnessedNormIdeals.md](../../proofs/WitnessedNormIdeals.md#replacing-the-primes-while-keeping-the-global-power-class) — Prime-to-p base support can be moved to two primes missing 1 mod p with the same ray and global power classes and any prescribed local precision away from that support. Only finitely many of these replacements can lie in Q+Qθ for the fixed seed.
- **Written argument · support** · [WitnessedNormIdeals.md](../../proofs/WitnessedNormIdeals.md#controls-and-the-outstanding-implication) — The signed difference of (91t₀⁶)^p and (22s₀⁶)^r gives primitive controls with unbounded distinct labels and variable additional support. Each powered term has a shared companion witness and every divisor of its base misses 1 modulo its label. The difference has depth exactly one at 3 and hence lacks the third whole power.

</details>

**Uses**

- [In which height ranges do the three powers force one off-characteristic prime of odd multiplicity indivisible by a companion label?](witness.md#joint-odd-witness-in-radical-and-large-label-ranges)

**See also**

- [Can one prime satisfy both multiplicity tests when the height is at most the cube of the radical?](squares.md#odd-multiplicity-witness-away-from-a-companion-exponent)
- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](cubes.md#base-divisor-congruent-to-one-modulo-its-exponent)
- [On the square branch, must a base with reciprocal witnesses have a prime divisor congruent to one modulo its exponent?](witness.md#order-prime-on-a-reciprocally-witnessed-square-branch-base)
- [Do the companion-power Hilbert symbols impose a nontrivial product above an individual base prime?](witness.md#companion-reciprocity-at-each-base-prime)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)
- [Can the prime support be moved away from one modulo the witnessed exponent while preserving the global norm-generator class?](witness.md#ray-replacement-for-the-witnessed-norm-generator)

<a name="frey-tate-digits-at-primes-of-the-height-base"></a>

### Which residue determines the symplectic Frey Frobenius at each eligible divisor of the height base?

- **Setting** · Take a primitive positive X+Y=C^p, X=A^r=Fx², Y=B^s=Gy², all bases nonunits, F,G squarefree, r,s independently 4 or odd primes, p≥5 prime. Fix any actual prime q|C with q≡1 mod p and a reduction of ζ&#95;p. Include p dividing any term or none.
- **Additional condition** · For odd C require the principal oriented height descent. For even C require p∤h&#95;K for K=Q(√−FG) and h&#95;K=h(K). Both follow if p exceeds the maximum class number of Q(√−d) over d|D, D=sf(XYC^p). The local identities only use the primitive norm inputs.
- **Input** · In a symplectic Tate basis the normalized classical curve has unramified Frobenius ε&#95;q U(−2L&#95;q(16X)), where L&#95;q is the discrete log of the pth-power residue and ε&#95;q is the split sign of that curve. [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#what-the-equality-supplies-at-two-places)

**Conclusion under these assumptions**

For odd C the Tate digit is −4L&#95;q(2) at every such q. For even C let the integral norm element (Fx+y√−FG)/2 select the dyadic prime P and q-adic prime Q at which it vanishes. For (π)=P^h&#95;K the digit is −8 h&#95;K^−1 L&#95;Q(π) mod p. At these actual q the projective Frey residue degree is 1 when the pertinent residue symbol is trivial and p otherwise. The two possible dyadic digits add to −8L&#95;q(2). On either parity the companion root digits satisfy rL&#95;q(A)=sL&#95;q(B)=L&#95;q(X). For disjoint labels from p these equations uniquely determine both root digits for each prescribed common value. A shared p forces that value to vanish. At odd principal height put a tame odd witness on the pth-power-free coefficient a. The two Kummer relations &#91;4a&#93;=&#91;4b&#93;=0 at q force scalar action in the rational character test exactly when the other coefficient b is 2^j with 0≤j&lt;p and j≠p−2.

**Argument**

Reduce 4LV² modulo the entire odd C using the signed cofactor residue. At even C principalize the norm ideal and the dyadic ideal at exponent h&#95;K, and reduce the conjugate generator at the place where the original norm element vanishes. Distinct dyadic valuations explain the two orientations.

**Why it mattered in the search**

This computes the action on every actual eligible divisor of the same base being tested. A shared p forces a scalar matrix on the odd principal branch, and a pth-power residue of the conjugate dyadic generator at the selected place on the even branch.

**What this argument left unresolved**

An eligible q may be absent from the information supplied by a given placement. Even where q and a witness exist, the equality must still force incompatible action on every permissible comparison target for that same q and p.

**Possible sources in related files** · [S089](../sources/s076.md#s089) [S099](../sources/s076.md#s099) [S157](../sources/s151.md#s157) [S211](../sources/s151.md#s211) [S331](../sources/s301.md#s331) [S453](../sources/s451.md#s453) [S457](../sources/s451.md#s457) [S459](../sources/s451.md#s459) [S464](../sources/s451.md#s464) [S466](../sources/s451.md#s466) [S590](../sources/s526.md#s590) [S618](../sources/s601.md#s618) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S768](../sources/s751.md#s768) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-02.md#frobenius-at-the-actual-primes-of-the-height-base) · [Related note](../../proofs/HeightBaseFrobenius.md) · [Lean (supporting steps)](../../lean/HeightBaseFrobenius.lean) · [Computation (supporting steps)](../../scripts/verify_height_base_frobenius.py) · [Source record (JSON)](../records/frey-tate-digits-at-primes-of-the-height-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [HeightBaseFrobenius.md](../../proofs/HeightBaseFrobenius.md#the-two-residue-formulas) — Computes both signs and digits at each eligible q, including the split-place choices, the class-number exponent, conjugation, the odd characteristic correction and the shared-label consequences.
- **Written argument · claim** · [HeightBaseFrobenius.md](../../proofs/HeightBaseFrobenius.md#what-the-witness-comparison-would-require) — Derives the common root digit, the exact rational-span criterion for forced scalar action, the tame inertia comparison, and its field-theoretic boundary.
- **Lean · support** · [HeightBaseFrobenius.lean](../../lean/HeightBaseFrobenius.lean) `Beal.HeightBaseFrobenius.odd_norm_residue, Beal.HeightBaseFrobenius.selected_dyadic_digit` — Ring identities giving the full odd-base congruence and the additive digit equation after the dyadic ideal and local relations are known.
- **Computation · support** · [verify_height_base_frobenius.py](../../scripts/verify_height_base_frobenius.py) — Checks the stripped reciprocal j, digit 1 with compatible tame depth at 11, the three reduced forms of discriminant −23 and dyadic digits 3 and 4 at the same q. These norms have a genuine height power. Both companions fail the global nonunit power requirements.
  - p=5, q=101, ζ=95. The Gaussian norm (99+20i)^5 and both z=(3+√−23)(3±2√−23)^10/2 with C=2·101².

Recorded checks from the repository root

```sh
lean lean/HeightBaseFrobenius.lean
python3 -B scripts/verify_height_base_frobenius.py
```

</details>

**Uses**

- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)
- [Which primes can a retained odd prime forbid from dividing a designated power base?](witness.md#frey-forbidden-base-divisors)

**Extends**

- [Can the three powers force a forbidden Frobenius at a prime of the height base?](lehmer.md#height-base-frobenius-from-the-squarefree-parts)

<a name="oriented-reciprocity-on-the-height-order-prime-product"></a>

### What global reciprocity law do the oriented primes on the actual height base satisfy?

- **Setting** · At arbitrary height take a primitive positive X+Y=C^p in three nonunit powers with both original companion labels free.
- **Additional condition** · C is odd, p&gt;30 is prime, the oriented quadratic descent is principal, p∤XY and the two signed Lehmer cofactors are actual pth powers V=h^p, U=j^p. Obstructions need not be singletons. The cofactor powers are additional hypotheses.
- **Input** · With k=(p−1)/2, h^p−j^p=−2C S&#95;k, gcd(C,S&#95;k)=1. The full part C&#95;ord of C where h/j has exact residue order p exceeds √C/(2p^&#91;p|C&#93;)&gt;1. All prime divisors of hj are ±1 mod 2p. [DescendedLehmerObstructions.md](../../proofs/DescendedLehmerObstructions.md#an-order-prime-divisor-of-the-height-base)

**Conclusion under these assumptions**

At each order prime reduce ζ&#95;p to h/j. The sum of v&#95;q(C)L&#95;q(2) on every prime of C&#95;ord equals the negative sum of v&#95;q(S&#95;k)L&#95;q(2) over the order primes of S&#95;k in F&#95;p. All complementary order primes are outside XYH. Both the dyadic and wild local symbols of (h−ζ&#95;p j)/(1−ζ&#95;p) are trivial, also in the Wieferich case. If the complementary sum vanishes and only one height order prime has depth prime to p, the actual Frey Frobenius there is scalar.

**Argument**

Factor the ideal of h−ζ&#95;p j at the unique coherent prime over every order divisor, compute the wild conductor of the Kummer character of 2 and use h≡±j mod p and conjugation. Apply global reciprocity to the principal quotient. Evaluate S&#95;k at primes on either prefactor and use the signed norm at primes of S&#95;k.

**Why it mattered in the search**

The forced product carries a reciprocity restriction on the actual Frey digits, together with a guaranteed tame companion witness. This identifies the complementary contribution and the remaining comparison action needed for a contradiction.

**What this argument left unresolved**

The homogeneous relation controls a weighted sum of Kummer symbols. It does not force a specified comparison matrix on a divisor of C. The extra cofactor powers are also unavailable in other placements.

**Sources cited in the record** · [S464](../sources/s451.md#s464) [S727](../sources/s676.md#s727)

[Catalogue entry](../../research/catalogue/part-02.md#frobenius-at-the-actual-primes-of-the-height-base) · [Related note](../../proofs/HeightBaseFrobenius.md) · [Lean (supporting steps)](../../lean/HeightBaseFrobenius.lean) · [Computation (supporting steps)](../../scripts/verify_height_base_frobenius.py) · [Source record (JSON)](../records/oriented-reciprocity-on-the-height-order-prime-product.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [HeightBaseFrobenius.md](../../proofs/HeightBaseFrobenius.md#reciprocity-on-the-whole-oriented-product) — Proves the complete weighted relation using full valuations, all places over 2, the single place over p, the normalized principal element and the complementary prime support. Gives the conditional scalar consequence. A separate uniform CRT construction realizes a complementary prime of depth one with nonzero symbol and both local companion powers on primitive height norms for unbounded p≡1 mod 4. Global cofactor powers are extra.
- **Reference** · [kskedlaya.org](<https://kskedlaya.org/cft/sec_filtration.html>) — Theorem 4.4.14 identifies the image of the local unit filtration under reciprocity. The break for the actual radical of 2 is computed in the proof.
- **Reference** · [jmilne.org](<https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=187>) — V, Theorem 5.3 gives trivial global Artin symbol for a principal idele.
- **Lean · support** · [HeightBaseFrobenius.lean](../../lean/HeightBaseFrobenius.lean) `Beal.HeightBaseFrobenius.complementary_norm_residue` — Reduces the common norm once the two signed pth powers agree on a complementary modulus. Ideal factorization and reciprocity are written proofs.
- **Computation · support** · [verify_height_base_frobenius.py](../../scripts/verify_height_base_frobenius.py) — The cyclotomic checks exercise both wild congruences, with oriented digits 3+2 and 0. The separate norm has v&#95;11(S&#95;2)=1, nonzero digit 4, local fifth roots of both cofactors and both companion power tests at 11. Its two global companion terms each have a depth two. These are controls of the indicated identities, not instances of a Beal equality.
  - Oriented fifth cyclotomic factors for (h,j)=(−7,3),(11,19), and a primitive global fifth-power norm with L=8³, M=7⁷ at the complementary prime 11.

Recorded checks from the repository root

```sh
lean lean/HeightBaseFrobenius.lean
python3 -B scripts/verify_height_base_frobenius.py
```

</details>

**Uses**

- [What divisors of the actual odd height base are forced when both uncorrected Lehmer factors are pth powers?](lehmer.md#height-base-divisors-from-complementary-lehmer-powers)
- [Which residue determines the symplectic Frey Frobenius at each eligible divisor of the height base?](witness.md#frey-tate-digits-at-primes-of-the-height-base)

**Extends**

- [Can the three powers force a forbidden Frobenius at a prime of the height base?](lehmer.md#height-base-frobenius-from-the-squarefree-parts)
