# Small twists and paired descents

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

Follow the restrictions on W, the parity of Z and the distinction between a rank bound and an exact classification. The calculations at 31 and 71 treat arbitrary positive Y. The paired tests ask whether both elliptic curves can accommodate the same trace.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Can descent and Chabauty bound the number of global directions in the four remaining quintic trace fields?](#chabauty-on-quintic-trace-curves) · proved
- [How closely must a surviving quintic direction approximate the local direction giving Y=0?](#deep-directions-in-four-quintic-fields) · proved
- [Can the tangent square class after adjoining √5 distinguish rational directions on a fixed quintic trace curve?](#tangent-classes-on-quintic-trace-curves) · proved
- [Can the initial rank bounds of three for the quintic trace elliptic curves at W=7 and 111 be made exact?](#rank-one-in-two-quintic-trace-fields) · proved
- [Can one exclude all primitive even-target quintic sums with squarefree part 7 or 111 by a global elliptic logarithm comparison?](#two-quintic-exclusions-by-elliptic-chabauty) · proved
- [Which positive primitive triples with even Z solve V⁴+WY²=Z⁵ at W=31 or 71, and can either row contribute a Beal solution?](#primitive-quintic-sums-at-31-and-71) · proved
- [Do the companion classes at W=31 and 71 survive second descent, and what is the exact rank in each quintic field?](#rank-three-in-the-last-two-quintic-fields) · proved
- [Can the integration loss, divided difference bound and formal logarithm norm estimate be proved in Lean on a ramified disk?](#integration-of-ramified-logarithm-series) · proved
- [What are the 2-Selmer dimensions of the two elliptic quotients in the five remaining septic trace fields?](#two-descent-in-five-septic-trace-fields) · proved
- [Does comparing the rank-one logarithm at two places exclude the ramified power condition at 47, 79 and one class at 95?](#two-places-on-septic-trace-curves) · proved
- [Do the selected short directions produce a second reverse point at 15 or extra points at 127?](#eight-septic-cover-searches) · bounded
- [Can three ramified residues and one simple residue rule out the surviving septic classes at 15 and 95?](#four-coordinates-on-septic-trace-curves) · proved
- [Which septic rank bounds at 95 and 127 drop under the Cassels–Tate pairing?](#second-descent-at-95-and-127) · proved
- [Which primitive positive triples satisfy V⁴+127Y²=Z⁷ with Z even?](#dyadic-descent-at-127) · proved
- [Can the dyadic place detect every nonzero Selmer class and exclude a progression of abscissa orders?](#dyadic-detection-in-the-septic-field) · proved
- [Can the first local Kummer tests on both septic quotients exclude a single candidate trace class?](#one-forced-class-on-both-septic-curves) · proved
- [Can both 4-Selmer lifting tests for a single septic trace be compared uniformly?](#paired-cassels-test-for-septic-traces) · proved
- [Which local conditions cut out the common companions for the paired Cassels test?](#common-local-images-for-the-paired-descent) · proved
- [Which companions detect the forced input in the higher-dimensional common septic Selmer spaces?](#detecting-companions-on-the-septic-quotients) · proved
- [How much dimension can the two septic Selmer groups lose in total on passing to the common space?](#shared-loss-for-septic-selmer-groups) · proved

## Statements and arguments

<a name="chabauty-on-quintic-trace-curves"></a>

### Can descent and Chabauty bound the number of global directions in the four remaining quintic trace fields?

- **Setting** · Positive integers V,Y,Z with V⁴+WY²=Z⁵, gcd(V,WY)=1 and Z even.
- **Additional condition** · Restrict W to 7,31,71,111. No bound on height.
- **Input** · Each solution gives a direction (A₁:B₁) with V²±Ys=λᵏ(A₁+sB₁)⁵ and a square class 2(LA₁+MB₁)=ur². The square-class step allows arbitrary Y. [QuarticTracePower.md](../../proofs/QuarticTracePower.md#two-power-conditions-in-one-field)

**Conclusion under these assumptions**

The five genus-five trace curves ordered by (W,index) have Jacobian rank at most 3,4,3,3,3 and at most 6,12,0,8,6 rational points. The four W admit at most 6,12,8,6 primitive triples respectively. Across them at most 31 triples can have WY²=Uᵃ with integer U&gt;1 and a≥3.

**Argument**

Use five conjugate elliptic maps to identify the Jacobian up to isogeny. Bound the two isogeny images using real signs and Hilbert symbols. Count reduction disks after a ramified quadratic extension and unramified splitting. Bound common zeros of differentials by plane sections and at 7 by four jets. Remove the triple (1,1,2) at W=31 for Beal.

**Why it mattered in the search**

A simultaneous bound on the number of possible triples across all exponents includes arbitrary prime support. One triple may have several exponent presentations.

**What this argument left unresolved**

The actual rational points and exact ranks remain undetermined. The five remaining degree-seven fields are outside this count.

**Sources cited in the record** · [S228](../sources/s226.md#s228) [S240](../sources/s226.md#s240)

[Read the note](../../proofs/QuarticDescent.md) · [Lean (supporting steps)](../../lean/QuarticDescent.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_descent.py) · [Source record (JSON)](../records/chabauty-on-quintic-trace-curves.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticDescent.md](../../proofs/QuarticDescent.md) — Trace injection, genus, isogeny, proof of the local tests, disk and differential bounds and transfer to triples with computed inputs.
- **Computation · support** · [verify_quartic_descent.py](../../scripts/verify_quartic_descent.py) — Certified number fields, local tests, ranks bounded from image sizes, ramified disk counts and exact comparison of the ten mask lists with Lean.
  - All five units at m=5 for W=7,31,71,111, both isogeny directions, 256 or 512 masks per side. PARI seed 1, cypari2 2.2.4 and NumPy 2.5.5.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.projective_quartic` — Pass from the trace, norm and complementary square identities to the genus-one quartic over a field.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.elliptic` — The quartic equation implies the elliptic equation under the stated coordinate map.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.local_norm` — Explicit norm witness from an ordinary point and dual local point with nonzero denominator.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.check_w111u0` — Kernel check on both 512-mask lists. The four other check&#95;w declarations in the file cover both sides for the other four curves. The input rows are computed externally.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.rank_bound` — Rank inequality assuming the two-isogeny index formula and image bounds.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.jet` — Four moments at distinct slopes give the coefficient elimination used at 7.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.disk_bound` — Sum of per-disk inequalities given the common zero budget and disk count.
- **Reference** · [davidzywina.github.io](<https://davidzywina.github.io/papers/Rank1WithStability.pdf#page=3>) — Section 2, isogeny class maps, kernel and exact sequence.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/math/0603557#page=11>) — Stoll, Lemma 6.1 and Proposition 6.3 over local extensions, with reduction of annihilating differentials in Theorem 6.4.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_descent.py
lake build QuarticDescent
```

</details>

**Uses**

- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](quartic.md#perfect-powers-in-nine-quartic-trace-fields)

**Extends**

- [Does reciprocity prevent a single prime outside the quartic support list from supplying the joint character vector, especially if the square part must be the same at all listed split primes?](quartic.md#one-outside-prime-for-quartic-characters)

<a name="deep-directions-in-four-quintic-fields"></a>

### How closely must a surviving quintic direction approximate the local direction giving Y=0?

- **Setting** · Positive integers V,Y,Z with V⁴+WY²=Z⁵, gcd(V,WY)=1 and Z even.
- **Setting** · WY²=Uᵃ with U&gt;1 and a≥3 integers.
- **Additional condition** · Restrict W to 7,31,71,111. No bound on height.
- **Input** · Each solution gives a direction (A₁:B₁) with V²±Ys=λᵏ(A₁+sB₁)⁵ and a square class 2(LA₁+MB₁)=ur². The square-class step allows arbitrary Y. [QuarticTracePower.md](../../proofs/QuarticTracePower.md#two-power-conditions-in-one-field)
- **Input** · Every prime factor of a exceeds 499. [QuarticTracePower.md](../../proofs/QuarticTracePower.md#endpoints-and-remaining-cases)

**Conclusion under these assumptions**

For p the largest prime dividing W, the slope z=B₁/A₁ lies in the unique zero class of G modulo p^251. Its reduction modulo p³ is 176,18438,352874,33153 in the four respective fields. The entire residue in each case is specified in Lean.

**Argument**

Extract the imaginary coefficient, show that A₁ is a p-adic unit and the divided difference of G is a unit, then lift its root and verify uniqueness over the finite ring.

**Why it mattered in the search**

At most twelve local neighbourhoods across the four fields remain to test with the Mordell–Weil logarithms.

**What this argument left unresolved**

Membership in the residue class gives no contradiction by itself. The logarithms of global points still need to be compared with these neighbourhoods.

**Possible sources in related files** · [S125](../sources/s076.md#s125) [S226](../sources/s226.md#s226) [S228](../sources/s226.md#s228) [S240](../sources/s226.md#s240) [S584](../sources/s526.md#s584) [S603](../sources/s601.md#s603)

[Read the note](../../proofs/QuarticDescent.md) · [Lean (supporting steps)](../../lean/QuarticDescent.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_descent.py) · [Source record (JSON)](../records/deep-directions-in-four-quintic-fields.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticDescent.md](../../proofs/QuarticDescent.md) — Power divisibility, choice of chart, derivation of the polynomial and lifting argument.
- **Computation · support** · [verify_quartic_descent.py](../../scripts/verify_quartic_descent.py) — Recover λᵏ and regenerate the four Lean constants and declarations.
  - Four W, 251 successive digits at p=7,31,71,37 respectively. PARI seed 1, cypari2 2.2.4 and NumPy 2.5.5.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.imag_expansion` — Difference of conjugate fifth powers equals twice the imaginary term.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.deep_power` — The divisibility p^251 given p dividing W and a≥503 in the expression for Y.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.unique_centre` — Uniqueness in any commutative ring where W is nilpotent and 5C is a unit.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.unique7` — Every zero of the specified polynomial for W=7 modulo p^251 equals the displayed residue. The proof checks that residue by kernel reduction.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.unique31` — Every zero of the specified polynomial for W=31 modulo p^251 equals the displayed residue. The proof checks that residue by kernel reduction.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.unique71` — Every zero of the specified polynomial for W=71 modulo p^251 equals the displayed residue. The proof checks that residue by kernel reduction.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.unique111` — Every zero of the specified polynomial for W=111 modulo p^251 equals the displayed residue. The proof checks that residue by kernel reduction.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_descent.py
lake build QuarticDescent
```

</details>

**Uses**

- [Can descent and Chabauty bound the number of global directions in the four remaining quintic trace fields?](descent.md#chabauty-on-quintic-trace-curves)
- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](quartic.md#perfect-powers-in-nine-quartic-trace-fields)

<a name="tangent-classes-on-quintic-trace-curves"></a>

### Can the tangent square class after adjoining √5 distinguish rational directions on a fixed quintic trace curve?

- **Setting** · Take any of the five Cᵤ for W=7,31,71,111 and a fixed representation η²−5θ²=u in F. For any rational point form α=A′+w as in the proof, changing the sign of w when necessary for nonvanishing.

**Conclusion under these assumptions**

The image of α in F(√5) modulo squares is constant on rational points. Its class in F is fixed up to multiplication by 5.

**Argument**

Factor the tangent identity over F(√5) and match the linear factor to an unordered pair of conjugate traces. Their product already has fixed square class there.

**Why it mattered in the search**

This tangent test in the extension cannot distinguish solutions on the same trace curve.

**What this argument left unresolved**

The ambiguity by 5 over F remains. This argument gives no obstruction to other descents.

**Possible sources in related files** · [S228](../sources/s226.md#s228) [S240](../sources/s226.md#s240) [S584](../sources/s526.md#s584)

[Read the note](../../proofs/QuarticDescent.md) · [Lean (supporting steps)](../../lean/QuarticDescent.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_descent.py) · [Source record (JSON)](../records/tangent-classes-on-quintic-trace-curves.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticDescent.md](../../proofs/QuarticDescent.md) — Factorization, descent of the conjugate pair and kernel of the restriction on square classes.
- **Computation · support** · [verify_quartic_descent.py](../../scripts/verify_quartic_descent.py) — Solve the relative norm equations and verify each result by exact substitution.
  - Five candidate units in the four quintic fields. PARI seed 1, cypari2 2.2.4 and NumPy 2.5.5.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.tangent` — Square identity for the tangent construction.
- **Lean · support** · [QuarticDescent.lean](../../lean/QuarticDescent.lean) `Beal.QuarticDescent.pair_product` — Coefficient identity for the product of the two conjugate traces.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_descent.py
lake build QuarticDescent
```

</details>

**Uses**

- [Can descent and Chabauty bound the number of global directions in the four remaining quintic trace fields?](descent.md#chabauty-on-quintic-trace-curves)

<a name="rank-one-in-two-quintic-trace-fields"></a>

### Can the initial rank bounds of three for the quintic trace elliptic curves at W=7 and 111 be made exact?

- **Setting** · Fix W=7 or 111 and m=5, using the quintic field F, unit u and forms L,M in the trace construction. Put D₀=Wu and E&#95;c given by y²=x(x²+cD₀x+5D₀²).
- **Input** · The initial two-isogeny image sizes for c=−10,5 are bounded above by four and eight respectively. [QuarticDescent.md](../../proofs/QuarticDescent.md#two-isogeny-descent)

**Conclusion under these assumptions**

In each field the two Kummer image sizes are four and two respectively, and E₋₁₀(F) has rank exactly one. The reference slope −1 at W=7 and −3/5 at W=111 gives a point of infinite order.

**Argument**

Take a primitive conic tangent on each of three companion quartics. Use a polar identity and dual norm test to compute a fixed Hilbert product from local samples. The six products exclude all classes except torsion and identity on the companion. Verify the global reference point and a nonzero formal multiple.

**Why it mattered in the search**

Rank one forces proportionality of the formal logarithms of global points. No Mordell–Weil basis or index computation is needed.

**What this argument left unresolved**

This does not determine a saturated Mordell–Weil generator or the exact ranks at W=31 and 71.

**Sources cited in the record** · [S240](../sources/s226.md#s240) [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticChabauty.md) · [Lean (supporting steps)](../../lean/QuarticChabauty.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_chabauty.py) · [Source record (JSON)](../records/rank-one-in-two-quintic-trace-fields.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticChabauty.md](../../proofs/QuarticChabauty.md) — Second descent, even valuations at good places, local sampling independence, reciprocity and infinite order from the exact local valuation.
- **Computation · support** · [verify_quartic_chabauty.py](../../scripts/verify_quartic_chabauty.py) — Certifies number fields and class representatives, conic equations, signs, local witnesses, Hilbert products and multiples 30 and 82. Matches the input tables and point equations to Lean.
  - Both quintic fields, three conic tangents each, both isogeny images, all real places and places above 10W, and one global point per field. PARI seed 1, cypari2 2.2.4 and NumPy 2.5.5.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.gram` — Polar determinant identity for three null vectors.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.conjugate_polar` — Product of the polar values at the two signs of a conic point.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.dual` — Companion equation with squared denominators cleared.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.second7` — Kernel check of both translated class eliminations for each of the three units at 7 given the local masks.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.second111` — The analogous 512-mask calculation at 111.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.rank_one` — Rank inequality conditional on the index formula and the two image bounds.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.point7` — Global point equation at 7 with denominators cleared, modulo the field polynomial.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.point111` — Global point equation at 111 with denominators cleared, modulo the field polynomial.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.local7` — Modular ladder and formal parameter valuation at 7 with the supplied local coordinates.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.local111` — Modular ladder and formal parameter valuation at 37 with the supplied local coordinates.
- **Reference** · [davidzywina.github.io](<https://davidzywina.github.io/papers/Rank1WithStability.pdf#page=3>) — Two-isogeny exact sequence and class maps.
- **Reference** · [math.ens.psl.eu](<https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=150>) — Silverman, The Arithmetic of Elliptic Curves, IV.6.4 on the formal logarithm and its range of convergence.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_chabauty.py
lake build QuarticChabauty
```

</details>

**Extends**

- [Can descent and Chabauty bound the number of global directions in the four remaining quintic trace fields?](descent.md#chabauty-on-quintic-trace-curves)

**See also**

- [Can the tangent square class after adjoining √5 distinguish rational directions on a fixed quintic trace curve?](descent.md#tangent-classes-on-quintic-trace-curves)

<a name="two-quintic-exclusions-by-elliptic-chabauty"></a>

### Can one exclude all primitive even-target quintic sums with squarefree part 7 or 111 by a global elliptic logarithm comparison?

- **Setting** · V,Y,Z are positive integers, Z is even and gcd(V,WY)=1.
- **Additional condition** · Restrict W to 7 and 111. No condition on the exponent of a perfect power or the size of the variables.
- **Input** · A solution supplies a global point on E₋₁₀ with abscissa determined by a rational slope. [QuarticDescent.md](../../proofs/QuarticDescent.md#an-elliptic-curve-over-the-quintic-field)
- **Input** · Each E₋₁₀ has rank one over the corresponding quintic field. [QuarticChabauty.md](../../proofs/QuarticChabauty.md#a-second-descent)

**Conclusion under these assumptions**

There are no primitive positive solutions of V⁴+WY²=Z⁵ with Z even for W=7 or 111. The only possible global slope in the local chart is −1 or −3/5 respectively, and both force V²=5.

**Argument**

Work at the ramified prime of local degree four above 7 or 37. Compare the formal logarithm of the difference from the global point with that of a formal multiple. Divide by the slope difference before reduction. Independence of two nonconstant columns contradicts a scalar residue for every other slope.

**Attribution and scope**

The method is elliptic Chabauty. The application rules out the two twists at 7 and 111 under the stated conditions on the variables. See the [table of twists and sources](../DESCENT-SOURCES.md#what-the-small-twists-actually-classify).

**Why it mattered in the search**

Removes two of the nine previously open (m,W) pairs for Beal at m=5,7 and W&lt;128 without an exponent cutoff. The earlier count now leaves at most 19 primitive quintic triples with WY²=Uᵃ and a≥3 in that range.

**What this argument left unresolved**

For m=5 the W=31 and 71 cases remain open for unrestricted a. This calculation does not treat the five remaining m=7 fields, odd Z or general W. The formal logarithm, local field and global descent inputs are not fully formalised in Lean.

**Sources cited in the record** · [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticChabauty.md) · [Lean (supporting steps)](../../lean/QuarticChabauty.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_chabauty.py) · [Source record (JSON)](../records/two-quintic-exclusions-by-elliptic-chabauty.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticChabauty.md](../../proofs/QuarticChabauty.md) — Trace chart, good model, logarithm comparison for arbitrary nonzero slope differences, local basis, coefficient contradiction and return to primitive integers.
- **Computation · support** · [verify_quartic_chabauty.py](../../scripts/verify_quartic_chabauty.py) — Exact global multiplication, valuation and coefficient checks, and comparison with Lean finite inputs. The extension to all rational slopes is in the proof.
  - Two fields, their degree-four completions at 7 and 37, explicit multiples 30 and 82 and the local rings modulo p and p². PARI seed 1, cypari2 2.2.4 and NumPy 2.5.5.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.log_ratio` — Proportionality of elements of a rational subspace of dimension at most one.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.slope_difference` — Exact slope difference in the trace chart.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.chord` — Denominator identity for the difference of elliptic points.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.first_order` — First-order expansion in a commutative ring with products of the indicated infinitesimals zero.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.duplication` — Doubling formula after clearing denominators.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.addition` — Secant abscissa product for differential addition.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.local7` — Kernel calculation for 30 times the point, the quotient and all possible scalar residues at 7.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.local111` — Kernel calculation for 82 times the point, the quotient and all possible scalar residues at 37.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.ratio7` — Fifth power identity at slope −1.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.ratio111` — Fifth power identity at slope −3/5.
- **Lean · support** · [QuarticChabauty.lean](../../lean/QuarticChabauty.lean) `Beal.QuarticChabauty.no_ratio` — Primitive integer contradiction for either forced ratio.
- **Reference** · [math.ens.psl.eu](<https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=150>) — Silverman, The Arithmetic of Elliptic Curves, IV.6.4 on the formal logarithm and its range of convergence.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_chabauty.py
lake build QuarticChabauty
```

</details>

**Uses**

- [Can the initial rank bounds of three for the quintic trace elliptic curves at W=7 and 111 be made exact?](descent.md#rank-one-in-two-quintic-trace-fields)

**Extends**

- [Can descent and Chabauty bound the number of global directions in the four remaining quintic trace fields?](descent.md#chabauty-on-quintic-trace-curves)

**See also**

- [How closely must a surviving quintic direction approximate the local direction giving Y=0?](descent.md#deep-directions-in-four-quintic-fields)

<a name="primitive-quintic-sums-at-31-and-71"></a>

### Which positive primitive triples with even Z solve V⁴+WY²=Z⁵ at W=31 or 71, and can either row contribute a Beal solution?

- **Setting** · Positive integers V,Y,Z satisfy V⁴+WY²=Z⁵ and gcd(V,WY)=1.
- **Additional condition** · Assume even Z and W=31 or 71 for the classification. For the combined Beal conclusion only, impose WY²=Uᵃ with a≥3 and W the squarefree part below 128.
- **Input** · The equation supplies a global point on the trace elliptic curve with a rational slope integral at p=W. [QuarticDescent.md](../../proofs/QuarticDescent.md#an-elliptic-curve-over-the-quintic-field)
- **Input** · The three displayed global points at each prime span the rank-three group over the rationals. [QuarticRankThree.md](../../proofs/QuarticRankThree.md#the-elliptic-curves-and-their-ranks)

**Conclusion under these assumptions**

The complete lists of (V,Y,Z) are (1,1,2) at 31 and (44059,1107503003,9810) at 71. Neither permits WY²=Uᵃ for a≥3. Combining with earlier exclusions gives no positive primitive V⁴+Uᵃ=Z⁵ with Z even, a≥3 and sf(Uᵃ)&lt;128.

**Argument**

Normalize three local logarithms by s with s²=−p. Clear a possible subgroup index and compute the two resulting linear relations. Interpolate the quadratic reductions on the full slope disk and test four sign choices. The reference root is simple in both fields and the extra residue at 31 fails modulo 31². Recover the primitive ratios and test the prime dividing W.

**Attribution and scope**

The triple at 71 is easy to check by substitution. The substantial claim is exhaustion of the two lists. The rank calculation and the rational-slope test supply that step. The term WY² need not be a higher power. See [the descent sources](../DESCENT-SOURCES.md).

**Why it mattered in the search**

Removes the last two quintic cases in the stated range without an upper bound on height or exponent and without requiring a small prime divisor of a.

**What this argument left unresolved**

This classification does not cover unbounded W or odd Z. The trace-field construction, descent theory and analytic estimates have not been formalized end to end. The separate exponent-seven question for W&lt;128 was resolved later in the series of notes ending at W=127.

**Sources cited in the record** · [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticRankThree.md) · [Lean (supporting steps)](../../lean/QuarticRankThree.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_rank_three.py) · [Source record (JSON)](../records/primitive-quintic-sums-at-31-and-71.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticRankThree.md](../../proofs/QuarticRankThree.md) — Analytic disk and divided difference estimates, sign enumeration, lifting obstruction, recovery and the partition of the 15 parity-compatible squarefree values below 128.
- **Computation · support** · [verify_quartic_rank_three.py](../../scripts/verify_quartic_rank_three.py) — Checks field embeddings and scaled coordinates, calculates 36 normalized logarithms by affine operations, compares the Lean input tables and verifies the residue tests.
  - For p=31,71 take three embeddings each, three global points and three slope samples per embedding, four signs times p residues and 31 possible lifts at 31. PARI seed 1, cypari2 2.2.4 and NumPy 2.5.5.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.test31` — Minor, two relations modulo p², interpolation, derivative and all 124 sign and residue choices for p=31.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.test71` — Minor, two relations modulo p², interpolation, derivative and all 284 sign and residue choices for p=71.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.log71_2_3` — One of the 36 kernel evaluations of a projective multiple and truncated formal logarithm on supplied local coordinates.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.clear_denominator` — Elimination of a nonzero multiplier before reducing the integral relations.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.reduced_relation` — Recovery of the linear relations with an invertible minor.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.unique_zero` — Divided difference argument given a divisible remainder and a unit derivative modulo p.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.lift31` — Checks all possible second digits for the other residue.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.ratio31` — Quadratic field identity at slope −1.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.ratio71` — Quadratic field identity at slope −373/409.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.recover` — Primitive coordinates and target from proportionality.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.exclude` — Excludes every a≥3 conditional on either forced ratio, coprimality and the equation.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.coverage` — Enumerates W below 128 with W≡7 modulo 8 and 9 not dividing W.
- **Reference** · [math.ens.psl.eu](<https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=145>) — Silverman IV.5–6 on the invariant differential and formal logarithm.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_rank_three.py
lake build QuarticRankThree
```

</details>

**Uses**

- [Do the companion classes at W=31 and 71 survive second descent, and what is the exact rank in each quintic field?](descent.md#rank-three-in-the-last-two-quintic-fields)
- [Can descent and Chabauty bound the number of global directions in the four remaining quintic trace fields?](descent.md#chabauty-on-quintic-trace-curves)
- [Can the quadratic character from a doubled quartic trace be obstructed on global units before the unknown bases are fixed?](quartic.md#unit-obstruction-in-even-quartic-sums)
- [Can the ideal above two and test elements supported on the squarefree part eliminate pairs beyond the ordinary unit calculation?](quartic.md#prime-classes-in-even-quartic-sums)
- [Does the perfect-power condition force a new obstruction when the target exponent divides the squarefree part?](quartic.md#ramified-exponent-in-quartic-sums)

**Extends**

- [Can one exclude all primitive even-target quintic sums with squarefree part 7 or 111 by a global elliptic logarithm comparison?](descent.md#two-quintic-exclusions-by-elliptic-chabauty)
- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](quartic.md#perfect-powers-in-nine-quartic-trace-fields)

**See also**

- [Which primitive positive triples satisfy V⁴+127Y²=Z⁷ with Z even?](descent.md#dyadic-descent-at-127)

<a name="rank-three-in-the-last-two-quintic-fields"></a>

### Do the companion classes at W=31 and 71 survive second descent, and what is the exact rank in each quintic field?

- **Setting** · For p=W=31 or 71 use m=5 and the surviving trace unit u in the field F defined by the stated polynomial. Set D=pu and E&#95;b given by y²=x(x²+bDx+5D²).
- **Input** · The initial two-isogeny sieve bounds the two images by 8 and 8 at 31 and by 4 and 8 at 71. [QuarticDescent.md](../../proofs/QuarticDescent.md#two-isogeny-descent)

**Conclusion under these assumptions**

At each prime the two Kummer images of E₋₁₀ and E₅ have sizes 4 and 8 respectively. All eight companion classes have global representatives. Both E₋₁₀(F) have rank exactly three.

**Argument**

At 31 add the dyadic row 129 using 1+π₂+π₂³. Find two companion points and one slope point in each field. Check that their classes with torsion generate all surviving classes. Apply the index formula and verify independence using a logarithm minor at the three places over p.

**Attribution and scope**

The rank computation supplies three independent directions in each quintic field. Constraining a rational slope and recovering an integer triple are further steps in the classification.

**Why it mattered in the search**

These images explain why the previous companion obstruction does not reduce the ranks to one. Three independent points supply two linear constraints on the five local logarithm coordinates of a global point.

**What this argument left unresolved**

No saturation or index of the subgroup of the three points is asserted. The descent theorem, number field calculations and analytic interpretation of the logarithms remain outside Lean.

**Sources cited in the record** · [S240](../sources/s226.md#s240)

[Read the note](../../proofs/QuarticRankThree.md) · [Lean (supporting steps)](../../lean/QuarticRankThree.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_rank_three.py) · [Source record (JSON)](../records/rank-three-in-the-last-two-quintic-fields.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticRankThree.md](../../proofs/QuarticRankThree.md) — Dyadic test, explicit class generators, two-isogeny rank bound and nonzero logarithm determinant for each field.
- **Computation · support** · [verify_quartic_rank_three.py](../../scripts/verify_quartic_rank_three.py) — Checks the local masks, global class representatives and generated images, point equations, local logarithms and determinants 12 modulo 31 and 53 modulo 71. Compares generated Lean inputs with the source.
  - Two quintic fields, both curves in each, eight mask bits, three global points per field and three embeddings over each p. PARI seed 1, cypari2 2.2.4 and NumPy 2.5.5.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.classes31` — Both mask counts from the local rows including the extra dyadic test at 31.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.classes71` — Both mask counts from the local rows at 71.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.index_le_three` — Rank bound conditional on the index formula and the two image bounds.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.point31_0` — Equation of P0 at 31 after clearing denominators, modulo the defining polynomial.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.point31_1` — Equation of P1 at 31 after clearing denominators, modulo the defining polynomial.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.point31_2` — Equation of P2 at 31 after clearing denominators, modulo the defining polynomial.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.point71_0` — Equation of P0 at 71 after clearing denominators, modulo the defining polynomial.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.point71_1` — Equation of P1 at 71 after clearing denominators, modulo the defining polynomial.
- **Lean · support** · [QuarticRankThree.lean](../../lean/QuarticRankThree.lean) `Beal.QuarticRankThree.point71_2` — Equation of P2 at 71 after clearing denominators, modulo the defining polynomial.
- **Reference** · [davidzywina.github.io](<https://davidzywina.github.io/papers/Rank1WithStability.pdf#page=3>) — Two-isogeny class maps and exact sequence.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_rank_three.py
lake build QuarticRankThree
```

</details>

**Extends**

- [Can descent and Chabauty bound the number of global directions in the four remaining quintic trace fields?](descent.md#chabauty-on-quintic-trace-curves)

**See also**

- [Can the initial rank bounds of three for the quintic trace elliptic curves at W=7 and 111 be made exact?](descent.md#rank-one-in-two-quintic-trace-fields)

<a name="integration-of-ramified-logarithm-series"></a>

### Can the integration loss, divided difference bound and formal logarithm norm estimate be proved in Lean on a ramified disk?

- **Setting** · Use a complete normed ultrametric field, p≥7 prime, 0&lt;ρ&lt;1 and |n|=ρ^(4v&#95;p(n)) for integers n≥3. For a p-adic field take ρ⁴=|p|.
- **Additional condition** · For the integrated tail assume the derivative coefficient at degree n+2 has norm at most ρ^(2(n+2)). For the formal logarithm assume an invariant differential with integral coefficients, constant term one and vanishing linear term.

**Conclusion under these assumptions**

The integrated coefficient at degree n+3 has norm at most ρ^(n+4). The tail converges on the closed unit disk with Lipschitz constant ρ⁴. Adding a quadratic with integral quadratic coefficient gives injectivity on a residue class with unit derivative. The integral of the indicated invariant differential preserves the norm for |t|≤ρ².

**Argument**

Bound 4v&#95;p(n+3) by n, majorize by a convergent geometric series and pass the ultrametric monomial estimate to the sum. Apply the same calculation to the formal logarithm divided by its parameter.

**Attribution and scope**

The descent uses a local logarithm. The reusable Lean result here estimates a power series on a ramified disk. Identifying its coefficients with those of a particular elliptic logarithm is a separate step in the written argument.

**Why it mattered in the search**

Supplies the series estimates used to compare elliptic logarithms on the quintic slope disks and in the septic formal group.

**What this argument left unresolved**

Identification of each geometric differential and its coefficients with these abstract series still requires a written argument.

**Possible sources in related files** · [S622](../sources/s601.md#s622) [S668](../sources/s601.md#s668) [S714](../sources/s676.md#s714) [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticSeptic.md) · [Lean (claim)](../../lean/QuarticLogSeries.lean) · [Source record (JSON)](../records/integration-of-ramified-logarithm-series.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Lean · claim** · [QuarticLogSeries.lean](../../lean/QuarticLogSeries.lean) `Beal.QuarticLogSeries.denominator` — Numerical valuation inequality for every n.
- **Lean · claim** · [QuarticLogSeries.lean](../../lean/QuarticLogSeries.lean) `Beal.QuarticLogSeries.integrated` — Norm loss on division by the integer degree.
- **Lean · claim** · [QuarticLogSeries.lean](../../lean/QuarticLogSeries.lean) `Beal.QuarticLogSeries.padic_integrated` — Specialisation to the p-adic base field.
- **Lean · claim** · [QuarticLogSeries.lean](../../lean/QuarticLogSeries.lean) `Beal.QuarticLogSeries.converges` — Convergence on the closed unit disk.
- **Lean · claim** · [QuarticLogSeries.lean](../../lean/QuarticLogSeries.lean) `Beal.QuarticLogSeries.difference` — Uniform divided difference estimate including coincident inputs in Lipschitz form.
- **Lean · claim** · [QuarticLogSeries.lean](../../lean/QuarticLogSeries.lean) `Beal.QuarticLogSeries.simple` — Injectivity in the residue class of a unit derivative of the quadratic part.
- **Lean · claim** · [QuarticLogSeries.lean](../../lean/QuarticLogSeries.lean) `Beal.QuarticLogSeries.formal_log_norm` — Convergence and norm equality for the specified integrated differential.

Recorded checks from the repository root

```sh
lake build QuarticLogSeries
```

</details>

**Extends**

- [Which positive primitive triples with even Z solve V⁴+WY²=Z⁵ at W=31 or 71, and can either row contribute a Beal solution?](descent.md#primitive-quintic-sums-at-31-and-71)

<a name="two-descent-in-five-septic-trace-fields"></a>

### What are the 2-Selmer dimensions of the two elliptic quotients in the five remaining septic trace fields?

- **Setting** · For m=7 fix F, L, M and u as in the trace construction. The direct cubic has coefficients 14u,49u²,49u³ below its leading term. The reverse cubic has coefficients −6D,5D²,−D³ with D=Wu.
- **Additional condition** · Take W=15,47,79,95,127 and all trace classes passing the tests at primes dividing W. Indices are 0 throughout and additionally 3 at 95.
- **Input** · The trace square class is among the real sign and local symbol survivors. Odd valuations of u occur only over 7 when 7 divides V. [QuarticTracePower.md](../../proofs/QuarticTracePower.md#two-power-conditions-in-one-field)

**Conclusion under these assumptions**

In order (15,0),(47,0),(79,0),(95,0),(95,3),(127,0) the direct and reverse 2-Selmer dimension pairs are (3,2),(1,1),(1,1),(1,2),(3,3),(3,3). Every Mordell–Weil rank over F is at least one and at most its corresponding dimension. Five ranks are exactly one.

**Argument**

Factor both cubics over the compositum with the real cubic field of conductor seven. Certify odd class number by a permutation character relation, an interval regulator bound and independent unit square classes. Impose complete real, dyadic and exceptional odd local images, then exhibit a nonzero global Kummer class on every curve. Certified intervals replace a floating-point root ordering that failed at 127.

**Why it mattered in the search**

A primitive solution yields points on both elliptic quotients. Rank one makes the ratio of two nonzero elliptic logarithms of global points rational, permitting a comparison across places.

**What this argument left unresolved**

The seven curves with dimensions two or three have rank bounds only. No rank for the full genus-49 Jacobian is deduced. The field and local image arguments remain outside Lean.

**Sources cited in the record** · [S622](../sources/s601.md#s622) [S714](../sources/s676.md#s714)

[Read the note](../../proofs/QuarticSeptic.md) · [Lean (supporting steps)](../../lean/QuarticSeptic.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_septic.py) · [Source record (JSON)](../records/two-descent-in-five-septic-trace-fields.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticSeptic.md](../../proofs/QuarticSeptic.md) — Elliptic maps, coverage by the six trace classes, proof of oddness of the degree-21 class numbers, global columns, local images and point lower bounds.
- **Computation · support** · [verify_quartic_septic.py](../../scripts/verify_quartic_septic.py) — Verifies field arithmetic, unit masks and regulator inequality, local samples and image dimensions, independent PARI matrix ranks, agreement with the Lean rows and a nonsquare point class per curve.
  - Five degree-seven fields and five degree-21 composita, six surviving trace representatives, twelve curves, 14 or 16 columns per curve, all real places, the place above two and all exceptional odd places. Regulator and sign enclosures at 900 bits. PARI seed 1, cypari2 2.2.4, NumPy 2.5.5, python-flint 0.9.0.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.roots` — Both cubic roots in terms of the real cyclotomic generator.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.maps` — The two elliptic substitutions under the trace, norm and rotation identities.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.descent15_0_0` — Kernel evaluation of the binary elimination for the direct quotient at W and index 15, 0 given the local rows.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.descent15_0_1` — Kernel evaluation of the binary elimination for the reverse quotient at W and index 15, 0 given the local rows.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.descent47_0_0` — Kernel evaluation of the binary elimination for the direct quotient at W and index 47, 0 given the local rows.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.descent47_0_1` — Kernel evaluation of the binary elimination for the reverse quotient at W and index 47, 0 given the local rows.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.descent79_0_0` — Kernel evaluation of the binary elimination for the direct quotient at W and index 79, 0 given the local rows.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.descent79_0_1` — Kernel evaluation of the binary elimination for the reverse quotient at W and index 79, 0 given the local rows.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.descent95_0_0` — Kernel evaluation of the binary elimination for the direct quotient at W and index 95, 0 given the local rows.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.descent95_0_1` — Kernel evaluation of the binary elimination for the reverse quotient at W and index 95, 0 given the local rows.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.descent95_3_0` — Kernel evaluation of the binary elimination for the direct quotient at W and index 95, 3 given the local rows.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.descent95_3_1` — Kernel evaluation of the binary elimination for the reverse quotient at W and index 95, 3 given the local rows.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.descent127_0_0` — Kernel evaluation of the binary elimination for the direct quotient at W and index 127, 0 given the local rows.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.descent127_0_1` — Kernel evaluation of the binary elimination for the reverse quotient at W and index 127, 0 given the local rows.
- **Reference** · [famaf.unc.edu.ar](<https://www.famaf.unc.edu.ar/~apacetti/papers/2selmer.pdf#page=4>) — Kummer description and local dimensions in section 1.
- **Reference** · [pub.math.leidenuniv.nl](<https://pub.math.leidenuniv.nl/~smitbde/papers/2001-desmit-brauerkuroda.pdf#page=1>) — Brauer–Kuroda relations via permutation characters and the class number formula.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_septic.py
lake build QuarticSeptic
```

</details>

**Uses**

- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](quartic.md#perfect-powers-in-nine-quartic-trace-fields)

**Extends**

- [Can descent and Chabauty bound the number of global directions in the four remaining quintic trace fields?](descent.md#chabauty-on-quintic-trace-curves)

**See also**

- [Do the companion classes at W=31 and 71 survive second descent, and what is the exact rank in each quintic field?](descent.md#rank-three-in-the-last-two-quintic-fields)

<a name="two-places-on-septic-trace-curves"></a>

### Does comparing the rank-one logarithm at two places exclude the ramified power condition at 47, 79 and one class at 95?

- **Setting** · Positive integers satisfy V⁴+WY²=Z⁷ with gcd(V,WY)=1.
- **Additional condition** · Take Z even and W=47,79,95. For the Beal corollary impose Uᵃ=WY² with a≥3 and squarefree W&lt;128.
- **Input** · The direct elliptic curve at trace index 0 has rank one at each of these W. [QuarticSeptic.md](../../proofs/QuarticSeptic.md#descent-results)
- **Input** · At W=95 the trace symbol survivors require either 7|V and Z≡0 mod 8 or 7∤V and Z≡6 mod 8. [QuarticTraceUnits.md](../../proofs/QuarticTraceUnits.md#the-finite-symbols)

**Conclusion under these assumptions**

For W=47 or 79 one has W∤Y. At W=95, 19|Y forces 7∤V and Z≡6 mod 8. In the primitive even-target Beal equation with m=7, only W=15,95,127 below 128 remain for unrestricted a≥3.

**Argument**

At the simple and ramified places above the largest prime p of W, untwist the direct curve and compare the point with the global reference. The simple logarithm fixes a nonpositive order for the rational multiplier. At the ramified place its ratio with the difference has even order, forcing odd order of the point logarithm and then positive order of the same multiplier.

**Attribution and scope**

At 47 and 79 the exclusion is of the divisibility W ∣ Y. In particular the triple (3,1,2) at 47 is compatible with the result. This is why the divisibility assumption matters.

**Why it mattered in the search**

The Beal power condition forces each prime of W to divide Y. This eliminates two entire fields and one of two surviving classes at 95 without any exponent or height limit.

**What this argument left unresolved**

The remaining W=15,95,127 cases require more than the present rank-one comparison. The global-to-local logarithm argument and the descent inputs are not formalised end to end.

**Sources cited in the record** · [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticSeptic.md) · [Lean (supporting steps)](../../lean/QuarticSeptic.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_septic.py) · [Source record (JSON)](../records/two-places-on-septic-trace-curves.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticSeptic.md](../../proofs/QuarticSeptic.md) — Two-place contradiction for every p-divisible Y in each indicated class, including the cases where the multiplier into the formal group is divisible by p.
- **Computation · support** · [verify_quartic_septic.py](../../scripts/verify_quartic_septic.py) — Checks central parameter orders 1,1,2 by exact rational arithmetic, as well as the reference abscissas and trace representatives.
  - The central point (−7/4,7/8) with multiples 43,79,19 at 47,79,19 and the six trace classes of the descent. PARI seed 1, cypari2 2.2.4, NumPy 2.5.5, python-flint 0.9.0.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.change` — Factorisation of the difference of abscissas.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.first` — Power expansion over a commutative ring with a square-zero element.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.offsets` — Three nonzero first-order offsets modulo their respective primes.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.central_orders` — Jacobian multiplication on the rescaled curve modulo p³, checking unit numerators and exact denominator orders.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.two_places` — Incompatibility of the local valuation constraints given rational proportionality and the odd order from the nonzero difference.
- **Reference** · [math.ens.psl.eu](<https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=145>) — Formal group logarithm and invariant differential, IV.5–6.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_septic.py
lake build QuarticSeptic
```

</details>

**Uses**

- [What are the 2-Selmer dimensions of the two elliptic quotients in the five remaining septic trace fields?](descent.md#two-descent-in-five-septic-trace-fields)
- [Can the integration loss, divided difference bound and formal logarithm norm estimate be proved in Lean on a ramified disk?](descent.md#integration-of-ramified-logarithm-series)
- [Can the quadratic character from a doubled quartic trace be obstructed on global units before the unknown bases are fixed?](quartic.md#unit-obstruction-in-even-quartic-sums)
- [Does the perfect-power condition force a new obstruction when the target exponent divides the squarefree part?](quartic.md#ramified-exponent-in-quartic-sums)

**Extends**

- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](quartic.md#perfect-powers-in-nine-quartic-trace-fields)

**See also**

- [Which positive primitive triples with even Z solve V⁴+WY²=Z⁵ at W=31 or 71, and can either row contribute a Beal solution?](descent.md#primitive-quintic-sums-at-31-and-71)

<a name="eight-septic-cover-searches"></a>

### Do the selected short directions produce a second reverse point at 15 or extra points at 127?

- **Setting** · Use the direct and reverse elliptic curves over the septic trace fields at index 0 of W=15,127 and index 3 of W=95. [QuarticSeptic.md](../../proofs/QuarticSeptic.md#descent-results)
- **Additional condition** · Use the eight specified covers and just the ternary combinations of the fourteen saved vectors on each cover, up to simultaneous sign. [QuarticSecond.md](../../proofs/QuarticSecond.md#bounded-search)

**Finite result**

No tested combination gives a square quartic value on the two reverse covers at 15 or the three covers per quotient at 127.

**Calculation**

Sieve by square residues at degree-one primes of integrality, retaining zero reductions. Test remaining candidates by exact number-field squareness.

**Why it mattered in the search**

Additional independent global points can enable a rank-three comparison at 127. The reverse point at 15 is no longer needed for exclusion.

**What this argument left unresolved**

No exhaustive height search or rank conclusion follows. New directions, higher descent or other global restrictions are needed at 127.

**Possible sources in related files** · [S622](../sources/s601.md#s622) [S668](../sources/s601.md#s668) [S711](../sources/s676.md#s711) [S714](../sources/s676.md#s714) [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticSecond.md) · [Computation (claim)](../../scripts/verify_quartic_second.py) · [Source record (JSON)](../records/eight-septic-cover-searches.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Computation · claim** · [verify_quartic_second.py](../../scripts/verify_quartic_second.py) — Checks independence of the fourteen direction vectors over the rationals and absence of square values throughout the finite domain.
  - The eight lists in data/quartic&#95;directions.json and corresponding entries in data/quartic&#95;second.json. Each list uses (3^14−1)/2=2,391,484 nonzero signed ternary combinations up to negation. PARI seed 1 with cypari2 2.2.4, NumPy 2.5.5 and python-flint 0.9.0.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_second.py
```

</details>

**Uses**

- [Which septic rank bounds at 95 and 127 drop under the Cassels–Tate pairing?](descent.md#second-descent-at-95-and-127)

<a name="four-coordinates-on-septic-trace-curves"></a>

### Can three ramified residues and one simple residue rule out the surviving septic classes at 15 and 95?

- **Setting** · Positive integers V,Y,Z satisfy V⁴+WY²=Z⁷ and gcd(V,WY)=1.
- **Setting** · Use the direct and reverse elliptic curves over the septic trace fields at index 0 of W=15,127 and index 3 of W=95. [QuarticSeptic.md](../../proofs/QuarticSeptic.md#descent-results)
- **Additional condition** · Take Z even and W=15,95,127. For the corollary impose Uᵃ=WY² with a≥3 and squarefree W&lt;128.
- **Input** · The direct 2-Selmer dimensions are three. The reverse dimensions are two at 15 and three at 95 and 127. The reference classes are nonzero and global. Neither curve has rational 2-torsion over its trace field. [QuarticSeptic.md](../../proofs/QuarticSeptic.md#descent-results)
- **Input** · The preceding two-place comparison excludes index 0 at 95 for 19|Y. The earlier trace tests exclude indices 1 and 2. [QuarticSeptic.md](../../proofs/QuarticSeptic.md)

**Conclusion under these assumptions**

The indicated direct ranks at 15 and 95 are three. At 15 one has 5∤Y and at 95 one has 19∤Y. Only W=127 remains below 128 for the stated Beal family. At 127, divisibility 127|Y would force direct rank at least two.

**Argument**

Project the untwisted logarithm of a point minus its inertia conjugate to the first residue. Three known points give invertible matrices. A hypothetical solution maps to zero there and has nonzero simple logarithm residue, which would exceed the rank bound. At 127 use three separate ramified places and the single known reference.

**Why it mattered in the search**

The power condition forces W|Y. Both exclusions hold for every height and exponent in this family.

**What this argument left unresolved**

At 127 the reference alone does not fill the three ramified coordinates. The number-field descent, local maps and comparison with elliptic logarithms are not formalised end to end.

**Possible sources in related files** · [S622](../sources/s601.md#s622) [S668](../sources/s601.md#s668) [S711](../sources/s676.md#s711) [S714](../sources/s676.md#s714) [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticSecond.md) · [Lean (supporting steps)](../../lean/QuarticSecond.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_second.py) · [Source record (JSON)](../records/four-coordinates-on-septic-trace-curves.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticSecond.md](../../proofs/QuarticSecond.md) — The two local maps, independence modulo torsion, both rank-three contradictions and the conditional rank lower bound at 127.
- **Computation · support** · [verify_quartic_second.py](../../scripts/verify_quartic_second.py) — Matches the Lean polynomials, checks unit ordinates and derivatives, determinants 3 and 9 modulo 5 and 19, split residues (62,17,32) at 127, reduction counts and exact formal parameter orders.
  - Seven points at W=15,95,127, power basis indices, residue factors and three central multiples. PARI seed 1 with cypari2 2.2.4, NumPy 2.5.5 and python-flint 0.9.0.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.first_residue` — Convergence and remainder bound for an integral even invariant differential under the stated integer norm hypothesis, p≥5.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.order_five` — Jacobian multiplication at the centre modulo 5³.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.central_orders` — Includes the centre at 19 with parameter of order two.
- **Lean · support** · [QuarticSeptic.lean](../../lean/QuarticSeptic.lean) `Beal.QuarticSeptic.order_127` — Multiplication by 120 at the centre modulo 127³.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.independence` — Linear independence criterion for three ramified coordinates and one simple coordinate.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.determinants` — Both numerical determinant tests.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.split_values` — First variation polynomial evaluated at the three ramified roots at 127.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.point15_0` — Point 0 at 15 after clearing denominators.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.point15_1` — Point 1 at 15 after clearing denominators.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.point15_2` — Point 2 at 15 after clearing denominators.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.point95_0` — Point 0 at 95 after clearing denominators.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.point95_1` — Point 1 at 95 after clearing denominators.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.point95_2` — Point 2 at 95 after clearing denominators.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.point127_0` — Point 0 at 127 after clearing denominators.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.jet15_0` — Square-zero first variation for point 0 at 15, conditional on the residue polynomial and characteristic.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.jet15_1` — Square-zero first variation for point 1 at 15, conditional on the residue polynomial and characteristic.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.jet15_2` — Square-zero first variation for point 2 at 15, conditional on the residue polynomial and characteristic.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.jet95_0` — Square-zero first variation for point 0 at 95, conditional on the residue polynomial and characteristic.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.jet95_1` — Square-zero first variation for point 1 at 95, conditional on the residue polynomial and characteristic.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.jet95_2` — Square-zero first variation for point 2 at 95, conditional on the residue polynomial and characteristic.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.jet127_0` — Square-zero first variation for point 0 at 127, conditional on the residue polynomial and characteristic.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_second.py
lake build QuarticSecond
lake build QuarticSeptic
```

</details>

**Uses**

- [What are the 2-Selmer dimensions of the two elliptic quotients in the five remaining septic trace fields?](descent.md#two-descent-in-five-septic-trace-fields)
- [Does comparing the rank-one logarithm at two places exclude the ramified power condition at 47, 79 and one class at 95?](descent.md#two-places-on-septic-trace-curves)
- [Can the integration loss, divided difference bound and formal logarithm norm estimate be proved in Lean on a ramified disk?](descent.md#integration-of-ramified-logarithm-series)

<a name="second-descent-at-95-and-127"></a>

### Which septic rank bounds at 95 and 127 drop under the Cassels–Tate pairing?

- **Setting** · Use the direct and reverse elliptic curves over the septic trace fields at index 0 of W=15,127 and index 3 of W=95. [QuarticSeptic.md](../../proofs/QuarticSeptic.md#descent-results)
- **Input** · The direct 2-Selmer dimensions are three. The reverse dimensions are two at 15 and three at 95 and 127. The reference classes are nonzero and global. Neither curve has rational 2-torsion over its trace field. [QuarticSeptic.md](../../proofs/QuarticSeptic.md#descent-results)

**Conclusion under these assumptions**

At 95 the reverse pairing has rank two and the reverse curve has rank one. The direct pairing there and both pairings at 127 are identically trivial. The reverse pairing at 15 is also trivial by alternation.

**Argument**

Construct binary quartics from explicit representatives linear in a cubic root. Check the local images and basis, compute Fisher’s exact covariants and evaluate all potentially negative Hilbert symbols. The correction to the exploratory formula includes all three class factors before coefficient extraction.

**Why it mattered in the search**

The reverse rank at 95 is exact. At 127 neither second descent lowers the upper bound of three, so this test alone cannot prove the rank-one hypothesis.

**What this argument left unresolved**

Both ranks at 127 lie between one and three. The reverse rank at 15 lies between one and two. The local symbol computations and the general pairing theorem remain outside Lean.

**Sources cited in the record** · [S711](../sources/s676.md#s711)

[Read the note](../../proofs/QuarticSecond.md) · [Lean (supporting steps)](../../lean/QuarticSecond.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_second.py) · [Source record (JSON)](../records/second-descent-at-95-and-127.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticSecond.md](../../proofs/QuarticSecond.md) — The conic parametrisation, local solubility, pairing support, signs and rank conclusions.
- **Computation · support** · [verify_quartic_second.py](../../scripts/verify_quartic_second.py) — Checks square classes and local conditions, invariants, covariant and square root identities. The four products in direct/reverse order at 95 then 127 are +1, −1, +1, +1.
  - data/quartic&#95;second.json with three representatives for each quotient at 95 and 127 and two at 15 reverse. PARI seed 1 with cypari2 2.2.4, NumPy 2.5.5 and python-flint 0.9.0.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.conic` — Quadratic identity for the parametrisation by lines through the supplied point.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.fisher` — Universal covariant square identity after clearing denominators, assuming the resolvent cubic equation.
- **Lean · support** · [QuarticSecond.lean](../../lean/QuarticSecond.lean) `Beal.QuarticSecond.radical` — Radical criterion for the alternating form in the indicated basis.
- **Reference** · [dpmms.cam.ac.uk](<https://www.dpmms.cam.ac.uk/~taf1000/papers/bq-ctp.pdf#page=3>) — Fisher, sections 2 and 3, especially Theorem 3.1 and Remarks 3.2–3.3 on normalization and excluded places.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_second.py
lake build QuarticSecond
```

</details>

**Uses**

- [What are the 2-Selmer dimensions of the two elliptic quotients in the five remaining septic trace fields?](descent.md#two-descent-in-five-septic-trace-fields)

<a name="dyadic-descent-at-127"></a>

### Which primitive positive triples satisfy V⁴+127Y²=Z⁷ with Z even?

- **Setting** · Positive integers V,Y,Z satisfy V⁴+127Y²=Z⁷ with gcd(V,127Y)=1.
- **Additional condition** · Require even Z. For the Beal corollary take positive pairwise coprime bases V,U,Z&gt;1, a≥3, Uᵃ=WY² with W squarefree below 128.
- **Input** · Only index 0 occurs at 127. The trace has dyadic order one and gives a global point on the direct curve. [QuarticSeptic.md](../../proofs/QuarticSeptic.md#trace-classes-and-elliptic-maps)
- **Input** · All other W below 128 in the septic Beal family have been excluded. [QuarticSecond.md](../../proofs/QuarticSecond.md)
- **Input** · No direct point has normalized abscissa order −10−14n for n≥0. [QuarticDyadic.md](../../proofs/QuarticDyadic.md#descent-to-the-last-possible-half)

**Conclusion under these assumptions**

The unique positive triple is (1,1,2). Therefore no primitive positive Beal sum V⁴+Uᵃ=Z⁷ with even Z, a≥3 and sf(Uᵃ)&lt;128 exists at any height.

**Argument**

From the unscaled trace obtain v₂((A₁+B₁)/B₁)≥6 away from the reference. The trace square excludes 6 and 7. For any larger finite order one chord with the reference gives a forbidden abscissa. The exact reference forces V²=Y.

**Attribution and scope**

The local halving argument classifies the triple at 127 without needing an exact determination of every elliptic rank. The broader cutoff also uses the other twist calculations.

**Why it mattered in the search**

Every prime of W must divide Y in the Beal equation. At 127 the only possible Y is one, completing this entire bounded-squarefree-part family for exponent seven.

**What this argument left unresolved**

The case W≥128 and the general conjecture are outside the statement. The trace construction, Selmer theory, input computations and the final assembly of the Beal corollary remain outside Lean.

**Possible sources in related files** · [S035](../sources/s001.md#s035) [S622](../sources/s601.md#s622) [S668](../sources/s601.md#s668) [S711](../sources/s676.md#s711) [S714](../sources/s676.md#s714) [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticDyadic.md) · [Lean (supporting steps)](../../lean/QuarticDyadic.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_dyadic.py) · [Source record (JSON)](../records/dyadic-descent-at-127.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticDyadic.md](../../proofs/QuarticDyadic.md) — The dyadic trace comparison, exclusion of every other direction, evaluation at the surviving direction, and combination with earlier results.
- **Computation · support** · [verify_quartic_dyadic.py](../../scripts/verify_quartic_dyadic.py) — Checks the trace and reference, including the square −T/u, twist precision five, offset precision thirteen and the orders required for both chords.
  - W=127, m=7, index 0 direct, reference 1:−1 and the first two direct entries of data/quartic&#95;second.json under 127. PARI seed 1, cypari2 2.2.4, NumPy 2.5.5 and python-flint 0.9.0.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.traceOrders` — Orders of the unscaled rational trace coefficients.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.traceDepth` — Exclusion of depths six and seven from the normalized trace square.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.variation` — Exact order of the abscissa difference in every remaining disk.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.chooseChord` — One choice of ordinate sign gives order seven.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.disk` — A different slope of finite depth at least eight contradicts noDeep using the two possible chords.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.onlyDirection` — The valuation descent and trace comparison imply A₁+B₁=0 under the stated trace and Kummer hypotheses.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.reference` — The seventh-power identity for the direction 1:−1, with denominators cleared.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.primitive` — Natural-number conclusion from the equation, coprimality and V²=Y.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_dyadic.py
lake build QuarticDyadic
```

</details>

**Uses**

- [Can the dyadic place detect every nonzero Selmer class and exclude a progression of abscissa orders?](descent.md#dyadic-detection-in-the-septic-field)
- [Can three ramified residues and one simple residue rule out the surviving septic classes at 15 and 95?](descent.md#four-coordinates-on-septic-trace-curves)
- [Can the quadratic character from a doubled quartic trace be obstructed on global units before the unknown bases are fixed?](quartic.md#unit-obstruction-in-even-quartic-sums)
- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](quartic.md#perfect-powers-in-nine-quartic-trace-fields)

<a name="dyadic-detection-in-the-septic-field"></a>

### Can the dyadic place detect every nonzero Selmer class and exclude a progression of abscissa orders?

- **Setting** · Take the direct elliptic curve at W=127, trace index 0, with normalized abscissa X=x/u. Use the integral valuation v(2)=7 on the trace field and its unramified cubic extension at two. [QuarticDyadic.md](../../proofs/QuarticDyadic.md#the-curve-and-the-local-field)
- **Input** · The direct 2-Selmer group has dimension three over the binary field. [QuarticSeptic.md](../../proofs/QuarticSeptic.md#descent-results)
- **Input** · Explicit representatives for the reference class and two further direct classes are available. [QuarticSecond.md](../../proofs/QuarticSecond.md#constructing-the-covers)

**Conclusion under these assumptions**

All seven nonzero 2-Selmer classes remain nonzero modulo squares and units congruent to 1 modulo π¹⁰. Every affine global point with v(X)≤−10 has a global half. No affine global point has v(X)=−10−14n for any integer n≥0.

**Argument**

Divide the representatives by explicit squares so their differences from 1 have distinct odd orders 5,7,9. Project the Kummer class of a deep point to the pair of conjugates. Apply duplication repeatedly and rule out the last integral half by a nonsquare of order three relative to a square.

**Why it mattered in the search**

This supplies a substitute for a rank computation at 127. Both previous pairings vanished and a finite search had not produced the points needed for a rank-three comparison.

**What this argument left unresolved**

Exact Mordell–Weil ranks remain open. The general Selmer upper bound, passage to Kummer representatives, number-field arithmetic and identification of curve operations are external inputs to Lean.

**Possible sources in related files** · [S035](../sources/s001.md#s035) [S622](../sources/s601.md#s622) [S668](../sources/s601.md#s668) [S711](../sources/s676.md#s711) [S714](../sources/s676.md#s714) [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticDyadic.md) · [Lean (supporting steps)](../../lean/QuarticDyadic.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_dyadic.py) · [Source record (JSON)](../records/dyadic-detection-in-the-septic-field.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticDyadic.md](../../proofs/QuarticDyadic.md) — Selmer basis, local detection, global halving and induction through the final integral case.
- **Computation · support** · [verify_quartic_dyadic.py](../../scripts/verify_quartic_dyadic.py) — Checks local membership again, computes the three normalized differences by valuations, norms and basis coefficients, matches the Lean table and tests all seven products for local nonsquareness.
  - W=127, m=7, index 0 direct, reference 1:−1 and the first two direct entries of data/quartic&#95;second.json under 127. PARI seed 1, cypari2 2.2.4, NumPy 2.5.5 and python-flint 0.9.0.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.orders` — The twelve order evaluations on the reduced coefficient arrays supplied by the replay.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.oddDefect` — An odd order below 14 cannot occur for a square minus one when v(2)=7.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.separate` — The seven products cannot become squares after multiplication by units equal to one modulo π¹⁰.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.conjugates` — The pair of conjugate factors represents the same class, with the normalizing factor removed.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.tangent` — Cubic identity constructing a tangent from square roots of the three factors.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.halve` — Halving from the explicit Kummer alternative, order data and v(X)≤−10.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.doubling` — Normalized numerator of the duplication formula.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.terminal` — Integral obstruction at v(X−7)=1 using the ordinate equation.
- **Lean · support** · [QuarticDyadic.lean](../../lean/QuarticDyadic.lean) `Beal.QuarticDyadic.noDeep` — Exclusion of all orders −10−14n by induction under the explicit Inputs hypotheses.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_dyadic.py
lake build QuarticDyadic
```

</details>

**Uses**

- [What are the 2-Selmer dimensions of the two elliptic quotients in the five remaining septic trace fields?](descent.md#two-descent-in-five-septic-trace-fields)
- [Which septic rank bounds at 95 and 127 drop under the Cassels–Tate pairing?](descent.md#second-descent-at-95-and-127)

**See also**

- [Do the selected short directions produce a second reverse point at 15 or extra points at 127?](descent.md#eight-septic-cover-searches)

<a name="one-forced-class-on-both-septic-curves"></a>

### Can the first local Kummer tests on both septic quotients exclude a single candidate trace class?

- **Setting** · Take squarefree W≡7 mod 8, with 7∤W h(ℚ(√−W)). Use the oriented septic field F, real cyclic cubic extension K/F, and the direct and reverse curves of parameters u and Wu.
- **Additional condition** · Assume a global unit u with the trace sign pattern, prescribed dyadic class &#91;1+z/π²&#93; for z=0,2,4,6 and 2L/u square everywhere over W. At seven require no split place or u square at every place over seven. No global triple or class number one assumption is imposed.
- **Input** · A trace direction with 2T=u r² and square norm of 2T supplies points on both elliptic quotients via the doubled coordinates. [QuarticSeptic.md](../../proofs/QuarticSeptic.md#trace-classes-and-elliptic-maps)
- **Input** · Use the square-norm description of 2-descent and the odd local images over nonsplit and good split places. [QuarticSeptic.md](../../proofs/QuarticSeptic.md#global-columns-and-local-conditions)

**Conclusion under these assumptions**

The common nonzero class &#91;u₀u₁u₋₁&#93; belongs to both 2-Selmer groups and must be the image of any global trace point in this twist, with the specified identification of cubic algebras.

**Argument**

Factor both root differences by the same paired trace product. Use one common direction at each of infinity, two and the primes dividing W. Test the remaining places by the norm and valuation conditions. Separate the power-class test on a free variable from the shared trace requirement.

**Why it mattered in the search**

This identifies why first descent alone admits a candidate in this branch for arbitrary W, and singles out a class whose failure to lift would exclude a first global solution.

**What this argument left unresolved**

The forced class might fail to lift through 4-descent or fail to come from one rational direction. No global point, rank or existence follows. Local field theory, Galois identifications and the Selmer argument remain written proofs.

**Possible sources in related files** · [S622](../sources/s601.md#s622) [S668](../sources/s601.md#s668) [S714](../sources/s676.md#s714) [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticKummer.md) · [Lean (supporting steps)](../../lean/QuarticKummer.lean) · [Source record (JSON)](../records/one-forced-class-on-both-septic-curves.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticKummer.md](../../proofs/QuarticKummer.md) — Paired products over the cubic algebra, nonvanishing at a real embedding, common local models, Selmer membership, and compatibility of the two power classes on a free variable.
- **Lean · support** · [QuarticKummer.lean](../../lean/QuarticKummer.lean) `Beal.QuarticKummer.pair` — Product of two oppositely indexed traces.
- **Lean · support** · [QuarticKummer.lean](../../lean/QuarticKummer.lean) `Beal.QuarticKummer.constants` — The two square factors from the real cubic equation.
- **Lean · support** · [QuarticKummer.lean](../../lean/QuarticKummer.lean) `Beal.QuarticKummer.both` — Explicit squares relating both root factors to the same class representative.
- **Lean · support** · [QuarticKummer.lean](../../lean/QuarticKummer.lean) `Beal.QuarticKummer.splitModel` — Solution of the split local linear system.
- **Lean · support** · [QuarticKummer.lean](../../lean/QuarticKummer.lean) `Beal.QuarticKummer.dyadic` — Dyadic representative at the local model.
- **Lean · support** · [QuarticKummer.lean](../../lean/QuarticKummer.lean) `Beal.QuarticKummer.realize` — The two points and their root-factor classes from the unscaled local equations, given the paired product and norm identity.
- **Lean · support** · [QuarticKummer.lean](../../lean/QuarticKummer.lean) `Beal.QuarticKummer.norm` — Product over the three index pairs.
- **Lean · support** · [QuarticKummer.lean](../../lean/QuarticKummer.lean) `Beal.QuarticKummer.negative` — Three negative factors cannot have square product in an ordered field.
- **Lean · support** · [QuarticKummer.lean](../../lean/QuarticKummer.lean) `Beal.QuarticKummer.combine` — Simultaneous square and odd-power conditions with fixed representatives on one nonzero variable.

Recorded checks from the repository root

```sh
lake build QuarticKummer
```

</details>

**Uses**

- [What are the 2-Selmer dimensions of the two elliptic quotients in the five remaining septic trace fields?](descent.md#two-descent-in-five-septic-trace-fields)

**See also**

- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](quartic.md#perfect-powers-in-nine-quartic-trace-fields)
- [Can dyadic localization bound the number of primitive septic triples in a trace class without a known reference solution?](quartic.md#dyadic-divided-differences-for-septic-traces)

<a name="paired-cassels-test-for-septic-traces"></a>

### Can both 4-Selmer lifting tests for a single septic trace be compared uniformly?

- **Setting** · Take squarefree W≡7 mod 8, with 7∤W h(ℚ(√−W)). Use the oriented septic field F, real cyclic cubic extension K/F, and the direct and reverse curves of parameters u and Wu.
- **Setting** · Use any companion in the intersection of the two 2-Selmer groups under the cubic root identification.
- **Additional condition** · Assume a global unit u with the trace sign pattern, prescribed dyadic class &#91;1+z/π²&#93; for z=0,2,4,6 and 2L/u square everywhere over W. At seven require no split place or u square at every place over seven. No global triple or class number one assumption is imposed.
- **Input** · The trace forces the same nonzero 2-Selmer class &#91;z&#93; on both curves, with common local directions at infinity, two and primes dividing W. [QuarticKummer.md](../../proofs/QuarticKummer.md)
- **Input** · The Cassels pairing is computed by the local tangent formula. [arxiv.org](<https://arxiv.org/pdf/2302.01640#page=6>)
- **Input** · Its kernel is the image from 4-Selmer. [dpmms.cam.ac.uk](<https://www.dpmms.cam.ac.uk/~taf1000/papers/casselspairing.pdf#page=3>)

**Conclusion under these assumptions**

The two coverings share a conic. The product of the two Cassels signs with &#91;z&#93; is given by the local rule of QuarticJointLift using one quadratic étale norm of +7W. A negative product excludes any global trace in this branch.

**Argument**

Compare the root differences and multiply tangent forms modulo squares. At good split places take separate local points and compute the parity of the product via the denominator norm.

**Attribution and scope**

The pairing is due to Cassels. The calculation here shares a conic between the two covers and evaluates the product of the signs via one norm. The availability of a suitable companion is a separate condition. See [pairing sources](../DESCENT-SOURCES.md).

**Why it mattered in the search**

This gives a sufficient second-descent obstruction to a first trace for arbitrary eligible W without a rank hypothesis.

**What this argument left unresolved**

No companion with negative sign is guaranteed. Positive products on the intersection do not establish both lifts. The arithmetic of the local fields and the pairing theorem are used outside Lean.

**Sources cited in the record** · [S202](../sources/s151.md#s202) [S712](../sources/s676.md#s712)

[Read the note](../../proofs/QuarticJointLift.md) · [Lean (supporting steps)](../../lean/QuarticJointLift.lean) · [Source record (JSON)](../records/paired-cassels-test-for-septic-traces.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticJointLift.md](../../proofs/QuarticJointLift.md) — Common conic, compatible choices of norm representatives, local solubility and Hilbert factors, application of the pairing criterion and the scaling issue for supplementary power tests.
- **Lean · support** · [QuarticJointLift.lean](../../lean/QuarticJointLift.lean) `Beal.QuarticJointLift.scales` — The two identities relating corresponding roots.
- **Lean · support** · [QuarticJointLift.lean](../../lean/QuarticJointLift.lean) `Beal.QuarticJointLift.commonConic` — Transformation of a single conic coordinate.
- **Lean · support** · [QuarticJointLift.lean](../../lean/QuarticJointLift.lean) `Beal.QuarticJointLift.traceModel` — Trace values of both homogenizing factors.
- **Lean · support** · [QuarticJointLift.lean](../../lean/QuarticJointLift.lean) `Beal.QuarticJointLift.rootDifference` — Positive sign in the root difference comparison.
- **Lean · support** · [QuarticJointLift.lean](../../lean/QuarticJointLift.lean) `Beal.QuarticJointLift.normChange` — Norm identities for the denominator change.
- **Lean · support** · [QuarticJointLift.lean](../../lean/QuarticJointLift.lean) `Beal.QuarticJointLift.paired` — Product of tangents times the combined factor is square.
- **Lean · support** · [QuarticJointLift.lean](../../lean/QuarticJointLift.lean) `Beal.QuarticJointLift.splitProduct` — Product identity for a split quadratic component.
- **Lean · support** · [QuarticJointLift.lean](../../lean/QuarticJointLift.lean) `Beal.QuarticJointLift.exceptionalSeven` — Square factor at the exceptional branch.
- **Lean · support** · [QuarticJointLift.lean](../../lean/QuarticJointLift.lean) `Beal.QuarticJointLift.oddScale` — Arbitrary odd-power prescription under scaling.
- **Lean · support** · [QuarticJointLift.lean](../../lean/QuarticJointLift.lean) `Beal.QuarticJointLift.projectiveRatio` — Invariant ratio under scaling.

Recorded checks from the repository root

```sh
lake build QuarticJointLift
```

</details>

**Uses**

- [Can the first local Kummer tests on both septic quotients exclude a single candidate trace class?](descent.md#one-forced-class-on-both-septic-curves)

**See also**

- [Which septic rank bounds at 95 and 127 drop under the Cassels–Tate pairing?](descent.md#second-descent-at-95-and-127)
- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](quartic.md#perfect-powers-in-nine-quartic-trace-fields)

<a name="common-local-images-for-the-paired-descent"></a>

### Which local conditions cut out the common companions for the paired Cassels test?

- **Setting** · Take squarefree W≡7 mod 8, with 7∤W h(ℚ(√−W)). Use the oriented septic field F, real cyclic cubic extension K/F, and the direct and reverse curves of parameters u and Wu.
- **Setting** · Let I be the intersection under the three-root identification. Let t count prime divisors of W congruent to ±1 modulo 7. Set d=0 for dyadic residue 2 or 6, and d=2 for 0 or 4.
- **Additional condition** · Assume a global unit u with the trace sign pattern, prescribed dyadic class &#91;1+z/π²&#93; for z=0,2,4,6 and 2L/u square everywhere over W. At seven require no split place or u square at every place over seven. No global triple or class number one assumption is imposed.
- **Input** · The trace forces the same nonzero 2-Selmer class &#91;z&#93; on both curves, with common local directions at infinity, two and primes dividing W. [QuarticKummer.md](../../proofs/QuarticKummer.md)
- **Input** · Use the Kummer description and the local image order in Lemma 1.3. [famaf.unc.edu.ar](<https://www.famaf.unc.edu.ar/~apacetti/papers/2selmer.pdf#page=4>)
- **Input** · Use bilinearity and alternation of the Cassels pairing on 2-Selmer. [dpmms.cam.ac.uk](<https://www.dpmms.cam.ac.uk/~taf1000/papers/casselspairing.pdf#page=3>)

**Conclusion under these assumptions**

From either 2-Selmer space, I is cut out by zero localization at the t specified degree-one places and the other dyadic condition. Its codimension is at most 2t+d. When t=d=0 the groups coincide. At common dimension one the paired sign is always positive, and at dimension two a single independent companion decides the product test.

**Argument**

Analyze inertia on the trace indices at seven and W. Compare the split odd unit and torsion images. At two use the common conic for positive-order abscissas, the addition formula for negative orders, and bound cosets for units using two residue digits and a chord calculation.

**Why it mattered in the search**

This bounds the space of tests available to obstruct a first septic trace for arbitrary eligible twists and identifies a case where the product cannot detect it.

**What this argument left unresolved**

No nontrivial sign is guaranteed. The bound at two for 0 and 4 need not be sharp. Ramification, valuation reductions and the Selmer interpretation are written arguments.

**Sources cited in the record** · [S712](../sources/s676.md#s712) [S714](../sources/s676.md#s714)

[Read the note](../../proofs/QuarticLocalPair.md) · [Lean (supporting steps)](../../lean/QuarticLocalPair.lean) · [Source record (JSON)](../records/common-local-images-for-the-paired-descent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticLocalPair.md](../../proofs/QuarticLocalPair.md) — All places, local intersection dimensions, passage to global common companions and the consequence of alternation.
- **Lean · support** · [QuarticLocalPair.lean](../../lean/QuarticLocalPair.lean) `Beal.QuarticLocalPair.normalization` — Change of variables in the direct cubic.
- **Lean · support** · [QuarticLocalPair.lean](../../lean/QuarticLocalPair.lean) `Beal.QuarticLocalPair.squareRatio` — Reverse denominator on the direct model.
- **Lean · support** · [QuarticLocalPair.lean](../../lean/QuarticLocalPair.lean) `Beal.QuarticLocalPair.localSquare` — Expansion at unit abscissas.
- **Lean · support** · [QuarticLocalPair.lean](../../lean/QuarticLocalPair.lean) `Beal.QuarticLocalPair.translate` — Chord identity used for negative-order points.
- **Lean · support** · [QuarticLocalPair.lean](../../lean/QuarticLocalPair.lean) `Beal.QuarticLocalPair.abscissaDifference` — Cubic divided difference.
- **Lean · support** · [QuarticLocalPair.lean](../../lean/QuarticLocalPair.lean) `Beal.QuarticLocalPair.rootDifference` — Two identities for split root valuations.
- **Lean · support** · [QuarticLocalPair.lean](../../lean/QuarticLocalPair.lean) `Beal.QuarticLocalPair.lowOrders` — Exclusion of three orders from the numerical square condition.
- **Lean · support** · [QuarticLocalPair.lean](../../lean/QuarticLocalPair.lean) `Beal.QuarticLocalPair.oddClasses` — Low-order contradiction for dyadic classes 2 and 6 after reduction.
- **Lean · support** · [QuarticLocalPair.lean](../../lean/QuarticLocalPair.lean) `Beal.QuarticLocalPair.lastDigits` — Binary digit implication for the other two classes.
- **Lean · support** · [QuarticLocalPair.lean](../../lean/QuarticLocalPair.lean) `Beal.QuarticLocalPair.chord` — Numerical incompatibility of the divided difference orders with a unit chord.
- **Lean · support** · [QuarticLocalPair.lean](../../lean/QuarticLocalPair.lean) `Beal.QuarticLocalPair.loss` — Codimension inequality for an injection of finite quotient sets of the stated sizes.
- **Lean · support** · [QuarticLocalPair.lean](../../lean/QuarticLocalPair.lean) `Beal.QuarticLocalPair.noCompanion` — Sign product on a two-element space from the zero and diagonal values.

Recorded checks from the repository root

```sh
lake build QuarticLocalPair
```

</details>

**Uses**

- [Can the first local Kummer tests on both septic quotients exclude a single candidate trace class?](descent.md#one-forced-class-on-both-septic-curves)

**Extends**

- [Can both 4-Selmer lifting tests for a single septic trace be compared uniformly?](descent.md#paired-cassels-test-for-septic-traces)

**See also**

- [What are the 2-Selmer dimensions of the two elliptic quotients in the five remaining septic trace fields?](descent.md#two-descent-in-five-septic-trace-fields)

<a name="detecting-companions-on-the-septic-quotients"></a>

### Which companions detect the forced input in the higher-dimensional common septic Selmer spaces?

- **Setting** · Take the existing unit-branch rows at (W,index)=(15,0),(95,3),(127,0). At 95 and 127 masks 1,2 are the first two cover classes and mask 4 is the reference.
- **Input** · Dimensions, global reference directions and the check that N(T)T/u is square. [QuarticSeptic.md](../../proofs/QuarticSeptic.md#descent-results)
- **Input** · Individual Cassels signs and ranks on the corresponding curves. [QuarticSecond.md](../../proofs/QuarticSecond.md#pairing-calculation)

**Conclusion under these assumptions**

The common dimensions are 2,3,2 respectively. At 95 the two bases agree, masks 1 and 2 pair negatively, and the product radical consists precisely of 0 and 4. At 15 and 127 the product is trivial. The forced input is global on both quotients in every row, so no companion detects it.

**Argument**

Compare the two bases by square tests after identifying the cubic roots. Compute the product pairing in the matched basis using the earlier signs. Scale a projective reference by N(T)/2 to identify its forced Kummer class.

**Why it mattered in the search**

A nontrivial paired form may admit the precise class needed for a first point. At 95 the reference comes from 23⁴+95=6⁷ and lacks the required divisibility of Y.

**What this argument left unresolved**

This gives no detecting companion on an arbitrary twist without a known direction. Selmer membership, local arithmetic and global Kummer interpretation are written or computed inputs.

**Possible sources in related files** · [S127](../sources/s076.md#s127) [S622](../sources/s601.md#s622) [S668](../sources/s601.md#s668) [S711](../sources/s676.md#s711) [S714](../sources/s676.md#s714) [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticCompanions.md) · [Lean (supporting steps)](../../lean/QuarticCompanions.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_companions.py) · [Source record (JSON)](../records/detecting-companions-on-the-septic-quotients.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticCompanions.md](../../proofs/QuarticCompanions.md) — Three common dimensions, explicit higher-dimensional companion masks, projective lift criterion and all-level implication for the global class.
- **Computation · support** · [verify_quartic_companions.py](../../scripts/verify_quartic_companions.py) — Checks reference classes, exact matches in both cubic algebras and the signs +1 and −1 on masks 1,2 at 95.
  - All 64 mask pairs per twist at (95,3),(127,0) from data/quartic&#95;second.json and the prior unit setup. Two Fisher evaluations at (95,3). PARI seed 1, cypari2 2.2.4, python-flint 0.9.0, NumPy 2.5.5.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.projective` — Normalization factor for the trace direction.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.direction95` — Seventh-power identity for the reference at 95.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.relaxed95` — Exact relaxed equality and missing divisibility.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.detection95` — Radical of the matched sign formula on all eight masks.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.pair95` — Negative product on the first two masks and triviality on mask 4.

Recorded checks from the repository root

```sh
PYTHONDONTWRITEBYTECODE=1 uv run scripts/verify_quartic_companions.py
lake build QuarticCompanions
```

</details>

**Uses**

- [How much dimension can the two septic Selmer groups lose in total on passing to the common space?](descent.md#shared-loss-for-septic-selmer-groups)
- [Which septic rank bounds at 95 and 127 drop under the Cassels–Tate pairing?](descent.md#second-descent-at-95-and-127)
- [What are the 2-Selmer dimensions of the two elliptic quotients in the five remaining septic trace fields?](descent.md#two-descent-in-five-septic-trace-fields)
- [Can three ramified residues and one simple residue rule out the surviving septic classes at 15 and 95?](descent.md#four-coordinates-on-septic-trace-curves)

<a name="shared-loss-for-septic-selmer-groups"></a>

### How much dimension can the two septic Selmer groups lose in total on passing to the common space?

- **Setting** · Take squarefree W≡7 mod 8, with 7∤W h(ℚ(√−W)). Use the oriented septic field F, real cyclic cubic extension K/F, and the direct and reverse curves of parameters u and Wu.
- **Setting** · Let a,b be the codimensions of the common space I. Write t for the number of prime divisors of W congruent to ±1 modulo 7 and δ=2t+&#91;z=0 or 4&#93;.
- **Additional condition** · Assume a global unit u with the trace sign pattern, prescribed dyadic class &#91;1+z/π²&#93; for z=0,2,4,6 and 2L/u square everywhere over W. At seven require no split place or u square at every place over seven. No global triple or class number one assumption is imposed.
- **Input** · Use the Kummer description and the local image order in Lemma 1.3. [famaf.unc.edu.ar](<https://www.famaf.unc.edu.ar/~apacetti/papers/2selmer.pdf#page=4>)
- **Input** · Odd and real local comparison for the common cubic algebra. [QuarticLocalPair.md](../../proofs/QuarticLocalPair.md#places-away-from-two)
- **Input** · Klagsbrun–Mazur–Rubin, Theorem 3.9 and Lemma 5.4 on Selmer structures and the theta quadratic forms. [arxiv.org](<https://arxiv.org/pdf/1111.2321#page=7>)

**Conclusion under these assumptions**

The local codimension at two equals one for z=0,4 and zero for z=2,6. Globally a+b≤δ and a+b≡δ mod 2. In particular for δ=1 the smaller group is contained in the larger with codimension one.

**Argument**

Normalize both local twists at two and certify four pairs of seven independent classes. Identify the two theta extensions using the root scales. Apply the Selmer parity theorem and orthogonality under the sum of local Tate pairings.

**Why it mattered in the search**

This gives a lower bound on the space of possible companions for every eligible twist, using the sum of the two codimensions.

**What this argument left unresolved**

No sign is forced by dimension alone. The field computations and application of global duality and the parity theorem remain outside Lean.

**Sources cited in the record** · [S127](../sources/s076.md#s127) [S714](../sources/s676.md#s714)

[Read the note](../../proofs/QuarticCompanions.md) · [Lean (supporting steps)](../../lean/QuarticCompanions.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_companions.py) · [Source record (JSON)](../records/shared-loss-for-septic-selmer-groups.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticCompanions.md](../../proofs/QuarticCompanions.md) — Local model transfer, comparison of the theta group laws, common quadratic structure, parity and global dimension bound.
- **Computation · support** · [verify_quartic_companions.py](../../scripts/verify_quartic_companions.py) — Checks local squares, unit classes modulo 8 and intersection dimensions 6,7,6,7 in residue order 0,2,4,6.
  - All four normalized residues in the extension generated by π⁷=2 and the real cyclotomic cubic. Seven abscissas per quotient and residue from SAMPLES. PARI seed 1, cypari2 2.2.4, python-flint 0.9.0, NumPy 2.5.5.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.local0` — Dyadic rank calculation for z=0.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.local2` — Dyadic rank calculation for z=2.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.local4` — Dyadic rank calculation for z=4.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.local6` — Dyadic rank calculation for z=6.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.translate` — Translation of the abscissa by a root point.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.thetaProduct` — Compatibility of the products of distinct sections.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.thetaSquare` — Compatibility of squares of the sections.
- **Lean · support** · [QuarticCompanions.lean](../../lean/QuarticCompanions.lean) `Beal.QuarticCompanions.commonBound` — Dimension and parity consequences given the annihilator and parity inputs.

Recorded checks from the repository root

```sh
PYTHONDONTWRITEBYTECODE=1 uv run scripts/verify_quartic_companions.py
lake build QuarticCompanions
```

</details>

**Uses**

- [Can both 4-Selmer lifting tests for a single septic trace be compared uniformly?](descent.md#paired-cassels-test-for-septic-traces)

**Extends**

- [Which local conditions cut out the common companions for the paired Cassels test?](descent.md#common-local-images-for-the-paired-descent)
