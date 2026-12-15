# Remainders and companion powers

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

After one large power is removed from a term, what can the remainder tell us about the other two terms? The results distinguish restrictions on both companions from bounds on just one. Read the role of each denominator carefully.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Does the characteristic prime retain residual inertia or have a matching good specialization in the companion comparison?](#characteristic-prime-inertia-and-local-match) · proved
- [Can a single primitive integer sum realize the prescribed depths at all the incident exponent primes?](#simultaneous-carrier-depths-on-primitive-conic-sums) · proved
- [What coefficient congruences hold at an exponent prime that divides an actual companion?](#coefficient-tests-at-large-exponents-dividing-companions) · proved
- [Can an odd prime in the squarefree part of the larger summand or the height bound its exponent?](#a-companion-exponent-from-the-gap-curve-denominators) · open
- [Does one controlled second denominator give an effective companion exponent bound at fixed gap squarefree part?](#a-companion-label-bound-with-a-controlled-second-pole) · proved
- [Which signed cubics from the two companion charts and their rational degree-two images have a real field and a removable prime?](#signed-two-isogeny-levels-on-the-companion-charts) · proved
- [When do a few middle-base primes give an effective height bound?](#a-finite-search-when-a-few-primes-carry-a-fixed-share-of-the-even-base) · proved
- [Can both comparisons at a common boundary be realized locally with nonzero controlled term?](#boundary-comparisons-for-the-two-companions) · proved
- [What simultaneous exact trace values are necessary if heights grow with one controlled remainder?](#exact-joint-projective-traces-at-one-controlled-remainder) · proved
- [Can a genuine equality match the boundary curves globally?](#global-images-against-the-boundary-comparisons) · open
- [Can a subfield of the auxiliary radicals remove ramification at both exclusive types?](#exclusive-inertia-in-the-two-remainder-fields) · proved
- [How much of the height can the square or cube remainder of the rough term bound separately?](#median-height-from-either-power-remainder) · proved
- [Can both exclusive types occur at arbitrary prescribed primes after exact addition with two genuine smooth powers?](#two-smooth-powers-with-prescribed-exclusive-depths) · proved
- [Which trace primes bound the exponent of the even term?](#even-target-bound-from-mixed-and-quartic-comparisons) · proved
- [Can we prove finiteness without bounding the small target primes?](#finiteness-from-the-median-of-cube-and-fourth-power-remainders) · proved
- [Which two prime medians suffice to bound two actual labels?](#median-label-from-two-prime-medians) · proved
- [Can both companions miss all small odd primes in the square relaxation?](#missing-trace-primes-with-one-controlled-remainder) · proved
- [Does one bounded companion label suffice with one controlled remainder?](#one-controlled-remainder-and-a-bounded-companion) · proved
- [Which simultaneous power conditions on a finite list of binary forms remain?](#paired-binary-forms-for-one-controlled-remainder) · proved
- [Can the two modular comparisons agree on the same parameters?](#simultaneous-traces-for-one-controlled-remainder) · refuted
- [Which small cube-free or squarefree parts of the even power force the two odd terms to detect the partner's exponent?](#odd-pair-detection-from-the-even-term) · proved
- [Do the two coprime halves of the odd square roots force a pair of terms with multiplicity gcd at most two?](#pair-detection-from-the-two-odd-squares) · proved
- [How large can the radical be if all three pairs fail the multiplicity test outside two and three?](#radical-when-all-three-pairs-fail) · proved
- [Must a shared exponent survive when the factors of 2 and 3 are restored?](#shared-exponent-on-two-whole-terms) · inconclusive
- [Does one controlled cube or fourth power suffice for finiteness?](#finiteness-from-one-cube-or-fourth-power-remainder) · open
- [If one term is a whole fourth power, does the squarefree part bound a second label?](#two-bounded-labels-with-a-whole-fourth-power) · proved
- [Does an odd divisor of the smaller summand bound its exponent at fixed gap squarefree part?](#an-odd-prime-bounds-the-smaller-summand-exponent) · proved
- [Can the prime two be removed at large exponent on a signed three-root Frey curve?](#dyadic-conductor-of-the-three-root-differences) · proved
- [Can the trace at 3 rule out the remaining modular comparisons at fixed N?](#the-trace-at-three-for-square-or-twice-square-smaller-summands) · open

## Statements and arguments

<a name="characteristic-prime-inertia-and-local-match"></a>

### Does the characteristic prime retain residual inertia or have a matching good specialization in the companion comparison?

- **Setting** · Take any primitive positive equality X+Y=H of three nonunit powers with independently varying reduced labels. Choose any actual prime label p≥5 on one whole term. Put V=XYH.
- **Additional condition** · At this p alone there is no odd prime ℓ≠p with p∤v&#95;ℓ(V). No assumption of failure at any other label or of maximality of p is made.
- **Additional condition** · Test the large-label case of prime r&gt;p. Use the signed Dickson model of the retained-prime comparison, and for k=0 the cyclotomic elliptic choices as well. Work over K=Q(ζ&#95;p)⁺. The stated common modular level applies above the explicit p-dependent preliminary cutoffs.
- **Input** · Since 8 divides V, some odd prime has multiplicity indivisible by p. Thus p itself divides just one companion to such a multiplicity. Write this companion as z^r for any of its reduced labels r. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection)

**Conclusion under these assumptions**

Write n=r v&#95;p(z). After the indicated twist the Dickson nodes have thickness m=(p−1)n−p, and projective inertia on every natural residual factor has order r. In the unit-coefficient elliptic construction the choices through index zero have minimal discriminant valuation 2m and the others have good reduction. Any extension of ramification index prime to r preserves the projective order at the multiplicative choices. In each case a modular elliptic curve over K good outside 2p matches the full local residual module up to isomorphism over an algebraic closure of the coefficient field.

**Argument**

At the unique place over p in Q(ζ&#95;p)⁺, separate the Dickson roots by 2−ζ&#95;p−ζ&#95;p⁻¹, compute node thickness after a single quadratic twist and check inertia on each integral real-multiplication factor. For coefficient one also test each cyclotomic elliptic choice. Compare the full residual decomposition-group action with modular targets at the bounded conductor allowance.

**Why it mattered in the search**

Under failure at a single p, the characteristic prime cannot replace a retained prime in the earlier Hasse comparison, even after a bounded extension or a scalar twist of the multiplicative action. The local match does not exclude an independent global obstruction or give any three-power example.

**What this argument left unresolved**

This decides the single-place comparison. The matching curves need only agree at the place over p and lie in the coarse level allowance. The global residual comparison, exact dyadic constraints and effective upper bound for r remain unresolved.

**Sources cited in the record** · [S138](../sources/s076.md#s138) [S194](../sources/s151.md#s194)

[Read the note](../../proofs/CharacteristicCompanion.md) · [Lean (supporting steps)](../../lean/CharacteristicCompanion.lean) · [Source record (JSON)](../records/characteristic-prime-inertia-and-local-match.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CharacteristicCompanion.md](../../proofs/CharacteristicCompanion.md) — Every sign and coefficient 2^k with 0≤k&lt;p in the stated comparison. Computes the twist and length, proves integral real multiplication and rank of inertia, handles the elliptic choices and constructs matching local modules on modular elliptic curves in the bounded level allowance. No global residual isomorphism is claimed.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2205.15861v5#page=16>) — BCDF Proposition 2.25 and Theorems 2.26 and 2.38 give the quotient and real multiplication. Proposition 5.9 and the proof of Theorem 5.16(c) describe the unit-coefficient potential type. The exact residual calculation for both coefficient cases is in the written proof.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1308.3864#page=5>) — Baker–Rabinoff (2.7.1), Theorem 2.9 and §4.1 give the integral period pairing and uniformization used for inertia at the nodes.
- **Lean · support** · [CharacteristicCompanion.lean](../../lean/CharacteristicCompanion.lean) `Beal.CharacteristicCompanion.dickson_square` — The square numerator after the Dickson substitution in any degree.
- **Lean · support** · [CharacteristicCompanion.lean](../../lean/CharacteristicCompanion.lean) `Beal.CharacteristicCompanion.paired_roots` — The paired factors from reciprocal roots in that substitution.
- **Lean · support** · [CharacteristicCompanion.lean](../../lean/CharacteristicCompanion.lean) `Beal.CharacteristicCompanion.distinct_positions` — The distinct reduced positions from the first half of the indices, including the separation from zero.
- **Lean · support** · [CharacteristicCompanion.lean](../../lean/CharacteristicCompanion.lean) `Beal.CharacteristicCompanion.thickness` — Positivity and agreement of the two formulas for the length when p=2g+1 and n≥3.
- **Lean · support** · [CharacteristicCompanion.lean](../../lean/CharacteristicCompanion.lean) `Beal.CharacteristicCompanion.thickness_persists` — Nonvanishing of the length modulo r after multiplication by a factor prime to r.
- **Lean · support** · [CharacteristicCompanion.lean](../../lean/CharacteristicCompanion.lean) `Beal.CharacteristicCompanion.elliptic_sign` — The tangent square class calculation at index zero.
- **Lean · support** · [CharacteristicCompanion.lean](../../lean/CharacteristicCompanion.lean) `Beal.CharacteristicCompanion.unit_identity` — Polynomial identity used to express the reference Legendre parameter as a cyclotomic unit.
- **Lean · support** · [CharacteristicCompanion.lean](../../lean/CharacteristicCompanion.lean) `Beal.CharacteristicCompanion.local_match` — One invertible change of basis simultaneously normalizes a nontrivial tame transvection and the indicated Frobenius matrix over any field where q≠1.

Recorded checks from the repository root

```sh
lake env lean lean/CharacteristicCompanion.lean
```

</details>

**Uses**

- [Can a retained prime bound the exponent of the term it divides?](support.md#companion-exponent-from-a-retained-prime)

**See also**

- [Can the exponent prime itself bound a second exponent when no other prime survives?](division.md#companion-exponent-at-the-characteristic-prime)

<a name="simultaneous-carrier-depths-on-primitive-conic-sums"></a>

### Can a single primitive integer sum realize the prescribed depths at all the incident exponent primes?

- **Setting** · Assign odd prime labels e₁,e₂,r to the even summand, odd summand and height. Prescribe the unique term divisible by each distinct large label, different from all its source terms. For each assigned prime ℓ choose h&#95;ℓ≥1 and prescribe valuation 2h&#95;ℓ times the carrier's label. Also prescribe even-summand depth 2e₁h₂ with h₂≥1.
- **Additional condition** · Construct controls at D=17. Choose the large labels above L(17) completely split in Q(i,√2,√(1+4i),√(1−4i)). If r labels a summand as well, require the other large labels to split in Q(μ&#95;r,√&#91;r&#93;2). One label may instead be 3 without an assigned prime. Solvability is claimed for these unbounded label choices and every allowed assignment on them.

**Conclusion under these assumptions**

Infinitely many positive primitive sums of square classes 1,1,17 realize the prescribed carrier depths and all three prescribed powers locally at the assigned primes, 2 and 17. The height has maximal global exponent r and both summands have maximal exponent two. For distinct labels r may moreover be chosen 1 mod (e₁e₂)² so both incoming Fermat quotient identities pass whenever applicable. A second globalization of the same data makes both summands genuine higher powers of maximal exponents 2e₁ and 2e₂, while a new prime of valuation one on the height certifies failure of the target power and changes the squarefree product.

**Argument**

Use A+iB=((1+4i)(f+ig)²)^r. Control its two independent components at each split prime, impose exact dyadic depth by Hensel lifting, and choose one coprime integral parameter pair by CRT. Two separate simple primes on the coordinates witness the failure of both extra global labels. Alternatively approximate the roots of the two summands globally and force a simple new height prime.

[Precedents and comparison](../METHODS.md#local-lifting-and-congruence-controls)

**Why it mattered in the search**

Cycles, two labels on one companion, shared labels and a height with only the small label 3 can satisfy the exact signed depth and local power tests on the same integers. Recovering all three global powers and fixed D simultaneously is the outstanding implication for Beal.

**What this argument left unresolved**

At fixed D the construction preserves only the height as a global power of exponent greater than two. The second construction preserves two higher powers and loses the fixed global D and third power. Neither establishes unbounded labels on a genuine three-power equality or refutes the requested M(D).

[Read the note](../../proofs/CompanionCarrierControls.md) · [Lean (supporting steps)](../../lean/CompanionExponentDivisors.lean) · [Computation (supporting steps)](../../scripts/verify_companion_exponent_divisors.py) · [Source record (JSON)](../records/simultaneous-carrier-depths-on-primitive-conic-sums.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CompanionCarrierControls.md](../../proofs/CompanionCarrierControls.md) — Gives the unbounded prime choices and both global constructions with the required exact depths and unit conditions. Includes the loss of v&#95;ℓ(r) in choosing a local parameter, repeated labels, a single small label and arbitrary h&#95;ℓ. The control's local tests do not assert global Lehmer or conic-class identities arising from a missing power.
- **Lean · support** · [CompanionExponentDivisors.lean](../../lean/CompanionExponentDivisors.lean) `Beal.CompanionExponentDivisors.norm_seventeen` — Checks the norm of the Gaussian seed for all parameters; the global coprimality, support and CRT are proved in the note.
- **Computation · support** · [verify_companion_exponent_divisors.py](../../scripts/verify_companion_exponent_divisors.py) — Checks v₂(X)=562, v₁₇(H)=409 and depths 706,818,562 at the three carriers on the same sum. All three actual local power tests pass at each of the five prescribed places. Depth two at the extra coordinate primes certifies failure of both summand labels globally. At 33889 a separate root satisfies 1+b^(2·353)=33889 mod 33889²; this last check concerns one modulus of the second CRT proof.
  - One coprime CRT pair, e₁=281, e₂=353, r=409, with the cycle X→Y→H→X. Two coordinate primes are 569 and 593. For the separate fresh-height prescription t=33889.

Recorded checks from the repository root

```sh
lean lean/CompanionExponentDivisors.lean
python3 -I -B scripts/verify_companion_exponent_divisors.py
```

</details>

**Extends**

- [Does the squarefree part bound two exponents when every large exponent divides another term?](support.md#two-exponents-when-every-large-label-divides-a-companion)

**See also**

- [What coefficient congruences hold at an exponent prime that divides an actual companion?](remainders.md#coefficient-tests-at-large-exponents-dividing-companions)

<a name="coefficient-tests-at-large-exponents-dividing-companions"></a>

### What coefficient congruences hold at an exponent prime that divides an actual companion?

- **Setting** · Take any primitive positive equality of three nonunit powers at any height. Write D=sf(XYH), L=max(30,2D,max&#95;{d|D} h(Q(√−d))). The reduced labels on each term are 4, when available, and all its actual odd prime exponents. There is no support bound or assumed repeated label.
- **Additional condition** · For the even-term test, p&gt;L labels the even term and divides an odd companion O. Write a for the valuation of the maximal even-term exponent at p, d=v&#95;p(O)/2, and F,G for the odd terms' squarefree parts. If the even term is a summand, put F on the height. In the real quadratic case the same sign and unit exponent must be used for every such p.
- **Additional condition** · For the incoming tests at an odd height C^u, use prime u≥5 with principal oriented quadratic class. Principality holds for u&gt;L. Use large summand labels p&gt;L dividing C, with p different from u as ensured on the stated divisibility branch.
- **Input** · A whole fourth power and a different square force the third term to have only the reduced label 3. [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md)
- **Input** · At odd prime-power height with principal descent, each powered summand gives a signed factor test on the full base, corrected by u on exactly the side containing u. [LehmerBaseResidues.md](../../proofs/LehmerBaseResidues.md#signed-criterion)

**Conclusion under these assumptions**

At even height, take Δ=−FG, h=h(Q(√Δ)), θ=π/π̄ from either dyadic prime to its h-th power, N&#95;p=p−(Δ/p). Then min(v&#95;𝔭(θ^N&#95;p−1),a+1)=min(d,a+1) at either place over p normalized by v&#95;𝔭(p)=1. Thus the fixed quadratic element is Wieferich at every such p. For the difference of two odd squares the same formula holds with θ=2 and N&#95;p=p−1, and a≥2 forces p³|2^(p−1)−1. For a nonsquare difference take Δ=FG and replace θ in the formula by θ^(±2)ε^j for one sign and one exponent of a norm-one fundamental unit, simultaneously at all p. At the specified odd height, (u−1)Q&#95;p(2)=uQ&#95;p(c) mod p, with c=u on the side containing u and c=1 otherwise. Two incoming summand labels both at least u require at least one base-two Wieferich prime.

**Argument**

Track the norm of (Fx+y√Δ)/2. Its odd trace selects one place over 2, with exponent nv₂(W)−2 for E=W^n. Quotient by the conjugate and principalize with a class number prime to p. At the carrier t differs from +1 or −1 at depth d. Norm-one units raised to n give trivial principal residue through depth a+1. For a real field solve simultaneous unit-exponent congruences in the cyclic norm-one groups. Use rational halves in the split case and the signed Lehmer tests on both odd-height summands at the actual p² dividing C.

**Why it mattered in the search**

These conditions exclude specified assignments of actual large exponents to companion terms at all heights. On an even height or split difference, a large exponent failing the fixed-element test modulo p² must avoid both companions. On the divisibility branch, if the even term has no large Wieferich exponent and one odd term has a small label, two labels are bounded by L. The coefficient test allows unbounded additional base primes and also distinguishes higher powers of the same exponent.

**What this argument left unresolved**

Passing the tests permits a global unit and powered generator still to be determined. The exact local class condition need not bound an exponent, and the odd-height implication requires its specified placement. A computable second-label bound from D alone on the full divisibility branch remains open.

**Sources cited in the record** · [S725](../sources/s676.md#s725)

[Read the note](../../proofs/CompanionExponentDivisors.md#the-dyadic-condition-at-the-even-terms-own-exponents) · [Lean (supporting steps)](../../lean/CompanionExponentDivisors.lean) · [Computation (supporting steps)](../../scripts/verify_companion_exponent_divisors.py) · [Source record (JSON)](../records/coefficient-tests-at-large-exponents-dividing-companions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CompanionExponentDivisors.md](../../proofs/CompanionExponentDivisors.md) — Proves the three even-term cases, support and label corrections, exact compatibility for a common real unit in the local norm-one groups, and the simultaneous odd-height implication. Includes the distinction between the local tests, a global generator and a uniform label bound.
- **Lean · support** · [CompanionExponentDivisors.lean](../../lean/CompanionExponentDivisors.lean) `Beal.CompanionExponentDivisors.signed_norm` — Verifies the signed polynomial norm identity over a commutative ring; recover&#95;depth proves the untruncation implication for natural-number depths. The ideal and local-group arguments are in the written proof.
- **Computation · support** · [verify_companion_exponent_divisors.py](../../scripts/verify_companion_exponent_divisors.py) — At 31 the coefficient of √−7 in θ^32 mod 31² is 217 and the constant is 1. At 1093 the depth-two coefficient is 487 mod 1093. The uncorrected 353-test for height label 409 in the control has nonzero residue 163.
  - Δ=−7 at 31, base two at 1093, and the incoming side at 353 in the D=17 control.
- **Reference** · [jmilne.org](<https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=72>) — Theorem 4.3 gives the quadratic Minkowski bound used to verify h(Q(√Δ))&lt;p in the real case; no analytic class-number assumption is made.

Recorded checks from the repository root

```sh
lean lean/CompanionExponentDivisors.lean
python3 -I -B scripts/verify_companion_exponent_divisors.py
```

</details>

**Uses**

- [Which unit classes modulo the actual right base test the two prescribed Lehmer powers?](lehmer.md#signed-lehmer-power-classes-modulo-the-right-base)
- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)

**Extends**

- [Does the squarefree part bound two exponents when every large exponent divides another term?](support.md#two-exponents-when-every-large-label-divides-a-companion)

<a name="a-companion-exponent-from-the-gap-curve-denominators"></a>

### Can an odd prime in the squarefree part of the larger summand or the height bound its exponent?

- **Setting** · Take an arbitrary primitive equality X+Y=H in three nonunit whole powers, X&gt;Y&gt;1. The three reduced exponents are independently 4 or odd primes. Set g=X−Y and N=sf(XYHg). Fix N with no restriction on rank, height, even placement or the sizes of the bases.
- **Additional condition** · Select T=X or T=H on the branch that sf(T) has an odd factor, and take any odd q|sf(T). The equality then gives q|N and e&#95;T|v&#95;q(T) for the actual label e&#95;T on T. The branch can be empty for either term. No residue class of q or shared exponent is assumed.
- **Input** · For T=Y every actual odd q|Y bounds e&#95;Y in terms of N and q. This gives fixed-N finiteness of heights if sf(Y) has an odd prime divisor. [SmallerSummandRoots.md](../../proofs/SmallerSummandRoots.md#consequence-for-heights)
- **Input** · On the fixed curve y²=x³−N²x the companion-term charts have abscissae −NY/X and −Ng/H. At odd q of odd multiplicity on T the reduced abscissa denominator has valuation v&#95;q(T)−1. One bounded label on any original term implies finiteness of heights at fixed N. [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#finiteness-from-one-bounded-label)

**Unproved target**

Does there exist a finite bound C(N) for every actual e&#95;T in the two stated companion cases? Determine whether the signed-root and removed-prime argument proves this on the direct charts or after one of the three degree-two isogenies with a rational two-torsion kernel on the gap curve. State which placements and auxiliary hypotheses any proved bound needs.

**Route considered**

Test the two original denominator charts and their images under the three rational degree-two isogenies. For the roots and their ratios check all real embeddings. Compute the valuations at the actual q and at the other poles of the transformed denominator. Test whether the three independent integer powers keep the levels bounded by N while retaining a multiplicative place removed at e&#95;T. A new independent squarefree parameter or an absolute bound on another base prime would be an added hypothesis.

**Why it mattered in the search**

Together with the smaller-summand theorem, both bounds would give finitely many heights at each N whenever an odd prime divides sf(XYH). The only squarefree products left along a fixed-N unbounded sequence would be 1 and 2. The all-square descent rules out class 1 for a least counterexample. Class 2, isolated equalities in finite branches and unbounded N are separate obligations.

**What this argument left unresolved**

The required q is removable on two real models. To bound e for all designated companions, it remains to control e-indivisible depths on Y or g outside a fixed set, or their mixed signs in a rational row, using the third whole power. The controls omit that power and vary N. Without this step an unbounded level or a failed weight condition at e remains possible in the comparison.

**Sources cited in the record** · [S209](../sources/s151.md#s209)

[Catalogue entry](../../research/catalogue/part-03.md#a-companion-exponent-from-the-gap-curve-denominators) · [Related note](../../proofs/CompanionGapDenominators.md) · [Source record (JSON)](../records/a-companion-exponent-from-the-gap-curve-denominators.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [CompanionGapDenominators.md](../../proofs/CompanionGapDenominators.md) — The 0 and −N kernel images give effective bounds under a second-denominator sign criterion. Two-power CRT controls realize both obstructions together in both placements; their third original term has depth one at 11, and N is free.
- **Written argument · support** · [SmallerSummandRoots.md](../../proofs/SmallerSummandRoots.md#lowering-at-the-actual-prime) — Gives the comparison and nonzero trace difference for a divisor of Y on the positive chart.
- **Written argument · support** · [SummandGapValuation.md](../../proofs/SummandGapValuation.md#which-translate-records-the-even-term) — Identifies the rational point, its three two-torsion translates and their abscissae for all X&gt;Y.
- **Written argument · support** · [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#finiteness-from-one-bounded-label) — Proves the denominator identity and converts any bounded genuine label into fixed-N finiteness of heights.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2312.08997#page=2>) — Nowroozi–Siksek Theorem 3 uses the real identity component and a fixed elliptic divisibility sequence. Its proof motivates testing the real field and multiplicative place separately on these general points.
- **Written argument · support** · [GapPrimeTraces.md](../../proofs/GapPrimeTraces.md#global-powers-and-the-limit-of-the-comparison) — The preceding argument on the smaller summand leaves forms over the root field even after tests at primes forced by the squarefree allocation.

</details>

**Uses**

- [Does one bounded label give finitely many primitive heights at a fixed gap square class?](gaps.md#one-bounded-label-gives-finite-heights-on-the-summand-gap-curve)

**Extends**

- [Does an odd divisor of the smaller summand bound its exponent at fixed gap squarefree part?](remainders.md#an-odd-prime-bounds-the-smaller-summand-exponent)

**See also**

- [Which signed cubics from the two companion charts and their rational degree-two images have a real field and a removable prime?](remainders.md#signed-two-isogeny-levels-on-the-companion-charts)
- [Does one controlled second denominator give an effective companion exponent bound at fixed gap squarefree part?](remainders.md#a-companion-label-bound-with-a-controlled-second-pole)
- [Can an odd prime forced by the squarefree parts distinguish the global comparisons?](squares.md#a-forced-odd-prime-in-the-global-gap-curve-comparison)
- [Where does the squarefree gap invariant force an odd prime above three?](gaps.md#odd-primes-of-the-gap-invariant-in-every-placement)
- [Can a primitive Beal equality in three squares have minimum height?](squares.md#descent-from-a-primitive-equality-in-three-squares)

<a name="a-companion-label-bound-with-a-controlled-second-pole"></a>

### Does one controlled second denominator give an effective companion exponent bound at fixed gap squarefree part?

- **Setting** · Take an exact positive coprime sum X+Y=H with X&gt;Y&gt;1, g=X−Y and N=sf(XYHg). For T=X choose S=Y. For T=H choose S=g. Both gap points have x=−NS/T. There is no rank, parity or height restriction.
- **Setting** · T=b^e, b&gt;1, with an odd q|sf(T); hence q|N, e divides v&#95;q(T), and a reduced e is an odd prime. The height consequence uses the three original whole powers with independent labels.
- **Additional condition** · Choose a finite rational prime set Σ containing the primes of 2N. For at least one row (M,a) of the two-isogeny table, all multiplicities v&#95;l(M) at primes l outside Σ are divisible by e, or a is rational and there is one σ=±1 with σa/T=1 mod l at every l outside Σ dividing M to e-indivisible depth.
- **Input** · Every elliptic curve over a real quadratic field is modular. The signed models require only these fields and Q. [arxiv.org](<https://arxiv.org/pdf/1310.7088>)

**Conclusion under these assumptions**

There are computable C₀(N,Σ) and d(N,Σ) with e≤max(C₀,(1+q)^(2d)). This also gives fixed-N exponent bounds whenever either Y or g is an e-th power outside a predetermined Σ(N). The corresponding three-power heights are finite ineffectively. For each B, beyond an effective cutoff in N,B, both Y and g have primes outside 2N above B of e-indivisible depth. Each rational row requires primes of both signs. The earlier square-target bound supplies a third distinct such prime on the other original companion. These largest primes therefore tend to infinity along fixed-N heights tending to infinity in this branch.

**Argument**

Normalize the common fractional ideals using fixed representatives avoiding 2N. Prove semistability and the weight condition at e, level-lower away from the fixed supports and remove q. Bound the nonzero trace norm over every form of the finite real quadratic or rational spaces; apply fixed-label height finiteness.

**Why it mattered in the search**

Discharges the companion exponent implication when one second pole can be controlled. It adds the gap to the two original companions already known to require growing obstructing primes. At least two of the three distinct primes are off the residual characteristic. It supplies no absolute exclusion.

**What this argument left unresolved**

No sign criterion is yet forced in either row by the remaining global power. The fixed-N conclusion when only q is known, product class sf(XYH)=2, variation of N and isolated Beal candidates remain open.

**Sources cited in the record** · [S122](../sources/s076.md#s122) [S141](../sources/s076.md#s141) [S209](../sources/s151.md#s209)

[Catalogue entry](../../research/catalogue/part-03.md#a-companion-exponent-from-the-gap-curve-denominators) · [Related note](../../proofs/CompanionGapDenominators.md) · [Source record (JSON)](../records/a-companion-label-bound-with-a-controlled-second-pole.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CompanionGapDenominators.md](../../proofs/CompanionGapDenominators.md) — Proves the signed criterion, the effective constants and all-prime hypotheses for the modular comparison. Gives finite heights and the simultaneous growth conclusion, with residue degrees, level costs, e=q and other labels explicit.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2312.08997#page=5>) — Nowroozi–Siksek Theorems 8 and 9, Remark 7(b) and §4 give level lowering, effective irreducibility and the removed-prime trace comparison for the newly constructed curves.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1010.5727>) — Dembélé–Voight give an algorithm for the weight-two Hecke spaces, including unrestricted narrow class number.
- **Written argument · support** · [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#finiteness-from-one-bounded-label) — Applies fixed-power denominator finiteness to any bounded genuine label. The resulting height finiteness is ineffective.
- **Written argument · support** · [PairedSquareTargetCurves.md](../../proofs/PairedSquareTargetCurves.md#what-the-common-removed-prime-bounds) — Earlier comparison bounds the actual designated label in terms of the other original term’s p-indivisible support via a removed small prime. The present gap-curve proof supplies the independent restriction on g.

</details>

**Uses**

- [Which signed cubics from the two companion charts and their rational degree-two images have a real field and a removable prime?](remainders.md#signed-two-isogeny-levels-on-the-companion-charts)
- [Does one bounded label give finitely many primitive heights at a fixed gap square class?](gaps.md#one-bounded-label-gives-finite-heights-on-the-summand-gap-curve)

**Extends**

- [Can an odd prime in the squarefree part of the larger summand or the height bound its exponent?](remainders.md#a-companion-exponent-from-the-gap-curve-denominators)

**See also**

- [Do two terms always have a bounded exponent or a modular comparison of bounded level?](squares.md#two-term-level-lowering-at-the-squarefree-part)

<a name="signed-two-isogeny-levels-on-the-companion-charts"></a>

### Which signed cubics from the two companion charts and their rational degree-two images have a real field and a removable prime?

- **Setting** · Take an exact positive coprime sum X+Y=H with X&gt;Y&gt;1, g=X−Y and N=sf(XYHg). For T=X choose S=Y. For T=H choose S=g. Both gap points have x=−NS/T. There is no rank, parity or height restriction.
- **Additional condition** · For the loss of one denominator prime take an actual odd q|sf(T). For the direct-chart real-j exclusion assume all three original terms are nonunit powers, or exclude the two explicit primitive exceptional ratios.

**Conclusion under these assumptions**

On three-power inputs all direct and +N-kernel signed cubics have nonreal j. The 0 and −N kernels admit signed models over Q(a), of degree at most two, for M=S, a²=T²−S² and M=T−S, a²=S(T+S)/2, respectively. At every odd divisor of T the primitive model is multiplicative of depth 2v(T). At an odd divisor of M its mixed places have depth 2v(M), while the aligned places give good reduction after scaling. The mixed condition is σa/T=−1 in the residue field. In a nontrivial quadratic row both signs occur over every such prime; in a rational row one sign must be used at all primes. An odd factor of the squarefree part of the remaining original term forces both fields to be quadratic. The remaining signs give no additional way to remove the second poles.

**Argument**

Compute the kernel maps and both pole divisors, translate and scale the signed square roots, test reality by complex conjugation of the three finite branch points, and compare the squared values and common root differences at all odd places.

**Why it mattered in the search**

The real models recover the full designated depth at q even though the reduced abscissa loses one q. They identify why a bounded divisor of X or H alone has not given a bounded comparison level.

**What this argument left unresolved**

The two-power control retains exact addition, both designated and smaller powers, all three parities, independent local roots of the third term at the tested primes and a fixed q, but loses the other original power and does not fix N. It does not decide the uniform exponent question. Fields without a real embedding do not fall under the totally real lowering argument.

**Possible sources in related files** · [S122](../sources/s076.md#s122) [S141](../sources/s076.md#s141) [S209](../sources/s151.md#s209)

[Catalogue entry](../../research/catalogue/part-03.md#a-companion-exponent-from-the-gap-curve-denominators) · [Related note](../../proofs/CompanionGapDenominators.md) · [Lean (supporting steps)](../../lean/CompanionGapDenominators.lean) · [Computation (supporting steps)](../../scripts/verify_companion_gap_denominators.gp) · [Source record (JSON)](../records/signed-two-isogeny-levels-on-the-companion-charts.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CompanionGapDenominators.md](../../proofs/CompanionGapDenominators.md) — Derives all three kernel maps and both placements, classifies the relevant real signs, gives the precise local fields and depths and checks the other sign choices. Includes the simultaneous two-power obstruction and the limits of the method.
- **Lean · support** · [CompanionGapDenominators.lean](../../lean/CompanionGapDenominators.lean) `Beal.CompanionGapDenominators.quotient_square, Beal.CompanionGapDenominators.quotient_numerators, Beal.CompanionGapDenominators.imaginary_pair, Beal.CompanionGapDenominators.real_pair` — Verifies the quotient square/numerator identities and the two signed-root numerator identities over commutative rings. The real geometry, number fields and valuations are in the written proof.
- **Computation · support** · [verify_companion_gap_denominators.gp](../../scripts/verify_companion_gap_denominators.gp) — Checks six rational isogeny images, reduced pole depths, all places at inert 3 and split/inert 5 on both real models per placement. On the CRT inputs both places at 17 give v(j)=−38; the two places at the second pole give &#91;−92,0&#93; on Y and &#91;−4,0&#93; on g. The third term has local 29th roots at 2,7,13,17 (checked modulo the respective prime to power 47 on its unit part) and depth one at 11. The CRT proof treats unrestricted distinct blocking primes with N variable.
  - For the abscissae (X,Y)=(125,8),(117,8). For the residue-degree tests T=3^5 or 5^3, Y=8, both T placements. For the two-power controls q=17, e=19, s=23, r=29, lY=7, lg=13, both designations, all three parity placements, both kernels and signs.

Recorded checks from the repository root

```sh
lake env lean lean/CompanionGapDenominators.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_companion_gap_denominators.gp")'
```

</details>

**Uses**

- [Does one bounded label give finitely many primitive heights at a fixed gap square class?](gaps.md#one-bounded-label-gives-finite-heights-on-the-summand-gap-curve)

**Extends**

- [Can an odd prime in the squarefree part of the larger summand or the height bound its exponent?](remainders.md#a-companion-exponent-from-the-gap-curve-denominators)

**See also**

- [Does an odd divisor of the smaller summand bound its exponent at fixed gap squarefree part?](remainders.md#an-odd-prime-bounds-the-smaller-summand-exponent)

<a name="a-finite-search-when-a-few-primes-carry-a-fixed-share-of-the-even-base"></a>

### When do a few middle-base primes give an effective height bound?

- **Setting** · Take distinct odd-term primes d,e≥7 and a primitive signed equality with even |B|=2^kL, L odd square-free.
- **Additional condition** · At most J primes contribute at least δ log|B| in total, for fixed J≥1 and 0&lt;δ≤1.

**Conclusion under these assumptions**

For each prime p above P(d,e,J,δ), the maximum height is computably bounded in terms of d,e,p,J,δ. The concentrated primes may themselves vary.

**Argument**

Use the vector-marked cover in a reducible orientation, the contribution of an occupied cusp, and an effective height estimate.

**Why it mattered in the search**

This reduces each eligible fixed p to a finite search, even in the case dep divides B.

**What this argument left unresolved**

There is no uniform cutoff on p for every such base. Diffuse prime support and other multiplicities remain.

**Possible sources in related files** · [S096](../sources/s076.md#s096) [S097](../sources/s076.md#s097) [S103](../sources/s076.md#s103) [S132](../sources/s076.md#s132) [S448](../sources/s376.md#s448) [S680](../sources/s676.md#s680) [S727](../sources/s676.md#s727) [S802](../sources/s751.md#s802)

[Catalogue entry](../../research/catalogue/part-10.md#a-finite-search-when-a-few-primes-carry-a-fixed-share-of-the-even-base) · [Related note](../../proofs/ConcentratedMiddlePrime.md) · [Source record (JSON)](../records/a-finite-search-when-a-few-primes-carry-a-fixed-share-of-the-even-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ConcentratedMiddlePrime.md](../../proofs/ConcentratedMiddlePrime.md) — For each prime p above P(d,e,J,δ), the maximum height is computably bounded in terms of d,e,p,J,δ. The concentrated primes may themselves vary.

</details>

<a name="boundary-comparisons-for-the-two-companions"></a>

### Can both comparisons at a common boundary be realized locally with nonzero controlled term?

- **Setting** · For each L≥5 use D=2, I+V=U=H, U=x², V=y², I=C(MN)^d and x,y=M^d±(C/4)N^d, with (d,C)=(4,8) or (6,2592). Use I first for both ordered comparisons.
- **Additional condition** · Test only the two local projective traces at common good primes. Preserve primitive positive addition, a genuine higher power I and local powers of assigned independent large prime degrees on U,V at an arbitrary finite set of places. The two global companion higher powers are relaxed.

**Conclusion under these assumptions**

In each degree there are fixed weight-two comparison forms at the allowed levels matching the boundary (1,0) exactly at all common good primes. These are every odd prime in degree four, and all primes ≥5 in degree six. Arbitrarily large distinct labels f,r,s can be chosen such that for any subsequent finite test set there are arbitrarily large primitive specializations with maximal exponent f on I, the prescribed local r,s powers and both good traces, including local residual agreement with the boundary at the bad primes. The maximal global exponents on U,V are exactly two.

**Argument**

At the boundary use the rational curve Y²=X³+24 twice, or the two quartic curves Y²=X³+16√(±8)X. For the latter use the rational descent on torsion and a repeated pair of modular forms over infinitely many characteristics. Lift (1,0) with nonzero parameters M,N giving the controlled fth power. Approximate torsion locally by Hensel lifting. Use CRT to impose depth two at fresh primes on U,V.

**Why it mattered in the search**

The common trace test admits a fixed pair even though the scaled traces for U and V can differ. Such local data alone cannot provide the missing global powers or exclude every comparison at fixed L.

**What this argument left unresolved**

No positive specialization here has either required global companion power. Additional global information on their roots or on the global residual matches is needed. This test does not refute finiteness or produce an equality for Beal.

**Possible sources in related files** · [S536](../sources/s526.md#s536) [S570](../sources/s526.md#s570) [S763](../sources/s751.md#s763)

[Read the note](../../proofs/JointRemainderTraces.md#a-pair-that-survives-in-each-degree) · [Lean (supporting steps)](../../lean/JointRemainderTraces.lean) · [Computation (supporting steps)](../../scripts/verify_joint_remainder_traces.py) · [Source record (JSON)](../records/boundary-comparisons-for-the-two-companions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [JointRemainderTraces.md](../../proofs/JointRemainderTraces.md#a-pair-that-survives-in-each-degree) — Existence of the two fixed pairs over characteristic zero and simultaneous exact traces at every common good prime, plus the following section on integer specializations at arbitrary finite sets.
- **Written argument · support** · [JointRemainderTraces.md](../../proofs/JointRemainderTraces.md#integer-specializations-at-arbitrary-finite-sets) — Positive primitive sums, I power and both local powers at independent labels, exact maximal exponents on the two halves under test and the two global companions, and comparison of local torsion near the boundary.
- **Lean · support** · [JointRemainderTraces.lean](../../lean/JointRemainderTraces.lean) `Beal.JointRemainderTraces.common_point` — Both templates satisfy the common signed difference identity. No modular conclusion is formalized.
- **Computation · support** · [verify_joint_remainder_traces.py](../../scripts/verify_joint_remainder_traces.py) — 32 quartic parameter pairs with 44 split and 20 inert reductions, and 28 mixed pairs. At inert primes a polynomial gcd count for fixed points of the composed isogeny agrees with the independent quadratic-field point count. At 5 the boundary gives scaled traces (2,18) and (0,0) respectively.
  - For (4), all standard representatives of P¹ over the fields with 3,5,7,17 elements in degree four, and 5,7,17 in degree six, with xy nonzero. Both inputs on each pair, both mixed twists, split conjugates and both signs of √−2 in the inert fixed-point count.

Recorded checks from the repository root

```sh
lake env lean lean/JointRemainderTraces.lean
python3 -B scripts/verify_joint_remainder_traces.py
```

</details>

**Uses**

- [What simultaneous exact trace values are necessary if heights grow with one controlled remainder?](remainders.md#exact-joint-projective-traces-at-one-controlled-remainder)

**Extends**

- [Can both companions miss all small odd primes in the square relaxation?](remainders.md#missing-trace-primes-with-one-controlled-remainder)

**See also**

- [Can the two modular comparisons agree on the same parameters?](remainders.md#simultaneous-traces-for-one-controlled-remainder)
- [Can the removed trace and both cross traces pass at unbounded residual primes and two exact singleton levels?](squares.md#paired-trace-tests-at-moving-prime-levels)

<a name="exact-joint-projective-traces-at-one-controlled-remainder"></a>

### What simultaneous exact trace values are necessary if heights grow with one controlled remainder?

- **Setting** · Primitive positive X+Y=H in three nonunit powers with independent reduced labels. D=sf(XYH). P&#95;j(W) is the largest prime of multiplicity indivisible by j on W, or 1 if absent.
- **Additional condition** · Fix L≥5 covering all primes of D. A term I has min(P₃(I),P₄(I))≤L. Consider a hypothetical sequence with height tending to infinity in this branch.
- **Input** · Both companion labels and both least eligible divisors tend to infinity. Use d=4 if P₄(I)≤L and d=6 otherwise. Pass to a fixed paired template I=Cz^d, U=Ax², V=By², with U odd and AB dividing 2 or 6 respectively. [OneRemainder.md](../../proofs/OneRemainder.md#what-must-escape-together)

**Conclusion under these assumptions**

On a subsequence there are fixed weight-two newforms for U,V. For each fixed common good prime ℓ, both scaled projective traces a&#95;ℓ²/ψ(ℓ) equal the integers in (2) on the same parameters eventually. The common good primes are ℓ∤2C for d=4 and ℓ∤6a for d=6 with C=a c³, a cube-free. In mixed or quartic split reduction the value is t&#95;ℓ². At an inert quartic prime it is 2ℓ−(−2/ℓ)t&#95;{ℓ²}, with t the elliptic point-count trace. Each nonzero discrepancy for a level n and unramified comparison in residual characteristic p≠ℓ forces p≤(8ℓ)^(1+n⁴).

**Argument**

Put I first in each mixed or quartic comparison. Absorb moving square factors, retain signs and all parities, check residual inertia and bounded levels before the removed-prime step. At an inert prime compose Frobenius with the marked 2-isogeny, whose square as a composite supplies the signed degree-two trace factor. Use the norm and degree bound for the difference of scaled traces.

**Why it mattered in the search**

The fixed-L comparison now requires exact joint values at every fixed good prime, with one tail of the sequence for any prescribed finite set. There is no simultaneous uniform tail for all primes claimed. Least height is unnecessary.

**What this argument left unresolved**

These conditions impose no bound on heights in the full branch. Every fixed finite set may miss the moving primes of the two targets.

**Sources cited in the record** · [S536](../sources/s526.md#s536) [S570](../sources/s526.md#s570) [S763](../sources/s751.md#s763)

[Read the note](../../proofs/JointRemainderTraces.md#from-residual-congruences-to-exact-traces) · [Lean (supporting steps)](../../lean/JointRemainderTraces.lean) · [Source record (JSON)](../records/exact-joint-projective-traces-at-one-controlled-remainder.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [JointRemainderTraces.md](../../proofs/JointRemainderTraces.md) — Fixed levels and forms, characteristic, signs, coefficient support, exact common good set including the dyadic obstruction, split and inert formulas, and the finite-test-set limit for genuine equalities.
- **Lean · support** · [JointRemainderTraces.lean](../../lean/JointRemainderTraces.lean) `Beal.JointRemainderTraces.absorb_square; Beal.JointRemainderTraces.cubic_input; Beal.JointRemainderTraces.scalar; Beal.JointRemainderTraces.inert; Beal.JointRemainderTraces.degree_two` — Coefficient changes, cleared scalar invariance, trace of the square using determinant 2ℓ and the signed composition identity as hypotheses, and the nonscalar arithmetic test. The reduction, conductor and modular arguments are written.
- **Written argument · support** · [MedianTarget.md](../../proofs/MedianTarget.md#one-rational-comparison-at-a-time) — Weight two and explicit level envelopes, including even targets. Only the steps preceding the removed-prime estimate are applied without a bounded trace prime.
- **Written argument · support** · [OddQuarticExponents.md](../../proofs/OddQuarticExponents.md#extending-the-action-to-the-rationals) — The chosen isogeny and sign of its composition with the conjugate map, splitting cochain, rational determinant and scalar normalization.
- **Reference** · [math.mit.edu](<https://math.mit.edu/~setia/7370sp20.pdf#page=61>) — Theorems 3.20.3–6 on good reduction, unramified torsion and the potentially good criterion from integral j.
- **Reference** · [math.columbia.edu](<https://www.math.columbia.edu/~chaoli/docs/AbelianVarieties.html>) — Propositions 22–23 on extension over good models, applied to the product at 2.
- **Reference** · [ocw.mit.edu](<https://ocw.mit.edu/courses/18-783-elliptic-curves-spring-2021/0299e2fef94d866b78e3c3fcd036fb40_MIT18_783S21_notes6.pdf#page=8>) — Theorem 6.20 on trace and degree of an elliptic endomorphism on prime-to-characteristic torsion.

Recorded checks from the repository root

```sh
lake env lean lean/JointRemainderTraces.lean
```

</details>

**Uses**

- [Which simultaneous power conditions on a finite list of binary forms remain?](remainders.md#paired-binary-forms-for-one-controlled-remainder)
- [Does one bounded companion label suffice with one controlled remainder?](remainders.md#one-controlled-remainder-and-a-bounded-companion)
- [Which trace primes bound the exponent of the even term?](remainders.md#even-target-bound-from-mixed-and-quartic-comparisons)
- [Can the quartic label bound ignore large primes of depth two modulo four on the second companion?](quartic.md#odd-target-bound-from-one-quartic-coefficient)
- [Can a cube and a square lower the cost of bounding an odd exponent?](quartic.md#odd-target-bound-from-a-cube-and-a-square)

**See also**

- [Can the two modular comparisons agree on the same parameters?](remainders.md#simultaneous-traces-for-one-controlled-remainder)

<a name="global-images-against-the-boundary-comparisons"></a>

### Can a genuine equality match the boundary curves globally?

- **Setting** · Any primitive positive sum of three nonunit powers with independently reduced labels. Fix L≥5 covering the primes of D=sf(XYH). Consider a sequence of heights tending to infinity.
- **Additional condition** · One term I is a cube or fourth power outside L. Consider the branch where the two fixed lowered forms are a boundary pair of JointRemainderTraces (4)–(5), up to projective equivalence. No equality is known to force this choice.

**Unproved target**

In each degree, can simultaneous global projective residual matches to the boundary pair be excluded once both companion labels are sufficiently large?

**Route considered**

Compare the full projective actions on the actual curves. Use a pole at a true target divisor, strict quadratic descent and Le Fourn in degree four. In degree six test the rational image dichotomy, the inertia quotients at two and three, both 2-division fields and the third whole power on the same halves.

**Why it mattered in the search**

Exclusion would remove specific reference pairs that survive every finite local trace test. Other lowered forms, growing supports and isolated heights would remain.

**What this argument left unresolved**

The specific mixed comparison might still occur on the three global powers with I the even difference of odd squares, cube-free part 12 or 36, and both images full nonsplit normalizers at inert labels. At global least height the factor of three must be on the even half. Neither a uniform exclusion nor an actual equality realizing the matches is proved. Other reference pairs, growing supports and isolated solutions remain.

**Possible sources in related files** · [S133](../sources/s076.md#s133) [S137](../sources/s076.md#s137) [S173](../sources/s151.md#s173) [S204](../sources/s151.md#s204) [S227](../sources/s226.md#s227) [S536](../sources/s526.md#s536) [S570](../sources/s526.md#s570) [S665](../sources/s601.md#s665) [S763](../sources/s751.md#s763)

[Catalogue entry](../../research/catalogue/part-04.md#global-images-and-boundary-comparisons) · [Related note](../../proofs/JointRemainderTraces.md) · [Source record (JSON)](../records/global-images-against-the-boundary-comparisons.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [JointRemainderTraces.md](../../proofs/JointRemainderTraces.md#a-pair-that-survives-in-each-degree) — Boundary curves and comparison forms realizing both local trace profiles. The positive controls give no simultaneous global residual isomorphisms.
- **Written argument · support** · [BoundaryImages.md](../../proofs/BoundaryImages.md) — The linked quartic theorem excludes both CM labels occurring together in degree four. The mixed theorem forces simultaneous exceptional images, the fields for any escaping CM pair, and cube-free coefficient 12 or 36 for the specific j=0 comparison. These necessary conditions do not give global mixed isomorphisms.

</details>

**See also**

- [Can both comparisons at a common boundary be realized locally with nonzero controlled term?](remainders.md#boundary-comparisons-for-the-two-companions)
- [What simultaneous exact trace values are necessary if heights grow with one controlled remainder?](remainders.md#exact-joint-projective-traces-at-one-controlled-remainder)
- [Can the two modular comparisons agree on the same parameters?](remainders.md#simultaneous-traces-for-one-controlled-remainder)
- [Which prime exponents does the forced CM comparison exclude on the two complementary sextics?](cubes.md#cm-restriction-on-the-complementary-sextic-powers)
- [Does one controlled cube or fourth power suffice for finiteness?](remainders.md#finiteness-from-one-cube-or-fourth-power-remainder)

<a name="exclusive-inertia-in-the-two-remainder-fields"></a>

### Can a subfield of the auxiliary radicals remove ramification at both exclusive types?

- **Setting** · Use the median-prime setting and N=V^m with a prime m≥5. Set M₂=E₂/J, M₃=E₃/J. The two other terms, their actual integer roots, and any additional integer roots on them are supported at primes ≤Q.
- **Additional condition** · M₂ and M₃ both exceed one. For the specified field test put k=Q(ζ₁₂, sixth roots of the primes ≤Q or dividing J).

**Conclusion under these assumptions**

The actual square and cubic root fields for both signs and orderings are contained in k(N^(1/6))=k(V^(1/6)), which is cyclic of degree six over k. Every subfield F of this compositum that is not contained in k has absolute field discriminant divisible by M₂ or M₃.

**Argument**

The comparison base is unramified at all exclusive primes. Over the maximal unramified extension the unit part is a sixth power, giving inertia of order 2 at every prime in M₂ and of order 3 at every prime in M₃. Track the images in every cyclic quotient, using Fk for a subfield F over Q. Bézout uses gcd(m,6)=1.

**Why it mattered in the search**

The actual rational roots of the smooth powers and the third global power do not provide a subfield of these radicals whose new ramification detects only J. This identifies the boundary of this field comparison on a genuine equality.

**What this argument left unresolved**

The field obstruction neither lower-bounds the actual regulator nor precludes a different use of simultaneous global powers. The quantitative gcd height inequality is open.

**Possible sources in related files** · [S206](../sources/s151.md#s206) [S309](../sources/s301.md#s309) [S326](../sources/s301.md#s326) [S443](../sources/s376.md#s443) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626)

[Read the note](../../proofs/MedianPowerRemainders.md#what-the-three-actual-roots-change) · [Computation (supporting steps)](../../scripts/verify_median_power_remainders.py) · [Source record (JSON)](../records/exclusive-inertia-in-the-two-remainder-fields.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MedianPowerRemainders.md](../../proofs/MedianPowerRemainders.md#what-the-three-actual-roots-change) — Tame inertia, base change, non-Galois rational subfields, actual multiplicities, and the effect of replacing N by its true global root.
- **Computation · support** · [verify_median_power_remainders.py](../../scripts/verify_median_power_remainders.py) — Checks all six valuation residues in all cyclic quotients, and generation by each pair of exclusive residues.
  - Residues 0–5, cyclic quotients of orders 1, 2, 3, 6 and both pairs (3,2), (3,4).

Recorded checks from the repository root

```sh
python3 -B scripts/verify_median_power_remainders.py
```

</details>

**See also**

- [Can the height bound use only the large primes whose multiplicities are coprime to six?](support.md#median-height-from-primes-of-multiplicity-coprime-to-six)
- [How much of the height can the square or cube remainder of the rough term bound separately?](remainders.md#median-height-from-either-power-remainder)

<a name="median-height-from-either-power-remainder"></a>

### How much of the height can the square or cube remainder of the rough term bound separately?

- **Setting** · Take any positive primitive X+Y=H with all terms greater than one. Let Q be their median largest prime, N the term with primes above Q and E&#95;d the product of primes above Q with d∤vℓ(N), for d=2,3. Every primitive three-nonunit-power equality supplies these data, irrespective of signs after reordering and of the original labels.
- **Input** · Bugeaud–Győry Proposition 3 bounds the double logarithm of the larger term in a signed binomial primitive Thue–Mahler equation of degree at least three. [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/BuKa1.pdf#page=4>)
- **Input** · The explicit two-unit height bound and S-regulator inequality apply over the rational, quadratic and cubic splitting fields used here. [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=3>)

**Conclusion under these assumptions**

Let L=log log H. With x&#95;d=log E&#95;d, at every height L≤400Q+min(x₂/2+2log(2+x₂), 2x₃+6log(2+x₃)). Hence L≤402Q+5min(x₂,x₃). If either log(E&#95;d/J)≤b(Q+log J), for fixed b≥0, then L≤(402+5b)(Q+log J) regardless of the other exclusive support.

**Argument**

Write the other smooth term as a signed cubic binomial value. For explicit constants also use two conjugate linear factors of 1−w^d in degree at most 2 or 6, bound the S-regulator by ordinary class number times regulator and place norms, and recover the original height. Count the exact discriminant exponents above Q.

**Why it mattered in the search**

Supplies explicit necessary sizes of both large-prime products on the same term in every prospective counterexample. Gives the proposed common-product rate on the stated branch, including either exclusive product being one and any rough square or cube. Both supports and all labels remain free in the separate estimates.

**What this argument left unresolved**

A bound by Q+log J with no restriction on the two exclusive products would need further global information. The individual estimates hold even for ordinary primitive sums.

**Sources cited in the record** · [S206](../sources/s151.md#s206) [S443](../sources/s376.md#s443) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626)

[Read the note](../../proofs/MedianPowerRemainders.md) · [Computation (supporting steps)](../../scripts/verify_median_power_remainders.py) · [Source record (JSON)](../records/median-height-from-either-power-remainder.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MedianPowerRemainders.md](../../proofs/MedianPowerRemainders.md) — Proves both explicit and simplified uniform estimates, the positive gcd subrange, and the disjoint multiplicity growth on any violating sequence.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=7>) — Bérczes et al., Lemma 3.1, bounds the product h&#95;K R&#95;K. Lemma 3.5 bounds the discriminant exponent at 3.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/load_doc.php?p=2418&t=abs>) — The corrigendum corrects the sign in Proposition 5 and preserves the earlier results. The height input here is the restatement of Győry–Yu Theorem 1.
- **Computation · support** · [verify_median_power_remainders.py](../../scripts/verify_median_power_remainders.py) — Checks the two polynomial unit identities, coefficient signs, unit norms and support, quadratic discriminant support above the median, and height recovery on the signed charts. The analytic estimates have written proofs.
  - Both smooth denominators for 9+16=25, 3+125=128, 243+100=343, 49+28512=28561, 22+3=25. Polynomial factorizations for d=2,3 over the Eisenstein integers.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_median_power_remainders.py
```

</details>

**See also**

- [Can the height bound use only the large primes whose multiplicities are coprime to six?](support.md#median-height-from-primes-of-multiplicity-coprime-to-six)
- [How quickly must the median largest base prime grow using the signed power and both smooth supports?](support.md#triple-logarithmic-height-from-two-smooth-terms)
- [Can a power S-unit equation bound the height as the base primes vary?](support.md#height-from-a-power-s-unit-equation)

<a name="two-smooth-powers-with-prescribed-exclusive-depths"></a>

### Can both exclusive types occur at arbitrary prescribed primes after exact addition with two genuine smooth powers?

- **Setting** · Choose independent reduced labels r,s and any prime m≥5, disjoint nonempty finite sets S₂,S₃ of primes &gt;3 and an additional prime q₀&gt;3 outside both sets. The constructed difference has two actual smooth powers and a proposed third label m.

**Conclusion under these assumptions**

Infinitely many positive primitive sums with Q=3 and smooth terms (2^r)^k and (3^s)^k have positive difference N locally an m-th power at each prescribed prime, of depths 3m mod 6m in S₂ and 2m mod 6m in S₃. At q₀ its valuation is 6 mod 6m, so N fails to be a global m-th power. This includes m among the tested primes.

**Argument**

Start from the least common multiple of q(q−1) at the specified primes. Lift the depth independently at each odd prime by multiplying the index. A CRT unit multiplier makes the normalized unit part one modulo q² at every place, including q=m.

**Why it mattered in the search**

Exact addition and independently prescribed powers on both smooth terms permit both exclusive prime types and deep local roots at an arbitrary finite set. This illustrates the need for a third global condition and gives no upper bound on the common product elsewhere.

**What this argument left unresolved**

The other prime divisors of the actual difference are unrestricted. The control provides neither a bound on J nor a counterexample with all three genuine global powers.

**Possible sources in related files** · [S206](../sources/s151.md#s206) [S309](../sources/s301.md#s309) [S326](../sources/s301.md#s326) [S443](../sources/s376.md#s443) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626)

[Read the note](../../proofs/MedianPowerRemainders.md#an-additive-control-for-the-exclusive-primes) · [Computation (supporting steps)](../../scripts/verify_median_power_remainders.py) · [Source record (JSON)](../records/two-smooth-powers-with-prescribed-exclusive-depths.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MedianPowerRemainders.md](../../proofs/MedianPowerRemainders.md#an-additive-control-for-the-exclusive-primes) — Gives the construction and infinite indices, both independent smooth labels, primes equal to labels, a global failure certificate, and the optional non-m-th-power condition on the two smooth terms.
- **Computation · support** · [verify_median_power_remainders.py](../../scripts/verify_median_power_remainders.py) — Direct modular exponentiation at the final common index gives unit part 1 modulo q² at all three primes. At 5 its depth six excludes the eleventh power.
  - r=5, s=7, m=11, S₂={11}, S₃={7}, q₀=5. The CRT index and the exact depths 33,22,6 are printed by the replay.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_median_power_remainders.py
```

</details>

**See also**

- [Can the height bound use only the large primes whose multiplicities are coprime to six?](support.md#median-height-from-primes-of-multiplicity-coprime-to-six)
- [Can a subfield of the auxiliary radicals remove ramification at both exclusive types?](remainders.md#exclusive-inertia-in-the-two-remainder-fields)

<a name="even-target-bound-from-mixed-and-quartic-comparisons"></a>

### Which trace primes bound the exponent of the even term?

- **Setting** · Every primitive positive X+Y=H in three nonunit powers. Write e(T) for the least actual reduced label (4 or an odd prime) on T. Both height placements of the even term E, repeated labels, all supports and every height are included.
- **Setting** · P&#95;d(W) is the largest prime q with d∤v&#95;q(W), default 1. Use t(T) for the least odd prime divisor and τ(T) for the least prime divisor ≥5, default ∞.
- **Input** · The rational mixed and degree-two quartic comparisons have the stated odd-place, conductor, irreducibility and trace arguments. The dyadic calculation for odd targets requires replacement. [MixedOddTarget.md](../../proofs/MixedOddTarget.md)

**Conclusion under these assumptions**

For E=zʳ and a prime r≥5, let B be the minimum over the two companion orders (I,J) of max(5,t(E),P₄(I),P₂(J)), and C the minimum of max(5,τ(E),P₃(I),P₂(J)). Then r≤F(B) when B is finite and r≤R(C) when C is finite, with F of OddQuarticExponents (1) and R of MixedOddTarget (2). For r above the respective cutoff the mixed and two quartic dyadic j valuations are 6−k, 8−k and 16−2k for k=v₂(E). Each keeps projective inertia of order r at 2.

**Argument**

Choose the mixed sign of the square root. In the quartic formula the quadratic field splits at 2 or is rational, so compute both factor depths. Adjust the rational scalar on dyadic inertia without new odd ramification. Apply the finite flat test at r, absolute irreducibility and a weight-two comparison at the actual level omitting the chosen trace prime. Bound the nonzero trace norm by the same effective functions.

**Why it mattered in the search**

This permits the same two coefficient orderings for the even target as for the odd ones, at an actual eligible odd divisor. The known prime 2 stays in the level.

**What this argument left unresolved**

If E has no odd divisor these comparisons supply no trace bound. A divisor at 3 is usable for the quartic comparison alone. Neither the size of other divisors nor the two costs are bounded uniformly by this argument.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S316](../sources/s301.md#s316) [S500](../sources/s451.md#s500) [S571](../sources/s526.md#s571) [S685](../sources/s676.md#s685) [S698](../sources/s676.md#s698) [S700](../sources/s676.md#s700) [S764](../sources/s751.md#s764)

[Read the note](../../proofs/MedianTarget.md#the-even-target) · [Lean (supporting steps)](../../lean/MedianTarget.lean) · [Computation (supporting steps)](../../scripts/verify_median_target.py) · [Source record (JSON)](../records/even-target-bound-from-mixed-and-quartic-comparisons.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MedianTarget.md](../../proofs/MedianTarget.md#the-even-target) — The even target for each signed order, both distinct trace thresholds, dyadic splitting twists and adjustment, and the hypotheses for reusing both modular arguments including r on the target or an input.
- **Written argument · support** · [MedianTarget.md](../../proofs/MedianTarget.md#one-rational-comparison-at-a-time) — The rational adjustment at 2, level and characteristic checks, torsion and trace bounds, using the linked proofs for the characteristic and conductor outside 2.
- **Lean · support** · [MedianTarget.lean](../../lean/MedianTarget.lean) `Beal.MedianTarget.invariants; Beal.MedianTarget.norm_depths; Beal.MedianTarget.dyadic_poles` — Quartic c₄,c₆ identities, the two norm depths given their sum and minimum, and negativity and indivisibility of all three j valuations for labels r&gt;16 dividing k≥r. The conductor and modular proofs are written.
- **Computation · support** · [verify_median_target.py](../../scripts/verify_median_target.py) — 256 quartic cases check the invariants, discriminant, poles and deep splitting unit. The mixed cases check both sign classes and the pole. No exponents or Beal solutions are enumerated.
  - Dyadic depths k=17 through 24, all odd residues of u and of the deep factor unit modulo eight in both positions, and two signs for the mixed model at each depth.

Recorded checks from the repository root

```sh
lake env lean lean/MedianTarget.lean
python3 -B scripts/verify_median_target.py
```

</details>

**Uses**

- [Can the primes left after removing fourth powers bound exponents on both odd terms?](division.md#two-odd-term-exponents-from-the-fourth-power-free-part)

**Extends**

- [Can a cube and a square lower the cost of bounding an odd exponent?](quartic.md#odd-target-bound-from-a-cube-and-a-square)
- [Can the quartic label bound ignore large primes of depth two modulo four on the second companion?](quartic.md#odd-target-bound-from-one-quartic-coefficient)

<a name="finiteness-from-the-median-of-cube-and-fourth-power-remainders"></a>

### Can we prove finiteness without bounding the small target primes?

- **Setting** · Any primitive X+Y=H in three positive nonunit powers with independent reduced labels at any height. Write D=sf(XYH) and P&#95;d(W) for the largest prime whose multiplicity in W is indivisible by d, or 1 if absent.
- **Additional condition** · Fix any L≥5. All primes of D are ≤L and on at least two terms W, min(P₃(W),P₄(W))≤L. No bound on any least prime divisor above three is assumed.
- **Input** · For an odd non-fourth target with a prime divisor ≤L, a companion with P₄≤L and remaining squarefree support through L, the explicit quartic comparison bounds every prime label ≥5 on the target by F(L). The prime 3 is eligible for this comparison. [QuarticInertia.md](../../proofs/QuarticInertia.md#a-bound-using-only-one-set-of-depth-two-primes)

**Conclusion under these assumptions**

At each such L only finitely many primitive heights occur. On every sequence with H→∞, max(P(D),median m)→∞, where P is the largest prime divisor with P(1)=1 and m(W)=min(P₃(W),P₄(W)). In particular at bounded P(D), eventually for each cutoff at least two distinct terms each have primes above it detecting both indivisibilities. The pair may vary, and the two primes on a term may coincide.

**Argument**

Every term is a square outside L. A cube outside L therefore supplies index six. In the fourth, fourth, square case with no whole fourth power, one of the first two terms is odd and supplies a small odd trace prime. Its companion with P₄≤L gives an actual bounded odd label r on the target. Combine the indices to get 4r outside L, retaining 2r for the count. A whole fourth power has its own linked two-label proof. Apply Darmon–Granville to the signed triples (6,6,2), (6,4,2), (2r,4,2), with positive coprime coordinates.

**Why it mattered in the search**

This drops the bound on the median least prime divisor above three for qualitative finiteness. At fixed D it forces both kinds of primes to grow together on two terms, strengthening the earlier one-term consequence. It applies to all heights, including a hypothetical least one.

**What this argument left unresolved**

The finite list gives no effective maximum height. It may contain isolated equalities. When the two remainders grow together on two terms, or P(D) grows, finiteness does not follow from this cutoff. A computable bound on two labels from D alone is still open.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-04.md#finiteness-with-two-controlled-power-remainders) · [Related note](../../proofs/MedianTarget.md) · [Lean (supporting steps)](../../lean/RemainderMedian.lean) · [Source record (JSON)](../records/finiteness-from-the-median-of-cube-and-fourth-power-remainders.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [MedianTarget.md](../../proofs/MedianTarget.md#two-prime-medians) — Provides two bounded labels under the additional bound on the median least prime divisor above three.
- **Written argument · claim** · [RemainderMedian.md](../../proofs/RemainderMedian.md) — The two choices outside L and the whole-fourth case, including arbitrary unit coordinates and all placements. At most 3(12^π(L)+10^π(L)+(π(F(L))−2)6^π(L)) signed equations suffice, each of reciprocal sum at most 11/12. Properness gives qualitative finiteness and the simultaneous growth conclusion.
- **Lean · support** · [RemainderMedian.lean](../../lean/RemainderMedian.lean) `Beal.RemainderMedian.odd_trace; Beal.RemainderMedian.outside_indices; Beal.RemainderMedian.coefficient; Beal.RemainderMedian.reciprocal; Beal.RemainderMedian.proper; Beal.RemainderMedian.ratio` — An odd divisor of bounded size from a nontrivial remainder, upgrades to 6 and 4r, residual choices at 2r, cleared reciprocal inequality, coprimality and uniqueness of reduced roots. The modular and finiteness implications are written.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville, Theorem 2, p. 515. For each fixed signed equation with nonzero integer coefficients and reciprocal sum below one there are finitely many proper integer solutions.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=6>) — The properness convention on p. 518 allows a fixed bound on the common ideal of the first two roots. Here it is the unit ideal, and positive reduced coordinates give uniqueness at fixed ratio.

Recorded checks from the repository root

```sh
lake env lean lean/RemainderMedian.lean
```

</details>

**Uses**

- [If one term is a whole fourth power, does the squarefree part bound a second label?](remainders.md#two-bounded-labels-with-a-whole-fourth-power)
- [Can the quartic label bound ignore large primes of depth two modulo four on the second companion?](quartic.md#odd-target-bound-from-one-quartic-coefficient)

**See also**

- [Which two prime medians suffice to bound two actual labels?](remainders.md#median-label-from-two-prime-medians)
- [What must happen if any two exponents are large?](congruences.md#median-exponent-from-mixed-and-quartic-comparisons)
- [Can each term be a cube or fourth power outside fixed primes at infinitely many primitive heights?](support.md#finiteness-with-cubes-or-fourths-outside-fixed-primes)
- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)

<a name="median-label-from-two-prime-medians"></a>

### Which two prime medians suffice to bound two actual labels?

- **Setting** · Every primitive positive X+Y=H in three nonunit powers. Write e(T) for the least actual reduced label (4 or an odd prime) on T. Both height placements of the even term E, repeated labels, all supports and every height are included.
- **Setting** · P&#95;d(W) is the largest prime q with d∤v&#95;q(W), default 1. Use t(T) for the least odd prime divisor and τ(T) for the least prime divisor ≥5, default ∞.
- **Setting** · D=sf(XYH), P(D) its largest prime divisor with P(1)=1, m(W)=min(P₃(W),P₄(W)). Take medians over the three terms.
- **Input** · The gcd of multiplicities above 3 exists and is one or two, so at least two terms have a prime ≥5. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-common-exponent-outside-two-and-three)

**Conclusion under these assumptions**

Λ=max(5,P(D),median τ,median m) is finite, and median e≤F(Λ) with F in OddQuarticExponents (1). In particular at fixed D if the median label tends to infinity then max(median τ,median m) tends to infinity. If all three τ are bounded in that situation then min m tends to infinity.

**Argument**

Match each of two trace owners to a different term from the pair with small m, using the better of the cubic and quartic coefficient for that term. The other companion takes the square role at cost at most P(D). The two targets need not use different companions.

**Why it mattered in the search**

This gives an unconditional effective median label bound in parameters supplied by the equality. A bounded Λ implies qualitative finiteness of heights by bounded squarefree parts and two bounded labels.

**What this argument left unresolved**

The two medians of primes are not controlled here by D. Finiteness at bounded Λ supplies no effective height and does not exclude isolated equalities. With D varying, growth of P(D) is another possibility.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S151](../sources/s151.md#s151) [S164](../sources/s151.md#s164) [S184](../sources/s151.md#s184) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S316](../sources/s301.md#s316) [S332](../sources/s301.md#s332) [S442](../sources/s376.md#s442) [S465](../sources/s451.md#s465) [S484](../sources/s451.md#s484) [S500](../sources/s451.md#s500) [S539](../sources/s526.md#s539) [S595](../sources/s526.md#s595) [S613](../sources/s601.md#s613) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S803](../sources/s751.md#s803)

[Read the note](../../proofs/MedianTarget.md#two-prime-medians) · [Lean (supporting steps)](../../lean/MedianTarget.lean) · [Computation (supporting steps)](../../scripts/verify_median_target.py) · [Source record (JSON)](../records/median-label-from-two-prime-medians.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MedianTarget.md](../../proofs/MedianTarget.md#two-prime-medians) — Finiteness of the median trace parameter, the ordered cost inequality and both growth deductions for genuine inputs.
- **Lean · support** · [MedianTarget.lean](../../lean/MedianTarget.lean) `Beal.MedianTarget.median_cover` — From two trace owners, two eligible companions and the distinct-term implication, infer two bounded terms. The modular implication is a separate written proof.
- **Computation · support** · [verify_median_target.py](../../scripts/verify_median_target.py) — 540 pass the imposed per-target rules and the missing odd term's label test. Checks the median implications and location of 3 when both odd labels are large with median m≤L. These are logical tests without a realizability claim.
  - 8,192 tuples of large-label flags (at least two large), trace flags in &#91;5,L&#93;, four placements or absence of 3 and P₃,P₄ flags. The first term is even.

Recorded checks from the repository root

```sh
lake env lean lean/MedianTarget.lean
python3 -B scripts/verify_median_target.py
```

</details>

**Uses**

- [What must happen if any two exponents are large?](congruences.md#median-exponent-from-mixed-and-quartic-comparisons)
- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)

<a name="missing-trace-primes-with-one-controlled-remainder"></a>

### Can both companions miss all small odd primes in the square relaxation?

- **Setting** · Fix L≥5, any cutoff T≥L, d=4 or 6, and any distinct primes f,r,s&gt;F(T). Test local roots at all primes through T and at f,r,s.
- **Additional condition** · Keep positive nonunits, exact primitive addition I+V=U, sf(IUV)=2, a genuine fth power I, and two odd squares U,V. Relax the global higher powers on U,V to local roots at the tested places.

**Conclusion under these assumptions**

There are arbitrarily large such triples with I a fourth power outside 2 for d=4 or a cube outside 2 for d=6, failing the other divisibility test above T. Both companions avoid every tested prime, are local rth and sth powers there, and have maximal global exponent exactly two and m&gt;T.

**Argument**

Use the odd and even halves J=v^(df), K=2^(f−2)u^(df), with I=4JK and U,V=(J±K)². Make v close to one and u close to zero at all tested places. Two simple roots at distinct new primes allow exact depth one on J±K simultaneously by CRT.

**Why it mattered in the search**

This prevents forcing either bounded trace divisor from just the indicated local powers and the exact primitive addition. Both genuine companion powers are missing, so these triples are outside the Beal question.

**What this argument left unresolved**

No control here retains the two genuine global companion powers. Whether those simultaneous conditions force finiteness is open.

**Possible sources in related files** · [S009](../sources/s001.md#s009) [S498](../sources/s451.md#s498) [S499](../sources/s451.md#s499) [S769](../sources/s751.md#s769)

[Read the note](../../proofs/OneRemainder.md#a-control-for-missing-target-primes) · [Lean (supporting steps)](../../lean/OneRemainder.lean) · [Source record (JSON)](../records/missing-trace-primes-with-one-controlled-remainder.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OneRemainder.md](../../proofs/OneRemainder.md#a-control-for-missing-target-primes) — Arbitrary test cutoff and primes f,r,s, including the characteristics. Primitivity, exact depths, squarefree part, exponent on I and failure of both global higher powers.
- **Lean · support** · [OneRemainder.lean](../../lean/OneRemainder.lean) `Beal.OneRemainder.control` — The exact fth-power identity for 4JK. The general local and CRT arguments are written.

Recorded checks from the repository root

```sh
lake env lean lean/OneRemainder.lean
```

</details>

**See also**

- [Does one controlled cube or fourth power suffice for finiteness?](remainders.md#finiteness-from-one-cube-or-fourth-power-remainder)
- [Which simultaneous power conditions on a finite list of binary forms remain?](remainders.md#paired-binary-forms-for-one-controlled-remainder)

<a name="one-controlled-remainder-and-a-bounded-companion"></a>

### Does one bounded companion label suffice with one controlled remainder?

- **Setting** · All primitive positive X+Y=H in three nonunit powers with independently reduced labels. Let D=sf(XYH) and P&#95;d(W) be the largest prime whose multiplicity is indivisible by d, or 1 if absent.
- **Setting** · Let U,V be the other two terms and e the least label actually available on a term among 4 and odd primes. Use d=4 if P₄(I)≤L and d=6 otherwise.
- **Additional condition** · For fixed L≥5 all primes dividing D are ≤L. At least one term I satisfies min(P₃(I),P₄(I))≤L. Neither other term is assumed to supply a bounded prime divisor.
- **Input** · A companion target with a prime divisor in &#91;5,B&#93; admits a label ≤F(max(L,B)) by using I as the cubic or quartic input and the other companion as the square input. For d=4, 3 also works. This includes even targets. [MedianTarget.md](../../proofs/MedianTarget.md#the-even-target)

**Conclusion under these assumptions**

For each fixed B, only finitely many heights have min(e(U),e(V))≤B. The same conclusion holds if at least one of U,V has an odd prime divisor ≤B for d=4, or a prime divisor in &#91;5,B&#93; for d=6. Thus for H→∞ at fixed L both companion labels and both least eligible divisors tend to infinity, and min(m(U),m(V))→∞.

**Argument**

Dispose of a fourth power anywhere by the earlier two-label theorem. For bounded odd r on U, write U=A^r u^(2r) with A squarefree. On U,I,V use indices (2r,d,2), whose reciprocal sum is at most 11/12. For fixed d at most 3π(B)(d+2)^π(L) signed equations suffice for this projection. Coprime roots give properness.

**Why it mattered in the search**

Either companion suffices, with all sign and parity placements and no bound on the label of I. Along any sequence with H→∞, max(P(D),m(I),min(e(U),e(V)))→∞ for any choice of I. One can replace the last entry by the least prime above three on UV, counting absence as infinity.

**What this argument left unresolved**

No height algorithm or exclusion of single solutions follows. Both companion labels may still escape when they both lack a bounded eligible trace prime. Growth of P(D) or m(I) also escapes.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Read the note](../../proofs/OneRemainder.md#when-a-companion-supplies-a-bound) · [Lean (supporting steps)](../../lean/OneRemainder.lean) · [Source record (JSON)](../records/one-controlled-remainder-and-a-bounded-companion.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OneRemainder.md](../../proofs/OneRemainder.md) — The bounded-label projection, the divisor criterion using the preceding comparisons, and the sequence consequences. Finiteness uses Darmon–Granville and the earlier whole-fourth and median results.
- **Lean · support** · [OneRemainder.lean](../../lean/OneRemainder.lean) `Beal.OneRemainder.reciprocal` — Cleared reciprocal sum inequality for r≥3 and d≥4.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville, Theorem 2, p. 515. For each fixed signed equation with nonzero integer coefficients and reciprocal sum below one there are finitely many proper integer solutions.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=6>) — The properness convention on p. 518 allows a fixed bound on the common ideal of the first two roots. Here it is the unit ideal, and positive reduced coordinates give uniqueness at fixed ratio.

Recorded checks from the repository root

```sh
lake env lean lean/OneRemainder.lean
```

</details>

**Uses**

- [Can we prove finiteness without bounding the small target primes?](remainders.md#finiteness-from-the-median-of-cube-and-fourth-power-remainders)
- [If one term is a whole fourth power, does the squarefree part bound a second label?](remainders.md#two-bounded-labels-with-a-whole-fourth-power)
- [Which two prime medians suffice to bound two actual labels?](remainders.md#median-label-from-two-prime-medians)
- [Which trace primes bound the exponent of the even term?](remainders.md#even-target-bound-from-mixed-and-quartic-comparisons)

**See also**

- [Does one controlled cube or fourth power suffice for finiteness?](remainders.md#finiteness-from-one-cube-or-fourth-power-remainder)

<a name="paired-binary-forms-for-one-controlled-remainder"></a>

### Which simultaneous power conditions on a finite list of binary forms remain?

- **Setting** · All primitive positive X+Y=H in three nonunit powers with independently reduced labels. Let D=sf(XYH) and P&#95;d(W) be the largest prime whose multiplicity is indivisible by d, or 1 if absent.
- **Additional condition** · For fixed L≥5 all primes dividing D are ≤L. At least one term I satisfies min(P₃(I),P₄(I))≤L. Neither other term is assumed to supply a bounded prime divisor.
- **Additional condition** · After the finite branches, assume no whole fourth power, and least labels r,s on U,V both above F(L) of OddQuarticExponents (1). Here U,V are the terms off I with U chosen odd. Put d=4 if P₄(I)≤L and d=6 otherwise. Retain an arbitrary actual odd prime label f on I.
- **Input** · Every such companion misses primes through L above 3, and misses 3 as well for d=4. [MedianTarget.md](../../proofs/MedianTarget.md#the-even-target)

**Conclusion under these assumptions**

There is an effective list of at most 72(4^(2π(L)+1)+6^(2π(L)+1)) pairs of rational binary forms F₁,F₂ of common degree d and associated integral quadratics R. Subject to the recovery filters of OneRemainder, the remaining equalities are precisely U=A F₁², V=B F₂², I=C R^d on a single primitive pair of parameters satisfying (3). Here AB divides 2 for d=4 or 6 for d=6, C is dth-power-free through L, and A=B=1 with I a difference if I is even. Neither Fᵢ is a Klein form.

**Argument**

Use A x²−δB y²=σC z^d and separate the coprime rational factors when δAB=1. Otherwise I is odd. In Q(√(δAB)) track the ideal of Ax+√(δAB)y, including 2 and 3. Class groups have exponent dividing two. Clear the one possible nonprincipal ideal with a norm-two factor, and use units modulo dth powers. Recover the two traces, the norm, coprimality, and both directions of the integer tests.

**Why it mattered in the search**

The list covers every remaining height and sign placement, with no chosen auxiliary divisor or bound on the three labels. It reduces the open finiteness question to simultaneous whole powers of two degree-four or degree-six forms with a power condition on a quadratic value.

**What this argument left unresolved**

Finiteness of the parameter set under both varying global power conditions and the power on C R^d remains open. The transvectant test only excludes a direct Klein-form argument on an individual Fᵢ.

**Sources cited in the record** · [S009](../sources/s001.md#s009) [S498](../sources/s451.md#s498) [S499](../sources/s451.md#s499)

[Read the note](../../proofs/OneRemainder.md#a-finite-list-of-pairs-of-binary-forms) · [Lean (supporting steps)](../../lean/OneRemainder.lean) · [Computation (supporting steps)](../../scripts/verify_one_remainder.py) · [Source record (JSON)](../records/paired-binary-forms-for-one-controlled-remainder.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OneRemainder.md](../../proofs/OneRemainder.md) — Square classes at the two companions, all rational and quadratic factorizations, finite coefficient and basis choices, reconstruction, actual power tests and obstruction to applying the Klein condition to either individual form.
- **Lean · support** · [OneRemainder.lean](../../lean/OneRemainder.lean) `Beal.OneRemainder.odd_pair; Beal.OneRemainder.signed_norm; Beal.OneRemainder.conjugate_forms; Beal.OneRemainder.split_forms; Beal.OneRemainder.primitive_parameter` — Residues modulo 8, signed norm, conjugate and split reconstruction identities, and impossibility of the common prime power in the parameter argument. The ideal-theoretic transfer is written.
- **Computation · support** · [verify_one_remainder.py](../../scripts/verify_one_remainder.py) — Four split and twenty nonsplit signed allocations before filtering. Exact coefficient and denominator checks for the 22 nonsplit basis choices, extending to arbitrary integral generators by polarization. No bound or search on parameters or exponents.
  - Both d, every coprime pair A,B in (2), every signed height slot, both ideal bases at −6 and the ring basis elsewhere. For each quadratic basis use the two ring basis generators and their sum.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2021fa/LectureNotes14.pdf#page=7>) — Minkowski's bound for representatives of every ideal class, used in degree two with absolute discriminant at most 24.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2019fa/LectureNotes15.pdf#page=8>) — Dirichlet's unit theorem, giving rank zero or one in these fields.
- **Reference** · [annals.math.princeton.edu](<https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=8>) — Bennett–Dahmen, equations (5)–(8), fourth transvectant test for the individual quartic and sextic forms after an invertible linear change.

Recorded checks from the repository root

```sh
lake env lean lean/OneRemainder.lean
python3 -B scripts/verify_one_remainder.py
```

</details>

**Uses**

- [Does one bounded companion label suffice with one controlled remainder?](remainders.md#one-controlled-remainder-and-a-bounded-companion)
- [Which trace primes bound the exponent of the even term?](remainders.md#even-target-bound-from-mixed-and-quartic-comparisons)

**See also**

- [Does one controlled cube or fourth power suffice for finiteness?](remainders.md#finiteness-from-one-cube-or-fourth-power-remainder)

<a name="simultaneous-traces-for-one-controlled-remainder"></a>

### Can the two modular comparisons agree on the same parameters?

- **Setting** · Primitive positive X+Y=H in three nonunit powers with independent reduced labels. D=sf(XYH). P&#95;j(W) is the largest prime of multiplicity indivisible by j on W, or 1 if absent.
- **Setting** · The proposed exclusion concerns all candidate pairs at the allowed lowered levels, testing simultaneous local parameters at finitely many common good primes. It does not assume the pairs are already realized by global three-power equalities.
- **Additional condition** · Fix L≥5 covering all primes of D. A term I has min(P₃(I),P₄(I))≤L. Consider a hypothetical sequence with height tending to infinity in this branch.

**Statement refuted**

For the necessary conditions from such a sequence, every candidate pair of fixed lowered forms for the two companion targets can be excluded by a finite set of good primes testing both projective traces on the same local parameters of the paired forms.

**How the test fails**

Pass to a fixed pair and turn each good-prime congruence into exact equality by a norm bound. Test the two reductions at the common boundary where the controlled coordinate vanishes, keeping the target discriminants nonzero. Construct comparison forms from the boundary curves and approximate this point simultaneously at every prescribed finite set.

**Why it mattered in the search**

An exclusion covering all templates and both comparisons would preclude the remaining unbounded sequence at fixed L. A compatible reference pair would identify a limitation of this test alone.

**What this argument left unresolved**

The reference pairs are not asserted to come from actual Beal equalities. Global higher powers on both companions, the global residual matches for positive specializations, and finiteness with one controlled remainder remain open. Varying D and isolated equalities remain unrestricted.

**Possible sources in related files** · [S009](../sources/s001.md#s009) [S498](../sources/s451.md#s498) [S499](../sources/s451.md#s499) [S536](../sources/s526.md#s536) [S570](../sources/s526.md#s570) [S763](../sources/s751.md#s763) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-04.md#simultaneous-comparisons-on-the-paired-forms) · [Related note](../../proofs/OneRemainder.md) · [Source record (JSON)](../records/simultaneous-traces-for-one-controlled-remainder.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [OneRemainder.md](../../proofs/OneRemainder.md#a-finite-list-of-pairs-of-binary-forms) — Both targets must arise at the same coprime parameters. This does not prove the simultaneous trace exclusion.
- **Written argument · claim** · [JointRemainderTraces.md](../../proofs/JointRemainderTraces.md) — Refutation of the universal good-prime screen only. At D=2 and U=H=I+V, (M,N)=(1,0) gives smooth target curves at every common good prime in both degrees. The paired forms are admissible in weight, level and determinant. Every finite test set also admits exact positive primitive sums with the power on I and the other two powers locally, both companions of maximal global exponent two.

</details>

**See also**

- [Which simultaneous power conditions on a finite list of binary forms remain?](remainders.md#paired-binary-forms-for-one-controlled-remainder)
- [Does one bounded companion label suffice with one controlled remainder?](remainders.md#one-controlled-remainder-and-a-bounded-companion)
- [Can both companions miss all small odd primes in the square relaxation?](remainders.md#missing-trace-primes-with-one-controlled-remainder)
- [Does one controlled cube or fourth power suffice for finiteness?](remainders.md#finiteness-from-one-cube-or-fourth-power-remainder)
- [Can the removed trace and both cross traces pass at unbounded residual primes and two exact singleton levels?](squares.md#paired-trace-tests-at-moving-prime-levels)

<a name="odd-pair-detection-from-the-even-term"></a>

### Which small cube-free or squarefree parts of the even power force the two odd terms to detect the partner's exponent?

- **Setting** · Take any positive primitive equality in three nonunit powers with independent reduced labels 4 or odd primes. For each term let its multiplicity gcd concern only primes at least five, with empty gcd zero. Denote the unique even term by E.
- **Additional condition** · Either E has positive cube-free part in {1,2,3,4,9}, or neither odd term contains three and E has squarefree part in {1,2,3,5,6,10,11,13,17}.

**Conclusion under these assumptions**

At every height the gcd for the two odd terms is one or two, whether the even term is a summand or the sum.

**Argument**

The three-term gcd and the odd fourth-power witness bound the small factors of the pair gcd. A common prime at least five gives a primitive signed binomial equation with a cubic or quadratic right side. Retaining the full triadic depth avoids an exceptional case in the cubic theorem. The signed two-cube theorem handles the shared exponent three in the quadratic test.

**Why it mattered in the search**

This specifies the actual pair without requiring either odd term to be a square. Each odd term has a prime above three of multiplicity indivisible by the partner's reduced label.

**What this argument left unresolved**

The cube-free and squarefree conditions need not hold for an arbitrary even term. Detecting the partner's exponent at a prime does not itself contradict an equality.

**Sources cited in the record** · [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S645](../sources/s601.md#s645)

[Read the note](../../proofs/PairedMultiplicities.md#when-the-two-odd-terms-suffice) · [Source record (JSON)](../records/odd-pair-detection-from-the-even-term.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#when-the-two-odd-terms-suffice) — Both coefficient criteria, both placements, signs, nonunit and coprimality conditions, and exclusions of each applicable theorem's exceptions.
- **Reference** · [doi.org](<https://doi.org/10.1112/S0010437X04000983>) — Bennett–Vatsal–Yazdani, Theorem 1.5, applied with coefficient base 2 or 3. A positive triadic exponent on an odd term is at least three. The exceptional target 125 is odd.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>) — Bennett–Skinner, Theorem 1.1, for coprime signed odd nonunit roots and the displayed squarefree coefficients. The cited proof note links the exponent-seven qualification.
- **Reference** · [samirsiksek.github.io](<https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3>) — Chen–Siksek, Theorem 2 and Proposition 2.1(i), exclude two signed nonunit cubes with genuine even Beal-power target at every reduced target label.

</details>

**Uses**

- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)
- [Which primitive sums can have all fourth-power witnesses away from six on the even term?](division.md#fourth-power-witness-on-an-odd-term)

**Extends**

- [Can two terms already rule out every common exponent above two after removing 2 and 3?](squares.md#two-terms-detect-common-exponents-outside-two-and-three)

<a name="pair-detection-from-the-two-odd-squares"></a>

### Do the two coprime halves of the odd square roots force a pair of terms with multiplicity gcd at most two?

- **Setting** · In a positive primitive equality of three nonunit powers with independent reduced labels 4 or odd primes, let E be the even term, mᵢ the gcd of the valuations on term i at its primes at least five (empty gcd zero), and G the gcd of the three mᵢ.
- **Additional condition** · Take G=2, or take G=1 with both odd terms squares and either v₂(E) different from five or E prime to three.
- **Input** · G is one or two. At G=2 the actual signed equality forces both odd terms to be squares. [SquareProductDescent.md](../../proofs/SquareProductDescent.md)

**Conclusion under these assumptions**

In every such equality some pair has gcd one or two at every height. When G=2 that pair gcd is exactly two.

**Argument**

The actual odd square roots give two primitive signed sums on the same coprime halves. A prime shared by the multiplicities of E and an odd square transfers to one of the smaller sums. Apply the level-dividing-six obstruction at dyadic depth at least four, and Ribet or Fermat at depth three when the whole odd part transfers. A second factorization handles four on the smaller odd square at original depth five. The signed cubic and squarefree criteria cover the remaining low depths and triadic placements.

**Why it mattered in the search**

Eliminates simultaneous failure for all even total gcds and for the stated odd-square branch of total gcd one. The two possibly different primes lie on the actual terms and detect their partners' labels.

**What this argument left unresolved**

For G=1 with two odd squares the possible failure requires 2⁵∥E and 3|E. The even term must be a fifth power and the two odd terms must be whole (2t)th powers for some prime t at least seven. The question also remains when an odd term is nonsquare and both odd-pair criteria fail.

**Sources cited in the record** · [S484](../sources/s451.md#s484)

[Read the note](../../proofs/PairedMultiplicities.md#proof-for-the-two-values-of-the-total-gcd) · [Lean (supporting steps)](../../lean/PairedMultiplicities.lean) · [Source record (JSON)](../records/pair-detection-from-the-two-odd-squares.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#proof-for-the-two-values-of-the-total-gcd) — All heights for G=2, the stated G=1 placements, and the proof that at G=2 and dyadic depth five with three on an odd term, three divides the larger odd square. Neither smaller sum is assumed to be a Beal equality.
- **Written argument · support** · [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#what-the-two-halves-detect) — The signed smaller sums at depths at least four and at depth three, and the complete fourth-power contradiction for the smaller odd square at original depth five.
- **Lean · support** · [PairedMultiplicities.lean](../../lean/PairedMultiplicities.lean) `Beal.PairedMultiplicities.depth_five_halves` — The second factorization's final square obstruction for all residues modulo sixteen. The companion declarations depth&#95;five&#95;order and triadic&#95;owner check the opposite ordering modulo eight and the triadic placement, respectively.
- **Reference** · [math.berkeley.edu](<https://math.berkeley.edu/~ribet/Articles/acta.pdf#page=3>) — Ribet, Theorem 3, rules out the signed equal-exponent equation with coefficient eight and odd prime exponent at least five. The exponent-three case separately absorbs eight into a cube.

Recorded checks from the repository root

```sh
lean lean/PairedMultiplicities.lean
```

</details>

**Uses**

- [Which small cube-free or squarefree parts of the even power force the two odd terms to detect the partner's exponent?](remainders.md#odd-pair-detection-from-the-even-term)
- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)
- [Can a primitive Beal equality in three squares have minimum height?](squares.md#descent-from-a-primitive-equality-in-three-squares)

**Extends**

- [Can two terms already rule out every common exponent above two after removing 2 and 3?](squares.md#two-terms-detect-common-exponents-outside-two-and-three)

<a name="radical-when-all-three-pairs-fail"></a>

### How large can the radical be if all three pairs fail the multiplicity test outside two and three?

- **Setting** · Let X+Y=H be a primitive positive equality in three nonunit powers with independently varying exponents, each 4 or an odd prime. Set R=rad(XYH) and write m&#95;N for the gcd of the valuations at primes above three in N, with empty gcd zero.
- **Additional condition** · For every pair I,J among X,Y,H, assume gcd(m&#95;I,m&#95;J)&gt;2.
- **Input** · Under the pairwise failure hypothesis the three pair gcds are pairwise coprime and each stripped term is a power of the product of its two incident pair gcds. [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#the-remaining-global-equation)

**Conclusion under these assumptions**

At every height under these hypotheses, R&lt;6H^(1/5). Together with the published exclusion below 2^80 this forces H&gt;R^4 on this branch.

**Argument**

For the stripped powers of orders ab, ac, bc, bound each product of distinct prime divisors by the integer root. Bound the contribution of two and three by six and order the distinct integers a,b,c from smallest to largest.

**Why it mattered in the search**

An independently proved H≤R^4 restricted to this branch would therefore exclude all such equalities for arbitrary original exponents and base primes. Cases in which some pair has gcd at most two remain.

**What this argument left unresolved**

The power structure bounds R from above. An independent upper bound for H strong enough to contradict it remains open. This observation alone excludes no additional equality in this branch.

**Sources cited in the record** · [S211](../sources/s151.md#s211)

[Catalogue entry](../../research/catalogue/part-01.md#the-radical-when-all-three-pairs-fail) · [Related note](../../proofs/PairedMultiplicities.md) · [Source record (JSON)](../records/radical-when-all-three-pairs-fail.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [part-01.md](../../research/catalogue/part-01.md#the-radical-when-all-three-pairs-fail) — The argument uses all three powers after stripping 2 and 3. The sum of the three reciprocal orders is at most 1/5 for every pairwise coprime a,b,c≥3. Assuming H≤R^4 then forces H&lt;6^20&lt;2^80.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2410.21552#page=2>) — Sikora’s Section 2 reports the search excluding primitive Beal counterexamples below 2^80.

</details>

**Uses**

- [Can two terms already rule out every common exponent above two after removing 2 and 3?](squares.md#two-terms-detect-common-exponents-outside-two-and-three)

**See also**

- [Which unconditional height and radical restrictions apply to every primitive counterexample?](strategy.md#height-and-radical)

<a name="shared-exponent-on-two-whole-terms"></a>

### Must a shared exponent survive when the factors of 2 and 3 are restored?

- **Setting** · Choose any least-height primitive positive equality in three nonunit integer powers across all reduced signatures. For term i put mᵢ=gcd of its prime multiplicities above 3 and Mᵢ=gcd of all its prime multiplicities, using zero for an empty gcd.
- **Additional condition** · Assume gcd(mᵢ,mⱼ)&gt;2 on each of the three pairs. This selects the complementary case to the two-term test.
- **Input** · Failure of the two-term test requires total gcd one, three nonempty supports above 3, and pairwise coprime pair gcds greater than two. When both odd terms are squares, failure also requires that the even term have dyadic valuation five and be divisible by three. [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#the-remaining-global-equation)

**Proposed statement left undecided**

Every least-height equality satisfying the extra hypothesis has gcd(Mᵢ,Mⱼ)&gt;2 for some pair. Equivalently two whole terms admit a common reduced exponent, either 4 or an odd prime.

**What was tried**

Normalize both shares by the same W, reconstruct the common root from their reduced denominators, and retain the exact numerator power and original labels. Apply a signed square-target theorem and fixed-divisor finiteness. Test the residual comparison with everywhere locally primitive points and primitive global powers satisfying both full summand congruences.

**Why it mattered in the search**

This would give every least counterexample either primes on two terms detecting their partner’s label or a presentation with a repeated reduced exponent. In particular an equality having only presentations with three distinct labels would have two companion witnesses. Neither alternative alone excludes that equality.

**What this argument left unresolved**

For a split primitive rational point with the prescribed depths, numerator powers and all three genuine labels, it is still open whether a whole pair must share a reduced exponent. The congruence controls miss exact addition. At least one odd term must be nonsquare. No descent from a least counterexample is supplied here. The repeated-exponent and two-witness alternatives would each require another argument for Beal.

**Possible sources in related files** · [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S473](../sources/s451.md#s473) [S484](../sources/s451.md#s484) [S645](../sources/s601.md#s645) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-05.md#a-shared-exponent-on-two-whole-terms) · [Related note](../../proofs/PairedMultiplicities.md) · [Source record (JSON)](../records/shared-exponent-on-two-whole-terms.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-05.md](../../research/catalogue/part-05.md#a-shared-exponent-on-two-whole-terms) — If three is absent or lies on the even term, both odd terms retain their shared exponent. For separate owners the three gcd formulas follow from restoring the full valuations. The example 165,21,35 with depths 11,3 tests these formulas alone.
- **Written argument · support** · [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#the-remaining-global-equation) — A single rational scale cannot absorb a missing prime valuation in the three weighted powers. A primitive sum with two whole powers tests the local conditions at two and three while lacking the third global power.
- **Written argument · support** · [SharedWholeTerms.md](../../proofs/SharedWholeTerms.md#an-exclusion-at-every-height) — In the split placement c is odd, 3 does not divide m&#95;U, and even m&#95;V forces b to be a power of five. The previous illustrative multiplicity pattern has 3 dividing m&#95;U and is impossible for a genuine equality.
- **Written argument · support** · [SharedWholeTerms.md](../../proofs/SharedWholeTerms.md#the-two-roots-of-the-same-term) — A single reduced denominator root gives both roots of W. The rational a-th power of S^b/T^c encodes both numerator powers. The stated valuation checks restore every original label and extra multiplicity.
- **Written argument · support** · [SharedWholeTerms.md](../../proofs/SharedWholeTerms.md#two-fixed-divisors) — Two bounded reduced divisors on distinct pair gcds give only finitely many heights while all original labels vary. Darmon–Granville finiteness leaves isolated points and gives no effective maximum.
- **Written argument · support** · [SharedWholeTerms.md](../../proofs/SharedWholeTerms.md#what-simultaneous-congruences-allow) — For six independently chosen distinct primes above eleven, the same coefficients admit locally primitive solutions everywhere and globally primitive powers passing any prescribed modulus times an arbitrary power of both entire summands. The global powers have positive additive defect and all whole-pair gcds one.

</details>

**Uses**

- [Can two terms already rule out every common exponent above two after removing 2 and 3?](squares.md#two-terms-detect-common-exponents-outside-two-and-three)
- [Do the two coprime halves of the odd square roots force a pair of terms with multiplicity gcd at most two?](remainders.md#pair-detection-from-the-two-odd-squares)

**See also**

- [Does the inverse denominator alone bound the height when two terms share a power exponent?](gaps.md#common-powers-at-a-bounded-inverse-denominator)

<a name="finiteness-from-one-cube-or-fourth-power-remainder"></a>

### Does one controlled cube or fourth power suffice for finiteness?

- **Setting** · All primitive positive X+Y=H in three nonunit powers with independently reduced labels. Let D=sf(XYH) and P&#95;d(W) be the largest prime whose multiplicity is indivisible by d, or 1 if absent.
- **Additional condition** · For fixed L≥5 all primes dividing D are ≤L. At least one term I satisfies min(P₃(I),P₄(I))≤L. Neither other term is assumed to supply a bounded prime divisor.

**Unproved target**

For every such fixed L, are there only finitely many heights?

**Route considered**

Use the controlled term I as the first coefficient for each companion target. Project a bounded odd companion label r to (2r,d,2), with d=4 or 6 on I. In the remaining case retain both moving labels at once using a rational or quadratic factorization of the signed difference of the two companion square classes.

**Why it mattered in the search**

This would force both kinds of large multiplicity witnesses on all three terms along any sequence of heights tending to infinity at fixed D.

**What this argument left unresolved**

When both companion labels, their eligible trace primes and their two remainders grow, finiteness on the paired forms with all the global conditions (3) is open. The local controls do not settle it. There is no bound here when P(D) grows, and qualitative finiteness would leave isolated solutions.

**Possible sources in related files** · [S009](../sources/s001.md#s009) [S498](../sources/s451.md#s498) [S499](../sources/s451.md#s499) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-04.md#one-controlled-power-remainder) · [Related note](../../proofs/RemainderMedian.md) · [Source record (JSON)](../records/finiteness-from-one-cube-or-fourth-power-remainder.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [RemainderMedian.md](../../proofs/RemainderMedian.md#two-fourth-powers-outside-the-cutoff) — The previous proof supplies a bounded label with two fourth powers outside the cutoff. It does not assume only one controlled term.
- **Written argument · support** · [OneRemainder.md](../../proofs/OneRemainder.md) — Finiteness with either companion label bounded, including the trace-divisor implication and the whole-fourth case. Reduction of the complement to simultaneous power tests on paired binary forms of degrees four or six. The missing-prime controls have only one global power of exponent greater than two.

</details>

**See also**

- [Can we prove finiteness without bounding the small target primes?](remainders.md#finiteness-from-the-median-of-cube-and-fourth-power-remainders)
- [If one term is a whole fourth power, does the squarefree part bound a second label?](remainders.md#two-bounded-labels-with-a-whole-fourth-power)
- [What must happen if any two exponents are large?](congruences.md#median-exponent-from-mixed-and-quartic-comparisons)
- [Which two prime medians suffice to bound two actual labels?](remainders.md#median-label-from-two-prime-medians)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)

<a name="two-bounded-labels-with-a-whole-fourth-power"></a>

### If one term is a whole fourth power, does the squarefree part bound a second label?

- **Setting** · A primitive X+Y=H in three positive nonunit powers of independently varying exponents greater than two, at any height. Put D=sf(XYH), P(1)=1 and L=max(5,P(D)), where P takes the largest prime divisor.
- **Additional condition** · One whole term is a fourth power, irrespective of its chosen presentation. No bound is imposed on the primes of even multiplicity, the companion exponents or the median of the cube and fourth-power remainders.
- **Input** · An odd nonsquare term with a whole fourth power on a companion has the one-coefficient quartic comparison available with its own odd divisor of odd depth and squarefree support of the remaining companion through L. [QuarticInertia.md](../../proofs/QuarticInertia.md#a-bound-using-only-one-set-of-depth-two-primes)
- **Input** · With a fourth power and a second square on different terms, the two are odd and on opposite sides, and the remaining term is an even cube. [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md)

**Conclusion under these assumptions**

A term distinct from the fourth power admits an actual odd prime label r≤F(L), using the explicit quartic function F of OddQuarticExponents (1). Thus the median least label is ≤F(L). With P(D) bounded and any whole fourth power present, only finitely many primitive heights occur.

**Argument**

Choose an odd term different from the fourth power. If nonsquare, it supplies an odd divisor of D and the fourth power goes first in the quartic comparison. If square, use the actual third term’s forced cube. Extract the bounded odd label over its square class and use signed indices (2r,4,2).

**Why it mattered in the search**

This gives a computable two-label bound from D on an all-height subfamily of the fixed-squarefree-part question. On any sequence at bounded P(D) whose heights tend to infinity, eventually no whole fourth power occurs.

**What this argument left unresolved**

Neither the bounded-label theorem nor the finite-equation reduction gives an effective height. The no-fourth case of the unrestricted two-label problem and the exclusion of isolated points remain open.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Read the note](../../proofs/RemainderMedian.md#a-whole-fourth-power-gives-two-bounded-labels) · [Lean (supporting steps)](../../lean/RemainderMedian.lean) · [Source record (JSON)](../records/two-bounded-labels-with-a-whole-fourth-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RemainderMedian.md](../../proofs/RemainderMedian.md) — The whole fourth power gives label 4, the odd term supplies either its own bounded label or a forced cube on the other term. The fixed-equation proof includes this case without any assumption on the other remainders.
- **Lean · support** · [RemainderMedian.lean](../../lean/RemainderMedian.lean) `Beal.RemainderMedian.odd_trace; Beal.RemainderMedian.coefficient; Beal.RemainderMedian.reciprocal; Beal.RemainderMedian.proper; Beal.RemainderMedian.ratio` — Apply odd&#95;trace at degree two. The remaining sublemmas check the coefficient depth, reciprocal margin, coprimality of coordinates and uniqueness at a fixed reduced ratio.
- **Written argument · support** · [OddQuarticExponents.md](../../proofs/OddQuarticExponents.md#exponents-on-both-odd-terms-from-the-fourth-power-free-part) — Explicit computable threshold used by the one-coefficient comparison.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville, Theorem 2, p. 515. For each fixed signed equation with nonzero integer coefficients and reciprocal sum below one there are finitely many proper integer solutions.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=6>) — The properness convention on p. 518 allows a fixed bound on the common ideal of the first two roots. Here it is the unit ideal, and positive reduced coordinates give uniqueness at fixed ratio.

Recorded checks from the repository root

```sh
lake env lean lean/RemainderMedian.lean
```

</details>

**Uses**

- [Can the quartic label bound ignore large primes of depth two modulo four on the second companion?](quartic.md#odd-target-bound-from-one-quartic-coefficient)
- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Can two whole terms of a primitive three-power equality be fourth powers at any height?](support.md#at-most-one-whole-fourth-power)

<a name="an-odd-prime-bounds-the-smaller-summand-exponent"></a>

### Does an odd divisor of the smaller summand bound its exponent at fixed gap squarefree part?

- **Setting** · Let X&gt;Y&gt;1 be positive coprime integers, H=X+Y, g=X−Y and N=sf(XYHg). The smaller summand is a true power Y=w^s with w&gt;1 and s=4 or an odd prime. Heights, prime supports and even placements are unrestricted.
- **Setting** · For the height consequence all three terms have their original independent nonunit powers, with no Mordell–Weil rank restriction.
- **Additional condition** · Take an actual odd prime q dividing Y. If sf(Y) has an odd prime divisor, it is an available q dividing N. Taking q from a bounded set is an extra restriction in the remaining allocations.
- **Input** · One bounded actual label at fixed N gives finitely many primitive heights on the gap curve. [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#finiteness-from-one-bounded-label)

**Conclusion under these assumptions**

For each N there exist M₀(N) and a computable d(N)≥1 such that every odd q|Y gives s≤max(M₀(N),(1+√q)^(2d(N))). For given (N,q) the cutoff is computable if each relevant split ratio field is rational, real quadratic, or quartic without √5. This holds in particular for even Y (2 splits in K), for 5∤N, or for q nonsplit in Q(√5), including q=3,5. At fixed N the three-power heights with Y divisible by an odd prime from a fixed finite set are finite.

**Argument**

Divide the signed roots by √X and use K=Q(√(gX),√(HX)), which is at most biquadratic and split at q by Hensel. Two ideal representative systems with disjoint rational supports preserve that place and bound the levels independently of q. Use the odd-prime depths from the actual power to obtain a weight-two Hilbert comparison, then take the nonzero norm of its removed-prime trace difference.

**Why it mattered in the search**

This bounds the actual exponent and gives all-rank height finiteness on every allocation with an odd prime in sf(Y). Any unbounded sequence at fixed N eventually has sf(Y)=1 or 2 and least odd divisor of Y tending to infinity. The pure dyadic case is already finite.

**What this argument left unresolved**

For general biquadratic fields containing √5, the exceptional-j pole bound from Faltings is ineffective here. Even in the effective exponent ranges, the fixed-denominator proof of finite heights is ineffective. Odd prime factors of a smaller summand of squarefree part one or two can leave every bounded set as far as the comparison shows. Varying N and isolated equalities remain.

**Sources cited in the record** · [S057](../sources/s001.md#s057) [S141](../sources/s076.md#s141) [S301](../sources/s301.md#s301)

[Catalogue entry](../../research/catalogue/part-03.md#the-smaller-summands-exponent-from-three-square-roots) · [Related note](../../proofs/SmallerSummandRoots.md) · [Lean (supporting steps)](../../lean/SmallerSummandRoots.lean) · [Computation (supporting steps)](../../scripts/verify_smaller_summand_roots.gp) · [Source record (JSON)](../records/an-odd-prime-bounds-the-smaller-summand-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SmallerSummandRoots.md](../../proofs/SmallerSummandRoots.md) — Proves the exponent inequality over the normalized ratio fields for every odd divisor of Y. Covers ideal normalization avoiding the chosen prime, level lowering at all residue characteristics, nonzero trace norm, effectivity cases and the fixed-label height implication.
- **Lean · support** · [SmallerSummandRoots.lean](../../lean/SmallerSummandRoots.lean) `Beal.SmallerSummandRoots.three_products, Beal.SmallerSummandRoots.cyclic_invariant` — Proves the paired products and the cyclic c₄ identities over any commutative ring. The valuations, modularity and level lowering are proved in the note.
- **Computation · support** · [verify_smaller_summand_roots.gp](../../scripts/verify_smaller_summand_roots.gp) — PARI 2.15.4 verifies complete splitting and, at each of the four places over 3 in each control, three mixed choices with unit c₄ and v(j)=−14. The controls retain exact addition and both summand powers.
  - X,Y equal to (17^5,6^7), (2^12,3^7), (5^5,3^7), all four choices of signs up to common sign, and every place of the ratio field above 2 and 3. Each H has a divisor of valuation one.
- **Reference** · [doi.org](<https://doi.org/10.1112/blms.13135>) — Nowroozi–Siksek, Theorems 7–9, Remark 7(b), §§4–5 and 7. Gives the modular inputs, conductor exponent and trace bounds, and their effectivity dependencies. The place and depth for these sums are proved separately.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1310.7088>) — Freitas–Le Hung–Siksek, Theorems 1 and 5 and §7. Gives real quadratic modularity and finiteness of the exceptional j-invariants at fixed totally real field.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2103.13975>) — Box proves modularity of every elliptic curve over a totally real quartic field without √5.

Recorded checks from the repository root

```sh
lake env lean lean/SmallerSummandRoots.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_smaller_summand_roots.gp")'
```

</details>

**Uses**

- [Does one bounded label give finitely many primitive heights at a fixed gap square class?](gaps.md#one-bounded-label-gives-finite-heights-on-the-summand-gap-curve)

**Extends**

- [Can the three square roots bound the smaller summand’s exponent at fixed N?](gaps.md#the-smaller-summand-exponent-from-three-square-roots)

**See also**

- [Does bounded prime support in one of the six conic charts bound the height at fixed squarefree product?](covers.md#height-from-one-conic-denominator-at-fixed-squarefree-product)

<a name="dyadic-conductor-of-the-three-root-differences"></a>

### Can the prime two be removed at large exponent on a signed three-root Frey curve?

- **Setting** · Let X&gt;Y&gt;1 be positive coprime integers, H=X+Y, g=X−Y and N=sf(XYHg). The smaller summand is a true power Y=w^s with w&gt;1 and s=4 or an odd prime. Heights, prime supports and even placements are unrestricted.
- **Setting** · Use the Frey curve on cyclic differences of the signed roots of g,X,H, up to common scaling. Use valuations normalized by v₂(2)=1. Each of the four sign choices up to common sign is allowed.
- **Additional condition** · The residual-conductor conclusion assumes that the genuine exponent s is prime and at least seven. The valuation formulas also cover 3, 4 and 5.

**Conclusion under these assumptions**

For even Y, k=v₂(Y), the four j-valuations are 6, 12−2k twice, and 10−2k. For odd Y every valuation is 7. At prime s≥7 each pole gives residual inertia of order divisible by s and potentially good reduction retains its finite inertia. No choice loses a bad dyadic place from the support of the residual conductor.

**Argument**

Compute the two valuations in each root sum/difference pair from their product and their sum or difference. Enumerate the close pairs at 2 using transitivity. Compute j from the two minimal valuations and the third, then apply the Tate parameter or finite-inertia criterion.

**Why it mattered in the search**

This closes the attempted replacement of a bounded odd divisor by 2 for these curves. It does not exclude the underlying equality, at any even placement.

**What this argument left unresolved**

These local calculations do not decide whether individual comparison forms can be excluded by another property. When all odd divisors of Y grow, there is no bounded removed multiplicative place furnished by this computation.

**Sources cited in the record** · [S137](../sources/s076.md#s137)

[Catalogue entry](../../research/catalogue/part-03.md#the-smaller-summands-exponent-from-three-square-roots) · [Related note](../../proofs/SmallerSummandRoots.md) · [Lean (supporting steps)](../../lean/SmallerSummandRoots.lean) · [Computation (supporting steps)](../../scripts/verify_smaller_summand_roots.gp) · [Source record (JSON)](../records/dyadic-conductor-of-the-three-root-differences.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SmallerSummandRoots.md](../../proofs/SmallerSummandRoots.md#all-signs-at-two) — Classifies all sign choices for either parity, computes the exact j-valuations and uses the potentially multiplicative and potentially good inertia criteria at large s.
- **Lean · support** · [SmallerSummandRoots.lean](../../lean/SmallerSummandRoots.lean) `Beal.SmallerSummandRoots.cyclic_invariant, Beal.SmallerSummandRoots.even_depths` — Checks the cyclic coefficient and the three dyadic valuation arithmetic identities. Completeness of signs and the inertia assertions have written proofs.
- **Computation · support** · [verify_smaller_summand_roots.gp](../../scripts/verify_smaller_summand_roots.gp) — PARI 2.15.4 checks j for all 24 sign/place combinations above 2. The even smaller summand gives the normalized depths 6,−2,−2,−4 for k=7. Both odd smaller summands give 7 for every sign and place. Neither companion pair supplies a third whole power in these checks.
  - X,Y equal to (17^5,6^7), (2^12,3^7), (5^5,3^7), all four choices of signs up to common sign, and every place of the ratio field above 2 and 3. Each H has a divisor of valuation one.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1307.3162#page=10>) — Freitas–Siksek, Lemma 3.4. At a place away from s, s≥5 divides the residual inertia order precisely for a pole of j whose order is indivisible by s.

Recorded checks from the repository root

```sh
lake env lean lean/SmallerSummandRoots.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_smaller_summand_roots.gp")'
```

</details>

**Extends**

- [Can the three square roots bound the smaller summand’s exponent at fixed N?](gaps.md#the-smaller-summand-exponent-from-three-square-roots)

**See also**

- [Does an odd divisor of the smaller summand bound its exponent at fixed gap squarefree part?](remainders.md#an-odd-prime-bounds-the-smaller-summand-exponent)

<a name="the-trace-at-three-for-square-or-twice-square-smaller-summands"></a>

### Can the trace at 3 rule out the remaining modular comparisons at fixed N?

- **Setting** · Take an arbitrary primitive equality X+Y=H with X&gt;Y and three nonunit whole powers, including a possible one of least height. Set g=X−Y, N=sf(XYHg) and Y=w^s, with each label independently 4 or an odd prime. Fix N and allow all ranks, placements, supports and heights.
- **Setting** · In this branch the positive square roots of g,X,H generate a totally real multiquadratic field L from a finite list at fixed N. Every odd valuation of Y is even. The three radicands give all residues modulo 3. Use the four relative sign choices of the roots, with the middle root positive.
- **Input** · At fixed N the three-power heights with an odd factor in sf(Y) or with 3 dividing Y form a finite set. Thus the remaining finiteness test may take sf(Y)=1 or 2 and 3∤Y. These are case restrictions for the new test. An isolated equality could also lie in a finite branch. [SmallerSummandRoots.md](../../proofs/SmallerSummandRoots.md#consequence-for-heights)

**Unproved target**

At fixed N, can the local data at 2 and 3 of the four Frey cubics on the signed roots exclude every comparison for sufficiently large s, or which comparisons remain? Determine the exact traces at 3 and their force on rational base changes, twists and Hilbert forms over L.

**Route considered**

Keep the unscaled signed cubic, remove its common odd valuation and recover the primitive ratio from j to apply Hilbert modularity and level lowering. Use the signed F9 reduction, inertia at all dyadic places and a common potential good model of the curve and its explicit comparison twist.

**Why it mattered in the search**

A uniform exclusion of the comparisons would bound s and yield finitely many heights at each N by fixed-power denominator finiteness. The local calculation excludes classes of targets. The actual point supplies a non-CM modular candidate surviving both local tests on a full placement.

**What this argument left unresolved**

For any genuine input with 6|X and v₂(X)≥8 each sign admits a dyadic-level modular twist with the same local torsion at 2 and 3. Its global residual congruence is undecided. In general rational eigensystems native to L remain; even Y supplies elliptic realizations at mixed dyadic places. The independent companion powers have not eliminated all such targets or given fixed-N height finiteness throughout. Fixed-N finiteness would still allow isolated points and varying N.

**Sources cited in the record** · [S209](../sources/s151.md#s209) [S452](../sources/s451.md#s452)

[Catalogue entry](../../research/catalogue/part-03.md#the-trace-at-three-on-the-remaining-smaller-summands) · [Related note](../../proofs/SmallerSummandRoots.md) · [Computation (supporting steps)](../../scripts/verify_square_summand_three.gp) · [Source record (JSON)](../records/the-trace-at-three-for-square-or-twice-square-smaller-summands.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [SmallerSummandRoots.md](../../proofs/SmallerSummandRoots.md#a-split-prime-and-a-normalized-frey-curve) — Gives the three cyclic difference valuations before and after common normalization and computes the Frey invariants. The fixed-odd-prime proof uses a prime on Y and a normalized twist.
- **Written argument · support** · [SmallerSummandRoots.md](../../proofs/SmallerSummandRoots.md#all-signs-at-two) — Gives the valuations of j for all four choices over the ratio field for either parity of Y. Inertia must be checked after any change of field or twist used by the new comparison.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2312.08997#page=5>) — States the weight-two Hilbert level-lowering and irreducibility results for modular elliptic curves over the relevant fields. Their hypotheses must hold for the specific unscaled curves.
- **Reference** · [jvoight.github.io](<https://jvoight.github.io/articles/hmf-crm-bcn-053024.pdf#page=1>) — Dembélé–Voight describe computing Hilbert cusp forms over a fixed totally real field and at a fixed level. Matching a form at finitely many primes alone does not prove an equality.
- **Written argument · support** · [SquareSummandThree.md](../../proofs/SquareSummandThree.md) — Establishes dyadic lowering, rational eigenvalues and trace +2, gives the elliptic exclusions and constructs a pointwise match of the entire local torsion on the stated placement. The written theorems are in separate linked records.
- **Computation · support** · [verify_square_summand_three.gp](../../scripts/verify_square_summand_three.gp) — Exact arithmetic verifies the displayed reductions and control inputs. The height in each integer control lacks a third whole power.
  - All 24 marked reductions in F9, flex depths, two odd-Y integer controls, a moving-label CRT instance and an even-Y dyadic control.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_square_summand_three.gp")'
```

</details>

**Uses**

- [Does an odd divisor of the smaller summand bound its exponent at fixed gap squarefree part?](remainders.md#an-odd-prime-bounds-the-smaller-summand-exponent)

**Extends**

- [Can the three square roots bound the smaller summand’s exponent at fixed N?](gaps.md#the-smaller-summand-exponent-from-three-square-roots)

**See also**

- [Can the prime two be removed at large exponent on a signed three-root Frey curve?](remainders.md#dyadic-conductor-of-the-three-root-differences)
- [Does one bounded label give finitely many primitive heights at a fixed gap square class?](gaps.md#one-bounded-label-gives-finite-heights-on-the-summand-gap-curve)
- [Do bounded prime exceptions force a comparison with finitely many rational elliptic curves?](division.md#fixed-rational-curves-for-a-common-prime-exponent)
- [What are the lowered levels and the signed trace at three over the raw root fields?](squares.md#dyadic-level-and-marked-trace-at-three)
- [Which elliptic targets can realize the marked trace and the dyadic inertia?](squares.md#elliptic-targets-for-the-marked-trace-at-three)
- [Can the actual roots supply a non-CM target matching at two and three for every sign?](squares.md#a-matching-twist-for-the-even-larger-summand)
