# Cubes, partitions and halving

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

Several tests start from a rational point associated to the sum. The existence of a rational half or a prescribed cube class is an additional restriction unless the note derives it. Keep signed sums separate from positive ones.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Which prime exponents does the forced CM comparison exclude on the two complementary sextics?](#cm-restriction-on-the-complementary-sextic-powers) · proved
- [Which primitive binary forms give the complementary value after imposing the square?](#primitive-binary-forms-for-the-complementary-cubic-power) · proved
- [What are the height, ideal norms and rational-prime contributions of the smaller products at the four conjugate halves?](#quartic-half-norms-and-ramification) · proved
- [Can the four conjugate halves give a radical bound over the rationals?](#radical-bound-from-the-four-conjugate-halves) · inconclusive
- [Can a forced fourth power be tested on an explicit list of genus-two curves?](#genus-two-covers-for-a-forced-fourth-power) · inconclusive
- [Can primes other than 3 obstruct the required multiplicities in a rational partition?](#power-multiplicities-in-a-rational-cube-partition) · proved
- [Which depths at 3 occur across all rational representatives of one labelled partition?](#three-adic-depths-in-a-rational-cube-partition) · proved
- [Which exponents of 2^23−1 survive the cubic class and phase tests at arbitrary height?](#surviving-cubic-class-at-23) · proved
- [Can the norm-one unit for b³−1 exclude all cube sizes at every sufficiently large prime exponent apart from the class number exceptions?](#all-large-primes-in-the-moving-cubic-family) · proved
- [What exactly obstructs a p-th root of the primitive cubic norm-one factor?](#ideal-and-unit-criterion-for-the-cubic-factor) · proved
- [Can a nonzero global norm-one unit pass the tests at every companion prime?](#nonzero-unit-compatible-at-the-companion-primes) · proved
- [Can two cube-free parts bound the exponent of a target coprime to three?](#target-exponent-with-a-cubic-unit-factor) · inconclusive
- [If every pair fails and two terms are cubes outside 2 and 3, must another pair share a bounded prime exponent?](#bounded-prime-on-a-second-pair-when-two-terms-are-cubes) · proved
- [Do two terms that are cubes outside two and three force a detecting pair at every height?](#detecting-pair-when-two-terms-are-cubes-outside-six) · proved
- [Must failure of all three pair tests put the height above the fourteenth power of the radical?](#fourteenth-power-height-exclusion-when-all-three-pairs-fail) · proved
- [Does every term prime to six carry two distinct whole prime exponents if all three pair tests fail?](#two-whole-prime-labels-in-every-three-pair-failure) · proved
- [What does the cube-free product force on the associated cubic curve?](#cubic-descent) · proved
- [Can the height be bounded effectively from the cube-free part of the product?](#effective-height-at-fixed-cube-free-product) · inconclusive
- [Does fixing the cube-free part of the product leave only finitely many heights?](#finiteness-at-fixed-cube-free-product) · proved
- [Do the cube-free parts of two terms suffice for finiteness?](#finiteness-at-two-fixed-cube-free-parts) · inconclusive
- [Can divisibility at 2 or 3 force a fixed good prime into the very same cube coordinate?](#forced-denominator-primes-at-small-cube-classes) · proved
- [Can the three power roots lift the generic point of the cubic through an isogeny?](#isogeny-lift-after-adjoining-the-three-power-roots) · proved
- [What are the simultaneous denominator depths at two and three on the two signed charts?](#joint-denominator-depths-at-six-and-twelve) · proved
- [Must one prime survive removal of both cubes and fourth powers?](#one-prime-in-the-cube-free-and-fourth-power-free-parts) · inconclusive
- [Does every counterexample have a prime at least five left after removing cubes?](#prime-beyond-three-in-the-cube-free-product) · proved
- [How large must the product of retained companion primes be at a target divisible by three?](#classical-level-bound-at-a-target-divisible-by-three) · proved
- [Which target exponents can themselves divide a cubic companion?](#moving-target-prime-dividing-a-cubic-companion) · proved
- [Which multiplier does a cubic comparison require at the even target?](#dyadic-multiplier-of-a-cubic-comparison) · proved
- [Can one cubic reference pass all coefficient-place pairing tests at full even depth?](#symplectic-cubic-reference-at-full-even-depth) · proved
- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](#base-divisor-congruent-to-one-modulo-its-exponent) · inconclusive
- [What denominator and multiple do the two isogenies actually supply on the Fermat cubic?](#fermat-cubic-denominator-and-lift) · proved
- [Does a Beal power survive as the denominator of a multiple on the Fermat cubic?](#perfect-power-denominator-on-the-fermat-cubic) · inconclusive
- [Where is the difference between two actual roots with the same prime label detected?](#repeated-power-torsion-at-the-cubic-denominator) · proved
- [Can roots modulo the cubic denominator force a new exponent on a term?](#short-common-root-at-the-cubic-denominator) · proved
- [Can a nonaxis rational comparison pass both exact companion powers at every retained prime?](#nonaxis-comparison-at-two-fixed-cube-free-parts) · proved
- [Is the normalized cubic factor itself a p-th power?](#norm-one-class-of-the-designated-power) · inconclusive
- [Can divisibility by three bound the target exponent?](#target-exponent-at-a-base-divisible-by-three) · inconclusive
- [Can the two Frey curves rule out a global match at large target exponents?](#two-frey-curves-at-primes-of-the-cubic-target) · inconclusive
- [Which even cube-free products force all coefficient primes onto one term and exclude a primitive equality?](#even-cube-free-products-with-only-constant-assignments) · proved
- [Can all three marked denominators acquire arbitrarily many new primes with two global cubes and unchanged finite valuation data?](#simultaneous-denominator-growth-with-two-genuine-cubes) · proved
- [How often can the marked point have a rational half for a fixed pair of outside primes?](#a-nonzero-cubic-two-descent-class-at-large-exponents) · proved
- [Which exponent labels preclude a rational half of the marked cubic point?](#fourth-powers-and-repeated-exponents-rule-out-rational-halves) · proved
- [Does the cubic point have to be primitive when two bases are squarefree?](#indivisible-cubic-point-from-two-squarefree-bases) · proved
- [Which odd primes detect failure of an isolated term to be a pth power through Kummer inertia?](#ramification-at-the-proposed-third-exponent) · proved
- [Which cube-free products are incompatible with an even term of 2-adic valuation three?](#the-marked-conductor-and-an-infinite-family-of-excluded-cube-classes) · proved
- [Would a finite list of splitting primes suffice to detect every nonzero cubic descent class?](#what-a-finite-list-of-splitting-primes-can-detect) · proved
- [What does a rational half of the marked point force in a least-height counterexample?](#what-rational-halving-forces-at-least-height) · proved
- [Do the three rational ideal roots give an independent obstruction in the marked class group?](#why-the-three-ideal-roots-do-not-distinguish-the-third-power) · proved
- [Can a new denominator prime bound the index of a three-power point?](#primitive-denominator-primes-at-the-largest-index-prime-power) · inconclusive
- [When does a sum of two rational cubes certify that every rational assignment is constant?](#rank-one-cube-sums-with-constant-rational-assignments) · proved
- [Can rational points exclude cube-free products that pass the local tests?](#rational-descent-for-locally-soluble-cube-partitions) · proved
- [What joint Galois image and comparison levels do the signed half curves have at the three true labels?](#joint-image-of-the-two-signed-half-curves) · proved

## Statements and arguments

<a name="cm-restriction-on-the-complementary-sextic-powers"></a>

### Which prime exponents does the forced CM comparison exclude on the two complementary sextics?

- **Setting** · Take any primitive simultaneous solution v³+2u³=a² and |v³−2u³|=b^m with a,b,|u|,|v|&gt;1, gcd(2u,v)=1 and m≥11 prime. Allow either sign of uv and all heights.
- **Additional condition** · Assume 4 divides u.
- **Input** · The signed tuple (a²,−2uv,b²) forces m≡2 mod 3 and a quadratic twist of its Freitas–Naskręcki–Stoll curve has the mod-m representation of 27a1. [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md#the-even-cube-and-the-two-remaining-heights)
- **Input** · The same primitive signed parameters r,s give two coprime nonunit signed mth powers F and G, with 3|rs and 3|r exactly when 3|v. [ComplementaryCubicPowers.md](../../proofs/ComplementaryCubicPowers.md#factorization-of-the-opposite-norm)

**Conclusion under these assumptions**

Every prime q|b differs from m and satisfies q≡χ₋₃(q) mod m. If 3|v then m cannot be 23 mod 24. If m≡17 mod 24 then m divides the one of r,s divisible by three and hence divides the even cube. If m∤rs then m is a good trace-zero prime of the fixed non-CM curve Y²=X³−66000X−7436000, a computable set of density zero.

**Argument**

Use the Tate eigenvalues at each actual prime of b and the nonsplit Cartan over Q(√−3), accounting separately for the residual characteristic. Apply the resulting congruences to both sextics, factor their sum and difference, then compare their two forced j-specializations at m using ordinary inertia.

**Why it mattered in the search**

Excludes the 4|u, 3|v, m≡23 mod 24 fourth-power and second-square configuration at every height with all base supports free. In the same dyadic family any exponent outside the fixed trace-zero set must divide rs.

**What this argument left unresolved**

The implication for m∤rs bounds a density, not the greatest possible exponent. When m|rs the fixed-j conclusion is unavailable. The CRT controls pass both product congruences at m while failing the global mth power at five. Odd u has a different comparison and its degree-twelve equation stays open.

**Sources cited in the record** · [S695](../sources/s676.md#s695) [S789](../sources/s751.md#s789)

[Read the note](../../proofs/ComplementaryCubicPowers.md#an-exponent-restriction-from-the-two-factors) · [Lean (supporting steps)](../../lean/ComplementaryCubicPowers.lean) · [Computation (supporting steps)](../../scripts/verify_complementary_cubic_powers.py) · [Source record (JSON)](../records/cm-restriction-on-the-complementary-sextic-powers.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ComplementaryCubicPowers.md](../../proofs/ComplementaryCubicPowers.md#an-exponent-restriction-from-the-two-factors) — The single CM comparison fixes the signed residue of every divisor prime. The two separate product conditions give the quadratic character exclusions, and, for m∤rs, supersingularity at one fixed nonintegral j. Open image and Chebotarev give the density statement.
- **Lean · support** · [ComplementaryCubicPowers.lean](../../lean/ComplementaryCubicPowers.lean) `Beal.ComplementaryCubicPowers.sum_and_difference` — Integer identities for the sum and difference of the sextics upon substituting R=r³, S=s³.
- **Computation · support** · [verify_complementary_cubic_powers.py](../../scripts/verify_complementary_cubic_powers.py) — Checks the characters of 3,−2,−6, exact equality of j, good-reduction support of E&#95;&#42; and the failure of the global power at five in the product-congruence control.
  - All four reduced residue classes modulo 24 congruent to 2 modulo 3, both rational specializations t=−4/11,88, one fixed elliptic model and the CRT control modulo 25.
- **Reference** · [mathe2.uni-bayreuth.de](<https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=5>) — Freitas–Naskręcki–Stoll, Lemma 2.3, Proposition 2.4, Tables 1–3 and Lemmas 6.1 and 8.2 supply the unconditional CM comparison in the stated dyadic family.
- **Reference** · [wstein.org](<https://wstein.org/sage_summer/bsd_comp/Serre-properties_galoisiennes_des_points_dordre_fini_des_courbes_elliptiques.pdf>) — Serre's inertia description for ordinary and multiplicative reduction and the open image theorem for a non-CM elliptic curve over Q.

Recorded checks from the repository root

```sh
lean lean/ComplementaryCubicPowers.lean
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_complementary_cubic_powers.py
```

</details>

**Uses**

- [Which primitive binary forms give the complementary value after imposing the square?](cubes.md#primitive-binary-forms-for-the-complementary-cubic-power)
- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)

**Extends**

- [Is there an effective upper bound on the prime exponent of the complementary cubic power?](squares.md#uniform-exponent-bound-for-the-complementary-cubic-power)

<a name="primitive-binary-forms-for-the-complementary-cubic-power"></a>

### Which primitive binary forms give the complementary value after imposing the square?

- **Setting** · At any height take v³+2u³=a², |v³−2u³|=b^m with gcd(2u,v)=1, a,b,|u|,|v|&gt;1, and any prime m≥11. The signs of u,v, all multiplicities and all supports are free.
- **Input** · These equations and their converse cover exactly the remaining fourth-power and second-square branch. Exactly one of u,v is divisible by three. [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md#the-even-cube-and-the-two-remaining-heights)

**Conclusion under these assumptions**

All primitive square solutions come from the two explicit integral parametrizations in the proof, with exact content 1 or 2 and the stated restrictions at two and three. For simultaneous solutions, 3|rs. When 4|u, F=r⁶+32s⁶ and G=r⁶−176r³s³−32s⁶ are coprime signed mth powers, both of absolute value greater than one, so b has at least two distinct prime divisors. When u is odd, the exact condition is J(r,s)=±g⁶b^m for an irreducible binary form of degree twelve and g=1 or 2. In both families the equations with the primitive parameter and nonunit conditions reconstruct the original integers.

**Argument**

Square the generator in the fixed class-number-one pure cubic field, allowing both positive unit square classes. Parametrize the two exact coefficient conics, divide out the primitive content, factor the opposite norm and solve the residual unit Thue equations unconditionally.

**Why it mattered in the search**

Rules out an entire family of fourth-power and second-square equalities at every height when 4|u and the second root base b is a prime power. It specifies the missing global equation in each of the two primitive families.

**What this argument left unresolved**

The irreducible value for odd u, or both nonunit sextic values for 4|u, must still be powers on the same parameters. The field descent by itself imposes no uniform upper bound on m.

**Sources cited in the record** · [S586](../sources/s526.md#s586)

[Read the note](../../proofs/ComplementaryCubicPowers.md#the-integral-square-parametrization) · [Lean (supporting steps)](../../lean/ComplementaryCubicPowers.lean) · [Computation (supporting steps)](../../scripts/verify_complementary_cubic_powers.py) · [Source record (JSON)](../records/primitive-binary-forms-for-the-complementary-cubic-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ComplementaryCubicPowers.md](../../proofs/ComplementaryCubicPowers.md) — Integral basis, square ideal, units, both conics, content, dyadic and triadic restrictions, signs, axes and converse. Coprimality of the sextics, their unit equations and degree-twelve irreducibility give the two alternatives.
- **Lean · support** · [ComplementaryCubicPowers.lean](../../lean/ComplementaryCubicPowers.lean) `Beal.ComplementaryCubicPowers.split_sextics` — Checks the sextic factorization over the integers. The same file checks the two cubic norm identities. Completeness of the parametrizations and the Thue calculation use the other evidence.
- **Computation · support** · [verify_complementary_cubic_powers.py](../../scripts/verify_complementary_cubic_powers.py) — PARI 2.15.4 certifies the field and fundamental unit, all integer solutions of the two unit equations (flag 1), factor degrees, signed controls and the failed Klein identities. The finite residue replay supports the normalization.
  - The fixed cubic field, both binary forms symbolically, the residue certificates at 7,11,19, all parameter pairs primitive at 2 and 3 modulo 48, both axes, both displayed controls, and the complete sextic Thue equations G=±1.
- **Reference** · [pari.math.u-bordeaux.fr](<https://pari.math.u-bordeaux.fr/dochtml/html/Polynomials_and_power_series.html#thue>) — PARI's integral Thue solver with an unconditionally initialized number field.

Recorded checks from the repository root

```sh
lean lean/ComplementaryCubicPowers.lean
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_complementary_cubic_powers.py
```

</details>

**Uses**

- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)

**Extends**

- [Is there an effective upper bound on the prime exponent of the complementary cubic power?](squares.md#uniform-exponent-bound-for-the-complementary-cubic-power)

<a name="quartic-half-norms-and-ramification"></a>

### What are the height, ideal norms and rational-prime contributions of the smaller products at the four conjugate halves?

- **Setting** · Let X+Y=H be a positive primitive equality in three powers with independently reduced labels. Set M=XYH and R=rad(M). There is one even term, with v₂(M)≥3. All base multiplicities and placements are allowed. The calculations do not require least height.
- **Additional condition** · Assume the marked point has no rational half. The equality then supplies four conjugate halves. The field K of any chosen half has degree four and signature (2,1).
- **Input** · The cubic resolvent is generated by a cube root of 4M. The signed field discriminant of K is the resolvent field discriminant times 4^&#91;v₂(M)=3&#93;·9^&#91;3 does not divide M&#93;. [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#exact-conductor-and-the-frey-quartic)

**Conclusion under these assumptions**

For t=X/H, the smaller products have ratios j,1−j,1 with projective norms X²:Y²:H². The three coprime normalized coordinate ideals have norms X²,Y²,H². The absolute logarithmic height lies between (log H)/2 and (log H+log 7)/2. If A is the radical of the product of the three ideals, N(A)|Disc K|=R⁴·2^&#91;v₂(M)=3&#93;·3^ε. Here ε=3 when 3 is absent or 3 does not divide v₃(M). Otherwise ε=0 when the 3-adic unit of 4M is ±1 modulo 9, and ε=1 in the remaining case.

**Argument**

Obtain the half parameter from its ordinate under doubling, eliminate it to get the monic quartic of j, and take all four conjugates. Ordering symmetries and fractional ideals give the finite and infinite height contributions. Newton polygons, the action on partitions and the cubic-resolvent discriminant account for all base primes, including 2 and 3.

**Why it mattered in the search**

For ℓ&gt;3 with 3 not dividing its multiplicity, the two primes above ℓ have ramification indices one and three and both have residue degree one. When a term has multiplicity equal to its noncubic reduced exponent at ℓ, equality holds in the local radical-power test. This accounts for the loss on taking norms to the rationals.

**What this argument left unresolved**

The norm identity holds before using the power labels. Improving the uniform rational inequality would require an independent restriction on the valuations or prime support of the three terms. The finite controls do not give a Beal counterexample.

**Possible sources in related files** · [S115](../sources/s076.md#s115) [S126](../sources/s076.md#s126) [S211](../sources/s151.md#s211) [S246](../sources/s226.md#s246) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S468](../sources/s451.md#s468) [S484](../sources/s451.md#s484) [S489](../sources/s451.md#s489) [S579](../sources/s526.md#s579) [S580](../sources/s526.md#s580) [S605](../sources/s601.md#s605) [S621](../sources/s601.md#s621) [S647](../sources/s601.md#s647) [S653](../sources/s601.md#s653) [S676](../sources/s676.md#s676) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S781](../sources/s751.md#s781)

[Read the note](../../proofs/ConjugateHalfNorms.md) · [Lean (supporting steps)](../../lean/Beal.lean) · [Computation (supporting steps)](../../scripts/verify_conjugate_half_norms.gp) · [Source record (JSON)](../records/quartic-half-norms-and-ramification.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ConjugateHalfNorms.md](../../proofs/ConjugateHalfNorms.md) — Identifies the actual four-point orbit and proves the norm and height formulas, common ideal, local valuations, residue-degree sums and field-discriminant correction.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.conjugate_half_fibre` — Verifies the labelled doubling polynomial over a commutative ring.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.conjugate_half_elimination` — Verifies the cleared quartic identity and the formula recovering the half parameter.
- **Lean · support** · [Beal.lean](../../lean/Beal.lean) `Beal.conjugate_half_reorderings` — Verifies the two generating changes of ordering on the equation for the smaller ratio.
- **Computation · support** · [verify_conjugate_half_norms.gp](../../scripts/verify_conjugate_half_norms.gp) — PARI/GP 2.19.1 checked the generic resultants and polynomial discriminant. On the 15 additive controls it checked prime ideals in maximal orders, denominator and common ideals, the valuation distribution and the discriminant–radical identity.
  - Generic quartic over Q(t). Finite controls (X,Y)=(1,2^m−1),(1,2^m) for 3≤m≤7, and (27,32),(27,64),(8,125),(343,8),(343,24).

Recorded checks from the repository root

```sh
lake env lean lean/Beal.lean
gp -q -f scripts/verify_conjugate_half_norms.gp
```

</details>

**Uses**

- [How do rational halves of the marked point determine the Frey mod-3 action?](modular.md#the-four-halves-determine-the-frey-mod-3-image)
- [Which cube-free products are incompatible with an even term of 2-adic valuation three?](cubes.md#the-marked-conductor-and-an-infinite-family-of-excluded-cube-classes)

**See also**

- [Does a rational half force a uniform radical bound below two thirds?](support.md#radical-bound-on-the-rational-half-branch)

<a name="radical-bound-from-the-four-conjugate-halves"></a>

### Can the four conjugate halves give a radical bound over the rationals?

- **Setting** · Take a least-height positive primitive A^r+B^s=C^u=H with R=rad(ABC). Independently allow 4 or an odd prime at each term, all placements and arbitrary base-prime multiplicities.
- **Additional condition** · Consider the branch on which the marked point P has no rational half. Then the classical Frey mod-3 image is full. The equation supplies the four conjugate halves, and the coordinates of any one generate a degree-four field K. [ModularDegree.md](../../proofs/ModularDegree.md#the-four-frey-lines-and-the-four-marked-halves)
- **Input** · A rational half already implies R^35&lt;H^22 at least height. Independently, R^156&lt;H^103 holds outside the three exceptional sets of reduced labels. [part-06.md](../../research/catalogue/part-06.md#the-radical-on-the-rational-half-branch)

**Proposed statement left undecided**

On the complementary full-image branch, the smaller products formed at the four conjugate halves imply R^156&lt;H^103 over the rationals. The saving and all constants must be uniform in the original equality and its quartic field.

**What was tried**

Compute the minimal polynomial of the ratio of smaller products on the quartic orbit. Normalize coordinate ideals at all finite places and bound both complex embeddings. Use Newton polygons and the cubic resolvent to compute the norm of the ideal radical. Compare its local valuations with each rational term's original multiplicities, including a cube or fourth-power label.

**Why it mattered in the search**

Combined with the rational-half theorem this would give R^156&lt;H^103 for every least counterexample. An independent effective height bound H≤K₀ R^(3/2) would then leave only H&lt;K₀^104 to check.

**What this argument left unresolved**

At a good prime of multiplicity equal to its label p coprime to three, the p-th power of the ideal radical exhausts the squared norm. At a cube label the three conjugates of smaller valuation can lose the factor three. An independent constraint on the actual multiplicities or prime support is needed. The target remains open on (3,5,7), (3,4,11) and the surviving two-cube family with unbounded third exponent. The independent upper height estimate is also open.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S005](../sources/s001.md#s005) [S115](../sources/s076.md#s115) [S126](../sources/s076.md#s126) [S128](../sources/s076.md#s128) [S147](../sources/s076.md#s147) [S165](../sources/s151.md#s165) [S166](../sources/s151.md#s166) [S178](../sources/s151.md#s178) [S184](../sources/s151.md#s184) [S211](../sources/s151.md#s211) [S246](../sources/s226.md#s246) [S272](../sources/s226.md#s272) [S285](../sources/s226.md#s285) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S307](../sources/s301.md#s307) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S332](../sources/s301.md#s332) [S468](../sources/s451.md#s468) [S484](../sources/s451.md#s484) [S485](../sources/s451.md#s485) [S487](../sources/s451.md#s487) [S489](../sources/s451.md#s489) [S538](../sources/s526.md#s538) [S579](../sources/s526.md#s579) [S580](../sources/s526.md#s580) [S595](../sources/s526.md#s595) [S605](../sources/s601.md#s605) [S621](../sources/s601.md#s621) [S645](../sources/s601.md#s645) [S647](../sources/s601.md#s647) [S651](../sources/s601.md#s651) [S653](../sources/s601.md#s653) [S676](../sources/s676.md#s676) [S715](../sources/s676.md#s715) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S734](../sources/s676.md#s734) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S781](../sources/s751.md#s781) [S838](../sources/s826.md#s838)

[Read the note](../../proofs/ConjugateHalfNorms.md#the-radical-loss) · [Computation (supporting steps)](../../scripts/verify_conjugate_half_norms.gp) · [Source record (JSON)](../records/radical-bound-from-the-four-conjugate-halves.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ConjugateHalfNorms.md](../../proofs/ConjugateHalfNorms.md) — The norm ratios are exactly X²:Y²:H². The absolute projective height is half log H up to a bounded archimedean contribution. For every rational prime ℓ&gt;3 with 3 not dividing v&#95;ℓ(XYH), the residue-degree sum is two. The proof computes the corrections at 2 and 3.
- **Computation · support** · [verify_conjugate_half_norms.gp](../../scripts/verify_conjugate_half_norms.gp) — Checks the generic norms and polynomial discriminant, then the ideal norms, valuation distribution and maximal-order field discriminant on the controls.
  - Symbolic resultants for the degree-four family and 15 specified primitive additive fibres with irreducible quartic and cubic resolvent.
- **Written argument · support** · [HalfRadical.md](../../proofs/HalfRadical.md#the-sizes-and-prime-factors-of-the-three-products) — Gives the reduced products, size bound and valuation transfer when the half is rational.
- **Written argument · support** · [ModularDegree.md](../../proofs/ModularDegree.md#the-four-frey-lines-and-the-four-marked-halves) — Identifies the four halves and four Frey lines together with their fields of definition and the full mod-3 criterion.
- **Written argument · support** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#exact-conductor-and-the-frey-quartic) — Gives the discriminant of the quartic field of a Frey line in terms of the rational input, including its factors at 2 and 3.

Recorded checks from the repository root

```sh
gp -q -f scripts/verify_conjugate_half_norms.gp
```

</details>

**Uses**

- [How do rational halves of the marked point determine the Frey mod-3 action?](modular.md#the-four-halves-determine-the-frey-mod-3-image)
- [Which cube-free products are incompatible with an even term of 2-adic valuation three?](cubes.md#the-marked-conductor-and-an-infinite-family-of-excluded-cube-classes)
- [Which reduced signatures can escape the radical margin 1/156?](witness.md#reciprocal-radical-partition)

**Extends**

- [Does a rational half force a uniform radical bound below two thirds?](support.md#radical-bound-on-the-rational-half-branch)

**See also**

- [What are the height, ideal norms and rational-prime contributions of the smaller products at the four conjugate halves?](cubes.md#quartic-half-norms-and-ramification)
- [Can the marked point of a primitive three-power equality have a rational half when two actual terms are cubes?](support.md#two-cube-terms-exclude-a-rational-half)

<a name="genus-two-covers-for-a-forced-fourth-power"></a>

### Can a forced fourth power be tested on an explicit list of genus-two curves?

- **Setting** · Start from any positive primitive equality in three nonunit powers with independent reduced exponents, each 4 or an odd prime. Every term has an integer cube root after removing its positive cube-free coefficient. The coefficients of two distinct terms are coprime. Signs may be absorbed into the cube roots.
- **Additional condition** · Work on the branch where one absolute term is a fourth power w⁴, w&gt;1. This can come from its original label, from its base, or from a proved constraint on its partition. Fix only the two companion cube-free parts a,b for each construction. The argument must preserve all placements, ordinary primitivity, the independent companion labels and arbitrary prime factors in their bases. No rank or nontrivial index is assumed.
- **Input** · On the rational partition with coefficients (4,49,3) at cube-free product 588, the term carrying 3 has valuation four there at every height. Its only possible reduced label in a Beal equality is 4. The seed 32+49=81 already has a fourth power and one genuine companion power. [CubePartitionDepths.md](../../proofs/CubePartitionDepths.md#a-partition-with-positive-depth-at-3)
- **Input** · Fixed coefficients and fixed hyperbolic signature (3,3,4) already give finiteness of proper solutions. That statement leaves their heights and individual points undetermined. [CubicSupport.md](../../proofs/CubicSupport.md#from-the-exponent-bound-to-finiteness)

**Proposed statement left undecided**

For every fixed coprime positive cube-free pair a,b, can one construct a finite, explicit list of genus-two curves over the rationals with reconstruction and integral primitivity tests that cover all signed primitive solutions to a u³+b v³=w⁴? Can the tests retain the original conditions on the two companion powers and give an all-height decision on a forced fourth-power partition? The first test is the assignment (4,49,3) at n=588.

**What was tried**

Use the spherical equation a u³+b v³=s². For fixed coefficients, identify a complete set of parameter families and twists, the degree-six form giving s, the two degree-four forms giving u,v, and all scale and coprimality conditions. Impose s=w² with the allowable sign to get the double covers. Verify nonsingularity, coverage and reconstruction before testing rational points. At 588 retain w=3h³, 3∤h, w&gt;1, and the original companion powers. Recover (u,v,w)=(2,1,3) as a positive control. Seek a certified exclusion or identify the first precise outstanding curve and rational-point problem.

**Why it mattered in the search**

A complete list of eligible rational points for one pair decides that fourth-power branch after testing the companion terms. The construction would also reach index one and directions of any Mordell–Weil rank. A complete exclusion at 588 would exclude that partition at every height across all original exponents. The conjecture supplies no fixed pair a,b and need not supply a fourth-power term.

**What this argument left unresolved**

The finite-list question is proved. The open all-height decision at 588 is whether the displayed genus-two curve Y²=N(A,B) has a primitive point with |Y|=h³, 3∤h, L(A,B) a signed fifth power, and 49|M(A,B)|³ a nonunit reduced power under the stated gcd conditions. No complete list of such points is certified. Other coefficient pairs and equalities with no fourth power remain for full Beal.

**Sources cited in the record** · [S681](../sources/s676.md#s681) [S788](../sources/s751.md#s788)

[Catalogue entry](../../research/catalogue/part-06.md#genus-two-curves-for-a-forced-fourth-power) · [Related note](../../proofs/CubePartitionDepths.md) · [Computation (supporting steps)](../../scripts/verify_fourth_power_covers.py) · [Source record (JSON)](../records/genus-two-covers-for-a-forced-fourth-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [CubePartitionDepths.md](../../proofs/CubePartitionDepths.md#a-partition-with-positive-depth-at-3) — Forces the fourth-power label on this whole partition without assuming any exponent in advance. It does not determine its fourth-power points.
- **Reference** · [webspace.science.uu.nl](<https://webspace.science.uu.nl/~beuke106/Fermatlectures.pdf#page=2>) — Beukers describes finite polynomial parametrizations of the primitive solutions in the spherical case for fixed coefficients. Explicit coefficient twists, reconstruction and primitive filters for this test remain to be worked out.
- **Reference** · [mathe2.uni-bayreuth.de](<https://www.mathe2.uni-bayreuth.de/stoll/papers/2_3_15-2014-04-17.pdf#page=2>) — Siksek and Stoll, Theorem 2.1, display all primitive parametrizations of x²=y³+z³, with a sextic for x, quartics for y,z, and the required congruences. Their displayed forms concern unit coefficients.
- **Written argument · support** · [MixedPrimitiveLists.md](../../proofs/MixedPrimitiveLists.md#rational-and-primitive-matches) — A rational coefficient rescaling can force a common factor on every integral image. This makes integral reconstruction a substantive requirement when transferring a known parametrization.
- **Written argument · support** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#the-finite-list-and-its-inverse) — For every fixed pair, produces a finite explicit list with exact reconstruction and unit, primitivity, sign and power filters. The integral scale is the square root of the quartics' gcd and its square divides their homogeneous resultant.
- **Written argument · support** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#the-two-twists-at-588) — The two square classes above the split prime 3 are exhaustive. One is incompatible with primitivity at 2. On the other the even companion has reduced label 5 for any fourth-power target divisible by 3 with these coefficients.
- **Written argument · support** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#the-surviving-rational-point-problem) — Gives one necessary and sufficient rational-point problem at 588 with the sixth power of h, the fifth power of z, and the independent third term all enforced. The known rational point has term 49.
- **Computation · support** · [verify_fourth_power_covers.py](../../scripts/verify_fourth_power_covers.py) — Unconditionally certifies the cubic class group and unit. It checks the general generator against both classes, recovers the seed, and verifies both conics, all resultants, normalization, sign, final sextic and a separate local control at 7. It makes no rational-point count.
  - The single coefficient pair (4,49), its two relevant cubic square classes, every primitive binary parameter modulo 32, and polynomial identities over all 3- and 7-adic residue classes used in the proof.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 --with sympy==1.14.0 python -B scripts/verify_fourth_power_covers.py
```

</details>

**Uses**

- [Which depths at 3 occur across all rational representatives of one labelled partition?](cubes.md#three-adic-depths-in-a-rational-cube-partition)

**See also**

- [Can a new denominator prime bound the index of a three-power point?](cubes.md#primitive-denominator-primes-at-the-largest-index-prime-power)
- [Do the cube-free parts of two terms suffice for finiteness?](cubes.md#finiteness-at-two-fixed-cube-free-parts)
- [Which of the 54 mixed equations do known primitive-solution lists exclude?](covers.md#primitive-reductions-of-the-mixed-coefficient-equations)

<a name="power-multiplicities-in-a-rational-cube-partition"></a>

### Can primes other than 3 obstruct the required multiplicities in a rational partition?

- **Setting** · Every primitive positive equality X+Y=H in three nonunit powers gives XYH=nt³ with n cube-free, and signed terms Mᵢ=cᵢuᵢ³ with pairwise coprime positive cube-free coefficients and c₁c₂c₃=n. The three original reduced labels are independently 4 or odd primes. If q divides cᵢ then eᵢ divides v&#95;q(cᵢ)+3v&#95;q(uᵢ), hence eᵢ≠3.
- **Additional condition** · Consider any n&gt;1 of either parity and any nonconstant assignment with a rational nonboundary seed P. At least two coefficients are nonunits. Take independent labels compatible with the occupied coefficients, and any lower bounds at the finitely many primes q dividing n other than 3. No rank or squarefree-base hypothesis is added.
- **Input** · On Jₙ: v(v+n)=u³ the class modulo rational cubes records the assignment. Adding rational 3-torsion rotates the labels. Every represented nonconstant class reconstructs a primitive signed additive triple. [RationalCubePartitions.md](../../proofs/RationalCubePartitions.md#the-image-criterion)
- **Input** · The three translates have reduced abscissa denominator uᵢ² on the integral marked model. At n=6,12 the full Mordell–Weil group and its two translated denominator subgroups give concrete obstructions involving 3. [CubicSupport.md](../../proofs/CubicSupport.md#the-two-denominators-on-the-same-marked-curve)

**Conclusion under these assumptions**

For every such n, assignment, seed, label tuple and depth thresholds, one can choose a common integer k≡1 mod 3 so that the primitive additive triple from kP in the same assignment has v&#95;q(|Mᵢ|) divisible by eᵢ and above the prescribed threshold for every q|cᵢ with q≠3. When 3|n the occupied term retains the seed's exact 3-adic valuation. The nonzero terms may be labelled in their original real sign placement.

**Argument**

At q|cᵢ the occupied chart Pᵢ has nonsingular reduction on v(v+n)=ξ³. The nonsingular residue group has order q, so q²Pᵢ is in the second formal group layer even at 2. The exact depth when v&#95;q(k)≥2 is h&#95;q(q²Pᵢ)+v&#95;q(k)−2. Prescribe v&#95;q(k) separately by the Chinese remainder theorem together with k≡1 mod 3. This fixes the 3-depth and commutes with each torsion translation. Real recurrence on the connected real curve preserves the seed placement for infinitely many positive indices.

**Why it mattered in the search**

Once a nonconstant assignment has a rational representative, every multiplicity requirement at q|n other than 3 can pass simultaneously on that orbit. If 3|n, its required multiplicity can join them on the orbit exactly when the seed already passes it. The construction allows all exponents and all base supports to vary.

**What this argument left unresolved**

Where 3|n and the seed fails at 3, ruling out the whole partition requires the rational class calculation described in the linked proof. A passing representative still needs the original integer exponents at primes outside n. Local unit power conditions, including those at a prime equal to the label, are separate from the attained valuations.

**Sources cited in the record** · [S766](../sources/s751.md#s766)

[Catalogue entry](../../research/catalogue/part-06.md#power-multiplicities-in-a-rational-cube-partition) · [Related note](../../proofs/CubePartitionDepths.md) · [Computation (supporting steps)](../../scripts/verify_cube_partition_depths.py) · [Source record (JSON)](../records/power-multiplicities-in-a-rational-cube-partition.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubePartitionDepths.md](../../proofs/CubePartitionDepths.md#choosing-the-same-index-at-every-prime) — For arbitrary rank, either parity and any nonconstant rational seed, proves the exact sufficiently deep valuation formula and simultaneous realization, including q=2, eᵢ=q, any fourth-power placement, exact preservation at 3 and real signs.
- **Written argument · support** · [CubePartitionDepths.md](../../proofs/CubePartitionDepths.md#what-3-detects-on-the-whole-partition) — A finite image of the rational kernel distinguishes a depth fixed only on the chosen orbit from a depth fixed on the whole labelled assignment. In rank one it is fixed on the whole assignment.
- **Computation · support** · [verify_cube_partition_depths.py](../../scripts/verify_cube_partition_depths.py) — Checks the primitive signed sum and multiplicities (11,5,4) at (2,7,3) for index 28, changing to (11,14,4) at 9604. The respective outside primes (5,41,11) have multiplicity three in both checks. The higher index tests a label equal to its coefficient prime. Real recurrence and the infinite progression are written.
  - One seed at n=588 and its three translates, exact multiples at index 28 and finite-precision multiples at index 9604 at six specified primes.
- **Reference** · [math.ens.psl.eu](<https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=150>) — Silverman IV.6.4 gives the filtration-preserving formal logarithm on depth j&gt;1/(q−1) over Q&#95;q. Starting on the second layer covers q=2.
- **Written argument · support** · [RationalCubePartitions.md](../../proofs/RationalCubePartitions.md#the-image-criterion) — Identifies the exact rational assignment and reconstructs primitive triples. A nonconstant rational class suffices for an additive triple.
- **Written argument · support** · [FixedCubeHeight.md](../../proofs/FixedCubeHeight.md#exact-denominators-and-the-effective-step-still-needed) — Gives the denominator and valuation formulas for an occupied term under each original label, including repeated prime factors in the cube coordinate.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#the-two-denominators-on-the-same-marked-curve) — At 6 and 12 the represented split assignment has depth zero at 3 on every rational representative. Increasing the occupied depth at 2 preserves that obstruction.
- **Reference** · [math.ens.psl.eu](<https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=204>) — Silverman's reduction sequence identifies the kernel inside the subgroup of points with nonsingular reduction. The corresponding marked translates and their depths must be determined on this family.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_cube_partition_depths.py
```

</details>

**Extends**

- [Can rational points exclude cube-free products that pass the local tests?](cubes.md#rational-descent-for-locally-soluble-cube-partitions)

**See also**

- [What are the simultaneous denominator depths at two and three on the two signed charts?](cubes.md#joint-denominator-depths-at-six-and-twelve)
- [Can the height be bounded effectively from the cube-free part of the product?](cubes.md#effective-height-at-fixed-cube-free-product)
- [Can all three marked denominators acquire arbitrarily many new primes with two global cubes and unchanged finite valuation data?](cubes.md#simultaneous-denominator-growth-with-two-genuine-cubes)

<a name="three-adic-depths-in-a-rational-cube-partition"></a>

### Which depths at 3 occur across all rational representatives of one labelled partition?

- **Setting** · Fix a positive cube-free n divisible by 3 and a nonconstant labelled assignment represented by a rational point. Take the marked chart R corresponding to the unique coefficient divisible by 3. An actual equality must have its term label e divide v₃(n)+3h, where h is that chart's denominator depth.
- **Additional condition** · No rank bound is needed for the dichotomy. Rank one is an additional hypothesis for the uniform fixed-depth corollary.
- **Input** · Representatives on the fixed chart form a coset R+K of the rational descent kernel, with K=ker(α:Jₙ(Q)→Q×/Q×³). The depth is v₃ of the square root of the abscissa denominator. [RationalCubePartitions.md](../../proofs/RationalCubePartitions.md#the-image-criterion)

**Conclusion under these assumptions**

Let d be the minimum depth of a nonidentity point of K. Then d≤h+1. For d=h+1 all rational representatives have depth h. For d≤h they attain exactly the integers at least d. At rank one d=h+1 for every such assignment. In the partition (4,49,3) at n=588 this forces label 4 on the term containing 3 at every height, even though its local cubic has every positive depth at 3.

**Argument**

Identify the nonsingular-reduction subgroup at 3 with Z₃ by log(3Q)/3. Its kernel is trivial since the rational local 3-line reduces to the cusp. The closure of K is the layer of depth d and 3R has depth h+1. At rank one the independent descent classes of R and rational torsion give K=3Jₙ(Q), with closure generated by 3R. The arbitrary-rank alternative can be tested on the finite image of K modulo the layer of depth h+1 when the rational group is known up to index prime to 3.

**Why it mattered in the search**

The dichotomy distinguishes a failed test on one cyclic orbit from an obstruction on the rational partition. In the fixed-depth case it confines the original label on that term to divisors of one computed integer, independently of the other exponents. When a depth is admissible, synchronization away from 3 supplies all the remaining coefficient valuations.

**What this argument left unresolved**

At arbitrary rank computing d requires enough information on the rational descent kernel. A fixed admissible depth such as 1 at n=588 leaves the compatible label and the other two term powers unresolved. If 3 does not divide n, this particular coefficient test is absent.

**Sources cited in the record** · [S583](../sources/s526.md#s583)

[Read the note](../../proofs/CubePartitionDepths.md#what-3-detects-on-the-whole-partition) · [Computation (supporting steps)](../../scripts/verify_cube_partition_depths.py) · [Source record (JSON)](../records/three-adic-depths-in-a-rational-cube-partition.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubePartitionDepths.md](../../proofs/CubePartitionDepths.md) — Proves the whole-class depth set, the finite quotient criterion, rank-one rigidity and its application to all representatives at n=588. Gives arbitrary positive 3-adic depths on the local cubic and accounts for the earlier frozen depth zero at 6 and 12.
- **Computation · support** · [verify_cube_partition_depths.py](../../scripts/verify_cube_partition_depths.py) — PARI 2.15.4 certifies the class group and units on the cubic field object used by ellrankinit (field discriminant −47628, class number six). The same algebraic descent gives unconditional rank bounds &#91;1,1&#93; with (72,384) supplied. Exact chart arithmetic verifies the seed and the 3-term multiplicity four at index 28.
  - The rational partition 32+49=81 and J₅₈₈ on the equation v(v+588)=ξ³.
- **Reference** · [pari.math.u-bordeaux.fr](<https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank>) — Documents the rigorous two-descent rank upper bound used only for the example.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_cube_partition_depths.py
```

</details>

**Uses**

- [Can rational points exclude cube-free products that pass the local tests?](cubes.md#rational-descent-for-locally-soluble-cube-partitions)

**Extends**

- [Can primes other than 3 obstruct the required multiplicities in a rational partition?](cubes.md#power-multiplicities-in-a-rational-cube-partition)
- [What are the simultaneous denominator depths at two and three on the two signed charts?](cubes.md#joint-denominator-depths-at-six-and-twelve)

<a name="surviving-cubic-class-at-23"></a>

### Which exponents of 2^23−1 survive the cubic class and phase tests at arbitrary height?

- **Setting** · Pairwise coprime positive integers N,V,Z satisfying V³−εN=δZ^m in any placement, ε,δ signs.
- **Additional condition** · m=23, P=2^23−1, N=P^a T^69 with a≥2, 3∤a and 1≤T≤P^(a/200), all integers.

**Conclusion under these assumptions**

Necessarily a≡1 mod 69, T is coprime to 23·277·967·1657, V≡−εT^23 P^((a−1)/3) mod 529, δ=1, V³&gt;P^(201a/100), i=1 and t≠0 in the linked cubic comparison.

**Argument**

Remove i=0 via the product with the complex conjugate. Intersect three split character tests, apply Darmon–Merel with modularity and lift the surviving class modulo 529. Compare with the centered upper bound.

**Why it mattered in the search**

At T=1 this excludes 45 of 46 residue classes not divisible by three with no height ceiling. The surviving class contains the exponent of the separate norm example.

**What this argument left unresolved**

The class a≡1 mod 69 with nonzero phase remains. The local tests include the comparison residue itself.

**Sources cited in the record** · [S539](../sources/s526.md#s539) [S770](../sources/s751.md#s770)

[Read the note](../../proofs/CubicClassSieve.md) · [Computation (supporting steps)](../../scripts/verify_cubic_class_sieve.py) · [Source record (JSON)](../records/surviving-cubic-class-at-23.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicClassSieve.md](../../proofs/CubicClassSieve.md) — All signs, the residue conditions with arbitrary T in range, the modularity input, and the nonzero phase requirement.
- **Computation · support** · [verify_cubic_class_sieve.py](../../scripts/verify_cubic_class_sieve.py) — Split intersections leave two pairs per r. For i=1 the lifting check excludes a scalar unit and forces scalar 1 when the other coefficients are 1,0.
  - Both nonzero residues r modulo three, 529 class and exponent pairs for each, all residues at 277,967,1657, including zeros, and 12167 triples modulo 23 lifted by powering modulo 529.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/18.Merel/paper.pdf#page=2>) — Main Theorem, part 3 at n=23.
- **Reference** · [math.stanford.edu](<https://math.stanford.edu/~conrad/papers/tswfinal.pdf#page=1>) — Theorem A supplies the modularity assumption.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_class_sieve.py
```

</details>

**Uses**

- [Can the norm identity 1+(2^23−1)=2^23 supply an auxiliary representative and exclude a range of genuine cubic triples?](phase.md#cubic-pade-exclusion-at-23)
- [Which infinite places match a centered analytic branch in the cubic Padé comparison at 23, and can correcting the phase recover a height saving?](phase.md#infinite-places-of-the-cubic-comparison-at-23)

<a name="all-large-primes-in-the-moving-cubic-family"></a>

### Can the norm-one unit for b³−1 exclude all cube sizes at every sufficiently large prime exponent apart from the class number exceptions?

- **Setting** · Pairwise coprime positive integers N,V,Z&gt;1 satisfy V³−εN=δZ^m with either sign in both positions and prime m≥5. On Beal inputs N is also a power.
- **Additional condition** · Take b≥2^48 with b≡2 mod 6, P=b³−1 cube-free. Set N=P^a d³ with integers a≥2, 3∤a and d≥1. Assume m≥√b does not divide the class number of Q(∛P).
- **Input** · For m≤b^(2/3) the finite Padé comparison forces log max(N,V³)/3 &gt; am log(P)/27. The field has class number below b^(7/2). [CubicUnitFamily.md](../../proofs/CubicUnitFamily.md)

**Conclusion under these assumptions**

No solution with d≤P^(a m^(1/8)). More precisely d&gt;P^(am/450) up to m=b^(2/3), and d&gt;P^(am/(1100(log m)^4)) thereafter. At most six primes m≥√b per b can be class number exceptions.

**Argument**

Center the unit exponent after dividing the cube of the real factor by its exact norm. Compare two real logarithms without complex phases. Above the earlier interval compare the same two numbers at the largest prime of P, where their common residue order divides three.

**Why it mattered in the search**

Excludes all placements and all V in a moving family including N=(P^s t³)^r for r&gt;2, 3∤sr and t≤P^(s m^(1/8)). The earlier estimate allowed arbitrarily large cubes.

**What this argument left unresolved**

Prime factors of the class number, larger multipliers and unrelated radicands remain. The unit of small height depends on the family.

**Sources cited in the record** · [S445](../sources/s376.md#s445) [S814](../sources/s751.md#s814)

[Read the note](../../proofs/CubicNormExclusion.md) · [Computation (supporting steps)](../../scripts/verify_cubic_norm_exclusion.py) · [Source record (JSON)](../records/all-large-primes-in-the-moving-cubic-family.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicNormExclusion.md](../../proofs/CubicNormExclusion.md) — Both signs, both exponent ranges, centered exponent zero, m|P including m²|P, and the class number exception count. The finite interval uses the prior Padé estimate.
- **Computation · support** · [verify_cubic_norm_exclusion.py](../../scripts/verify_cubic_norm_exclusion.py) — Checks both numerical cutoffs, 2280 norm reductions and 210 difference identities. The universal exclusion is by written proof.
  - Exact rational bounds at b=2^48 and m=2^24,2^32, product of primes from 5 through 53, 8≤b≤500 with b≡2 mod 6 and prime divisors below 100, all centered exponents for m=5,7,23,73,211.
- **Reference** · [numdam.org](<https://www.numdam.org/item/10.5802/jtnb.1055.pdf#page=9>) — He, Pu, Shen and Togbé, Lemma 3.1, Laurent's two real logarithms estimate with coefficient 17.9.
- **Reference** · [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=4>) — Bugeaud and Laurent, Théorème 3 and the common residue order on page 3. The valuation is normalized by v&#95;q(q)=1.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_norm_exclusion.py
```

</details>

**Extends**

- [Can a cubic norm-one element supply a comparison simultaneously for many different bases and companion exponents?](cubic-units.md#cubic-unit-family-with-moving-exponent)
- [Can inertia at the companion exponent remove the restriction on cube size?](cubic-units.md#ramified-cubic-unit-exclusions)

**See also**

- [Can two cube-free parts bound the exponent of a target coprime to three?](cubes.md#target-exponent-with-a-cubic-unit-factor)

<a name="ideal-and-unit-criterion-for-the-cubic-factor"></a>

### What exactly obstructs a p-th root of the primitive cubic norm-one factor?

- **Setting** · Fix coprime positive cube-free a,b other than (1,1). Let signed nonzero x,y satisfy gcd(ax,by)=1 and ax³+by³=Zᵖ with Z&gt;1 and p&gt;3 prime. Put θ³=a²b, K=Q(θ), α=ax+θy and η=α³/(a²Zᵖ). The norm equation alone suffices for the ideal criterion.
- **Setting** · For the depth consequences on a Beal equality also take a|x|³=Aʳ, b|y|³=Bˢ with independently reduced labels 4 or odd primes. There is no restriction on their supports or multiplicities.

**Conclusion under these assumptions**

When 3 divides Z, η has valuations 2p v₃(Z)−3 and 3−2p v₃(Z) at the two places of K above 3, hence cannot be a p-th power. Otherwise form I as the cube of the product of the selected degree-one primes above Z to their rational multiplicities, divided by (Z). Then (η)=Iᵖ and N(I)=1. A root of η requires the class of I in Cl(K)&#91;p&#93; to vanish. If I is principal, write η=εᵏγᵖ with γ a norm-one generator of I and ε an ordinary norm-one fundamental unit. The remaining necessary and sufficient condition is p dividing k. For p prime to the class number only this unit condition remains. These tests are effective for supplied coordinates.

**Argument**

Factor the norm at the actual support, including both factors of K tensor Q₃ when 3 divides Z. Cancel the totally ramified coefficient ideals and use the ordinary rank-one norm-one unit group. The identity for η−1 yields exact depths from the original power labels, including the local p-th power test at the residual prime.

**Why it mattered in the search**

This identifies the class that must vanish to express the particular binomial α as a rational scalar times a p-th power. It also excludes that expression on every possible equality with 3 dividing Z, and explains what must be shown before it can provide a uniform reduction.

**What this argument left unresolved**

A nonzero unit exponent is possible on a true norm equation with one Beal companion. For all genuine three-power equalities at fixed a,b, ruling out the valuation obstruction and forcing the unit exponent to vanish at all large p remain open.

**Possible sources in related files** · [S456](../sources/s451.md#s456) [S508](../sources/s451.md#s508) [S509](../sources/s451.md#s509) [S588](../sources/s526.md#s588)

[Read the note](../../proofs/CubicNormFactor.md#the-complete-obstruction) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_norm_one_cubic_factor.gp) · [Source record (JSON)](../records/ideal-and-unit-criterion-for-the-cubic-factor.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicNormFactor.md](../../proofs/CubicNormFactor.md#the-complete-obstruction) — All normalized valuations, the ideal and class obstruction and unit exponent, a common rational scalar and the effect of localization, for both signed placements and arbitrary multiplicities.
- **Written argument · support** · [CubicNormFactor.md](../../proofs/CubicNormFactor.md#what-the-two-companion-powers-impose) — A detecting place among the actual companion primes away from p forces unit vanishing on the principal branch. At p dividing ab the class is locally trivial, and at p dividing xy away from ab depth one detects nonvanishing while depth at least two gives local vanishing.
- **Computation · support** · [verify_norm_one_cubic_factor.gp](../../scripts/verify_norm_one_cubic_factor.gp) — PARI/GP 2.15.4 certifies h(Q(∛21))=3, an explicit normalized ideal generator and fundamental unit exponent 2 modulo 5. In Q(∛118) it checks the two valuations 7 and −7 over 3. Each equality lacks one companion of admissible exponent.
  - The two primitive norm-power equations 3⁴−7²=2⁵ and 5³+118=3⁵.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.norm_one_binomial_difference` — The universal field identity for η−1 used to compute companion-prime depths.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.norm_one_triadic_cofactor` — The polynomial identity for the quadratic cofactor after the two units cancel modulo three. The field splitting and valuations are written.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.norm_one_bezout_scalar` — The integer-power Bézout identity yielding the common scalar in the multiplicative group.

Recorded checks from the repository root

```sh
gp -fq < scripts/verify_norm_one_cubic_factor.gp
lake env lean lean/ThreePowers.lean
```

</details>

**See also**

- [Is the normalized cubic factor itself a p-th power?](cubes.md#norm-one-class-of-the-designated-power)

<a name="nonzero-unit-compatible-at-the-companion-primes"></a>

### Can a nonzero global norm-one unit pass the tests at every companion prime?

- **Setting** · Take coprime positive cube-free a,b other than (1,1) and the pure cubic field K=Q(∛(a²b)). For a signed primitive pair with nonzero F=ax³+by³ set η&#95;F=(ax+θy)³/(a²F).
- **Additional condition** · For the controls take ab prime to 6 and assume F(u,v)=1 for some nonzero signed integers u,v. Infinitely many fixed pairs with a,b&gt;1 have this property. Choose independent odd primes r,s≥5 (allowed equal) and sufficiently large primes p not dividing rsuv with gcd(rs,p−1)=1.

**Conclusion under these assumptions**

The fixed unit ξ=(au+θv)³/a² has nonzero global class modulo p for sufficiently large p. There exist primitive positive x,y with both companion powers exact of labels r,s, such that η&#95;F/ξ is a local p-th power at every place of K over 6abxyp and F is a local p-th power at each underlying rational prime. F can simultaneously have a prime of valuation one elsewhere. For each fixed r,s there are arbitrarily large eligible p.

**Argument**

Use a nonaxis norm-one solution to produce the fixed infinite-order unit. At p approximate a scaled reference by two exact power coordinates. Choose the extra coordinate primes by congruences of order greater than three modulo p, so every local unit there is a p-th power in every completion. A separate simple root guarantees a global defect.

**Why it mattered in the search**

The required test at the moving prime divisors of both actual companion powers, as well as at p, need not disqualify a nonzero global unit class. A proof must still use the third power globally or a further consequence of it.

**What this argument left unresolved**

The designated value in these controls is not a global p-th power. They establish the limit of the companion-place tests and do not refute the effective vanishing question for actual primitive Beal equalities.

**Possible sources in related files** · [S456](../sources/s451.md#s456) [S508](../sources/s451.md#s508) [S509](../sources/s451.md#s509) [S588](../sources/s526.md#s588)

[Read the note](../../proofs/CubicNormFactor.md#a-nonzero-unit-compatible-at-all-companion-primes) · [Computation (supporting steps)](../../scripts/verify_norm_one_cubic_factor.gp) · [Source record (JSON)](../records/nonzero-unit-compatible-at-the-companion-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicNormFactor.md](../../proofs/CubicNormFactor.md#a-nonzero-unit-compatible-at-all-companion-primes) — Fixed-pair construction with exact companion powers, all companion prime divisors and a single specified global unit class, for independently chosen r,s and a progression of target primes p.
- **Computation · support** · [verify_norm_one_cubic_factor.gp](../../scripts/verify_norm_one_cubic_factor.gp) — PARI/GP 2.15.4 verifies both powers, prime orders, primitive supports, the multiplicity-one divisor 47 and matching coordinates modulo 457³. The polynomial congruence modulo 457² proves that the reference unit actually has a nonzero local image at some place above 457.
  - a=1, b=7, (r,s,p)=(5,7,457), L=8128938828911, M=4789118516551.

Recorded checks from the repository root

```sh
gp -fq < scripts/verify_norm_one_cubic_factor.gp
```

</details>

**Uses**

- [What exactly obstructs a p-th root of the primitive cubic norm-one factor?](cubes.md#ideal-and-unit-criterion-for-the-cubic-factor)

**See also**

- [Can a nonaxis rational comparison pass both exact companion powers at every retained prime?](cubes.md#nonaxis-comparison-at-two-fixed-cube-free-parts)

<a name="target-exponent-with-a-cubic-unit-factor"></a>

### Can two cube-free parts bound the exponent of a target coprime to three?

- **Setting** · From a positive primitive equality in three nonunit powers choose two terms, remove their cube factors to obtain positive coprime cube-free coefficients a,b, and use signed coordinates x,y so that ax³+by³=Zᵖ is the positive designated term. Both a|x|³ and b|y|³ carry their actual independent reduced labels, each 4 or an odd prime. The bases are pairwise coprime.
- **Additional condition** · Fix a,b with (a,b)≠(1,1), take Z&gt;1 coprime to 3, and consider prime target exponents p≥5. No bound is imposed on the third cube-free coefficient, the prime factors of Zxy, or their multiplicities. Restricting a specified placement to 3∤Z is an extra condition.
- **Input** · Put θ³=a²b, K=Q(θ), α=ax+θy and η=α³/(a²Zᵖ). For p greater than the computable class number of K, η=εᵏγᵖ for an ordinary fundamental norm-one unit ε and some norm-one γ. The residue k mod p need not be assumed zero. [CubicNormFactor.md](../../proofs/CubicNormFactor.md#the-complete-obstruction)

**Proposed statement left undecided**

There is an algorithm which takes each allowed pair a,b and returns P(a,b) such that every equality in the stated branch has p≤P(a,b), including every unit exponent k which can arise above the class number.

**What was tried**

Center the actual ordinary unit exponent modulo p. Compare the quotient of the two complex conjugates on the unit circle to three sixth roots of unity. Compute the finite and infinite contributions to its height, apply the complex logarithmic form estimate, and translate each distance into the size of one original term. Check the two extra power-depth conditions and the field degree required by a Lucas or Lehmer comparison.

**Why it mattered in the search**

An exponent bound followed by fixed-coefficient hyperbolic finiteness would give finitely many heights for this branch with the third cube-free coefficient unrestricted. Any isolated counterexample would still matter. Arbitrary growing a,b, the branch 3|Z and the two-cube pair (1,1) are outside this conclusion.

**What this argument left unresolved**

The effective bound still depends on the logarithmic deficit log(H/min(a|x|³,b|y|³,Zᵖ))/log H. The only general additive lower bound log(2)/log H allows it to tend to zero. In particular the estimate permits all large p in the middle third. No proof here forces enough separation using all three global powers or bounds p on that surviving range.

**Possible sources in related files** · [S003](../sources/s001.md#s003) [S004](../sources/s001.md#s004) [S009](../sources/s001.md#s009) [S144](../sources/s076.md#s144) [S152](../sources/s151.md#s152) [S195](../sources/s151.md#s195) [S303](../sources/s301.md#s303) [S313](../sources/s301.md#s313) [S446](../sources/s376.md#s446) [S456](../sources/s451.md#s456) [S508](../sources/s451.md#s508) [S509](../sources/s451.md#s509) [S588](../sources/s526.md#s588) [S645](../sources/s601.md#s645) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S791](../sources/s751.md#s791) [S813](../sources/s751.md#s813)

[Catalogue entry](../../research/catalogue/part-07.md#the-target-exponent-with-a-cubic-unit-factor) · [Related note](../../proofs/CubicNormFactor.md) · [Source record (JSON)](../records/target-exponent-with-a-cubic-unit-factor.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [CubicNormFactor.md](../../proofs/CubicNormFactor.md#the-complete-obstruction) — Gives the principal-ideal and unit decomposition and the relation between the three conjugates of the actual cubic factor. Its reduction to a common rational scalar assumes that the unit class vanishes.
- **Written argument · support** · [CubicNormFactor.md](../../proofs/CubicNormFactor.md#checks-with-genuine-global-norm-powers) — The example 3⁴−7²=2⁵ has a genuine target and a nonzero unit residue, with one companion exponent below the Beal range. It tests the unit normalization.
- **Written argument · support** · [FixedCompanionCubes.md](../../proofs/FixedCompanionCubes.md#a-nonaxis-rational-comparison) — For infinitely many fixed pairs the two companion powers and the relevant local data are compatible with a non-CM rational comparison. The third global power is missing in the constructed examples.
- **Written argument · support** · [CubicUnitHeights.md](../../proofs/CubicUnitHeights.md#the-conjugate-quotient-and-its-height) — For every coefficient pair in the setting, the finite height of the conjugate quotient R is exactly p log Z / 3. Its full height is at most log(8H)/3, and the fractional moving root in R³=EᵏGᵖ has modified height at most A₀(a,b) log H / p for every centered unit residue.
- **Written argument · support** · [CubicUnitHeights.md](../../proofs/CubicUnitHeights.md#three-archimedean-distances) — An effective exponent cutoff in terms of a,b and any fixed positive logarithmic deficit of one term, including the designated one. All signs and prime supports are unrestricted. This result uses the primitive global norm-power identity.
- **Written argument · support** · [CubicUnitHeights.md](../../proofs/CubicUnitHeights.md#where-the-two-companion-powers-enter) — At a divisor of Z the two companion differences have the same denominator orders independent of their true labels. Each ordered conjugate ratio generates the degree-six splitting field, precluding a rational Lucas or Lehmer pair. Both genuine companion powers can occupy the middle third at fixed coefficients with the sum coprime to three when no global target power is imposed.

</details>

**Uses**

- [What exactly obstructs a p-th root of the primitive cubic norm-one factor?](cubes.md#ideal-and-unit-criterion-for-the-cubic-factor)

**See also**

- [Do the cube-free parts of two terms suffice for finiteness?](cubes.md#finiteness-at-two-fixed-cube-free-parts)
- [Can a nonzero global norm-one unit pass the tests at every companion prime?](cubes.md#nonzero-unit-compatible-at-the-companion-primes)
- [Can a nonaxis rational comparison pass both exact companion powers at every retained prime?](cubes.md#nonaxis-comparison-at-two-fixed-cube-free-parts)
- [Can the height be bounded effectively from the cube-free part of the product?](cubes.md#effective-height-at-fixed-cube-free-product)

<a name="bounded-prime-on-a-second-pair-when-two-terms-are-cubes"></a>

### If every pair fails and two terms are cubes outside 2 and 3, must another pair share a bounded prime exponent?

- **Setting** · A primitive positive equality X+Y=H of three nonunit powers with independently varying reduced labels, each 4 or an odd prime. For each term N let m&#95;N be the gcd of its valuations at its prime divisors above three, with empty gcd zero. A pair fails the test if its two m-values have gcd greater than two.
- **Additional condition** · All three pair tests fail. Two specified terms L and M are cubes after stripping 2 and 3. Write N for the third term. There is no height bound or restriction on the original exponents or outside prime supports.
- **Input** · Each of the two remaining pair gcds, on L,N and M,N, has a prime divisor at least five. The selected divisors p,q are distinct, and each gives a signed equation with its own cubic target on the same original triple. [part-05.md](../../research/catalogue/part-05.md#two-cubic-targets-in-the-same-equality)

**Conclusion under these assumptions**

There is an explicitly computable absolute integer B such that, for every equality in the stated branch, at least one of gcd(m&#95;L,m&#95;N) and gcd(m&#95;M,m&#95;N) has a prime divisor t with 5≤t≤B. The bound is independent of all roots, labels, small-prime depths and heights.

**Argument**

Match the two cubic models to the same signed inputs. The coefficient and parity tests leave a whole cube prime to six opposite an input divisible by 27. On that orientation BVY requires a weight-two newform at a divisor of six for every comparison prime at least five. Both normalized input roots have primes above three, excluding the exceptions at five and seven.

**Why it mattered in the search**

A bound alone would give finitely many heights by the proper fixed signatures (3,t,3t). The all-height exclusion proves that the branch is empty, so B=5 satisfies the quantified implication vacuously.

**What this argument left unresolved**

The argument leaves equality possible with a detecting pair. All-pair failure with fewer than two cubes outside six remains open above the improved radical range.

**Sources cited in the record** · [S614](../sources/s601.md#s614)

[Catalogue entry](../../research/catalogue/part-05.md#two-cubic-targets-in-the-same-equality) · [Related note](../../proofs/CubicPairDetection.md) · [Source record (JSON)](../records/bounded-prime-on-a-second-pair-when-two-terms-are-cubes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicPairDetection.md](../../proofs/CubicPairDetection.md) — All ownership and sign placements. The required level has no cusp forms, so the explicit conditional bound B=5 holds for an empty branch.
- **Written argument · support** · [part-05.md](../../research/catalogue/part-05.md#two-cubic-targets-in-the-same-equality) — Selection of the two distinct primes and the implication of bounding one prime at unrestricted height.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/paper33.pdf#page=3>) — Bennett–Vatsal–Yazdani, §2 gives the elliptic curve for a primitive signature-(p,p,3) equation and its rational point of order three under the stated hypotheses.
- **Reference** · [BoundedRadicalQuality.md](../../proofs/BoundedRadicalQuality.md#proper-solutions-on-fixed-curves) — Restoring the small-prime coefficients at two fixed divisors gives a finite list covering every sign and ownership placement. Darmon–Granville yields finiteness of the proper solutions.

</details>

**Uses**

- [Do two terms that are cubes outside two and three force a detecting pair at every height?](cubes.md#detecting-pair-when-two-terms-are-cubes-outside-six)
- [Which two prime exponents and cubic targets does a pair failure with two stripped cubes supply?](squares.md#two-cubic-targets-from-distinct-shared-primes)
- [Can two pair gcds have bounded reduced divisors along a sequence whose heights tend to infinity?](support.md#bounded-divisors-on-two-shared-exponent-pairs)

**See also**

- [Do the cube-free parts of two terms suffice for finiteness?](cubes.md#finiteness-at-two-fixed-cube-free-parts)
- [Which small cube-free or squarefree parts of the even power force the two odd terms to detect the partner's exponent?](remainders.md#odd-pair-detection-from-the-even-term)

<a name="detecting-pair-when-two-terms-are-cubes-outside-six"></a>

### Do two terms that are cubes outside two and three force a detecting pair at every height?

- **Setting** · X+Y=H is a primitive positive equality of three nonunit powers. The three reduced labels are independently 4 or any odd prime. For a term T let m&#95;T be the gcd of its valuations above three, zero for empty support.
- **Additional condition** · Two terms are cubes after removing 2 and 3. Coefficient depths, signs after rearrangement, original labels and prime divisors are unrestricted.
- **Input** · If all pairs fail, every outside support is nonempty, the other two pair gcds have distinct prime divisors at least five, and they give two signed cubic comparisons on these same terms. [part-05.md](../../research/catalogue/part-05.md#two-cubic-targets-in-the-same-equality)
- **Input** · An even term of cube-free part 1,2,3,4 or 9 forces the odd pair to detect. Two signed odd whole cubes cannot sum to an even nonunit whole power of reduced exponent. [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#when-the-two-odd-terms-suffice)

**Conclusion under these assumptions**

Some pair has multiplicity gcd at most two at every height. In particular no primitive equality can realize two stripped cubes together with failure of all three pair tests.

**Argument**

After the two coefficient tests, write I+J=W=c³ and W−I=J=Ck³ with W prime to six and 27 dividing J. On the first BVY model scale at three. The minimal discriminant (J/27)³ I and the outside multiplicities force level 2^&#91;p∤α&#93; 3^&#91;p∤(β−3)&#93;. Both input roots in each orientation have an outside prime. BVY's irreducibility includes 5 and 7 here. The empty weight-two space on the first orientation rules out the whole joint comparison.

**Why it mattered in the search**

Excludes the entire simultaneous-failure branch, including isolated heights. It answers the bounded-prime question without a height search.

**What this argument left unresolved**

With fewer than two stripped cubes the whole cubic target is unforced. A detecting pair gives reciprocal multiplicity witnesses, and turning them into a contradiction remains open.

**Sources cited in the record** · [S293](../sources/s226.md#s293) [S645](../sources/s601.md#s645)

[Read the note](../../proofs/CubicPairDetection.md) · [Lean (supporting steps)](../../lean/CubicPairDetection.lean) · [Source record (JSON)](../records/detecting-pair-when-two-terms-are-cubes-outside-six.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicPairDetection.md](../../proofs/CubicPairDetection.md) — All placements and original labels, the coupled signed normalizations, exact lowered levels, characteristic-prime cases, small-characteristic exceptions and the contradiction.
- **Reference** · [doi.org](<https://doi.org/10.1112/S0010437X04000983>) — Bennett–Vatsal–Yazdani, Theorem 1.5, Lemmas 2.1, 3.1 and 3.4, Corollary 3.3 and Proposition 4.1. Both comparison primes are prime to the normalized coefficients.
- **Reference** · [samirsiksek.github.io](<https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3>) — Chen–Siksek, Theorem 2 and Proposition 2.1(i), exclude a signed sum of two odd cubes with a genuine even-power target in this application.
- **Lean · support** · [CubicPairDetection.lean](../../lean/CubicPairDetection.lean) `Beal.CubicPairDetection.owner_cases` — All twelve ownership choices for two labelled cubic terms, the even term, and three, including absence of three. The arithmetic reasons for eliminating each case are in the written proof.
- **Lean · support** · [CubicPairDetection.lean](../../lean/CubicPairDetection.lean) `Beal.CubicPairDetection.integral_model` — Signed polynomial identities for the discriminant and c4 in the change at three, at arbitrary integral inputs.
- **Lean · support** · [SquarePairDetection.lean](../../lean/SquarePairDetection.lean) `Beal.SquarePairDetection.small_modular_curves` — The level-six entry gives index 12, four cusps and zero elliptic points for the genus calculation.

Recorded checks from the repository root

```sh
lean lean/CubicPairDetection.lean
lean lean/SquarePairDetection.lean
```

</details>

**Uses**

- [Which two prime exponents and cubic targets does a pair failure with two stripped cubes supply?](squares.md#two-cubic-targets-from-distinct-shared-primes)
- [Which small cube-free or squarefree parts of the even power force the two odd terms to detect the partner's exponent?](remainders.md#odd-pair-detection-from-the-even-term)

**Extends**

- [Can two terms already rule out every common exponent above two after removing 2 and 3?](squares.md#two-terms-detect-common-exponents-outside-two-and-three)

<a name="fourteenth-power-height-exclusion-when-all-three-pairs-fail"></a>

### Must failure of all three pair tests put the height above the fourteenth power of the radical?

- **Setting** · A primitive positive equality X+Y=H with three nonunit powers, all reduced labels independently 4 or odd primes, at any height. Put R=rad(XYH).
- **Additional condition** · Every pair of terms has gcd greater than two of its combined prime multiplicities above three.
- **Input** · In a failure the edges are pairwise coprime and any even edge is twice an odd integer greater than one and prime to three. [part-05.md](../../research/catalogue/part-05.md#two-cubic-targets-in-the-same-equality)
- **Input** · R&gt;10^7 for a primitive equality of three nonunit powers. [FullConjecture.md](../../proofs/FullConjecture.md#what-the-complete-support-tables-decide)

**Conclusion under these assumptions**

Every such failure satisfies R&lt;6H^(23/385) and H&gt;R^14. Consequently the height range H≤R^14 always supplies a detecting pair. The exclusion of two stripped cubes discharges the no-shared-three condition in every signature.

**Argument**

The cubic exclusion removes every edge divisible by three. Choose distinct primes at least five on the three edges. The ordered edge sizes are at least 5,7,11 even if one is even. Each term's outside radical is bounded by its root at the product of its two incident edge gcds. Use the reciprocal sum and the support floor.

**Why it mattered in the search**

Extends the range H≤R^6 for the reciprocal multiplicity witnesses. The change applies to least counterexamples and to all other heights.

**What this argument left unresolved**

All-pair failure remains open for H&gt;R^14 with at most one cube outside six. An equality can also satisfy the detecting-pair conclusion.

**Possible sources in related files** · [S020](../sources/s001.md#s020) [S101](../sources/s076.md#s101) [S103](../sources/s076.md#s103) [S155](../sources/s151.md#s155) [S208](../sources/s151.md#s208) [S211](../sources/s151.md#s211) [S226](../sources/s226.md#s226) [S235](../sources/s226.md#s235) [S293](../sources/s226.md#s293) [S302](../sources/s301.md#s302) [S325](../sources/s301.md#s325) [S348](../sources/s301.md#s348) [S597](../sources/s526.md#s597) [S613](../sources/s601.md#s613) [S614](../sources/s601.md#s614) [S620](../sources/s601.md#s620) [S621](../sources/s601.md#s621) [S645](../sources/s601.md#s645) [S661](../sources/s601.md#s661) [S722](../sources/s676.md#s722)

[Read the note](../../proofs/CubicPairDetection.md#the-radical-in-every-remaining-failure) · [Lean (supporting steps)](../../lean/CubicPairDetection.lean) · [Source record (JSON)](../records/fourteenth-power-height-exclusion-when-all-three-pairs-fail.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicPairDetection.md](../../proofs/CubicPairDetection.md#the-radical-in-every-remaining-failure) — The sorted-edge bound and the strict radical and height inequalities with all terms, signatures and small-prime placements free.
- **Lean · support** · [CubicPairDetection.lean](../../lean/CubicPairDetection.lean) `Beal.CubicPairDetection.ordered_edges` — The three lower bounds for all sorted edges satisfying the arithmetic exclusions, including the candidate edge ten.
- **Lean · support** · [CubicPairDetection.lean](../../lean/CubicPairDetection.lean) `Beal.CubicPairDetection.reciprocal_bound` — The cleared reciprocal inequality 385(a+b+c)≤23abc on the entire unbounded region.
- **Lean · support** · [CubicPairDetection.lean](../../lean/CubicPairDetection.lean) `Beal.CubicPairDetection.support_floor` — The exact integer comparison 6^385&lt;(10^7)^(385−14·23).
- **Reference** · [FullConjecture.md](../../proofs/FullConjecture.md#what-the-complete-support-tables-decide) — The prior power check on von Känel–Matschke's complete table for R≤10^7.

Recorded checks from the repository root

```sh
lean lean/CubicPairDetection.lean
```

</details>

**Uses**

- [Do two terms that are cubes outside two and three force a detecting pair at every height?](cubes.md#detecting-pair-when-two-terms-are-cubes-outside-six)
- [Which dyadic depths and signed placements can survive failure of all three pairs with two stripped squares?](squares.md#single-split-fifth-power-for-a-failed-square-pair)

**Extends**

- [Must a failure of all three pair tests have height above the sixth power of its radical?](squares.md#sixth-power-height-exclusion-when-all-three-pairs-fail)

<a name="two-whole-prime-labels-in-every-three-pair-failure"></a>

### Does every term prime to six carry two distinct whole prime exponents if all three pair tests fail?

- **Setting** · A primitive positive equality X+Y=H in three nonunit powers. Each reduced exponent independently equals 4 or an odd prime. For a term N let m&#95;N be the gcd of its valuations at its prime divisors above 3, zero for empty support.
- **Additional condition** · All three gcds of pairs of m-values exceed two. The height, coefficients, labels and prime supports are otherwise unrestricted.
- **Input** · The collective gcd is one, all three outside supports are nonempty, and each pair gcd has a prime factor at least five. [CubicPairDetection.md](../../proofs/CubicPairDetection.md#the-radical-in-every-remaining-failure)

**Conclusion under these assumptions**

For every term W prime to six and remaining terms U,V, choose any primes p,q,r≥5 from the pair gcds on W,U and W,V and U,V respectively. Such choices exist and are distinct. W is a whole (pq)-th power, and V and U supply primes above three of multiplicity indivisible by p and q respectively. If neither witness can differ from its label, p divides V, q divides U and all valuations of U,V outside 6pq are multiples of pqr.

**Argument**

Apply pairwise coprimality to find W prime to six. Use the three distinct edge primes and collective gcd one. On W stripping 2 and 3 drops no valuation. At each opposite term separate the characteristic from all other prime factors above three.

**Why it mattered in the search**

All three pair tests can fail only when at least one term has two genuine prime labels at least five. Either label can be used on that term in the modular method if the equality also supplies a retained odd prime different from the label.

**What this argument left unresolved**

A witness different from the characteristic and above three has yet to be forced on a companion at every height. Even when a modular witness is available, the designated base still needs a divisor in its forbidden set or an independent contradiction.

**Possible sources in related files** · [S293](../sources/s226.md#s293) [S614](../sources/s601.md#s614) [S645](../sources/s601.md#s645)

[Catalogue entry](../../research/catalogue/part-05.md#two-whole-prime-exponents-on-a-term-prime-to-six) · [Related note](../../proofs/CubicPairDetection.md) · [Source record (JSON)](../records/two-whole-prime-labels-in-every-three-pair-failure.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [part-05.md](../../research/catalogue/part-05.md#two-whole-prime-exponents-on-a-term-prime-to-six) — All choices of W, p, q and r in the branch, with the exact valuation factorization in the double exception. The conclusion allows each witness to equal the residue characteristic.
- **Counterexample · support** · [part-05.md](../../research/catalogue/part-05.md#two-whole-prime-exponents-on-a-term-prime-to-six) — With the addition hypothesis omitted, three coprime whole powers and the exact three pair gcds 5,7,11 can have only diagonal witnesses above three at both labels on W. The prime 3 remains a witness at five.
  - W=13^35, U=14^55, V=15^77, with W+U&lt;V.

</details>

**Uses**

- [Must failure of all three pair tests put the height above the fourteenth power of the radical?](cubes.md#fourteenth-power-height-exclusion-when-all-three-pairs-fail)

**See also**

- [Can two terms detect each other’s exponents with a witness away from its prime label?](witness.md#off-diagonal-witness-on-a-mutually-detecting-pair)

<a name="cubic-descent"></a>

### What does the cube-free product force on the associated cubic curve?

- **Setting** · Write the product of the three terms as n t³, with n cube-free, in a primitive positive equality.
- **Additional condition** · For the rank assertion take n&gt;2.

**Conclusion under these assumptions**

The number n is a sum of two rational cubes and the elliptic curve y²=x³−432n² has positive rational rank. The proof gives rank-zero obstructions for specified exponent residues.

**Argument**

Map the additive equality to the cubic curve and use its rational torsion classification to detect a nontorsion point.

**Why it mattered in the search**

A certified rank zero eliminates every candidate in the specified cube class, independently of height.

**What this argument left unresolved**

Positive rank can already occur on two-power examples. A point with the original three integral powers remains to be forced or ruled out.

**Possible sources in related files** · [S009](../sources/s001.md#s009) [S115](../sources/s076.md#s115) [S198](../sources/s151.md#s198) [S201](../sources/s151.md#s201) [S216](../sources/s151.md#s216) [S447](../sources/s376.md#s447) [S580](../sources/s526.md#s580) [S598](../sources/s526.md#s598) [S634](../sources/s601.md#s634) [S645](../sources/s601.md#s645) [S647](../sources/s601.md#s647) [S651](../sources/s601.md#s651) [S661](../sources/s601.md#s661) [S762](../sources/s751.md#s762) [S769](../sources/s751.md#s769) [S773](../sources/s751.md#s773) [S832](../sources/s826.md#s832)

[Catalogue entry](../../research/catalogue/part-11.md#cubic-descent) · [Related note](../../proofs/CubicSupport.md) · [Source record (JSON)](../records/cubic-descent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicSupport.md](../../proofs/CubicSupport.md) — The number n is a sum of two rational cubes and the elliptic curve y²=x³−432n² has positive rational rank. The proof gives rank-zero obstructions for specified exponent residues.

</details>

<a name="effective-height-at-fixed-cube-free-product"></a>

### Can the height be bounded effectively from the cube-free part of the product?

- **Setting** · Consider all positive primitive equalities X+Y=H with nonunit power terms and independent reduced exponents, each 4 or an odd prime. There is a unique positive cube-free n with XYH=nt³. Fix n as the algorithm input. Prime supports of the bases, multiplicities, labels and the rank of the associated curve are unrestricted.
- **Input** · Every n arising from an equality has a prime q≥5. The term occupied by q has a noncubic exponent, effectively bounded at fixed n. [CubicSupport.md](../../proofs/CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product)
- **Input** · For any assignment of cube-free coefficients with product n, designating the term c w³ gives a rational point on J&#95;n whose reduced abscissa has denominator w². Primitivity gives the exact denominator. [CubicSupport.md](../../proofs/CubicSupport.md#the-nine-cube-classes-supported-on-two-and-three)

**Proposed statement left undecided**

There is a single algorithm that terminates on every positive cube-free input n and returns an integer K(n) such that H≤K(n) for every equality in the setting with that cube-free product.

**What was tried**

Compare the three torsion translates on the same J&#95;n. Remove the precise coefficient contributions in each noncubic chart by an integral dilation, and test the effectivity hypotheses for the resulting denominator. Independently impose the signed cubic residue relations on the assignment of every prime of n to its term.

**Why it mattered in the search**

A proof would decide by a finite search whether a particular cube class contains a counterexample, even as the three exponents vary. To settle Beal one must also treat all possible n and eliminate any individual equalities.

**What this argument left unresolved**

For the remaining cube-free inputs no effective bound for the smallest absolute cube coordinate follows. A cube label imposes no power on its cube root. Fixed higher-power denominators give ineffective finiteness, and the primitive power hypotheses do not supply a proved single-prime support bound. The two-power controls leave the third global power open. Even an effective K for each n would leave infinitely many n.

**Sources cited in the record** · [S267](../sources/s226.md#s267) [S304](../sources/s301.md#s304)

[Catalogue entry](../../research/catalogue/part-07.md#effective-height-at-a-fixed-cube-free-product) · [Related note](../../proofs/CubicSupport.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/effective-height-at-fixed-cube-free-product.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#from-the-exponent-bound-to-finiteness) — The effective bound on one designated label followed by fixed-coefficient, fixed-exponent finiteness yields a finite set for every n. The final Faltings step does not compute its maximum.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#the-two-denominators-on-the-same-marked-curve) — The worked n=6,12 charts give simultaneous denominators on torsion translates and certified exclusions. Their rank-one computations do not establish a height bound for arbitrary n.
- **Reference** · [doi.org](<https://doi.org/10.1112/blms/bdm061>) — Theorem 1.1 gives ineffective finiteness for a denominator that is a fixed f-th power. The effective Theorem 1.6 requires a given set in a rational isogeny image and a denominator supported on a single prime.
- **Reference** · [doi.org](<https://doi.org/10.1016/0022-314X(89)90014-0>) — Tzanakis and de Weger give an effective method for all solutions of an irreducible binary Thue equation with fixed nonzero right side. An effective bound for one cube coordinate gives finitely many such right sides. Reducible diagonal cubics here factor as a sum or difference of ordinary cubes after sign choices.
- **Written argument · support** · [FixedCubeHeight.md](../../proofs/FixedCubeHeight.md#exact-denominators-and-the-effective-step-still-needed) — A bound on the smallest absolute cube coordinate is equivalent to an effective height cutoff at fixed n. The converse reduction solves finitely many irreducible Thue equations and factors the reducible sums of cubes. Scaling produces an exact e-th power denominator root on an integral model even at coefficient primes.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cube_partition_dilation` — Rational cancellation in the abscissa after scaling. Valuations, reducedness and the applicability of the denominator theorems have written proofs.
- **Written argument · support** · [FixedCubeHeight.md](../../proofs/FixedCubeHeight.md#the-coefficient-assignment-as-a-linear-equation) — K(n)=0 for even n whose cubic residue matrix has nullity one. The linked theorem includes a constructible family with arbitrarily many primes.
- **Written argument · support** · [FixedCubeHeight.md](../../proofs/FixedCubeHeight.md#what-finite-denominator-data-can-preserve) — At fixed n&gt;2, starting from any nonboundary two-cube point, simultaneous finite lists of marked denominator depths and the real signs allow arbitrary growth of all three denominator supports. The third term of these controls is n times a cube, without a prescribed extra exponent.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Does fixing the cube-free part of the product leave only finitely many heights?](cubes.md#finiteness-at-fixed-cube-free-product)
- [Does every counterexample have a prime at least five left after removing cubes?](cubes.md#prime-beyond-three-in-the-cube-free-product)

**See also**

- [What are the simultaneous denominator depths at two and three on the two signed charts?](cubes.md#joint-denominator-depths-at-six-and-twelve)
- [Does a Beal power survive as the denominator of a multiple on the Fermat cubic?](cubes.md#perfect-power-denominator-on-the-fermat-cubic)
- [Can the largest prime left after removing fourth powers give a computable height bound?](division.md#effective-height-from-the-fourth-power-free-part)

<a name="finiteness-at-fixed-cube-free-product"></a>

### Does fixing the cube-free part of the product leave only finitely many heights?

- **Setting** · Consider positive primitive equalities X=Aʳ, Y=Bˢ, H=Cᵘ=X+Y with nonunit bases and three independently reduced exponents, each 4 or an odd prime. Write XYH=nt³ with n positive and cube-free. No height, prime support, rank, placement or exponent bound is imposed.
- **Setting** · If a prime divides n, primitivity assigns it to a unique term whose valuation there is indivisible by three. The actual reduced label of that term therefore exceeds three.
- **Additional condition** · Fix the value of n for each finiteness assertion. Across all possible equalities this integer varies without a known bound.

**Conclusion under these assumptions**

For each fixed positive cube-free integer n there are only finitely many distinct heights H among all primitive three-power equalities in the setting with XYH=nt³.

**Argument**

Designate the term containing a prime q≥5 of n. Its actual label exceeds three and Bennett–Dahmen Proposition 8.1 at q bounds that label against all lowered eigenforms. For the nine classes supported on 2 and 3 use the exact denominator of the marked point, certified Mordell–Weil groups and five formal-subgroup inclusions to force a good prime into the designated power or exclude the point. Apply fixed-coefficient Darmon–Granville finiteness to the resulting finite list of labels.

**Why it mattered in the search**

The largest prime in the cube-free part of XYH must tend to infinity along every sequence of primitive counterexamples whose heights tend to infinity. All reduced presentations are covered.

**What this argument left unresolved**

The effective exponent bound depends on n. The final fixed-coefficient theorem uses Faltings, so there is no effective general height cutoff from this proof. Finite exceptional sets can contain individual heights, and unrestricted cube-free n are unbounded.

**Sources cited in the record** · [S009](../sources/s001.md#s009) [S645](../sources/s601.md#s645) [S769](../sources/s751.md#s769)

[Read the note](../../proofs/CubicSupport.md#finiteness-at-fixed-cube-free-product) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_fixed_cube_product.py) · [Source record (JSON)](../records/finiteness-at-fixed-cube-free-product.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicSupport.md](../../proofs/CubicSupport.md#finiteness-at-fixed-cube-free-product) — At each fixed cube-free n, all assignments and sign placements are covered. Establishes an effective bound on one actual label and finite heights by the hyperbolic (3,3,e) theorem. Handles reducible forms and coefficient fields of arbitrary degree at the permitted levels.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Fixed-coefficient generalized Fermat finiteness applies to (3,3,e) for every fixed e≥4, since 2/3+1/e&lt;1.
- **Reference** · [annals.math.princeton.edu](<https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=3>) — Bennett–Dahmen formulate the fixed-exponent binary-form result and give an additional no-S-unit-value hypothesis for irreducible cubics in Theorem 1.1. The signed diagonal forms take S-unit values on the axes.
- **Reference** · [annals.math.princeton.edu](<https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=28>) — Theorem 8.4 gives the bounded-prime or rational S-unit residual comparison alternatives for an irreducible cubic. An axis model can have the requisite support. At a forced removed prime Proposition 8.1 (38) and the conjugate trace bound exclude all targets for p large in n, also for a reducible cubic.
- **Computation · support** · [verify_fixed_cube_product.py](../../scripts/verify_fixed_cube_product.py) — mwrank 20231211 with 120-bit precision and automatic saturation certifies all nine ranks unconditionally. Checks the full free generators modulo torsion, the torsion orders, finite coset arithmetic and the five forced good primes.
  - Every n=2^i 3^j for 0≤i,j≤2 and all five pairs (n,s) with n=6,9,12 and s dividing n.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.fixed_cube_product_covariant` — Signed polynomial identity for the diagonal covariant discriminant. Modularity and level lowering are published inputs.
- **Reference** · [samirsiksek.github.io](<https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3>) — Proposition 2.1 gives the rational trace comparison at any prime ≥5 dividing the target in a primitive signed sum of two cubes for prime label ≥17. With Theorem 2 for small labels this excludes n=9 and the assignments with both companion coefficients one at n=6,12.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.fixed_cube_product_marked_point` — Signed coordinate identity for the fixed Mordell curve. The written coprimality argument gives the reduced denominator.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.fixed_cube_product_forced_depth` — The occupied coefficient gives at least three units of prime-adic valuation in the cube coordinate once the original exponent is at least nine.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_fixed_cube_product.py --mwrank
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Can divisibility at 2 or 3 force a fixed good prime into the very same cube coordinate?](cubes.md#forced-denominator-primes-at-small-cube-classes)

**See also**

- [What does the cube-free product force on the associated cubic curve?](cubes.md#cubic-descent)
- [Does the cubic point have to be primitive when two bases are squarefree?](cubes.md#indivisible-cubic-point-from-two-squarefree-bases)
- [Can the largest prime left after removing fourth powers give a computable height bound?](division.md#effective-height-from-the-fourth-power-free-part)
- [Must one ramified prime also survive level lowering at an exponent of the same equality?](division.md#ramified-quadratic-prime-retained-at-an-exponent)

<a name="finiteness-at-two-fixed-cube-free-parts"></a>

### Do the cube-free parts of two terms suffice for finiteness?

- **Setting** · Consider primitive positive X+Y=H in nonunit integer powers, with three independently reduced exponents each 4 or an odd prime. Choose any two distinct terms and take signed cube roots of their cube parts so that a x³+b y³=Zᵉ=c w³ is the positive third term. The absolute values of both companion terms retain their original integer power labels.
- **Setting** · At s dividing a, the companion power has valuation vₛ(a)+3vₛ(x) divisible by its label r≥3, so s divides x. The analogous assertion holds at divisors of b for y. Primitivity makes Z coprime to ab.
- **Additional condition** · Fix only the two positive cube-free coefficients a,b, necessarily coprime. The third cube-free coefficient c, all three labels, all cube coordinates, prime multiplicities, placements and the height remain unrestricted.

**Proposed statement left undecided**

For every fixed pair of positive coprime cube-free integers a,b there are only finitely many heights of primitive Beal equalities in which two terms have these respective cube-free parts.

**What was tried**

In the signed diagonal cubic with fixed a,b, bound the designated exponent e or identify a precise obstruction. Beyond the bounded nonrational-newform range, compare the remaining rational targets with the local representations forced at the primes dividing a,b. Track twists, exact conductors, and boundary and non-boundary specializations. Treat unit coefficients and the reducible case separately. An admissible comparison model or a match of local types alone need not come from a global solution.

**Why it mattered in the search**

For any fixed prime cutoff this would leave only finitely many triples in which two terms have cube-free parts supported below the cutoff. Along a sequence tending to infinite height, the second largest of the three largest cube-free prime factors would therefore tend to infinity, counting an empty support as 1. Individual counterexamples and sequences with two growing supports could still survive.

**What this argument left unresolved**

A genuine designated power Zᵖ must give a global torsion isomorphism to a rational specialization after (41). Even prescribed depths at all coefficient primes and both exact companion powers can match a non-CM rational target at the exact candidate level. No bound for p follows from these places. With two unit coefficients the published two-cube tail remains, and large heights with growing cube-free primes on multiple terms also remain open.

**Sources cited in the record** · [S009](../sources/s001.md#s009)

[Catalogue entry](../../research/catalogue/part-06.md#finiteness-with-two-fixed-cube-free-parts) · [Related note](../../proofs/CubicSupport.md) · [Source record (JSON)](../records/finiteness-at-two-fixed-cube-free-parts.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-06.md](../../research/catalogue/part-06.md#finiteness-with-two-fixed-cube-free-parts) — The fixed-product theorem handles e=3 and Darmon–Granville handles each fixed e≥4. A divisor q≥5 of Z in any prescribed finite set gives a uniform bound for e at fixed a,b and hence finite heights. The earlier universal prime in abc can lie on either companion or grow with c.
- **Reference** · [annals.math.princeton.edu](<https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=26>) — Proposition 8.3 bounds the exponent for nonrational newforms in terms of the primes dividing 6ab. For irreducible cubics Theorem 8.4 gives residual-isomorphism alternatives at the specified twist and conductor.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product) — A q≥5 divides some cube-free coefficient in every individual equality. The proof does not fix q or designate its term in advance.
- **Written argument · support** · [FixedCompanionCubes.md](../../proofs/FixedCompanionCubes.md) — At every rational prime ℓ≥5 dividing ab the depth disappears from the good reduction with descent. For infinitely many fixed pairs a nonaxis non-CM comparison of the correct conductor passes both exact companion powers at every retained place, and for infinitely many target primes also at the residual place. If a genuine designated base is divisible by 2 or 3, its mod-p inertia there excludes comparisons with integral j there. The construction has a global defect and its value is prime to 6. One unit coefficient and the signed two-cube boundary are treated separately.

</details>

**Extends**

- [Does fixing the cube-free part of the product leave only finitely many heights?](cubes.md#finiteness-at-fixed-cube-free-product)

**See also**

- [Does every counterexample have a prime at least five left after removing cubes?](cubes.md#prime-beyond-three-in-the-cube-free-product)
- [Can the cube-free and square-free remainders of the odd terms stay supported on a fixed set?](modular.md#finiteness-with-fixed-primes-in-the-cube-free-and-squarefree-parts)
- [Can a minimal-level target have bounded trace degree as the even exponent grows?](modular.md#finiteness-when-one-lowered-form-has-bounded-trace-degree)

<a name="forced-denominator-primes-at-small-cube-classes"></a>

### Can divisibility at 2 or 3 force a fixed good prime into the very same cube coordinate?

- **Setting** · Let a x³+b y³=c w³ be a signed equation with positive pairwise coprime cube-free coefficients, nonzero integer x,y and positive w. Suppose the three terms are pairwise coprime and n=abc is 6, 9 or 12.
- **Additional condition** · Take any row (n,s,h,q) from the claim and suppose s^h divides w. In a designated power c w³=Z^p with s dividing c and p&gt;163 this depth follows from 3v&#95;s(w)=p v&#95;s(Z)−v&#95;s(c).
- **Input** · Cremona's generator tables give the full groups of the integral Mordell models at these n. The certainty of the ranks and the free bases is also checked by two-descent and saturation. [johncremona.github.io](<https://johncremona.github.io/ecdata/>)

**Conclusion under these assumptions**

For (n,s,h,q) equal to (6,2,3,61), (6,3,1,7), (9,3,1,73), (12,2,2,359) or (12,3,1,13), s^h dividing w implies q divides w. There is no condition on which other primes divide the three terms and no assumption that the target is a further power.

**Argument**

Put ξ=−abxy/w² on the integral Mordell model. Its reduced denominator is exactly w². Compute the subgroup of rational points with local depth at least h, including all torsion translates. A generator reduces to the origin at the stated good q, so the same holds for every point in that subgroup.

**Why it mattered in the search**

These five implications supply a prime removed by level lowering in every positive-rank cube class supported on 2 and 3, in every possible designation of an occupied coefficient.

**What this argument left unresolved**

The table concerns divisibility in the named cube classes. The good primes impose upper bounds on exponents through a separate modular comparison. A remaining fixed exponent still calls for its own integral-point analysis to exclude individual equalities.

**Sources cited in the record** · [S447](../sources/s376.md#s447) [S634](../sources/s601.md#s634) [S832](../sources/s826.md#s832)

[Read the note](../../proofs/CubicSupport.md#the-nine-cube-classes-supported-on-two-and-three) · [Computation (supporting steps)](../../scripts/verify_fixed_cube_product.py) · [Source record (JSON)](../records/forced-denominator-primes-at-small-cube-classes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicSupport.md](../../proofs/CubicSupport.md#the-nine-cube-classes-supported-on-two-and-three) — The exact signed point, the formal group filtration and the finite coset proof give each divisibility for arbitrary coordinates and all Mordell–Weil multiples.
- **Computation · support** · [verify_fixed_cube_product.py](../../scripts/verify_fixed_cube_product.py) — Certifies the ranks and free bases using mwrank 20231211. Reduction counts at 5,7,13 verify the entire rational torsion. The only hits in each coset test are the identity and the indicated generator, whose denominator is recorded exactly.
  - All nine 2,3-supported cube-free n, all free coefficients from 0 to the listed index 3 or 4 on the five rows, and every torsion translate.
- **Reference** · [raw.githubusercontent.com](<https://raw.githubusercontent.com/JohnCremona/ecdata/6fedd3ab463a70e52061ebc0b04832ad19fd2e01/allgens/allgens.00000-09999>) — Complete published generator data at the exact integral models. The file SHA-256 is d4200efe89ce8cb7874040711878fa11f04468e3181e9b8e43fd0f84ae0f1175.
- **Reference** · [sas.rochester.edu](<https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Husemoller.pdf#page=299>) — Chapter 14 §1 identifies the abscissa valuation filtration with subgroups at any reduction type.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_fixed_cube_product.py --mwrank
```

</details>

**Uses**

- [What does the cube-free product force on the associated cubic curve?](cubes.md#cubic-descent)

**See also**

- [What denominator and multiple do the two isogenies actually supply on the Fermat cubic?](cubes.md#fermat-cubic-denominator-and-lift)

<a name="isogeny-lift-after-adjoining-the-three-power-roots"></a>

### Can the three power roots lift the generic point of the cubic through an isogeny?

- **Setting** · An arbitrary primitive positive equality X+Y=H gives X=ax³, Y=by³, H=cz³ with canonical positive cube-free pairwise coprime coefficients. The three terms also have integer roots of degrees r,s,t, each independently 4 or an odd prime. No height, base-prime or inverse-denominator bound is assumed.
- **Setting** · To test a formula, work over k=Q̄ and fix any nonzero a,b,c in k. Choose any k-origin on the smooth plane cubic E: ax³+by³=cz³. Write ξ=x/z and υ=y/z on the z≠0 chart. Let F=k(E)(z) with z transcendental, x=ξz and y=υz. The original geometric point is P=&#91;ξ:υ:1&#93; in E(F).
- **Setting** · Let L be the extension of F obtained by adjoining an r-th root of ax³, an s-th root of by³ and a t-th root of cz³. A proposed isogeny φ:E′→E is defined over k and has degree greater than one.

**Conclusion under these assumptions**

For every choice of coefficients, origin and reduced exponents as specified, and every such isogeny φ, there is no R in E′(L) with φ(R)=P.

**Argument**

Retain the cone scale. Cancel the cube in each root degree by Bézout. At each of the nine coordinate lines the other two radicals are roots of units, and the remaining radical is a root of a uniformizer. The three inertia groups generate the full product. The pullback of an isogeny is finite étale and its field still has the original degree.

**Why it mattered in the search**

This rules out a rational formula for isogeny descent of the original generic cubic point using the three supplied power roots alone, in every reduced signature. It leaves divisibility of a particular rational point open.

**What this argument left unresolved**

At a special integer point and an isogeny over the arithmetic field, a rational lift requires vanishing of the specialized kernel torsor. A Beal descent further requires a smaller positive primitive equality with all three power conditions. The generic obstruction decides neither step at a least counterexample.

**Sources cited in the record** · [S651](../sources/s601.md#s651)

[Read the note](../../proofs/CubicSupport.md#isogeny-lifts-from-the-three-power-roots) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/isogeny-lift-after-adjoining-the-three-power-roots.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicSupport.md](../../proofs/CubicSupport.md#isogeny-lifts-from-the-three-power-roots) — Determines the coordinate inertia and Galois group for arbitrary positive root degrees. The only intermediate field unramified at a chosen line in each row is F. A lift of the original point would embed the degree-greater-than-one field of the connected étale pullback in L.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cubic_radical_bezout` — Recovers an element of a group from its two powers given a Bézout identity between their exponents.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cubic_coordinate_inertia_generates` — A subgroup of a product of three groups containing each pure coordinate subgroup is the entire product. The identification of those subgroups with geometric inertia is in the written proof.
- **Reference** · [stacks.math.columbia.edu](<https://stacks.math.columbia.edu/tag/03PK>) — The proof of Lemma 59.28.1 shows that taking an invertible-degree root of a unit gives a finite étale algebra.
- **Written argument · support** · [FermatCubicDenominator.md](../../proofs/FermatCubicDenominator.md#the-rational-lift-and-its-index) — The earlier rational lift concerns the marked point produced on a different Fermat cubic. It gives context for distinguishing the input point of an isogeny from its image.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**See also**

- [Can an exact difference of one bound the height?](gaps.md#height-from-the-least-inverse-denominator)
- [What denominator and multiple do the two isogenies actually supply on the Fermat cubic?](cubes.md#fermat-cubic-denominator-and-lift)
- [What does a rational half of the marked point force in a least-height counterexample?](cubes.md#what-rational-halving-forces-at-least-height)

<a name="joint-denominator-depths-at-six-and-twelve"></a>

### What are the simultaneous denominator depths at two and three on the two signed charts?

- **Setting** · On J&#95;n: η²=ξ³+(n/2)², n=6 or 12, take any P=kG+jT with k a nonzero integer, j modulo three and T=(0,n/2). For an affine point Q write B(Q) for the positive square root of the reduced denominator of ξ(Q).
- **Setting** · For the application, sign the terms to sum to zero and cyclically order the coefficients (2,3,1) or (4,3,1). The points designating the even coefficient and the coefficient 3 are P and P+T; primitivity gives B(P)=|u| and B(P+T)=|v|.
- **Input** · The two full Mordell–Weil groups have free generator G=(3,6) at n=6 and G=(−3,3) at n=12, and torsion generated by T of order three. [CubicSupport.md](../../proofs/CubicSupport.md#the-nine-cube-classes-supported-on-two-and-three)

**Conclusion under these assumptions**

The depth v₂(B(P)) is zero unless k is even and j=0. There it equals 1+v₂(k) at n=6 and v₂(k) at n=12. The depth v₃(B(P+T)) is zero unless 3 divides k and j=2, in which case it equals v₃(k) on both curves. The signed coefficient cubic gives exactly the even-term charts with j=0 and k congruent to 1 modulo 3. No pair of positive depths occurs.

**Argument**

Calculate the chord from P to T for signed coordinates on one equality. Check both denominator subgroups in the complete group modulo 6G. The odd integral multiplication series of the formal group gives the exact depths on all multiples of 2G and 3G.

**Why it mattered in the search**

An equality in either split assignment would force both depths to be positive from its two occupied original power labels. The exact formulas exclude this across all indices, both orderings and arbitrary multiplicities.

**What this argument left unresolved**

The exact depth table concerns these two groups. The prime-witness implication for general n uses the independently established classification of 2,3-supported cube-free coefficients.

**Sources cited in the record** · [S115](../sources/s076.md#s115) [S762](../sources/s751.md#s762)

[Read the note](../../proofs/CubicSupport.md#the-two-denominators-on-the-same-marked-curve) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_fixed_cube_product.py) · [Source record (JSON)](../records/joint-denominator-depths-at-six-and-twelve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicSupport.md](../../proofs/CubicSupport.md#the-two-denominators-on-the-same-marked-curve) — Gives the exact cyclic translation and both depth formulas for every nonzero free index and torsion component. Identifies the exact coefficient coset by 3-descent, with reconstruction of the primitive signed terms. Torsion alone cannot give a nonboundary chart.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.split_cube_product_chart_chord` — The three rational chord identities for the slope and the two translated coordinates, for arbitrary signed rational input satisfying the diagonal cubic; the subgroup and valuation arguments are written.
- **Computation · support** · [verify_fixed_cube_product.py](../../scripts/verify_fixed_cube_product.py) — Exact rational addition checks the two depth-one subgroups, their torsion cosets, and B(2G),B(3G). Membership repeats at every index because 6G belongs to both subgroups.
  - On each full group at n=6 and n=12, all 18 classes kG+jT modulo 6G and the three translates at the period k=6.
- **Reference** · [math.brown.edu](<https://www.math.brown.edu/johsilve/AECHome.html>) — Silverman IV §§1–2 and VII §2 give the integral formal group and the valuation parameter for the kernel at the origin. Oddness of the multiplication series on the short models is derived in the proof.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/0903.4963#page=4>) — Cohen–Pazuki, Definition 1.3 and Proposition 1.4 give the 3-descent homomorphism with D=1, a=0 and b=n/2, including its exceptional value at T.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
python3 -B scripts/verify_fixed_cube_product.py
```

</details>

**Extends**

- [Can divisibility at 2 or 3 force a fixed good prime into the very same cube coordinate?](cubes.md#forced-denominator-primes-at-small-cube-classes)

**See also**

- [Does fixing the cube-free part of the product leave only finitely many heights?](cubes.md#finiteness-at-fixed-cube-free-product)

<a name="one-prime-in-the-cube-free-and-fourth-power-free-parts"></a>

### Must one prime survive removal of both cubes and fourth powers?

- **Setting** · Suppose a positive primitive three-power equality exists. Take any such equality X+Y=H of least height H, with nonunit bases and each reduced exponent independently 4 or an odd prime. Put V=XYH. Primitivity puts each divisor prime of V on exactly one term.
- **Input** · At least one prime q≥5 has multiplicity in V indivisible by three. [CubicSupport.md](../../proofs/CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product)
- **Input** · At least one prime ℓ≥5 on an odd term has multiplicity indivisible by four. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term)

**Proposed statement left undecided**

For every least-height primitive counterexample there exists a prime q≥5 such that neither 3 nor 4 divides v&#95;q(V).

**What was tried**

Analyze the complementary multiplicity pattern on the three actual powers. On a term of prime label p≥5, each prime divisor ℓ≥5 would have multiplicity divisible by 3p or 4p, with different choices possible across primes. Use the additive relation, with attention to signs, to test whether that pattern can persist. Distinguish a common prime from separate witnesses on the same term. Distinguish q=p from an ordinary removed prime in any modular consequence.

**Why it mattered in the search**

This would rule out least counterexamples whose cube-free and fourth-power-free parts have disjoint prime supports outside 2 and 3. The unique term containing q would have a genuine prime label p≥5, giving a designated base and an actual prime divisor for the modular comparison. Bounds can still depend on q and the other primes in the level. A common prime by itself would not exclude the equality.

**What this argument left unresolved**

It remains to force overlap when one high-labelled base carries distinct primes of the two kinds, or to exclude every isolated disjoint equality in the finite sets. With at most one cube, disjointness needs R^11&lt;H^7. On the old radical exceptions only the two-cube tail with both cubes exceeding H^(49/50) can still be disjoint. The common-prime conclusion would supply a target divisor, possibly its own residual prime, and would still leave the comparison level and Beal open.

**Possible sources in related files** · [S009](../sources/s001.md#s009) [S115](../sources/s076.md#s115) [S137](../sources/s076.md#s137) [S151](../sources/s151.md#s151) [S164](../sources/s151.md#s164) [S184](../sources/s151.md#s184) [S198](../sources/s151.md#s198) [S201](../sources/s151.md#s201) [S216](../sources/s151.md#s216) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S442](../sources/s376.md#s442) [S447](../sources/s376.md#s447) [S465](../sources/s451.md#s465) [S484](../sources/s451.md#s484) [S539](../sources/s526.md#s539) [S580](../sources/s526.md#s580) [S595](../sources/s526.md#s595) [S598](../sources/s526.md#s598) [S613](../sources/s601.md#s613) [S634](../sources/s601.md#s634) [S645](../sources/s601.md#s645) [S647](../sources/s601.md#s647) [S651](../sources/s601.md#s651) [S661](../sources/s601.md#s661) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S773](../sources/s751.md#s773) [S803](../sources/s751.md#s803) [S832](../sources/s826.md#s832)

[Catalogue entry](../../research/catalogue/part-06.md#one-prime-in-both-power-free-parts) · [Related note](../../proofs/CubicSupport.md) · [Source record (JSON)](../records/one-prime-in-the-cube-free-and-fourth-power-free-parts.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product) — The signed congruence at 9 completes the proof that the cube-free part always has a divisor at least five. Its term may carry the label 4.
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#a-fourth-power-witness-on-an-odd-term) — The unique even power and the two odd terms force a fourth-power-free prime at least five on an odd term. Its label can be 3.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#the-comparison-at-a-divisor-of-the-designated-power) — For a large prime label and an actual divisor q≥5 of its target base, the cubic covariant gives a bound in terms of q and the two companion coefficients. At q=p the displayed numerical bound already includes p directly.
- **Written argument · support** · [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#a-size-test-on-the-actual-bases) — Disjointness with at most one cube forces R^11&lt;H^7. On the old radical exceptions, specified bases have a common prime away from all labels, with a size condition only on the two-cube tail.
- **Written argument · support** · [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes) — With two actual cubes the target base must itself have both kinds of primes. A signed cofactor and the even-exponent case of Chen–Siksek exclude a target fourth power away from six. Distinct primes on that target can still satisfy the conclusion.
- **Written argument · support** · [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#what-must-grow-on-one-term) — At fixed S, a different cube or fourth-power choice on each term outside S permits only finitely many heights. An all-height special case uses the exclusions for genuine cubes and fourths. The finite set is ineffective.

</details>

**Uses**

- [Does every counterexample have a prime at least five left after removing cubes?](cubes.md#prime-beyond-three-in-the-cube-free-product)
- [Which primitive sums can have all fourth-power witnesses away from six on the even term?](division.md#fourth-power-witness-on-an-odd-term)

**See also**

- [How large must the product of retained companion primes be at a target divisible by three?](cubes.md#classical-level-bound-at-a-target-divisible-by-three)
- [Must one ramified prime also survive level lowering at an exponent of the same equality?](division.md#ramified-quadratic-prime-retained-at-an-exponent)

<a name="prime-beyond-three-in-the-cube-free-product"></a>

### Does every counterexample have a prime at least five left after removing cubes?

- **Setting** · Take any primitive positive three-power equality X=Aʳ, Y=Bˢ, H=Cᵘ=X+Y in nonunit bases, with each reduced exponent independently 4 or an odd prime. Write XYH=nt³ with n positive and cube-free. No upper bound on height, multiplicities or prime divisors is imposed.
- **Setting** · In the remaining assignments each of the two terms with nontrivial cube-free coefficient has an actual exponent greater than three. A term c v³=Zᵉ forces 3vₛ(v)=e vₛ(Z)−vₛ(c) at every s dividing c.
- **Input** · If all primes of n are at most three, then n is 6 or 12 and 2 and 3 divide distinct terms. The cube-free coefficients are therefore (1,2,3) or (1,4,3) in arbitrary order. [CubicSupport.md](../../proofs/CubicSupport.md#the-nine-cube-classes-supported-on-two-and-three)

**Conclusion under these assumptions**

For every equality in the setting there exists a prime q≥5 such that 3 does not divide v&#95;q(XYH), equivalently q divides n.

**Argument**

In the last two assignments the signed equation is d u³+3v³+w³=0 with d=2 or 4. Since u,w are prime to 3, their cubes modulo 9 are ±1. Thus 3 cannot divide v, whereas the original power on 3|v|³ requires it. Independently identify the two marked points as P and P+T on the certified rank-one groups. Their positive denominator depths would require incompatible torsion components, including at depth one.

**Why it mattered in the search**

Excludes every primitive Beal equality for which removing cubes leaves only factors of 2 and 3. Every counterexample, including a single isolated one, supplies a prime in the designated coefficient for the removed-prime trace bound in its large-prime range.

**What this argument left unresolved**

All cube-free n supported on 2 and 3 are excluded. With q≥5 dividing n, both q and the companion coefficients can vary. The label bound then depends on them; no contradiction or absolute height cutoff follows for this remaining domain.

**Possible sources in related files** · [S009](../sources/s001.md#s009) [S115](../sources/s076.md#s115) [S126](../sources/s076.md#s126) [S198](../sources/s151.md#s198) [S201](../sources/s151.md#s201) [S211](../sources/s151.md#s211) [S216](../sources/s151.md#s216) [S246](../sources/s226.md#s246) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S447](../sources/s376.md#s447) [S468](../sources/s451.md#s468) [S484](../sources/s451.md#s484) [S489](../sources/s451.md#s489) [S579](../sources/s526.md#s579) [S580](../sources/s526.md#s580) [S598](../sources/s526.md#s598) [S605](../sources/s601.md#s605) [S621](../sources/s601.md#s621) [S634](../sources/s601.md#s634) [S645](../sources/s601.md#s645) [S647](../sources/s601.md#s647) [S651](../sources/s601.md#s651) [S653](../sources/s601.md#s653) [S661](../sources/s601.md#s661) [S676](../sources/s676.md#s676) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S773](../sources/s751.md#s773) [S832](../sources/s826.md#s832)

[Read the note](../../proofs/CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/prime-beyond-three-in-the-cube-free-product.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicSupport.md](../../proofs/CubicSupport.md#a-prime-beyond-three-in-the-cube-free-product) — Combines the earlier exhaustive classification with a signed modulo-nine exclusion of both remaining split assignments at every height and every multiplicity. Identifies the exact scope of the resulting trace comparison.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.split_cube_product_three_unit` — For all integers d,u,v,w with d=2 or 4, 3 not dividing u, and d u³+3v³+w³=0, proves that 3 does not divide v. The original-power valuation and the previous classification enter the written theorem.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#the-two-denominators-on-the-same-marked-curve) — Second exclusion on both exact Mordell groups. The cyclic charts differ by a nonzero rational three-torsion point and the required denominator subgroups have disjoint torsion translates for every free index.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#finiteness-at-fixed-cube-free-product) — The earlier finiteness proof excludes seven of the nine n supported on 2 and 3 and the unsplit assignments for 6 and 12. It reduces this checkpoint to the two split assignments.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#the-nine-cube-classes-supported-on-two-and-three) — In each remaining cube class, the marked denominator for a designated term is the square of its cube coordinate. The certified groups and the separate local subgroup inclusions are given on the integral model.
- **Written argument · support** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#denominators-and-height) — The three signed charts on the marked curve correspond to one rational point and its translates, up to negation. Their original terms and denominators are determined by the same equality.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Does fixing the cube-free part of the product leave only finitely many heights?](cubes.md#finiteness-at-fixed-cube-free-product)
- [Can divisibility at 2 or 3 force a fixed good prime into the very same cube coordinate?](cubes.md#forced-denominator-primes-at-small-cube-classes)

**See also**

- [What are the simultaneous denominator depths at two and three on the two signed charts?](cubes.md#joint-denominator-depths-at-six-and-twelve)
- [Does the cubic point have to be primitive when two bases are squarefree?](cubes.md#indivisible-cubic-point-from-two-squarefree-bases)

<a name="classical-level-bound-at-a-target-divisible-by-three"></a>

### How large must the product of retained companion primes be at a target divisible by three?

- **Setting** · Take signed nonzero ax³+by³=Zᵖ with gcd(ax,by)=1, positive coprime cube-free a,b other than (1,1), Z&gt;1, prime p&gt;3, and both absolute companions genuine nonunit reduced powers. This supplies a unique even term of valuation at least three, with arbitrary further multiplicities.
- **Additional condition** · Assume 3 divides Z. Write D for the product of primes at least 5 dividing ab. Define R as the square-free product of primes ℓ≥5 outside ab dividing xy with p not dividing vℓ(xy). Include p if it qualifies.

**Conclusion under these assumptions**

Every such equality satisfies 12 log p ≤ (8DR+1) log(4+2√3), with 2 in place of 8 when Z is even. The sharpened factor 2^σDₚR is the exact weight-two classical level given in (2). At each fixed a,b, bounding just the primes in R gives an effective cutoff for p and finitely many primitive heights.

**Argument**

Extract p-th powers from the signed terms and apply the exact classical level theorem, including additive reduction of depth three at 2 and the finite-flat criterion at p. Take the norm of the signed trace difference at the removed prime 3 and apply Martin's exact-level newspace dimension bound. Use Darmon–Granville for finiteness at the finitely many labels.

**Why it mattered in the search**

An unbounded sequence at fixed a,b forces unbounded primes of the actual companions with multiplicities indivisible by p, regardless of the prime support of Z or the sizes of discarded prime powers.

**What this argument left unresolved**

The growing product R can include p. This bound alone leaves that case and unrestricted moving companion primes open. Fixed-signature finiteness does not compute the remaining heights.

**Sources cited in the record** · [S178](../sources/s151.md#s178) [S615](../sources/s601.md#s615)

[Read the note](../../proofs/CubicTargetAtThree.md#an-effective-bound-from-the-retained-companion-primes) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/classical-level-bound-at-a-target-divisible-by-three.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicTargetAtThree.md](../../proofs/CubicTargetAtThree.md#an-effective-bound-from-the-retained-companion-primes) — All p≥5, both parities and every placement, the exact multiplicity rule at coefficient primes and at p, the dimension inequality and the fixed-signature finiteness implication.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1811.05957#page=11>) — Proposition 3.1, Lemmas 3.2–3.3, Theorem 3.4 and Proposition B.1 handle irreducibility and the exact level, including a non-finite-flat residual prime.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~gerg/papers/downloads/DSCFN.pdf#page=5>) — Martin's Theorem 2 bounds the weight-two newspace of trivial character by (N+1)/12 for every level N.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.removed_three_trace_degree` — The degree inequality from norm divisibility and the individual conjugate bounds. Identifying the norm and the newform uses the written proof.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Extends**

- [Can a minimal-level target have bounded trace degree as the even exponent grows?](modular.md#finiteness-when-one-lowered-form-has-bounded-trace-degree)

**See also**

- [Can divisibility by three bound the target exponent?](cubes.md#target-exponent-at-a-base-divisible-by-three)

<a name="moving-target-prime-dividing-a-cubic-companion"></a>

### Which target exponents can themselves divide a cubic companion?

- **Setting** · Fix positive coprime cube-free a,b other than (1,1). Let signed, nonzero, primitive ax³+by³=Zᵖ have Z&gt;1 and prime p&gt;3. For the explicit dyadic menu require v₂(|ab(xy)³|Zᵖ)≥3, as supplied by the three Beal powers.
- **Additional condition** · Assume 3 divides Z. The trace implication tests p dividing xy, including p dividing the multiplicity of a coordinate. All other primes and multiplicities are free.

**Conclusion under these assumptions**

For every fixed a,b the primes p dividing xy in this setting belong to a computable set of natural density zero among rational primes. Above the given effective cutoff the actual rational cubic comparison has potentially multiplicative reduction at 3, and its integer trace at p equals the trace of the y-twist of Y²=X³−ab² if p divides x, or the x-twist of Y²=X³+a²b if p divides y. Hence outside the exceptional set the classical lower bound for the retained-prime product holds using only primes different from p.

**Argument**

Apply Bennett–Dahmen's effective nonrational bound. Compute the cubic conductor by Tate's algorithm, exclude CM targets by order-p inertia at 3, and extend the target's actual p-torsion isomorphism at good p to finite flat models by Raynaud. The trace on the special-fibre geometric p-torsion and the Hasse interval give equality of traces. Use Serre open image and Chebotarev separately for each of the finitely many non-CM targets.

**Why it mattered in the search**

The residual characteristic can account for the entire growth in the classical level only on this sparse, pointwise testable set for the fixed pair. The test uses good reduction at the moving prime on the other Frey curve supplied by the same equality.

**What this argument left unresolved**

Density zero does not give finiteness of the moving-prime matches or the existence of any equality. For exponents outside the set the non-p retained primes can still grow. The branch 3 prime to Z does not give the same forced non-CM comparison.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S009](../sources/s001.md#s009) [S178](../sources/s151.md#s178) [S303](../sources/s301.md#s303) [S592](../sources/s526.md#s592) [S615](../sources/s601.md#s615) [S686](../sources/s676.md#s686) [S695](../sources/s676.md#s695) [S798](../sources/s751.md#s798)

[Read the note](../../proofs/CubicTargetAtThree.md#when-the-residual-prime-divides-a-companion) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_cubic_target_conductors.gp) · [Source record (JSON)](../records/moving-target-prime-dividing-a-cubic-companion.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicTargetAtThree.md](../../proofs/CubicTargetAtThree.md#when-the-residual-prime-divides-a-companion) — Finite computable list, signed axis twists, integer trace equality at p, and density zero for each target and the finite union. The same rational comparison must also give the signed integer axis trace at every other companion prime ℓ outside 6ab with 4√ℓ&lt;p.
- **Written argument · support** · [CubicTargetAtThree.md](../../proofs/CubicTargetAtThree.md#conductor-of-the-cubic-comparison) — The actual comparison level is 2^τ 3²D² for the stated dyadic depths. The proof gives τ for even Z and all possible coefficient depths when Z is odd.
- **Computation · support** · [verify_cubic_target_conductors.gp](../../scripts/verify_cubic_target_conductors.gp) — PARI/GP 2.19.1 confirms the conductor exponents and the odd-target Kodaira types on this local domain. These sums serve as local checks, independently of a three-power equality.
  - All 336 allowed coefficient pairs L,M modulo 32 represented in &#91;1,32&#93; for the odd-target dyadic test. Sixteen signed sums with F=2ʰ3⁵, h=3,4,5,6 and a=1,5,7,11 for local conductor tests, including eight even-target torus cases.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cubic_target_classical_j` — The relation between the two rational j-functions on all nonboundary signed sums.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cubic_target_equal_hasse_traces` — Two congruent integral Hasse traces are equal for p&gt;16.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cubic_target_eisenstein_discriminant` — Trace discriminant of an Eisenstein integer. Full faithfulness and the Frobenius distribution are written arguments.

Recorded checks from the repository root

```sh
gp -fq < scripts/verify_cubic_target_conductors.gp
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [How large must the product of retained companion primes be at a target divisible by three?](cubes.md#classical-level-bound-at-a-target-divisible-by-three)

**See also**

- [Can divisibility by three bound the target exponent?](cubes.md#target-exponent-at-a-base-divisible-by-three)
- [Do the cube-free parts of two terms suffice for finiteness?](cubes.md#finiteness-at-two-fixed-cube-free-parts)

<a name="dyadic-multiplier-of-a-cubic-comparison"></a>

### Which multiplier does a cubic comparison require at the even target?

- **Setting** · Let A=ax³ and B=by³ be signed coprime odd terms, with a,b fixed coprime positive odd cube-free integers other than the pair (1,1). At 2 assume v₂(A+B)=pβ, p≥5 prime and β≥1, as provided by a genuine even target Zᵖ. The companion labels can be 4 or any odd primes.
- **Additional condition** · Test a rational reference of the cubic covariant at g(u,v) with gcd(u,v)=1, g&gt;0, and nonzero F(u,v)=au³+bv³ and g supported on S, the primes dividing 6ab. Use the same fixed family twist. For a global match the reference must also have the exact truncated conductor.
- **Input** · Bennett–Dahmen's Theorem 8.4 supplies some such reference above the effective cutoff, with the conductor at S of the actual curve. [annals.math.princeton.edu](<https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=27>)

**Conclusion under these assumptions**

For a reference with a pole, u,v are odd and h=v₂(F(u,v))≥5. Its local p-torsion is isomorphic to the actual module at 2 precisely when p∤h−4 and x/(gu) is a square in Q₂. Then every isomorphism has determinant square class &#91;4−h&#93; in Fₚ×/Fₚ×². An integral-j reference cannot match at large p. The primitive S-unit parameters and their relevant common scaling square classes form an effective finite list for each pair.

**Argument**

Normalize the primitive Thue–Mahler parameters and their common scaling. Compute both torus characters from −c₆. In Tate bases all dyadic units are p-th powers, leaving the valuations 2pβ−8 and 2h−8. Inertia identifies the line, and the full twisted local representations give the multiplier and its converse.

**Why it mattered in the search**

A least counterexample must admit this single multiplier class at all places on the same cubic isomorphism. The calculation tests the prime furnished by the parity of the equation and allows arbitrary even bases and depths.

**What this argument left unresolved**

The required class can occur at all coefficient places, at 3 and at p. The criterion does not force a finite range of p for every pair or transfer its multiplier to the classical Frey curve.

**Sources cited in the record** · [S009](../sources/s001.md#s009) [S318](../sources/s301.md#s318) [S595](../sources/s526.md#s595)

[Read the note](../../proofs/EvenCubicPairing.md#normalization-and-the-exact-dyadic-test) · [Source record (JSON)](../records/dyadic-multiplier-of-a-cubic-comparison.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [EvenCubicPairing.md](../../proofs/EvenCubicPairing.md#normalization-and-the-exact-dyadic-test) — Includes axes, common scaling, sign, conductor, ramified and unramified splitting characters, nonzero tame entry and sufficiency on the full decomposition group at 2.
- **Reference** · [doi.org](<https://doi.org/10.2140/ant.2025.19.667>) — Gherga–Siksek's primitive Thue–Mahler algorithm applies to the irreducible degree-three form and fixed finite S.
- **Reference** · [people.math.harvard.edu](<https://people.math.harvard.edu/~ctm/home/text/others/tate/tate-unif/tate-unif.pdf#page=19>) — Tate's description of the torsion extension and its pairing supplies the local bases after a splitting twist.

</details>

**Extends**

- [Can the prime 2 bound the exponent on the even term?](modular.md#pairing-at-two-for-the-even-target)

**See also**

- [Can the two Frey curves rule out a global match at large target exponents?](cubes.md#two-frey-curves-at-primes-of-the-cubic-target)

<a name="symplectic-cubic-reference-at-full-even-depth"></a>

### Can one cubic reference pass all coefficient-place pairing tests at full even depth?

- **Setting** · Use the signed cubic F=ax³+by³ and its normalized cubic covariant. The controls impose both actual companion powers globally and impose a target p-th power locally. They are primitive integer sums.
- **Additional condition** · Take every squarefree a≡5 mod 72 with b=a+32 squarefree. Fix S the primes dividing 6ab, any odd prime labels r,s≥5, any β≥1, and any prime p&gt;max(163,r,s,max S) with p≡1 mod 4 and gcd(rs,p−1)=1. The pairs and, for each pair of labels, the eligible p are infinite.

**Conclusion under these assumptions**

The fixed non-CM reference J&#95;(−1,1) has conductor 2·3³(ab)². There are signed coprime odd terms with maximal power labels r,s in each positive placement whose sum W&gt;1 has v₂(W)=pβ and is a local p-th power at every place in S∪{p}, a unit away from 2 in this set. The actual cubic covariant has that exact truncated conductor and admits a pairing-preserving local p-torsion isomorphism to this reference at every one of these places. A further prime w has v&#95;w(W)=1.

**Argument**

Use the primitive S-unit value b−a=32. Match the full Tate extensions at 2, the descended good reductions at 3 and the coefficient primes, and the reference's square-scaled fibre at p. Impose their neighbourhoods and one simple defect prime by CRT. Two prime multipliers in progressions certify the maximal companion labels and allow either height placement.

**Why it mattered in the search**

Even a fixed allowed reference can realize one global multiplier value in every tested local representation while p grows. The third global power is the outstanding assumption for an exclusion on this branch.

**What this argument left unresolved**

These controls fail the third global integer power. They do not produce a global p-torsion match or settle any genuine equality on this coefficient family. The uniform exponent bound for genuine even powers prime to their exponent needs an additional global implication.

**Possible sources in related files** · [S009](../sources/s001.md#s009) [S144](../sources/s076.md#s144) [S157](../sources/s151.md#s157) [S318](../sources/s301.md#s318) [S446](../sources/s376.md#s446) [S595](../sources/s526.md#s595)

[Read the note](../../proofs/EvenCubicPairing.md#a-reference-passing-at-every-tested-place) · [Computation (supporting steps)](../../scripts/verify_even_cubic_pairing.py) · [Source record (JSON)](../records/symplectic-cubic-reference-at-full-even-depth.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [EvenCubicPairing.md](../../proofs/EvenCubicPairing.md#a-reference-passing-at-every-tested-place) — Proves the entire varying-parameter assertion, including unbounded primes p, all β, odd companion labels, the squarefree family, common multiplier 1 on actual p-torsion, conductors, p-local power and global defect. The p-torsion neighbourhood at p follows from étale openness.
- **Computation · support** · [verify_even_cubic_pairing.py](../../scripts/verify_even_cubic_pairing.py) — PARI 2.15.4 confirms the conductors and reduction at 2,3,5,37, the defect at 17, maximal powers and full dyadic depths. The explicit p³ check certifies the p-adic unit power and proximity only. The theorem supplies a sufficiently close choice for p-torsion as well.
  - (a,b,r,s,p,w)=(5,37,5,7,173,17), (β,sign A,sign B)=(1,+,+),(2,−,+),(1,+,−). Each prime multiplier is the first PARI-certified prime found in the stated CRT window.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_even_cubic_pairing.py
```

</details>

**Uses**

- [Which multiplier does a cubic comparison require at the even target?](cubes.md#dyadic-multiplier-of-a-cubic-comparison)

**Extends**

- [Can the prime 2 bound the exponent on the even term?](modular.md#pairing-at-two-for-the-even-target)

**See also**

- [Can a nonaxis rational comparison pass both exact companion powers at every retained prime?](cubes.md#nonaxis-comparison-at-two-fixed-cube-free-parts)

<a name="base-divisor-congruent-to-one-modulo-its-exponent"></a>

### Must some base have a prime divisor congruent to one modulo its own prime exponent?

- **Setting** · If a primitive positive equality X+Y=H in three nonunit integer powers with independent exponents greater than two exists, choose any such equality of minimum H across all signatures. For a term N, put m(N)=gcd of v&#95;ℓ(N) over its prime divisors and rad(N)=product of those distinct primes. Any prime exponent that N actually admits may be chosen.
- **Input** · Small-signature exclusions supply a prime exponent p≥5 on some term. For a chosen w^p and an odd companion prime ℓ≠p of multiplicity indivisible by p, the modular comparison forbids a set of primes congruent to one modulo p from dividing w. [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md)
- **Input** · At every height the gcd of the multiplicities at all primes ≥5 dividing XYH is one or two. This question allows both cases. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-common-exponent-outside-two-and-three)

**Proposed statement left undecided**

For every minimum-height equality there exist a term N, an actual prime exponent p≥5 with N=w^p, and a prime q dividing w satisfying q≡1 mod p. Equivalently gcd(m(N),φ(rad(N))) has a prime divisor at least five for some term N.

**What was tried**

Use the full prime-to-p part of each designated term. Change coordinates on the two companion roots by a unimodular matrix and check all components of the signed binomial at the designated root zero, including after the square-class extractions for G=2. Test simultaneous specialization on a composite base with unbounded labels and prescribed depth at every base prime.

**Why it mattered in the search**

This would supply a necessary residue condition on a divisor of the designated base in every least counterexample. For a contradiction the equation would still have to supply a retained companion prime and force an actual divisor into the forbidden set for the same designation.

**What this argument left unresolved**

Outside the cases already covered, a global condition must still force p-torsion at an actual base prime on both multiplicity branches. The control supplies arbitrarily deep base congruences and two global powers. A retained companion prime distinct from p and forbidden Frobenius at the same base divisor remain separate requirements.

**Sources cited in the record** · [S645](../sources/s601.md#s645)

[Catalogue entry](../../research/catalogue/part-01.md#a-prime-divisor-congruent-to-one-modulo-the-exponent-on-its-base) · [Related note](../../proofs/FermatCubicDenominator.md) · [Source record (JSON)](../records/base-divisor-congruent-to-one-modulo-its-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-01.md](../../research/catalogue/part-01.md#a-prime-divisor-congruent-to-one-modulo-the-exponent-on-its-base) — The maximal-power and Euler-totient identities test all exponents actually available on each term. A factor q=p cannot supply the required congruence.
- **Written argument · support** · [FermatCubicDenominator.md](../../proofs/FermatCubicDenominator.md#simultaneous-roots-at-the-cubic-denominator) — A repeated prime exponent supplies an element of that order at a prime dividing the cubic denominator, which is coprime to all three terms.
- **Counterexample · support** · [samirsiksek.github.io](<https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=1>) — With a square allowed on one term, the gcd outside six is one and the prime 101 is retained at seven, yet neither divisor of the actual seventh-power base is one modulo seven. This example fails the stipulated exponent threshold on the middle term.
  - 1414³+2213459²=65⁷. The factorizations are 1414=2·7·101, 2213459=479·4621 and 65=5·13.
- **Written argument · support** · [BaseDivisorOrders.md](../../proofs/BaseDivisorOrders.md#the-order-supplied-by-the-companion-roots) — For each designation the two natural signed Φ&#95;p values meet the actual designated term only in 1 or a single factor p. The generated p-part depends on the order of an explicit Bézout unit. The signed binomial gives no generically distinct rational pth roots on any component, including with the extra square classes on G=2.
- **Written argument · support** · [BaseDivisorOrders.md](../../proofs/BaseDivisorOrders.md#a-simultaneous-integer-control) — With G=1 the genuine odd powers 5^s,37^r have difference locally a pth power at every prime of 5·92·37 and equal to 92^p modulo the whole even term times any prescribed power of the radical. Its valuation one at 11 prevents the third global power. The three proposed terms all miss the required divisor.
- **Written argument · support** · [DescendedLehmerObstructions.md](../../proofs/DescendedLehmerObstructions.md#an-order-prime-divisor-of-the-height-base) — For odd C in the principal descent at p&gt;30 with p∤XY, two signed pth-power Lehmer factors force a divisor q≡1 mod 2p on C. This implication permits arbitrary support sizes.

</details>

**Uses**

- [Which primes can a retained odd prime forbid from dividing a designated power base?](witness.md#frey-forbidden-base-divisors)

**See also**

- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)
- [Where is the difference between two actual roots with the same prime label detected?](cubes.md#repeated-power-torsion-at-the-cubic-denominator)
- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)
- [Which primitive divisors does the square norm place on the two halves and the odd leg?](squares.md#three-orders-in-a-square-norm-lehmer-pair)
- [Which unit supplies the p-part of the two companion roots at a p-labelled base?](witness.md#companion-root-orders-at-a-designated-base)
- [Can all base primes admit a local power at full depth on a composite designated summand when every eligible base misses the required divisor?](witness.md#simultaneous-power-congruences-at-the-primes-of-three-bases)

<a name="fermat-cubic-denominator-and-lift"></a>

### What denominator and multiple do the two isogenies actually supply on the Fermat cubic?

- **Setting** · Take a primitive positive Beal equality X+Y=H in independently reduced powers, allowing all placements, repeated labels and arbitrary base multiplicities. Set M=XYH=nt³ with n cube-free. No base prime, half, or Mordell–Weil generator is prescribed.
- **Additional condition** · On the two-cube branch write a³+b³=Z^h=nc³ using signed coprime cube roots. On the separate half branch assume the marked point actually has a rational half and let M₀ be the product of its normalized primitive terms. Least height is needed only in applying earlier least-height indivisibility results.
- **Input** · The marked translates on y²=x³+16n² have descent classes starting at &#91;XY²&#93;, translated by &#91;1/n&#93;. Its isogeny to the Fermat cubic and the dual compose to multiplication by three. [CubicSupport.md](../../proofs/CubicSupport.md)

**Conclusion under these assumptions**

All translates have the same forward denominator, 3tG if 3|M and tG/3 otherwise, with G=X²+XY+Y². A translate lifts rationally exactly when its two terms are cubes. The lift (a/c,b/c) gives index three, where Reynolds's dyadic divisibility is automatic. Its nonsingularity at every prime j&gt;3 is characterized by a²−ab+b²=3^&#91;3|Z&#93; L^(3h), L&gt;1. In particular a squarefree Z cannot furnish an eligible lift. For a supplied half, 24|M₀ excludes every proper power in the forward denominator; otherwise no generator at an even index has first denominator divisible by six.

**Argument**

Compute the plane coordinates of the isogeny and their common content; evaluate the actual three descent classes. Use primitive factorization of a³+b³ and the minimal Weierstrass reduction to identify eligible generators. Compare Reynolds's Theorem 1.3 with the exact 2-adic growth in his Lemma 2.1 at the supplied index.

**Why it mattered in the search**

This determines which powers can survive on these actual points and which reductions or indices prevent applying Reynolds. It gives a restriction on the whole forward denominator when a rational half exists. The two-squarefree-base primitivity theorem also implies the common forward image has no nontrivial integer index on that family.

**What this argument left unresolved**

For an unrestricted equality the maps supply neither a suitable even index nor an inherited perfect power of the whole forward denominator. Extra powers at the lift can occur at index one. No new primitive Beal equality is excluded.

**Sources cited in the record** · [S345](../sources/s301.md#s345)

[Read the note](../../proofs/FermatCubicDenominator.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_fermat_cubic_denominator.py) · [Source record (JSON)](../records/fermat-cubic-denominator-and-lift.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FermatCubicDenominator.md](../../proofs/FermatCubicDenominator.md) — Proves exact cancellation at 2 and 3, the new coprime factor and power-label test, rational lift criterion, nontrivial factor required of the third base, odd-index obstruction and even-index dichotomy. The control is a primitive sum of two cubes.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.fermat_dual_plane_coordinates` — The dual map in plane coordinates after clearing the Weierstrass denominators.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.fermat_denominator_at_three` — The two polynomial factorizations giving exact cancellation when 3 does not divide the product.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.marked_tripling_factors` — The existing identities for the integral numerators and the cubic norm used on the forward map.
- **Computation · support** · [verify_fermat_cubic_denominator.py](../../scripts/verify_fermat_cubic_denominator.py) — Checks all three translates by chord arithmetic and the common denominator in lowest terms. Tests the rational lifts, singular-prime criterion, the n=35 triple with 6|W₁, and a denominator W₂ with valuation one at 19.
  - All 793 coprime 0&lt;X&lt;Y with H=X+Y≤72, and signed two-cube controls on twists 19, 35 and 133.
- **Reference** · [doi.org](<https://doi.org/10.7169/facm/2012.46.1.10>) — Reynolds's Theorem 1.3, its reduction step, Lemma 2.1 and Proposition 2.2 concern the actual plane denominators of multiples of one nontorsion point.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
python3 -B scripts/verify_fermat_cubic_denominator.py
```

</details>

**Uses**

- [Does the cubic point have to be primitive when two bases are squarefree?](cubes.md#indivisible-cubic-point-from-two-squarefree-bases)

**Extends**

- [Does a Beal power survive as the denominator of a multiple on the Fermat cubic?](cubes.md#perfect-power-denominator-on-the-fermat-cubic)

<a name="perfect-power-denominator-on-the-fermat-cubic"></a>

### Does a Beal power survive as the denominator of a multiple on the Fermat cubic?

- **Setting** · Take any least-height primitive positive X+Y=H with actual powers X=A^r, Y=B^s and H=C^u. The exponents are independently 4 or an odd prime, with arbitrary placements, repetitions and base multiplicities. Write XYH=nt³ with n cube-free.
- **Additional condition** · On F&#95;n, write W&#95;m for the positive common denominator of the affine coordinates of &#91;m&#93;Q in lowest terms. Reynolds's Theorem 1.3 requires Q rational nontorsion, 6|W&#95;1 and either Q∈3F&#95;n(Q) or nonsingular reduction of Q at all primes greater than three on the minimal Weierstrass model. A contradiction for a nontrivial perfect power W&#95;m=D^ℓ, D&gt;1, ℓ prime, requires ℓ not dividing v₂(W&#95;1). These conditions need deductions from the equality. [arxiv.org](<https://arxiv.org/pdf/1102.2793#page=2>)
- **Input** · The equality supplies a rational point P on E'&#95;n: y²=x³+16n². For its three translates by the marked 3-torsion, the denominators of z³ on the fixed model are X²,Y²,H² in lowest terms. The isogenous Fermat cubic F&#95;n has equation u³+v³=n. [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#denominators-and-height)

**Proposed statement left undecided**

For every such least-height equality, one of the marked translates gives, by its image under the rational 3-isogeny to F&#95;n or by a rational lift through the dual map, a point &#91;m&#93;Q with m&gt;1 whose actual denominator W&#95;m is a nontrivial ℓth power inherited from a Beal term. The same choice satisfies the hypotheses of Reynolds's Theorem 1.3 and ℓ does not divide v₂(W&#95;1).

**What was tried**

Compute the reduced affine denominator of the isogeny image of each translate and characterize the rational lifts through the dual map using 3-descent. Track common factors, especially 2 and 3, any factor introduced away from XYH, and which prime labels carry through (including 2 for a fourth power). Verify the rational multiple and reduction hypotheses without assuming that an image under an isogeny is a multiple. Compare with a primitive sum having two exact powers where useful.

**Why it mattered in the search**

Such a transfer for every reduced presentation would contradict the theorem on the Fermat cubic and exclude a least-height counterexample. A transfer with additional hypotheses would apply only to the family in which the equality supplies them.

**What this argument left unresolved**

The universal transfer is unproved. A restriction on an equality would require the same target to carry every prime multiplicity of a proper power and to have a suitable even index. The natural forward image acquires a new coprime factor, and a rational dual lift supplies only the odd index three. The proved restrictions eliminate uses of the denominator theorem, without excluding a primitive Beal equality.

**Sources cited in the record** · [S124](../sources/s076.md#s124)

[Read the note](../../proofs/FermatCubicDenominator.md) · [Source record (JSON)](../records/perfect-power-denominator-on-the-fermat-cubic.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#tripling-and-the-ordinary-class-group) — The two isogeny formulas underlying tripling produce an additional factor X²+XY+Y². The existing result tracks the primitive triple of 3P under its stated hypotheses. It does not identify a denominator W&#95;m satisfying Reynolds's hypotheses.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1102.2793#page=2>) — Reynolds, Theorem 1.3, constrains the prime exponent of a perfect-power denominator of a multiple of Q on the Fermat cubic. Theorem 1.1 gives finiteness for a fixed sequence when W&#95;1&gt;1.
- **Written argument · support** · [FermatCubicDenominator.md](../../proofs/FermatCubicDenominator.md) — All three images coincide. Their reduced denominator and all dual lifts are explicit. A forced triple index never violates the dyadic condition. Squarefree third bases obstruct the reduction hypothesis at the lift. An independently supplied half can exclude perfectness of the full forward denominator.

</details>

**See also**

- [Does the cubic point have to be primitive when two bases are squarefree?](cubes.md#indivisible-cubic-point-from-two-squarefree-bases)
- [What size and field conditions does the joint Frobenius test actually impose?](traces.md#joint-trace-class-and-size-barrier)

<a name="repeated-power-torsion-at-the-cubic-denominator"></a>

### Where is the difference between two actual roots with the same prime label detected?

- **Setting** · X+Y=H is positive and primitive, G=X²+XY+Y², and p≥5 is any prime.
- **Additional condition** · Two distinct term values are Uᵖ and Vᵖ with positive integer roots. This is supplied whenever two distinct terms carry label p. No hypothesis on the other term's exponent or on any prime divisor is needed.

**Conclusion under these assumptions**

Let η be the unique element of ⟨−1,X/Y⟩ modulo G with ηᵖ=Vᵖ/Uᵖ. Some prime q dividing G, with q≡1 mod 3p, detects exact order p of V/(ηU) already modulo q and hence modulo the full q-power in G.

**Argument**

If all primes other than p miss this ratio, the prime-to-p reduction kernels make it trivial on each such prime power. At pʰ it is 1 modulo p^(h−1). Then G divides p(V⁶−U⁶), whose absolute value is positive and strictly less than G. Order p and the original order-three ratio at a detecting prime give its congruence class.

**Why it mattered in the search**

The equality supplies actual nontrivial p-torsion when two terms are p-th powers. The detecting prime divides the cubic denominator away from all three terms. No third p-th power follows.

**What this argument left unresolved**

With three distinct labels an additional p-th root on a different term has yet to be forced. Detecting order p modulo this prime of G also gives no p-th root of the third term.

**Possible sources in related files** · [S005](../sources/s001.md#s005) [S115](../sources/s076.md#s115) [S124](../sources/s076.md#s124) [S647](../sources/s601.md#s647)

[Read the note](../../proofs/FermatCubicDenominator.md#simultaneous-roots-at-the-cubic-denominator) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/repeated-power-torsion-at-the-cubic-denominator.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FermatCubicDenominator.md](../../proofs/FermatCubicDenominator.md#simultaneous-roots-at-the-cubic-denominator) — Proves detection away from p for both summand and right-side placements. The prime 3 cannot detect order p. Different transferred labels need not have a common detecting prime by this argument.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cubic_denominator_scaled_sixth` — Checks p b⁶&lt;G for b≥2, p≥5 and bᵖ≤X+Y. Apply at the larger of U,V to exclude a discrepancy confined to the place p. The unit-group and prime-power arguments are written.

Recorded checks from the repository root

```sh
ssh len 'cd /opt/lean/physlib && /opt/lean/bin/lake env /opt/lean/bin/lean -j1 --stdin' < lean/ThreePowers.lean
```

</details>

**Uses**

- [What denominator and multiple do the two isogenies actually supply on the Fermat cubic?](cubes.md#fermat-cubic-denominator-and-lift)

**Extends**

- [Can roots modulo the cubic denominator force a new exponent on a term?](cubes.md#short-common-root-at-the-cubic-denominator)

<a name="short-common-root-at-the-cubic-denominator"></a>

### Can roots modulo the cubic denominator force a new exponent on a term?

- **Setting** · Let X+Y=H be primitive and positive, with X,Y&gt;1, and set G=X²+XY+Y². Choose a target Z among X,Y,H. Select one term Wᵢ=Uᵢ^pᵢ for each of a nonempty selection of distinct prime labels pᵢ≥5. At least one selected Wᵢ differs from Z. Unselected terms may be arbitrary. On a Beal equality the test can use all three roots when the labels are distinct primes at least five.
- **Setting** · In the units modulo G put t=X/Y and μ=⟨−1,t⟩. The three terms are units, t²+t+1=0 and H/Y=−t². Thus Z/Wᵢ belongs to μ. Raising to pᵢ is invertible on μ. Write ηᵢ for the unique element of μ with ηᵢ^pᵢ=Z/Wᵢ, put Rᵢ=ηᵢUᵢ and n=∏pᵢ.

**Conclusion under these assumptions**

Whenever a selected term differs from Z, the simultaneous congruences c^(n/pᵢ)=Rᵢ modulo G have no positive integer representative c with c^n&lt;G.

**Argument**

Use Bézout on the complementary products n/pᵢ to assemble the unique residue. A short c would satisfy cⁿ=Z. Taking sixth powers erases ηᵢ and the bounds on both positive sixth powers turn their congruence into equality over the integers.

**Why it mattered in the search**

The canonical class cannot transfer a global exponent to a different term by choosing a short representative. A different short root is equivalent to the target already having the product exponent. Fermat would require a common exponent on all three terms.

**What this argument left unresolved**

At distinct labels only one positive integer root per label is supplied. To choose a different short root one must independently prove the extra powers on Z. With a repeated power one sees torsion at a divisor of G, while the third term's exponent stays free. No primitive Beal equality is excluded. Labels 3 and 4 may be unselected.

**Possible sources in related files** · [S005](../sources/s001.md#s005) [S115](../sources/s076.md#s115) [S124](../sources/s076.md#s124) [S647](../sources/s601.md#s647)

[Catalogue entry](../../research/catalogue/part-06.md#transferring-integer-roots-at-the-cubic-denominator) · [Related note](../../proofs/FermatCubicDenominator.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/short-common-root-at-the-cubic-denominator.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FermatCubicDenominator.md](../../proofs/FermatCubicDenominator.md#the-forward-denominator) — G is coprime to XYH, and the part after its possible factor of three is coprime to 6XYH and occurs in the reduced cubic denominator. The identity for G gives the order-three ratio modulo G.
- **Written argument · claim** · [FermatCubicDenominator.md](../../proofs/FermatCubicDenominator.md#simultaneous-roots-at-the-cubic-denominator) — Proves existence and uniqueness of the oriented class for any nonempty selection and the bound cⁿ≥G+Z for every positive representative if some Wᵢ≠Z. For any different short root the ratio of the two classes has order exactly the product of the transferred labels.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cubic_denominator_no_short_root` — For p≥5 and n=mp, a sixth-root adjustment and the target congruence imply cⁿ≥G whenever Uᵖ and Z are distinct and at most X+Y. The Bézout construction furnishing those inputs for all labels is written.

Recorded checks from the repository root

```sh
ssh len 'cd /opt/lean/physlib && /opt/lean/bin/lake env /opt/lean/bin/lean -j1 --stdin' < lean/ThreePowers.lean
```

</details>

**Uses**

- [What denominator and multiple do the two isogenies actually supply on the Fermat cubic?](cubes.md#fermat-cubic-denominator-and-lift)

**See also**

- [Does a Beal power survive as the denominator of a multiple on the Fermat cubic?](cubes.md#perfect-power-denominator-on-the-fermat-cubic)
- [Do the companion-power Hilbert symbols impose a nontrivial product above an individual base prime?](witness.md#companion-reciprocity-at-each-base-prime)

<a name="nonaxis-comparison-at-two-fixed-cube-free-parts"></a>

### Can a nonaxis rational comparison pass both exact companion powers at every retained prime?

- **Setting** · For coprime positive cube-free a,b let F(x,y)=ax³+by³ and use the Bennett–Dahmen covariant at twist t=3. Genuine equalities have both companion terms powers in absolute value and their multiplicities divisible by their own labels.
- **Additional condition** · For the controls fix any squarefree a&gt;1 congruent to 1 modulo 72 with b=512a−1 squarefree. Choose arbitrary odd prime companion labels r,s≥5, possibly equal, and a prime p&gt;163 not dividing 6ab. Only the companion powers are required globally.
- **Additional condition** · To include a symplectic match at the residual place p, assume also p does not divide rs and gcd(rs,p−1)=1. Infinitely many primes satisfy this for each chosen r,s.

**Conclusion under these assumptions**

Infinitely many such pairs exist. On each, the non-CM comparison E&#95;(8,−1) has S-unit value 1 and conductor 108(ab)². There are primitive signed coordinates in each positive additive placement with both prescribed companion powers, any independently admissible valuation at each occupied coefficient prime, and with F&gt;1 locally a p-th power and the two curves' p-torsion symplectically isomorphic at every prime of 6ab. Their retained conductor is the exact reference conductor. Under the extra residual-place hypothesis the same two conditions hold at p as well. The first companion is even and F is prime to 6. One can require F to have a prime divisor of multiplicity one.

**Argument**

Use a common potential-good-reduction model with descent at each prime of 6ab. At two translate by a dyadic square root, and at three by a common Eisenstein root. Impose residues and exact power coordinates by CRT. Étale openness at p and a simple prime divisor outside all prescribed places separate local compatibility from a global congruence.

**Why it mattered in the search**

Even after excluding the unscaled axes, the forced coefficient depths, primitivity and two global powers cannot uniformly contradict every local restriction of the rational comparison in Theorem 8.4. This is an obstruction to proving finiteness by those places.

**What this argument left unresolved**

The third global p-th power would remove the simple divisor used in the controls. A bound for the target exponent, a contradiction to the global isomorphism, or a distinct arithmetic argument is still needed to prove finiteness for each a,b.

**Possible sources in related files** · [S003](../sources/s001.md#s003) [S004](../sources/s001.md#s004) [S009](../sources/s001.md#s009) [S144](../sources/s076.md#s144) [S152](../sources/s151.md#s152) [S303](../sources/s301.md#s303) [S446](../sources/s376.md#s446) [S645](../sources/s601.md#s645) [S766](../sources/s751.md#s766) [S813](../sources/s751.md#s813)

[Read the note](../../proofs/FixedCompanionCubes.md#a-nonaxis-rational-comparison) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_fixed_companion_comparison.gp) · [Source record (JSON)](../records/nonaxis-comparison-at-two-fixed-cube-free-parts.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FixedCompanionCubes.md](../../proofs/FixedCompanionCubes.md#a-nonaxis-rational-comparison) — Elementary squarefree sieve, non-CM invariant, exact local conductors, symplectic descent in common coordinates, variable-exponent construction and a simple divisor of the designated value.
- **Computation · support** · [verify_fixed_companion_comparison.gp](../../scripts/verify_fixed_companion_comparison.gp) — PARI/GP 2.15.4 checks the two powers and local conductor exponents at 2,3,5,11,17,29,397, the global reference conductor 12514802105054700, F=1 modulo 317³ and v₄₇(F)=1. The 317-adic torsion neighbourhood in the theorem is qualitative.
  - a=145, b=74239, r=5, s=7, p=317, one positive primitive control and the single reference (8,−1).
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.fixed_companion_power_parameter` — The exact companion-power identity for arbitrary admissible indices in a commutative monoid.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.fixed_companion_dyadic_model` — The algebraic change of coordinates over a cube root of two.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.fixed_companion_triadic_model` — The polynomial identity for the scaled translation at three. The residue action, conductor and infinite construction are written.

Recorded checks from the repository root

```sh
gp -fq < scripts/verify_fixed_companion_comparison.gp
lake env lean lean/ThreePowers.lean
```

</details>

**See also**

- [Do the cube-free parts of two terms suffice for finiteness?](cubes.md#finiteness-at-two-fixed-cube-free-parts)

<a name="norm-one-class-of-the-designated-power"></a>

### Is the normalized cubic factor itself a p-th power?

- **Setting** · Take a primitive positive equality of three nonunit integer powers with independently reduced exponents. Designate a term Zᵖ of prime label p&gt;3, and write a x³+b y³=Zᵖ with signed nonzero coordinates, gcd(ax,by)=1, and a|x|³ and b|y|³ genuine powers of their own labels.
- **Setting** · Let K=Q(θ), θ³=a²b, α=ax+θy and η=α³/(a²Zᵖ). The equality supplies N(α)=a²Zᵖ and N(η)=1.
- **Additional condition** · Fix the two coprime positive cube-free coefficients a,b, with (a,b) different from (1,1) so that T³−a²b is irreducible. The third cube-free part and the prime support of Z remain free. In particular 3 is allowed to divide Z.

**Proposed statement left undecided**

For each such pair a,b there is a computable P(a,b) such that for every primitive equality in the setting with p&gt;P(a,b), there exists a nonzero γ in K with η=γᵖ.

**What was tried**

Factor the actual norm in the pure cubic field. Account for all primes above 6ab, particularly those above 3 when 3 divides Z, and the finite set of primes dividing the relevant ideal class number. Determine the surviving norm-one unit classes modulo p-th powers and test them against the two original companion powers. If vanishing cannot be proved, identify an explicit residual unit condition or an obstruction at its exact scope.

**Why it mattered in the search**

This would give a rational d and β in K with α=dβᵖ. Its three conjugates would then give a relation among p-th powers in the fixed splitting field. Bounding p using the actual conjugate roots, or independently obtaining finite heights, would still be required. Even fixed-pair finiteness would leave varying pairs and isolated candidates.

**What this argument left unresolved**

An effective P(a,b) would require excluding every sufficiently large-p genuine equality with 3 dividing Z, and proving that the ordinary unit exponent is zero modulo p for all other genuine equalities above the class-number bound. The local and global controls each omit a specified Beal power condition. A common scalar, even if forced, leaves the relation among its particular conjugates to solve.

**Sources cited in the record** · [S509](../sources/s451.md#s509)

[Catalogue entry](../../research/catalogue/part-06.md#the-normalized-factor-of-a-cubic-norm) · [Related note](../../proofs/FixedCompanionCubes.md) · [Source record (JSON)](../records/norm-one-class-of-the-designated-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-06.md](../../research/catalogue/part-06.md#the-normalized-factor-of-a-cubic-norm) — The norm identity, the degree-one ideal above each divisor of Z away from 6ab, and principalization away from the localized class number give a localized unit representative. Bézout identifies the stronger global vanishing with a common rational multiplier of a p-th power.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2025/LectureNotes6.pdf#page=9>) — Theorem 6.14 identifies the residue-degree-one factor from θ≡−ax/y at a prime outside the index and discriminant.
- **Written argument · support** · [FixedCompanionCubes.md](../../proofs/FixedCompanionCubes.md#a-nonaxis-rational-comparison) — Both companion powers and all retained local comparisons can occur with the designated value having a prime divisor of multiplicity one. Those controls fail the global norm-power hypothesis here.
- **Written argument · support** · [CubicNormFactor.md](../../proofs/CubicNormFactor.md) — If 3 divides Z, valuations at the two primes over 3 rule out a p-th root. Otherwise an explicitly computed ordinary class and one norm-one unit exponent give a necessary and sufficient test. At infinitely many fixed pairs one nonzero global unit class passes the local tests of both exact companion powers, including every moving companion prime and the residual prime. Separate exact norm-power examples retain one admitted companion.

</details>

**See also**

- [Do the cube-free parts of two terms suffice for finiteness?](cubes.md#finiteness-at-two-fixed-cube-free-parts)
- [Can a nonaxis rational comparison pass both exact companion powers at every retained prime?](cubes.md#nonaxis-comparison-at-two-fixed-cube-free-parts)
- [Do the three rational ideal roots give an independent obstruction in the marked class group?](cubes.md#why-the-three-ideal-roots-do-not-distinguish-the-third-power)

<a name="target-exponent-at-a-base-divisible-by-three"></a>

### Can divisibility by three bound the target exponent?

- **Setting** · Take a primitive positive equality of three nonunit powers. Designate any term Zᵖ with prime label p&gt;3. In signed coordinates write ax³+by³=Zᵖ with gcd(ax,by)=1. The absolute values of the two companion terms are powers with independently reduced labels, each 4 or an odd prime.
- **Additional condition** · Fix only the coprime positive cube-free coefficients a,b, with (a,b) different from (1,1), and restrict to 3 dividing Z. Allow the cube-free part of the designated term, all prime supports, parities and multiplicities consistent with these conditions to vary.
- **Input** · On this branch the equality forces 3 prime to abxy and a²b congruent to 1 or −1 modulo 9. The normalized cubic factor has valuations 2p v₃(Z)−3 and its negative. [CubicNormFactor.md](../../proofs/CubicNormFactor.md#the-complete-obstruction)

**Proposed statement left undecided**

For each fixed pair a,b there is a computable P₃(a,b) such that every equality in the stated branch has p at most P₃(a,b).

**What was tried**

Compare the behavior at 3 of the classical full-rational-two-torsion Frey curve and the Frey curve of the diagonal cubic. Track weight, residual characteristic, parity at 2 and the actual levels on which the trace bound applies. Test whether the equality bounds the degree of one classical trace. If the companion primes prevent a fixed-pair bound, seek a bound depending explicitly on the primes retained there and identify its arithmetic consequence.

**Why it mattered in the search**

Each fixed p gives finitely many primitive solutions to the signed equation of signature (3,3,p) at fixed coefficients. A positive result gives finite heights where the normalized cubic factor provably has no root. It leaves the candidates at these finite heights, the case 3 prime to Z, the two-unit pair and the problem of varying a,b.

**What this argument left unresolved**

A uniform P₃(a,b) still requires controlling the classical trace degree as companion primes away from p with multiplicities indivisible by p grow, or another exponent bound. If these other retained primes stay bounded and p grows, it must itself divide a companion to multiplicity indivisible by p and pass a fixed-curve trace test at p. Density zero gives no upper cutoff on the primes passing that test.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S003](../sources/s001.md#s003) [S004](../sources/s001.md#s004) [S005](../sources/s001.md#s005) [S009](../sources/s001.md#s009) [S115](../sources/s076.md#s115) [S128](../sources/s076.md#s128) [S144](../sources/s076.md#s144) [S147](../sources/s076.md#s147) [S152](../sources/s151.md#s152) [S165](../sources/s151.md#s165) [S166](../sources/s151.md#s166) [S178](../sources/s151.md#s178) [S184](../sources/s151.md#s184) [S198](../sources/s151.md#s198) [S201](../sources/s151.md#s201) [S216](../sources/s151.md#s216) [S272](../sources/s226.md#s272) [S291](../sources/s226.md#s291) [S303](../sources/s301.md#s303) [S307](../sources/s301.md#s307) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S446](../sources/s376.md#s446) [S447](../sources/s376.md#s447) [S456](../sources/s451.md#s456) [S484](../sources/s451.md#s484) [S485](../sources/s451.md#s485) [S487](../sources/s451.md#s487) [S508](../sources/s451.md#s508) [S509](../sources/s451.md#s509) [S538](../sources/s526.md#s538) [S580](../sources/s526.md#s580) [S588](../sources/s526.md#s588) [S592](../sources/s526.md#s592) [S595](../sources/s526.md#s595) [S598](../sources/s526.md#s598) [S615](../sources/s601.md#s615) [S634](../sources/s601.md#s634) [S645](../sources/s601.md#s645) [S647](../sources/s601.md#s647) [S651](../sources/s601.md#s651) [S661](../sources/s601.md#s661) [S686](../sources/s676.md#s686) [S695](../sources/s676.md#s695) [S715](../sources/s676.md#s715) [S734](../sources/s676.md#s734) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S773](../sources/s751.md#s773) [S798](../sources/s751.md#s798) [S813](../sources/s751.md#s813) [S832](../sources/s826.md#s832) [S838](../sources/s826.md#s838)

[Catalogue entry](../../research/catalogue/part-06.md#the-target-exponent-when-three-divides-the-base) · [Related note](../../proofs/FixedCompanionCubes.md) · [Source record (JSON)](../records/target-exponent-at-a-base-divisible-by-three.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FixedCompanionCubes.md](../../proofs/FixedCompanionCubes.md#the-actual-comparison) — The cubic Frey model gives j=6912ab(xy)³/Z²ᵖ. Its large-p comparison levels are supported at the fixed primes dividing 6ab. On 3 dividing Z, the small-prime calculation retains order-p inertia and excludes integral-j comparisons.
- **Written argument · support** · [ModularDegree.md](../../proofs/ModularDegree.md#what-one-lowered-eigenform-detects) — For a classical weight-two comparison omitting a multiplicative prime 3, the norm of 4 plus or minus its trace bounds p in terms of the degree of that trace. The exact minimal level and application there are given for an even p-th power.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md#from-the-exponent-bound-to-finiteness) — With fixed a,b and fixed p&gt;3 the hyperbolic generalized Fermat equation has only finitely many primitive triples, including signed placements.
- **Written argument · support** · [CubicTargetAtThree.md](../../proofs/CubicTargetAtThree.md#what-must-grow) — The exact classical level bounds p with the square-free product of retained companion primes. If only p can grow there, good reduction at p of the cubic comparison restricts it to a computable density-zero set. The discrepancy in projective inertia at 3 precludes identifying the two residual systems even after scalar twists.

</details>

**Uses**

- [What exactly obstructs a p-th root of the primitive cubic norm-one factor?](cubes.md#ideal-and-unit-criterion-for-the-cubic-factor)

**See also**

- [Is the normalized cubic factor itself a p-th power?](cubes.md#norm-one-class-of-the-designated-power)
- [Do the cube-free parts of two terms suffice for finiteness?](cubes.md#finiteness-at-two-fixed-cube-free-parts)
- [Can a minimal-level target have bounded trace degree as the even exponent grows?](modular.md#finiteness-when-one-lowered-form-has-bounded-trace-degree)
- [Can a nonaxis rational comparison pass both exact companion powers at every retained prime?](cubes.md#nonaxis-comparison-at-two-fixed-cube-free-parts)

<a name="two-frey-curves-at-primes-of-the-cubic-target"></a>

### Can the two Frey curves rule out a global match at large target exponents?

- **Setting** · Start with a positive primitive equality of three nonunit powers with independently reduced labels (4 or an odd prime). Choose a term Zᵖ of prime exponent when present. Write the signed companions A=ax³ and B=by³ so that A+B=Zᵖ with Z&gt;1, gcd(ax,by)=1, and retain their actual independent power labels. At least one prime divides Z; its size, residue class and multiplicity need no restriction.
- **Additional condition** · Fix the positive coprime cube-free parts a,b with (a,b)≠(1,1). At sufficiently large p consider a rational Bennett–Dahmen comparison J&#95;&#42; for the cubic covariant, without complex multiplication, with integral j at 2 and 3. The particular reference E&#95;(8,−1) requires additional coefficient hypotheses. Ordinary and symplectic or antisymplectic residual matches must be distinguished where relevant.
- **Input** · Beyond an effective pair-dependent cutoff, a genuine target gives a global p-torsion comparison with some rational specialization of the allowed conductor. The possible comparison is not uniquely specified. For p&gt;163, 2 or 3 dividing Z is incompatible with a reference of integral j at that place. [FixedCompanionCubes.md](../../proofs/FixedCompanionCubes.md#unit-coefficients-and-the-finiteness-gap)
- **Input** · For a fixed family of pairs with b=512a−1 the non-CM reference E&#95;(8,−1) survives the earlier retained-prime local tests with two genuine companion powers. The constructed sums have a prime of multiplicity one. A genuine pth power has no such prime. [FixedCompanionCubes.md](../../proofs/FixedCompanionCubes.md#a-nonaxis-rational-comparison)

**Proposed statement left undecided**

For every fixed pair and every fixed rational reference in the stated class, there is a computable P(a,b,J&#95;&#42;) such that no equality in the setting with prime p&gt;P(a,b,J&#95;&#42;) has J&#91;p&#93; isomorphic to J&#95;&#42;&#91;p&#93; as global Galois representations.

**What was tried**

Use both Frey curves of the same equality in characteristic p. At every actual prime q dividing Z compare their multiplicative splitting characters, their Tate parameter classes and what each allowed global comparison requires. Distinguish q=p, ordinary trace constraints and extension information. Test E&#95;(8,−1) as a concrete reference and track which additional consequences use the two true companion powers. If the relations are compatible, identify the surviving global condition.

**Why it mattered in the search**

A bound removes that reference at all larger target exponents while the third cube-free part, both original companion labels and every base prime may vary. A bound for one curve leaves the other rational alternatives; handling all alternatives at fixed coefficients would still leave their possible finite heights and the freely varying coefficient pairs.

**What this argument left unresolved**

Above the effective pair cutoff, a match with the proposed integral-j reference requires gcd(Z,6abp)=1. Every prime of that same Z must satisfy the point-order, signed Frobenius and pairing conditions for that reference. No actual divisor failing those conditions, or incompatibility across all divisors for a genuine target power, has been forced. Local controls do not decide whether the full global match occurs. Other reference types and varying coefficients remain.

**Sources cited in the record** · [S009](../sources/s001.md#s009)

[Catalogue entry](../../research/catalogue/part-06.md#two-frey-curves-at-the-primes-of-the-cubic-target) · [Related note](../../proofs/FixedCompanionCubes.md) · [Computation (supporting steps)](../../scripts/verify_two_frey_target_primes.py) · [Source record (JSON)](../records/two-frey-curves-at-primes-of-the-cubic-target.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Reference** · [annals.math.princeton.edu](<https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n1-p04-p.pdf#page=27>) — Theorem 8.4 gives the large-exponent alternatives for an irreducible binary cubic with its permitted twists. It does not assert that one prescribed reference occurs.
- **Written argument · support** · [FixedCompanionCubes.md](../../proofs/FixedCompanionCubes.md#the-actual-comparison) — Gives the cubic covariant, its discriminant, its reduction at divisors of a genuine target power and the modular comparison at the lowered level.
- **Written argument · support** · [JointFreyComparisons.md](../../proofs/JointFreyComparisons.md#the-two-lowered-levels) — Gives the classical Frey model, its signed normalization and local multiplicative data. Its two-newform result has separate hypotheses.
- **Written argument · support** · [FixedCompanionCubes.md](../../proofs/FixedCompanionCubes.md#a-nonaxis-rational-comparison) — For infinitely many coefficient pairs, E&#95;(8,−1) passes all retained-prime tests for two genuine powers, and also a residual-prime test under extra hypotheses. These examples leave the third global power unsatisfied.
- **Written argument · support** · [TwoFreyTargetPrimes.md](../../proofs/TwoFreyTargetPrimes.md#two-torsion-on-every-permitted-reference) — At every q≥5 dividing Z the same binary cubic supplies a rational root of the reference 2-division polynomial over Q&#95;q. At q=p≥7 a generic constant p-quotient on the good twist forces its finite-field order to be both even and divisible by p, contradicting Hasse. At fixed coefficients this excludes every permitted comparison when p divides Z above (41).
- **Written argument · support** · [TwoFreyTargetPrimes.md](../../proofs/TwoFreyTargetPrimes.md#the-two-tate-parameters) — Computes the exact splitting square classes A and 3abA and full Tate classes &#91;(16A)⁻²&#93; and &#91;(16A)⁻²3⁻³&#93; at every q dividing Z. Gives the signed unipotent entries, pairing condition, and reference point-order divisibility at q≠p, including scalar Frobenius.
- **Written argument · support** · [TwoFreyTargetPrimes.md](../../proofs/TwoFreyTargetPrimes.md#what-both-original-companion-powers-supply) — For each permissible pair of companion labels and every fixed reference, any finite set from an infinite set of split primes admits the two exact global companion powers, local target powers of valuation p and simultaneous trivial residual actions there. A separate prime of valuation one in the sum rules out a third global power in the controls. The classical comparison can have a moving level and nonrational coefficients.
- **Computation · support** · [verify_two_frey_target_primes.py](../../scripts/verify_two_frey_target_primes.py) — Exact replay of the invariant, splitting, inverse-j, root, pairing and Hasse identities. Finite-flat, level-lowering and local compatibility arguments are written.
  - Symbolic signed models in characteristic zero, generic cubic root resultant, arbitrary upper triangular intertwiner, and p=k+7 with k≥0.

Recorded checks from the repository root

```sh
uv run --with sympy python -B scripts/verify_two_frey_target_primes.py
```

</details>

**Extends**

- [Can a nonaxis rational comparison pass both exact companion powers at every retained prime?](cubes.md#nonaxis-comparison-at-two-fixed-cube-free-parts)

**See also**

- [Do the cube-free parts of two terms suffice for finiteness?](cubes.md#finiteness-at-two-fixed-cube-free-parts)
- [Can two cube-free parts bound the exponent of a target coprime to three?](cubes.md#target-exponent-with-a-cubic-unit-factor)

<a name="even-cube-free-products-with-only-constant-assignments"></a>

### Which even cube-free products force all coefficient primes onto one term and exclude a primitive equality?

- **Setting** · Write XYH=nt³ for any positive primitive equality X+Y=H in three nonunit powers of independently reduced label 4 or an odd prime. Each prime q of the cube-free integer n belongs to exactly one term, recorded by f(q) in F₃.
- **Additional condition** · For the exclusion take n even with matrix nullity one. The matrix uses the weights v&#95;q(n), the nontrivial cubic character at each q≡1 modulo 3 in n, and the cubic character modulo 9 if 3 divides n. All other prime support, coordinate multiplicities and the rank are unrestricted.
- **Input** · The signed primitive two-cube equation has no nontrivial solutions for label 4 or prime labels through 13. For prime label at least 17 its target is odd, divisible by three, and the even cube has valuation three. [samirsiksek.github.io](<https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=4>)

**Conclusion under these assumptions**

The coefficient assignment is in the kernel. Consequently every equality with even n requires nullity at least two. In particular one can return K(n)=0 on the stated nullity-one inputs. They include n=2^α 3^β ∏q&#95;j^γ with any number of recursively chosen q&#95;j≡1 modulo 9, at which 2 is a noncube and 3 and each other q&#95;i are cubes, for α,γ in {1,2} and β in {0,1,2}.

**Argument**

Apply a cubic character to the two unit terms in the signed sum at each row prime. At 3 the occupied term is a true power divisible by nine. Signed companion weights give a linear row over F₃. A constant assignment gives two genuine cubes with the entire coefficient n on the designated power. Chen–Siksek excludes an even target. To extend the family, Chebotarev separates the cube root of 2 from the splitting field for the existing odd primes and their cube roots by ramification at 2.

**Why it mattered in the search**

This excludes all primitive Beal equalities on a computable class of cube-free products, including throughout unbounded support. No least-height or rank hypothesis is needed.

**What this argument left unresolved**

A nonconstant kernel vector need not come from any integer terms. Odd n with only constant assignments still allow the odd two-cube target, subject to its independently proved restrictions. The general effective bound is open.

**Sources cited in the record** · [S645](../sources/s601.md#s645) [S679](../sources/s676.md#s679)

[Read the note](../../proofs/FixedCubeHeight.md#the-coefficient-assignment-as-a-linear-equation) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_cube_product_partition.py) · [Source record (JSON)](../records/even-cube-free-products-with-only-constant-assignments.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FixedCubeHeight.md](../../proofs/FixedCubeHeight.md#the-coefficient-assignment-as-a-linear-equation) — All signed placements, all independent labels and coefficient weights. Proves necessity and the even-input exclusion from the signed two-cube parity theorem.
- **Written argument · claim** · [FixedCubeHeight.md](../../proofs/FixedCubeHeight.md#an-unbounded-family-of-excluded-inputs) — Constructs the excluded inputs for every number of factors by successive finite splitting conditions and Eisenstein at 2.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cube_partition_signed_row` — The signed row equals the difference of the two companion weights.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cube_partition_one_weight` — A row with a single nonzero off-diagonal weight forces equal assignments at its two prime indices.
- **Computation · support** · [verify_cube_product_partition.py](../../scripts/verify_cube_product_partition.py) — At n=42 the rows mod 9 and mod 7 are (1,1,1) and (1,2,0), of rank two. At n=98 the mod-7 row is (1,2), of rank one. Both have nullity one. The primitive control 5³−3³=98 has two cubes and a third term that fails the proper-power requirement.
  - Two arithmetic replays on 42 and 98, including both valuation weights and both row types.
- **Reference** · [samirsiksek.github.io](<https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=4>) — Chen–Siksek, Theorem 2 and Proposition 2.1(i)–(iii), for signed nontrivial primitive solutions.
- **Reference** · [websites.math.leidenuniv.nl](<https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf#page=3>) — Chebotarev guarantees infinitely many unramified primes realizing the specified nonidentity Frobenius conjugacy class.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
python3 -B scripts/verify_cube_product_partition.py 42 && python3 -B scripts/verify_cube_product_partition.py 98
```

</details>

**Extends**

- [Can the height be bounded effectively from the cube-free part of the product?](cubes.md#effective-height-at-fixed-cube-free-product)

**See also**

- [Does every counterexample have a prime at least five left after removing cubes?](cubes.md#prime-beyond-three-in-the-cube-free-product)

<a name="simultaneous-denominator-growth-with-two-genuine-cubes"></a>

### Can all three marked denominators acquire arbitrarily many new primes with two global cubes and unchanged finite valuation data?

- **Setting** · Fix cube-free n&gt;2 and a nonboundary rational point Q₀ of x³+y³=nw³. Take any finite set S of rational primes and an integer m≥1. Orient the primitive coordinates with w positive.
- **Input** · The Fermat cubic for n&gt;2 cube-free has trivial rational torsion. In the two-cube placement, the marked chart is the dual isogeny image with abscissa −xy/w². Its two rational 3-torsion translates give the other charts. [FermatCubicDenominator.md](../../proofs/FermatCubicDenominator.md#the-rational-lift-and-its-index)

**Conclusion under these assumptions**

There is a primitive signed point &#91;x:y:w&#93; in the same real sign placement as Q₀ for which all three marked denominator valuations agree with those of Q₀ at every prime in S, and each denominator root |x|, |y|, |w| has at least m distinct prime divisors outside S. The odd and even parts and the ambient Mordell–Weil rank are unrestricted.

**Argument**

Use multiples of the same Fermat-cubic seed and the three points kP₀+iT on J&#95;n. Finite-index open local subgroups preserve the valuations along a common arithmetic progression. Real recurrence preserves the signs. Siegel's S-integral theorem makes only finitely many indices exceptional in each chart. Refine the common progression successively to retain one new prime in each chart.

**Why it mattered in the search**

Even where the actual dual isogeny lift exists, the two global cubes and any prescribed finite denominator tests that the seed passes cannot supply a bound on a coordinate or the single-prime denominator hypothesis in the effective theorem.

**What this argument left unresolved**

The controls are two-power equalities. Prescribing the extra global power on nw³ imposes conditions at all its prime factors and is the missing step in the unresolved two-cube branch.

**Sources cited in the record** · [S647](../sources/s601.md#s647) [S766](../sources/s751.md#s766)

[Read the note](../../proofs/FixedCubeHeight.md#what-finite-denominator-data-can-preserve) · [Source record (JSON)](../records/simultaneous-denominator-growth-with-two-genuine-cubes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FixedCubeHeight.md](../../proofs/FixedCubeHeight.md#what-finite-denominator-data-can-preserve) — Proves simultaneous preservation and growth in all three charts, for any finite set of places and every nonboundary rational two-cube seed. No third global power is stipulated.
- **Reference** · [math.ens.psl.eu](<https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=291>) — Silverman IX, Corollary 3.2.1 gives finiteness of points with S-integral abscissa on the fixed Weierstrass model.
- **Reference** · [sites.math.duke.edu](<https://sites.math.duke.edu/~dasgupta/papers/clay.pdf#page=1>) — Dasgupta–Voight §1.1 gives the torsion exceptions 1 and 2 for the Fermat cubic.
- **Written argument · support** · [FermatCubicDenominator.md](../../proofs/FermatCubicDenominator.md#the-rational-lift-and-its-index) — Identifies the dual isogeny image on a signed two-cube triple, up to sign, and its rational lift.

</details>

**Uses**

- [Does a Beal power survive as the denominator of a multiple on the Fermat cubic?](cubes.md#perfect-power-denominator-on-the-fermat-cubic)

**See also**

- [Can the height be bounded effectively from the cube-free part of the product?](cubes.md#effective-height-at-fixed-cube-free-product)

<a name="a-nonzero-cubic-two-descent-class-at-large-exponents"></a>

### How often can the marked point have a rational half for a fixed pair of outside primes?

- **Setting** · Fix distinct odd primes d,e≥5. Let a^d+c^e=B^p be primitive and signed, with ac nonzero, even B&gt;1 and odd prime p.
- **Input** · For d,e≥7, every fixed prime eventually divides the even base as p grows. [OutsidePowerPrimes.md](../../proofs/OutsidePowerPrimes.md#arbitrary-multiplicities-in-the-even-base)

**Conclusion under these assumptions**

Only finitely many of these equalities admit a rational half over all p. For d,e≥7 and p sufficiently large the associated descent gives a nontrivial everywhere-unramified quadratic extension of the cubic field.

**Argument**

Use inverse doubling and two fixed odd powers to obtain fixed-signature finiteness, then combine the nonzero descent class with the splitting calculation.

**Why it mattered in the search**

The full unramified class, and hence even class number in this range, is forced by an equality with unbounded even exponent.

**What this argument left unresolved**

The cubic field varies with the bases. Even class number alone does not exclude it.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S043](../sources/s001.md#s043) [S103](../sources/s076.md#s103) [S115](../sources/s076.md#s115) [S126](../sources/s076.md#s126) [S146](../sources/s076.md#s146) [S211](../sources/s151.md#s211) [S246](../sources/s226.md#s246) [S249](../sources/s226.md#s249) [S282](../sources/s226.md#s282) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S468](../sources/s451.md#s468) [S484](../sources/s451.md#s484) [S489](../sources/s451.md#s489) [S579](../sources/s526.md#s579) [S580](../sources/s526.md#s580) [S605](../sources/s601.md#s605) [S621](../sources/s601.md#s621) [S647](../sources/s601.md#s647) [S653](../sources/s601.md#s653) [S676](../sources/s676.md#s676) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S733](../sources/s676.md#s733) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S771](../sources/s751.md#s771) [S798](../sources/s751.md#s798) [S830](../sources/s826.md#s830)

[Catalogue entry](../../research/catalogue/part-08.md#a-nonzero-cubic-two-descent-class-at-large-exponents) · [Related note](../../proofs/PrimitiveCubicPoint.md) · [Source record (JSON)](../records/a-nonzero-cubic-two-descent-class-at-large-exponents.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#finitely-many-halves-and-splitting-at-prescribed-primes) — Only finitely many of these equalities admit a rational half over all p. For d,e≥7 and p sufficiently large the associated descent gives a nontrivial everywhere-unramified quadratic extension of the cubic field.

</details>

<a name="fourth-powers-and-repeated-exponents-rule-out-rational-halves"></a>

### Which exponent labels preclude a rational half of the marked cubic point?

- **Setting** · Use a primitive three-power equality.
- **Additional condition** · For the fourth-power conclusion assume least height. For the repeated-label conclusion assume some prime p≥5 occurs at least twice.

**Conclusion under these assumptions**

A least-height counterexample containing any fourth power has no rational half. A repeated prime exponent at least five excludes a half at every height.

**Argument**

Express a half by a common gap between pairs of signed entries. Factor the geometric sums and combine the gap with the even-term descent tests.

**Why it mattered in the search**

These conditions remove the rational-half branch regardless of the odd prime factors in the bases.

**What this argument left unresolved**

The no-half branch still needs a contradiction. Unrestricted distinct odd exponents need additional input.

**Possible sources in related files** · [S115](../sources/s076.md#s115) [S126](../sources/s076.md#s126) [S211](../sources/s151.md#s211) [S246](../sources/s226.md#s246) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S468](../sources/s451.md#s468) [S484](../sources/s451.md#s484) [S489](../sources/s451.md#s489) [S579](../sources/s526.md#s579) [S580](../sources/s526.md#s580) [S605](../sources/s601.md#s605) [S621](../sources/s601.md#s621) [S647](../sources/s601.md#s647) [S653](../sources/s601.md#s653) [S676](../sources/s676.md#s676) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770)

[Catalogue entry](../../research/catalogue/part-08.md#fourth-powers-and-repeated-exponents-rule-out-rational-halves) · [Related note](../../proofs/PrimitiveCubicPoint.md) · [Source record (JSON)](../records/fourth-powers-and-repeated-exponents-rule-out-rational-halves.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#the-shared-gap-for-an-even-power-of-prime-exponent) — A least-height counterexample containing any fourth power has no rational half. A repeated prime exponent at least five excludes a half at every height.

</details>

<a name="indivisible-cubic-point-from-two-squarefree-bases"></a>

### Does the cubic point have to be primitive when two bases are squarefree?

- **Setting** · In a primitive three-power equality write the product as n t³ with n cube-free.
- **Additional condition** · Two bases exceed one, are squarefree and have exponents prime to three.

**Conclusion under these assumptions**

The marked point on y²=x³+16n² is indivisible modulo torsion. At rank one there is at most one unordered triple of power values in this family for each n.

**Argument**

Compare divisibility of the marked point with its height and the primitive integral triple, then use the structure of the rank-one group.

**Why it mattered in the search**

The rank-one branch imposes a uniqueness condition for each cube class.

**What this argument left unresolved**

The cube class varies, and the restriction alone allows one triple in each such class.

**Possible sources in related files** · [S115](../sources/s076.md#s115) [S126](../sources/s076.md#s126) [S211](../sources/s151.md#s211) [S246](../sources/s226.md#s246) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S468](../sources/s451.md#s468) [S484](../sources/s451.md#s484) [S489](../sources/s451.md#s489) [S579](../sources/s526.md#s579) [S580](../sources/s526.md#s580) [S605](../sources/s601.md#s605) [S621](../sources/s601.md#s621) [S647](../sources/s601.md#s647) [S653](../sources/s601.md#s653) [S676](../sources/s676.md#s676) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770)

[Catalogue entry](../../research/catalogue/part-11.md#cubic-descent) · [Related note](../../proofs/PrimitiveCubicPoint.md) · [Source record (JSON)](../records/indivisible-cubic-point-from-two-squarefree-bases.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md) — The marked point on y²=x³+16n² is indivisible modulo torsion. At rank one there is at most one unordered triple of power values in this family for each n.

</details>

<a name="ramification-at-the-proposed-third-exponent"></a>

### Which odd primes detect failure of an isolated term to be a pth power through Kummer inertia?

- **Setting** · Write W as the absolute difference of A^r and a signed power D₀ of the third base.
- **Additional condition** · At the tested prime ℓ require ℓ dividing W and ℓ prime to rp.

**Conclusion under these assumptions**

After adjoining the pth roots of all conjugate factors, inertia above ℓ has order p/gcd(p,v&#95;ℓ(W)). It is trivial when W is an actual pth power.

**Argument**

Factor the signed binomial over the field containing its roots and roots of unity, and apply the local Kummer valuation formula to its unique nonunit factor.

**Why it mattered in the search**

The proposed third power removes ramification at all these primes irrespective of the rest of its support.

**What this argument left unresolved**

Ramification at the exceptional primes and global nontriviality of the factor classes remain to be controlled.

**Possible sources in related files** · [S115](../sources/s076.md#s115) [S126](../sources/s076.md#s126) [S211](../sources/s151.md#s211) [S246](../sources/s226.md#s246) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S468](../sources/s451.md#s468) [S484](../sources/s451.md#s484) [S489](../sources/s451.md#s489) [S579](../sources/s526.md#s579) [S580](../sources/s526.md#s580) [S605](../sources/s601.md#s605) [S621](../sources/s601.md#s621) [S647](../sources/s601.md#s647) [S653](../sources/s601.md#s653) [S676](../sources/s676.md#s676) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770)

[Catalogue entry](../../research/catalogue/part-07.md#ramification-at-the-proposed-third-exponent) · [Related note](../../proofs/PrimitiveCubicPoint.md) · [Source record (JSON)](../records/ramification-at-the-proposed-third-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#tripling-and-the-ordinary-class-group) — After adjoining the pth roots of all conjugate factors, inertia above ℓ has order p/gcd(p,v&#95;ℓ(W)). It is trivial when W is an actual pth power.

</details>

<a name="the-marked-conductor-and-an-infinite-family-of-excluded-cube-classes"></a>

### Which cube-free products are incompatible with an even term of 2-adic valuation three?

- **Setting** · Take a primitive positive sum X+Y=H and write XYH=n t³ with n cube-free.
- **Additional condition** · Require v₂(XYH)=3 and n the cube-free part of ((k³+1)/2)² for k≡29 modulo 36.

**Conclusion under these assumptions**

No primitive sum has these data, and infinitely many distinct n arise. The marked quadratic extension also has an explicit conductor at 2 and 3 in the full-image case.

**Argument**

Use the local conductor calculation and a unit obstruction in the associated field to exclude the specified cube classes.

**Why it mattered in the search**

For Beal this excludes the stated even-cube configurations with arbitrary odd exponents on the other terms.

**What this argument left unresolved**

Other cube classes and larger dyadic valuations can satisfy the available conditions.

**Possible sources in related files** · [S115](../sources/s076.md#s115) [S126](../sources/s076.md#s126) [S211](../sources/s151.md#s211) [S246](../sources/s226.md#s246) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S468](../sources/s451.md#s468) [S484](../sources/s451.md#s484) [S489](../sources/s451.md#s489) [S579](../sources/s526.md#s579) [S580](../sources/s526.md#s580) [S605](../sources/s601.md#s605) [S621](../sources/s601.md#s621) [S647](../sources/s601.md#s647) [S653](../sources/s601.md#s653) [S676](../sources/s676.md#s676) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770)

[Catalogue entry](../../research/catalogue/part-07.md#the-marked-conductor-and-an-infinite-family-of-excluded-cube-classes) · [Related note](../../proofs/PrimitiveCubicPoint.md) · [Source record (JSON)](../records/the-marked-conductor-and-an-infinite-family-of-excluded-cube-classes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#exact-conductor-and-the-frey-quartic) — No primitive sum has these data, and infinitely many distinct n arise. The marked quadratic extension also has an explicit conductor at 2 and 3 in the full-image case.

</details>

<a name="what-a-finite-list-of-splitting-primes-can-detect"></a>

### Would a finite list of splitting primes suffice to detect every nonzero cubic descent class?

- **Setting** · Fix distinct primes d,e≥7 for the two odd terms and let the even prime exponent p vary.
- **Additional condition** · Use actual primitive equalities in the fixed-pair equivalence.

**Conclusion under these assumptions**

A finite list of odd rational primes detecting every nonzero cubic two-descent class exists exactly when that outside pair has finitely many primitive equalities across all p.

**Argument**

Combine large-p splitting with fixed-signature finiteness and Chebotarev. Two-power controls pass arbitrary finite lists to prescribed depth.

**Why it mattered in the search**

A detector uniform in p would already yield the sought fixed-pair finiteness result.

**What this argument left unresolved**

No such list follows from the local splitting tests. A base globally failing to be a power can still pass them.

**Possible sources in related files** · [S115](../sources/s076.md#s115) [S126](../sources/s076.md#s126) [S211](../sources/s151.md#s211) [S246](../sources/s226.md#s246) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S468](../sources/s451.md#s468) [S484](../sources/s451.md#s484) [S489](../sources/s451.md#s489) [S579](../sources/s526.md#s579) [S580](../sources/s526.md#s580) [S605](../sources/s601.md#s605) [S621](../sources/s601.md#s621) [S647](../sources/s601.md#s647) [S653](../sources/s601.md#s653) [S676](../sources/s676.md#s676) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770)

[Catalogue entry](../../research/catalogue/part-08.md#what-a-finite-list-of-splitting-primes-can-detect) · [Related note](../../proofs/PrimitiveCubicPoint.md) · [Source record (JSON)](../records/what-a-finite-list-of-splitting-primes-can-detect.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#finitely-many-halves-and-splitting-at-prescribed-primes) — A finite list of odd rational primes detecting every nonzero cubic two-descent class exists exactly when that outside pair has finitely many primitive equalities across all p.

</details>

<a name="what-rational-halving-forces-at-least-height"></a>

### What does a rational half of the marked point force in a least-height counterexample?

- **Setting** · Take a primitive positive equality with independently reduced labels and its marked cubic point.
- **Additional condition** · For the exclusions by descent take a least-height counterexample and assume its even term is a cube, a fourth power or a power of two.

**Conclusion under these assumptions**

A rational half forces 480 to divide the product of the terms at any height. In the stated least-height cases it is impossible.

**Argument**

Invert Cohn doubling, recover the two odd powers in a smaller primitive sum and analyze the even coordinate and its local factors.

**Why it mattered in the search**

This both imposes a global divisibility and removes a branch for those even terms.

**What this argument left unresolved**

For a general even B^p the smaller sum can lose the power on its even coordinate.

**Possible sources in related files** · [S115](../sources/s076.md#s115) [S126](../sources/s076.md#s126) [S211](../sources/s151.md#s211) [S246](../sources/s226.md#s246) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S468](../sources/s451.md#s468) [S484](../sources/s451.md#s484) [S489](../sources/s451.md#s489) [S579](../sources/s526.md#s579) [S580](../sources/s526.md#s580) [S605](../sources/s601.md#s605) [S621](../sources/s601.md#s621) [S647](../sources/s601.md#s647) [S653](../sources/s601.md#s653) [S676](../sources/s676.md#s676) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770)

[Catalogue entry](../../research/catalogue/part-08.md#what-rational-halving-forces-at-least-height) · [Related note](../../proofs/PrimitiveCubicPoint.md) · [Source record (JSON)](../records/what-rational-halving-forces-at-least-height.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#rational-halving-at-least-height) — A rational half forces 480 to divide the product of the terms at any height. In the stated least-height cases it is impossible.

</details>

<a name="why-the-three-ideal-roots-do-not-distinguish-the-third-power"></a>

### Do the three rational ideal roots give an independent obstruction in the marked class group?

- **Setting** · Use a primitive positive sum with XYH=n t³, n cube-free.
- **Additional condition** · Assume 48 divides XYH and that the Frey curve has full mod-3 image.

**Conclusion under these assumptions**

The rational ideal roots from exact powers are principal, and the three marked ideals from the signed differences yield the same class under the existing relations.

**Argument**

Track the marked class under tripling and identify the extended ideals in the cubic and quadratic fields.

**Why it mattered in the search**

This explains why inserting the three rational roots into this class-group calculation fails to distinguish a third perfect power.

**What this argument left unresolved**

The known two-power controls can retain the same character. Another global class tied to the third power would be needed.

**Possible sources in related files** · [S115](../sources/s076.md#s115) [S126](../sources/s076.md#s126) [S211](../sources/s151.md#s211) [S246](../sources/s226.md#s246) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S468](../sources/s451.md#s468) [S484](../sources/s451.md#s484) [S489](../sources/s451.md#s489) [S579](../sources/s526.md#s579) [S580](../sources/s526.md#s580) [S605](../sources/s601.md#s605) [S621](../sources/s601.md#s621) [S647](../sources/s601.md#s647) [S653](../sources/s601.md#s653) [S676](../sources/s676.md#s676) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S762](../sources/s751.md#s762) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770)

[Catalogue entry](../../research/catalogue/part-07.md#why-the-three-ideal-roots-do-not-distinguish-the-third-power) · [Related note](../../proofs/PrimitiveCubicPoint.md) · [Source record (JSON)](../records/why-the-three-ideal-roots-do-not-distinguish-the-third-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PrimitiveCubicPoint.md](../../proofs/PrimitiveCubicPoint.md#tripling-and-the-ordinary-class-group) — The rational ideal roots from exact powers are principal, and the three marked ideals from the signed differences yield the same class under the existing relations.

</details>

<a name="primitive-denominator-primes-at-the-largest-index-prime-power"></a>

### Can a new denominator prime bound the index of a three-power point?

- **Setting** · A hypothetical primitive positive equality X+Y=H in nonunit powers gives XYH=nt³ with n cube-free. Each term is cᵢuᵢ³ in absolute value, with pairwise coprime positive cube-free cᵢ of product n. The three labels eᵢ are independently 4 or odd primes. An actual power has multiplicity divisible by eᵢ at every prime. At q outside 6n and eᵢ≠3 this requires eᵢ to divide v&#95;q(uᵢ).
- **Additional condition** · Fix n and a rational direction on Jₙ given by a point G primitive in the free Mordell–Weil group. Consider every nonboundary point &#91;k&#93;G+jT with k&gt;1, T=(0,0) of order three, whose primitive additive triple has nonunit absolute terms and at least two cᵢ&gt;1. Allow every sign placement and label tuple that passes all original multiplicity conditions at primes dividing 6n. The nonconstant descent class implies 3 does not divide k. Rank one is only needed to turn a bound for one direction into an enumeration for this n.
- **Input** · The three marked translates of the point give the three term coordinates. On the integral model Jₙ: v(v+n)=ξ³, the positive square root of each reduced abscissa denominator is the corresponding uᵢ in absolute value. [FixedCubeHeight.md](../../proofs/FixedCubeHeight.md#exact-denominators-and-the-effective-step-still-needed)
- **Input** · Every rationally represented nonconstant assignment admits simultaneous label-compatible multiplicities at the primes of n away from 3. At 3 the full rational partition can have a fixed depth. [CubePartitionDepths.md](../../proofs/CubePartitionDepths.md#choosing-the-same-index-at-every-prime)

**Proposed statement left undecided**

Is there an effective M(n,G) such that for every candidate and label tuple above, when the largest exact prime power m=ℓ^{v&#95;ℓ(k)} dividing k exceeds M(n,G), at least one term with eᵢ≠3 has a prime q outside 6n, with q not dividing k, first dividing B&#95;s(Qᵢ) at s=m and with eᵢ not dividing v&#95;q(B&#95;m(Qᵢ))? Here B&#95;s(Q) is the positive square root of the reduced abscissa denominator of &#91;s&#93;Q on Jₙ, and the translates Qᵢ of G are chosen so that &#91;k&#93;Qᵢ gives term i.

**What was tried**

Compute the old part of B&#95;m/B&#95;{m/ℓ} at every prime and follow all first depths to k. Compare the three good primitive parts with the single good primitive part on the quotient by rational 3-torsion. Test the freedom of their first valuations under local lifting and rational reindexing, then check the hypotheses and conclusions of the effective divisor and perfect-power results.

**Why it mattered in the search**

If the first multiplicity persists to k, this witness excludes the candidate. A computable bound on m bounds k by divisibility into lcm(1,…,⌊M⌋). With a certified rank-one generator this gives a finite list to test for all three original exponents on every nonconstant assignment at n. Index one is directly checkable. The fixed-product finiteness theorem already exists without an effective height. Constant assignments for odd n, infinitely many primitive directions in higher rank and unbounded n still matter for full Beal.

**What this argument left unresolved**

One still needs a first valuation indivisible by its assigned noncubic exponent on at least one required chart for every sufficiently large m on the primitive direction, with computable threshold. The isogeny assigns each good primitive prime to just one chart. Its local order permits label-divisible depth, and reindexing cannot settle the largest-index test on that same primitive direction. The previously proved fixed-product finiteness gives no effective general height maximum. Odd constant assignments and unbounded directions or n remain.

**Sources cited in the record** · [S054](../sources/s001.md#s054)

[Catalogue entry](../../research/catalogue/part-06.md#new-denominator-primes-at-the-largest-prime-power-in-the-index) · [Related note](../../proofs/RationalCubePartitions.md) · [Computation (supporting steps)](../../scripts/verify_marked_primitive_divisors.py) · [Source record (JSON)](../records/primitive-denominator-primes-at-the-largest-index-prime-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [RationalCubePartitions.md](../../proofs/RationalCubePartitions.md#the-image-criterion) — The rational descent map and its torsion translates recover the labelled coefficient assignment and reconstruct primitive additive triples.
- **Written argument · support** · [FixedCubeHeight.md](../../proofs/FixedCubeHeight.md#exact-denominators-and-the-effective-step-still-needed) — Identifies the three denominators on the same marked curve and the power conditions on each term. An effective bound for a cube coordinate would bound heights at fixed n.
- **Written argument · support** · [CubePartitionDepths.md](../../proofs/CubePartitionDepths.md#a-partition-with-positive-depth-at-3) — For the assignment of 32+49=81, examples at n=588 meet the required multiplicities in n while primes outside n violate every proposed power. These examples say nothing about first occurrence at arbitrarily large prime-power indices.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2001.02987>) — Verzobio gives an effective bound beyond which the denominator of the multiple of a nontorsion point has a primitive divisor. This controls the existence of a prime first appearing at that index. Its first valuation modulo an original Beal label is a further requirement.
- **Written argument · support** · [MarkedPrimitiveDivisors.md](../../proofs/MarkedPrimitiveDivisors.md#exact-quotient-at-a-prime-power) — The only possible old factor is one ℓ. All first multiplicities persist at k, including the classified bad-prime exceptions. The Hasse bound and rational 3-torsion give q&gt;m at good first primes.
- **Written argument · support** · [MarkedPrimitiveDivisors.md](../../proofs/MarkedPrimitiveDivisors.md#what-the-three-charts-share) — The three good primitive parts form a coprime factorization on the isogenous curve, with equal local depths. Any existing good first depths can simultaneously be raised to multiples of their labels by rational reindexing. Raising one changes the largest prime power in the free index and can introduce untested primes.
- **Written argument · support** · [MarkedPrimitiveDivisors.md](../../proofs/MarkedPrimitiveDivisors.md#the-remaining-effective-step) — Checks what Verzobio, Everest–Reynolds–Stevens and Reynolds bound. Each chart has a first good prime beyond an effective index. A uniform upper index after imposing first multiplicities remains unresolved.
- **Computation · support** · [verify_marked_primitive_divisors.py](../../scripts/verify_marked_primitive_divisors.py) — Checks the old factor 2, the first bad prime 7, both translate orderings and coprime primitive parts with 7 and 11 distinct good first primes. The index-28 tuple passes its coefficient tests and fails at good first primes. A common reindexing raises the eleven previously identified first depths to their labels while preserving a failure at 5. The depth at 41 is also checked 41-adically. No eventual threshold is tested.
  - One rational direction at n=588, m=4,7, k=14,28, and one rational reindexing at all eleven previously identified good first primes of m=7.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_marked_primitive_divisors.py
```

</details>

**Extends**

- [Can primes other than 3 obstruct the required multiplicities in a rational partition?](cubes.md#power-multiplicities-in-a-rational-cube-partition)

**See also**

- [Which depths at 3 occur across all rational representatives of one labelled partition?](cubes.md#three-adic-depths-in-a-rational-cube-partition)
- [Can the height be bounded effectively from the cube-free part of the product?](cubes.md#effective-height-at-fixed-cube-free-product)
- [Does a Beal power survive as the denominator of a multiple on the Fermat cubic?](cubes.md#perfect-power-denominator-on-the-fermat-cubic)
- [Does the cubic point have to be primitive when two bases are squarefree?](cubes.md#indivisible-cubic-point-from-two-squarefree-bases)

<a name="rank-one-cube-sums-with-constant-rational-assignments"></a>

### When does a sum of two rational cubes certify that every rational assignment is constant?

- **Setting** · Fix positive cube-free n&gt;1. Put Jₙ: v(v+n)=u³ and T=(0,0). A primitive equality at n supplies a point on Jₙ whose normalized descent valuations record which term contains each coefficient prime.
- **Additional condition** · There is a certified rational rank upper bound one, n=r³+s³ for nonzero rational r,s, and a prime ℓ∤3n with ℓ≡8 mod 9 at which &#91;(ℓ+1)/3&#93;G reduces to a nonidentity point for G=(-rs,-r³). These are certificate hypotheses on n and its points.

**Conclusion under these assumptions**

Under these hypotheses Jₙ has rational rank one, the subgroup generated by G and torsion has index prime to 3, and its full rational descent image is exactly ⟨&#91;n&#93;⟩. For even n this excludes primitive equalities in three nonunit powers with XYH=nt³ at every height and all reduced labels.

**Argument**

The rational 3-primary torsion is generated by T since its descent class &#91;1/n&#93; is nontrivial and the Weil pairing excludes full rational 3-torsion. Reduction and multiplication by (ℓ+1)/3 kills 3Q+jT at a good ℓ≡8 mod 9. Thus G survives modulo three and torsion. Its own descent class is trivial because its ordinate is a signed cube.

**Why it mattered in the search**

The criterion supplies an upper bound on the actual partition image at positive rank. A certificate at a single auxiliary prime is enough after the rank upper bound and a rational sum of two cubes are known.

**What this argument left unresolved**

Each application needs its own rank upper bound and a point meeting the reduction condition. The even-target contradiction does not dispose of all odd n. A nonconstant image leaves the integer power conditions on its rational representatives.

**Possible sources in related files** · [S115](../sources/s076.md#s115) [S583](../sources/s526.md#s583) [S645](../sources/s601.md#s645)

[Read the note](../../proofs/RationalCubePartitions.md#a-rank-one-criterion-from-a-sum-of-two-cubes) · [Computation (supporting steps)](../../scripts/verify_rational_cube_partitions.py) · [Source record (JSON)](../records/rank-one-cube-sums-with-constant-rational-assignments.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RationalCubePartitions.md](../../proofs/RationalCubePartitions.md#a-rank-one-criterion-from-a-sum-of-two-cubes) — The uniform 3-saturation test and exact image. The preceding section proves the every-height implication for even n, including sign changes and fourth powers.
- **Computation · support** · [verify_rational_cube_partitions.py](../../scripts/verify_rational_cube_partitions.py) — Checks the unconditional rank bounds and 6G≠O modulo 17 for this application.
  - n=2540, (r,s)=(7,13) and ℓ=17.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_rational_cube_partitions.py
```

</details>

**Uses**

- [What does the cube-free product force on the associated cubic curve?](cubes.md#cubic-descent)

**Extends**

- [Can rational points exclude cube-free products that pass the local tests?](cubes.md#rational-descent-for-locally-soluble-cube-partitions)

**See also**

- [Which even cube-free products force all coefficient primes onto one term and exclude a primitive equality?](cubes.md#even-cube-free-products-with-only-constant-assignments)

<a name="rational-descent-for-locally-soluble-cube-partitions"></a>

### Can rational points exclude cube-free products that pass the local tests?

- **Setting** · Take any primitive positive X+Y=H in three nonunit powers. Their reduced labels, each 4 or an odd prime, vary independently. Write XYH=nt³ with n positive and cube-free. Primitivity assigns each prime q of n to exactly one of X,Y,H.
- **Additional condition** · To test for a strict improvement, seek even cube-free n&gt;2 with positive Mordell–Weil rank on E′ₙ and at least one nonconstant assignment whose diagonal cubic has a nonzero projective point over every completion of Q. These are conditions on a proposed example. The original equality does not force n even.
- **Input** · The equation gives a rational point on E′ₙ: y²=x³+16n² with descent class &#91;XY²&#93; in Q×/Q×³. The normalized valuations on primes of n are the assignments to the three terms. Translation by rational 3-torsion adds a constant vector. [CubicSupport.md](../../proofs/CubicSupport.md)
- **Input** · A constant assignment puts all the cube-free factors on one term and makes the other two genuine cubes. When n is even, the resulting primitive signed two-cube equation has even perfect-power target and is excluded. The earlier local matrix eliminates even n when its kernel consists only of constants. [FixedCubeHeight.md](../../proofs/FixedCubeHeight.md#the-coefficient-assignment-as-a-linear-equation)

**Conclusion under these assumptions**

There exists an even cube-free n&gt;2 with positive rank, local matrix nullity at least two and an everywhere locally soluble nonconstant partition, for which the global 3-descent image of E′ₙ(Q), projected to the valuations v&#95;q(·)/v&#95;q(n) modulo 3 and then modulo the constant vectors, is zero.

**Argument**

At n=2540 the primitive sum 7³+13³ gives G=(-91,-343) on Jₙ: v(v+n)=u³, with trivial descent class. Use an unconditional rank upper bound one and good reduction at 17 to prove that G with torsion spans modulo 3. Check local solubility of all four nonconstant unordered partitions, using Hensel lifting at the coefficient primes and at 3 and good reduction elsewhere.

**Why it mattered in the search**

The new exclusion applies at every height with n=2540, all three placements, independent reduced exponents and arbitrary cube factors. This input survives the positive-rank and local partition tests. For any even n a zero projected image forces two global cubes and an even perfect-power target.

**What this argument left unresolved**

For odd n&gt;1 a constant assignment can still give an odd target in a signed sum of two cubes. At any n a nonconstant rational assignment still needs a point satisfying all three original power conditions. No assertion of an infinite family of strict positive-rank examples follows from the single certificate.

**Sources cited in the record** · [S045](../sources/s001.md#s045) [S115](../sources/s076.md#s115) [S583](../sources/s526.md#s583)

[Catalogue entry](../../research/catalogue/part-06.md#rational-descent-on-the-primes-of-the-cube-free-product) · [Related note](../../proofs/RationalCubePartitions.md) · [Computation (supporting steps)](../../scripts/verify_rational_cube_partitions.py) · [Source record (JSON)](../records/rational-descent-for-locally-soluble-cube-partitions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RationalCubePartitions.md](../../proofs/RationalCubePartitions.md) — At n=2540 proves rank one, exact rational image ⟨&#91;2540&#93;⟩ and matrix nullity three. All 27 ordered assignments, including the four nonconstant unordered types, have cubics soluble at every completion. The signed two-cube argument excludes every original power presentation and height.
- **Computation · support** · [verify_rational_cube_partitions.py](../../scripts/verify_rational_cube_partitions.py) — PARI 2.15.4 returns rank bounds &#91;1,1&#93; and torsion order 3. Modulo 17 the reduction group has order 18 and 6G=(0,10). The script checks the zero matrix row and an explicit Hensel seed for each assignment at 2,3,5,127. Solubility at all other places and the saturation argument are written.
  - One fixed n=2540, all 27 assignments of 4, 5, 127 and every prime dividing 3n. No height or original exponent is enumerated.
- **Reference** · [pari.math.u-bordeaux.fr](<https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank>) — PARI documents the unconditional algebraic rank upper bound used in the certificate.
- **Written argument · support** · [CubicSupport.md](../../proofs/CubicSupport.md) — Constructs the marked point and its class at every cube-free product, identifies the effect of the torsion line and bounds the number of nonconstant partitions in terms of rank.
- **Written argument · support** · [FixedCubeHeight.md](../../proofs/FixedCubeHeight.md#the-coefficient-assignment-as-a-linear-equation) — Gives the local matrix and covers all constant assignments for even n by the primitive signed two-cube theorem.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/0903.4963#page=7>) — Cohen–Pazuki, Theorem 3.1, identifies membership in the rational descent image with rational solubility of the associated homogeneous cubic for rational 3-torsion.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/1711.02432>) — Van Beek–Fisher give a way to sharpen isogeny Selmer bounds by computing a Cassels–Tate pairing. A rank or image bound on a particular twist still needs its own certificate.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_rational_cube_partitions.py
```

</details>

**Extends**

- [Which even cube-free products force all coefficient primes onto one term and exclude a primitive equality?](cubes.md#even-cube-free-products-with-only-constant-assignments)

**See also**

- [What does the cube-free product force on the associated cubic curve?](cubes.md#cubic-descent)
- [Does fixing the cube-free part of the product leave only finitely many heights?](cubes.md#finiteness-at-fixed-cube-free-product)
- [Can the prime 2 bound the exponent on the even term?](modular.md#pairing-at-two-for-the-even-target)

<a name="joint-image-of-the-two-signed-half-curves"></a>

### What joint Galois image and comparison levels do the signed half curves have at the three true labels?

- **Setting** · Take any primitive positive equality in three nonunit whole powers, in any reduced presentation and at any height. D is the squarefree part of the term product.
- **Additional condition** · Select G=2 and a prime label e≥7 on the even term. All prime supports and both half orderings are free.
- **Input** · The odd square roots are a=Aʳ and c=Cˢ, with distinct independent odd prime labels r,s≥5 different from e. For E=(Db²)ᵉ the two positive coprime halves satisfy 4OK=E, O+K=c, |O−K|=a. The square class of the odd half O is 1 or 3. [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#all-heights-on-the-square-branch)
- **Input** · Each odd root has a prime above three at which e does not divide the depth, and E has such a prime for each of r,s at its respective depth. Only deletion of D=1 uses least height. [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#all-heights-on-the-square-branch)

**Conclusion under these assumptions**

For F±:y²=x(x−O)(x±K) and also for their common semistable twist, the joint image on F+&#91;e&#93;, F−&#91;e&#93;, F+&#91;s&#93;, F−&#91;r&#93; is (GL₂(F&#95;e) ×&#95;det GL₂(F&#95;e)) × GL₂(F&#95;s) × GL₂(F&#95;r). The two e-division fields meet precisely in Q(μ&#95;e). Writing R&#95;t(M) for the odd primes of t-indivisible depth multiplied without multiplicity and n=v₂(E), the normalized minimal weight-two levels at e are 2R&#95;e(C), 2R&#95;e(A) and those at the respective root labels t=s,r are 2^&#91;t∤2n−12&#93; R&#95;t(E). At every odd prime dividing one signed root the opposite curve has the reduction of J&#95;sf(O):y²=x³−sf(O)²x. If 3|E, each e-comparison form f satisfies e≤(4+2√3)^&#91;Q(a₃(f)):Q&#93;.

**Argument**

Normalize both cubics by the same sign twist. Compute the tangent, smooth fibre and j−1728 depth at each root, the dyadic minimal models and the finite flat test at the characteristic. Apply Wiles 2.14 at the exact levels. A one-sided transvection and full projections give the equal-determinant product. Reverse witnesses give transvections also at the two root labels, even if a witness equals the characteristic. Over the combined cyclotomic field, generation by transvections and the orders of the smaller prime groups separate all three blocks.

**Why it mattered in the search**

On this entire square branch the actual inertias exclude one residual target shared by the two e-curves and exclude promoting their good CM fibres to a global CM comparison. The extra comparisons on the same curves at their own powered roots impose no further relation on the joint image. A rational trace at a common removed 3 gives e≤7.

**What this argument left unresolved**

The separate minimal levels and trace degrees can depend on the actual primes and their depths. The theorem supplies no absolute upper bound on e in terms of D and leaves the joint integer power conditions to be used beyond this comparison. Neither this obstruction nor a bound on a single label would eliminate all counterexamples.

**Sources cited in the record** · [S481](../sources/s451.md#s481)

[Catalogue entry](../../research/catalogue/part-03.md#the-even-exponent-from-the-two-signed-half-curves) · [Related note](../../proofs/SignedHalfCurves.md) · [Lean (supporting steps)](../../lean/SignedHalfCurves.lean) · [Computation (supporting steps)](../../scripts/verify_signed_half_curves.gp) · [Source record (JSON)](../records/joint-image-of-the-two-signed-half-curves.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SignedHalfCurves.md](../../proofs/SignedHalfCurves.md) — All signed models, dyadic and odd local types, levels including the characteristic, joint image of all four modules and the trace-degree inequality at the removed prime 3. The local and field arguments work at all heights.
- **Written argument · support** · [SignedHalfCurves.md](../../proofs/SignedHalfCurves.md#exact-comparison-levels) — After untwisting, the full local Tate classes agree at the common half primes; at e they are &#91;2⁻⁴&#93; on an odd prime of O and &#91;2⁻¹²&#93; on K. At a prime of its own signed root, the formula uses that root's whole exponent. The proof includes primes equal to the characteristic.
- **Written argument · support** · [SignedHalfCurves.md](../../proofs/SignedHalfCurves.md#a-fixed-square-class-with-unbounded-trace-degrees) — For each prime e≥7 an exact primitive sum at fixed D=6, G=2 has the e-th power on E and unbounded trace degrees on both e-curves as e grows. Both odd terms have maximal exponent two. This isolates the dependence on the two absent whole powers.
- **Lean · support** · [SignedHalfCurves.lean](../../lean/SignedHalfCurves.lean) `Beal.SignedHalfCurves.opposite_cubics` — Both cubic polynomials as a node or a j=1728 cubic plus a multiple of the whole signed root.
- **Lean · support** · [SignedHalfCurves.lean](../../lean/SignedHalfCurves.lean) `Beal.SignedHalfCurves.opposite_c6` — Factorization of the opposite c₆ used for the full depth, including at 3.
- **Lean · support** · [SignedHalfCurves.lean](../../lean/SignedHalfCurves.lean) `Beal.SignedHalfCurves.discriminant_identity` — The polynomial relation c₄³−c₆²=1728Δ for the specified invariants.
- **Lean · support** · [SignedHalfCurves.lean](../../lean/SignedHalfCurves.lean) `Beal.SignedHalfCurves.dyadic_model` — Cleared model identity under x=4x′ and y=8y′+4x′. The minimality and conductor arguments are written proofs.
- **Lean · support** · [SignedHalfCurves.lean](../../lean/SignedHalfCurves.lean) `Beal.SignedHalfCurves.control_cube_depth` — For each e prime to three, a choice j=1 or 5 makes je−2 divisible by three in the fixed-D control.
- **Computation · support** · [verify_signed_half_curves.gp](../../scripts/verify_signed_half_curves.gp) — PARI/GP 2.15.4 verifies the raw and normalized dyadic conductors and minimal depths, split signs, good CM traces, j−1728 depths and the precisions of the three leading Tate units. All 16 dyadic, 84 signed-root and 32 common-half models passed. These are local polynomial controls; their odd sums and differences are not assumed to be whole powers.
  - At 2 use d=1,3, root=1,5, v₂(K)=5,9 and both signs. At ℓ=3,5,7,13 use d=1,3 prime to ℓ, depths 2,5, both twists, and the sum, positive difference and negative difference as constructed in atroot. At the same odd primes put depth 2 or 4 on either half and use both signs in athalf.
- **Reference** · [mat.puc-rio.br](<https://mat.puc-rio.br/~nicolau/olimp/Wiles.pdf#page=61>) — Theorem 2.14 gives an exact weight-two level for an irreducible modular ordinary or flat representation, with the characteristic retained in the nonflat ordinary case and character of prime-to-characteristic order.

Recorded checks from the repository root

```sh
lake env lean lean/SignedHalfCurves.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_signed_half_curves.gp")'
```

</details>

**Uses**

- [Does every least counterexample on the square branch supply reciprocal prime witnesses?](witness.md#reciprocal-witnesses-on-the-square-branch-at-every-height)
- [Can a sixth power, a repeated reduced label, or the label set {3,5,7} occur on the square branch at any height?](squares.md#possible-prime-labels-on-the-square-branch)

**Extends**

- [Can the curves from the two halves bound the exponent on the even term?](witness.md#even-exponent-from-the-two-signed-half-curves)

**See also**

- [What field do the two square-target curves share when each weighted input obstructs the bounded level?](squares.md#joint-image-of-two-square-target-curves)
