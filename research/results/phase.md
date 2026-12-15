# The exponent 23 calculation

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

The central branch has P = 2²³ − 1 and exponent a = 1 + 69j. The calculations separate residue classes called phases. Showing that two candidates cannot be close in height does not rule out a single candidate.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Can global arithmetic of the signed reductions exclude a compulsory cubic orbit or constrain their joint occurrence?](#global-constraints-on-the-70-cubic-orbits) · proved
- [Can the simultaneous signed ideal, congruences at both factors of P and all orbit mass estimates prevent compensation of nonprincipal contributions?](#compensation-in-the-signed-cubic-ideal) · proved
- [How large can the completely split part G of the cubic reference difference be under the simultaneous coefficient equations and the actual archimedean size gap?](#size-of-the-cubic-reference-split-part) · proved
- [What global factorization restriction does the integral cubic root impose on the reference difference, and can fixed finite local solvability tests exclude this class?](#prime-powers-in-the-cubic-reference-difference) · proved
- [What do exact rational cubic reconstruction and shrinking proximity force, and how much signed data suffices when the original cubic equation is retained?](#recovering-a-cubic-candidate-from-nine-orbits) · proved
- [What joint restriction does the missing quadratic coefficient impose on the trace recovered from one exponent-23 candidate and its archimedean phase?](#the-recovered-trace-as-a-simultaneous-denominator) · proved
- [Can the simultaneous trace approximations exclude a certified finite range of denominators across all 23 phases?](#finite-exclusion-for-the-simultaneous-trace-denominator) · proved
- [Can the norm identity 1+(2^23−1)=2^23 supply an auxiliary representative and exclude a range of genuine cubic triples?](#cubic-pade-exclusion-at-23) · proved
- [Which infinite places match a centered analytic branch in the cubic Padé comparison at 23, and can correcting the phase recover a height saving?](#infinite-places-of-the-cubic-comparison-at-23) · proved
- [Can contact at the simultaneous near-one branches of two cubic factor roots beat the height cost of their full phase product for a single candidate?](#contact-after-clearing-both-cubic-root-phases) · proved
- [Can simultaneous approximations to one exponent-23 phase recur at arbitrarily separated heights beyond the finite cutoff?](#one-simultaneous-denominator-per-cubic-phase) · proved
- [Can two candidates with different exponent-23 phases be compared to reduce the count on the surviving branch?](#cross-phase-comparison-at-23) · proved
- [Can a polynomial or product in the two oriented ratios beat direct degree cost by combining diagonal finite and distinct infinite Taylor orders in the large cube range?](#mixed-finite-and-infinite-contact-at-23) · proved
- [Can arithmetic cancellation in all three conjugates and exact ideal denominators separate candidates of different phases beyond the two-ratio Taylor comparison?](#height-separation-by-the-trace-of-a-cubic-quotient) · proved
- [Can three candidates on the surviving exponent-23 branch cancel their phases simultaneously and force spacing beyond the pair bounds?](#cancellation-of-three-cubic-phases) · proved
- [Can direct product cancellation on four or more cubic phases improve the pair and triple bounds or the absolute count?](#cancellation-of-larger-cubic-phase-sets) · proved

## Statements and arguments

<a name="global-constraints-on-the-70-cubic-orbits"></a>

### Can global arithmetic of the signed reductions exclude a compulsory cubic orbit or constrain their joint occurrence?

- **Setting** · P=8388607, θ=∛P, a=1+69j with j≥1, h=−εP^j. Pairwise coprime positive V,P,Z satisfy V³−εP^a=Z^23 for either sign. At every q≡1 modulo 23 dividing R=V−h^23 record the multiplicities of the reductions of c&#95;i/h minus those of their inverses, weighted by v&#95;q(R), in a fixed residue generator. Include nongood primes.
- **Input** · Use V³&gt;P^(2.01a) and (1+θ)c^23=V+h^23 θ in the pure cubic field. The earlier effective distribution estimate is used only for the deletion corollary. [CubicSplitMass.md](../../proofs/CubicSplitMass.md#bounds)

**Conclusion under these assumptions**

The signed vectors give a principal ideal in Q(μ&#95;23) with a unique generator of unit archimedean moduli congruent to one modulo P^j. They determine the candidate. Projection to Q(√−23) yields a class balance with 55 mixed and 15 monochromatic good orbits. No individual label is prohibited by the projection alone. For log V≥8·10^17 the vectors after deleting all ten inverse-pair good orbits and any three other fixed good orbits still determine at most one candidate.

**Argument**

Evaluate the cubic norm polynomial at inverse roots of unity, take the quotient, compute all finite valuations, project the ideal to the quadratic subfield and reconstruct the cubic by a reciprocal polynomial identity. Compare heights of distinct quotients with their closeness at infinity.

[Precedents and comparison](../METHODS.md#the-surviving-cubic-calculation-at-exponent-23)

**Why it mattered in the search**

Excluding a compulsory orbit would bound large candidates. Instead the result prohibits uncompensated class contributions and gives a quantitative global separation test on possible factorizations.

**What this argument left unresolved**

Other prime contributions may compensate each mixed class, and the retained signed vectors are unknown. No compulsory orbit or primitive equality is excluded outright.

[Read the note](../../proofs/CubicOrbitArithmetic.md) · [Computation (supporting steps)](../../scripts/verify_cubic_orbit_arithmetic.py) · [Source record (JSON)](../records/global-constraints-on-the-70-cubic-orbits.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicOrbitArithmetic.md](../../proofs/CubicOrbitArithmetic.md) — Full oriented divisor, exact depths above P, reconstruction, projected obstruction and its limitation, separation and high-height uniqueness after the stated deletions.
- **Written argument · support** · [CubicSplitMass.md](../../proofs/CubicSplitMass.md#accounting-for-every-type-of-reduction) — Log weights on the retained and deleted sets used for the deletion corollary.
- **Computation · support** · [verify_cubic_orbit_arithmetic.py](../../scripts/verify_cubic_orbit_arithmetic.py) — Checks class projection, orbit partition, support recognition, split principal and nonprincipal examples, and numerical inequalities. No global candidate claimed.
  - All 70 good orbits and 12167 triples modulo 23, ideal norm tests at 2,8,277,2347, and the explicit separation margins.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_orbit_arithmetic.py
```

</details>

**Uses**

- [What global factorization restriction does the integral cubic root impose on the reference difference, and can fixed finite local solvability tests exclude this class?](phase.md#prime-powers-in-the-cubic-reference-difference)

**Extends**

- [How large can the completely split part G of the cubic reference difference be under the simultaneous coefficient equations and the actual archimedean size gap?](phase.md#size-of-the-cubic-reference-split-part)

<a name="compensation-in-the-signed-cubic-ideal"></a>

### Can the simultaneous signed ideal, congruences at both factors of P and all orbit mass estimates prevent compensation of nonprincipal contributions?

- **Setting** · P=8388607, θ=∛P, h=−εP^j for j≥1 and either sign, R=V−h^23. On the surviving branch c in Q(θ) satisfies (1+θ)c^23=V+h^23 θ and 2N(c)=Z with V,P,Z primitive. The signed generator is D(ξ)/D(ξ^−1) for D(T)=N(c−hT) and ξ primitive of order 23.
- **Additional condition** · Controls use any fixed j, sign and k&gt;11j. They retain local roots with local norms at primes of R, 2, 3 and P, the signed ideal with unit complex moduli and prescribed local quotients modulo P^k and 23^k, and all orbit log weights. They relax the common global c and Z, archimedean proximity and other places.

**Conclusion under these assumptions**

The eleven minus coefficients of the p-adic logarithm at either prime of P have exact depths lj and leading digits −3/(l b^l) after dividing by h^l for a single residue b. Arbitrarily large controls with actual prime ideals compensate the nonprincipal contribution at 277 and meet the simultaneous tests to any fixed precision, with bounded absolute errors in every orbit log mass. The controls can be forced to fail rational cubic reconstruction.

**Argument**

Expand the logarithm in the anti-invariant basis. Prescribe a correcting prime in a cyclotomic ray class disjoint from the cubic splitting extension, add primes in trivial ray classes of the appropriate sizes, then adjust R by a zero-triple prime. Force failure at an auxiliary modulus by disjoint polynomial supports.

**Why it mattered in the search**

This rules out exclusion based solely on the specified compensation tests. The joint local and global cubic condition remains essential to pursue a height bound.

**What this argument left unresolved**

The controls fail rational cubic reconstruction. The shrinking archimedean distance condition is untested. The existence of a genuine primitive equality in the surviving branch remains open.

**Sources cited in the record** · [S475](../sources/s451.md#s475) [S679](../sources/s676.md#s679)

[Read the note](../../proofs/CubicRayCompensation.md) · [Computation (supporting steps)](../../scripts/verify_cubic_ray_compensation.py) · [Source record (JSON)](../records/compensation-in-the-signed-cubic-ideal.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicRayCompensation.md](../../proofs/CubicRayCompensation.md) — All fixed signs, j and precisions in the stated model. Qualitative prime existence and local arithmetic. No primitive integer equality or shrinking archimedean approximation asserted.
- **Reference** · [live.ocw.mit.edu](<https://live.ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec28.pdf#page=6>) — Sutherland, global class field theory and ray class fields.
- **Reference** · [websites.math.leidenuniv.nl](<https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf#page=3>) — Lenstra, Chebotarev density theorem for splitting and ray prescriptions.
- **Computation · support** · [verify_cubic_ray_compensation.py](../../scripts/verify_cubic_ray_compensation.py) — 106 orbits, 176 split evaluations, 88 log depths and digits, four local cubics at 23 and the auxiliary support obstruction. No large ray fields built.
  - All 23³ triples, 277 norm and splitting test, j=1,2 and both signs at each factor of P modulo p^(11j+1), both signs at j=1 for R=529 and 529+23^14 modulo 23^16.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_ray_compensation.py
```

</details>

**Uses**

- [What global factorization restriction does the integral cubic root impose on the reference difference, and can fixed finite local solvability tests exclude this class?](phase.md#prime-powers-in-the-cubic-reference-difference)

**Extends**

- [Can global arithmetic of the signed reductions exclude a compulsory cubic orbit or constrain their joint occurrence?](phase.md#global-constraints-on-the-70-cubic-orbits)

**See also**

- [How large can the completely split part G of the cubic reference difference be under the simultaneous coefficient equations and the actual archimedean size gap?](phase.md#size-of-the-cubic-reference-split-part)

<a name="size-of-the-cubic-reference-split-part"></a>

### How large can the completely split part G of the cubic reference difference be under the simultaneous coefficient equations and the actual archimedean size gap?

- **Setting** · P=8388607, θ=∛P, a=1+69j with j≥1, h=−εP^j. Pairwise coprime positive V,P,Z satisfy V³−εP^a=Z^23 for either sign. R=V−h^23. G includes full prime powers in R away from 2,3,23 with distinct nonidentity reductions of the three c&#95;i/h.
- **Input** · Use the surviving class inputs V³&gt;P^(2.01a) and (1+θ)c^23=V+h^23 θ for c in the pure cubic field. In particular N(c)=Z/2 and 2c is integral. No extra archimedean phase assumption. [CubicReferenceDifference.md](../../proofs/CubicReferenceDifference.md#a-necessary-split-part)

**Conclusion under these assumptions**

G≤1771·2^20 V^(20/23). For every permutation and common scaling invariant subset S of the 23³ exponent triples, assign exceptional primes to zero. If H=log V≥10^11 r²(1+log r), r a positive integer, the log mass of its full prime powers divided by H differs from |S|/12167 by at most 4/r. In particular G has effective leading fraction 9240/12167, optimal for the stated common contact bound. At H≥2·10^17 all 70 good orbits must occur.

**Argument**

Use a symmetric third divided difference for a direct bound. Construct small auxiliary polynomials on the simultaneous three-radical curve with high contact on any invariant subset. Use a formal rotation product and the archimedean gap to ensure nonvanishing at the actual specialization. Apply integral norms to both the subset and its complement.

[Precedents and comparison](../METHODS.md#the-surviving-cubic-calculation-at-exponent-23)

**Why it mattered in the search**

An upper bound below the previous lower exponent would exclude large candidates in the surviving class. The resulting precise fraction leaves the class open but forces many distinct completely split primes for sufficiently large inputs.

**What this argument left unresolved**

The fraction 9240/12167 exceeds 17/23. No obstruction here prevents all required orbits from occurring. An independent incompatibility or height bound is still needed.

[Read the note](../../proofs/CubicSplitMass.md) · [Computation (supporting steps)](../../scripts/verify_cubic_split_mass.py) · [Source record (JSON)](../records/size-of-the-cubic-reference-split-part.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicSplitMass.md](../../proofs/CubicSplitMass.md) — Uniform degree-20 bound, effective estimates for every invariant subset, exceptional depths, specialization, threshold for 70 distinct primes and sharp leading contact cost. No assumption of independent root choices at the integer point.
- **Computation · support** · [verify_cubic_split_mass.py](../../scripts/verify_cubic_split_mass.py) — Checks the 70 orbits, product refinement, integral alternant identity, coefficient margins and 48672 dimension inequalities. No candidate search or large matrix construction.
  - All ordered distinct nonzero triples modulo 23, degree-20 complete homogeneous polynomial in four variables, s=0 through 12167 at r=1,2,23,500 and numerical envelopes.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_split_mass.py
```

</details>

**Extends**

- [What global factorization restriction does the integral cubic root impose on the reference difference, and can fixed finite local solvability tests exclude this class?](phase.md#prime-powers-in-the-cubic-reference-difference)

**See also**

- [Can contact at the simultaneous near-one branches of two cubic factor roots beat the height cost of their full phase product for a single candidate?](phase.md#contact-after-clearing-both-cubic-root-phases)
- [Which infinite places match a centered analytic branch in the cubic Padé comparison at 23, and can correcting the phase recover a height saving?](phase.md#infinite-places-of-the-cubic-comparison-at-23)

<a name="prime-powers-in-the-cubic-reference-difference"></a>

### What global factorization restriction does the integral cubic root impose on the reference difference, and can fixed finite local solvability tests exclude this class?

- **Setting** · P=8388607, θ=∛P, a=1+69j with j≥1, either sign ε, pairwise coprime positive V,P,Z satisfying V³−εP^a=Z^23. Put h=−εP^j and R=V−h^23.
- **Input** · The class sieve gives V³&gt;P^(2.01a) and V+h^23 θ=(1+θ)c^23 with c in Q(θ). No further phase restriction is used. [CubicClassSieve.md](../../proofs/CubicClassSieve.md)

**Conclusion under these assumptions**

The product of full prime powers in R away from 2,3,23 with three distinct nontrivial reductions of c/h exceeds (P/2048)V^(17/23). All such primes split completely and are 1 modulo 69. Requiring nontrivial product still gives more than (P/8192)V^(14/23). For each j and sign there are separate primitive finite local lifts at any finite set of primes with either parity of Z.

**Argument**

Subtract the scaled reference in the cubic basis. Charge every trivial component or coincident pair with its full multiplicity to the norm of 2(c−h) or the index of 2c. Treat 2,3,23 directly and bound both integers at infinity. Patch scaled reference lifts at the primes dividing 2P.

**Why it mattered in the search**

The restriction applies to surviving nonzero offsets even though the separate twisted height comparison fails. It constrains a moving factor of a possible Beal equality without an upper bound on its size.

**What this argument left unresolved**

No independent upper bound on the completely split part of R. The local controls do not enforce the archimedean phase and size on one global element. No exclusion of the surviving class follows.

**Possible sources in related files** · [S539](../sources/s526.md#s539) [S770](../sources/s751.md#s770)

[Read the note](../../proofs/CubicReferenceDifference.md) · [Computation (supporting steps)](../../scripts/verify_cubic_reference_difference.py) · [Source record (JSON)](../records/prime-powers-in-the-cubic-reference-difference.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicReferenceDifference.md](../../proofs/CubicReferenceDifference.md) — Both signs and parities, all j≥1 in the given class, exceptional depths, full prime-power estimates, and a local construction at arbitrary finite precision. The local points do not supply a single integer equality.
- **Computation · support** · [verify_cubic_reference_difference.py](../../scripts/verify_cubic_reference_difference.py) — Checks the integral coefficient identity, norm, denominator pattern, index and coincidence depths, and the product condition in local rings. No global solution claimed.
  - Dyadic j=1,2, both signs and v₂(Z)=0 through 3 modulo 2^128. For h=−P local patches at 3,23,47,178481 modulo p^12 and 1058 lifted component assignments (i,j,k) in {0,…,22}² × {0,1} at 277 with v&#95;277(R)=3.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_reference_difference.py
```

</details>

**Uses**

- [Which exponents of 2^23−1 survive the cubic class and phase tests at arbitrary height?](cubes.md#surviving-cubic-class-at-23)

**Extends**

- [Which infinite places match a centered analytic branch in the cubic Padé comparison at 23, and can correcting the phase recover a height saving?](phase.md#infinite-places-of-the-cubic-comparison-at-23)

**See also**

- [How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?](binomial.md#mass-of-order-primes-from-a-binomial-factor-root)

<a name="recovering-a-cubic-candidate-from-nine-orbits"></a>

### What do exact rational cubic reconstruction and shrinking proximity force, and how much signed data suffices when the original cubic equation is retained?

- **Setting** · For the general coefficient inequality take a nonzero rational polynomial D of degree at most three, ξ a primitive 23rd root, α=D(ξ)/D(ξ^−1) with maximum distance η&lt;1 from one over complex embeddings. For the surviving branch P=8388607, θ=∛P, a=1+69j, j≥1, h=−εP^j, V³−εP^a=Z^23 primitive.
- **Additional condition** · For the uniqueness comparison specify signed vectors and primes on any nine fixed good orbits without inverse pairs, with consistent residue generators. Relaxed controls discard the cubic equation and the required signed support and masses.
- **Input** · Use V³&gt;P^(2.01a), c in Q(θ) with (1+θ)c^23=V+h^23 θ, D(Y)=N(c−hY). The orbit log weights are used only to deduce the nine-orbit corollary. [CubicSplitMass.md](../../proofs/CubicSplitMass.md#bounds)

**Conclusion under these assumptions**

Reconstruction and proximity bound the nonconstant coefficients by Fourier orthogonality. On the true branch the pair sum divided by squared trace of 2c lies within 10^−4 of one of 23 separated values, which determines the norm by rounding from the trace. Shared three-positive-entry signed data with full prime-power product exceeding 24 max(V,V')^(2/23) force equality. Thus any nine specified orbits suffice when both log heights are at least 8·10^17. Reconstruction and proximity alone permit infinitely many primitive relaxed controls failing the ratio test.

**Argument**

Use reciprocal interpolation modulo prime powers, certify complex root disks for normalized conjugates at infinity, separate the scale-independent ratios and round the integral norm. Distinguish necessary use of the true equation by explicit CRT controls.

[Precedents and comparison](../METHODS.md#the-surviving-cubic-calculation-at-exponent-23)

**Why it mattered in the search**

The test restricts simultaneous prime assignments and reduces the data needed for uniqueness. It cannot by itself exclude a single compatible Beal candidate.

**What this argument left unresolved**

The relaxed controls do not realize the signed ideal on the prescribed reference difference with all required masses. The nine retained orbit profiles are unknown. No exclusion of a genuine primitive equality follows.

[Read the note](../../proofs/CubicTraceRecovery.md) · [Computation (claim)](../../scripts/verify_cubic_trace_recovery.py) · [Source record (JSON)](../records/recovering-a-cubic-candidate-from-nine-orbits.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicTraceRecovery.md](../../proofs/CubicTraceRecovery.md) — General Fourier bound, all genuine candidates in the given class, common modulus threshold, nine-orbit consequence and unbounded relaxed controls.
- **Computation · claim** · [verify_cubic_trace_recovery.py](../../scripts/verify_cubic_trace_recovery.py) — Certifies the finite separation assertions used in the proof, the rounding and orbit margins and the relaxed ratio obstruction.
  - All 23 complex root choices, their 253 unordered pairs, numerical margins and four relaxed controls. Rational residuals certify proposed centers independently of floating-point accuracy.
- **Written argument · support** · [CubicSplitMass.md](../../proofs/CubicSplitMass.md#accounting-for-every-type-of-reduction) — Earlier effective mass input for nine selected orbits.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_trace_recovery.py
```

</details>

**Uses**

- [How large can the completely split part G of the cubic reference difference be under the simultaneous coefficient equations and the actual archimedean size gap?](phase.md#size-of-the-cubic-reference-split-part)

**Extends**

- [Can the simultaneous signed ideal, congruences at both factors of P and all orbit mass estimates prevent compensation of nonprincipal contributions?](phase.md#compensation-in-the-signed-cubic-ideal)
- [Can global arithmetic of the signed reductions exclude a compulsory cubic orbit or constrain their joint occurrence?](phase.md#global-constraints-on-the-70-cubic-orbits)

<a name="the-recovered-trace-as-a-simultaneous-denominator"></a>

### What joint restriction does the missing quadratic coefficient impose on the trace recovered from one exponent-23 candidate and its archimedean phase?

- **Setting** · P=8388607, θ=∛P, h=−εP^j, a=1+69j, j≥1, either sign. Positive pairwise coprime V,P,Z satisfy V³−εP^a=Z^23. Let m=1 for even Z and m=2 for odd Z.
- **Input** · Use the surviving class inputs V³&gt;P^(2.01a), (1+θ)c^23=V+h^23 θ with c in the pure cubic field and 2N(c)=Z. Write mc=x+yθ+zθ², q=|x|=m|Tr(2c)|/6. [CubicTraceRecovery.md](../../proofs/CubicTraceRecovery.md#decision)

**Conclusion under these assumptions**

The two recovered ratios y/x,z/x are convergents to fixed targets of the same phase with exact denominator q. All 20 positive-degree monomials through degree five are convergents with exact denominator q^d and the stated partial quotient lower bounds. Modulo q the numerator ratio y/z is a prescribed root of F, with a simultaneous linear-coefficient congruence. F has Galois group S23 and the no-root prime density exceeds 0.3678, leaving a density-zero set of possible q among integers.

**Argument**

Normalize the integral basis by parity, prove simultaneous coprimality, reduce the exact coefficient equation modulo the constant coordinate, determine the Galois group from two factor patterns, and use the original size gap and phase estimates with Legendre's criterion.

**Why it mattered in the search**

An individual nine-orbit trace can fail these arithmetic tests even without comparing two candidates. The prime density alone does not exclude the synchronized continued fraction denominators.

**What this argument left unresolved**

No proof that a shared denominator at the required precision must contain a forbidden prime or fail either numerator congruence. The surviving primitive branch remains open.

**Sources cited in the record** · [S679](../sources/s676.md#s679)

[Read the note](../../proofs/CubicTraceDenominator.md) · [Computation (claim)](../../scripts/verify_cubic_trace_denominator.py) · [Source record (JSON)](../records/the-recovered-trace-as-a-simultaneous-denominator.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicTraceDenominator.md](../../proofs/CubicTraceDenominator.md) — All stated candidates and phases, including full denominator congruences, prime density, irrationality and partial quotient bounds.
- **Computation · claim** · [verify_cubic_trace_denominator.py](../../scripts/verify_cubic_trace_denominator.py) — Exact finite calculations for the Galois group, nontrivial radical classes and numerical inequalities. No scan for candidate heights.
  - Full degree-23 coefficient polynomial over the integers, squarefree Frobenius factor patterns at 2 and 5 via degrees 1 through 23, split witness at 277, derangement fraction and approximation margins through degree five.
- **Written argument · support** · [CubicTraceRecovery.md](../../proofs/CubicTraceRecovery.md#two-coefficients-force-the-third) — Lower bound for the limiting trace over all 23 phases and the archimedean error from the actual equation.
- **Reference** · [websites.math.leidenuniv.nl](<https://websites.math.leidenuniv.nl/algebra/Lenstra-Chebotarev.pdf#page=3>) — Cycle types from polynomial factorizations and Chebotarev density.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_trace_denominator.py
```

</details>

**Uses**

- [What global factorization restriction does the integral cubic root impose on the reference difference, and can fixed finite local solvability tests exclude this class?](phase.md#prime-powers-in-the-cubic-reference-difference)

**Extends**

- [What do exact rational cubic reconstruction and shrinking proximity force, and how much signed data suffices when the original cubic equation is retained?](phase.md#recovering-a-cubic-candidate-from-nine-orbits)

<a name="finite-exclusion-for-the-simultaneous-trace-denominator"></a>

### Can the simultaneous trace approximations exclude a certified finite range of denominators across all 23 phases?

- **Setting** · P=8388607, θ=∛P, h=−εP^j, a=1+69j with j≥1 and either sign. Pairwise coprime positive V,P,Z satisfy V³−εP^a=Z^23.
- **Input** · Use V³&gt;P^(2.01a), (1+θ)c^23=V+h^23 θ, c in Q(θ) and 2N(c)=Z. For m=1 if Z is even and 2 otherwise write mc=x+yθ+zθ² and q=|x|. [CubicTraceDenominator.md](../../proofs/CubicTraceDenominator.md#a-test-on-one-candidate)

**Conclusion under these assumptions**

All such candidates satisfy q&gt;2^145000 and V&gt;2^3334977&gt;10^1000000. For each of the 23 analytic phases, no integers p,q with 2^30≤q≤2^145000 satisfy |q(U+W)−p|&lt;2^39 q^(−21/2).

**Argument**

Sum the two same-denominator approximations. For each phase and band propose a coprime multiplier pair by recursive Euclidean reduction and verify exact unimodularity, size and a rigorous ball residual. A nonzero integer of absolute value below one would result anywhere in the band.

**Why it mattered in the search**

This rules out a finite size range on the specified surviving branch. It leaves unbounded larger candidates open.

**What this argument left unresolved**

The determinant certificates terminate at a finite denominator. No upper bound closes the larger range and the polynomial congruences there remain open.

**Possible sources in related files** · [S679](../sources/s676.md#s679)

[Read the note](../../proofs/CubicDenominatorCutoff.md) · [Computation (claim)](../../scripts/verify_cubic_denominator_cutoff.py) · [Source record (JSON)](../records/finite-exclusion-for-the-simultaneous-trace-denominator.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicDenominatorCutoff.md](../../proofs/CubicDenominatorCutoff.md) — Derives the projection, determinant exclusion for entire closed bands, and the translation to V including both parities and signs.
- **Computation · claim** · [verify_cubic_denominator_cutoff.py](../../scripts/verify_cubic_denominator_cutoff.py) — Checks 92 unimodular determinant certificates, all phase denominators, projection constant and endpoints. No extrapolation beyond 2^145000.
  - All 23 phases and the four closed dyadic bands with successive log₂ endpoints 30,180,1600,15500,145000. python-flint 0.8.0, 302000-bit Arb and Acb enclosures.
- **Written argument · support** · [CubicTraceDenominator.md](../../proofs/CubicTraceDenominator.md#the-archimedean-condition-on-the-same-integers) — Common denominator, size bounds and simultaneous errors from the original equation.

Recorded checks from the repository root

```sh
uv run scripts/verify_cubic_denominator_cutoff.py
```

</details>

**Extends**

- [What joint restriction does the missing quadratic coefficient impose on the trace recovered from one exponent-23 candidate and its archimedean phase?](phase.md#the-recovered-trace-as-a-simultaneous-denominator)

**See also**

- [What do exact rational cubic reconstruction and shrinking proximity force, and how much signed data suffices when the original cubic equation is retained?](phase.md#recovering-a-cubic-candidate-from-nine-orbits)

<a name="cubic-pade-exclusion-at-23"></a>

### Can the norm identity 1+(2^23−1)=2^23 supply an auxiliary representative and exclude a range of genuine cubic triples?

- **Setting** · Pairwise coprime positive N,V,Z satisfying V³−εN=δZ^23 with ε,δ signs, in every placement.
- **Additional condition** · P=2^23−1, N=P^a d³ with a≥2, 3∤a, d≥1 arbitrary integers. No upper bound on V or Z is assumed.

**Conclusion under these assumptions**

max(N,V³)&gt;P^(201a/100). When d≤P^(101a/300) the cube exceeds this threshold. The earlier proof gave the smaller exponent 11a/8.

**Argument**

Certify absence of 23-torsion in the real cubic class group. Show 1+∛P generates the ordinary unit classes modulo 23rd powers after removing ideal powers. Use inertia at both factors of P to select the near-one roots, then compare integral Padé forms of consecutive degrees. Use the relative arguments of complex conjugates and a Cauchy estimate on the homogeneous form to improve the exponential cost.

**Why it mattered in the search**

Excludes the N-largest placement for these shapes, including N=(P^s t³)^r with r&gt;2, 3∤sr, s,t≥1 and t≤P^(101s/300).

**What this argument left unresolved**

Larger cubes are still possible under this bound. Separate phase and residue tests give further restrictions for special multipliers.

**Sources cited in the record** · [S588](../sources/s526.md#s588)

[Read the note](../../proofs/CubicPade23Sharp.md) · [Computation (supporting steps)](../../scripts/verify_cubic_pade_23.gp) · [Source record (JSON)](../records/cubic-pade-exclusion-at-23.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [CubicPade23.md](../../proofs/CubicPade23.md) — Earlier exponent 11/8. Supplies the class representation, nonvanishing and local contact for the sharper proof.
- **Computation · support** · [verify_cubic_pade_23.gp](../../scripts/verify_cubic_pade_23.gp) — bnfinit with exact units and bnfcertify(b,1) certify that the true class number divides 105, enough to exclude 23-torsion.
  - PARI/GP 2.15.4, polynomial x³−8388607 and radicand primes 47 and 178481.
- **Computation · support** · [verify_binomial_pade.py](../../scripts/verify_binomial_pade.py) — Proves the slope and intercept inequalities by rational series bounds and checks the polynomial identities in the indicated finite range.
  - 42 distinct exponents ±i/23 for 1≤i≤11 and 1/m for 3≤m≤23, degrees 0 through 8. Ratios 1 to 100 in steps of 1/16 and four overlaps. Integer a from 2 to 1000 for the degree range. Exact rational logarithm bounds for the numerical constants.
- **Reference** · [pari.math.u-bordeaux.fr](<https://pari.math.u-bordeaux.fr/dochtml/ref/General_number_fields.html#bnfcertify>) — The flag 1 certificate suffices to prove the quotient assertion.
- **Written argument · claim** · [CubicPade23Sharp.md](../../proofs/CubicPade23Sharp.md) — Bounds the two homogeneous polynomials at every complex embedding and combines the improved cost with the earlier local inequalities.
- **Computation · support** · [verify_cubic_family.py](../../scripts/verify_cubic_family.py) — Checks the strict slope and intercept comparisons for exponent 201/100.
  - Rational logarithm enclosures for P=8388607, 204.2, 613.6, 23, 2 and 4/3.

Recorded checks from the repository root

```sh
gp -q -f -s 128M scripts/verify_cubic_pade_23.gp
python3 -B scripts/verify_binomial_pade.py
python3 -B scripts/verify_cubic_family.py
```

</details>

**Uses**

- [How large is the gap below a power of h^r+1?](gaps.md#the-gap-below-a-right-hand-power)

**Extends**

- [How large can two elements of the same power class be when they approach one at matching places?](binomial.md#pade-comparison-in-one-power-class)

**See also**

- [Is the normalized cubic factor itself a p-th power?](cubes.md#norm-one-class-of-the-designated-power)

<a name="infinite-places-of-the-cubic-comparison-at-23"></a>

### Which infinite places match a centered analytic branch in the cubic Padé comparison at 23, and can correcting the phase recover a height saving?

- **Setting** · P=2^23−1, θ=∛P real, N=P^a d³ for integers a≥2, 3∤a and d≥1. Pairwise coprime positive N,V,Z satisfy V³−εN=δZ^23 with either sign. Put X=(log N)/3, D=log V−X, F=Q(θ), K=F(ζ₃), σθ=ζ₃θ with σ fixing ζ₃.
- **Additional condition** · D≥4. For the obstruction use products of exact cyclotomic twists of one centered K-approximant, triangle estimates through the analytic branch and separate projective heights. The simultaneous match is a case condition.
- **Input** · The proof in proofs/CubicPade23.md at 3f095556f4941017100cc64580bf3c0641ea92e1 supplies f=V−εdθ^a=g^i c^23, g=1+θ nontrivial modulo 23rd powers in F, c in F, −11≤i≤11. Its separate lower bound max(N,V³)&gt;P^(11a/8) is used only for the d=1 corollary. [CubicPade23.md](../../proofs/CubicPade23.md#the-cubic-class)

**Conclusion under these assumptions**

The offsets for c/σc are (t,−2t,t) modulo 23 and their conjugates. For t=0 one has D≤0.31X+72, incompatible with the reported lower bound if d=1 and a≥210. For i=0 every t gives D≤22X+80. For nonzero i and t, the matched fraction per twist is 1/22 even after grouping. At log V≥500 the tested credit falls below the separate height cost.

**Argument**

Normalize conjugates at infinity and track one discrete phase. Use a complex series for the diagonal Padé remainder and consecutive determinants. For nonzero offsets count cyclotomic extensions and bound centered precision by the height of the difference of 23rd powers.

**Why it mattered in the search**

Provides an archimedean upper bound on the simultaneous branch of a special cubic comparison and identifies the remaining large-V phase obstruction. The family includes Beal inputs when N is a suitable power.

**What this argument left unresolved**

The large-V range with nontrivial class and nonzero offset remains open. Exact phase corrections do not test further cancellation, shared denominators or other auxiliary forms. No claim that a specific offset occurs in a primitive equality.

**Possible sources in related files** · [S093](../sources/s076.md#s093) [S191](../sources/s151.md#s191) [S508](../sources/s451.md#s508) [S588](../sources/s526.md#s588)

[Read the note](../../proofs/CubicPadeInfinity.md) · [Computation (supporting steps)](../../scripts/verify_cubic_pade_infinity.py) · [Source record (JSON)](../records/infinite-places-of-the-cubic-comparison-at-23.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicPadeInfinity.md](../../proofs/CubicPadeInfinity.md) — All stated inputs with the reported class representation. Infinite place estimates, zero-class exception and obstruction for exact twists of one approximant. The review class certificate and finite lower bound are inputs.
- **Written argument · support** · [BinomialPowerGap.md](../../proofs/BinomialPowerGap.md#the-approximation-with-the-prescribed-denominator) — Diagonal binomial polynomials and denominator clearing. The new proof handles the complex remainder and signed exponents.
- **Computation · support** · [verify_cubic_pade_infinity.py](../../scripts/verify_cubic_pade_infinity.py) — Checks branch counts, 198 series and determinant cases including five terms from the first omitted order, and numerical inequalities. No class group computation repeated.
  - All 23 offsets, 22 nonzero twists, four subgroup sizes, signed nonzero i from −11 to 11 and degrees 0 through 8. Rational logarithm enclosures for the stated cutoffs.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_pade_infinity.py
```

</details>

**Uses**

- [Can the norm identity 1+(2^23−1)=2^23 supply an auxiliary representative and exclude a range of genuine cubic triples?](phase.md#cubic-pade-exclusion-at-23)

**See also**

- [Can contact at the simultaneous near-one branches of two cubic factor roots beat the height cost of their full phase product for a single candidate?](phase.md#contact-after-clearing-both-cubic-root-phases)
- [What precision and size would a second fraction need in the simultaneous diagonal binomial determinant test?](binomial.md#determinant-cost-of-the-simultaneous-binomial-approximations)

<a name="contact-after-clearing-both-cubic-root-phases"></a>

### Can contact at the simultaneous near-one branches of two cubic factor roots beat the height cost of their full phase product for a single candidate?

- **Setting** · Primitive nonunit V³−εU^a=δZ^m in any placement, independent reduced a, prime m&gt;3, real irrational α³=εU^a. Let K=Q(ζ₃,α), M=K(μ&#95;m), F&#95;i=V−ζ₃^i α, x^m=A=F₁/F₀, z^m=B=F₂/F₀.
- **Additional condition** · Assume A is not an mth power in K. Test one polynomial over M of total degree at most D, nonzero on the curve, using its contact and coefficient estimate after clearing the full orbit. Require nonzero evaluation for the product formula.

**Conclusion under these assumptions**

A and B are independent modulo mth powers over M. The sum r of phase contacts equals the zero order of the norm polynomial in T=A−1, hence r≤n≤mD for its actual degree n. The bound is attained. The maximal single contact lies between mD−(m−1)(m−2)/2 and mD for D≥m−1 and its maximizers survive specialization. The coefficient comparison leaves degree n−r and cannot give a strict height saving.

**Argument**

Use the S3 difference plane and the exact Kummer orbit. Clear both rotations, compare formal orders and degrees, use the reduced monomial basis for specialization and apply the product formula after removing the zero at the origin.

[Precedents and comparison](../METHODS.md#padé-bounds-radicals-and-cubic-trace-units)

**Why it mattered in the search**

An effective saving for one candidate on the missing-root branch could control its height. Simultaneous contact with fixed coefficients across phases does not supply that saving.

**What this argument left unresolved**

No bound on the residual value beyond coefficient estimates or on the candidate height. Coefficients changing with the phases and other height arguments are outside the comparison.

[Read the note](../../proofs/CubicPhaseContact.md) · [Computation (supporting steps)](../../scripts/verify_cubic_phase_contact.py) · [Source record (JSON)](../records/contact-after-clearing-both-cubic-root-phases.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicPhaseContact.md](../../proofs/CubicPhaseContact.md) — All stated placements and degrees, including the sharp uniform phase minimum, single-phase slope, equality examples and the precise coefficient comparison.
- **Computation · support** · [verify_cubic_phase_contact.py](../../scripts/verify_cubic_phase_contact.py) — Fourteen single-phase maxima and the two residue logarithms at each cubic embedding. No Beal example claimed.
  - Exact jets for m=5,7 and D=1 through 7. Three reductions above 211 on the relaxed square control 17³+2⁷=71².

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_phase_contact.py
```

</details>

**Extends**

- [What field and height does the difference ratio retain when the binomial root is missing?](binomial.md#height-of-the-binomial-difference-ratio)

**See also**

- [How many integer exponents on one fixed relative unit line preserve the inverse trace, and can a computable power isolate zero?](traces.md#inverse-trace-count-on-one-unit-line)
- [What precision and size would a second fraction need in the simultaneous diagonal binomial determinant test?](binomial.md#determinant-cost-of-the-simultaneous-binomial-approximations)

<a name="one-simultaneous-denominator-per-cubic-phase"></a>

### Can simultaneous approximations to one exponent-23 phase recur at arbitrarily separated heights beyond the finite cutoff?

- **Setting** · For each of the 23 fixed target pairs U,W, test all primitive triples of integers q,p,r with q≥2^30 and both errors below 2^38 q^(−23/2). No arithmetic equation is assumed for this count.
- **Input** · The 92 determinant certificates exclude q through 2^145000 for the summed approximation. [CubicDenominatorCutoff.md](../../proofs/CubicDenominatorCutoff.md#four-certificates-per-phase)
- **Input** · For application take P=8388607, θ=∛P, a=1+69j with j≥1 and h=−εP^j. Use primitive positive Z^23=V³+Ph^69 with V³&gt;P^(2.01a) and (1+θ)c^23=V+h^23 θ in the pure cubic field, 2N(c)=Z. [CubicTraceDenominator.md](../../proofs/CubicTraceDenominator.md#a-test-on-one-candidate)

**Conclusion under these assumptions**

At most one primitive triple meets the simultaneous approximation test per phase, with no upper cutoff. Across all j and both signs the surviving branch contains at most 22 candidates. Reusing one point in the polynomial comparison gives at most d/23 contact for nonzero diagonal degree d.

**Argument**

Pass to a ratio of two cubic linear forms approaching roots of the same degree-23 binomial at all embeddings. Construct an auxiliary polynomial of bidegree (23n+3,3) by interpolation. A four-column Wronskian forces a surviving derivative. Compare two heights by the integral norm and test the diagonal restriction separately.

**Why it mattered in the search**

This explicit count for unbounded heights needs no supplied prime profile. It cannot exclude a lone candidate or bound its height.

**What this argument left unresolved**

The count is explicit but gives no upper bound for the first denominator in a phase. The direct diagonal estimate does not rule out an isolated solution. No unrestricted Beal conclusion.

**Possible sources in related files** · [S679](../sources/s676.md#s679)

[Read the note](../../proofs/CubicPhaseUniqueness.md) · [Computation (supporting steps)](../../scripts/verify_cubic_phase_uniqueness.py) · [Source record (JSON)](../records/one-simultaneous-denominator-per-cubic-phase.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicPhaseUniqueness.md](../../proofs/CubicPhaseUniqueness.md) — Uniform comparison for all height ratios occurring after the finite certificates, including coefficient growth, contact, Wronskian nonvanishing, application to the stated branch and the single-point cost.
- **Computation · support** · [verify_cubic_phase_uniqueness.py](../../scripts/verify_cubic_phase_uniqueness.py) — Checks finite identities and constants. The written interpolation argument covers unbounded n.
  - Simple cubic residues at 277, exact coefficient and symbolic Wronskian checks for n=1 through 10, and affine exponent margins from n=3 onward.
- **Computation · support** · [verify_cubic_denominator_cutoff.py](../../scripts/verify_cubic_denominator_cutoff.py) — Earlier 92 projected determinant certificates used before the uniform comparison.
  - All 23 phases and four bands from 2^30 through 2^145000.
- **Written argument · support** · [CubicPadeInfinity.md](../../proofs/CubicPadeInfinity.md#gain-when-t-is-zero) — Excludes the centered phase in conjunction with the surviving size gap.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_phase_uniqueness.py
uv run scripts/verify_cubic_denominator_cutoff.py
```

</details>

**Uses**

- [Can the simultaneous trace approximations exclude a certified finite range of denominators across all 23 phases?](phase.md#finite-exclusion-for-the-simultaneous-trace-denominator)
- [Which infinite places match a centered analytic branch in the cubic Padé comparison at 23, and can correcting the phase recover a height saving?](phase.md#infinite-places-of-the-cubic-comparison-at-23)

**Extends**

- [What joint restriction does the missing quadratic coefficient impose on the trace recovered from one exponent-23 candidate and its archimedean phase?](phase.md#the-recovered-trace-as-a-simultaneous-denominator)

<a name="cross-phase-comparison-at-23"></a>

### Can two candidates with different exponent-23 phases be compared to reduce the count on the surviving branch?

- **Setting** · P=8388607, θ=∛P, a=1+69j for any j≥1, h=±P^j. Take pairwise coprime positive V,P,Z with V³+Ph^69=Z^23.
- **Setting** · For the separate contact test use two distinct phase targets with the same ratio orientation over K=Q(θ,ζ3) and only the supplied simultaneous real error exponent 23/2.
- **Additional condition** · For the count of one impose V³≤P^(46a/19) on each counted candidate. The pair inequality needs no such upper cutoff.
- **Input** · On the surviving branch V³&gt;P^(2.01a), (1+θ)c^23=V+h^23 θ in Q(θ), 2N(c)=Z. The trace certificates imply (log V)/23&gt;100000. [CubicDenominatorCutoff.md](../../proofs/CubicDenominatorCutoff.md#result)

**Conclusion under these assumptions**

Across all phases and signs at most one candidate lies in the stated size interval. Every distinct pair satisfies inequality (1) for each listed degree choice. For distinct phases at infinity the first-variable order after removing the full second binomial factor is at most d/22, sharply.

**Argument**

Compare ratios at their common simple roots over both factors of P. Truncated interpolation and a divided Wronskian give overlapping forbidden intervals for every height ratio after the elementary gap. At infinity count ordered conjugate pairs and price a nonzero Taylor term.

[Precedents and comparison](../METHODS.md#the-surviving-cubic-calculation-at-exponent-23)

**Why it mattered in the search**

This restricts how two solutions in the surviving class could coexist. The global count stays at most 22.

**What this argument left unresolved**

The comparison leaves open multiple candidates above the interval, and cannot exclude a lone candidate. The contact obstruction concerns termwise estimates only. No unrestricted Beal exclusion.

[Read the note](../../proofs/CubicCrossPhase.md) · [Computation (supporting steps)](../../scripts/verify_cubic_cross_phase.py) · [Source record (JSON)](../records/cross-phase-comparison-at-23.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicCrossPhase.md](../../proofs/CubicCrossPhase.md) — All pairs on the branch, all n≥2 with the stated truncations, and the distinct-phase termwise contact limitation over K.
- **Computation · support** · [verify_cubic_cross_phase.py](../../scripts/verify_cubic_cross_phase.py) — Exact interval overlaps and tail slope, nine coefficient, interpolation and Wronskian checks.
  - Six initial degree choices and n=5,6,7 for the affine tail, all 23 offsets.
- **Computation · support** · [verify_cubic_phase_uniqueness.py](../../scripts/verify_cubic_phase_uniqueness.py) — Checks the earlier nonpower witness and comparison identities.
  - proofs/Cubic roots modulo 277 and earlier interpolation for n=1 through 10.
- **Computation · support** · [verify_cubic_denominator_cutoff.py](../../scripts/verify_cubic_denominator_cutoff.py) — Replays all 92 certificates supporting the lower height input.
  - Four denominator bands for each of 23 phases through 2^145000.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_cross_phase.py
python3 -B scripts/verify_cubic_phase_uniqueness.py
uv run --offline scripts/verify_cubic_denominator_cutoff.py
```

</details>

**Uses**

- [Can the simultaneous trace approximations exclude a certified finite range of denominators across all 23 phases?](phase.md#finite-exclusion-for-the-simultaneous-trace-denominator)
- [Which infinite places match a centered analytic branch in the cubic Padé comparison at 23, and can correcting the phase recover a height saving?](phase.md#infinite-places-of-the-cubic-comparison-at-23)

**Extends**

- [Can simultaneous approximations to one exponent-23 phase recur at arbitrarily separated heights beyond the finite cutoff?](phase.md#one-simultaneous-denominator-per-cubic-phase)

<a name="mixed-finite-and-infinite-contact-at-23"></a>

### Can a polynomial or product in the two oriented ratios beat direct degree cost by combining diagonal finite and distinct infinite Taylor orders in the large cube range?

- **Setting** · Two distinct phases on the surviving primitive branch with P=8388607, θ=∛P, a=1+69j for j≥1, h=±P^j, V³+Ph^69=Z^23, (1+θ)c^23=V+h^23 θ and 2N(c)=Z. Use u=c/σc with the same orientation.
- **Additional condition** · Both V³≥P^(5a). Test termwise Taylor orders for arbitrary nonzero bivariate polynomials over K=Q(θ,ζ₃) against direct bidegree cost. No leading cancellation or coefficient gain is credited.
- **Input** · For X=a log P/3 and T=(log V)/23, T₂≥T₁&gt;100000 and min(X₁,X₂)≤T₁+T₂+3. The finite target pairs are diagonal and the distinct infinite targets have 506 ordered conjugates. [CubicCrossPhase.md](../../proofs/CubicCrossPhase.md)

**Conclusion under these assumptions**

After removing the two coordinate binomials and the difference factor, any nonconstant remainder has combined weighted order strictly below 0.999 times its direct degree cost. The binomials break even and the difference contributes at most its cost plus 3 per copy in unscaled logs.

**Argument**

Count diagonal and off-diagonal zeros on both coordinate slices, then intersect each irreducible factor with its first partial derivative. A weighted local length bound at all 23 diagonal points limits the remaining finite order. Use the earlier pair inequality and add orders on products.

[Precedents and comparison](../METHODS.md#the-surviving-cubic-calculation-at-exponent-23)

**Why it mattered in the search**

The large cube range cannot be covered by a leading degree saving from this combined order comparison alone. The count of at most 22 candidates is unchanged.

**What this argument left unresolved**

No candidate is excluded. Pairs outside this size range, stronger arithmetic cancellation and comparisons with different variables remain open. Real approximation alone does not supply the finite contact or the difference inequality.

[Read the note](../../proofs/CubicMixedContact.md) · [Computation (supporting steps)](../../scripts/verify_cubic_mixed_contact.py) · [Source record (JSON)](../records/mixed-finite-and-infinite-contact-at-23.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicMixedContact.md](../../proofs/CubicMixedContact.md) — All degrees and multiplicities over K, including the three exceptions, and abstract weights satisfying the stated numerical inputs.
- **Computation · support** · [verify_cubic_mixed_contact.py](../../scripts/verify_cubic_mixed_contact.py) — Exact rational checks of the dimension formulas and strict numerical margins.
  - Quadratic interpolation grids for two dimension identities, both concavity endpoints and three polar inequalities.
- **Computation · support** · [verify_cubic_cross_phase.py](../../scripts/verify_cubic_cross_phase.py) — Rechecks the prior phase and finite comparison controls.
  - All phase offsets and earlier finite comparison constants and nine interpolation cases.
- **Computation · support** · [verify_cubic_phase_uniqueness.py](../../scripts/verify_cubic_phase_uniqueness.py) — Rechecks the nonpower witness used for conjugacy.
  - Roots modulo 277 and earlier n=1 through 10 controls.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_mixed_contact.py
python3 -B scripts/verify_cubic_cross_phase.py
python3 -B scripts/verify_cubic_phase_uniqueness.py
```

</details>

**Uses**

- [Which infinite places match a centered analytic branch in the cubic Padé comparison at 23, and can correcting the phase recover a height saving?](phase.md#infinite-places-of-the-cubic-comparison-at-23)

**Extends**

- [Can two candidates with different exponent-23 phases be compared to reduce the count on the surviving branch?](phase.md#cross-phase-comparison-at-23)

<a name="height-separation-by-the-trace-of-a-cubic-quotient"></a>

### Can arithmetic cancellation in all three conjugates and exact ideal denominators separate candidates of different phases beyond the two-ratio Taylor comparison?

- **Setting** · Two distinct primitive candidates with P=8388607, θ=∛P, a=1+69j for any j≥1, h=±P^j and V³+Ph^69=Z^23. Write H=log V, T=H/23, X=a log P/3 with T₁≤T₂.
- **Additional condition** · For the 31/15 gap only, both V³≥P^(5a). For the 17/6 gap assume a₁≤a₂ and H₂≥(23/11)X₂. The general pair inequality has no extra size or phase restriction.
- **Input** · On the branch H&gt;2.01X, (1+θ)c^23=V+h^23 θ with c in the pure cubic field and 2N(c)=Z. [CubicCrossPhase.md](../../proofs/CubicCrossPhase.md#one-candidate-in-a-common-size-interval)

**Conclusion under these assumptions**

For b the matched common ideal norm, min(Hᵢ−Xᵢ)+3 min Xᵢ+4 log b &lt; 6(T₁+T₂)+log 2. In the stated large cube range H₂/H₁&gt;31/15 across all phases and signs. Removing at most one candidate with H≤(46/19)X leaves all pair ratios above 5/4. The ordered exponent condition with H₂≥(23/11)X₂ gives a ratio above 17/6.

**Argument**

Cancel the twist in r=c₁/c₂, remove matched ideal factors and clear the norm of r³/N(r)−1 by an integral trace identity. Compute exact depths over P and use the small real conjugate with norm one controlling the complex pair.

**Attribution and scope**

The argument uses cancellation in the trace of a quotient after clearing a shared denominator. Its conclusion separates two possible heights. It cannot by itself eliminate the first candidate.

[Precedents and comparison](../METHODS.md#the-surviving-cubic-calculation-at-exponent-23)

**Why it mattered in the search**

Gives at most one such candidate in each closed log height interval &#91;L,31L/15&#93; with L positive, including the range where the earlier mixed termwise comparison loses.

**What this argument left unresolved**

A necessary gap gives no upper height and leaves a lone candidate and widely separated pairs open. No reduction in the absolute count of 22 or unrestricted Beal conclusion.

[Read the note](../../proofs/CubicPairTrace.md) · [Computation (supporting steps)](../../scripts/verify_cubic_pair_trace.py) · [Source record (JSON)](../records/height-separation-by-the-trace-of-a-cubic-quotient.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicPairTrace.md](../../proofs/CubicPairTrace.md) — All distinct pairs in the stated branch, both signs, matched denominators including 2 and 23, exact depths and archimedean estimates, including the two spacing corollaries.
- **Written argument · support** · [CubicCrossPhase.md](../../proofs/CubicCrossPhase.md#one-candidate-in-a-common-size-interval) — At most one candidate lies at or below the earlier threshold used for the 5/4 corollary.
- **Computation · support** · [verify_cubic_pair_trace.py](../../scripts/verify_cubic_pair_trace.py) — Checks the trace identity, inequalities and matching of linear factors. Local controls do not give global candidates.
  - 343 polynomial interpolation nodes, exact real bound constants and nine split local controls modulo 19^24.
- **Computation · support** · [verify_cubic_reference_difference.py](../../scripts/verify_cubic_reference_difference.py) — Rechecks the earlier local denominator evidence.
  - 16 dyadic lifts, patches at 3, 23, 47 and 178481 and 1058 split controls.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_pair_trace.py
python3 -B scripts/verify_cubic_reference_difference.py
```

</details>

**Uses**

- [What global factorization restriction does the integral cubic root impose on the reference difference, and can fixed finite local solvability tests exclude this class?](phase.md#prime-powers-in-the-cubic-reference-difference)

**Extends**

- [Can two candidates with different exponent-23 phases be compared to reduce the count on the surviving branch?](phase.md#cross-phase-comparison-at-23)
- [Can a polynomial or product in the two oriented ratios beat direct degree cost by combining diagonal finite and distinct infinite Taylor orders in the large cube range?](phase.md#mixed-finite-and-infinite-contact-at-23)

<a name="cancellation-of-three-cubic-phases"></a>

### Can three candidates on the surviving exponent-23 branch cancel their phases simultaneously and force spacing beyond the pair bounds?

- **Setting** · Three distinct primitive candidates with P=8388607, θ=∛P, a&#95;i=1+69j&#95;i for j&#95;i≥1, h&#95;i=±P^j&#95;i, V&#95;i³+Ph&#95;i^69=Z&#95;i^23. Put H&#95;i=log V&#95;i, X&#95;i=a&#95;i log P/3 and T&#95;i=H&#95;i/23 in increasing order.
- **Additional condition** · For the factor 5.27 assume H&#95;i&gt;46X&#95;i/19 for all three and that their phases form an arithmetic progression in some order modulo 23. The general weighted inequality requires neither condition.
- **Input** · On this branch H&#95;i&gt;2.01X&#95;i, (1+θ)c&#95;i^23=V&#95;i+h&#95;i^23 θ with 2N(c&#95;i)=Z&#95;i, and the phases k&#95;i are distinct. [CubicPhaseUniqueness.md](../../proofs/CubicPhaseUniqueness.md#uniform-decision)

**Conclusion under these assumptions**

Every nonzero integer vector r with sum zero, phase dot product zero modulo 23 and n=Σ|r&#95;i|≤10 gives min(H&#95;i−X&#95;i)+min X&#95;i≤Σ|r&#95;i|T&#95;i+n. Such a vector always exists. After the earlier possible exception, every arithmetic progression triple has H₃/H₁&gt;5.27.

**Argument**

Cancel all archimedean offsets and common finite roots in a product of oriented ratios. Strict concavity of a logarithmic curve prevents exact equality. Combine the product formula with the preceding trace gap.

[Precedents and comparison](../METHODS.md#the-surviving-cubic-calculation-at-exponent-23)

**Why it mattered in the search**

A phase-sensitive condition beyond the pair comparisons, applying across the signs and exponent indices of the cubic family. Widely spaced triples can still survive.

**What this argument left unresolved**

The ceiling of 22 stays unchanged. No height upper bound, exclusion of single candidates or unrestricted Beal conclusion follows.

[Read the note](../../proofs/CubicTriple.md) · [Computation (supporting steps)](../../scripts/verify_cubic_triple.py) · [Source record (JSON)](../records/cancellation-of-three-cubic-phases.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicTriple.md](../../proofs/CubicTriple.md) — All triples under the stated hypotheses, including the nonvanishing argument, finite and real estimates, progression bound and a comparison of inequalities on abstract real weights.
- **Computation · support** · [verify_cubic_triple.py](../../scripts/verify_cubic_triple.py) — Exact relation lengths, exponential and spacing margins, and the phase-dependent difference on the control. No construction of integer candidates.
  - All 21 normalized phase ratios with absolute weights summing to at most ten, two progression cases and one pair-compatible normalized control.
- **Written argument · support** · [CubicPadeInfinity.md](../../proofs/CubicPadeInfinity.md#one-phase-determines-all-embeddings) — Phase offsets at all infinite embeddings.
- **Written argument · support** · [CubicCrossPhase.md](../../proofs/CubicCrossPhase.md#common-finite-roots) — Common finite roots, absolute heights and lower cutoff.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_triple.py
```

</details>

**Uses**

- [Can two candidates with different exponent-23 phases be compared to reduce the count on the surviving branch?](phase.md#cross-phase-comparison-at-23)
- [Can simultaneous approximations to one exponent-23 phase recur at arbitrarily separated heights beyond the finite cutoff?](phase.md#one-simultaneous-denominator-per-cubic-phase)

**Extends**

- [Can arithmetic cancellation in all three conjugates and exact ideal denominators separate candidates of different phases beyond the two-ratio Taylor comparison?](phase.md#height-separation-by-the-trace-of-a-cubic-quotient)

<a name="cancellation-of-larger-cubic-phase-sets"></a>

### Can direct product cancellation on four or more cubic phases improve the pair and triple bounds or the absolute count?

- **Setting** · Distinct candidates of the surviving primitive exponent-23 branch with P=8388607, a&#95;i=1+69j&#95;i, j&#95;i≥1, h&#95;i=±P^j&#95;i, V&#95;i³+Ph&#95;i^69=Z&#95;i^23. Order T&#95;i=(log V&#95;i)/23 increasingly and write X&#95;i=a&#95;i log P/3.
- **Additional condition** · Set aside the at most one candidate with 23T&#95;i≤46X&#95;i/19. For nonvanishing and the inequality use weights with zero sum, zero phase sum modulo 23 and total absolute weight at most ten. Count the direct sum of ratio heights.
- **Input** · The cubic representation, common finite roots, phase formula, height bound and pair inequality of the three-phase comparison hold. [CubicTriple.md](../../proofs/CubicTriple.md)

**Conclusion under these assumptions**

The product inequality extends to larger subsets. Every ordered triple has T₃/T₁&gt;85/24. Four phases can add a restriction at lengths four and six, with explicit controls separating these from pair and triple bounds. At four phases and length at least eight, or at five or more phases, the direct cost already exceeds the specified gain. The inequalities accommodate all 22 phase labels as abstract weights.

**Argument**

The earliest archimedean error dominates by pair spacing. Apply the product formula, compare costs by ordered support and construct two four-phase controls and a full 22-phase abstract model.

[Precedents and comparison](../METHODS.md#the-surviving-cubic-calculation-at-exponent-23)

**Why it mattered in the search**

Locates which larger phase comparisons can add information. Does not improve the upper count or produce integer candidates.

**What this argument left unresolved**

These estimates permit arbitrarily separated heights. Arithmetic savings on the actual denominators and a separate upper height argument remain open.

[Read the note](../../proofs/CubicPhaseSets.md) · [Computation (supporting steps)](../../scripts/verify_cubic_phase_sets.py) · [Source record (JSON)](../records/cancellation-of-larger-cubic-phase-sets.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicPhaseSets.md](../../proofs/CubicPhaseSets.md) — Nonvanishing for weights through ten, pair consequences, direct cost limitations and abstract weights. Longer weights use only the numerical cost comparison.
- **Computation · support** · [verify_cubic_phase_sets.py](../../scripts/verify_cubic_phase_sets.py) — Verifies both profile separations and rational margins for dominance, spacing and redundancy.
  - Two rational four-phase profiles, all triples therein and their relations of length at most ten, four-term cost checks at lengths eight and ten.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_phase_sets.py
```

</details>

**Uses**

- [Can arithmetic cancellation in all three conjugates and exact ideal denominators separate candidates of different phases beyond the two-ratio Taylor comparison?](phase.md#height-separation-by-the-trace-of-a-cubic-quotient)

**Extends**

- [Can three candidates on the surviving exponent-23 branch cancel their phases simultaneously and force spacing beyond the pair bounds?](phase.md#cancellation-of-three-cubic-phases)
