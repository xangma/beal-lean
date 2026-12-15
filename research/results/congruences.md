# Congruences and reciprocity

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

The local calculations use residue, order and character tests. Many controls deliberately preserve only part of the original equation. A counterexample to such a test need not satisfy the whole equation.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [For fixed bases how many balanced exponent triples survive the half-depth congruence?](#four-balanced-exponent-triples-for-fixed-bases) · proved
- [Does the actual Jacobian point force class-group quotients at each large middle divisor?](#a-class-group-test-at-every-large-prime-dividing-the-even-base) · proved
- [Which descent conditions follow from a single rational parameter of a full-image marked cover?](#what-one-rational-parameter-forces) · proved
- [Which indices are possible for two odd prime powers summing to a power of two?](#the-dyadic-index-is-one-or-a-single-large-prime) · proved
- [How many consecutive dyadic quadratic moves can preserve three nonunit whole powers?](#at-most-four-dyadic-moves-between-three-power-equalities) · proved
- [Which divisors are forced on C throughout the varying-prime divisibility branch?](#forced-right-divisors-in-three-five-p) · proved
- [For one fixed p, can both prescribed cyclotomic lines occur for infinitely many global parameters?](#global-parameters-for-two-cyclotomic-lines) · proved
- [Can common lifting modulo p² alone exclude the two residual extension directions?](#a-common-lift-of-the-two-residual-extensions) · proved
- [What local splitting and period test follow at a divisor forced by a large even exponent?](#euler-periods-and-a-rank-condition-at-2) · proved
- [Can the joint quadratic sign exclude a family even when both ideal-class tests pass separately?](#joint-sign-excludes-all-exponents) · proved
- [Can both pure-field localization kernels be nonzero on the same middle base?](#both-local-kernels-can-survive-on-the-same-even-base) · proved
- [Can both middle-prime kernels and the dominant-prime period test pass on the same squarefree base?](#squarefree-base-with-both-local-kernels) · bounded
- [Which two ray-class ranks are forced by the same even base?](#two-ray-class-rank-tests-for-the-same-even-base) · proved
- [What must happen if any two exponents are large?](#median-exponent-from-mixed-and-quartic-comparisons) · proved
- [Which companion multiplicities must escape when both odd labels grow?](#simultaneous-large-odd-labels-and-companion-prime-depths) · proved
- [How many distinct primes must the right base have when the left exponents share an odd divisor?](#prime-factors-and-ideal-classes) · proved
- [Which two square classes and unit residues survive above dyadic depth six?](#deep-dyadic-classes-for-both-odd-targets) · proved
- [Does the diagonal sextic always give two independent maps to one elliptic curve?](#repeated-elliptic-factor-of-the-diagonal-sextic) · refuted
- [Do the two outside powers give a simultaneous reciprocity restriction when p divides the even base?](#joint-reciprocity-on-the-two-outside-bases) · proved
- [Do prescribed outside ray classes have to destroy a first-level class-group quotient?](#outside-ray-classes-can-preserve-every-first-level-quotient) · proved
- [Which ideal and element powers occur in the two signed Gauss factors of the corrected cofactor?](#exact-gauss-factors-at-a-shared-prime-exponent) · proved
- [Which shared-label placements force an odd-multiplicity cofactor prime on the third term?](#odd-multiplicity-divisor-at-a-shared-prime-exponent) · proved
- [Which unit powers on the actual shared bases follow from the independent third power?](#whole-base-residues-from-both-shared-exponent-factors) · proved
- [What follows when the square-free product of the dyadic summands has a complementary factorization?](#squarefree-parts-of-the-two-summands-at-a-dyadic-target) · proved
- [Does the bare power equation restrict the parameter over a field at coprime exponents?](#all-noncuspidal-field-parameters) · proved

## Statements and arguments

<a name="four-balanced-exponent-triples-for-fixed-bases"></a>

### For fixed bases how many balanced exponent triples survive the half-depth congruence?

- **Setting** · Fix pairwise coprime A,B,C&gt;1, let N be the greatest base and e its exponent, and let H=C^u≥2^80.
- **Additional condition** · Require both summands in &#91;H/3,2H/3&#93;, the other two exponents coprime, and 3≤r,s,u&lt;6500(log N)^3.

**Conclusion under these assumptions**

At most four triples pass A^r+B^s≡H modulo N^ceil(e/2).

**Argument**

Compare candidate exponents at the largest base using the same half-depth congruence and the balance restriction.

**Why it mattered in the search**

The necessary test bounds the number of triples for each specified set of bases.

**What this argument left unresolved**

The bases can vary, and some congruence survivors need not satisfy equality.

**Possible sources in related files** · [S161](../sources/s151.md#s161) [S320](../sources/s301.md#s320) [S321](../sources/s301.md#s321) [S458](../sources/s451.md#s458) [S493](../sources/s451.md#s493) [S773](../sources/s751.md#s773)

[Catalogue entry](../../research/catalogue/part-11.md#base-sizes-and-balanced-powers) · [Related note](../../proofs/BalancedCharacters.md) · [Source record (JSON)](../records/four-balanced-exponent-triples-for-fixed-bases.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BalancedCharacters.md](../../proofs/BalancedCharacters.md#at-most-four-candidates-with-unrestricted-prime-factors) — At most four triples pass A^r+B^s≡H modulo N^ceil(e/2).

</details>

<a name="a-class-group-test-at-every-large-prime-dividing-the-even-base"></a>

### Does the actual Jacobian point force class-group quotients at each large middle divisor?

- **Setting** · Take distinct primes d,e≥7, n=de, |B|=2^kL^j with L odd square-free and gcd(j,2de)=1 in a primitive signed equality.
- **Additional condition** · Take p and a divisor q of B above the effective outside-pair cutoffs.

**Conclusion under these assumptions**

For every depth 1≤h≤⌊(p v&#95;q(B)−1)/n⌋ the localized class group in the specified torsion field surjects equivariantly onto the full A&#91;q^h&#93;. The divisibility of the marked rational point is uniformly bounded for this pair.

**Argument**

Add the common denominator depths in the rational point’s height, bound its global division, then apply Kummer theory with the prescribed split primes.

**Why it mattered in the search**

Insufficient class-group quotients at even one eligible depth exclude all corresponding primitive equalities.

**What this argument left unresolved**

At some bases the depth range is empty. A general upper bound on the relevant quotients is still needed.

**Possible sources in related files** · [S004](../sources/s001.md#s004) [S727](../sources/s676.md#s727) [S731](../sources/s676.md#s731) [S824](../sources/s751.md#s824)

[Catalogue entry](../../research/catalogue/part-10.md#a-class-group-test-at-every-large-prime-dividing-the-even-base) · [Related note](../../proofs/CofactorReciprocity.md) · [Source record (JSON)](../records/a-class-group-test-at-every-large-prime-dividing-the-even-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [CofactorReciprocity.md](../../proofs/CofactorReciprocity.md#the-whole-class-group-quotient-at-every-large-base-prime) — For every depth 1≤h≤⌊(p v&#95;q(B)−1)/n⌋ the localized class group in the specified torsion field surjects equivariantly onto the full A&#91;q^h&#93;. The divisibility of the marked rational point is uniformly bounded for this pair.

</details>

<a name="what-one-rational-parameter-forces"></a>

### Which descent conditions follow from a single rational parameter of a full-image marked cover?

- **Setting** · Consider primitive positive mixed reduced exponents of maximum at least seven and the rational t=A^r/C^u.
- **Additional condition** · Test a candidate field with the full specified group and allowed ramification.

**Conclusion under these assumptions**

The point field must be Galois over the stated real field of descent with the outer action prescribed by the cover. Failure is detected at a positive density of primes.

**Argument**

Descend the marked cover and compare conjugate Frobenius actions. Construct local parameters and two-power controls for fields passing descent.

**Why it mattered in the search**

This can exclude candidate fields even when individual local parameters exist.

**What this argument left unresolved**

Surviving fields still need a global point with three integral powers. Sufficiently large good primes individually allow the local conditions.

**Possible sources in related files** · [S021](../sources/s001.md#s021) [S149](../sources/s076.md#s149) [S223](../sources/s151.md#s223) [S232](../sources/s226.md#s232) [S469](../sources/s451.md#s469) [S663](../sources/s601.md#s663) [S678](../sources/s676.md#s678) [S706](../sources/s676.md#s706)

[Catalogue entry](../../research/catalogue/part-09.md#what-one-rational-parameter-forces) · [Related note](../../proofs/ConjugateFrobenius.md) · [Source record (JSON)](../records/what-one-rational-parameter-forces.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ConjugateFrobenius.md](../../proofs/ConjugateFrobenius.md#the-descent-forced-by-rationality) — The point field must be Galois over the stated real field of descent with the outer action prescribed by the cover. Failure is detected at a positive density of primes.

</details>

<a name="the-dyadic-index-is-one-or-a-single-large-prime"></a>

### Which indices are possible for two odd prime powers summing to a power of two?

- **Setting** · Let A^r+B^p=2^n be primitive and positive with r,p odd primes and n≥3. Take d+2 minimal for the same ordered square-free parts and write w=(n−2)/d.

**Conclusion under these assumptions**

The index w equals one or a prime t≥11 greater than r, p and √(n−2). In the latter case, if t misses both minimal summands, they give a smaller equality with the same left exponent labels.

**Argument**

Analyze the two coordinates in the dyadic quadratic factorization and apply the power condition at each prime divisor of the index.

**Why it mattered in the search**

This eliminates composite indices without restricting relative summand size and sometimes gives a genuine descent.

**What this argument left unresolved**

Index one, and the prime-index cases where the smaller pair loses a power, remain. A general right base need not be dyadic.

**Possible sources in related files** · [S206](../sources/s151.md#s206) [S574](../sources/s526.md#s574) [S644](../sources/s601.md#s644)

[Catalogue entry](../../research/catalogue/part-09.md#the-dyadic-index-is-one-or-a-single-large-prime) · [Related note](../../proofs/DyadicCoordinateIndex.md) · [Source record (JSON)](../records/the-dyadic-index-is-one-or-a-single-large-prime.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [DyadicCoordinateIndex.md](../../proofs/DyadicCoordinateIndex.md) — The index w equals one or a prime t≥11 greater than r, p and √(n−2). In the latter case, if t misses both minimal summands, they give a smaller equality with the same left exponent labels.

</details>

<a name="at-most-four-dyadic-moves-between-three-power-equalities"></a>

### How many consecutive dyadic quadratic moves can preserve three nonunit whole powers?

- **Setting** · Every vertex is a positive primitive X+Y=H with all three terms nonunit integer powers of independently chosen exponents at least three. Support, heights, exponents and multiplicities can vary.
- **Additional condition** · Each edge selects two signed terms, weights one by 2^k for any k≥0 and the other by one, forms the difference-of-squares identity and normalizes to a positive primitive equality. This restricts the operation. No fixed prime set or increase in height is required.
- **Input** · At every height a three-power equality with all three terms square cannot contain a fourth power. [SquareProductDescent.md](../../proofs/SquareProductDescent.md#the-split-descent)

**Conclusion under these assumptions**

Every such path has at most four edges. After the first move no subsequent product term is a cube, two successive product terms cannot both be fifth powers, and at most one subsequent product can admit an exponent with prime divisor at least seven. That step removes all odd primes of odd multiplicity.

**Argument**

Calculate the full square content at two. Mark the square summand, product and square height. Use the actual power on the product to exclude a sixth power on a marked square, and the two selected odd parts to test the next product. Two signed fifth factors and three rank-zero Mordell groups handle five and three. The signed (p,p,2) theorems locate the only possible loss of odd squarefree support for p≥7.

**Why it mattered in the search**

Every hypothetical counterexample belongs to some fixed finite prime family in the parent question. Within any nonempty such family there is a member with no larger successor from this identity. The obstruction also holds for paths that ignore height and support.

**What this argument left unresolved**

The bound need not be attained. It neither produces a first move from a given equality nor excludes an equality by itself. The existence or absence of primitive three-power equalities and the effect of other arithmetic operations remain open.

**Sources cited in the record** · [S332](../sources/s301.md#s332) [S484](../sources/s451.md#s484) [S603](../sources/s601.md#s603) [S610](../sources/s601.md#s610)

[Read the note](../../proofs/DyadicQuadraticMoves.md) · [Lean (supporting steps)](../../lean/DyadicQuadraticMoves.lean) · [Computation (supporting steps)](../../scripts/verify_dyadic_quadratic_moves.py) · [Source record (JSON)](../records/at-most-four-dyadic-moves-between-three-power-equalities.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [DyadicQuadraticMoves.md](../../proofs/DyadicQuadraticMoves.md) — All signed choices, both weight placements and arbitrary adaptive iterates. Proves the pointwise criterion and the four-edge bound with no dependence on prime support, growth or exponents.
- **Reference** · [personal.math.ubc.ca](<https://personal.math.ubc.ca/~bennett/BeChDaYa-IJNT-2015.pdf#page=10>) — Bennett–Chen–Dahmen–Yazdani, Proposition 13, excludes an opposite sixth power and square with the product a nonunit whole power. Its sole primitive nonzero pattern has sixth-power base one.
- **Reference** · [perso.imj-prg.fr](<https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf#page=2>) — Darmon–Merel, part 2 of the Main Theorem, for the signed primitive fifth powers summing to a square.
- **Reference** · [math.berkeley.edu](<https://math.berkeley.edu/~ribet/Articles/acta.pdf#page=3>) — Ribet, Theorem 3, for the signed equation at five with dyadic coefficient exponent 2, 3 or 4, and with coefficient 2 when the normalized middle base is even. Exponent residue zero uses Fermat.
- **Reference** · [doi.org](<https://doi.org/10.4153/CJM-2004-002-2>) — Bennett–Skinner, Theorems 1.1 and 1.2, at primes at least seven, with square coefficient 1 or 2 and dyadic input coefficient 2^α at full depth α≥3 where applicable. The seven-line correction is checked in the written proof.
- **Lean · support** · [DyadicQuadraticMoves.lean](../../lean/DyadicQuadraticMoves.lean) `Beal.DyadicQuadraticMoves.no_four_further_steps` — The six declarations check the raw identity, equal-depth halves, signed fifth factors, residues of the even depth, the coefficient-one remainder and the final disjoint-pair count. The arithmetic exclusions are in the written proof.
- **Computation · support** · [verify_dyadic_quadratic_moves.py](../../scripts/verify_dyadic_quadratic_moves.py) — PARI 2.15.4 certifies the descent fields, rank zero and the full rational point sets of sizes 6,3,3. The 6636 ordinary-sum checks replay the normalization, product multiplicity gcd and odd squarefree support. The primitive norm control lacks its third required power and checks only the product test.
  - The three Mordell curves y²=x³+D with D=1,4,16. For normalization, every 1≤X&lt;Y≤16 with gcd(X,Y)=1, all three signed pairs and their negatives, both weight placements and 0≤k≤6. Additional zero, unit, pure-dyadic and (2,3,7) controls.

Recorded checks from the repository root

```sh
lean lean/DyadicQuadraticMoves.lean
uv run --python 3.13 --with cypari==2.5.7 python -B scripts/verify_dyadic_quadratic_moves.py
```

</details>

**Uses**

- [Can a primitive Beal equality in three squares have minimum height?](squares.md#descent-from-a-primitive-equality-in-three-squares)

**Extends**

- [Can a quadratic identity always produce a larger primitive equality in the same finite family?](strategy.md#larger-primitive-equality-in-the-same-finite-prime-family)

**See also**

- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)

<a name="forced-right-divisors-in-three-five-p"></a>

### Which divisors are forced on C throughout the varying-prime divisibility branch?

- **Setting** · Take positive coprime A³+B⁵=C^p with prime p≥13.
- **Additional condition** · Assume 3 divides BC and 5 divides AC.
- **Input** · The parity argument identifies the even right base in this branch. [UniformParity.md](../../proofs/UniformParity.md)

**Conclusion under these assumptions**

The product 65708269123530 divides C and A modulo 220 lies in {1,89,131,219}. A divisor ℓ≥2p−1 of C is prime and is ±1 modulo p.

**Argument**

Combine parity, joint order tests and the toric splitting calculation for a common parameter. The unramified alternative supplies the further prime.

**Why it mattered in the search**

The same divisors must occur at any height and for every prime p in this fixed outside family.

**What this argument left unresolved**

These divisibilities alone allow infinitely many bases C.

**Possible sources in related files** · [S070](../sources/s001.md#s070) [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S142](../sources/s076.md#s142) [S193](../sources/s151.md#s193) [S249](../sources/s226.md#s249) [S256](../sources/s226.md#s256) [S258](../sources/s226.md#s258) [S260](../sources/s226.md#s260) [S299](../sources/s226.md#s299) [S304](../sources/s301.md#s304) [S328](../sources/s301.md#s328) [S333](../sources/s301.md#s333) [S338](../sources/s301.md#s338) [S352](../sources/s301.md#s352) [S428](../sources/s376.md#s428) [S486](../sources/s451.md#s486) [S557](../sources/s526.md#s557) [S641](../sources/s601.md#s641) [S643](../sources/s601.md#s643) [S651](../sources/s601.md#s651) [S652](../sources/s601.md#s652) [S749](../sources/s676.md#s749) [S750](../sources/s676.md#s750) [S751](../sources/s751.md#s751) [S752](../sources/s751.md#s752) [S753](../sources/s751.md#s753) [S755](../sources/s751.md#s755) [S757](../sources/s751.md#s757) [S780](../sources/s751.md#s780) [S808](../sources/s751.md#s808)

[Catalogue entry](../../research/catalogue/part-11.md#varying-the-right-exponent) · [Related note](../../proofs/EvenRightBase.md) · [Source record (JSON)](../records/forced-right-divisors-in-three-five-p.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [EvenRightBase.md](../../proofs/EvenRightBase.md) — The product 65708269123530 divides C and A modulo 220 lies in {1,89,131,219}. A divisor ℓ≥2p−1 of C is prime and is ±1 modulo p.
- **Reference** · [EvenRightBase.md](../../proofs/EvenRightBase.md#the-unramified-alternative) — This gives the prime divisor at least 2p−1.

</details>

<a name="global-parameters-for-two-cyclotomic-lines"></a>

### For one fixed p, can both prescribed cyclotomic lines occur for infinitely many global parameters?

- **Setting** · Take the fixed (3,5,p) two-cover problem with prime p≥13 and the primitive branch carrying the first prescribed line.
- **Input** · The second line is equivalent to a cyclotomic torsion condition on the companion Jacobian. [CompanionPrym.md](../../proofs/CompanionPrym.md)

**Conclusion under these assumptions**

Only finitely many global parameters support both prescribed lines. For a rational point on the first cover the cyclotomic p-torsion test on its companion genus-two Jacobian decides whether it lifts.

**Argument**

Apply the fibrewise torsion test and fixed-exponent finiteness on the joint curve.

**Why it mattered in the search**

The two lines impose a global restriction which every finite set of local parameter tests can miss.

**What this argument left unresolved**

Finding all such rational points, and dealing with varying p, requires more.

**Possible sources in related files** · [S008](../sources/s001.md#s008) [S070](../sources/s001.md#s070) [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S142](../sources/s076.md#s142) [S193](../sources/s151.md#s193) [S243](../sources/s226.md#s243) [S249](../sources/s226.md#s249) [S256](../sources/s226.md#s256) [S258](../sources/s226.md#s258) [S260](../sources/s226.md#s260) [S299](../sources/s226.md#s299) [S304](../sources/s301.md#s304) [S328](../sources/s301.md#s328) [S333](../sources/s301.md#s333) [S338](../sources/s301.md#s338) [S352](../sources/s301.md#s352) [S428](../sources/s376.md#s428) [S486](../sources/s451.md#s486) [S556](../sources/s526.md#s556) [S557](../sources/s526.md#s557) [S641](../sources/s601.md#s641) [S643](../sources/s601.md#s643) [S651](../sources/s601.md#s651) [S652](../sources/s601.md#s652) [S749](../sources/s676.md#s749) [S752](../sources/s751.md#s752) [S753](../sources/s751.md#s753) [S755](../sources/s751.md#s755) [S757](../sources/s751.md#s757) [S775](../sources/s751.md#s775) [S780](../sources/s751.md#s780) [S808](../sources/s751.md#s808) [S817](../sources/s751.md#s817)

[Catalogue entry](../../research/catalogue/part-11.md#varying-the-right-exponent) · [Related note](../../proofs/EvenRightBase.md) · [Source record (JSON)](../records/global-parameters-for-two-cyclotomic-lines.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [EvenRightBase.md](../../proofs/EvenRightBase.md#finitely-many-global-parameters-for-each-exponent) — Only finitely many global parameters support both prescribed lines. For a rational point on the first cover the cyclotomic p-torsion test on its companion genus-two Jacobian decides whether it lifts.
- **Reference** · [CompanionPrym.md](../../proofs/CompanionPrym.md) — The Prym calculation supplies the fibrewise lifting test.

</details>

<a name="a-common-lift-of-the-two-residual-extensions"></a>

### Can common lifting modulo p² alone exclude the two residual extension directions?

- **Setting** · Fix distinct outside primes d,e≥7 and p above the effective cutoff.
- **Additional condition** · Use the constructed even bases with square-free odd part, dep dividing the base and one extra divisor of the specified residue-field order.

**Conclusion under these assumptions**

There are infinitely many such supports on which every permitted forward unit class pairs with every permitted reverse class in a common global representation modulo p² at the chosen coefficient prime.

**Argument**

Construct the common lift by corestriction, preserve the local Kummer data above p and check its determinant and allowed ramification.

**Why it mattered in the search**

This answers the common-lift test on a family that already permits the boundary extension class.

**What this argument left unresolved**

The lift need not be the representation of the equality’s actual Jacobian. Higher local data or a global realization criterion is still required.

**Possible sources in related files** · [S023](../sources/s001.md#s023) [S103](../sources/s076.md#s103) [S138](../sources/s076.md#s138) [S182](../sources/s151.md#s182) [S206](../sources/s151.md#s206) [S542](../sources/s526.md#s542) [S658](../sources/s601.md#s658) [S659](../sources/s601.md#s659) [S727](../sources/s676.md#s727) [S731](../sources/s676.md#s731) [S772](../sources/s751.md#s772) [S786](../sources/s751.md#s786) [S793](../sources/s751.md#s793) [S798](../sources/s751.md#s798) [S822](../sources/s751.md#s822)

[Catalogue entry](../../research/catalogue/part-10.md#a-common-lift-of-the-two-residual-extensions) · [Related note](../../proofs/EulerPeriodTest.md) · [Source record (JSON)](../records/a-common-lift-of-the-two-residual-extensions.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [EulerPeriodTest.md](../../proofs/EulerPeriodTest.md#the-common-lift-modulo-the-square-of-the-residual-prime) — There are infinitely many such supports on which every permitted forward unit class pairs with every permitted reverse class in a common global representation modulo p² at the chosen coefficient prime.

</details>

**See also**

- [What local splitting and period test follow at a divisor forced by a large even exponent?](congruences.md#euler-periods-and-a-rank-condition-at-2)

<a name="euler-periods-and-a-rank-condition-at-2"></a>

### What local splitting and period test follow at a divisor forced by a large even exponent?

- **Setting** · Fix distinct d,e≥7 and an even base |B|=2^kL with odd square-free L in a primitive signed equality.
- **Additional condition** · Take p above the computable outside-pair cutoff.

**Conclusion under these assumptions**

At a place over some ℓ dividing L away from 2dep with p dividing ℓ^{f&#95;ℓ}−1, the original twisted extension splits and a change of lattice ramifies. The Euler-period polynomial excludes specified ℓ in the split progression.

**Argument**

Compare the two lattices at multiplicative reduction and evaluate the node-factor period polynomial in the residue field.

**Why it mattered in the search**

This goes beyond requiring a divisor in a residue class by testing its local extension against the designated period.

**What this argument left unresolved**

The equality can have other eligible divisors. The independently needed upper bound on marked rank remains open.

**Possible sources in related files** · [S023](../sources/s001.md#s023) [S103](../sources/s076.md#s103) [S138](../sources/s076.md#s138) [S182](../sources/s151.md#s182) [S206](../sources/s151.md#s206) [S542](../sources/s526.md#s542) [S658](../sources/s601.md#s658) [S659](../sources/s601.md#s659) [S727](../sources/s676.md#s727) [S731](../sources/s676.md#s731) [S772](../sources/s751.md#s772) [S786](../sources/s751.md#s786) [S793](../sources/s751.md#s793) [S798](../sources/s751.md#s798) [S822](../sources/s751.md#s822)

[Catalogue entry](../../research/catalogue/part-10.md#euler-periods-and-a-rank-condition-at-2) · [Related note](../../proofs/EulerPeriodTest.md) · [Source record (JSON)](../records/euler-periods-and-a-rank-condition-at-2.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [EulerPeriodTest.md](../../proofs/EulerPeriodTest.md) — At a place over some ℓ dividing L away from 2dep with p dividing ℓ^{f&#95;ℓ}−1, the original twisted extension splits and a change of lattice ramifies. The Euler-period polynomial excludes specified ℓ in the split progression.

</details>

<a name="joint-sign-excludes-all-exponents"></a>

### Can the joint quadratic sign exclude a family even when both ideal-class tests pass separately?

- **Setting** · Consider primitive positive 3^r+30149^s=(3506c²)^u, r,s,u≥3.
- **Additional condition** · Take c≡2 modulo 3 and c≡±29 modulo 73.

**Conclusion under these assumptions**

There is no such primitive equality for any exponents. The family belongs to a construction permitting both separate ideal-class tests and the indicated finite congruences.

**Argument**

Use the two norm equations together. Their shared sign imposes incompatible root choices at actual prime divisors of the bases.

**Why it mattered in the search**

This excludes all exponent choices on the displayed family.

**What this argument left unresolved**

The sign need not conflict on other bases. Excluding every choice of bases needs an independent implication.

**Possible sources in related files** · [S172](../sources/s151.md#s172) [S727](../sources/s676.md#s727)

[Catalogue entry](../../research/catalogue/part-11.md#prime-factors-and-ideal-classes) · [Related note](../../proofs/JointOrientations.md) · [Source record (JSON)](../records/joint-sign-excludes-all-exponents.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [JointOrientations.md](../../proofs/JointOrientations.md#an-exclusion-for-every-exponent-while-both-ideal-tests-pass) — There is no such primitive equality for any exponents. The family belongs to a construction permitting both separate ideal-class tests and the indicated finite congruences.

</details>

<a name="both-local-kernels-can-survive-on-the-same-even-base"></a>

### Can both pure-field localization kernels be nonzero on the same middle base?

- **Setting** · Fix distinct odd primes R&gt;S. In Q(B^(1/R)) test virtual S-units modulo Sth powers for local triviality above the middle primes, and interchange R,S for the other kernel.
- **Additional condition** · In the infinite construction prescribe a dyadic valuation and any finite set of primes containing 2,R,S.

**Conclusion under these assumptions**

Infinitely many even B have simultaneous nonzero kernel classes with each prescribed odd prime occurring exactly once and all other odd multiplicities at most S−2.

**Argument**

Construct norm identities in the two pure fields and detect nonpowers by residues. Check the large square-free witness with a primality certificate and exact local arithmetic.

**Why it mattered in the search**

This exhibits compatibility of the two ray-rank tests, including an example in which all three exponents divide the base.

**What this argument left unresolved**

Those kernel classes need not come from integral solutions. The three global powers or a new exclusion must distinguish the surviving data.

**Possible sources in related files** · [S080](../sources/s076.md#s080) [S249](../sources/s226.md#s249) [S533](../sources/s526.md#s533) [S709](../sources/s676.md#s709) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728)

[Catalogue entry](../../research/catalogue/part-10.md#both-local-kernels-can-survive-on-the-same-even-base) · [Related note](../../proofs/JointPureKernels.md) · [Source record (JSON)](../records/both-local-kernels-can-survive-on-the-same-even-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [JointPureKernels.md](../../proofs/JointPureKernels.md#simultaneous-survivors-for-varying-exponents) — Infinitely many even B have simultaneous nonzero kernel classes with each prescribed odd prime occurring exactly once and all other odd multiplicities at most S−2.

</details>

<a name="squarefree-base-with-both-local-kernels"></a>

### Can both middle-prime kernels and the dominant-prime period test pass on the same squarefree base?

- **Setting** · Test the squarefree input d=7, e=19, p=113, B=39040322314ℓ specified by the cyclotomic construction in the certificate.

**Finite result**

Both local kernels are nonzero, 379 is the sole prime flagged by the trace test and divides B, and the 1,753-digit prime ℓ carries more than 112/113 of log B and passes the period test.

**Calculation**

Certify ℓ by ECPP, check the two nonpowers by reduction at 29 and 191, and evaluate the trace and weight conditions on the same B.

**Why it mattered in the search**

This records an explicit obstacle to excluding the three divisibilities by combining those necessary tests.

**What this argument left unresolved**

The example tests candidate base data. Existence of signed outside powers giving an integer equality remains a separate question.

**Possible sources in related files** · [S080](../sources/s076.md#s080) [S249](../sources/s226.md#s249) [S533](../sources/s526.md#s533) [S709](../sources/s676.md#s709) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728)

[Catalogue entry](../../research/catalogue/part-10.md#both-local-kernels-can-survive-on-the-same-even-base) · [Related note](../../proofs/JointPureKernels.md) · [Computation (claim)](../../scripts/verify_joint_pure_kernels.gp) · [Source record (JSON)](../records/squarefree-base-with-both-local-kernels.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Computation · claim** · [verify_joint_pure_kernels.gp](../../scripts/verify_joint_pure_kernels.gp) — Exact checks verify primality, both independent nonpowers, trace flags and the period and weight conditions for this input.
  - R=19, S=7, p=113, k=1, Q={2,7,19,113,379}, T=3427. The GP script constructs ℓ and B from those data.
- **Reference** · [JointPureKernels.md](../../proofs/JointPureKernels.md#an-unconditional-squarefree-certificate) — The construction gives ℓ=Φ₇(t)/7 and the residues at 29 and 191 certifying the nonpowers.

Recorded checks from the repository root

```sh
gp -q -f scripts/verify_joint_pure_kernels.gp
```

</details>

<a name="two-ray-class-rank-tests-for-the-same-even-base"></a>

### Which two ray-class ranks are forced by the same even base?

- **Setting** · Take a primitive signed a^d+c^e=B^p, distinct primes d,e≥7, |B|=2^kL^m, L odd square-free and gcd(m,2de)=1.
- **Additional condition** · Take prime p above the effective outside-pair cutoff.

**Conclusion under these assumptions**

For each ordering (R,S) the dimension over F&#95;S of the ray class group modulo S at modulus (S²) of Q(B^{1/R}) is at least (R+3)/2.

**Argument**

Use the norm factor of the actual outside coordinate to construct a nonzero class in the kernel of localization above S and add its dimension to the ray rank.

**Why it mattered in the search**

Failure of either rank condition excludes all outside bases at the specified B in the large-p range.

**What this argument left unresolved**

Both ranks can meet their lower bounds. The cutoff and the large-base class groups alone do not settle the conjecture.

**Possible sources in related files** · [S114](../sources/s076.md#s114) [S169](../sources/s151.md#s169) [S727](../sources/s676.md#s727)

[Catalogue entry](../../research/catalogue/part-10.md#two-ray-class-rank-tests-for-the-same-even-base) · [Related note](../../proofs/MiddleRayRanks.md) · [Source record (JSON)](../records/two-ray-class-rank-tests-for-the-same-even-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MiddleRayRanks.md](../../proofs/MiddleRayRanks.md) — For each ordering (R,S) the dimension over F&#95;S of the ray class group modulo S at modulus (S²) of Q(B^{1/R}) is at least (R+3)/2.

</details>

<a name="median-exponent-from-mixed-and-quartic-comparisons"></a>

### What must happen if any two exponents are large?

- **Setting** · Any primitive positive X+Y=H in three nonunit powers with independent reduced labels, including a least counterexample. Use each term’s least reduced label. For any L≥5 containing all primes dividing D=sf(XYH), take any pair of terms, possibly including the even one.

**Conclusion under these assumptions**

Use G(L)=F(L) of OddQuarticExponents (1). For any pair with both least labels above G(L), each member T with an odd prime divisor ≤L forces P₄(W)&gt;L on each companion W. A prime in &#91;5,L&#93; on T also forces P₃(W)&gt;L there. Thus either neither member has a prime in &#91;5,L&#93; or at least two terms pass both large-prime tests, and if both have such a prime then all three pass both. P&#95;d(W) is the largest prime whose multiplicity in W is not divisible by d, or 1 if absent. The detecting primes can differ.

**Argument**

Use the actual dyadic poles on the even target, then lower away from the target's odd trace prime in the two ordered comparisons. At the cutoff covering D every remaining square coefficient has support through L. Combine both orders on each term. Check the missing-prime alternative by parity and primitive addition, with a further descent only at least height.

**Why it mattered in the search**

Every pair, including one containing the even target, must meet the same necessary conditions for failure of a bound for two labels at fixed D. When both odd terms miss &#91;5,L&#93; they are squares and their difference is the even summand. This does not rule out a counterexample.

**What this argument left unresolved**

Both companions can have large coefficient primes, or the two large terms can lack small trace primes. The proof leaves these possibilities open for genuine three-power additions and gives no median bound from D alone. D itself may vary.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S316](../sources/s301.md#s316) [S500](../sources/s451.md#s500) [S571](../sources/s526.md#s571) [S685](../sources/s676.md#s685) [S698](../sources/s676.md#s698) [S700](../sources/s676.md#s700) [S764](../sources/s751.md#s764)

[Catalogue entry](../../research/catalogue/part-04.md#two-large-exponents-in-any-placement) · [Related note](../../proofs/MixedOddTarget.md) · [Lean (supporting steps)](../../lean/MedianTarget.lean) · [Computation (supporting steps)](../../scripts/verify_median_target.py) · [Source record (JSON)](../records/median-exponent-from-mixed-and-quartic-comparisons.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [MixedOddTarget.md](../../proofs/MixedOddTarget.md#simultaneous-growth-on-the-two-odd-terms) — The implication for odd targets. This proof assumes an odd target when treating reduction at two.
- **Written argument · claim** · [MedianTarget.md](../../proofs/MedianTarget.md) — The per-term estimates in both parities and (1) give the asserted disjunction in all placements. The missing-prime section separates parity at every height from a further restriction using least height.
- **Written argument · support** · [MedianTarget.md](../../proofs/MedianTarget.md#a-further-restriction-at-least-height) — At least height with two large labels and median min(P₃,P₄)≤L, if both odd labels are large then the even term supplies a prime in &#91;5,L&#93; of depth indivisible by three. If all three terms miss &#91;5,L&#93;, D=2 and only the even summand and the odd summand can have large labels. Their coprime halves and the height root satisfy the additional displayed power conditions.
- **Written argument · support** · [MedianTarget.md](../../proofs/MedianTarget.md#what-the-absence-of-small-primes-tests) — Fixed D=2, arbitrarily large cutoff, exact addition with one true higher power and two odd squares satisfying prescribed local powers. The converse approximation retains all three higher powers and loses exact addition. Neither supplies a counterexample.
- **Lean · support** · [MedianTarget.lean](../../lean/MedianTarget.lean) `Beal.MedianTarget.mod_five; Beal.MedianTarget.control` — The nonzero square obstruction modulo five and the primitive additive control identity. The global power and CRT assertions are written.
- **Computation · support** · [verify_median_target.py](../../scripts/verify_median_target.py) — 540 pass the imposed per-target rules and the missing odd term's label test. Checks the median implications and location of 3 when both odd labels are large with median m≤L. These are logical tests without a realizability claim.
  - 8,192 tuples of large-label flags (at least two large), trace flags in &#91;5,L&#93;, four placements or absence of 3 and P₃,P₄ flags. The first term is even.

Recorded checks from the repository root

```sh
lake env lean lean/MedianTarget.lean
python3 -B scripts/verify_median_target.py
```

</details>

**Uses**

- [Which trace primes bound the exponent of the even term?](remainders.md#even-target-bound-from-mixed-and-quartic-comparisons)

**See also**

- [Which companion multiplicities must escape when both odd labels grow?](congruences.md#simultaneous-large-odd-labels-and-companion-prime-depths)
- [Can a cube and a square lower the cost of bounding an odd exponent?](quartic.md#odd-target-bound-from-a-cube-and-a-square)
- [Can the quartic label bound ignore large primes of depth two modulo four on the second companion?](quartic.md#odd-target-bound-from-one-quartic-coefficient)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Can a sixth power, a repeated reduced label, or the label set {3,5,7} occur on the square branch at any height?](squares.md#possible-prime-labels-on-the-square-branch)
- [How many odd primes must divide the even base when both odd terms are squares?](squares.md#two-odd-primes-in-the-even-base-of-an-odd-square-equality)

<a name="simultaneous-large-odd-labels-and-companion-prime-depths"></a>

### Which companion multiplicities must escape when both odd labels grow?

- **Setting** · Any primitive positive three-power X+Y=H, including a least one. Write E for the even term, O₁,O₂ for the odd terms, D=sf(XYH), P(1)=1. For any whole W put P&#95;d(W)=max({1}∪{q prime: d does not divide v&#95;q(W)}).
- **Additional condition** · For the joint growth conclusions take any L≥max(5,P(D)) and both odd non-fourth targets with actual prime labels above F(L). A trace on a given target in &#91;5,L&#93; is used only when it exists. The per-order tests make sense at every L≥5, even if P(D)&gt;L.
- **Input** · The combined mixed and quartic bound applies to each odd target independently, allowing the least trace prime above three to be absent. [MixedOddTarget.md](../../proofs/MixedOddTarget.md)

**Conclusion under these assumptions**

At L≥max(5,P(D)), each odd target of label above F(L) carrying a prime at most L forces P₄&gt;L on both companions. A prime in &#91;5,L&#93; on that target forces P₃&gt;L there too. Thus if both odd targets supply such primes and both labels exceed F(L), every term has both P₃&gt;L and P₄&gt;L. Even without prescribed primes, unless both odd terms are squares the two large labels force this joint conclusion on E and at least one odd term. The detecting primes may differ.

**Argument**

At a cutoff test both companion orders and both trace conditions on the same terms. Outside the fixed squarefree support, all multiplicities are even. If neither odd square class has a prime above 3, disjointness and 8 dividing E force both odd terms to be squares. Read the distinct detecting depths modulo 12. Check the limitations by exact primitive sums with specified missing powers.

**Why it mattered in the search**

Compared with the quartic condition alone, sufficiently large odd labels now require simultaneous growth of two kinds of prime on identified terms at fixed D in the stated placements. If both trace primes are bounded, a cube or fourth power outside the cutoff on E, or such a choice on each odd term, bounds both odd least labels and yields qualitative finiteness at fixed D.

**What this argument left unresolved**

Large trace primes, both odd squares, simultaneous large coefficients and varying D remain possible in the estimates. No single prime has been forced to detect both losses. The weakened controls do not realize three global higher powers.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S316](../sources/s301.md#s316) [S571](../sources/s526.md#s571) [S685](../sources/s676.md#s685) [S698](../sources/s676.md#s698) [S700](../sources/s676.md#s700) [S764](../sources/s751.md#s764)

[Read the note](../../proofs/MixedOddTarget.md#simultaneous-growth-on-the-two-odd-terms) · [Lean (supporting steps)](../../lean/MixedOddTarget.lean) · [Computation (supporting steps)](../../scripts/verify_mixed_odd_target.py) · [Source record (JSON)](../records/simultaneous-large-odd-labels-and-companion-prime-depths.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MixedOddTarget.md](../../proofs/MixedOddTarget.md#simultaneous-growth-on-the-two-odd-terms) — Two threshold tests at arbitrary D, the precise consequences at L≥max(5,P(D)), both, one or neither trace supplied, consequences for simultaneous growth and the proper scope of the earlier qualitative finiteness theorem.
- **Written argument · support** · [MixedOddTarget.md](../../proofs/MixedOddTarget.md#gain-and-limitation) — A family with both true companion powers, full prescribed target depth at 5 and unbounded quartic cost, losing the target at 13. A second family has D=2 and a genuine even cube but only squares on the odd terms, which avoid all primes through an arbitrary cutoff.
- **Lean · support** · [MixedOddTarget.lean](../../lean/MixedOddTarget.lean) `Beal.MixedOddTarget.costs_at_cutoff; Beal.MixedOddTarget.small_odd_classes; Beal.MixedOddTarget.separate_depths` — Arithmetic of the finite trace costs after the squarefree cutoff, parity for the classes 1 and 3 in every height placement, and the two exclusive residue classes of depth types.
- **Computation · support** · [verify_mixed_odd_target.py](../../scripts/verify_mixed_odd_target.py) — Exact Boolean test of both orderings on both odd terms and the squarefree-cutoff consequence. Checks the simple-root residues for the first control without selecting exponent signatures or realizations of Beal.
  - All 4096 subsets of depth residues modulo 12, their eight distinct support statuses, all 4096 triples of statuses and admissible pairs of trace flags, the disjoint residues 1 and 3 modulo 8, and both signs on nonzero squares modulo 5 and 13.

Recorded checks from the repository root

```sh
lake env lean lean/MixedOddTarget.lean
python3 -B scripts/verify_mixed_odd_target.py
```

</details>

**Uses**

- [Can a cube and a square lower the cost of bounding an odd exponent?](quartic.md#odd-target-bound-from-a-cube-and-a-square)

**See also**

- [Can each term be a cube or fourth power outside fixed primes at infinitely many primitive heights?](support.md#finiteness-with-cubes-or-fourths-outside-fixed-primes)
- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)
- [Must a prime at least five have odd multiplicity on an odd term?](division.md#odd-multiplicity-prime-on-an-odd-term)

<a name="prime-factors-and-ideal-classes"></a>

### How many distinct primes must the right base have when the left exponents share an odd divisor?

- **Setting** · Let A,B&gt;1 be coprime in A^r+B^s=C^u.
- **Additional condition** · Let D be an odd positive divisor of both left exponents.

**Conclusion under these assumptions**

The right base has at least as many distinct prime divisors as D has positive divisors. For D=h^k this is at least k+1, including when h divides C.

**Argument**

Factor the odd power sum into cyclotomic factors and separate primes by their orders, accounting for the prime in the exponent.

**Why it mattered in the search**

Together with the quadratic ideal and sign tests in the catalogue, the count excludes right supports too small for a forced common divisor.

**What this argument left unresolved**

After absorbing powers already in the bases the left exponents can still be coprime. In that case the prime count can be vacuous.

**Possible sources in related files** · [S274](../sources/s226.md#s274) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S842](../sources/s826.md#s842)

[Catalogue entry](../../research/catalogue/part-11.md#prime-factors-and-ideal-classes) · [Related note](../../proofs/OddOrderDescent.md) · [Source record (JSON)](../records/prime-factors-and-ideal-classes.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OddOrderDescent.md](../../proofs/OddOrderDescent.md) — The right base has at least as many distinct prime divisors as D has positive divisors. For D=h^k this is at least k+1, including when h divides C.

</details>

<a name="deep-dyadic-classes-for-both-odd-targets"></a>

### Which two square classes and unit residues survive above dyadic depth six?

- **Setting** · Fix E=au³ and Oᵢ=bᵢvᵢ³=sᵢzᵢ², with the positive primitive integer coefficient data, signs and reduced labels of the three terms. In the local test the odd terms are units and E is even and nonzero.
- **Additional condition** · For the exact local criterion fix a pair of globally allowed cubic norm square classes, in the algebras θⱼ³=a²bⱼ, and take d=v₂(E)≥7. Genuine integer equalities supply their own pair. The claim classifies the primitive 2-adic test, allowing both signed orientations on the same three values.

**Conclusion under these assumptions**

At every depth d≥7 the two factor classes are the images of s₁ and s₂. For a fixed admissible pair, the simultaneous test passes exactly when it has these images, d≡v₂(a) mod 3, the even label divides d, and the signed odd-term unit classes intersect modulo 16 as specified in the proof. Thus the test either caps depth at six or admits unbounded depths at the same labels.

**Argument**

In every dyadic field component the correction to the odd factor has valuation d/3 in the normalization v(2)=1. Apply Hensel twice and use the same signed addition when reconstructing the local roots. Treat the primes of the squarefree target by first-degree factorization and the separate cubic behavior at 3.

**Why it mattered in the search**

Failure of the joint conditions above six excludes that depth for a genuine equality and limits the even label to 3, 4 or 5 if every large depth fails. The explicit two-global-power control proves the uniform ceiling from the tests alone is false.

**What this argument left unresolved**

The identified large-depth local classes can have the necessary ideal parities globally. Excluding a genuine equality in this branch needs information from the integer roots or prime factors outside these dyadic tests. No effective cutoff for the genuine integer problem is asserted.

**Possible sources in related files** · [S584](../sources/s526.md#s584) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-06.md#the-two-odd-targets-and-the-multiplicity-at-2) · [Related note](../../proofs/OddTargetDepth.md) · [Computation (supporting steps)](../../scripts/verify_odd_target_depth.gp) · [Source record (JSON)](../records/deep-dyadic-classes-for-both-odd-targets.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OddTargetDepth.md](../../proofs/OddTargetDepth.md#the-local-criterion) — All sign placements, cube-free and squarefree coefficients, split and field factors, and all original reduced labels. Gives an exact residue and valuation criterion for each d≥7 on the same primitive 2-adic triple.
- **Written argument · support** · [OddTargetDepth.md](../../proofs/OddTargetDepth.md#global-classes-for-a-squarefree-target) — Gives the coefficient, target-prime and 3-adic ideal valuations, the split cubic algebra and the associated finite global square-class list.
- **Written argument · support** · [OddTargetDepth.md](../../proofs/OddTargetDepth.md#a-simultaneous-control-with-three-odd-labels) — Constructs a pair passing the criterion for arbitrarily large depths. The last paragraph of the construction lets the independent odd prime labels vary.
- **Computation · support** · [verify_odd_target_depth.gp](../../scripts/verify_odd_target_depth.gp) — Certifies primality, both norms, all possible supporting ideals and their valuations, and both local comparisons to the same lifted triple. The written CRT and Hensel argument covers the unbounded depths.
  - PARI 2.15.4. The one seed 2⁷·378569+13⁵=5¹¹, its two actual cubic fields, and one simultaneous integer lift at depth 28.

Recorded checks from the repository root

```sh
uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("scripts/verify_odd_target_depth.gp")'
```

</details>

**Extends**

- [Can the two odd terms bound the power of 2 in the even term?](squares.md#dyadic-depth-from-both-odd-targets)
- [Which local square class detects deeper dyadic multiplicity in a fourth power with coefficients 4 and b²?](squares.md#dyadic-square-class-for-a-variable-cubic-coefficient)

<a name="repeated-elliptic-factor-of-the-diagonal-sextic"></a>

### Does the diagonal sextic always give two independent maps to one elliptic curve?

- **Setting** · Start with any least-height primitive Beal equality of three nonunit terms with three independently reduced exponents. Write each absolute term as Tᵢ=cᵢxᵢ⁶, using its positive sixth-power-free part. The three cᵢ are pairwise coprime and their placements are supplied by the equality. The roots xᵢ may equal one.
- **Setting** · In the order T₁+T₂=T₃ the resulting smooth projective plane curve C is c₁X₁⁶+c₂X₂⁶=c₃X₃⁶. It has a rational point with all coordinates nonzero. The identity and the question make sense at every height, whether the even term is the sum or a summand.
- **Additional condition** · To test what the coefficient identity and the two genuine odd powers imply on their own, allow primitive nonunit integer sums with both odd terms exact Beal powers of independent labels, while relaxing the requirement that the even term be a global power. The coefficients are still the actual global sixth-power-free parts of all three terms.

**Statement refuted**

For every primitive positive sum of nonunit integers whose two odd terms are powers of independently chosen reduced labels and whose even term is unrestricted, the sextic formed from its actual sixth-power-free parts has some elliptic target D/Q with rank Hom&#95;Q(J&#95;C,D) at least two. This is the relaxed universal assertion tested by the witness.

**How the test fails**

Decompose the full genus-ten Jacobian by ten rational character-pair projectors. Transport the action from the smooth Fermat model, compute exact tame inertia orders at coefficient primes of residue characteristic greater than three, and distinguish all ten on the single prescribed seed. Use End^0 over Q of a rational elliptic curve to pass from multiplicities to ranks of Hom.

**Why it mattered in the search**

A repeated rational elliptic factor would supply two independent maps. A rank strictly smaller than the number of independent maps, together with explicit height comparisons, could give an effective bound at the given coefficients. A primitive tuple with the two odd powers and no repeated rational elliptic factor would refute the structural guarantee from these data. It would leave open whether the additional global even-power condition forces a different restriction.

**What this argument left unresolved**

The relaxed structural guarantee fails. The seed lacks the global even power, so an implication using all three genuine powers is still open. Any height argument on a tuple with a repeated target also needs its rational Mordell–Weil rank strictly below the number of independent maps and effective height comparisons.

**Sources cited in the record** · [S602](../sources/s601.md#s602) [S769](../sources/s751.md#s769)

[Catalogue entry](../../research/catalogue/part-07.md#elliptic-maps-from-the-diagonal-sextic) · [Related note](../../proofs/OddTargetDepth.md) · [Computation (supporting steps)](../../scripts/verify_diagonal_sextic.py) · [Source record (JSON)](../records/repeated-elliptic-factor-of-the-diagonal-sextic.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [OddTargetDepth.md](../../proofs/OddTargetDepth.md#a-simultaneous-control-with-three-odd-labels) — The seed 2⁷·378569+13⁵=5¹¹ gives an admissible primitive triple with two genuine odd powers and all coefficient identities over the integers. The even term fails every nontrivial global power condition at 378569. On the sextic the coefficients are (2·378569,13⁵,5⁵) and the point is (2:1:5). This supplies a test input and no Jacobian computation.
- **Reference** · [math.mcgill.ca](<https://www.math.mcgill.ca/darmon/pub/Articles/Research/12.Granville/pub12.pdf#page=3>) — Darmon–Granville, Theorem 2, gives finiteness for fixed coefficients of a primitive diagonal equation of signature (6,6,6). The effectiveness and elliptic multiplicity questions are separate.
- **Reference** · [people.maths.ox.ac.uk](<https://people.maths.ox.ac.uk/flynn/arts/art17.pdf#page=2>) — Flynn and Wetherell, §1, explain the Dem’janenko–Manin rank condition and explicitness needed for a height bound, illustrated on Fermat quartics. They do not establish the condition for these sextics.
- **Counterexample · claim** · [DiagonalSextic.md](../../proofs/DiagonalSextic.md#distinguishing-the-coefficient-twists) — The positive primitive sum has two genuine odd powers and all actual coefficient identities. Every rational elliptic target has Hom rank zero or one. The even term has multiplicity one at q and fails every nontrivial global power condition.
  - With q=378569 prime, 2⁷q+13⁵=5¹¹ gives the point (2:1:5) at the global sixth-power-free coefficients (2q,13⁵,5⁵). The ten factors have ten distinct inertia order triples at q,13,5.
- **Written argument · claim** · [DiagonalSextic.md](../../proofs/DiagonalSextic.md#the-ten-factors-over-the-rationals) — The Galois-invariant projectors give actual elliptic subvarieties over Q and exhaust the entire Jacobian up to Q-isogeny. The following inertia calculation proves nonisogeny on the witness.
- **Computation · support** · [verify_diagonal_sextic.py](../../scripts/verify_diagonal_sextic.py) — Checks all ten projector numerators on every character using integer sixth-root traces, the global coefficients and seed, and the ten distinct inertia order triples from the proved twist formula. No Mordell–Weil ranks are computed.
  - All 36 diagonal automorphisms modulo simultaneous scaling, the full 36-character group, 10 positive weights of sum six and their inverses, and the specified primitive seed.

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_diagonal_sextic.py
```

</details>

**See also**

- [Can the two odd terms bound the power of 2 in the even term?](squares.md#dyadic-depth-from-both-odd-targets)
- [Can the height be bounded effectively from the cube-free part of the product?](cubes.md#effective-height-at-fixed-cube-free-product)

<a name="joint-reciprocity-on-the-two-outside-bases"></a>

### Do the two outside powers give a simultaneous reciprocity restriction when p divides the even base?

- **Setting** · Let a^d+c^e=B^p be a primitive signed equality, p≥5 prime, p dividing B and p not dividing de.
- **Additional condition** · Suppose neither outside base is a rational pth power.

**Conclusion under these assumptions**

The equality supplies an everywhere-unramified degree-p extension of Q(ζ&#95;p, a^(1/p), c^(1/p)) in which every prime over pacB splits.

**Argument**

Construct the nonabelian norm extension from the actual factors and compare the two outside contributions by reciprocity.

**Why it mattered in the search**

The result uses both outside terms on the same equality and excludes data violating the required splitting or relation.

**What this argument left unresolved**

The tests can pass for some outside bases at every prescribed middle base of the control family. They do not force an integral equality or an excluded divisor.

**Possible sources in related files** · [S180](../sources/s151.md#s180) [S543](../sources/s526.md#s543) [S723](../sources/s676.md#s723) [S727](../sources/s676.md#s727) [S836](../sources/s826.md#s836)

[Catalogue entry](../../research/catalogue/part-09.md#joint-reciprocity-on-the-two-outside-bases) · [Related note](../../proofs/OutsideHeisenberg.md) · [Source record (JSON)](../records/joint-reciprocity-on-the-two-outside-bases.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OutsideHeisenberg.md](../../proofs/OutsideHeisenberg.md) — The equality supplies an everywhere-unramified degree-p extension of Q(ζ&#95;p, a^(1/p), c^(1/p)) in which every prime over pacB splits.

</details>

<a name="outside-ray-classes-can-preserve-every-first-level-quotient"></a>

### Do prescribed outside ray classes have to destroy a first-level class-group quotient?

- **Setting** · Fix distinct primes d,e≥7, prime p&gt;de and |B|=2^kL with L odd square-free and dep dividing B.
- **Additional condition** · Choose any realizable Frobenius prescription in the two pure-field ray groups.

**Conclusion under these assumptions**

Infinitely many outside primes r with that prescription preserve every first-level equivariant map after r is inverted, simultaneously for all q dividing B with q&gt;de.

**Argument**

Compare the ray and torsion fields, use Frobenius compatibility and compute how localization acts on each candidate quotient.

**Why it mattered in the search**

These conditions cannot oblige a base divisor to erase the required first-level quotient on those supports.

**What this argument left unresolved**

The assertion allows spaces of maps of dimension zero. General nonvanishing, higher levels and a forced excluded outside divisor remain open.

**Possible sources in related files** · [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728)

[Catalogue entry](../../research/catalogue/part-09.md#outside-ray-classes-can-preserve-every-first-level-quotient) · [Related note](../../proofs/OutsideRayCompatibility.md) · [Source record (JSON)](../records/outside-ray-classes-can-preserve-every-first-level-quotient.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [OutsideRayCompatibility.md](../../proofs/OutsideRayCompatibility.md#keeping-all-candidate-quotients) — Infinitely many outside primes r with that prescription preserve every first-level equivariant map after r is inverted, simultaneously for all q dividing B with q&gt;de.

</details>

<a name="exact-gauss-factors-at-a-shared-prime-exponent"></a>

### Which ideal and element powers occur in the two signed Gauss factors of the corrected cofactor?

- **Setting** · Take coprime signed integers a&gt;b of magnitude greater than one, prime p≥5, Q=Φ&#95;p(a,b), ε=1 if p|a−b and zero otherwise. In K of discriminant (−1)^((p−1)/2)p let G be the product over nonzero quadratic residue exponents and ρ the same product at (1,1).
- **Additional condition** · For the power conclusions suppose Q/p^ε=v^t, with t=lcm(2,s), s=4 or an odd prime. In an actual equality W^s=a^p−b^p this follows whenever the cofactor has no odd-multiplicity prime away from p, in particular if p&gt;2 sf(XYH). The element-square conclusion only uses t even.
- **Input** · The cyclotomic coset products give the conjugate quadratic factors of the homogeneous cyclotomic polynomial. [arxiv.org](<https://arxiv.org/pdf/1004.5466#page=2>)

**Conclusion under these assumptions**

The greatest common ideal divisor of G and its conjugate is (ρ)^ε. For g=G/ρ^ε the condition Q/p^ε=v^t is equivalent to (g)=I^t with NI=v, supported on exactly one prime above each divisor of v. One has g=ηγ² with (γ)=I^(t/2); η=1 in the real field, and η=(c/p) in the imaginary field for c=a−b if ε=0 and c=b otherwise. The order of &#91;I&#93; divides t/2. The ideal I is principal for odd s≥p by the quadratic Minkowski bound. A principal I leaves an even power of a real fundamental unit modulo tth powers, or the explicit sign in the imaginary field. On a disjoint pair, adjoining a missing pth root makes both coset products norm to the same power (W^s)^((p−1)/2).

**Argument**

Assign the unique vanishing cyclotomic factor at each split cofactor prime and normalize the ramified prime by ρ. Use Ng=k² to write g=(g+k)²/(Tr g+2k), then determine the rational square class and the sign. Track the unit for a principal ideal root and compute the orbit product for the missing root over Q(μ&#95;p).

**Why it mattered in the search**

Comparing the actual element square at p and 2 bounds two labels in additional signed residue configurations. Taking the two conjugate ideal roots alone gives back the rational cofactor condition. When a root is adjoined the two rational norms already follow from the given sum.

**What this argument left unresolved**

The higher ideal root can have s-torsion class. A principal root in a real field still leaves a unit from a field depending on p. Even if both parameters are resolved, controlling the same integral Gauss value and its linear power uniformly in p,s remains open. The norm identity for disjoint labels supplies no rational separation of the cofactors.

**Sources cited in the record** · [S120](../sources/s076.md#s120)

[Read the note](../../proofs/SharedPrimeGauss.md#the-two-quadratic-factors) · [Lean (supporting steps)](../../lean/SharedPrimeGauss.lean) · [Computation (supporting steps)](../../scripts/verify_shared_prime_gauss.py) · [Source record (JSON)](../records/exact-gauss-factors-at-a-shared-prime-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SharedPrimeGauss.md](../../proofs/SharedPrimeGauss.md) — The common ideals, signed squares, ideal orders and units in both types of quadratic field, and the distinct-label norm computation over the cyclic degree-p extension.
- **Lean · support** · [SharedPrimeGauss.lean](../../lean/SharedPrimeGauss.lean) `Beal.SharedPrimeGauss.norm_square` — The norm-square identity over an arbitrary commutative ring after clearing the rational denominator.
- **Lean · support** · [SharedPrimeGauss.lean](../../lean/SharedPrimeGauss.lean) `Beal.SharedPrimeGauss.gauss_seven` — The homogeneous polynomial norm identity at 7 used to verify the correction in the dyadic control.
- **Computation · support** · [verify_shared_prime_gauss.py](../../scripts/verify_shared_prime_gauss.py) — Both prime ideals over 283 have exact order five. The given generator has primitive coefficients and norm 283⁵. Squaring that generator gives coprime signed-square factors with tenth-power norm and a nonprincipal tenth ideal root. This control imposes only the stated field, norm and ideals.
  - Discriminant −47, both split primes over 283, the primitive generator 1267315+89382(1+√−47)/2 and all possible principal norm representations of 283.

Recorded checks from the repository root

```sh
lean lean/SharedPrimeGauss.lean
python3 -B scripts/verify_shared_prime_gauss.py
```

</details>

**Extends**

- [Does the squarefree part bound two exponents when two terms share an odd prime exponent?](gaps.md#two-bounded-exponents-when-a-prime-label-is-shared)

**See also**

- [What prime divisor congruence is forced when an odd prime divides both left exponents?](signatures.md#two-right-base-primes-at-a-shared-odd-exponent)

<a name="odd-multiplicity-divisor-at-a-shared-prime-exponent"></a>

### Which shared-label placements force an odd-multiplicity cofactor prime on the third term?

- **Setting** · Take any primitive positive equality of three nonunit powers with D=sf(XYH). The gcd of all prime multiplicities of each whole term determines its actual presentations. All prime supports, multiplicities, signs after rearrangement and heights are allowed.
- **Additional condition** · Two terms share an odd prime exponent p. For p≥5 write the signed equality as W^s=a^p−b^p&gt;0, with the third term's actual reduced label s and J=sf(W^s). Use P(1)=1 for the largest-prime function.
- **Input** · For a coprime Lucas recurrence with positive discriminant and second coefficient 2 mod 4, Granville's Theorem 3 gives a primitive prime of odd multiplicity at indices outside 1,2,3,6. His §1c gives Rotkiewicz's Jacobi laws when the second coefficient is 0 mod 4, or the first is even and the second is −1 mod 4. [impan.pl](<https://www.impan.pl/shop/en/publication/transaction/download/product/82794#page=3>)

**Conclusion under these assumptions**

For each shared p≥5, either some ℓ|J divides Φ&#95;p(a,b) to odd multiplicity with ord&#95;ℓ(a/b)=p, or 2|W implies p|W and odd W implies p∤W and 8|ab. In the latter alternative for p≡3 mod 4, take d=J if W is odd, or either odd term's squarefree part if W is even. Then d≡(d/p) modulo 8 for p≡7 mod 8 and modulo 4 for p≡3 mod 8, so (p/d)=1. For p≡7 mod 8 both odd squarefree parts are ±1 mod 8 in every placement. Independently, if the shared pair includes the even term E and v₂(E) is itself a common exponent on that pair, some ℓ|J with odd multiplicity has p|ℓ−1. Any violation of the listed necessary conditions, or this last full-index hypothesis, bounds both shared labels by (P(J)−1)/2.

**Argument**

Apply the Lucas formulas to (a^j−b^j)/(a−b) for an odd quadratic nonresidue j modulo p, retaining the correction in Φ&#95;p. Use the normalized quadratic element square and its sign at p to compare the dyadic completions, and extract the odd squarefree parts from the same terms. For the full-index condition apply Granville at n or 2n according to the signed placement.

**Why it mattered in the search**

Taking any eligible pair among all whole labels, or a shared 3 directly, gives two actual exponents at most max(3,⌊(P(D)−1)/2⌋) and hence finite heights for each fixed D on this union. The proof applies at every height without a bound on even-multiplicity primes.

**What this argument left unresolved**

In the surviving parity placements all listed coefficient residues may pass. A bound on two actual labels for every genuine equality there is open. An odd-multiplicity prime on the third term supplies an exponent bound for its fixed square class, without excluding finite heights or any disjoint-label equality.

**Sources cited in the record** · [S720](../sources/s676.md#s720)

[Read the note](../../proofs/SharedPrimeGauss.md#an-odd-multiplicity-prime-on-the-third-term) · [Lean (supporting steps)](../../lean/SharedPrimeGauss.lean) · [Computation (supporting steps)](../../scripts/verify_shared_prime_gauss.py) · [Source record (JSON)](../records/odd-multiplicity-divisor-at-a-shared-prime-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SharedPrimeGauss.md](../../proofs/SharedPrimeGauss.md) — Both signed orderings, the exceptional p, dyadic depths, signed quadratic factors, the full-index extension and the fixed-D finiteness implication. The third power gives the exact power on the linear factor and makes the even third term divisible by 8.
- **Reference** · [impan.pl](<https://www.impan.pl/shop/en/publication/transaction/download/product/82794#page=4>) — Granville, Acta Arith. 155 (2012), §1c. Equation (2) and its stated Rotkiewicz extension allow a square cofactor to be distinguished from p times a square.
- **Lean · support** · [SharedPrimeGauss.lean](../../lean/SharedPrimeGauss.lean) `Beal.SharedPrimeGauss.dyadic_unit_squares` — Exhaustive modulo-8 rational unit squares for the split and unramified quadratic integral algebras with basis relation t²=t+k. The published recurrence inputs and the global square descent are in the written proof.
- **Computation · support** · [verify_shared_prime_gauss.py](../../scripts/verify_shared_prime_gauss.py) — The corrected linear factor is a fifth power and the corrected rational cofactor is a dyadic square. The signed quadratic factor is 3 mod 8. The third term has dyadic depth five and residue 16 mod 25, excluding every original exponent greater than two.
  - p=7, s=5, b=3, a=3+32·7^9, the specialization of the written two-power family.

Recorded checks from the repository root

```sh
lean lean/SharedPrimeGauss.lean
python3 -B scripts/verify_shared_prime_gauss.py
```

</details>

**Uses**

- [Which ideal and element powers occur in the two signed Gauss factors of the corrected cofactor?](congruences.md#exact-gauss-factors-at-a-shared-prime-exponent)

**Extends**

- [Does the squarefree part bound two exponents when two terms share an odd prime exponent?](gaps.md#two-bounded-exponents-when-a-prime-label-is-shared)

**See also**

- [Can the squarefree part of the product bound two of the three exponents at every height?](support.md#two-exponents-from-the-squarefree-part-of-the-product)

<a name="whole-base-residues-from-both-shared-exponent-factors"></a>

### Which unit powers on the actual shared bases follow from the independent third power?

- **Setting** · Take any primitive positive equality in three nonunit powers. If two terms admit the odd prime label p≥5, write W^s=a^p−b^p&gt;0 with signed coprime roots and any actual reduced third exponent s. Set ε=1 if p|a−b and zero otherwise.
- **Additional condition** · Take h=s without any further restriction. One can take h=lcm(2,s) if each prime away from p on Φ&#95;p(a,b) has even valuation, in particular if p&gt;(P(sf(W^s))−1)/2.

**Conclusion under these assumptions**

On the full unit groups, p^(εp) is an hth power modulo |ab|. When ε=0, p is a gcd(h,p−1)th power modulo a−b. In both placements 2^(p−1)p^(εp) is an hth power modulo the odd part of |a+b|. In particular p|W and s≠p force p itself to be an sth power modulo |ab| at every height. Under the extra cofactor parity it must be an lcm(2,s)th power there.

**Argument**

For p^ε(a−b)=u^s and Φ&#95;p=p^ε v&#95;h^h, reduce at both coprime roots. The cofactor is (a−b)^(p−1) modulo |ab|, p b^(p−1) modulo a−b, and a^(p−1) modulo the odd part of |a+b|. Eliminate the units and use h|s(p−1). Bézout removes the outer p in the corrected case with s≠p.

**Why it mattered in the search**

Failure on an actual prime power of either shared base excludes that designation on an equality. The h=s result uses the actual global target power with unrestricted D and all root multiplicities. With h=lcm(2,s) a failure forces a large prime of odd multiplicity on the third term, hence a bound for two labels at fixed D.

**What this argument left unresolved**

Passing the two whole-modulus tests still leaves the global power of the corrected cofactor. The equality does not furnish a failing prime of a prescribed unit group by this calculation. A uniform two-label bound on all shared inputs remains open.

**Possible sources in related files** · [S120](../sources/s076.md#s120) [S172](../sources/s151.md#s172) [S539](../sources/s526.md#s539) [S603](../sources/s601.md#s603) [S720](../sources/s676.md#s720) [S725](../sources/s676.md#s725)

[Read the note](../../proofs/SharedPrimeGauss.md#residues-from-both-integer-factors) · [Computation (supporting steps)](../../scripts/verify_shared_prime_gauss.py) · [Source record (JSON)](../records/whole-base-residues-from-both-shared-exponent-factors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SharedPrimeGauss.md](../../proofs/SharedPrimeGauss.md#residues-from-both-integer-factors) — All signed placements on primitive integer roots, including unit test moduli, the p correction and prime powers whose residue characteristic divides s.
- **Computation · support** · [verify_shared_prime_gauss.py](../../scripts/verify_shared_prime_gauss.py) — Direct exponentiation supplies both fifth roots for the necessary residue tests. The corrected linear factor is a global fifth power. The two shared inputs are genuine seventh powers. The last term has dyadic depth five and cannot be a fifth power modulo 25.
  - a=1291315427, b=3, p=7, s=5. Both complete moduli |ab| and odd(|a+b|), and the stronger square test at 17.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_shared_prime_gauss.py
```

</details>

**Extends**

- [Does the squarefree part bound two exponents when two terms share an odd prime exponent?](gaps.md#two-bounded-exponents-when-a-prime-label-is-shared)

**See also**

- [Must one of the two Lehmer factors fail its power test modulo the odd right base?](lehmer.md#complementary-lehmer-power-residues-at-the-right-base)

<a name="squarefree-parts-of-the-two-summands-at-a-dyadic-target"></a>

### What follows when the square-free product of the dyadic summands has a complementary factorization?

- **Setting** · Take a primitive positive A^r+B^p=2^n with r,p,n≥3 and square-free parts F,G.
- **Additional condition** · Assume FG=uv for u,v&gt;1 with u+v=2^h.

**Conclusion under these assumptions**

The unordered pair F,G equals u,v. The index (n−2)/(h−2) is odd, greater than one, and divisible by uv. At each prime ℓ≥5 of u or v the indicated valuation in the corresponding term is 1+2v&#95;ℓ of the index.

**Argument**

Match the two square classes in the dyadic factorization and compute multiplicities in the induced index.

**Why it mattered in the search**

It restricts all relative sizes and produces infinitely many square-free pairs to which the obstruction applies.

**What this argument left unresolved**

The complementary factorization is an extra input. For a varying even right base the analogous index can be one.

**Possible sources in related files** · [S090](../sources/s076.md#s090) [S102](../sources/s076.md#s102) [S196](../sources/s151.md#s196) [S434](../sources/s376.md#s434) [S492](../sources/s451.md#s492)

[Catalogue entry](../../research/catalogue/part-09.md#squarefree-parts-of-the-two-summands-at-a-dyadic-target) · [Related note](../../proofs/UnmatchedDyadicPowers.md) · [Source record (JSON)](../records/squarefree-parts-of-the-two-summands-at-a-dyadic-target.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [UnmatchedDyadicPowers.md](../../proofs/UnmatchedDyadicPowers.md#kernels-whose-sum-is-a-power-of-two) — The unordered pair F,G equals u,v. The index (n−2)/(h−2) is odd, greater than one, and divisible by uv. At each prime ℓ≥5 of u or v the indicated valuation in the corresponding term is 1+2v&#95;ℓ of the index.

</details>

<a name="all-noncuspidal-field-parameters"></a>

### Does the bare power equation restrict the parameter over a field at coprime exponents?

- **Setting** · Take any field K, pairwise coprime positive exponents r,s,u, and t∈K distinct from 0 and 1.

**Conclusion under these assumptions**

There exist nonzero a,b,c∈K with a^r+b^s=c^u and −b^s/a^r=t.

**Argument**

Choose Bézout coefficients for the coprime labels and express the three nonzero terms in terms of t and 1−t.

**Attribution and scope**

Th0rgal’s earlier note treats the finite-field case. The local construction uses integer exponents to realize each parameter over an arbitrary field. See [the comparison](../METHODS.md#existing-results-and-independent-checks).

[Precedents and comparison](../METHODS.md#existing-results-and-independent-checks)

**Why it mattered in the search**

An auxiliary-field test using only the power equation discards no such parameter, even when all exponents divide the residue-group order.

**What this argument left unresolved**

Primitivity and the original positive integer bases require additional arithmetic information.

**Sources cited in the record** · [S357](../sources/s301.md#s357)

[Catalogue entry](../../research/catalogue/part-11.md#varying-the-right-exponent) · [Lean (claim)](../../lean/Beal.lean) · [Source record (JSON)](../records/all-noncuspidal-field-parameters.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Lean · claim** · [Beal.lean](../../lean/Beal.lean) `Beal.exists_solution_with_parameter` — The theorem constructs the three nonzero field elements for each admissible t.
- **Reference** · [github.com](<https://github.com/Th0rgal/beal-conjecture-lean/blob/main/Research/BEAL_FRONTIER_AUDIT_2026-07-24.md>) — Th0rgal’s frontier audit, section 6, covers finite fields. Compare the arbitrary field quantifier here.

Recorded checks from the repository root

```sh
lake env lean lean/Beal.lean
```

</details>
