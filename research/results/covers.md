# Covers, conics and rational points

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

Passing to a covering curve preserves specified data from the equality. A point on a quotient may lose some of those conditions. These records spell out the difference between constructing a map, bounding its image and excluding a lift.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Can both quartic targets have global CM comparisons at large labels?](#large-projective-image-at-a-quartic-height-target) · proved
- [What do two mixed CM comparisons force on the original equality?](#nonsplit-image-required-for-mixed-cm-comparisons) · proved
- [Must both mixed comparisons share a field of 2-torsion points?](#shared-two-division-field-in-the-mixed-comparison) · proved
- [What action on the whole first cohomology survives at a unit place over the smaller prime?](#cyclotomic-inertia-on-the-two-conic-clusters) · proved
- [Can symmetry reduce the curve from two exponents to bounded genus?](#bounded-genus-quotients-of-the-four-conic-factors) · refuted
- [Can the square classes fix the possible multipliers for the height and one summand?](#fixed-multipliers-for-two-quadratic-factor-ratios) · open
- [Does bounded prime support in one of the six conic charts bound the height at fixed squarefree product?](#height-from-one-conic-denominator-at-fixed-squarefree-product) · proved
- [Can one term have a prime of unrestricted size and still give a height bound?](#height-with-one-unrestricted-prime-on-a-term) · open
- [Which ratios of linear forms become prime powers after extracting all six labelled conic factors?](#power-ratios-of-lines-on-the-six-factor-conic-cover) · proved
- [How far does the radical inequality bound two whole labels at fixed squarefree product?](#two-bounded-labels-below-the-square-class-radical-threshold) · proved
- [Do the combined estimates bound the two smallest exponents at fixed squarefree part?](#two-smallest-exponents-from-combined-tests-at-fixed-squarefree-part) · refuted
- [Can three exact powers supply a varying abelian variety with bad reduction restricted to the signature?](#good-reduction-from-three-exact-powers) · proved
- [Can a nonconstant rank-two abelian family with coefficient endomorphisms over Q use the three power contacts to give signature-only good reduction?](#rank-two-rational-cusp-inertia) · proved
- [How does a prime-power right base split in the field of a lifted point?](#how-a-prime-dividing-the-right-base-splits) · proved
- [How do the three coefficients distinguish all rational elliptic factors of a diagonal sextic?](#rational-elliptic-factors-and-inertia-of-a-diagonal-sextic) · proved
- [Can the point from a primitive Beal equality have a torsion projection?](#torsion-projections-of-the-primitive-sextic-point) · proved
- [Can a finite collection of Brauer conditions exclude locally primitive points?](#what-a-finite-list-of-brauer-conditions-can-detect) · proved
- [Does reduction at the smaller exponent rule out maps to curves of small genus?](#dimension-of-abelian-quotients-at-the-smaller-conic-exponent) · proved
- [What is the exact minimum positive genus over all geometric symmetry quotients of the four-factor curve?](#minimum-positive-genus-of-the-four-factor-quotients) · proved
- [What point on the four-factor twist and which exact valuations does the original primitive equality supply?](#twist-from-four-marked-conic-factors) · proved
- [Do both odd-term exponents constrain the same prime of the even term?](#a-common-order-prime-on-the-even-term) · open
- [Can full local tests on both companion supports leave every ordinary unit residue on a genuine summand?](#free-real-unit-residue-on-a-primitive-pell-sum) · proved
- [What exactly remains after principalizing the three cyclic factor ratios, and when do the companion powers remove it?](#ordinary-unit-criterion-for-the-intrinsic-factor-ratios) · proved
- [Which class-group quotient would an equality force when one odd prime in the even base moves?](#a-moving-odd-prime-in-the-even-base) · proved
- [Where must 2, 3 and the original exponents occur if both prime tests fail to meet on one term?](#mixed-power-assignments-on-three-primitive-terms) · proved
- [Which of the 54 mixed equations do known primitive-solution lists exclude?](#primitive-reductions-of-the-mixed-coefficient-equations) · proved
- [Can the prime-power target of a signed cube plus a fourth power be divisible by 2 or 3?](#target-coprime-to-six-for-a-cube-and-a-fourth) · proved
- [Which local coefficient valuations can a primitive diagonal rescaling change at a prime dividing one term?](#primitive-rescaling-at-a-prime-of-one-term) · proved
- [What does the modular reference argument prove independently of the moving odd prime?](#a-bound-independent-of-the-moving-odd-prime) · proved
- [Does a rational Dickson root leave infinitely many primitive equalities for fixed outside labels?](#finitely-many-equalities-with-the-even-term-exponent-free) · proved
- [When is a two-prime even base which is itself an outside power effectively bounded?](#two-prime-middle-base-that-is-an-outside-power) · proved
- [Does a missing small prime bound the middle exponent when many odd divisors may move?](#several-moving-odd-prime-divisors-of-the-even-base) · proved
- [Which primitive positive sums give ten independent points on the diagonal sextic Jacobian?](#rank-ten-from-a-primitive-point-on-the-diagonal-sextic) · proved

## Statements and arguments

<a name="large-projective-image-at-a-quartic-height-target"></a>

### Can both quartic targets have global CM comparisons at large labels?

- **Setting** · Primitive positive X+Y=H of nonunit powers, with independently reduced labels. Fix L≥5 covering the primes of D=sf(XYH). P&#95;j denotes the largest prime of multiplicity indivisible by j, or 1 if absent.
- **Additional condition** · A term I has P₄(I)≤L. Use the two comparisons with I first. For a single height assume the shape and label threshold below. No particular form, character, or auxiliary prime of the targets is guaranteed.
- **Input** · Along a sequence H→∞ in this branch take the finite reduction I=Cz^4, U=Ax², V=By² with C 4th-power-free supported through L, U odd, A,B squarefree, AB dividing 2. Both least labels r,s on U,V tend to infinity. Use r,s&gt;B₀(L)=max(F(L),2·10^13,50(4∏&#95;{ℓ≤L}ℓ)²), product over primes and F as in OddQuarticExponents (1). Weight-two comparisons of bounded level are supplied independently of any CM requirement. [JointRemainderTraces.md](../../proofs/JointRemainderTraces.md#which-comparisons-an-equality-gives)

**Conclusion under these assumptions**

At every height under these hypotheses at least one quartic target cannot have a global projective residual comparison with any CM form. When I is a summand the height target has full PGL₂(F&#95;p) image at its label p. When I is the height one target is even and its projective inertia contains an element of order p. A rational-field summand model has full linear image. For a real quadratic summand only an odd target with nonsplit normalizer containment could admit a CM match.

**Argument**

Track the degree-two isogeny after scalar descent and prove non-CM from an actual pole. A rational isogeny predecessor would give an endomorphism of nonsquare degree. Check Le Fourn’s strictness, imaginary field discriminant and degree conditions. Distinguish the split and nonsplit eigenpairs by inertia at the actual label. Use the rational isogeny criterion and the even-target Tate calculation where applicable.

**Why it mattered in the search**

This excludes all-CM quartic pairs, including the j=1728 boundary references that admit simultaneous finite trace matches. It does not imply that a counterexample selects any CM form.

**What this argument left unresolved**

A lone real quadratic odd-summand comparison could still have nonsplit image. Non-CM comparisons and the mixed degree remain. No bound for every height or arbitrary D follows.

**Sources cited in the record** · [S133](../sources/s076.md#s133) [S173](../sources/s151.md#s173) [S665](../sources/s601.md#s665)

[Read the note](../../proofs/BoundaryImages.md#the-quartic-comparison) · [Lean (supporting steps)](../../lean/BoundaryImages.lean) · [Source record (JSON)](../records/large-projective-image-at-a-quartic-height-target.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BoundaryImages.md](../../proofs/BoundaryImages.md) — Quartic theorem for every placement, support and sign in the indicated shape. The CM self-twist gives the two lines also for the fixed quartic boundary forms. The projective comparison is over the rational Galois group.
- **Lean · support** · [BoundaryImages.lean](../../lean/BoundaryImages.lean) `Beal.BoundaryImages.degree_obstruction; Beal.BoundaryImages.quartic` — Impossibility of a positive degree twice a square on a non-CM endomorphism and the polynomial discriminant calculation. The geometric and image arguments are written.
- **Written argument · support** · [OddQuarticExponents.md](../../proofs/OddQuarticExponents.md#extending-the-action-to-the-rationals) — Marked quotient, cochain and rational descent, including the field of definition of the isogeny.
- **Written argument · support** · [MedianTarget.md](../../proofs/MedianTarget.md#the-quartic-curve-at-2) — Both pole depths and projective p-inertia at an even target.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1212.4713#page=2>) — Le Fourn, main theorem, &#96;1.1, Propositions 2.6 and 2.8, and Theorem 4.4. Full image for the strict imaginary quadratic case under the stated cutoff, and split Cartan exclusion by the pole also over real quadratic fields.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1808.03110#page=2>) — Lemos, Theorem 1.3 on a rational cyclic isogeny of a non-CM elliptic curve over Q.
- **Reference** · [static1.squarespace.com](<https://static1.squarespace.com/static/57bf2a6de3df281593b7f57d/t/600db4f1676f6519410f71e9/1611511026377/serre_1972_translation.pdf#page=20>) — Serre &#96;1.11, Propositions 11–12 and corollaries on good reduction over a field unramified at the characteristic.

Recorded checks from the repository root

```sh
lake env lean lean/BoundaryImages.lean
```

</details>

**Uses**

- [What simultaneous exact trace values are necessary if heights grow with one controlled remainder?](remainders.md#exact-joint-projective-traces-at-one-controlled-remainder)

**See also**

- [Can a genuine equality match the boundary curves globally?](remainders.md#global-images-against-the-boundary-comparisons)
- [Can both comparisons at a common boundary be realized locally with nonzero controlled term?](remainders.md#boundary-comparisons-for-the-two-companions)

<a name="nonsplit-image-required-for-mixed-cm-comparisons"></a>

### What do two mixed CM comparisons force on the original equality?

- **Setting** · Primitive positive X+Y=H of nonunit powers, with independently reduced labels. Fix L≥5 covering the primes of D=sf(XYH). P&#95;j denotes the largest prime of multiplicity indivisible by j, or 1 if absent.
- **Additional condition** · A term I has P₃(I)≤L&lt;P₄(I). Use the two comparisons with I first. For a single height assume the shape and label threshold below. No particular form, character, or auxiliary prime of the targets is guaranteed.
- **Additional condition** · Both residual actions admit global projective matches with CM references at their own labels. For the sharper coefficient test one is the specific boundary Y²=X³+24 up to projective equivalence. Only the descent conclusion assumes global minimal height.
- **Input** · Along a sequence H→∞ in this branch take the finite reduction I=Cz^6, U=Ax², V=By² with C 6th-power-free supported through L, U odd, A,B squarefree, AB dividing 6. Both least labels r,s on U,V tend to infinity. Use r,s&gt;B₀(L)=max(F(L),2·10^13,50(4∏&#95;{ℓ≤L}ℓ)²), product over primes and F as in OddQuarticExponents (1). Weight-two comparisons of bounded level are supplied independently of any CM requirement. [JointRemainderTraces.md](../../proofs/JointRemainderTraces.md#which-comparisons-an-equality-gives)

**Conclusion under these assumptions**

Both non-CM rational mixed curves must have full nonsplit Cartan normalizer images. Both targets are odd squares prime to three, so I=x²−y² is even with 3|I. For a target T labelled p the CM character χ has χ(p)=−1, p∤T, and ℓ≡χ(ℓ) mod p for every prime ℓ|T. The two square roots obey (2) modulo their respective squared labels. At dyadic depth above three both characters are χ₋₃. Depth three forces χ₋₂₄ and cannot persist along an unbounded sequence at fixed L. For the specific boundary match the cube-free part of I is 12 or 36, and at least height three divides the even half K of x±y, with K=2^(f−2)u^f=3^j t³ for j=1 or 2 and the odd half a 3f-th power for each actual label f on I.

**Argument**

Use the rational image dichotomy, ordinary and supersingular inertia, the Tate eigenvalues at each actual prime and both integer root equations. Cardano gives the common 2-division field. At three its ramified S₃ quotient for the specific reference is recovered from projective inertia after dividing by the largest normal 2-subgroup. Use Kummer classes and a strict descent. For arbitrary CM pairs compute the dyadic action on the 3-division quartic. At depth three the fixed linear lowered form would have rational coefficients and CM by a field of class number greater than one.

**Why it mattered in the search**

Restricts every mixed pair with CM on both targets. At least height one ordering of the two coprime halves is excluded for the j=0 boundary. A genuine pair still needs all three integer powers and global projective isomorphisms at the two labels.

**What this argument left unresolved**

Neither full nonsplit image at the two inert labels nor the shared 2-division field identifies the global representations. The coefficient-12 example retains the local obstruction’s required field. A global exclusion for the remaining mixed pair, other reference pairs, varying D and arbitrary isolated heights is missing.

**Sources cited in the record** · [S173](../sources/s151.md#s173) [S204](../sources/s151.md#s204) [S227](../sources/s226.md#s227) [S665](../sources/s601.md#s665)

[Read the note](../../proofs/BoundaryImages.md#the-mixed-comparison) · [Lean (supporting steps)](../../lean/BoundaryImages.lean) · [Source record (JSON)](../records/nonsplit-image-required-for-mixed-cm-comparisons.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BoundaryImages.md](../../proofs/BoundaryImages.md) — Nonsplit criterion, signed divisor and product constraints, both division fields, the two allowed coefficients for the specific boundary and the least-height descent. The arbitrary-CM depth-three exclusion is along sequences. It is separate from the numerical cutoff for the individual image tests.
- **Lean · support** · [BoundaryImages.lean](../../lean/BoundaryImages.lean) `Beal.BoundaryImages.cardano; Beal.BoundaryImages.even_class; Beal.BoundaryImages.odd_class; Beal.BoundaryImages.resolvent; Beal.BoundaryImages.scaled_division; Beal.BoundaryImages.lift_root` — Cubic identities for both curves, the depth classes modulo three, the dyadic resolvent and scaling identities, and congruence lifting. The inertia and class group arguments are written.
- **Written argument · support** · [JointRemainderTraces.md](../../proofs/JointRemainderTraces.md#which-comparisons-an-equality-gives) — Bounded levels and trivial character for the two actual linear mixed comparisons. No fixed unramified target prime is assumed.
- **Written argument · support** · [MixedOddTarget.md](../../proofs/MixedOddTarget.md#the-signed-comparison-over-the-rationals) — Discriminant and conductor inputs, including bad primes and the residual characteristic.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2305.17780#page=3>) — Furio–Lombardo, Theorem 1.5. Above 37 the rational non-CM image is full linear or the full nonsplit normalizer.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1808.03110#page=2>) — Lemos, Theorems 1.3 and 1.4 on rational cyclic isogenies or split Cartan normalizer containment at another prime.
- **Reference** · [static1.squarespace.com](<https://static1.squarespace.com/static/57bf2a6de3df281593b7f57d/t/600db4f1676f6519410f71e9/1611511026377/serre_1972_translation.pdf#page=51>) — Serre &#96;1.11 on inertia at the characteristic, and the common finite inertia quotient via Serre–Tate for potentially good reduction at a different prime, faithful on torsion of order at least three prime to the residue characteristic.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/math/0511228#page=2>) — Ribet as stated in Schütt Theorem 1.1 and Schütt Theorem 2.4 for rational coefficients and infinity type one. The class exponent divisibility is unconditional.
- **Written argument · support** · [JointRemainderTraces.md](../../proofs/JointRemainderTraces.md#integer-specializations-at-arbitrary-finite-sets) — The earlier positive specializations retain exact addition and the power on I, with maximal exponent two on both targets. They supply no global CM match.

Recorded checks from the repository root

```sh
lake env lean lean/BoundaryImages.lean
```

</details>

**Uses**

- [What simultaneous exact trace values are necessary if heights grow with one controlled remainder?](remainders.md#exact-joint-projective-traces-at-one-controlled-remainder)

**See also**

- [Can a genuine equality match the boundary curves globally?](remainders.md#global-images-against-the-boundary-comparisons)
- [Can both comparisons at a common boundary be realized locally with nonzero controlled term?](remainders.md#boundary-comparisons-for-the-two-companions)
- [Which prime exponents does the forced CM comparison exclude on the two complementary sextics?](cubes.md#cm-restriction-on-the-complementary-sextic-powers)

<a name="shared-two-division-field-in-the-mixed-comparison"></a>

### Must both mixed comparisons share a field of 2-torsion points?

- **Setting** · Any primitive positive sum of three nonunit powers with independent reduced labels. Fix L≥5 covering all primes of the squarefree part D of the product.
- **Additional condition** · In the degree-six branch of OneRemainder, consider heights tending to infinity with I=Cz⁶, U=Ax² and V=By², AB dividing 6, and both companion labels tending to infinity. Allow all three height slots and no CM assumption.

**Conclusion under these assumptions**

The two actual mixed curves have isomorphic mod-two actions and a common 2-division field from a finite list at fixed L, with one field per paired template. Along the stated sequence a subsequence gives two fixed rational linear newforms. Every representative of either corresponding elliptic isogeny class then has exactly this same irreducible mod-two action and field.

**Argument**

Use θ±=Ax±√(δAB)y. Cardano radicals for one target give indexed sums and a scaled difference for the other. Conjugation cancels the sign of the scale. Clear the actual template cubes. Match linear traces to fixed rational newforms, use the 3-cycle subsets of the joint Galois group and resolve the parity ambiguity by reduction and a modulo-four test as in the linked all-height theorem.

**Why it mattered in the search**

A common field constraint on both reference curves could restrict non-CM pairs as well as the exceptional CM comparisons. It would not by itself exclude a genuine equality.

**What this argument left unresolved**

The same full field is necessary on both fixed isogeny classes, with cyclic cubic action for δAB=−3 and S₃ otherwise. It does not identify the two forms or their actions at the large characteristics. Common-field pairs, unbounded support and isolated heights remain.

**Possible sources in related files** · [S009](../sources/s001.md#s009) [S133](../sources/s076.md#s133) [S137](../sources/s076.md#s137) [S173](../sources/s151.md#s173) [S204](../sources/s151.md#s204) [S227](../sources/s226.md#s227) [S498](../sources/s451.md#s498) [S499](../sources/s451.md#s499) [S665](../sources/s601.md#s665) [S761](../sources/s751.md#s761) [S769](../sources/s751.md#s769) [S795](../sources/s751.md#s795)

[Catalogue entry](../../research/catalogue/part-04.md#common-division-fields-in-the-mixed-comparison) · [Related note](../../proofs/BoundaryImages.md) · [Lean (supporting steps)](../../lean/MixedTwoDivision.lean) · [Source record (JSON)](../records/shared-two-division-field-in-the-mixed-comparison.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [BoundaryImages.md](../../proofs/BoundaryImages.md#both-division-fields-from-the-same-parameters) — Common field for the square pair in the mixed CM analysis. The general signed cases and transfer to lowered forms are not supplied by that calculation.
- **Written argument · claim** · [MixedTwoDivision.md](../../proofs/MixedTwoDivision.md) — The same labelled permutation action on both triples of roots, classification and computable finite field list, and transfer including the reducible case. On an escaping sequence the two fixed linear forms are rational and every representative of either elliptic isogeny class has the actual common irreducible 2-division field.
- **Lean · support** · [MixedTwoDivision.lean](../../lean/MixedTwoDivision.lean) `Beal.MixedTwoDivision.signs; Beal.MixedTwoDivision.ratio; Beal.MixedTwoDivision.paired_roots; Beal.MixedTwoDivision.discriminant; Beal.MixedTwoDivision.exchange` — Signed target identities, signed ratio including the sum of squares, both Cardano roots, discriminant and conjugation identities.
- **Written argument · support** · [OneRemainder.md](../../proofs/OneRemainder.md#a-finite-list-of-pairs-of-binary-forms) — At most 72·6^(2π(L)+1) degree-six templates in the remaining range, including the nonsplit denominator and real units.
- **Written argument · support** · [OneRemainder.md](../../proofs/OneRemainder.md#what-must-escape-together) — Both least labels tend to infinity in the sequence setting.

Recorded checks from the repository root

```sh
lake env lean lean/MixedTwoDivision.lean
```

</details>

**See also**

- [What do two mixed CM comparisons force on the original equality?](covers.md#nonsplit-image-required-for-mixed-cm-comparisons)
- [Which simultaneous power conditions on a finite list of binary forms remain?](remainders.md#paired-binary-forms-for-one-controlled-remainder)
- [What simultaneous exact trace values are necessary if heights grow with one controlled remainder?](remainders.md#exact-joint-projective-traces-at-one-controlled-remainder)
- [Do bounded prime exceptions force a comparison with finitely many rational elliptic curves?](division.md#fixed-rational-curves-for-a-common-prime-exponent)
- [Can a genuine equality match the boundary curves globally?](remainders.md#global-images-against-the-boundary-comparisons)

<a name="cyclotomic-inertia-on-the-two-conic-clusters"></a>

### What action on the whole first cohomology survives at a unit place over the smaller prime?

- **Setting** · For distinct odd primes p&lt;q and a number field K, take the smooth projective curve ηy^q=(εx^p−1)/(εx^p+1). Fix a place over p where ε and η are units. Allow any finite F/K with some place w over it such that q does not divide e(F&#95;w/Q&#95;p).
- **Input** · Two selected whole powers on the primitive conic give a marked point on such a twist, with both coefficients units away from a finite set determined by the ordered square classes. K is unramified outside 2D. [FourConicFactorQuotients.md](../../proofs/FourConicFactorQuotients.md#the-twist-from-the-actual-terms)
- **Input** · The normalization of the stable marked line in a tame Kummer cover is semistable when the vertex valuations are all divisible by the covering degree and the required roots of unity are present. [arxiv.org](<https://arxiv.org/pdf/1211.4459#page=18>)

**Conclusion under these assumptions**

The inertia image at w contains an order-q element with characteristic polynomial Φ&#95;q(T)^{2(p−1)} on rational q-adic H¹ of the curve. Each of the two components contributes Φ&#95;q(T)^{p−1} and the dual graph contributes zero. Every abelian quotient defined over F has (q−1)|2 dim A. For the equality's field K, p outside the fixed set and q∤&#91;F:K&#93; suffice.

**Argument**

Normalize the unit twists after unramified and prime-to-q ramification. Separate the positive and negative branch clusters at π=ζ&#95;p−1. After adjoining its qth root, both charts reduce to z^q=(u^p−u)/2. Compute their genera and the action on each, including the affine change from the pth-root twist. Cospecialization transfers the two component actions to all H¹. Over Q&#95;q the only irreducible nontrivial representation of the cyclic order-q subgroup has dimension q−1.

**Why it mattered in the search**

The divisibility applies to every abelian quotient and to the Jacobian of every curve target over the stated fields. It extends the bound for degree less than q to arbitrary degrees with the indicated local ramification. It applies even without the third whole exponent.

**What this argument left unresolved**

The calculation supplies a lower bound on target dimension. It neither constructs a target nor determines geometric factors requiring other fields. The independent whole-power restriction at the marked point and the existence of primitive Beal equalities remain open.

**Sources cited in the record** · [S132](../sources/s076.md#s132)

[Catalogue entry](../../research/catalogue/part-02.md#abelian-quotients-at-the-smaller-conic-exponent) · [Related note](../../proofs/ConicClusterInertia.md) · [Lean (supporting steps)](../../lean/ConicClusterInertia.lean) · [Computation (supporting steps)](../../scripts/verify_conic_cluster_inertia.py) · [Source record (JSON)](../records/cyclotomic-inertia-on-the-two-conic-clusters.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ConicClusterInertia.md](../../proofs/ConicClusterInertia.md) — Checks the allowed local base changes, stable marked base and both component valuations, computes the full cohomology action and its polynomial, and proves divisibility for arbitrary quotient dimensions under the one-place hypothesis.
- **Lean · support** · [ConicClusterInertia.lean](../../lean/ConicClusterInertia.lean) `Beal.ConicClusterInertia.cluster_sections` — In a commutative ring for every nonnegative index i, (1+π)^i equals 1+iπ up to a multiple of π². This computes the first separated digit of each branch section.
- **Lean · support** · [ConicClusterInertia.lean](../../lean/ConicClusterInertia.lean) `Beal.ConicClusterInertia.node_equation` — Verifies the smoothed-node identity on the two reciprocal charts.
- **Lean · support** · [ConicClusterInertia.lean](../../lean/ConicClusterInertia.lean) `Beal.ConicClusterInertia.genus_budget` — The two component Riemann–Hurwitz equations, the generic genus equation and semistable genus formula give equal tail genera and zero graph cycles.
- **Computation · support** · [verify_conic_cluster_inertia.py](../../scripts/verify_conic_cluster_inertia.py) — SymPy 1.14.0 verifies both charts, including the inverse ordinate, the residue actions on their equations and the nontrivial fifth-root rotation. This local example carries no hypothesis of a Beal equality.
  - One unit twist with p=3,q=5,ε=4,η=2 at 3. Exact equations modulo Φ₃(1+ρ⁵) and the reduction in F₃&#91;u,z&#93;. All h in F₃&#42; and k in F₃, symbolically for every λ with λ⁵=h.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1211.4459#page=10>) — Bouw–Wewers, Proposition 2.8 and proof of Theorem 2.4. Cospecialization equivariantly identifies the special-fibre cohomology with inertia invariants. Lemma 2.7 gives the normalization sequence for the graph.

Recorded checks from the repository root

```sh
lean lean/ConicClusterInertia.lean
uv run scripts/verify_conic_cluster_inertia.py
```

</details>

**Uses**

- [What point on the four-factor twist and which exact valuations does the original primitive equality supply?](covers.md#twist-from-four-marked-conic-factors)

**Extends**

- [Does reduction at the smaller exponent rule out maps to curves of small genus?](covers.md#dimension-of-abelian-quotients-at-the-smaller-conic-exponent)

<a name="bounded-genus-quotients-of-the-four-conic-factors"></a>

### Can symmetry reduce the curve from two exponents to bounded genus?

- **Setting** · Start from an exact primitive positive equality X+Y=H of three nonunit powers, including a possible least-height counterexample. Each term M has square class d&#95;M and can be written d&#95;M v&#95;M². For two distinct terms choose distinct odd prime whole exponents p,q. No prime divisor of a base or special size of a summand is prescribed.
- **Setting** · For the geometric test take any distinct odd primes p,q large enough that the smooth projective curve C over Q̄ with affine model y^q=(x^p−1)/(x^p+1) has genus at least two. Allow any subgroup J of the full group Aut(C) over Q̄; the quotient is the smooth projective quotient curve.
- **Input** · For each fixed D=sf(XYH) and its allocation among the three terms, the rational conic of the three square classes has six distinct marked linear factors over a fixed splitting field. Outside finitely many fixed places each factor of a term with odd prime label p has ideal valuation divisible by p. After a fixed enlargement of those places, each factor is a pth power times an S-unit. [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-six-linear-factors-at-one-primitive-parameter)

**Statement refuted**

There are absolute positive integers G and P such that for every pair of distinct primes p,q&gt;P there exists a subgroup J of the full geometric automorphism group of C&#95;{p,q} with 1≤genus(C&#95;{p,q}/J)≤G.

**How the test fails**

Check the four marked positions on the split conic and the two S-unit multipliers in the ratios supplied by an actual point. On the geometric curve determine its root-of-unity symmetries and the lifts of the symmetries of the two branch pairs. Account for every further automorphism when both primes grow. Use the branch data and fixed points in Riemann–Hurwitz to determine or bound the minimum positive quotient genus. Separate geometric quotients from those that descend with the point.

**Why it mattered in the search**

If the four factors give a point on a twist of this curve, bounded positive genus would provide a candidate quotient for studying it even when the two exponents differ. One would still need descent to controlled fields, control of the quotient twists and a rational-point argument. A uniform lower bound growing with the selected exponents would rule out using these symmetry quotients to get bounded genus. It would leave other maps and the possible equalities open.

**What this argument left unresolved**

The symmetry-quotient question is settled. The third whole-power condition, the arithmetic of these twist points, maps beyond automorphism quotients, and Jacobian factors remain available for separate arguments. No exponent or primitive equality is excluded here.

**Sources cited in the record** · [S661](../sources/s601.md#s661)

[Catalogue entry](../../research/catalogue/part-02.md#quotients-of-the-curve-from-four-conic-factors) · [Related note](../../proofs/ConicPowerFactors.md) · [Source record (JSON)](../records/bounded-genus-quotients-of-the-four-conic-factors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-six-linear-factors-at-one-primitive-parameter) — The two factors of each selected term are powers up to fixed-support units on the original primitive conic point. Their zeros give the four marked positions for the proposed model.
- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#which-exponents-the-linear-relations-transfer) — A ratio of the two factors in one pair retains its own prime index on the six-factor cover. This does not determine positive-genus quotients for two distinct indices.
- **Reference** · [stacks.math.columbia.edu](<https://stacks.math.columbia.edu/tag/0C1B>) — Riemann–Hurwitz gives the genus once the degree and all ramification contributions of a quotient map are known.
- **Written argument · support** · [FourConicFactorQuotients.md](../../proofs/FourConicFactorQuotients.md#the-twist-from-the-actual-terms) — Every allowed selection on the original primitive point gives the stated two ratios and a point on a twist over a coefficient field of degree at most four, with exact valuations at every place away from 2D.
- **Written argument · claim** · [FourConicFactorQuotients.md](../../proofs/FourConicFactorQuotients.md) — For all distinct odd primes, the full automorphism group has order 4pq. The exact least positive quotient genus is (p−1)(q−1)/4, which exceeds every fixed bound as both primes grow. The proof includes every subgroup and passes to all geometric twists.

</details>

**Uses**

- [Which ratios of linear forms become prime powers after extracting all six labelled conic factors?](covers.md#power-ratios-of-lines-on-the-six-factor-conic-cover)

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Do the combined estimates bound the two smallest exponents at fixed squarefree part?](covers.md#two-smallest-exponents-from-combined-tests-at-fixed-squarefree-part)

<a name="fixed-multipliers-for-two-quadratic-factor-ratios"></a>

### Can the square classes fix the possible multipliers for the height and one summand?

- **Setting** · Take every positive primitive equality M₁+M₂=M₃ in nonunit integer powers with any reduced labels rᵢ (4 or odd primes) and Mᵢ=dᵢzᵢ². The ordered positive squarefree parts dᵢ are pairwise coprime. The bases, exponent sizes, parity placement and height are unrestricted.
- **Setting** · Put A=(d₁,d₂,−d₃). For cyclic (i,j,k), fix λᵢ²=−AⱼAₖ in Kᵢ=Q(λᵢ). Set Rᵢ=(Aⱼzⱼ+λᵢzₖ)/(Aⱼzⱼ−λᵢzₖ). Keep the two rational factors in the split case. Before choosing any exponents set m=2 lcmᵢ h(Kᵢ), with ordinary class numbers and h(Q)=1.
- **Input** · At an odd prime away from the squarefree parts dividing zᵢ, primitivity gives factor valuations 0 and 2vℓ(zᵢ) in some order. Localizing at a finite set for the allocation gives power equations with unit multipliers whose residue exponents can depend on the labels. [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-exact-reduced-denominators)

**Unproved target**

There is an algorithm which, from the ordered dᵢ alone, returns finite lists Tᵢ of pairs in the multiplicative groups K₃^× × Kᵢ^× for i=1,2. For every equality and every choice of its reduced labels there exist i∈{1,2} and (a,b)∈Tᵢ with R₃^m/a∈(K₃×)^{r₃} and Rᵢ^m/b∈(Kᵢ×)^{rᵢ} on the same equality. The lists are independent of all labels, bases and heights.

**Route considered**

Principalize the oriented ideal roots after computing both signs at every finite prime. The resulting multipliers are a fixed dyadic factor times a square of a norm-one ordinary unit. Test all possible lists by taking ideal valuations of each candidate. Use Rᵢ+1 and Rᵢ−1 to recover both prescribed companion powers, with their full depths at every companion prime, including the residual characteristic. Compare with an exact fixed-allocation Pell family and an identity test granting all three formal roots and the height-ratio root.

**Why it mattered in the search**

A proof would give a fixed finite choice of multiplier pairs for the height and a summand in the coupled factor equations at each square-class allocation. It would include disjoint exponents and every position of the even term. A separate arithmetic bound or contradiction for these systems would still be required.

**What this argument left unresolved**

When both real fields are nonsplit and both chosen summand labels grow, the two genuine companion powers must still bound the smaller centered ordinary-unit residue on their common primitive integer point. The local equations allow the fundamental unit to be a pth power on both companion supports, or a moving residue at an even summand. Neither control is a three-power integer counterexample. No Beal equality has been excluded.

**Possible sources in related files** · [S099](../sources/s076.md#s099) [S132](../sources/s076.md#s132) [S206](../sources/s151.md#s206) [S316](../sources/s301.md#s316) [S317](../sources/s301.md#s317) [S463](../sources/s451.md#s463) [S464](../sources/s451.md#s464) [S572](../sources/s526.md#s572) [S580](../sources/s526.md#s580) [S648](../sources/s601.md#s648) [S661](../sources/s601.md#s661) [S677](../sources/s676.md#s677) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S767](../sources/s751.md#s767) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-02.md#fixed-multipliers-for-the-height-and-one-summand) · [Related note](../../proofs/ConicPowerFactors.md) · [Source record (JSON)](../records/fixed-multipliers-for-two-quadratic-factor-ratios.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-six-linear-factors-at-one-primitive-parameter) — Supplies the six factors and the correlated unit multipliers on an integral primitive parameter. Representatives modulo a varying label in the localized unit group can grow with the label.
- **Written argument · support** · [LeastHeightDescent.md](../../proofs/LeastHeightDescent.md#can-the-three-exact-powers-force-one-class-to-vanish) — In a function field the three raw factor classes can stay independent at an odd divisor of the joint exponent after adjoining all three coordinate roots. This concerns formal identities. The proposed finite lists concern integer points in their intrinsic quadratic fields.
- **Written argument · support** · [HeightBaseFrobenius.md](../../proofs/HeightBaseFrobenius.md#the-two-residue-formulas) — Gives the oriented dyadic correction in the imaginary quadratic height calculation, including the term p v₂(C)−2 for an even height base. The earlier residue formulas use particular height exponents and places.
- **Written argument · support** · [ConicClusterInertia.md](../../proofs/ConicClusterInertia.md#dimensions-over-the-field-of-definition) — Bounds the dimensions of abelian targets for the two-label curve under its local hypotheses. The third power imposes an additional condition on the original point.
- **Written argument · support** · [IntrinsicFactorMultipliers.md](../../proofs/IntrinsicFactorMultipliers.md#ordinary-units-and-the-exact-finite-list-criterion) — Every primitive three-power sum and every chosen presentation. Gives the height list, the rational split list, bounded-label subcases and the necessary and sufficient centered-residue bound for arbitrary proposed pairs.
- **Written argument · support** · [IntrinsicFactorMultipliers.md](../../proofs/IntrinsicFactorMultipliers.md#what-the-two-companion-powers-impose) — Local pth powers on the entire companion support for p≥5, with a sufficient detection criterion for an odd summand. The two trace equations retain both global power tests on their original integers.
- **Written argument · support** · [IntrinsicFactorMultipliers.md](../../proofs/IntrinsicFactorMultipliers.md#a-primitive-integer-control-with-arbitrary-real-unit-residue) — An exact primitive fixed-allocation family realizes every ordinary residue on one true pth power and fails the other global labels at explicit places. A separate function-field argument explains why even granting a root of the height ratio and all three coordinate roots gives no identity for either summand.

</details>

**Extends**

- [What point on the four-factor twist and which exact valuations does the original primitive equality supply?](covers.md#twist-from-four-marked-conic-factors)

**See also**

- [Which ratios of linear forms become prime powers after extracting all six labelled conic factors?](covers.md#power-ratios-of-lines-on-the-six-factor-conic-cover)
- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)
- [Does reduction at the smaller exponent rule out maps to curves of small genus?](covers.md#dimension-of-abelian-quotients-at-the-smaller-conic-exponent)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)

<a name="height-from-one-conic-denominator-at-fixed-squarefree-product"></a>

### Does bounded prime support in one of the six conic charts bound the height at fixed squarefree product?

- **Setting** · Take every primitive positive X+Y=H in three nonunit whole powers. The labels independently range over 4 and odd primes. Write M&#95;i=d&#95;i x&#95;i², with positive squarefree d&#95;i and D=d&#95;1d&#95;2d&#95;3. Allow D=1, every height and every allocation.
- **Additional condition** · For an integer B≥1 assume that, for at least one i and one sign, every rational prime outside 2D below a denominator prime of t=x&#95;i/(A&#95;j x&#95;j±λ x&#95;k) is at most B. Here (A&#95;1,A&#95;2,A&#95;3)=(d&#95;1,d&#95;2,−d&#95;3) and λ²=−A&#95;j A&#95;k. In the split case the two signs give separate rational charts.
- **Input** · At most one term is a fourth power. Thus however a denominator is chosen, one other term admits an odd prime exponent. [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#the-three-squarefree-parts)

**Conclusion under these assumptions**

A computable F(D,B) bounds H and hence every actual label in this setting. In a nonsplit pair either chart's denominator ideal away from 2D has norm exactly the part of x&#95;i prime to 2D. In a split pair the rational denominator prime powers partition that part. In particular a whole base supported outside 2D on primes ≤B suffices at every height. With H=z² and one summand y², it suffices that just one of z+y,z−y has that support property. If the difference of squares has at most one prime outside 2D, B=1 suffices irrespective of the size of the prime. Along every sequence with D fixed and H tending to infinity the largest prime outside 2D below a pole of each of the six charts tends to infinity.

**Argument**

Use the two tangent values at a coordinate cusp of the rational conic. Compute their exact valuations prime by prime. Over the field of degree at most two a bounded pole support gives an S-integer parameter and a quadratic with two simple roots evaluating to an S-unit times an actual odd prime power. Apply both exponent and height estimates, with a separate unit-input argument, and reconstruct the primitive triple projectively.

**Why it mattered in the search**

This supplies an effective all-height bound for a subfamily with unrestricted exponents, including a split case where all three bases may have prime divisors of unbounded size before the bound is applied. At fixed D, escape to unbounded heights would require large even-multiplicity primes on every term.

**What this argument left unresolved**

One cannot drop the support restriction by passing from a quadratic chart to its conjugate. The primitive three-power hypothesis has yet to bound one actual denominator support, or two labels by another argument, using only D.

**Sources cited in the record** · [S206](../sources/s151.md#s206)

[Read the note](../../proofs/ConicPowerFactors.md#effective-height-in-a-chart-with-bounded-denominator-primes) · [Lean (supporting steps)](../../lean/ConicPowerFactors.lean) · [Computation (supporting steps)](../../scripts/verify_conic_power_factors.py) · [Source record (JSON)](../records/height-from-one-conic-denominator-at-fixed-squarefree-product.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md) — Covers all allocations, both signs, rational, real quadratic and imaginary quadratic charts, arbitrary depths and the unit case. Gives a terminating finite height algorithm and the split difference-of-squares consequence.
- **Lean · support** · [ConicPowerFactors.lean](../../lean/ConicPowerFactors.lean) `Beal.ConicPowerFactors.chart_quadratics` — The two cleared polynomial equations over a commutative ring. The file also proves the tangent product, signed inverse conic identity and the coordinate discriminants. The S-integer estimates and ideal valuations use the written proof.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=4>) — Bérczes et al., Theorems 2.1(ii) and 2.2. The height estimate for the parameter depends on the multiplier only through its S-norm. Here it equals one. The variable-exponent estimate is used only for a nonzero nonunit base.
- **Computation · support** · [verify_conic_power_factors.py](../../scripts/verify_conic_power_factors.py) — PARI 2.15.4 computes the reduced denominator ideals, residue degrees, ramification indices and depths at all primes outside two. The rational signs select 25 and 14 as denominators. None of the three terms of this arithmetic check has a Beal exponent.
  - The six charts of the single primitive conic point 2·350²+527²=723², including two integral parametrizations of contents 1 and 2.

Recorded checks from the repository root

```sh
lean lean/ConicPowerFactors.lean
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_conic_power_factors.py
```

</details>

**Uses**

- [Can two whole terms of a primitive three-power equality be fourth powers at any height?](support.md#at-most-one-whole-fourth-power)

**Extends**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)

**See also**

- [Can the primes of one base bound the height when both companion exponents grow?](gaps.md#height-from-one-base-with-varying-companion-exponents)
- [Does minimising height within the three square classes preserve the three powers?](strategy.md#the-smallest-sum-in-the-three-square-classes)

<a name="height-with-one-unrestricted-prime-on-a-term"></a>

### Can one term have a prime of unrestricted size and still give a height bound?

- **Setting** · Take any primitive positive X+Y=H in three nonunit whole powers with independently chosen exponents greater than two. Let D be the positive squarefree part of XYH. The term carrying a given prime is unique by primitivity.
- **Additional condition** · Fix a positive squarefree D and an integer B≥1. At least one term T among X,Y,H has at most one distinct prime divisor q outside 2D exceeding B. Its position, the size of q and its multiplicity may vary. The other two terms have unrestricted support.
- **Input** · At fixed D and B, one conic chart with denominator primes outside 2D lying over rational primes at most B gives an effective height bound. This covers all placements if every prime outside 2D of the designated term is at most B. [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#effective-height-in-a-chart-with-bounded-denominator-primes)

**Unproved target**

There is a computable function G(D,B) such that H≤G(D,B) in every equality in this setting, uniformly in the exceptional rational prime, its placement and all original exponents.

**Route considered**

The split difference-of-squares proof partitions the exceptional prime between two rational factors. For a designated summand and odd height C^p, apply the principal imaginary quadratic descent on the actual integer point. A primitive Lehmer divisor uses the large prime on the summand. Apply a quadratic S-integer height estimate to the smooth prefactor and the companion power, and then again to recover H. Track the p² correction, and evaluate both cofactors at a prime of C when the height is designated.

**Why it mattered in the search**

Every unbounded sequence of primitive Beal equalities at fixed D would then need at least two distinct primes tending to infinity on each of the three terms, all of even multiplicity. The existing theorem forces one on each. The proposed conclusion would give finite height in a larger family, and still allows isolated equalities.

**What this argument left unresolved**

The general bound still needs placements such as a sparse height or an even height beyond the split theorem, small height labels outside the proved range, and the large-p branch with p on the nonsparse summand and C having no further power of exponent at least three. The fixed-S norm argument leaves the two simultaneous powers on the corrected Lehmer factors there.

**Possible sources in related files** · [S206](../sources/s151.md#s206) [S313](../sources/s301.md#s313) [S316](../sources/s301.md#s316) [S317](../sources/s301.md#s317) [S626](../sources/s601.md#s626) [S767](../sources/s751.md#s767) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-02.md#one-prime-of-unrestricted-size-on-a-term) · [Related note](../../proofs/ConicPowerFactors.md) · [Source record (JSON)](../records/height-with-one-unrestricted-prime-on-a-term.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-02.md](../../research/catalogue/part-02.md#one-prime-of-unrestricted-size-on-a-term) — For the designated difference of a square height and a square summand, partition of the odd primes of the two signed factors proves the claimed bound at any B, uniformly in the one exceptional prime. No radical-quality restriction is used.
- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-exact-reduced-denominators) — In a nonsplit quadratic chart, the absolute norm of either denominator ideal away from 2D is the entire part of the square coordinate prime to 2D. Both signs retain a prime over the same varying rational q.
- **Written argument · support** · [OnePrimeOnASummand.md](../../proofs/OnePrimeOnASummand.md#an-effective-bound-at-odd-height) — Gives an effective bound uniform in q and every label on the stated principal branch, automatically principal at large p. Includes p dividing C and bounded p with p dividing either summand.
- **Written argument · support** · [OnePrimeOnASummand.md](../../proofs/OnePrimeOnASummand.md#the-remaining-correction) — When large p divides the opposite summand, the fixed-S quadratic value has valuation −2 modulo its label. When q is on C, the two conjugate valuations have opposite signs and both Lehmer cofactors are units at q.
- **Written argument · support** · [OnePrimeOnASummand.md](../../proofs/OnePrimeOnASummand.md#several-divisors-of-the-height-index) — On an actual odd height index n coprime to 6h(K), each eligible divisor of n supplies a different large prime on each summand. A prime index alone can supply only one by this count.

</details>

**Extends**

- [Does bounded prime support in one of the six conic charts bound the height at fixed squarefree product?](covers.md#height-from-one-conic-denominator-at-fixed-squarefree-product)

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Can a bound for an even base with one odd divisor be uniform in that divisor?](curves.md#joint-covers-for-an-even-base-with-one-odd-prime-divisor)
- [How many consecutive dyadic quadratic moves can preserve three nonunit whole powers?](congruences.md#at-most-four-dyadic-moves-between-three-power-equalities)
- [When does one unbounded prime on a summand give an effective cutoff at odd prime-power height?](support.md#height-from-a-sparse-summand-at-odd-prime-power-height)
- [How many distinct large summand primes follow from the divisors of an actual odd height index?](support.md#large-primes-on-each-summand-from-divisors-of-an-odd-height-index)

<a name="power-ratios-of-lines-on-the-six-factor-conic-cover"></a>

### Which ratios of linear forms become prime powers after extracting all six labelled conic factors?

- **Setting** · A soluble allocated conic d&#95;1 x&#95;1²+d&#95;2 x&#95;2²=d&#95;3 x&#95;3² has six distinct marked linear factors on its parameter line over algebraically closed constants k of characteristic zero. Start with two independent homogeneous variables in k(r,s). Each pair has index n&#95;i equal to the selected odd label or to two for a fourth power.
- **Additional condition** · For this algebraic transfer test adjoin the n&#95;i-th roots of both individual linear factors in every pair. All three coordinate product powers then hold. No rational integer specialization is assumed.

**Conclusion under these assumptions**

For any prime p and any nonproportional homogeneous linear forms M,N over k, M/N is a pth power in the resulting function field exactly when both are proportional to marked lines with p dividing their respective indices. If only one index is divisible by p, no common projective rescaling makes three distinct lines all pth powers. Mixed linear relations with exponents (n&#95;i,n&#95;i,n&#95;j) still occur.

**Argument**

Parametrize the fixed conic from a coefficient-only rational base point. Bound the integral content by its determinant. Separate the six simple zeros and compute ramification indices along the corresponding lines in the extension containing the six radicals. Apply those valuations to the zero and pole of each ratio.

**Why it mattered in the search**

Identifies the obstruction to a common-exponent transfer by an identity among the proposed linear factors, even after imposing all three original whole-power identities and giving the individual factors roots. It permits additional arithmetic at special integer points.

**What this argument left unresolved**

An integer solution would carry additional global arithmetic. The argument does not rule out such solutions or bound their labels. A transfer using higher-degree functions or an arithmetic bound on the coupled mixed equations is outside the proved claim.

**Possible sources in related files** · [S206](../sources/s151.md#s206) [S316](../sources/s301.md#s316) [S317](../sources/s301.md#s317) [S767](../sources/s751.md#s767) [S769](../sources/s751.md#s769)

[Read the note](../../proofs/ConicPowerFactors.md#which-exponents-the-linear-relations-transfer) · [Lean (supporting steps)](../../lean/ConicPowerFactors.lean) · [Source record (JSON)](../records/power-ratios-of-lines-on-the-six-factor-conic-cover.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#which-exponents-the-linear-relations-transfer) — The line valuations have ramification index exactly n&#95;i at marks and one elsewhere. This proves both directions for every prime, including repeated labels and square root indices of two.
- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-six-linear-factors-at-one-primitive-parameter) — Coefficient-only normalization including axis points, fixed splitting fields, exact exceptional-prime valuation equations, localized ideal classes and correlated unit multipliers on the integer input.
- **Lean · support** · [ConicPowerFactors.lean](../../lean/ConicPowerFactors.lean) `Beal.ConicPowerFactors.coordinate_discriminants` — Identifies the three quadratic splitting fields. The generic-cover valuation argument and its stated limits use the written proof.

Recorded checks from the repository root

```sh
lean lean/ConicPowerFactors.lean
```

</details>

**Extends**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)

**See also**

- [Does minimising height within the three square classes preserve the three powers?](strategy.md#the-smallest-sum-in-the-three-square-classes)
- [Do the squarefree parts of the two summands bound the exponent on an odd right base?](squares.md#right-exponent-from-two-squarefree-summand-parts)

<a name="two-bounded-labels-below-the-square-class-radical-threshold"></a>

### How far does the radical inequality bound two whole labels at fixed squarefree product?

- **Setting** · Take any primitive positive X+Y=H of three nonunit powers, with a presentation by fourth powers or odd prime labels. Let D be the product of the three squarefree parts and R=rad(XYH). Include every allocation, D=1, repeated labels, unrestricted prime multiplicities and all heights.
- **Setting** · Replace a fourth-power label by index 2 and leave odd labels unchanged. Sort the indices as a≤b≤c. Fix an integer 2≤a₀≤a. One may take a₀=2 universally and a₀=3 for any all-odd presentation.
- **Additional condition** · Fix a rational 0&lt;K&lt;2a₀ and assume H≤R^K. Both the bound and the finiteness conclusion use this additional height restriction.
- **Input** · At most one term can be a fourth power. Fixed squarefree coefficients and two bounded root indices therefore give fixed signed hyperbolic equations with proper solutions. [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff)

**Conclusion under these assumptions**

Write δ=2/K−1/a₀. Either b&lt;4/δ or H&lt;D^(2/δ). Two actual labels on different terms are bounded by max(4,⌈4/δ⌉−1,⌈2/δ⌉⌈log₂D⌉). For each fixed D and K in this range there are finitely many heights. With a₀=2 and K=7/2 the strict alternative is b&lt;56 or H&lt;D^28.

**Argument**

Express each term as (d&#95;i u&#95;i²)^n&#95;i. Bound R² strictly by D H^(1/a₀+2/b), using both summands below H. Compare with H^(2/K) and separate the tail b≥4/δ. Convert index two back to whole label four. After bounding two labels, project to the fixed signed exponents (2n&#95;i,2n&#95;j,2) and apply Darmon–Granville.

**Why it mattered in the search**

This bounds two labels with no support restriction for every K&lt;4, and every K&lt;6 on all-odd presentations. Along any unbounded-height sequence at fixed D the lower limit of log H/log R is at least four, or six on the all-odd branch.

**What this argument left unresolved**

The bounded-median alternative gives qualitative height finiteness. At K≥2a₀ the reciprocal comparison has no uniformly positive gap from this lower bound on a. The unrestricted two-label bound at fixed D remains open.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Read the note](../../proofs/ConicPowerFactors.md#the-radical-range-for-two-bounded-labels) · [Lean (supporting steps)](../../lean/ConicPowerFactors.lean) · [Computation (supporting steps)](../../scripts/verify_conic_power_factors.py) · [Source record (JSON)](../records/two-bounded-labels-below-the-square-class-radical-threshold.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-radical-range-for-two-bounded-labels) — All allocations, rational K strictly below threshold and both strict endpoints. Includes the explicit effective label bound and the qualitative height finiteness at fixed D.
- **Lean · support** · [ConicPowerFactors.lean](../../lean/ConicPowerFactors.lean) `Beal.ConicPowerFactors.reciprocal_majorant` — Cleared reciprocal inequality for arbitrary nonnegative ordered indices. The same file proves seven&#95;halves&#95;height, cancelling the height factor in the specific integral strict comparison.
- **Computation · support** · [verify_conic_power_factors.py](../../scripts/verify_conic_power_factors.py) — Checks δ=1/14, the reciprocal majorant 15/28, and the positive gap 1/28 using exact fractions.
  - K=7/2, a₀=2, b=56 at the boundary of the large-index alternative.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Theorem 2 supplies finiteness for each fixed proper signed equation of reciprocal sum below one. It supplies no height cutoff for this projection.

Recorded checks from the repository root

```sh
lean lean/ConicPowerFactors.lean
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_conic_power_factors.py
```

</details>

**Uses**

- [Can two whole terms of a primitive three-power equality be fourth powers at any height?](support.md#at-most-one-whole-fourth-power)

**Extends**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Are there finitely many heights in the cubic radical range for each bound on the primes of odd multiplicity?](support.md#finite-heights-with-bounded-odd-multiplicity-primes)

**See also**

- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)

<a name="two-smallest-exponents-from-combined-tests-at-fixed-squarefree-part"></a>

### Do the combined estimates bound the two smallest exponents at fixed squarefree part?

- **Setting** · Take positive powers X,Y,H on pairwise coprime nonunit integer bases, exactly one even. Choose on each term its least exponent from 4 and the odd primes for which it is an integer power. Use the corresponding positive roots in the estimates. Put D=sf(XYH), L=log H and order the labels as e₁≤e₂≤e₃. Allow all placements, heights and prime multiplicities.
- **Setting** · For Δ=X+Y−H require X,Y&lt;H, min(X,Y)≤H/2≤max(X,Y), 2|Δ|≤min(X,Y), and divisibility of Δ by ℓ^(v&#95;ℓ(XYH)+1) for every prime ℓ dividing 2D. These conditions hold at Δ=0. Allow nonzero Δ in testing their strength.
- **Setting** · Impose both numerical inequalities (1) of ThreePowers.md, the concentration inequalities (7) and (8) of BalancedOutsidePrimes.md on each term at every cutoff in their stated domains, and both divisor-count upper bounds and the lower comparison in (5) there, taking ε=1/3 for its second upper bound. Use the constants of those estimates independent of the input triple.
- **Input** · The real and dyadic inequalities (1) hold on every primitive three-power equality at every height. Cases of unequal odd-base depth already have a linear estimate for e₁e₂ in L. [ThreePowers.md](../../proofs/ThreePowers.md#the-two-smallest-exponents-and-the-height)
- **Input** · The two companion exponents on an actual equality determine the large-prime-power estimate on each term. The divisor count uses all three prime supports on the same equality. [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#height-from-all-three-prime-supports)

**Statement refuted**

There is a computable function K on positive squarefree integers such that e₁e₂≤K(D)log H for every triple satisfying the combined conditions, including those with nonzero defect.

**How the test fails**

Use the actual forms (dᵢvᵢ²) raised to the odd labels with the same squarefree dᵢ throughout, or the actual fourth-power representation when applicable. Combine the size and prime estimates on the same data. Test whether an effective cutoff follows, or exhibit one family at one fixed D with the prescribed joint precision, all three genuine powers, e₁e₂/L tending to infinity and a certified nonzero defect. Identify an arithmetic condition of exact addition missing on that family.

**Why it mattered in the search**

A proof would rule out growth of the least exponent product faster than log H along genuine equalities at each fixed D. It would improve the known general upper growth estimate there. The bound would still depend on height, and an isolated equality or varying D would still need to be addressed.

**What this argument left unresolved**

The relaxation fails even at one fixed D. For an exact equality a linear bound at fixed D remains open. In the control the full moving prime power Q^(4k) would have to divide H−Y, and combining that with the fixed digits contradicts the positive defect window. No exact equality is excluded by this construction.

**Possible sources in related files** · [S013](../sources/s001.md#s013) [S015](../sources/s001.md#s015) [S119](../sources/s076.md#s119) [S158](../sources/s151.md#s158) [S161](../sources/s151.md#s161) [S165](../sources/s151.md#s165) [S192](../sources/s151.md#s192) [S195](../sources/s151.md#s195) [S206](../sources/s151.md#s206) [S309](../sources/s301.md#s309) [S311](../sources/s301.md#s311) [S316](../sources/s301.md#s316) [S317](../sources/s301.md#s317) [S331](../sources/s301.md#s331) [S437](../sources/s376.md#s437) [S438](../sources/s376.md#s438) [S441](../sources/s376.md#s441) [S458](../sources/s451.md#s458) [S539](../sources/s526.md#s539) [S568](../sources/s526.md#s568) [S569](../sources/s526.md#s569) [S572](../sources/s526.md#s572) [S607](../sources/s601.md#s607) [S611](../sources/s601.md#s611) [S616](../sources/s601.md#s616) [S617](../sources/s601.md#s617) [S625](../sources/s601.md#s625) [S671](../sources/s601.md#s671) [S675](../sources/s601.md#s675) [S690](../sources/s676.md#s690) [S708](../sources/s676.md#s708) [S742](../sources/s676.md#s742) [S767](../sources/s751.md#s767) [S769](../sources/s751.md#s769) [S791](../sources/s751.md#s791) [S835](../sources/s826.md#s835)

[Catalogue entry](../../research/catalogue/part-02.md#the-two-smallest-exponents-at-fixed-squarefree-part) · [Related note](../../proofs/ConicPowerFactors.md) · [Source record (JSON)](../records/two-smallest-exponents-from-combined-tests-at-fixed-squarefree-part.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-radical-range-for-two-bounded-labels) — The square classes restrict the radical on the same three terms. At fixed D a separate threshold on radical quality bounds two labels. The present test assumes no upper bound on that quality.
- **Written argument · support** · [ThreePowers.md](../../proofs/ThreePowers.md#the-full-congruence-at-two-and-the-real-sizes) — The earlier near equalities with three growing prime labels meet the full dyadic precision, the real sizes and the numerical concentration and divisor estimates. Their D varies.
- **Written argument · support** · [BalancedOutsidePrimes.md](../../proofs/BalancedOutsidePrimes.md#large-prime-powers-when-the-companion-exponents-vary) — The local and real logarithm estimates give (7) and (8) for genuine equalities with any distribution of the primes.
- **Written argument · claim** · [FixedSquarefreeExponentProduct.md](../../proofs/FixedSquarefreeExponentProduct.md) — One family at D=10 has three coprime nonunit powers with distinct least prime labels, the full plus-one digits at 2 and 5, all real conditions, (1), each cutoff of (7) and (8) on every term, and the complete comparison (5) including ε=1/3. Its least-label product divided by log H tends to infinity. Its positive defect is strictly smaller than the smaller summand divided by 4k, and Q^(4k) does not divide H−Y at the moving prime of the even summand.

</details>

**Uses**

- [How much of a term must come from large primes when the other two exponents grow?](support.md#large-prime-factors-with-varying-companion-exponents)
- [When can the exponents at all the base primes give a uniform height cutoff while the primes themselves vary?](support.md#height-from-three-prime-supports)

**Extends**

- [Does the full congruence at 2 bound the two smallest exponents?](gaps.md#least-exponent-product-at-full-dyadic-precision)

**See also**

- [Can the height bound the product of the two smallest exponents?](gaps.md#least-exponent-product-against-height)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)

<a name="good-reduction-from-three-exact-powers"></a>

### Can three exact powers supply a varying abelian variety with bad reduction restricted to the signature?

- **Setting** · Take any primitive positive A^r+B^s=C^u with independently reduced exponents and parameter t=A^r/C^u.
- **Additional condition** · For variation require maximum exponent at least seven. The effective finite search additionally requires geometric CM.

**Conclusion under these assumptions**

The four-point cyclic construction has good reduction away from primes dividing 2rsu. Its polarized moduli map varies in the stated range. Geometric CM then gives an effective finite search for each fixed signature.

**Argument**

Choose weights matching the three contact orders, include the scalar twist and study Hodge signatures and polarized moduli heights.

**Why it mattered in the search**

This construction removes the prime divisors of all three bases from the bad-reduction input at once.

**What this argument left unresolved**

Complex conjugation obstructs the two tested effective height theorems on non-CM fibres of these factors. The CM property and a uniform exponent cutoff remain open.

**Possible sources in related files** · [S113](../sources/s076.md#s113) [S118](../sources/s076.md#s118) [S121](../sources/s076.md#s121) [S132](../sources/s076.md#s132) [S190](../sources/s151.md#s190) [S205](../sources/s151.md#s205) [S210](../sources/s151.md#s210) [S732](../sources/s676.md#s732) [S812](../sources/s751.md#s812)

[Catalogue entry](../../research/catalogue/part-09.md#good-reduction-from-three-exact-powers) · [Related note](../../proofs/CyclicCoverReduction.md) · [Source record (JSON)](../records/good-reduction-from-three-exact-powers.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CyclicCoverReduction.md](../../proofs/CyclicCoverReduction.md) — The four-point cyclic construction has good reduction away from primes dividing 2rsu. Its polarized moduli map varies in the stated range. Geometric CM then gives an effective finite search for each fixed signature.

</details>

<a name="rank-two-rational-cusp-inertia"></a>

### Can a nonconstant rank-two abelian family with coefficient endomorphisms over Q use the three power contacts to give signature-only good reduction?

- **Setting** · A primitive positive equality A^r+B^s=C^u supplies t=A^r/C^u and contact orders r v(A), s v(B), u v(C) at the respective base primes. Each label is 4 or an odd prime, with arbitrary repetitions, multiplicities and support. The obstruction itself does not require a solution or least height.
- **Additional condition** · The proposed factor is a polarized abelian scheme of dimension g on the rational line minus 0, 1 and infinity with an action, up to isogeny, of a number field of degree g defined over that whole Q-base. The constancy test assumes one projectively trivial cusp or three projectively finite cusps.
- **Input** · At a rational cusp, conjugation on geometric inertia by the local arithmetic fundamental group is given by the full cyclotomic character. [arxiv.org](<https://arxiv.org/pdf/0809.0017#page=2>)

**Conclusion under these assumptions**

For every such family the only finite projective cusp inertia orders are 1, 2 and 3. The geometric polarized moduli map is constant if any cusp has order 1, or if all three have finite projective inertia. The result allows any deck group.

**Argument**

Use complex conjugation on a scalar power of the cusp matrix, then the cyclotomic orbit of its two eigenvalues. Three elliptic maps of degrees 4, 3 and 6 cover every finite order triple. On their universal cover, scalar puncture monodromy makes the bounded period map single-valued and constant. Filling one scalar cusp gives the same argument on the universal cover of the twice-punctured line.

**Why it mattered in the search**

This closes the proposed recovery of the rational Beal parameter from a varying Q-defined GL2-type factor whose three cusp actions are killed by contact. It gives no height or exponent bound on a primitive equality.

**What this argument left unresolved**

No primitive equality is excluded. The equality alone supplies no family action from endomorphisms occurring only on a special fibre, no restriction of the base prime support at an infinite-inertia cusp, and no recovery of parameters from an arithmetic twist of a constant moduli point.

**Sources cited in the record** · [S113](../sources/s076.md#s113) [S732](../sources/s676.md#s732)

[Read the note](../../proofs/CyclicCoverReduction.md#rank-two-with-coefficient-endomorphisms-over-the-rational-base) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/rank-two-rational-cusp-inertia.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CyclicCoverReduction.md](../../proofs/CyclicCoverReduction.md#rank-two-with-coefficient-endomorphisms-over-the-rational-base) — Proves the local order classification and sharpness, passage to full Betti homology, ramification of the three maps and constancy of polarized periods. Separates arithmetic twists, accidental fibre endomorphisms and coefficient actions defined only after extension.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.rational_cusp_scalar_square, Beal.rational_cusp_quadratic_ratio, Beal.rational_cusp_cover_indices` — Checks the scalar-square identity under inversion, the quadratic eigenvalue identities for all integral traces strictly between -2 and 2, and index divisibility for every sorted triple of finite projective orders. The geometric arguments are written.
- **Reference** · [jmilne.org](<https://www.jmilne.org/math/xnotes/svh.pdf#page=21>) — The Siegel period domain describes marked polarized complex abelian varieties and the holomorphic period map. Section 2 gives its bounded realization.

Recorded checks from the repository root

```sh
ssh len 'cd /opt/lean/mathlib && PATH=/opt/lean/bin:$PATH lake env lean -j1 --stdin' < lean/ThreePowers.lean
```

</details>

<a name="how-a-prime-dividing-the-right-base-splits"></a>

### How does a prime-power right base split in the field of a lifted point?

- **Setting** · Take the signature’s marked cover and a point over A^r/C^u.
- **Additional condition** · Assume C is a power of a single prime ℓ and the height exceeds the cover-dependent cutoff.

**Conclusion under these assumptions**

Primes over ℓ split among the pole-stabilizer labels with the same total local degree for each label. Full specialized Galois image already imposes these proportions at every applicable depth.

**Argument**

Follow the deck translates of a lifted point, label the poles and sum the local contributions to the height.

**Why it mattered in the search**

This restricts the possible point field on a prime-power right base, including a power of two.

**What this argument left unresolved**

An unrestricted base can have several prime divisors. The proportions give no upper height bound for a full-image field.

**Possible sources in related files** · [S232](../sources/s226.md#s232) [S245](../sources/s226.md#s245) [S264](../sources/s226.md#s264) [S664](../sources/s601.md#s664)

[Catalogue entry](../../research/catalogue/part-09.md#how-a-prime-dividing-the-right-base-splits) · [Related note](../../proofs/DeckOrbitHeights.md) · [Source record (JSON)](../records/how-a-prime-dividing-the-right-base-splits.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [DeckOrbitHeights.md](../../proofs/DeckOrbitHeights.md#when-the-right-base-is-a-prime-power) — Primes over ℓ split among the pole-stabilizer labels with the same total local degree for each label. Full specialized Galois image already imposes these proportions at every applicable depth.
- **Reference** · [DeckOrbitHeights.md](../../proofs/DeckOrbitHeights.md#reach-for-beal) — Full image realizes the local proportions independently of a power equation.

</details>

<a name="rational-elliptic-factors-and-inertia-of-a-diagonal-sextic"></a>

### How do the three coefficients distinguish all rational elliptic factors of a diagonal sextic?

- **Setting** · For any nonzero rational c₁,c₂,c₃ let C be the smooth projective diagonal sextic c₁X₁⁶+c₂X₂⁶=c₃X₃⁶. Neither a rational point nor power labels are required for the isogeny and inertia formulas.
- **Additional condition** · For the sufficient criterion take pairwise coprime positive integer coefficients. At each coefficient require gcd(6, {v&#95;ℓ(cᵢ) for prime divisors ℓ&gt;3})=1. An empty list gives gcd 6. A rational base point is supplied whenever C comes from an integer equality.

**Conclusion under these assumptions**

Up to Q-isogeny J&#95;C is the product of ten rational elliptic curves indexed by the ordered positive weight triples w of sum six. At ℓ&gt;3 the factor has inertia image of exact order 6/gcd(6, Σ wᵢv&#95;ℓ(cᵢ)) on its rational 2-adic Tate module. Under the stated gcd criterion the ten rational isogeny classes are all different.

**Argument**

Use adjunction on the smooth plane sextic and the conjugate characters in degree-one cohomology. Clear denominators in the rational projectors and check Galois descent. A sixth root of a uniformizer trivializes all coefficient twists over the maximal unramified local extension. Apply the character pair to its inertia generator and separate the three permutation types of weights.

**Why it mattered in the search**

This excludes a repeated rational elliptic factor throughout a testable coefficient range in every placement. The primitive two-odd-power seed meets the criterion. It answers the structural height proposal there without excluding any Beal equality.

**What this argument left unresolved**

Matching inertia orders alone do not prove isogeny. Equal summand coefficients give a sufficient symmetry in a different range. The global even power, the rational ranks of possible targets and effective bounds for eligible primitive points remain separate inputs.

**Sources cited in the record** · [S004](../sources/s001.md#s004) [S330](../sources/s301.md#s330)

[Catalogue entry](../../research/catalogue/part-07.md#elliptic-maps-from-the-diagonal-sextic) · [Related note](../../proofs/DiagonalSextic.md) · [Computation (supporting steps)](../../scripts/verify_diagonal_sextic.py) · [Source record (JSON)](../records/rational-elliptic-factors-and-inertia-of-a-diagonal-sextic.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [DiagonalSextic.md](../../proofs/DiagonalSextic.md#the-ten-factors-over-the-rationals) — Constructs the ten Q-defined elliptic subvarieties by explicit endomorphisms and proves their product accounts for all of J&#95;C.
- **Written argument · claim** · [DiagonalSextic.md](../../proofs/DiagonalSextic.md#distinguishing-the-coefficient-twists) — Proves the exact inertia order, the sufficient criterion for pairwise nonisogeny and the ranks of Hom to every rational elliptic target under that criterion.
- **Computation · support** · [verify_diagonal_sextic.py](../../scripts/verify_diagonal_sextic.py) — Checks all ten projector numerators on every character using integer sixth-root traces, the global coefficients and seed, and the ten distinct inertia order triples from the proved twist formula. No Mordell–Weil ranks are computed.
  - All 36 diagonal automorphisms modulo simultaneous scaling, the full 36-character group, 10 positive weights of sum six and their inverses, and the specified primitive seed.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-1978-099-6>) — Koblitz–Rohrlich, §1, describes the classical character-factor decomposition of the complex Fermat Jacobian. Rational descent and the coefficient twists are treated in the written proof.
- **Reference** · [annals.math.princeton.edu](<https://annals.math.princeton.edu/1968/88-3/p05>) — Serre–Tate, Theorem 1, supplies the unramified prime-to-residue-characteristic Tate module at good reduction, used for the untwisted model.

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_diagonal_sextic.py
```

</details>

**Refutes**

- [Does the diagonal sextic always give two independent maps to one elliptic curve?](congruences.md#repeated-elliptic-factor-of-the-diagonal-sextic)

<a name="torsion-projections-of-the-primitive-sextic-point"></a>

### Can the point from a primitive Beal equality have a torsion projection?

- **Setting** · For a primitive positive sum T₁+T₂=T₃, take the three actual positive sixth-power-free parts cᵢ and write Tᵢ=cᵢxᵢ⁶. Let P=(x₁:x₂:x₃) on the smooth plane sextic C with those coefficients. In a Beal candidate all three Tᵢ are nonunit integer powers with independently reduced exponents 4 or odd primes. The definition uses no height restriction or prescribed prime divisor.
- **Setting** · Let H&#95;C be the rational degree-six hyperplane class. The normalized point on each factor is Q&#95;w(P)=(36e&#95;w)(6&#91;P&#93;−H&#95;C). Use this same divisor construction and its transported maps on all twists. Choosing P itself as the base point of an Abel–Jacobi map would instead send it to zero.
- **Input** · The ten rational endomorphisms 36e&#95;w have elliptic images D&#95;w whose product is isogenous over Q to J&#95;C. They are available whether some images are isogenous or all ten are distinct. [DiagonalSextic.md](../../proofs/DiagonalSextic.md#the-ten-factors-over-the-rationals)

**Conclusion under these assumptions**

For every primitive Beal equality in every independently reduced signature, all ten Q&#95;w(P) are of infinite order. The only positive primitive sums with a torsion projection are, up to exchange, 1+1=2, 1+3=4 and 1+8=9. None supports the three original nonunit powers.

**Argument**

Write the ten maps directly over Q on the coefficient twists. Identify their differential characters and degrees and push forward a coordinate line. The rational torsion fibers of h=X³/D on their Mordell targets give linear or quadratic equations for the positive summand ratio. Recover the unique primitive pair at each rational ratio and test all the nonunit powers.

**Why it mattered in the search**

A rational elliptic isogeny factor of rank zero at specified coefficients excludes every primitive Beal equality there. Rank J&#95;C(Q) is at least ten for every candidate. The same rank restriction holds on ordinary primitive sums with nonunit summands.

**What this argument left unresolved**

Rank at least ten already occurs for 2+3=5. The rank restriction alone places no effective bound on heights or test of the three original powers on positive-rank tuples. Repeated targets still need a separate rank comparison.

**Sources cited in the record** · [S829](../sources/s826.md#s829)

[Catalogue entry](../../research/catalogue/part-07.md#torsion-images-of-the-primitive-sextic-point) · [Related note](../../proofs/DiagonalSextic.md) · [Computation (supporting steps)](../../scripts/verify_sextic_projections.py) · [Source record (JSON)](../records/torsion-projections-of-the-primitive-sextic-point.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [DiagonalSextic.md](../../proofs/DiagonalSextic.md#the-ten-factors-over-the-rationals) — Defines the ten Q-rational elliptic projections and proves that their images account for the full Jacobian. It does not determine the orders of the images of the marked primitive point.
- **Written argument · support** · [DiagonalSextic.md](../../proofs/DiagonalSextic.md#distinguishing-the-coefficient-twists) — Coordinate rescaling identifies the curve with the Fermat sextic after adjoining the coefficient roots and respects the projectors. The previous arithmetic certificate distinguishes the factors at the seed without computing any Mordell–Weil ranks.
- **Reference** · [numdam.org](<https://www.numdam.org/item/PMIHES_1977__47__33_0/>) — Mazur, Modular curves and the Eisenstein ideal, Theorem (5.1), provides the general rational elliptic torsion list considered in the original question. The sharper Mordell-curve calculation in the proof identifies the individual fibers.
- **Written argument · claim** · [SexticPointProjections.md](../../proofs/SexticPointProjections.md) — Identifies each normalized point by an integral pullback formula, classifies all ten rational torsion fibers in every placement, and checks all exceptional original terms. No height, rank, support or distinct-label hypothesis is used.
- **Computation · support** · [verify_sextic_projections.py](../../scripts/verify_sextic_projections.py) — Checks the identities and all positive rational roots symbolically, the original powers of the exceptional terms, and 70 exact point orders over Q with PARI 2.15.4. The line pushforward and induced maps on Jacobians have written proofs.
  - Ten generic maps and all four torsion values at each weight. The exact-order controls use all five ordered exceptions, 2+3=5 and the previous two-odd-power seed.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with sympy==1.14.0 --with cypari==2.5.7 python -B scripts/verify_sextic_projections.py
```

</details>

**Uses**

- [How do the three coefficients distinguish all rational elliptic factors of a diagonal sextic?](covers.md#rational-elliptic-factors-and-inertia-of-a-diagonal-sextic)

**See also**

- [Does the diagonal sextic always give two independent maps to one elliptic curve?](congruences.md#repeated-elliptic-factor-of-the-diagonal-sextic)

<a name="what-a-finite-list-of-brauer-conditions-can-detect"></a>

### Can a finite collection of Brauer conditions exclude locally primitive points?

- **Setting** · Fix any reduced exponent triple, allowing fourth powers and repeated labels.
- **Additional condition** · Choose any finite list of Brauer classes on the open three-power surface.

**Conclusion under these assumptions**

There are compatible nonzero integral local points at every finite prime, at least two units at each, passing all the chosen classes and realizing any prescribed positive real point.

**Argument**

Combine purity and approximation at the exceptional places with all-unit points at sufficiently large primes, then use reciprocity.

**Why it mattered in the search**

This shows that finite Brauer tests of the stated kind cannot exclude every primitive candidate across a signature.

**What this argument left unresolved**

The local coordinates vary with the place. A global primitive integral point still needs all three powers at once.

**Possible sources in related files** · [S064](../sources/s001.md#s064) [S143](../sources/s076.md#s143) [S316](../sources/s301.md#s316) [S323](../sources/s301.md#s323) [S526](../sources/s526.md#s526) [S716](../sources/s676.md#s716)

[Catalogue entry](../../research/catalogue/part-08.md#what-a-finite-list-of-brauer-conditions-can-detect) · [Related note](../../proofs/FiniteBrauerTests.md) · [Source record (JSON)](../records/what-a-finite-list-of-brauer-conditions-can-detect.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FiniteBrauerTests.md](../../proofs/FiniteBrauerTests.md) — There are compatible nonzero integral local points at every finite prime, at least two units at each, passing all the chosen classes and realizing any prescribed positive real point.

</details>

<a name="dimension-of-abelian-quotients-at-the-smaller-conic-exponent"></a>

### Does reduction at the smaller exponent rule out maps to curves of small genus?

- **Setting** · Start with an arbitrary positive primitive equality of three nonunit powers at any height. Choose two distinct terms with distinct odd prime labels p&lt;q, and put D=sf(XYH). Use the field K of degree at most four and the class-group localization S computed from the ordered square classes. No auxiliary divisor of a base is specified.
- **Additional condition** · Require that p is outside the rational primes below finite S, a finite exception set computable at fixed D. Test all ε,η in the S-unit group, which includes the choices supplied by an equality. For each twist allow every finite number-field extension F/K of degree strictly less than q.
- **Input** · The actual point has two factor ratios εξ^p and ηυ^q, where ε and η are S-units, and lies on the smooth projective twist of ηy^q=(εx^p−1)/(εx^p+1). At every place away from 2D the ratios retain the selected terms’ half-multiplicities. The third exponent constrains the remaining primitive coordinate. [FourConicFactorQuotients.md](../../proofs/FourConicFactorQuotients.md#the-twist-from-the-actual-terms)
- **Input** · On the geometric curve the least positive genus among quotients by automorphism groups is (p−1)(q−1)/4. This does not classify abelian quotients or arbitrary maps over a specified field. [FourConicFactorQuotients.md](../../proofs/FourConicFactorQuotients.md#minimum-positive-quotient-genus)

**Conclusion under these assumptions**

For every K,S,p,q and twist in the setting, every positive-dimensional abelian variety A over F admitting a surjection from the base-changed Jacobian has 2 dim A≥q−1. In particular every positive-genus curve admitting a nonconstant F-map from the twist has genus at least (q−1)/2.

**Argument**

At a completion above p, remove both unit twists while keeping the ramification index prime to q. A tame extension of degree q gives two connected components of equal genus meeting over one node. Their cohomology fills the generic first cohomology. A generator of the tame extension rotates both components with rational quotient on each. Apply Eisenstein to Φ&#95;q(1+T) over the auxiliary Tate field Q&#95;q and restrict the inertia action to the cohomology of each target.

**Why it mattered in the search**

At fixed D, after the finite exceptions for p, the dimensions of all such positive-dimensional targets grow with q. A separate construction of a target of dimension at most h over these fields would imply q≤2h+1. The equality supplies a point, and the dimension theorem leaves the existence of the equality open.

**What this argument left unresolved**

A bound on a label would need an independent construction of a target of bounded positive dimension over an eligible field, or a new restriction on the primitive twist point using the third whole power. Primes below S, other label choices and quotient fields outside the proved ramification condition remain outside the uniform conclusion. There is no exclusion of a Beal equality.

**Sources cited in the record** · [S026](../sources/s001.md#s026)

[Catalogue entry](../../research/catalogue/part-02.md#abelian-quotients-at-the-smaller-conic-exponent) · [Related note](../../proofs/FourConicFactorQuotients.md) · [Source record (JSON)](../records/dimension-of-abelian-quotients-at-the-smaller-conic-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FourConicFactorQuotients.md](../../proofs/FourConicFactorQuotients.md#the-twist-from-the-actual-terms) — Constructs the twist and its K-point from the same primitive equality, with a fixed S at fixed square-class allocation.
- **Written argument · support** · [FourConicFactorQuotients.md](../../proofs/FourConicFactorQuotients.md#the-full-geometric-automorphism-group) — Gives the degree-q cover of the x-line, its branch points and the total genus (p−1)(q−1) over the algebraic closure.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/1211.4459>) — Bouw and Wewers give the tame Kummer normalization criterion in Proposition 4.5 and the semistable cohomology comparison in Theorem 2.4 and Lemma 2.7.
- **Written argument · claim** · [ConicClusterInertia.md](../../proofs/ConicClusterInertia.md) — Every choice of the two labels on distinct terms at every height, each allowed S-unit twist and every F/K of degree less than q. The full H¹ contains no vectors fixed by the displayed inertia element. Its irreducible cyclotomic factor forces the claimed bound for all abelian quotients and all nonconstant maps to positive-genus curves.

</details>

**Uses**

- [What point on the four-factor twist and which exact valuations does the original primitive equality supply?](covers.md#twist-from-four-marked-conic-factors)

**Extends**

- [Can symmetry reduce the curve from two exponents to bounded genus?](covers.md#bounded-genus-quotients-of-the-four-conic-factors)

**See also**

- [What is the exact minimum positive genus over all geometric symmetry quotients of the four-factor curve?](covers.md#minimum-positive-genus-of-the-four-factor-quotients)

<a name="minimum-positive-genus-of-the-four-factor-quotients"></a>

### What is the exact minimum positive genus over all geometric symmetry quotients of the four-factor curve?

- **Setting** · For every two distinct odd primes p,q, take the smooth projective model over Q̄ of y^q=(x^p−1)/(x^p+1), or any curve geometrically isomorphic to it. Allow every subgroup J of the full geometric automorphism group.
- **Input** · Two generating rational subfields of indices m,m give genus at most (m−1)² by Castelnuovo–Severi. [intlpress.com](<https://intlpress.com/site/pub/files/_fulltext/journals/mrl/2007/0014/0004/MRL-2007-0014-0004-a014.pdf#page=3>)
- **Input** · In characteristic zero Riemann–Hurwitz for a finite automorphism group counts the sum of |J&#95;P|−1 over all points. [stacks.math.columbia.edu](<https://stacks.math.columbia.edu/tag/0C1B>)

**Conclusion under these assumptions**

Write g=(p−1)(q−1). The full group is the product of dihedral groups of orders 2p,2q. Every J meeting the rotation group μ&#95;p×μ&#95;q nontrivially gives genus zero. Every other J has order 1, 2 or 4 and gives genus g/|J|. All three positive genera occur, so the exact minimum is g/4.

**Argument**

Riemann–Hurwitz gives g from the simple zeros and poles. The smaller prime-degree rational subfield is unique by Castelnuovo–Severi and primality of its index. The faithful base action preserves a regular polygon on the complex unit circle, giving the sharp automorphism bound 4pq. Count the fixed points of the three visible involutions and their rotation conjugates and apply Riemann–Hurwitz to each subgroup disjoint from rotations.

**Why it mattered in the search**

Even after passage from the arithmetic coefficient field to the algebraic closure, these symmetry quotients cannot have bounded positive genus as the two selected labels grow. This closes the proposed bounded-genus step on genuine twist points without excluding a Beal equality.

**What this argument left unresolved**

This classification covers quotients by geometric automorphisms. General maps, Jacobian factors, and the arithmetic conditions on positive primitive twist points require separate input.

**Sources cited in the record** · [S439](../sources/s376.md#s439) [S661](../sources/s601.md#s661)

[Catalogue entry](../../research/catalogue/part-02.md#quotients-of-the-curve-from-four-conic-factors) · [Related note](../../proofs/FourConicFactorQuotients.md) · [Lean (supporting steps)](../../lean/FourConicFactorQuotients.lean) · [Computation (supporting steps)](../../scripts/verify_four_conic_factor_quotients.py) · [Source record (JSON)](../records/minimum-positive-genus-of-the-four-factor-quotients.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FourConicFactorQuotients.md](../../proofs/FourConicFactorQuotients.md#the-full-geometric-automorphism-group) — All distinct odd primes in either order. Proves that every automorphism descends to the same smaller-degree projection and that the visible rotations and involutions attain the full bound.
- **Written argument · claim** · [FourConicFactorQuotients.md](../../proofs/FourConicFactorQuotients.md#minimum-positive-quotient-genus) — All geometric subgroups, including conjugate lifts, the projective boundary and the attaining Klein four group. Gives the entire quotient-genus classification.
- **Lean · support** · [FourConicFactorQuotients.lean](../../lean/FourConicFactorQuotients.lean) `Beal.FourConicFactorQuotients.signed_branch_symmetries` — Both generators preserve the bihomogeneous equation on the powered coordinates with the indicated signs.
- **Lean · support** · [FourConicFactorQuotients.lean](../../lean/FourConicFactorQuotients.lean) `Beal.FourConicFactorQuotients.quotient_genus_product` — The integral Riemann–Hurwitz equation with two fixed points per nonidentity element implies g=|J|g&#95;J.
- **Computation · support** · [verify_four_conic_factor_quotients.py](../../scripts/verify_four_conic_factor_quotients.py) — Checks the exact fixed sets of all three involutions including boundary points, using SymPy 1.14.0. Completeness of the automorphism group is proved in the note.
  - Exact homogeneous coordinates in Q(i) on {0,∞,1,−1,i,−i} in both slots. For each visible involution all fixed candidates lie here. The four possible pairs of odd residue classes modulo four cover the evaluations for every odd p,q.

Recorded checks from the repository root

```sh
lean lean/FourConicFactorQuotients.lean
uv run scripts/verify_four_conic_factor_quotients.py
```

</details>

**See also**

- [What point on the four-factor twist and which exact valuations does the original primitive equality supply?](covers.md#twist-from-four-marked-conic-factors)

**Refutes**

- [Can symmetry reduce the curve from two exponents to bounded genus?](covers.md#bounded-genus-quotients-of-the-four-conic-factors)

<a name="twist-from-four-marked-conic-factors"></a>

### What point on the four-factor twist and which exact valuations does the original primitive equality supply?

- **Setting** · Any primitive positive three-nonunit-power equality M₁+M₂=M₃ at any height. Write Mᵢ=dᵢzᵢ² with positive squarefree dᵢ, D=d₁d₂d₃, and (A₁,A₂,A₃)=(d₁,d₂,−d₃). The equation supplies these data and the conic.
- **Additional condition** · Select two distinct terms i,j carrying distinct odd prime whole labels p,q. The third slot k, its label, all prime support, all multiplicities and the parity placement are free.

**Conclusion under these assumptions**

In K=Q(√(−Aᵢ/Aₖ),√(−Aⱼ/Aₖ)), the two ordered factor ratios t,h on the original point satisfy h=(t−1)/(t+1). For every prime ideal v over ℓ∤2D their absolute valuations are exactly vℓ(Mᵢ)/2 and vℓ(Mⱼ)/2. For a computable S fixed by the coefficient allocation, they equal εξ^p and ηυ^q with ξ,υ in K&#42; and ε,η S-units. Thus the same primitive input yields a K-point on ηυ^q=(εξ^p−1)/(εξ^p+1), geometrically a twist of C&#95;{p,q}.

**Argument**

Scale to U²+V²=W² and use the projective coordinates &#91;2mn:m²−n²:m²+n²&#93;. The factors of the two norm identities with products U² and V² are disjoint at every place over a good prime dividing the corresponding coordinate. Localize once to principalize the fractional ideal roots of the two ratios.

**Why it mattered in the search**

This retains the full depths at the actual moving primes, including primes equal to a label outside 2D. The extra power on the third coordinate remains an arithmetic condition on the same projective point.

**What this argument left unresolved**

A converse would require the third whole power and the original rational, primitive and positive normalization. The two chosen unit classes can vary with the point and the exponents.

**Possible sources in related files** · [S439](../sources/s376.md#s439) [S661](../sources/s601.md#s661) [S687](../sources/s676.md#s687)

[Catalogue entry](../../research/catalogue/part-02.md#quotients-of-the-curve-from-four-conic-factors) · [Related note](../../proofs/FourConicFactorQuotients.md) · [Lean (supporting steps)](../../lean/FourConicFactorQuotients.lean) · [Computation (supporting steps)](../../scripts/verify_four_conic_factor_quotients.py) · [Source record (JSON)](../records/twist-from-four-marked-conic-factors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FourConicFactorQuotients.md](../../proofs/FourConicFactorQuotients.md#the-twist-from-the-actual-terms) — Every indicated ordered pair and signed placement on the same input, all nonzero charts, the harmonic branch pairs, the field of degree at most four and the coefficient-only enlargement of S. Gives the full signed valuation alternatives and the third coordinate requirement, including a fourth power.
- **Lean · support** · [FourConicFactorQuotients.lean](../../lean/FourConicFactorQuotients.lean) `Beal.FourConicFactorQuotients.conic_factor_identities` — Both norm products and the cleared linear-fractional relation in a commutative ring with the normalized conic identity.
- **Computation · support** · [verify_four_conic_factor_quotients.py](../../scripts/verify_four_conic_factor_quotients.py) — Verifies both projective ratios by polynomial identities, with no integer-point sampling.
  - Two independent formal parameters m,n over Q, using SymPy 1.14.0.

Recorded checks from the repository root

```sh
lean lean/FourConicFactorQuotients.lean
uv run scripts/verify_four_conic_factor_quotients.py
```

</details>

**Extends**

- [Can symmetry reduce the curve from two exponents to bounded genus?](covers.md#bounded-genus-quotients-of-the-four-conic-factors)
- [Which ratios of linear forms become prime powers after extracting all six labelled conic factors?](covers.md#power-ratios-of-lines-on-the-six-factor-conic-cover)

<a name="a-common-order-prime-on-the-even-term"></a>

### Do both odd-term exponents constrain the same prime of the even term?

- **Setting** · Take a positive primitive equality M₁+M₂=M₃ in nonunit integer powers with any reduced labels, including one of least height. Write Mₐ=dₐzₐ², with positive squarefree parts, A=(d₁,d₂,−d₃), and D=d₁d₂d₃. Exactly one term E=Mₖ is even. Its base, exponent and prime support are unrestricted.
- **Setting** · For an odd prime ℓ outside D, χᵢ(ℓ) and χⱼ(ℓ) are the Legendre symbols of −AⱼAₖ and −AᵢAₖ respectively. A rational square radicand has symbol +1.
- **Additional condition** · Consider the large and distinct case on the two odd terms Mᵢ,Mⱼ. Their selected labels p,q are distinct odd primes above a proposed computable cutoff B(D). The terms can be the two summands or one summand and the height. No prime of E is prescribed.
- **Input** · Each odd-term ratio has trivial dyadic correction. After the fixed class-number power, any remaining real nonsplit multiplier is a power of its ordinary fundamental unit, with residue determined modulo the term’s label. The imaginary height has only a root of unity left. [IntrinsicFactorMultipliers.md](../../proofs/IntrinsicFactorMultipliers.md#ordinary-units-and-the-exact-finite-list-criterion)

**Unproved target**

There is a computable function B of D such that, for every equality and each presentation satisfying p,q&gt;B(D) as above, there is an odd prime ℓ dividing the even term, outside 2Dpq, for which both p divides ℓ−χᵢ(ℓ) and q divides ℓ−χⱼ(ℓ). The same rational prime must satisfy both conditions, with its actual splitting signs.

**Route considered**

With B(D)=max(5,3D), remove the fixed class-number exponent by Bézout and compare the normalized ratio with the generator and its conjugate. Intersect the two corrected squared trace cofactors as divisors of the same E. The real difference trace bounds the odd height by E raised to p/(p−1), including a smaller even summand. Test the surviving fundamental unit against the actual companion primes.

**Why it mattered in the search**

A proof would eliminate every even base with no such common divisor when the two odd terms have large distinct prime exponents, including all powers of two in that range. A common prime satisfies pq | ℓ²−1. Its existence alone leaves its size and the exponents unbounded and leaves Beal open.

**What this argument left unresolved**

Without a common prime there must be a nonsplit odd summand whose ordinary unit residue is nonzero while its fundamental unit is a local power over every companion prime. At odd height this concerns the unique odd summand, at even height at least one of the two. The three whole powers have yet to rule out this alternative or to force the simultaneous congruences there by another argument. Such a unit blocks the trace factorization, and does not imply failure of the congruences.

**Possible sources in related files** · [S263](../sources/s226.md#s263) [S316](../sources/s301.md#s316) [S463](../sources/s451.md#s463) [S572](../sources/s526.md#s572) [S574](../sources/s526.md#s574) [S580](../sources/s526.md#s580) [S648](../sources/s601.md#s648) [S661](../sources/s601.md#s661) [S677](../sources/s676.md#s677) [S725](../sources/s676.md#s725) [S767](../sources/s751.md#s767) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-03.md#the-two-odd-exponents-at-one-prime-of-the-even-term) · [Related note](../../proofs/IntrinsicFactorMultipliers.md) · [Source record (JSON)](../records/a-common-order-prime-on-the-even-term.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [IntrinsicFactorMultipliers.md](../../proofs/IntrinsicFactorMultipliers.md#what-the-two-companion-powers-impose) — The signed factors on an odd term give local power conditions at every companion prime for labels at least five. If the ordinary unit is detected there, its residue vanishes. The proof allows nondetection on an entire companion support.
- **Written argument · support** · [LeastHeightDescent.md](../../proofs/LeastHeightDescent.md#the-two-real-orderings-of-the-same-pair) — A zero real class for the isolated odd summand gives exact prefactors and positive trace cofactors on both companions. Individual cofactor primes away from its label carry a specified order in the split or nonsplit quadratic group.
- **Written argument · support** · [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#prime-support-and-a-smaller-equality) — For an odd height with principal descent, the prefactors sum to the height base. The ordinary cofactor divisors on each summand obey the signed order condition for the height label.
- **Written argument · support** · [IntrinsicFactorMultipliers.md](../../proofs/IntrinsicFactorMultipliers.md#a-primitive-integer-control-with-arbitrary-real-unit-residue) — The fixed-allocation integer example has one genuine high exponent and realizes every real unit residue on that term. Its two companion higher powers fail, and it does not decide the common-prime claim.
- **Written argument · support** · [CommonEvenOrderPrimes.md](../../proofs/CommonEvenOrderPrimes.md) — Both roots in their intrinsic fields force a common part of full multiplicities exceeding one, with explicit size, both exponents’ splitting signs and equal first depths on each common prime. At odd height only the real summand extraction needs a unit test. At even height every nonsplit real extraction needs one. At a prime satisfying one order and missing the other, the second real unit is automatically a local power away from 2Dpq. A nonzero real residue leaves an irreducible degree-r unit-twisted trace binomial. This does not decide the requested congruences on that branch.

</details>

**Extends**

- [What exactly remains after principalizing the three cyclic factor ratios, and when do the companion powers remove it?](covers.md#ordinary-unit-criterion-for-the-intrinsic-factor-ratios)

**See also**

- [Can the square classes fix the possible multipliers for the height and one summand?](covers.md#fixed-multipliers-for-two-quadratic-factor-ratios)
- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)
- [Can a rational change of parameter descend using only the three prescribed multiplicities?](strategy.md#when-changing-the-isolated-term-can-lower-height)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Can full local tests on both companion supports leave every ordinary unit residue on a genuine summand?](covers.md#free-real-unit-residue-on-a-primitive-pell-sum)

<a name="free-real-unit-residue-on-a-primitive-pell-sum"></a>

### Can full local tests on both companion supports leave every ordinary unit residue on a genuine summand?

- **Setting** · This is a relaxed integer control. Fix square classes (89,1,17) and take 89^p+y²=17z² with both other global higher-power requirements relaxed. Let p&gt;163 be any prime congruent to 19 modulo 68. Prescribe any residue κ modulo p and exact depths J≥4 and T≥1.
- **Additional condition** · For the additional simultaneous local realization of independently varying proposed companion labels take odd primes r,s&gt;p and J=r, T=(s−1)/2. They may be chosen distinct.

**Conclusion under these assumptions**

There is a primitive positive triple of the indicated form with first real residue κ, v₂(y)=J, v₁₇(z)=T, p∤yz and v₃(y)=v₁₆₃(z)=1. Its first ratio is a local pth power at every place over both companion supports. The proposed r,s are realized locally at 2,17,89,p. The maximal global exponent of y² is two by its multiplicity at 3. The maximal exponent of 17z² is one by its coprime multiplicities 2 and 1+2T at 163 and 17. No fixed list for this specific first summand works on the relaxed family.

**Argument**

In Q(√17) generate y+z√17=(33+8√17)^k(8+3√17)^p. The designated ratio has ordinary unit exponent 4mk modulo p, with m=24. Lift k at 2 and 17 one digit at a time. Simultaneously fix its congruences modulo p and lcm(p−1,3,82·163), the latter ensuring p-unit coordinates and both depth-two failures. Apply CRT and take positive k.

**Why it mattered in the search**

The control realizes exact addition, one genuine unbounded exponent, fixed distinct nonsplit real fields, the full local test on both companion supports and arbitrary compatible depths at 2 and 17. It identifies the joint global-power input missing from this method. It supplies no Beal counterexample.

**What this argument left unresolved**

Both companions fail their prescribed global powers at explicit primes. The unrestricted disjunction allows either summand and assumes all three terms are powers, so the control cannot refute it.

**Possible sources in related files** · [S572](../sources/s526.md#s572) [S580](../sources/s526.md#s580) [S677](../sources/s676.md#s677)

[Catalogue entry](../../research/catalogue/part-02.md#fixed-multipliers-for-the-height-and-one-summand) · [Related note](../../proofs/IntrinsicFactorMultipliers.md) · [Lean (supporting steps)](../../lean/IntrinsicFactorMultipliers.lean) · [Computation (supporting steps)](../../scripts/verify_intrinsic_factor_multipliers.py) · [Source record (JSON)](../records/free-real-unit-residue-on-a-primitive-pell-sum.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [IntrinsicFactorMultipliers.md](../../proofs/IntrinsicFactorMultipliers.md#a-primitive-integer-control-with-arbitrary-real-unit-residue) — All primes in the stated progression, every residue class and every pair of prescribed depths. Proves primitivity, ordinary residue, precise scope of the missing powers and the separate formal-identity obstruction.
- **Lean · support** · [IntrinsicFactorMultipliers.lean](../../lean/IntrinsicFactorMultipliers.lean) `Beal.IntrinsicFactorMultipliers.pell_product` — Multiplicativity of the integral norm on the two coordinates used in this construction.
- **Computation · support** · [verify_intrinsic_factor_multipliers.py](../../scripts/verify_intrinsic_factor_multipliers.py) — PARI 2.15.4 bnfcertify returns 1 in each field, the class numbers are (1,2,12), and the ordinary fundamental unit and the oriented generator over 89 are checked. Exact modular powering verifies all depths of the CRT index on the same coordinates. The norm identity proves addition without expanding them.
  - Certify the ordinary class numbers of Q(√17), Q(√1513), Q(√−89). At (p,r,s)=(223,227,229), verify the field identity at k=1 and construct a CRT index for residue 111, v₂(y)=227, v₁₇(z)=114, v₃(y)=v₁₆₃(z)=1 and p∤yz.

Recorded checks from the repository root

```sh
lean lean/IntrinsicFactorMultipliers.lean
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_intrinsic_factor_multipliers.py
```

</details>

**Uses**

- [What exactly remains after principalizing the three cyclic factor ratios, and when do the companion powers remove it?](covers.md#ordinary-unit-criterion-for-the-intrinsic-factor-ratios)

**See also**

- [Can the square classes fix the possible multipliers for the height and one summand?](covers.md#fixed-multipliers-for-two-quadratic-factor-ratios)

<a name="ordinary-unit-criterion-for-the-intrinsic-factor-ratios"></a>

### What exactly remains after principalizing the three cyclic factor ratios, and when do the companion powers remove it?

- **Setting** · Every primitive positive sum of three nonunit powers, in each chosen presentation with independently reduced labels rᵢ. Use the ordered positive squarefree parts dᵢ, A=(d₁,d₂,−d₃), the two signed factors Aⱼzⱼ±λᵢzₖ with λᵢ²=−AⱼAₖ, their ratio Rᵢ and m twice the lcm of the three ordinary class numbers. Include rational split signs and all dyadic placements.
- **Additional condition** · The sufficient local criterion for multiplier one selects an odd real nonsplit summand of prime label p≥5 and requires its ordinary fundamental unit to fail to be a local pth power at some place over either companion. The exact finite-list equivalence has no such hypothesis.
- **Input** · The product of the two integral factors is −AⱼAᵢzᵢ² and their sum is 2Aⱼzⱼ. [ConicPowerFactors.md](../../proofs/ConicPowerFactors.md#the-exact-reduced-denominators)

**Conclusion under these assumptions**

The height list is finite and computable. After a fixed dyadic correction, each real summand leaves just a squared norm-one ordinary unit in Rᵢ^m modulo rᵢth powers, with free exponent κᵢ well-defined modulo rᵢ. A split summand leaves no unit. Arbitrary finite pairs as in the standing question exist effectively exactly when the minimum centered summand residue is effectively bounded in the ordered square classes. For p≥5 the ratio is a local pth power at every prime of both companions, including p when present. The stated odd-summand unit test forces κᵢ=0.

**Argument**

Determine oriented factor depths; on the even target they are 1 and v₂(Mᵢ)−1. Principalize ordinary ideal roots by h=m/2 and divide by the conjugate before squaring. Test arbitrary candidate multipliers at all finite primes and in the ordinary unit group. Apply both signed trace identities at the actual companion primes, using the p-adic logarithm at p. Also compute the oriented class at every divisor of the designated base.

**Why it mattered in the search**

This supplies the two required multipliers on split, bounded-chosen-summand-label and locally detected odd-summand subfamilies. It removes all variable prime ideals and all height-unit ambiguity from the unrestricted question. An exponent or height bound would require further arithmetic even with fixed multipliers.

**What this argument left unresolved**

A bound for the centered residue of at least one real summand still needs the two global trace powers in cases where the local unit tests leave a free or varying exponent. The equality does not supply an independently proved local detection in every presentation.

**Sources cited in the record** · [S677](../sources/s676.md#s677)

[Catalogue entry](../../research/catalogue/part-02.md#fixed-multipliers-for-the-height-and-one-summand) · [Related note](../../proofs/IntrinsicFactorMultipliers.md) · [Lean (supporting steps)](../../lean/IntrinsicFactorMultipliers.lean) · [Computation (supporting steps)](../../scripts/verify_intrinsic_factor_multipliers.py) · [Source record (JSON)](../records/ordinary-unit-criterion-for-the-intrinsic-factor-ratios.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [IntrinsicFactorMultipliers.md](../../proofs/IntrinsicFactorMultipliers.md#ordinary-units-and-the-exact-finite-list-criterion) — The preceding table treats every finite prime. Gives explicit lists in the height and split fields, a necessary and sufficient criterion even for arbitrary candidate pairs, and the restrictions on fourth-power units.
- **Written argument · claim** · [IntrinsicFactorMultipliers.md](../../proofs/IntrinsicFactorMultipliers.md#what-the-two-companion-powers-impose) — Both signed whole powers on the same integer point; exact valuation depths at each companion and every oriented base divisor. Includes the local pth-power criterion in residue characteristic p and affine correction on an even summand.
- **Lean · support** · [IntrinsicFactorMultipliers.lean](../../lean/IntrinsicFactorMultipliers.lean) `Beal.IntrinsicFactorMultipliers.companion_tests` — Both denominator-cleared signed companion identities from the common norm, sum, difference and quadratic radicand.
- **Lean · support** · [IntrinsicFactorMultipliers.lean](../../lean/IntrinsicFactorMultipliers.lean) `Beal.IntrinsicFactorMultipliers.wild_companion_depth` — The full depth 2v=en with n≥3 implies v≥e+1 for e=1,2.
- **Computation · support** · [verify_intrinsic_factor_multipliers.py](../../scripts/verify_intrinsic_factor_multipliers.py) — PARI 2.15.4 verifies the table in the maximal orders, both dyadic places, the companion depths and the rational split signs. On the height 2⁵ it certifies the class group and directly checks the corrected fifth power. These are controls for the ideal calculation.
  - All three cyclic orderings on (8,17,25), (17,8,25), (9,7,16), (25,7,32) and (16,9,25), at every prime dividing twice the product. Also 9+23=2⁵ with its nonprincipal dyadic prime in Q(√−23).
- **Reference** · [warwick.ac.uk](<https://warwick.ac.uk/fac/sci/maths/people/staff/cwilliams/lecturenotes/lecturenotes.pdf#page=111>) — Proposition 8.23 gives log and exp on principal units deeper than e/(p−1). Here p≥5 and e≤2, so the whole first principal-unit group qualifies.

Recorded checks from the repository root

```sh
lean lean/IntrinsicFactorMultipliers.lean
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_intrinsic_factor_multipliers.py
```

</details>

**Extends**

- [Can the square classes fix the possible multipliers for the height and one summand?](covers.md#fixed-multipliers-for-two-quadratic-factor-ratios)

**See also**

- [Can the three powers force a forbidden Frobenius at a prime of the height base?](lehmer.md#height-base-frobenius-from-the-squarefree-parts)

<a name="a-moving-odd-prime-in-the-even-base"></a>

### Which class-group quotient would an equality force when one odd prime in the even base moves?

- **Setting** · Let a^r+c^s=B^p be a primitive signed equality with B=2^kℓ, k≥1, ℓ an odd prime and r&lt;s, r,s,p distinct primes greater than 3.
- **Additional condition** · Require gcd(rs,acB)=1 and p above the effective P(r,s).

**Conclusion under these assumptions**

Put n=rs and let J be the Jacobian of x^r+y^s=1. The class group of Q(ζ&#95;n,2^(1/n),ℓ^(1/n),J&#91;ℓ&#93;), with 2rsℓ inverted, has an equivariant quotient of dimension (r−1)(s−1) over F&#95;ℓ. After adjoining J&#91;ℓ^u&#93; for fixed u(r,s), such a quotient persists with ac also inverted.

**Argument**

Use the point on the fixed Jacobian, division over the torsion field and localization at the actual outside primes.

**Why it mattered in the search**

The testing field is independent of k,p,a,c for the fixed r,s,ℓ, and excluded outside divisibilities apply uniformly in the dyadic valuation.

**What this argument left unresolved**

A general equality need not violate the class-group condition, and an even base can have more odd prime divisors.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S206](../sources/s151.md#s206) [S476](../sources/s451.md#s476) [S555](../sources/s526.md#s555) [S727](../sources/s676.md#s727) [S730](../sources/s676.md#s730) [S787](../sources/s751.md#s787) [S802](../sources/s751.md#s802) [S819](../sources/s751.md#s819) [S823](../sources/s751.md#s823)

[Catalogue entry](../../research/catalogue/part-10.md#a-moving-odd-prime-in-the-even-base) · [Related note](../../proofs/JointFactorSelmer.md) · [Source record (JSON)](../records/a-moving-odd-prime-in-the-even-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [JointFactorSelmer.md](../../proofs/JointFactorSelmer.md) — Put n=rs and let J be the Jacobian of x^r+y^s=1. The class group of Q(ζ&#95;n,2^(1/n),ℓ^(1/n),J&#91;ℓ&#93;), with 2rsℓ inverted, has an equivariant quotient of dimension (r−1)(s−1) over F&#95;ℓ. After adjoining J&#91;ℓ^u&#93; for fixed u(r,s), such a quotient persists with ac also inverted.
- **Reference** · [JointFactorSelmer.md](../../proofs/JointFactorSelmer.md#an-exclusion-using-the-primes-of-either-outside-base) — Localization at the actual outside prime divisors preserves the required quotient after the fixed-depth extension.

</details>

<a name="mixed-power-assignments-on-three-primitive-terms"></a>

### Where must 2, 3 and the original exponents occur if both prime tests fail to meet on one term?

- **Setting** · X+Y=H is primitive and positive in three nonunit powers of independently reduced labels. All heights, placements and prime multiplicities are allowed.
- **Additional condition** · Assume each term is either a cube or a fourth power after removing all its factors of 2 and 3.

**Conclusion under these assumptions**

The even term E and the odd multiple M of three have different prime labels P,p≥5. The remaining odd term O, coprime to six, is the only genuine cube or fourth power. Outside six E and O have opposite and unique choices of auxiliary degree. The stated tests leave 108 of the 435 ordered coefficient assignments, or 54 up to exchanging summands, with the exponent restrictions in the table.

**Argument**

Normalize all cube and fourth-power choices and retain the two full valuations Pk,ph. Combine the signed (3,4,p) proposition, the odd-term and two-cube theorems, reduction modulo 9, the quartic difference factors, Bennett–Ellenberg–Ng and Darmon–Merel. Apply the (2,3,p) comparison to the two coefficient-square cases. Lift the remaining local equations at both 2 and 3.

**Why it mattered in the search**

This proves the same-term witness at every height in particular when two terms are genuine cubes or fourth powers, when 2 and 3 do not occupy two separate terms, or when the even term is a power of two. It applies to an isolated least counterexample.

**What this argument left unresolved**

Whether any retained equation admits a global primitive nonunit integer point with both specified large powers is undecided by these tests. The earlier fixed-coefficient finiteness theorem gives no list of the possible exceptional heights.

**Possible sources in related files** · [S125](../sources/s076.md#s125) [S530](../sources/s526.md#s530) [S539](../sources/s526.md#s539) [S597](../sources/s526.md#s597) [S603](../sources/s601.md#s603) [S613](../sources/s601.md#s613) [S789](../sources/s751.md#s789)

[Read the note](../../proofs/MixedPowerAssignments.md#the-remaining-coefficient-equations) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_mixed_power_assignments.py) · [Source record (JSON)](../records/mixed-power-assignments-on-three-primitive-terms.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MixedPowerAssignments.md](../../proofs/MixedPowerAssignments.md#the-remaining-coefficient-equations) — Arbitrary independent presentations, all genuine exponents and valuations, both nonzero coefficients, and every placement. The coefficient inventory is an exhaustive necessary list for the stated reductions.
- **Written argument · support** · [MixedPowerAssignments.md](../../proofs/MixedPowerAssignments.md#what-the-local-conditions-leave-open) — For each retained row, height placement, allowed exponents and compatible full depths there are simultaneous primitive local data at 2 and 3.
- **Computation · support** · [verify_mixed_power_assignments.py](../../scripts/verify_mixed_power_assignments.py) — The three surviving degree triples have 12, 18 and 24 signed equations. The script checks counts, prints every row and tests local lifts without searching integer heights.
  - 435 ordered coefficient assignments. Each of the 54 surviving signed rows is also checked at 2 and 3 for one compatible exponent pair and with or without an extra prime label 19 on the third term to four digits beyond the full depth.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.mixed_fourth_difference` — The integer product and difference of the two signed factors when the even auxiliary coefficient is four.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_mixed_power_assignments.py --list
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Can the prime-power target of a signed cube plus a fourth power be divisible by 2 or 3?](covers.md#target-coprime-to-six-for-a-cube-and-a-fourth)
- [Must the target of a sum of two cubes itself have a fourth-power-free prime beyond three?](support.md#a-fourth-power-free-prime-on-the-two-cube-target)
- [Which primitive sums can have all fourth-power witnesses away from six on the even term?](division.md#fourth-power-witness-on-an-odd-term)

**See also**

- [Must the cube and fourth-power tests succeed on the same term?](support.md#both-power-tests-on-one-term-at-every-height)

<a name="primitive-reductions-of-the-mixed-coefficient-equations"></a>

### Which of the 54 mixed equations do known primitive-solution lists exclude?

- **Setting** · Start with any positive primitive equality in nonunit powers with independently chosen reduced exponents, each four or an odd prime. The heights and the prime support of the bases are unrestricted.
- **Additional condition** · Consider the possible failure of the same-term prime tests: after removing all factors of 2 and 3 from each term, every remainder is a cube or a fourth power.
- **Additional condition** · For this test, a transfer permutes coordinates, changes permitted signs, multiplies the equation by a common rational factor and rescales each coordinate by a nonzero rational number supported at 2 and 3. A transfer used for a whole row must give integral primitive target coordinates for all allowed source depths covered by that row.
- **Input** · Such a failure has E=2ⁱxᵃ, M=3ʲyᵇ, O=zᵍ, with E even, M an odd multiple of 3, O coprime to 6 and z&gt;1. E and M carry distinct prime exponents P,p≥5 with unbounded permitted depths. The 54 signed equations have the three degree patterns in the existing table. [MixedPowerAssignments.md](../../proofs/MixedPowerAssignments.md#the-remaining-coefficient-equations)

**Conclusion under these assumptions**

Exactly the three height placements of E=2x³, M=3y³, O=z⁴ admit a primitive transfer to the four models, and part (e) excludes all three. In 21 rows rational transfers exist but every integral image has a common factor at 2 or 3. In 30 rows there is no rational transfer. The conclusions hold for every allowable depth and presentation.

**Argument**

Compare the two repeated-degree coefficients modulo cubes or fourth powers at 2 and 3, allowing one common signed permutation. Use ordinary primitivity and the full depth of the unique term at each prime to test every scalar, even one depending on the point. In the direct match, parity selects the second unit class in Jaswal's cubic descent. Check the rational-coordinate result for that class and substitute both parameters.

**Why it mattered in the search**

This removes three possible failures of the same-term prime tests at every height, across all permitted original labels. The surviving signed coefficient equations number 51. Establishing the same-term tests even on all of these would still permit a Beal counterexample satisfying the tests.

**What this argument left unresolved**

For the same-term question, exclude the prescribed nonunit powers on 9, 18 and 24 signed equations of the three respective types. For the 21 rational-only rows this would require control of points with forced common factors or another global argument. The remaining 30 need a different transfer or point theorem. No surviving coefficient pattern asserts that an integer point exists.

**Sources cited in the record** · [S335](../sources/s301.md#s335) [S478](../sources/s451.md#s478)

[Catalogue entry](../../research/catalogue/part-06.md#primitive-reductions-of-the-mixed-coefficient-equations) · [Related note](../../proofs/MixedPowerAssignments.md) · [Computation (supporting steps)](../../scripts/verify_mixed_power_assignments.py) · [Source record (JSON)](../records/primitive-reductions-of-the-mixed-coefficient-equations.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [MixedPowerAssignments.md](../../proofs/MixedPowerAssignments.md#the-remaining-coefficient-equations) — The complete necessary inventory and the exact allowed depths of its two original high powers. Thirty signed equations have two cube coordinates and twenty-four have two fourth-power coordinates.
- **Reference** · [manvirjaswal.github.io](<https://manvirjaswal.github.io/papers/seven-equations/jaswal-seven-generalized-fermat-equations.pdf#page=2>) — Theorem 1.1(d)–(g) in the author's preprint states four complete lists for primitive integer coordinates. Part (e) lists only (±1,−1,1) for w⁴+3v³+2u³=0. The theorem is stated for gcd of coordinates one.
- **Computation · support** · [verify_mixed_power_assignments.py](../../scripts/verify_mixed_power_assignments.py) — Enumerates the 12, 18 and 24 signed rows of the three respective degree patterns. The enumeration supplies the inputs to the transfer test.
  - All 435 original ordered assignments before the established filters and all 54 signed rows after exchanging summands.
- **Written argument · claim** · [MixedPrimitiveLists.md](../../proofs/MixedPrimitiveLists.md) — Classifies all rational and primitive rescalings in the specified class. All three height signs lead to (e) with an even cube root u. Equation (7.2) then has unit exponent 2 modulo 4. Both rational parameters of the resulting C3 force a zero coordinate. Includes the full remaining coefficient and label patterns.
- **Reference** · [doi.org](<https://doi.org/10.5281/zenodo.23055562>) — Versioned programs for the September 2026 preprint, including the cubic field data, 2-isogeny descent, saturation, Mordell–Weil sieve and elliptic Chabauty for Proposition 8.1. The proof assumes no GRH. MixedPrimitiveLists.md gives the input hashes, commands and scope of the replay.
- **Computation · support** · [verify_mixed_list_transfers.py](../../scripts/verify_mixed_list_transfers.py) — Finds exactly 3 primitive, 21 rational-only and 30 unmatched rows. Checks the local unit exponent and the two homogeneous substitutions. The extension from scalar residues to arbitrary integral scales and the rational-point completeness use the written proofs.
  - 54 signed rows against four coefficient vectors under all degree-preserving permutations, all scalar valuations modulo 12 at 2 and 3, all four dyadic unit residues and both C3 parameters.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_mixed_power_assignments.py --list
python3 -B scripts/verify_mixed_list_transfers.py
```

</details>

**Uses**

- [Where must 2, 3 and the original exponents occur if both prime tests fail to meet on one term?](covers.md#mixed-power-assignments-on-three-primitive-terms)
- [Which local coefficient valuations can a primitive diagonal rescaling change at a prime dividing one term?](covers.md#primitive-rescaling-at-a-prime-of-one-term)

**Extends**

- [Must the cube and fourth-power tests succeed on the same term?](support.md#both-power-tests-on-one-term-at-every-height)

<a name="target-coprime-to-six-for-a-cube-and-a-fourth"></a>

### Can the prime-power target of a signed cube plus a fourth power be divisible by 2 or 3?

- **Setting** · Consider a primitive positive equality in three nonunit powers. Allow arbitrary height and prime multiplicities.
- **Additional condition** · Two different terms are genuine powers of degrees three and four, and the third has a prime label p≥5. Orient the fourth power positively and assign signs to the odd-exponent roots, obtaining u⁴+v³=cᵖ.

**Conclusion under these assumptions**

Every such signed primitive equation has gcd(c,6)=1. Both kinds of prime from the term test then occur on the target, since the whole target can be neither a cube nor a fourth power.

**Argument**

Use the published global twist and irreducibility of the (2,3,p) Frey curve. An even target forces 54a1, and Frobenius at 7 contradicts the signed square parameter. For a target divisible by three, the viable square parameter forces the 6-twist and 96a1 in dyadic row 5. At 17 the good and removed-prime traces leave only p=13 or 17. The forced Weil-pairing types at 2 and 3 conflict for both. Published signed results handle p=5,7.

**Why it mattered in the search**

This excludes actual primitive equalities in every (3,4,p) placement for which the p-labelled base is divisible by 2 or 3, with p and all other prime divisors free.

**What this argument left unresolved**

When gcd(c,6)=1 and p≥11 this comparison leaves possible equalities. The two witnessing primes on c need not coincide.

**Sources cited in the record** · [S789](../sources/s751.md#s789)

[Read the note](../../proofs/MixedPowerAssignments.md#a-cube-and-a-fourth-power) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_mixed_power_assignments.py) · [Source record (JSON)](../records/target-coprime-to-six-for-a-cube-and-a-fourth.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MixedPowerAssignments.md](../../proofs/MixedPowerAssignments.md#a-cube-and-a-fourth-power) — Both choices of divisor of c, all signed placements and the small prime labels. The impossible two-cube and two-fourth completions give both required prime divisors on c.
- **Reference** · [mathe2.uni-bayreuth.de](<https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=5>) — Unconditional Lemma 2.3 and Proposition 2.4, Tables 1–3, the multiplicative comparison in §5 and Lemma 5.2 for dyadic row 5.
- **Computation · support** · [verify_mixed_power_assignments.py](../../scripts/verify_mixed_power_assignments.py) — Exact affine point counts give the two reference traces and all absolute differences. Euler's criterion checks the two residual primes at the symplectic step.
  - All square parameters and all cubic parameters over F7 and F17 at good reduction, and both signs at multiplicative reduction where the comparison prime differs from p.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.mixed_fourth_trace_seven` — Over F7 a good square-parameter fibre cannot have eight affine points, the count needed for trace minus one.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_mixed_power_assignments.py
lake env lean lean/ThreePowers.lean
```

</details>

**See also**

- [Must the cube and fourth-power tests succeed on the same term?](support.md#both-power-tests-on-one-term-at-every-height)

<a name="primitive-rescaling-at-a-prime-of-one-term"></a>

### Which local coefficient valuations can a primitive diagonal rescaling change at a prime dividing one term?

- **Setting** · Fix a prime, three nonzero terms with integral coordinates and coefficients and positive degrees d&#95;i, and a degree-preserving permutation. Exactly one source term o has positive valuation D&#95;o, with reduced coefficient valuation 0&lt;s&#95;o&lt;d&#95;o. The other two terms are units.
- **Additional condition** · A diagonal rescaling uses a common scalar and rational coordinate multipliers. The target coefficient valuations t&#95;i are nonnegative, at most one is positive, and max(t&#95;i) is smaller than each degree and than D&#95;o. Require an integral target with at least one coordinate a unit at this prime.

**Conclusion under these assumptions**

The common scalar has valuation zero, each target coefficient valuation equals the corresponding source valuation, and every coordinate multiplier is a unit at the prime. Matching valuations permit zero multiplier valuations in the valuation equations.

**Argument**

The two source-unit terms bound the scalar valuation below. The full depth on the third term forces a unit image on one of the first two. The difference of the scalar and coefficient valuations at the other is a multiple of its degree smaller than that degree.

**Why it mattered in the search**

At 2 and 3 these hypotheses follow from the original depths for each proposed primitive transfer of the 54 mixed Beal rows to Jaswal's four models. The lemma detects when all three image coordinates would acquire a common factor.

**What this argument left unresolved**

The lemma supplies valuation conditions for this class of rescalings. Arithmetic information on nonprimitive points or the original global powers is still needed on the other 51 signed equations.

**Possible sources in related files** · [S335](../sources/s301.md#s335) [S478](../sources/s451.md#s478)

[Read the note](../../proofs/MixedPrimitiveLists.md#primitive-rescaling-at-a-prime-of-one-term) · [Computation (supporting steps)](../../scripts/verify_mixed_list_transfers.py) · [Source record (JSON)](../records/primitive-rescaling-at-a-prime-of-one-term.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MixedPrimitiveLists.md](../../proofs/MixedPrimitiveLists.md#primitive-rescaling-at-a-prime-of-one-term) — Local argument for three terms and arbitrary degrees under the stated size and support hypotheses, allowing a scalar chosen after seeing the point.
- **Computation · support** · [verify_mixed_list_transfers.py](../../scripts/verify_mixed_list_transfers.py) — Finds the three primitive transfers and the precise common primes on the 21 rational-only rows.
  - All 54 signed rows and four target models, at both primes 2 and 3.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_mixed_list_transfers.py
```

</details>

**See also**

- [Where must 2, 3 and the original exponents occur if both prime tests fail to meet on one term?](covers.md#mixed-power-assignments-on-three-primitive-terms)

<a name="a-bound-independent-of-the-moving-odd-prime"></a>

### What does the modular reference argument prove independently of the moving odd prime?

- **Setting** · Use a primitive signed equality with even B&gt;1, prime p, and fixed distinct outside primes d,e≥7 congruent to 3 modulo 4.
- **Additional condition** · Take B=2^kℓ with k≥1 and ℓ an odd prime. Require either (i) e does not divide a and d does not divide c, (ii) d≡−1 modulo e and k is odd, or (iii) d≡−1 modulo e, e divides a and d divides c.

**Conclusion under these assumptions**

In each of these three cases the prime p is bounded by a computable P(d,e) independent of ℓ,k,a,c.

**Argument**

Compare odd-prime traces or the congruence at 2 in the opposite orientation to supply the needed modular reference.

**Why it mattered in the search**

This supplies the arithmetic input for the joint-cover bound and also covers specified broader supports.

**What this argument left unresolved**

The original method alone leaves the listed modularity and congruence alternatives. It gives no unrestricted bound as the outside pair varies.

**Possible sources in related files** · [S097](../sources/s076.md#s097) [S100](../sources/s076.md#s100) [S103](../sources/s076.md#s103) [S134](../sources/s076.md#s134) [S146](../sources/s076.md#s146) [S206](../sources/s151.md#s206) [S212](../sources/s151.md#s212) [S523](../sources/s451.md#s523) [S769](../sources/s751.md#s769) [S820](../sources/s751.md#s820)

[Catalogue entry](../../research/catalogue/part-10.md#a-bound-independent-of-the-moving-odd-prime) · [Related note](../../proofs/MovingPrimePlus.md) · [Source record (JSON)](../records/a-bound-independent-of-the-moving-odd-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MovingPrimePlus.md](../../proofs/MovingPrimePlus.md) — In each of these three cases the prime p is bounded by a computable P(d,e) independent of ℓ,k,a,c.

</details>

<a name="finitely-many-equalities-with-the-even-term-exponent-free"></a>

### Does a rational Dickson root leave infinitely many primitive equalities for fixed outside labels?

- **Setting** · Consider a signed primitive x^u+y^h=B^p with even B&gt;1, outside odd primes u,h and any integer p≥3.
- **Additional condition** · Require a rational root of the reference Dickson polynomial and either h≥7 or h=5 and u≥5.

**Conclusion under these assumptions**

Only finitely many equalities for the fixed outside labels have such a root over all p. A signed fourth power can replace x^u when h≥7.

**Argument**

Integrality of the root turns one power into a fixed binary form and Darmon–Granville gives finitely many primitive pairs.

**Why it mattered in the search**

Above the fixed-pair cutoff this removes the rational-root alternative in the smaller-reference comparison.

**What this argument left unresolved**

A general equality need not give a rational root. The finite set has no effective enumeration here.

**Possible sources in related files** · [S097](../sources/s076.md#s097) [S100](../sources/s076.md#s100) [S103](../sources/s076.md#s103) [S134](../sources/s076.md#s134) [S146](../sources/s076.md#s146) [S206](../sources/s151.md#s206) [S212](../sources/s151.md#s212) [S523](../sources/s451.md#s523) [S769](../sources/s751.md#s769) [S820](../sources/s751.md#s820)

[Catalogue entry](../../research/catalogue/part-08.md#finitely-many-equalities-with-the-even-term-exponent-free) · [Related note](../../proofs/MovingPrimePlus.md) · [Source record (JSON)](../records/finitely-many-equalities-with-the-even-term-exponent-free.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MovingPrimePlus.md](../../proofs/MovingPrimePlus.md#using-both-powers-at-one-dickson-root) — Only finitely many equalities for the fixed outside labels have such a root over all p. A signed fourth power can replace x^u when h≥7.

</details>

<a name="two-prime-middle-base-that-is-an-outside-power"></a>

### When is a two-prime even base which is itself an outside power effectively bounded?

- **Setting** · Take a primitive signed equality a^r+b^p+c^s=0 with distinct primes r,s,p&gt;3, r&lt;s and gcd(rs,abc)=1.
- **Additional condition** · Assume |b|=2^kℓ^m=B₀^r with k,m≥1 and ℓ odd prime.

**Conclusion under these assumptions**

There is an explicit bound C(r,s) for max(|a|,B₀^p) independent of ℓ,k,m, so the exponents and bases give a finite search for each fixed r,s.

**Argument**

Factor cyclotomically over the fixed coefficient field and apply the Runge bound to the outside-power branch.

**Why it mattered in the search**

This controls both height and the moving odd prime for these factorizations of the even base.

**What this argument left unresolved**

The hypothesis that the even base is an outside power need not hold. The bound does not settle the remaining finite searches.

**Possible sources in related files** · [S206](../sources/s151.md#s206) [S624](../sources/s601.md#s624) [S802](../sources/s751.md#s802)

[Catalogue entry](../../research/catalogue/part-10.md#a-moving-odd-prime-in-the-even-base) · [Related note](../../proofs/MovingPrimeRunge.md) · [Source record (JSON)](../records/two-prime-middle-base-that-is-an-outside-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MovingPrimeRunge.md](../../proofs/MovingPrimeRunge.md#a-height-bound-independent-of-the-moving-prime) — There is an explicit bound C(r,s) for max(|a|,B₀^p) independent of ℓ,k,m, so the exponents and bases give a finite search for each fixed r,s.

</details>

<a name="several-moving-odd-prime-divisors-of-the-even-base"></a>

### Does a missing small prime bound the middle exponent when many odd divisors may move?

- **Setting** · Take a primitive signed a^d+c^e=B^p with fixed distinct d,e≥7 and even B=2^kL^m, L odd square-free and gcd(m,2de)=1.
- **Additional condition** · Suppose some odd prime s≤H is absent from deL for fixed H≥3.

**Conclusion under these assumptions**

There is a computable bound p≤P(d,e,H) independent of the other primes and their sizes. This includes any fixed maximum number of odd prime divisors.

**Argument**

Use the joint-cover contact at every divisor of L and compare the large-prime alternative with the forced local trace at the missing prime.

**Why it mattered in the search**

A large-exponent equality of this shape must contain every eligible small prime. That implication helps separate bounded support from the unrestricted case.

**What this argument left unresolved**

The set of divisors can grow with p. The cutoff is unevaluated and does not determine the remaining primitive solutions.

**Possible sources in related files** · [S097](../sources/s076.md#s097) [S103](../sources/s076.md#s103) [S206](../sources/s151.md#s206) [S769](../sources/s751.md#s769) [S799](../sources/s751.md#s799) [S802](../sources/s751.md#s802) [S822](../sources/s751.md#s822)

[Catalogue entry](../../research/catalogue/part-10.md#several-moving-odd-prime-divisors-of-the-even-base) · [Related note](../../proofs/MovingSupportRunge.md) · [Source record (JSON)](../records/several-moving-odd-prime-divisors-of-the-even-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MovingSupportRunge.md](../../proofs/MovingSupportRunge.md) — There is a computable bound p≤P(d,e,H) independent of the other primes and their sizes. This includes any fixed maximum number of odd prime divisors.

</details>

<a name="rank-ten-from-a-primitive-point-on-the-diagonal-sextic"></a>

### Which primitive positive sums give ten independent points on the diagonal sextic Jacobian?

- **Setting** · Take any positive coprime integers m,n. Use the actual positive sixth-power-free parts of m,n,m+n and the resulting point P on the diagonal sextic C. The ten points are (36e&#95;w)(6&#91;P&#93;−H&#95;C) with H&#95;C the line class. All three terms, including units, may be ordinary integers.
- **Input** · The ten orthogonal character-pair projectors e&#95;w correspond to the full genus-ten Jacobian, with elliptic images over Q. [DiagonalSextic.md](../../proofs/DiagonalSextic.md#the-ten-factors-over-the-rationals)

**Conclusion under these assumptions**

Up to exchange of the summands and their weight coordinates, the only zero projections occur at 1+1=2 for weights (1,1,4),(2,2,2), at 1+3=4 for (1,3,2), and at 1+8=9 for (1,2,3). All other projections have infinite order, and the infinite-order points are independent for each sum. In particular rank J&#95;C(Q) is at least ten whenever m,n&gt;1.

**Argument**

Compute three kinds of explicit Mordell-curve quotient map, identify them on the whole Jacobian by their characters, and evaluate the line class on each. Reduce torsion to the four rational values of X³/D and solve every fiber for a positive rational summand ratio. Orthogonality of the integral projector numerators proves independence.

**Why it mattered in the search**

The lower bound applies before imposing any of the three global powers. It rules out the strict classical Chabauty rank inequality on every sextic realized by a primitive nonunit sum, and the rank inequality for an elliptic target of multiplicity one.

**What this argument left unresolved**

This lower bound gives neither an upper rank bound nor an effective height on positive-rank tuples. With a repeated target the rank of that common elliptic curve relative to its multiplicity is a separate input. A general primitive sum need not satisfy any of the three original power conditions.

**Sources cited in the record** · [S278](../sources/s226.md#s278)

[Catalogue entry](../../research/catalogue/part-07.md#torsion-images-of-the-primitive-sextic-point) · [Related note](../../proofs/SexticPointProjections.md) · [Computation (supporting steps)](../../scripts/verify_sextic_projections.py) · [Source record (JSON)](../records/rank-ten-from-a-primitive-point-on-the-diagonal-sextic.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SexticPointProjections.md](../../proofs/SexticPointProjections.md) — Works on every coefficient twist over Q, computes degrees 6 and 12 and the normalized integral classes, classifies all exceptions, and proves independence even for isogenous targets.
- **Reference** · [doi.org](<https://doi.org/10.1023/A:1000281602647>) — Gebel–Pethő–Zimmer, On Mordell’s equation, Proposition 1, p. 338, gives the unconditional rational torsion groups. The proof note independently derives the exponent and the precise four abscissa ratios.
- **Computation · support** · [verify_sextic_projections.py](../../scripts/verify_sextic_projections.py) — SymPy checks the defining equations, signed ratios, transformation characters, poles, and positive rational fibers. PARI checks the orders on the rational elliptic models of the controls. Geometric push-pull, the torsion exponent bound and independence have written proofs.
  - Generic nonzero coefficients and coordinates on each of ten maps. All 40 weight/value equations in the positive rational summand ratio. Seventy exact point orders on seven rational controls, including 2+3=5.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with sympy==1.14.0 --with cypari==2.5.7 python -B scripts/verify_sextic_projections.py
```

</details>

**Uses**

- [How do the three coefficients distinguish all rational elliptic factors of a diagonal sextic?](covers.md#rational-elliptic-factors-and-inertia-of-a-diagonal-sextic)

**See also**

- [Can the point from a primitive Beal equality have a torsion projection?](covers.md#torsion-projections-of-the-primitive-sextic-point)
