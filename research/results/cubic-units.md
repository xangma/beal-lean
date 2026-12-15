# Cubic units and ramification

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

Here the degree-three field comes from a cubic factor of the equation. The restrictions on the primes that ramify, the unit rank and the allowed local classes determine which height arguments apply.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Can the cubic exponent be bounded only by the prime support of the selected noncube term, including targets divisible by three?](#cubic-exponent-from-the-base-radical) · proved
- [Can inertia at the companion exponent remove the restriction on cube size?](#ramified-cubic-unit-exclusions) · proved
- [Can one ramified prime bound the cubic target exponent even when the terms have comparable sizes?](#cubic-exponent-from-one-ramified-prime) · proved
- [Which degree-m trace and unit data use the mth-power companion on the irrational cubic branch?](#cubic-trace-unit-and-ramification) · proved
- [Do the degree-m trace, unit and denominator data alone yield a subquadratic height estimate on the irrational cubic branch?](#relaxed-controls-for-the-cubic-trace-unit) · proved
- [Can a cubic norm-one element supply a comparison simultaneously for many different bases and companion exponents?](#cubic-unit-family-with-moving-exponent) · proved
- [How small can one term be at large target exponent with two fixed cube-free parts?](#logarithmic-sizes-with-two-fixed-cube-free-parts) · proved
- [Can one avoid paying twice for the height of a generator when using the cubic norm at one ramified prime?](#linear-unit-cost-for-the-cubic-exponent) · proved
- [How deep a power modulo torsion can the single conjugate quotient of the norm-one unit be on the irrational cubic missing-root branch?](#rank-one-exponent-of-the-cubic-unit-ratio) · proved

## Statements and arguments

<a name="cubic-exponent-from-the-base-radical"></a>

### Can the cubic exponent be bounded only by the prime support of the selected noncube term, including targets divisible by three?

- **Setting** · Take pairwise coprime integers N,V,Z&gt;1 with V³−εN=δZ^m for signs ε,δ and prime m≥5. N is not a cube. The proof does not assume the third power label on N.
- **Setting** · D is the product of primes dividing N with multiplicity not divisible by three, J is the product of the other primes of N, S=1+log(DJ).
- **Input** · If 3 divides Z then 3 splits in the cubic field into two places of residue degree one. Away from 3 the positive valuations of the real cubic factor above Z are multiples of m. [CubicNormFactor.md](../../proofs/CubicNormFactor.md#the-complete-obstruction)

**Conclusion under these assumptions**

m≤10^35 D J² S^4 without a class number exclusion or a condition on Z modulo 3. For N=U^a with 3∤a and cube-free U this is 10^35 rad(U)(1+log rad(U))^4, independent of a.

**Argument**

Use a rank-two group of norm-one units outside 3 when needed. Bound the height product on a basis including a root away from 3. Control local residue groups after saturation using norms, sum the local logarithm bounds, and eliminate the regulator and class number using the cubic discriminant.

**Why it mattered in the search**

Effective exponent cutoff as the base varies, even for comparable terms, arbitrarily large repeated factors and targets supported at 3. It does not give a uniform absolute bound over all supports.

**What this argument left unresolved**

The numerical cutoff is large and depends on support. It gives no absolute height bound. The case of a cubic selected term is outside this calculation.

**Sources cited in the record** · [S014](../sources/s001.md#s014) [S206](../sources/s151.md#s206) [S560](../sources/s526.md#s560)

[Read the note](../../proofs/CubicRadicalCutoff.md) · [Computation (supporting steps)](../../scripts/verify_cubic_unit_lattice.py) · [Source record (JSON)](../records/cubic-exponent-from-the-base-radical.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicRadicalCutoff.md](../../proofs/CubicRadicalCutoff.md) — All stated noncube inputs including the separate pure power of three case, the prime 2, inert primes and class number divisors. The explicit logarithm estimates are external inputs.
- **Computation · support** · [verify_cubic_unit_lattice.py](../../scripts/verify_cubic_unit_lattice.py) — Checks the geometry, 46 primes in the ramified and inert models, and the factors used to combine the field, local and archimedean inequalities. Checks 1312 identities including 152 pure powers of three and 168 mixed targets divisible by three. No search for Beal candidates.
  - The 184 rank-two and 8688 rank-three rational lattices described in the predecessor. Finite residue group checks at every prime through 200. Rational bounds on the main constants. Signed norm identities for coprime V=2..30, Z=2..20, m=5,7 and δ=±1 with noncube N=|V³−δZ^m|&gt;1.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=7>) — Bérczes et al., Lemma 3.1, lower regulator and upper class number times regulator bounds.
- **Reference** · [archive.ymsc.tsinghua.edu.cn](<https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6782-11511_2013_Article_106.pdf#page=8>) — Yu, p-adic logarithmic forms and a problem of Erdős, Theorem 1 with (1.6), (1.9), (1.22), (1.28) and (1.30) for odd primes.
- **Reference** · [msp.org](<https://msp.org/ant/2025/19-4/ant-v19-n4-s.pdf#page=69>) — Gherga and Siksek, Theorems 5.4 and 5.5, Yu at 2 and Matveev at infinity.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_unit_lattice.py
```

</details>

**Uses**

- [Can one avoid paying twice for the height of a generator when using the cubic norm at one ramified prime?](cubic-units.md#linear-unit-cost-for-the-cubic-exponent)
- [What exactly obstructs a p-th root of the primitive cubic norm-one factor?](cubes.md#ideal-and-unit-criterion-for-the-cubic-factor)

**Extends**

- [Can one ramified prime bound the cubic target exponent even when the terms have comparable sizes?](cubic-units.md#cubic-exponent-from-one-ramified-prime)

**See also**

- [How large must the product of retained companion primes be at a target divisible by three?](cubes.md#classical-level-bound-at-a-target-divisible-by-three)

<a name="ramified-cubic-unit-exclusions"></a>

### Can inertia at the companion exponent remove the restriction on cube size?

- **Setting** · Pairwise coprime positive integers N,V,Z satisfying V³−εN=δZ^m in any placement, ε,δ signs.
- **Additional condition** · b≥8, b≡2 mod 6, P=b³−1 cube-free. Prime m≥73 divides P and does not divide the class number of ℚ(∛P). Write N=P^a d³, a≥2, 3∤a, 1≤d≤P^(am/144), a,d integers.

**Conclusion under these assumptions**

No such triple exists, without any upper bound on V. The eight pairs (b,m) in the proof satisfy the needed hypotheses.

**Argument**

The characteristic-m valuation forces the trivial unit class. Combine the finite depths at every divisor of P with the product with the complex conjugate at infinity.

**Why it mattered in the search**

In each certified family all three placements are impossible, including N=P^r for every r&gt;2 with 3∤r and the indicated range of additional cube factors.

**What this argument left unresolved**

Requires the ramified exponent, the class test and the restriction on d.

**Possible sources in related files** · [S588](../sources/s526.md#s588)

[Read the note](../../proofs/CubicRamifiedExclusion.md) · [Computation (supporting steps)](../../scripts/verify_cubic_family.py) · [Source record (JSON)](../records/ramified-cubic-unit-exclusions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicRamifiedExclusion.md](../../proofs/CubicRamifiedExclusion.md) — All b,m under the stated hypotheses and application of the eight class certificates.
- **Computation · support** · [verify_cubic_family.py](../../scripts/verify_cubic_family.py) — Checks the strict comparison at b=8,m=73,a=2, the worst endpoint.
  - Rational logarithm intervals at 511 and 2.
- **Computation · support** · [verify_cubic_ramified.gp](../../scripts/verify_cubic_ramified.gp) — Checks prime divisibility, cube-free radicands and quotient certificates showing absence of m-torsion.
  - PARI/GP 2.15.4 at (b,m)=(8,73),(14,211),(20,421),(32,151),(38,1483),(44,283),(50,2551),(56,103).

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_family.py
gp -q -f -s 128M scripts/verify_cubic_ramified.gp
```

</details>

**Uses**

- [Can a cubic norm-one element supply a comparison simultaneously for many different bases and companion exponents?](cubic-units.md#cubic-unit-family-with-moving-exponent)

**Extends**

- [How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?](binomial.md#mass-of-order-primes-from-a-binomial-factor-root)

<a name="cubic-exponent-from-one-ramified-prime"></a>

### Can one ramified prime bound the cubic target exponent even when the terms have comparable sizes?

- **Setting** · Pairwise coprime positive integers N,V,Z&gt;1 satisfy V³−εN=δZ^m with either sign in both positions and prime m≥5. On Beal inputs N is also a power.
- **Setting** · Write B=max(1,h(g),log q), λ=v&#95;q(N) log q/log N, T=10+log m, H=log max(N,V³)/3.
- **Additional condition** · Assume 3∤Z, choose q|N with 3∤v&#95;q(N), and assume m does not divide the class number of F=Q(∛N). Choose a norm-one unit g generating the units modulo mth powers.

**Conclusion under these assumptions**

m≤240000 B² T²/λ. If m&gt;240000 B T²/λ then H≤40000 B² T²/λ. For N=U^a with U fixed cube-free and 3∤a this bounds m effectively independently of a on the 3∤Z branch after allowing the class number divisors.

**Argument**

Use a real norm-one ratio and the same two logarithms at infinity and the ramified place. Total ramification bounds the order parameter by three even at large q.

**Why it mattered in the search**

This requires no size deficit. It controls a cubic subfamily of the missing-root problem without assuming extraction, with costs in one unit height and the share of N on one prime.

**What this argument left unresolved**

Unit heights need not stay small. The weight can shrink for unrestricted N. This leaves 3|Z and class number obstructions, and does not control every exponent or height as the base varies.

**Sources cited in the record** · [S445](../sources/s376.md#s445) [S814](../sources/s751.md#s814)

[Read the note](../../proofs/CubicRamifiedPrimeBound.md) · [Computation (supporting steps)](../../scripts/verify_cubic_norm_exclusion.py) · [Source record (JSON)](../records/cubic-exponent-from-one-ramified-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicRamifiedPrimeBound.md](../../proofs/CubicRamifiedPrimeBound.md) — All qualifying primes including 2 and 3. Includes the zero unit exponent, the lower height bound from Z&gt;1, and the large exponent absorption step.
- **Computation · support** · [verify_cubic_norm_exclusion.py](../../scripts/verify_cubic_norm_exclusion.py) — Checks the logarithm coefficients, height absorption and the unit norm separation with rational inequalities. These checks do not replace either external theorem.
  - Rational constant bounds at m=5 and q=2, the minimal height and prime endpoints. Also test the cubic identities in the moving family.
- **Reference** · [numdam.org](<https://www.numdam.org/item/10.5802/jtnb.1055.pdf#page=9>) — He, Pu, Shen and Togbé, Lemma 3.1, Laurent's two real logarithms estimate with coefficient 17.9.
- **Reference** · [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=4>) — Bugeaud and Laurent, Théorème 3 and the common residue order on page 3. The valuation is normalized by v&#95;q(q)=1.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_norm_exclusion.py
```

</details>

**Extends**

- [Can two cube-free parts bound the exponent of a target coprime to three?](cubes.md#target-exponent-with-a-cubic-unit-factor)
- [Can the norm-one unit for b³−1 exclude all cube sizes at every sufficiently large prime exponent apart from the class number exceptions?](cubes.md#all-large-primes-in-the-moving-cubic-family)

**See also**

- [What exactly obstructs a p-th root of the primitive cubic norm-one factor?](cubes.md#ideal-and-unit-criterion-for-the-cubic-factor)
- [Can we bound the difference ratio when the binomial root is missing?](abc.md#uniform-height-for-binomial-difference-units)

<a name="cubic-trace-unit-and-ramification"></a>

### Which degree-m trace and unit data use the mth-power companion on the irrational cubic branch?

- **Setting** · Primitive positive nonunit sum of N=U^a, V^3, W with V^3−εN=δW in any placement. Use an irrational real cube root α of εN, K=Q(ζ₃,α), A=(V−ζ₃α)/(V−α), prime m&gt;3 and x^m=A. Put J=K(x), P=1/(1−x), C=1/(1−A), u=P^m/C. The genuine input has W=Z^m. To test the listed identities alone allow arbitrary integer W&gt;1.
- **Additional condition** · A is not an mth power in K.

**Conclusion under these assumptions**

The trace, norm, unit support, local profile over U away from 3m, and reduced denominator hold even without a companion power. Tr(u inverse)=m, Tr(u) has leading term m^m C^(m−1), and |3m h(P)−log H|≤(3m+10)log 2. At ℓ outside 3mU the relative discriminant norm has depth 4(m−1) exactly if m does not divide vℓ(W), and zero otherwise.

**Argument**

Newton sums and power heights for the transformed binomial, valuation profiles, then local tame ramification and transitivity on the three factors.

[Precedents and comparison](../METHODS.md#padé-bounds-radicals-and-cubic-trace-units)

**Why it mattered in the search**

Separates the power-dependent ramification restriction from identities that merely recover the parameter and gives the exact arithmetic obstruction at all omitted primes.

**What this argument left unresolved**

The relaxed controls do not satisfy the ramification restriction used by the conjugate comparison. Eliminating the remaining dependence on m for genuine inputs remains open.

[Read the note](../../proofs/CubicTraceUnit.md) · [Computation (supporting steps)](../../scripts/verify_cubic_trace_unit.py) · [Source record (JSON)](../records/cubic-trace-unit-and-ramification.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicTraceUnit.md](../../proofs/CubicTraceUnit.md) — Uniform in m, irrational cubic, all signs. Includes an absolute unit height comparison and the exact equivalence between unramifiedness outside 3mU and the prime-to-3m part of W being an mth power.
- **Computation · support** · [verify_cubic_trace_unit.py](../../scripts/verify_cubic_trace_unit.py) — 76 split parameters and 12 local profiles, finite polynomial and Hensel checks only.
  - (m,p)=(5,11),(7,29),(11,23),(13,53). All nonzero x mod p with x^m≠1, Newton coefficients and local depths 1,2,4.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_trace_unit.py
```

</details>

**See also**

- [What field and height does the difference ratio retain when the binomial root is missing?](binomial.md#height-of-the-binomial-difference-ratio)
- [Does the specified global binomial ratio root give the double-logarithmic height bound without any order-prime mass restriction?](binomial.md#double-log-height-from-three-binomial-factors)
- [If the factor ratio has no root, can its conjugates give an unramified extension?](binomial.md#unramified-combinations-of-binomial-factor-ratios)

<a name="relaxed-controls-for-the-cubic-trace-unit"></a>

### Do the degree-m trace, unit and denominator data alone yield a subquadratic height estimate on the irrational cubic branch?

- **Setting** · Primitive positive nonunit sum of N=U^a, V^3, W with V^3−εN=δW in any placement. Use an irrational real cube root α of εN, K=Q(ζ₃,α), A=(V−ζ₃α)/(V−α), prime m&gt;3 and x^m=A. Put J=K(x), P=1/(1−x), C=1/(1−A), u=P^m/C. The genuine input has W=Z^m. To test the listed identities alone allow arbitrary integer W&gt;1.
- **Additional condition** · For the controls set a=4 and U a power of two. Omit the unramifiedness condition outside 3mU. The missing-root property will follow from a depth-one prime of W.

**Conclusion under these assumptions**

For every prime m&gt;3 and each placement, exact primitive two-power sums with fixed K and d=log 2 realize all listed trace, norm, unit and denominator data with arbitrarily large h(P). A family has log(1+h(P))=m² log m−log m+O(1), so the numerical quadratic scale plus those data does not imply a subquadratic multiplier on d+log m.

**Argument**

Prescribe a simple omitted prime by CRT and choose the exponent on 2 to control height with fixed cubic field. Apply the trace height comparison.

[Precedents and comparison](../METHODS.md#padé-bounds-radicals-and-cubic-trace-units)

**Why it mattered in the search**

Rules out an improvement from these identities alone. The controls fail the power and ramification hypotheses, so no genuine equality is eliminated.

**What this argument left unresolved**

The relaxed controls do not satisfy the ramification restriction used by the conjugate comparison. Eliminating the remaining dependence on m for genuine inputs remains open.

[Read the note](../../proofs/CubicTraceUnit.md) · [Computation (supporting steps)](../../scripts/verify_cubic_trace_unit.py) · [Source record (JSON)](../records/relaxed-controls-for-the-cubic-trace-unit.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicTraceUnit.md](../../proofs/CubicTraceUnit.md) — All prime m&gt;3 and all placements with only the companion power relaxed. The controls force ramification above a prime larger than m.
- **Computation · support** · [verify_cubic_trace_unit.py](../../scripts/verify_cubic_trace_unit.py) — 12 exact relaxed integer controls at B=31 and 12 checks using modular exponentiation for the large parameter.
  - For m=5,7,11,13 take ℓ=719,11,53,17 respectively. All three placements, B=31 and B=1+3m^(m²).

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_trace_unit.py
```

</details>

**Uses**

- [Which degree-m trace and unit data use the mth-power companion on the irrational cubic branch?](cubic-units.md#cubic-trace-unit-and-ramification)

**See also**

- [What field and height does the difference ratio retain when the binomial root is missing?](binomial.md#height-of-the-binomial-difference-ratio)
- [Does the specified global binomial ratio root give the double-logarithmic height bound without any order-prime mass restriction?](binomial.md#double-log-height-from-three-binomial-factors)
- [If the factor ratio has no root, can its conjugates give an unramified extension?](binomial.md#unramified-combinations-of-binomial-factor-ratios)

<a name="cubic-unit-family-with-moving-exponent"></a>

### Can a cubic norm-one element supply a comparison simultaneously for many different bases and companion exponents?

- **Setting** · Pairwise coprime positive integers N,V,Z satisfying V³−εN=δZ^m in any placement, ε,δ signs.
- **Additional condition** · b≥2^48, b≡2 mod 6, P=b³−1 cube-free, N=P^a d³ with a≥2, 3∤a, d≥1 integers. Take prime √b≤m≤b^(2/3) not dividing the class number of ℚ(∛P).

**Conclusion under these assumptions**

max(N,V³)&gt;P^(am/9). At most six primes in this interval are excluded by the class hypothesis for each b. The admissible b have lower density at least 1/6−1/64 among all positive integers.

**Argument**

Use the unit b−∛P, inertia at each divisor of P and consecutive Padé forms. Bound the class number with Minkowski and count cube-free b³−1 by elementary lifting.

**Why it mattered in the search**

If d≤P^(a(m−9)/27) the cube must exceed P^(am/9) and the placement N=V³+Z^m is impossible. Includes whole power terms with bases P^s t³.

**What this argument left unresolved**

The six possible exceptions vary with b. The argument does not give an upper bound for a very large cube.

**Sources cited in the record** · [S507](../sources/s451.md#s507)

[Read the note](../../proofs/CubicUnitFamily.md) · [Computation (supporting steps)](../../scripts/verify_cubic_family.py) · [Source record (JSON)](../records/cubic-unit-family-with-moving-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicUnitFamily.md](../../proofs/CubicUnitFamily.md) — All parameters, both signs, the case m dividing P, the uniform exception count and the lower density argument.
- **Computation · support** · [verify_cubic_family.py](../../scripts/verify_cubic_family.py) — Checks the constant inequalities, verifies a cube-free example and finds 116 primes in the sample. The class-number argument guarantees at least 110 covered without identifying individual exceptions.
  - Exact rational series bounds at the stated endpoints. Degree choices at 2≤a≤1000 and nine exponents through degree eight. Trial division at b=281474976710690 and the first 2048 integers above its square root.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2025/LectureNotes14.pdf#page=7>) — Minkowski ideal class bound, Theorem 14.20.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_family.py
```

</details>

**Extends**

- [Can the norm identity 1+(2^23−1)=2^23 supply an auxiliary representative and exclude a range of genuine cubic triples?](phase.md#cubic-pade-exclusion-at-23)

<a name="logarithmic-sizes-with-two-fixed-cube-free-parts"></a>

### How small can one term be at large target exponent with two fixed cube-free parts?

- **Setting** · Fix coprime positive cube-free a,b with (a,b)≠(1,1). Let ax³+by³=Zᵖ&gt;1 for signed nonzero integers x,y with gcd(ax,by)=1, Z&gt;1 and p≥5 prime. All prime supports and multiplicities are unrestricted. Set H and m to the maximum and minimum of a|x|³, b|y|³ and Zᵖ.
- **Additional condition** · Require 3∤Z. For the exponent-cutoff corollary only, fix 0&lt;δ&lt;1 and assume m≤H^(1−δ). The actual companion labels may be independent 4 or odd primes. Their extra powers are unnecessary for the inequality.
- **Input** · For p above the class number of K=Q(∛(a²b)), the primitive equality supplies α³/(a²Zᵖ)=εᵏγᵖ with α=ax+θy, ε an ordinary fundamental norm-one unit, and γ of norm one. [CubicNormFactor.md](../../proofs/CubicNormFactor.md#the-complete-obstruction)

**Conclusion under these assumptions**

There is an effective C(a,b)≥1 with log(H/m)≤C(a,b)(log H)log(2p)/p for every such equality and every unit residue k. Consequently m≤H^(1−δ) implies p≤8(C(a,b)/δ)². There are finitely many heights on that subrange for each fixed pair and δ.

**Argument**

Use the three blocks of primes over each divisor of Z to compute the finite height. On the unit circle the sixth power of the conjugate quotient is the product of the unit ratio to exponent 2k and the moving ratio to exponent 2p. Center k to control both the logarithm coefficients and the changing height. Three distances on that circle recover the original three sizes.

**Why it mattered in the search**

This bounds p for all placements whenever one term loses a fixed positive fraction of the logarithmic height. Any sequence for a fixed pair with p unbounded on this branch has all three logarithmic heights asymptotic to log H.

**What this argument left unresolved**

Comparable terms, including the middle third, can have vanishing logarithmic deficit. There is no all-size P(a,b) here and the finite heights supplied by Darmon–Granville are ineffective. The pair (1,1), the branch with 3 dividing Z and freely varying coefficients require other input.

**Sources cited in the record** · [S195](../sources/s151.md#s195) [S769](../sources/s751.md#s769) [S791](../sources/s751.md#s791)

[Read the note](../../proofs/CubicUnitHeights.md#three-archimedean-distances) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../scripts/verify_cubic_unit_heights.py) · [Source record (JSON)](../records/logarithmic-sizes-with-two-fixed-cube-free-parts.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicUnitHeights.md](../../proofs/CubicUnitHeights.md) — Computes the height on the same conjugate factor, centers the unit exponent, bounds the three distances in every placement and gives constants for the cutoff. Also covers p at most the class number by a direct inequality.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2209.00275#page=2>) — Bugeaud, Theorem 1.1, inequality (1.2) for a nonzero form in three logarithms of algebraic numbers of degree at most six, with bounded fixed unit height and coefficient magnitudes at most 4p.
- **Reference** · [mathnet.ru](<https://www.mathnet.ru/eng/im314>) — Matveev's effective linear forms estimate for logarithms of algebraic numbers is an input to (1.2).
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville Theorem 2 gives finite heights for each of the bounded exponents of the fixed-coefficient hyperbolic signature (3,3,p). It does not compute the heights.
- **Computation · support** · [verify_cubic_unit_heights.py](../../scripts/verify_cubic_unit_heights.py) — Exact elimination gives a primitive irreducible sextic for R with leading coefficient 1024. The unit identity and the residue at 5 verify a nonzero unit class in this genuine target example.
  - The single diagnostic 3⁴−7²=2⁵, for which the other companion has only exponent two.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cubic_unit_three_forms` — Verifies the polynomial identities for the two companion differences and the missing coefficient in the conjugate triple.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cubic_unit_centered_height` — Bounds the moving height in a scalar inequality given the unit bound and the height inputs. Number-field ideal and height facts are written.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.cubic_unit_deficit_cutoff` — Deduces p≤8(C/δ)² from δp≤C log(2p) under positivity.

Recorded checks from the repository root

```sh
uv run --with sympy==1.14.0 python -B scripts/verify_cubic_unit_heights.py
lake env lean lean/ThreePowers.lean
```

</details>

**Uses**

- [What exactly obstructs a p-th root of the primitive cubic norm-one factor?](cubes.md#ideal-and-unit-criterion-for-the-cubic-factor)

**Extends**

- [Can two cube-free parts bound the exponent of a target coprime to three?](cubes.md#target-exponent-with-a-cubic-unit-factor)

**See also**

- [Do the cube-free parts of two terms suffice for finiteness?](cubes.md#finiteness-at-two-fixed-cube-free-parts)

<a name="linear-unit-cost-for-the-cubic-exponent"></a>

### Can one avoid paying twice for the height of a generator when using the cubic norm at one ramified prime?

- **Setting** · Take pairwise coprime integers N,V,Z&gt;1 with V³−εN=δZ^m for signs ε,δ and prime m≥5. N is not a cube. The proof does not assume the third power label on N.
- **Additional condition** · Assume 3∤Z and m∤h&#95;F for F=Q(∛N). For any q with 3∤v&#95;q(N) set λ=v&#95;q(N) log q/log N, T=10+log m, and let R be the ordinary regulator of F.
- **Input** · Under these assumptions the real norm ratio W is a unit power times an mth power, with a nonzero valuation above Z. [CubicRamifiedPrimeBound.md](../../proofs/CubicRamifiedPrimeBound.md#one-identity-at-two-places)

**Conclusion under these assumptions**

m≤4·10^7 R T²/λ. The auxiliary basis has product of height parameters at most 500 R H/m for H=log max(N,V³)/3, while the exponents are at most 5m in absolute value.

**Argument**

Choose a short basis for a two-dimensional lattice scaled by R and H/m. Control the coefficients of the distinguished vertical vector by orthogonal projection and apply the real and local two-logarithm inequalities.

**Why it mattered in the search**

This replaces the previous quadratic cost in the unit height by a linear dependence on the regulator at a larger numerical constant. No special form of the noncubic term is required.

**What this argument left unresolved**

A large regulator may still permit large exponents. This estimate alone leaves the class number exceptions and 3|Z.

**Sources cited in the record** · [S206](../sources/s151.md#s206) [S445](../sources/s376.md#s445) [S814](../sources/s751.md#s814)

[Read the note](../../proofs/CubicUnitLattice.md) · [Computation (supporting steps)](../../scripts/verify_cubic_unit_lattice.py) · [Source record (JSON)](../records/linear-unit-cost-for-the-cubic-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CubicUnitLattice.md](../../proofs/CubicUnitLattice.md) — Both signs, every indicated prime, all allowed sizes. The geometric lemma also treats three dimensions. Includes a vanishing basis coefficient and the local order and height parameter checks.
- **Computation · support** · [verify_cubic_unit_lattice.py](../../scripts/verify_cubic_unit_lattice.py) — 184 rank-two and 8688 rank-three models. Exact checks of length products, coefficient bounds, projection ratios and numerical constants.
  - Rational lattice models for m=5,7,11,23 and every residue for the unit exponent in four pairs of scales, and all pairs of residues with three extra generator choices for rank three.
- **Reference** · [numdam.org](<https://www.numdam.org/item/10.5802/jtnb.1055.pdf#page=9>) — He, Pu, Shen and Togbé, Lemma 3.1, Laurent's two real logarithms estimate with coefficient 17.9.
- **Reference** · [irma.math.unistra.fr](<https://irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.pdf#page=4>) — Bugeaud and Laurent, Théorème 3 and the common residue order on page 3. The valuation is normalized by v&#95;q(q)=1.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=7>) — Bérczes et al., Lemma 3.1, lower regulator and upper class number times regulator bounds.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_cubic_unit_lattice.py
```

</details>

**Extends**

- [Can one ramified prime bound the cubic target exponent even when the terms have comparable sizes?](cubic-units.md#cubic-exponent-from-one-ramified-prime)

**See also**

- [Can the norm-one unit for b³−1 exclude all cube sizes at every sufficiently large prime exponent apart from the class number exceptions?](cubes.md#all-large-primes-in-the-moving-cubic-family)

<a name="rank-one-exponent-of-the-cubic-unit-ratio"></a>

### How deep a power modulo torsion can the single conjugate quotient of the norm-one unit be on the irrational cubic missing-root branch?

- **Setting** · Primitive positive sum of nonunit powers N=U^a,V^3,Z^m of height H with independent reduced labels and prime m&gt;3. Use V^3−εN=δZ^m, irrational real α with α^3=εN, K=Q(ζ₃,α), A=(V−ζ₃α)/(V−α). Set x^m=A, ξ primitive of order m, L=K(ξ,x), n=&#91;L:Q&#93;, u=(1−A)/(1−x)^m and γ=τ(u)/τ⁻¹(u) where τ fixes K(ξ) and sends x to ξx. B is the largest prime of U.
- **Additional condition** · A is not an mth power in K. Test any γ=ωη^D with ω torsion, η in L and D a positive integer. No small-height hypothesis or Galois stability of the cyclic group is assumed.

**Conclusion under these assumptions**

D≤512 n^4 B^8 and log H≤3 log D+128 n^4 B^8 h(η). The finite multiplicity table gives the exact divisor constraint and an ordinary class and unit test for each candidate D. Rank-one extraction saves at most O(log rad U+log m) in the logarithm of the generator height.

**Argument**

Propagate divisibility modulo torsion along the step-two cycle. Compute exceptional depths separately at 3 and m. Compare the power with its Frobenius translate at the near-one branch using residue size in K and an explicit lift. At infinity use a conjugate near one and the height of η times its complex conjugate.

[Precedents and comparison](../METHODS.md#padé-bounds-radicals-and-cubic-trace-units)

**Why it mattered in the search**

A generator with log(1+h(η)) bounded by a constant times log rad U+log m would suffice for the target double logarithm. Such a bound itself requires new input.

**What this argument left unresolved**

This argument does not supply an independent small generator or exclude the genuine branch.

[Read the note](../../proofs/RankOneCubicRatio.md) · [Computation (supporting steps)](../../scripts/verify_rank_one_cubic_ratio.py) · [Source record (JSON)](../records/rank-one-exponent-of-the-cubic-unit-ratio.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [RankOneCubicRatio.md](../../proofs/RankOneCubicRatio.md) — All specified cubic placements, arbitrary rank-one representations over L, exact finite valuation costs and effective bounds including the unbalanced size direction.
- **Computation · support** · [verify_rank_one_cubic_ratio.py](../../scripts/verify_rank_one_cubic_ratio.py) — 1261 depth profiles, 7485 lift bounds, 735 quadratic Frobenius and lifting tests, 800 finite field ratio identities. No genuine Beal inputs claimed.
  - Characteristic primes 5 through 47 and depths 4 through 100. Lift thresholds for primes through 47 and degrees 2 through 500. Synthetic unramified quadratic local rings modulo p^32 with parameters in the script. Split field identities for (m,p)=(5,11),(7,29),(11,23),(13,53).

Recorded checks from the repository root

```sh
python3 -B scripts/verify_rank_one_cubic_ratio.py
```

</details>

**Extends**

- [Which degree-m trace and unit data use the mth-power companion on the irrational cubic branch?](cubic-units.md#cubic-trace-unit-and-ramification)

**See also**

- [Can a change of generators alone remove the factor m from the conjugate quotient comparison?](traces.md#rank-cost-of-the-trace-unit-quotient)
- [Do the degree-m trace, unit and denominator data alone yield a subquadratic height estimate on the irrational cubic branch?](cubic-units.md#relaxed-controls-for-the-cubic-trace-unit)
- [How large must the largest prime of each base be in terms of the radical exponent?](abc.md#least-largest-base-prime-at-positive-radical-exponent)
