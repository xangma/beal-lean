# Polynomial tests and divisibility

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

A divisibility condition can force large coefficients in an auxiliary polynomial. These calculations ask what the specified tests cost. A lower bound for one class of tests leaves other auxiliary spaces available.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [What is the least coefficient size at each order of vanishing under simultaneous divisibility at all three terms?](#three-divisibilities-in-every-degree) · proved
- [Can distinct weighted degrees reduce the minimum cost at a prescribed order of vanishing?](#mixed-weights-and-transverse-orders) · proved
- [What controls the cost of prescribing one unit transverse derivative?](#three-inverses-for-a-unit-transverse-derivative) · proved
- [What is the least weighted degree for three simultaneous coordinate divisibilities on the integral three-power surface?](#degree-cost-of-three-coordinate-divisibilities) · proved
- [Can volume or successive minima force a nonzero evaluation below the product of the three whole terms by imposing divisibility only at the given roots?](#kernel-cost-of-three-local-divisibilities) · proved
- [Can the integral derivative minimum on each nonzero Wronskian layer be reduced, up to effective vanishing relative error, to at most two compatible large prime coordinates?](#large-prime-lifts-on-wronskian-layers) · proved
- [Does M/M&#95;&#42; tend effectively to one uniformly over primitive three-power equalities?](#uniform-integer-derivative-ratio) · open
- [Which denominators survive the cube substitutions on the first Wronskian layer, and when do the cube cofactors suffice to bound compatible lifts?](#cube-factors-on-the-first-wronskian-layer) · proved
- [Does the product bound for arithmetic derivatives force a height bound?](#why-the-derivative-product-does-not-bound-the-height) · proved

## Statements and arguments

<a name="three-divisibilities-in-every-degree"></a>

### What is the least coefficient size at each order of vanishing under simultaneous divisibility at all three terms?

- **Setting** · X,Y are positive coprime integers with H=X+Y. A,B,C are positive divisors of X,Y,H respectively. Set D=ABC and P=XY.
- **Additional condition** · D≥P. For n≥0 impose (A,U)ⁿ, (B,V)ⁿ and (C,U+V)ⁿ membership on a degree-n homogeneous integer form. Measure the maximum absolute coefficient after U=X(T+1), V=YT.
- **Additional condition** · For root blocks use X=xʳ,Y=yˢ,H=zᵘ with exponents ≥3 and A=X/rad X, B=Y/rad Y, C=H/rad H. Impose the same tests and norm after multiplying by the residual monomial S=xⁱyʲz^ℓ, 0≤i&lt;r, 0≤j&lt;s, 0≤ℓ&lt;u.
- **Input** · For the degree-eight consequence use R^105&lt;H^71 on remaining Beal inputs, where R=rad(XYH). [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)

**Conclusion under these assumptions**

For each chart degree k from 0 through n the minimum is P^(n−k)D^k. This also gives the threshold for k+1 independent rows. For root blocks the positive-degree lower bound stays sharp whenever S P^k ≤ D^k, in particular k≥8 on remaining inputs. Pairwise coprime labels force a single block at any one weighted degree.

**Argument**

Change to unimodular coordinates E=YU−XV and G=aU+bV. Combine the three divisibilities on each coefficient and reduce lower chart coefficients by Euclidean division. Separate the three root residues by reducing the common weight modulo each label.

**Attribution and scope**

The result optimizes the coefficient size after one specified change of variables. The normalization depends on the candidate sum. Changing the norm or the divisibility conditions changes the problem.

**Why it mattered in the search**

The exact ratio H/R measures what increased degree costs in this approach to a uniform height bound on an isolated primitive sum.

**What this argument left unresolved**

The argument gives no upper bound for H/R. Mixed weights, other norms and cancellation between blocks are outside the minimum calculation. The polynomial ideal identification and interpretation of independent rows are outside Lean.

**Possible sources in related files** · [S020](../sources/s001.md#s020) [S101](../sources/s076.md#s101) [S103](../sources/s076.md#s103) [S155](../sources/s151.md#s155) [S208](../sources/s151.md#s208) [S211](../sources/s151.md#s211) [S226](../sources/s226.md#s226) [S235](../sources/s226.md#s235) [S302](../sources/s301.md#s302) [S325](../sources/s301.md#s325) [S348](../sources/s301.md#s348) [S597](../sources/s526.md#s597) [S613](../sources/s601.md#s613) [S620](../sources/s601.md#s620) [S621](../sources/s601.md#s621) [S645](../sources/s601.md#s645) [S661](../sources/s601.md#s661) [S722](../sources/s676.md#s722)

[Read the note](../../proofs/ThreeContact.md) · [Lean (supporting steps)](../../lean/ThreeContact.lean) · [Source record (JSON)](../records/three-divisibilities-in-every-degree.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ThreeContact.md](../../proofs/ThreeContact.md) — Identification of the ideal intersection, coefficient minima, determinant, weighted root blocks and application of the radical inequality.
- **Lean · support** · [ThreeContact.lean](../../lean/ThreeContact.lean) `Beal.ThreeContact.coordinates` — Inverse unimodular coordinates and third linear form.
- **Lean · support** · [ThreeContact.lean](../../lean/ThreeContact.lean) `Beal.ThreeContact.chart` — Values of both basis forms on the chosen chart.
- **Lean · support** · [ThreeContact.lean](../../lean/ThreeContact.lean) `Beal.ThreeContact.contacts` — Combination of the three divisibility conditions for pairwise coprime factors.
- **Lean · support** · [ThreeContact.lean](../../lean/ThreeContact.lean) `Beal.ThreeContact.fixedResidue` — Congruence of root exponents at equal weighted degree for one label coprime to the other two.
- **Lean · support** · [ThreeContact.lean](../../lean/ThreeContact.lean) `Beal.ThreeContact.blockContent` — Only the first diagonal changes when S divides D.
- **Lean · support** · [ThreeContact.lean](../../lean/ThreeContact.lean) `Beal.ThreeContact.optimal` — Arbitrary triangular tables with a positive diagonal dominated up to the chosen index by its last entry.
- **Lean · support** · [ThreeContact.lean](../../lean/ThreeContact.lean) `Beal.ThreeContact.sharp` — Lower bound and attainment at each degree for the stated integer coefficient table.
- **Lean · support** · [ThreeContact.lean](../../lean/ThreeContact.lean) `Beal.ThreeContact.rootSharp` — Sharp minimum for the modified table once the stated crossing inequality holds.
- **Lean · support** · [ThreeContact.lean](../../lean/ThreeContact.lean) `Beal.ThreeContact.crossing` — From the radical restriction and product bounds to S P^8 ≤ D^8.

Recorded checks from the repository root

```sh
lake build ThreeContact
```

</details>

**See also**

- [Does the product bound for arithmetic derivatives force a height bound?](polynomials.md#why-the-derivative-product-does-not-bound-the-height)

<a name="mixed-weights-and-transverse-orders"></a>

### Can distinct weighted degrees reduce the minimum cost at a prescribed order of vanishing?

- **Setting** · Let X=xʳ,Y=yˢ,H=zᵘ=X+Y with pairwise coprime positive nonunit bases and labels ≥3. Put R=rad(XYH), P=XY, D=PH/R.
- **Setting** · Scale the three variables by the given bases to a,b,c, normalize the polynomial by Dⁿ and take its order at (1,1,1) on Xaʳ+Ybˢ=Hcᵘ. Write τ=(aʳ−bˢ)/H.
- **Additional condition** · Take pairwise coprime labels and n≥1. Allow arbitrary sums of residual monomials times homogeneous forms in U,V of degrees d≤n. On each form multiplied by its residual value impose depth n at all three divisibilities. Sum the block coefficient maxima in the chart U=X(T+1), V=YT.

**Conclusion under these assumptions**

For 0≤k≤n the minimum at order k is Δₖ=PᵏD^(n−k). If the smallest power i of YU−XV in the blocks is k−m with m&gt;0, the cost is at least 2m(H/R)^m Δₖ. A pure leading term Jτᵏ has Rⁱ dividing J. The value J=Rⁱ is attainable when k−i&lt;min(r,s,u).

**Argument**

Separate residual weights by CRT. Normalize in an integral transverse coordinate and use a transverse arc. Read the first surviving transverse power as a sum of distinct radial powers and use Newton identities on its positive and negative moments.

**Attribution and scope**

The question was whether cancellation between weighted degrees could improve the earlier minimum. The argument gives the same minimum for the sum of the block norms. It leaves other norms available.

[Precedents and comparison](../METHODS.md#tangents-divisibility-and-polynomial-costs)

**Why it mattered in the search**

This tests cancellation at a single possible equality without bounding any exponent or base prime. A unit pure leading coefficient costs at least 2kDⁿ for k&gt;0.

**What this argument left unresolved**

No upper bound on H/R follows. CRT, passage from the surface to the coefficient data and construction of integral arcs remain written arguments. Other norms and repeated labels are outside this result.

[Read the note](../../proofs/MixedContact.md) · [Lean (supporting steps)](../../lean/MixedContact.lean) · [Source record (JSON)](../records/mixed-weights-and-transverse-orders.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MixedContact.md](../../proofs/MixedContact.md) — Mixed block model, integral arc lift, power series change of parameters, lower bounds and explicit witnesses.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.transverse` — Integral coordinate identities from the equation and a Bézout pair.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.direction` — Transverse tangent under two Bézout identities.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.normalize` — Scaling of a single basis term.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.tradeoff` — Divisibility and initial cancellation cost for finite polynomial representatives.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.attain` — Leading coefficient on a product of two normalized arc factors.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.newton` — Newton identities for integer lists in signed coefficient form.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.momentPrice` — Length bound on equal-length lists with matching moments and zero on only one side.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.momentExchange` — Cost inequality from the list hypotheses and diagonal bound.

Recorded checks from the repository root

```sh
lake build MixedContact
```

</details>

**Uses**

- [What is the least coefficient size at each order of vanishing under simultaneous divisibility at all three terms?](polynomials.md#three-divisibilities-in-every-degree)

<a name="three-inverses-for-a-unit-transverse-derivative"></a>

### What controls the cost of prescribing one unit transverse derivative?

- **Setting** · Let X=xʳ,Y=yˢ,H=zᵘ=X+Y with pairwise coprime positive nonunit bases and labels ≥3. Put R=rad(XYH), P=XY, D=PH/R.
- **Setting** · Scale the three variables by the given bases to a,b,c, normalize the polynomial by Dⁿ and take its order at (1,1,1) on Xaʳ+Ybˢ=Hcᵘ. Write τ=(aʳ−bˢ)/H.
- **Additional condition** · Take pairwise coprime labels and n≥1. Allow arbitrary sums of residual monomials times homogeneous forms in U,V of degrees d≤n. On each form multiplied by its residual value impose depth n at all three divisibilities. Sum the block coefficient maxima in the chart U=X(T+1), V=YT.
- **Additional condition** · Require zero normalized value and differential dτ. Let M be the largest absolute centered residue of H⁻¹ modulo rad X, −X⁻¹ modulo rad Y and X⁻¹ modulo rad H.

**Conclusion under these assumptions**

For every allowed input and depth the minimum cost lies between 2MDⁿ and 7MDⁿ inclusive.

**Argument**

Use the zero radial slope to obtain integral residual averages, reduce the other slope modulo the radicals, then group centered representatives into sign layers and correct by a single degree-one block.

[Precedents and comparison](../METHODS.md#tangents-divisibility-and-polynomial-costs)

**Why it mattered in the search**

This reduces the cost up to absolute constants to three arithmetic data of one hypothetical solution under the chosen tests.

**What this argument left unresolved**

The argument gives no height estimate or independent upper bound on M. The conversion of the polynomial to integral sums and the assembly using centered representatives are written.

[Read the note](../../proofs/MixedContact.md) · [Lean (supporting steps)](../../lean/MixedContact.lean) · [Source record (JSON)](../records/three-inverses-for-a-unit-transverse-derivative.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MixedContact.md](../../proofs/MixedContact.md) — Both bounds including the integral assembly, simultaneous residue correction and cost of the layers.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.halfMass` — Bound for centered residual sums under zero total mass.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.radialSlope` — Separation of radial and transverse coefficients.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.residueTest` — Three equivalences of divisibility under the specified congruences.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.changeQ` — Shift in the transverse coefficient when changing the linear form.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.rootPair` — Sum of exponents in a pair.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.correctSlope` — Derivative correction identity.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.layerSum` — Two joint bounds for arbitrary finite sums of sign group costs.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.jointChart` — Constant coefficient identity after clearing denominators.
- **Lean · support** · [MixedContact.lean](../../lean/MixedContact.lean) `Beal.MixedContact.seven` — Combined budget with the factor seven.

Recorded checks from the repository root

```sh
lake build MixedContact
```

</details>

**Uses**

- [Can distinct weighted degrees reduce the minimum cost at a prescribed order of vanishing?](polynomials.md#mixed-weights-and-transverse-orders)

<a name="degree-cost-of-three-coordinate-divisibilities"></a>

### What is the least weighted degree for three simultaneous coordinate divisibilities on the integral three-power surface?

- **Setting** · S=Z&#91;a,b,c&#93;/(a^r+b^s−c^u), labels independently 4 or odd primes, weights 1/r,1/s,1/u. Arbitrary nonnegative integers i,j,k and mixed weighted degree at most d.
- **Additional condition** · Require one class to lie in the intersection of the three principal ideals generated by a^i,b^j,c^k.

**Conclusion under these assumptions**

The intersection is generated by a^i b^j c^k. Its filtered pieces are the corresponding shifted pieces of S. The least degree for a nonzero class is i/r+j/s+k/u, with equality exactly for nonzero integer multiples of that monomial as classes.

**Argument**

Use monic division twice, regular multiplication modulo c^k and the homogeneous grading to control cancellation.

[Precedents and comparison](../METHODS.md#tangents-divisibility-and-polynomial-costs)

**Why it mattered in the search**

The universal construction pays the whole prescribed weight and its evaluations have no strict saving over the product when nonzero.

**What this argument left unresolved**

Universal ideal membership does not exhaust pointwise divisibility. No independent radical estimate.

[Read the note](../../proofs/AuxiliaryDivisibility.md) · [Computation (supporting steps)](../../scripts/verify_auxiliary_divisibility.py) · [Source record (JSON)](../records/degree-cost-of-three-coordinate-divisibilities.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [AuxiliaryDivisibility.md](../../proofs/AuxiliaryDivisibility.md) — All mixed degrees and all nonnegative requested depths including zero, with equality cases for classes and representatives.
- **Computation · support** · [verify_auxiliary_divisibility.py](../../scripts/verify_auxiliary_divisibility.py) — 2292 finite intersection dimensions by projected binomial multiplication matrices.
  - Labels (3,3,3),(3,4,5),(4,5,4),(5,3,7), each depth 0,1,its label or one more. Nonnegative budgets at the cost minus one grading tick, the cost and one above. Fields of 2,3,7 elements.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_auxiliary_divisibility.py
```

</details>

**See also**

- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](strategy.md#height-bound-for-three-exact-powers)
- [What precision and size would a second fraction need in the simultaneous diagonal binomial determinant test?](binomial.md#determinant-cost-of-the-simultaneous-binomial-approximations)

<a name="kernel-cost-of-three-local-divisibilities"></a>

### Can volume or successive minima force a nonzero evaluation below the product of the three whole terms by imposing divisibility only at the given roots?

- **Setting** · Hypothetical least-height primitive positive A^r+B^s=C^u=H with nonunit roots, labels independently 4 or odd primes. T=A^r B^s C^u. Use all reduced monomials of c-degree below u and weight at most d for any d≥0, including the constant.
- **Additional condition** · Use one integer coefficient vector whose evaluation vanishes modulo each of the three whole terms. Test the strict absolute evaluation budget T.

**Conclusion under these assumptions**

The congruence lattice splits into the rank n−1 exact-zero kernel and the constant direction T. The projected spacing is T divided by the dual evaluation length after diagonal scaling. The actual weighted l1 successive minima are T and v+dist(v,T Z) for each nonconstant monomial value v, sorted with multiplicities. At degree one and H≥2^80 even the T/2 volume surplus gives only exact zeros.

**Argument**

Use CRT with the constant monomial, split the lattice by evaluation, compute orthogonal spacing and count coordinate ranks in the weighted balls.

[Precedents and comparison](../METHODS.md#tangents-divisibility-and-polynomial-costs)

**Why it mattered in the search**

Rules out the proposed inference from a nonzero class or volume surplus to a strict nonzero saving. No three-power equality or height range is excluded.

**What this argument left unresolved**

A useful nonvanishing or height input would require information beyond this single evaluation lattice. No independent upper bound on height follows.

[Read the note](../../proofs/AuxiliaryDivisibility.md) · [Computation (supporting steps)](../../scripts/verify_auxiliary_divisibility.py) · [Source record (JSON)](../records/kernel-cost-of-three-local-divisibilities.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [AuxiliaryDivisibility.md](../../proofs/AuxiliaryDivisibility.md) — All degree budgets, exact kernel, scaled covolume, support bound and successive minima. Volume example uses the recorded height floor.
- **Computation · support** · [verify_auxiliary_divisibility.py](../../scripts/verify_auxiliary_divisibility.py) — 923 ball rank checks by enumeration and 44 relaxed sum spaces testing parent relations, divisibility and the degree-three lift.
  - Five synthetic weight vectors in minima(), T from 1 through 15, all integer radii through the predicted last minimum. Four relaxed sums with square labels in sums(), half-integer budgets 0 through 5.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_auxiliary_divisibility.py
```

</details>

**Extends**

- [What is the least weighted degree for three simultaneous coordinate divisibilities on the integral three-power surface?](polynomials.md#degree-cost-of-three-coordinate-divisibilities)

**See also**

- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](strategy.md#height-bound-for-three-exact-powers)
- [What precision and size would a second fraction need in the simultaneous diagonal binomial determinant test?](binomial.md#determinant-cost-of-the-simultaneous-binomial-approximations)

<a name="large-prime-lifts-on-wronskian-layers"></a>

### Can the integral derivative minimum on each nonzero Wronskian layer be reduced, up to effective vanishing relative error, to at most two compatible large prime coordinates?

- **Setting** · Any primitive positive A^r+B^s=C^u=H with independent labels 4 or odd primes, including a hypothetical least counterexample. Put X=A^r, Y=B^s, R=rad(XYH), L=log₂ H, and P&gt;Q the largest two support primes. Use every prime coordinate with its actual multiplicity.
- **Input** · The full additive lattice gives the positive generator Δ of W=XY(z₂−z₁), integer ν=RΔ/(XYH), real minimum M&#95;&#42; at Δ and the earlier upper ratio 1+RPL³/H. [PowerWronskian.md](../../proofs/PowerWronskian.md#the-full-lattice-and-its-zero-wronskian-sublattice)
- **Input** · H≥2^80 and R&lt;H^(71/105) hold across all reduced signatures. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)
- **Input** · Off (3,5,7), (3,4,11) and the two-cube tail with prime label above 10^9 one has R&lt;H^(103/156). [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition)
- **Input** · In the signed two-cube tail one cube base is even. [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes)

**Conclusion under these assumptions**

For P≤H^(8/25), M/M&#95;&#42;−1 &lt; H^(−2/525)L³. Otherwise retain P and also Q if Q&gt;H^(3/10). For each integer j≥1 the least integral norm M&#95;j at W=jΔ satisfies K&#95;j≤M&#95;j≤(1+4H^(−1/50)+L⁴H^(−1/42))K&#95;j, where K&#95;j=max(jM&#95;&#42;,T&#95;j) and T&#95;j is the least maximum lift size in the stated one- or two-coordinate congruence test. Effective M/M&#95;&#42;=1+o(1) is equivalent to effective (T₁/M&#95;&#42;−1)₊=o(1) in the retained range.

**Argument**

Use the radical and signature bounds to locate every retained prime on a separate cube at multiplicity three. Clear the three relative rows by R. Subtract to get the forced residues and use the remaining block contents for exact lift compatibility. Translate the rows or use an exhausted block to control their common shift, restore them with small pivots and round in the small block kernels. Compare all layers with the real lower bounds.

**Why it mattered in the search**

This isolates the additional arithmetic size estimate required for this derivative approximation. It gives no height bound or contradiction for a Beal equality.

**What this argument left unresolved**

The compatibility equations do not bound the first-layer lift size by (1+o(1))M&#95;&#42; uniformly. Larger layers may compete if the first layer costs at least twice the real minimum.

**Possible sources in related files** · [S020](../sources/s001.md#s020) [S101](../sources/s076.md#s101) [S103](../sources/s076.md#s103) [S110](../sources/s076.md#s110) [S125](../sources/s076.md#s125) [S152](../sources/s151.md#s152) [S155](../sources/s151.md#s155) [S189](../sources/s151.md#s189) [S208](../sources/s151.md#s208) [S211](../sources/s151.md#s211) [S218](../sources/s151.md#s218) [S226](../sources/s226.md#s226) [S235](../sources/s226.md#s235) [S270](../sources/s226.md#s270) [S302](../sources/s301.md#s302) [S316](../sources/s301.md#s316) [S325](../sources/s301.md#s325) [S336](../sources/s301.md#s336) [S339](../sources/s301.md#s339) [S341](../sources/s301.md#s341) [S348](../sources/s301.md#s348) [S576](../sources/s526.md#s576) [S597](../sources/s526.md#s597) [S603](../sources/s601.md#s603) [S613](../sources/s601.md#s613) [S620](../sources/s601.md#s620) [S621](../sources/s601.md#s621) [S645](../sources/s601.md#s645) [S661](../sources/s601.md#s661) [S722](../sources/s676.md#s722) [S769](../sources/s751.md#s769) [S789](../sources/s751.md#s789)

[Read the note](../../proofs/WronskianLifts.md#setting-and-result) · [Lean (supporting steps)](../../lean/WronskianLifts.lean) · [Source record (JSON)](../records/large-prime-lifts-on-wronskian-layers.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [WronskianLifts.md](../../proofs/WronskianLifts.md) — Uniform placement and support bounds, forced nonzero residues in every ordering at Δ, compatible lift test, effective rounding error, layer competition and equivalence to the outstanding first-layer condition.
- **Lean · support** · [WronskianLifts.lean](../../lean/WronskianLifts.lean) `Beal.WronskianLifts.row_offsets` — Two signed offsets from cleared additivity and the first row difference.
- **Lean · support** · [WronskianLifts.lean](../../lean/WronskianLifts.lean) `Beal.WronskianLifts.forced_coordinate` — Modular extraction given the cleared block contributions and their difference.
- **Lean · support** · [WronskianLifts.lean](../../lean/WronskianLifts.lean) `Beal.WronskianLifts.one_lift` — Eliminating the common translation for one retained prime including an empty remaining block.
- **Lean · support** · [WronskianLifts.lean](../../lean/WronskianLifts.lean) `Beal.WronskianLifts.lift_period` — Bézout criterion for an arbitrary single coordinate change given the cleared row equation.
- **Lean · support** · [WronskianLifts.lean](../../lean/WronskianLifts.lean) `Beal.WronskianLifts.competing_layer` — Rational index bound from a layer lower bound and competing upper bound.

Recorded checks from the repository root

```sh
lake env lean lean/WronskianLifts.lean
```

</details>

**Uses**

- [Which unconditional height and radical restrictions apply to every primitive counterexample?](strategy.md#height-and-radical)
- [Which reduced signatures can escape the radical margin 1/156?](witness.md#reciprocal-radical-partition)
- [Must the target of a sum of two cubes itself have a fourth-power-free prime beyond three?](support.md#a-fourth-power-free-prime-on-the-two-cube-target)

**Extends**

- [Does the product bound for arithmetic derivatives force a height bound?](polynomials.md#why-the-derivative-product-does-not-bound-the-height)

**See also**

- [What is the least relative spread of a transverse integral tangent, and can neighbouring integers of an Euler multiple attain transverse tangency?](lattices.md#exact-spread-of-integer-tangents)

<a name="uniform-integer-derivative-ratio"></a>

### Does M/M&#95;&#42; tend effectively to one uniformly over primitive three-power equalities?

- **Setting** · Any primitive positive A^r+B^s=C^u=H with independent labels 4 or odd primes, including a hypothetical least counterexample. Put X=A^r, Y=B^s, R=rad(XYH), L=log₂ H, and P&gt;Q the largest two support primes. Use every prime coordinate with its actual multiplicity.
- **Input** · The full additive lattice gives the positive generator Δ of W=XY(z₂−z₁), integer ν=RΔ/(XYH), real minimum M&#95;&#42; at Δ and the earlier upper ratio 1+RPL³/H. [PowerWronskian.md](../../proofs/PowerWronskian.md#the-full-lattice-and-its-zero-wronskian-sublattice)

**Unproved target**

For every positive rational ε an effective height threshold suffices for M≤(1+ε)M&#95;&#42; for every such primitive equality, including RPL³≥H.

**Route considered**

Use the earlier estimate on the complementary range and reduce the large-prime layers to an effective bound on the least maximum of compatible first-layer lifts.

**Why it mattered in the search**

This would determine the integer cost of a nonzero Wronskian asymptotically from the real first layer. The estimate alone does not exclude primitive equalities.

**What this argument left unresolved**

Control the compatible first-layer residues relative to Hν/(Rσ) for the surviving large cube primes, including possible simultaneous constraints on two primes. A lift exists on every layer, with no demonstrated uniform size bound of the required strength.

**Possible sources in related files** · [S110](../sources/s076.md#s110) [S189](../sources/s151.md#s189) [S576](../sources/s526.md#s576)

[Read the note](../../proofs/WronskianLifts.md#higher-layers-and-the-gap) · [Source record (JSON)](../records/uniform-integer-derivative-ratio.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [WronskianLifts.md](../../proofs/WronskianLifts.md) — Effective complementary bounds and a necessary and sufficient first-layer lift size condition. The size condition is not established.

</details>

**Uses**

- [Can the integral derivative minimum on each nonzero Wronskian layer be reduced, up to effective vanishing relative error, to at most two compatible large prime coordinates?](polynomials.md#large-prime-lifts-on-wronskian-layers)

**See also**

- [Does the product bound for arithmetic derivatives force a height bound?](polynomials.md#why-the-derivative-product-does-not-bound-the-height)

<a name="cube-factors-on-the-first-wronskian-layer"></a>

### Which denominators survive the cube substitutions on the first Wronskian layer, and when do the cube cofactors suffice to bound compatible lifts?

- **Setting** · Any primitive positive X+Y=H in nonunit powers of independently reduced labels 4 or odd primes, with actual prime multiplicities and any placement. Work at the least positive Wronskian Δ, using R, ν, σ, M&#95;&#42; and T₁ of the large prime reduction.
- **Additional condition** · Test the retained range P&gt;H^(8/25), retaining also the second largest prime Q if Q&gt;H^(3/10). Write x=pa for each retained cube base, allowing signs.
- **Input** · Retained primes occur once on distinct cube bases. The earlier layer theorem gives the forced residue, exact lift compatibility, ceiling PD/2 and effective reduction to T₁≤(1+o(1))M&#95;&#42;. [WronskianLifts.md](../../proofs/WronskianLifts.md)
- **Input** · For two cubes, signs give x³+y³=c^q with q&gt;10^9, c odd and nonsquare, c=c₁c₂ with coprime factors, 3|c₁, x+y=c₁^q/3 and x²−xy+y²=3c₂^q. [CommonPowerFreePrimes.md](../../proofs/CommonPowerFreePrimes.md#both-multiplicity-conditions-on-the-target-of-two-cubes)

**Conclusion under these assumptions**

Set U=rad(|a|). After cancelling rad(|y|) the two raw fractions obtained from (x+y)² and x²−xy+y² are integers exactly for U rad(c₂)|ν and U rad(c₁)|ν respectively. The quadratic fraction has absolute size greater than p. With only one cube direct integral division by either opposite radical implies P/M&#95;&#42;≤(log₂ H)H^(−1/12). In both settings T₁≤max&#95;p(p b&#95;p)/2≤PD/2 with the stated cofactor periods, including a possible singleton. In the two-cube case σ b&#95;p rad(c)≤2ν |a| d&#95;x d&#95;y at each retained prime suffices for T₁≤M&#95;&#42; where d&#95;x,d&#95;y are the base-to-radical ratios.

**Argument**

Use exact signed addition in the forced congruence and divide by only those radical factors justified over the integers. Track the remaining denominator and the necessary integer correction. Compute the period attainable solely inside a retained cube block. Center a singleton first using the other full blocks, then center each remaining coordinate using its own cofactor. Compare the new ceiling to the real minimum.

**Why it mattered in the search**

The bound reduces the required derivative estimate on an explicit additional size range. There is no claim that a primitive equality realizes that range or that the estimate implies Beal.

**What this argument left unresolved**

Outside the sufficient ranges in (3,5,7), (3,4,11) and the signed two-cube tail, the compatible first-layer integer representatives still need an effective size estimate. The two substitutions are the same class modulo p. The uniform derivative ratio remains open.

**Possible sources in related files** · [S645](../sources/s601.md#s645) [S769](../sources/s751.md#s769)

[Read the note](../../proofs/CubeWronskian.md#scope-and-signs) · [Lean (supporting steps)](../../lean/CubeWronskian.lean) · [Source record (JSON)](../records/cube-factors-on-the-first-wronskian-layer.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubeWronskian.md](../../proofs/CubeWronskian.md) — One- and two-cube substitutions, direct divisibility and size obstructions, local and singleton periods, simultaneous centering, and sufficient bounds with radical deficits. No bound on every modular correction is asserted.
- **Lean · support** · [CubeWronskian.lean](../../lean/CubeWronskian.lean) `Beal.CubeWronskian.replacements` — Both quadratic representatives agree with y² modulo p when x=pa.
- **Lean · support** · [CubeWronskian.lean](../../lean/CubeWronskian.lean) `Beal.CubeWronskian.direct_test` — Generic integer cancellation given a nonzero common factor and the remaining coprimality.
- **Lean · support** · [CubeWronskian.lean](../../lean/CubeWronskian.lean) `Beal.CubeWronskian.correction` — Cleared lower bound on the absolute lift when the denominator fails to divide the numerator.
- **Lean · support** · [CubeWronskian.lean](../../lean/CubeWronskian.lean) `Beal.CubeWronskian.local_change` — Compensation inside the retained cube block reduces to F dividing U k.

Recorded checks from the repository root

```sh
lake env lean lean/CubeWronskian.lean
```

</details>

**Uses**

- [Must the target of a sum of two cubes itself have a fourth-power-free prime beyond three?](support.md#a-fourth-power-free-prime-on-the-two-cube-target)

**Extends**

- [Can the integral derivative minimum on each nonzero Wronskian layer be reduced, up to effective vanishing relative error, to at most two compatible large prime coordinates?](polynomials.md#large-prime-lifts-on-wronskian-layers)

**See also**

- [Does M/M&#95;&#42; tend effectively to one uniformly over primitive three-power equalities?](polynomials.md#uniform-integer-derivative-ratio)

<a name="why-the-derivative-product-does-not-bound-the-height"></a>

### Does the product bound for arithmetic derivatives force a height bound?

- **Setting** · Take a primitive positive sum with all three terms greater than one and use the supremum norm on derivatives additive on that sum.

**Conclusion under these assumptions**

Even using the actual successive minima of the zero-Wronskian sublattice, the Minkowski product allowance accommodates the elementary lower bound for a derivative of nonzero Wronskian.

**Argument**

Compute covolumes and cube-section volumes and test both possible positions of the first nonzero Wronskian among independent vectors.

**Why it mattered in the search**

This identifies the failure of a proposed uniform height contradiction for every reduced signature.

**What this argument left unresolved**

An independent effective upper bound on the least nonzero derivative, stronger than the product estimate, would be needed.

**Possible sources in related files** · [S110](../sources/s076.md#s110) [S189](../sources/s151.md#s189) [S576](../sources/s526.md#s576)

[Catalogue entry](../../research/catalogue/part-08.md#why-the-derivative-product-does-not-bound-the-height) · [Related note](../../proofs/PowerWronskian.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/why-the-derivative-product-does-not-bound-the-height.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PowerWronskian.md](../../proofs/PowerWronskian.md) — Even using the actual successive minima of the zero-Wronskian sublattice, the Minkowski product allowance accommodates the elementary lower bound for a derivative of nonzero Wronskian.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.wronskian_section_ratio` — The height-to-lattice ratio identity is formalized.

Recorded checks from the repository root

```sh
lake env lean lean/ThreePowers.lean
```

</details>
