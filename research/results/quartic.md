# Fourth powers and trace fields

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

In V⁴ + WY² = Zᵐ, W records a squarefree part. Put back the requirement that WY² is itself a higher power only when a result calls for it. The trace and local tests below explain the choice of fields for the subsequent descents.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Can the quartic trace estimate avoid charging m for primes occurring to depth two modulo four when the quadratic root is missing?](#quartic-height-from-the-squarefree-part) · proved
- [Which primes are forced onto U or Z if twice the Dickson trace is square?](#local-tests-for-a-square-dickson-trace) · proved
- [What square relations does the exact fourth power impose on the conjugates of a generator of the smaller trace field?](#square-classes-of-the-quartic-dickson-traces) · proved
- [If the target is deeply even, what does a nonsquare Dickson trace force in the class group?](#unramified-squares-at-deep-even-targets) · proved
- [Can the quadratic character from a doubled quartic trace be obstructed on global units before the unknown bases are fixed?](#unit-obstruction-in-even-quartic-sums) · proved
- [Can the ideal above two and test elements supported on the squarefree part eliminate pairs beyond the ordinary unit calculation?](#prime-classes-in-even-quartic-sums) · proved
- [What restricts the shifts of the negative trace signs uniformly in the squarefree part and prime degree?](#shift-restrictions-for-quartic-traces) · proved
- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](#perfect-powers-in-nine-quartic-trace-fields) · proved
- [Does the perfect-power condition force a new obstruction when the target exponent divides the squarefree part?](#ramified-exponent-in-quartic-sums) · proved
- [For a fixed exponent prime, how many unit vectors can a split prime admit, how frequent is full rank and can arbitrarily large split primes still exclude a vector?](#size-of-the-split-prime-trace-test) · proved
- [Does reciprocity prevent a single prime outside the quartic support list from supplying the joint character vector, especially if the square part must be the same at all listed split primes?](#one-outside-prime-for-quartic-characters) · proved
- [Without bounding a, must the square part of U in the even quartic sum contain a prime beyond 17 outside the squarefree part, with multiplicity indivisible by its largest prime?](#forced-outside-prime-in-nine-quartic-fields) · proved
- [Can a cube and a square lower the cost of bounding an odd exponent?](#odd-target-bound-from-a-cube-and-a-square) · proved
- [Can the quartic label bound ignore large primes of depth two modulo four on the second companion?](#odd-target-bound-from-one-quartic-coefficient) · proved
- [Which orderings of the companions remove all odd primes of depth two modulo four away from the target characteristic?](#quartic-inertia-and-the-common-ordering) · proved
- [How much does reduction at the exponent prime itself restrict the global unit vector, even at nonsplit primes or primes dividing U?](#unit-vectors-at-the-quartic-exponent-prime) · proved
- [Can dyadic localization bound the number of primitive septic triples in a trace class without a known reference solution?](#dyadic-divided-differences-for-septic-traces) · proved
- [How many triples can arise in primitive even-target sums V⁴+Uᵃ=Z⁷ with squarefree part below 512?](#nine-septic-triples-below-512) · proved
- [Does a single pair of quartic factors in one power class suffice to remove the larger exponent from the double logarithm?](#double-log-height-from-opposite-quartic-factors) · proved
- [When exactly the opposite quartic factors agree in power classes, what prime support and exponent restrictions follow?](#quadratic-unit-from-opposite-quartic-factors) · proved

## Statements and arguments

<a name="quartic-height-from-the-squarefree-part"></a>

### Can the quartic trace estimate avoid charging m for primes occurring to depth two modulo four when the quadratic root is missing?

- **Setting** · Primitive positive sum of nonunit powers V⁴−εN=δZ^m with N=U^a, signs ε,δ, a four or an odd prime and m≥5 prime. Put d=log rad U, H=max(V⁴,N,Z^m), α⁴=εN, K=Q(i,α), E=Q(α²), F&#95;j=V−i^j α and r the dimension of their span modulo mth powers in K.
- **Setting** · W is the product of primes with odd multiplicity in N.
- **Additional condition** · A=(V²−α²)/(V²+α²) is not an mth power in E. This holds in particular for r=3.

**Conclusion under these assumptions**

log log H≤2^14(d+m log(2mW)). For c representing A or its inverse modulo mth powers, any rational function over an extension of E of degree prime to m with divisor supported on the roots of T^m−c is constant.

**Argument**

Descend the squared unit to the inversion-fixed degree-m field. Use only the pole places, bound the discriminant using the quadratic base and project the generators by the quadratic character before applying the logarithmic form. Use irreducibility for the final limitation.

**Why it mattered in the search**

Provides the desired linear rate for r=3 when m log(2mW)≤d and removes the multiplier on all even multiplicities. Identifies a limitation of the phase partition.

**What this argument left unresolved**

The coefficient of m log(2mW) remains. The argument does not rule out alternative functions with additional support or a different method at rank three.

**Sources cited in the record** · [S206](../sources/s151.md#s206) [S626](../sources/s601.md#s626) [S627](../sources/s601.md#s627)

[Read the note](../../proofs/QuarticTraceField.md) · [Computation (supporting steps)](../../scripts/verify_quadratic_phases.py) · [Source record (JSON)](../records/quartic-height-from-the-squarefree-part.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticTraceField.md](../../proofs/QuarticTraceField.md) — All stated nonpower inputs, with any parity of Z. Field discriminant, support and character estimates are written arguments. The divisor obstruction is restricted to the specified geometric support.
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

**Extends**

- [Can the trace quotient avoid paying the degree m at every prime of the selected base?](traces.md#trace-quotient-with-restricted-prime-support)

**See also**

- [Does one relation beyond the product among the four quartic factors suffice for a double logarithm?](traces.md#double-log-height-through-quartic-rank-two)
- [What must arbitrary generators containing a power of one trace quotient pay in height?](division.md#small-groups-for-one-trace-quotient)
- [Can the degree-m trace unit save a factor m in the double logarithm for the larger companion exponent?](traces.md#linear-companion-cost-from-conjugate-trace-units)

<a name="local-tests-for-a-square-dickson-trace"></a>

### Which primes are forced onto U or Z if twice the Dickson trace is square?

- **Setting** · Primitive positive sum of nonunit powers V⁴−εN=δZ^m with N=U^a, signs ε,δ, a four or an odd prime and m≥5 prime. Put d=log rad U, H=max(V⁴,N,Z^m), α⁴=εN, K=Q(i,α), E=Q(α²), F&#95;j=V−i^j α and r the dimension of their span modulo mth powers in K.
- **Setting** · With bc=z, b^m=V²−s and c^m=V²+s choose b/c=x and set t&#95;i=ξ^i b+ξ^(−i)c, t=t₀.
- **Additional condition** · For s=α² the ratio A=(V²−s)/(V²+s) is not an mth power in E. This includes dimension three.
- **Additional condition** · Assume 2t is a square in J₀. For the explicit support theorem take a pair (q,m) from the displayed table.
- **Input** · Write z=δZ, x^m=A, J=E(x), ξ a primitive mth root of unity, L=J(ξ). Let J₀ be the degree-m field fixed in J by conjugation on E and inversion of x. [QuarticTraceField.md](../../proofs/QuarticTraceField.md#a-field-of-degree-m)

**Conclusion under these assumptions**

For each of the 46 pairs either q divides Z or q divides U to positive even depth and (χ&#95;q q)^d ≡ −1 mod m, with χ&#95;q the Legendre symbol of the q-unit part of N and d the least positive integer with q^d ≡ ±1 mod m. At m=181 all of 5,7,19,29,31 divide UZ.

**Argument**

Check the square character of twice a root via the norm of an irreducible factor. At repeated roots follow the two lifts under inertia and Frobenius. Normalize residue models by fourth powers.

**Why it mattered in the search**

Supplies an explicit necessary condition for the remaining square case for unbounded input heights at the listed labels.

**What this argument left unresolved**

All tested primes may divide Z. This does not rule out the square alternative or a whole signature.

**Possible sources in related files** · [S150](../sources/s076.md#s150) [S495](../sources/s451.md#s495) [S626](../sources/s601.md#s626) [S627](../sources/s601.md#s627) [S728](../sources/s676.md#s728)

[Read the note](../../proofs/QuarticTraceSquares.md#local-tests-for-the-square-alternative) · [Computation (claim)](../../scripts/verify_quartic_trace_squares.py) · [Source record (JSON)](../records/local-tests-for-a-square-dickson-trace.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticTraceSquares.md](../../proofs/QuarticTraceSquares.md#local-tests-for-the-square-alternative) — The proof treats simple and double roots, including V zero modulo q. The companion finite certificate covers all normalized residues for the 46 pairs only.
- **Computation · claim** · [verify_quartic_trace_squares.py](../../scripts/verify_quartic_trace_squares.py) — Checks the cyclic sign differences, dyadic residue formulas and exponent margins. Certifies nonsquare residue witnesses by factorization, Frobenius and norms on 1456 normalized models covering 12884 models before scaling. The universal field arguments use the written proofs.
  - For the sign and dyadic controls, all 44 primes from 5 through 199. For the local table, the 46 (q,m) pairs in the proof with q∤Z, each possible nonzero z and each V² in F&#95;q. python-flint 0.8.0.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_trace_squares.py
```

</details>

**Uses**

- [What square relations does the exact fourth power impose on the conjugates of a generator of the smaller trace field?](quartic.md#square-classes-of-the-quartic-dickson-traces)

**See also**

- [If the target is deeply even, what does a nonsquare Dickson trace force in the class group?](quartic.md#unramified-squares-at-deep-even-targets)

<a name="square-classes-of-the-quartic-dickson-traces"></a>

### What square relations does the exact fourth power impose on the conjugates of a generator of the smaller trace field?

- **Setting** · Primitive positive sum of nonunit powers V⁴−εN=δZ^m with N=U^a, signs ε,δ, a four or an odd prime and m≥5 prime. Put d=log rad U, H=max(V⁴,N,Z^m), α⁴=εN, K=Q(i,α), E=Q(α²), F&#95;j=V−i^j α and r the dimension of their span modulo mth powers in K.
- **Setting** · With bc=z, b^m=V²−s and c^m=V²+s choose b/c=x and set t&#95;i=ξ^i b+ξ^(−i)c, t=t₀.
- **Additional condition** · For s=α² the ratio A=(V²−s)/(V²+s) is not an mth power in E. This includes dimension three.
- **Input** · Write z=δZ, x^m=A, J=E(x), ξ a primitive mth root of unity, L=J(ξ). Let J₀ be the degree-m field fixed in J by conjugation on E and inversion of x. [QuarticTraceField.md](../../proofs/QuarticTraceField.md#a-field-of-degree-m)

**Conclusion under these assumptions**

J₀=Q(t) and ∏(2t&#95;i)=(2^((m+1)/2)V)². The classes of 2t&#95;i in L× modulo squares have dimension zero or m−1, with dimension zero exactly when 2t is square in J₀. The dimension is m−1 if ε=−1, 8∤Z or m|V.

**Argument**

Recover the Dickson polynomial and the previous trace unit. Use the affine group for real E and translates of a consecutive sign block for imaginary E. Descend square roots by their rational product. Test the trace at m and use odd-depth, dyadic square and unramified-unit calculations at two.

**Why it mattered in the search**

Uses the fourth-power coordinate in the missing quadratic root case and narrows the search for additional square relations.

**What this argument left unresolved**

If ε=+1, 8|Z and m∤V the rank is undecided by these three tests. The rank dichotomy alone gives no uniform height ceiling.

**Possible sources in related files** · [S150](../sources/s076.md#s150) [S495](../sources/s451.md#s495) [S626](../sources/s601.md#s626) [S627](../sources/s601.md#s627) [S728](../sources/s676.md#s728)

[Read the note](../../proofs/QuarticTraceSquares.md) · [Computation (supporting steps)](../../scripts/verify_quartic_trace_squares.py) · [Source record (JSON)](../records/square-classes-of-the-quartic-dickson-traces.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticTraceSquares.md](../../proofs/QuarticTraceSquares.md) — All primes m≥5 on the stated nonpower branch. The rank assertion is over the field L containing the roots of unity and includes both signs of the target.
- **Computation · support** · [verify_quartic_trace_squares.py](../../scripts/verify_quartic_trace_squares.py) — Checks the cyclic sign differences, dyadic residue formulas and exponent margins. Certifies nonsquare residue witnesses by factorization, Frobenius and norms on 1456 normalized models covering 12884 models before scaling. The universal field arguments use the written proofs.
  - For the sign and dyadic controls, all 44 primes from 5 through 199. For the local table, the 46 (q,m) pairs in the proof with q∤Z, each possible nonzero z and each V² in F&#95;q. python-flint 0.8.0.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_trace_squares.py
```

</details>

**Uses**

- [Does one relation beyond the product among the four quartic factors suffice for a double logarithm?](traces.md#double-log-height-through-quartic-rank-two)

**Extends**

- [Can the quartic trace estimate avoid charging m for primes occurring to depth two modulo four when the quadratic root is missing?](quartic.md#quartic-height-from-the-squarefree-part)

**See also**

- [Can a retained prime bound the exponent of the term it divides?](support.md#companion-exponent-from-a-retained-prime)

<a name="unramified-squares-at-deep-even-targets"></a>

### If the target is deeply even, what does a nonsquare Dickson trace force in the class group?

- **Setting** · Primitive positive sum of nonunit powers V⁴−εN=δZ^m with N=U^a, signs ε,δ, a four or an odd prime and m≥5 prime. Put d=log rad U, H=max(V⁴,N,Z^m), α⁴=εN, K=Q(i,α), E=Q(α²), F&#95;j=V−i^j α and r the dimension of their span modulo mth powers in K.
- **Setting** · With bc=z, b^m=V²−s and c^m=V²+s choose b/c=x and set t&#95;i=ξ^i b+ξ^(−i)c, t=t₀.
- **Additional condition** · For s=α² the ratio A=(V²−s)/(V²+s) is not an mth power in E. This includes dimension three.
- **Additional condition** · Assume 8|Z, m∤V and 2t nonsquare in J₀. Nonsquareness is automatic at ε=−1.
- **Input** · Write z=δZ, x^m=A, J=E(x), ξ a primitive mth root of unity, L=J(ξ). Let J₀ be the degree-m field fixed in J by conjugation on E and inversion of x. [QuarticTraceField.md](../../proofs/QuarticTraceField.md#a-field-of-degree-m)

**Conclusion under these assumptions**

Adjoining the square roots of all 2t&#95;i to L gives an unramified elementary abelian extension of degree 2^(m−1) in which all primes above Z split completely. The class group of L modulo those prime classes surjects onto (Z/2)^(m−1). At ε=+1 the corresponding quotient for J₀ has even order.

**Argument**

Use the Dickson linear term for odd orders, local square lifting above the target, the signature at infinity and Hilbert class field reciprocity.

**Why it mattered in the search**

An obstruction in the varying trace fields even when all dyadic square tests pass. A small class group quotient would force the square alternative for real E and exclude the imaginary case.

**What this argument left unresolved**

The fields vary with the hypothetical equality. No contradictory upper bound for these quotient ranks is known here.

**Sources cited in the record** · [S495](../sources/s451.md#s495) [S728](../sources/s676.md#s728)

[Read the note](../../proofs/QuarticTraceSquares.md#a-class-group-consequence-at-deep-even-targets) · [Computation (supporting steps)](../../scripts/verify_quartic_trace_squares.py) · [Source record (JSON)](../records/unramified-squares-at-deep-even-targets.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticTraceSquares.md](../../proofs/QuarticTraceSquares.md#a-class-group-consequence-at-deep-even-targets) — The entire stated nonsquare case, including the splitting condition at two and the real-place check on J₀. No use of a numerical class group calculation.
- **Computation · support** · [verify_quartic_trace_squares.py](../../scripts/verify_quartic_trace_squares.py) — Checks the cyclic sign differences, dyadic residue formulas and exponent margins. Certifies nonsquare residue witnesses by factorization, Frobenius and norms on 1456 normalized models covering 12884 models before scaling. The universal field arguments use the written proofs.
  - For the sign and dyadic controls, all 44 primes from 5 through 199. For the local table, the 46 (q,m) pairs in the proof with q∤Z, each possible nonzero z and each V² in F&#95;q. python-flint 0.8.0.
- **Reference** · [jmilne.org](<https://www.jmilne.org/math/CourseNotes/FT.pdf#page=75>) — Kummer theory for adjoining independent square roots.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2018fa/LectureNotes24.pdf#page=8>) — Sutherland, section 24.4, unramified abelian class fields and Artin reciprocity.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_trace_squares.py
```

</details>

**Uses**

- [What square relations does the exact fourth power impose on the conjugates of a generator of the smaller trace field?](quartic.md#square-classes-of-the-quartic-dickson-traces)

**Extends**

- [Can the quartic trace estimate avoid charging m for primes occurring to depth two modulo four when the quadratic root is missing?](quartic.md#quartic-height-from-the-squarefree-part)

<a name="unit-obstruction-in-even-quartic-sums"></a>

### Can the quadratic character from a doubled quartic trace be obstructed on global units before the unknown bases are fixed?

- **Setting** · Positive integers V,Y,Z and positive squarefree W with gcd(V,WY)=1 and V⁴+WY²=Z^m. For a primitive Beal sum V⁴+U^a=Z^m write U^a=WY². No other power assumption on WY² is used.
- **Additional condition** · Z even. Test m=5,7,11,13 for W&lt;128 and m=17 for W&lt;64. Parity forces W≡7 mod 8. The fixed field calculation requires m not dividing the class number of Q(√−W), verified for all listed exclusions.

**Conclusion under these assumptions**

At arbitrary height no such solution exists for m=11 or 13 and W&lt;128, for m=17 and W&lt;64, for m=5 and W in {23,39}, or for m=7 and W in {23,31,39,55,103,111}. The proof also gives the necessary residues of Z modulo 8 for the 16 remaining tested pairs.

**Argument**

Fix the degree-m trace field using a principal power of a prime over two in the imaginary quadratic field. Enumerate all possible real sign shifts, dyadic classes and contributions at m. Hilbert reciprocity must hold on every global unit. Explicit unit witnesses contradict all choices in the excluded fields.

**Why it mattered in the search**

Excludes these primitive quartic sums for all exponents on the other summand and all multiplicities with the stated squarefree part. This extends the test to shallow even targets and m dividing V.

**What this argument left unresolved**

No uniform exclusion as W and m vary, no treatment here of odd Z or m dividing the quadratic class number, and no sufficiency claim for surviving residues. The positive-sign quadratic field and the general height question remain open.

**Sources cited in the record** · [S504](../sources/s451.md#s504) [S511](../sources/s451.md#s511) [S541](../sources/s526.md#s541)

[Read the note](../../proofs/QuarticTraceUnits.md) · [Computation (supporting steps)](../../scripts/verify_quartic_trace_units.py) · [Source record (JSON)](../records/unit-obstruction-in-even-quartic-sums.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticTraceUnits.md](../../proofs/QuarticTraceUnits.md) — Reduction for every hypothetical solution to the certified finite tests, including all four even residue classes and the m-adic Newton polygon. The field and unit calculations are part of the proof.
- **Computation · support** · [verify_quartic_trace_units.py](../../scripts/verify_quartic_trace_units.py) — Checks class numbers by reduced forms, integral units by characteristic polynomials, signs by rational root isolation and Sturm counts, and local symbols by norm reduction at two with a direct PARI cross-check. Only 21 patterns in 16 pairs remain. No assumption that the units generate the whole group.
  - 61 pairs with W≡7 mod 8 squarefree in the stated ranges and m not dividing the imaginary quadratic class number. 566 explicit units and 2696 local patterns. cypari2 2.2.4, PARI 2.17.2.
- **Reference** · [quartic_trace_units.json](../../data/quartic_trace_units.json) — Rational polynomial coefficients of unit witnesses indexed by m and W for the fixed defining polynomials.
- **Reference** · [math.uchicago.edu](<https://math.uchicago.edu/~may/REU2016/REUPapers/Kirsche.pdf#page=8>) — Quadratic Hilbert reciprocity over number fields.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.786/2018/LectureNotes31.pdf#page=6>) — Local reciprocity and the index of norms for the ramified quadratic extensions.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2021fa/ProblemSet9.pdf#page=8>) — Reduced binary forms for the imaginary quadratic class number.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_trace_units.py --pari-check
```

</details>

**Extends**

- [If the target is deeply even, what does a nonsquare Dickson trace force in the class group?](quartic.md#unramified-squares-at-deep-even-targets)
- [What square relations does the exact fourth power impose on the conjugates of a generator of the smaller trace field?](quartic.md#square-classes-of-the-quartic-dickson-traces)

<a name="prime-classes-in-even-quartic-sums"></a>

### Can the ideal above two and test elements supported on the squarefree part eliminate pairs beyond the ordinary unit calculation?

- **Setting** · Positive integers V,Y,Z, squarefree W&gt;0 and gcd(V,WY)=1 with V⁴+WY²=Z^m for prime m≥5. Let j be the class number of Q(√(−W)).
- **Additional condition** · Z even. For the numerical application use W&lt;128 for m=5,7,11,13 and W&lt;64 for m=17, always W≡7 modulo 8 by parity.
- **Input** · The fixed-field unit test supplies the previous exclusions and remaining local choices for j prime to m. [QuarticTraceUnits.md](../../proofs/QuarticTraceUnits.md#replay-and-scope)

**Conclusion under these assumptions**

Whenever m divides j one needs W≤2^(j/m+2)−1. In the numerical ranges this and the ramified prime tests additionally exclude m=5 with W=47,79,87,103,119,127 and m=7 with W=71,87 at all heights. For m=5 with W=55,95 one needs 8|Z.

**Argument**

Show that the prime over two is an mth power in the ideal class group. For m not dividing j, reduce the doubled trace modulo each odd prime of W distinct from m and apply reciprocity to certified generators of selected prime ideals.

**Why it mattered in the search**

Taking W to be the squarefree part of U^a excludes eight more primitive quartic sum families even allowing any positive Y with WY² replacing U^a. The combined exclusions cover 53 of the 67 parity-compatible pairs in these ranges.

**What this argument left unresolved**

Fourteen pairs in the ranges remain compatible with the stated tests. The conditions do not decide arbitrary W and m or odd Z.

**Possible sources in related files** · [S504](../sources/s451.md#s504) [S511](../sources/s451.md#s511) [S541](../sources/s526.md#s541) [S584](../sources/s526.md#s584)

[Read the note](../../proofs/QuarticTraceSupport.md#new-exclusions-and-checks) · [Computation (supporting steps)](../../scripts/verify_quartic_trace_support.py) · [Source record (JSON)](../records/prime-classes-in-even-quartic-sums.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticTraceSupport.md](../../proofs/QuarticTraceSupport.md) — The class inequality at every prime degree, the local trace formula at primes of W, and the finite applications with their specified witnesses.
- **Computation · support** · [verify_quartic_trace_support.py](../../scripts/verify_quartic_trace_support.py) — Recomputes reduced form counts, verifies principal ideal generators, signatures, dyadic symbols and the quadratic residue signs by reduction and local Hilbert symbols.
  - Six class number cases and seven remaining local choices in four fields at m=5 and 7. cypari2 2.2.4 with PARI 2.17.2.
- **Computation · support** · [verify_quartic_trace_units.py](../../scripts/verify_quartic_trace_units.py) — Replays the earlier 45 exclusions and the surviving shifts and residues before the extra tests.
  - The earlier 61 fields and 566 explicit units.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_trace_support.py
uv run scripts/verify_quartic_trace_units.py
```

</details>

**Extends**

- [Can the quadratic character from a doubled quartic trace be obstructed on global units before the unknown bases are fixed?](quartic.md#unit-obstruction-in-even-quartic-sums)

<a name="shift-restrictions-for-quartic-traces"></a>

### What restricts the shifts of the negative trace signs uniformly in the squarefree part and prime degree?

- **Setting** · Positive integers V,Y,Z, squarefree W&gt;0, gcd(V,WY)=1, V⁴+WY²=Z^m, prime m≥5. For a primitive quartic Beal sum take WY²=U^a.
- **Additional condition** · Z even. Fix one class of f=V²±Y√(−W) modulo mth powers in E=Q(√(−W)), using the sign of valuation one at a fixed prime above two. Consider the real degree-m trace field and any chosen list of global units.
- **Input** · The negative signs form a shifted even block and the finite symbols with units can occur only above two and m. [QuarticTraceUnits.md](../../proofs/QuarticTraceUnits.md#the-finite-symbols)

**Conclusion under these assumptions**

If the unit sign matrix has rank r and the finite character vectors span dimension d then d≤3, and at most m−r+d shifts pass when r&gt;d+1. Independently of r, actual shifts lie in two progressions modulo m of step two and length floor(m/4)+1. One suffices for all solutions with m not dividing V.

**Argument**

Reduce the dyadic symbol vectors to two generators. Use the unique relation of the shifted indicators for the rank test. Apply Hilbert reciprocity between two solution traces and use the parity of their sign overlap.

**Why it mattered in the search**

Restricts the simultaneous possibilities in every fixed class, including when m divides the quadratic class number. At full signature rank it excludes the case 8|Z and m not dividing V.

**What this argument left unresolved**

Signature ranks vary with the field and a shift can contain more than one candidate. Neither a universal exclusion nor a height bound follows.

**Sources cited in the record** · [S541](../sources/s526.md#s541)

[Read the note](../../proofs/QuarticTraceSupport.md#the-rank-of-the-unit-test) · [Computation (supporting steps)](../../scripts/verify_quartic_trace_support.py) · [Source record (JSON)](../records/shift-restrictions-for-quartic-traces.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticTraceSupport.md](../../proofs/QuarticTraceSupport.md) — All prime degrees m≥5, including the separation into two groups by local characters when m divides V. Counts shifts per class, with no count of solutions in a shift.
- **Computation · support** · [verify_quartic_trace_support.py](../../scripts/verify_quartic_trace_support.py) — Checks intersection parity, a family attaining the combinatorial size bound and containment for small degrees. The general proof is independent of this enumeration.
  - 44 prime degrees from 5 through 199 and all subsets up to translation through degree 17.
- **Reference** · [math.uchicago.edu](<https://math.uchicago.edu/~may/REU2016/REUPapers/Kirsche.pdf#page=8>) — Hilbert symbol identities and global reciprocity.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_trace_support.py
```

</details>

**Extends**

- [Can the quadratic character from a doubled quartic trace be obstructed on global units before the unknown bases are fixed?](quartic.md#unit-obstruction-in-even-quartic-sums)

<a name="perfect-powers-in-nine-quartic-trace-fields"></a>

### Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?

- **Setting** · Primitive V⁴+U^a=Z^m with V,U,Z&gt;1 and a≥3. Write U^a=WY² with W squarefree.
- **Additional condition** · Z even, m=5 or 7, W&lt;128 and a has a prime divisor p≤499. For the finite sieve p≥5 and p≠m. No bound is imposed on the bases or on a itself.
- **Input** · The earlier unit and prime tests and the ramified exponent argument leave m=5 with W=7,31,71,111 and m=7 with W=15,47,79,95,127. [QuarticTracePower.md](../../proofs/QuarticTracePower.md#scope)

**Conclusion under these assumptions**

There is no such solution. The nine remaining pairs are excluded for all 92 prime divisors p between 5 and 499 distinct from m per pair by the simultaneous sieve. Published theorems handle p=3 and p=m, and parity excludes even a.

**Argument**

Certify principal ideals and fundamental units in nine real fields. Pair the square class of 2t with the pth power class of 4Z−t², allowing the correction above m. Test every projective direction at split primes. Intersect the permitted unit exponent vectors globally.

**Why it mattered in the search**

Covers the specified squarefree parts of the other summand at all heights, including U with arbitrary square factors. Together with the earlier degree 11, 13 and 17 exclusions this covers 67 parity-compatible pairs for the indicated exponent range.

**What this argument left unresolved**

All prime factors of a could exceed 499. No general guarantee that enough split primes give empty intersections, no treatment of odd Z here and no uniform extension in m,W.

**Sources cited in the record** · [S125](../sources/s076.md#s125) [S226](../sources/s226.md#s226) [S584](../sources/s526.md#s584) [S603](../sources/s601.md#s603)

[Read the note](../../proofs/QuarticTracePower.md) · [Computation (supporting steps)](../../scripts/verify_quartic_power.py) · [Source record (JSON)](../records/perfect-powers-in-nine-quartic-trace-fields.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticTracePower.md](../../proofs/QuarticTracePower.md) — Reduction of all solutions to the finite calculation, both possible ideal descriptions above m, the square and unit classes, projective scaling and treatment of zero residues. Includes endpoint references.
- **Computation · support** · [verify_quartic_power.py](../../scripts/verify_quartic_power.py) — Full bnfcertify, principal generators, sign-compatible square classes and exhaustive finite direction tests. Every intersection is empty.
  - 387 combinations of m,W,p, using 803 prime projections through q=842311 and 42424786 projective directions. cypari2 2.2.4, PARI 2.17.2, numpy 2.5.5.
- **Computation · support** · [check_quartic_projection.py](../../scripts/check_quartic_projection.py) — Second implementation using power residue symbols, the opposite chart and row reduction after subtraction. All exponent sets agree. Both implementations use the same algebraic reduction and certified fields.
  - The same 803 projections and every allowed pair of classes.
- **Computation · support** · [verify_quartic_range.py](../../scripts/verify_quartic_range.py) — Recomputes each projection and class count and compares complete sets with the second implementation. All 441 cases have an empty intersection using two primes, including four where the original search took three.
  - All nine fields and all 49 primes 211 through 499, with 886 projections through q=1923293 and 171091622 directions. Inputs in data/quartic&#95;power&#95;211&#95;499.json.
- **Reference** · [pari.math.u-bordeaux.fr](<https://pari.math.u-bordeaux.fr/dochtml/html/General_number_fields.html#bnfcertify>) — Certification of PARI class group and fundamental unit data.
- **Reference** · [perso.imj-prg.fr](<https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2>) — Darmon–Merel, Main Theorem (2), for p=m.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1103.1979#page=2>) — Siksek–Stoll, Theorem 1.1, for p=3 and m=5.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/math/0508174#page=1>) — Poonen–Schaefer–Stoll, Theorem 1.1, for p=3 and m=7.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_power.py --cross-check
uv run scripts/verify_quartic_range.py --cross-check
```

</details>

**Uses**

- [Does the perfect-power condition force a new obstruction when the target exponent divides the squarefree part?](quartic.md#ramified-exponent-in-quartic-sums)
- [Can the quadratic character from a doubled quartic trace be obstructed on global units before the unknown bases are fixed?](quartic.md#unit-obstruction-in-even-quartic-sums)

**Extends**

- [Can the ideal above two and test elements supported on the squarefree part eliminate pairs beyond the ordinary unit calculation?](quartic.md#prime-classes-in-even-quartic-sums)

<a name="ramified-exponent-in-quartic-sums"></a>

### Does the perfect-power condition force a new obstruction when the target exponent divides the squarefree part?

- **Setting** · Primitive V⁴+U^a=Z^m with V,U,Z&gt;1, a≥3 and m≥5 prime. Write U^a=WY² with W squarefree.
- **Additional condition** · Z even and m|W. Thus W≡7 mod 8 and a is odd. Put j=h(Q(√−W)) and take a generator (A+d√−W)/2 of the jth power of a prime above two.

**Conclusion under these assumptions**

One must have m|d. This excludes m=5 with W=15,55,95 and m=7 with W=7,119 for every a≥3.

**Argument**

Raise the quadratic factor to the class number and divide by the prescribed ratio of generators. Reduce the mth power modulo m in the ramified quadratic ring, where all mth powers are scalars.

**Why it mattered in the search**

Five previously surviving pairs are excluded at arbitrary height by W|Y. The preceding tests had allowed arbitrary Y.

**What this argument left unresolved**

The test alone leaves m not dividing W or m dividing d, and does not apply to odd targets.

**Possible sources in related files** · [S125](../sources/s076.md#s125) [S226](../sources/s226.md#s226) [S584](../sources/s526.md#s584) [S603](../sources/s601.md#s603)

[Read the note](../../proofs/QuarticTracePower.md#a-prime-dividing-the-squarefree-part) · [Computation (supporting steps)](../../scripts/verify_quartic_power.py) · [Source record (JSON)](../records/ramified-exponent-in-quartic-sums.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticTracePower.md](../../proofs/QuarticTracePower.md#a-prime-dividing-the-squarefree-part) — General divisibility including m dividing j, and its application to the five listed pairs.
- **Computation · support** · [verify_quartic_power.py](../../scripts/verify_quartic_power.py) — Recomputes the class number using reduced forms and verifies the norm and nonvanishing of both coordinates modulo m.
  - The five pairs in the ramified table.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_power.py
```

</details>

**Extends**

- [Can the ideal above two and test elements supported on the squarefree part eliminate pairs beyond the ordinary unit calculation?](quartic.md#prime-classes-in-even-quartic-sums)

<a name="size-of-the-split-prime-trace-test"></a>

### For a fixed exponent prime, how many unit vectors can a split prime admit, how frequent is full rank and can arbitrarily large split primes still exclude a vector?

- **Setting** · Fix one of the nine quartic trace fields, an allowed pair (u,C) and any prime p≥5 different from m.
- **Additional condition** · Use odd primes q prime to mW, q≡1 mod p, with distinct full splitting of g, defined reductions and invertible class representatives. The local vector count assumes the augmented matrix has full rank.
- **Input** · For a primitive V⁴+U^a=Z^m with even Z, squarefree part W of U^a in these fields and p dividing a, one unit vector must pass at every good split prime for a single class pair. [QuarticTracePower.md](../../proofs/QuarticTracePower.md#two-power-conditions-in-one-field)

**Conclusion under these assumptions**

Among good split primes the relative density of full rank is the product of 1−p^(−i) for 1≤i&lt;m. For d=2^(m−1) the square passes N weighted by subtracting half the trace-zero passes differ from (q+1)/d by at most (m/2−2+2/d)√q. At full rank there are at most N+(p−1)h vectors, with h in {0,1,m} the number of H-zero passes. With or without full rank every vector passes once q+1&gt;2G√q+B&#42; for the explicit genus and boundary in the proof.

**Argument**

Use disjoint zeros of the trace and difference forms, double covers for the weighted count, a geometrically connected simultaneous radical cover for the ceiling, and the affine action on the conjugates of the fundamental units for the density.

**Why it mattered in the search**

Explains the sparsity of useful local sets and limits the search for each fixed p. Infinitely many full-rank primes alone cannot force a Beal exclusion.

**What this argument left unresolved**

No guarantee of a conflicting set of small primes uniformly in p. Small fractions can overlap.

**Sources cited in the record** · [S494](../sources/s451.md#s494) [S503](../sources/s451.md#s503) [S709](../sources/s676.md#s709)

[Read the note](../../proofs/QuarticProjectionBounds.md) · [Computation (supporting steps)](../../scripts/verify_quartic_range.py) · [Source record (JSON)](../records/size-of-the-split-prime-trace-test.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticProjectionBounds.md](../../proofs/QuarticProjectionBounds.md) — Character estimate, exceptional zero counts, genus, boundary and relative density in the nine fields for arbitrary indicated p.
- **Computation · support** · [verify_quartic_range.py](../../scripts/verify_quartic_range.py) — Checks the squared count inequality, exceptional zero alternatives, local size bound and nonemptiness. No extrapolation in p.
  - All 886 projections for the 441 triples in data/quartic&#95;power&#95;211&#95;499.json and every class choice.
- **Reference** · [ctnt-summer.math.uconn.edu](<https://www.ctnt-summer.math.uconn.edu/wp-content/uploads/sites/1632/2020/06/Notes__Curves_over_Finite_Fields_Final.pdf#page=8>) — Hasse–Weil point count for curves.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2018fa/LectureNotes20.pdf#page=5>) — Kummer pairing for classes modulo powers.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6>) — Chebotarev density theorem for conjugation-stable subsets.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_range.py --cross-check
```

</details>

**Extends**

- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](quartic.md#perfect-powers-in-nine-quartic-trace-fields)

<a name="one-outside-prime-for-quartic-characters"></a>

### Does reciprocity prevent a single prime outside the quartic support list from supplying the joint character vector, especially if the square part must be the same at all listed split primes?

- **Setting** · Fix one of the nine fields for (5,W) with W=7,31,71,111 or (7,W) with W=15,47,79,95,127. Put r equal to the largest prime of W and take an odd integer a≥3 prime to r.
- **Additional condition** · For arbitrary character targets use a finite list of good split primes and an optional finite Galois field L over Q containing F with r prime to &#91;L:F&#93;. For prescribed Y take the specific lists of the preceding sieve, a fixed allowed square class and U=Wq². Permit independent local directions at the tested places.
- **Input** · The previous sieve uses the ramified digit and projected unit logs at split primes with invertible augmented matrix. A Beal solution must supply a nonzero outside contribution. [QuarticSupport.md](../../proofs/QuarticSupport.md#split-primes-and-the-outside-contribution)

**Conclusion under these assumptions**

Every target in the product of the ramified radical and the projected log spaces is 2a times the vector of a totally positive prime generator of prime norm q, for infinitely many q splitting in L and congruent to 1 modulo any fixed modulus. Separately, for the concrete lists, allowing a changed congruence at the indicated split primes, infinitely many q give compatible local solutions with the same Y=W^((a−1)/2)q^a. They meet the full split r-th power conditions, the ramified digit equation and a separate local square and valuation check at q.

**Argument**

Prescribe local digits by CRT, correct the norm by a rational factor, and raise an Artin lift to the relative degree. Vary the norm using an even r-th power. Lift the explicit residue witnesses and recover the scalar log from the norm.

**Why it mattered in the search**

The tested character data and local square-part matching cannot exclude all outside primes for large a. This identifies a limitation of the existing sieve. It gives no global Beal equality.

**What this argument left unresolved**

The directions, V and Z are local. The ramified test only uses the digit. The conjugate power symbols at the moving prime itself and the existence of a single global direction are not established. No exponent cutoff has been removed for arbitrary support.

**Sources cited in the record** · [S501](../sources/s451.md#s501) [S503](../sources/s451.md#s503)

[Read the note](../../proofs/QuarticRay.md) · [Lean (supporting steps)](../../lean/QuarticRay.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_local.py) · [Source record (JSON)](../records/one-outside-prime-for-quartic-characters.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticRay.md](../../proofs/QuarticRay.md) — Ray-class proof, arbitrary fixed congruences in the character result, splitting and local calculation at q, prescribed square part and full scalar recovery for the listed primes.
- **Lean · support** · [QuarticRay.lean](../../lean/QuarticRay.lean) `Beal.QuarticRay.simultaneous` — Simultaneous CRT and weighted character calculation assuming the stated character laws, local surjections and prime lift. The class field theorem is a written input.
- **Lean · support** · [QuarticRay.lean](../../lean/QuarticRay.lean) `Beal.QuarticRay.norm_correction` — Norm-one identity for finite field extensions using the algebra norm.
- **Lean · support** · [QuarticRay.lean](../../lean/QuarticRay.lean) `Beal.QuarticRay.digit_section` — Every square-zero element is the digit of one plus that element under the period hypothesis.
- **Lean · support** · [QuarticRay.lean](../../lean/QuarticRay.lean) `Beal.QuarticRay.adjust_norm` — The changed norm is a prescribed square modulo (2m)-th powers given the inverse exponent.
- **Lean · support** · [QuarticRay.lean](../../lean/QuarticRay.lean) `Beal.QuarticRay.scale` — Square scaling preserves the equality and the trace-square witness.
- **Lean · support** · [QuarticRay.lean](../../lean/QuarticRay.lean) `Beal.QuarticRay.recover_scalar` — A constant log column with zero sum vanishes for m prime to r.
- **Lean · support** · [QuarticLocal.lean](../../lean/QuarticLocal.lean) `Beal.QuarticLocal.m5w7u0l491` — This declaration covers the first ten witnesses. The file has 43 separate kernel-checked declarations named by m, W, class index and prime, totalling 518 witnesses. They check the finite residue identities and signs, conditional on the field inputs.
- **Computation · support** · [verify_quartic_local.py](../../scripts/verify_quartic_local.py) — Recomputes field and class data, ordered roots, coefficients and the 518 witnesses including four changed rows. Compares the generated declarations to the Lean file.
  - All nine fields, allowed square classes, listed auxiliary primes and 2m residues of (a−1)/2. PARI seed 1, cypari2 2.2.4 and NumPy 2.5.5.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2021fa/LectureNotes21.pdf#page=4>) — Narrow ray class and principal subgroup.
- **Reference** · [math.mit.edu](<https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=5>) — Global class field theory and Chebotarev density theorem, Theorems 28.4, 28.6 and 28.9.

Recorded checks from the repository root

```sh
lake build QuarticRay
lake build QuarticLocal
uv run scripts/verify_quartic_local.py
```

</details>

**Uses**

- [For a fixed exponent prime, how many unit vectors can a split prime admit, how frequent is full rank and can arbitrarily large split primes still exclude a vector?](quartic.md#size-of-the-split-prime-trace-test)

**Extends**

- [Without bounding a, must the square part of U in the even quartic sum contain a prime beyond 17 outside the squarefree part, with multiplicity indivisible by its largest prime?](quartic.md#forced-outside-prime-in-nine-quartic-fields)

<a name="forced-outside-prime-in-nine-quartic-fields"></a>

### Without bounding a, must the square part of U in the even quartic sum contain a prime beyond 17 outside the squarefree part, with multiplicity indivisible by its largest prime?

- **Setting** · Primitive V⁴+U^a=Z^m with positive bases greater than one, a≥3 and U^a=WY² with W squarefree.
- **Additional condition** · Z even, m=5 or 7 and W&lt;128. No restriction on the prime divisors of a.
- **Input** · Parity gives odd a, W≡7 modulo 8 and U=WD². Earlier exclusions leave (5,W) with W=7,31,71,111 or (7,W) with W=15,47,79,95,127. [QuarticTracePower.md](../../proofs/QuarticTracePower.md#scope)

**Conclusion under these assumptions**

Let r be the largest prime of W. There is a prime q&gt;17 outside W dividing D with r not dividing v&#95;q(D). For (m,W)=(5,7) one can require q&gt;23. On the nine pairs, already for V⁴+WY²=Z^m with positive V,Y,Z, gcd(V,WY)=1, even Z and r dividing Y, the corresponding conclusion holds for v&#95;q(Y). The outside contribution is nonzero in the joint quotient with separate auxiliary coordinates defined in the proof.

**Argument**

Use r fixed by W. Above r, Frobenius fixes H and a square-zero logarithm gives an additive equation. Combine it with split-prime projections allowing independent generator columns above small primes and W. Account for m by a rational factor and one possible extra column. Solve using a checked right inverse and exclude every remaining class.

**Why it mattered in the search**

Removes the exponent cutoff for U supported on the primes through 17 and the primes of W, even with an arbitrary extra (2r)-th power. In particular excludes squarefree U at every exponent in this range.

**What this argument left unresolved**

An outside prime of the required type may occur. No contradiction for unrestricted support when every prime divisor of a exceeds 499. The concrete trace-field construction, local identifications, derivation of the matrix entries and rejection of the candidate sets remain external to Lean.

**Possible sources in related files** · [S125](../sources/s076.md#s125) [S226](../sources/s226.md#s226) [S584](../sources/s526.md#s584) [S603](../sources/s601.md#s603)

[Read the note](../../proofs/QuarticSupport.md) · [Lean (supporting steps)](../../lean/QuarticMatrices.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_support.py) · [Source record (JSON)](../records/forced-outside-prime-in-nine-quartic-fields.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticSupport.md](../../proofs/QuarticSupport.md) — Ideal factorization, reduction at r, auxiliary exceptions, joint quotient, reduction to the finite certificate and the implication for Beal. Uses the earlier trace construction and certified field data.
- **Computation · support** · [verify_quartic_support.py](../../scripts/verify_quartic_support.py) — Certifies field inputs, ramification, integral basis projection, support columns and inverse identities. Compares all split sets in two charts and checks every first-pair candidate against the remaining tests. All nine final sets are empty.
  - All nine fields in SPLIT and every square class from setup, with auxiliary primes from 311 to 106681. All eligible prime ideals at odd primes through 17 (23 for 5,7) or dividing W. PARI seed 1, cypari2 2.2.4 and NumPy 2.5.5.
- **Lean · support** · [QuarticMatrices.lean](../../lean/QuarticMatrices.lean) `Beal.QuarticMatrices.all_inverses` — Verifies MJ=I for the nine concrete matrix pairs. The support script checks that these are the matrices it derives from the field calculations.
- **Lean · support** · [QuarticRay.lean](../../lean/QuarticRay.lean) `Beal.QuarticRay.ramified_product` — The product of any two unit digits vanishes modulo a squared maximal ideal with finite residue field whose multiplicative order divides the indicated period.
- **Lean · support** · [QuarticSupport.lean](../../lean/QuarticSupport.lean) `Beal.QuarticSupport.parameter_check` — Checks the concrete nine triples, prime and multiplicity conditions, coprimality and the Frobenius exponent divisibility at m(m−1).
- **Lean · support** · [QuarticSupport.lean](../../lean/QuarticSupport.lean) `Beal.QuarticSupport.fixed_difference` — Frobenius fixation in a commutative ring of characteristic r under the two equal m-th power identities and scalar period.
- **Lean · support** · [QuarticSupport.lean](../../lean/QuarticSupport.lean) `Beal.QuarticSupport.support_equation` — Vanishing of the weighted digit sum assuming square-zero products, the unit period and the factorization with an r-th power.
- **Lean · support** · [QuarticSupport.lean](../../lean/QuarticSupport.lean) `Beal.QuarticSupport.nonzero_class` — Uses pair&#95;exclusion and absorb to rule out a zero outside class from the membership, span, right inverse and finite rejection hypotheses. These hypotheses are supplied in the written and computational argument.
- **Lean · support** · [QuarticSupport.lean](../../lean/QuarticSupport.lean) `Beal.QuarticSupport.beal_witness` — Given the nonzero sum obstruction, forces r dividing Y and a prime of even multiplicity in U indivisible by r, transferring the result to the Beal presentation.
- **Lean · support** · [QuarticSupport.lean](../../lean/QuarticSupport.lean) `Beal.QuarticSupport.square_part` — Transfers the prime with indivisible valuation outside W from U to D in U=WD².

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_support.py --cross-check
lake build QuarticMatrices
lake build QuarticRay
lake build QuarticSupport
```

</details>

**Uses**

- [Can the quadratic character from a doubled quartic trace be obstructed on global units before the unknown bases are fixed?](quartic.md#unit-obstruction-in-even-quartic-sums)

**Extends**

- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](quartic.md#perfect-powers-in-nine-quartic-trace-fields)

**See also**

- [How much does reduction at the exponent prime itself restrict the global unit vector, even at nonsplit primes or primes dividing U?](quartic.md#unit-vectors-at-the-quartic-exponent-prime)

<a name="odd-target-bound-from-a-cube-and-a-square"></a>

### Can a cube and a square lower the cost of bounding an odd exponent?

- **Setting** · Any primitive positive equality X+Y=H in three nonunit powers with independently reduced labels. For either odd non-fourth target T=z^r with any actual odd prime r≥5, take both orderings U,V of its companions. Write U=a x³ with a cube-free and V=b y² with b squarefree.
- **Input** · The signed quartic comparison gives r≤F(B&#95;T) with the displayed function F at any height, including when T is supported only at 3. [QuarticInertia.md](../../proofs/QuarticInertia.md#a-bound-using-only-one-set-of-depth-two-primes)

**Conclusion under these assumptions**

For both odd non-fourth targets independently and every actual prime label r≥5, r≤F(min(B&#95;T,C&#95;T)), using the existing quartic function. B&#95;T is the one-coefficient quartic parameter. C&#95;T minimizes max(5,P(a),P(b),t₅) over the two companion orders, with P(1)=1 and t₅ the least prime ≥5 dividing T, or infinity if absent. At finite C&#95;T=L one can additionally bound r by max(163,L,(1+L)^(2g&#95;L)), with g&#95;L the dimension of weight-two cusp forms on Γ₀ of level 2^8·3^5 times the product of q² for primes 5≤q≤L.

**Argument**

Use y₀²=x₀³+3abx x₀+2ab²y over Q for each signed ax³+by²=±T. Check additive coefficient places, conductor at 2 and 3, the characteristic even on a root, and multiplicative target places above three. Apply Mazur and modularity, Freitas–Siksek Theorem 7 and a nonzero integral trace norm at the actual t₅ in the lowered level comparison. When 3 divides the target its j-pole depth remains indivisible by r. Retain the quartic estimate in both orders.

**Why it mattered in the search**

An all-height bound from the better comparison allows large primes of depth six modulo twelve on both companions. It forces each cost to grow when the label grows. The linked record simultaneous-large-odd-labels-and-companion-prime-depths gives joint consequences and the exact trace limitations. Neither cost is assumed bounded in an unrestricted equality.

**What this argument left unresolved**

No simultaneous ceiling in the squarefree part alone follows. The target may lack a bounded trace prime and every companion order may have a growing coefficient prime. Two bounded labels at fixed squarefree part would still leave an ineffective finiteness step and isolated candidates.

**Sources cited in the record** · [S137](../sources/s076.md#s137) [S571](../sources/s526.md#s571) [S698](../sources/s676.md#s698) [S700](../sources/s676.md#s700) [S764](../sources/s751.md#s764)

[Catalogue entry](../../research/catalogue/part-04.md#cube-and-square-comparison-for-an-odd-target) · [Related note](../../proofs/QuarticInertia.md) · [Lean (supporting steps)](../../lean/MixedOddTarget.lean) · [Source record (JSON)](../records/odd-target-bound-from-a-cube-and-a-square.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [QuarticInertia.md](../../proofs/QuarticInertia.md#a-bound-using-only-one-set-of-depth-two-primes) — Provides the quartic alternative for all such odd targets, including powers of three.
- **Written argument · claim** · [MixedOddTarget.md](../../proofs/MixedOddTarget.md) — The explicit bound, both signs and orders, absolute irreducibility, weight, level and trace at t₅, the obstruction at 3 and comparison with the quartic constants. The proof uses no fixed signature and no bound on the other roots.
- **Lean · support** · [MixedOddTarget.lean](../../lean/MixedOddTarget.lean) `Beal.MixedOddTarget.invariants; Beal.MixedOddTarget.target_unit; Beal.MixedOddTarget.three_pole` — Short-model c₄, c₆ and discriminant, c₄ nonvanishing at a target prime above 3, and negativity and indivisibility of the computed 3-adic j valuation. The modular arguments are written.
- **Reference** · [ocw.mit.edu](<https://ocw.mit.edu/courses/18-783-elliptic-curves-spring-2021/17d693389d2ad0a5e0627da111a08428_MIT18_783S21_Slides24.pdf#page=18>) — The rational elliptic conductor exponent bounds 8 at 2, 5 at 3, and 2 elsewhere.
- **Reference** · [math.columbia.edu](<https://www.math.columbia.edu/~goldfeld/Mazur-Goldfeld1978.pdf#page=2>) — Mazur, Theorem 1, excludes a rational isogeny of prime degree above 163.
- **Reference** · [ams.org](<https://www.ams.org/jams/2001-14-04/S0894-0347-01-00370-8/S0894-0347-01-00370-8.pdf#page=1>) — Breuil–Conrad–Diamond–Taylor, Theorem A, modularity over Q.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1307.3162#page=7>) — Freitas–Siksek, Theorem 7 on lowering at the minimal discriminant depths, Corollary 2.2 proof for the splitting twist and Lemma 3.4 for residual inertia at 3.
- **Reference** · [bprim.org](<https://www.bprim.org/sites/default/files/kt.pdf#page=25>) — Deligne's estimate as stated in Theorem 19.1 bounds every conjugate at the omitted target prime.

Recorded checks from the repository root

```sh
lake env lean lean/MixedOddTarget.lean
```

</details>

**Uses**

- [Can the quartic label bound ignore large primes of depth two modulo four on the second companion?](quartic.md#odd-target-bound-from-one-quartic-coefficient)

**See also**

- [Which orderings of the companions remove all odd primes of depth two modulo four away from the target characteristic?](quartic.md#quartic-inertia-and-the-common-ordering)
- [Can each term be a cube or fourth power outside fixed primes at infinitely many primitive heights?](support.md#finiteness-with-cubes-or-fourths-outside-fixed-primes)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)

<a name="odd-target-bound-from-one-quartic-coefficient"></a>

### Can the quartic label bound ignore large primes of depth two modulo four on the second companion?

- **Setting** · Any primitive positive equality X+Y=H in three powers with independently reduced labels. Put D=sf(XYH). Take either odd target that is not a fourth power, labelled by an odd prime r≥5.
- **Setting** · Let U,V be the two other whole terms. Let t be the least prime of the odd target T, P(n) the largest prime of n with P(1)=1, and m(W) the largest odd prime of W with depth two modulo four, or one when absent. Put B&#95;T=max(5,t,P(sf(UV)),min(m(U),m(V))). These m values include the characteristic r.
- **Input** · The explicit quartic comparison uses a bounded order cochain, inertia and torsion bounds for absolute irreducibility, strong Serre modularity and a nonzero trace norm at a target prime. [OddQuarticExponents.md](../../proofs/OddQuarticExponents.md)
- **Input** · Second-position depth-two primes have good reduction, including at r. The scalar cochain can be normalized simultaneously away from 2 sf(UV). [QuarticInertia.md](../../proofs/QuarticInertia.md#inertia-at-an-odd-coefficient-prime)

**Conclusion under these assumptions**

Every such r is at most F(B&#95;T), using exactly (1) of proofs/OddQuarticExponents.md, and B&#95;T≤P₄. In particular, if both odd terms are nonsquares, both admit labels at most F(b), b=max(5,P(D)), whenever m is at most b on the even term or on both odd terms.

**Argument**

Put the minimizing term first. Keep the level primes in the support of 2 sf(UV) together with the exceptional primes of the first term. Check r above B&#95;T in the first, second and target roles. Splitting and the removed trace at t persist even for t dividing D. Apply the established irreducibility and trace argument with this smaller prime set.

**Why it mattered in the search**

This replaces a restriction on both fourth-power-free companion supports by one on the smaller of their two exceptional prime maxima, in addition to the square classes and a target divisor. It gives two bounded labels and hence qualitative finiteness at fixed D on the stated subfamily.

**What this argument left unresolved**

In general neither the smaller companion maximum nor the least divisor of a square target is bounded here in terms of D. A successful ordering away from r may still leave r in the first coefficient. The unrestricted two-label bound, effective height and Beal remain open.

**Possible sources in related files** · [S001](../sources/s001.md#s001) [S167](../sources/s151.md#s167) [S183](../sources/s151.md#s183) [S187](../sources/s151.md#s187) [S220](../sources/s151.md#s220) [S222](../sources/s151.md#s222) [S261](../sources/s226.md#s261) [S325](../sources/s301.md#s325) [S538](../sources/s526.md#s538) [S597](../sources/s526.md#s597) [S613](../sources/s601.md#s613) [S672](../sources/s601.md#s672) [S700](../sources/s676.md#s700) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S785](../sources/s751.md#s785) [S798](../sources/s751.md#s798)

[Read the note](../../proofs/QuarticInertia.md#a-bound-using-only-one-set-of-depth-two-primes) · [Source record (JSON)](../records/odd-target-bound-from-one-quartic-coefficient.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticInertia.md](../../proofs/QuarticInertia.md#a-bound-using-only-one-set-of-depth-two-primes) — Full reduction to the earlier effective function including the character, r, trace and quantitative conductor hypotheses. The second position can contain arbitrarily large primes of depth two modulo four.
- **Written argument · support** · [OddQuarticExponents.md](../../proofs/OddQuarticExponents.md#inertia-conductor-and-weight) — The comparison over Q, bounded-order character, irreducibility and modular trace estimate with the constants M, J, N&#95;B, F(B).
- **Written argument · support** · [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff) — Two bounded labels at fixed squarefree part imply finitely many heights by proper signed equations, with no effective height bound.

</details>

**Uses**

- [Which orderings of the companions remove all odd primes of depth two modulo four away from the target characteristic?](quartic.md#quartic-inertia-and-the-common-ordering)

**Extends**

- [Can the primes left after removing fourth powers bound exponents on both odd terms?](division.md#two-odd-term-exponents-from-the-fourth-power-free-part)

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)

<a name="quartic-inertia-and-the-common-ordering"></a>

### Which orderings of the companions remove all odd primes of depth two modulo four away from the target characteristic?

- **Setting** · Any primitive positive equality X+Y=H in three powers with independently reduced labels. Put D=sf(XYH). Take either odd target that is not a fourth power, labelled by an odd prime r≥5.
- **Setting** · Use the two coefficient orders of the signed quartic model (3) for this target T. Allow compatible signs, rational redistribution of fourth powers, common scaling and scalar twists. Put Z(W)={odd primes q with v&#95;q(W)≡2 mod 4} and Z&#95;r(W)=Z(W) minus {r}.
- **Input** · The extension to the rational Galois group restricts over K=Q(√(−εab)) to the r-torsion of the quartic curve up to scalar. The multiplicative places on the target away from r have unramified residual action. [OddQuarticExponents.md](../../proofs/OddQuarticExponents.md#extending-the-action-to-the-rationals)

**Conclusion under these assumptions**

With companions U first and V second the projective inertia at q∤2Dr is cyclic of order two exactly for q∈Z&#95;r(U), trivial otherwise. One ordering removes all these primes if and only if Z&#95;r(U) or Z&#95;r(V) is empty. In the scalar normalization unramified outside the support of 2 sf(UV), the linear conductor outside 2Dr is the product of q² over Z&#95;r(U).

**Argument**

Compute both norm factors over the unramified or split completion, including at 3. In the first position pass to a tame fourth root of q. On the good reduction a generator squares to negation with determinant one on r-torsion. In the other position the discriminant is a unit. Separate the cochain from this local action and track signs, rescalings and the original exponents.

**Why it mattered in the search**

Each ordering fails if both companions have an odd prime away from r of depth two modulo four. This determines precisely the extra arithmetic condition that a single comparison supported on 2D away from r would need.

**What this argument left unresolved**

No three-power example with both sets nonempty is asserted. It remains open whether every genuine input has an empty set on at least one companion. The weight at r when the first coefficient has depth two there is a separate question.

**Sources cited in the record** · [S187](../sources/s151.md#s187) [S672](../sources/s601.md#s672)

[Read the note](../../proofs/QuarticInertia.md) · [Lean (supporting steps)](../../lean/QuarticInertia.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_inertia.py) · [Source record (JSON)](../records/quartic-inertia-and-the-common-ordering.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticInertia.md](../../proofs/QuarticInertia.md) — Exact projective action and criterion, one simultaneous global scalar normalization, the linear conductor contribution and the consequences for each odd target at any height. The last section proves two families with a missing power condition.
- **Lean · support** · [QuarticInertia.lean](../../lean/QuarticInertia.lean) `Beal.QuarticInertia.rescale; Beal.QuarticInertia.scale_good_model; Beal.QuarticInertia.tame_action; Beal.QuarticInertia.nonscalar; Beal.QuarticInertia.odd_label` — Algebra of the twists, coordinate change, automorphism of the reduced model, impossibility of a determinant-one scalar squaring to −I in odd characteristic, and odd-label depth equivalence. The specialisation and inertia arguments are written.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2007.11486v3#page=5>) — Pacetti–Villagra Torcomian, Proposition 2.2, degree-two quotient up to twist. The argument handles the signed scaled model directly.
- **Reference** · [tylergenao.com](<https://tylergenao.com/wp-content/uploads/2025/07/notes-on-the-arithmetic-of-elliptic-curves-july-6-2025.pdf#page=122>) — Genao, Propositions 7.3.1 and 3.8.3, good reduction on torsion of order prime to q and the cyclotomic determinant.
- **Computation · support** · [verify_quartic_inertia.py](../../scripts/verify_quartic_inertia.py) — The first control has only the true higher power T. In the second the odd powers hold globally by construction while the even term has depth one at 11. Replay checks arithmetic on the classes, without searching for primes in them or for Beal equalities.
  - At D=17, Q₊=137, Q₋=409, r=419, e=613, f=953, check the prescribed roots and valuation plus one digit by CRT. For the two-odd-power construction check the reduced residue classes and depths at Q=2713, f=127, using symbolic exponent classes.

Recorded checks from the repository root

```sh
lake env lean lean/QuarticInertia.lean
python3 -B scripts/verify_quartic_inertia.py
```

</details>

**Uses**

- [Can the primes left after removing fourth powers bound exponents on both odd terms?](division.md#two-odd-term-exponents-from-the-fourth-power-free-part)

**Extends**

- [Can the quartic comparison discard primes missing from the squarefree part?](squares.md#projective-conductor-of-the-quartic-comparison)

**See also**

- [Which signed orderings give a weight-two comparison at a level supported on the squarefree part and two?](squares.md#exact-square-target-level-at-the-squarefree-part)

<a name="unit-vectors-at-the-quartic-exponent-prime"></a>

### How much does reduction at the exponent prime itself restrict the global unit vector, even at nonsplit primes or primes dividing U?

- **Setting** · Primitive V⁴+U^a=Z^m with bases greater than one, Z even, a≥3 and (m,W) in the nine remaining pairs, with W the squarefree part of U^a. Let p≥5 divide a.
- **Additional condition** · Assume p does not divide mW, g is squarefree modulo p, the coefficients are integral there and u,C are units. Only the affine line bound requires the unit logarithms together with 1 to span the residue algebra.
- **Input** · One allowed pair (u,C) and one global unit vector n satisfy both power conditions in the trace field. [QuarticTracePower.md](../../proofs/QuarticTracePower.md#two-power-conditions-in-one-field)

**Conclusion under these assumptions**

At least one projective direction at p satisfies the quotient congruence (2) and the residue square condition. Under the spanning hypothesis the vectors lie in at most p+1 affine lines per class, hence number at most p(p+1). For (5,31) and (7,127) the direction (W:1) admits n=0 in both the split and exponent power tests alone for every admissible p with the certified generator choice.

**Argument**

Compute a Fermat quotient modulo p² in the residue algebra. Account for zero components by valuation, project away two unknown lift coordinates and impose the square condition at the same direction.

**Why it mattered in the search**

The congruence paired with a single suitable split prime excludes every one of the 441 cases from 211 through 499. The fixed direction identifies a limitation of the power condition alone.

**What this argument left unresolved**

Rank is checked only in the stated range. There is no proof of a conflicting small split prime for every larger p, with or without the rank hypothesis.

**Possible sources in related files** · [S125](../sources/s076.md#s125) [S226](../sources/s226.md#s226) [S584](../sources/s526.md#s584) [S603](../sources/s601.md#s603)

[Read the note](../../proofs/QuarticExponentPlace.md) · [Computation (supporting steps)](../../scripts/verify_quartic_exponent_place.py) · [Source record (JSON)](../records/unit-vectors-at-the-quartic-exponent-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticExponentPlace.md](../../proofs/QuarticExponentPlace.md) — Necessary congruence for all indicated p, rank-conditional bound, residue square condition and explicit power-only witness for the two stated fields.
- **Computation · support** · [verify_quartic_exponent_place.py](../../scripts/verify_quartic_exponent_place.py) — Checks the two exact generator identities, square signs for the direction at six split primes and rank for all 441 triples. Of 2592688 vectors counted by class at the first split primes, 25 survive (2) and 13 also pass the square condition. One split prime chosen from the first three suffices with p in every case.
  - All nine fields and all primes 211 through 499. PARI with seed 1 and the same fundamental units and prime generator choices as the split replay.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_exponent_place.py
```

</details>

**Uses**

- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](quartic.md#perfect-powers-in-nine-quartic-trace-fields)
- [For a fixed exponent prime, how many unit vectors can a split prime admit, how frequent is full rank and can arbitrarily large split primes still exclude a vector?](quartic.md#size-of-the-split-prime-trace-test)

<a name="dyadic-divided-differences-for-septic-traces"></a>

### Can dyadic localization bound the number of primitive septic triples in a trace class without a known reference solution?

- **Setting** · Positive V,Y,Z satisfy V⁴+WY²=Z⁷ and gcd(V,WY)=1, with W squarefree and Z even. Then W≡7 modulo 8.
- **Additional condition** · Assume 7∤h(ℚ(√−W)). Fix the trace class &#91;2t&#93;=&#91;u&#93; with dyadic unit representative, and z=Z mod 8. Let B contain the global Kummer image of the direct curve, with local image L₂ and localization kernel of dimension d₀.
- **Input** · The fixed trace gives a point of the direct curve with normalized abscissa −7Z/t² in the unscaled convention. [QuarticSeptic.md](../../proofs/QuarticSeptic.md#trace-classes-and-elliptic-maps)

**Conclusion under these assumptions**

With T₁,T₂,C&#95;&#42; as defined in the proof, d₀=0 and Tᵢ outside L₂ imply at most i distinct triples in the fixed class and residue for i=1,2. For z=0 and d₀=1, independence of C&#95;&#42; and T₁ modulo L₂ implies at most one triple.

**Argument**

Parameterize the trace over ℚ₂(π), π⁷=2, using q in z+8ℤ₂. The first two scaled divided differences of formal logarithms force reciprocal abscissas π¹⁰ and π⁶(1+z/π²) modulo π¹⁵. Saturation transfers each local class to the global image. For the exceptional kernel adjoin a local half of a hypothetical point.

**Why it mattered in the search**

A rank-independent bound on the number of possible triples in the even-target quartic and seventh-power family applies also when WY² is a perfect power.

**What this argument left unresolved**

The criterion alone does not exclude the first triple. The number field construction, formal group and analytic convergence arguments, Kummer theory and their assembly are outside Lean.

**Possible sources in related files** · [S622](../sources/s601.md#s622) [S668](../sources/s601.md#s668) [S714](../sources/s676.md#s714) [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticUniform.md) · [Lean (supporting steps)](../../lean/QuarticUniform.lean) · [Source record (JSON)](../records/dyadic-divided-differences-for-septic-traces.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticUniform.md](../../proofs/QuarticUniform.md) — Trace parameter, formal logarithm and error estimates on the entire disk, passage to Kummer classes, saturation and all three conditional bounds.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.substitution` — The cubic substitution at the trace abscissa.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.differential` — Cleared square of the invariant derivative from the ordinate equation.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.cubicEstimate` — The third coefficient gains seven valuation orders by pairing the cross terms.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.precision` — Both relative integration loss inequalities given the coefficient bounds.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.secant` — The monomial divided difference has full order even when offsets are close.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.parameter` — From formal logarithm error and the parameter equation to reciprocal precision fifteen.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.firstTarget` — The first reciprocal target from the scaled leading term, relative and conversion errors.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.secondTarget` — The second reciprocal target with the derivative factor and disk congruence supplied.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.obstruction` — Finite cancellation of doubles under saturation and a missed local class.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.repair` — Adjoining a half restores saturation under the kernel and local class hypotheses.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.repairedObstruction` — Cancellation with the two cosets of the enlarged group.

Recorded checks from the repository root

```sh
lake build QuarticUniform
```

</details>

**Uses**

- [What are the 2-Selmer dimensions of the two elliptic quotients in the five remaining septic trace fields?](descent.md#two-descent-in-five-septic-trace-fields)

**Extends**

- [Which primitive positive triples satisfy V⁴+127Y²=Z⁷ with Z even?](descent.md#dyadic-descent-at-127)

<a name="nine-septic-triples-below-512"></a>

### How many triples can arise in primitive even-target sums V⁴+Uᵃ=Z⁷ with squarefree part below 512?

- **Setting** · The bases V,U,Z&gt;1 are pairwise coprime integers, a≥3 and V⁴+Uᵃ=Z⁷. Write Uᵃ=WY² with W squarefree and Y positive. The power condition gives W∣Y.
- **Additional condition** · Assume Z even and W&lt;512. Then W≡7 modulo 8.
- **Input** · All W&lt;128 are excluded in this setting. [QuarticDyadic.md](../../proofs/QuarticDyadic.md)
- **Input** · The trace class comparison bounds counts using localization kernel dimension and independence of local targets. [QuarticUniform.md](../../proofs/QuarticUniform.md#a-criterion-independent-of-the-size-of-w)

**Conclusion under these assumptions**

No W&lt;183 occurs. Below 512 there are at most nine distinct triples (V,Y,Z). The pairs (W,Z mod 8)=(183,2),(199,0),(311,4),(367,2),(367,6),(383,6),(439,4) allow at most one each and (479,2) at most two.

**Argument**

Apply ideal class, ramification, Hilbert symbol and local unit tests to 39 squarefree candidates in &#91;128,512). Certify odd class numbers in the seven cubic extensions of septic fields and test real and dyadic constraints on fourteen unit columns against the divided difference targets.

**Why it mattered in the search**

This extends the exclusion interval without limiting a or the height and bounds the number of triples for the rest of the stated range. Multiple power labels for one triple are counted once.

**What this argument left unresolved**

Existence in the eight rows, W≥512, odd Z and the general conjecture remain open here. Matrix input construction, the rank interpretation and application to triples are outside Lean.

**Possible sources in related files** · [S035](../sources/s001.md#s035) [S766](../sources/s751.md#s766)

[Read the note](../../proofs/QuarticUniform.md) · [Lean (supporting steps)](../../lean/QuarticUniform.lean) · [Computation (supporting steps)](../../scripts/verify_quartic_uniform.py) · [Source record (JSON)](../records/nine-septic-triples-below-512.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticUniform.md](../../proofs/QuarticUniform.md) — Combines the earlier exclusion, the four finite filters, the odd-index regulator proof including h&#95;F=7, and the three divided difference criteria.
- **Computation · support** · [verify_quartic_uniform.py](../../scripts/verify_quartic_uniform.py) — Eliminates 11, 3, 12 and 6 candidates in sequence. Verifies one class per surviving pair, the class number certificates, all eight matrices and their ranks using PARI and binary elimination.
  - W squarefree, 128≤W&lt;512, W≡7 mod 8. All permitted shifts, residues, signs and unit classes in the successive filters. PARI seed 1, cypari2 2.2.4, NumPy 2.5.5 and python-flint 0.9.0.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.row183_2` — Evaluates the nullities at W=183, z=2 before and after adjoining T₁ on the supplied matrix.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.row199_0` — Evaluates the nullities at W=199, z=0 before and after adjoining T₁ then C&#95;&#42; on the supplied matrix.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.row311_4` — Evaluates the nullities at W=311, z=4 before and after adjoining T₁ on the supplied matrix.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.row367_2` — Evaluates the nullities at W=367, z=2 before and after adjoining T₁ on the supplied matrix.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.row367_6` — Evaluates the nullities at W=367, z=6 before and after adjoining T₁ on the supplied matrix.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.row383_6` — Evaluates the nullities at W=383, z=6 before and after adjoining T₁ on the supplied matrix.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.row439_4` — Evaluates the nullities at W=439, z=4 before and after adjoining T₁ on the supplied matrix.
- **Lean · support** · [QuarticUniform.lean](../../lean/QuarticUniform.lean) `Beal.QuarticUniform.row479_2` — Evaluates the nullities at W=479, z=2 before and after adjoining T₁ then T₂ on the supplied matrix.

Recorded checks from the repository root

```sh
uv run scripts/verify_quartic_uniform.py
lake build QuarticUniform
```

</details>

**Uses**

- [Can dyadic localization bound the number of primitive septic triples in a trace class without a known reference solution?](quartic.md#dyadic-divided-differences-for-septic-traces)
- [Which primitive positive triples satisfy V⁴+127Y²=Z⁷ with Z even?](descent.md#dyadic-descent-at-127)
- [What restricts the shifts of the negative trace signs uniformly in the squarefree part and prime degree?](quartic.md#shift-restrictions-for-quartic-traces)
- [Can the quadratic character from a doubled quartic trace be obstructed on global units before the unknown bases are fixed?](quartic.md#unit-obstruction-in-even-quartic-sums)
- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](quartic.md#perfect-powers-in-nine-quartic-trace-fields)

<a name="double-log-height-from-opposite-quartic-factors"></a>

### Does a single pair of quartic factors in one power class suffice to remove the larger exponent from the double logarithm?

- **Setting** · Any primitive positive sum of three nonunit powers V⁴−εN=δZ^m with signs ε,δ, N=U^a, reduced label a, prime m≥5. Set H=max(V⁴,N,Z^m), d=log rad U, α⁴=εN, K=Q(i,α), F&#95;j=V−i^j α. Classes are taken in K× modulo mth powers.
- **Additional condition** · Any distinct pair of F&#95;j agree in power class. Equivalently the classes span dimension at most one over F&#95;m.
- **Input** · N is nonsquare since a fourth power and a separate square force a third label three. Thus the quartic splitting field has degree eight with the full dihedral action and no nonidentity mth roots of unity. [BinomialFactorOrders.md](../../proofs/BinomialFactorOrders.md#ideal-and-element-tests)

**Conclusion under these assumptions**

log log H≤2^16 d under the pair assumption, and ≤2^11 d for exactly two distinct classes. At a minimizing U this gives log log H≤2^17 P&#95;&#42; for the least largest base prime P&#95;&#42;.

**Argument**

Compare the quadratic quotient with an explicit cyclotomic coefficient at large local values of w. An exact coincidence would join adjacent classes. At the relevant places the roots of unity are already local and the number of primes in the generator group times log m is controlled by d.

**Why it mattered in the search**

Gives the double logarithm in the disjoint-pair quartic case, where three equal classes are unavailable.

**What this argument left unresolved**

For class span two or three the opposite pair roots need not lie in K. The unrestricted double logarithm and Beal remain open.

**Sources cited in the record** · [S206](../sources/s151.md#s206) [S626](../sources/s601.md#s626) [S627](../sources/s601.md#s627)

[Read the note](../../proofs/QuarticPairs.md) · [Computation (supporting steps)](../../scripts/verify_quartic_pairs.py) · [Source record (JSON)](../records/double-log-height-from-opposite-quartic-factors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticPairs.md](../../proofs/QuarticPairs.md) — All quartic placements under the stated pair hypothesis. The previous three-factor bound handles equal classes. The new calculation includes arbitrary phases and m=5.
- **Computation · support** · [verify_quartic_pairs.py](../../scripts/verify_quartic_pairs.py) — 9258 local lifts check inversion, quotient identity, valuation support and phase contact. 704 mixed Frobenius models check the congruence. Verifies the threshold inequality at 53 and the successive ratio. Algebra checks only.
  - m=5,7,11,13,17,19,23. Scalar dihedral characters and mixed residue exponents under all affine actions modulo four. For the first two primes q≡1 mod 4m per m, lift every pair of mth roots of unity at 1/w=q^j, j=1,2,3.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/2308/download/10_5486_PMD_2019_8557.pdf#page=11>) — Győry, Proposition 5 on logarithmic forms in a multiplicative subgroup and Lemmas 1 and 2 for generators and regulator.
- **Reference** · [publi.math.unideb.hu](<https://publi.math.unideb.hu/paper/2418/>) — The 2020 correction to the sign of the bound in Proposition 5.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=7>) — Bérczes et al., Lemma 3.1 for the class number times the regulator.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_quartic_pairs.py
```

</details>

**Uses**

- [When exactly the opposite quartic factors agree in power classes, what prime support and exponent restrictions follow?](quartic.md#quadratic-unit-from-opposite-quartic-factors)

**Extends**

- [Does the specified global binomial ratio root give the double-logarithmic height bound without any order-prime mass restriction?](binomial.md#double-log-height-from-three-binomial-factors)

**See also**

- [What must arbitrary generators containing a power of one trace quotient pay in height?](division.md#small-groups-for-one-trace-quotient)
- [How large must the largest prime of each base be in terms of the radical exponent?](abc.md#least-largest-base-prime-at-positive-radical-exponent)

<a name="quadratic-unit-from-opposite-quartic-factors"></a>

### When exactly the opposite quartic factors agree in power classes, what prime support and exponent restrictions follow?

- **Setting** · Any primitive positive sum of three nonunit powers V⁴−εN=δZ^m with signs ε,δ, N=U^a, reduced label a, prime m≥5. Set H=max(V⁴,N,Z^m), d=log rad U, α⁴=εN, K=Q(i,α), F&#95;j=V−i^j α. Classes are taken in K× modulo mth powers.
- **Additional condition** · F₀ and F₂ agree, F₁ and F₃ agree, and the two classes are distinct. Write x^m=F₀/F₂, y^m=F₁/F₃ in K. A mixed prime q is odd, divides N, differs from m and has exactly one of x,y reducing to one.
- **Input** · N is nonsquare since a fourth power and a separate square force a third label three. Thus the quartic splitting field has degree eight with the full dihedral action and no nonidentity mth roots of unity. [BinomialFactorOrders.md](../../proofs/BinomialFactorOrders.md#ideal-and-element-tests)

**Conclusion under these assumptions**

With D(t)=(1−t)^m/(1−t^m), G=D(x)/D(y) is nontorsion of norm one in Q(α²), supported exactly above mixed primes, which split there, are ±1 mod m and satisfy 4|v&#95;q(N). Also Z is odd and log m≤8d. If ε=−1 a mixed prime is necessary. For ε=+1 and m≥7, the full part of N on primes where x reduces to order m somewhere is at least H^(1−3/m)/(2^24 m^4). For m≥53 some prime occurs in U to positive multiplicity divisible by four.

**Argument**

Use the inversion symmetry of D, the quadratic norm, opposite-factor valuations, inertia and Frobenius. In real sign combine the height of 1−x with all real-root embeddings.

**Why it mattered in the search**

Excludes this two-class case on fourth-power-free U for every m≥53, and restricts the number of generators required in a height bound.

**What this argument left unresolved**

The equation does not force this class pattern. The prime test permits support growing with m.

**Possible sources in related files** · [S506](../sources/s451.md#s506) [S508](../sources/s451.md#s508) [S510](../sources/s451.md#s510) [S626](../sources/s601.md#s626) [S627](../sources/s601.md#s627)

[Read the note](../../proofs/QuarticPairs.md#the-quadratic-unit-and-its-support) · [Computation (supporting steps)](../../scripts/verify_quartic_pairs.py) · [Source record (JSON)](../records/quadratic-unit-from-opposite-quartic-factors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [QuarticPairs.md](../../proofs/QuarticPairs.md#the-quadratic-unit-and-its-support) — Equations (2) through (4a) for both signs and all indicated primes including the dyadic and residue characteristic m cases.
- **Computation · support** · [verify_quartic_pairs.py](../../scripts/verify_quartic_pairs.py) — 9258 local lifts check inversion, quotient identity, valuation support and phase contact. 704 mixed Frobenius models check the congruence. Verifies the threshold inequality at 53 and the successive ratio. Algebra checks only.
  - m=5,7,11,13,17,19,23. Scalar dihedral characters and mixed residue exponents under all affine actions modulo four. For the first two primes q≡1 mod 4m per m, lift every pair of mth roots of unity at 1/w=q^j, j=1,2,3.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_quartic_pairs.py
```

</details>

**Uses**

- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)

**Extends**

- [How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?](binomial.md#mass-of-order-primes-from-a-binomial-factor-root)
