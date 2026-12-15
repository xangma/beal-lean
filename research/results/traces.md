# Trace units and conjugates

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

A bound on the number of possible units need not bound the size of even one. These notes compare conjugates, norms and inverse images to see which kind of bound survives as the degree varies.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Can the degree-m trace unit save a factor m in the double logarithm for the larger companion exponent?](#linear-companion-cost-from-conjugate-trace-units) · proved
- [Can a change of generators alone remove the factor m from the conjugate quotient comparison?](#rank-cost-of-the-trace-unit-quotient) · proved
- [Do the fixed ambient regulators, finite valuations and bounded power depth bound the normalized covolume of one trace orbit?](#fixed-field-controls-for-the-orbit-regulator) · refuted
- [Can recombining and extracting roots of the conjugates produce a substantially shorter element than the trace unit?](#heights-in-the-saturated-trace-orbit) · proved
- [Which residue degrees and rational signs contribute to the common trace norm?](#residue-degree-weights-in-the-common-trace-norm) · proved
- [Does a uniform double logarithm follow for two equal prime labels at least five with no extraction assumption?](#equal-prime-labels-without-global-extraction) · proved
- [Which phase orbits force distinct rational primes on equal prime bases even without full extraction?](#projected-phases-on-equal-prime-bases) · proved
- [Does the large exponent on the even term always have an odd witness different from itself?](#distinct-witness-at-the-even-exponent) · proved
- [Where can a small prime congruent to one divide the three bases?](#exact-trace-excludes-outside-cusps) · proved
- [Can an exact trace force a prime congruent to one into the even base?](#exact-trace-forced-base-prime) · inconclusive
- [How many relative units in one field can have the prescribed inverse trace?](#inverse-trace-on-the-relative-unit-group) · proved
- [How many integer exponents on one fixed relative unit line preserve the inverse trace, and can a computable power isolate zero?](#inverse-trace-count-on-one-unit-line) · proved
- [What size and field conditions does the joint Frobenius test actually impose?](#joint-trace-class-and-size-barrier) · proved
- [Can the two Frobenius traces force and forbid the same prime divisor?](#one-prime-for-both-frobenius-traces) · inconclusive
- [Can the double logarithm at each cube base be obtained even when three divides the other base?](#double-log-height-for-both-cube-bases) · proved
- [Does one relation beyond the product among the four quartic factors suffice for a double logarithm?](#double-log-height-through-quartic-rank-two) · proved
- [Can a quadratic norm-one element whose mth power approaches one be bounded with only a logarithmic cost for m?](#two-stage-height-for-quadratic-norm-one-powers) · proved
- [Can a square-free part of an odd summand rule out divisibility of the other base?](#a-divisor-test-for-simultaneous-powers) · proved
- [Can the trace quotient avoid paying the degree m at every prime of the selected base?](#trace-quotient-with-restricted-prime-support) · proved
- [Do the three integer roots force a seventh solution of the same unit equation?](#seventh-unit-solution-from-the-three-integer-roots) · open
- [Which signed Laurent monomials in the three roots sum identically to one?](#six-laurent-identities-on-the-three-power-surface) · proved
- [Which powers and roots of the six ratios give another ordered unit pair at the integer point?](#unit-pairs-on-rational-powers-of-the-seed-ratios) · proved

## Statements and arguments

<a name="linear-companion-cost-from-conjugate-trace-units"></a>

### Can the degree-m trace unit save a factor m in the double logarithm for the larger companion exponent?

- **Setting** · In a primitive positive sum of nonunit powers N=U^a,V^k,Z^m with exponents independently reduced to four or odd primes, k≤m, write V^k−εN=δZ^m in any placement. Let H be the largest term, d=log rad U, g=d+log(km), ρ=log rad(UVZ)/log H and Δ the fraction of log rad(UVZ) outside its largest contributor.
- **Setting** · Take α^k=εN, ζ primitive of order k, F&#95;i=V−ζ^i α, K=ℚ(ζ,α), b=&#91;K:ℚ&#93;. When m is odd prime and A=F&#95;j/F&#95;0 for j=1 or 2 has no mth root in K, take x^m=A, J=K(x), ξ primitive of order m, M=K(ξ), L=M(x), q=&#91;L:ℚ&#93;, P=1/(1−x), u=P^m−(P−1)^m. Use absolute logarithmic heights.
- **Input** · For the bounds on radical concentration only use log m≤680 k²d. The branch with both roots in K and the case m=4 use the earlier two-root theorem. [BinomialUnitHeight.md](../../proofs/BinomialUnitHeight.md)

**Conclusion under these assumptions**

At every height, log log H≤2^10 k² m g, with no extraction assumption. For each missing A as specified, log(1+h(P))≤922 b m g. Consequently log log H≤2^20 k⁴ m d and log log H≤2^28 Δ^(−1)ρ^(−5)d.

**Argument**

Use the mth power of the actual companion to bound ramification of J. The quotient of two conjugates of u approaches −1 where P is large. Bound this logarithmic form in L using the image of the S-units of J. Control residue degrees via the affine action and adjust the generators to a basis modulo torsion.

**Attribution and scope**

The bounds for logarithmic forms are inputs. The choice of two conjugates lets us use generators from the smaller field, making the dependence on the companion exponent m linear in place of quadratic. The estimate still grows with m.

**Why it mattered in the search**

Saves a factor m/4 in the earlier estimate for m&gt;4. The penalty for a radical concentrated on one term falls from inverse square to inverse first power with a larger absolute constant. An isolated counterexample could still satisfy these bounds.

**What this argument left unresolved**

The cost m g still grows too quickly to absorb via the estimate on log m. Neither the uniform target nor exclusion of a new signature follows.

**Sources cited in the record** · [S150](../sources/s076.md#s150) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626)

[Read the note](../../proofs/TraceUnitHeight.md) · [Computation (supporting steps)](../../scripts/verify_trace_unit_height.py) · [Source record (JSON)](../records/linear-companion-cost-from-conjugate-trace-units.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TraceUnitHeight.md](../../proofs/TraceUnitHeight.md) — Equations (1)–(6) for all reduced exponents, including ties, both possible missing ratios and the small-label cases. The class-number, regulator and place estimates use the preceding discriminant argument.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=11>) — Győry, Proposition 5 with the correction below, for the logarithmic form and constants. Lemmas 1 and 2 and the S-unit rank on pp. 515–516.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/load_doc.php?p=2418&t=abs#page=1>) — The 2020 corrigendum restores the minus sign in the lower bound for the logarithm.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1511.00607#page=2>) — Blanksby–Montgomery height lower bound as stated in (2).
- **Computation · support** · [verify_trace_unit_height.py](../../scripts/verify_trace_unit_height.py) — 39,190 quotients over 59 pairs (m,p), 2,708 modular zeros of 1+γ, 1,288 simple lifts and 948 affine maps. Also checks combinations of numerical constants. The replay tests algebra, not the number-field theorem.
  - m in {3,5,7,11,13,17,19}, primes p≤257 congruent to 1 mod m, every x≠0 with x^m≠1 and every primitive mth root. Also x=1+p^d at depths d=1 to 4 modulo p^(d+1), and every affine permutation of the m indices.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_trace_unit_height.py
```

</details>

**Uses**

- [What field and height does the difference ratio retain when the binomial root is missing?](binomial.md#height-of-the-binomial-difference-ratio)

**Extends**

- [How much does the larger companion exponent cost when the two binomial roots may require a field extension?](binomial.md#quadratic-companion-cost-for-three-powers)

**See also**

- [Which degree-m trace and unit data use the mth-power companion on the irrational cubic branch?](cubic-units.md#cubic-trace-unit-and-ramification)
- [Do the degree-m trace, unit and denominator data alone yield a subquadratic height estimate on the irrational cubic branch?](cubic-units.md#relaxed-controls-for-the-cubic-trace-unit)

<a name="rank-cost-of-the-trace-unit-quotient"></a>

### Can a change of generators alone remove the factor m from the conjugate quotient comparison?

- **Setting** · In a primitive positive sum of nonunit powers N=U^a,V^k,Z^m with exponents independently reduced to four or odd primes, k≤m, write V^k−εN=δZ^m in any placement. Let H be the largest term, d=log rad U, g=d+log(km), ρ=log rad(UVZ)/log H and Δ the fraction of log rad(UVZ) outside its largest contributor.
- **Setting** · Take α^k=εN, ζ primitive of order k, F&#95;i=V−ζ^i α, K=ℚ(ζ,α), b=&#91;K:ℚ&#93;. When m is odd prime and A=F&#95;j/F&#95;0 for j=1 or 2 has no mth root in K, take x^m=A, J=K(x), ξ primitive of order m, M=K(ξ), L=M(x), q=&#91;L:ℚ&#93;, P=1/(1−x), u=P^m−(P−1)^m. Use absolute logarithmic heights.
- **Additional condition** · Use the odd-prime missing-root case. Take the group Γ of quotients of the two images x↦ξx,ξ⁻¹x on all units of J outside kU and infinity. Let γ be the quotient on u. For the alternative group assume it contains γ and is stable under Gal(L/M). The numerical limitation concerns Győry’s corrected Proposition 5 only.

**Conclusion under these assumptions**

Γ has rank |S&#95;J|−|S&#95;K|≥b(m−1)/2 for S above kU and infinity. The orbit of γ over M has rank m−1. For either Γ or a finitely generated stable group as above, the stated prefactor c11 times the product of the generator heights is at least q^((m−1)/2) for any basis modulo torsion.

**Argument**

Identify the kernel modulo torsion by prime degree and use the S-unit rank formula. Over M use the irreducible rational cyclotomic representation and the norm relation. Combine the explicit constant with the lower height bound.

**Why it mattered in the search**

The new estimate cannot reach logarithmic cost in m merely by choosing a better basis of these groups. This is a limitation on an inequality, with no lower bound on the height of a solution.

**What this argument left unresolved**

Other estimates or a smaller group without stability under Gal(L/M) are still possible. The heights of its generators would need independent control.

**Sources cited in the record** · [S150](../sources/s076.md#s150) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626)

[Read the note](../../proofs/TraceUnitHeight.md#why-the-full-group-still-costs-a-factor-of-m) · [Source record (JSON)](../records/rank-cost-of-the-trace-unit-quotient.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TraceUnitHeight.md](../../proofs/TraceUnitHeight.md#why-the-full-group-still-costs-a-factor-of-m) — Exact rank of the full image, orbit rank and lower bound on the explicit prefactor for the two stated choices of group.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=11>) — Győry, Proposition 5 with the correction below, for the logarithmic form and constants. Lemmas 1 and 2 and the S-unit rank on pp. 515–516.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/load_doc.php?p=2418&t=abs#page=1>) — The 2020 corrigendum restores the minus sign in the lower bound for the logarithm.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1511.00607#page=2>) — Blanksby–Montgomery height lower bound as stated in (2).

</details>

**Uses**

- [Can the degree-m trace unit save a factor m in the double logarithm for the larger companion exponent?](traces.md#linear-companion-cost-from-conjugate-trace-units)

<a name="fixed-field-controls-for-the-orbit-regulator"></a>

### Do the fixed ambient regulators, finite valuations and bounded power depth bound the normalized covolume of one trace orbit?

- **Setting** · Fix the cubic fields K,J,M,L, the coefficient C and unit u from 17³+2⁷=71² with U=71, j=1, x⁷=A, J=K(x). This is an auxiliary equality with one square. Keep the fixed allowed primes over 3·71 and infinity.
- **Additional condition** · Allow z in J of norm one to K with the same finite valuations as u and power depth at most two in L modulo torsion. Relative congruences to u at any fixed finite set of finite places may be imposed. Omit the exact binomial formula and inverse trace for z.

**Statement refuted**

In these fixed fields the normalized covolume in the saturated orbit span of z is bounded above over all these relaxed units by a function of the ambient regulators and fixed finite data.

**How the test fails**

Multiply by increasing powers of an ordinary norm-one unit of J. The fixed valuations over 71 bound extraction and hence the saturation index. Use the Gram identity to force unbounded covolumes and Vandermonde independence to detect failures of the inverse trace.

**Why it mattered in the search**

Refutes the proposed regulator comparison on relaxed units. It leaves the genuine binomial orbit and its exact inverse trace constraint open.

**What this argument left unresolved**

The units need not be binomial trace units. Bound the orbit covolume using the genuine inverse trace or another condition lost on this family.

**Possible sources in related files** · [S508](../sources/s451.md#s508)

[Read the note](../../proofs/TraceOrbit.md#fixed-ambient-regulator-and-growing-orbit-covolumes) · [Computation (supporting steps)](../../scripts/verify_binomial_difference_units.py) · [Source record (JSON)](../records/fixed-field-controls-for-the-orbit-regulator.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Counterexample · claim** · [TraceOrbit.md](../../proofs/TraceOrbit.md#fixed-ambient-regulator-and-growing-orbit-covolumes) — An infinite family in one field with uniformly bounded indices and arbitrarily large normalized covolumes. Every eight consecutive exponents contain a failure of the inverse trace identity.
  - z&#95;t=u v^t for positive integers t and a nontorsion ordinary unit v of norm one to K in the fixed degree-7 extension J. Replace v by a fixed positive power for any prescribed finite congruences.
- **Computation · support** · [verify_binomial_difference_units.py](../../scripts/verify_binomial_difference_units.py) — The residue rows certify the missing seventh root needed to fix the example. The infinite family and rank statements are written arguments.
  - 17³+2⁷=71², ζ=14 and α=21,83,107 modulo 211.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_binomial_difference_units.py
```

</details>

**Uses**

- [Can recombining and extracting roots of the conjugates produce a substantially shorter element than the trace unit?](traces.md#heights-in-the-saturated-trace-orbit)
- [What field and height does the difference ratio retain when the binomial root is missing?](binomial.md#height-of-the-binomial-difference-ratio)

<a name="heights-in-the-saturated-trace-orbit"></a>

### Can recombining and extracting roots of the conjugates produce a substantially shorter element than the trace unit?

- **Setting** · Primitive positive sum of nonunit powers U^a,V^k,Z^m in any placement with independently reduced labels, m&gt;k prime. Write V^k−εU^a=δZ^m, α^k=εU^a, ζ primitive of order k, K=ℚ(ζ,α), b=&#91;K:ℚ&#93;, d=log rad U, F=b(d+log k).
- **Setting** · Let Λ be generated modulo torsion by τ^i u in L and let z represent any nonzero class in its saturation inside L. Write D&#95;u for the greatest power depth of u and t=&#91;K∩ℚ(ξ):ℚ&#93;.
- **Additional condition** · A=(V−ζ^j α)/(V−α) is not an mth power in K for the chosen j=1 or 2. Let x^m=A, ξ primitive of order m, M=K(ξ), J=K(x), L=M(x), τ fix M with τ(x)=ξx, P=1/(1−x), u=P^m−(P−1)^m and γ=τ(u)/τ⁻¹(u). Use absolute logarithmic heights.

**Conclusion under these assumptions**

For odd k, h(u)≤(m−1)D&#95;u h(z), h(P)≤2D&#95;u h(z)+2 log 2, and the index in the saturation is at most (m D&#95;u)^(m−1). For all reduced k, t≤2 and 1+h(P)≤exp(8F)(mt)^(128t)(2m h(z))^t. For t=1 the covolume formula in the proof holds, giving a fixed-odd-k equivalence of the normalized covolume and height targets.

**Argument**

Sum translates over the stabilizer of x. Full multipliers project onto the rational line of u, and in the other case at most two independent projections suffice. Use double transitivity for the Gram matrix in the full case.

**Why it mattered in the search**

Controls all directions in the rational span, not just the original quotient or one chosen root. Finding even one very small element there still requires independent input.

**What this argument left unresolved**

An independent upper bound for the normalized covolume or for any nonzero element of this span is missing. The full ambient unit regulator can have higher rank.

**Possible sources in related files** · [S508](../sources/s451.md#s508)

[Read the note](../../proofs/TraceOrbit.md) · [Computation (supporting steps)](../../scripts/verify_small_trace_groups.py) · [Source record (JSON)](../records/heights-in-the-saturated-trace-orbit.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TraceOrbit.md](../../proofs/TraceOrbit.md) — Projection, index, and height bounds for all elements of the saturation and the covolume identity in the full multiplier case.
- **Computation · support** · [verify_small_trace_groups.py](../../scripts/verify_small_trace_groups.py) — 1,448 pairs of full and index-two projection checks, with orbit sums and fixed coordinates verified.
  - m in {5,7,11,13,17,19,23}, every cyclic shift of the m−1 standard differences in the augmentation space.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_small_trace_groups.py
```

</details>

**Uses**

- [What must arbitrary generators containing a power of one trace quotient pay in height?](division.md#small-groups-for-one-trace-quotient)
- [How much can extracting a power from the trace unit or its conjugate quotient save for every smaller exponent k?](division.md#power-depth-of-the-trace-quotient)
- [Can a change of generators alone remove the factor m from the conjugate quotient comparison?](traces.md#rank-cost-of-the-trace-unit-quotient)

**See also**

- [How deep a power modulo torsion can the single conjugate quotient of the norm-one unit be on the irrational cubic missing-root branch?](cubic-units.md#rank-one-exponent-of-the-cubic-unit-ratio)

<a name="residue-degree-weights-in-the-common-trace-norm"></a>

### Which residue degrees and rational signs contribute to the common trace norm?

- **Setting** · Take a primitive positive equality M₁+M₂=M₃ of three nonunit powers, D=sf(M₁M₂M₃), A=(d₁,d₂,−d₃), and unique even term E=Mₖ=wˢ. The original label s is four or an odd prime, with arbitrary support and multiplicities. Work at any ℓ|E outside 2Dpq.
- **Additional condition** · The two odd slots i,j have independently selected distinct prime labels rᵢ=p,rⱼ=q&gt;max(5,3D). In each factor ratio Rₐ put the even coordinate last. Choose an intrinsic root xₐ whenever available and any root of Xʳᵃ−Rₐ otherwise, over the compositum K of the two original fields. Write J for the slots with missing roots and L for their joint field.
- **Input** · The imaginary odd-height root and any rational split root are intrinsic. An odd real nonsplit slot is missing precisely for a nonzero ordinary-unit residue. At a good divisor of E the ratio reduces to one to exact depth vℓ(E)/2. [CommonEvenOrderPrimes.md](../../proofs/CommonEvenOrderPrimes.md#which-roots-the-equality-supplies)

**Conclusion under these assumptions**

For every such equality and good ℓ, let Iₐ indicate a nonidentity reduction for each intrinsic root. The normalized norm exponent is vℓ(E) times the product of the intrinsic Iₐ and of (rₐ−1)/rₐ for all missing slots. The contribution satisfying both rational Frobenius signs equals that exponent times the product of the indicators rₐ | ℓ−χₐ(ℓ) over missing slots. The total good part is the full intrinsic-support part of E to the power ∏&#95;{a∈J}(1−1/rₐ); the signed part restricts that same support by all missing signs. The field has degree ∏&#95;{a∈J}rₐ over K. Above a place of K of degree f₀, a residue tuple with nonidentity missing coordinates S has relative degree lcm&#95;{a∈S} ord&#95;{rₐ}(ℓ^f₀). Every contributing valuation before squaring has exact depth vℓ(E)/2 divisible by s/gcd(2,s).

**Argument**

Coprime-degree norm descent gives the global degrees and the full product of geometric residue sets. Hensel lifting at the good prime yields finite unramified local algebras. Count arithmetic Frobenius orbits with their residue degrees and filter nonidentity coordinates by the two signed rational actions. Compare an actual missing ratio and a nontrivial ordinary-unit radical in the same completions of a fixed conic.

**Why it mattered in the search**

This determines exactly what the norm carries from the two odd powers to the even base. Both intrinsic roots preserve the earlier all-height order-prime conclusion. Adjoining a root loses its rational sign in the unsigned norm, across varying large labels. No exponent bound or additional excluded Beal family follows in the missing-root branch.

**What this argument left unresolved**

To transfer the prior overlap to a missing-root case one still needs a good rational prime of the actual even base in the intrinsic cofactor support (if present) and with the rational sign of every missing slot, or a different way to force a common prime. A large total norm may include only wrong-sign contributions at the primes under consideration.

**Sources cited in the record** · [S491](../sources/s451.md#s491)

[Read the note](../../proofs/CommonTraceNorm.md) · [Lean (supporting steps)](../../lean/CommonTraceNorm.lean) · [Computation (supporting steps)](../../scripts/verify_common_trace_norm.py) · [Source record (JSON)](../records/residue-degree-weights-in-the-common-trace-norm.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CommonTraceNorm.md](../../proofs/CommonTraceNorm.md#the-exact-norm-and-its-rational-part) — Proves both norm formulas, signed-order equivalence, coprime global degrees and local orbit lengths for zero, one or two missing slots. Includes split fields, both parity placements permitted, both places at split good primes and the exact valuation supplied by every even label.
- **Lean · support** · [CommonTraceNorm.lean](../../lean/CommonTraceNorm.lean) `Beal.CommonTraceNorm.joint_root_degree` — The degree of a compositum is the product when two coprime degrees divide its positive degree and their product bounds it above. The field-specific norm argument is written.
- **Lean · support** · [CommonTraceNorm.lean](../../lean/CommonTraceNorm.lean) `Beal.CommonTraceNorm.weighted_common_residues` — For any disjoint orbit partition covering the two nonidentity sets, its residue-length sum equals the product of their cardinalities.
- **Lean · support** · [CommonTraceNorm.lean](../../lean/CommonTraceNorm.lean) `Beal.CommonTraceNorm.signed_frobenius` — For any group element x, equality of its integer powers ℓ and χ is equivalent to ord(x) | ℓ−χ.
- **Computation · support** · [verify_common_trace_norm.py](../../scripts/verify_common_trace_norm.py) — Checks exact addition, the three maximal global exponents, the two good-prime depths, local fourth powers, an explicit local 23rd root of the ordinary unit in both quadratic residue fields, both splitting signs, factor degrees 1 and 11 over the quadratic residue fields, both normalized exponents and zero signed contribution. It checks the symbolic individual norm resultant at p and q and counts 308 joint length-two orbits in the separate permutation test.
  - PARI 2.15.4 on one fixed-D CRT point with p=23,q=29, ℓ=46691 and 166867, local depths 2 and 4. Separate permutation check on two labelled residue sets of sizes 23 and 29.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2018fa/LectureNotes10.pdf#page=5>) — The unramified extensions of a complete discrete valuation field with finite residue field correspond to its finite residue extensions. Simple-root lifting and finite-field Frobenius give the local orbit lengths used here.

Recorded checks from the repository root

```sh
lake env lean lean/CommonTraceNorm.lean
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_common_trace_norm.py
```

</details>

**Uses**

- [How much of the even term belongs to both ordinary trace cofactors when the two odd-term ratios have roots?](support.md#common-cofactor-mass-on-the-even-term)
- [What exactly remains after principalizing the three cyclic factor ratios, and when do the companion powers remove it?](covers.md#ordinary-unit-criterion-for-the-intrinsic-factor-ratios)

**Extends**

- [Does adjoining the missing roots preserve both rational prime congruences?](support.md#common-trace-norm-after-adjoining-the-unit-roots)

<a name="equal-prime-labels-without-global-extraction"></a>

### Does a uniform double logarithm follow for two equal prime labels at least five with no extraction assumption?

- **Setting** · Five or larger odd prime k, prime m&gt;k. Pairwise coprime rational integers V,U,Z of absolute value above one satisfy V^k−U^k=Z^m. Put Y=log max(|V|,|U|), H=max(|V|^k,|U|^k,|Z|^m).
- **Setting** · Write d&#95;A=log rad |A|, ρ=log rad |UVZ|/log H and P&#42; for the least largest base prime.
- **Input** · The one-base estimate log m≤680 k²d&#95;A for A=U,V controls the range below the prime count threshold. [LeastBasePrime.md](../../proofs/LeastBasePrime.md#the-cost-of-the-other-exponent)
- **Input** · At large Y the projected prime count gives m log m≤(k−1)²d&#95;A separately on both sides. [EqualExponentPhases.md](../../proofs/EqualExponentPhases.md#how-many-orbits-must-occur)

**Conclusion under these assumptions**

For every such equality, log log H≤2^15 k³ min(d&#95;U,d&#95;V) and log log H≤2^21 ρ^(−4) P&#42;. No lower bound on ρ, root condition, divisibility condition or size cutoff is assumed.

**Argument**

Use the signed exponent bound below the explicit threshold and the projected prime count with the restricted trace quotient or the global root estimate above it. For a minimizing Z use the tied trace estimate.

**Why it mattered in the search**

Proves the desired type of double logarithm for (k,k,m), primes 5≤k&lt;m, including the branch with no global binomial ratio root.

**What this argument left unresolved**

An upper bound with growing P&#42; permits isolated solutions. Distinct smaller labels and the k=3 missing-root case are outside this theorem.

**Possible sources in related files** · [S207](../sources/s151.md#s207) [S624](../sources/s601.md#s624)

[Read the note](../../proofs/EqualExponentPhases.md) · [Computation (supporting steps)](../../scripts/verify_projected_phases.py) · [Source record (JSON)](../records/equal-prime-labels-without-global-extraction.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [EqualExponentPhases.md](../../proofs/EqualExponentPhases.md) — Both signs on each term, all sizes, either status of the specified ratio, and all choices of minimizing base.
- **Computation · support** · [verify_projected_phases.py](../../scripts/verify_projected_phases.py) — Confirms the transfers from 680 and 2^13 to 2^15 and from the two choices of minimum to 2^21. Proof of the universal bounds is written.
  - Exact inequalities on constants in the trace estimate, small-height transfer and least largest prime bound.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_projected_phases.py
```

</details>

**Uses**

- [Can the trace quotient avoid paying the degree m at every prime of the selected base?](traces.md#trace-quotient-with-restricted-prime-support)
- [Which phase orbits force distinct rational primes on equal prime bases even without full extraction?](traces.md#projected-phases-on-equal-prime-bases)
- [Does the specified global binomial ratio root give the double-logarithmic height bound without any order-prime mass restriction?](binomial.md#double-log-height-from-three-binomial-factors)
- [What uniform height rate follows from a single base when both companion exponents may vary?](support.md#triple-log-height-from-the-least-largest-base-prime)
- [Can the degree-m trace unit save a factor m in the double logarithm for the larger companion exponent?](traces.md#linear-companion-cost-from-conjugate-trace-units)

**Extends**

- [How large must the largest prime of each base be in terms of the radical exponent?](abc.md#least-largest-base-prime-at-positive-radical-exponent)
- [Can we bound the difference ratio when the binomial root is missing?](abc.md#uniform-height-for-binomial-difference-units)

<a name="projected-phases-on-equal-prime-bases"></a>

### Which phase orbits force distinct rational primes on equal prime bases even without full extraction?

- **Setting** · Five or larger odd prime k, prime m&gt;k. Pairwise coprime rational integers V,U,Z of absolute value above one satisfy V^k−U^k=Z^m. Put Y=log max(|V|,|U|), H=max(|V|^k,|U|^k,|Z|^m).
- **Setting** · Let t=(k−1)/2, n=m^(k−1), r=8kn, Y₀=100n²r² log(2mnr). Let h be the dimension of relations modulo mth powers among the t ratios (V−Uζ^i)/(V−Uζ^(−i)) in Q(ζ), ζ primitive of order k.
- **Additional condition** · The prime count assumes Y≥Y₀. The dimension estimate needs no height threshold.
- **Input** · The simultaneous contact polynomial, its coefficient estimates and its specialization bound apply before any extraction assumption. [RequiredBinomialReductions.md](../../proofs/RequiredBinomialReductions.md#contact-at-all-other-lists)

**Conclusion under these assumptions**

h≥2. Above the threshold each of U,V has at least ceil((m^h−1)/((m−1)t))−1 different primes q∤km with m|q^ord&#95;k(q)−1. Hence m log m≤(k−1)² log rad |A| for A=U,V. For k=5 or 7 at least (m−3)/2 or (m²+m−2)/3−1 respectively have q≡±1 mod km.

**Argument**

Bound the minus class group using the relative class number, choose roots respecting its kernel and project local lists to the dual of the relation space. All embeddings at infinity cost at most one orbit. A norm comparison forces every other nonzero orbit at finite primes.

**Why it mattered in the search**

This supplies enough distinct prime factors on both bases to absorb the exponent cost even if individual binomial roots are missing.

**What this argument left unresolved**

The threshold is large. This projection requires at least two independent relations and the argument gives none in the irrational odd prime missing-root case.

**Sources cited in the record** · [S624](../sources/s601.md#s624)

[Read the note](../../proofs/EqualExponentPhases.md#relations-from-conjugate-factors) · [Computation (supporting steps)](../../scripts/verify_projected_phases.py) · [Source record (JSON)](../records/projected-phases-on-equal-prime-bases.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [EqualExponentPhases.md](../../proofs/EqualExponentPhases.md#relations-from-conjugate-factors) — Both bases and signs, k|Z allowed, possible m-torsion, projection at the characteristic prime, all other residue types, orbit count and Frobenius refinement.
- **Computation · support** · [verify_projected_phases.py](../../scripts/verify_projected_phases.py) — 2197 projected vectors and projective orbit counts including 1800 free and three fixed orbits at (7,73). These are algebra controls, not candidate searches.
  - Class inequalities for primes from 5 through 501, a synthetic rank-two projection on three coordinates modulo 13, all lines for (k,m)=(5,7),(5,13),(7,11),(7,13),(7,73).
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/1570/download/10_5486_PMD_2011_4882.pdf#page=1>) — Louboutin, equation (2), upper bound on the relative class number at prime conductor.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_projected_phases.py
```

</details>

**Extends**

- [Can the same candidate be forced to realize every reduction configuration without reflection symmetry on both terms?](binomial.md#required-binomial-reductions-on-both-terms)
- [For two equal prime labels, must a conjugate pair of differences have unequal valuations on each base?](binomial.md#asymmetric-coincidences-at-equal-exponents)

<a name="distinct-witness-at-the-even-exponent"></a>

### Does the large exponent on the even term always have an odd witness different from itself?

- **Setting** · For every fixed pair of distinct primes d,e≥7, take a primitive signed a^d+c^e=B^p with ac nonzero, B&gt;1 even and prime p sufficiently large depending only on d,e. All prime factors and multiplicities are free.
- **Input** · With X=10^(-6)p², the earlier distance inequality forces distinct primes of total log weight at least X/(4φ(de)) below X into this same B. The equality supplies its reducible ordering above a pair-dependent ineffective cutoff. [ToricIsogenyHeight.md](../../proofs/ToricIsogenyHeight.md#forced-primes-up-to-the-square-of-the-exponent)
- **Input** · The classical Frey curve of the primitive sum has an odd prime of multiplicity indivisible by p. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection)

**Conclusion under these assumptions**

There exists an odd prime l different from p dividing an outside base for which p does not divide v&#95;l(|a|^d |c|^e B^p). This holds also when p is Wieferich to base two and requires no eligible auxiliary prime.

**Argument**

If the sole witness were p, isolate the odd power containing it as a signed sum of two pth powers with one root ±B. The special cyclotomic ideal gives r^(p−1)=1 modulo p² at every r dividing B. For large p the forced primes below p² outnumber the p−1 allowable residue classes.

**Why it mattered in the search**

Every such equality now supplies the distinct witness needed for the forbidden-divisor theorem at the even exponent itself. The base with a forbidden set is the same B whose divisors the Euler method seeks to force.

**What this argument left unresolved**

The equality must still force one divisor of B into the forbidden set determined by its actual witness and outside coefficients. Exponents below the ineffective pair-dependent cutoff and other reduced signatures remain outside the theorem.

**Sources cited in the record** · [S818](../sources/s751.md#s818)

[Read the note](../../proofs/ExactTracePrimes.md#a-distinct-witness-at-the-even-exponent) · [Source record (JSON)](../records/distinct-witness-at-the-even-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ExactTracePrimes.md](../../proofs/ExactTracePrimes.md#a-distinct-witness-at-the-even-exponent) — Combines the signed ideal calculation for the actual even base with the distinct forced prime count and simple roots modulo p². Primitivity, arbitrary multiplicities, both sign placements and the dependence on d,e are included.
- **Reference** · [numdam.org](<https://www.numdam.org/item/10.5802/pmb.a-146.pdf#page=10>) — Gras–Quême, Corollary 2.15(ii), after verifying the nontrivial special ideal case. The conclusion concerns each prime dividing either of the two signed pth roots.

</details>

**Uses**

- [Can the explicit superelliptic height bound contradict the cubic growth of the even base?](modular.md#even-base-superelliptic-height-comparison)

**Extends**

- [When must a prime away from the largest reduced exponent survive level lowering?](modular.md#odd-witness-away-from-exponent)

**See also**

- [Can an exact trace force a prime congruent to one into the even base?](traces.md#exact-trace-forced-base-prime)
- [Which primes can a retained odd prime forbid from dividing a designated power base?](witness.md#frey-forbidden-base-divisors)

<a name="exact-trace-excludes-outside-cusps"></a>

### Where can a small prime congruent to one divide the three bases?

- **Setting** · For fixed distinct primes d,e≥7, take a primitive signed a^d+c^e=B^p with ac nonzero, B&gt;1 even and p a sufficiently large prime for the pair. All valuations are free.
- **Additional condition** · q is prime away from 2dep, of residue degree one in K, q≡1 modulo p and 2√q+2&lt;p. The sufficient divisor test additionally asks that every unit away from 2de be a pth power in the residue field at one v above q.
- **Input** · The full weight-one Euler factor in an ordering supplied by the equality has signed residual characters 1 and cyclotomic at every coefficient prime above p. Its geometric extension comes from the units of K away from the primes above 2de, where K is the compositum of the two real cyclotomic fields. [EisensteinSupport.md](../../proofs/EisensteinSupport.md#what-the-original-lattice-still-supplies)

**Conclusion under these assumptions**

Every eligible q is prime to ac. If q does not divide B, the smooth quotient at v is isogenous over F&#95;q to the gth power of an ordinary elliptic curve of trace 2ε(v), where g=&#91;K:Q&#93;. The signed original residual extension is nonsplit there at every coefficient prime. Consequently the stated unit test forces q to divide B. For each fixed d,e, infinitely many eligible pairs with unbounded p occur in each of the four sign classes for q; the extra unit test is not asserted in this supply result.

**Argument**

All coefficient places give the exact trace. Its Frobenius discriminant has p-valuation one, which excludes the split cusp centralizer as well as the cusp eigenline exchange. At a smooth place the digit product on two lattices is −(q−1)/p modulo p. Counting large prime factors of q−1 in a fixed progression proves the auxiliary supply.

**Why it mattered in the search**

This eliminates both outside-base placements of q for unbounded eligible exponents. It gives two ways to certify an even-base divisor, either by the unit test or by excluding the required smooth isogeny class.

**What this argument left unresolved**

A smooth fibre in the required isogeny class with nonzero unit evaluation is the surviving possibility. No unbounded supply of eligible q passing either sufficient divisor test has been shown. A forced divisor still needs the classical forbidden Frobenius for the actual coefficients.

**Possible sources in related files** · [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S104](../sources/s076.md#s104) [S138](../sources/s076.md#s138) [S249](../sources/s226.md#s249) [S256](../sources/s226.md#s256) [S297](../sources/s226.md#s297) [S298](../sources/s226.md#s298) [S542](../sources/s526.md#s542) [S782](../sources/s751.md#s782) [S798](../sources/s751.md#s798) [S810](../sources/s751.md#s810) [S818](../sources/s751.md#s818)

[Read the note](../../proofs/ExactTracePrimes.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/exact-trace-excludes-outside-cusps.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ExactTracePrimes.md](../../proofs/ExactTracePrimes.md) — Good reduction and horizontal Frobenius at either outer cusp, the two integral digits on the geometric and adjacent lattices, the unit criterion, the isomorphism of the full Euler quotients, and the fixed-progression prime supply.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.exact_trace_euler_swap` — Both rational factors interchange and invert under the change (t,x) to (1/t,tx) on the smooth Euler chart.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.exact_trace_adjacent_digits` — The exact determinant identity fixes the signed product of the two off-diagonal digits modulo a uniformizer. The geometric hypotheses have written proofs.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [Must both outside primes divide the even base when its exponent grows?](support.md#both-outside-primes-divide-the-even-base-at-large-exponents)

**Extends**

- [Can an exact trace force a prime congruent to one into the even base?](traces.md#exact-trace-forced-base-prime)

<a name="exact-trace-forced-base-prime"></a>

### Can an exact trace force a prime congruent to one into the even base?

- **Setting** · Fix distinct primes d,e≥7. Consider a primitive signed equality a^d+c^e=B^p with ac nonzero, B&gt;1 even and prime p. All prime divisors and multiplicities are free.
- **Additional condition** · Test auxiliary primes q outside 2dep of residue degree one in Q(ζ&#95;d)^+ Q(ζ&#95;e)^+, with q≡1 modulo p and 2√q+2&lt;p. Existence in the required range or in a specified forbidden set is a separate question.
- **Input** · Above a pair-dependent ineffective cutoff for p, the full plus system in an ordering supplied by the equality is residually reducible at every coefficient prime above p. At a good place of norm Q its signed trace is Q+1 modulo p in the ring of integers of the real multiplication field, with all conjugates of absolute value at most 2√Q. [ToricIsogenyHeight.md](../../proofs/ToricIsogenyHeight.md#forced-primes-up-to-the-square-of-the-exponent)

**Proposed statement left undecided**

For a family of admissible (d,e,p,q) with unbounded p, every locally primitive reduction with q not dividing B and all three prescribed powers fails to have signed trace 2 in every ordering that could supply residual reducibility. In that family the equation and residual reducibility force q to divide B.

**What was tried**

At q not dividing B the signed trace s is 2 modulo p and every conjugate of (s−2)/p has absolute value below one. Test the exact value s=2 on all locally admissible reductions, including when an outside base is divisible by q. Look for a criterion over varying exponents or a family of compatible reductions that sets its limit.

**Why it mattered in the search**

This would force a divisor in the residue class used by the classical Frey obstruction. Excluding the equality also requires a distinct witness at the even exponent and membership of this same q in its coefficient-dependent forbidden set.

**What this argument left unresolved**

There are unbounded eligible pairs for every fixed d,e. It remains to prove that in an unbounded family the actual smooth curve misses the required isogeny class for every parameter, or that qualifying short primes kill the forward unit space. The distinct witness at the even exponent is now guaranteed for large p, including Wieferich p. The same forced q would still have to belong to the coefficient- and witness-dependent classical forbidden set. The unrestricted-multiplicity cutoff is ineffective.

**Possible sources in related files** · [S033](../sources/s001.md#s033) [S089](../sources/s076.md#s089) [S099](../sources/s076.md#s099) [S103](../sources/s076.md#s103) [S111](../sources/s076.md#s111) [S116](../sources/s076.md#s116) [S138](../sources/s076.md#s138) [S157](../sources/s151.md#s157) [S171](../sources/s151.md#s171) [S177](../sources/s151.md#s177) [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S268](../sources/s226.md#s268) [S297](../sources/s226.md#s297) [S298](../sources/s226.md#s298) [S331](../sources/s301.md#s331) [S453](../sources/s451.md#s453) [S457](../sources/s451.md#s457) [S459](../sources/s451.md#s459) [S466](../sources/s451.md#s466) [S590](../sources/s526.md#s590) [S591](../sources/s526.md#s591) [S604](../sources/s601.md#s604) [S618](../sources/s601.md#s618) [S696](../sources/s676.md#s696) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S768](../sources/s751.md#s768) [S769](../sources/s751.md#s769) [S772](../sources/s751.md#s772) [S779](../sources/s751.md#s779) [S810](../sources/s751.md#s810) [S818](../sources/s751.md#s818) [S837](../sources/s826.md#s837)

[Read the note](../../proofs/ExactTracePrimes.md) · [Computation (supporting steps)](../../scripts/verify_exact_trace_prime.py) · [Source record (JSON)](../records/exact-trace-forced-base-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ToricIsogenyHeight.md](../../proofs/ToricIsogenyHeight.md#forced-primes-up-to-the-square-of-the-exponent) — The existing distance inequality cannot force q≡1 modulo p, for which Q+1 is 2 modulo p. Its good-reduction statement and bound at all coefficient primes supply the exact-trace test.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#what-the-equality-supplies-at-two-places) — Every prime in the forbidden set is 1 modulo p. The local comparison also depends on the extracted coefficients and the retained witness.
- **Written argument · support** · [ExactTracePrimes.md](../../proofs/ExactTracePrimes.md#which-smooth-parameters-the-powers-permit) — The two orderings have isomorphic full Euler quotients. Every finite list of smooth parameters lifts to one exact positive integer three-power sum with dyadic primitivity and unit coordinates at the prescribed primes. It has common factors elsewhere. Only a smooth fibre in the specific ordinary elliptic-power isogeny class can survive.
- **Computation · support** · [verify_exact_trace_prime.py](../../scripts/verify_exact_trace_prime.py) — Only 267 passes character 1. Character 2 gives 240 there, contradicting the required 4. Both values at 267 are checked independently by direct sums. This is a local obstruction under the residual comparison. The unconditional cutoff at p=107 has not been verified.
  - d=7, e=23, p=107, q=643, all 641 smooth residues and the first two primitive deck characters over F&#95;(643²) as needed.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_exact_trace_prime.py
```

</details>

**Uses**

- [Must both outside primes divide the even base when its exponent grows?](support.md#both-outside-primes-divide-the-even-base-at-large-exponents)

**See also**

- [Can the explicit superelliptic height bound contradict the cubic growth of the even base?](modular.md#even-base-superelliptic-height-comparison)
- [Can all eligible exponents fail the prime-divisor test at once?](modular.md#simultaneous-singleton-witnesses)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="inverse-trace-on-the-relative-unit-group"></a>

### How many relative units in one field can have the prescribed inverse trace?

- **Setting** · Any degree m≥2 extension J/K of number fields, all places of J over a finite set of K-places containing infinity, and any nonzero prescribed trace c and norm n in K. The binomial case has c=m and n=1.
- **Additional condition** · For the ordinary-unit rank bound fix every finite valuation. For the coset version impose membership in one coset of a rank r′ multiplicative subgroup.

**Conclusion under these assumptions**

At most exp((6m)^(3m)(r+1)) allowed units z have trace of z⁻¹ equal to c and norm n, where r is the difference of the two place counts. With all finite valuations fixed use only infinite places. For the trace alone on one coset use r′.

**Argument**

Average every subsum over the normal closure. Apply the quantitative linear equation theorem to tuples of conjugates in the norm kernel.

**Why it mattered in the search**

Rules out an infinite fixed-field family preserving the exact inverse trace even if one uses the whole relative unit group.

**What this argument left unresolved**

The bound is per field and counts candidates without bounding their heights.

**Sources cited in the record** · [S225](../sources/s151.md#s225)

[Read the note](../../proofs/InverseTraceCount.md) · [Source record (JSON)](../records/inverse-trace-on-the-relative-unit-group.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [InverseTraceCount.md](../../proofs/InverseTraceCount.md) — General coset bound, relative ranks, and specialization to the degree-seven control with rank 18 after fixing valuations.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/math/0409604#page=2>) — Evertse, Schlickewei and Schmidt, Theorem 1.1 for nondegenerate tuples in a multiplicative group of finite rank.

</details>

**Uses**

- [Which degree-m trace and unit data use the mth-power companion on the irrational cubic branch?](cubic-units.md#cubic-trace-unit-and-ramification)

**Extends**

- [Do the fixed ambient regulators, finite valuations and bounded power depth bound the normalized covolume of one trace orbit?](traces.md#fixed-field-controls-for-the-orbit-regulator)

<a name="inverse-trace-count-on-one-unit-line"></a>

### How many integer exponents on one fixed relative unit line preserve the inverse trace, and can a computable power isolate zero?

- **Setting** · Irrational real α with α³=εU^a, K=Q(ζ₃,α), A=(V−ζ₃α)/(V−α), x^m=A for prime m&gt;3, J=K(x), L=J(ξ&#95;m), u=(1−A)/(1−x)^m. Norm one and inverse trace m follow algebraically without the companion power.
- **Additional condition** · A is not an mth power in K. Take any nontorsion ordinary unit v in J of norm one to K and a place of L unramified over p&gt;m+1 of residue size q. Test z&#95;t=u v^t for all integer t. The square control 17³+2⁷=71² relaxes the label on U to 2.

**Conclusion under these assumptions**

Tr&#95;{J/K}(z&#95;t^−1)=m occurs at most m times per residue class modulo q−1 and at most m(q−1) times overall, uniformly in v. A computable power depending on v isolates t=0. At the square control q=211 gives 7 per class and 1470 overall. At the same control the place over 2 improves the total bound to 434.

**Argument**

Prime cyclic shifts give independent conjugates modulo the norm relation. Interpolate on principal units and use the moment recurrence and Strassmann. Baker–Brumer gives a nonzero derivative at zero and hence an effective isolating step. At 2 enumerate the two free residue logs and use the vanishing sum of slopes to bound the eighth coefficient.

**Why it mattered in the search**

Norm and finite valuations persist on the entire line and any finite congruences can be preserved on a subprogression. The inverse trace supplies an additional sparsity condition on these controls for the missing-root branch.

**What this argument left unresolved**

The count gives no exponent size or height bound and does not count the full relative unit group. No Beal case is excluded.

**Possible sources in related files** · [S296](../sources/s226.md#s296) [S673](../sources/s601.md#s673)

[Read the note](../../proofs/InverseTraceLine.md) · [Computation (supporting steps)](../../scripts/verify_inverse_trace_line.py) · [Source record (JSON)](../records/inverse-trace-count-on-one-unit-line.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [InverseTraceLine.md](../../proofs/InverseTraceLine.md) — All specified fixed fields, directions and integer exponents. Includes construction from a supplied unit, dependence on local precision, and the relaxed square control. Includes the dyadic interpolation and its use of the exact enumeration.
- **Computation · support** · [verify_inverse_trace_line.py](../../scripts/verify_inverse_trace_line.py) — Checks extraction obstruction, split place, lifted norm and trace, recurrence, factorial depths and dominance. No global unit basis computed.
  - Three cubic residues at 211, all seven roots at the split choice modulo 211³, and one synthetic zero-sum slope tuple through moment 512.
- **Computation · support** · [verify_inverse_trace_line.py](../../scripts/verify_inverse_trace_line.py) — Verifies the residue field, weights and maxima 1,3,3,7,9,31 over the six possible periods. These are necessary residue conditions only.
  - All 63² residue log pairs at the specified dyadic place and factorial inequalities through degree 512.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_inverse_trace_line.py
```

</details>

**Extends**

- [Which degree-m trace and unit data use the mth-power companion on the irrational cubic branch?](cubic-units.md#cubic-trace-unit-and-ramification)

**See also**

- [How deep a power modulo torsion can the single conjugate quotient of the norm-one unit be on the irrational cubic missing-root branch?](cubic-units.md#rank-one-exponent-of-the-cubic-unit-ratio)

<a name="joint-trace-class-and-size-barrier"></a>

### What size and field conditions does the joint Frobenius test actually impose?

- **Setting** · A primitive positive reduced equality has an even term B^p, p≥5 prime. The classical trace restriction allows arbitrary other labels and either placement. For the Euler result write a^d+c^e=B^p with signed a,c, distinct primes d,e≥7 fixed, and p sufficiently large for d,e. All multiplicities are free.
- **Additional condition** · Test rational q outside 2dep with q≡1 modulo p, degree one in K, unit splitting at one v|q and classical trace outside ±2 on unramified E&#91;p&#93;. The optimal residue has (q−1)/p≡(p−1)/2 modulo p. The control family fixes any finite prime range and relaxes exactly the simultaneous requirement of three global powers and primitivity; it assumes no global Euler reducibility.
- **Input** · The classical p-torsion has full image. At every coefficient prime over p, the signed original geometric Euler lattice in the supplied ordering is an extension of the trivial character by the cyclotomic character with class in the span of K's units away from 2de. K is the compositum of the real dth and eth cyclotomic fields. [ExactTracePrimes.md](../../proofs/ExactTracePrimes.md#a-divisor-criterion-from-the-actual-lattice)

**Conclusion under these assumptions**

Unit splitting gives the signed Euler trace congruence modulo p² if q misses B. A joint prime with dist(q+1,p²Z)&gt;2√q would force and forbid q|B. The best possible ceiling is (p²−p+4)²/16. The congruence, unit splitting and classical trace prescriptions have a simultaneous positive-density Frobenius set for the single actual Frey field. Across primitive two-outside-power controls the least prime in these classes is unbounded even for fixed d,e,p and all finite local pth-power contacts on the even term.

**Argument**

Use det(1−S)=p²det A when S=1+pA on every original lattice. Compute the optimal cyclotomic digit. Kummer duality separates μ&#95;(p²) from the unit radicals, and perfectness of SL₂ separates the actual elliptic field. Compare the exact degree and tame ramification with effective Chebotarev. Construct locally primitive controls at every prime in a prescribed interval by CRT and preserve their classical field under a common square rescaling.

**Why it mattered in the search**

This reduces the proposed large-p contradiction to a short-prime assertion about one specialized field, without a retained witness or a pairing comparison. It rules out deriving that assertion solely from the classical image and the local contacts modeled by the controls.

**What this argument left unresolved**

Qualitative compatibility supplies no upper bound within the Euler range for a genuine primitive three-power equality. The control proves a limitation for its larger class, not nonexistence of a small prime for a counterexample. The other signatures and all exponents below the ineffective pair cutoff remain open in this comparison.

**Possible sources in related files** · [S103](../sources/s076.md#s103) [S109](../sources/s076.md#s109) [S290](../sources/s226.md#s290) [S297](../sources/s226.md#s297) [S298](../sources/s226.md#s298) [S429](../sources/s376.md#s429) [S725](../sources/s676.md#s725) [S728](../sources/s676.md#s728) [S810](../sources/s751.md#s810) [S818](../sources/s751.md#s818)

[Read the note](../../proofs/JointTracePrime.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_joint_trace_control.py) · [Source record (JSON)](../records/joint-trace-class-and-size-barrier.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [JointTracePrime.md](../../proofs/JointTracePrime.md) — Covers classical multiplicative Frobenius in either placement, signed Euler integral trace, all field intersections and the density, the exact size ceiling and the CRT obstruction on actual classical Frey curves. The control tracks the failed global condition in each presentation.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.joint_frobenius_trace_square` — Checks the rank-two matrix determinant and trace identity over any commutative ring.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.joint_frobenius_largest_digit` — Checks the sharp maximum distance for q≡1 mod p and the optimizing digit when p=2n+1≥5.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.radical_scaled_power_sum` — The existing identity verifies the common rescaling giving all three global powers. The written proof chooses an even scaling exponent, proves local primitivity in the tested range and identifies the isomorphic Frey curve.
- **Computation · support** · [verify_joint_trace_control.py](../../scripts/verify_joint_trace_control.py) — Constructs the two primitive sums and checks all contacts with exact integers, including the residual characteristic. All 20 primes congruent to one modulo 13 in that range therefore have the multiplicative trace. This tests the construction, without applying a Diophantine cutoff.
  - Both even-term placements, d=11, e=7, p=13, all 251 primes below the sharp ceiling 1600, outside witness 1601 and failed global power at 1607.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
python3 -B scripts/verify_joint_trace_control.py
```

</details>

**Uses**

- [Where can a small prime congruent to one divide the three bases?](traces.md#exact-trace-excludes-outside-cusps)
- [Which residual Galois images can occur on the classical Frey curve?](division.md#full-galois-image-for-the-classical-frey-curve)

**Extends**

- [Can the two Frobenius traces force and forbid the same prime divisor?](traces.md#one-prime-for-both-frobenius-traces)

<a name="one-prime-for-both-frobenius-traces"></a>

### Can the two Frobenius traces force and forbid the same prime divisor?

- **Setting** · Start with a primitive positive three-power equality. When the unique even term is B^p for prime p≥5, let E be its normalized classical Frey curve. Study the even term in either placement.
- **Additional condition** · Seek an unramified prime q for E&#91;p&#93;, outside 2dep, of residue degree one in K with q≡1 modulo p. The proposed comparison requires all U to become pth powers at a place over q, the trace on E&#91;p&#93; to lie outside {2,−2}, and the distance of q+1 from p²Z to exceed 2√q. Existence with these conditions is the question.
- **Input** · The full-image theorem applies to E&#91;p&#93;. At every odd q≠p dividing B, E&#91;p&#93; is unramified with trace ±(q+1) modulo p because the discriminant valuation is divisible by p. [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#what-the-equality-supplies-at-two-places)
- **Input** · For distinct primes d,e≥7 and a sufficiently large even-term exponent p depending on d,e, a primitive signed a^d+c^e=B^p supplies a residually reducible Euler ordering at all coefficient primes above p. Its twisted geometric extension comes from the units U of K=Q(ζ&#95;d)^+Q(ζ&#95;e)^+ away from the places over 2de. [ExactTracePrimes.md](../../proofs/ExactTracePrimes.md#a-divisor-criterion-from-the-actual-lattice)

**Proposed statement left undecided**

For each fixed pair of distinct primes d,e≥7, every putative equality in the stated sufficiently-large-p range supplies at least one q satisfying the joint conditions. Such a q would simultaneously force q|B on the Euler representation and q∤B on the actual classical Frey representation.

**What was tried**

Check whether splitting the geometric extension gives identity modulo p at every coefficient place if q misses B. Use det(1−Frobenius) to test a signed trace congruence modulo p² and compare it with the Weil bound. Test compatibility of the unit splitting, the q residue modulo p² and the classical trace in the field of the actual E&#91;p&#93;. Separate existence of a Frobenius class from the required bound for its least prime. Identify any dependence on the outside bases.

**Why it mattered in the search**

A proof would exclude all sufficiently large p for each such outside pair. Other outside labels and the exponents below the pair-dependent threshold still require arguments. The classical test itself applies whenever an even term has prime exponent p≥5.

**What this argument left unresolved**

For a genuine equality, obtain a unit-splitting prime with the required trace on its actual E&#91;p&#93; and dist(q+1,p²Z)&gt;2√q. Even in the optimal residue this needs q&lt;(p²−p+4)²/16. No estimate here forces one that small. The control lacks the simultaneous global power and primitivity that distinguish the Beal case. The arbitrary-multiplicity threshold remains ineffective and depends on d,e.

**Possible sources in related files** · [S023](../sources/s001.md#s023) [S089](../sources/s076.md#s089) [S099](../sources/s076.md#s099) [S103](../sources/s076.md#s103) [S109](../sources/s076.md#s109) [S138](../sources/s076.md#s138) [S157](../sources/s151.md#s157) [S182](../sources/s151.md#s182) [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S290](../sources/s226.md#s290) [S297](../sources/s226.md#s297) [S298](../sources/s226.md#s298) [S331](../sources/s301.md#s331) [S429](../sources/s376.md#s429) [S453](../sources/s451.md#s453) [S457](../sources/s451.md#s457) [S459](../sources/s451.md#s459) [S466](../sources/s451.md#s466) [S542](../sources/s526.md#s542) [S590](../sources/s526.md#s590) [S618](../sources/s601.md#s618) [S658](../sources/s601.md#s658) [S659](../sources/s601.md#s659) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S731](../sources/s676.md#s731) [S768](../sources/s751.md#s768) [S772](../sources/s751.md#s772) [S786](../sources/s751.md#s786) [S793](../sources/s751.md#s793) [S798](../sources/s751.md#s798) [S810](../sources/s751.md#s810) [S818](../sources/s751.md#s818) [S822](../sources/s751.md#s822) [S837](../sources/s826.md#s837)

[Read the note](../../proofs/JointTracePrime.md) · [Source record (JSON)](../records/one-prime-for-both-frobenius-traces.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ExactTracePrimes.md](../../proofs/ExactTracePrimes.md#a-divisor-criterion-from-the-actual-lattice) — At the earlier short primes, a split geometric unit class contradicts exact trace two when q misses the even base. The argument keeps the original integral lattice.
- **Written argument · support** · [EulerPeriodTest.md](../../proofs/EulerPeriodTest.md#where-the-unit-comparison-stops) — The cyclotomic digit modulo p² and the splitting of units can be compared in the earlier Kummer construction. That construction does not bound the prime or prescribe its classical trace.
- **Written argument · support** · [JointTracePrime.md](../../proofs/JointTracePrime.md#the-joint-frobenius-class-and-its-size) — The single actual Frey field is disjoint over Q(μ&#95;p) from the solvable unit and second cyclotomic field. The joint class has positive density. Even the cyclotomic discriminant contribution in this compositum makes the cited ERH upper expression exceed the optimal Euler ceiling. Ramification at the actual retained outside primes adds an explicit term.
- **Written argument · support** · [JointTracePrime.md](../../proofs/JointTracePrime.md#how-far-the-least-prime-can-move-on-controls) — For any finite prime range the two outside powers can be exact on a primitive sum whose actual full classical image has no required trace in that range. The even term is locally a pth power at all those primes. In the globally three-power presentation on the same curve, a common factor remains outside the range.

</details>

**Uses**

- [Where can a small prime congruent to one divide the three bases?](traces.md#exact-trace-excludes-outside-cusps)

**Extends**

- [Can an exact trace force a prime congruent to one into the even base?](traces.md#exact-trace-forced-base-prime)

**See also**

- [Which residual Galois images can occur on the classical Frey curve?](division.md#full-galois-image-for-the-classical-frey-curve)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="double-log-height-for-both-cube-bases"></a>

### Can the double logarithm at each cube base be obtained even when three divides the other base?

- **Setting** · Pairwise coprime signed integers U,V,Z of absolute value greater than one satisfy V³−U³=Z^m with prime m≥5. H is the largest absolute term.
- **Input** · The logarithm of m is at most 900(log rad |U|+log 3) and likewise for V. [PrimeDegreeLattice.md](../../proofs/PrimeDegreeLattice.md#exponent-bound)

**Conclusion under these assumptions**

log log H≤2^25 min(log rad |U|,log rad |V|) for either sign of any base, including 3|Z.

**Argument**

At the prime over three the conjugate Eisenstein factors have equal valuation. Extract only their ratio, use its norm one and the quadratic estimate, then swap bases.

**Why it mattered in the search**

Complements the double-logarithm bounds for higher equal odd prime exponents below a larger prime. No claim of excluding the two-cube signature.

**What this argument left unresolved**

The cube supports can grow. The estimate does not supply an absolute height bound or a proof of Beal.

**Possible sources in related files** · [S014](../sources/s001.md#s014) [S150](../sources/s076.md#s150) [S206](../sources/s151.md#s206) [S560](../sources/s526.md#s560) [S626](../sources/s601.md#s626) [S627](../sources/s601.md#s627)

[Read the note](../../proofs/QuadraticPhases.md#two-cubes-including-a-target-divisible-by-three) · [Computation (supporting steps)](../../scripts/verify_quadratic_phases.py) · [Source record (JSON)](../records/double-log-height-for-both-cube-bases.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuadraticPhases.md](../../proofs/QuadraticPhases.md#two-cubes-including-a-target-divisible-by-three) — All signed placements in (8), relying on principality of the Eisenstein integers and the exponent bound.
- **Computation · support** · [verify_quadratic_phases.py](../../scripts/verify_quadratic_phases.py) — 855 local phase tests, 2143 inversion and trace product identities, 27935 dihedral class models with repetitions and the two final numerical margins. Only the written proofs establish the number-field bounds.
  - m=5,7,11,13,17,19,23. First three primes q=1 mod m for each. All m phases with q-adic perturbations of depth 1,2,3 and every nonzero residue outside the mth roots. All triples over F&#95;m specifying a class functional modulo the constant vector.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_quadratic_phases.py
```

</details>

**Uses**

- [Can a quadratic norm-one element whose mth power approaches one be bounded with only a logarithmic cost for m?](traces.md#two-stage-height-for-quadratic-norm-one-powers)
- [Can the cubic exponent cutoff be extended to four and all odd prime degrees with log m bounded linearly in k times d+log k?](binomial.md#prime-exponent-cutoff-in-reduced-degrees)

**See also**

- [For two equal prime labels, must a conjugate pair of differences have unequal valuations on each base?](binomial.md#asymmetric-coincidences-at-equal-exponents)
- [Does a uniform double logarithm follow for two equal prime labels at least five with no extraction assumption?](traces.md#equal-prime-labels-without-global-extraction)

<a name="double-log-height-through-quartic-rank-two"></a>

### Does one relation beyond the product among the four quartic factors suffice for a double logarithm?

- **Setting** · Primitive positive sum of nonunit powers V⁴−εN=δZ^m with N=U^a, signs ε,δ, a four or an odd prime and m≥5 prime. Put d=log rad U, H=max(V⁴,N,Z^m), α⁴=εN, K=Q(i,α), E=Q(α²), F&#95;j=V−i^j α and r the dimension of their span modulo mth powers in K.
- **Additional condition** · The dimension r is at most two. Only the bound r≤3 follows here from the product.
- **Input** · N is nonsquare, K has the full dihedral action, and r≤1 gives log log H≤2^16 d. [QuarticPairs.md](../../proofs/QuarticPairs.md#statement)
- **Input** · log m≤1200(d+log 4) in any placement. [PrimeDegreeLattice.md](../../proofs/PrimeDegreeLattice.md#exponent-bound)

**Conclusion under these assumptions**

Under r≤2, log log H≤2^25 d. The ratio (V²−α²)/(V²+α²) is an mth power in E exactly at r=0,2. For ε=−1 and odd Z the bound applies whenever m does not divide the class number of E.

**Argument**

Decompose the dihedral representation, extract the alternating ratio in E and apply the quadratic estimate. Test the remaining obstruction by ideal and unit classes or the dyadic valuations.

**Why it mattered in the search**

The rank-two case has no pair of matching classes. This gives the desired height scale there without a restriction on the distribution of the radical.

**What this argument left unresolved**

At r=3 the quadratic ratio is a nonpower. No bound linear in d is obtained here throughout that case.

**Possible sources in related files** · [S014](../sources/s001.md#s014) [S150](../sources/s076.md#s150) [S206](../sources/s151.md#s206) [S560](../sources/s526.md#s560) [S626](../sources/s601.md#s626) [S627](../sources/s601.md#s627)

[Read the note](../../proofs/QuadraticPhases.md#the-quartic-cases-through-dimension-two) · [Computation (supporting steps)](../../scripts/verify_quadratic_phases.py) · [Source record (JSON)](../records/double-log-height-through-quartic-rank-two.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuadraticPhases.md](../../proofs/QuadraticPhases.md#the-quartic-cases-through-dimension-two) — All r≤2 with the stated signed equation. Includes the class test for odd targets, the even-target implication r=3 and the prior result for r≤1.
- **Computation · support** · [verify_quadratic_phases.py](../../scripts/verify_quadratic_phases.py) — 855 local phase tests, 2143 inversion and trace product identities, 27935 dihedral class models with repetitions and the two final numerical margins. Only the written proofs establish the number-field bounds.
  - m=5,7,11,13,17,19,23. First three primes q=1 mod m for each. All m phases with q-adic perturbations of depth 1,2,3 and every nonzero residue outside the mth roots. All triples over F&#95;m specifying a class functional modulo the constant vector.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_quadratic_phases.py
```

</details>

**Uses**

- [Can a quadratic norm-one element whose mth power approaches one be bounded with only a logarithmic cost for m?](traces.md#two-stage-height-for-quadratic-norm-one-powers)
- [Can the cubic exponent cutoff be extended to four and all odd prime degrees with log m bounded linearly in k times d+log k?](binomial.md#prime-exponent-cutoff-in-reduced-degrees)
- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)

**Extends**

- [Does a single pair of quartic factors in one power class suffice to remove the larger exponent from the double logarithm?](quartic.md#double-log-height-from-opposite-quartic-factors)

<a name="two-stage-height-for-quadratic-norm-one-powers"></a>

### Can a quadratic norm-one element whose mth power approaches one be bounded with only a logarithmic cost for m?

- **Setting** · Any quadratic field E, x in E of rational norm one and any prime m≥5 with x^m≠1. S₀ is any finite set of rational primes containing those below positive valuations of 1−x^m. The denominator is unrestricted.

**Conclusion under these assumptions**

For absolute logarithmic height h, log(1+h(x))≤8192(log(2m|Δ&#95;E|)+∑&#95;{q∈S₀} log q).

**Argument**

Partition the nonidentity roots of unity by quadratic character. Compare their quotient at one to control all primes where x reduces to one. Absorb those depths into a single rational coefficient before comparing to a nonidentity root using the opposite set of factors. Only primes admitting order m and m itself contribute to the group rank.

**Why it mattered in the search**

Provides a double logarithm of the required form when the power equation supplies one such root with controlled discriminant, numerator support and log m.

**What this argument left unresolved**

The root is assumed to lie in the quadratic field. There is no uniform estimate here for an arbitrary degree-m extension containing it.

**Sources cited in the record** · [S206](../sources/s151.md#s206) [S626](../sources/s601.md#s626) [S627](../sources/s601.md#s627)

[Read the note](../../proofs/QuadraticPhases.md#a-bound-for-one-quadratic-root) · [Computation (supporting steps)](../../scripts/verify_quadratic_phases.py) · [Source record (JSON)](../records/two-stage-height-for-quadratic-norm-one-powers.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuadraticPhases.md](../../proofs/QuadraticPhases.md#a-bound-for-one-quadratic-root) — Equations (1) through (6), including exact coincidences, torsion values, primes over m and both archimedean types.
- **Computation · support** · [verify_quadratic_phases.py](../../scripts/verify_quadratic_phases.py) — 855 local phase tests, 2143 inversion and trace product identities, 27935 dihedral class models with repetitions and the two final numerical margins. Only the written proofs establish the number-field bounds.
  - m=5,7,11,13,17,19,23. First three primes q=1 mod m for each. All m phases with q-adic perturbations of depth 1,2,3 and every nonzero residue outside the mth roots. All triples over F&#95;m specifying a class functional modulo the constant vector.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=11>) — Győry, Lemmas 1 and 2 and Proposition 5 for the regulator, generator heights and logarithmic form.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/2418/>) — Correction to the sign in Proposition 5.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=7>) — Bérczes et al., Lemma 3.1 on the ordinary regulator and class number.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_quadratic_phases.py
```

</details>

**See also**

- [What must arbitrary generators containing a power of one trace quotient pay in height?](division.md#small-groups-for-one-trace-quotient)
- [Does a single pair of quartic factors in one power class suffice to remove the larger exponent from the double logarithm?](quartic.md#double-log-height-from-opposite-quartic-factors)

<a name="a-divisor-test-for-simultaneous-powers"></a>

### Can a square-free part of an odd summand rule out divisibility of the other base?

- **Setting** · Use a primitive positive (F a²)^r+B^p=2^n with F&gt;1 odd square-free, p odd prime, r≥3 odd, n≥3 and B&gt;1.

**Conclusion under these assumptions**

For each fixed F,p there is a computable square-free M(F,p) coprime to 2Fp which cannot divide B, for both parities of n. One may take 631 for F=5 and p=7.

**Argument**

Use the real quadratic norm factorization to identify a nonzero power class and choose primes to detect every such class.

**Why it mattered in the search**

This excludes base divisibility patterns at all heights with the stated square-free part and both original powers.

**What this argument left unresolved**

The divisors depend on F and p. A general counterexample may avoid them or have a different right base.

**Possible sources in related files** · [S463](../sources/s451.md#s463) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727)

[Catalogue entry](../../research/catalogue/part-09.md#a-divisor-test-for-simultaneous-powers) · [Related note](../../proofs/RealQuadraticTraces.md) · [Source record (JSON)](../records/a-divisor-test-for-simultaneous-powers.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RealQuadraticTraces.md](../../proofs/RealQuadraticTraces.md) — For each fixed F,p there is a computable square-free M(F,p) coprime to 2Fp which cannot divide B, for both parities of n. One may take 631 for F=5 and p=7.

</details>

<a name="trace-quotient-with-restricted-prime-support"></a>

### Can the trace quotient avoid paying the degree m at every prime of the selected base?

- **Setting** · Primitive positive sum in nonunit terms V^k−εN=δZ^m in any placement with N=U^a and independently reduced labels, m&gt;k prime. Put H=max(N,V^k,Z^m), d=log rad U, W=∏q over q|N with k∤v&#95;q(N), K=Q(ζ,α), α^k=εN, ζ primitive of order k, b=&#91;K:Q&#93;.
- **Additional condition** · For j=1 or 2, (V−ζ^j α)/(V−α) is not an mth power in K.
- **Input** · The smaller-group inequality applies to any nontorsion generators spanning the same trace quotient up to torsion. [SmallTraceGroups.md](../../proofs/SmallTraceGroups.md#what-a-smaller-group-must-supply)

**Conclusion under these assumptions**

log log H ≤ 2^13 b(d+m log(kmW)). Primes removed from the radicand by kth powers are charged without the multiplier m in the d term.

**Argument**

Divide the trace unit by a base-field factor before taking the conjugate quotient. Over U outside km only the unique lift of one contributes to the normalized representative. Bound the remaining regulator with field ramification over kmW.

**Why it mattered in the search**

When W=1 the new bound reduces the large-label cost to m log(km) inside a linear expression. This permits a prime count to absorb it for equal labels.

**What this argument left unresolved**

The term m log W persists when most of the radical survives in the field. No general bound for m log m in terms of d follows here.

**Possible sources in related files** · [S150](../sources/s076.md#s150) [S623](../sources/s601.md#s623) [S626](../sources/s601.md#s626)

[Read the note](../../proofs/RestrictedTraceSupport.md) · [Computation (supporting steps)](../../scripts/verify_projected_phases.py) · [Source record (JSON)](../records/trace-quotient-with-restricted-prime-support.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RestrictedTraceSupport.md](../../proofs/RestrictedTraceSupport.md) — Entire stated missing-root branch including places above k and m, exact pole support, generator heights and recovery.
- **Computation · support** · [verify_projected_phases.py](../../scripts/verify_projected_phases.py) — 291 finite-field quotient identities and constant transfers. Local and global degree arguments are written.
  - Nonzero field elements with x^m≠1 for (m,q)=(5,31),(7,211),(7,71) and the stated numerical margins.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_projected_phases.py
```

</details>

**Uses**

- [What must arbitrary generators containing a power of one trace quotient pay in height?](division.md#small-groups-for-one-trace-quotient)

**Extends**

- [Can the degree-m trace unit save a factor m in the double logarithm for the larger companion exponent?](traces.md#linear-companion-cost-from-conjugate-trace-units)

<a name="seventh-unit-solution-from-the-three-integer-roots"></a>

### Do the three integer roots force a seventh solution of the same unit equation?

- **Setting** · Take a primitive positive equality X=A^r, Y=B^s, X+Y=H=C^u of nonunit whole powers, with the least reduced label (4 or an odd prime) on each term. All bases and prime supports are free. This includes a counterexample of least height. Write Γ=⟨−1,A,B,C⟩ inside the nonzero rationals and t=X/H.
- **Additional condition** · Ask for the additional pair when min(r,s,u)&gt;5. A smaller label already gives one bounded exponent. The question includes repeated and disjoint odd labels.
- **Input** · Beukers–Schlickewei, Theorem 1.1, bounds the number of ordered solutions to x+y=1 in the divisible hull of a subgroup of (C&#42;)² of rank d by 2^(8d+8). The rational group Γ² is contained in its divisible hull and has rank six. [webspace.science.uu.nl](<https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1>)

**Unproved target**

Every equality in the stated range forces a rational v with v,1−v in Γ such that v differs from each of t,1−t,1/t,1/(1−t),(t−1)/t,t/(t−1).

**Route considered**

Classify all signed Laurent identities using the free basis of the root extension, the cone scale and the three punctures on the parameter line. At one actual point test every signed rational power of a seed ratio that lies in Γ. Compare the maximum orders at every prime on the remaining generator, and use the full multiplicity condition and the sum/difference gcd at the exceptional indices. Normalize general unit pairs to primitive integer triples to identify the remaining implication.

**Why it mattered in the search**

This would yield a unit equation solution beyond the six rearrangements of the original equality. By itself it gives no exponent bound. An explicit lower bound on the number of distinct pairs in this same group tending effectively to infinity with the least label would give an absolute bound on one actual exponent. Bounding a second label and excluding any surviving equalities would remain.

**What this argument left unresolved**

For a base equal to 2 or for consecutive bases with the same label there is an extra orbit. With three distinct large labels and no base 2, all tested rational powers give exactly the seed six. A point-specific consecutive-unit relation or a second all-nonunit equality with three changed exponent ratios would still be needed in the unrestricted group. A seventh pair alone would leave any exponent cutoff open.

**Sources cited in the record** · [S682](../sources/s676.md#s682)

[Catalogue entry](../../research/catalogue/part-02.md#unit-solutions-in-the-group-generated-by-the-three-bases) · [Related note](../../proofs/RootUnitPairs.md) · [Source record (JSON)](../records/seventh-unit-solution-from-the-three-integer-roots.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-02.md](../../research/catalogue/part-02.md#unit-solutions-in-the-group-generated-by-the-three-bases) — The six rearrangements give distinct ordered pairs, and disjoint prime support gives rank three for the individual group, six for pairs. Applying the cited theorem gives a uniform upper bound of 2^56.
- **Reference** · [webspace.science.uu.nl](<https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1>) — Theorem 1.1 provides the rank-dependent upper bound for solutions in a subgroup of a two-dimensional multiplicative torus. It supplies no lower bound from an individual point.
- **Written argument · support** · [RootUnitPairs.md](../../proofs/RootUnitPairs.md#all-signed-laurent-identities) — Only the six rearrangements are monomial identities in all three roots. The linked generic theorem covers all positive exponent triples.
- **Written argument · support** · [RootUnitPairs.md](../../proofs/RootUnitPairs.md#all-signed-rational-powers-of-a-seed-ratio) — On the three signed ratio lines in Γ, the only extra orbits after rearrangement come from consecutive equally labelled bases or an actual base 2. The count is at most fifteen. The linked theorem separates the torsion count, root multiplicities and all dyadic exceptions.
- **Written argument · support** · [RootUnitPairs.md](../../proofs/RootUnitPairs.md#the-remaining-arithmetic-condition) — Outside these orbits, an extra pair must realize another primitive sum on disjoint powers of the generators. In an all-nonunit triple every pair of exponent coordinates must have a different ratio from the seed. The fixed-base controls have two genuine exponents and lack the third power.

</details>

**See also**

- [Would one primitive counterexample force polynomially many others?](strategy.md#primitive-counterexample-amplification)
- [How many primitive three-power equalities can occur up to a given height?](strategy.md#counting-primitive-equalities-by-height)
- [Can divisibility by the three whole bases bound one exponent at fixed squarefree part?](support.md#one-exponent-from-divisibility-by-the-three-bases)

<a name="six-laurent-identities-on-the-three-power-surface"></a>

### Which signed Laurent monomials in the three roots sum identically to one?

- **Setting** · For any positive integers r,s,u, work on the characteristic-zero torus surface a^r+b^s=c^u. All three coordinates are nonzero and the scale is free.
- **Additional condition** · Seek an identity of two Laurent monomials with integral exponents and individual coefficients +1 or −1, as functions on the surface. The integer-point question also permits relations holding at a particular point.

**Conclusion under these assumptions**

The six ordered rearrangements of (a^r/c^u,b^s/c^u) are all such identities, including when the original labels coincide.

**Argument**

Use the free basis indexed by the three exponent residues over the coordinate ring of x+y=h. Compare the independent cone scale. A nonconstant function of t=x/h for which f and 1−f are monomial units can have preimages of 0,1,∞ only among those three points. Normalize them and compare the distinct roots of t^d=1.

**Why it mattered in the search**

Rules out a universal seventh ordered pair from two fixed Laurent monomials on the root surface. An arithmetic relation may still hold after specializing to a primitive equality of three actual powers.

**What this argument left unresolved**

The ring identity classification does not classify the extra additive relations at an individual primitive integer point.

**Possible sources in related files** · [S005](../sources/s001.md#s005) [S006](../sources/s001.md#s006) [S234](../sources/s226.md#s234) [S255](../sources/s226.md#s255) [S316](../sources/s301.md#s316) [S682](../sources/s676.md#s682)

[Catalogue entry](../../research/catalogue/part-02.md#unit-solutions-in-the-group-generated-by-the-three-bases) · [Related note](../../proofs/RootUnitPairs.md) · [Source record (JSON)](../records/six-laurent-identities-on-the-three-power-surface.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RootUnitPairs.md](../../proofs/RootUnitPairs.md#all-signed-laurent-identities) — Classifies all signed integer-exponent monomial identities over the generic point, and explains why an identity on the positive real sheet also holds generically. There is no fixed-degree or bounded-monomial search.

</details>

**Extends**

- [Do the three integer roots force a seventh solution of the same unit equation?](traces.md#seventh-unit-solution-from-the-three-integer-roots)

**See also**

- [Would one primitive counterexample force polynomially many others?](strategy.md#primitive-counterexample-amplification)

<a name="unit-pairs-on-rational-powers-of-the-seed-ratios"></a>

### Which powers and roots of the six ratios give another ordered unit pair at the integer point?

- **Setting** · At any height, take a primitive positive equality in three nonunit powers A^r+B^s=C^u, with each reduced label four or an odd prime. Fix Γ=⟨−1,A,B,C⟩ in the rationals using exactly these generators. In particular take the least label on each term when testing the standing question.
- **Additional condition** · For this classification the first unit v is a signed rational power of a seed ratio inside Γ, meaning v^j=±w^i for a seed first coordinate w, j&gt;0, and integer i≠0. Torsion and rearrangements are counted separately. Ordinary point-specific solutions in Γ have no such restriction.
- **Input** · Zsigmondy's primitive divisor theorem realizes the indicated residue order except at index 2 with sum a power of two or (2,1,6). [doi.org](<https://doi.org/10.1007/BF01692444>)
- **Input** · The two consecutive nontrivial positive perfect powers are 8 and 9. [doi.org](<https://doi.org/10.1515/crll.2004.048>)

**Conclusion under these assumptions**

The six seed first coordinates are the entire positive-degree test except for M/N,N/M if equally labelled bases M=N+1 occur. Allowing torsion adds v=−1 exactly for an actual base 2. After taking all rearrangements the construction gives exactly 6+6&#91;equally labelled consecutive bases&#93;+3&#91;a base equals 2&#93; distinct ordered pairs. For any further all-nonunit primitive triple in the group, its exponent ratios differ from those of the seed on every pair of bases.

**Argument**

The primitive exponent vector on a pair of bases determines all permitted rational roots in Γ. The numerator of 1−v must be a whole nonnegative power of the remaining base. Compare the maximal residue orders on its full support symmetrically. The doubling ambiguity gives a primitive sum and difference which cannot both be powers of that base when the difference exceeds two. Resolve the small dyadic and unit factors and count the distinct orbits via primitive positive triples.

**Why it mattered in the search**

This supplies an actual extra orbit under the stated consecutive-root or base-2 condition. For three distinct labels and no base 2 the construction gives only the six seed pairs. Its uniform maximum of fifteen cannot grow with the least label. Universal existence of a seventh unrestricted pair remains open.

**What this argument left unresolved**

For a general counterexample, no second all-nonunit power triple on these bases and no unit-plus-product equality in these generators has been forced. Individual primes dividing a binomial cannot substitute for the required whole-base multiplicities.

**Sources cited in the record** · [S255](../sources/s226.md#s255) [S316](../sources/s301.md#s316)

[Catalogue entry](../../research/catalogue/part-02.md#unit-solutions-in-the-group-generated-by-the-three-bases) · [Related note](../../proofs/RootUnitPairs.md) · [Lean (supporting steps)](../../lean/RootUnitPairs.lean) · [Computation (supporting steps)](../../scripts/verify_root_unit_pairs.py) · [Source record (JSON)](../records/unit-pairs-on-rational-powers-of-the-seed-ratios.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RootUnitPairs.md](../../proofs/RootUnitPairs.md#all-signed-rational-powers-of-a-seed-ratio) — All signs, ratios and rational roots permitted by the actual group. Includes the exceptional indices, both placements for a consecutive-root pair, the torsion orbit, and the exact direct and rearranged counts.
- **Written argument · claim** · [RootUnitPairs.md](../../proofs/RootUnitPairs.md#the-remaining-arithmetic-condition) — Clearing denominators classifies the integer supports of any Γ-unit pair. Applies the ratio theorem to each pair of bases in a possible second all-nonunit triple. The 5^r+7^s controls have exact addition, two independently varying odd prime labels and dyadic height valuation two.
- **Lean · support** · [RootUnitPairs.lean](../../lean/RootUnitPairs.lean) `Beal.RootUnitPairs.primitive_ratio_line` — Integral saturation of a primitive ratio vector with a Bézout certificate.
- **Lean · support** · [RootUnitPairs.lean](../../lean/RootUnitPairs.lean) `Beal.RootUnitPairs.signed_gcd_dvd_two` — The gcd of the sum and difference of coprime positive numbers divides 2.
- **Lean · support** · [RootUnitPairs.lean](../../lean/RootUnitPairs.lean) `Beal.RootUnitPairs.common_base_difference_dvd_two` — When both signed factors are nonnegative powers of the same positive integer, the smaller factor divides two. Primitive-divisor inputs and the universal classification have written proofs.
- **Computation · support** · [verify_root_unit_pairs.py](../../scripts/verify_root_unit_pairs.py) — Exact fractions and division by whole generators give six, six and fifteen ordered pairs after rearrangement. In the shared 5,7 example the lower factor 12 and its complement both fail membership. All three controls lack a Beal exponent on the height.
  - The candidate indices of the written proof for exact sums 5^7+7^7, 5^7+7^11 and 2^7+3^7, taking each height as a single generator with label one.

Recorded checks from the repository root

```sh
lean lean/RootUnitPairs.lean
python3 -B scripts/verify_root_unit_pairs.py
```

</details>

**Extends**

- [Do the three integer roots force a seventh solution of the same unit equation?](traces.md#seventh-unit-solution-from-the-three-integer-roots)

**See also**

- [Which signed Laurent monomials in the three roots sum identically to one?](traces.md#six-laurent-identities-on-the-three-power-surface)
