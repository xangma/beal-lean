# Frey curves and modular comparisons

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

The idea is to attach an elliptic curve to a hypothetical equality and compare its reductions with those of reference curves. Check where modularity, a fixed exponent or a local hypothesis enters the argument.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Can the cube-free and square-free remainders of the odd terms stay supported on a fixed set?](#finiteness-with-fixed-primes-in-the-cube-free-and-squarefree-parts) · proved
- [Which mutual Fermat quotients vanish when both edge labels on one whole term have singleton witnesses?](#mutual-congruences-for-two-singleton-edge-labels) · proved
- [When must a prime away from the largest reduced exponent survive level lowering?](#odd-witness-away-from-exponent) · proved
- [If every pair test fails, does a term prime to six have a prime exponent with a different witness prime?](#retained-companion-prime-when-all-three-pair-tests-fail) · inconclusive
- [Can all eligible exponents fail the prime-divisor test at once?](#simultaneous-singleton-witnesses) · proved
- [What would a residual comparison with the complex conjugate require at a distinguishing place?](#conjugate-residual-comparisons-on-the-direct-companion-chart) · proved
- [Can the direct companion curve be isogenous to a curve over a totally real field?](#real-isogeny-descent-for-the-direct-companion-curve) · proved
- [Which prime divisors can disappear from the rational comparison at a large common exponent?](#omitted-primes-in-a-bounded-conductor-frey-comparison) · proved
- [Can rational two-dimensional comparisons account for the plus representation at varying outside exponents?](#conductor-tests-for-varying-exponents) · proved
- [What are the two full products of the marked parameters on all prime-degree quotients?](#full-products-of-the-marked-isogeny-parameters) · proved
- [What rank is forced by an actual bad prime on the marked cyclic quotient pairs?](#independence-of-the-marked-frey-isogeny-pairs) · proved
- [What height comparison follows from the largest minimal discriminant of the three rational degree-two quotients of the normalized classical Frey curve?](#largest-discriminant-of-the-three-frey-quotients) · proved
- [Do the three powers restrict congruences at the Frey curve’s own level?](#full-level-frey-congruence-primes) · inconclusive
- [Can two primitive powers give a congruence prime outside the bad data at the exact Frey level?](#level-129-frey-congruence-index) · proved
- [What must a full-level congruence prime divide where the two multiplicative signs differ?](#opposite-signs-at-full-frey-level) · proved
- [Which effective even-exponent bounds follow from the available modularity tests?](#a-bound-for-the-exponent-on-the-even-base) · proved
- [What can a single outside cube force at large even-term exponent?](#a-bound-on-the-even-exponent-with-an-outside-cube) · proved
- [When do crossed divisibilities bound the even exponent effectively?](#a-bound-when-the-outside-primes-divide-opposite-bases) · proved
- [Can the two trivial-solution CM comparison forms survive the place above 2?](#the-two-boundary-forms-at-the-even-prime) · proved
- [Can local inertia at the middle exponent distinguish the two boundary CM forms?](#two-cm-forms-at-the-middle-exponent) · proved
- [Which sign conditions must two lowered forms satisfy on the same Frey curve?](#what-the-two-modular-comparisons-exclude) · proved
- [What does the level-135 branch force on the quintic base?](#level-135-quintic-base-restrictions) · proved
- [Do the prime exponents force a common divisor of the Frey modular degree?](#exponent-labels-in-one-modular-degree) · proved
- [Can a minimal-level target have bounded trace degree as the even exponent grows?](#finiteness-when-one-lowered-form-has-bounded-trace-degree) · proved
- [What limits the precision of a congruence to a single lower-level eigenform?](#precision-of-a-single-lowered-eigenform) · proved
- [Which product of the odd-prime multiplicities of a primitive sum divides its classical modular degree?](#prime-to-six-valuation-product-in-the-modular-degree) · proved
- [Which primitive triples can a chain of rational 2-isogenies reach?](#primitive-triples-reached-by-rational-2-isogenies) · proved
- [What descent is possible in the entire rational isogeny class of a Frey curve?](#the-complete-test-for-rational-isogeny-descent) · proved
- [How much of the even prime exponent must divide the optimal modular degree?](#the-even-exponent-in-the-classical-modular-degree) · proved
- [How do rational halves of the marked point determine the Frey mod-3 action?](#the-four-halves-determine-the-frey-mod-3-image) · proved
- [When does minimality rule out a rational 3-isogeny?](#when-a-rational-3-isogeny-forces-descent) · proved
- [Can a pure power of two bound the even exponent for every fixed outside pair?](#pure-power-of-two-middle-base) · proved
- [Can a single exceptional prime in an outside base force a contradiction at all heights?](#one-exceptional-prime-in-the-first-base) · proved
- [Can the even exponent be bounded when all three exponents divide the even base?](#a-height-bound-when-all-three-exponents-divide-the-even-base) · proved
- [Can the explicit superelliptic height bound contradict the cubic growth of the even base?](#even-base-superelliptic-height-comparison) · proved
- [How often can the full plus factor admit an elliptic quotient?](#finiteness-when-the-frey-variety-has-an-elliptic-quotient) · proved
- [Can a large exponent divide the base of its own cubic target?](#bounded-exponent-dividing-the-cubic-target) · proved
- [Can the prime 2 bound the exponent on the even term?](#pairing-at-two-for-the-even-target) · inconclusive
- [Can an entire lowered newspace be eliminated without prescribing the second outside base?](#exclusions-from-entire-spaces-of-modular-forms) · proved

## Statements and arguments

<a name="finiteness-with-fixed-primes-in-the-cube-free-and-squarefree-parts"></a>

### Can the cube-free and square-free remainders of the odd terms stay supported on a fixed set?

- **Setting** · Fix distinct odd-term primes d,e≥7 and a finite prime set S. Let the even term B^p have odd prime exponent and B&gt;1.
- **Additional condition** · Assign one odd term to a cube and the other to a square and require both remainders supported on S in at least one ordering.
- **Input** · For sufficiently large p every prescribed prime eventually divides the even base. [OutsidePowerPrimes.md](../../proofs/OutsidePowerPrimes.md#arbitrary-multiplicities-in-the-even-base)

**Conclusion under these assumptions**

Only finitely many primitive signed equalities satisfy this condition across all p, with arbitrary multiplicities in the bases.

**Argument**

Use eventual divisibility of B by the fixed auxiliary primes and the resulting square-plus-cube comparison. Apply fixed-signature finiteness in the bounded range.

**Why it mattered in the search**

This forces a prime outside each prescribed S in the remainders of a sufficiently large-exponent equality for that outside pair.

**What this argument left unresolved**

The cutoff is ineffective and the remainders of an arbitrary equality are not supported on a prescribed set.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S043](../sources/s001.md#s043) [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S146](../sources/s076.md#s146) [S157](../sources/s151.md#s157) [S249](../sources/s226.md#s249) [S282](../sources/s226.md#s282) [S455](../sources/s451.md#s455) [S477](../sources/s451.md#s477) [S530](../sources/s526.md#s530) [S539](../sources/s526.md#s539) [S566](../sources/s526.md#s566) [S686](../sources/s676.md#s686) [S689](../sources/s676.md#s689) [S694](../sources/s676.md#s694) [S733](../sources/s676.md#s733) [S764](../sources/s751.md#s764) [S769](../sources/s751.md#s769) [S771](../sources/s751.md#s771) [S789](../sources/s751.md#s789) [S798](../sources/s751.md#s798) [S825](../sources/s751.md#s825) [S830](../sources/s826.md#s830) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-08.md#finiteness-with-fixed-primes-in-the-cube-free-and-squarefree-parts) · [Related note](../../proofs/AdaptedFrey.md) · [Source record (JSON)](../records/finiteness-with-fixed-primes-in-the-cube-free-and-squarefree-parts.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [AdaptedFrey.md](../../proofs/AdaptedFrey.md#fixed-support-for-the-cube-free-and-squarefree-parts) — Only finitely many primitive signed equalities satisfy this condition across all p, with arbitrary multiplicities in the bases.

</details>

<a name="mutual-congruences-for-two-singleton-edge-labels"></a>

### Which mutual Fermat quotients vanish when both edge labels on one whole term have singleton witnesses?

- **Setting** · Take a primitive positive equality in three nonunit powers at any height and any reduced signature. Write W for a term prime to six, U for the even term, V for the other odd term.
- **Additional condition** · All outside-six pair gcds exceed two. Choose primes p,q,r≥5 on WU,WV,UV respectively. Assume the sets of all odd primes of multiplicity indivisible by p and q are {p} and {q}.
- **Input** · These distinct edge labels make W a (pq)-th power, put p on V and q on U and force the pqr multiplicities off 6pq. Both p and q divide v₃(XYH). [part-05.md](../../research/catalogue/part-05.md#two-whole-prime-exponents-on-a-term-prime-to-six)

**Conclusion under these assumptions**

Under these joint failures, 2^(p−1) and q^(p−1) equal 1 modulo p², and p^(q−1) equals 1 modulo q², with no condition p|v₂(U). If 3 does not divide V and failure holds for every eligible W, exchanging W,V gives the analogous restrictions for r,q.

**Argument**

The odd-located singleton gives the base-two condition. At q the signed q-th roots meet the special cyclotomic ideal hypothesis, and p divides a root. Reduce the actual cofactor qY^(pqr) modulo the p² dividing that root to obtain the reverse congruence.

**Why it mattered in the search**

If any necessary congruence fails, a different odd witness is available on one of the corresponding genuine designations. This restricts the parked all-pair-failure question without locating a divisor on its designated base.

**What this argument left unresolved**

No universal exclusion of the simultaneous exceptional congruences and signed equality is established. The retained-witness question is parked.

**Sources cited in the record** · [S818](../sources/s751.md#s818)

[Read the note](../../proofs/DiagonalFreyPrime.md#reciprocity-between-two-singleton-labels-on-one-term) · [Lean (supporting steps)](../../lean/WitnessedBaseOrders.lean) · [Source record (JSON)](../records/mutual-congruences-for-two-singleton-edge-labels.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md#reciprocity-between-two-singleton-labels-on-one-term) — Includes signs, the prime 3, the special ideal, the full cofactor multiplicities, the reverse unit congruence and the second possible choice of term prime to six.
- **Reference** · [numdam.org](<https://www.numdam.org/item/10.5802/pmb.a-146.pdf#page=10>) — Gras–Quême Corollary 2.15(ii) in the special ideal case, at a prime divisor of the product of the two signed roots.
- **Lean · support** · [WitnessedBaseOrders.lean](../../lean/WitnessedBaseOrders.lean) `Beal.WitnessedBaseOrders.cofactor_identity; Beal.WitnessedBaseOrders.cofactor_residue` — The integer homogeneous difference factorization and reduction to its leading power modulo the second input at all indices. Use the negative second coordinate for the signed odd sum. The arithmetic of the pqr multiplicities and the reciprocity application are written proofs.

Recorded checks from the repository root

```sh
lean lean/WitnessedBaseOrders.lean
```

</details>

**Uses**

- [Does every term prime to six carry two distinct whole prime exponents if all three pair tests fail?](cubes.md#two-whole-prime-labels-in-every-three-pair-failure)
- [Can all eligible exponents fail the prime-divisor test at once?](modular.md#simultaneous-singleton-witnesses)

**Extends**

- [If every pair test fails, does a term prime to six have a prime exponent with a different witness prime?](modular.md#retained-companion-prime-when-all-three-pair-tests-fail)

<a name="odd-witness-away-from-exponent"></a>

### When must a prime away from the largest reduced exponent survive level lowering?

- **Setting** · Let X + Y = H be a positive primitive Beal equality. Let p be a largest reduced exponent with 5 ≤ p &lt; 350 and put n = v₂(XYH).
- **Additional condition** · Assume p ≡ 3 or 5 (mod 8), or p divides n. [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md)

**Conclusion under these assumptions**

There is an odd prime ℓ ≠ p for which p does not divide vℓ(XYH).

**Argument**

Analyze the singleton case by signed normalization, cyclotomic reciprocity and the two arithmetic tests in the paper proof.

**Why it mattered in the search**

The retained prime supplies the witness needed for an inertia comparison for every hypothetical equality in the stated range.

**What this argument left unresolved**

Other exponents and valuations need their own witness or a different argument. A retained prime alone gives no contradiction.

**Possible sources in related files** · [S273](../sources/s226.md#s273) [S539](../sources/s526.md#s539) [S608](../sources/s601.md#s608) [S770](../sources/s751.md#s770) [S818](../sources/s751.md#s818)

[Catalogue entry](../../research/catalogue/part-07.md#an-odd-prime-away-from-the-largest-exponent) · [Related note](../../proofs/DiagonalFreyPrime.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/odd-witness-away-from-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md) — The two conditional tests and the published arithmetic inputs establish the claim on the specified range.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.diagonal_prime_nonwieferich_below_350` — This declaration checks the finite base-two non-Wieferich calculation for 5 ≤ p &lt; 350.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

<a name="retained-companion-prime-when-all-three-pair-tests-fail"></a>

### If every pair test fails, does a term prime to six have a prime exponent with a different witness prime?

- **Setting** · A primitive positive equality X+Y=H in three nonunit powers with all reduced exponents independently 4 or odd primes. Write m&#95;N for the gcd of the valuations of a term N at primes dividing N above three, with empty gcd zero.
- **Additional condition** · Each of the three pair gcds of the m-values exceeds two. Impose no bound on height, labels, prime divisors or their multiplicities.
- **Input** · For any term W prime to six, choose distinct p,q≥5 from its two pair gcds and r≥5 from the third. W is a genuine (pq)-th power and each of the other terms supplies a witness above three for the opposite exponent. [part-05.md](../../research/catalogue/part-05.md#two-whole-prime-exponents-on-a-term-prime-to-six)

**Proposed statement left undecided**

In every such equality there exist a term W prime to six, another term U, a prime p≥5 dividing gcd(m&#95;W,m&#95;U), and an odd prime ℓ≠p dividing one of the two companions of W with p∤v&#95;ℓ(XYH). The prime 3 is eligible. If ℓ≥5, it necessarily belongs to the term other than W and U.

**What was tried**

Keep the same exact signed equality at the two genuine exponents. A joint failure puts the two characteristic primes on opposite companions, makes the remaining outside multiplicities there multiples of pqr, and requires both p and q to divide v&#95;3(XYH). Use these conditions to test the existing singleton and reciprocity theorems under changes of label and small-prime ownership.

**Why it mattered in the search**

A positive answer supplies the retained odd prime needed to apply the forbidden-divisor theorem at an actual whole exponent of W on every all-pair failure. A further implication must force a divisor of the designated base into that forbidden set. Equalities which already have a detecting pair constitute a separate branch.

**What this argument left unresolved**

Parked at the signed equation with the mutual congruences, base-two Wieferich condition on the odd-located characteristic and pq dividing the valuation at 3. No contradiction for all such labels is proved. A set of forbidden primes alone gives no actual divisor of the base.

**Possible sources in related files** · [S089](../sources/s076.md#s089) [S099](../sources/s076.md#s099) [S157](../sources/s151.md#s157) [S211](../sources/s151.md#s211) [S273](../sources/s226.md#s273) [S331](../sources/s301.md#s331) [S453](../sources/s451.md#s453) [S457](../sources/s451.md#s457) [S459](../sources/s451.md#s459) [S466](../sources/s451.md#s466) [S539](../sources/s526.md#s539) [S590](../sources/s526.md#s590) [S608](../sources/s601.md#s608) [S618](../sources/s601.md#s618) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S768](../sources/s751.md#s768) [S770](../sources/s751.md#s770) [S818](../sources/s751.md#s818) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-05.md#two-whole-prime-exponents-on-a-term-prime-to-six) · [Related note](../../proofs/DiagonalFreyPrime.md) · [Source record (JSON)](../records/retained-companion-prime-when-all-three-pair-tests-fail.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-05.md](../../research/catalogue/part-05.md#two-whole-prime-exponents-on-a-term-prime-to-six) — Uniform whole exponents, two multiplicity witnesses and the normalized terms when both witnesses above three can only equal their own labels.
- **Written argument · support** · [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) — The older single-label implications and reciprocity at other primes apply to an odd witness set that counts 3. Simultaneous conclusions there have hypotheses on the complete presentation.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#can-the-two-companion-powers-force-a-forbidden-divisor) — The modular comparison can be used at any genuine prime label with an odd retained prime distinct from that label.
- **Written argument · support** · [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md#reciprocity-between-two-singleton-labels-on-one-term) — On a joint failure the odd-located p is base-two Wieferich and each of p,q is Wieferich to the other. The reverse congruence uses the full cofactor and permits p not dividing the even valuation.

</details>

**Uses**

- [Does every term prime to six carry two distinct whole prime exponents if all three pair tests fail?](cubes.md#two-whole-prime-labels-in-every-three-pair-failure)

**See also**

- [When must a prime away from the largest reduced exponent survive level lowering?](modular.md#odd-witness-away-from-exponent)
- [Can two terms detect each other’s exponents with a witness away from its prime label?](witness.md#off-diagonal-witness-on-a-mutually-detecting-pair)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)
- [Which mutual Fermat quotients vanish when both edge labels on one whole term have singleton witnesses?](modular.md#mutual-congruences-for-two-singleton-edge-labels)

<a name="simultaneous-singleton-witnesses"></a>

### Can all eligible exponents fail the prime-divisor test at once?

- **Setting** · Start with a primitive positive equality X+Y=H of any height and a reduced label for each term, independently 4 or an odd prime. Let I be the set of distinct labels p≥5 and V=XYH. The claim concerns I nonempty. For each p in I put T&#95;p={odd primes l dividing V such that p does not divide v&#95;l(V)}.
- **Input** · Every T&#95;p is nonempty for the same equality, since 8 divides V. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection)

**Conclusion under these assumptions**

If T&#95;p={p} for every p in I, at least one w in I satisfies 2^(w−1)≡1 modulo w². If I also contains a p with 2^(p−1)≠1 modulo p², the label w of the unique even term is such a prime, and for every such p both w^(p−1)≡1 modulo p² and p^(w−1)≡1 modulo w².

**Argument**

At a non-Wieferich singleton p, isolate the term carrying p. The signed cyclotomic ideal and Darmon–Merel put p on the even term b^w with w≥5 distinct from p. At a singleton w the exceptional valuation puts w on an odd term. Applying reciprocity first to w on the odd side, then to 2 and p in the same even root b, gives all three congruences.

**Why it mattered in the search**

If no eligible label is Wieferich to base 2, some eligible exponent must have a distinct odd witness. In a mixed presentation the same conclusion follows if the even label or either mutual congruence fails the test. A witness gives a set of forbidden divisors of an actual power base. Forcing a divisor into that set remains a separate implication.

**What this argument left unresolved**

Mixed presentations satisfying both reciprocal congruences and all-Wieferich presentations still need an obstruction where the stated placement conditions hold. If I is empty, existing small-signature results apply. No distribution theorem for Wieferich primes is assumed. Even on a branch with a guaranteed distinct witness there is no proof that the designated base contains a forbidden prime.

**Sources cited in the record** · [S818](../sources/s751.md#s818)

[Read the note](../../proofs/DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/simultaneous-singleton-witnesses.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md#signed-normalization-and-reciprocity) — For a largest non-Wieferich label p the singleton case puts 2 and p in the same term and restricts every prime divisor of the other terms. In the simultaneous proof only the resulting size comparison between labels uses maximality.
- **Reference** · [numdam.org](<https://www.numdam.org/item/10.5802/pmb.a-146.pdf#page=10>) — Gras and Quême, Corollaries 2.15–2.16. Their necessary prime-power congruences in the special cyclotomic case require a specific ideal factorization.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#can-the-two-companion-powers-force-a-forbidden-divisor) — The forbidden-divisor argument applies at any designated label p≥5 once a distinct retained odd prime exists. It leaves open whether a forbidden prime divides the designated base.
- **Written argument · claim** · [DiagonalFreyPrime.md](../../proofs/DiagonalFreyPrime.md#using-all-labels-on-the-same-equality) — Proves the claim at every height for a fixed presentation, including repeated labels and all sign placements. Both applications verify the special ideal and use primes on the respective outside roots. The proof also identifies the remaining possibilities for a sole Wieferich label.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.singleton_even_prime_switch` — For V=b^w O, the exceptional w-adic valuation forces w | O. Given the two reciprocity statements on primes dividing O and b and 2,p | b^w, the lemma derives the three prime-square congruences. The hypotheses from cyclotomic reciprocity have written proofs.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.singleton_wieferich_through_1093` — Kernel computation proves 1093 is prime and Wieferich to base two. Every prime 5≤p&lt;1093 fails both the base-two test at p and the base-p test at 1093. For nonempty I with max I≤1093, only I={1093} escapes this label calculation.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Which residual Galois images can occur on the classical Frey curve?](division.md#full-galois-image-for-the-classical-frey-curve)

**Extends**

- [When must a prime away from the largest reduced exponent survive level lowering?](modular.md#odd-witness-away-from-exponent)

**See also**

- [Which primes can a retained odd prime forbid from dividing a designated power base?](witness.md#frey-forbidden-base-divisors)

<a name="conjugate-residual-comparisons-on-the-direct-companion-chart"></a>

### What would a residual comparison with the complex conjugate require at a distinguishing place?

- **Setting** · On either direct companion chart T=X or H take the actual whole term T=b^e with prime e, normalize the roots as 1,u,v over K=Q(u,v), and compare v and −v at the same place. No shared companion labels, height ceiling or bound on other primes is assumed.
- **Additional condition** · The odd-prime inequality assumes equality of the semisimplified e-torsion representations of the two normalized curves (or their quadratic twists over K) over K. It uses an actual odd divisor ℓ|T with a place where u reduces to 1. The dyadic obstruction uses the distinguishing place with u=1 mod 4 and v₂(T/S)≥7 and concerns full residual modules at primes e≥5.

**Conclusion under these assumptions**

At an odd distinguishing prime ℓ, a conjugate residual comparison over K forces e≤(1+√ℓ)^2. In particular this uses a q|sf(T) dividing N when u is irrational or q divides the aligned signed numerator. At a distinguishing dyadic place the full e-torsion differs at every prime e≥5 except possibly e=7 for T=H, also after extensions with dyadic ramification prime to e.

**Argument**

Both root ratios split at the indicated prime. At odd ℓ a totally ramified quadratic scaling gives good and multiplicative reduction with unchanged residue field; compare the Hasse interval with ±(ℓ+1). At 2 apply the Tate inertia criterion to pole depth 2v₂(T)−2v₂(S)−12 versus potential good reduction.

**Why it mattered in the search**

Separates two residual restrictions from the unconditional geometric obstruction. The three integer powers supply T and its depths. They have yet to supply the global residual identification needed for an exponent bound.

**What this argument left unresolved**

A different modular target need not agree with the conjugate model. An uncontrolled residue degree changes the trace bound, ramification divisible by e can remove the dyadic distinction, and a bounded prime on a rational chart may be on the opposite signed factor. The general companion exponent remains unbounded by this argument.

**Sources cited in the record** · [S137](../sources/s076.md#s137)

[Catalogue entry](../../research/catalogue/part-03.md#real-isogeny-descent-for-the-direct-companion-curve) · [Related note](../../proofs/DirectCompanionIsogeny.md) · [Computation (supporting steps)](../../scripts/verify_direct_companion_isogeny.gp) · [Source record (JSON)](../records/conjugate-residual-comparisons-on-the-direct-companion-chart.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [DirectCompanionIsogeny.md](../../proofs/DirectCompanionIsogeny.md#what-the-comparison-says-modulo-an-original-exponent) — Derives the trace bound with the twisting field, residue degree and ℓ=e case. Gives the exact dyadic index exception and distinguishes full modules from local semisimplifications.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1307.3162#page=10>) — Freitas–Siksek, Lemma 3.4, determines the e-part of the inertia image at a place away from e using v(j).
- **Computation · support** · [verify_direct_companion_isogeny.gp](../../scripts/verify_direct_companion_isogeny.gp) — At the exceptional rational sign, the dyadic j-depths are 6,−16 for the summand and 6,−14 for the height, showing why divisibility by seven is different. These controls assert no global residual congruence.
  - Two primitive controls with T=12^7, q=3, one in each chart, at every place of K above 2 and 3 for all four relative signs.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_direct_companion_isogeny.gp")'
```

</details>

**Uses**

- [Can the direct companion curve be isogenous to a curve over a totally real field?](modular.md#real-isogeny-descent-for-the-direct-companion-curve)

**See also**

- [Does one controlled second denominator give an effective companion exponent bound at fixed gap squarefree part?](remainders.md#a-companion-label-bound-with-a-controlled-second-pole)

<a name="real-isogeny-descent-for-the-direct-companion-curve"></a>

### Can the direct companion curve be isogenous to a curve over a totally real field?

- **Setting** · Let X=A^r&gt;Y=B^s&gt;1 and H=X+Y=C^p be a primitive equality. Each reduced exponent is independently 4 or an odd prime. Put g=X−Y, N=sf(XYHg), and (T,S)=(X,Y) or (H,g). No common exponent, height bound, rank, parity placement or smooth coordinate is assumed.
- **Additional condition** · The exponent application asks for an odd q|sf(T), hence q|N of full depth divisible by the designated exponent. The geometric result allows any actual odd prime of T and also covers T supported only on two.
- **Input** · After common scaling, the direct auxiliary curve F has three roots given by signed square roots of S, S+T and S−T. Its j is nonreal for every sign on a three-power input. Its odd poles lie over T, while the two known real constructions on degree-two quotients of the source gap curve introduce another denominator on Y or g. [CompanionGapDenominators.md](../../proofs/CompanionGapDenominators.md#which-signed-cubics-have-real-models)

**Conclusion under these assumptions**

For both T=X and T=H and every relative sign, the direct auxiliary curve is geometrically nonisogenous to its complex conjugate and therefore to any elliptic curve over a totally real field. At some place over an actual prime of T one j is integral and the other has a pole. This holds for every primitive ordinary sum X&gt;Y&gt;1 of height H≥2^15, hence for all three-power equalities at every height, including those with purely dyadic T.

**Argument**

Normalize the roots as 1,u,v. Complex conjugation fixes u and negates v. Compute the valuations of their differences at every odd prime of T and choose a place of the root-ratio field. In the rational-square exception u=±m/n, a signed numerator with no odd prime must be a large power of two from the order X&gt;Y. This forces u=1 mod 4 at the same sign and v₂(T/S)≥7, giving integral and negative dyadic j-valuations. Large pure dyadic T with irrational u also splits at two. Use invariance of potential good reduction under geometric isogeny and discharge the entire small-height interval.

**Why it mattered in the search**

Closes the characteristic-zero real-isogeny route at the single original denominator on both companion charts. All exponent labels and prime supports remain free. A residual congruence or a three-power equality requires its own exclusion.

**What this argument left unresolved**

No chart, relative sign, height placement or isogeny degree survives for this characteristic-zero construction. A comparison modulo an original exponent to a different target, an unrestricted companion exponent bound at fixed N and the Beal conjecture remain open. Without an odd q|sf(T), the squarefree part of T supplies no bounded odd comparison prime.

**Sources cited in the record** · [S004](../sources/s001.md#s004) [S211](../sources/s151.md#s211)

[Catalogue entry](../../research/catalogue/part-03.md#real-isogeny-descent-for-the-direct-companion-curve) · [Related note](../../proofs/DirectCompanionIsogeny.md) · [Lean (supporting steps)](../../lean/DirectCompanionIsogeny.lean) · [Computation (supporting steps)](../../scripts/verify_direct_companion_isogeny.gp) · [Source record (JSON)](../records/real-isogeny-descent-for-the-direct-companion-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [DirectCompanionIsogeny.md](../../proofs/DirectCompanionIsogeny.md) — All signed models on both charts, every relative sign orbit, odd-prime criterion, rational-root parameterizations in each height placement, dyadic replacement, and transfer to all-height genuine inputs. At ordinary even height a rational parameter with even n gives an odd distinguishing prime for both signs. Proves the obstruction for isogenies of every degree over any finite extension.
- **Lean · support** · [DirectCompanionIsogeny.lean](../../lean/DirectCompanionIsogeny.lean) `Beal.DirectCompanionIsogeny.rational_numerators` — Kernel checks the lower bounds on m−n and m+n. The full file also checks signed&#95;differences, marked&#95;invariants and normalized&#95;dyadic&#95;numerator. The embeddings, local reduction and isogeny argument are written proofs.
- **Computation · support** · [verify_direct_companion_isogeny.gp](../../scripts/verify_direct_companion_isogeny.gp) — Zero coprime three-power sums among 52 power values and 737 possible pairs in the full small range. The sum 5^7+52947=2^17 retains two powers and fails at 37 on Y. The two rational-root controls with designated 12^7 retain that power alone and demonstrate a sign missed at every odd divisor, distinguished at two on the same model.
  - All nonunit integer powers of exponent ≥3 strictly below 32768. Every relative sign and every place over the indicated primes in the exact root-ratio fields of the three specified primitive controls. PARI/GP 2.15.4.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2410.21552#page=2>) — Sikora's §2 range gives the independently established height floor for the Beal inputs. The short exact replay suffices below the geometric theorem's threshold.
- **Written argument · support** · [CompanionGapDenominators.md](../../proofs/CompanionGapDenominators.md#which-signed-cubics-have-real-models) — Classifies which signed direct and transformed cubics have real j, and gives the direct odd pole depth in a mixed sign pattern. It leaves geometric isogenies to other j-invariants open.
- **Written argument · support** · [CompanionGapDenominators.md](../../proofs/CompanionGapDenominators.md#effective-cutoff-and-outstanding-case) — Bounds a companion exponent when a second denominator is controlled. An uncontrollable pole on each real model remains possible in the available comparison.
- **Reference** · [annals.math.princeton.edu](<https://annals.math.princeton.edu/1968/88-3/p05>) — Serre–Tate's good-reduction criterion applied after finite extension implies that isogenous elliptic curves have the same potentially good places. It supplies a necessary geometric test.
- **Written argument · support** · [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#finiteness-from-one-bounded-label) — Gives the consequence for original heights conditional on a bound for one genuine exponent.

Recorded checks from the repository root

```sh
lake env lean lean/DirectCompanionIsogeny.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_direct_companion_isogeny.gp")'
```

</details>

**Extends**

- [Can an odd prime in the squarefree part of the larger summand or the height bound its exponent?](remainders.md#a-companion-exponent-from-the-gap-curve-denominators)

**See also**

- [Which signed cubics from the two companion charts and their rational degree-two images have a real field and a removable prime?](remainders.md#signed-two-isogeny-levels-on-the-companion-charts)
- [When can the larger summand's prime reach the smaller prefactor at the original gap invariant?](gaps.md#signed-gap-quotient-and-ordering-after-height-extraction)

<a name="omitted-primes-in-a-bounded-conductor-frey-comparison"></a>

### Which prime divisors can disappear from the rational comparison at a large common exponent?

- **Setting** · Let X+Y=H be a primitive positive sum, T=XYH and k=v₂(T)≥3. Every primitive equality in three nonunit powers of independent reduced labels has this dyadic depth.
- **Additional condition** · For an integer B≥3 some prime above B divides T, and a prime p&gt;P₀(B) as defined in FixedFreyTargets.md divides every multiplicity at such primes, including its own if present.
- **Input** · Under the common multiplicity hypothesis the weight-two argument produces a rational comparison of exact lowered conductor with full rational 2-torsion. The modular argument up to this point only needs the primitive sum and 8|T. [FixedFreyTargets.md](../../proofs/FixedFreyTargets.md#exact-level-and-effective-removal-of-nonrational-forms)

**Conclusion under these assumptions**

One has p∤T. Every odd prime ℓ≤B dividing T occurs with exponent one in the lowered conductor. Every ℓ&gt;B dividing T satisfies 4p≤(1+√ℓ)² and hence ℓ&gt;p. If k&gt;4 then p∤k−4. The surviving conductor exponent at two is 3, 0, 1 at depths k=3, k=4, k&gt;4 respectively.

**Argument**

At p compare Tate and good reduction via the ordinary quotient, following Kraus (32). At other removed odd primes compare the good point counts on the reference and its quadratic twist with the signed Tate trace and full rational 2-torsion. At a removed multiplicative two compare the trace with ±3.

**Why it mattered in the search**

This excludes equality with the comparison prime itself on a base or with an omitted prime too small relative to p. For a genuine three-power equality the known multiplicity gcd also requires a retained prime between 5 and B. The comparison prime can be independent of all labels.

**What this argument left unresolved**

The removed prime divisors of the actual terms can all exceed the lower bound. At genuine three-power inputs the signed local traces and the single multiplier still need an independent obstruction to every remaining rational match.

**Sources cited in the record** · [S331](../sources/s301.md#s331)

[Catalogue entry](../../research/catalogue/part-01.md#rational-elliptic-curves-for-a-common-exponent-outside-bounded-primes) · [Related note](../../proofs/FixedFreyTargets.md) · [Source record (JSON)](../records/omitted-primes-in-a-bounded-conductor-frey-comparison.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FixedFreyTargets.md](../../proofs/FixedFreyTargets.md#what-the-comparison-forces-on-the-same-equality) — The characteristic-p comparison gives trace ±1, contradicting even trace. At each other omitted odd prime, one of the two positive point counts is divisible by 4p and obeys Hasse. At two the removed multiplicative congruence contradicts Hasse. This covers every place in the assertion.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-1997-056-2>) — Kraus, §3 (6) for a removed multiplicative prime away from p, and §5 (32) and Lemma 7 for the different local argument at p.

</details>

**Uses**

- [Do bounded prime exceptions force a comparison with finitely many rational elliptic curves?](division.md#fixed-rational-curves-for-a-common-prime-exponent)

**See also**

- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)

<a name="conductor-tests-for-varying-exponents"></a>

### Can rational two-dimensional comparisons account for the plus representation at varying outside exponents?

- **Setting** · Consider a primitive signed a^d+b^p+c^e=0 with distinct primes e,d,p&gt;3.
- **Additional condition** · Require e≡1 modulo 4, d≡−1 modulo 4e, p≡1 modulo ed, e not dividing ab and d not dividing bc.

**Conclusion under these assumptions**

The residual plus representation is absolutely irreducible at each coefficient prime and its projective action does not descend from a rational two-dimensional representation.

**Argument**

Calculate tame conductor and inertia at the outside primes and compare Galois-conjugate characters in the real coefficient field.

**Why it mattered in the search**

This excludes all rationally descended comparisons on an unbounded family with varying exponents.

**What this argument left unresolved**

Genuinely Hilbert-modular comparisons remain. The local conductor tests do not enforce the hypotheses on a general triple.

**Possible sources in related files** · [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S105](../sources/s076.md#s105) [S544](../sources/s526.md#s544) [S717](../sources/s676.md#s717) [S727](../sources/s676.md#s727) [S783](../sources/s751.md#s783)

[Catalogue entry](../../research/catalogue/part-10.md#conductor-tests-for-varying-exponents) · [Related note](../../proofs/FreyConductorCoverage.md) · [Source record (JSON)](../records/conductor-tests-for-varying-exponents.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyConductorCoverage.md](../../proofs/FreyConductorCoverage.md#a-global-exclusion-of-forms-coming-from-the-rationals) — The residual plus representation is absolutely irreducible at each coefficient prime and its projective action does not descend from a rational two-dimensional representation.

</details>

<a name="full-products-of-the-marked-isogeny-parameters"></a>

### What are the two full products of the marked parameters on all prime-degree quotients?

- **Setting** · A characteristic-zero elliptic curve with an ordering of its three geometric nonidentity two-torsion points, with parameter t. Fix an odd prime p and transport the ordering along all p+1 cyclic degree-p isogenies. On the actual Frey curve t=X/H lies strictly between zero and one.

**Conclusion under these assumptions**

The full products of λ&#95;L and 1−λ&#95;L are t^(p+1) and (1−t)^(p+1), respectively, both with constant +1. At a primitive positive equality their sum is strictly below one.

**Argument**

Pull back each marked-root abscissa divisor under any odd-order quotient. Use translation by the marked two-torsion point to express the transported ratios through the kernel polynomial evaluated at the three roots. Multiply over the partition of E&#91;p&#93; into lines and compare to &#91;p&#93;, which fixes the marking.

**Why it mattered in the search**

At a Frey sum in the rank theorem these products are both norms from the same degree-(p+1) field. Taking them does not produce another rational pair solving the unit equation.

**What this argument left unresolved**

The two norm values settle the full-product test for a positive primitive sum. The effective bound on the least exponent at fixed squarefree part remains open.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S595](../sources/s526.md#s595) [S682](../sources/s676.md#s682)

[Catalogue entry](../../research/catalogue/part-02.md#unit-pairs-from-cyclic-isogenies-of-the-frey-curve) · [Related note](../../proofs/FreyIsogenyUnitPairs.md) · [Lean (supporting steps)](../../lean/FreyIsogenyUnitPairs.lean) · [Computation (supporting steps)](../../scripts/verify_frey_isogeny_unit_pairs.py) · [Source record (JSON)](../records/full-products-of-the-marked-isogeny-parameters.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyIsogenyUnitPairs.md](../../proofs/FreyIsogenyUnitPairs.md#both-products-with-their-signs) — All odd primes and every characteristic-zero curve with three marked roots. The proof compares signed ratios for line kernels and for the full p-torsion kernel.
- **Written argument · claim** · [FreyIsogenyUnitPairs.md](../../proofs/FreyIsogenyUnitPairs.md#consequence-for-an-actual-equality) — The stated products satisfy the strict inequality at every 0&lt;t&lt;1.
- **Lean · support** · [FreyIsogenyUnitPairs.lean](../../lean/FreyIsogenyUnitPairs.lean) `Beal.FreyIsogenyUnitPairs.marked_translation` — Cleared polynomial identity for translation by a marked root, over the integers.
- **Lean · support** · [FreyIsogenyUnitPairs.lean](../../lean/FreyIsogenyUnitPairs.lean) `Beal.FreyIsogenyUnitPairs.product_sum_lt` — For positive integers x,y,p, the sum of the (p+1)st powers is strictly below (x+y)^(p+1).
- **Computation · support** · [verify_frey_isogeny_unit_pairs.py](../../scripts/verify_frey_isogeny_unit_pairs.py) — The squarefree parameter octic evaluated at zero and one gives (279936/358061)^8 and (78125/358061)^8 with their signs. This uses Vélu directly, independently of the product proof.
  - All eight order-seven quotients of the primitive two-power control 6^7+5^7=358061 over Q, python-flint 0.9.0.

Recorded checks from the repository root

```sh
lean lean/FreyIsogenyUnitPairs.lean
uv run scripts/verify_frey_isogeny_unit_pairs.py
```

</details>

**Extends**

- [Can the unit pairs from the Frey isogenies bound the smallest exponent?](division.md#rank-of-unit-pairs-from-cyclic-frey-isogenies)

**See also**

- [What rank is forced by an actual bad prime on the marked cyclic quotient pairs?](modular.md#independence-of-the-marked-frey-isogeny-pairs)

<a name="independence-of-the-marked-frey-isogeny-pairs"></a>

### What rank is forced by an actual bad prime on the marked cyclic quotient pairs?

- **Setting** · Any coprime positive X,Y&gt;1 with H=X+Y and 8|XYH, at any height. Fix any prime p≥5 and order the nonidentity two-torsion points of the classical Frey curve to give t=X/H. Transport this ordering through every quotient by a line in E&#91;p&#93;. A primitive equality in three nonunit powers supplies the dyadic condition. Its least reduced label is an eligible prime if it exceeds five.
- **Input** · The image on E&#91;p&#93; is GL₂(F&#95;p) under precisely these sum and dyadic hypotheses. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection)
- **Input** · A split multiplicative elliptic curve is a Tate curve. Its uniformization gives the abscissa series and represents the torsion classes by multiplicative parameters modulo the period. [people.math.harvard.edu](<https://people.math.harvard.edu/~ctm/home/text/others/tate/tate-unif/tate-unif.pdf>)

**Conclusion under these assumptions**

Every subset of k of the p+1 ordered quotient pairs generates rank k modulo torsion under coordinatewise multiplication. The pairs are distinct and each parameter has degree p+1 over Q.

**Argument**

Disjoint nonempty supports supply an odd ℓ≠p dividing XYH. Determine the isolated two-torsion point at all three cusps and follow it through the canonical quotient and the other p Tate quotients. Transport this valuation through the orbit of the exceptional line. A nonzero coordinate gives the matrix (p²−1)I+J after scaling.

**Why it mattered in the search**

When the smallest actual reduced label is p&gt;5, the Beukers–Schlickewei count on this orbit gives p+1≤2^(8(p+2)). Effective boundedness of its rank at fixed D=sf(XYH) is equivalent to effective boundedness of p there.

**What this argument left unresolved**

Only the full image, nonunits and dyadic depth enter this rank computation. Independent arithmetic on the three powers is needed to bound the least label from D alone.

**Sources cited in the record** · [S595](../sources/s526.md#s595)

[Catalogue entry](../../research/catalogue/part-02.md#unit-pairs-from-cyclic-isogenies-of-the-frey-curve) · [Related note](../../proofs/FreyIsogenyUnitPairs.md) · [Lean (supporting steps)](../../lean/FreyIsogenyUnitPairs.lean) · [Computation (supporting steps)](../../scripts/verify_frey_isogeny_unit_pairs.py) · [Source record (JSON)](../records/independence-of-the-marked-frey-isogeny-pairs.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyIsogenyUnitPairs.md](../../proofs/FreyIsogenyUnitPairs.md#independence-at-one-bad-prime) — All primitive sums in the setting, all p≥5, all placements of ℓ and all multiplicities, including those divisible by p. Field of definition, transported marking, local valuations and transitivity prove independence modulo torsion and exact orbit degree.
- **Lean · support** · [FreyIsogenyUnitPairs.lean](../../lean/FreyIsogenyUnitPairs.lean) `Beal.FreyIsogenyUnitPairs.valuation_rows_independent` — If every row of a·I+J kills an integer relation and a&gt;0, all coefficients vanish, in every finite dimension.
- **Computation · support** · [verify_frey_isogeny_unit_pairs.py](../../scripts/verify_frey_isogeny_unit_pairs.py) — Vélu's formula gives a squarefree parameter octic repeated three times for the 24 generator pairs. The two exact Newton polygons at each of 3,5,11 verify the cusp valuation multisets, including two depths divisible by seven. This control has two genuine seventh powers.
  - The complete rational order-seven abscissa algebra for X=6^7, Y=5^7, H=358061, with python-flint 0.9.0. The height has valuation one at 11.

Recorded checks from the repository root

```sh
lean lean/FreyIsogenyUnitPairs.lean
uv run scripts/verify_frey_isogeny_unit_pairs.py
```

</details>

**Uses**

- [Which residual Galois images can occur on the classical Frey curve?](division.md#full-galois-image-for-the-classical-frey-curve)

**Extends**

- [Can the unit pairs from the Frey isogenies bound the smallest exponent?](division.md#rank-of-unit-pairs-from-cyclic-frey-isogenies)

<a name="largest-discriminant-of-the-three-frey-quotients"></a>

### What height comparison follows from the largest minimal discriminant of the three rational degree-two quotients of the normalized classical Frey curve?

- **Setting** · Hypothetical least-height primitive positive X=A^r,Y=B^s,H=C^u=X+Y with nonunit roots and independent labels 4 or odd primes. Use the single normalized classical curve and its three rational order-two kernels. The discriminant calculation requires just coprime addition and 8 dividing T=XYH.
- **Input** · H at least 2^80 and reciprocal sum at most 71/105. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)
- **Input** · Two cubes require remaining prime q at least 1000000009 with the signed cube factorization and 3 dividing the first factor base. [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes)

**Conclusion under these assumptions**

The three absolute minimal discriminants have product equal to the cube of the source minimal discriminant and maximum D=b T L^3 with L the largest odd term and b=256 at v2(T)=3, 1/16 otherwise. At the common conductor N one has D&gt;N^K/4 and D&gt;2^(220/3) N^7 for K=17q0/(2(q0+1)), q0=1000000009.

**Argument**

Translate each kernel, compute the signed quotient invariants and minimal changes at two, and take the exact maximum. Keep the summand ratio and the radical deficit. Use the signed cube gap for a small high power between cubes. Compare with the radical estimate, the modular-degree divisor and effective height bounds.

**Why it mattered in the search**

An independent D≤2^73 N^7 would contradict the recorded height floor. An effective upper bound with slope below K would bound the conductor. The tested unconditional bounds give no new elimination.

**What this argument left unresolved**

No independent polynomial upper estimate at the required slope and constants. The Stewart–Yu consequence recovers the original radical scale and the tested conductor bounds do not shrink the unrestricted range.

**Sources cited in the record** · [S107](../sources/s076.md#s107)

[Read the note](../../proofs/FreyQuotientSize.md) · [Computation (supporting steps)](../../scripts/verify_frey_quotients.gp) · [Source record (JSON)](../records/largest-discriminant-of-the-three-frey-quotients.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FreyQuotientSize.md](../../proofs/FreyQuotientSize.md) — All placements, normalized twist, dyadic branches, exact simultaneous ratio and two lower bounds. Slope optimization restricted to the displayed height powers. Upper thresholds conditional.
- **Computation · support** · [verify_frey_quotients.gp](../../scripts/verify_frey_quotients.gp) — 5038 seeds and 15114 actual isogenies. Both orientations, each even position and all three dyadic branches. Signed minimal discriminants, conductors, product and maximum agree.
  - PARI/GP 2.15.4. All ordered positive coprime sums through height 256 with 8 dividing XYH, allowing unit terms, arbitrary multiplicities, all three kernels.
- **Computation · support** · [verify_frey_quotient_bounds.py](../../scripts/verify_frey_quotient_bounds.py) — Checks the lower comparison margins and the conditional cutoff arithmetic.
  - Exact rational endpoint inequalities for k=7 and 17/2, symbolic two-cube threshold evaluated at q0, dyadic transfer constants, and verify&#95;reciprocal&#95;radical.py.
- **Reference** · [arxiv.org](<https://arxiv.org/html/2609.17390v1#S1>) — Pastén (1.1), Theorem 1.1 and Corollary 1.3 give an effective log discriminant upper bound linear in the conductor for semistability outside 2.

Recorded checks from the repository root

```sh
gp -q -f scripts/verify_frey_quotients.gp
python3 -B scripts/verify_frey_quotient_bounds.py
```

</details>

**Uses**

- [Which reduced signatures can escape the radical margin 1/156?](witness.md#reciprocal-radical-partition)

**Extends**

- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](strategy.md#height-bound-for-three-exact-powers)

**See also**

- [Must the target of a sum of two cubes itself have a fourth-power-free prime beyond three?](support.md#a-fourth-power-free-prime-on-the-two-cube-target)
- [Do the three powers restrict congruences at the Frey curve’s own level?](modular.md#full-level-frey-congruence-primes)
- [Which product of the odd-prime multiplicities of a primitive sum divides its classical modular degree?](modular.md#prime-to-six-valuation-product-in-the-modular-degree)

<a name="full-level-frey-congruence-primes"></a>

### Do the three powers restrict congruences at the Frey curve’s own level?

- **Setting** · Take a least-height primitive positive Beal equality A^r+B^s=C^u, with r,s,u independently 4 or an odd prime. Use the dyadically normalized classical Frey curve E, its minimal discriminant Δ, conductor N and weight-two newform f. Permit every prime factor and multiplicity in the bases. [JointFreyComparisons.md](../../proofs/JointFreyComparisons.md#the-two-lowered-levels)
- **Setting** · Use Pasten’s away-from-N Hecke algebra with D=1 and M=N. For each Galois orbit &#91;g&#93; of weight-two newforms of trivial character and exact level N different from f, let η&#95;f(&#91;g&#93;) be the index of the image under f of the kernel of the eigencharacter for g in Z. Allow arbitrary coefficient fields. [arxiv.org](<https://arxiv.org/html/2609.17390v1#S2>)

**Proposed statement left undecided**

For every such E and &#91;g&#93;, every prime q≥5 dividing η&#95;f(&#91;g&#93;) divides N r s u or v&#95;l(Δ) for at least one prime l dividing N.

**What was tried**

Factor the rational eigencharacter modulo q through the image of the other orbit's eigencharacter. Compare Frobenius on the unique quotient by the inertia-fixed line at each ramified multiplicative prime. Test the same-sign case on a primitive two-power sum by computing the exact newspace, reducing at a single coefficient prime and evaluating an operator away from the level.

**Why it mattered in the search**

This would restrict the primes contributing to the full-level part of Pasten’s height estimate for an individual Beal equality. An upper bound for their exponents, the contributions from all forms and an effective height slope small enough to use the radical inequality would still be needed.

**What this argument left unresolved**

An argument using the third global root would have to rule out same-sign congruences at primes outside the proposed set. The retained local data permit them and the certificate realizes one for two powers. No primitive three-power equality is excluded by this test, and the full-level contribution to the required height bound remains uncontrolled.

**Sources cited in the record** · [S107](../sources/s076.md#s107)

[Read the note](../../proofs/FullLevelFreyCongruences.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/full-level-frey-congruence-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Reference** · [arxiv.org](<https://arxiv.org/html/2609.17390v1#S2>) — Pasten bounds the Faltings height using a sum of log congruence indices over other systems of Hecke eigenvalues. When D=1 the space includes the exact-level newforms. The paper gives no Beal-specific restriction on their congruence primes.
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection) — At each odd prime l dividing the term product the Frey curve has multiplicative reduction with minimal discriminant valuation twice the valuation of that product. For q distinct from l and not dividing that valuation, inertia on q-torsion is nontrivial.
- **Written argument · support** · [ModularDegree.md](../../proofs/ModularDegree.md#what-one-lowered-eigenform-detects) — A removed multiplicative prime can bound the depth of a congruence with one lowered form. A form of exact level N supplies no removed prime by its level.
- **Written argument · support** · [FullLevelFreyCongruences.md](../../proofs/FullLevelFreyCongruences.md#the-condition-at-a-retained-prime) — For q≥5 away from N dividing the index, every multiplicative ℓ with differing signs satisfies q | gcd(ℓ+1,vℓ(Δ)). Two forms new at the same level can carry the same ramified local representation. The conclusion allows all three labels, all prime supports and every placement of the even term.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.full_level_kernel_factors` — Checks the equivalence between divisibility of all integer values on an ideal and factorization of the character modulo q through that ideal's quotient. Lying over to a single coefficient prime is the written step.
- **Written argument · support** · [FullLevelFreyCongruences.md](../../proofs/FullLevelFreyCongruences.md#an-exact-index-at-level-129) — The index is exactly 5 for 16+27=43 and a cubic target of exact level 129. This exhibits a same-sign full-level congruence with both odd bad primes ramified. The right term 43 has no reduced-power presentation.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**See also**

- [What limits the precision of a congruence to a single lower-level eigenform?](modular.md#precision-of-a-single-lowered-eigenform)
- [How much of the even prime exponent must divide the optimal modular degree?](modular.md#the-even-exponent-in-the-classical-modular-degree)
- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](strategy.md#height-bound-for-three-exact-powers)

<a name="level-129-frey-congruence-index"></a>

### Can two primitive powers give a congruence prime outside the bad data at the exact Frey level?

- **Setting** · Take X=2^4, Y=3^3, H=X+Y=43 and the normalized classical Frey curve with signed inputs a=27, b=16. The two summands are coprime exact powers. The prime H is free of any third power hypothesis.
- **Setting** · Let f be the newform of this curve and g the unique cubic-coefficient orbit of weight two and trivial character new at level 129. Take the Hecke algebra generated by all indices coprime to 129, including 5. [arxiv.org](<https://arxiv.org/html/2609.17390v1#S2>)

**Conclusion under these assumptions**

The index η&#95;f(&#91;g&#93;) is exactly 5. The curve has conductor 129=3·43 and minimal discriminant 3^6·43^2. Both forms have signs +1 at 3 and −1 at 43. The index prime divides neither input exponent, the level, nor either bad discriminant valuation.

**Argument**

Check the normalized curve and its exact newspace. For w=a₂(g)+1, reduce both forms modulo the degree-one prime (5,w−2) through the classical Sturm bound 29. Evaluate T₇+T₂²−6 in the away-from-129 algebra. Its values −5 on f and 0 on g give the reverse divisibility of the index.

**Why it mattered in the search**

The example proves that retaining inertia at all the bad primes of a primitive two-power Frey curve cannot by itself exclude a full-level congruence at an additional prime. It identifies the missing third-power hypothesis in the proposed Beal restriction.

**What this argument left unresolved**

The sum 43 is prime. A proof or counterexample under the third global power condition is still missing, as is a height bound for a least primitive three-power equality.

**Sources cited in the record** · [S107](../sources/s076.md#s107)

[Read the note](../../proofs/FullLevelFreyCongruences.md#an-exact-index-at-level-129) · [Computation (supporting steps)](../../scripts/verify_full_level_congruence.gp) · [Source record (JSON)](../records/level-129-frey-congruence-index.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FullLevelFreyCongruences.md](../../proofs/FullLevelFreyCongruences.md#an-exact-index-at-level-129) — Identifies the two exact-level orbits and the coefficient prime, passes the Sturm certificate to the away-from-level index, and proves that the index also divides 5. The minimal model gives every bad valuation.
- **Computation · support** · [verify_full_level_congruence.gp](../../scripts/verify_full_level_congruence.gp) — PARI/GP 2.15.4 reconstructs the newspace without external tables. At a single degree-one prime the 29 Fourier coefficient comparisons pass. The bad signs match and the separating operator has values (−5,0).
  - The model &#91;1,−3,0,−27,0&#93;, the full weight-two trivial-character newspace at N=129, the prime 5, coefficients 1 through 29 and the two bad signs at 3 and 43.

Recorded checks from the repository root

```sh
gp -q -f scripts/verify_full_level_congruence.gp
```

</details>

**Extends**

- [Do the three powers restrict congruences at the Frey curve’s own level?](modular.md#full-level-frey-congruence-primes)

<a name="opposite-signs-at-full-frey-level"></a>

### What must a full-level congruence prime divide where the two multiplicative signs differ?

- **Setting** · Take the normalized Frey curve E of a positive primitive Beal equality with any reduced labels, its weight-two newform f, conductor N and minimal discriminant Δ. Let g be a different exact-level weight-two newform of trivial character. Allow arbitrary coefficient fields.
- **Additional condition** · A prime q≥5 not dividing N divides the away-from-N congruence index η&#95;f(&#91;g&#93;). The prime l is any multiplicative prime at which a&#95;l(f) and a&#95;l(g) have opposite signs.

**Conclusion under these assumptions**

For every such l, q divides both l+1 and v&#95;l(Δ).

**Argument**

Use one coefficient prime above q for the congruence, irreducibility and the local Steinberg representations. Nontrivial inertia would identify the signs through its unique fixed line. Trivial inertia on the Frey curve requires q to divide the discriminant valuation. Comparing Frobenius traces with opposite signs then forces q to divide l+1.

**Why it mattered in the search**

Opposite signs rule out a candidate congruence whenever either divisibility fails. There is no deduction that a given congruence must have a sign difference, so this result alone excludes no primitive Beal equality.

**What this argument left unresolved**

If every multiplicative sign agrees, this implication places no restriction on q. The three-power full-level question remains open.

**Sources cited in the record** · [S148](../sources/s076.md#s148)

[Read the note](../../proofs/FullLevelFreyCongruences.md#the-condition-at-a-retained-prime) · [Source record (JSON)](../records/opposite-signs-at-full-frey-level.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FullLevelFreyCongruences.md](../../proofs/FullLevelFreyCongruences.md#the-condition-at-a-retained-prime) — Derives both necessary divisibilities for all reduced signatures, any multiplicative prime, and any exact-level orbit as stated.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1505.07883#page=4>) — Dieulefait and Soto, Lemma 4.3 and Theorem 4.4, give the local representation and its sign-change criterion for an irreducible residual representation at a Steinberg prime.

</details>

**See also**

- [Do the three powers restrict congruences at the Frey curve’s own level?](modular.md#full-level-frey-congruence-primes)
- [Can two primitive powers give a congruence prime outside the bad data at the exact Frey level?](modular.md#level-129-frey-congruence-index)

<a name="a-bound-for-the-exponent-on-the-even-base"></a>

### Which effective even-exponent bounds follow from the available modularity tests?

- **Setting** · Take a primitive signed a^d+b^p+c^e=0 with b even and distinct primes d&gt;e&gt;3, p&gt;3.
- **Additional condition** · For the own-base branch assume d divides a and e divides c.

**Conclusion under these assumptions**

There is a computable upper bound P(d,e) on p under both own-base divisibilities, with arbitrary base multiplicities.

**Argument**

Use the two outside divisibilities for modularity, a ray-class bound in the reducible case, and level lowering and the trace at 2 in the irreducible case.

**Why it mattered in the search**

This removes all sufficiently large p under both own-base divisibilities and isolates how a fixed bad prime can bound the exponent.

**What this argument left unresolved**

The base divisibilities, modularity hypotheses and fixed outside pair limit this conclusion. The smaller exponents are unchecked.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S019](../sources/s001.md#s019) [S029](../sources/s001.md#s029) [S085](../sources/s076.md#s085) [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S111](../sources/s076.md#s111) [S129](../sources/s076.md#s129) [S131](../sources/s076.md#s131) [S138](../sources/s076.md#s138) [S146](../sources/s076.md#s146) [S154](../sources/s151.md#s154) [S193](../sources/s151.md#s193) [S212](../sources/s151.md#s212) [S286](../sources/s226.md#s286) [S523](../sources/s451.md#s523) [S646](../sources/s601.md#s646) [S701](../sources/s676.md#s701) [S733](../sources/s676.md#s733) [S798](../sources/s751.md#s798) [S826](../sources/s826.md#s826)

[Catalogue entry](../../research/catalogue/part-10.md#a-bound-for-the-exponent-on-the-even-base) · [Related note](../../proofs/HilbertSources.md) · [Source record (JSON)](../records/a-bound-for-the-exponent-on-the-even-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [HilbertSources.md](../../proofs/HilbertSources.md) — There is a computable upper bound P(d,e) on p under both own-base divisibilities, with arbitrary base multiplicities.

</details>

<a name="a-bound-on-the-even-exponent-with-an-outside-cube"></a>

### What can a single outside cube force at large even-term exponent?

- **Setting** · Take primitive signed a^q+b^p+c³=0 with b even, q≥11 prime and p an odd prime distinct from 3,q.

**Conclusion under these assumptions**

Above a computable P(q), 3q divides b, a²≡1 modulo 9 and c^(q−1)≡1 modulo q². If p has a power congruent to −1 modulo 3q then p does not divide ac.

**Argument**

Apply cubic modularity, the trace at 2 and the local unit congruences to the lowered space.

**Why it mattered in the search**

Missing either outside prime from b gives an effective bound on the moving exponent in this family.

**What this argument left unresolved**

The reducible branch satisfying the divisibilities and the exponents below the cutoff remain.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S019](../sources/s001.md#s019) [S029](../sources/s001.md#s029) [S085](../sources/s076.md#s085) [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S111](../sources/s076.md#s111) [S129](../sources/s076.md#s129) [S131](../sources/s076.md#s131) [S138](../sources/s076.md#s138) [S146](../sources/s076.md#s146) [S154](../sources/s151.md#s154) [S193](../sources/s151.md#s193) [S212](../sources/s151.md#s212) [S286](../sources/s226.md#s286) [S523](../sources/s451.md#s523) [S646](../sources/s601.md#s646) [S701](../sources/s676.md#s701) [S733](../sources/s676.md#s733) [S798](../sources/s751.md#s798) [S826](../sources/s826.md#s826)

[Catalogue entry](../../research/catalogue/part-08.md#a-bound-on-the-even-exponent-with-an-outside-cube) · [Related note](../../proofs/HilbertSources.md) · [Source record (JSON)](../records/a-bound-on-the-even-exponent-with-an-outside-cube.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [HilbertSources.md](../../proofs/HilbertSources.md#an-effective-even-exponent-bound-with-an-outside-cube) — Above a computable P(q), 3q divides b, a²≡1 modulo 9 and c^(q−1)≡1 modulo q². If p has a power congruent to −1 modulo 3q then p does not divide ac.

</details>

<a name="a-bound-when-the-outside-primes-divide-opposite-bases"></a>

### When do crossed divisibilities bound the even exponent effectively?

- **Setting** · Let q&gt;r≥5 be primes in a primitive signed a^q+b^p+c^r=0 with b even.
- **Additional condition** · Assume r divides a, q divides c, p is a prime distinct from q,r, and either q≡−1 modulo r, or q≢1 modulo r and q does not divide the computable integer U(r) in the proof.

**Conclusion under these assumptions**

There is a computable bound p≤P(q,r) under those hypotheses, with no further restriction on base support.

**Argument**

Combine the nonordinary reduction of a smaller Jacobian, the finite-flat character test and the forced trace at 2.

**Why it mattered in the search**

This bounds the even exponent across unbounded bases in a specified moving-signature family.

**What this argument left unresolved**

The bound has not been evaluated. Crossed divisors and the outside congruence are additional hypotheses.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S019](../sources/s001.md#s019) [S029](../sources/s001.md#s029) [S085](../sources/s076.md#s085) [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S111](../sources/s076.md#s111) [S129](../sources/s076.md#s129) [S131](../sources/s076.md#s131) [S138](../sources/s076.md#s138) [S146](../sources/s076.md#s146) [S154](../sources/s151.md#s154) [S193](../sources/s151.md#s193) [S212](../sources/s151.md#s212) [S286](../sources/s226.md#s286) [S523](../sources/s451.md#s523) [S646](../sources/s601.md#s646) [S701](../sources/s676.md#s701) [S733](../sources/s676.md#s733) [S798](../sources/s751.md#s798) [S826](../sources/s826.md#s826)

[Catalogue entry](../../research/catalogue/part-08.md#a-bound-when-the-outside-primes-divide-opposite-bases) · [Related note](../../proofs/HilbertSources.md) · [Source record (JSON)](../records/a-bound-when-the-outside-primes-divide-opposite-bases.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [HilbertSources.md](../../proofs/HilbertSources.md#a-bound-when-each-outside-prime-divides-the-opposite-base) — There is a computable bound p≤P(q,r) under those hypotheses, with no further restriction on base support.

</details>

<a name="the-two-boundary-forms-at-the-even-prime"></a>

### Can the two trivial-solution CM comparison forms survive the place above 2?

- **Setting** · Write a primitive equality with distinct odd prime exponents as a^q+b^p+c^r=0, b even and q&gt;r.

**Conclusion under these assumptions**

A residual match to either specified boundary form forces p to divide its explicit positive integer depending only on q,r.

**Argument**

Compute the trace of the actual local fibre at the forced prime 2 and take norms of the differences from the two boundary traces.

**Why it mattered in the search**

For each fixed outside pair, both CM forms are excluded apart from finitely many computable p. For (5,3) the integers are 25 and 24.

**What this argument left unresolved**

Other forms and reducible representations require separate arguments.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S019](../sources/s001.md#s019) [S029](../sources/s001.md#s029) [S085](../sources/s076.md#s085) [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S111](../sources/s076.md#s111) [S129](../sources/s076.md#s129) [S131](../sources/s076.md#s131) [S138](../sources/s076.md#s138) [S146](../sources/s076.md#s146) [S154](../sources/s151.md#s154) [S193](../sources/s151.md#s193) [S212](../sources/s151.md#s212) [S286](../sources/s226.md#s286) [S523](../sources/s451.md#s523) [S646](../sources/s601.md#s646) [S701](../sources/s676.md#s701) [S733](../sources/s676.md#s733) [S798](../sources/s751.md#s798) [S826](../sources/s826.md#s826)

[Catalogue entry](../../research/catalogue/part-08.md#the-two-boundary-forms-at-the-even-prime) · [Related note](../../proofs/HilbertSources.md) · [Source record (JSON)](../records/the-two-boundary-forms-at-the-even-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [HilbertSources.md](../../proofs/HilbertSources.md#the-two-boundary-traces-at-the-forced-prime-2) — A residual match to either specified boundary form forces p to divide its explicit positive integer depending only on q,r.

</details>

<a name="two-cm-forms-at-the-middle-exponent"></a>

### Can local inertia at the middle exponent distinguish the two boundary CM forms?

- **Setting** · Take a primitive signed sum with primes q&gt;r&gt;2 on the outside terms and odd prime p in the middle.
- **Additional condition** · Assume p divides the middle base and p^h≡−1 modulo qr for some h≥1.

**Conclusion under these assumptions**

At each coefficient prime over p, the residual plus representation differs from both boundary CM representations.

**Argument**

Compare the toric inertia characters near the cusp with the inertial characters of the two CM forms.

**Why it mattered in the search**

This excludes both trivial-solution matches even with arbitrary multiplicity of p in the middle base.

**What this argument left unresolved**

Other middle primes, other forms and bases prime to p remain possible.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S019](../sources/s001.md#s019) [S029](../sources/s001.md#s029) [S085](../sources/s076.md#s085) [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S111](../sources/s076.md#s111) [S129](../sources/s076.md#s129) [S131](../sources/s076.md#s131) [S138](../sources/s076.md#s138) [S146](../sources/s076.md#s146) [S154](../sources/s151.md#s154) [S193](../sources/s151.md#s193) [S212](../sources/s151.md#s212) [S286](../sources/s226.md#s286) [S523](../sources/s451.md#s523) [S646](../sources/s601.md#s646) [S701](../sources/s676.md#s701) [S733](../sources/s676.md#s733) [S798](../sources/s751.md#s798) [S826](../sources/s826.md#s826)

[Catalogue entry](../../research/catalogue/part-08.md#two-cm-forms-at-the-middle-exponent) · [Related note](../../proofs/HilbertSources.md) · [Source record (JSON)](../records/two-cm-forms-at-the-middle-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [HilbertSources.md](../../proofs/HilbertSources.md#the-two-cm-boundary-forms-at-the-middle-exponent) — At each coefficient prime over p, the residual plus representation differs from both boundary CM representations.

</details>

<a name="what-the-two-modular-comparisons-exclude"></a>

### Which sign conditions must two lowered forms satisfy on the same Frey curve?

- **Setting** · Use a primitive A^r+B^s=C^u=H with bases greater than one, distinct primes r,s≥5 and u≥3.

**Conclusion under these assumptions**

At retained odd primes outside C the signs in both characteristics must come from one square class D=H or −H, via the specified Legendre symbols from A and B.

**Argument**

Normalize the same Frey model for both residual characteristics and compare its multiplicative split signs and the traces at common good primes.

**Why it mattered in the search**

Pairs can fail the common sign test even when each form passes its own comparisons.

**What this argument left unresolved**

Other pairs pass the joint signs and tested traces at arbitrarily large levels. A contradiction for every possible pair remains open.

**Possible sources in related files** · [S109](../sources/s076.md#s109) [S178](../sources/s151.md#s178) [S271](../sources/s226.md#s271) [S331](../sources/s301.md#s331) [S346](../sources/s301.md#s346) [S429](../sources/s376.md#s429) [S470](../sources/s451.md#s470) [S482](../sources/s451.md#s482) [S539](../sources/s526.md#s539) [S629](../sources/s601.md#s629) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-09.md#what-the-two-modular-comparisons-exclude) · [Related note](../../proofs/JointFreyComparisons.md) · [Source record (JSON)](../records/what-the-two-modular-comparisons-exclude.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [JointFreyComparisons.md](../../proofs/JointFreyComparisons.md) — At retained odd primes outside C the signs in both characteristics must come from one square class D=H or −H, via the specified Legendre symbols from A and B.

</details>

<a name="level-135-quintic-base-restrictions"></a>

### What does the level-135 branch force on the quintic base?

- **Setting** · Take a primitive positive A³+B⁵=C^p with p≥11 prime.
- **Additional condition** · Assume 15 divides A.

**Conclusion under these assumptions**

Then 30 divides A, p does not divide C, B has no prime factor 7 or 13 modulo 15, and p dividing B requires p≡−1 modulo 15.

**Argument**

Use the mod-3 and mod-5 comparisons and split signs at actual divisors of the quintic base.

**Why it mattered in the search**

The permitted quintic bases have density zero in this divisibility branch.

**What this argument left unresolved**

Even within this signature, density zero permits infinitely many possible B and leaves their equality unresolved.

**Possible sources in related files** · [S103](../sources/s076.md#s103) [S251](../sources/s226.md#s251) [S253](../sources/s226.md#s253) [S338](../sources/s301.md#s338) [S480](../sources/s451.md#s480) [S523](../sources/s451.md#s523) [S691](../sources/s676.md#s691) [S808](../sources/s751.md#s808)

[Catalogue entry](../../research/catalogue/part-11.md#varying-the-right-exponent) · [Related note](../../proofs/Level135.md) · [Source record (JSON)](../records/level-135-quintic-base-restrictions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [Level135.md](../../proofs/Level135.md#prime-divisors-of-the-quintic-base) — Then 30 divides A, p does not divide C, B has no prime factor 7 or 13 modulo 15, and p dividing B requires p≡−1 modulo 15.

</details>

<a name="exponent-labels-in-one-modular-degree"></a>

### Do the prime exponents force a common divisor of the Frey modular degree?

- **Setting** · Start with one primitive positive equality X+Y=H, with terms Uᵢ^eᵢ and reduced labels eᵢ each 4 or an odd prime. The Frey curve y²=x(x−X)(x+Y) has conductor N. Write δ for the degree of the modular parametrization from X₀(N) to its optimal elliptic curve. Allow every placement, all repeated labels and arbitrary prime factors and multiplicities.
- **Input** · At each odd prime ℓ dividing a base Uᵢ, the minimal discriminant valuation of this curve is 2eᵢvℓ(Uᵢ). For an even term with prime label p≥5 the sum of 1+vₚ(vℓ(Uᵢ)) over its odd base primes already bounds vₚ(δ) from below. [ModularDegree.md](../../proofs/ModularDegree.md)
- **Input** · For each p≥5 the equality supplies an odd prime whose valuation in XYH is indivisible by p. That prime may equal p. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection)

**Conclusion under these assumptions**

For each prime label p≥5, vₚ(δ) is at least the sum of 1+vₚ(vℓ(Uᵢ)) over every term with eᵢ=p and every odd prime ℓ dividing its base. All these inequalities hold for the same δ.

**Argument**

Use the valuation product for the same positive sum. Primitivity makes the base supports disjoint and vℓ(XYH)=p vℓ(Uᵢ) for every odd ℓ dividing a p-labelled base. The even power supplies 8 dividing XYH. Different labels may use different Shimura discriminants.

**Why it mattered in the search**

The labelled valuations contribute simultaneously to the same optimal degree at every height. The result adds odd terms, repeated labels and sparse supports to the even-term theorem.

**What this argument left unresolved**

The size of the entire divisor is at most δ^η for each η&gt;0 at effectively large conductor. No independent upper valuation on this same degree contradicts the lower bound here. No individual eigenform of the summed precision or new exclusion of a three-power equality follows.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S005](../sources/s001.md#s005) [S128](../sources/s076.md#s128) [S137](../sources/s076.md#s137) [S147](../sources/s076.md#s147) [S151](../sources/s151.md#s151) [S164](../sources/s151.md#s164) [S165](../sources/s151.md#s165) [S166](../sources/s151.md#s166) [S178](../sources/s151.md#s178) [S184](../sources/s151.md#s184) [S272](../sources/s226.md#s272) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S307](../sources/s301.md#s307) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S332](../sources/s301.md#s332) [S442](../sources/s376.md#s442) [S465](../sources/s451.md#s465) [S484](../sources/s451.md#s484) [S485](../sources/s451.md#s485) [S487](../sources/s451.md#s487) [S538](../sources/s526.md#s538) [S539](../sources/s526.md#s539) [S595](../sources/s526.md#s595) [S613](../sources/s601.md#s613) [S651](../sources/s601.md#s651) [S715](../sources/s676.md#s715) [S734](../sources/s676.md#s734) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S803](../sources/s751.md#s803) [S838](../sources/s826.md#s838)

[Catalogue entry](../../research/catalogue/part-08.md#all-prime-labels-in-one-modular-degree) · [Related note](../../proofs/ModularDegree.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/exponent-labels-in-one-modular-degree.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ModularDegree.md](../../proofs/ModularDegree.md) — Proves the contribution from the even term when its exponent is a prime at least five, using component groups and admissible pairs of primes. Powers of two contribute an empty product over odd divisors.
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection) — Gives an odd prime with indivisible valuation for each p≥5 and irreducibility of the actual p-torsion. This does not prescribe a second prime or the parity of the other support.
- **Written argument · claim** · [ModularDegree.md](../../proofs/ModularDegree.md#all-prime-labels-in-the-classical-modular-degree) — The prime-to-six valuation product gives the simultaneous bound for every eligible label and every placement, with arbitrary multiplicities. It counts odd primes, including ℓ=p. The proof separately compares the size of the divisor and the degree.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.frey_component_product` — Valuation of a product of 2p times the base multiplicities on a finite support. The new component and parity lemmas are recorded with the stronger valuation-product result.

Recorded checks from the repository root

```sh
ssh len 'cd /opt/lean/physlib && /opt/lean/bin/lake env /opt/lean/bin/lean -j1 --stdin' < lean/ThreePowers.lean
```

</details>

**Uses**

- [Which product of the odd-prime multiplicities of a primitive sum divides its classical modular degree?](modular.md#prime-to-six-valuation-product-in-the-modular-degree)

**Extends**

- [How much of the even prime exponent must divide the optimal modular degree?](modular.md#the-even-exponent-in-the-classical-modular-degree)

**See also**

- [Which residual Galois images can occur on the classical Frey curve?](division.md#full-galois-image-for-the-classical-frey-curve)
- [Do the three powers restrict congruences at the Frey curve’s own level?](modular.md#full-level-frey-congruence-primes)

<a name="finiteness-when-one-lowered-form-has-bounded-trace-degree"></a>

### Can a minimal-level target have bounded trace degree as the even exponent grows?

- **Setting** · Let B^p be the even term with p≥5 prime.
- **Additional condition** · For the trace bound assume 3 divides B. For fixed-pair finiteness take distinct odd-term primes d,e≥7 and a fixed trace-degree bound D.
- **Input** · For the fixed-pair conclusion, large p forces 3 to divide B. [OutsidePowerPrimes.md](../../proofs/OutsidePowerPrimes.md#arbitrary-multiplicities-in-the-even-base)

**Conclusion under these assumptions**

Every matching minimal-level form has degree of a₃ at least log(p)/log(4+2√3). For the fixed outside pair only finitely many equalities admit even one such form of trace degree at most D.

**Argument**

Compare the removed-prime trace at 3 to the weight-two bound and take the integer norm. Use eventual divisibility by 3 and fixed-signature finiteness.

**Why it mattered in the search**

A uniform bound for one matching trace per equality would yield fixed-pair finiteness across p.

**What this argument left unresolved**

The dimensions of the moving newspaces can grow. The equality has not supplied that upper bound.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S004](../sources/s001.md#s004) [S005](../sources/s001.md#s005) [S043](../sources/s001.md#s043) [S103](../sources/s076.md#s103) [S128](../sources/s076.md#s128) [S146](../sources/s076.md#s146) [S147](../sources/s076.md#s147) [S165](../sources/s151.md#s165) [S166](../sources/s151.md#s166) [S178](../sources/s151.md#s178) [S184](../sources/s151.md#s184) [S249](../sources/s226.md#s249) [S272](../sources/s226.md#s272) [S282](../sources/s226.md#s282) [S291](../sources/s226.md#s291) [S307](../sources/s301.md#s307) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S484](../sources/s451.md#s484) [S485](../sources/s451.md#s485) [S487](../sources/s451.md#s487) [S538](../sources/s526.md#s538) [S595](../sources/s526.md#s595) [S651](../sources/s601.md#s651) [S715](../sources/s676.md#s715) [S733](../sources/s676.md#s733) [S734](../sources/s676.md#s734) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S771](../sources/s751.md#s771) [S798](../sources/s751.md#s798) [S830](../sources/s826.md#s830) [S838](../sources/s826.md#s838)

[Catalogue entry](../../research/catalogue/part-08.md#finiteness-when-one-lowered-form-has-bounded-trace-degree) · [Related note](../../proofs/ModularDegree.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/finiteness-when-one-lowered-form-has-bounded-trace-degree.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ModularDegree.md](../../proofs/ModularDegree.md#what-one-lowered-eigenform-detects) — Every matching minimal-level form has degree of a₃ at least log(p)/log(4+2√3). For the fixed outside pair only finitely many equalities admit even one such form of trace degree at most D.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.removed_three_trace_degree` — The norm and conjugate estimates imply the trace-degree inequality.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

<a name="precision-of-a-single-lowered-eigenform"></a>

### What limits the precision of a congruence to a single lower-level eigenform?

- **Setting** · Take the Frey form of a primitive equality with even term B^p, p≥5 prime. Assume congruence to a weight-two newform of trivial character away from p and both levels modulo λ^m, λ above p.
- **Additional condition** · Let q be an odd prime of B omitted from the target level.

**Conclusion under these assumptions**

With v&#95;λ(λ)=1 one has m/v&#95;λ(p)≤1+v&#95;p(v&#95;q(B)) at every such q.

**Argument**

Read tame inertia on the Frey curve at q≠p and use the finite-flat test at q=p. Compare with the aggregate congruence supplied by the modular degree.

**Why it mattered in the search**

Even a large total congruence exponent need not supply the precision required from one eigenform.

**What this argument left unresolved**

The estimate gives an upper bound for one form. It supplies no upper bound for the total modular degree.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S005](../sources/s001.md#s005) [S128](../sources/s076.md#s128) [S147](../sources/s076.md#s147) [S165](../sources/s151.md#s165) [S166](../sources/s151.md#s166) [S178](../sources/s151.md#s178) [S184](../sources/s151.md#s184) [S272](../sources/s226.md#s272) [S291](../sources/s226.md#s291) [S307](../sources/s301.md#s307) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S484](../sources/s451.md#s484) [S485](../sources/s451.md#s485) [S487](../sources/s451.md#s487) [S538](../sources/s526.md#s538) [S595](../sources/s526.md#s595) [S651](../sources/s601.md#s651) [S715](../sources/s676.md#s715) [S734](../sources/s676.md#s734) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S838](../sources/s826.md#s838)

[Catalogue entry](../../research/catalogue/part-08.md#finiteness-when-one-lowered-form-has-bounded-trace-degree) · [Related note](../../proofs/ModularDegree.md) · [Source record (JSON)](../records/precision-of-a-single-lowered-eigenform.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ModularDegree.md](../../proofs/ModularDegree.md#what-one-lowered-eigenform-detects) — With v&#95;λ(λ)=1 one has m/v&#95;λ(p)≤1+v&#95;p(v&#95;q(B)) at every such q.

</details>

**See also**

- [How much of the even prime exponent must divide the optimal modular degree?](modular.md#the-even-exponent-in-the-classical-modular-degree)

<a name="prime-to-six-valuation-product-in-the-modular-degree"></a>

### Which product of the odd-prime multiplicities of a primitive sum divides its classical modular degree?

- **Setting** · X,Y,H are positive integers, X+Y=H and gcd(X,Y)=1. Set T=XYH, E: y²=x(x−X)(x+Y), N its conductor and δ the classical optimal modular degree of its rational isogeny class.
- **Additional condition** · Assume 8 divides T for the general additive statement. Every primitive equality of three powers of exponents at least three supplies this condition through its unique even term.
- **Input** · For every p≥5, E&#91;p&#93; is irreducible and there is an odd w dividing T with p not dividing v&#95;w(T). [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection)

**Conclusion under these assumptions**

The largest divisor J prime to six of the product of vℓ(T) over all odd primes ℓ dividing T divides δ. For each η&gt;0, J≤δ^η once N exceeds an effective threshold depending only on η.

**Argument**

Use Pastén's two-prime comparison with one prime of zero valuation. For a positive support of even size keep one contributor on the level side. Functoriality gives multiplication by the intermediate modular degree on its component cokernel, which is cyclic with the full p-primary order. For the size comparison bound J by the divisor count of the minimal discriminant and apply the classical case of Pastén's Theorem 7.6.

**Why it mattered in the search**

The theorem gives an exact divisibility on one curve even when the only available odd witness for a characteristic p is p itself. Three-power presentations specify simultaneous prime factors of this integer.

**What this argument left unresolved**

The guaranteed integer can occupy an arbitrarily small fraction of log δ at growing conductor in the precise sense of the upper estimate. The comparison supplies neither a height cutoff nor an incompatible upper p-valuation for actual three-power equalities.

**Sources cited in the record** · [S166](../sources/s151.md#s166)

[Read the note](../../proofs/ModularDegree.md#all-prime-labels-in-the-classical-modular-degree) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/prime-to-six-valuation-product-in-the-modular-degree.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ModularDegree.md](../../proofs/ModularDegree.md#all-prime-labels-in-the-classical-modular-degree) — Proves the divisibility and the effective estimate log J &lt; 7.49 log δ / log log N at sufficiently large N, independently of the supports. Includes nonsplit multiplicative reduction, q=p and both parities of the switched set.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1705.09251v4#page=30>) — H. Pastén, Proposition 6.13 and proof of Lemma 6.14, including the Eisenstein action at a prime exactly dividing the complementary level. Section 3 defines the optimal degree. Equation (16) and Theorem 7.6 give the quantitative size comparison.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.shimura_component_cokernel_order` — For additive groups, a map annihilating the image of f sends each element to one of order dividing d when f composed with g acts by multiplication by d. Applied to a generator of the cyclic component cokernel.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.shimura_degree_all_contributions` — Derives the complete support sum from the equality for even sets containing the zero witness and the level-side lower bound at an omitted prime, including empty support. The geometric and analytic inputs are written.

Recorded checks from the repository root

```sh
ssh len 'cd /opt/lean/physlib && /opt/lean/bin/lake env /opt/lean/bin/lean -j1 --stdin' < lean/ThreePowers.lean
```

</details>

**Uses**

- [Which residual Galois images can occur on the classical Frey curve?](division.md#full-galois-image-for-the-classical-frey-curve)

**Extends**

- [How much of the even prime exponent must divide the optimal modular degree?](modular.md#the-even-exponent-in-the-classical-modular-degree)

<a name="primitive-triples-reached-by-rational-2-isogenies"></a>

### Which primitive triples can a chain of rational 2-isogenies reach?

- **Setting** · Take a primitive positive three-power equality X+Y=H. Normalize its root differences after each isogeny.

**Conclusion under these assumptions**

When H is a square there is one neighbor for each square summand, and otherwise there is none. A smaller neighbor requires odd square roots a,c of the summand and H. Its triple is ((c−a)²/4, ac, (c+a)²/4); it supplies descent precisely when these terms all retain exponents greater than two.

**Argument**

Compute the three quotients at the rational roots and test which roots of the quotients are rational. Use the theorem on differences of fourth powers to close the forward paths.

**Why it mattered in the search**

The calculation covers arbitrary chains of rational 2-isogenies and separates strict height descent from preservation of the powers.

**What this argument left unresolved**

The smaller neighbor can lose a power label. The other rational isogenies require the degree-three calculation.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S005](../sources/s001.md#s005) [S128](../sources/s076.md#s128) [S147](../sources/s076.md#s147) [S165](../sources/s151.md#s165) [S166](../sources/s151.md#s166) [S178](../sources/s151.md#s178) [S184](../sources/s151.md#s184) [S272](../sources/s226.md#s272) [S291](../sources/s226.md#s291) [S307](../sources/s301.md#s307) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S484](../sources/s451.md#s484) [S485](../sources/s451.md#s485) [S487](../sources/s451.md#s487) [S538](../sources/s526.md#s538) [S595](../sources/s526.md#s595) [S651](../sources/s601.md#s651) [S715](../sources/s676.md#s715) [S734](../sources/s676.md#s734) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S838](../sources/s826.md#s838)

[Catalogue entry](../../research/catalogue/part-08.md#primitive-triples-reached-by-rational-2-isogenies) · [Related note](../../proofs/ModularDegree.md) · [Source record (JSON)](../records/primitive-triples-reached-by-rational-2-isogenies.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ModularDegree.md](../../proofs/ModularDegree.md#all-full-rational-2-torsion-endpoints) — When H is a square there is one neighbor for each square summand, and otherwise there is none. A smaller neighbor requires odd square roots a,c of the summand and H. Its triple is ((c−a)²/4, ac, (c+a)²/4); it supplies descent precisely when these terms all retain exponents greater than two.

</details>

<a name="the-complete-test-for-rational-isogeny-descent"></a>

### What descent is possible in the entire rational isogeny class of a Frey curve?

- **Setting** · Take any primitive positive equality of three powers with independently reduced labels. Identify primitive root-difference triples up to quadratic twist and exchange of summands.

**Conclusion under these assumptions**

There is at most one strictly smaller triple in the rational isogeny class. The explicit degree-two and degree-three tests in the source decide whether that triple retains all three powers.

**Argument**

Parametrize the quotients with rational two-torsion, apply the degree-three height formula, and use the bound on rational cyclic subgroups to exhaust the endpoints.

**Why it mattered in the search**

A least-height counterexample must fail the relevant power-preserving descent test, with no restriction on the original prime support.

**What this argument left unresolved**

The existence of such an endpoint satisfying the power tests is not forced in general.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S005](../sources/s001.md#s005) [S128](../sources/s076.md#s128) [S147](../sources/s076.md#s147) [S165](../sources/s151.md#s165) [S166](../sources/s151.md#s166) [S178](../sources/s151.md#s178) [S184](../sources/s151.md#s184) [S272](../sources/s226.md#s272) [S291](../sources/s226.md#s291) [S307](../sources/s301.md#s307) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S484](../sources/s451.md#s484) [S485](../sources/s451.md#s485) [S487](../sources/s451.md#s487) [S538](../sources/s526.md#s538) [S595](../sources/s526.md#s595) [S651](../sources/s601.md#s651) [S715](../sources/s676.md#s715) [S734](../sources/s676.md#s734) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S838](../sources/s826.md#s838)

[Catalogue entry](../../research/catalogue/part-08.md#the-complete-test-for-rational-isogeny-descent) · [Related note](../../proofs/ModularDegree.md) · [Source record (JSON)](../records/the-complete-test-for-rational-isogeny-descent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ModularDegree.md](../../proofs/ModularDegree.md#the-degree-three-quotient-and-the-complete-rational-isogeny-test) — There is at most one strictly smaller triple in the rational isogeny class. The explicit degree-two and degree-three tests in the source decide whether that triple retains all three powers.

</details>

<a name="the-even-exponent-in-the-classical-modular-degree"></a>

### How much of the even prime exponent must divide the optimal modular degree?

- **Setting** · Use a primitive three-power equality with even term B^p, p≥5 prime. Allow arbitrary primes and multiplicities in B.

**Conclusion under these assumptions**

The p-adic valuation of the optimal modular degree is at least the sum over odd q dividing B of 1+v&#95;p(v&#95;q(B)), including q=p.

**Argument**

Compare parametrization degrees via local component groups and discriminant valuations on the Frey curve.

**Why it mattered in the search**

Each distinct odd base divisor contributes to the same global modular degree. The conclusion applies in either placement of the even term.

**What this argument left unresolved**

Actual two-power controls admit large degree ratios. A conflicting upper bound for the three-power case remains open.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S005](../sources/s001.md#s005) [S128](../sources/s076.md#s128) [S147](../sources/s076.md#s147) [S165](../sources/s151.md#s165) [S166](../sources/s151.md#s166) [S178](../sources/s151.md#s178) [S184](../sources/s151.md#s184) [S272](../sources/s226.md#s272) [S291](../sources/s226.md#s291) [S307](../sources/s301.md#s307) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S484](../sources/s451.md#s484) [S485](../sources/s451.md#s485) [S487](../sources/s451.md#s487) [S538](../sources/s526.md#s538) [S595](../sources/s526.md#s595) [S651](../sources/s601.md#s651) [S715](../sources/s676.md#s715) [S734](../sources/s676.md#s734) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S838](../sources/s826.md#s838)

[Catalogue entry](../../research/catalogue/part-08.md#the-even-exponent-in-the-classical-modular-degree) · [Related note](../../proofs/ModularDegree.md) · [Source record (JSON)](../records/the-even-exponent-in-the-classical-modular-degree.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ModularDegree.md](../../proofs/ModularDegree.md) — The p-adic valuation of the optimal modular degree is at least the sum over odd q dividing B of 1+v&#95;p(v&#95;q(B)), including q=p.

</details>

<a name="the-four-halves-determine-the-frey-mod-3-image"></a>

### How do rational halves of the marked point determine the Frey mod-3 action?

- **Setting** · Let X+Y=H be a primitive positive sum. The product determines a cube-free n and a marked point on y²=x³+16n².

**Conclusion under these assumptions**

The four order-three subgroups and the four halves of the marked point are isomorphic Galois sets, with corresponding fields of definition. For a Beal equality without a rational half the full image is GL₂(F₃).

**Argument**

Give explicit inverse maps between a subgroup generator’s abscissa and the tangent slope at a half, and compute the permutation action.

**Why it mattered in the search**

Halving and descent results now imply mod-3 irreducibility or full image across the exponent families specified in the catalogue.

**What this argument left unresolved**

The full-image branch itself remains possible, and a rational half requires the separate height and power tests.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S005](../sources/s001.md#s005) [S128](../sources/s076.md#s128) [S147](../sources/s076.md#s147) [S165](../sources/s151.md#s165) [S166](../sources/s151.md#s166) [S178](../sources/s151.md#s178) [S184](../sources/s151.md#s184) [S272](../sources/s226.md#s272) [S291](../sources/s226.md#s291) [S307](../sources/s301.md#s307) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S484](../sources/s451.md#s484) [S485](../sources/s451.md#s485) [S487](../sources/s451.md#s487) [S538](../sources/s526.md#s538) [S595](../sources/s526.md#s595) [S651](../sources/s601.md#s651) [S715](../sources/s676.md#s715) [S734](../sources/s676.md#s734) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S838](../sources/s826.md#s838)

[Catalogue entry](../../research/catalogue/part-08.md#the-four-halves-determine-the-frey-mod-3-image) · [Related note](../../proofs/ModularDegree.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/the-four-halves-determine-the-frey-mod-3-image.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ModularDegree.md](../../proofs/ModularDegree.md#the-four-frey-lines-and-the-four-marked-halves) — The four order-three subgroups and the four halves of the marked point are isomorphic Galois sets, with corresponding fields of definition. For a Beal equality without a rational half the full image is GL₂(F₃).
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.freyLineHalfRootsEquiv` — The equivalence of the two polynomial root sets is formalized.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

<a name="when-a-rational-3-isogeny-forces-descent"></a>

### When does minimality rule out a rational 3-isogeny?

- **Setting** · Start from a primitive counterexample of least height over all reduced signatures.
- **Additional condition** · The even term must be a cube or a power of two.

**Conclusion under these assumptions**

The classical Frey curve has irreducible 3-torsion under either condition, for arbitrary odd-term exponents and odd base support.

**Argument**

Use the coprime parametrization of a rational order-three subgroup and recover a smaller three-power equality or an impossible consecutive-power pair.

**Why it mattered in the search**

For an even cube this supplies the irreducibility needed by the modular degree lower bound at 3.

**What this argument left unresolved**

Other even terms require a different argument. On the irreducible branch a contradictory upper bound is still missing.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S005](../sources/s001.md#s005) [S128](../sources/s076.md#s128) [S147](../sources/s076.md#s147) [S165](../sources/s151.md#s165) [S166](../sources/s151.md#s166) [S178](../sources/s151.md#s178) [S184](../sources/s151.md#s184) [S272](../sources/s226.md#s272) [S291](../sources/s226.md#s291) [S307](../sources/s301.md#s307) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S484](../sources/s451.md#s484) [S485](../sources/s451.md#s485) [S487](../sources/s451.md#s487) [S538](../sources/s526.md#s538) [S595](../sources/s526.md#s595) [S651](../sources/s601.md#s651) [S715](../sources/s676.md#s715) [S734](../sources/s676.md#s734) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S838](../sources/s826.md#s838)

[Catalogue entry](../../research/catalogue/part-08.md#when-a-rational-3-isogeny-forces-descent) · [Related note](../../proofs/ModularDegree.md) · [Source record (JSON)](../records/when-a-rational-3-isogeny-forces-descent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ModularDegree.md](../../proofs/ModularDegree.md#descent-from-a-rational-3-isogeny) — The classical Frey curve has irreducible 3-torsion under either condition, for arbitrary odd-term exponents and odd base support.

</details>

<a name="pure-power-of-two-middle-base"></a>

### Can a pure power of two bound the even exponent for every fixed outside pair?

- **Setting** · Fix any integers d,e≥3 and a primitive signed equality with a,c odd and even middle base |b|=2^k, k≥1, exponent p≥3.

**Conclusion under these assumptions**

For each fixed d,e one can effectively bound p and both outside bases, including repeated exponents, cubes and fourth powers.

**Argument**

Write pk=de·j+i with 0≤i&lt;de. Use superelliptic height bounds on the finitely many equations over the dyadic rationals and recover the exact denominator from oddness.

**Why it mattered in the search**

This gives an effective finite search for every fixed outside pair when the only middle-base prime is 2.

**What this argument left unresolved**

No bound uniform in d,e or exclusion of all the finite survivors follows here.

**Possible sources in related files** · [S032](../sources/s001.md#s032) [S047](../sources/s001.md#s047) [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S105](../sources/s076.md#s105) [S111](../sources/s076.md#s111) [S138](../sources/s076.md#s138) [S146](../sources/s076.md#s146) [S154](../sources/s151.md#s154) [S206](../sources/s151.md#s206) [S212](../sources/s151.md#s212) [S221](../sources/s151.md#s221) [S474](../sources/s451.md#s474) [S567](../sources/s526.md#s567) [S798](../sources/s751.md#s798)

[Catalogue entry](../../research/catalogue/part-10.md#a-bound-for-the-exponent-on-the-even-base) · [Related note](../../proofs/ModularityBridge.md) · [Source record (JSON)](../records/pure-power-of-two-middle-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ModularityBridge.md](../../proofs/ModularityBridge.md#a-pure-power-of-two) — For each fixed d,e one can effectively bound p and both outside bases, including repeated exponents, cubes and fourth powers.

</details>

<a name="one-exceptional-prime-in-the-first-base"></a>

### Can a single exceptional prime in an outside base force a contradiction at all heights?

- **Setting** · Choose a prime p≥5 and nonzero h modulo p.
- **Additional condition** · Use one of the constructed primes q and A=q^i a^p with ir≡h modulo p in A^r+B^p=2^n.

**Conclusion under these assumptions**

Infinitely many q≡5 modulo 24 and 1 modulo p force p dividing a, p² dividing n, and 2^{p−1}≡1 modulo p². This excludes every such equality for a non-Wieferich p.

**Argument**

First force p to divide the dyadic exponent at q, then place q in the linear factor and apply cyclotomic reciprocity to the remaining ideal.

**Why it mattered in the search**

The excluded base shapes allow arbitrary further pth-power factors. Separate tests in the proof permit certain odd factors on the right.

**What this argument left unresolved**

The equality need not supply the designated singleton, its multiplicity, or the specified right support.

**Possible sources in related files** · [S011](../sources/s001.md#s011) [S157](../sources/s151.md#s157) [S178](../sources/s151.md#s178) [S331](../sources/s301.md#s331) [S473](../sources/s451.md#s473) [S725](../sources/s676.md#s725) [S729](../sources/s676.md#s729) [S818](../sources/s751.md#s818)

[Catalogue entry](../../research/catalogue/part-09.md#one-exceptional-prime-in-the-first-base) · [Related note](../../proofs/SingleFreyPrime.md) · [Source record (JSON)](../records/one-exceptional-prime-in-the-first-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SingleFreyPrime.md](../../proofs/SingleFreyPrime.md) — Infinitely many q≡5 modulo 24 and 1 modulo p force p dividing a, p² dividing n, and 2^{p−1}≡1 modulo p². This excludes every such equality for a non-Wieferich p.

</details>

<a name="a-height-bound-when-all-three-exponents-divide-the-even-base"></a>

### Can the even exponent be bounded when all three exponents divide the even base?

- **Setting** · Fix distinct primes d,e≥7, |B|=2^kL^m with L odd square-free and gcd(m,2de)=1, in a primitive signed equality.
- **Additional condition** · Require 2^k≥L^m for the upper bound.

**Conclusion under these assumptions**

The prime p has a computable bound depending only on d,e in this range, including dep dividing B. More generally the proved height inequality bounds p when the contributing part of the base has a fixed positive logarithmic share.

**Argument**

Use the same global isogeny to compare the finite toric contributions to Faltings height and the archimedean contribution from cancellation.

**Why it mattered in the search**

This handles arbitrary numbers of odd base divisors in the dyadically dominant branch.

**What this argument left unresolved**

The complementary primes can carry nearly all the height. An effective bound for p with arbitrary odd part is still missing.

**Possible sources in related files** · [S033](../sources/s001.md#s033) [S103](../sources/s076.md#s103) [S111](../sources/s076.md#s111) [S116](../sources/s076.md#s116) [S138](../sources/s076.md#s138) [S171](../sources/s151.md#s171) [S177](../sources/s151.md#s177) [S206](../sources/s151.md#s206) [S268](../sources/s226.md#s268) [S297](../sources/s226.md#s297) [S591](../sources/s526.md#s591) [S604](../sources/s601.md#s604) [S696](../sources/s676.md#s696) [S769](../sources/s751.md#s769) [S772](../sources/s751.md#s772) [S779](../sources/s751.md#s779)

[Catalogue entry](../../research/catalogue/part-10.md#a-height-bound-when-all-three-exponents-divide-the-even-base) · [Related note](../../proofs/ToricIsogenyHeight.md) · [Source record (JSON)](../records/a-height-bound-when-all-three-exponents-divide-the-even-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ToricIsogenyHeight.md](../../proofs/ToricIsogenyHeight.md) — The prime p has a computable bound depending only on d,e in this range, including dep dividing B. More generally the proved height inequality bounds p when the contributing part of the base has a fixed positive logarithmic share.

</details>

<a name="even-base-superelliptic-height-comparison"></a>

### Can the explicit superelliptic height bound contradict the cubic growth of the even base?

- **Setting** · Fix distinct primes d,e≥7. Take a primitive signed equality a^d+c^e=B^p with B positive and even and p a sufficiently large prime for d,e. All prime divisors and multiplicities are free. The two outside bases are units at every prime of B.
- **Additional condition** · The comparison uses x=a/α, y=c/β with arbitrary nonzero rational α,β and any admissible S in Theorem 2.1(ii). The automatic inequality is asserted for squarefree B. The divisor-count limit zero requires only that the larger outside power have squarefree base.
- **Input** · The equality forces log B≫p³, log max(|a|^d,|c|^e)≤(p+C)log B, and distinct primes in B up to X=10^(−6)p² of total log weight at least X/(4φ(de)). The threshold for unrestricted multiplicities can be ineffective and depends on the fixed pair. [ToricIsogenyHeight.md](../../proofs/ToricIsogenyHeight.md#forced-primes-up-to-the-square-of-the-exponent)

**Conclusion under these assumptions**

The published upper expression U for h(x) in every such presentation satisfies U≥rad(B)^(3d²e²)≥exp(c(d,e)p²), in both orders. Uniformly along any sequence with squarefree B it has h(x)/U→0. For the earlier exponent product V, with R=rad(|ac|B), limsup(log V/log R)≤1/2 for arbitrary multiplicities and log V/log R→0 if the larger outside power has squarefree base.

**Argument**

Apply the cited theorem to T^d−B^p/α^d. Each prime of B outside S occurs to its full contact in the coefficient numerator by primitivity. Multiply this cost with Q&#95;S and compare with the forced radical on the same equality. Compare the exponent product separately using R≥ω(R)!.

**Why it mattered in the search**

This comparison gives no bound on p for arbitrary even B. An independent support-uniform log B=o(p³) for the fixed outside pair would exclude large p and leave the finite cases for that pair.

**What this argument left unresolved**

An independent upper bound for the actual log B with smaller growth than the forced lower bound is missing. No primitive equality is excluded here. Per-pair finiteness would still leave small exponents, the infinitely many outside pairs, repeated exponents and the other reduced signatures.

**Sources cited in the record** · [S206](../sources/s151.md#s206)

[Read the note](../../proofs/ToricIsogenyHeight.md#testing-a-superelliptic-upper-bound-on-the-even-base) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/even-base-superelliptic-height-comparison.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ToricIsogenyHeight.md](../../proofs/ToricIsogenyHeight.md#testing-a-superelliptic-upper-bound-on-the-even-base) — Checks all constants in (2.9), the conversion to log B using the reduced denominator, the uniform squarefree-B control for arbitrary scalings, and the two divisor-product limits for each fixed outside pair.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.even_base_binomial_rescale, Beal.even_base_binomial_valuation` — Checks the rescaled signed equation and the rational-prime valuation bound for the constant coefficient.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=4>) — Theorem 2.1(ii), formula (2.9), bounds the logarithmic height of x in terms of coefficient height, support, field discriminant, degrees and the S-norm of the multiplier.

Recorded checks from the repository root

```sh
ssh len 'cd /opt/lean/mathlib && PATH=/opt/lean/bin:$PATH lake env lean -j1 --stdin' < lean/ThreePowers.lean
```

</details>

**Uses**

- [Must both outside primes divide the even base when its exponent grows?](support.md#both-outside-primes-divide-the-even-base-at-large-exponents)

**See also**

- [When can the exponents at all the base primes give a uniform height cutoff while the primes themselves vary?](support.md#height-from-three-prime-supports)
- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](strategy.md#height-bound-for-three-exact-powers)

<a name="finiteness-when-the-frey-variety-has-an-elliptic-quotient"></a>

### How often can the full plus factor admit an elliptic quotient?

- **Setting** · Fix distinct odd-term primes d,e≥7 and let the even power B^p have odd prime exponent and B&gt;1.
- **Additional condition** · Require the specialized full plus factor to have a geometric elliptic quotient.
- **Input** · At large p and fixed outside pair the reducible orientation and divisibility conclusions apply. [OutsidePowerPrimes.md](../../proofs/OutsidePowerPrimes.md#arbitrary-multiplicities-in-the-even-base)

**Conclusion under these assumptions**

Only finitely many primitive equalities with those outside primes can have the quotient as p varies.

**Argument**

Transfer the subgroup supplied by the equality through the indicated isogeny, then use the elliptic torsion bound and fixed-signature finiteness.

**Why it mattered in the search**

This eliminates the whole elliptic-quotient branch for every sufficiently large p with that fixed pair.

**What this argument left unresolved**

The outside-pair threshold includes an ineffective step. The existence of such a quotient for a general fibre remains open.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S033](../sources/s001.md#s033) [S043](../sources/s001.md#s043) [S103](../sources/s076.md#s103) [S111](../sources/s076.md#s111) [S116](../sources/s076.md#s116) [S138](../sources/s076.md#s138) [S146](../sources/s076.md#s146) [S171](../sources/s151.md#s171) [S177](../sources/s151.md#s177) [S206](../sources/s151.md#s206) [S249](../sources/s226.md#s249) [S268](../sources/s226.md#s268) [S282](../sources/s226.md#s282) [S297](../sources/s226.md#s297) [S591](../sources/s526.md#s591) [S604](../sources/s601.md#s604) [S696](../sources/s676.md#s696) [S733](../sources/s676.md#s733) [S769](../sources/s751.md#s769) [S771](../sources/s751.md#s771) [S772](../sources/s751.md#s772) [S779](../sources/s751.md#s779) [S798](../sources/s751.md#s798) [S830](../sources/s826.md#s830)

[Catalogue entry](../../research/catalogue/part-08.md#finiteness-when-the-frey-variety-has-an-elliptic-quotient) · [Related note](../../proofs/ToricIsogenyHeight.md) · [Source record (JSON)](../records/finiteness-when-the-frey-variety-has-an-elliptic-quotient.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ToricIsogenyHeight.md](../../proofs/ToricIsogenyHeight.md#torsion-on-elliptic-quotients) — Only finitely many primitive equalities with those outside primes can have the quotient as p varies.

</details>

<a name="bounded-exponent-dividing-the-cubic-target"></a>

### Can a large exponent divide the base of its own cubic target?

- **Setting** · Fix coprime positive cube-free a,b with (a,b)≠(1,1). Take signed nonzero x,y, gcd(ax,by)=1, ax³+by³=Zᵖ, Z&gt;1, with p≥5 prime. This includes every signed designation in a primitive Beal equality with those coefficients, independently of the other labels and the height.
- **Additional condition** · Assume p divides Z. All other prime factors and all multiplicities are unrestricted. The implication uses no extra perfect-power label on either companion.
- **Input** · Above the effective bound (41) and 163, the irreducible binary cubic with multiplier 1 supplies a global p-torsion isomorphism to a rational S-unit specialization in the same family at the truncated conductor, S the primes dividing 6ab. The curve has good reduction outside S. [annals.math.princeton.edu](<https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=27>)

**Conclusion under these assumptions**

With D=rad(6ab) and the effective absolute c of Bennett–Dahmen's Theorem 8.4, p≤max(163, exp(c D² log D)). Already for p≥7 dividing Z, a local isomorphism at p to the p-torsion of any permitted S-unit specialization is impossible. For fixed a,b there are only finitely many primitive heights on this branch.

**Argument**

The root −ax/y modulo p lifts to θ³=a²b. The same θ constructs a rational 2-torsion point on every good reference over Q&#95;p. Transfer the split Tate quotient Z/p to the good unramified twist by Raynaud, then use rational 2-torsion and the Hasse interval. Combine this local exclusion with Bennett–Dahmen and fixed-signature finiteness.

**Why it mattered in the search**

Eliminates every large target exponent dividing its own base at each fixed irreducible coefficient pair, including Z=pʲ and targets with further unbounded support. It applies to both signs, a unit companion coefficient, CM and non-CM references, and any of the three designated positions.

**What this argument left unresolved**

There is no effective maximum height here from fixed-signature finiteness. For p∤Z the finite-flat comparison at a target divisor over the residual characteristic is unavailable. A bound at that fixed coefficient pair for arbitrary Z, the reducible pair (1,1), and a cutoff across unbounded coefficient pairs need other inputs.

**Sources cited in the record** · [S009](../sources/s001.md#s009) [S769](../sources/s751.md#s769) [S798](../sources/s751.md#s798)

[Read the note](../../proofs/TwoFreyTargetPrimes.md#two-torsion-on-every-permitted-reference) · [Computation (supporting steps)](../../scripts/verify_two_frey_target_primes.py) · [Source record (JSON)](../records/bounded-exponent-dividing-the-cubic-target.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TwoFreyTargetPrimes.md](../../proofs/TwoFreyTargetPrimes.md#two-torsion-on-every-permitted-reference) — Proves the local exclusion at every p≥7 on this branch, the effective bound (including the smaller primes), and finite heights by the fixed-signature theorem. The unramified twist is taken on both modules. The geometric p-torsion of its good special fibre maps bijectively onto the p constant points.
- **Computation · support** · [verify_two_frey_target_primes.py](../../scripts/verify_two_frey_target_primes.py) — Computes the resultant of the three reference 2-torsion roots, its discriminant, the invariants of the two models and the strict Hasse comparison symbolically.
  - Generic integral polynomial identities, including all reference parameters and the Hasse inequality for p=k+7, k≥0.
- **Reference** · [numdam.org](<https://www.numdam.org/article/BSMF_1974__102__241_0.pdf#page=29>) — Raynaud, Corollary 3.3.6 extends the generic surjection between the indicated finite flat models with flat cokernel at absolute ramification index 1&lt;p−1.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville, Theorem 2 applies to each fixed signature (3,3,p), p&gt;3, and fixed a,b.

Recorded checks from the repository root

```sh
uv run --with sympy python -B scripts/verify_two_frey_target_primes.py
```

</details>

**Extends**

- [Can the two Frey curves rule out a global match at large target exponents?](cubes.md#two-frey-curves-at-primes-of-the-cubic-target)

**See also**

- [Do the cube-free parts of two terms suffice for finiteness?](cubes.md#finiteness-at-two-fixed-cube-free-parts)

<a name="pairing-at-two-for-the-even-target"></a>

### Can the prime 2 bound the exponent on the even term?

- **Setting** · In a primitive positive equality of three nonunit powers with independently reduced labels (4 or an odd prime), exactly one term is even. Make that term the positive target Zᵉ and put signs on the other two terms to obtain ax³+by³=Zᵉ. Then Z is even, a,b are coprime positive odd cube-free integers, gcd(ax,by)=1, and the absolute values of both odd terms are powers with their original labels.
- **Additional condition** · Fix the pair (a,b) other than (1,1), and take e=p≥5 prime. Every placement, both companion labels, and all bases and multiplicities may vary. Divisibility of Z by p or by 3 is unrestricted.
- **Input** · For sufficiently large p at this pair, Bennett–Dahmen supply a global p-torsion isomorphism to a rational specialization at a nonzero S-unit value of the same cubic, at the required twist and conductor. S consists of the primes dividing 6ab. [FixedCompanionCubes.md](../../proofs/FixedCompanionCubes.md#the-actual-comparison)
- **Input** · For even Z the cubic curve has v₂(j)=8−2p v₂(Z), giving projective inertia of order divisible by p at 2. If p divides Z, the target-prime theorem already gives an effective bound for p at this pair. [TwoFreyTargetPrimes.md](../../proofs/TwoFreyTargetPrimes.md)

**Proposed statement left undecided**

For every fixed pair of coprime odd positive cube-free integers a,b other than (1,1), there is a computable P₂(a,b) such that every primitive three-power equality in the setting with even target Zᵖ has p≤P₂(a,b).

**What was tried**

Normalize the integral cubic reference coordinates to primitive Thue–Mahler solutions, keeping common scaling twists, allowed family twists and the exact conductor. Restrict to references with a pole of j at 2. Compare the splitting and Tate data at 2 and the possible Weil-pairing multipliers at all primes in S for the same cubic isomorphism. Retain the odd terms' actual power labels and the full dyadic target depth.

**Why it mattered in the search**

A bound would give finitely many heights for every fixed pair of cube-free parts on the odd terms, across every reduced label on the even term. At label 3 the cube-free part of the product is ab. Each fixed label of at least 4 gives a fixed generalized Fermat signature (3,3,e). Isolated heights and varying odd cube-free parts would still require new arguments.

**What this argument left unresolved**

For p prime to Z the comparison still needs a consequence of the third global power that excludes each surviving reference. Even the fixed reference at (−1,1) for a=5,b=37 passes the local multiplier tests for unbounded primes with arbitrarily deep local powers at 2. Its controls fail the global target power and are distinguished from the reference at their defect prime. This does not settle the proposed exponent bound. The existing result covers p dividing Z, and the construction leaves the additional conditions when 3 divides Z or an odd companion is a fourth power.

**Sources cited in the record** · [S063](../sources/s001.md#s063)

[Catalogue entry](../../research/catalogue/part-06.md#the-weil-pairing-at-two-for-the-even-target) · [Related note](../../proofs/TwoFreyTargetPrimes.md) · [Computation (supporting steps)](../../scripts/verify_even_cubic_pairing.py) · [Source record (JSON)](../records/pairing-at-two-for-the-even-target.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [TwoFreyTargetPrimes.md](../../proofs/TwoFreyTargetPrimes.md#the-two-tate-parameters) — Computes the actual j-invariant, splitting character and Tate class at target divisors including 2. The local exponent exclusion at p requires p to divide Z.
- **Written argument · support** · [JointMultiplicities.md](../../proofs/JointMultiplicities.md#why-one-isomorphism-constrains-three-primes) — At a common multiplicative prime distinct from p where inertia has order divisible by p, comparison of discriminant valuations constrains the multiplier square class. Applying it to a surviving cubic reference requires identifying its splitting twist and local type.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2207.14492>) — Gherga–Siksek give an algorithm to solve Thue–Mahler equations for fixed data. Applying it to the primitive parameters leaves the conductor, twists and global torsion comparison to be tested.
- **Written argument · support** · [FixedCompanionCubes.md](../../proofs/FixedCompanionCubes.md#a-nonaxis-rational-comparison) — The earlier nonaxis controls can pass the tests when the designated target is a unit at 2. Their integral dyadic j-invariant prevents them from matching this even target at large p.
- **Written argument · support** · [EvenCubicPairing.md](../../proofs/EvenCubicPairing.md#normalization-and-the-exact-dyadic-test) — Finite primitive Thue–Mahler menu with common S-supported scaling twists. For a reference pole of primitive depth h≥5 at the correct conductor the dyadic test requires the same splitting character and p∤h−4. In that case the local modules match with forced multiplier &#91;4−h&#93; independent of the actual target depth.
- **Written argument · support** · [EvenCubicPairing.md](../../proofs/EvenCubicPairing.md#a-reference-passing-at-every-tested-place) — For infinitely many fixed pairs (including (5,37)), the same non-CM reference admits multiplier one at all primes of 6ab and at the residual prime for primitive two-power controls with unbounded independent labels and every dyadic base depth. The controls have a local target power at each tested prime and a separate global defect.
- **Computation · support** · [verify_even_cubic_pairing.py](../../scripts/verify_even_cubic_pairing.py) — Checks exact prime multipliers, both powers, gcd, full target depths 173,346,173, determinant one, congruences at 3,5,37 and p, and v₁₇(W)=1. PARI checks reference conductor 1848150 and local reduction on both curves. The explicit p³ congruence certifies the p-adic unit power. The further p-torsion neighbourhood is qualitative.
  - (a,b,r,s,p,w)=(5,37,5,7,173,17), the three positive additive placements, with dyadic base depths 1,2,1.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_even_cubic_pairing.py
```

</details>

**Extends**

- [Can the two Frey curves rule out a global match at large target exponents?](cubes.md#two-frey-curves-at-primes-of-the-cubic-target)

**See also**

- [Can a large exponent divide the base of its own cubic target?](modular.md#bounded-exponent-dividing-the-cubic-target)
- [Do the cube-free parts of two terms suffice for finiteness?](cubes.md#finiteness-at-two-fixed-cube-free-parts)

<a name="exclusions-from-entire-spaces-of-modular-forms"></a>

### Can an entire lowered newspace be eliminated without prescribing the second outside base?

- **Setting** · Take a primitive positive A^r+B^s=2^n with A,B&gt;1, r≥3 and prime s≥7.
- **Additional condition** · Assume A=23^i a^s for i≥0.

**Conclusion under these assumptions**

No equality of that shape exists at any height. The second base and all of its prime multiplicities are unrestricted.

**Argument**

When 23 remains, test the complete newspaces at levels 23 and 46, their coefficients through the Sturm bound and irreducibility. Otherwise use the odd cofactor of two sth powers.

**Why it mattered in the search**

This eliminates all comparison forms for the stated levels. The source also gives joint exclusions for explicit pairs of retained-prime supports.

**What this argument left unresolved**

At larger moving levels genuine comparisons can satisfy all the tested signs and small traces. Their prime supports are not forced into those fixed spaces.

**Possible sources in related files** · [S259](../sources/s226.md#s259) [S331](../sources/s301.md#s331) [S461](../sources/s451.md#s461) [S589](../sources/s526.md#s589) [S619](../sources/s601.md#s619) [S805](../sources/s751.md#s805) [S806](../sources/s751.md#s806) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-09.md#exclusions-from-entire-spaces-of-modular-forms) · [Related note](../../proofs/WholeFreySpaces.md) · [Source record (JSON)](../records/exclusions-from-entire-spaces-of-modular-forms.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [WholeFreySpaces.md](../../proofs/WholeFreySpaces.md#the-six-exact-newspaces) — No equality of that shape exists at any height. The second base and all of its prime multiplicities are unrestricted.

</details>
