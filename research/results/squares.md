# Squares and fourth powers

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

Here a square condition can be an intermediate relaxation. Check exactly when a square root must itself be a power and which squarefree part is bounded.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](#even-cubic-reduction-for-a-fourth-power-and-a-square) · proved
- [Is there an effective upper bound on the prime exponent of the complementary cubic power?](#uniform-exponent-bound-for-the-complementary-cubic-power) · open
- [Can the two odd terms bound the power of 2 in the even term?](#dyadic-depth-from-both-odd-targets) · refuted
- [Which local square class detects deeper dyadic multiplicity in a fourth power with coefficients 4 and b²?](#dyadic-square-class-for-a-variable-cubic-coefficient) · proved
- [How are the genus-two covers and their primitive scales computed?](#explicit-genus-two-covers-for-two-cubic-coefficients) · proved
- [Which companion label can occur on the even term of the 588 partition?](#forced-fifth-power-on-the-588-partition) · proved
- [Can the rank of the genus-two Jacobian decide the remaining partition at 588?](#rank-and-eligible-points-on-the-588-genus-two-curve) · refuted
- [What is the exact rational rank of the Jacobian of the surviving sextic at 588?](#rank-two-on-the-588-genus-two-curve) · proved
- [Which reduced exponents can still occur on the term carrying 7?](#remaining-prime-label-with-cubic-coefficients-4-and-49) · proved
- [Which primitive equality can carry a whole fourth power when the multiplicities above three are even?](#genus-two-reduction-for-a-square-branch-fourth-power) · proved
- [Are the four known rational points the only ones on the fourth-power curve?](#rational-points-on-the-square-branch-fourth-power-curve) · proved
- [If two terms are squares outside 2 and 3 and the even term is divisible by 64, must some pair detect both labels?](#detecting-pair-at-high-dyadic-depth-with-two-stripped-squares) · proved
- [Which signed square-target inputs exclude a rational 5-line on the marked Frey curve at high dyadic depth?](#marked-ten-isogeny-obstruction-for-a-signed-square-target) · proved
- [Can the quartic comparison discard primes missing from the squarefree part?](#projective-conductor-of-the-quartic-comparison) · open
- [When does twice the even half of the odd square roots give a smaller three-power equality?](#descent-from-twice-the-even-half) · proved
- [Can a fourth power occur on the square branch at any height?](#fourth-power-on-the-square-branch-at-any-height) · proved
- [Can both neighbors of an even integer with at most one odd prime divisor be proper powers?](#perfect-powers-neighboring-an-even-integer-with-one-odd-prime) · proved
- [How many odd primes must divide the even base when both odd terms are squares?](#two-odd-primes-in-the-even-base-of-an-odd-square-equality) · proved
- [Do two odd square terms force reciprocal prime witnesses at every height?](#reciprocal-witnesses-with-two-odd-square-terms) · proved
- [Can extracting the real and imaginary roots in either order give the same smaller point on the square branch?](#ordered-quadratic-roots-on-the-square-branch) · proved
- [How large must the obstructing prime products on both companions be at a common removed prime?](#both-companion-prime-products-at-a-removed-prime) · proved
- [Can quadratic descent bound the height exponent when each summand has one obstructing prime?](#exponent-bound-after-quadratic-descent-with-one-obstruction-per-summand) · open
- [What field do the two square-target curves share when each weighted input obstructs the bounded level?](#joint-image-of-two-square-target-curves) · proved
- [Can the removed trace and both cross traces pass at unbounded residual primes and two exact singleton levels?](#paired-trace-tests-at-moving-prime-levels) · proved
- [Do the squarefree parts of the two summands bound the exponent on an odd right base?](#right-exponent-from-two-squarefree-summand-parts) · inconclusive
- [Which dyadic depths and signed placements can survive failure of all three pairs with two stripped squares?](#single-split-fifth-power-for-a-failed-square-pair) · proved
- [Which two prime exponents and cubic targets does a pair failure with two stripped cubes supply?](#two-cubic-targets-from-distinct-shared-primes) · proved
- [Can one prime satisfy both multiplicity tests when the height is at most the cube of the radical?](#odd-multiplicity-witness-away-from-a-companion-exponent) · open
- [Can a sixth power, a repeated reduced label, or the label set {3,5,7} occur on the square branch at any height?](#possible-prime-labels-on-the-square-branch) · proved
- [Can the square branch be ruled out whenever the height is at most the cube of the radical?](#square-branch-height-exceeds-the-cube-of-the-radical) · proved
- [When do the two coordinate powers descend through the even half of the square-norm root?](#descent-from-the-even-half-of-a-square-norm-root) · proved
- [Which primitive divisors does the square norm place on the two halves and the odd leg?](#three-orders-in-a-square-norm-lehmer-pair) · proved
- [Must a failure of all three pair tests have height above the sixth power of its radical?](#sixth-power-height-exclusion-when-all-three-pairs-fail) · proved
- [Which even pair gcds and dyadic depths survive the square-target comparison?](#square-pair-restrictions-at-the-two-small-primes) · proved
- [Do two terms always have a bounded exponent or a modular comparison of bounded level?](#two-term-level-lowering-at-the-squarefree-part) · open
- [Can a primitive Beal equality in three squares have minimum height?](#descent-from-a-primitive-equality-in-three-squares) · proved
- [Are there finitely many square-branch heights at each fixed radical quality below six?](#finite-square-norm-heights-below-radical-quality-six) · proved
- [Which repeated prime and fourth-power placements can occur when all multiplicities above three are even?](#label-restrictions-with-even-multiplicities-above-three) · proved
- [Can two terms already rule out every common exponent above two after removing 2 and 3?](#two-terms-detect-common-exponents-outside-two-and-three) · inconclusive
- [Can an odd prime forced by the squarefree parts distinguish the global comparisons?](#a-forced-odd-prime-in-the-global-gap-curve-comparison) · open
- [Can the actual roots supply a non-CM target matching at two and three for every sign?](#a-matching-twist-for-the-even-larger-summand) · proved
- [What are the lowered levels and the signed trace at three over the raw root fields?](#dyadic-level-and-marked-trace-at-three) · proved
- [Which elliptic targets can realize the marked trace and the dyadic inertia?](#elliptic-targets-for-the-marked-trace-at-three) · proved
- [Can both companion choices fail the valuation test on an exact sum with fixed D and locally compatible labels?](#blocked-square-target-orderings-on-fixed-square-class-sums) · proved
- [When does a prime on a power input bound an actual label in terms of the squarefree part?](#bounded-label-from-an-omitted-square-target-input-prime) · proved
- [Which signed orderings give a weight-two comparison at a level supported on the squarefree part and two?](#exact-square-target-level-at-the-squarefree-part) · proved
- [Can a small prime divisor bound an exponent when both modular levels grow?](#one-bounded-exponent-when-both-square-target-levels-grow) · open
- [Can three distinct whole terms each have a successful square-target comparison above the removed-prime bound?](#three-square-target-comparisons-force-a-bounded-label) · proved
- [Do the two odd powers force a smaller equality when the squarefree part of the product is two?](#descent-from-the-two-odd-powers-at-squarefree-part-two) · open
- [Which odd prime multiplicities must occur in each half when the squarefree part of the product is two?](#odd-prime-multiplicities-on-both-twice-square-halves) · proved
- [Can both norm factors have all the tested local roots while the even half has maximal exponent one and its double has maximal exponent two?](#simultaneous-local-norm-roots-without-a-higher-even-half) · proved
- [Can the two summands of a primitive Beal equality be a fourth power and a square?](#a-fourth-power-and-a-square-as-summands) · proved

## Statements and arguments

<a name="even-cubic-reduction-for-a-fourth-power-and-a-square"></a>

### Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?

- **Setting** · Take any positive primitive sum of three nonunit integer powers of exponents at least three. Allow all supports, height placements, multiplicities and independent reduced labels.
- **Additional condition** · Two distinct whole terms admit a fourth power and a square. The actual whole power on the squared term requires its integer square root to be a proper power.
- **Input** · Two fourth powers are impossible in any placement. A fourth power and a second square cannot both be summands. [part-02.md](../../research/catalogue/part-02.md#a-fourth-power-and-a-square-on-distinct-terms)

**Conclusion under these assumptions**

At every height the two odd terms must be a⁴,b^(2m), and the even summand must be an actual cube |2uv|³ with no other reduced label. Occurrence is equivalent to a²=v³+2u³ and b^m=|v³−2u³| for integers a,b&gt;1, coprime v,2u and |u|,|v|&gt;1. One may take any prime exponent m on the second root, and each is ≥11. Necessarily 3|uv, and either u is odd or 4|u and m≡2 mod 3. The fourth power has neither an eighth- nor a twelfth-power presentation. The sign of uv determines the height.

**Argument**

Keep the signed coprime factors for an odd target and the signed coprime halves for an even target. Apply Bennett–Skinner at square coefficients two, one and three, including the seven-line correction, and Bruin's fifth-power exceptions. In the odd cube use both complementary products to force a primitive (2,3,m) target divisible by six. In the even cube use the converse identity, modulo nine, Freitas–Naskręcki–Stoll's tables and CM exclusion, a rank-zero group and factorization in the norm-Euclidean ring of discriminant −8.

**Why it mattered in the search**

Excludes an even fourth power or an even second square, every third term admitting a reduced label at least five, every odd cubed third term, and all second square roots of exponent divisible by 2,3,5 or 7. These exclusions apply to an isolated counterexample as well as to one of least height.

**What this argument left unresolved**

No impossibility of simultaneous nonunit powers in the two complementary cubic forms has been shown. At minimum height a power of exponent at least three on 2|u|³ would give a strict primitive descent. The control 383⁴+25800³=4146689² realizes both nonunit halves, while 761 divides the second root just once. It satisfies only two of the three required whole powers.

**Sources cited in the record** · [S293](../sources/s226.md#s293) [S609](../sources/s601.md#s609) [S703](../sources/s676.md#s703) [S789](../sources/s751.md#s789)

[Read the note](../../proofs/FourthPowerAndSquare.md) · [Lean (supporting steps)](../../lean/FourthPowerAndSquare.lean) · [Computation (supporting steps)](../../scripts/verify_fourth_power_and_square.py) · [Source record (JSON)](../records/even-cubic-reduction-for-a-fourth-power-and-a-square.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md) — All-height reduction, reconstruction for both signs, exceptional points, primitive hypotheses, full dyadic correction, and restrictions on the remaining square and higher-power equations.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/BS.pdf#page=2>) — Theorem 1.1 with C=2 or 3 and Theorem 1.2 with C=1, α=n−2. Corollary 2.2 gives nonintegral j in every nonunit use at characteristic seven.
- **Reference** · [doi.org](<https://doi.org/10.1112/S0010437X04000983>) — Bennett–Vatsal–Yazdani's correction after Lemma 3.1 concerning rational points on X₀(14). The two noncuspidal points have CM.
- **Reference** · [cecm.sfu.ca](<https://www.cecm.sfu.ca/~nbruin/bruin_crelle.pdf#page=2>) — Bruin's complete signed lists in Theorems 1.2 and 1.3 control the fifth-power target and the possible eighth power.
- **Reference** · [mathe2.uni-bayreuth.de](<https://www.mathe2.uni-bayreuth.de/stoll/papers/genfermat-final.pdf#page=9>) — Freitas–Naskręcki–Stoll, Corollary 3.2 and Tables 1–3, on the actual primitive tuple (a²,−C,b²). Lemmas 6.1 and 8.2 exclude the forced CM reference for m≡1 mod 3 when 8|C. These uses are unconditional.
- **Lean · support** · [FourthPowerAndSquare.lean](../../lean/FourthPowerAndSquare.lean) `Beal.FourthPowerAndSquare.odd_cubic_factors` — The full file checks the signed half product, both cubic coordinate identities, and the exact even-cube converse over the integers. The global exclusions use the written proof.
- **Computation · support** · [verify_fourth_power_and_square.py](../../scripts/verify_fourth_power_and_square.py) — Replays the residue restrictions, exponent tests on the published points, the control with two nonunit halves, its exact depth at 761 and the missing power on the even half.
  - All primitive residue pairs at three modulo 9 and odd-square placements modulo 8, the cited exceptional absolute coordinates, and the exact controls (u,v)=(-1,3),(-100,129).
- **Computation · support** · [verify_fourth_power_square_branch.py](../../scripts/verify_fourth_power_square_branch.py) — Certifies the actual cubic descent field, rank bounds &#91;0,0&#93;, torsion order three and the order of (0,2), excluding |v|=1.
  - The existing PARI 2.15.4 curve check, applied here to y²=x³+4.

Recorded checks from the repository root

```sh
lean lean/FourthPowerAndSquare.lean
python3 -B scripts/verify_fourth_power_and_square.py
PYTHONPATH=scripts uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from verify_fourth_power_square_branch import check_curves; check_curves()'
```

</details>

**Uses**

- [Can the two summands of a primitive Beal equality be a fourth power and a square?](squares.md#a-fourth-power-and-a-square-as-summands)
- [Can two whole terms of a primitive three-power equality be fourth powers at any height?](support.md#at-most-one-whole-fourth-power)

**Extends**

- [Can a fourth power and a square occur on different terms of a primitive Beal equality?](support.md#a-fourth-power-and-a-square-on-different-terms)

**See also**

- [Can a fourth power occur on the square branch at any height?](squares.md#fourth-power-on-the-square-branch-at-any-height)

<a name="uniform-exponent-bound-for-the-complementary-cubic-power"></a>

### Is there an effective upper bound on the prime exponent of the complementary cubic power?

- **Setting** · Consider positive primitive three-power equalities with all exponents independently at least three, arbitrary height and unrestricted prime supports.
- **Additional condition** · One whole term is a fourth power and a distinct term is square.
- **Input** · Occurrences correspond to integers a,b,|u|,|v|&gt;1 with gcd(2u,v)=1, a²=v³+2u³ and b^m=|v³−2u³|. Every prime exponent m on the second root is at least 11. Exactly one of u,v is divisible by three. Either u is odd, or 4 divides u and m is 2 modulo 3. The sign of uv determines which odd term is largest. [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md#the-even-cube-and-the-two-remaining-heights)

**Unproved target**

There is an unconditionally computable absolute integer M such that every prime m in every solution of the stated simultaneous equations satisfies m≤M. The bound must be independent of the inputs, their prime divisors and the height.

**Route considered**

Parametrize the two unit square classes in Q(∛2) with exact contents. Test the opposite norm at the same parameters, the Bennett–Dahmen Klein-form conditions, the support dependence after dehomogenization, and the CM comparison on both factors when 4 divides u.

**Why it mattered in the search**

This would leave only finitely many fixed signatures (4,2m,3) in the whole fourth-power and second-square case and hence only finitely many primitive equalities by Darmon–Granville. The remaining equalities would still require exclusion, and other Beal configurations lie outside this implication.

**What this argument left unresolved**

For odd u one must bound prime exponents in J(r,s)=±g⁶b^m at coprime moving parameters. For 4|u the two coprime nonunit sextics must simultaneously be mth powers and obey the prime-by-prime CM conditions. Here m can divide rs, and the computable trace-zero condition for m∤rs gives no cutoff. Univariate exponent bounds still depend on the denominator primes.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-02.md#bounding-the-exponent-on-the-complementary-cubic-power) · [Related note](../../proofs/FourthPowerAndSquare.md) · [Source record (JSON)](../records/uniform-exponent-bound-for-the-complementary-cubic-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md) — The exact reduction and converse isolate the only unbounded prime label. They give the lower bound 11 and restrictions at two and three.
- **Written argument · support** · [FourthPowerAndSquare.md](../../proofs/FourthPowerAndSquare.md#the-even-cube-and-the-two-remaining-heights) — The primitive control u=−100,v=129 has a=383 and complementary value 4146689 of valuation one at 761. It exhibits the need for the separate power condition.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Theorem 2 gives finiteness of proper solutions for fixed signed coefficients and fixed exponents with reciprocal sum below one.
- **Written argument · support** · [ComplementaryCubicPowers.md](../../proofs/ComplementaryCubicPowers.md) — Both primitive families, the exact sextic powers or irreducible degree-twelve equation, the uniform CM exclusion and trace-zero alternative. The final section explains the dependence on moving parameter primes and constructs primitive squares passing the two product congruences for unbounded m while failing the opposite global power.

</details>

**Uses**

- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)

**Extends**

- [Can a fourth power and a square occur on different terms of a primitive Beal equality?](support.md#a-fourth-power-and-a-square-on-different-terms)

**See also**

- [Which primitive binary forms give the complementary value after imposing the square?](cubes.md#primitive-binary-forms-for-the-complementary-cubic-power)
- [Which prime exponents does the forced CM comparison exclude on the two complementary sextics?](cubes.md#cm-restriction-on-the-complementary-sextic-powers)

<a name="dyadic-depth-from-both-odd-targets"></a>

### Can the two odd terms bound the power of 2 in the even term?

- **Setting** · Take a least-height primitive equality of three nonunit powers with independently reduced exponents, including every sign placement when the even term is singled out. Write the absolute even term as E=a u³ and each absolute odd term as Oᵢ=bᵢ vᵢ³=sᵢ zᵢ² with positive cube-free a,b₁,b₂ and squarefree s₁,s₂. These positive coefficients and the sign placement are supplied by the equality.
- **Setting** · Isolate each odd term in turn with positive sign, absorbing the other signs in the cube roots. For target i and other index j, each αᵢ=a uᵢ+θⱼvⱼᵢ in Q&#91;θⱼ&#93;/(θⱼ³−a²bⱼ) has norm a²sᵢzᵢ². The algebra may split. The same three absolute term values and their original labels must work in both orientations.
- **Input** · When 4u³+b²v³=w⁴ with odd squarefree b prime to 3, and u even, exclusion of the local square class among the global classes at 2 can force the even-term exponent to be five. This establishes the restricted precedent. [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#a-dyadic-criterion-with-varying-cubic-coefficients)

**Statement refuted**

For each coefficient tuple (a,b₁,b₂,s₁,s₂) and sign placement, is there a computable bound, independent of the labels, for v₂(E) on all nonzero primitive 2-adic triples that meet both global square-class tests on the same triple and carry their proposed reduced powers locally? Each global list uses the rational norm square class sᵢ and the possible prime-ideal valuation parities from the corresponding primitive norm factorization, with even valuations outside 6abⱼsᵢ.

**How the test fails**

Compute the global ideal parities with the squarefree multiplier retained and compare both local factors to the rational classes of their targets at depth greater than six. Use a single primitive integer seed for the pair of global classes and a simultaneous lift on fixed dyadic data. Keep the original unit roots and test the coefficient primes.

**Why it mattered in the search**

Every candidate supplies these two tests. A bound would constrain the even exponent, which divides v₂(E), at the coefficient tuple of that candidate. The coefficients can grow. Arbitrarily high depths at one fixed tuple, with both tests passing, would show that these data alone cannot give such a bound. Local controls do not establish a primitive Beal equality.

**What this argument left unresolved**

These two square-class tests cannot give a finite bound at every fixed coefficient tuple, even with three distinct odd prime labels. The absolute even term in the controls has an odd prime of valuation one. A genuine equality must also recover its even root and all five exact coefficients globally. The fixed-coefficient (3,6,6) finiteness theorem gives no effective height here.

**Possible sources in related files** · [S017](../sources/s001.md#s017) [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S157](../sources/s151.md#s157) [S325](../sources/s301.md#s325) [S455](../sources/s451.md#s455) [S477](../sources/s451.md#s477) [S530](../sources/s526.md#s530) [S539](../sources/s526.md#s539) [S566](../sources/s526.md#s566) [S584](../sources/s526.md#s584) [S585](../sources/s526.md#s585) [S587](../sources/s526.md#s587) [S613](../sources/s601.md#s613) [S681](../sources/s676.md#s681) [S686](../sources/s676.md#s686) [S689](../sources/s676.md#s689) [S694](../sources/s676.md#s694) [S721](../sources/s676.md#s721) [S764](../sources/s751.md#s764) [S769](../sources/s751.md#s769) [S788](../sources/s751.md#s788) [S789](../sources/s751.md#s789) [S825](../sources/s751.md#s825) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-06.md#the-two-odd-targets-and-the-multiplicity-at-2) · [Related note](../../proofs/FourthPowerCovers.md) · [Computation (supporting steps)](../../scripts/verify_odd_target_depth.gp) · [Source record (JSON)](../records/dyadic-depth-from-both-odd-targets.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#the-cubic-square-classes) — Gives the cubic norm identity and the square-norm ideal-parity argument for a genuine fourth-power target. The additional prime ideals from the general squarefree target still need to be handled.
- **Written argument · support** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#a-dyadic-criterion-with-varying-cubic-coefficients) — Identifies the local square class corresponding to deeper even-term multiplicity on the special fourth-power family. Only b=7 is certified there to satisfy the global class-avoidance criterion.
- **Written argument · support** · [AdaptedFrey.md](../../proofs/AdaptedFrey.md#fixed-support-for-the-cube-free-and-squarefree-parts) — A separate finiteness theorem uses cube-free and squarefree remainders of odd terms with fixed distinct odd-term exponents at least seven. It gives no effective bound from this joint square-class test with varying exponents.
- **Counterexample · claim** · [OddTargetDepth.md](../../proofs/OddTargetDepth.md#a-simultaneous-control-with-three-odd-labels) — Both classes come from the same positive primitive integer seed which has all five coefficients globally. The unbounded controls keep both odd powers genuine over Z, the even power at 2, and the designated even coefficient at 2. Their even term fails to be a global power at q.
  - For q=378569 use (a,b₁,b₂,s₁,s₂)=(2q,169,25,13,5) and E+O₁=O₂. The classes from 13⁵ and 5¹¹ pass together at d=7+21j for every j≥0 with labels (7,5,11).
- **Written argument · claim** · [OddTargetDepth.md](../../proofs/OddTargetDepth.md#the-local-criterion) — All sign placements, cube-free and squarefree coefficients, split and field factors, and all original reduced labels. Gives an exact residue and valuation criterion for each d≥7 on the same primitive 2-adic triple.
- **Computation · support** · [verify_odd_target_depth.gp](../../scripts/verify_odd_target_depth.gp) — Certifies primality, both norms, all possible supporting ideals and their valuations, and both local comparisons to the same lifted triple. The written CRT and Hensel argument covers the unbounded depths.
  - PARI 2.15.4. The one seed 2⁷·378569+13⁵=5¹¹, its two actual cubic fields, and one simultaneous integer lift at depth 28.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_odd_target_depth.gp")'
```

</details>

**Extends**

- [Which local square class detects deeper dyadic multiplicity in a fourth power with coefficients 4 and b²?](squares.md#dyadic-square-class-for-a-variable-cubic-coefficient)

**See also**

- [Can the cube-free and square-free remainders of the odd terms stay supported on a fixed set?](modular.md#finiteness-with-fixed-primes-in-the-cube-free-and-squarefree-parts)
- [Is the normalized cubic factor itself a p-th power?](cubes.md#norm-one-class-of-the-designated-power)

<a name="dyadic-square-class-for-a-variable-cubic-coefficient"></a>

### Which local square class detects deeper dyadic multiplicity in a fourth power with coefficients 4 and b²?

- **Setting** · Let b&gt;1 be odd and squarefree, prime to 3. Take a primitive signed 4u³+b²v³=w⁴ with uv nonzero and w&gt;1. If 4|u|³ is a genuine nonunit power of exponent at least three, then 2|u and v,w are odd.
- **Additional condition** · For the global coefficient criterion take 3|w and suppose the finitely computed positive square-norm classes with the compulsory ideal parities all localize to nonsquares at 2. Odd class number is needed only for the two-representative version.

**Conclusion under these assumptions**

For even u, the class of 4u+t²v in Q₂(t), t³=4b, is square exactly when v₂(u)≥2. Under the global coefficient criterion the only reduced label on 4|u|³ is five.

**Argument**

Factor off the dyadic square t²v and compare the valuation of the remaining unit minus one with twice the ramification index. Localize the global ideal-parity list in the same cubic field.

**Why it mattered in the search**

Specifies the coefficient-dependent arithmetic needed to transfer the forced depth from (4,49). It does not assume rank one, a fixed third cube class or a common companion label.

**What this argument left unresolved**

Infinitely many prime b≡7 mod 9 with odd class number and the stated unit-coset avoidance would give an infinite family of forced labels. This infinitude and an exclusion of all remaining power labels are unproved.

**Possible sources in related files** · [S017](../sources/s001.md#s017) [S325](../sources/s301.md#s325) [S584](../sources/s526.md#s584) [S585](../sources/s526.md#s585) [S587](../sources/s526.md#s587) [S613](../sources/s601.md#s613) [S681](../sources/s676.md#s681) [S721](../sources/s676.md#s721) [S769](../sources/s751.md#s769) [S788](../sources/s751.md#s788)

[Catalogue entry](../../research/catalogue/part-06.md#the-remaining-label-and-the-rank-at-588) · [Related note](../../proofs/FourthPowerCovers.md) · [Computation (supporting steps)](../../scripts/verify_genus_two_rank_588.gp) · [Source record (JSON)](../records/dyadic-square-class-for-a-variable-cubic-coefficient.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#a-dyadic-criterion-with-varying-cubic-coefficients) — Proves the dyadic equivalence uniformly, the conditional coefficient test, and its two-representative formulation for odd class number.
- **Computation · support** · [verify_genus_two_rank_588.gp](../../scripts/verify_genus_two_rank_588.gp) — Confirms the two previously certified global classes 8+t² and t²+2t−12 are both nonsquares there.
  - The cubic field t³=28 at its unique dyadic prime.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_genus_two_rank_588.gp")'
```

</details>

**Extends**

- [Which companion label can occur on the even term of the 588 partition?](squares.md#forced-fifth-power-on-the-588-partition)

**See also**

- [Can the rank of the genus-two Jacobian decide the remaining partition at 588?](squares.md#rank-and-eligible-points-on-the-588-genus-two-curve)

<a name="explicit-genus-two-covers-for-two-cubic-coefficients"></a>

### How are the genus-two covers and their primitive scales computed?

- **Setting** · A positive primitive equality in three nonunit powers has independently reduced labels 4 or odd primes. The cube-free parts of two different terms are coprime.
- **Additional condition** · Choose a term actually equal to w⁴ with w&gt;1, and fix the two coprime positive cube-free companion coefficients a,b. This gives signed nonzero cube coordinates u,v with au³+bv³=w⁴ and gcd(au,bv)=1. The construction also enumerates candidates before imposing nonunit and original companion-power tests.
- **Input** · The spherical signature (2,3,3) has finite polynomial parametrizations at fixed coefficients. For unit coefficients there are classical explicit sextics and quartics. [webspace.science.uu.nl](<https://webspace.science.uu.nl/~beuke106/Fermatlectures.pdf#page=2>)

**Conclusion under these assumptions**

For every such a,b, an effective finite list of binary sextic double covers over Q and stated integer filters is equivalent to the full signed primitive equation. In the cubic étale algebra with θ³=a²b, the factor au+θv has even ideal valuations everywhere except the two odd valuations over 3 when 3∤ab and 3|w. Each admissible square class δ gives a rational conic and, if soluble, binary quartics U,V and a squarefree binary sextic S with aU³+bV³=S². Both signs of W²=±dS, with d² dividing Res(U,V), suffice. At primitive parameters test gcd(U,V)=d² and reconstruct (u,v,w)=(U/d²,V/d²,|W|/d²), imposing all original labels prime by prime.

**Argument**

Compute ideal parity by local norm factorization, including the ramified coefficient primes and the split completion at 3. Use the class group and units modulo squares to enumerate the square classes. The missing θ² coefficient is a smooth ternary conic, and the norm of a parametrizing vector has six simple geometric zeros. The homogeneous resultant bounds the precise common square scale of the two primitive coordinates.

**Why it mattered in the search**

This converts any fourth-power branch, in any position and at any height or index, to specified rational-point computations with no unproved coefficient rescaling. Independent original labels and all multiplicities are retained in the inverse tests.

**What this argument left unresolved**

The list is effective in the two chosen coefficients. Determining its rational points with the integer power filters is separate. The primitive equation need not supply a fourth power, and the pair a,b can vary.

**Sources cited in the record** · [S681](../sources/s676.md#s681) [S788](../sources/s751.md#s788)

[Catalogue entry](../../research/catalogue/part-06.md#genus-two-curves-for-a-forced-fourth-power) · [Related note](../../proofs/FourthPowerCovers.md) · [Computation (supporting steps)](../../scripts/fourth_power_covers.py) · [Source record (JSON)](../records/explicit-genus-two-covers-for-two-cubic-coefficients.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md) — Proves the parity alternatives, twist enumeration, conic parametrization, genus, reconstruction and equivalence for arbitrary a,b, including the split étale algebra at (1,1), both signs and every prime in the scale.
- **Computation · support** · [fourth_power_covers.py](../../scripts/fourth_power_covers.py) — Computes certified field data, soluble conics, integral U,V,S and the resultant encoding all scales. The two concrete replays each returned three soluble conic parametrizations before the primitivity and target filters. The written argument proves completeness.
  - An arbitrary coprime positive cube-free pair supplied as arguments. Replayed on the diagnostic pair (4,49) and the classical split algebra at (1,1).
- **Reference** · [mathe2.uni-bayreuth.de](<https://www.mathe2.uni-bayreuth.de/stoll/papers/2_3_15-2014-04-17.pdf#page=2>) — Siksek–Stoll, Theorem 2.1, give the classical primitive parametrizations up to exchange of the cubes for unit coefficients. This theorem is a comparison for the spherical step.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 --with sympy==1.14.0 python -B scripts/fourth_power_covers.py 4 49
```

</details>

**Extends**

- [Can a forced fourth power be tested on an explicit list of genus-two curves?](cubes.md#genus-two-covers-for-a-forced-fourth-power)

**See also**

- [Do the cube-free parts of two terms suffice for finiteness?](cubes.md#finiteness-at-two-fixed-cube-free-parts)

<a name="forced-fifth-power-on-the-588-partition"></a>

### Which companion label can occur on the even term of the 588 partition?

- **Setting** · Consider signed nonzero 4u³+49v³=w⁴ with w&gt;1, 3|w, gcd(4u,49v)=1 and 4|u|³ a genuine nonunit reduced power. No companion label, index or bound on supports is prescribed.
- **Additional condition** · For the final curve test take the labelled partition (4,49,3) of 588 with 49|v|³ also a genuine nonunit power. The cube class and fixed 3-adic depth then give w=3h³ with positive h and 3∤h. The dyadic label exclusion itself only uses the broader setting.
- **Input** · For this partition every rational representative has valuation four on the term carrying 3, and hence every actual Beal equality there supplies a fourth-power target. [CubePartitionDepths.md](../../proofs/CubePartitionDepths.md#a-partition-with-positive-depth-at-3)

**Conclusion under these assumptions**

At every height in the setting v₂(u)=1, forcing label 5 and u=2z⁵ for signed odd z. Under the additional partition hypotheses only δ₀=8+t², d=567 and the positive sign survive for the specified parametrization in Q(t), t³=28. The problem on the whole partition is equivalent to the displayed curve Y²=N(A,B) with |Y|=h³, L(A,B)=z⁵, the independent nonunit power 49|M(A,B)|³, and the stated integral coprimality tests.

**Argument**

Compare the factor with that of 32+49=81. The ratio has square ideal, the class group has odd order and the unit gives precisely two square classes. On their parametrizing conics one twist always makes the primitive v even. A genuine power on the surviving twist forces odd first parameter and depth one for u. The 3- and 7-adic quartic contents, the sextic at 2 and v₃(w)=1 fix the scale, sign and final change of variables.

**Why it mattered in the search**

This excludes an entire twist and every label other than 5 on the even companion. The label exclusion extends to the same pair with any cube-free part of the fourth-power target when its root is divisible by 3. A decision about the last curve would settle the labelled partition at 588 across all original exponents.

**What this argument left unresolved**

Decide whether Y²=N has an eligible rational point. The known point (A,B)=(1,0) has 49|v|³=49 and fails. At 7 the independent local point passes even with labels (5,5,4). Neither implies a global decision, and other partitions at this n and all other coefficient pairs need their own arithmetic.

**Possible sources in related files** · [S017](../sources/s001.md#s017) [S325](../sources/s301.md#s325) [S583](../sources/s526.md#s583) [S584](../sources/s526.md#s584) [S585](../sources/s526.md#s585) [S587](../sources/s526.md#s587) [S613](../sources/s601.md#s613) [S681](../sources/s676.md#s681) [S721](../sources/s676.md#s721) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S788](../sources/s751.md#s788)

[Catalogue entry](../../research/catalogue/part-06.md#genus-two-curves-for-a-forced-fourth-power) · [Related note](../../proofs/FourthPowerCovers.md) · [Computation (supporting steps)](../../scripts/verify_fourth_power_covers.py) · [Source record (JSON)](../records/forced-fifth-power-on-the-588-partition.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#the-two-twists-at-588) — Classifies both square classes and their conics, proves the dyadic label exclusion independently of the fourth-power target's cube-free part, and derives the only allowable primitive scale and sign.
- **Written argument · claim** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#the-surviving-rational-point-problem) — The explicit integral substitution and its inverse recover all heights and sign placements with the forced fourth power and fifth power and the remaining unrestricted-label test.
- **Computation · support** · [verify_fourth_power_covers.py](../../scripts/verify_fourth_power_covers.py) — PARI 2.15.4 certifies the class group C3, unit and decomposition. Exact arithmetic verifies completeness of matching the general square classes, the conic matrices, primitive normalization, sextic, seed recovery and the finite-place conclusions. No height search or certified rational-point list is used.
  - The field Q(cuberoot(28)), the two fixed conics and all primitive parameter residues modulo 32, with symbolic identities for 3 and 7. The seed and one separate 7-adic test are included.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 --with sympy==1.14.0 python -B scripts/verify_fourth_power_covers.py
```

</details>

**Uses**

- [How are the genus-two covers and their primitive scales computed?](squares.md#explicit-genus-two-covers-for-two-cubic-coefficients)
- [Which depths at 3 occur across all rational representatives of one labelled partition?](cubes.md#three-adic-depths-in-a-rational-cube-partition)

**Extends**

- [Can a forced fourth power be tested on an explicit list of genus-two curves?](cubes.md#genus-two-covers-for-a-forced-fourth-power)

<a name="rank-and-eligible-points-on-the-588-genus-two-curve"></a>

### Can the rank of the genus-two Jacobian decide the remaining partition at 588?

- **Setting** · All positive primitive Beal equalities have independently reduced labels 4 or odd primes and nonunit bases.
- **Additional condition** · Fix the labelled cube partition (4,49,3) at n=588 and allow all sign placements. C is the particular smooth genus-two curve Y²=N(A,B) in the cited proof, with the integral reconstruction, primitivity and power filters stated there. Its Jacobian J is a two-dimensional abelian variety over Q.
- **Input** · The target on this partition has a forced fourth-power label; its root is 3h³ with 3∤h. The first companion has forced label 5, and the other must have a prime label at least seven. [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#the-remaining-exponent)
- **Input** · J(Q) has trivial torsion; the difference of the two rational points at infinity is nontorsion, so the rank is at least one. [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#a-rank-lower-bound-on-the-remaining-curve)

**Statement refuted**

Does a certified 2-descent bound rank J(Q) above by one, and if so, can Chabauty and the Mordell–Weil sieve decide whether C(Q) contains a point satisfying every original power and primitivity condition?

**How the test fails**

Compute the local images of the even-degree descent at 2 and 3, bound the global image using the certified root field, and realize its nonidentity class by a rational quadratic divisor. Test the zero class separately against the original power conditions at every bad prime.

**Why it mattered in the search**

Ruling out all eligible rational points would exclude this entire partition at all heights. An eligible point, with all signs, nonunit values, powers and primitivity independently verified, would instead provide a Beal counterexample. The genus-two construction applies to other fourth-power branches. A rank or point calculation for this curve alone has no implication for their Jacobians or for an equality with no fourth power.

**What this argument left unresolved**

The rank-one premise is false. Rank two equals the genus. No eligible rational point has been exhibited or ruled out, and the two known infinities fail the power test at 49. The elliptic rank-one input remains valid. A full point determination or a global exclusion with the reconstruction and all three powers would reopen this fixed-curve branch.

**Sources cited in the record** · [S017](../sources/s001.md#s017)

[Catalogue entry](../../research/catalogue/part-06.md#the-remaining-label-and-the-rank-at-588) · [Related note](../../proofs/FourthPowerCovers.md) · [Computation (supporting steps)](../../proofs/FourthPowerCovers.md#a-rank-lower-bound-on-the-remaining-curve) · [Source record (JSON)](../records/rank-and-eligible-points-on-the-588-genus-two-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#the-surviving-rational-point-problem) — Provides the single nonsingular sextic, the inverse tests, and the rational parameter that yields 32+49=81 and fails at 49.
- **Written argument · support** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#a-rank-lower-bound-on-the-remaining-curve) — Good reduction kills rational torsion. The two rational infinities give one independent nontorsion divisor class.
- **Computation · support** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#a-rank-lower-bound-on-the-remaining-curve) — The Jacobian orders are 26, 178 and 183. The corresponding pairs of curve point counts are (6,26), (16,122), and (14,196). These reduction computations give no rank upper bound.
  - The stated binary sextic over F&#95;q and F&#95;q² at the three good primes q=5,11,13, using PARI 2.15.4 and independent field enumeration.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/0906.1934>) — Bruin and Stoll give the requirements and tools for combining a Mordell–Weil sieve with local information and Chabauty. Applicability and completion must be demonstrated on this Jacobian.
- **Written argument · claim** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#exact-rank-of-the-genus-two-jacobian) — Refutes the proposed rank-at-most-one premise by proving rank exactly two. The bad-prime controls satisfy the original conditions locally for each remaining prime label. The point-existence question remains open.
- **Computation · support** · [verify_genus_two_rank_588.gp](../../scripts/verify_genus_two_rank_588.gp) — Certifies the class group, tests local generators and gives 64 square norms, 32 locally compatible products before the 16 rational scalars, and one realized nonidentity projective class. Checks the good-prime torsion orders, the seed and the Hensel identities at 7.
  - PARI 2.15.4. The exact sextic N(x,1), all 512 valuation and unit products in its certified root field, all rational square-class multipliers at 2 and 3, and the displayed degree-two divisor.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; print(pari("f=x^6+26*x^5+935*x^4+15420*x^3+25615*x^2-443510*x-3797527; apply(p->subst(hyperellcharpoly(Mod(1,p)*f),x,1),[5,11,13])"))'
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_genus_two_rank_588.gp")'
```

</details>

**Uses**

- [Which companion label can occur on the even term of the 588 partition?](squares.md#forced-fifth-power-on-the-588-partition)
- [Which reduced exponents can still occur on the term carrying 7?](squares.md#remaining-prime-label-with-cubic-coefficients-4-and-49)

**Extends**

- [Can a forced fourth power be tested on an explicit list of genus-two curves?](cubes.md#genus-two-covers-for-a-forced-fourth-power)

<a name="rank-two-on-the-588-genus-two-curve"></a>

### What is the exact rational rank of the Jacobian of the surviving sextic at 588?

- **Setting** · C is the smooth projective model of Y²=N(A,B) over Q for exactly the sextic in the reconstruction at (4,49,3). The rank statement needs no Beal solution.
- **Additional condition** · Its application requires this labelled partition, the absolute cube condition on Y, signed fifth power L, both reconstructed coprimalities and a nonunit prime power of label at least seven on 49|M|³.

**Conclusion under these assumptions**

The Jacobian has rank two over Q. The difference of the infinities and the trace of the displayed quadratic point, based at twice one infinity, generate a subgroup of odd index.

**Argument**

Use the finite global norm-square group and the actual local images of the descent map. Use the absence of a quadratic subfield to account for the kernel. Construct an explicit second divisor on the reduced model and check its nonzero local descent class.

**Why it mattered in the search**

The rank-one Chabauty test cannot decide whether the partition occurs. The separate elliptic curve selecting the fourth power has rank one.

**What this argument left unresolved**

The exact odd index and the eligible rational points are undetermined. Separate local points on the zero 2-Kummer class exist at 2,3,7 for every prime label at least seven. No higher-rank Chabauty or global sieve exclusion is asserted.

**Sources cited in the record** · [S721](../sources/s676.md#s721)

[Catalogue entry](../../research/catalogue/part-06.md#the-remaining-label-and-the-rank-at-588) · [Related note](../../proofs/FourthPowerCovers.md) · [Computation (supporting steps)](../../scripts/verify_genus_two_rank_588.gp) · [Source record (JSON)](../records/rank-two-on-the-588-genus-two-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#exact-rank-of-the-genus-two-jacobian) — Proves the exact rank and the odd index by bounding and realizing the projective descent image and identifying the nontrivial kernel class.
- **Computation · support** · [verify_genus_two_rank_588.gp](../../scripts/verify_genus_two_rank_588.gp) — Certifies the class group, tests local generators and gives 64 square norms, 32 locally compatible products before the 16 rational scalars, and one realized nonidentity projective class. Checks the good-prime torsion orders, the seed and the Hensel identities at 7.
  - PARI 2.15.4. The exact sextic N(x,1), all 512 valuation and unit products in its certified root field, all rational square-class multipliers at 2 and 3, and the displayed degree-two divisor.
- **Reference** · [impan.pl](<https://www.impan.pl/shop/publication/transaction/download/product/83397#page=13>) — Stoll, §5, Lemmas 5.1 and 5.6 and Proposition 5.10 for the even-genus descent map, global and local kernels, local two-torsion and good-prime valuations.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_genus_two_rank_588.gp")'
```

</details>

**Extends**

- [Can the rank of the genus-two Jacobian decide the remaining partition at 588?](squares.md#rank-and-eligible-points-on-the-588-genus-two-curve)

<a name="remaining-prime-label-with-cubic-coefficients-4-and-49"></a>

### Which reduced exponents can still occur on the term carrying 7?

- **Setting** · Consider a primitive positive equality of three nonunit powers, with independently reduced labels 4 or odd primes. Signed odd powers allow either placement of the term selected as a fourth power.
- **Additional condition** · Assume the signed equality is 4u³+49v³=w⁴, gcd(4u,49v)=1, w&gt;1 and 3|w. Both companions are actual powers in absolute value. No choice of cube-free part of w⁴, rank or height is required.
- **Input** · The term carrying 2 then has valuation five at 2 and is a fifth power. The remaining companion is 49|v|³. [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#the-two-twists-at-588)

**Conclusion under these assumptions**

Under these hypotheses every reduced label on 49|v|³ is a prime at least seven, in every sign placement.

**Argument**

The multiplicity at 7 excludes a cube. A second fifth power would give two signed fifth powers summing to a square. A second fourth power would make the two odd terms fourth powers. Their sum has 2-adic valuation one, and their coprime positive difference cannot be a perfect power.

**Why it mattered in the search**

The independent labels 3, 4 and 5 are excluded from the remaining term at every height. On the partition (4,49,3) the only remaining signatures have a fifth power, a fourth power, and a prime exponent at least seven. The same label restriction holds for 3|w with its cube-free part unrestricted.

**What this argument left unresolved**

Candidates with prime exponent at least seven still require exclusion. The hypothesis on the two coefficients and on the fourth power does not reach arbitrary Beal equalities.

**Sources cited in the record** · [S325](../sources/s301.md#s325) [S613](../sources/s601.md#s613)

[Catalogue entry](../../research/catalogue/part-06.md#the-remaining-label-and-the-rank-at-588) · [Related note](../../proofs/FourthPowerCovers.md) · [Source record (JSON)](../records/remaining-prime-label-with-cubic-coefficients-4-and-49.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FourthPowerCovers.md](../../proofs/FourthPowerCovers.md#the-remaining-exponent) — Applies the forced fifth power and the two signed-power exclusions with their precise sign and primitivity conditions.
- **Reference** · [doi.org](<https://doi.org/10.4064/aa-86-3-193-205>) — Poonen, Theorem 1, excludes nontrivial primitive signed fifth powers summing to a square.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/Bennett-BullAusMS-2021.pdf#page=1>) — The introduction states the exclusion of nontrivial perfect powers among positive differences of coprime fourth powers.

</details>

**Uses**

- [Which companion label can occur on the even term of the 588 partition?](squares.md#forced-fifth-power-on-the-588-partition)

**See also**

- [How are the genus-two covers and their primitive scales computed?](squares.md#explicit-genus-two-covers-for-two-cubic-coefficients)

<a name="genus-two-reduction-for-a-square-branch-fourth-power"></a>

### Which primitive equality can carry a whole fourth power when the multiplicities above three are even?

- **Setting** · Consider every positive primitive X+Y=H in three nonunit powers with independently varying reduced labels, each 4 or an odd prime, and arbitrary prime support and height.
- **Additional condition** · Assume every prime divisor of XYH above three has even multiplicity and at least one whole term is a fourth power. A fourth-power presentation may be chosen wherever a term admits one.
- **Input** · In this branch the multiplicity gcd is two and a fourth power precludes all three terms being squares. In a²+B^e=c², B=dv², d∈{2,3,6}, the fourth power must occur on an odd term and e∈{3,5}. [SquareProductDescent.md](../../proofs/SquareProductDescent.md#which-labels-remain)

**Conclusion under these assumptions**

At every height these triples are exactly z⁴+&#91;6(mn)²&#93;³=C^(2s), up to summand exchange, where z²=27n⁶−2m⁶ and Cˢ=27n⁶+2m⁶, C,z&gt;1, s prime ≥11, m,n positive odd and gcd(m,3n)=1. Every rational point on y²=27−2x⁶ already gives all these coordinate and primitivity conditions except the power Cˢ. Its z is neither square nor cube. No eighth or twelfth power can occur in this branch.

**Argument**

Use Bruin for both fifth-power signs. At the cubic exponent split B=2uv with exact squarefree parts, force the signs at three and use the rank-zero Mordell groups at constants 4 and 16. Reconstruct positive primitive values, apply the published (3,4,5) and (3,4,7) lists and Bruin’s eighth-power list, and identify the two elliptic quotient ranks of the only surviving genus-two curve.

**Why it mattered in the search**

Eliminates every fourth-power placement on the even term or height, every e=5 placement, and all square classes except d=6 at e=3. On the remaining placement the odd fourth-power base cannot itself be a square or cube. A result on one companion value at all rational points would settle the standing G=2 fourth-power question.

**What this argument left unresolved**

The linked complete rational-point list settles the residual companion condition. Every point gives companion 29, so there is no whole fourth power on the gcd-two branch. The gcd-one branch and gcd two without a whole fourth power remain.

**Sources cited in the record** · [S200](../sources/s151.md#s200) [S703](../sources/s676.md#s703)

[Read the note](../../proofs/FourthPowerSquareBranch.md) · [Lean (supporting steps)](../../lean/FourthPowerSquareBranch.lean) · [Computation (supporting steps)](../../scripts/verify_fourth_power_square_branch.py) · [Source record (JSON)](../records/genus-two-reduction-for-a-square-branch-fourth-power.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [FourthPowerSquareBranch.md](../../proofs/FourthPowerSquareBranch.md) — Complete proof of the signed exclusions, the equivalence for all rational points, primitivity, and the eighth- and twelfth-power consequence. The rank-two obstruction and the comparison with the scope of the published point list are separate from the equivalence.
- **Lean · support** · [FourthPowerSquareBranch.lean](../../lean/FourthPowerSquareBranch.lean) `Beal.FourthPowerSquareBranch.mordell_four, Beal.FourthPowerSquareBranch.mordell_sixteen, Beal.FourthPowerSquareBranch.reconstruction` — All integer inputs in Beal.FourthPowerSquareBranch.mordell&#95;four, mordell&#95;sixteen and reconstruction. These verify the two cleared map identities and the identity rebuilding the positive terms. Rank, modular exclusions and completeness of the reduction are in the written proof.
- **Computation · support** · [verify_fourth_power_square_branch.py](../../scripts/verify_fourth_power_square_branch.py) — PARI 2.15.4 certifies the actual cubic fields in four algebraic 2-descents. Rank/torsion orders for constants 4,16,108,−2 are (0,3),(0,3),(1,1),(1,1). Also checks the signed rows modulo 24, the mod-nine test, Bruin’s exceptional values, and three minimal genus-two discriminants. Only m=n=1 occurs in the bounded point test.
  - Exactly the five square-class pairs, the four specified elliptic curves and three specified genus-two models. For the finite point check every coprime pair of positive integers 1≤m,n≤200 is tested, with both signs of the rational coordinates equivalent.
- **Reference** · [cecm.sfu.ca](<https://www.cecm.sfu.ca/~nbruin/bruin_crelle.pdf#page=2>) — Bruin, Theorems 1.2 and 1.3, complete primitive signed (2,4,5) difference list and (8,3,2) list, with proof in §5.
- **Written argument · support** · [ReciprocalRadical.md](../../proofs/ReciprocalRadical.md#the-partition) — Published signed (3,4,5) and (3,4,7) exclusions applied to (B,z,−C²) or (z²,B,C²) respectively.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2212.11635#page=4>) — Bianchi–Padurariu, database definition and Theorem 1.2. The 411 small-discriminant curves and both named supplementary models are distinguished from the residual curve by their minimal discriminants.

Recorded checks from the repository root

```sh
lean lean/FourthPowerSquareBranch.lean
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_fourth_power_square_branch.py
```

</details>

**Uses**

- [Which repeated prime and fourth-power placements can occur when all multiplicities above three are even?](squares.md#label-restrictions-with-even-multiplicities-above-three)
- [Can a primitive Beal equality in three squares have minimum height?](squares.md#descent-from-a-primitive-equality-in-three-squares)
- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)

**Extends**

- [Can a fourth power occur on the square branch at any height?](squares.md#fourth-power-on-the-square-branch-at-any-height)

**See also**

- [Are the four known rational points the only ones on the fourth-power curve?](squares.md#rational-points-on-the-square-branch-fourth-power-curve)

<a name="rational-points-on-the-square-branch-fourth-power-curve"></a>

### Are the four known rational points the only ones on the fourth-power curve?

- **Setting** · Take all rational points of the smooth projective genus-two curve D over Q given by y²=27−2x⁶. Both coordinate signs are allowed. There are no rational points at infinity or with x=0, so write |x|=m/n with m,n positive and coprime. No bound on m,n is assumed.
- **Input** · For every fourth power in a primitive Beal equality with even multiplicities at all primes above three, the equality supplies a rational point of D. Conversely every point gives primitive terms, and gives a three-power equality precisely when 27n⁶+2m⁶ is a proper integer power. Any such power admits an exponent prime s≥11. [FourthPowerSquareBranch.md](../../proofs/FourthPowerSquareBranch.md#converse-and-the-remaining-rational-points)
- **Input** · The Jacobian has two rank-one elliptic quotients Y²=X³+108 and Y²=X³−2. The images of (1,5) on both have infinite order. [FourthPowerSquareBranch.md](../../proofs/FourthPowerSquareBranch.md#converse-and-the-remaining-rational-points)

**Conclusion under these assumptions**

D(Q) consists exactly of (1,5), (1,−5), (−1,5), and (−1,−5).

**Argument**

Apply Bianchi–Padurariu on the two minimal elliptic quotients with a singleton bad-prime height. Certify the series reductions and simple roots on all twelve disks at seven. Compare both quotient indices modulo seven using the reductions modulo 49 and at 31, with seven-primary saturation proved from the reduction orders.

**Why it mattered in the search**

The four points all give companion 29. This excludes a whole fourth power in every primitive equality with even multiplicities above three, at any height.

**What this argument left unresolved**

The rational-point and fourth-power questions on this branch are settled. Primitive equalities with collective gcd one or with gcd two and no fourth power remain outside this exclusion.

**Sources cited in the record** · [S200](../sources/s151.md#s200) [S292](../sources/s226.md#s292) [S358](../sources/s301.md#s358)

[Catalogue entry](../../research/catalogue/part-01.md#rational-points-on-the-fourth-power-curve) · [Related note](../../proofs/FourthPowerSquareBranch.md) · [Computation (supporting steps)](../../scripts/verify_fourth_power_square_branch.py) · [Source record (JSON)](../records/rational-points-on-the-square-branch-fourth-power-curve.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [FourthPowerSquareBranch.md](../../proofs/FourthPowerSquareBranch.md) — Establishes the bijective correspondence up to the two signs, all normalization conditions, the lack of rational points at infinity and at zero, and the rank of the Jacobian. Each point still needs the companion power.
- **Computation · support** · [verify_fourth_power_square_branch.py](../../scripts/verify_fourth_power_square_branch.py) — Only (1,1) occurs in the finite box, giving z=5 and c=29. Equal algebraic rank bounds for the two quotient curves give rank two on the Jacobian.
  - All coprime positive m,n≤200 and four elliptic curves over Q with respective constants 4,16,108,−2.
- **Written argument · support** · [part-01.md](../../research/catalogue/part-01.md#rational-points-on-the-fourth-power-curve) — At seven the twelve residue classes all have nonzero finite x. Enumeration on the two elliptic quotients gives good ordinary reduction.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2212.11635#page=8>) — Bianchi–Padurariu, Theorem 2.3 supplies a finite set of admissible p-adic height values. Sections 3–4 give precision analysis and a possible Mordell–Weil sieve. Their database results do not determine D(Q).
- **Written argument · claim** · [SquareBranchRationalPoints.md](../../proofs/SquareBranchRationalPoints.md) — Computes the local heights for all rational points, including arbitrary denominators at three. Proves completeness of the list from the analytic precision, simple roots, rank-one indices and finite reductions. Tests the actual integer companion at every point.
- **Computation · support** · [verify_square_branch_rational_points.py](../../scripts/verify_square_branch_rational_points.py) — Certifies the three reduced height polynomials and their sign translates. All 24 zeros are simple. Computes both formal-group depths, the six pairs of quotient indices modulo 49 and the simultaneous image at 31. Only the known sign orbit passes.
  - SageMath 10.9, pinned Bianchi–Padurariu source 209117b1647f1114e10abb99c720bf911eb10e6f. All twelve points over F7 and all 24 over F31. The 7-adic working precision is 22 and all 22 retained coefficients have absolute precision at least 16.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2212.11635#page=17>) — Proposition 3.12 and Lemma 3.13 bound the full analytic tail by 7^18 after scaling the parameter. Hensel's lemma proves uniqueness at each of the observed residue roots.
- **Reference** · [github.com](<https://github.com/bianchifrancesca/QC_bielliptic/blob/209117b1647f1114e10abb99c720bf911eb10e6f/qc_g2_bielliptic.sage>) — The verified source supplies the quadratic Chabauty function and its minimal-model correction. The replay checks its SHA-256, adapts the infinity convention for SageMath 10.9 and reads the series before point recognition.
- **Reference** · [doi.org](<https://doi.org/10.1090/conm/796/16003>) — Bianchi–Padurariu's published Theorem 2.4 is Theorem 2.3 in the cited preprint. The published precision results are Proposition 3.12 and Lemma 3.13. The rational-point list here uses a separate calculation on this curve.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_fourth_power_square_branch.py
sage -python scripts/verify_square_branch_rational_points.py
```

</details>

**Uses**

- [Which primitive equality can carry a whole fourth power when the multiplicities above three are even?](squares.md#genus-two-reduction-for-a-square-branch-fourth-power)

**See also**

- [Can a fourth power occur on the square branch at any height?](squares.md#fourth-power-on-the-square-branch-at-any-height)
- [Are there finitely many square-branch heights at each fixed radical quality below six?](squares.md#finite-square-norm-heights-below-radical-quality-six)

<a name="detecting-pair-at-high-dyadic-depth-with-two-stripped-squares"></a>

### If two terms are squares outside 2 and 3 and the even term is divisible by 64, must some pair detect both labels?

- **Setting** · An arbitrary primitive positive equality X+Y=H in nonunit powers with independently chosen reduced labels, each 4 or an odd prime, at any height including the least. Let m&#95;N be the gcd of all multiplicities on N at primes above three, with empty gcd zero. A detecting pair has gcd(m&#95;I,m&#95;J) at most two.
- **Additional condition** · At least two terms are squares after removing the powers of 2 and 3, and the even term is divisible by 64. These are case restrictions. All labels, supports above three and heights are unrestricted.
- **Input** · If all three pairs fail, the collective gcd is one, the three pair gcds are pairwise coprime, and exactly one of them is even in the stated branch. [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#proof-for-the-two-values-of-the-total-gcd)
- **Input** · In such a failure the even term and the odd multiple of 3 are distinct. Both surviving placements give a signed equation of signature (5,5,2) with square coefficient one. Its Frey curve has a rational point of order two and a rational subgroup of order five. [SquarePairDetection.md](../../proofs/SquarePairDetection.md#the-modular-comparison-and-its-stopping-point)

**Conclusion under these assumptions**

Whenever two stripped terms are squares and 64 divides the even term, some pair has gcd(m&#95;I,m&#95;J)≤2. The same pair has on each term a prime above three with multiplicity indivisible by the other term’s reduced label.

**Argument**

In one placement 3 divides the odd square target. In the other the signed even input is negative twice a square, prime to three, both inputs are fifth powers outside six, and the square target also has a genuine Beal label. The linked marked level-ten criterion excludes the 5-line which the previous theorem forces in both placements.

**Why it mattered in the search**

At every height this excludes simultaneous failure of all three pairs in the stated branch, across all independently reduced signatures. Together with the earlier depth-three result, only dyadic depths four and five remain in the two-stripped-square question.

**What this argument left unresolved**

The subsequent single-split-fifth-power-for-a-failed-square-pair theorem leaves one split placement at depth five. Fewer than two stripped squares remain outside this argument. The reciprocal witnesses from a detecting pair still do not contradict a Beal equality.

**Sources cited in the record** · [S231](../sources/s226.md#s231)

[Read the note](../../proofs/MarkedTenSquare.md) · [Source record (JSON)](../records/detecting-pair-at-high-dyadic-depth-with-two-stripped-squares.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [SquarePairDetection.md](../../proofs/SquarePairDetection.md) — Placement and reducibility in both cases at depth at least six. Rational subgroups of coprime orders two and five on the same curve generate a rational cyclic subgroup of order ten.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/math/0611041#page=16>) — Maier's source-to-source forgetful map is used on the specific marked curve in the proof.
- **Written argument · claim** · [MarkedTenSquare.md](../../proofs/MarkedTenSquare.md) — Both signed placements and their forced whole-power and valuation data, the actual source and its 2-subgroup, primitive normalization, and the contradiction in every content. No minimality or search is used.

</details>

**Uses**

- [Which even pair gcds and dyadic depths survive the square-target comparison?](squares.md#square-pair-restrictions-at-the-two-small-primes)
- [Which signed square-target inputs exclude a rational 5-line on the marked Frey curve at high dyadic depth?](squares.md#marked-ten-isogeny-obstruction-for-a-signed-square-target)

**See also**

- [If two terms are squares outside 2 and 3, must some pair have multiplicity gcd at most two?](support.md#detecting-pair-when-two-terms-are-squares-outside-six)
- [Must a failure of all three pair tests have height above the sixth power of its radical?](squares.md#sixth-power-height-exclusion-when-all-three-pairs-fail)

<a name="marked-ten-isogeny-obstruction-for-a-signed-square-target"></a>

### Which signed square-target inputs exclude a rational 5-line on the marked Frey curve at high dyadic depth?

- **Setting** · Let I,J be nonzero coprime signed integers with I odd, 64|J and I+J=S=k²&gt;0. Choose k≡1 mod 4 and mark (0,0) on the Bennett–Skinner curve y²+xy=x³+(k−1)x²/4+Jx/64.
- **Additional condition** · For the second exclusion only, assume J&lt;0, −J=2u² is prime to three, all valuations above three on |IJ| are multiples of five, and S is a nonunit power of some exponent at least three. The application supplies these data in its second placement.

**Conclusion under these assumptions**

A rational 5-line forces 3∤S in the setting alone. Under the additional conditions of the second exclusion the marked curve has no rational 5-line, including when 3∤S. These criteria allow arbitrary supports and exponents.

**Argument**

Use t₂=64I/J for the source and Maier's forgetful map t₂=t(t+4)⁵/(t+5). After passing to coprime coordinates, the only contents compatible with J even are 1 and 5. In content one, two exact fifth powers differ by ten times a square. In content five, a coprime factor inherits an exponent at least four from the square target and is a sum of a fourth power and a square.

**Why it mattered in the search**

The separate placements on the failed-pair branch give exactly these two alternatives. An actual rational 5-isogeny would contradict the corresponding criterion.

**What this argument left unresolved**

Other dyadic or square-class placements need separate inputs. In a general primitive equality a detecting pair still leaves the conjecture open.

**Sources cited in the record** · [S231](../sources/s226.md#s231) [S332](../sources/s301.md#s332) [S597](../sources/s526.md#s597)

[Read the note](../../proofs/MarkedTenSquare.md#the-two-integer-exclusions) · [Lean (supporting steps)](../../lean/MarkedTenSquare.lean) · [Computation (supporting steps)](../../scripts/verify_marked_ten_square.py) · [Source record (JSON)](../records/marked-ten-isogeny-obstruction-for-a-signed-square-target.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MarkedTenSquare.md](../../proofs/MarkedTenSquare.md#primitive-coordinates-on-the-marked-cover) — Determines the actual marked map and quadratic twists, signed primitive normalization and both contents, followed by the mod-three and two whole-power contradictions.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/math/0611041#page=16>) — Maier, Tables 4–6. Table 6 column 3 is the degree-six map X₀(10) to X₀(2) retaining the marked subgroup.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>) — Bennett–Skinner §2(v) gives the Frey curve. Theorem 1.1 covers nonzero signed pairwise coprime roots at n=5, coefficient 10, with no exception.
- **Reference** · [people.math.wisc.edu](<https://people.math.wisc.edu/~ellenberg/BeElNgdraftFINAL.pdf#page=1>) — Bennett–Ellenberg–Ng, Theorem 1, equation (1): no positive primitive A⁴+B²=Cⁿ for AB nonzero and n≥4. The exception in the coefficient-two equation is outside this application.
- **Lean · support** · [MarkedTenSquare.lean](../../lean/MarkedTenSquare.lean) `Beal.MarkedTenSquare.square_target_numerator` — Exact sextic factorization for arbitrary signed integral parameters m,n.
- **Lean · support** · [MarkedTenSquare.lean](../../lean/MarkedTenSquare.lean) `Beal.MarkedTenSquare.even_parameter_content` — Complete factor 64 in the odd-input numerator for even m, forcing the other normalized input odd.
- **Lean · support** · [MarkedTenSquare.lean](../../lean/MarkedTenSquare.lean) `Beal.MarkedTenSquare.unit_target_at_three` — Neither numerator quadratic vanishes on any primitive residue pair modulo three.
- **Lean · support** · [MarkedTenSquare.lean](../../lean/MarkedTenSquare.lean) `Beal.MarkedTenSquare.conic_parity` — All odd m and square roots modulo eight for content 1 or 5.
- **Lean · support** · [MarkedTenSquare.lean](../../lean/MarkedTenSquare.lean) `Beal.MarkedTenSquare.common_factor_identities` — Integral Bézout identity for the quadratics and reduction of the second quadratic at the cancelled prime five.
- **Lean · support** · [MarkedTenSquare.lean](../../lean/MarkedTenSquare.lean) `Beal.MarkedTenSquare.factor_after_five` — The change of linear factors at content five and extraction of the fourth power.
- **Computation · support** · [verify_marked_ten_square.py](../../scripts/verify_marked_ten_square.py) — Checks exact signed triples, the source and 2-quotient j-invariants, and rational five-lines by the doubling action on two abscissas. Neither control is a three-power equality.
  - The two rational parameters t+4=−3/2 and −11, one of each primitive content.

Recorded checks from the repository root

```sh
lean lean/MarkedTenSquare.lean
python3 -B scripts/verify_marked_ten_square.py
```

</details>

**Extends**

- [If two terms are squares outside 2 and 3 and the even term is divisible by 64, must some pair detect both labels?](squares.md#detecting-pair-at-high-dyadic-depth-with-two-stripped-squares)

**See also**

- [Which even pair gcds and dyadic depths survive the square-target comparison?](squares.md#square-pair-restrictions-at-the-two-small-primes)

<a name="projective-conductor-of-the-quartic-comparison"></a>

### Can the quartic comparison discard primes missing from the squarefree part?

- **Setting** · Any primitive positive equality X+Y=H in three powers with independently reduced labels. Put D=sf(XYH). Take either odd target that is not a fourth power, labelled by an odd prime r≥5.

**Unproved target**

For every such target some admissible ordering and quartic presentation of the other two terms gives trivial projective inertia at every odd prime q≠r of multiplicity 2 modulo 4 in those terms simultaneously.

**Route considered**

Compute residual inertia on the good fourth-root model and in the opposite order. Check the original multiplicities, scalar normalization and prime-to-r conductor. Test the need for the full powers by CRT at fixed D and by a second control with both odd powers genuine.

**Why it mattered in the search**

This tests whether the quartic level can lose its dependence on primes outside 2D away from r. A bound on two labels in terms of D would still require control at r and a trace comparison.

**What this argument left unresolved**

A single order works exactly when one companion has no odd prime of depth two modulo four other than possibly r. A fourth-power companion suffices. For two non-fourth companions with one such prime away from r on each, all presentations fail. It remains to exclude that simultaneous pattern by the actual integer powers or exhibit it on a genuine equality. The trace cost on a square target and weight at r are separate issues.

**Possible sources in related files** · [S001](../sources/s001.md#s001) [S167](../sources/s151.md#s167) [S183](../sources/s151.md#s183) [S187](../sources/s151.md#s187) [S220](../sources/s151.md#s220) [S222](../sources/s151.md#s222) [S261](../sources/s226.md#s261) [S538](../sources/s526.md#s538) [S672](../sources/s601.md#s672) [S700](../sources/s676.md#s700) [S766](../sources/s751.md#s766) [S785](../sources/s751.md#s785) [S798](../sources/s751.md#s798)

[Catalogue entry](../../research/catalogue/part-03.md#projective-conductor-of-the-quartic-comparison) · [Related note](../../proofs/OddQuarticExponents.md) · [Computation (supporting steps)](../../scripts/verify_quartic_inertia.py) · [Source record (JSON)](../records/projective-conductor-of-the-quartic-comparison.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [OddQuarticExponents.md](../../proofs/OddQuarticExponents.md#the-curve-and-its-places-away-from-the-coefficients) — The quartic model and the analysis away from its coefficients. This does not remove primes in the coefficients.
- **Written argument · support** · [QuarticInertia.md](../../proofs/QuarticInertia.md) — The linked result quartic-inertia-and-the-common-ordering gives the necessary and sufficient ordering criterion. The related odd-target-bound-from-one-quartic-coefficient retains the characteristic in the first-prime cost and needs a trace prime on the target.
- **Written argument · support** · [QuarticInertia.md](../../proofs/QuarticInertia.md#what-can-survive-without-the-three-global-powers) — Exact primitive sums at D=17 with the true target and all three local powers at the specified places, and a separate variable-D family with both odd powers genuine. Each can obstruct both orderings. Neither supplies the third global power.
- **Computation · support** · [verify_quartic_inertia.py](../../scripts/verify_quartic_inertia.py) — The first control has only the true higher power T. In the second the odd powers hold globally by construction while the even term has depth one at 11. Replay checks arithmetic on the classes, without searching for primes in them or for Beal equalities.
  - At D=17, Q₊=137, Q₋=409, r=419, e=613, f=953, check the prescribed roots and valuation plus one digit by CRT. For the two-odd-power construction check the reduced residue classes and depths at Q=2713, f=127, using symbolic exponent classes.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_quartic_inertia.py
```

</details>

**See also**

- [Can the primes left after removing fourth powers bound exponents on both odd terms?](division.md#two-odd-term-exponents-from-the-fourth-power-free-part)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Which signed orderings give a weight-two comparison at a level supported on the squarefree part and two?](squares.md#exact-square-target-level-at-the-squarefree-part)

<a name="descent-from-twice-the-even-half"></a>

### When does twice the even half of the odd square roots give a smaller three-power equality?

- **Setting** · Consider a primitive positive Beal equality with both odd terms square, c²=H and a², and let B^e be its even term. All labels and multiplicities are free.
- **Additional condition** · The positive roots a,c both have some exponent at least three, and twice their even half D is a power of exponent at least three. The root condition follows when both original odd terms carry odd prime labels.
- **Input** · The odd half O and even half D satisfy c=O+D, a=|O−D|, D=2^(e−2)u^e and B=2uv with coprime u,v. [ModularDegree.md](../../proofs/ModularDegree.md#all-full-rational-2-torsion-endpoints)

**Conclusion under these assumptions**

The terms a,c,2D form a smaller positive primitive three-power equality in either ordering. In particular a least counterexample with square odd terms carrying odd labels cannot have B=2Z^(e−1) for e≥4, with arbitrary prime support of Z.

**Argument**

Use c−a=2D for O&gt;D and c+a=2D for D&gt;O. Primitivity descends directly and max(c,2D)&lt;c². For B=2Z^(e−1), coprimality makes u an (e−1)-th power.

**Why it mattered in the search**

Gives a uniform least-height exclusion even with distinct exponents on the odd roots and arbitrarily many odd primes on the even base. The earlier quadratic-isogeny neighbor requires a common power in ac.

**What this argument left unresolved**

A general equality supplies no qualifying exponent on 2D, and a fourth-power-labelled odd term may supply just a square at its root. The smaller equality need not again have two odd squares.

**Possible sources in related files** · [S002](../sources/s001.md#s002) [S005](../sources/s001.md#s005) [S128](../sources/s076.md#s128) [S147](../sources/s076.md#s147) [S153](../sources/s151.md#s153) [S165](../sources/s151.md#s165) [S166](../sources/s151.md#s166) [S178](../sources/s151.md#s178) [S184](../sources/s151.md#s184) [S233](../sources/s226.md#s233) [S272](../sources/s226.md#s272) [S291](../sources/s226.md#s291) [S307](../sources/s301.md#s307) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S484](../sources/s451.md#s484) [S485](../sources/s451.md#s485) [S487](../sources/s451.md#s487) [S538](../sources/s526.md#s538) [S595](../sources/s526.md#s595) [S613](../sources/s601.md#s613) [S651](../sources/s601.md#s651) [S715](../sources/s676.md#s715) [S734](../sources/s676.md#s734) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770) [S838](../sources/s826.md#s838)

[Catalogue entry](../../research/catalogue/part-07.md#odd-multiplicity-on-an-odd-term) · [Related note](../../proofs/OddSquareNeighbors.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/descent-from-twice-the-even-half.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OddSquareNeighbors.md](../../proofs/OddSquareNeighbors.md#descent-and-the-exceptional-even-halves) — Both signs, positivity, powers, exact height reduction and the stated family. Shows how D itself can have valuation gcd one even when 2D is a high power.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.odd_neighbors_double_descent` — For O&gt;0 and O+D&gt;2 proves the two additive alternatives and max(O+D,2D)&lt;(O+D)². Power transfer and primitivity are proved in the note.

Recorded checks from the repository root

```sh
lake env lean -j1 lean/ThreePowers.lean
```

</details>

**Extends**

- [Which primitive triples can a chain of rational 2-isogenies reach?](modular.md#primitive-triples-reached-by-rational-2-isogenies)

<a name="fourth-power-on-the-square-branch-at-any-height"></a>

### Can a fourth power occur on the square branch at any height?

- **Setting** · Consider every positive primitive X+Y=H in three nonunit powers with independently varying reduced labels, each 4 or an odd prime, and arbitrary prime support and height.
- **Additional condition** · Assume every prime divisor of XYH above three has even multiplicity and at least one whole term is a fourth power. A fourth-power presentation may be chosen wherever a term admits one.
- **Input** · In this branch the multiplicity gcd is two and a fourth power precludes all three terms being squares. In a²+B^e=c², B=dv², d∈{2,3,6}, the fourth power must occur on an odd term and e∈{3,5}. [SquareProductDescent.md](../../proofs/SquareProductDescent.md#which-labels-remain)

**Conclusion under these assumptions**

There is no such primitive equality with a whole fourth power, at any height and with no restriction on the other prime exponents or other base primes.

**Argument**

Combine the signed fifth-power list and coprime cubic halves with the full rational-point determination on the remaining genus-two curve. Its unique positive root parameters give 29, which is prime.

**Why it mattered in the search**

Any primitive three-power equality with a whole fourth power must have a prime above three of odd multiplicity on a different term. This applies at all heights, allowing any exponents and prime factors on the other two terms.

**What this argument left unresolved**

The collective gcd-one branch remains, including fourth powers there. On the gcd-two branch an equality with no whole fourth power remains possible under this test.

**Sources cited in the record** · [S703](../sources/s676.md#s703) [S737](../sources/s676.md#s737) [S738](../sources/s676.md#s738)

[Catalogue entry](../../research/catalogue/part-01.md#fourth-powers-on-the-square-branch-at-every-height) · [Related note](../../proofs/OddSquareNeighbors.md) · [Computation (supporting steps)](../../scripts/verify_fourth_power_square_branch.py) · [Source record (JSON)](../records/fourth-power-on-the-square-branch-at-any-height.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-01.md](../../research/catalogue/part-01.md#finite-heights-on-the-square-branch-below-radical-quality-six) — The full fourth-power part of the square branch has only finitely many possible heights. The proof supplies no maximum height.
- **Written argument · support** · [OddSquareNeighbors.md](../../proofs/OddSquareNeighbors.md#descent-and-the-exceptional-even-halves) — At e=3 the two halves are v³ and 2u³, with B=2uv, gcd(2u,v)=1 and 3 dividing uv.
- **Reference** · [cecm.sfu.ca](<https://www.cecm.sfu.ca/~nbruin/bruin_crelle.pdf#page=2>) — Bruin, Theorem 1.2 lists all signed primitive solutions of x²−y⁴=t⁵, including t=−2 and t=3 for nonzero inputs.
- **Reference** · [lmfdb.org](<https://www.lmfdb.org/EllipticCurve/Q/108/a/2>) — The rank-zero curve y²=x³+4 has rational group of order three generated by (0,2).
- **Reference** · [lmfdb.org](<https://www.lmfdb.org/EllipticCurve/Q/27/a/4>) — The model y²=x³+16 has rational group of order three generated by (0,4).
- **Written argument · support** · [FourthPowerSquareBranch.md](../../proofs/FourthPowerSquareBranch.md) — At every height the signed reductions and converse give the genus-two curve y²=27−2x⁶ over the rationals. Every rational point supplies the required primitive coordinates, and only the independent power on their companion is left. The proof excludes an eighth or twelfth power throughout this branch.
- **Computation · support** · [verify_fourth_power_square_branch.py](../../scripts/verify_fourth_power_square_branch.py) — PARI 2.15.4 certifies the actual cubic fields in four algebraic 2-descents. Rank/torsion orders for constants 4,16,108,−2 are (0,3),(0,3),(1,1),(1,1). Also checks the signed rows modulo 24, the mod-nine test, Bruin’s exceptional values, and three minimal genus-two discriminants. Only m=n=1 occurs in the bounded point test.
  - Exactly the five square-class pairs, the four specified elliptic curves and three specified genus-two models. For the finite point check every coprime pair of positive integers 1≤m,n≤200 is tested, with both signs of the rational coordinates equivalent.
- **Written argument · claim** · [SquareBranchRationalPoints.md](../../proofs/SquareBranchRationalPoints.md#companion-and-scope) — Combines the all-height reduction with the complete rational-point list and evaluates the companion at the unique absolute coordinate pair. Primality of 29 excludes every allowable exponent simultaneously.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_fourth_power_square_branch.py
```

</details>

**Uses**

- [Which repeated prime and fourth-power placements can occur when all multiplicities above three are even?](squares.md#label-restrictions-with-even-multiplicities-above-three)
- [Can a primitive Beal equality in three squares have minimum height?](squares.md#descent-from-a-primitive-equality-in-three-squares)
- [Are the four known rational points the only ones on the fourth-power curve?](squares.md#rational-points-on-the-square-branch-fourth-power-curve)

**See also**

- [Are there finitely many square-branch heights at each fixed radical quality below six?](squares.md#finite-square-norm-heights-below-radical-quality-six)
- [On the square branch, must a base with reciprocal witnesses have a prime divisor congruent to one modulo its exponent?](witness.md#order-prime-on-a-reciprocally-witnessed-square-branch-base)
- [Which primitive equality can carry a whole fourth power when the multiplicities above three are even?](squares.md#genus-two-reduction-for-a-square-branch-fourth-power)

<a name="perfect-powers-neighboring-an-even-integer-with-one-odd-prime"></a>

### Can both neighbors of an even integer with at most one odd prime divisor be proper powers?

- **Setting** · Let N be a positive even integer with at most one distinct odd prime divisor and N−1,N+1 nonunit integral powers of independently chosen exponents at least two.

**Conclusion under these assumptions**

The unique such integer is N=26, with N−1=5² and N+1=3³.

**Argument**

The geometric cofactor at each odd exponent forces its base to be 2^v₂(N)±1. If neither neighbor is square, an odd-index Pell coordinate would be supported on d²−1, impossible by its pair of coprime nonunit factors at each odd prime index. Nagell handles the lower square, and the factorization of the upper square bounds its root in the reverse placement.

**Why it mattered in the search**

When the odd half of the two odd roots is 1, this forces the even term to be 104, which has valuation one at 13 and so cannot be any reduced power.

**What this argument left unresolved**

The one-odd-prime hypothesis is essential to the cofactor and upper-square arguments given here. No classification for arbitrary support is claimed.

**Sources cited in the record** · [S233](../sources/s226.md#s233)

[Catalogue entry](../../research/catalogue/part-07.md#odd-multiplicity-on-an-odd-term) · [Related note](../../proofs/OddSquareNeighbors.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Computation (supporting steps)](../../research/catalogue/part-07.md#odd-multiplicity-on-an-odd-term) · [Source record (JSON)](../records/perfect-powers-neighboring-an-even-integer-with-one-odd-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OddSquareNeighbors.md](../../proofs/OddSquareNeighbors.md#perfect-powers-on-either-side-of-an-even-integer) — All even heights, moving support, different exponents, both nonsquares and either square. Proves the supported Pell-coordinate obstruction and checks the converse.
- **Computation · support** · [part-07.md](../../research/catalogue/part-07.md#odd-multiplicity-on-an-odd-term) — The only even center found is 26. The written classification at unrestricted height assumes at most one odd prime divisor of N.
  - All positive even N≤1,000,000, regardless of prime support, and all nonunit perfect powers of any exponent ≥2 through 1,000,001.
- **Reference** · [azjm.org](<https://azjm.org/volumes/1002/pdf/1002-5.pdf#page=1>) — R. R. and N. Andruszkiewicz prove Nagell's theorem on x²+2=yⁿ, giving the only lower-square case.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.odd_neighbors_pell_factor` — Verifies the polynomial factorization of the second coordinate at index 2i+1.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.odd_neighbors_two_factors` — Two coprime positive factors exceeding one cannot have product dividing any power of one prime.

Recorded checks from the repository root

```sh
python3 -B - <<'PY'
from math import isqrt
bound = 1_000_000
powers = {base**e for base in range(2, isqrt(bound + 1) + 1) for e in range(2, (bound + 1).bit_length()) if base**e <= bound + 1}
print(sorted(n for n in range(2, bound + 1, 2) if n - 1 in powers and n + 1 in powers))
PY
lake env lean -j1 lean/ThreePowers.lean
```

</details>

**See also**

- [Which primitive triples can a chain of rational 2-isogenies reach?](modular.md#primitive-triples-reached-by-rational-2-isogenies)

<a name="two-odd-primes-in-the-even-base-of-an-odd-square-equality"></a>

### How many odd primes must divide the even base when both odd terms are squares?

- **Setting** · Start from a primitive positive sum of three nonunit powers, with independent reduced labels 4 or odd primes. Designate the unique even term B^e.
- **Additional condition** · Assume both odd terms are squares. Assume least height only for the unrestricted conclusion on the number of odd primes.
- **Input** · The odd terms are c²=H and a² with c&gt;a odd coprime. The halves of c±a are O=v^e and D=2^(e−2)u^e, with B=2uv and gcd(2u,v)=1. [ModularDegree.md](../../proofs/ModularDegree.md#all-full-rational-2-torsion-endpoints)

**Conclusion under these assumptions**

At least height B has two distinct odd prime divisors. This holds at every height if B^e is square or cube. For a square each coprime half has an odd prime divisor. For a cube one of the base primes is 3. At every height B has a prime outside {2,3}.

**Argument**

Classify the two powers when O=1. For O&gt;1 descend with O,D and one nonsquare root if D is a high power. Handle D=4 by coprime factors, cubes by both roots modulo nine and the positive {2,3}-unit theorem. For a square even term and a pure dyadic D use the coprime factors of |O−D| and the actual power √O.

**Why it mattered in the search**

With at most one odd prime in the even base, a least counterexample must have nonsquare product of its odd terms, hence an odd-term prime at least five of odd multiplicity. This includes every moving odd prime, arbitrary depths and different root exponents.

**What this argument left unresolved**

With one odd prime L≥5 and an even term neither square nor cube, a putative equality yields a smaller primitive equality, whose odd terms need not both be squares. With two or more odd primes the descent may fail even at least height.

**Sources cited in the record** · [S153](../sources/s151.md#s153) [S613](../sources/s601.md#s613)

[Catalogue entry](../../research/catalogue/part-07.md#odd-multiplicity-on-an-odd-term) · [Related note](../../proofs/OddSquareNeighbors.md) · [Lean (supporting steps)](../../lean/ThreePowers.lean) · [Source record (JSON)](../records/two-odd-primes-in-the-even-base-of-an-odd-square-equality.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OddSquareNeighbors.md](../../proofs/OddSquareNeighbors.md) — Proves the all-height and least-height statements and the nonsquare corollary, including D=2, D=4 and both relative sizes of the halves.
- **Written argument · support** · [OddSquareNeighbors.md](../../proofs/OddSquareNeighbors.md#when-the-even-term-is-a-square) — Excludes a pure dyadic half for square even terms of any reduced label using the two signs and the proper power of the odd square root.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1603.07922#page=16>) — Bennett–Billerey, Theorem 7.1, classifies primitive sums of two integral {2,3}-units that are powers. With both inputs positive coprime nontrivial pure powers of 2 and 3, and output root prime to 6, the pair is {16,9}.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/Bennett-BullAusMS-2021.pdf#page=1>) — The fourth-power difference theorem excludes both odd square roots being squares, for every e≥3.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.odd_neighbors_cube_units` — Checks all pairs of unit residues modulo nine at e=3; at least one signed root has residue 3 or 6.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.odd_neighbors_four` — Checks both residues v⁴±4 against every square mod 16 for odd v.

Recorded checks from the repository root

```sh
lake env lean -j1 lean/ThreePowers.lean
```

</details>

**Uses**

- [Can both neighbors of an even integer with at most one odd prime divisor be proper powers?](squares.md#perfect-powers-neighboring-an-even-integer-with-one-odd-prime)
- [Which primitive triples can a chain of rational 2-isogenies reach?](modular.md#primitive-triples-reached-by-rational-2-isogenies)
- [Must a quadratic subfield of the Frey 8-division field ramify at a prime at least five?](division.md#quadratic-ramification-at-a-forced-fourth-power-prime)

<a name="reciprocal-witnesses-with-two-odd-square-terms"></a>

### Do two odd square terms force reciprocal prime witnesses at every height?

- **Setting** · Take any primitive positive equality X+Y=H in three nonunit whole powers, including a least-height one, with independently chosen reduced labels 4 or odd primes. Write m&#95;N for the gcd of the multiplicities at primes at least five on N, with empty gcd zero, and G for the gcd across the three terms.
- **Additional condition** · Both odd terms are whole squares. Their sum would be 2 modulo eight, so the even power E is a summand and a²+E=c² with c&gt;a odd and coprime. There is no bound on height, squarefree part, prime support or labels.
- **Input** · On G=2 the required reciprocal witnesses already exist in every reduced presentation at every height. [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#all-heights-on-the-square-branch)
- **Input** · On G=1 with two odd squares, failure of all ordinary detecting pairs requires v₂(E)=5 and 3|E. [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#proof-for-the-two-values-of-the-total-gcd)
- **Input** · When both small primes lie on this even fifth power, comparing the two odd squares at level 24 excludes failure of all ordinary pairs, at every height. [ShallowSquarePairs.md](../../proofs/ShallowSquarePairs.md#two-odd-squares-with-both-small-primes-on-the-even-term)

**Conclusion under these assumptions**

For every such equality there exist two distinct whole terms U=w^p, V=z^f, with p a prime at least five and f either 4 or an odd prime, and primes ℓ|V and q|U both at least five with ℓ≠p, p∤v&#95;ℓ(V) and f∤v&#95;q(U). The reverse prime may equal f. The labels are actual exponents of the two complete terms.

**Argument**

For G=1 factor the even power into the two coprime signed halves of the odd square roots. Use the actual signed cube or the deep half-sum theorem to choose between two mutually detecting companions. At depth five exclude confinement of the odd squares' fifth-power witnesses to three and five modulo 25. If three misses the even term, Ribet gives the reverse for either partner. If three belongs to the even term, use a shared whole label when available. For disjoint odd labels the two existing shallow comparisons exclude simultaneous divisibility of m&#95;E by both labels, allowing an odd designation with two partners.

**Why it mattered in the search**

Discharges the retained-prime and reverse-witness hypotheses on the same pair for every least counterexample with two odd squares, even when G=1 and the squarefree part and height are unbounded. It rules out simultaneous failure of the witness choices on this branch.

**What this argument left unresolved**

The reciprocal witnesses supply the modular input. The equation still has to place a divisor of the designated base w in its forbidden set. At unrestricted height the case with a nonsquare odd term remains open outside earlier proved ranges. This theorem alone excludes no primitive three-power equality.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S293](../sources/s226.md#s293) [S332](../sources/s301.md#s332) [S484](../sources/s451.md#s484) [S539](../sources/s526.md#s539) [S545](../sources/s526.md#s545) [S597](../sources/s526.md#s597) [S603](../sources/s601.md#s603) [S609](../sources/s601.md#s609) [S610](../sources/s601.md#s610) [S614](../sources/s601.md#s614) [S645](../sources/s601.md#s645) [S695](../sources/s676.md#s695) [S745](../sources/s676.md#s745) [S748](../sources/s676.md#s748) [S769](../sources/s751.md#s769) [S770](../sources/s751.md#s770)

[Catalogue entry](../../research/catalogue/part-03.md#reciprocal-witnesses-when-both-odd-terms-are-squares) · [Related note](../../proofs/OddSquareWitnesses.md) · [Lean (supporting steps)](../../lean/OddSquareWitnesses.lean) · [Source record (JSON)](../records/reciprocal-witnesses-with-two-odd-square-terms.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OddSquareWitnesses.md](../../proofs/OddSquareWitnesses.md) — Proves existence on one actual pair at every height. Covers both half orders, a fourth-power partner, unit half factors, and repeated or disjoint odd labels. Uses no restriction on the squarefree part when G=1. The common-label subcase at depth five allows relabelling.
- **Lean · support** · [OddSquareWitnesses.lean](../../lean/OddSquareWitnesses.lean) `Beal.OddSquareWitnesses.fifth_power_coefficient` — For all natural k and all unit residues u,v modulo 25, 3^k u^5=v^5 implies 5 divides k. A sign is absorbed in v. Includes the checked twentieth-power identity on every unit. The application uses exact addition, the fifth power on E and the two whole odd squares.
- **Lean · support** · [SquareBranchWitnesses.lean](../../lean/SquareBranchWitnesses.lean) `Beal.SquareBranchWitnesses.choose_coprime_partner` — Selects an off-characteristic forward prime and the reverse witness for that same partner on the actual integer multiplicities. The file also checks the signed cube residues modulo nine.
- **Lean · support** · [ShallowSquarePairs.lean](../../lean/ShallowSquarePairs.lean) `Beal.ShallowSquarePairs.two_square_traces` — Replays the established paired good traces for the two distinct nonzero square residues modulo five and the reference trace. Their use for two independently chosen characteristics at least seven is justified in the written proof.
- **Written argument · support** · [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#what-the-two-halves-detect) — Controls common prime divisors of the outside multiplicity gcds of the even term and either odd square at dyadic depth at least six, with additional conditions at smaller depth.
- **Written argument · support** · [ShallowSquarePairs.md](../../proofs/ShallowSquarePairs.md#two-odd-squares-with-both-small-primes-on-the-even-term) — Excludes simultaneous ordinary-pair failure in the remaining depth-five placement for two whole odd squares. Its comparison at five does not select a witness different from the tested label.
- **Written argument · support** · [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#which-term-supplies-each-witness) — Tests any ordered pair at arbitrary height after deleting its prime label from the partner's gcd. An ordinary pair alone supplies no such deletion.
- **Written argument · support** · [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#two-ranges-with-a-reciprocal-pair) — Establishes reciprocity without the square-branch restriction when H≤rad(XYH)³.
- **Written argument · support** · [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#all-heights-on-the-square-branch) — Establishes the full reciprocal conclusion on G=2 at arbitrary height, in each reduced presentation.

Recorded checks from the repository root

```sh
lake env lean lean/OddSquareWitnesses.lean
lake env lean lean/SquareBranchWitnesses.lean
lake env lean lean/ShallowSquarePairs.lean
```

</details>

**Uses**

- [Do the two coprime halves of the odd square roots force a pair of terms with multiplicity gcd at most two?](remainders.md#pair-detection-from-the-two-odd-squares)
- [If two terms are squares outside 2 and 3, must some pair have multiplicity gcd at most two?](support.md#detecting-pair-when-two-terms-are-squares-outside-six)
- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)
- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)

**Extends**

- [Does every least counterexample on the square branch supply reciprocal prime witnesses?](witness.md#reciprocal-witnesses-on-the-square-branch-at-every-height)

**See also**

- [Can two terms detect each other’s exponents with a witness away from its prime label?](witness.md#off-diagonal-witness-on-a-mutually-detecting-pair)
- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

<a name="ordered-quadratic-roots-on-the-square-branch"></a>

### Can extracting the real and imaginary roots in either order give the same smaller point on the square branch?

- **Setting** · Take any primitive positive three-power equality, at any height, with all base supports and multiplicities free.
- **Additional condition** · For the arithmetic claim take c²−a²=Bᵉ with B=2v², c=Cˢ&gt;a=Aʳ&gt;1 odd, and e,r,s independently odd primes. Either half of c±a may be larger.
- **Additional condition** · Only for the height inequality require s∤a, r∤c and trivial r-th-power unit classes in Z&#91;√2&#93; for M+N√2 and h+l√2. Here the odd and even halves are M² and 2N² respectively, and (h+l√(−2))ˢ=M+N√(−2) is uniquely specified.
- **Input** · At minimum height the unsolved case with even multiplicities above three has squarefree part d=2,3,6 on the even term. The older descent requires a third power on the smaller half. [SquareNormHalves.md](../../proofs/SquareNormHalves.md#the-strict-descent)

**Conclusion under these assumptions**

Set k=v₂(N/M)=(e v₂(B)−3)/2. The odd power maps of indices r in the real algebra and s in the imaginary algebra, composed in the two orders, have unique 2-adic predecessors x₁,x₂ of N/M with v₂(x₁−x₂)=2+v₂(r²−1)+v₂(s²−1)+3k. The two distinct predecessors are both rational exactly under the four extra prime and unit conditions, with the two conditions for each order given in the proof. In that case log₂ c&gt;rs(1+v₂(r²−1)+v₂(s²−1)+3k), hence log₂ H&gt;(3e v₂(B)+5)rs.

**Argument**

Extract both norms of the same pair M,N. The two formal logarithms give the exact valuation of the difference of the composed slope maps. Primitive integral pairs stay primitive under odd powers. The opposite-coordinate binomial prefactor loses exactly one copy only at its index, and the real unit gives the remaining global test in each order. Compare the dyadic determinant of the two rational predecessors with the sizes of both real and complex embeddings.

**Why it mattered in the search**

At d=2 the two orders cannot furnish a common projective predecessor, even at 2. If both are rational, the equality is excluded whenever 2^(e v₂(B))≥H^(1/27), for varying e,r,s with unrestricted additional odd support. More generally a share at least H^τ forces 3τrs&lt;1. Minimum height is unnecessary.

**What this argument left unresolved**

The mixed roots cannot be identified. The two real unit classes, the exceptional primes dividing the opposite coordinates, and an independent upper bound on c remain uncontrolled. Even when both orders are rational, a third nonunit power in one smaller additive triple is still needed for descent. The other square classes and a fourth-power-only odd root retain their earlier status. The G=1 branch of Beal remains open.

**Possible sources in related files** · [S313](../sources/s301.md#s313) [S316](../sources/s301.md#s316)

[Read the note](../../proofs/OrderedSquareRoots.md) · [Computation (supporting steps)](../../scripts/verify_ordered_square_roots.py) · [Source record (JSON)](../records/ordered-quadratic-roots-on-the-square-branch.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OrderedSquareRoots.md](../../proofs/OrderedSquareRoots.md) — Proves the distinct local predecessors, their individual rationality criteria and the height inequality on d=2 in all stated cases, including the signs, correction primes, units and arbitrary extra multiplicities. The same local identity applies to d=6 and the even-slope chart for d=3.
- **Computation · support** · [verify_ordered_square_roots.py](../../scripts/verify_ordered_square_roots.py) — Compares the forward maps at their first unequal bit, then inverts each map independently in both orders on the signed fifth-power controls. These give inverse depths 42,42,132 and all have v₃(c)=1. They verify full dyadic power compatibility and lack the required global power on c.
  - A 4 by 4 exact interpolation certificate for the universal cubic coefficient. For d=2,3,6, r in {3,5,7,9,17,65537}, s in {3,5,11,17,257}, x in {1,−3,2,−2,8,32,28672}, test all 570 combinations with d x² even. Three integral binomial corrections. At e=5,r=7,s=11 use (m,n)=(19,20),(37,20),(19,1280).

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_ordered_square_roots.py
```

</details>

**Extends**

- [Must a least-height counterexample have a prime above three of odd multiplicity?](division.md#odd-multiplicity-above-three-at-least-height)

**See also**

- [When do the two coordinate powers descend through the even half of the square-norm root?](squares.md#descent-from-the-even-half-of-a-square-norm-root)
- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)

<a name="both-companion-prime-products-at-a-removed-prime"></a>

### How large must the obstructing prime products on both companions be at a common removed prime?

- **Setting** · In a positive primitive sum of nonunits U,V,W in any order with 8|UVW, put D=sf(UVW), P(1)=1. Take any whole prime label p&gt;max(163,P(D)) on U and any odd prime t&lt;p dividing U. Define R&#95;A to be the product of primes of A outside 2D having p-indivisible multiplicity.
- **Input** · In three genuine powers at least one term U supplies t≤max(3,P(D)). The conclusion applies to every such choice of U for which its selected p is above the stated threshold. [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#how-many-terms-can-succeed-above-the-bound)

**Conclusion under these assumptions**

For EACH companion A the product of (ℓ+1) over ℓ|R&#95;A is at least 12 log(p)/(ψ(M&#95;D) log(t+1+2√t)), where M&#95;D=2⁸D&#95;odd² and ψ(m)=m∏&#95;{ℓ|m}(1+1/ℓ). At fixed D and eligible bounded t each support must acquire an unbounded prime along p→∞. If both supports are singletons the bound applies to one plus the lesser prime. Further primes of p-divisible depth do not affect this inequality.

**Argument**

At each chosen weight-two level N&#95;A, R&#95;A|N&#95;A|M&#95;D R&#95;A, t is omitted. Take the nonzero trace norm at the appropriate coefficient prime and use the dimension formula for S₂(Γ₀(N&#95;A)) separately on each side. When p obstructs finite flatness on one side its weight-two level includes p.

**Why it mattered in the search**

A large least label on a term carrying the compulsory small divisor forces prime and trace-degree growth independently on both companions. The two prime supports may grow with the exponent.

**What this argument left unresolved**

There is no upper estimate in D here for the smaller product or trace-field degree. When one obstructing prime is p, that factor can itself account for growth on its own companion.

**Sources cited in the record** · [S828](../sources/s826.md#s828)

[Catalogue entry](../../research/catalogue/part-02.md#a-small-prime-on-a-term-with-two-growing-comparison-levels) · [Related note](../../proofs/PairedSquareTargetCurves.md) · [Source record (JSON)](../records/both-companion-prime-products-at-a-removed-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PairedSquareTargetCurves.md](../../proofs/PairedSquareTargetCurves.md#what-the-common-removed-prime-bounds) — Effective inequality for the two actual comparison forms, their possibly nonrational trace fields, and both prime products. No bound on support sizes, exponents or multiplicities.
- **Written argument · support** · [PairedSquareTargetCurves.md](../../proofs/PairedSquareTargetCurves.md#conductors-and-joint-image) — Uniform dyadic bound, exact odd supports and the weight-two factor at the residual prime.
- **Reference** · [numdam.org](<https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf#page=31>) — Deligne, Théorème 8.2, bounds every conjugate of the trace at t outside the level.

</details>

**Extends**

- [Can a small prime divisor bound an exponent when both modular levels grow?](squares.md#one-bounded-exponent-when-both-square-target-levels-grow)
- [When does a prime on a power input bound an actual label in terms of the squarefree part?](squares.md#bounded-label-from-an-omitted-square-target-input-prime)

<a name="exponent-bound-after-quadratic-descent-with-one-obstruction-per-summand"></a>

### Can quadratic descent bound the height exponent when each summand has one obstructing prime?

- **Setting** · Suppose X+Y=H is a primitive positive equality of least height across all three nonunit powers with independently varying reduced exponents, each 4 or an odd prime. Write D=sf(XYH), and take P(1)=1.
- **Additional condition** · In this first test H=C^p is odd, carries such a t, and has least reduced exponent p&gt;K(D). Each summand has exactly one prime outside 2D at which its depth is indivisible by p. The two primes are unrestricted in size and either may equal p. Every other prime, its multiplicity and each true summand exponent are free subject to the stated conditions.
- **Input** · At least one term has an odd prime divisor t≤max(3,P(D)). If its least reduced exponent p exceeds the computable K(D), then each companion has a prime outside 2D of depth indivisible by p. [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#how-many-terms-can-succeed-above-the-bound)
- **Input** · With F=sf(X) and G=sf(Y), p above the class number of Q(√(−FG)) gives the principal factorization C=L+M, X=L V&#95;p² and Y=M U&#95;p². A factor and its prefactor can overlap only at p, with the explicit correction in each whole-power test. [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#the-exact-power-test)

**Unproved target**

There is an unconditionally computable bound p≤F₀(D) for the least height exponent on this branch, independent of the two obstructing primes, the remaining supports, the roots and the summand labels.

**Route considered**

Allocate each obstructing depth between the prefactor and the complementary Lehmer factor on the same smaller sum. Retain both actual root conditions, the correction at p, its possible role as the exceptional prime, and the original divisor t on C. Test for a comparison whose level and nonzero trace estimate both depend only on D, or for a smaller three-power equality. Distinguish loss of an exceptional prime from loss of the original multiplicative trace.

**Why it mattered in the search**

A bound would exclude an unbounded height exponent on this branch even when no pair shares an exponent. A bound on a second term, the other placements and supports, and isolated equalities as D varies would remain.

**What this argument left unresolved**

Open even with the two singleton supports. The order-prime divisor, the signed whole-base residues and the two modulo-p² sums admit moving primes. At a bounded smaller level a further nonzero comparison on all eligible genuine points is missing. Without an additional higher power of C the smaller sum gives no least-height contradiction, and a corrected prefactor also loses its assigned label. Other placements for the eligible term and unrestricted blocking supports remain in the full problem.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S145](../sources/s076.md#s145) [S206](../sources/s151.md#s206) [S263](../sources/s226.md#s263) [S291](../sources/s226.md#s291) [S313](../sources/s301.md#s313) [S316](../sources/s301.md#s316) [S332](../sources/s301.md#s332) [S538](../sources/s526.md#s538) [S574](../sources/s526.md#s574) [S595](../sources/s526.md#s595) [S626](../sources/s601.md#s626) [S686](../sources/s676.md#s686) [S692](../sources/s676.md#s692) [S764](../sources/s751.md#s764) [S828](../sources/s826.md#s828)

[Catalogue entry](../../research/catalogue/part-02.md#quadratic-descent-with-one-obstructing-prime-per-summand) · [Related note](../../proofs/PairedSquareTargetCurves.md) · [Computation (supporting steps)](../../scripts/verify_descended_lehmer_obstructions.py) · [Source record (JSON)](../records/exponent-bound-after-quadratic-descent-with-one-obstruction-per-summand.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [PairedSquareTargetCurves.md](../../proofs/PairedSquareTargetCurves.md#what-the-common-removed-prime-bounds) — On the original equality each singleton prime plus one has an explicit lower bound growing logarithmically with p at fixed D. No upper bound for either prime follows.
- **Written argument · support** · [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#prime-support-and-a-smaller-equality) — When p misses both summands, descent preserves both summand powers in a smaller sum. A further whole power in C gave the third power in the earlier descent.
- **Written argument · support** · [OnePrimeOnASummand.md](../../proofs/OnePrimeOnASummand.md#an-effective-bound-at-odd-height) — The earlier effective height bound restricts the full large-prime support of a summand. Prime factors of depth divisible by p may occur without restriction in the present question.
- **Written argument · support** · [DescendedLehmerObstructions.md](../../proofs/DescendedLehmerObstructions.md#allocation-on-the-actual-roots) — Disjoint allocation on adjusted factors, full depths and independent labels, including the three transitions at the characteristic and the dyadic depth.
- **Written argument · support** · [DescendedLehmerObstructions.md](../../proofs/DescendedLehmerObstructions.md#an-order-prime-divisor-of-the-height-base) — Both obstructions on uncorrected prefactors force a full-depth divisor of C, exceeding √C/(2p^&#91;p|C&#93;), on primes 1 mod 2p. A single cofactor obstruction instead gives a necessary pth-power residue on C in the absence of correction.
- **Written argument · support** · [DescendedLehmerObstructions.md](../../proofs/DescendedLehmerObstructions.md#the-two-obstructing-depths-at-the-characteristic) — At p|XYC the same Fermat quotient is specified on both sides. A sole cofactor obstruction among the two must be at least 2p²−1, including when the other original singleton equals p.
- **Written argument · support** · [DescendedLehmerObstructions.md](../../proofs/DescendedLehmerObstructions.md#the-comparison-on-the-smaller-sum) — Exact level and finite-flat criterion on raw L,M even for unit pth roots. The given small t is additive or good on the square side. A good t imposes an exact trace at p&gt;K(D), which a fixed curve can attain. A further small removed multiplicative prime would bound p.
- **Computation · support** · [verify_descended_lehmer_obstructions.py](../../scripts/verify_descended_lehmer_obstructions.py) — The fixed smaller curve has its own rational weight-two comparison. The control preserves exact addition, powered prefactors and the genuine height power. Both original summands fail their required powers; original singleton supports are not claimed.
  - L=8, M=19⁵, C=9·29·53·179. Matrix periods of 120 and 12 modulo 11 and 13 cover primes p=7 mod 240. The full integer norm is also checked at p=487.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_descended_lehmer_obstructions.py
```

</details>

**Uses**

- [How large must the obstructing prime products on both companions be at a common removed prime?](squares.md#both-companion-prime-products-at-a-removed-prime)
- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)

**Extends**

- [Can a small prime divisor bound an exponent when both modular levels grow?](squares.md#one-bounded-exponent-when-both-square-target-levels-grow)

**See also**

- [When does one unbounded prime on a summand give an effective cutoff at odd prime-power height?](support.md#height-from-a-sparse-summand-at-odd-prime-power-height)

<a name="joint-image-of-two-square-target-curves"></a>

### What field do the two square-target curves share when each weighted input obstructs the bounded level?

- **Setting** · Take a primitive positive sum of three nonunits U,V,W in any order, 8|UVW, D=sf(UVW), P(1)=1. Let U be a genuine pth power with p&gt;max(163,P(D)) prime. E&#95;A is the normalized Bennett–Skinner curve with companion A as weighted input and the other companion as square side.
- **Additional condition** · Each companion A has a prime dividing A outside 2D whose depth is indivisible by p. At most one of these two disjoint supports can contain p.
- **Input** · These premises follow in the unresolved case on each eligible term U when its least actual label exceeds K(D). [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#how-many-terms-can-succeed-above-the-bound)

**Conclusion under these assumptions**

The joint image on E&#95;V&#91;p&#93; and E&#95;W&#91;p&#93; consists of every pair in GL₂(F&#95;p)² with equal determinant. The division-field intersection is Q(μ&#95;p). The curves are geometrically nonisogenous. All signs, dyadic depths ≥3 and the case of a singleton obstruction at p are included.

**Argument**

Compute the signed j-parameters and local models. At an obstructing prime the weighted curve has a Tate transvection and the other has good reduction. Each irreducible projection therefore contains SL₂. At one off-characteristic obstructing prime inertia gives a transvection in just one factor. Its normal closure and the two cyclotomic determinants determine the joint image.

**Why it mattered in the search**

The two curves and the integer parameter relating them are supplied by the same equality. A common residual representation at the gcd of the levels cannot replace their two separate comparisons. This establishes no exponent cutoff.

**What this argument left unresolved**

The intersection does not impose an upper bound on either comparison degree or on the exponent of an eligible term. Local traces at actual divisors can still be related by the original integer equation.

**Sources cited in the record** · [S332](../sources/s301.md#s332)

[Catalogue entry](../../research/catalogue/part-02.md#a-small-prime-on-a-term-with-two-growing-comparison-levels) · [Related note](../../proofs/PairedSquareTargetCurves.md) · [Lean (supporting steps)](../../lean/PairedSquareTargets.lean) · [Source record (JSON)](../records/joint-image-of-two-square-target-curves.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PairedSquareTargetCurves.md](../../proofs/PairedSquareTargetCurves.md#conductors-and-joint-image) — Galois-group and intersection proof for arbitrary disjoint nonempty obstructing supports, including the local calculation at p and all dyadic rows.
- **Written argument · support** · [PairedSquareTargetCurves.md](../../proofs/PairedSquareTargetCurves.md#the-two-models-on-the-same-integers) — Exact signed rational parameter, twists, tangent signs, and the contributions of the independent integer roots to the same two input multiplicities.
- **Lean · support** · [PairedSquareTargets.lean](../../lean/PairedSquareTargets.lean) `Beal.PairedSquareTargets.exchanged_j_coordinates` — Numerator and denominator identities for both orders of the companion curve after interchanging the summands in signed coordinates.
- **Lean · support** · [PairedSquareTargets.lean](../../lean/PairedSquareTargets.lean) `Beal.PairedSquareTargets.tangent_first` — Expansion about the node when the first input vanishes, over a commutative ring.
- **Lean · support** · [PairedSquareTargets.lean](../../lean/PairedSquareTargets.lean) `Beal.PairedSquareTargets.tangent_second_and_square_side` — The second tangent coefficient and the good cubic on the opposite square side. Group theory and level lowering are written proofs.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>) — Bennett–Skinner, §§2–3, supply the three models, conductors and weight-two trivial-character comparisons for these primitive inputs.

Recorded checks from the repository root

```sh
lean lean/PairedSquareTargets.lean
```

</details>

**Uses**

- [Which signed orderings give a weight-two comparison at a level supported on the squarefree part and two?](squares.md#exact-square-target-level-at-the-squarefree-part)

**Extends**

- [Can a small prime divisor bound an exponent when both modular levels grow?](squares.md#one-bounded-exponent-when-both-square-target-levels-grow)

<a name="paired-trace-tests-at-moving-prime-levels"></a>

### Can the removed trace and both cross traces pass at unbounded residual primes and two exact singleton levels?

- **Setting** · Fix a prime p&gt;163 and distinct odd companion test labels e₁,e₂ different from p. Choose distinct primes q₁,q₂&gt;5 that are −1 modulo pe₁e₂ and respectively 7 and 3 modulo 8. Dirichlet supplies infinitely many choices.
- **Additional condition** · The singleton-level control tests Hecke signs and traces. The integer control requires exact primitive addition, D=2 and a whole pth power, imposing the two further odd labels locally at the stated places.

**Conclusion under these assumptions**

At each exact level 2q&#95;i there is a trivial-character weight-two newform and a coefficient prime over p with U₂=+1, U&#95;{q&#95;i}=−1, a₃≡4 and a&#95;{q&#95;j}≡0 for j≠i. At the same p and primes, infinitely many primitive sums at D=2 give Frey pairs of full joint determinant-compatible image exhibiting those local signs and traces, with p the unique reduced label of the even term and local e₁,e₂ powers at 2,3,5,p,e₁,e₂,q₁,q₂. Here the Frey levels can contain further primes, and the two odd terms have maximal exponent two.

**Argument**

Apply Ribet's admissible-pair theorem to (2,q&#95;i). Separately impose q₁^e₁||k−1 and q₂^e₂||k+1 by Hensel lifting and CRT with k a fifth power and 4k a genuine pth power. Use tangent slopes, the good j=1728 reduction on the opposite term, and Mihăilescu's theorem.

**Why it mattered in the search**

Two whole-newspace trace tests alone can pass with arbitrarily large p, even when the two levels have gcd two. On exact sums the actual absolutely irreducible comparisons can also have both trace degrees tending to infinity. The two controls have different global hypotheses.

**What this argument left unresolved**

These controls give neither a three-power equality nor a global irreducible Frey match to the two exact singleton-level forms. They leave open an independent restriction from the two missing whole powers.

**Sources cited in the record** · [S145](../sources/s076.md#s145)

[Catalogue entry](../../research/catalogue/part-02.md#a-small-prime-on-a-term-with-two-growing-comparison-levels) · [Related note](../../proofs/PairedSquareTargetCurves.md) · [Computation (supporting steps)](../../scripts/verify_paired_square_targets.py) · [Source record (JSON)](../records/paired-trace-tests-at-moving-prime-levels.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [PairedSquareTargetCurves.md](../../proofs/PairedSquareTargetCurves.md#controls-for-the-two-trace-tests) — Uniform two-level construction and an exact primitive family at the same primes. The singleton forms have reducible residual representations; the irreducible curves are at their own levels.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1409.8342#page=5>) — Ribet's result in Yoo, Theorem 2.2(2) and §4, with two distinct primes, one positive U-sign, squarefree level prime to the residual characteristic and second prime −1 modulo it.
- **Computation · support** · [verify_paired_square_targets.py](../../scripts/verify_paired_square_targets.py) — Exact primitive addition, D, integer pth power, depths 6 and 10, local unit checks, dyadic signs and complete point counts on the two reductions at 3,q₁,q₂. The modular-form existence is supplied by the cited theorem.
  - p=167, test labels 3,5, q₁=160319, q₂=30059, CRT choices as in the script.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_paired_square_targets.py
```

</details>

**Uses**

- [What field do the two square-target curves share when each weighted input obstructs the bounded level?](squares.md#joint-image-of-two-square-target-curves)
- [How large must the obstructing prime products on both companions be at a common removed prime?](squares.md#both-companion-prime-products-at-a-removed-prime)

**Extends**

- [Can a small prime divisor bound an exponent when both modular levels grow?](squares.md#one-bounded-exponent-when-both-square-target-levels-grow)
- [Can both companion choices fail the valuation test on an exact sum with fixed D and locally compatible labels?](squares.md#blocked-square-target-orderings-on-fixed-square-class-sums)

<a name="right-exponent-from-two-squarefree-summand-parts"></a>

### Do the squarefree parts of the two summands bound the exponent on an odd right base?

- **Setting** · Start from any primitive positive equality A^r+B^s=C^p with nonunit integer bases, all three labels independently reduced to four or an odd prime. Use the unique positive squarefree F,G and positive x,y such that A^r=Fx² and B^s=Gy². A,B,C are pairwise coprime. The term heights, prime factors and multiplicities are unrestricted.
- **Additional condition** · Consider the branch where C is odd and the reduced right label p is a prime greater than 30. Smaller reduced right labels are already bounded by 30. Oddness of the right base is not forced.
- **Input** · The oriented ideal class in K=Q(√(−FG)) has order dividing p. If it is nontrivial, p divides the computable class number. If it is trivial, there is a conjugate pair giving complementary Lehmer factors at index p and a distinct prime ℓ outside 2FG on each square root such that p divides ℓ−(−FG/ℓ), with the Legendre symbol in parentheses. [QuadraticPowerDescent.md](../../proofs/QuadraticPowerDescent.md#odd-right-base-with-other-squarefree-parts)

**Proposed statement left undecided**

There is a computable function P(F,G) that bounds p on this entire odd-right-base branch of primitive three-power equalities, independently of the right base, both summand bases and their labels.

**What was tried**

In the principal case write the two signed binomial factors of the same generator. Strip the possible single copy of p and impose both exact exponent conditions also on the corrected prefactors. Test the smaller sum, the sizes supported outside the two primitive-divisor congruences, and the first valuations in primitive global norms.

**Why it mattered in the search**

A bound would exclude all larger target exponents at each fixed pair of squarefree parts, with both summand exponents and the right support still free. It would leave individual triples below the bound, varying squarefree parts and the even-right-base branch unresolved.

**What this argument left unresolved**

Above the class number the remaining obligation is to rule out both entire p-adjusted Lehmer factors being powers of the required exponents on the same generator with both corrected prefactors powers. Selected first valuations can meet the tests, and no positive share outside the allowed primes is forced here. An unrestricted odd C need not furnish a third power in the smaller sum. Even C has a different dyadic ideal, and F,G may grow in a counterexample.

**Sources cited in the record** · [S467](../sources/s451.md#s467) [S574](../sources/s526.md#s574)

[Catalogue entry](../../research/catalogue/part-07.md#an-exponent-bound-from-the-two-squarefree-parts) · [Related note](../../proofs/QuadraticPowerDescent.md) · [Computation (supporting steps)](../../scripts/verify_complementary_lehmer.py) · [Source record (JSON)](../records/right-exponent-from-two-squarefree-summand-parts.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [QuadraticPowerDescent.md](../../proofs/QuadraticPowerDescent.md#odd-right-base-and-two-squarefree-left-bases) — For squarefree larger-than-one left bases and odd left exponents the oriented class has exact order twice the right exponent. The proof tracks the complementary coordinates. General base multiplicities fall outside the exact-order theorem.
- **Written argument · support** · [QuadraticPowerDescent.md](../../proofs/QuadraticPowerDescent.md#odd-right-base-with-other-squarefree-parts) — For general squarefree parts at an odd right base this gives the ideal-class alternative and a different prime on each coordinate in the principal case. It proves existence and an order congruence for the primes, without bounding the index from F and G alone.
- **Reference** · [link.springer.com](<https://link.springer.com/article/10.1007/s11139-021-00408-9>) — Patel’s construction and primitive-divisor argument apply to a generalized Lebesgue–Ramanujan–Nagell equation under its stated hypotheses. In the present application one of its coefficients contains a varying square, so its fixed-coefficient exponent bound cannot simply be applied.
- **Reference** · [oskar-bordeaux.fr](<https://oskar-bordeaux.fr/handle/20.500.12278/166397>) — Bilu, Hanrot and Voutier establish the existence of a primitive prime divisor at every index greater than 30 for a Lucas or Lehmer pair meeting their hypotheses. Its multiplicity must be controlled separately.
- **Written argument · support** · [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md) — Gives the exact four power conditions and all exceptional primes, an effective bound on a specified support range at any height, and a strict descent at least height if p∤AB and C is itself an admissible power. Constructs primitive global norms with powered prefactors and simultaneous prescribed first valuations. The controls omit the two final summand powers.
- **Computation · support** · [verify_complementary_lehmer.py](../../scripts/verify_complementary_lehmer.py) — Checks every binomial coefficient of the norm identity, both correction positions, exact factorization and orders at the Gaussian seed, and two allowed and two failing first valuations in one primitive norm. The all-index identities and class-group descent are written proofs.
  - The homogeneous norm identity at p=31, seven choices of generator, the primitive norm of (2+i)^31 and one primitive global CRT norm at p=31 with reduced summand tests 3 and 5.

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_complementary_lehmer.py
```

</details>

**See also**

- [What follows when the square-free product of the dyadic summands has a complementary factorization?](congruences.md#squarefree-parts-of-the-two-summands-at-a-dyadic-target)
- [Can a new denominator prime bound the index of a three-power point?](cubes.md#primitive-denominator-primes-at-the-largest-index-prime-power)
- [Which primitive positive sums give ten independent points on the diagonal sextic Jacobian?](covers.md#rank-ten-from-a-primitive-point-on-the-diagonal-sextic)

<a name="single-split-fifth-power-for-a-failed-square-pair"></a>

### Which dyadic depths and signed placements can survive failure of all three pairs with two stripped squares?

- **Setting** · A primitive positive equality of three nonunit powers at any height, with all reduced exponents independently 4 or an odd prime and no prescribed base primes. On a term N let m&#95;N be the gcd of its multiplicities above three, zero for empty support.
- **Additional condition** · Two terms are squares away from 2 and 3, and all three pair gcds of the m&#95;N exceed two. The conclusions are necessary conditions on this branch.
- **Input** · Failure forces three nonempty supports, collective gcd one and pairwise coprime pair gcds. The earlier placements, signs and modular comparison leave depths four and five. [SquarePairDetection.md](../../proofs/SquarePairDetection.md#the-signed-equations-in-the-even-edge-case)
- **Input** · The marked ten-isogeny theorem excludes all depths at least six. [MarkedTenSquare.md](../../proofs/MarkedTenSquare.md)

**Conclusion under these assumptions**

All failures in this branch have the single ordering U+W=V=H of equation (2). The even U=32D^10 has depth five, W=z^(bc) is an odd square prime to six, and V=3^β y^(ac) is a whole s-th power for each of its reduced labels, all primes s≥7. Here a,b,c are the exact edges on UV,UW,VW, 2∥b, gcd(ac,β)=1, and (U,W,V)=(2,4,1) modulo five. No term admits a fourth power. These implications hold at all heights.

**Argument**

Calculate the dyadic valuation in the marked X₀(10) map on the case (iv) curve. Distinguish inertia at three from the quadratic twist of the level-24 reference. Factor the other depth-four orientation into cubes and use their actual common high-power average. In the co-owned case use the coprime halves or compare the two actual square targets at five in their respective characteristics. Factor the remaining positive norm in ℤ&#91;√−2&#93;, including the prime three and the overlap at s. Test ordinary residual comparison also at characteristic five.

**Why it mattered in the search**

A detecting pair is forced in all the other two-stripped-square placements, including every fourth-power occurrence and the even fifth power divisible by three. This reduces the least-height question to a single positive norm equation while the outside multiplicities and odd labels can still vary.

**What this argument left unresolved**

A solution of the positive norm with s≥7 would still have to realize both corrected coordinate powers on the same generator and all the original edge gcds. The factorization does not bound its height or force the smaller norm to be a whole power. The control 32+49=81 checks the level-24 reference only. Local points with β=s at two, three and five illustrate the loss of the height exponent without supplying global edge multiplicities. Fewer than two stripped squares and a contradiction from a detecting pair remain outside the result.

**Sources cited in the record** · [S293](../sources/s226.md#s293) [S545](../sources/s526.md#s545) [S609](../sources/s601.md#s609)

[Read the note](../../proofs/ShallowSquarePairs.md) · [Lean (supporting steps)](../../lean/ShallowSquarePairs.lean) · [Source record (JSON)](../records/single-split-fifth-power-for-a-failed-square-pair.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ShallowSquarePairs.md](../../proofs/ShallowSquarePairs.md) — All-height placement reduction with signed rational and quadratic factorizations, full coefficients, cyclic subgroups, the two simultaneous comparisons, exact residual norm and original powers. The sole surviving equation is a necessary condition.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/BS.pdf#page=2>) — Theorem 1.1 at square coefficients 1, 2, 3 and 6. Section 2 gives the actual shallow curve, conductor and quartic good-reduction field, and Lemma 4.2 gives the trace away from the characteristic.
- **Reference** · [math.unideb.hu](<https://math.unideb.hu/sites/default/files/inline-files/lhszt.pdf#page=3>) — Hajdu–Tengely Lemma 3.4 excludes the signed cubic average at a nonunit prime-power root prime to three.
- **Reference** · [doi.org](<https://doi.org/10.1112/S0010437X04000983>) — Bennett–Vatsal–Yazdani Theorem 1.5 with α=0, C=2, β=1 on twice the cube half.
- **Lean · support** · [ShallowSquarePairs.lean](../../lean/ShallowSquarePairs.lean) `Beal.ShallowSquarePairs.two_square_traces` — All pairs of nonzero roots modulo five with distinct squares. The same file independently counts the reference trace and the residues of the one remaining model, and verifies the discriminant, cubic average and norm identities. Global descent and lowering are written proofs.

Recorded checks from the repository root

```sh
lean lean/ShallowSquarePairs.lean
```

</details>

**Uses**

- [Which even pair gcds and dyadic depths survive the square-target comparison?](squares.md#square-pair-restrictions-at-the-two-small-primes)
- [If two terms are squares outside 2 and 3 and the even term is divisible by 64, must some pair detect both labels?](squares.md#detecting-pair-at-high-dyadic-depth-with-two-stripped-squares)
- [Which signed square-target inputs exclude a rational 5-line on the marked Frey curve at high dyadic depth?](squares.md#marked-ten-isogeny-obstruction-for-a-signed-square-target)

**Extends**

- [If two terms are squares outside 2 and 3, must some pair have multiplicity gcd at most two?](support.md#detecting-pair-when-two-terms-are-squares-outside-six)

**See also**

- [Do the squarefree parts of the two summands bound the exponent on an odd right base?](squares.md#right-exponent-from-two-squarefree-summand-parts)

<a name="two-cubic-targets-from-distinct-shared-primes"></a>

### Which two prime exponents and cubic targets does a pair failure with two stripped cubes supply?

- **Setting** · A primitive positive equality X+Y=H of three nonunit powers with independently varying reduced labels, each 4 or an odd prime. For each term N let m&#95;N be the gcd of its valuations at its prime divisors above three, with empty gcd zero. A pair fails the test if its two m-values have gcd greater than two.
- **Additional condition** · All three pair tests fail. Two specified terms L and M are cubes after stripping 2 and 3. Write N for the third term. There is no height bound or restriction on the original exponents or outside prime supports.
- **Input** · All outside supports are nonempty in a failure, the collective gcd is one, and the three pair gcds are pairwise coprime. If any pair gcd is even, it has the form 2b₀ with b₀&gt;1 odd and prime to three. [ShallowSquarePairs.md](../../proofs/ShallowSquarePairs.md#the-one-remaining-norm)

**Conclusion under these assumptions**

The pair gcds on L,N and M,N each have a prime divisor at least five, and every two primes p,q chosen one from each are distinct. The same signed equality has a presentation of signature (p,p,3) targeting M and a presentation of signature (q,q,3) targeting L, with coefficients supported on 2 and 3 and pairwise coprime weighted roots in each.

**Argument**

The L,M pair accounts for three, so the other pair gcds are coprime to three. An odd one exceeds two. An even one has an odd factor greater than one by the shallow-square reduction. Pairwise coprimality makes the selected primes distinct. Isolate each cubic target and reduce small-prime valuations modulo the power on their actual term.

**Why it mattered in the search**

This supplies both comparison primes and both cubic targets for an all-height investigation in the two-stripped-cube branch. The original three labels remain free.

**What this argument left unresolved**

Prime selection alone leaves both primes unbounded. The subsequent all-height exclusion uses the level of the whole cubic target opposite the deep three-input.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S293](../sources/s226.md#s293) [S545](../sources/s526.md#s545) [S597](../sources/s526.md#s597) [S609](../sources/s601.md#s609) [S695](../sources/s676.md#s695) [S745](../sources/s676.md#s745) [S748](../sources/s676.md#s748)

[Catalogue entry](../../research/catalogue/part-05.md#two-cubic-targets-in-the-same-equality) · [Related note](../../proofs/ShallowSquarePairs.md) · [Source record (JSON)](../records/two-cubic-targets-from-distinct-shared-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [part-05.md](../../research/catalogue/part-05.md#two-cubic-targets-in-the-same-equality) — The prime selection for both odd and even pair gcds, both signed equations from the same triple, and the coefficient-support argument.
- **Reference** · [ShallowSquarePairs.md](../../proofs/ShallowSquarePairs.md#the-one-remaining-norm) — Every even pair gcd in a failure has the indicated form. Without this input an even gcd might be a pure power of two.

</details>

**Uses**

- [Which dyadic depths and signed placements can survive failure of all three pairs with two stripped squares?](squares.md#single-split-fifth-power-for-a-failed-square-pair)
- [Can two terms already rule out every common exponent above two after removing 2 and 3?](squares.md#two-terms-detect-common-exponents-outside-two-and-three)

<a name="odd-multiplicity-witness-away-from-a-companion-exponent"></a>

### Can one prime satisfy both multiplicity tests when the height is at most the cube of the radical?

- **Setting** · Let X+Y=H be a primitive positive equality of three nonunit powers of integer exponent at least three. Put V=XYH and R=rad(V). All actual prime exponents are available for each whole term, independently of the original presentation. Allow fourth powers, repeated labels and all placements.
- **Additional condition** · Assume H≤R³. There is no bound on the primes of odd or even multiplicity and no minimum-height assumption.
- **Input** · Some prime at least five has odd multiplicity in V. [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md#the-radical-inequality)
- **Input** · Some whole term w^p, p≥5 prime, has a prime ℓ≥5 on another term different from p with p not dividing vℓ(V). [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#two-ranges-with-a-reciprocal-pair)

**Unproved target**

For every such equality there exist a term w^p with p≥5 prime and a prime ℓ≥5 on a different term such that ℓ≠p and vℓ(V) is odd and indivisible by p. The prime ℓ may divide the even term and need not be the largest prime of odd multiplicity.

**Route considered**

Test simultaneous failure for all available whole exponents on the same equality. At each prime of odd multiplicity remove only its own characteristic from the product of eligible labels. Bound the radical with the simple primes of the odd-labelled bases and retain the fourth-power term separately. In the two-cube case keep the full p-divisible odd depths in both bases.

**Why it mattered in the search**

One place would give nontrivial inertia on the Frey curve's 4-torsion and p-torsion for the same individual equality, including a least counterexample in this range. Deriving a contradiction still requires an incompatible comparison or a further restriction.

**What this argument left unresolved**

For an uncovered equality at H≤R³, every presentation has a cube or fourth power and the product of eligible prime labels other than ℓ divides each odd vℓ(V) above three. With two distinct large labels the positive-gap cases have a finite unchecked range, and the nonpositive-gap cases remain subject to the exact simple-prime bound. If p is the sole eligible prime, every cube companion root must be d u² v^p with squarefree d|6p and gcd(v,6pu)=1. A fourth power contributes no odd multiplicity and the designated p-power can carry one itself. The coupled signed equations and these exact power conditions have not been excluded. A joint witness still leaves the forbidden divisor on the designated base to be forced.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S151](../sources/s151.md#s151) [S164](../sources/s151.md#s164) [S184](../sources/s151.md#s184) [S211](../sources/s151.md#s211) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S325](../sources/s301.md#s325) [S332](../sources/s301.md#s332) [S442](../sources/s376.md#s442) [S465](../sources/s451.md#s465) [S484](../sources/s451.md#s484) [S530](../sources/s526.md#s530) [S539](../sources/s526.md#s539) [S595](../sources/s526.md#s595) [S597](../sources/s526.md#s597) [S603](../sources/s601.md#s603) [S609](../sources/s601.md#s609) [S610](../sources/s601.md#s610) [S613](../sources/s601.md#s613) [S614](../sources/s601.md#s614) [S645](../sources/s601.md#s645) [S739](../sources/s676.md#s739) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S803](../sources/s751.md#s803)

[Catalogue entry](../../research/catalogue/part-02.md#an-odd-multiplicity-indivisible-by-a-companion-exponent) · [Related note](../../proofs/SquareBranchCubeRadical.md) · [Source record (JSON)](../records/odd-multiplicity-witness-away-from-a-companion-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md#the-radical-inequality) — Rules out the case in which every prime above three has even multiplicity under H≤R³. It does not specify a companion exponent.
- **Written argument · support** · [ReciprocalWitnesses.md](../../proofs/ReciprocalWitnesses.md#two-ranges-with-a-reciprocal-pair) — Forces a prime away from a companion label whose multiplicity is indivisible by it, with a reverse witness in this range. The forward multiplicity can be even under the stated conclusion.
- **Written argument · support** · [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md) — A fixed upper bound for the primes of odd multiplicity leaves finitely many heights under H≤R³. That statement allows isolated counterexamples.
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection) — At odd ℓ dividing V, the Frey curve is multiplicative with minimal discriminant valuation 2vℓ(V). At ℓ different from 2 and p its Tate parameter detects both claimed torsion actions if the same ℓ passes both tests.
- **Written argument · support** · [OddCompanionWitness.md](../../proofs/OddCompanionWitness.md) — Proves the entire requested range if all three terms admit prime labels ≥5, including repeated labels, and proves every signature through H≤R^(11/6). Gives the signed residual conditions when one or two terms have small labels, an absolute cutoff for failures in the positive-gap mixed rows, and qualitative finiteness of failures outside three smallest-label pairs.

</details>

**Uses**

- [Can the square branch be ruled out whenever the height is at most the cube of the radical?](squares.md#square-branch-height-exceeds-the-cube-of-the-radical)
- [When does a height-to-radical bound force reciprocal witnesses on one pair with the forward witness away from its label?](witness.md#reciprocal-witnesses-at-bounded-radical-quality)

**See also**

- [Are there finitely many heights in the cubic radical range for each bound on the primes of odd multiplicity?](support.md#finite-heights-with-bounded-odd-multiplicity-primes)
- [Must one ramified prime also survive level lowering at an exponent of the same equality?](division.md#ramified-quadratic-prime-retained-at-an-exponent)
- [In which height ranges do the three powers force one off-characteristic prime of odd multiplicity indivisible by a companion label?](witness.md#joint-odd-witness-in-radical-and-large-label-ranges)
- [Which pairs of smallest labels can occur along unbounded heights without a companion witness of odd multiplicity?](witness.md#finite-odd-witness-failures-outside-three-small-label-pairs)

<a name="possible-prime-labels-on-the-square-branch"></a>

### Can a sixth power, a repeated reduced label, or the label set {3,5,7} occur on the square branch at any height?

- **Setting** · X+Y=H is primitive and positive, with all three terms nonunit whole powers. Any independently supplied reduced labels may be chosen.
- **Additional condition** · Every prime at least five dividing XYH has even valuation. The height and supports are unrestricted.
- **Input** · The odd terms are squares on opposite sides. At any height no fourth-power term occurs and no prime exponent at least five can be shared by two terms. [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md)

**Conclusion under these assumptions**

No term can be a whole sixth power. Every reduced presentation has three distinct odd prime labels with maximum at least eleven. A whole cube, if present, is the nonsquare even summand.

**Argument**

Pair a sixth power with an opposite-signed square and isolate the sixth power in the published primitive (2,n,6) classification. For a square fifth power apply the entire signed (2,3,7) list and test its square roots. For a nonsquare fifth power keep its full signed even base in both (2,5,6) orderings. Check repeated cubes directly by the signed even-target theorem and the rational group of y²=x³+1.

**Why it mattered in the search**

This excludes all six label placements for {3,5,7} on the square branch at every height, including when the even base has squarefree part 1,2,3 or 6. It supplies the uniform strict reciprocal margin in the height theorem.

**What this argument left unresolved**

Distinct odd prime labels with maximum at least eleven can pass this test. If a cube occurs it must be on the even nonsquare term. For a term of odd multiplicity above three the square-branch restrictions need not apply.

**Sources cited in the record** · [S530](../sources/s526.md#s530) [S610](../sources/s601.md#s610) [S645](../sources/s601.md#s645)

[Read the note](../../proofs/SquareBranchCubeRadical.md#the-signed-power-classifications) · [Lean (supporting steps)](../../lean/SquareBranchCubeRadical.lean) · [Computation (supporting steps)](../../scripts/verify_square_branch_cube_radical.py) · [Source record (JSON)](../records/possible-prime-labels-on-the-square-branch.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md#the-signed-power-classifications) — Checks signs, nonunits and primitivity, all placements and the arbitrary-height all-square case. The proof is independent of the signed (3,5,7) preprint.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/BeChDaYa-IJNT-2015.pdf#page=10>) — Bennett–Chen–Dahmen–Yazdani, Proposition 13 and §3.2. The only nonzero primitive signed j²±c^n=b⁶ for n≥3 has |b|=1. The proof treats n=5 unconditionally by its level-54 comparison.
- **Reference** · [math.mit.edu](<https://math.mit.edu/~poonen/papers/pss.pdf#page=1>) — Poonen–Schaefer–Stoll, Theorem 1.1, gives the complete signed primitive (2,3,7) list.
- **Reference** · [samirsiksek.github.io](<https://samirsiksek.github.io/siksek.github.io/papers/qr8.pdf#page=3>) — Chen–Siksek, Theorem 2 and Proposition 2.1(i), exclude an even target base for two primitive signed nonzero cubes, covering all reduced odd prime target labels.
- **Lean · support** · [SquareBranchCubeRadical.lean](../../lean/SquareBranchCubeRadical.lean) `Beal.SquareBranchCubeRadical.signed_fifth` — Both signed integer rewritings with the coefficient d inside the even fifth-power base. The Diophantine classifications are cited inputs to the written proof.
- **Computation · support** · [verify_square_branch_cube_radical.py](../../scripts/verify_square_branch_cube_radical.py) — PARI 2.15.4 checks the descent fields, rank zero and six rational points. The five listed square roots all miss fifth powers. The two newforms have trace 5 while the good local traces are −7,−4,2,8 and the multiplicative alternatives are ±32. The replay corroborates the finite data, and the cited proofs establish completeness.
  - The global Mordell curve y²=x³+1, the five nonzero signed list rows up to x sign, all F31 unit fifth powers satisfying equation (5) in §3.2, and the whole weight-two level-54 newspace with trivial character.

Recorded checks from the repository root

```sh
lean lean/SquareBranchCubeRadical.lean
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_square_branch_cube_radical.py
```

</details>

**Uses**

- [Can a fourth power occur on the square branch at any height?](squares.md#fourth-power-on-the-square-branch-at-any-height)

**Extends**

- [Which repeated prime and fourth-power placements can occur when all multiplicities above three are even?](squares.md#label-restrictions-with-even-multiplicities-above-three)

**See also**

- [Does one radical bound with exponent below two thirds cover every reduced signature?](witness.md#radical-below-two-thirds)

<a name="square-branch-height-exceeds-the-cube-of-the-radical"></a>

### Can the square branch be ruled out whenever the height is at most the cube of the radical?

- **Setting** · Let X+Y=H be a positive primitive equality of three nonunit integer powers. Each reduced exponent can independently be 4 or an odd prime. Write R for the product of the distinct prime divisors of XYH. Heights, prime supports and all placements of the even term are unrestricted at the outset.
- **Additional condition** · Assume that every prime at least five dividing XYH has even valuation in XYH. Test whether H≤R³ is impossible, including equality at the boundary.
- **Input** · The square branch excludes fourth powers at every height. Its remaining equalities have the form A^(2r)+(d v²)^e=C^(2s)=H with r,e,s odd primes and d in {1,2,3,6}. [part-01.md](../../research/catalogue/part-01.md#fourth-powers-on-the-square-branch-at-every-height)
- **Input** · The inequality R²&lt;d H^(1/r+1/e+1/s) and finiteness of square-branch heights under H≤R^K apply for rational 1≤K&lt;6. [part-01.md](../../research/catalogue/part-01.md#finite-heights-on-the-square-branch-below-radical-quality-six)

**Conclusion under these assumptions**

Every such square-branch equality satisfies H&gt;R³, with no fixed numerical bound on the exponents, the prime divisors of the bases or the height.

**Argument**

Exclude repeated labels. Among distinct odd primes only {3,5,7} escapes the upper reciprocal sum 103/165. Two published signed classifications eliminate this triple on the square branch. Raise the strict radical inequality to the power 165 and use 6^165&lt;(2^80)^7≤H^7.

**Why it mattered in the search**

Every counterexample of height at most the cube of its radical must have a prime at least five of odd multiplicity. This includes an isolated equality and every reduced presentation.

**What this argument left unresolved**

The square branch above R³ and the branch with odd multiplicity at some prime above three remain open. The result provides no absolute height cutoff.

**Sources cited in the record** · [S211](../sources/s151.md#s211)

[Catalogue entry](../../research/catalogue/part-01.md#the-cube-of-the-radical-on-the-square-branch) · [Related note](../../proofs/SquareBranchCubeRadical.md) · [Lean (supporting steps)](../../lean/SquareBranchCubeRadical.lean) · [Source record (JSON)](../records/square-branch-height-exceeds-the-cube-of-the-radical.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md) — Derives R³&lt;H for d=1,2,3,6, at arbitrary height and with all placements, allowed exponents and prime multiplicities. Gives the precise unconditional label exclusions used in the calculation.
- **Lean · support** · [SquareBranchCubeRadical.lean](../../lean/SquareBranchCubeRadical.lean) `Beal.SquareBranchCubeRadical.reciprocal_tail` — Clears the reciprocal sum symbolically for all ordered labels with lower bounds 3,5,11. In the same file Beal.SquareBranchCubeRadical.radical&#95;cube&#95;lt derives R³&lt;H from the cleared strict bound, d≤6 and H≥2^80.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/2410.21552#page=2>) — Sikora §2 verifies the relevant height ranges by minimum label. Below 2^80 nonunit labels are below 80 and the listed Fermat–Catalan solutions contain no eligible equality.
- **Written argument · support** · [SquareBranchRationalPoints.md](../../proofs/SquareBranchRationalPoints.md) — The complete rational-point list excludes a fourth power at every height on the square branch. It leaves all-odd prime labels open.
- **Written argument · support** · [part-01.md](../../research/catalogue/part-01.md#finite-heights-on-the-square-branch-below-radical-quality-six) — Provides the radical inequality and finiteness at K=3. It gives no evaluated list of the eligible heights.
- **Written argument · support** · [SquareProductDescent.md](../../proofs/SquareProductDescent.md#which-labels-remain) — At arbitrary height no prime label at least five can be shared by two square-branch terms.

Recorded checks from the repository root

```sh
lean lean/SquareBranchCubeRadical.lean
```

</details>

**Uses**

- [Can a sixth power, a repeated reduced label, or the label set {3,5,7} occur on the square branch at any height?](squares.md#possible-prime-labels-on-the-square-branch)
- [Can a fourth power occur on the square branch at any height?](squares.md#fourth-power-on-the-square-branch-at-any-height)
- [Are there finitely many square-branch heights at each fixed radical quality below six?](squares.md#finite-square-norm-heights-below-radical-quality-six)
- [Which repeated prime and fourth-power placements can occur when all multiplicities above three are even?](squares.md#label-restrictions-with-even-multiplicities-above-three)

**See also**

- [Does one radical bound with exponent below two thirds cover every reduced signature?](witness.md#radical-below-two-thirds)

<a name="descent-from-the-even-half-of-a-square-norm-root"></a>

### When do the two coordinate powers descend through the even half of the square-norm root?

- **Setting** · Take a primitive positive three-power equality, all bases nonunit, with the three reduced labels and prime supports independent.
- **Additional condition** · Consider B^e=d b²=c²−a², d=2,3,6, odd prime e, with c=c₀^s for an odd prime s and a=A^ρ for any actual ρ≥3. For the descent assume s∤aO, where O is the odd one of (c±a)/2. The condition allows s to divide the even half D. Assume minimum height only when excluding an original equality.
- **Input** · In this branch e≥7 already excludes an odd fourth power. The imaginary s-th root γ can be chosen for all three d. [SquareProductDescent.md](../../proofs/SquareProductDescent.md)

**Conclusion under these assumptions**

Write γ=f+g√(−d), let O₀,D₀ be the odd and even members of {(c₀±f)/2}. If D₀ is a power of exponent at least three, there is a primitive equality in three nonunit powers of height strictly below c₀=H^(1/(2s)). Thus at minimum height if s&gt;30 and e v₂(B)−2≥3, the original even half D has at least two distinct odd prime divisors, one already in D₀ and one new there. The other half O has a third distinct odd prime. No restriction is placed on additional primes on any base.

**Argument**

Factor each original half into the corresponding smaller half times a square. At primes dividing a prefactor the binomial factor is a unit except possibly at s. Therefore O₀ is an e-th power and |f| a ρ-th power under s∤aO. With D₀ a high power, |O₀−D₀|=|f| gives the smaller equality. Treat units by Mihăilescu. When dyadic depth is at least three, D₀ requires an odd prime at minimum height. Its primes divide dg and are disjoint from the two first primes in the original halves.

**Why it mattered in the search**

Excludes the specified configurations even when c₀ has no proper power, the original D has multiplicity gcd one, and arbitrarily many odd primes divide B. The descent uses both genuine companion powers on the same smaller conic point.

**What this argument left unresolved**

The equality need not give a high power on D₀. A correction at s|aO can remove a prefactor exponent. When a has no exponent above two, |f| may remain only a square. When c has no odd prime exponent, the odd-index argument does not start. Thus d=2,3,6 still have surviving cases at minimum height.

**Sources cited in the record** · [S316](../sources/s301.md#s316)

[Read the note](../../proofs/SquareNormHalves.md#the-strict-descent) · [Computation (supporting steps)](../../scripts/verify_square_norm_halves.py) · [Source record (JSON)](../records/descent-from-the-even-half-of-a-square-norm-root.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareNormHalves.md](../../proofs/SquareNormHalves.md) — Handles both parities of the ordered halves, either sign of the smaller difference, all units, coprimality, the height reduction and the separate prime counts at s&gt;30.
- **Reference** · [doi.org](<https://doi.org/10.1515/crll.2004.048>) — Mihăilescu's theorem rules out consecutive nonunit powers when both exponents are at least three.
- **Computation · support** · [verify_square_norm_halves.py](../../scripts/verify_square_norm_halves.py) — Certifies the polynomial induction step at every odd index by interpolation, including both signed half identities. The implication from actual power hypotheses and least height is a written proof.
  - All four values 0,…,3 of each of L,M and all three values 0,…,2 of each of the two coordinate variables.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_square_norm_halves.py
```

</details>

**Uses**

- [Which primitive divisors does the square norm place on the two halves and the odd leg?](squares.md#three-orders-in-a-square-norm-lehmer-pair)

**Extends**

- [Must a least-height counterexample have a prime above three of odd multiplicity?](division.md#odd-multiplicity-above-three-at-least-height)

**See also**

- [Which repeated prime and fourth-power placements can occur when all multiplicities above three are even?](squares.md#label-restrictions-with-even-multiplicities-above-three)
- [Can a primitive Beal equality in three squares have minimum height?](squares.md#descent-from-a-primitive-equality-in-three-squares)

<a name="three-orders-in-a-square-norm-lehmer-pair"></a>

### Which primitive divisors does the square norm place on the two halves and the odd leg?

- **Setting** · Take a primitive positive three-nonunit-power equality at any height, with reduced labels independently 4 or an odd prime and all multiplicities free.
- **Additional condition** · Take the nonsquare even term B^e=c²−a²=d b² on the even-multiplicity branch, with d=2,3,6, e an odd prime, B=d v², and c=c₀^s for an available odd prime s. Write a=A^ρ, where ρ may be two.
- **Input** · The oriented imaginary factor has an s-th root in the maximal order, including d=s=3. [SquareProductDescent.md](../../proofs/SquareProductDescent.md#the-two-norm-factors-outside-the-split-case)

**Conclusion under these assumptions**

For each j=s,2s,4s with j&gt;30 one Lehmer pair supplies a distinct prime where τ=γ/c₀ has exact order j. The first two primes divide b on (c−a)/2 and (c+a)/2, respectively, are at least 2s−1 and have vℓ(b)=e vℓ(v). The third divides a, is at least 4s−1 and has vℓ(a)=ρ vℓ(A). If s&gt;30 and B has at most two distinct odd primes, then d=2, e≥5, k=e v₂(B)−2≥3 is odd, c₀=2^k+1, s divides both a and 2^k−1, and ρ divides 1+v&#95;s(2^k−1).

**Argument**

Choose integral γ=f+g√(−d) with square norm, normalize the Eisenstein root at two, and take α²=γ, β its conjugate, αβ=c₀. The powers α^s±β^s give integral factors on the two different halves. Apply Bilu–Hanrot–Voutier to this pair at the three indices, identify reduction orders in the quadratic norm-one group and compute valuations. With only two odd primes on B, g is dyadic and factoring c₀²−f² forces the two-prime boundary.

**Why it mattered in the search**

Excludes any actual half or odd leg lacking its required first divisor, even with additional primes on the other terms. On a two-odd-prime even base the classes 3 and 6 are excluded at all heights for s&gt;30 and the class 2 requires the stated correction.

**What this argument left unresolved**

The theorem supplies first primes with the required multiplicities if a genuine equality exists. Reindexing shows that depths at specified primes can grow even with square norm. It does not make the whole coordinates powers. Indices at most 30 receive no general existence assertion here, and c with no odd prime root label is outside this orientation.

**Sources cited in the record** · [S313](../sources/s301.md#s313)

[Read the note](../../proofs/SquareNormHalves.md#three-orders-on-the-actual-coordinates) · [Computation (supporting steps)](../../scripts/verify_square_norm_halves.py) · [Source record (JSON)](../records/three-orders-in-a-square-norm-lehmer-pair.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareNormHalves.md](../../proofs/SquareNormHalves.md) — Constructs the one nondegenerate pair, locates each distinct prime and its valuation, and handles signs, dyadic factors, the ramified cubic index and the two-prime exception.
- **Reference** · [doi.org](<https://doi.org/10.1515/crll.2001.080>) — Bilu–Hanrot–Voutier, §1 and Theorem 1.4. Every Lehmer index above 30 has a primitive prime divisor under the pair hypotheses verified here.
- **Computation · support** · [verify_square_norm_halves.py](../../scripts/verify_square_norm_halves.py) — Certifies the three orders and first valuations one, then exactly 5,5,7 after reindexing. Dyadic depth five passes. A distinct prime on each leg has term valuation two, so only the target is a global Beal power.
  - γ=−7+4√(−2), c₀=9, s=31, the primes 61,69191,32768829230393, and J=61⁴·69191⁴·32768829230393⁶. Independently check the other leg primes 7 and 280487.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_square_norm_halves.py
```

</details>

**Uses**

- [How many odd primes must divide the even base when both odd terms are squares?](squares.md#two-odd-primes-in-the-even-base-of-an-odd-square-equality)

**Extends**

- [Must a least-height counterexample have a prime above three of odd multiplicity?](division.md#odd-multiplicity-above-three-at-least-height)
- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)

<a name="sixth-power-height-exclusion-when-all-three-pairs-fail"></a>

### Must a failure of all three pair tests have height above the sixth power of its radical?

- **Setting** · At any height, X+Y=H is positive and primitive, each term a nonunit power with an independently chosen reduced label (4 or an odd prime). Put R=rad(XYH).
- **Additional condition** · All three pair gcds of term multiplicities above three exceed two. No square assumption, bound on H, or restriction on prime supports is required.
- **Input** · The three edge gcds are pairwise coprime, the outside orders are multiples of the incident products, and R&gt;10^7. [BoundedRadicalQuality.md](../../proofs/BoundedRadicalQuality.md#the-fifth-power-exclusion)
- **Input** · If each stripped term is a cube or fourth power, two and three have separate owners with genuine distinct prime labels at least five. The stripped parts of the even term and the term prime to six each have a unique degree among three and four. [MixedPowerAssignments.md](../../proofs/MixedPowerAssignments.md#the-remaining-coefficient-equations)

**Conclusion under these assumptions**

One has R&lt;6H^(1/7) and H&gt;R^6. Consequently every primitive three-power equality through H≤R^6 has a detecting pair. At sorted edges (3,4,5) the corrected reciprocal exponent is at most 9/70, and (3,4,7) cannot occur.

**Argument**

Only edges (3,4,5) and (3,4,7) exceed 1/7 in the raw reciprocal sum. Degrees 3 and 4 cover every vertex, so the mixed theorem puts the outside order 12 on the odd multiple of three. The even-square edge forces the opposite edge to be a power of five. Its endpoints prevent an actual label five at the order-12 vertex by the collective gcd, leaving a genuine label at least seven there.

**Why it mattered in the search**

Extends the all-height guarantee of two reciprocal multiplicity witnesses to H≤R^6 even when the unrestricted parity question is unresolved. An equality with a detecting pair can still exist.

**What this argument left unresolved**

Heights above R^6 can still fail the pair test subject to R&lt;6H^(1/7). Even where guaranteed, the pair's witnesses alone do not exclude an equality or force a forbidden prime divisor of a designated base.

**Possible sources in related files** · [S125](../sources/s076.md#s125) [S137](../sources/s076.md#s137) [S155](../sources/s151.md#s155) [S206](../sources/s151.md#s206) [S211](../sources/s151.md#s211) [S332](../sources/s301.md#s332) [S530](../sources/s526.md#s530) [S539](../sources/s526.md#s539) [S597](../sources/s526.md#s597) [S603](../sources/s601.md#s603) [S613](../sources/s601.md#s613) [S636](../sources/s601.md#s636) [S744](../sources/s676.md#s744) [S769](../sources/s751.md#s769) [S789](../sources/s751.md#s789)

[Read the note](../../proofs/SquarePairDetection.md#the-sixth-power-height-exclusion) · [Lean (supporting steps)](../../lean/SquarePairDetection.lean) · [Computation (supporting steps)](../../scripts/verify_full_support.py) · [Source record (JSON)](../records/sixth-power-height-exclusion-when-all-three-pairs-fail.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquarePairDetection.md](../../proofs/SquarePairDetection.md#the-sixth-power-height-exclusion) — All ordered edge sizes, both exceptional triples, the correction from the actual label at the identified vertex, the support floor, and every placement of all terms.
- **Lean · support** · [SquarePairDetection.lean](../../lean/SquarePairDetection.lean) `Beal.SquarePairDetection.seven_times_edge_sum` — Universal cleared reciprocal inequality outside the two exceptional triples, including the unbounded tail.
- **Lean · support** · [SquarePairDetection.lean](../../lean/SquarePairDetection.lean) `Beal.SquarePairDetection.twelfth_power_gain` — Exact 9/70 bound on 1/20+1/15+1/(12s) for all s≥7 and comparison with 1/7.
- **Computation · support** · [verify_full_support.py](../../scripts/verify_full_support.py) — Power-multiplicity filter establishing the radical floor used after the analytic inequality.
  - The two hash-pinned complete S-unit tables, including all 432,408 primitive sums of radical at most 10^7.
- **Lean · support** · [SquarePairDetection.lean](../../lean/SquarePairDetection.lean) `Beal.SquarePairDetection.sixth_power_floor` — Exact integer comparison 6^7&lt;10^7.

Recorded checks from the repository root

```sh
lean lean/SquarePairDetection.lean
python3 -B scripts/verify_full_support.py
```

</details>

**Uses**

- [Which pair gcds can survive when two and three occupy different terms?](support.md#whole-pair-restrictions-in-the-split-placement)
- [Must the cube and fourth-power tests succeed on the same term?](support.md#both-power-tests-on-one-term-at-every-height)

**Extends**

- [Must a counterexample on which every pair fails have height strictly above the fifth power of its radical?](strategy.md#fifth-power-height-exclusion-when-all-three-pairs-fail)
- [If two terms are squares outside 2 and 3, must some pair have multiplicity gcd at most two?](support.md#detecting-pair-when-two-terms-are-squares-outside-six)

<a name="square-pair-restrictions-at-the-two-small-primes"></a>

### Which even pair gcds and dyadic depths survive the square-target comparison?

- **Setting** · A primitive positive equality in three nonunit powers of independent reduced labels at any height. For each term m is the gcd of all its multiplicities at primes above three, zero for empty support.
- **Additional condition** · All three pair gcds exceed two and one is even. In the split placement U owns two, V owns three, W is prime to six, a,b,c are the gcds on UV,UW,VW, and α,β are the full small-prime depths on U,V.
- **Input** · The three gcds are pairwise coprime. In the split placement c is odd, 3∤m&#95;U, and an even a forces b to be a power of five. [SharedWholeTerms.md](../../proofs/SharedWholeTerms.md#an-exclusion-at-every-height)

**Conclusion under these assumptions**

In the split placement gcd(c,β)=1. For even a, 5∤α. Odd β then forces α=4 and a comparison at level 72, while even β requires a rational 5-isogeny of the square-target curve. For even b one has 2∥b. Even α forces α=4 and V a cube. At α≥6 one has α odd, a a power of five and a rational 5-isogeny. At α=4,5 each prime p≥7 dividing a requires p∤β and the unique level-24 comparison. In the co-owned two-odd-squares exception neither incident edge of the even fifth power contains five. At least one has a prime p≥7 and requires level 24.

**Argument**

Keep the signed integer roots in both orderings. Use Bennett–Skinner with the full dyadic depth, the tame inertia action at three for squarefree coefficient 3, and lower conditionally on irreducibility at five. Factor the signed difference of two squares at even depth. For a fourth power on W use the cube-and-fourth theorem and Bennett–Ellenberg–Ng.

**Why it mattered in the search**

Rules out families of even-edge failures without bounding labels, prime supports or base multiplicities. The comparison at five distinguishes a forced rational line from an absent newform.

**What this argument left unresolved**

The marked-isogeny theorem has since excluded both placements at dyadic depth at least six. The subsequent single-split-fifth-power-for-a-failed-square-pair result excludes all depth-four and co-owned placements. Its equation (2) retains one level-24 comparison.

**Sources cited in the record** · [S137](../sources/s076.md#s137) [S332](../sources/s301.md#s332) [S597](../sources/s526.md#s597)

[Read the note](../../proofs/SquarePairDetection.md#the-signed-equations-in-the-even-edge-case) · [Lean (supporting steps)](../../lean/SquarePairDetection.lean) · [Source record (JSON)](../records/square-pair-restrictions-at-the-two-small-primes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquarePairDetection.md](../../proofs/SquarePairDetection.md#the-signed-equations-in-the-even-edge-case) — All owners, heights and signs; exact edge and whole-label conditions, signed coprime factors, and discriminant, inertia and weight-two arguments in the following two sections.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>) — Bennett–Skinner Theorems 1.1–1.2, Lemma 2.1, Corollary 3.1 and Lemmas 3.2–3.3. The auxiliary prime can be a stripped exponent. The automatic irreducibility assertion used here starts at seven.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1307.3162#page=7>) — Freitas–Siksek, Theorem 7, over Q for a modular irreducible Frey representation, semistable and finite flat at p, also at p=5.
- **Reference** · [people.math.wisc.edu](<https://people.math.wisc.edu/~ellenberg/BeElNgdraftFINAL.pdf#page=1>) — Bennett–Ellenberg–Ng Theorem 1 excludes the odd-depth positive fourth power plus twice a square when the fourth-power root exceeds one and the target exponent is at least four.
- **Lean · support** · [SquarePairDetection.lean](../../lean/SquarePairDetection.lean) `Beal.SquarePairDetection.small_modular_curves` — Exact indices, cusp and elliptic-point counts at levels 6,8,12,18,24,36,72. Level 24 also agrees with LMFDB 24.2.a.a. The lowering and signed Diophantine arguments are written.

Recorded checks from the repository root

```sh
lean lean/SquarePairDetection.lean
```

</details>

**Uses**

- [Do the two coprime halves of the odd square roots force a pair of terms with multiplicity gcd at most two?](remainders.md#pair-detection-from-the-two-odd-squares)
- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)

**Extends**

- [If two terms are squares outside 2 and 3, must some pair have multiplicity gcd at most two?](support.md#detecting-pair-when-two-terms-are-squares-outside-six)
- [Which pair gcds can survive when two and three occupy different terms?](support.md#whole-pair-restrictions-in-the-split-placement)

**See also**

- [If two terms are squares outside 2 and 3 and the even term is divisible by 64, must some pair detect both labels?](squares.md#detecting-pair-at-high-dyadic-depth-with-two-stripped-squares)

<a name="two-term-level-lowering-at-the-squarefree-part"></a>

### Do two terms always have a bounded exponent or a modular comparison of bounded level?

- **Setting** · If a primitive positive equality X+Y=H exists in three nonunit powers of exponents greater than two, choose any one of least height across all signatures. All actual reduced labels (4 or an odd prime), signs after rearrangement, supports and square classes are allowed. D is the positive squarefree part of XYH and P(D) is its largest prime divisor, with P(1)=1.
- **Setting** · Count a term immediately if any of its actual reduced labels is at most b(D)=max(163,P(D)). For a larger actual prime p on U, choose either companion for the square side Cz², C positive and squarefree. The remaining signed companion has a unique pth-power-free coefficient in absolute value, yielding x^p+B y^p=Cz². Both choices are available without requiring a common pth root.
- **Input** · Bennett and Skinner give local conductor and weight computations for primitive weighted equations of this shape. The primes of the coefficients and the behaviour at the residual prime enter the comparison. [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>)

**Unproved target**

At least two distinct whole terms can be counted. In addition to the bounded-label rule, a term counts if there is an actual prime label p&gt;b(D) and a choice of square companion for which the residual Bennett–Skinner representation of the associated Frey curve occurs in weight two, with trivial character and level supported on primes dividing 2D and prime to p. The finite set of allowed levels is to be bounded effectively in D, including the conductor at 2.

**Route considered**

Compute the signed coefficient after extracting the maximal pth power from the unmarked companion. For each choice of square side determine the residual conductor, finite flatness or Serre weight at p, and dyadic conductor. Check simultaneous coverage on two actual terms using the three true powers at the same D. Track exactly which retained primes would prevent every orientation of a given label.

**Why it mattered in the search**

This would reduce the large labels on the covered terms to comparisons with finitely many modular forms per fixed D. It would apply to least counterexamples with disjoint labels as well as those with a shared exponent. A finite list of forms can still admit comparisons at unbounded residual primes.

**What this argument left unresolved**

On disjoint whole labels it is open whether at least two terms count. For two non-small terms to fail, every prime label on each must encounter a nondivisible valuation outside 2D on each of its two companions. Local powers at these primes, fixed D and exact addition allow this pattern. The construction lacks the two global powers on the odd terms. A finite target list alone gives no general exponent or height bound.

**Sources cited in the record** · [S332](../sources/s301.md#s332)

[Catalogue entry](../../research/catalogue/part-02.md#modular-levels-at-the-squarefree-part-on-two-terms) · [Related note](../../proofs/SquarePairDetection.md) · [Source record (JSON)](../records/two-term-level-lowering-at-the-squarefree-part.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-02.md](../../research/catalogue/part-02.md#modular-levels-at-the-squarefree-part-on-two-terms) — Canonical signed weighted presentation on any actual large prime label, with the complete residual coefficient and either possible square companion. The two-term coverage is proposed.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>) — Bennett–Skinner, sections 2 and 3, including Lemmas 2.1, 3.2 and 3.3, give the Frey models, tame levels, and hypotheses for a weight-two comparison. They do not assert the two-term coverage for independently labelled powers.
- **Written argument · support** · [SquarePairDetection.md](../../proofs/SquarePairDetection.md#the-modular-comparison-and-its-stopping-point) — A previous signed comparison fixes the coefficient primes at 2 and 3 using extra pair-multiplicity conditions.
- **Written argument · support** · [SharedPrimeGauss.md](../../proofs/SharedPrimeGauss.md#what-remains-with-or-without-the-shared-root) — On a disjoint pair the two cyclotomic norms after adjoining the missing root duplicate the original third power. The signed weighted equation keeps the unabsorbed integer coefficient.
- **Written argument · support** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#the-residual-conductor-and-the-weight) — For each ordered choice, a comparison exists if and only if p divides all multiplicities of the weighted companion outside 2D, including the multiplicity at p. The minimal level divides 2^8 times the square of the odd part of D. A shared label counts its two terms.
- **Written argument · support** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#coverage-when-the-whole-labels-differ) — Gives the exact failure criterion across all available labels. If an odd weighted companion lacks p in a successful ordering, every successful large label on that companion is effectively bounded in D. This does not ensure two successes.
- **Written argument · support** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#an-exact-additive-control-at-fixed-squarefree-part) — Primitive sums at D=2 preserve the addition, one exact power and assigned local powers at every identified blocking prime and exponent prime, with both orderings blocked. The two odd terms have maximal exponent two and cannot represent genuine Beal inputs.
- **Written argument · support** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#how-many-terms-can-succeed-above-the-bound) — Three successful designations above K(D) are impossible, including when labels repeat. Two odd successes above K(D) on disjoint labels force 3 to odd depth on the even term, which is weighted in both orderings and whose depth at 3 is divisible by neither odd-term label.

</details>

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Does the squarefree part bound two exponents when two terms share an odd prime exponent?](gaps.md#two-bounded-exponents-when-a-prime-label-is-shared)
- [Which prime divisors can disappear from the rational comparison at a large common exponent?](modular.md#omitted-primes-in-a-bounded-conductor-frey-comparison)
- [Can two terms already rule out every common exponent above two after removing 2 and 3?](squares.md#two-terms-detect-common-exponents-outside-two-and-three)

<a name="descent-from-a-primitive-equality-in-three-squares"></a>

### Can a primitive Beal equality in three squares have minimum height?

- **Setting** · Take a primitive positive equality in three nonunit powers with each label independently 4 or an odd prime. Supports and prime multiplicities are unrestricted.
- **Additional condition** · Assume all three terms are squares, equivalently their product is square by primitivity. Write a²+b²=c²=H with b even. Minimum height is used only for the final exclusion.

**Conclusion under these assumptions**

At every height none of the three terms can be a fourth power. For a=A₀^r and b=B₀^t with any surviving odd prime root labels, there is a smaller primitive positive three-nonunit-power equality with labels r,r,t and height at most √(2(c+a))&lt;2H^(1/4). Thus the product of the three terms of any least counterexample is nonsquare.

**Argument**

Factor (c+b)(c−b)=a² as coprime positive 2r-th powers h^(2r),j^(2r). Mihăilescu rules out j=1. Divide just the factor of dyadic valuation one in (h^r+j^r)(h^r−j^r)=2b by two. The untouched even factor is a full t-th power. For root label two use Bennett–Skinner and Bruin, or apply the existing odd-prime witness to the secondary primitive sum m²+n² when a is square and t≥5.

**Why it mattered in the search**

Removes the square even term at minimum height whenever both odd terms are squares, independently of the number of odd prime factors of the even base or a common label on the odd roots.

**What this argument left unresolved**

The smaller equality need not have square product. An equality of nonminimal height with all three terms squares and no fourth power, or a least equality with nonsquare product, is still open.

**Sources cited in the record** · [S279](../sources/s226.md#s279) [S332](../sources/s301.md#s332)

[Read the note](../../proofs/SquareProductDescent.md#the-split-descent) · [Computation (supporting steps)](../../scripts/verify_square_product_descent.py) · [Source record (JSON)](../records/descent-from-a-primitive-equality-in-three-squares.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareProductDescent.md](../../proofs/SquareProductDescent.md#the-split-descent) — Both signs, the unit smaller factor, all fourth-power placements, coprimality, height and minimality.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>) — Bennett–Skinner Theorem 1.1 for coefficients 1 and 2. The note also checks the rational X₀(14) issue at exponent seven.
- **Reference** · [doi.org](<https://doi.org/10.1023/A:1001529706709>) — Bruin Theorem 1 excludes every nonzero primitive solution at (4,6,2).
- **Written argument · support** · [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-equality-supplies-a-transvection) — Ribet's theorem supplies an odd prime of multiplicity indivisible by t for every primitive additive sum of dyadic depth at least three and prime t≥5, including the secondary sum.
- **Computation · support** · [verify_square_product_descent.py](../../scripts/verify_square_product_descent.py) — Certifies the polynomial identities by interpolation and the unique dyadic division for both signs. The all-height fourth-power exclusions and the descent use written proofs.
  - All pairs in {0,1,2,3,4}² for identities of degree at most four in each variable, and all odd residues modulo 4.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_square_product_descent.py
```

</details>

**Extends**

- [Must a least-height counterexample have a prime above three of odd multiplicity?](division.md#odd-multiplicity-above-three-at-least-height)
- [How many odd primes must divide the even base when both odd terms are squares?](squares.md#two-odd-primes-in-the-even-base-of-an-odd-square-equality)

<a name="finite-square-norm-heights-below-radical-quality-six"></a>

### Are there finitely many square-branch heights at each fixed radical quality below six?

- **Setting** · Every positive primitive equality X+Y=H with three nonunit integer powers labelled independently by 4 or odd primes. Put R=rad(XYH).
- **Additional condition** · Require G=2, the gcd of all valuations of XYH at its prime factors above three. Either fix a rational 1≤K&lt;6 and impose H≤R^K, or require a whole fourth power and allow any height.
- **Input** · The odd terms are squares of genuine powers, the even term is their difference, and its squarefree part divides six. A whole fourth power cannot occur when all three terms are squares. Otherwise a fourth power requires the even exponent to be 3 or 5. [SquareProductDescent.md](../../proofs/SquareProductDescent.md)

**Conclusion under these assumptions**

For each rational 1≤K&lt;6, every primitive G=2 equality with H≤R^K belongs to a computable finite list of fixed hyperbolic generalized Fermat equations. In particular there are only finitely many heights. With a fourth-power term, a finite list works at every height without a radical condition.

**Argument**

Bound the median of the three root indices by 9K/(6−K) in the absence of fourth powers. If a fourth power occurs, retain its exponent and twice the even term’s prime label. Keep those two fixed powers, represent the third term as a square with its fixed coefficient, and apply Darmon–Granville to proper solutions.

**Why it mattered in the search**

This constrains actual equalities with independently varying labels and support. Computing the eligible points would decide the indicated subsets of the square branch. Finiteness permits an isolated counterexample.

**What this argument left unresolved**

Determine the eligible rational points or bound their heights effectively. Without a fourth power the argument supplies no conclusion at K≥6 or with no height-to-radical restriction. The G=1 case is outside this proof.

**Sources cited in the record** · [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-01.md#finite-heights-on-the-square-branch-below-radical-quality-six) · [Related note](../../proofs/SquareProductDescent.md) · [Source record (JSON)](../records/finite-square-norm-heights-below-radical-quality-six.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [part-01.md](../../research/catalogue/part-01.md#finite-heights-on-the-square-branch-below-radical-quality-six) — Gives the strict radical inequality, median bound, fourth-power argument, the two possible coefficient formulas, properness and both hyperbolic bounds. At K=5 the median is less than 45 when there is no fourth power.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville, Theorem 2 gives finiteness of the proper integer solutions for fixed nonzero coefficients and 1/p+1/q+1/r&lt;1.

</details>

**Uses**

- [Can a primitive Beal equality in three squares have minimum height?](squares.md#descent-from-a-primitive-equality-in-three-squares)
- [Which repeated prime and fourth-power placements can occur when all multiplicities above three are even?](squares.md#label-restrictions-with-even-multiplicities-above-three)

**See also**

- [Are there only finitely many heights of bounded radical quality on which all three pairs fail?](strategy.md#finiteness-at-bounded-radical-quality)
- [Which orders do the companion roots and the two quadratic norm ratios supply on the designated base?](witness.md#companion-root-subgroup-in-the-two-square-norms)

<a name="label-restrictions-with-even-multiplicities-above-three"></a>

### Which repeated prime and fourth-power placements can occur when all multiplicities above three are even?

- **Setting** · A primitive positive equality in three nonunit powers with independent reduced labels and arbitrary base multiplicities, at any height.
- **Additional condition** · For the repeated-prime conclusion assume all valuations of XYH at prime divisors above three are even. For the fourth-power conclusion it suffices that both odd terms are squares and the even term carries a prime label e≥7.

**Conclusion under these assumptions**

Under the first hypothesis no two terms can both admit the same prime exponent p≥5. Under the second, neither odd term can be a fourth power.

**Argument**

Isolate the term outside a shared pair as Cz² with C=1,2,3,6 and absorb signs into the p-th powers. For an odd fourth power the odd-square halves give a primitive signed x^e+2^(e−2)y^e=z². Apply Bennett–Skinner Theorems 1.1 and 1.2, respectively, including all exceptions and the unit product at even base two.

**Why it mattered in the search**

For either indicated disallowed placement the even-multiplicity branch is excluded without a height or support bound. With two square odd terms the fourth-power restriction also covers even terms of arbitrary squarefree part.

**What this argument left unresolved**

Different odd labels, a repeated label three, or one odd fourth power when the even term has small exponent can escape these two comparisons. No coprime-base equality is constructed.

**Sources cited in the record** · [S332](../sources/s301.md#s332) [S596](../sources/s526.md#s596)

[Read the note](../../proofs/SquareProductDescent.md#which-labels-remain) · [Source record (JSON)](../records/label-restrictions-with-even-multiplicities-above-three.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareProductDescent.md](../../proofs/SquareProductDescent.md#which-labels-remain) — Checks coefficients, both signs, primitivity, exponent seven, nonunits and the power-of-two boundary.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>) — Bennett–Skinner Theorem 1.1 for C∈{1,2,3,6} and Theorem 1.2 for C=1, α=e−2≥2.
- **Reference** · [people.math.harvard.edu](<https://people.math.harvard.edu/~elkies/nature.html>) — Both rational noncusps of X₀(14) have complex multiplication. Bennett–Skinner Corollary 2.2 excludes them on the nonunit inputs at seven.

</details>

**Extends**

- [Must a least-height counterexample have a prime above three of odd multiplicity?](division.md#odd-multiplicity-above-three-at-least-height)

**See also**

- [How many odd primes must divide the even base when both odd terms are squares?](squares.md#two-odd-primes-in-the-even-base-of-an-odd-square-equality)

<a name="two-terms-detect-common-exponents-outside-two-and-three"></a>

### Can two terms already rule out every common exponent above two after removing 2 and 3?

- **Setting** · If any primitive positive equality X+Y=H exists with three nonunit integer bases and independently varying reduced exponents (4 or an odd prime), take any such equality minimizing H over all signatures. Let mᵢ be the gcd of the valuations at primes greater than 3 of term i, with gcd of an empty set defined to be zero.
- **Input** · For every such equality at every height G=gcd(m₁,m₂,m₃) is one or two. Each prime belongs to at most one term by primitivity. [FreyDivisionFields.md](../../proofs/FreyDivisionFields.md#the-common-exponent-outside-two-and-three)

**Proposed statement left undecided**

Every least-height equality in the setting has a pair i≠j with gcd(mᵢ,mⱼ) equal to one or two. The choice of pair may depend on the equality.

**What was tried**

Keep the entire dyadic and triadic valuations on their unique terms. Isolate the even power in signed binomial equations. When the odd terms are squares, transfer each pair involving the even term to one of two primitive sums on the same coprime halves. At depth five use a second factorization for the fourth-power case. At G=1 test a common rational rescaling of the three remaining coefficients.

**Why it mattered in the search**

This would eliminate the case where every pair of terms shares an exponent greater than two outside 2 and 3. For each member of the selected pair, the other supplies a prime greater than 3 of multiplicity indivisible by the first member’s actual label. A further argument is needed to turn those primes into a contradiction.

**What this argument left unresolved**

Only G=1 can still have all three pair gcds above two. Both tests on the even term must fail. At least one odd term must be nonsquare unless the even term E satisfies 2⁵∥E and 3|E. No general obstruction to the remaining weighted equation or smaller primitive three-power equality is proved. A successful pair supplies two companion witnesses and no prescribed forbidden base divisor.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S151](../sources/s151.md#s151) [S164](../sources/s151.md#s164) [S184](../sources/s151.md#s184) [S279](../sources/s226.md#s279) [S291](../sources/s226.md#s291) [S293](../sources/s226.md#s293) [S316](../sources/s301.md#s316) [S332](../sources/s301.md#s332) [S442](../sources/s376.md#s442) [S465](../sources/s451.md#s465) [S484](../sources/s451.md#s484) [S539](../sources/s526.md#s539) [S595](../sources/s526.md#s595) [S596](../sources/s526.md#s596) [S613](../sources/s601.md#s613) [S614](../sources/s601.md#s614) [S645](../sources/s601.md#s645) [S766](../sources/s751.md#s766) [S769](../sources/s751.md#s769) [S803](../sources/s751.md#s803)

[Catalogue entry](../../research/catalogue/part-01.md#common-exponents-on-pairs-of-terms-outside-two-and-three) · [Related note](../../proofs/SquareProductDescent.md) · [Lean (supporting steps)](../../lean/PairedMultiplicities.lean) · [Source record (JSON)](../records/two-terms-detect-common-exponents-outside-two-and-three.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [part-01.md](../../research/catalogue/part-01.md#common-exponents-on-pairs-of-terms-outside-two-and-three) — The gcd identities give the selected pair when one mᵢ is zero. In any remaining failure the part of term i supported on primes above 3 is a (G dᵢⱼ dᵢₖ)th power with pairwise coprime dᵢⱼ. The example 15,21,35 is a pattern of multiplicities and makes no assertion of an additive equality.
- **Written argument · support** · [SquareProductDescent.md](../../proofs/SquareProductDescent.md#which-labels-remain) — On the branch G=2, genuine prime exponents at least five cannot be shared by two whole terms. Exponents shared after removing 2 and 3 need not apply to whole terms.
- **Written argument · support** · [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#proof-for-the-two-values-of-the-total-gcd) — Proves the desired pair at all heights on the entire G=2 branch, and on G=1 with two odd squares except possibly when the even term has valuation five at two and is divisible by three. Neither proof fixes a signature, support, or prime in advance.
- **Written argument · support** · [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#when-the-two-odd-terms-suffice) — At every height the odd pair works if the even term has cube-free part 1,2,3,4 or 9, or satisfies the stated squarefree criterion with neither odd term divisible by three. The full triadic valuation from the original power avoids the possible exception (α,C)=(1,2) in Bennett–Vatsal–Yazdani.
- **Written argument · support** · [PairedMultiplicities.md](../../proofs/PairedMultiplicities.md#the-remaining-global-equation) — Gives the signed G=1 equation with exact small-prime owners, original power conditions and the obstruction to absorbing its coefficients by a common scale. The family 14^(rs)+51^(rt) has two global powers and a local st-th root at two and three. Its sum has valuation one at five, so it supplies no genuine counterexample.
- **Lean · support** · [PairedMultiplicities.lean](../../lean/PairedMultiplicities.lean) `Beal.PairedMultiplicities.control_mod_twenty_five` — For every pair of exponents congruent to one modulo twenty, the control sum is fifteen modulo twenty-five. Lean also checks the residue lemmas cited in the square-branch record. The written proof covers the global deductions.

Recorded checks from the repository root

```sh
lean lean/PairedMultiplicities.lean
```

</details>

**Uses**

- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](division.md#common-exponent-of-multiplicities-outside-two-and-three)

**See also**

- [Which repeated prime and fourth-power placements can occur when all multiplicities above three are even?](squares.md#label-restrictions-with-even-multiplicities-above-three)
- [Do bounded prime exceptions force a comparison with finitely many rational elliptic curves?](division.md#fixed-rational-curves-for-a-common-prime-exponent)

<a name="a-forced-odd-prime-in-the-global-gap-curve-comparison"></a>

### Can an odd prime forced by the squarefree parts distinguish the global comparisons?

- **Setting** · Fix N=sf(XYH(X−Y)) for a primitive equality X+Y=H, X&gt;Y=w^s&gt;1. Each of X,Y,H is a whole power with its own reduced exponent, either 4 or an odd prime. Set g=X−Y and L=Q(√g,√X,√H). Allow every rank, height and placement of the even term.
- **Additional condition** · Work on sf(Y) in {1,2}, 3∤Y, with s a sufficiently large prime in terms of N. For the test of the specific twist at the same time as its match at 2 and 3, further restrict to 6|X and v₂(X)≥8.
- **Input** · Each sign gives a lower-level comparison from a finite list over L, with rational Hecke eigenvalues, level supported above 2 and trace +2 at the places over 3. A given comparison need not descend to a rational curve or admit a known elliptic realization. [SquareSummandThree.md](../../proofs/SquareSummandThree.md#dyadic-level-and-rational-eigenvalues)
- **Input** · On the specified even-larger-summand placement the terms give one eligible twist for each sign with the correct conductor and full local s-torsion match at 2 and 3. The global comparison may involve another form. [SquareSummandThree.md](../../proofs/SquareSummandThree.md#a-twist-supplied-by-the-integer-point)

**Unproved target**

For every such primitive three-power equality and every tuple of one admissible lowered form per sign, does some sign have a place above an actual prime ℓ≥5 dividing the squarefree part of g, X or H where its signed cubic and its designated form have different Frobenius traces? Determine what the squarefree allocation forces and the scope of any result proved for a specified target or placement.

**Route considered**

Locate an odd-multiplicity prime using the residues of the three radicands modulo 3 and 8. Compute the marked point counts at each actual prime of N using the ramified root field and the same quadratic character on both sides of the twist comparison. Compare rational halves of 2-points over the residue field and transport the actual root ratio through conjugate places.

**Why it mattered in the search**

Every input on the stated branch supplies an odd place to test. On explicit allocations this rules out the published twist tuple, or even every Galois-invariant quadratic-twist class for each marking. A bound for s needs a discrepancy for every possible tuple of fixed global forms.

**What this argument left unresolved**

The forced gap prime 3 mod 4 need not be 7 mod 16 by this argument. Primes passing the congruence filter still require exact traces. A discrepancy for one explicit tuple leaves other rational-eigenvalue Hilbert forms, including classes permuted nontrivially by Galois. The original whole powers supply no proved uniform exclusion of every such tuple. Fixed-N height finiteness in the remaining range and isolated counterexamples remain open.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S057](../sources/s001.md#s057) [S085](../sources/s076.md#s085) [S130](../sources/s076.md#s130) [S137](../sources/s076.md#s137) [S141](../sources/s076.md#s141) [S160](../sources/s151.md#s160) [S229](../sources/s226.md#s229) [S291](../sources/s226.md#s291) [S295](../sources/s226.md#s295) [S301](../sources/s301.md#s301) [S304](../sources/s301.md#s304) [S351](../sources/s301.md#s351) [S452](../sources/s451.md#s452) [S603](../sources/s601.md#s603) [S631](../sources/s601.md#s631)

[Catalogue entry](../../research/catalogue/part-03.md#a-forced-odd-prime-in-the-global-gap-curve-comparison) · [Related note](../../proofs/SquareSummandThree.md) · [Computation (supporting steps)](../../scripts/verify_gap_prime_traces.gp) · [Source record (JSON)](../records/a-forced-odd-prime-in-the-global-gap-curve-comparison.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [SquareSummandThree.md](../../proofs/SquareSummandThree.md#the-marked-trace-and-rational-descent) — Establishes the common trace at 3 and restrictions on rational base changes before the new test.
- **Written argument · support** · [SquareSummandThree.md](../../proofs/SquareSummandThree.md#a-twist-supplied-by-the-integer-point) — Gives the normalized family Gτ and the exact two-place match with the twist in one placement. The proof does not determine its Frobenius traces at the primes in the new question.
- **Written argument · support** · [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#rational-halves) — Gives the square-class obstruction from the actual even power, relevant to forcing an odd prime onto a radicand.
- **Written argument · support** · [SummandGapDoubling.md](../../proofs/SummandGapDoubling.md#finiteness-from-one-bounded-label) — Converts one bounded actual exponent into finiteness of heights at fixed N and arbitrary rank.
- **Written argument · support** · [GapPrimeTraces.md](../../proofs/GapPrimeTraces.md) — Proves the prime placements, finite exact test for the four twists and class restrictions on other targets. It identifies the additional global discrepancy required.
- **Computation · support** · [verify_gap_prime_traces.gp](../../scripts/verify_gap_prime_traces.gp) — Verifies all signed specializations on one complete eligible support and a two-power control for the full comparison space. Both controls have a certified failure of the third power.
  - Six primes of sf(XYH(X−Y)) for X=6^13 and Y=5^14, eight signed choices each; one CRT instance with Y=2^17, X an actual thirteenth power and v₁₁(H)=2.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_gap_prime_traces.gp")'
```

</details>

**Uses**

- [What are the lowered levels and the signed trace at three over the raw root fields?](squares.md#dyadic-level-and-marked-trace-at-three)
- [Can the actual roots supply a non-CM target matching at two and three for every sign?](squares.md#a-matching-twist-for-the-even-larger-summand)

**Extends**

- [Can the trace at 3 rule out the remaining modular comparisons at fixed N?](remainders.md#the-trace-at-three-for-square-or-twice-square-smaller-summands)

**See also**

- [Which elliptic targets can realize the marked trace and the dyadic inertia?](squares.md#elliptic-targets-for-the-marked-trace-at-three)
- [Can a two-torsion translate of the detecting point be a rational double?](gaps.md#no-rational-half-on-the-summand-gap-curve)
- [Does one bounded label give finitely many primitive heights at a fixed gap square class?](gaps.md#one-bounded-label-gives-finite-heights-on-the-summand-gap-curve)
- [Where does the squarefree gap invariant force an odd prime above three?](gaps.md#odd-primes-of-the-gap-invariant-in-every-placement)
- [Which actual endpoint primes can match the four dyadic reference twists?](gaps.md#the-endpoint-trace-test-for-the-dyadic-twist)
- [When do the same signed roots require different absolute traces at conjugate places?](gaps.md#different-trace-magnitudes-at-conjugate-gap-primes)

<a name="a-matching-twist-for-the-even-larger-summand"></a>

### Can the actual roots supply a non-CM target matching at two and three for every sign?

- **Setting** · Take a primitive positive three-power equality X&gt;Y=w^s&gt;1, H=X+Y; write g=X−Y and fix N=sf(XYHg). The labels on all three terms independently range over 4 and the odd primes. The results use no rank or support bound.
- **Setting** · Each sign uses d=−(A+C)/2 on the same primitive sum. The full local representation match applies to every rational prime s≥7. Identifying its conductor with the Hilbert comparison level uses the large-label lowering hypotheses.
- **Additional condition** · Restrict to sf(Y) in {1,2} and 3∤Y. In L=Q(√g,√X,√H), use the original cubic F on A=±√g, B=√X and C=±√H, without twisting its marking.
- **Additional condition** · For the exact conductor and full local torsion match assume 6|X and v₂(X)≥8. The even larger summand then supplies the depth, in particular whenever its reduced label exceeds seven. These divisibilities need not hold in other placements.

**Conclusion under these assumptions**

For every such input and each of its four signed cubics, the d-twist over L of y²=x³+2x²+2x is a modular non-CM elliptic curve, good at every odd place, with matching full local s-torsion and pairing at all places over 2 and 3, and with conductor equal to the lowered level. At fixed L its twisting classes lie in a computable finite set. For odd Y without the extra placement, twisting by the sum of the two unit roots at 3 still matches the trace and the required dyadic factor three in inertia.

**Argument**

Use AC=2d²−X and τ=√X/d to extract a common twist. At 3, τ reduces to zero. At 2 its valuation exceeds four. A single integral flex translation and scaling over a potential good field makes the perturbed and fixed curves have the same smooth special fibre and descent action. Control twisting valuations and conductors globally, and construct exact two-power sums by CRT.

**Why it mattered in the search**

The two local tests taken together permit a specific target supplied by the integer point even when both companion powers are retained. A congruence at all places or exclusion of this placement would require additional global information.

**What this argument left unresolved**

No global isomorphism on s-torsion is asserted. The exact match requires one placement and a dyadic depth. At 3|gH or at an even height the specific d need not yield the same local match. For even Y a mixed place excludes the potentially good reference. All three genuine powers still have to coexist globally.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S057](../sources/s001.md#s057) [S137](../sources/s076.md#s137) [S141](../sources/s076.md#s141) [S291](../sources/s226.md#s291) [S295](../sources/s226.md#s295) [S301](../sources/s301.md#s301) [S452](../sources/s451.md#s452) [S631](../sources/s601.md#s631)

[Catalogue entry](../../research/catalogue/part-03.md#the-trace-at-three-on-the-remaining-smaller-summands) · [Related note](../../proofs/SquareSummandThree.md) · [Lean (supporting steps)](../../lean/SquareSummandThree.lean) · [Computation (supporting steps)](../../scripts/verify_square_summand_three.gp) · [Source record (JSON)](../records/a-matching-twist-for-the-even-larger-summand.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareSummandThree.md](../../proofs/SquareSummandThree.md#a-twist-supplied-by-the-integer-point) — Proves the full local identifications, matching conductor, finite twisting classes and the weaker odd-Y trace and inertia match.
- **Written argument · support** · [SquareSummandThree.md](../../proofs/SquareSummandThree.md#what-the-local-match-leaves) — Gives exact primitive two-power controls for unbounded independent labels r,s&gt;11 and arbitrarily large least divisors of Y. Each has v₁₁(H)=1, and N varies.
- **Lean · support** · [SquareSummandThree.lean](../../lean/SquareSummandThree.lean) `Beal.SquareSummandThree.endpoint_product` — Proves the endpoint identity giving the common twist.
- **Lean · support** · [SquareSummandThree.lean](../../lean/SquareSummandThree.lean) `Beal.SquareSummandThree.reference_difference` — Factors the coefficient error of the deformation by τ.
- **Lean · support** · [SquareSummandThree.lean](../../lean/SquareSummandThree.lean) `Beal.SquareSummandThree.flex_polynomial` — Derives the flex polynomial used to construct the common good model.
- **Computation · support** · [verify_square_summand_three.gp](../../scripts/verify_square_summand_three.gp) — Checks the nonsquare twist, rational reference invariants, flex and parameter depths, and a prime of multiplicity one on each control height.
  - All 24 marked reductions in F9, every place over 2 in the flex abscissa field, two explicit odd-Y sums and the CRT instance r=13,s=17.

Recorded checks from the repository root

```sh
lake env lean lean/SquareSummandThree.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_square_summand_three.gp")'
```

</details>

**Uses**

- [What are the lowered levels and the signed trace at three over the raw root fields?](squares.md#dyadic-level-and-marked-trace-at-three)

**Extends**

- [Can the trace at 3 rule out the remaining modular comparisons at fixed N?](remainders.md#the-trace-at-three-for-square-or-twice-square-smaller-summands)

**See also**

- [Which elliptic targets can realize the marked trace and the dyadic inertia?](squares.md#elliptic-targets-for-the-marked-trace-at-three)

<a name="dyadic-level-and-marked-trace-at-three"></a>

### What are the lowered levels and the signed trace at three over the raw root fields?

- **Setting** · Take a primitive positive three-power equality X&gt;Y=w^s&gt;1, H=X+Y; write g=X−Y and fix N=sf(XYHg). The labels on all three terms independently range over 4 and the odd primes. The results use no rank or support bound.
- **Additional condition** · Restrict to sf(Y) in {1,2} and 3∤Y. In L=Q(√g,√X,√H), use the original cubic F on A=±√g, B=√X and C=±√H, without twisting its marking.
- **Input** · The eligible root fields form a computable finite list of totally real multiquadratic fields of degree at most eight. Fixed-label and fixed-odd-divisor height finiteness cover the previous branches. [SmallerSummandRoots.md](../../proofs/SmallerSummandRoots.md#consequence-for-heights)

**Conclusion under these assumptions**

At each fixed N and all sufficiently large prime labels s, every signed raw cubic admits a parallel-weight-two, trivial-character, rational-coefficient Hilbert newform comparison of level supported above 2, with dyadic exponents at most 2+6e and eigenvalue +2 at every place above three. The latter places have residue degree two, and ramification index two exactly when the unique 3-divisible radicand has odd valuation. The threshold is effective given effective modularity of the raw curves.

**Argument**

At an odd divisor of Y, translate and scale off an even common valuation or remove a multiplicative minimal discriminant of depth divisible by s. Recover X/Y from one of at most six cross ratios per j, apply Hilbert modularity up to finitely many exceptional inputs, irreducibility and level lowering including above s. A nonrational coefficient conjugate differs at an enumerable good prime. Use the Hasse interval or the removed-prime alternatives there and count the marked reduction in F9.

**Why it mattered in the search**

The equation supplies the fixed trace, even common odd valuations and a finite level space for each of its signs. The previous removed-prime result required an odd divisor of Y of bounded size.

**What this argument left unresolved**

A rational-coefficient comparison is a necessary condition. The general modularity exception bound lacks an effective list of exceptional j-values. An independent obstruction to all surviving rational eigensystems is still needed.

**Sources cited in the record** · [S057](../sources/s001.md#s057) [S301](../sources/s301.md#s301)

[Catalogue entry](../../research/catalogue/part-03.md#the-trace-at-three-on-the-remaining-smaller-summands) · [Related note](../../proofs/SquareSummandThree.md) · [Lean (supporting steps)](../../lean/SquareSummandThree.lean) · [Computation (supporting steps)](../../scripts/verify_square_summand_three.gp) · [Source record (JSON)](../records/dyadic-level-and-marked-trace-at-three.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareSummandThree.md](../../proofs/SquareSummandThree.md) — Proves the complete level, trace and effectivity statements. Nonmodular j-values give finitely many primitive ratios with a generally ineffective cutoff. All thresholds after modularity are computable.
- **Lean · support** · [SquareSummandThree.lean](../../lean/SquareSummandThree.lean) `Beal.SquareSummandThree.recovered_ratio` — Recovers X/Y as a rational function of the cross ratio after clearing the nonzero denominator.
- **Computation · support** · [verify_square_summand_three.gp](../../scripts/verify_square_summand_three.gp) — Every raw cubic has eight points and trace +2.
  - Six assignments of 0,1,i to A,B,C times four relative signs in F9.
- **Reference** · [doi.org](<https://doi.org/10.1112/blms.13135>) — Nowroozi–Siksek, Theorems 7–9 and Remark 7, give the modularity, irreducibility and parallel-weight-two lowering inputs. The proof checks all odd places, including those over s, for the present curve.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/2103.13975>) — Box proves modularity over totally real quartic fields not containing √5. The normalized ratio curve gives an effective modularity subrange by quadratic base change and twist.

Recorded checks from the repository root

```sh
lake env lean lean/SquareSummandThree.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_square_summand_three.gp")'
```

</details>

**Uses**

- [Does an odd divisor of the smaller summand bound its exponent at fixed gap squarefree part?](remainders.md#an-odd-prime-bounds-the-smaller-summand-exponent)

**Extends**

- [Can the trace at 3 rule out the remaining modular comparisons at fixed N?](remainders.md#the-trace-at-three-for-square-or-twice-square-smaller-summands)

**See also**

- [Which elliptic targets can realize the marked trace and the dyadic inertia?](squares.md#elliptic-targets-for-the-marked-trace-at-three)

<a name="elliptic-targets-for-the-marked-trace-at-three"></a>

### Which elliptic targets can realize the marked trace and the dyadic inertia?

- **Setting** · Take a primitive positive three-power equality X&gt;Y=w^s&gt;1, H=X+Y; write g=X−Y and fix N=sf(XYHg). The labels on all three terms independently range over 4 and the odd primes. The results use no rank or support bound.
- **Setting** · For conclusions about an elliptic target, take a realization over L of the lower-level newform with that conductor. Realization for even Y follows from a mixed dyadic place. At odd Y it requires an applicable realization theorem.
- **Additional condition** · Restrict to sf(Y) in {1,2} and 3∤Y. In L=Q(√g,√X,√H), use the original cubic F on A=±√g, B=√X and C=±√H, without twisting its marking.
- **Input** · At sufficiently large s the lower-level rational eigensystems have trace +2 at every place over 3. [SquareSummandThree.md](../../proofs/SquareSummandThree.md#the-marked-trace-and-rational-descent)

**Conclusion under these assumptions**

Every elliptic target is non-CM and lies outside the L-isogeny classes of untwisted rational base changes. A twist of a rational curve requires a local good rational correction of trace ±2 and an additional unramified negative twisting sign at every place over 3. For even Y every sign admits an elliptic realization, and at least one sign requires nonrational j.

**Argument**

Use ordinary Frobenius in Q(√−2), scalar ordinary inertia over Q₃ and quadratic corrections. At odd Y the exact dyadic valuation of j forces a factor three in inertia, whereas the finite inertia centralizing Q(√−2) has order at most two. At even Y compare potential good and potentially multiplicative places of distinct dyadic types at the same global sign, and apply the mixed-place realization theorem.

**Why it mattered in the search**

This removes rational base changes even with potentially good rational reduction at 3, and removes CM elliptic comparisons without a removed prime on Y. Rational twists and targets native to L still require separate checks.

**What this argument left unresolved**

The conclusions leave non-CM targets over L. At odd Y, rational Hecke eigenvalues alone do not establish an elliptic realization. None of these exclusions implies a height bound when an allowed target survives.

**Sources cited in the record** · [S137](../sources/s076.md#s137)

[Catalogue entry](../../research/catalogue/part-03.md#the-trace-at-three-on-the-remaining-smaller-summands) · [Related note](../../proofs/SquareSummandThree.md) · [Computation (supporting steps)](../../scripts/verify_square_summand_three.gp) · [Source record (JSON)](../records/elliptic-targets-for-the-marked-trace-at-three.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareSummandThree.md](../../proofs/SquareSummandThree.md) — The marked trace, correction characters, dyadic inertia, realization hypotheses and CM centralizer prove all the asserted exclusions.
- **Written argument · support** · [SquareSummandThree.md](../../proofs/SquareSummandThree.md#the-marked-trace-and-rational-descent) — At every place above three the residue degree is two. All signed reductions have eight points and trace +2. Treats the ramified and unramified completions and good quadratic corrections of rational curves.
- **Reference** · [arxiv.org](<https://arxiv.org/pdf/1307.3162#page=8>) — Freitas–Siksek, Theorem 8, Corollary 2.2 and Lemmas 3.4, 3.6, distinguish elliptic realization and the two types of dyadic inertia.
- **Computation · support** · [verify_square_summand_three.gp](../../scripts/verify_square_summand_three.gp) — Verifies both dyadic types on this two-power control and the signed point counts. The height 857 is prime.
  - Four dyadic places of Q(√601,√857) at each relative sign for 729+128=857, and all 24 signed F9 cubics.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_square_summand_three.gp")'
```

</details>

**Uses**

- [What are the lowered levels and the signed trace at three over the raw root fields?](squares.md#dyadic-level-and-marked-trace-at-three)
- [Can the prime two be removed at large exponent on a signed three-root Frey curve?](remainders.md#dyadic-conductor-of-the-three-root-differences)

**Extends**

- [Can the trace at 3 rule out the remaining modular comparisons at fixed N?](remainders.md#the-trace-at-three-for-square-or-twice-square-smaller-summands)

<a name="blocked-square-target-orderings-on-fixed-square-class-sums"></a>

### Can both companion choices fail the valuation test on an exact sum with fixed D and locally compatible labels?

- **Setting** · Prescribe any distinct primes p,q&gt;163 and r=3 or any further prime r&gt;163. The example class consists of primitive positive integer sums of squarefree product part D=2. Only the even term is required to carry its assigned higher power globally.

**Conclusion under these assumptions**

Infinitely many such sums have terms X,E,H of maximal exponents 2,r,2, depths v17(X)=2p, v5(E)=10r and v41(H)=2q, and all the assigned p,r,q powers locally at 2,3,5,17,41,p,q,r. The designated labels each encounter a valuation indivisible by that label on both other terms. For large r this blocks both orderings of a genuine whole r-power.

**Argument**

Choose 4k=(2^j c^10)^r with k a fifth power, and use (k−1)²+4k=(k+1)². Hensel lifting at 17 and 41 and CRT impose the two exact odd-term depths and the local conditions at all labels. The even term's depths at 2 and 5 give its maximal exponent. Mihăilescu's theorem gives the two odd maximal exponents.

**Why it mattered in the search**

Exact addition at fixed D, one genuine whole power and simultaneous local tests at both the blocking primes and the exponent primes allow the first uncovered valuation pattern. The two odd labels would have to hold over the integers in a Beal equality.

**What this argument left unresolved**

The examples cannot refute the two-term claim on genuine three-power equalities. They lack both odd global powers, and they impose local power tests only at the named places.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S291](../sources/s226.md#s291) [S316](../sources/s301.md#s316) [S332](../sources/s301.md#s332) [S538](../sources/s526.md#s538) [S595](../sources/s526.md#s595) [S764](../sources/s751.md#s764) [S828](../sources/s826.md#s828)

[Catalogue entry](../../research/catalogue/part-02.md#modular-levels-at-the-squarefree-part-on-two-terms) · [Related note](../../proofs/SquareTargetLevels.md) · [Lean (supporting steps)](../../lean/SquareTargetLevels.lean) · [Computation (supporting steps)](../../scripts/verify_square_target_levels.py) · [Source record (JSON)](../records/blocked-square-target-orderings-on-fixed-square-class-sums.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#an-exact-additive-control-at-fixed-squarefree-part) — Parameter-uniform Hensel and CRT construction for the full stated label range and rigorous verification of the local and global powers actually present.
- **Lean · support** · [SquareTargetLevels.lean](../../lean/SquareTargetLevels.lean) `Beal.SquareTargetLevels.fixed_square_class_sum` — Polynomial addition identity over a commutative ring.
- **Computation · support** · [verify_square_target_levels.py](../../scripts/verify_square_target_levels.py) — Verifies the integer sums, pairwise gcds, D=2, exact global rth powers, required local root conditions and blocking depths (334,30,346) and (334,1790,346), respectively.
  - (p,q,r)=(167,173,3),(167,173,179), constructed by exact Newton lifting and CRT.

Recorded checks from the repository root

```sh
lean lean/SquareTargetLevels.lean
python3 -B scripts/verify_square_target_levels.py
```

</details>

**Extends**

- [Do two terms always have a bounded exponent or a modular comparison of bounded level?](squares.md#two-term-level-lowering-at-the-squarefree-part)

**See also**

- [Can a single primitive integer sum realize the prescribed depths at all the incident exponent primes?](remainders.md#simultaneous-carrier-depths-on-primitive-conic-sums)

<a name="bounded-label-from-an-omitted-square-target-input-prime"></a>

### When does a prime on a power input bound an actual label in terms of the squarefree part?

- **Setting** · Any primitive positive equality of three nonunit powers. D=sf(XYH), b=max(163,P(D)), M&#95;D=2^8 D&#95;odd², and h&#95;D is the dimension of the weight-two trivial-character space at M&#95;D.
- **Additional condition** · For the trace bound use a successful square-target ordering at an actual p&gt;b with an odd t≤b on either power input of p-divisible multiplicity, or t=2 on a power input with full dyadic depth k≥7 and k≡6 mod p. In the shared-label corollary it suffices that either shared term has an odd prime divisor ≤b. In the disjoint-label corollary the weighted odd companion lacking p must itself also admit a successful large designation.

**Conclusion under these assumptions**

At the removed t, p≤(1+√t)^(2h&#95;D). A shared odd label on a pair carrying any odd divisor t≤b is therefore bounded by the computable K(D)=max(b,(1+b)^(2h&#95;D)), giving fixed-D finiteness of heights there. If an ordering succeeds using an odd weighted companion which lacks p, every successful large label on that companion is at most K(D).

**Argument**

Compare the Tate trace ±(t+1) with the conjugate bounds for a&#95;t at the minimal level. The nonzero norm is divisible by p and the degree is bounded by h&#95;D. A nontrivial coefficient in a successful ordering with an odd weighted companion has an odd divisor of D, which is removed when that companion itself is designated. Use the signed hyperbolic projection for height finiteness on the shared subfamily.

**Why it mattered in the search**

This bounds two genuine labels in a shared-pair subfamily without imposing any residue or odd-multiplicity condition on the cyclotomic cofactor. For independently labelled terms the odd coefficient prime in one comparison is supplied on the input removed in the other.

**What this argument left unresolved**

There is no uniform supply here of two successful orderings or of a bounded removed prime on each one. Odd primes of D can all be on the square side, and a successful coefficient on an even input can be supported at two. The height finiteness assertion is qualitative and leaves isolated equalities possible.

**Sources cited in the record** · [S332](../sources/s301.md#s332) [S828](../sources/s826.md#s828)

[Catalogue entry](../../research/catalogue/part-02.md#modular-levels-at-the-squarefree-part-on-two-terms) · [Related note](../../proofs/SquareTargetLevels.md) · [Source record (JSON)](../records/bounded-label-from-an-omitted-square-target-input-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md) — The sections on a bounded label and on coverage give the trace bound for each target, the shared-pair finiteness assertion, and the transfer to a second successful comparison on the same odd term.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>) — Bennett–Skinner Lemma 4.2 and Proposition 4.3 give the odd-prime trace comparisons. At a removed multiplicative 2 the written argument uses Tate uniformization directly.
- **Reference** · [numdam.org](<https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf#page=31>) — Deligne, Théorème 8.2, applied to each conjugate normalized cuspidal newform of weight two at t prime to its level.
- **Written argument · support** · [OddMultiplicityHeight.md](../../proofs/OddMultiplicityHeight.md#a-finite-list-for-every-prime-cutoff) — Proper signed diagonal projection and Darmon–Granville finiteness, here with fixed (2p,2p,2) after bounding the shared p.

</details>

**Uses**

- [Which signed orderings give a weight-two comparison at a level supported on the squarefree part and two?](squares.md#exact-square-target-level-at-the-squarefree-part)

**Extends**

- [Does the squarefree part bound two exponents when two terms share an odd prime exponent?](gaps.md#two-bounded-exponents-when-a-prime-label-is-shared)

**See also**

- [Which shared-label placements force an odd-multiplicity cofactor prime on the third term?](congruences.md#odd-multiplicity-divisor-at-a-shared-prime-exponent)

<a name="exact-square-target-level-at-the-squarefree-part"></a>

### Which signed orderings give a weight-two comparison at a level supported on the squarefree part and two?

- **Setting** · Any primitive positive X+Y=H in three nonunit whole powers, of any height. All actual reduced labels are allowed. Put D=sf(XYH) and b=max(163,P(D)), with P(1)=1.
- **Additional condition** · Designate any whole term U with an actual prime exponent p&gt;b. Choose either remaining term V as the weighted power input, leaving the third as the positive square side Cz². Signs are absorbed into the input roots.
- **Input** · Bennett–Skinner's three models and Lemma 2.1 determine discriminants and conductors for the normalized signed equation. [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>)
- **Input** · Freitas–Siksek Theorem 7 gives weight-two lowering at the minimal level for a modular irreducible elliptic curve satisfying its ramification, semistability and discriminant hypotheses at p. [arxiv.org](<https://arxiv.org/pdf/1307.3162#page=7>)

**Conclusion under these assumptions**

The resulting Bennett–Skinner representation occurs in weight two with trivial character and level prime to p supported on 2D exactly when p divides v&#95;l(V) at every prime l of V outside 2D, including p itself. On success its minimal level divides 2^8 D&#95;odd². The written formula gives the prime-to-p conductor at every ordering and its precise dyadic exponent. Every actual shared odd prime counts both of its terms under the direct-or-comparison rule.

**Argument**

Use the full pth-power-free coefficient, the minimal discriminant and the Tate parameter. At p compare finite flatness with the unit Kummer classes. Check the full even depth in the multiplicative case, use Mazur at p&gt;163 and apply weight-two level lowering. The determinant and p coprime to phi of the level remove the character.

**Why it mattered in the search**

This identifies the exact extra divisibility an uncounted term requires of either companion and gives a computable set of levels for all successful orderings at fixed D. It applies independently of all three labels, placements and multiplicities.

**What this argument left unresolved**

The original powers on a differently labelled companion imply even multiples of its own odd label outside 2D, or multiples of four for a fourth power. They do not supply the additional divisibility in this argument. Whether two distinct terms must always count remains open.

**Sources cited in the record** · [S137](../sources/s076.md#s137) [S332](../sources/s301.md#s332)

[Catalogue entry](../../research/catalogue/part-02.md#modular-levels-at-the-squarefree-part-on-two-terms) · [Related note](../../proofs/SquareTargetLevels.md) · [Lean (supporting steps)](../../lean/SquareTargetLevels.lean) · [Computation (supporting steps)](../../scripts/verify_square_target_levels.py) · [Source record (JSON)](../records/exact-square-target-level-at-the-squarefree-part.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#the-residual-conductor-and-the-weight) — Necessary and sufficient conductor and finite-flat test, exact dyadic cases, all signs and shared presentations. Absolute irreducibility allows arbitrary residue fields of comparison forms.
- **Lean · support** · [SquareTargetLevels.lean](../../lean/SquareTargetLevels.lean) `Beal.SquareTargetLevels.first_model_invariants; Beal.SquareTargetLevels.companion_root_depth` — Two polynomial invariants over a commutative ring and the exact cancellation of 2e from a companion valuation coprime to p. The local conductor and modularity deductions are written proofs.
- **Computation · support** · [verify_square_target_levels.py](../../scripts/verify_square_target_levels.py) — Checks discriminants, c4 and the multiplicative depth test, including the loss of 2 at depth 6+p and the local valuation entering finite flatness. These invariant checks impose no three-power hypothesis.
  - Dyadic input depths 3,4,5,6,7,167,173, both even-square-side parities, and depths 6,334 in both input roles or a square-side root at characteristic 167.

Recorded checks from the repository root

```sh
lean lean/SquareTargetLevels.lean
python3 -B scripts/verify_square_target_levels.py
```

</details>

**Extends**

- [Do two terms always have a bounded exponent or a modular comparison of bounded level?](squares.md#two-term-level-lowering-at-the-squarefree-part)

**See also**

- [Do bounded prime exceptions force a comparison with finitely many rational elliptic curves?](division.md#fixed-rational-curves-for-a-common-prime-exponent)

<a name="one-bounded-exponent-when-both-square-target-levels-grow"></a>

### Can a small prime divisor bound an exponent when both modular levels grow?

- **Setting** · If a primitive positive three-power equality X+Y=H in nonunit bases exists, take any one of least height across all independent reduced exponents. Write D=sf(XYH), P(D) for its largest prime factor and P(1)=1. For each term U let e(U) be its smallest actual reduced exponent, either 4 or an odd prime.
- **Setting** · For each companion V of U and prime p=e(U), form R&#95;p(V) as the product of all primes ℓ|V outside 2D with p∤v&#95;ℓ(V), including ℓ=p when it qualifies. These products have disjoint support on the two companions. The claim allows any numbers and sizes of such primes.
- **Input** · Some term carries an odd prime divisor t≤max(3,P(D)). If a large actual label on that term succeeds in a square-target comparison supported on 2D, the removed multiplicative prime t bounds the label by the computable K(D). [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#how-many-terms-can-succeed-above-the-bound)

**Unproved target**

There is an unconditionally computable function F(D) such that in every equality under consideration some term U carrying an odd prime t≤max(3,P(D)) has e(U)≤F(D).

**Route considered**

If every eligible e(U) exceeds K(D), both residual coefficients for each such term have a prime outside 2D. Compare the two Frey curves from the same marked term and the exact independent powers on the two companions, keeping t omitted in both prime-to-p conductors. First test R&#95;p(V) and R&#95;p(W) both prime, with both primes free to vary. Include characteristic-p weight and dyadic cases. Seek an implication uniform in the moving primes or identify exactly why the combined comparisons retain their dependence.

**Why it mattered in the search**

Every hypothetical counterexample supplies such a prime and hence at least one eligible term. The assertion would bound one actual exponent at fixed D even when no pair shares an exponent and both fixed-level attempts on that term fail. A second exponent bound would still be needed for the fixed-D finiteness argument.

**What this argument left unresolved**

Even when each companion has just one obstructing prime, no upper bound on either trace degree or on the lesser prime in terms of D follows from this comparison. The odd and fourth-power companion roots enforce exact depth divisibilities and the two signed square-root residues on the same triple. An additional global implication from those roots is needed to prevent simultaneous growth for every eligible term. The effective exponent and a second bounded term for fixed-D finiteness remain open.

**Possible sources in related files** · [S011](../sources/s001.md#s011) [S137](../sources/s076.md#s137) [S145](../sources/s076.md#s145) [S157](../sources/s151.md#s157) [S178](../sources/s151.md#s178) [S291](../sources/s226.md#s291) [S316](../sources/s301.md#s316) [S331](../sources/s301.md#s331) [S332](../sources/s301.md#s332) [S473](../sources/s451.md#s473) [S538](../sources/s526.md#s538) [S595](../sources/s526.md#s595) [S692](../sources/s676.md#s692) [S725](../sources/s676.md#s725) [S729](../sources/s676.md#s729) [S764](../sources/s751.md#s764) [S818](../sources/s751.md#s818) [S828](../sources/s826.md#s828)

[Catalogue entry](../../research/catalogue/part-02.md#a-small-prime-on-a-term-with-two-growing-comparison-levels) · [Related note](../../proofs/SquareTargetLevels.md) · [Source record (JSON)](../records/one-bounded-exponent-when-both-square-target-levels-grow.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#the-residual-conductor-and-the-weight) — The companion coefficient is determined by its full multiplicities. At p itself the obstruction concerns finite flatness at prime-to-p level.
- **Written argument · support** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#a-bounded-label-from-a-removed-prime) — At a successful bounded level the omitted odd prime t on a marked term gives an effective bound by a Hecke norm.
- **Written argument · support** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#an-exact-additive-control-at-fixed-squarefree-part) — With D=2 one genuine large power can fail both companion tests in an exact primitive sum. The other two terms have maximal exponent two, so the construction cannot settle the present claim.
- **Written argument · support** · [SingleFreyPrime.md](../../proofs/SingleFreyPrime.md#the-exact-conductor-for-arbitrary-right-support) — The one-prime classification for the classical Frey curve has a cutoff depending on its exact level. It does not give the proposed uniform bound on the two square-target curves.
- **Written argument · support** · [PairedSquareTargetCurves.md](../../proofs/PairedSquareTargetCurves.md#conductors-and-joint-image) — Nonempty supports force the actual p-division fields to intersect in exactly Q(μ&#95;p), also when a singleton equals p. The two curves on the same signed parameter have opposite reduction types at each obstructing prime.
- **Written argument · support** · [PairedSquareTargetCurves.md](../../proofs/PairedSquareTargetCurves.md#what-the-common-removed-prime-bounds) — At fixed D both obstructing prime products, and both trace degrees, must grow as the marked p grows. Includes an effective lower bound for the lesser of two singleton primes.
- **Written argument · support** · [PairedSquareTargetCurves.md](../../proofs/PairedSquareTargetCurves.md#controls-for-the-two-trace-tests) — Paired signed Hecke tests at singleton levels can pass for arbitrary p&gt;163. Separate exact primitive sums realize the local traces and the full joint Frey image with further obstructing primes allowed. They lack the two global companion powers.

</details>

**Uses**

- [Can three distinct whole terms each have a successful square-target comparison above the removed-prime bound?](squares.md#three-square-target-comparisons-force-a-bounded-label)
- [When does a prime on a power input bound an actual label in terms of the squarefree part?](squares.md#bounded-label-from-an-omitted-square-target-input-prime)

**See also**

- [Do two terms always have a bounded exponent or a modular comparison of bounded level?](squares.md#two-term-level-lowering-at-the-squarefree-part)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Which prime divisors can disappear from the rational comparison at a large common exponent?](modular.md#omitted-primes-in-a-bounded-conductor-frey-comparison)

<a name="three-square-target-comparisons-force-a-bounded-label"></a>

### Can three distinct whole terms each have a successful square-target comparison above the removed-prime bound?

- **Setting** · Any positive primitive X+Y=H of three nonunit powers at any height, including repeated labels. D=sf(XYH), b=max(163,P(D)), P(1)=1, h&#95;D=dim S₂(Γ₀(2⁸D&#95;odd²)) and K(D)=max(b,(1+b)^(2h&#95;D)). The unique even term E has depth at least three from its true power.
- **Setting** · A successful large designation uses an actual whole-term prime label p&gt;b and a signed Bennett–Skinner comparison in weight two and trivial character at level prime to p supported on 2D. All choices of square side are allowed.

**Conclusion under these assumptions**

Some term has an odd divisor t≤max(3,P(D)), so every successful label on that term is ≤K(D). At most two distinct terms can succeed above K(D), including with shared labels. If both odd terms succeed above K(D), they are squares prime to 3, E is their difference and 3|E. Whenever one of those orderings weights E, 3|D and its label does not divide v₃(E). On disjoint labels both must weight E, the depth v₃(E) is odd and neither label divides it. Their minimal levels coincide, with odd part D&#95;odd and dyadic exponent one at full depth at least seven. If 3∤D, both selected labels must instead be shared on the two odd terms.

**Argument**

Use the removed-prime bound on the designated input to exclude every small odd divisor there. Astra 6.2 Max suggested tracking the two odd squares jointly. Addition modulo 8 fixes the height placement, and subtraction of the two unit squares modulo 3 forces three on the even term. Test its actual depth in each of the two comparisons at the same 3.

**Why it mattered in the search**

This rules out three simultaneously large successful comparisons in every signature. It excludes the odd pair as the two above-bound successful terms on disjoint presentations when 3 is absent from the squarefree part. It gives a bounded actual label if all three terms count, without assuming that they do.

**What this argument left unresolved**

Existence of two successfully counted terms on disjoint labels remains open. Two odd successes above K(D) with 3|D are not excluded in general. This does not eliminate a three-power equality, force a height bound, or show which term has a successful large label.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S291](../sources/s226.md#s291) [S316](../sources/s301.md#s316) [S332](../sources/s301.md#s332) [S538](../sources/s526.md#s538) [S595](../sources/s526.md#s595) [S764](../sources/s751.md#s764) [S828](../sources/s826.md#s828)

[Catalogue entry](../../research/catalogue/part-02.md#modular-levels-at-the-squarefree-part-on-two-terms) · [Related note](../../proofs/SquareTargetLevels.md) · [Lean (supporting steps)](../../lean/SquareTargetLevels.lean) · [Source record (JSON)](../records/three-square-target-comparisons-force-a-bounded-label.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SquareTargetLevels.md](../../proofs/SquareTargetLevels.md#how-many-terms-can-succeed-above-the-bound) — Proof at every height of the bounded successful label on a term, the exclusion of three successes above K(D), and both possible choices of weighted companion for each odd term. A shared label can be used by either or both actual owners.
- **Lean · support** · [SquareTargetLevels.lean](../../lean/SquareTargetLevels.lean) `Beal.SquareTargetLevels.signed_odd_squares_force_three` — Two odd integer squares prime to 3 and an 8-divisible third term, in any of the three positive height placements, force the even term to be a summand divisible by 3. The trace and characteristic-zero level argument is in the written proof.

Recorded checks from the repository root

```sh
lean lean/SquareTargetLevels.lean
```

</details>

**Uses**

- [When does a prime on a power input bound an actual label in terms of the squarefree part?](squares.md#bounded-label-from-an-omitted-square-target-input-prime)
- [Which signed orderings give a weight-two comparison at a level supported on the squarefree part and two?](squares.md#exact-square-target-level-at-the-squarefree-part)

**Extends**

- [Do two terms always have a bounded exponent or a modular comparison of bounded level?](squares.md#two-term-level-lowering-at-the-squarefree-part)

<a name="descent-from-the-two-odd-powers-at-squarefree-part-two"></a>

### Do the two odd powers force a smaller equality when the squarefree part of the product is two?

- **Setting** · Start with a hypothetical least-height positive primitive three-power equality. Each original exponent is independently 4 or an odd prime, and each base is a nonunit. Write D=sf(XYH). Minimality is needed only to rule out a smaller three-power equality.
- **Additional condition** · This checkpoint selects the entire branch D=2. The integer N=sf(XYH|X−Y|), the sizes and supports of all bases, and the ordering of the two halves are unrestricted.
- **Input** · At D=2 the two odd terms are squares and the even term is a summand. The remaining presentations have distinct odd prime exponents r,e,s and have the form A^(2r)+(2b²)^e=C^(2s), with odd A,C&gt;1 and pairwise coprime original bases. [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md)
- **Input** · The coprime half-sum and half-difference of C^s and A^r have odd member O=v^(2e) and even member K=2^(e−2)u^(2e), with uv=b and gcd(2u,v)=1. Both O+K and |O−K| are actual odd prime powers. A real quadratic unit class survives extraction; the two orders of extraction give different predecessors. [OrderedSquareRoots.md](../../proofs/OrderedSquareRoots.md)

**Unproved target**

Can the simultaneous equations O+K=C^s and |O−K|=A^r on these same integers force K or 2K to have a whole exponent at least three, or directly contradict a least-height equality when both powers are missing? Account for O=1 and both orderings. An unconditional implication on the stated branch would give descent or an exclusion.

**Route considered**

Use each true odd power against both halves on the same integers. Apply the signed Bennett–Skinner square-target results when a half or its odd part admits the corresponding label. Compute the full multiplicity gcds of K and 2K and classify the primitive scalar linear relations on the four given quantities. Test the gap by forcing both quadratic elements to have the prescribed local roots at every prime of the even base and all labels, while certifying globally missing odd powers.

**Why it mattered in the search**

A smaller primitive equality with all three terms genuine nonunit higher powers would exclude D=2 at least height, even when its new squarefree part changes. At least-height D=1 is already excluded. Other values of D, including 3 and 6 in the even-multiplicity branch, remain separate obligations.

**What this argument left unresolved**

Write u=2^h u₀, k=e(2h+1)−2 and j=(k+1)/2. A least equality still requires C^s=O+K and ±A^r=O−K with u₀,v&gt;1 and gcd(ν(u₀),kj)=1. This gcd is automatically one for k=1, where the powers are v⁶+2u⁶ and |v⁶−2u⁶| with odd coprime u,v and 3|uv. The real fundamental-unit exponent is fixed modulo r on an actual global norm power. A uniform contradiction or a different smaller primitive equality under these simultaneous global conditions remains open. Other squarefree parts are outside this checkpoint.

**Possible sources in related files** · [S015](../sources/s001.md#s015) [S153](../sources/s151.md#s153) [S211](../sources/s151.md#s211) [S233](../sources/s226.md#s233) [S279](../sources/s226.md#s279) [S316](../sources/s301.md#s316) [S332](../sources/s301.md#s332) [S530](../sources/s526.md#s530) [S596](../sources/s526.md#s596) [S609](../sources/s601.md#s609) [S610](../sources/s601.md#s610) [S613](../sources/s601.md#s613) [S614](../sources/s601.md#s614) [S645](../sources/s601.md#s645) [S739](../sources/s676.md#s739)

[Catalogue entry](../../research/catalogue/part-03.md#descent-from-the-two-odd-powers-at-squarefree-part-two) · [Related note](../../proofs/TwiceSquareHalfPowers.md) · [Lean (supporting steps)](../../lean/TwiceSquareHalfPowers.lean) · [Computation (supporting steps)](../../scripts/verify_twice_square_half_powers.gp) · [Source record (JSON)](../records/descent-from-the-two-odd-powers-at-squarefree-part-two.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [TwiceSquareHalfPowers.md](../../proofs/TwiceSquareHalfPowers.md) — At every height each half has an odd divisor, and for the labels in (2) both halves have a prime of indivisible multiplicity. Among the primitive linear relations on the four forms, descent works exactly when gcd(ν(u₀),k(k+1)/2)&gt;1. The proof classifies all constant-coefficient three-term identities of the four signed linear forms and includes the units and both orders.
- **Lean · support** · [TwiceSquareHalfPowers.lean](../../lean/TwiceSquareHalfPowers.lean) `Beal.TwiceSquareHalfPowers.half_multiplicities` — Simplifies both full gcds using k+2=e(2h+1) and k+1=2j. The other two declarations verify the coprimalities and the coefficient test for linear identities.
- **Computation · support** · [verify_twice_square_half_powers.gp](../../scripts/verify_twice_square_half_powers.gp) — Checks gcds 1 and 2, the root tests at 8 real-quadratic and 9 imaginary-quadratic finite places per ordering, and valuations one at 43 and 127 on c and a. Each control has one genuine term of exponent above two.
  - One choice (e,r,s)=(5,7,11), two primitive controls with u=1155 or 1155·3^126 and v=688067955907967249. Exact PARI/GP 2.15.4.
- **Written argument · support** · [SquareProductDescent.md](../../proofs/SquareProductDescent.md) — Removes square product at least height. The split descent establishes the comparison point for D=2.
- **Written argument · support** · [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md) — Gives the all-height restrictions on square-branch labels and the equation for the remaining even summand.
- **Written argument · support** · [OddSquareNeighbors.md](../../proofs/OddSquareNeighbors.md#descent-and-the-exceptional-even-halves) — A genuine higher power on the even half with nonunit odd half, or on twice the even half with both odd roots higher powers, gives a smaller primitive equality. Includes the unit alternatives.
- **Written argument · support** · [OrderedSquareRoots.md](../../proofs/OrderedSquareRoots.md#the-common-coordinates-and-their-two-roots) — Identifies the paired real and imaginary norms on D=2. The extraction results do not force the higher power required on an integer in the smaller equality.

Recorded checks from the repository root

```sh
lake env lean lean/TwiceSquareHalfPowers.lean
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_twice_square_half_powers.gp")'
```

</details>

**Uses**

- [Can a sixth power, a repeated reduced label, or the label set {3,5,7} occur on the square branch at any height?](squares.md#possible-prime-labels-on-the-square-branch)

**Extends**

- [When does twice the even half of the odd square roots give a smaller three-power equality?](squares.md#descent-from-twice-the-even-half)
- [Can extracting the real and imaginary roots in either order give the same smaller point on the square branch?](squares.md#ordered-quadratic-roots-on-the-square-branch)

**See also**

- [When do the two coordinate powers descend through the even half of the square-norm root?](squares.md#descent-from-the-even-half-of-a-square-norm-root)
- [Can the direct companion curve be isogenous to a curve over a totally real field?](modular.md#real-isogeny-descent-for-the-direct-companion-curve)

<a name="odd-prime-multiplicities-on-both-twice-square-halves"></a>

### Which odd prime multiplicities must occur in each half when the squarefree part of the product is two?

- **Setting** · Take any primitive equality in three positive nonunit powers of independent reduced exponents. Write D=sf(XYH).
- **Setting** · Write u=2^h u₀ with u₀ odd, k=e(2h+1)−2, j=(k+1)/2. Write ν(n) for the gcd of all prime multiplicities of n, with ν(1)=0.
- **Additional condition** · Require D=2. The height, support, gap and ordering of the halves are unrestricted.
- **Input** · The actual odd roots are a=A^r and c=C^s, with a²+(2b²)^e=c² and distinct odd primes e,r,s, with r,s≥5. The odd and even halves of c±a are O=v^(2e) and K=2^(e−2)u^(2e), where gcd(2u,v)=1 and uv=b. [SquareBranchCubeRadical.md](../../proofs/SquareBranchCubeRadical.md)

**Conclusion under these assumptions**

At every height v,u₀&gt;1 and gcd(ν(v),rs)=1. For each t in {r,s} with either (t≥7 and k≥2) or t|k, also t∤ν(u₀). Each such t has two distinct odd primes on the even term of multiplicity indivisible by t, one from each half. Among the primitive scalar linear relations on triples drawn from O,K,c,O−K, a smaller equality of three nonunit powers occurs exactly when gcd(ν(u₀),kj)&gt;1.

**Argument**

For each true label use both identities K=C^s−O=O−sign(O−K)A^r and O=C^s−K=sign(O−K)A^r+K. Apply the signed square-target theorems and check the exceptional unit and index seven. Compute the full gcds on K and 2K, then enumerate the four primitive scalar linear relations symbolically.

**Why it mattered in the search**

This excludes a unit odd half and a purely dyadic even half at all heights. When k≥3, at least the larger odd-root label has two witnesses on the actual even base, including one distinct from the label. The exact gcd criterion rules out the stated descent range for a least counterexample.

**What this argument left unresolved**

The inequalities for the odd labels are compatible with ν(u₀)=1. When k=1 the primitive linear relations cannot descend for any ν(u₀). A different argument would have to exclude the two global odd powers simultaneously or produce another smaller primitive three-power equality. The theorem makes no claim on D other than two.

**Sources cited in the record** · [S233](../sources/s226.md#s233) [S609](../sources/s601.md#s609) [S614](../sources/s601.md#s614)

[Catalogue entry](../../research/catalogue/part-03.md#descent-from-the-two-odd-powers-at-squarefree-part-two) · [Related note](../../proofs/TwiceSquareHalfPowers.md) · [Lean (supporting steps)](../../lean/TwiceSquareHalfPowers.lean) · [Source record (JSON)](../records/odd-prime-multiplicities-on-both-twice-square-halves.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TwiceSquareHalfPowers.md](../../proofs/TwiceSquareHalfPowers.md) — Proves both all-height multiplicity restrictions on the same integers, removes the pure dyadic case at depth one, and classifies the strict half descents with both signs and unrestricted multiplicities.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/BS.pdf#page=2>) — Bennett–Skinner Theorem 1.1 for coefficients one and two and Theorem 1.2 for coefficient one, prime index at least seven and dyadic coefficient of depth at least two. Theorem 1.1 has the signed odd-index exception at five and coefficient two.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/paper33.pdf#page=6>) — Bennett–Vatsal–Yazdani identify the two CM points of X₀(14) in the correction at seven. An odd divisor of the nonunit A or C gives nonintegral j here by Bennett–Skinner Corollary 2.2.
- **Reference** · [azjm.org](<https://azjm.org/volumes/1002/pdf/1002-5.pdf#page=1>) — Andruszkiewicz–Andruszkiewicz, Theorem 1, excludes x²+2=yⁿ for n&gt;3. The unit case at k=1 has exponent s≥5.
- **Lean · support** · [TwiceSquareHalfPowers.lean](../../lean/TwiceSquareHalfPowers.lean) `Beal.TwiceSquareHalfPowers.half_multiplicities` — The complete file checks the gcd simplifications in (3), their coprimality inputs and the coefficient test for rational linear identities. The signed classifications and their applications are written proofs.

Recorded checks from the repository root

```sh
lake env lean lean/TwiceSquareHalfPowers.lean
```

</details>

**Uses**

- [Can a sixth power, a repeated reduced label, or the label set {3,5,7} occur on the square branch at any height?](squares.md#possible-prime-labels-on-the-square-branch)

**Extends**

- [Do the two odd powers force a smaller equality when the squarefree part of the product is two?](squares.md#descent-from-the-two-odd-powers-at-squarefree-part-two)
- [When does twice the even half of the odd square roots give a smaller three-power equality?](squares.md#descent-from-twice-the-even-half)

<a name="simultaneous-local-norm-roots-without-a-higher-even-half"></a>

### Can both norm factors have all the tested local roots while the even half has maximal exponent one and its double has maximal exponent two?

- **Setting** · Fix distinct odd primes e,r,s with r,s≥5, any h≥0 and any finite set of rational primes Σ. Consider primitive sums a²+(2(uv)²)^e=c² with O=v^(2e), K=2^(e−2)u^(2e), c=O+K and a=|O−K|.
- **Additional condition** · Only the even term must have a global exponent above two. At the specified finite places impose literal roots on P+Q√(−2) and P+Q√2, where P=v^e and Q=2^((e−3)/2)u^e.

**Conclusion under these assumptions**

In each ordering of O,K there are arbitrarily large primitive sums with D=2 and v₂(u)=h in which both prescribed roots exist at every finite place of their respective fields above Σ or 2uv e r s. The odd parts of u and v have maximal exponent one, K and 2K have maximal exponents one and two, and each odd term a²,c² has maximal exponent two.

**Argument**

Use simple roots modulo two distinct odd primes of K±1 to force depth one on a and c. Combine both exact depths with the required local power conditions by CRT and Dirichlet. Change the size of u within its original prime support for the other ordering and use Hensel's lemma in both quadratic fields.

**Why it mattered in the search**

The simultaneous local roots at every prime of the actual even base and every label, even augmented by any fixed finite set, cannot force a half descent. The two global odd-root conditions of a Beal equality are deliberately relaxed.

**What this argument left unresolved**

The controls satisfy exact addition and the original even power. A genuine equality requires both a and c to be global nonunit powers. Whether those global conditions imply a strict descent when the two half exponents are one and two remains open.

**Sources cited in the record** · [S015](../sources/s001.md#s015)

[Catalogue entry](../../research/catalogue/part-03.md#descent-from-the-two-odd-powers-at-squarefree-part-two) · [Related note](../../proofs/TwiceSquareHalfPowers.md) · [Computation (supporting steps)](../../scripts/verify_twice_square_half_powers.gp) · [Source record (JSON)](../records/simultaneous-local-norm-roots-without-a-higher-even-half.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TwiceSquareHalfPowers.md](../../proofs/TwiceSquareHalfPowers.md#the-real-unit-and-simultaneous-local-tests) — Constructs both unbounded sets for every indicated choice, proves the local roots including at the index primes and both split places above v, and certifies failure of each global odd power.
- **Reference** · [arxiv.org](<https://arxiv.org/abs/0808.1408>) — Dirichlet's theorem gives arbitrarily large primes v in the constructed reduced residue class.
- **Computation · support** · [verify_twice_square_half_powers.gp](../../scripts/verify_twice_square_half_powers.gp) — Each ordering gives exact local roots by Hensel at 8 real-quadratic and 9 imaginary-quadratic places, maximal half exponents 1 and 2, and depth-one primes 43 on c and 127 on a.
  - PARI/GP 2.15.4 through cypari 2.5.7. For (e,r,s)=(5,7,11) and h=0 take v=688067955907967249 and u=1155 or 1155·3^126. The tested rational primes are 2,3,5,7,11,v.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_twice_square_half_powers.gp")'
```

</details>

**Extends**

- [Can extracting the real and imaginary roots in either order give the same smaller point on the square branch?](squares.md#ordered-quadratic-roots-on-the-square-branch)

**See also**

- [Do the two odd powers force a smaller equality when the squarefree part of the product is two?](squares.md#descent-from-the-two-odd-powers-at-squarefree-part-two)
- [Which odd prime multiplicities must occur in each half when the squarefree part of the product is two?](squares.md#odd-prime-multiplicities-on-both-twice-square-halves)

<a name="a-fourth-power-and-a-square-as-summands"></a>

### Can the two summands of a primitive Beal equality be a fourth power and a square?

- **Setting** · Let X+Y=H be a positive primitive equality in three nonunit integer powers of exponent at least three. Heights, labels and supports are unrestricted.
- **Additional condition** · One of X,Y is an actual fourth power and the other an actual square. Both are the positive summands.

**Conclusion under these assumptions**

There is no such equality, in either order of the summands.

**Argument**

The squared summand is b^(2m) for m≥2 since it also has a whole power label greater than two. Use a^(2m)+b^4=c³ at height exponent three, and the coefficient-one fourth-power-plus-square theorem at all height exponents at least four.

**Why it mattered in the search**

This published-theorem corollary excludes this placement for an individual counterexample at every height. A fourth power and a square on opposite sides require a separate argument.

**What this argument left unresolved**

The signed difference of a fourth power and another squared term, where one of the two is the height, is outside this sum-of-powers corollary.

**Sources cited in the record** · [S597](../sources/s526.md#s597) [S610](../sources/s601.md#s610)

[Catalogue entry](../../research/catalogue/part-02.md#a-fourth-power-and-a-square-on-distinct-terms) · [Source record (JSON)](../records/a-fourth-power-and-a-square-as-summands.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [part-02.md](../../research/catalogue/part-02.md#a-fourth-power-and-a-square-on-distinct-terms) — Derives the even exponent at least four from the two original power conditions on the squared term, checks coprimality and nonzero bases, and exhausts the possibilities for the height exponent using the two published results.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/BeChDaYa-IJNT-2015.pdf#page=17>) — Bennett–Chen–Dahmen–Yazdani, Proposition 23 in §4.4.1, excludes a^(2n)+b⁴=c³ in nonzero coprime integers for every integer n≥2.
- **Reference** · [people.math.wisc.edu](<https://people.math.wisc.edu/~ellenberg/BeElNgdraftFINAL.pdf#page=1>) — Bennett–Ellenberg–Ng Theorem 1 excludes A⁴+B²=C^n for coprime nonzero A,B and n≥4. The exceptional solution for the coefficient-two equation falls outside this application.

</details>

**See also**

- [Can two whole terms of a primitive three-power equality be fourth powers at any height?](support.md#at-most-one-whole-fourth-power)
- [Can a fourth power occur on the square branch at any height?](squares.md#fourth-power-on-the-square-branch-at-any-height)
