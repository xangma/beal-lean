# Division fields and marked points

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

These arguments use field extensions obtained by taking torsion points or dividing a distinguished point. The arithmetic of a particular point can impose stronger restrictions than the existence of the field alone.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](#common-exponent-of-multiplicities-outside-two-and-three) · proved
- [Can the exponent prime itself bound a second exponent when no other prime survives?](#companion-exponent-at-the-characteristic-prime) · open
- [Can the largest prime left after removing fourth powers give a computable height bound?](#effective-height-from-the-fourth-power-free-part) · inconclusive
- [Do bounded prime exceptions force a comparison with finitely many rational elliptic curves?](#fixed-rational-curves-for-a-common-prime-exponent) · proved
- [Which primitive sums can have all fourth-power witnesses away from six on the even term?](#fourth-power-witness-on-an-odd-term) · proved
- [Which residual Galois images can occur on the classical Frey curve?](#full-galois-image-for-the-classical-frey-curve) · proved
- [Must a least-height counterexample have a prime above three of odd multiplicity?](#odd-multiplicity-above-three-at-least-height) · inconclusive
- [Must a prime at least five have odd multiplicity on an odd term?](#odd-multiplicity-prime-on-an-odd-term) · inconclusive
- [Must a prime at least five survive after removing fourth powers?](#prime-away-from-six-in-the-fourth-power-free-part) · proved
- [Must a quadratic subfield of the Frey 8-division field ramify at a prime at least five?](#quadratic-ramification-at-a-forced-fourth-power-prime) · proved
- [How does the height depend effectively on the smallest fourth-power factor outside the given primes?](#quartic-height-from-one-outside-fourth-power-factor) · proved
- [Must one ramified prime also survive level lowering at an exponent of the same equality?](#ramified-quadratic-prime-retained-at-an-exponent) · inconclusive
- [Can the unit pairs from the Frey isogenies bound the smallest exponent?](#rank-of-unit-pairs-from-cyclic-frey-isogenies) · open
- [Can intersections of the Frey division fields constrain distinct exponent labels?](#the-intersection-of-the-frey-division-fields) · proved
- [Can the primes left after removing fourth powers bound exponents on both odd terms?](#two-odd-term-exponents-from-the-fourth-power-free-part) · proved
- [Which full companion multiplicities survive rational division on Yao’s six curves?](#companion-multiplicities-in-yao-rational-division) · proved
- [How far must both class-group quotients lift at each prime?](#higher-class-group-quotients-on-yao-curves) · proved
- [Can both class-group maps descend to a field depending only on the prime?](#norm-descent-to-untwisted-yao-torsion-fields) · proved
- [Can the height test use only primes with large quotients that split over all three terms?](#weighted-support-of-split-yao-quotients) · proved
- [How small must the original radical be for the weighted support test to work?](#radical-cost-of-the-weighted-support-test) · proved
- [How much of the height is determined by a lifted point field and its integral fibre?](#what-the-field-of-a-lifted-point-controls) · proved
- [Which dominant divisors of a square-free odd part survive the marked-component test?](#which-primes-can-dominate-a-squarefree-odd-part) · proved
- [Which first valuations persist on all three marked charts?](#first-valuations-on-the-three-marked-denominators) · proved
- [How much Jacobian rank do the scalar translates of the actual marked point force?](#all-scalar-translates-on-the-marked-vector-curve) · proved
- [Can the two mixed comparisons lose the common 2-division field at large labels?](#effective-transfer-and-irreducibility-of-the-mixed-two-torsion) · proved
- [Which shared 2-division field can occur off an odd whole cube at two large labels?](#two-large-labels-off-an-odd-cube) · proved
- [How much can extracting a power from the trace unit or its conjugate quotient save for every smaller exponent k?](#power-depth-of-the-trace-quotient) · proved
- [What must arbitrary generators containing a power of one trace quotient pay in height?](#small-groups-for-one-trace-quotient) · proved
- [What rank growth does an actual point of a full field force?](#rank-forced-by-a-full-point-field) · proved
- [Does the independent Selmer calculation rule out the point required on the quotient?](#rank-zero-on-the-point-stabilizer-quotient) · inconclusive
- [Does the projective-line quotient provide the independent rank bound needed to eliminate a full point field?](#why-the-quotient-rank-test-is-parked) · proved

## Statements and arguments

<a name="common-exponent-of-multiplicities-outside-two-and-three"></a>

### Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?

- **Setting** · Take any positive primitive equality X=A^r, Y=B^s, H=C^u=X+Y, with nonunit bases and r,s,u independently 4 or odd primes. Let T=XYH and G be the gcd of the positive multiplicities v&#95;ℓ(T) over its prime divisors ℓ≥5. The prime supports and valuations at 2 and 3 are unrestricted. Exactly one term is even and v₂(T)≥3.
- **Input** · A prime divisor ℓ≥5 of T has multiplicity indivisible by three. This ensures the gcd exists and excludes 3 as a divisor of G. [CubicSupport.md](../../proofs/CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product)
- **Input** · A prime divisor ℓ≥5 of T has multiplicity indivisible by four. It may differ from the prime for the cube test. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-prime-away-from-six-after-removing-fourth-powers)

**Conclusion under these assumptions**

At every height G belongs to {1,2}. Equivalently the part of T supported on primes ≥5 is never a k-th power for any k≥3. This excludes every auxiliary prime p≥5 as a divisor of G, whether or not p is an original label.

**Argument**

Assume p≥5 divides G. At v₂(T)≥4 normalize the semistable full-two-torsion Frey curve. Irreducibility and finite flatness at p give weight-two lowering to a divisor of 6, where the entire cusp space vanishes. At v₂(T)=3 isolate the forced even cube. Extract signed p-th powers from the two odd terms, including the remainder at 3 on one of them. Theorem 1.5 of Bennett–Vatsal–Yazdani at C=1 covers p=5 and every larger prime. Its sole exceptional tuple has opposite parity to the required terms.

**Why it mattered in the search**

For each actual label d a prime ℓ≥5 on a differently labelled term has d∤vℓ(T). This forces primes above three on at least two different bases in each equality, including an isolated least counterexample.

**What this argument left unresolved**

A prime witness may equal the designated prime label and may change with the label. Its valuation is divisible by the label on its own term. Equalities with G=1 or 2 and arbitrary height remain open for Beal.

**Sources cited in the record** · [S137](../sources/s076.md#s137) [S293](../sources/s226.md#s293)

[Read the note](../../proofs/FreyDivisionFields.md#the-common-exponent-outside-two-and-three) · [Computation (supporting steps)](../../scripts/verify_common_multiplicity.py) · [Source record (JSON)](../records/common-exponent-of-multiplicities-outside-two-and-three.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-common-exponent-outside-two-and-three) — Proves G∈{1,2} for all primitive positive three-nonunit-power equalities. Computes the exact lowered level at depth at least four, including finite flatness when p divides T. At depth three it treats either signed placement, 3 dividing any term or none, and unit compressed roots. The final divisibility argument applies independently to every actual label.
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection) — Gives absolute irreducibility and an odd prime of multiplicity indivisible by any p≥5 on a primitive three-power equality. The existing statement permits the prime 3.
- **Written argument · support** · [FullLevelFreyCongruences.md](../../proofs/FullLevelFreyCongruences.md#the-condition-at-a-retained-prime) — Lists the odd multiplicative valuations and the three dyadic reduction cases of the normalized Frey curve.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1307.3162#page=7>) — Freitas–Siksek, Theorem 7 and (11), gives characteristic-zero weight two at N divided by the product of all t exactly dividing N with p|v&#95;t(Δmin). Over Q its ramification and real cyclotomic hypotheses hold for p≥5. Its proof explicitly treats finite-flat lowering at p.
- **Reference** · [doi.org](<https://doi.org/10.1112/S0010437X04000983>) — Bennett–Vatsal–Yazdani, Theorem 1.5, p. 1400, applies to signed coprime integers, |xy|&gt;1, nonnegative α,β and prime exponent greater than max(C,4). At C=1 its only exception, up to sign, is 2⁷−3=5³.
- **Computation · support** · [verify_common_multiplicity.py](../../scripts/verify_common_multiplicity.py) — Checks the normalized invariants, the coset genus calculation at every possible level, and both signs of the unique BVY exception. The universal modular and Diophantine inputs are the cited theorems.
  - A 5-by-5 interpolation grid for two polynomials of degree at most four in each variable, all projective lines at levels 1,2,3,6, and all eight sign choices for the published exceptional absolute roots.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_common_multiplicity.py
```

</details>

**Uses**

- [Does every counterexample have a prime at least five left after removing cubes?](cubes.md#prime-beyond-three-in-the-cube-free-product)
- [Must a prime at least five survive after removing fourth powers?](division.md#prime-away-from-six-in-the-fourth-power-free-part)

**See also**

- [Which residual Galois images can occur on the classical Frey curve?](division.md#full-galois-image-for-the-classical-frey-curve)
- [When must a prime away from the largest reduced exponent survive level lowering?](modular.md#odd-witness-away-from-exponent)
- [Can the height bound use only the large primes whose multiplicities are coprime to six?](support.md#median-height-from-primes-of-multiplicity-coprime-to-six)

<a name="companion-exponent-at-the-characteristic-prime"></a>

### Can the exponent prime itself bound a second exponent when no other prime survives?

- **Setting** · Take any primitive positive equality X+Y=H of three nonunit powers with independently varying reduced labels. Choose any actual prime label p≥5 on one whole term. Put V=XYH.
- **Additional condition** · At this p alone there is no odd prime ℓ≠p with p∤v&#95;ℓ(V). No assumption of failure at any other label or of maximality of p is made.
- **Input** · Since 8 divides V, some odd prime has multiplicity indivisible by p. Thus p itself divides just one companion to such a multiplicity. Write this companion as z^r for any of its reduced labels r. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection)

**Unproved target**

A terminating algorithm given p alone returns an upper bound for every such r on the term divisible by p.

**Route considered**

At the unique place over p in Q(ζ&#95;p)⁺, separate the Dickson roots by 2−ζ&#95;p−ζ&#95;p⁻¹, compute node thickness after a single quadratic twist and check inertia on each integral real-multiplication factor. For coefficient one also test each cyclotomic elliptic choice. Compare the full residual decomposition-group action with modular targets at the bounded conductor allowance.

**Why it mattered in the search**

Together with the retained-prime theorem this would bound a second exponent for each choice of p in terms of p and the largest retained prime, using 2 when the set is empty. Neither parameter is absolutely bounded.

**What this argument left unresolved**

The p-only bound is open. For large prime r the required local modules already occur for elliptic curves over the comparison field, good outside 2p. No match of all global data or even the exact dyadic conductor is asserted. One would need an additional global exclusion or another method. Failure for this p alone does not imply total witness failure.

**Possible sources in related files** · [S085](../sources/s076.md#s085) [S122](../sources/s076.md#s122) [S137](../sources/s076.md#s137) [S138](../sources/s076.md#s138) [S140](../sources/s076.md#s140) [S141](../sources/s076.md#s141) [S146](../sources/s076.md#s146) [S151](../sources/s151.md#s151) [S156](../sources/s151.md#s156) [S164](../sources/s151.md#s164) [S179](../sources/s151.md#s179) [S183](../sources/s151.md#s183) [S184](../sources/s151.md#s184) [S194](../sources/s151.md#s194) [S199](../sources/s151.md#s199) [S213](../sources/s151.md#s213) [S221](../sources/s151.md#s221) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S312](../sources/s301.md#s312) [S332](../sources/s301.md#s332) [S442](../sources/s376.md#s442) [S465](../sources/s451.md#s465) [S484](../sources/s451.md#s484) [S538](../sources/s526.md#s538) [S539](../sources/s526.md#s539) [S595](../sources/s526.md#s595) [S613](../sources/s601.md#s613) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S798](../sources/s751.md#s798) [S803](../sources/s751.md#s803)

[Catalogue entry](../../research/catalogue/part-03.md#companion-exponent-at-the-characteristic-prime) · [Related note](../../proofs/FreyDivisionFields.md) · [Source record (JSON)](../records/companion-exponent-at-the-characteristic-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection) — Nonempty odd support of multiplicities indivisible by p for primitive sums with 8 dividing their product.
- **Written argument · support** · [CompanionExponent.md](../../proofs/CompanionExponent.md#every-moving-prime-of-the-target) — The calculation at odd primes away from p uses distinct critical points in the residue field. It does not supply the required comparison above p.
- **Written argument · support** · [CharacteristicCompanion.md](../../proofs/CharacteristicCompanion.md) — Proves that the place over p cannot supply the removed multiplicative trace used away from p. Projective inertia of order r survives at the multiplicative choices through every extension of ramification index prime to r. The good elliptic choices have an exact good trace match. This is a local limitation, not a counterexample to the exponent bound.

</details>

**See also**

- [Can a retained prime bound the exponent of the term it divides?](support.md#companion-exponent-from-a-retained-prime)
- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)
- [Can all eligible exponents fail the prime-divisor test at once?](modular.md#simultaneous-singleton-witnesses)
- [Does failure of every retained-prime test bound an exponent on all three terms?](witness.md#all-three-exponents-after-total-witness-failure)
- [Can the exponent and the largest retained prime give a computable height bound?](support.md#effective-height-with-bounded-retained-primes)

<a name="effective-height-from-the-fourth-power-free-part"></a>

### Can the largest prime left after removing fourth powers give a computable height bound?

- **Setting** · Take any primitive positive equality X=Aʳ, Y=Bˢ, H=Cᵘ=X+Y with three independently reduced exponents, each 4 or an odd prime, and nonunit pairwise coprime bases. The size and multiplicities of all base primes are free.
- **Additional condition** · Take an arbitrary integer B₀≥5 and impose P₄≤B₀. Primes greater than B₀ may occur in the terms with multiplicities divisible by four. No single term is assumed to have all its prime divisors at most B₀.
- **Input** · Let K₄(N) be the product of primes raised to their valuation in N reduced modulo four. The equality supplies P₄, the largest prime dividing K₄(XYH), and P₄≥5. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-prime-away-from-six-after-removing-fourth-powers)

**Proposed statement left undecided**

There is a single algorithm that terminates for every integer B₀≥5 and outputs an integer F(B₀) such that every equality under the given hypotheses has H≤F(B₀). All original exponents, placements and fourth-power factors are included.

**What was tried**

Apply fixed-coefficient finiteness to the ordered diagonal quartics. In each affine chart, divide the two companions by only the part of the target fourth root supported at primes up to B₀. Apply the effective decomposable-form bound to the signed binary quartic and recover H from the reduced numerators. Check the remaining denominator at every outside prime using the actual integer roots.

**Why it mattered in the search**

An effective bound would give a finite, computably searchable range for all equalities with P₄≤B₀ and an effective lower growth condition for the largest ramified prime detected on the Frey 8-torsion at high heights. A complete proof would still need to handle unbounded P₄ and exclude any finite remainder.

**What this argument left unresolved**

When all three w&#95;T exceed one, every fully normalized chart has genuine denominator primes above B₀. For an odd original label d, w&#95;T is a d-th power, but its size is uncontrolled in this estimate. No bound for min&#95;T w&#95;T in terms of B₀ alone, or algorithm computing the last primitive height in this unrestricted case, follows here. Unbounded P₄ and elimination within any finite cutoff are further gaps for Beal.

**Sources cited in the record** · [S442](../sources/s376.md#s442) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-06.md#height-from-the-largest-prime-left-after-removing-fourth-powers) · [Related note](../../proofs/FreyDivisionFields.md) · [Source record (JSON)](../records/effective-height-from-the-fourth-power-free-part.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-06.md](../../research/catalogue/part-06.md#height-from-the-largest-prime-left-after-removing-fourth-powers) — The coefficient reduction uses only prime multiplicities modulo four and coprimality. For P₄≤B₀ it leaves at most 10^π(B₀) ordered diagonal quartics. Coprimality makes each positive integer coordinate triple primitive.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=1>) — The introduction states finiteness of proper integer solutions of Axᵖ+Byᵖ=Czᵖ for fixed nonzero coefficients and p≥4 via Faltings. Here p=4 is the auxiliary quartic degree, independently of the three Beal labels.
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-prime-away-from-six-after-removing-fourth-powers) — For any primitive Beal equality at least one prime ℓ≥5 has valuation indivisible by four, and inertia on the Frey 8-torsion is then nontrivial at ℓ.
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#height-from-one-fourth-power-factor) — Fixed B₀ gives finitely many heights and forces P₄→∞ along every sequence with H→∞. With w&#95;T⁴ the full part of T at primes greater than B₀, effective integers K,D depending only on B₀ satisfy m⁴≤H≤K mᴰ for m=min&#95;T w&#95;T. A full effective cutoff is equivalent to an effective upper bound for this minimum on the actual three-power points.
- **Reference** · [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/BuEvGy-AAdef.pdf#page=32>) — Bugeaud–Evertse–Győry, Proposition 6.1, bounds the affine coordinate heights with a term linear in the logarithmic height of the nonzero integral right side. Here the right side is c w&#95;T⁴ after division by the supported denominator.

</details>

**Uses**

- [Must a prime at least five survive after removing fourth powers?](division.md#prime-away-from-six-in-the-fourth-power-free-part)

**See also**

- [Can the cube-free and square-free remainders of the odd terms stay supported on a fixed set?](modular.md#finiteness-with-fixed-primes-in-the-cube-free-and-squarefree-parts)
- [How many primitive representations by two fixed powers can have their signed sum supported on the primes of R?](strategy.md#counting-diagonal-sums-on-prime-support)
- [Can the primes of one base bound the height when both companion exponents grow?](gaps.md#height-from-one-base-with-varying-companion-exponents)

<a name="fixed-rational-curves-for-a-common-prime-exponent"></a>

### Do bounded prime exceptions force a comparison with finitely many rational elliptic curves?

- **Setting** · Let B≥3 be any integer. Suppose X+Y=H is a primitive equality in three positive integer powers with bases greater than one and independently varying exponents greater than two. Write T=XYH and take its classical full-rational-two-torsion Frey curve E in a normalized ordering.
- **Additional condition** · The set of primes ℓ&gt;B dividing T is nonempty. A prime p&gt;B divides vℓ(T) at each of them, including ℓ=p if present. The comparison prime need not be an original exponent label.
- **Input** · At B=3, the nonempty set of multiplicities has gcd one or two. For a larger B the omitted primes can carry the previous witness. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-common-exponent-outside-two-and-three)

**Conclusion under these assumptions**

A single algorithm on input B computes an integer P₀(B)≥max(5,B) and finitely many elliptic curves E₀ over ℚ with good reduction at every prime above B. For each equality in the setting and each p&gt;P₀(B) satisfying the extra hypothesis, there is an E₀ on the list such that E&#91;p&#93; and E₀&#91;p&#93; are isomorphic as Galois modules. Their conductors differ at a prime above B dividing T.

**Argument**

Extract pth powers from the signed root differences. Apply Kraus's weight-two conductor calculation at dyadic depth three and the finite-flat criterion at p. Bound both terms of Kraus's rationality and two-torsion threshold using the index of Γ₀(8 times the odd primorial through B). Normalize the comparison curve's three rational roots and enumerate their two adjacent gaps by von Känel's effective rational S-unit bound.

**Why it mattered in the search**

The common multiplicity condition now forces one of finitely many nonisogenous rational comparisons at all heights, independently of the three original labels. At least one prime from 5 through B must enter the exact conductor by the three-power multiplicity theorem.

**What this argument left unresolved**

Ruling out all the remaining nonisogenous rational p-torsion matches needs another global input. Frey–Mazur would do so conditionally. The original signed labels constrain residues and multiplicities on the actual Frey curve. No transfer of all three characteristic-zero powers to the reference or general existence of a large common exponent is proved.

**Sources cited in the record** · [S137](../sources/s076.md#s137) [S308](../sources/s301.md#s308) [S331](../sources/s301.md#s331)

[Catalogue entry](../../research/catalogue/part-01.md#rational-elliptic-curves-for-a-common-exponent-outside-bounded-primes) · [Related note](../../proofs/FreyDivisionFields.md) · [Computation (supporting steps)](../../scripts/verify_fixed_frey_targets.py) · [Source record (JSON)](../records/fixed-rational-curves-for-a-common-prime-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-common-exponent-outside-two-and-three) — The case B=3 uses weight-two level lowering at dyadic depth at least four and a separate theorem at depth three. This does not establish a finite list at arbitrary B.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1307.3162#page=7>) — Freitas–Siksek, Theorem 7 and (11), lower in weight two for modular semistable-at-p curves satisfying the irreducibility, valuation and field conditions checked over ℚ.
- **Written argument · claim** · [FixedFreyTargets.md](../../proofs/FixedFreyTargets.md) — For every B the proof gives an integer P₀(B), exact lowered level and an enumeration of models with full rational 2-torsion and good reduction above B. It treats all dyadic depths, p dividing T before the local exclusion, arbitrary coefficient fields and the missing prime distinguishing conductors. The cutoff and smooth-height limit are effective and deliberately coarse.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-1997-056-2>) — Kraus, §§3–4, Lemma 1, Theorems 3–4 and Lemmas 2–5. Equations (7)–(9) bound the nonrational forms and yield a rational curve of the exact conductor with full rational 2-torsion. Lemma 3(d) retains 2³ at depth three.
- **Reference** · [doi.org](<https://doi.org/10.1112/tlms/tlu003>) — Von Känel, Corollary 7.2, bounds the absolute logarithmic height in the rational S-unit equation by (3/2)D(log D)²+65, D=128 times the product of the inverted primes. For the normalized positive gaps this height is log(u+v).
- **Computation · support** · [verify_fixed_frey_targets.py](../../scripts/verify_fixed_frey_targets.py) — Independent gcd and factorization enumeration reproduces 52 and 188 model triples respectively, before optional Tate conductor filtering. The cutoffs are 8^96 and 21^768. The finite replay checks the construction in fixed&#95;frey&#95;targets.py on this prefix. The written proof covers the entire list.
  - All candidate level indices for B=5,7 and all normalized model triples with u+v≤128 at those two bounds. Full empty output is checked for B=3,4.
- **Computation · support** · [verify_common_multiplicity.py](../../scripts/verify_common_multiplicity.py) — Replays the model and B=3 input. The dyadic additive conductor and the universal modular comparison use the cited theorems.
  - Polynomial interpolation on the normalized integral model, the four divisors of level six, and both signs of the BVY exception in the earlier gcd theorem.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_fixed_frey_targets.py
python3 -B scripts/verify_common_multiplicity.py
```

</details>

**Uses**

- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)

**See also**

- [Which residual Galois images can occur on the classical Frey curve?](division.md#full-galois-image-for-the-classical-frey-curve)
- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](cubes.md#base-divisor-congruent-to-one-modulo-its-exponent)

<a name="fourth-power-witness-on-an-odd-term"></a>

### Which primitive sums can have all fourth-power witnesses away from six on the even term?

- **Setting** · Let X+Y=H be a positive primitive integer sum and W its unique even term. The two odd terms are unrestricted and unit terms are allowed.
- **Setting** · Assume W is a perfect power of exponent at least two and is divisible by eight. Both conditions are supplied by any primitive three-power equality with the permitted reduced labels.

**Conclusion under these assumptions**

If every prime at least five in either odd term occurs to a multiple of four, the sum is 1+8=9 up to exchanging the summands. This exceptional sum satisfies the two hypotheses. Thus in any primitive Beal equality a prime ℓ≥5 with valuation indivisible by four is forced on an odd term, with no restriction on the prime support of W.

**Argument**

Write the odd terms as x⁴ and 3ʲz⁴ and use the residue of the even power modulo eight. Use the difference-of-fourth-powers theorem at j=0. At j=2, the exact valuation three at two forces W=(2y)³. Divide the absolute difference and the sum of 3z² and x² by two and four respectively. The two positive coprime integers have cubic product; their individual cubes and the known product 3(xz)² give a signed Fermat equation of exponent three in either order.

**Why it mattered in the search**

Excludes the entire configuration of fourth-power-free parts supported on three on both odd terms, even when the even term has arbitrary other prime factors and multiplicities. It supplies an odd-term place where the explicit real quadratic character can ramify.

**What this argument left unresolved**

The forced prime can vary with the two odd terms. Existence of this divisor places a necessary restriction on a counterexample and does not exclude the configurations that meet it.

**Sources cited in the record** · [S613](../sources/s601.md#s613) [S803](../sources/s751.md#s803)

[Read the note](../../proofs/FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/fourth-power-witness-on-an-odd-term.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term) — Covers every placement, all multiplicities, the sum when W=H, both difference signs, coprimality at two and three and exclusion of 1+8=9 from the Beal setting. The case with coefficient nine uses the even cube and Fermat's theorem for three.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/Bennett-BullAusMS-2021.pdf#page=1>) — Bennett's introduction states impossibility of x⁴−y⁴=zⁿ for positive coprime x,y and any n≥2. This handles either order of the pure odd fourth powers.
- **Reference** · [numdam.org](<https://www.numdam.org/article/NAM_1877_2_16__409_1.pdf#page=6>) — Lucas gives a nontrivial solution of his simultaneous-square system on p. 413. Uniqueness on p. 414 requires a fourth power in the first equation. The present proof instead uses the factors of the even cube.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.odd_term_witness_cube_descent` — For positive integers a,b,t, applies mathlib's Fermat theorem over the signed integers to prove a⁶+3t²=4b⁶ implies a=b and t=a³.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.odd_term_witness_coprime_factors` — If the positive coprime factors F,G have FG=y³ and F²+3t²=4G² with t positive, proves F=G=1. Construction of these factors for the two orderings is in the written proof.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Extends**

- [Must a prime at least five survive after removing fourth powers?](division.md#prime-away-from-six-in-the-fourth-power-free-part)

**See also**

- [Must a quadratic subfield of the Frey 8-division field ramify at a prime at least five?](division.md#quadratic-ramification-at-a-forced-fourth-power-prime)

<a name="full-galois-image-for-the-classical-frey-curve"></a>

### Which residual Galois images can occur on the classical Frey curve?

- **Setting** · Take a positive primitive sum X+Y=H with 8 dividing XYH and any prime p≥5. A primitive three-power equality always meets the divisibility hypothesis.

**Conclusion under these assumptions**

The image on E&#91;p&#93; is GL₂(F&#95;p) for every such p. Each p has an odd prime in XYH whose multiplicity is indivisible by p.

**Argument**

Use Fermat and Ribet to obtain a witness, Tate inertia to obtain a transvection, the rational isogeny classification for irreducibility, and the Weil pairing for the determinant.

**Why it mattered in the search**

This rules out classical CM comparison forms at every such p, with no bound on heights or on prime divisors.

**What this argument left unresolved**

Full-image comparison forms without complex multiplication remain available at levels depending on the bases.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S151](../sources/s151.md#s151) [S164](../sources/s151.md#s164) [S184](../sources/s151.md#s184) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S442](../sources/s376.md#s442) [S465](../sources/s451.md#s465) [S484](../sources/s451.md#s484) [S539](../sources/s526.md#s539) [S595](../sources/s526.md#s595) [S613](../sources/s601.md#s613) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S803](../sources/s751.md#s803)

[Catalogue entry](../../research/catalogue/part-07.md#full-galois-image-for-the-classical-frey-curve) · [Related note](../../proofs/FreyDivisionFields.md) · [Source record (JSON)](../records/full-galois-image-for-the-classical-frey-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection) — The image on E&#91;p&#93; is GL₂(F&#95;p) for every such p. Each p has an odd prime in XYH whose multiplicity is indivisible by p.

</details>

<a name="odd-multiplicity-above-three-at-least-height"></a>

### Must a least-height counterexample have a prime above three of odd multiplicity?

- **Setting** · Assume there exists a primitive positive equality X=A^r, Y=B^s, H=C^u=X+Y with all bases greater than one and each label independently 4 or an odd prime. Choose an equality of minimum H among all such equalities over all labels. Put T=XYH.
- **Input** · The gcd G of v&#95;ℓ(T) over prime divisors ℓ≥5 is one or two. At least two different bases have a prime above three. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-common-exponent-outside-two-and-three)
- **Input** · If every prime above three has even multiplicity, the odd terms are squares and the even term is their difference. Only two and three can divide the squarefree part of that even term. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-quadratic-field-from-the-two-odd-terms)

**Proposed statement left undecided**

Every such minimum-height equality has a prime ℓ≥5 on at least one of its terms with odd v&#95;ℓ(T), equivalently G=1.

**What was tried**

In the G=2 case write the even term B^e=d b²=c²−a² with d squarefree in {1,2,3,6}, H=c² and c&gt;a&gt;1 odd coprime proper powers. Factor a²+d b² in Q(√−d) and c²−d b² in Q(√d), or as rational factors for d=1 on the real side. The rational factors yield the d=1 descent. For d=2,3,6 and c=c₀^s of odd prime exponent, write γ^s=a+b√−d using the established imaginary factorization. Then N(γ)=c₀² and b=d^((e−1)/2)v^e. Test the square norm jointly with the proper power on a and the prescribed power on b. At d=2 the test began at e=5 with unrestricted support and independent odd prime labels on a and c. For every odd prime e compare both orders of extracting the two whole-coordinate roots on the actual halves, using their dyadic difference, real unit classes and archimedean sizes. A descent must retain three rational nonunit powers.

**Why it mattered in the search**

This would exclude the square case G=2 at minimum height, for arbitrary exponents and base primes. It allows the witness to lie on the even term. A least counterexample with G=1 would still have to be excluded to prove Beal.

**What this argument left unresolved**

For a least counterexample this question is open only when G=2, d=2,3,6 and H&gt;rad(XYH)³, with distinct odd prime labels and no whole sixth power. The smaller even half can lack any exponent greater than two, and a correction can occur at s|aO. At d=2 the conditional lower bound for the two root orders permits large c. A descent retaining three powers or a contradictory upper bound is still needed. The G=1 branch supplies the requested prime and can still contain a counterexample.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S151](../sources/s151.md#s151) [S153](../sources/s151.md#s153) [S164](../sources/s151.md#s164) [S184](../sources/s151.md#s184) [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S233](../sources/s226.md#s233) [S279](../sources/s226.md#s279) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S309](../sources/s301.md#s309) [S313](../sources/s301.md#s313) [S316](../sources/s301.md#s316) [S326](../sources/s301.md#s326) [S332](../sources/s301.md#s332) [S442](../sources/s376.md#s442) [S443](../sources/s376.md#s443) [S465](../sources/s451.md#s465) [S484](../sources/s451.md#s484) [S530](../sources/s526.md#s530) [S539](../sources/s526.md#s539) [S595](../sources/s526.md#s595) [S596](../sources/s526.md#s596) [S610](../sources/s601.md#s610) [S613](../sources/s601.md#s613) [S614](../sources/s601.md#s614) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626) [S645](../sources/s601.md#s645) [S739](../sources/s676.md#s739) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S803](../sources/s751.md#s803)

[Catalogue entry](../../research/catalogue/part-01.md#an-odd-multiplicity-above-three-at-least-height) · [Related note](../../proofs/FreyDivisionFields.md) · [Computation (supporting steps)](../../scripts/verify_square_product_descent.py) · [Source record (JSON)](../records/odd-multiplicity-above-three-at-least-height.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-common-exponent-outside-two-and-three) — Reduces the gcd to one or two at every height, independently of all three exponent labels.
- **Written argument · support** · [OddSquareNeighbors.md](../../proofs/OddSquareNeighbors.md#descent-and-the-exceptional-even-halves) — Supplies the odd-root and even-term factorization and excludes two odd squares in a least counterexample when the even base has at most one odd prime divisor.
- **Written argument · support** · [MedianPowerRemainders.md](../../proofs/MedianPowerRemainders.md) — With G=2 the square remainder product E₂ above the median largest base prime Q is one. The separate height bound then gives log log H≤402Q.
- **Written argument · support** · [SquareProductDescent.md](../../proofs/SquareProductDescent.md) — For d=1 the two coprime odd rational factors yield a smaller primitive three-power equality, after ruling out fourth powers. For d=2,3,6 the imaginary factor is an actual s-th power for every odd prime root label s on c. The conjugate real square roots still have irrational ratio and their squared sums and differences give the same absolute values as the imaginary roots. Includes ideals at two and three and the real unit and fourth-power cases.
- **Computation · support** · [verify_square_product_descent.py](../../scripts/verify_square_product_descent.py) — Checks the algebraic identities and two-power control. The control has a square only at 49 and supplies no Beal counterexample.
  - All nine ordered squarefree allocations of 1,2,3,6, a 5 by 5 polynomial interpolation grid, the four odd-residue pairs modulo four, the six Eisenstein units modulo two, and 49+32=81.
- **Written argument · support** · [SquareNormHalves.md](../../proofs/SquareNormHalves.md) — For d=2,3,6 and odd prime s on c, the square norm splits each original half over its smaller half. A high even smaller half gives a genuine strict descent when the odd root a has an exponent at least three and s∤aO. At s&gt;30 three first primes with specified orders refine the support and locate two distinct primes on the original even half under the descent and dyadic-depth conditions. At all heights a two-odd-prime B then requires d=2, c₀=2^k+1 and s|a with the specified valuation.
- **Computation · support** · [verify_square_norm_halves.py](../../scripts/verify_square_norm_halves.py) — Verifies the identities, orders and first depths, including simultaneous depths 5,5,7. Dyadic depth five holds in the control, but both whole legs have another prime of term valuation two.
  - Polynomial induction for the two halves by an interpolation grid; one exact global norm at s=31 and its reindexing at the three distinct first primes.
- **Written argument · support** · [OrderedSquareRoots.md](../../proofs/OrderedSquareRoots.md) — At d=2 with independently odd prime root labels r,s on a,c, the two orders of quadratic root extraction have distinct 2-adic predecessors at every height. Their separate prime and real unit conditions characterize rationality. When both are rational, log₂ H&gt;(3e v₂(B)+5)rs. The sharp local separation also holds when the global roots fail.
- **Written argument · support** · [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md) — Gives the requested odd-multiplicity prime for every primitive equality with H≤rad(XYH)³. At every height the square branch admits neither a fourth nor a sixth power and has distinct odd prime labels with maximum at least eleven.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_square_product_descent.py
python3 -B scripts/verify_square_norm_halves.py
```

</details>

**Uses**

- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)

**See also**

- [Must a prime at least five have odd multiplicity on an odd term?](division.md#odd-multiplicity-prime-on-an-odd-term)
- [How many odd primes must divide the even base when both odd terms are squares?](squares.md#two-odd-primes-in-the-even-base-of-an-odd-square-equality)
- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)
- [How much of the height can the square or cube remainder of the rough term bound separately?](remainders.md#median-height-from-either-power-remainder)

<a name="odd-multiplicity-prime-on-an-odd-term"></a>

### Must a prime at least five have odd multiplicity on an odd term?

- **Setting** · Consider any primitive positive equality X+Y=H of three nonunit powers with independent reduced exponents, each 4 or an odd prime. Let M be the product of its two odd terms.
- **Input** · If M is nonsquare, some prime t≥5 has odd valuation in M. If M is square, both odd terms are squares and their positive difference is the even term. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-quadratic-field-from-the-two-odd-terms)
- **Input** · For odd coprime square roots c&gt;a, the half-sum and half-difference are coprime, have opposite parity and have product (c²−a²)/4. The previous rational-isogeny analysis identifies exactly when the resulting smaller equality is itself in three powers. [ModularDegree.md](../../proofs/ModularDegree.md#all-full-rational-2-torsion-endpoints)

**Proposed statement left undecided**

At every height, some prime t≥5 on an odd term has odd multiplicity. Equivalently M is never a square in a primitive Beal equality.

**What was tried**

At a square M, write the even term as B^e with its actual exponent. Of the two integers (c−a)/2 and (c+a)/2, the odd one is v^e and the even one is 2^(e−2)u^e. Their sum c and absolute difference a must both be exact nonunit powers from the two odd terms. Test the two simultaneous integer equations with the same coprime u,v, allowing different exponents on c and a.

**Why it mattered in the search**

This would rule out the entire family where both odd terms are squares, with all three original exponents free. Every remaining counterexample would supply a prime ramified in the real quadratic field Q(√M) already inside the Frey 4-division field. The nonsquare family would still require exclusion.

**What this argument left unresolved**

At least height the square branch can still have two or more odd primes in B, both D+O and |D−O| proper powers with different exponents, and neither D nor 2D a power of exponent at least three. O=1 with D of larger support and D−1 nonsquare is also unresolved. At arbitrary height a strict descent for B=2^h L^j, L≥5, e≥5 prime and B^e neither square nor cube does not exclude its starting point. No universal odd-valuation witness or Beal contradiction follows.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S005](../sources/s001.md#s005) [S128](../sources/s076.md#s128) [S137](../sources/s076.md#s137) [S147](../sources/s076.md#s147) [S151](../sources/s151.md#s151) [S153](../sources/s151.md#s153) [S164](../sources/s151.md#s164) [S165](../sources/s151.md#s165) [S166](../sources/s151.md#s166) [S178](../sources/s151.md#s178) [S184](../sources/s151.md#s184) [S233](../sources/s226.md#s233) [S272](../sources/s226.md#s272) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S307](../sources/s301.md#s307) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S332](../sources/s301.md#s332) [S442](../sources/s376.md#s442) [S465](../sources/s451.md#s465) [S484](../sources/s451.md#s484) [S485](../sources/s451.md#s485) [S487](../sources/s451.md#s487) [S538](../sources/s526.md#s538) [S539](../sources/s526.md#s539) [S595](../sources/s526.md#s595) [S613](../sources/s601.md#s613) [S651](../sources/s601.md#s651) [S715](../sources/s676.md#s715) [S734](../sources/s676.md#s734) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S803](../sources/s751.md#s803) [S838](../sources/s826.md#s838)

[Catalogue entry](../../research/catalogue/part-07.md#odd-multiplicity-on-an-odd-term) · [Related note](../../proofs/FreyDivisionFields.md) · [Source record (JSON)](../records/odd-multiplicity-prime-on-an-odd-term.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-quadratic-field-from-the-two-odd-terms) — The nonsquare case supplies the required prime by reduction modulo eight. In the square case the established theorem supplies a prime of valuation 2 modulo 4.
- **Written argument · support** · [ModularDegree.md](../../proofs/ModularDegree.md#all-full-rational-2-torsion-endpoints) — Gives the exact coprime factorization when the odd terms are squares, the smaller-neighbor criterion, and the power-of-two and common-exponent cases covered there.
- **Written argument · support** · [OddSquareNeighbors.md](../../proofs/OddSquareNeighbors.md) — Proves the odd-term witness for every least counterexample whose even base has at most one odd prime divisor, and in that range at every height if the even term is square or cube. Gives an independent descent when the doubled even half and both odd roots have exponents at least three.

</details>

**Uses**

- [How many odd primes must divide the even base when both odd terms are squares?](squares.md#two-odd-primes-in-the-even-base-of-an-odd-square-equality)
- [When does twice the even half of the odd square roots give a smaller three-power equality?](squares.md#descent-from-twice-the-even-half)
- [Must a quadratic subfield of the Frey 8-division field ramify at a prime at least five?](division.md#quadratic-ramification-at-a-forced-fourth-power-prime)
- [Which primitive triples can a chain of rational 2-isogenies reach?](modular.md#primitive-triples-reached-by-rational-2-isogenies)

**See also**

- [Which primitive sums can have all fourth-power witnesses away from six on the even term?](division.md#fourth-power-witness-on-an-odd-term)
- [Can every classical comparison form require unbounded trace degrees at two fixed least witnesses?](witness.md#unbounded-trace-degrees-at-two-fixed-witnesses)

<a name="prime-away-from-six-in-the-fourth-power-free-part"></a>

### Must a prime at least five survive after removing fourth powers?

- **Setting** · Let X=Aʳ, Y=Bˢ and H=Cᵘ=X+Y be positive and primitive. The three reduced exponents independently range over 4 and all odd primes. The bases exceed one, the terms are pairwise coprime and the even term is divisible by eight. These facts hold at every height.
- **Setting** · For each positive integer N, let K₄(N) be the product of the prime powers with exponent vℓ(N) reduced modulo four to 0,1,2,3. The primes and valuations in the three original bases are unrestricted.

**Conclusion under these assumptions**

For every equality in this setting there is a prime ℓ≥5 dividing K₄(XYH), equivalently a prime ℓ≥5 for which 4 does not divide vℓ(XYH).

**Argument**

Extract fourth powers. Of the 100 ordered coefficient assignments at 2 and 3, every pattern can be treated by writing the odd terms as x⁴ and 3ʲz⁴. Modulo eight the even term must be their difference, with j=0 or 2. The pure difference theorem treats j=0. For j=2, reduction modulo sixteen and three leaves Lucas's single quartic. Check its only primitive positive point against the original exponent on H. Apply Tate uniformization at the forced prime.

**Why it mattered in the search**

This excludes every primitive counterexample whose fourth-power-free factors use only 2 and 3, even with arbitrary other prime factors in the fourth powers. At the supplied prime the classical Frey curve has inertia of order two or four on its full 8-torsion.

**What this argument left unresolved**

A prime ℓ≥5 must divide a single odd-labelled term with multiplicity indivisible by four, but its size, its placement and any contradiction from the resulting ramification remain open. The witness may itself be an exponent prime.

**Sources cited in the record** · [S595](../sources/s526.md#s595) [S613](../sources/s601.md#s613) [S803](../sources/s751.md#s803)

[Read the note](../../proofs/FreyDivisionFields.md#a-prime-away-from-six-after-removing-fourth-powers) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/prime-away-from-six-in-the-fourth-power-free-part.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-prime-away-from-six-after-removing-fourth-powers) — Reconciles every coefficient assignment at 2 and 3 in both positive placements. The difference theorem and Lucas's equal-coordinate classification leave only 1+8=9, which fails the right-hand power condition. For m=vℓ(XYH) the full 8-torsion inertia has order 4/gcd(4,m) at the supplied prime.
- **Written argument · support** · [part-06.md](../../research/catalogue/part-06.md#a-prime-away-from-six-after-removing-fourth-powers) — Unique factorization and pairwise coprimality reduce failure to 100 ordered coefficient assignments independently of the exponents and base supports.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/Bennett-BullAusMS-2021.pdf#page=1>) — The opening of §1 states the established impossibility of x⁴−y⁴=wⁿ for coprime positive x,y, positive w and n≥2. This is the pure difference result, independent of the later asymptotic bounds with extra coefficients.
- **Reference** · [numdam.org](<https://www.numdam.org/article/NAM_1877_2_16__409_1.pdf#page=8>) — Lucas, Remarque I, printed page 415, gives equality of the positive variables for 9z⁴−w⁴=8v⁴ taken separately. Hence (x,y,z)=(1,1,1) is the only primitive positive point on x⁴+8y⁴=9z⁴.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.fourth_remainder_odd_terms` — Checks odd fourth powers modulo sixteen and the sum and difference restrictions modulo eight for all four exponents of the coefficient three.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.fourth_remainder_nine_signs` — Checks both signs modulo sixteen for all possible exponents of two, and excludes x⁴=9z⁴+8y⁴ modulo three whenever y is a unit.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.nine_not_higher_power` — The valuation at three proves aᵈ≠9 for every natural base and every exponent d≥3. The cited global quartic theorems enter in the written proof.
- **Reference** · [people.math.harvard.edu](<https://people.math.harvard.edu/~ctm/home/text/others/tate/tate-unif/tate-unif.pdf#page=18>) — Tate's description of the finite-order points gives the 8-torsion field by adjoining μ₈ and an eighth root of the parameter after splitting multiplicative reduction.
- **Written argument · support** · [ModularDegree.md](../../proofs/ModularDegree.md) — At each odd prime dividing XYH a primitive sum gives multiplicative reduction and minimal Frey discriminant valuation twice the valuation of XYH.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**See also**

- [Can the three power roots lift the generic point of the cubic through an isogeny?](cubes.md#isogeny-lift-after-adjoining-the-three-power-roots)
- [When must a prime away from the largest reduced exponent survive level lowering?](modular.md#odd-witness-away-from-exponent)
- [Which exponent labels preclude a rational half of the marked cubic point?](cubes.md#fourth-powers-and-repeated-exponents-rule-out-rational-halves)

<a name="quadratic-ramification-at-a-forced-fourth-power-prime"></a>

### Must a quadratic subfield of the Frey 8-division field ramify at a prime at least five?

- **Setting** · Take any positive primitive equality X=Aʳ, Y=Bˢ, H=Cᵘ=X+Y in nonunit bases. Each exponent is independently 4 or an odd prime. Put V=XYH, let E be the elliptic curve y²=x(x−X)(x+Y), and write Lₙ=ℚ(E&#91;n&#93;). All heights and prime supports are allowed.
- **Input** · Some prime ℓ≥5 has 4∤vℓ(V). At each such prime the inertia group on E&#91;8&#93; has order 4/gcd(4,vℓ(V)). [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-prime-away-from-six-after-removing-fourth-powers)
- **Input** · L₄=ℚ(i,√X,√Y,√H), and every abelian subfield of L₃ over ℚ is unramified at primes at least five. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-intersection)

**Conclusion under these assumptions**

For every equality in the setting there exist a prime ℓ≥5 with 4∤vℓ(V) and a quadratic field D over ℚ contained in L₈ such that ℓ divides the discriminant of D.

**Argument**

Put M equal to the product of the two odd terms. For nonsquare M use its residue modulo eight and the 4-division field. For square M write the odd terms as u²,v², put the odd summand at the positive Frey root, and halve a rational order-four point to obtain √(uv) over the 8-division field. Use the odd-term witness theorem to prove ramification.

**Why it mattered in the search**

Every counterexample supplies an explicit real quadratic character in the Frey 8-division field, ramified at a divisor of an odd term and linearly disjoint from the 3-division field. In the square-product case this detects inertia of order two which acts trivially at level four.

**What this argument left unresolved**

A counterexample would carry this quadratic field. The field depends on the actual odd terms. An independent contradiction for such an equality, or a bound permitting its elimination, remains open.

**Sources cited in the record** · [S164](../sources/s151.md#s164)

[Read the note](../../proofs/FreyDivisionFields.md#the-quadratic-field-from-the-two-odd-terms) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/quadratic-ramification-at-a-forced-fourth-power-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-quadratic-field-from-the-two-odd-terms) — D=ℚ(√M) for nonsquare M and D=ℚ(√&#91;4&#93;M) for square M. In both cases proves existence of an odd-term prime at least five ramifying in D. Checks the twist under exchanging the summands, the order-four point, the field of its halves and disjointness from L₃.
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term) — The only positive primitive sum with even term a perfect power divisible by eight and both odd terms fourth powers away from three is 1+8=9 up to summand order. Hence a primitive Beal equality has a witness on an odd term.
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-prime-away-from-six-after-removing-fourth-powers) — Gives the earlier fourth-power witness and its full inertia order at every height.
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-intersection) — L₄=ℚ(i,√X,√Y,√H) and every abelian subfield of L₃ is unramified at primes at least five.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1704.06190#page=1>) — Yelton, Theorem 1(a), describes the 4- and 8-division fields. The rational root differences give the asserted L₄. Explicit doubling of the chosen points proves the inclusion of the particular real quadratic field in L₈.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.frey_quadratic_witness_duplication` — The cleared tangent formula factors as a square in a coordinate translated to a two-torsion root. The elliptic group law and its field interpretation enter in the written proof.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.frey_quadratic_witness_four_point` — Checks the order-four candidate's point equation and vanishing duplication numerator over an arbitrary commutative ring.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Must a prime at least five survive after removing fourth powers?](division.md#prime-away-from-six-in-the-fourth-power-free-part)

**See also**

- [Can intersections of the Frey division fields constrain distinct exponent labels?](division.md#the-intersection-of-the-frey-division-fields)
- [Can the largest prime left after removing fourth powers give a computable height bound?](division.md#effective-height-from-the-fourth-power-free-part)

<a name="quartic-height-from-one-outside-fourth-power-factor"></a>

### How does the height depend effectively on the smallest fourth-power factor outside the given primes?

- **Setting** · Take positive coprime integers X,Y with H=X+Y. This includes every primitive three-power equality at any height, with all reduced labels, repetitions, placements and base multiplicities allowed.
- **Additional condition** · Fix B₀≥5. Assume every prime greater than B₀ has valuation in XYH divisible by four. Pairwise coprimality then makes the full part of each T in {X,Y,H} supported above B₀ an integer fourth power w&#95;T⁴. Let m be the least of these three roots.

**Conclusion under these assumptions**

There is an algorithm giving integers K,D≥1 from B₀ alone such that m⁴≤H≤K·m^D for every such sum. In particular H≤K when one entire term is supported on primes at most B₀, and H≤K² whenever w&#95;T^(2D)≤H for one term.

**Argument**

Enumerate the coefficients of the signed binary quartics. Apply Proposition 6.1 to the affine coordinates obtained by dividing only by the supported part of the target fourth root. Their denominators are reduced, so their individual heights control the numerator of the largest original term in either placement. Take the finite maximum of the splitting-field constants and show how the original labels restrict the outside valuations.

**Why it mattered in the search**

This gives a computable height cutoff without controlling the other two prime supports or any original label whenever one outside fourth-power factor is bounded. Above K² the prime powers above B₀ must contribute more than H^(2/D) to each term, including the smaller summand. A finite remainder still requires exclusion.

**What this argument left unresolved**

The integer roots of a genuine equality make w&#95;T a d-th power for an odd label d and give the outside part of the original base for label four. An effective upper bound for m in terms of B₀ alone is still missing. No bounded range has been searched.

**Sources cited in the record** · [S442](../sources/s376.md#s442)

[Read the note](../../proofs/FreyDivisionFields.md#height-from-one-fourth-power-factor) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/quartic-height-from-one-outside-fourth-power-factor.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#height-from-one-fourth-power-factor) — Checks all sign placements, separability and triangular connectivity even for reducible forms, the splitting fields, the primes in the height estimate and primitive normalization. Gives integer K,D by a finite prescription, the cutoff when any term is smooth, and the size threshold for each outside fourth-power factor.
- **Reference** · [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/BuEvGy-AAdef.pdf#page=32>) — Bugeaud–Evertse–Győry, Proposition 6.1 and (6.2), bound each absolute logarithmic affine coordinate height for a decomposable form with fixed nonzero integral value at S-integers. The constants for the form are effective including regulator dependence.
- **Reference** · [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/BuEvGy-AAdef.pdf#page=12>) — Conditions (2.12) and (2.13) hold for a binary form with at least three pairwise nonproportional linear factors. The quartic in either placement has four.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.quartic_outside_normalize` — The signed homogeneous identity holds over a field after division by any nonzero fourth-root factor.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.quartic_outside_height_recovery` — In both placements the upper estimate for H from the companion terms implies the explicit bound by twice the maximum coefficient times the fourth power of the larger numerator.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.quartic_outside_multiplicities` — From d a=4 b and coprimality of d and four, obtains a single k with a=4 k and b=d k. This applies at each outside prime of an odd-labelled term.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Extends**

- [Can the largest prime left after removing fourth powers give a computable height bound?](division.md#effective-height-from-the-fourth-power-free-part)

<a name="ramified-quadratic-prime-retained-at-an-exponent"></a>

### Must one ramified prime also survive level lowering at an exponent of the same equality?

- **Setting** · If Beal counterexamples exist, take any positive primitive one X+Y=H of least height H and any presentation with each exponent independently reduced to 4 or an odd prime. Put V=XYH, let M be the product of its two odd terms, and let I consist of its distinct exponent labels at least five. All placements and base multiplicities are allowed.
- **Input** · The four signatures using only 3 and 4 have been excluded, hence I is nonempty. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)
- **Input** · For nonsquare M take D=ℚ(√M) and for square M take D=ℚ(√&#91;4&#93;M). This real quadratic field is contained in ℚ(E&#91;8&#93;), and a prime at least five on an odd term divides its discriminant. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-quadratic-field-from-the-two-odd-terms)

**Proposed statement left undecided**

There are a prime ℓ≥5 dividing disc(D) and a label p∈I of this presentation for which ℓ≠p and p does not divide vℓ(V).

**What was tried**

Use the two possible ramified multiplicities to test an odd fourth power, bound the primes occurring simply in an odd base or its square root, and apply the published radical partition. Test the unrestricted local implication by constructing primitive sums with two exact global powers and prescribed local roots for the third.

**Why it mattered in the search**

The same place would supply quadratic ramification and nontrivial inertia on the Frey p-torsion. It would give a retained companion prime for the forbidden-divisor theorem for at least one base of every least counterexample. One would still need to force an actual divisor of that base into the resulting forbidden set.

**What this argument left unresolved**

The universal claim requires a global exclusion of any least counterexample with even cube and odd labels 4,p, and an argument for other configurations outside the height and radical criteria. The local controls leave the original third global power unused. Even on the proved overlap branch, a different prime in the forbidden set would have to divide the designated base.

**Possible sources in related files** · [S020](../sources/s001.md#s020) [S089](../sources/s076.md#s089) [S099](../sources/s076.md#s099) [S101](../sources/s076.md#s101) [S103](../sources/s076.md#s103) [S137](../sources/s076.md#s137) [S151](../sources/s151.md#s151) [S155](../sources/s151.md#s155) [S157](../sources/s151.md#s157) [S164](../sources/s151.md#s164) [S184](../sources/s151.md#s184) [S208](../sources/s151.md#s208) [S211](../sources/s151.md#s211) [S226](../sources/s226.md#s226) [S235](../sources/s226.md#s235) [S273](../sources/s226.md#s273) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S302](../sources/s301.md#s302) [S325](../sources/s301.md#s325) [S331](../sources/s301.md#s331) [S332](../sources/s301.md#s332) [S348](../sources/s301.md#s348) [S442](../sources/s376.md#s442) [S453](../sources/s451.md#s453) [S457](../sources/s451.md#s457) [S459](../sources/s451.md#s459) [S465](../sources/s451.md#s465) [S466](../sources/s451.md#s466) [S484](../sources/s451.md#s484) [S539](../sources/s526.md#s539) [S590](../sources/s526.md#s590) [S595](../sources/s526.md#s595) [S597](../sources/s526.md#s597) [S608](../sources/s601.md#s608) [S613](../sources/s601.md#s613) [S618](../sources/s601.md#s618) [S620](../sources/s601.md#s620) [S621](../sources/s601.md#s621) [S645](../sources/s601.md#s645) [S661](../sources/s601.md#s661) [S722](../sources/s676.md#s722) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S766](../sources/s751.md#s766) [S768](../sources/s751.md#s768) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S803](../sources/s751.md#s803) [S818](../sources/s751.md#s818) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-06.md#one-prime-for-quadratic-ramification-and-level-lowering) · [Related note](../../proofs/FreyDivisionFields.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/ramified-quadratic-prime-retained-at-an-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-quadratic-field-from-the-two-odd-terms) — In nonsquare M the ramified odd primes have odd valuation in M. In square M they have valuation two modulo four. Each set has a member at least five and all its members lie on odd terms.
- **Written argument · support** · [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) — Analyzes distinct retained primes across all eligible labels and restricts simultaneous failure using Wieferich congruences. These primes may lie outside the quadratic discriminant.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#what-the-equality-supplies-at-two-places) — At an odd prime ℓ≠p of multiplicative reduction, inertia on E&#91;p&#93; has parameter 2vℓ(V) modulo p.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#can-the-two-companion-powers-force-a-forbidden-divisor) — The comparison producing forbidden divisors applies at any actual prime label p≥5 with a distinct retained prime. It leaves open whether a forbidden divisor occurs.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#when-a-ramified-odd-prime-survives-level-lowering) — Height and radical criteria for overlap, and exact placement criterion on H^103≤R^156. At any height an even cube with odd labels 4,p has every ramified prime removed at its only eligible label. This is an implication for a hypothetical equality, not an example of one.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#local-power-conditions-with-disjoint-prime-sets) — For every three distinct prime labels at least five, either square case and every fixed finite set, constructs infinitely many primitive sums with two genuine odd powers, local roots for the even term at all specified primes and odd-base primes, and disjoint ramified and retained sets. A fresh prime of multiplicity one prevents the third global power.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.ramified_retained_fourth_mask` — If a ramified multiplicity is odd or twice an odd integer, divisibility by 4 or by p implies divisibility by p.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Must a quadratic subfield of the Frey 8-division field ramify at a prime at least five?](division.md#quadratic-ramification-at-a-forced-fourth-power-prime)

**See also**

- [Can all eligible exponents fail the prime-divisor test at once?](modular.md#simultaneous-singleton-witnesses)
- [When do large exponent products force a prime that survives level lowering?](witness.md#retained-primes-from-large-exponent-products)
- [Does the large exponent on the even term always have an odd witness different from itself?](traces.md#distinct-witness-at-the-even-exponent)
- [Which primes can a retained odd prime forbid from dividing a designated power base?](witness.md#frey-forbidden-base-divisors)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="rank-of-unit-pairs-from-cyclic-frey-isogenies"></a>

### Can the unit pairs from the Frey isogenies bound the smallest exponent?

- **Setting** · Take every positive primitive equality X=A^r, Y=B^s, X+Y=H=C^u with nonunit bases and the least reduced exponent (4 or an odd prime) on each term. Write D=sf(XYH) and p=min(r,s,u). This includes a possible least-height counterexample. No common label, prime support or auxiliary divisor is prescribed.
- **Additional condition** · Consider p&gt;5, since smaller p already bounds one label. Label the three rational nonidentity two-torsion points of the Frey curve so its Legendre parameter is X/H. An odd-degree quotient transports this same ordering.
- **Input** · Every primitive sum with 8 dividing XYH, in particular every equality in the setting, has full GL₂(F&#95;p) image on its classical Frey curve for every prime p≥5. This action permutes all p+1 cyclic subgroups of order p transitively. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection)
- **Input** · For a subgroup of (C&#42;)² of finite rank d, the number of ordered pairs in it summing to one is at most 2^(8d+8), by Beukers–Schlickewei, Theorem 1.1. [webspace.science.uu.nl](<https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1>)

**Unproved target**

For every equality in the setting, the p+1 Legendre pairs (λ&#95;L,1−λ&#95;L) on the marked quotients E/L are distinct and their generated subgroup of (Q̄&#42;)² has rank at most F(D) for some computable function F independent of the height, the labels and the other prime factors.

**Route considered**

Specify the ordering of the two-torsion and count distinct quotient parameters at the actual Frey curve. At an actual odd prime ℓ≠p of XYH, use the multiplicative Tate quotients and transport the resulting valuation vectors through the Galois orbit to determine the rank modulo torsion. Keep ordinary local ramification separate from valuations of the quotient parameters. If rank growth prevents a cutoff, test whether the two full orbit products (norms for a transitive orbit of distinct values) still give a pair summing to one.

**Why it mattered in the search**

This would bound the smallest actual exponent by 2^(8F(D)+8)−1. A second bounded exponent would still be needed for the existing fixed-D finiteness argument, and isolated equalities for varying D would still need exclusion. A rank growing at least linearly with p on every such equality would make the count alone ineffective for this purpose.

**What this argument left unresolved**

The count now reads p+1≤2^(8(p+2)). The open component is an independent effective upper bound on p at fixed D for genuine equalities. Allowing auxiliary p to vary on a fixed ordinary sum proves rank growth for those auxiliary levels, but does not refute such a bound on actual exponent labels.

**Sources cited in the record** · [S044](../sources/s001.md#s044) [S682](../sources/s676.md#s682)

[Catalogue entry](../../research/catalogue/part-02.md#unit-pairs-from-cyclic-isogenies-of-the-frey-curve) · [Related note](../../proofs/FreyDivisionFields.md) · [Source record (JSON)](../records/rank-of-unit-pairs-from-cyclic-frey-isogenies.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection) — Full residual image, rational two-torsion and multiplicative reduction at every odd prime of XYH. This provides the conjugate lines and an actual place of multiplicative reduction.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/1708.08637>) — Describes finite subgroups and quotients of the Tate curve via isogenies. The rank for the actual Legendre pairs is a separate calculation.
- **Written argument · support** · [part-02.md](../../research/catalogue/part-02.md#unit-pairs-from-cyclic-isogenies-of-the-frey-curve) — The rank bound in Theorem 1.1 would bound p if its p+1 pairs are distinct and the rank of the group they generate can be bounded at fixed D.
- **Written argument · support** · [FreyIsogenyUnitPairs.md](../../proofs/FreyIsogenyUnitPairs.md#independence-at-one-bad-prime) — The p+1 pairs are distinct and independent modulo torsion on every equality in the question. Each selection of k lines generates rank k. A uniform effective bound on this rank requires exactly a uniform effective bound on the actual least label up to the shift by one.
- **Written argument · support** · [FreyIsogenyUnitPairs.md](../../proofs/FreyIsogenyUnitPairs.md#both-products-with-their-signs) — The full orbit gives norms t^(p+1) and (1−t)^(p+1). On the actual positive sum their sum is strictly below one.

</details>

**Uses**

- [Which residual Galois images can occur on the classical Frey curve?](division.md#full-galois-image-for-the-classical-frey-curve)

**See also**

- [Do the three integer roots force a seventh solution of the same unit equation?](traces.md#seventh-unit-solution-from-the-three-integer-roots)
- [Which powers and roots of the six ratios give another ordered unit pair at the integer point?](traces.md#unit-pairs-on-rational-powers-of-the-seed-ratios)
- [What are the height, ideal norms and rational-prime contributions of the smaller products at the four conjugate halves?](cubes.md#quartic-half-norms-and-ramification)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)

<a name="the-intersection-of-the-frey-division-fields"></a>

### Can intersections of the Frey division fields constrain distinct exponent labels?

- **Setting** · Use the classical Frey curve of a primitive positive sum with 8 dividing XYH.
- **Additional condition** · For the explicit intersection with level four, take a least-height counterexample, its largest prime label p≥5 and the lcm m of the other labels coprime to p.

**Conclusion under these assumptions**

The fields at any finite set of distinct odd primes are jointly linearly disjoint. When m=4t, the intersection with the p-division field is quadratic exactly when an odd-labelled base is p times a square or pt times a square.

**Argument**

Compare quotients of the residual images and determine the quadratic classes in the fourth-division field from the bases.

**Why it mattered in the search**

The calculation exhausts the proposed field-intersection compatibility test for the moving exponent labels.

**What this argument left unresolved**

Both intersection degrees already occur for sums with two exact powers. The compatibility does not force a further base exclusion.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S151](../sources/s151.md#s151) [S164](../sources/s151.md#s164) [S184](../sources/s151.md#s184) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S442](../sources/s376.md#s442) [S465](../sources/s451.md#s465) [S484](../sources/s451.md#s484) [S539](../sources/s526.md#s539) [S595](../sources/s526.md#s595) [S613](../sources/s601.md#s613) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S803](../sources/s751.md#s803)

[Catalogue entry](../../research/catalogue/part-07.md#the-intersection-of-the-frey-division-fields) · [Related note](../../proofs/FreyDivisionFields.md) · [Source record (JSON)](../records/the-intersection-of-the-frey-division-fields.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-intersection) — The fields at any finite set of distinct odd primes are jointly linearly disjoint. When m=4t, the intersection with the p-division field is quadratic exactly when an odd-labelled base is p times a square or pt times a square.

</details>

<a name="two-odd-term-exponents-from-the-fourth-power-free-part"></a>

### Can the primes left after removing fourth powers bound exponents on both odd terms?

- **Setting** · Take any primitive positive X+Y=H in three nonunit powers with independently reduced exponents 4 or odd primes. Exactly two terms are odd. Define P₄ as the largest prime whose multiplicity in XYH is not divisible by four. No cutoff is prescribed for P₄, the labels, height or supports.
- **Input** · A prime at least five of multiplicity indivisible by four occurs on an odd term. On factoring each whole term as a fourth power times a fourth-power-free coefficient, all coefficient primes are at most P₄. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term)

**Conclusion under these assumptions**

There is a terminating algorithm returning F(P₄) such that each of the two odd terms admits a reduced exponent at most F(P₄). The labels can be reselected independently.

**Argument**

Choose label 4 on a fourth power. Every other odd target z^r supplies an odd ℓ≤P₄ dividing z outside 2ab in the signed extraction a x^4 ± b y^4=z^r. Use a degree-two isogeny to the conjugate twist, a bounded-order scalar splitting of the sign cocycle, and rational residual descent. Raynaud's inertia criteria and Oesterlé's torsion bound give effective absolute irreducibility. Strong Serre modularity gives weight two and bounded conductor prime to ℓ. Raising the trace comparison at ℓ to a controlled power kills the scalar. Its nonzero integral norm bounds r by (1) of the proof.

**Why it mattered in the search**

At all heights, including a least counterexample, both odd terms have bounded labels at fixed P₄. No squarefree part, signature, parity placement or height condition is added. An unbounded least label on either odd term would force unbounded P₄.

**What this argument left unresolved**

This bounds every reduced label on each non-fourth-power odd term and allows label 4 otherwise. It gives no effective maximum height or bound for the even label by this method. Primes of depth 2 modulo 4 need not occur in sf(XYH). The stronger squarefree-part problem, growing P₄ and exclusion of isolated equalities remain open.

**Sources cited in the record** · [S001](../sources/s001.md#s001) [S167](../sources/s151.md#s167) [S183](../sources/s151.md#s183) [S187](../sources/s151.md#s187) [S220](../sources/s151.md#s220) [S222](../sources/s151.md#s222) [S261](../sources/s226.md#s261) [S785](../sources/s751.md#s785)

[Catalogue entry](../../research/catalogue/part-03.md#two-odd-term-exponents-from-the-fourth-power-free-part) · [Related note](../../proofs/FreyDivisionFields.md) · [Lean (supporting steps)](../../lean/OddQuarticExponents.lean) · [Source record (JSON)](../records/two-odd-term-exponents-from-the-fourth-power-free-part.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#height-from-one-fourth-power-factor) — Signed fourth-power extraction and finite coefficient lists at fixed P₄. The fixed-curve finiteness argument provides no effective label bound.
- **Written argument · support** · [part-03.md](../../research/catalogue/part-03.md#two-odd-term-exponents-from-the-fourth-power-free-part) — The starting dichotomy on each odd term and signed binomial follow by prime factorization and primitivity. The question at this revision had no comparison at r.
- **Written argument · claim** · [OddQuarticExponents.md](../../proofs/OddQuarticExponents.md) — Explicit F(B) for every B≥P₄ and both odd terms independently. For all other labels and supports, both signs, real, imaginary and split cases, ℓ=3 and r dividing a base, the proof checks the actual isogenies, local conditions, oddness, twists, irreducibility, conductor and nonzero trace obstruction. No effective height conclusion.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2007.11486v3#page=5>) — Pacetti–Villagra Torcomian, (4) and Proposition 2.2, supply the curve and conjugate twist model. The scalar descent and conductor bounds here do not assume their real-unit hypothesis.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/alg-geom/9208002#page=13>) — Ribet (6.3), Tate vanishing for discrete algebraic scalars with trivial action. The proof normalizes the cochain at every prime outside 2ab and bounds its order.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/alg-geom/9602014v2#page=4>) — Silverberg–Zarhin Theorems 4.1 and 4.2 give unipotent inertia after adjoining full 3- or 5-torsion away from that torsion characteristic.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1910.12303v2#page=11>) — Baldi–Grossi Proposition 3.2.3 bounds each conductor exponent from the wild image over the rational completion.
- **Reference** · [aghitza.github.io](<https://aghitza.github.io/publications/translation-serre-duke.pdf#page=11>) — Serre §2.8 Proposition 4 and proof give the weight and the Raynaud alternatives at r with finite flatness and cyclotomic determinant on inertia.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1707.00364#page=21>) — Derickx–Kamienny–Stein–Stoll Theorem 6.1 gives the explicit Oesterlé bound for rational prime-order torsion over fields of degree at least three. The proof notes the degree one and two results as well.
- **Reference** · [math.ucla.edu](<https://www.math.ucla.edu/~shekhar/papers/results.pdf#page=18>) — Khare–Wintenberger I, Theorems 1.2 and 9.1, give the refined weight and level conclusion including even level with hypothesis (H).
- **Reference** · [doi.org](<https://doi.org/10.1007/s00222-009-0207-5>) — Kisin proves hypothesis (H), completing the general modularity input.
- **Lean · support** · [OddQuarticExponents.lean](../../lean/OddQuarticExponents.lean) `Beal.OddQuarticExponents.signed_norm` — The signed norm identity over any commutative ring with the indicated square root.
- **Lean · support** · [OddQuarticExponents.lean](../../lean/OddQuarticExponents.lean) `Beal.OddQuarticExponents.model_identities` — Coefficients of the quotient model relative to the conjugate twist and discriminant factorization.
- **Lean · support** · [OddQuarticExponents.lean](../../lean/OddQuarticExponents.lean) `Beal.OddQuarticExponents.quotient_map` — The rational functions for the degree-two map satisfy the quotient equation where the denominator is nonzero.
- **Lean · support** · [OddQuarticExponents.lean](../../lean/OddQuarticExponents.lean) `Beal.OddQuarticExponents.multiplicative` — Exactly one factor vanishes and c₄ is nonzero in every odd residue characteristic at a good input unit.
- **Lean · support** · [OddQuarticExponents.lean](../../lean/OddQuarticExponents.lean) `Beal.OddQuarticExponents.sign_cocycle` — The mod-two identity for the scalar cocycle.
- **Lean · support** · [OddQuarticExponents.lean](../../lean/OddQuarticExponents.lean) `Beal.OddQuarticExponents.conjugation_sign` — The determinant sign correction at complex conjugation.
- **Lean · support** · [OddQuarticExponents.lean](../../lean/OddQuarticExponents.lean) `Beal.OddQuarticExponents.scalar_removal` — Elimination of an Mth root of unity by raising the trace to the Mth power.
- **Lean · support** · [OddQuarticExponents.lean](../../lean/OddQuarticExponents.lean) `Beal.OddQuarticExponents.trace_power_gap` — For positive M and real q&gt;1, a complex number satisfying the Hasse bound cannot have Mth power (1+q)^M.

Recorded checks from the repository root

```sh
lake env lean lean/OddQuarticExponents.lean
```

</details>

**Uses**

- [Which primitive sums can have all fourth-power witnesses away from six on the even term?](division.md#fourth-power-witness-on-an-odd-term)

**See also**

- [Can the largest prime left after removing fourth powers give a computable height bound?](division.md#effective-height-from-the-fourth-power-free-part)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Can a retained prime bound the exponent of the term it divides?](support.md#companion-exponent-from-a-retained-prime)
- [Does the characteristic prime retain residual inertia or have a matching good specialization in the companion comparison?](remainders.md#characteristic-prime-inertia-and-local-match)

<a name="companion-multiplicities-in-yao-rational-division"></a>

### Which full companion multiplicities survive rational division on Yao’s six curves?

- **Setting** · Primitive positive sum a₁+a₂=c, X=(a₁,a₂,−c), H=log c, cyclic (i,j,k), sᵢ=−Xⱼ/Xₖ. Use Yao’s actual marked twists (7.1)–(7.3) at ν=4,6 without changing the cyclic order.
- **Additional condition** · For the direct estimate suppose P&#95;{ν,i}=&#91;b&#93;Q over ℚ, b≥1 supported on primes ≥7 of Xᵢ. This is a test of rational divisibility. For its application take all three terms to be nonunit powers with independently reduced labels, including a least counterexample. No rank, support or height restriction is imposed.
- **Input** · Yao v1, Proposition 8.3 supplies the required prime powers q^⌊(v&#95;q(Xᵢ)−1)/2⌋ in rational division when q≥7 divides Xᵢ to depth ≥3 and the specified first-layer equivariant class-group homomorphism space for ν is zero. The proof note checks this implication. [hexagonmath.org](<https://hexagonmath.org/pdf/2612.00786v1#page=27>)

**Conclusion under these assumptions**

For (d₀,d∞)=(4,4) or (3,6) respectively, take A the maximum of the two sums of rℓ log ℓ at ℓ≥5 on Xⱼ or Xₖ with d₀ or d∞ not dividing rℓ=vℓ(a₁a₂c). Each signed valuation persists exactly and A≤h(πν Q)≤(h(sᵢ)+log 9)/b²+log cν for c₄=12, c₆=72. Also b² max{(log 2)/2,A−log cν}≤h(sᵢ)+log 9. For three powers the full sum of r&#95;q log q at q≥7 with at least one of the two homomorphism spaces zero is ≤12 log(2(H+log 9)/log 2).

**Argument**

Descend multiplication on the two untwisted good models and compare the two values of a twist monomial. Its valuation forces the branch, whose local degree is one for multiplication away from the index. At the least prime of b&gt;1, Hasse and the reduced 2-point force a pole in the first doubling. Combine the homogeneous height estimates and this restricted gap with Yao’s first-layer argument, independently for all six marks.

**Why it mattered in the search**

If q^(2⌊(r&#95;q−1)/2⌋) times the indicated maximum exceeds h(sᵢ)+log 9, the corresponding first-layer quotient is forced. Both quotients are forced when both tests pass. The aggregate estimate sharpens the unconditional term in Yao’s support criterion without assuming any companion contributes a fixed fraction of height.

**What this argument left unresolved**

A small or vanishing companion sum gives no height-independent bound on b here. This estimate allows the two homomorphism spaces to be nonzero simultaneously at all prime divisors above five. This argument gives no upper bound for their weighted support, no universal height bound, and no exclusion of isolated counterexamples.

**Sources cited in the record** · [S432](../sources/s376.md#s432) [S656](../sources/s601.md#s656)

[Read the note](../../proofs/YaoDivision.md) · [Lean (supporting steps)](../../lean/YaoDivision.lean) · [Source record (JSON)](../records/companion-multiplicities-in-yao-rational-division.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [YaoDivision.md](../../proofs/YaoDivision.md) — Every cyclic placement and all three branch fibres, including the exact local loss whenever πν Q reduces to 1, even at a divisor of the index. Equations (1)–(3) are direct. Equations (4)–(5) check and apply the first-layer implication, sum over the six marks and distinguish the remaining support condition.
- **Lean · support** · [YaoDivision.lean](../../lean/YaoDivision.lean) `Beal.YaoDivision.marks; Beal.YaoDivision.twist4; Beal.YaoDivision.twist6; Beal.YaoDivision.indices; Beal.YaoDivision.duplication` — Marked equations, the two twist monomials, their branch divisibility tests and the cleared homogeneous duplication pairs.
- **Lean · support** · [YaoDivision.lean](../../lean/YaoDivision.lean) `Beal.YaoDivision.lower4; Beal.YaoDivision.lower6; Beal.YaoDivision.constants; Beal.YaoDivision.division_gap; Beal.YaoDivision.residual` — Archimedean lower bounds, integer constant comparisons, the logarithmic implication from a first pole and the prime-depth arithmetic. Good reduction, heights and class field arguments are written proofs.
- **Reference** · [hexagonmath.org](<https://hexagonmath.org/pdf/2612.00786v1#page=22>) — Yiran Yao, A Conditional Proof of Beal’s Conjecture, with Geometric and Arithmetic Reductions, 2612.00786v1, §§7–9. Signed marks, Proposition 8.3, Lemma 8.5, Theorem 8.6 and the additional hypothesis in Corollary 9.5. No conditional abc input is used.
- **Reference** · [stacks.math.columbia.edu](<https://stacks.math.columbia.edu/tag/0BF9>) — Lemmas 39.9.8 and 39.9.9 give the degree in both characteristics and étaleness for multiplication away from the characteristic.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product) — The prime outside six of noncubic multiplicity contributes to two companion tests for ν=6.
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-prime-away-from-six-after-removing-fourth-powers) — The corresponding prime for ν=4 need not be the same.

Recorded checks from the repository root

```sh
lake env lean lean/YaoDivision.lean
```

</details>

**Uses**

- [Does every counterexample have a prime at least five left after removing cubes?](cubes.md#prime-beyond-three-in-the-cube-free-product)
- [Must a prime at least five survive after removing fourth powers?](division.md#prime-away-from-six-in-the-fourth-power-free-part)

**See also**

- [Does the actual Jacobian point force class-group quotients at each large middle divisor?](congruences.md#a-class-group-test-at-every-large-prime-dividing-the-even-base)
- [Which first valuations persist on all three marked charts?](division.md#first-valuations-on-the-three-marked-denominators)
- [Does one controlled cube or fourth power suffice for finiteness?](remainders.md#finiteness-from-one-cube-or-fourth-power-remainder)

<a name="higher-class-group-quotients-on-yao-curves"></a>

### How far must both class-group quotients lift at each prime?

- **Setting** · Any primitive X+Y=H of three nonunit powers with independently reduced labels at any height, including a least counterexample. For cyclic (i,j,k′) on (X,Y,−H) use Yao’s marks at sᵢ=−Xⱼ/Xₖ′. At every actual q≥7 dividing Xᵢ take k=⌊(v&#95;q(Xᵢ)−1)/2⌋. For ν=4,6 let a=a&#95;{ν,i,q} be the greatest t≤k for which P&#95;{ν,i}∈&#91;q^t&#93;E&#95;{ν,i}(ℚ).
- **Input** · For each mark and any rational division by b supported on the primes q≥7 of its term, b²≤2(log H+log 9)/log 2. The version retaining both companion contributions can be stronger. [YaoDivision.md](../../proofs/YaoDivision.md#the-inequality)

**Conclusion under these assumptions**

For each E=E&#95;{ν,i} and every 1≤d≤k−a, Cl(ℚ(E&#91;q^d&#93;)) surjects Galois-equivariantly onto E&#91;q^d&#93;. These maps can be chosen compatibly under field norms and torsion reduction, killing all prime classes above q and bad reduction, and above XYH when a=0. The sum of a&#95;{ν,i,q} log q over the six marks and their primes is ≤3 log U for U=2(log H+log 9)/log 2.

**Argument**

Use the cyclotomic determinant over the CM field and conjugation to obtain central −I in every torsion field. Descend indivisibility, fill the Kummer image from its reduction and check all local places of the rationally undivided point. Apply Artin reciprocity and multiply the actual rational indices at each mark before using the six height bounds.

**Why it mattered in the search**

At any q with q²&gt;U, both towers through k are forced. Even among primes passing both first tests, a missing layer d≤k on either curve costs at least (k−d+1) log q. Counting this cost once per prime at the first missing layer gives a product of q^(k−d+1) at most U³.

**What this argument left unresolved**

The guarantee is empty at a=k. It produces compatible maps without prescribing any first map. At multiplicities three and four there is no higher test. No bound follows on the primes with both towers full, or on the weighted support of simultaneous first maps required by the height criterion. Isolated equalities and Beal remain open.

**Sources cited in the record** · [S176](../sources/s151.md#s176) [S432](../sources/s376.md#s432) [S727](../sources/s676.md#s727)

[Catalogue entry](../../research/catalogue/part-04.md#rational-division-on-six-marked-curves) · [Related note](../../proofs/YaoDivision.md) · [Lean (supporting steps)](../../lean/HigherYaoQuotients.lean) · [Source record (JSON)](../records/higher-class-group-quotients-on-yao-curves.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [YaoDivision.md](../../proofs/YaoDivision.md#from-the-actual-powers-to-the-class-groups) — First-layer implication and product bound. The higher torsion fields need not have degree prime to q.
- **Written argument · claim** · [HigherYaoQuotients.md](../../proofs/HigherYaoQuotients.md) — Persistence and full translation image, local splitting, norm-compatible quotients, weighted losses, missing layers and shallow cases. The maps constructed at different depths come from the same rational point on each fixed curve at that prime.
- **Lean · support** · [HigherYaoQuotients.lean](../../lean/HigherYaoQuotients.lean) `Beal.HigherYaoQuotients.descend_division; Beal.HigherYaoQuotients.local_division; Beal.HigherYaoQuotients.full_image; Beal.HigherYaoQuotients.reduce_translation` — Group-theoretic descent given central negation on q-torsion, local cancellation given injectivity, the full translation subgroup from reduction, and reduction of compatible translations.
- **Lean · support** · [HigherYaoQuotients.lean](../../lean/HigherYaoQuotients.lean) `Beal.HigherYaoQuotients.missing_layer; Beal.HigherYaoQuotients.weighted_loss; Beal.HigherYaoQuotients.six_losses` — The depth cost of a failed layer, the one-mark product-to-sum inequality and its six-mark consequence. CM, local fields and Artin reciprocity are written proofs.
- **Written argument · support** · [YaoDivision.md](../../proofs/YaoDivision.md#the-inequality) — Uniform bound for any supported rational division, including primes where both first homomorphism spaces are nonzero.
- **Reference** · [hexagonmath.org](<https://hexagonmath.org/pdf/2612.00786v1#page=26>) — Yao v1, Lemmas 8.1–8.2 and Proposition 8.3. Local division and first-layer input for the specific twists.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1809.02584v3#page=27>) — Lozano-Robledo §6.2. Rank one over the CM ring modulo the torsion index, action over the CM field and cyclotomic determinant.
- **Reference** · [jmilne.org](<https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=231>) — Artin reciprocity and compatibility of norm and restriction for abelian extensions.

Recorded checks from the repository root

```sh
lake env lean lean/HigherYaoQuotients.lean
```

</details>

**Uses**

- [Which full companion multiplicities survive rational division on Yao’s six curves?](division.md#companion-multiplicities-in-yao-rational-division)

**See also**

- [Does the actual Jacobian point force class-group quotients at each large middle divisor?](congruences.md#a-class-group-test-at-every-large-prime-dividing-the-even-base)

<a name="norm-descent-to-untwisted-yao-torsion-fields"></a>

### Can both class-group maps descend to a field depending only on the prime?

- **Setting** · Any primitive positive X+Y=H in three nonunit whole powers, including a least counterexample, with arbitrary independently reduced labels. For each q≥7 prime dividing the product, use cyclic (i,j,k) on (X,Y,−H) with q|Xᵢ. Put s=−Xⱼ/Xₖ and use the actual Yao coefficients t₄=−s(1−s)² and t₆=s²(1−s)³. Let Kν=ℚ(Eν,i&#91;q&#93;), Bq=ℚ(ζ₁₂,E₄⁰&#91;q&#93;,E₆⁰&#91;q&#93;) with untwisted coefficients 1, and L=Bq K₄ K₆.
- **Setting** · For each twist test any existing nonzero Gal(Kν/ℚ)-equivariant first map Cl(Kν)/q → Eν,i&#91;q&#93;. A scalar component uses a nonzero linear functional on the torsion, also allowing scalar extension.
- **Input** · Yao §7 places the actual fields in the compositum of Bq with the simultaneous untwisting field, of relative degree dividing 144 over Bq. [hexagonmath.org](<https://hexagonmath.org/pdf/2612.00786v1#page=25>)
- **Input** · Both first maps exist whenever q²&gt;2(log H+log 9)/log 2. The test applies at smaller primes if the maps exist. [HigherYaoQuotients.md](../../proofs/HigherYaoQuotients.md#how-much-depth-can-be-lost)

**Conclusion under these assumptions**

Pullback by norm to Cl(L)/q preserves each nonzero scalar component. It factors through norm to Cl(Bq)/q iff Kν⊆Bq. This never holds at ν=4, so simultaneous descent is impossible. At ν=6 it holds precisely if |Xᵢ| is an odd multiple of 3 with squarefree part q or 3q, |Xⱼ|=(2u)³ and |Xₖ|=v⁶ with positive odd u,v. At most one (i,q) per equality can qualify.

**Argument**

Use first-layer CM degrees prime to q, ideal extension and norm, then the relative twist action. Compare tame inertia at all primes ≥5 away from q. Independent CM conjugations show inertia above q generates Gal(Bq/ℚ(ζ₁₂)). After removing the common square root of q to the actual depth, the residual roots must lie in ℚ(ζ₁₂). Classify these rational powers and apply the original signed equation, the odd-term fourth-power witness, the fourth-power and square theorem and the signed two-cube results.

**Why it mattered in the search**

Rules out replacing the two actual first quotients by their scalar norm descents to one field fixed by q. This obstructs a proposed transfer for every possible counterexample without excluding a counterexample.

**What this argument left unresolved**

No assertion that the exceptional sextic pattern occurs. Quotients on the actual fields remain possible, as do unrelated quotients on Bq. No bound on the weighted support of simultaneous maps, height cutoff or contradiction to Beal follows.

**Sources cited in the record** · [S432](../sources/s376.md#s432) [S645](../sources/s601.md#s645) [S695](../sources/s676.md#s695)

[Catalogue entry](../../research/catalogue/part-04.md#higher-quotients-on-six-marked-curves) · [Related note](../../proofs/HigherYaoQuotients.md) · [Lean (supporting steps)](../../lean/YaoNormDescent.lean) · [Computation (supporting steps)](../../scripts/verify_square_branch_cube_radical.py) · [Source record (JSON)](../records/norm-descent-to-untwisted-yao-torsion-fields.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [HigherYaoQuotients.md](../../proofs/HigherYaoQuotients.md#the-kummer-image-and-local-splitting) — Provides compatible maps within each actual tower, without descent to the untwisted fields.
- **Written argument · claim** · [YaoNormDescent.md](../../proofs/YaoNormDescent.md) — All first-map and placement quantifiers. Includes the inertia table, common determinant and norm kernels, exact rational twists and necessity and sufficiency of the exceptional sextic configuration on a hypothetical equality.
- **Lean · support** · [YaoNormDescent.lean](../../lean/YaoNormDescent.lean) `Beal.YaoNormDescent.norm_onto; Beal.YaoNormDescent.norm_iff; Beal.YaoNormDescent.no_scalar; Beal.YaoNormDescent.separate; Beal.YaoNormDescent.joint_norm; Beal.YaoNormDescent.twist_ratio; Beal.YaoNormDescent.quartic_residues` — Norm surjectivity and factorization given the ideal identities and invertibility, scalar obstruction, separation and generation in the two Cartans given the group inputs, common twist ratio and the quartic residues. Arithmetic over number fields and the global exclusions are written proofs.
- **Lean · support** · [YaoDivision.lean](../../lean/YaoDivision.lean) `Beal.YaoDivision.indices` — Integer divisibility equivalences for the two twist orders at the three positions.
- **Reference** · [wstein.org](<https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf#page=16>) — Serre, §1.11, Propositions 11–12. Inertia at good reduction at q with absolute ramification index one on the untwisted curves.
- **Reference** · [samirsiksek.github.io](<https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3>) — Chen–Siksek, Theorem 2 and Proposition 2.1(i)–(iii), pp. 3–4. For the primitive signed sum of two nonzero cubes, exclude bounded labels through 10⁹ and force an odd target multiple of three and exact depth three on the even term at the remaining prime labels.
- **Computation · support** · [verify_square_branch_cube_radical.py](../../scripts/verify_square_branch_cube_radical.py) — cypari 2.5.7, PARI 2.15.4. Certified fields, rank bounds 0,0 and full torsion of order six. Only (2,±3) lie off the axes in the affine chart. Used to exclude even q-depth in the sextic case.
  - Only y²=x³+1 over ℚ, the two PARI descent fields and the six multiples of a torsion generator.

Recorded checks from the repository root

```sh
lake env lean lean/YaoNormDescent.lean
lake env lean lean/YaoDivision.lean
uv run --with cypari==2.5.7 python -B -c 'from scripts.verify_square_branch_cube_radical import check_repeated_cubes; check_repeated_cubes()'
```

</details>

**Uses**

- [How far must both class-group quotients lift at each prime?](division.md#higher-class-group-quotients-on-yao-curves)
- [Which primitive sums can have all fourth-power witnesses away from six on the even term?](division.md#fourth-power-witness-on-an-odd-term)
- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)
- [Can the marked point of a primitive three-power equality have a rational half when two actual terms are cubes?](support.md#two-cube-terms-exclude-a-rational-half)
- [Can the square branch be ruled out whenever the height is at most the cube of the radical?](squares.md#square-branch-height-exceeds-the-cube-of-the-radical)

**See also**

- [Does every counterexample have a prime at least five left after removing cubes?](cubes.md#prime-beyond-three-in-the-cube-free-product)
- [Must a prime at least five survive after removing fourth powers?](division.md#prime-away-from-six-in-the-fourth-power-free-part)

<a name="weighted-support-of-split-yao-quotients"></a>

### Can the height test use only primes with large quotients that split over all three terms?

- **Setting** · Every primitive positive X+Y=H in three nonunit powers, including a least counterexample, with independently reduced labels and unrestricted supports. Set h=log H, Lₕ=1+log h, U=2(h+log 9)/log 2. For each q≥7 dividing XYH put k=⌊(v&#95;q(XYH)−1)/2⌋, m=⌈k/2⌉. At the unique index of q take both actual cyclic Yao curves E. Write K&#95;d=ℚ(E&#91;q^d&#93;). Keep 2,3,5 and retain q in S when each curve has some m≤d≤k with a Gal(K&#95;d/ℚ)-equivariant quotient Cl(K&#95;d) ↠ E&#91;q^m&#93; killing every prime class above XYH. The two levels may differ. S&#95;top uses d=k for both. S&#95;f is Yao’s simultaneous first-layer set including 2,3,5.
- **Additional condition** · Only for the height ceiling, take fixed effective T≥1 and η&gt;0 and assume W(S)≤T h/Lₕ^(2+η), where W multiplies the logs of the two largest primes by the product of all others. One may instead use S&#95;top.
- **Input** · Yao v1 §9 gives an effective height criterion for varying prime sets under bounds on omitted mass and weighted support. [hexagonmath.org](<https://hexagonmath.org/pdf/2612.00786v1#page=31>)
- **Input** · The rational q-division depths a on the six marks cost at most 3 log U in total after weighting by log q. The original mark is q^k-divisible locally at q and all product primes. [HigherYaoQuotients.md](../../proofs/HigherYaoQuotients.md#the-kummer-image-and-local-splitting)

**Conclusion under these assumptions**

Unconditionally S&#95;top⊆S⊆S&#95;f and the full omitted mass ∑&#95;{q∣XYH, q∉S} v&#95;q(XYH) log q is at most 12 log U≤24 Lₕ, also for S&#95;top. At each level d≤k the original mark itself gives an everywhere unramified quotient onto E&#91;q^max(d−a,0)&#93; over K&#95;d, split above XYH. With K=24, b=32·48⁴ and C=48⁷ b^(b²+3), h≥16K² forces W(S)≥h/(4CK Lₕ²). The extra upper bound gives h≤max(16K², exp((4CKT)^(1/η)−1)).

**Argument**

Over the full K&#95;d divide R with P=&#91;q^a&#93;R by q^(d−a). This is a q^d-division of P and splits at all product primes. Prove its translation image using central negation and irreducibility, then project on the same field. Any top failure costs v&#95;q≤4a on one of the six marks. For arbitrary qualifying quotients a commutator with a lift of −I gives a first map, using splitting over q and absence of local q-torsion over the CM completion. Apply Yao §9 over ℚ with the full complementary prime powers in the coefficients.

**Why it mattered in the search**

The weighted-support test can use only primes with simultaneous split quotients of increasing target depth on the actual fields. It incurs the same full omitted-mass bound as the earlier first-layer test. An independent weighted upper bound would give an effective height ceiling, leaving finite verification.

**What this argument left unresolved**

The equality supplies the mass bound. The required weighted upper bound remains open. No strict decrease of support is proved. The retained set might contain every divisor above five as far as these estimates show. No change to untwisted fields, unconditional height ceiling, exclusion of isolated solutions or proof of Beal follows.

**Sources cited in the record** · [S432](../sources/s376.md#s432) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626) [S766](../sources/s751.md#s766)

[Catalogue entry](../../research/catalogue/part-04.md#norm-descent-of-the-first-two-maps) · [Related note](../../proofs/HigherYaoQuotients.md) · [Lean (supporting steps)](../../lean/SplitYaoSupport.lean) · [Source record (JSON)](../records/weighted-support-of-split-yao-quotients.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [HigherYaoQuotients.md](../../proofs/HigherYaoQuotients.md#the-kummer-image-and-local-splitting) — At good product primes away from q the translation is killed by q^a. Complete splitting was proved for a=0.
- **Written argument · claim** · [SplitYaoSupport.md](../../proofs/SplitYaoSupport.md) — All signatures and heights. Exact split image at each level, same-field projection, shallow cases, support inclusions for the existence tests, full omitted mass and effective conditional height bound with explicit constants independent of the prime set.
- **Lean · support** · [SplitYaoSupport.lean](../../lean/SplitYaoSupport.lean) `Beal.SplitYaoSupport.original_mark; Beal.SplitYaoSupport.split_translation; Beal.SplitYaoSupport.project_image; Beal.SplitYaoSupport.comm_mul; Beal.SplitYaoSupport.comm_lift; Beal.SplitYaoSupport.depth_cost; Beal.SplitYaoSupport.omitted_mass; Beal.SplitYaoSupport.support_window` — Original-mark division, local translation, projection on an unchanged source, commutator product and independence of lift, depth threshold, omitted mass from the loss bound, and final inequality after absorbing the small term. Arithmetic field and S-unit applications are written proofs.
- **Written argument · support** · [HigherYaoQuotients.md](../../proofs/HigherYaoQuotients.md#indivisibility-in-every-torsion-field) — Central negation at every level of each actual CM twist, irreducibility and persistence of rational indivisibility.
- **Written argument · support** · [HigherYaoQuotients.md](../../proofs/HigherYaoQuotients.md#how-much-depth-can-be-lost) — Six division-index inequalities for all the primes on each mark taken together.
- **Reference** · [hexagonmath.org](<https://hexagonmath.org/pdf/2612.00786v1#page=31>) — Yao v1, Theorem 8.6 for S&#95;f, Lemmas 9.1–9.2 and Theorem 9.3 for varying finite prime sets. The new omitted-mass estimate supplies only the first hypothesis of Theorem 9.3.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=5>) — Győry, Theorem 1, with the infinite place and t finite places over ℚ. The regulator and coefficient-height factors depend on the actual retained set and omitted mass.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/load_doc.php?p=2418&t=abs#page=1>) — The correction of a sign misprint in Proposition 5 leaves Győry’s bound unchanged.
- **Reference** · [math.ens.psl.eu](<https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=159>) — Silverman, The Arithmetic of Elliptic Curves, V.2.3.1, VII.5.5 and VII.7.3. Point counts over the residue field of degree at most two, potential good reduction and finite inertia away from the torsion prime.

Recorded checks from the repository root

```sh
lake env lean lean/SplitYaoSupport.lean
```

</details>

**Uses**

- [How far must both class-group quotients lift at each prime?](division.md#higher-class-group-quotients-on-yao-curves)
- [Which full companion multiplicities survive rational division on Yao’s six curves?](division.md#companion-multiplicities-in-yao-rational-division)

**See also**

- [Can both class-group maps descend to a field depending only on the prime?](division.md#norm-descent-to-untwisted-yao-torsion-fields)

<a name="radical-cost-of-the-weighted-support-test"></a>

### How small must the original radical be for the weighted support test to work?

- **Setting** · Every primitive X+Y=H in three nonunit powers Nᵢ with independent labels eᵢ≥3, including a least counterexample. Write h=log H, λ=1+log h, U=2(h+log 9)/log 2, Rᵢ=rad(Nᵢ), R=rad(XYH), and p₁&gt;p₂ for the two largest actual primes of R. Allow any omitted subset of the prime divisors ℓ≥7 of R with ∑ vℓ(XYH) log ℓ≤12 log U. Retain 2,3,5 and all remaining prime divisors of R. W multiplies the two largest retained logarithms by all other retained primes.
- **Additional condition** · For the conditional implications only, assume W(S)≤T h/(1+log h)^(2+η) for fixed effective T≥1 and η&gt;0. This bound is not supplied by the equation.
- **Input** · Both split quotient sets, including the version requiring each quotient on the top torsion field, satisfy this budget. [SplitYaoSupport.md](../../proofs/SplitYaoSupport.md#full-mass-including-shallow-depths)

**Conclusion under these assumptions**

Let Lᵢ=log(Rᵢ/gcd(Rᵢ,30)), F=(∑Lᵢ−4 log U)₊ and Fᵢ=(Lᵢ−12(log U)/eᵢ)₊. Every admissible pruning has W≥max{6(log 5)F, R(log p₁)(log p₂)/(U⁴p₁p₂), 30∑ᵢ&lt;ⱼ Fᵢ Fⱼ, 15F(F−log p₁)₊}. Thus the extra weighted target requires log R/h≤(log 30+4 log U)/h+T/(6(log 5)λ^(2+η)) and R/(p₁p₂)≤U⁴Th/(λ^(2+η) log p₁ log p₂). For R≥H^γ, fixed γ&gt;0, it can hold only for h≤max{(32/γ)², exp((T/(3γ log 5))^(1/(2+η))−1)}.

**Argument**

Price omissions by the true depths and give an exact minimum over retained leaders and remaining affordable deletions. Compare the logarithmic discounts under reordering. Bound W below by a linear sum and a sum over distinct pairs of retained prime logarithms, then regroup by original term. Work directly with the changing ratio log R/h. The unit-equation cutoff is never used.

**Why it mattered in the search**

Even optimal omissions under the proved budget cannot establish the proposed weighted upper bound at unbounded heights with positive radical exponent bounded away from zero. Such a strategy would need an independent exclusion there and in every range violating the necessary tail and distribution bounds. The test failing leaves the equality open.

**What this argument left unresolved**

The pruning argument excludes no equality on its own. There is no assumed positive lower bound for log R/log H. Small, concentrated radicals are subject only to necessary conditions here. No weighted upper bound, guaranteed omission or means of enforcing the optimal deletion on the genuine quotient sets follows.

**Possible sources in related files** · [S432](../sources/s376.md#s432) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626) [S766](../sources/s751.md#s766)

[Catalogue entry](../../research/catalogue/part-04.md#split-quotients-and-the-height-test) · [Related note](../../proofs/SplitYaoSupport.md) · [Lean (supporting steps)](../../lean/WeightedRadicalCost.lean) · [Source record (JSON)](../records/radical-cost-of-the-weighted-support-test.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [SplitYaoSupport.md](../../proofs/SplitYaoSupport.md#full-mass-including-shallow-depths) — The full omitted-mass budget for the split test at arbitrary height.
- **Written argument · claim** · [WeightedRadicalCost.md](../../proofs/WeightedRadicalCost.md) — All admissible pruning choices, including no omissions, reordering and the mandatory small primes. Depth-sensitive costs, inequalities (1)–(5), explicit thresholds (6)–(9) and concentration on one prime near the upper scale for log R/h. The weighted upper condition is extra throughout.
- **Lean · support** · [WeightedRadicalCost.lean](../../lean/WeightedRadicalCost.lean) `Beal.WeightedRadicalCost.distinct_price; Beal.WeightedRadicalCost.price_bound; Beal.WeightedRadicalCost.reorder; Beal.WeightedRadicalCost.linear_cost; Beal.WeightedRadicalCost.pair_cost; Beal.WeightedRadicalCost.three_owners; Beal.WeightedRadicalCost.outside_largest; Beal.WeightedRadicalCost.positive_exponent` — Finite sums at actual depths, monotonicity of log(x)/x, linear and quadratic costs from ordered logarithms, the cross-term and outside-largest comparisons, and the positive-exponent threshold from its real inequalities. The reductions to these hypotheses and the growth conclusions are written proofs.

Recorded checks from the repository root

```sh
lake env lean lean/WeightedRadicalCost.lean
```

</details>

**Uses**

- [Can the height test use only primes with large quotients that split over all three terms?](division.md#weighted-support-of-split-yao-quotients)

**See also**

- [Does every fixed positive radical exponent give the requested linear bound for the median largest prime?](support.md#median-base-prime-at-positive-radical-exponent)
- [When can the exponents at all the base primes give a uniform height cutoff while the primes themselves vary?](support.md#height-from-three-prime-supports)

<a name="what-the-field-of-a-lifted-point-controls"></a>

### How much of the height is determined by a lifted point field and its integral fibre?

- **Setting** · Use a primitive three-power equality with nonunit bases, parameter t=A^r/C^u and any remaining reduced signature. Choose the marked three-point cover from the exponents before choosing bases.

**Conclusion under these assumptions**

The lifted point field has degree at most d³ and logarithmic root discriminant O(log²(2 max(r,s,u))). Its integral fibre has excess normalized log index at least (4/3)log H minus the explicit lower-order error in the source.

**Argument**

Use the contact multiplicities to restrict ramification and compute the local fibre indices at the base primes.

**Why it mattered in the search**

The field bound applies across signatures. A sufficiently strong upper bound for the index in terms of the radical would leave an effective finite height range.

**What this argument left unresolved**

The field bound alone leaves the integral index uncontrolled. The proposed upper coefficient must be below 140/71 with the stated effective errors.

**Possible sources in related files** · [S114](../sources/s076.md#s114) [S117](../sources/s076.md#s117) [S181](../sources/s151.md#s181) [S327](../sources/s301.md#s327) [S649](../sources/s601.md#s649) [S654](../sources/s601.md#s654) [S660](../sources/s601.md#s660) [S661](../sources/s601.md#s661) [S769](../sources/s751.md#s769) [S792](../sources/s751.md#s792)

[Catalogue entry](../../research/catalogue/part-09.md#what-the-field-of-a-lifted-point-controls) · [Related note](../../proofs/LiftedPointHeight.md) · [Source record (JSON)](../records/what-the-field-of-a-lifted-point-controls.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [LiftedPointHeight.md](../../proofs/LiftedPointHeight.md) — The lifted point field has degree at most d³ and logarithmic root discriminant O(log²(2 max(r,s,u))). Its integral fibre has excess normalized log index at least (4/3)log H minus the explicit lower-order error in the source.

</details>

<a name="which-primes-can-dominate-a-squarefree-odd-part"></a>

### Which dominant divisors of a square-free odd part survive the marked-component test?

- **Setting** · Fix distinct primes d,e≥7, write |B|=2^kL with odd square-free L, and take sufficiently large prime p≡±1 separately modulo d,e.
- **Additional condition** · Require a prime ℓ dividing L with ℓ≥√|B| and ℓ≡1 modulo dep.

**Conclusion under these assumptions**

The Euler period polynomial at ℓ must take one value on all primitive de-th roots. At least 1−1/p of primes in that progression fail in relative natural density for fixed d,e,p.

**Argument**

Compare toric component groups under the marked isogeny and translate the condition into a finite-field period test.

**Why it mattered in the search**

It excludes explicitly described dominant-prime configurations independently of the other divisors of B.

**What this argument left unresolved**

A dominant divisor satisfying the progression need not exist. An adequate upper bound for the shortest actual cusp section also remains open.

**Possible sources in related files** · [S106](../sources/s076.md#s106) [S655](../sources/s601.md#s655) [S661](../sources/s601.md#s661) [S696](../sources/s676.md#s696) [S702](../sources/s676.md#s702) [S727](../sources/s676.md#s727) [S796](../sources/s751.md#s796)

[Catalogue entry](../../research/catalogue/part-09.md#which-primes-can-dominate-a-squarefree-odd-part) · [Related note](../../proofs/MarkedComponentHeight.md) · [Source record (JSON)](../records/which-primes-can-dominate-a-squarefree-odd-part.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MarkedComponentHeight.md](../../proofs/MarkedComponentHeight.md) — The Euler period polynomial at ℓ must take one value on all primitive de-th roots. At least 1−1/p of primes in that progression fail in relative natural density for fixed d,e,p.

</details>

<a name="first-valuations-on-the-three-marked-denominators"></a>

### Which first valuations persist on all three marked charts?

- **Setting** · For a primitive positive additive triple X+Y=H, write XYH=nt³ with n positive cube-free. In signed notation Mᵢ=cᵢuᵢ³, where the pairwise coprime positive cube-free coefficients have product n. An actual reduced power on |Mᵢ| has label eᵢ independently 4 or an odd prime, and eᵢ≠3 whenever cᵢ&gt;1.
- **Additional condition** · At least two coefficients exceed one. Write the marked chart P₀=&#91;k&#93;G+jT along its primitive free direction with k positive, and take k&gt;1. No restrictions on rank, signs, base support or multiplicity are needed.
- **Input** · The rational class of P₀ modulo the torsion line is nonzero. The three charts Pᵢ=P₀+iT have reduced abscissa denominator uᵢ² on Jₙ: v(v+n)=ξ³. [CubePartitionDepths.md](../../proofs/CubePartitionDepths.md#choosing-the-same-index-at-every-prime)

**Conclusion under these assumptions**

Let m=ℓ^{v&#95;ℓ(k)} be the largest exact prime power in k. There are marked translates Qᵢ with &#91;k&#93;Qᵢ=Pᵢ in both allowed residue classes of k mod 3. The quotient B&#95;m/B&#95;{m/ℓ} is the complete first part times ℓ if ℓ divides B&#95;{m/ℓ}, and times one otherwise. Every first valuation persists unchanged at k. The first parts away from 6n are pairwise coprime and their product, with multiplicities, is the good first part of &#91;m&#93;φG on Jₙ/⟨T⟩. For m above an effective bound depending only on n all three are nontrivial, and an actual equality requires every factor with eᵢ≠3 to be an eᵢ-th power.

**Argument**

Use the formal group at every prime, including explicit duplication at 2, and classify reduction at 3 and the coefficient primes. At a good first prime, coprime orders m and 3 give 3m dividing the residue group order, whence q&gt;m and q∤k. On the degree-three quotient precisely one chart has order m in each fibre and the isogeny preserves its first formal depth.

**Why it mattered in the search**

A label violation on any required primitive part excludes all candidate points with the same chart designation and largest exact prime power. This supplies three distinct moving primes of a hypothetical equality at large index, two or more on required noncubic charts, and certifies the exact exponents that must be tested.

**What this argument left unresolved**

No effective bound is proved for the largest index at which the three primitive parts can pass all the label conditions. In the finite-place reindexing control, any increase of a first valuation increases the largest prime power in the actual free index. The absence of a bound here is a limitation of the multiplicity comparison.

**Sources cited in the record** · [S562](../sources/s526.md#s562)

[Catalogue entry](../../research/catalogue/part-06.md#new-denominator-primes-at-the-largest-prime-power-in-the-index) · [Related note](../../proofs/MarkedPrimitiveDivisors.md) · [Computation (supporting steps)](../../scripts/verify_marked_primitive_divisors.py) · [Source record (JSON)](../records/first-valuations-on-the-three-marked-denominators.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MarkedPrimitiveDivisors.md](../../proofs/MarkedPrimitiveDivisors.md) — Proves the exact quotient, all bad-prime exceptions, persistence, the coprime isogeny identity, effective existence of three first good primes, and the exponent test for all labels and placements.
- **Reference** · [msp.org](<https://msp.org/pjm/2023/325-2/pjm-v325-n2-p07-s.pdf#page=1>) — Verzobio, Theorem 1.2, bounds the last index without a primitive denominator prime effectively for any rational nontorsion point on a fixed model. Squaring the denominator root leaves first support unchanged.
- **Computation · support** · [verify_marked_primitive_divisors.py](../../scripts/verify_marked_primitive_divisors.py) — PARI 2.15.4 factors the exact first parts, checks good reduction orders 7 and 21, and verifies the isogeny product and first depths. At index 28 the term multiplicities at (2,7,3) are (11,5,4), while a good first prime on each term has multiplicity three. CRT and (1) verify the eleven raised depths, with a 41-adic check of one and an unchanged failure at 5.
  - The marked triple 32+49=81 and its primitive direction on J₅₈₈, m=4,7 and both residue classes at k=14,28. One nonprimitive reindexing tests all eleven previously identified good first primes at m=7.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_marked_primitive_divisors.py
```

</details>

**Uses**

- [Can primes other than 3 obstruct the required multiplicities in a rational partition?](cubes.md#power-multiplicities-in-a-rational-cube-partition)

**Extends**

- [Can a new denominator prime bound the index of a three-power point?](cubes.md#primitive-denominator-primes-at-the-largest-index-prime-power)

**See also**

- [Can the height be bounded effectively from the cube-free part of the product?](cubes.md#effective-height-at-fixed-cube-free-product)

<a name="all-scalar-translates-on-the-marked-vector-curve"></a>

### How much Jacobian rank do the scalar translates of the actual marked point force?

- **Setting** · Take the large-p reducible branch for fixed distinct d,e≥7, a chosen coefficient prime λ and q=p^{f&#95;p}. Let P be its marked point on X&#95;λ and C the cusp.

**Conclusion under these assumptions**

All q−1 scalar translates of &#91;P−C&#93; are linearly independent over the integers. The rational character factor of order m dividing q−1 therefore has rank at least φ(m).

**Argument**

Use a fixed forced prime of the even base and rational outer cusps of a special-fibre twist to prove independence of the tangent directions.

**Why it mattered in the search**

An independent smaller rank bound on any one of the indicated factors would exclude the comparison orientation.

**What this argument left unresolved**

The required rank upper bound for these varying factors is not known.

**Possible sources in related files** · [S103](../sources/s076.md#s103) [S658](../sources/s601.md#s658) [S731](../sources/s676.md#s731)

[Catalogue entry](../../research/catalogue/part-10.md#all-scalar-translates-on-the-marked-vector-curve) · [Related note](../../proofs/MarkedVectorQuotients.md) · [Source record (JSON)](../records/all-scalar-translates-on-the-marked-vector-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MarkedVectorQuotients.md](../../proofs/MarkedVectorQuotients.md#a-divisor-with-only-constant-sections) — All q−1 scalar translates of &#91;P−C&#93; are linearly independent over the integers. The rational character factor of order m dividing q−1 therefore has rank at least φ(m).

</details>

<a name="effective-transfer-and-irreducibility-of-the-mixed-two-torsion"></a>

### Can the two mixed comparisons lose the common 2-division field at large labels?

- **Setting** · Any primitive positive equality X+Y=H in three nonunit powers at any height. Choose I, write I=a h³ with a cube-free, and U=A x², V=B y² for the other terms with A,B squarefree and U odd. Allow all placements, all supports and independently chosen actual reduced labels r,s on U,V.
- **Additional condition** · Fix L≥5 containing all primes of aAB. Assume r,s&gt;B₂(L)=(4W)^(M²) with S=∏&#95;{ℓ≤L}ℓ, M=2⁸3⁵∏&#95;{5≤ℓ≤L}ℓ² and W=S^(504·12577), products over primes. This includes the fixed-L degree-six reduction but allows arbitrary prime divisors of odd depth divisible by three on I.
- **Input** · The actual mixed models, with the multiplicative sign at an even target, lower linearly to weight two, trivial character and level dividing M. [MedianTarget.md](../../proofs/MedianTarget.md#one-rational-comparison-at-a-time)

**Conclusion under these assumptions**

Both lowered forms are rational. Every elliptic representative of either rational isogeny class and both actual curves have the same irreducible 2-torsion representation over F₂ and the identical 2-division field. Its group is S₃ except for δAB=−3 where it is C₃, with δ=−1 at height I and +1 otherwise. Reducible Cardano classes, including I=4h³, are excluded for these labels.

**Argument**

Hasse and Sturm give exact linear traces through W and rationality. Chebotarev on extensions of degree at most 72 detects the stabilizer of the 3-cycle set. In the reducible case traces modulo four transfer a quadratic-field containment after a 2-isogeny. For I odd use the even target’s dyadic pole and support through three. For I even choose a target prime to three and use integral j, the transferred field, and the rational isogeny image theorem.

**Why it mattered in the search**

Excludes pairs of non-CM comparison forms with different fields and all rational-2-point cases above an explicit label cutoff. In the original fixed-L degree-six branch the excluded templates have only finitely many heights by the earlier bounded-label theorem. That finiteness is ineffective.

**What this argument left unresolved**

Two forms with the required irreducible field can still be distinct. The comparison does not yield a bound on both labels for all templates, an effective cutoff on the finite-height part, or an exclusion of arbitrary primitive sums.

**Sources cited in the record** · [S137](../sources/s076.md#s137) [S173](../sources/s151.md#s173) [S665](../sources/s601.md#s665) [S795](../sources/s751.md#s795)

[Read the note](../../proofs/MixedTwoDivision.md#the-two-linear-comparisons) · [Lean (supporting steps)](../../lean/MixedTwoDivision.lean) · [Source record (JSON)](../records/effective-transfer-and-irreducibility-of-the-mixed-two-torsion.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MixedTwoDivision.md](../../proofs/MixedTwoDivision.md) — All signs and both parities, including twists, common fields, effective local-to-global comparison, the quadratic ambiguity and its elimination. No prime search or existence of a particular reference is assumed.
- **Lean · support** · [MixedTwoDivision.lean](../../lean/MixedTwoDivision.lean) `Beal.MixedTwoDivision.neighbor; Beal.MixedTwoDivision.quadratic_j` — The neighboring quadratic square class and cleared j-invariant identity for 2-field Q(√−3). The group order, inertia and global image implications are written.
- **Written argument · support** · [JointRemainderTraces.md](../../proofs/JointRemainderTraces.md#which-comparisons-an-equality-gives) — Hypotheses of the actual two linear mixed comparisons and level bound.
- **Written argument · support** · [MixedOddTarget.md](../../proofs/MixedOddTarget.md#the-signed-comparison-over-the-rationals) — Signed mixed curve, bad reductions at coefficient primes and characteristic.
- **Written argument · support** · [FixedFreyTargets.md](../../proofs/FixedFreyTargets.md#exact-level-and-effective-removal-of-nonrational-forms) — The rationality proof by bad-level coefficients and the weight-two bound, without assuming a rational representative before this step.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1307.3162#page=8>) — Freitas–Siksek, Theorem 8, applied over Q of odd degree to rational weight-two eigenforms.
- **Reference** · [numdam.org](<https://www.numdam.org/article/AIF_2019__69_3_1411_0.pdf#page=4>) — Ahn–Kwon Theorem 1.1, unconditional unramified prime bound with exponent 12577 for a nontrivial finite Galois extension of Q.
- **Reference** · [static1.squarespace.com](<https://static1.squarespace.com/static/57bf2a6de3df281593b7f57d/t/600db4f1676f6519410f71e9/1611511026377/serre_1972_translation.pdf#page=51>) — Common potentially good inertia group and faithful action on prime-to-residue torsion of order at least three.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1808.03110#page=2>) — Lemos Theorem 1.3, non-CM rational curve with a rational cyclic isogeny and characteristic above 37.

Recorded checks from the repository root

```sh
lake env lean lean/MixedTwoDivision.lean
```

</details>

**Uses**

- [What simultaneous exact trace values are necessary if heights grow with one controlled remainder?](remainders.md#exact-joint-projective-traces-at-one-controlled-remainder)

**See also**

- [Must both mixed comparisons share a field of 2-torsion points?](covers.md#shared-two-division-field-in-the-mixed-comparison)
- [What do two mixed CM comparisons force on the original equality?](covers.md#nonsplit-image-required-for-mixed-cm-comparisons)
- [Do bounded prime exceptions force a comparison with finitely many rational elliptic curves?](division.md#fixed-rational-curves-for-a-common-prime-exponent)

<a name="two-large-labels-off-an-odd-cube"></a>

### Which shared 2-division field can occur off an odd whole cube at two large labels?

- **Setting** · Any primitive positive equality X+Y=H in three nonunit powers at any height. Choose I, write I=a h³ with a cube-free, and U=A x², V=B y² for the other terms with A,B squarefree and U odd. Allow all placements, all supports and independently chosen actual reduced labels r,s on U,V.
- **Additional condition** · I is an odd whole cube, L≥5 covers the primes of AB, and r,s exceed B₂(L) of MixedTwoDivision (2). No restriction on the support of the cube or CM.
- **Input** · The common mod-two action is irreducible, and AB divides six at these labels. [MixedTwoDivision.md](../../proofs/MixedTwoDivision.md#irreducibility-forced-by-the-two-targets)

**Conclusion under these assumptions**

I is a summand, U=x², V=2y², and 3∤IUV. Either U or V can be the height as far as this implication goes. The common field on both actual curves and both rational comparison classes is the splitting field of Z³+3Z−2.

**Argument**

The Cardano radical has cube ideal. Remove that cube using class-group exponent dividing two. Test the remaining units at two or three, retaining the original label depths at the coefficient primes. For Q(√2) identify the unique nontrivial cubic line and use the eighth power modulo nine to exclude a target divisible by three.

**Why it mattered in the search**

Excludes all other signed square classes and fields on this entire odd-cube branch with two large independent companion labels. It does not require a fixed cube base or any particular prime on the targets.

**What this argument left unresolved**

The two true powers, and the simultaneous large-characteristic matches, must still hold with I=|x²−2y²|. No bound independent of the squarefree supports or on all signatures follows.

**Sources cited in the record** · [S498](../sources/s451.md#s498)

[Read the note](../../proofs/MixedTwoDivision.md#an-odd-whole-cube) · [Lean (supporting steps)](../../lean/MixedTwoDivision.lean) · [Source record (JSON)](../records/two-large-labels-off-an-odd-cube.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MixedTwoDivision.md](../../proofs/MixedTwoDivision.md) — All allowed split and nonsplit allocations for an odd whole cube, including the ramified-prime correction, two real quadratic unit residues and the exact field for t=2.
- **Lean · support** · [MixedTwoDivision.lean](../../lean/MixedTwoDivision.lean) `Beal.MixedTwoDivision.real_unit` — Eighth power of 1+√2 as an identity in a commutative ring.
- **Written argument · support** · [OneRemainder.md](../../proofs/OneRemainder.md#quadratic-factors) — Class group exponent bound and treatment of the ramified ideal and cube-factor supports.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2019fa/LectureNotes15.pdf#page=8>) — Dirichlet unit rank, giving order three for real quadratic units modulo cubes.

Recorded checks from the repository root

```sh
lake env lean lean/MixedTwoDivision.lean
```

</details>

**Uses**

- [Can the two mixed comparisons lose the common 2-division field at large labels?](division.md#effective-transfer-and-irreducibility-of-the-mixed-two-torsion)
- [Which simultaneous power conditions on a finite list of binary forms remain?](remainders.md#paired-binary-forms-for-one-controlled-remainder)

**See also**

- [Must both mixed comparisons share a field of 2-torsion points?](covers.md#shared-two-division-field-in-the-mixed-comparison)

<a name="power-depth-of-the-trace-quotient"></a>

### How much can extracting a power from the trace unit or its conjugate quotient save for every smaller exponent k?

- **Setting** · Primitive positive sum of nonunit powers U^a,V^k,Z^m in any placement with independently reduced labels, m&gt;k prime. Write V^k−εU^a=δZ^m, α^k=εU^a, ζ primitive of order k, K=ℚ(ζ,α), b=&#91;K:ℚ&#93;, d=log rad U, F=b(d+log k).
- **Additional condition** · A=(V−ζ^j α)/(V−α) is not an mth power in K for the chosen j=1 or 2. Let x^m=A, ξ primitive of order m, M=K(ξ), J=K(x), L=M(x), τ fix M with τ(x)=ξx, P=1/(1−x), u=P^m−(P−1)^m and γ=τ(u)/τ⁻¹(u). Use absolute logarithmic heights.
- **Additional condition** · Suppose γ or u equals a Dth power in L up to torsion, D a positive integer.

**Conclusion under these assumptions**

Every such D is at most 4 exp(8F)m^129.

**Argument**

Apply the one-generator comparison and cancel the unknown height via h(γ)≤4m h(P). Divisibility of u passes to its quotient.

**Why it mattered in the search**

The reduction in generator height through extraction alone is at most a factor polynomial in m and rad U at fixed k. It cannot supply a generator height bound independently of the solution.

**What this argument left unresolved**

No small generators independent of the unknown solution have been constructed. No additional signature is excluded.

**Possible sources in related files** · [S150](../sources/s076.md#s150) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626)

[Read the note](../../proofs/SmallTraceGroups.md#power-depth-and-the-remaining-problem) · [Source record (JSON)](../records/power-depth-of-the-trace-quotient.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SmallTraceGroups.md](../../proofs/SmallTraceGroups.md#power-depth-and-the-remaining-problem) — Inequality (5) for every possible exponent of extraction in L, including torsion factors.

</details>

**Uses**

- [What must arbitrary generators containing a power of one trace quotient pay in height?](division.md#small-groups-for-one-trace-quotient)

**See also**

- [How deep a power modulo torsion can the single conjugate quotient of the norm-one unit be on the irrational cubic missing-root branch?](cubic-units.md#rank-one-exponent-of-the-cubic-unit-ratio)

<a name="small-groups-for-one-trace-quotient"></a>

### What must arbitrary generators containing a power of one trace quotient pay in height?

- **Setting** · Primitive positive sum of nonunit powers U^a,V^k,Z^m in any placement with independently reduced labels, m&gt;k prime. Write V^k−εU^a=δZ^m, α^k=εU^a, ζ primitive of order k, K=ℚ(ζ,α), b=&#91;K:ℚ&#93;, d=log rad U, F=b(d+log k).
- **Additional condition** · A=(V−ζ^j α)/(V−α) is not an mth power in K for the chosen j=1 or 2. Let x^m=A, ξ primitive of order m, M=K(ξ), J=K(x), L=M(x), τ fix M with τ(x)=ξx, P=1/(1−x), u=P^m−(P−1)^m and γ=τ(u)/τ⁻¹(u). Use absolute logarithmic heights.
- **Additional condition** · Given r≥1 non-torsion elements η&#95;i of L such that some positive power of γ lies in their multiplicative group modulo roots of unity. No stability, independence, support or height bound is assumed.
- **Input** · The companion power gives log(1+h(P))≤922 b m(d+log(km)), used only inside a further logarithm. [TraceUnitHeight.md](../../proofs/TraceUnitHeight.md#a-single-logarithmic-form)

**Conclusion under these assumptions**

For every such choice, 1+h(P)≤exp(8F)(mr)^(128r) ∏ h(η&#95;i). No factor exponential in the cyclotomic degree is required at a large local value of P.

**Argument**

Telescope the cyclic differences, weight the translates by the quadratic character and take a norm into an at-most-quadratic extension of J. Where P is large the local extension J/K is trivial. Use saturation to adjust the basis, then apply a logarithmic form estimate.

**Why it mattered in the search**

A bounded number of generators with suitably bounded heights would suffice for the open estimate. The inequality also gives a lower bound on their product of heights even without stability under conjugation.

**What this argument left unresolved**

No small generators independent of the unknown solution have been constructed. No additional signature is excluded.

**Sources cited in the record** · [S150](../sources/s076.md#s150) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626)

[Read the note](../../proofs/SmallTraceGroups.md) · [Computation (supporting steps)](../../scripts/verify_small_trace_groups.py) · [Source record (JSON)](../records/small-groups-for-one-trace-quotient.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SmallTraceGroups.md](../../proofs/SmallTraceGroups.md) — Inequalities (1)–(4), including the trivial character restriction, the prime m and dependent original generators.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=11>) — Győry, Proposition 5 with the correction below, for the logarithmic form and constants. Lemmas 1 and 2 and the S-unit rank on pp. 515–516.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/load_doc.php?p=2418&t=abs#page=1>) — The 2020 corrigendum restores the minus sign in the lower bound for the logarithm.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1511.00607#page=2>) — Blanksby–Montgomery height lower bound as stated in (2).
- **Computation · support** · [verify_small_trace_groups.py](../../scripts/verify_small_trace_groups.py) — 4,198 parameters in 36 fields, 286 modular zeros, 144 lifts, 440 depths in characteristic m and the formal transfer identities. No number-field height theorem is implied by the arithmetic checks.
  - m in {5,7,11,13,17,19,23}, p≤257 prime with p≡1 mod m, first primitive mth root, each nonzero x with x^m≠1 mod p. Also 4 lifting depths, binomial depths at m for depths 1 to 5 and nonzero leading digit, and formal exponent vectors.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_small_trace_groups.py
```

</details>

**Uses**

- [Can the degree-m trace unit save a factor m in the double logarithm for the larger companion exponent?](traces.md#linear-companion-cost-from-conjugate-trace-units)
- [Can a change of generators alone remove the factor m from the conjugate quotient comparison?](traces.md#rank-cost-of-the-trace-unit-quotient)

<a name="rank-forced-by-a-full-point-field"></a>

### What rank growth does an actual point of a full field force?

- **Setting** · Use a primitive equality with nonunit bases and mixed reduced labels of maximum at least seven.
- **Additional condition** · Assume the parameter is outside the cover’s computable exceptional set and its point field L/K has full group G of order d.

**Conclusion under these assumptions**

The rank gain of the marked Jacobian over L relative to K is at least d−1. Relative to the fixed field of any subgroup of order q it is at least d−d/q.

**Argument**

Use the differences of conjugate lifted points to realize the augmentation representation, and identify the exceptional parameters.

**Why it mattered in the search**

An independent smaller rank upper bound would exclude this field outside an explicitly finite parameter list.

**What this argument left unresolved**

The lower bound also holds for full fibres from other rational parameters. No contradictory Selmer upper bound is supplied for general fields.

**Possible sources in related files** · [S114](../sources/s076.md#s114) [S117](../sources/s076.md#s117) [S170](../sources/s151.md#s170) [S181](../sources/s151.md#s181) [S224](../sources/s151.md#s224) [S230](../sources/s226.md#s230) [S327](../sources/s301.md#s327) [S528](../sources/s526.md#s528) [S531](../sources/s526.md#s531) [S632](../sources/s601.md#s632) [S649](../sources/s601.md#s649) [S654](../sources/s601.md#s654) [S660](../sources/s601.md#s660) [S661](../sources/s601.md#s661) [S693](../sources/s676.md#s693) [S724](../sources/s676.md#s724) [S769](../sources/s751.md#s769) [S792](../sources/s751.md#s792)

[Catalogue entry](../../research/catalogue/part-09.md#rank-forced-by-a-full-point-field) · [Related note](../../proofs/TwistedPicardPeriod.md) · [Source record (JSON)](../records/rank-forced-by-a-full-point-field.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TwistedPicardPeriod.md](../../proofs/TwistedPicardPeriod.md#the-stronger-test-supplied-by-an-actual-point) — The rank gain of the marked Jacobian over L relative to K is at least d−1. Relative to the fixed field of any subgroup of order q it is at least d−d/q.
- **Reference** · [LiftedPointHeight.md](../../proofs/LiftedPointHeight.md#a-cover-and-a-field-chosen-from-the-exponents) — The marked cover and its field are fixed by the exponents.

</details>

<a name="rank-zero-on-the-point-stabilizer-quotient"></a>

### Does the independent Selmer calculation rule out the point required on the quotient?

- **Setting** · Use the marked three-point cover at a mixed reduced signature of maximum at least seven with a descended full-image point field and compatible local points. Take the trace-kernel Jacobian D on the point-stabilizer quotient.
- **Additional condition** · To exclude the predicted non-torsion point, an upper bound of zero for the relevant rank is required on the candidate field.

**Proposed statement left undecided**

The candidate field forces rank zero on the trace-kernel quotient outside the cover’s finite exceptional parameter set.

**What was tried**

Compute the strict Selmer kernel and examine the last local Kummer condition through Poitou–Tate duality.

**Why it mattered in the search**

An independent rank-zero certificate would contradict the point supplied by a solution on that field outside the exceptional parameters.

**What this argument left unresolved**

No surviving field has certified vanishing of the ray contribution and a localization matrix giving the needed rank deficit.

**Possible sources in related files** · [S170](../sources/s151.md#s170) [S224](../sources/s151.md#s224) [S230](../sources/s226.md#s230) [S528](../sources/s526.md#s528) [S531](../sources/s526.md#s531) [S632](../sources/s601.md#s632) [S693](../sources/s676.md#s693) [S724](../sources/s676.md#s724)

[Catalogue entry](../../research/catalogue/part-09.md#why-the-quotient-rank-test-is-parked) · [Related note](../../proofs/TwistedPicardPeriod.md) · [Source record (JSON)](../records/rank-zero-on-the-point-stabilizer-quotient.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Reference** · [TwistedPicardPeriod.md](../../proofs/TwistedPicardPeriod.md#a-selmer-upper-bound-on-the-projective-line-quotient) — The calculation identifies a ray-class contribution and a localization intersection. Dimension alone permits both a trivial intersection and a nontrivial one.

</details>

**See also**

- [Does the projective-line quotient provide the independent rank bound needed to eliminate a full point field?](division.md#why-the-quotient-rank-test-is-parked)

<a name="why-the-quotient-rank-test-is-parked"></a>

### Does the projective-line quotient provide the independent rank bound needed to eliminate a full point field?

- **Setting** · Use mixed reduced exponents of maximum at least seven.
- **Additional condition** · Assume a descended full-image point field, and take the degree-(q+1) quotient and its trace-kernel Jacobian.

**Conclusion under these assumptions**

The Selmer upper bound on the quotient depends on a ray-class contribution and the actual localization map. The dimension count alone allows both vanishing and a nonzero intersection.

**Argument**

Apply descent and duality to the trace kernel on the quotient and identify its torsion fields and localization space.

**Why it mattered in the search**

This isolates which independent arithmetic computations would turn the rank requirement into an exclusion for a candidate.

**What this argument left unresolved**

Neither the ray-class bound nor a nonsingular localization matrix is certified for a surviving field.

**Possible sources in related files** · [S170](../sources/s151.md#s170) [S224](../sources/s151.md#s224) [S230](../sources/s226.md#s230) [S528](../sources/s526.md#s528) [S531](../sources/s526.md#s531) [S632](../sources/s601.md#s632) [S693](../sources/s676.md#s693) [S724](../sources/s676.md#s724)

[Catalogue entry](../../research/catalogue/part-09.md#why-the-quotient-rank-test-is-parked) · [Related note](../../proofs/TwistedPicardPeriod.md) · [Source record (JSON)](../records/why-the-quotient-rank-test-is-parked.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TwistedPicardPeriod.md](../../proofs/TwistedPicardPeriod.md#a-selmer-upper-bound-on-the-projective-line-quotient) — The Selmer upper bound on the quotient depends on a ray-class contribution and the actual localization map. The dimension count alone allows both vanishing and a nonzero intersection.

</details>
