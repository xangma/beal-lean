# Lattices, inverses and carries

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

The goal is to turn simultaneous divisibility conditions into a bound or a smaller candidate. Examples in relaxed lattices test which information would have to come from the original equality.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Can rational functions of the three bases give more universal descent maps than rational functions of the marked parameter for pairwise distinct labels?](#rational-descent-maps-using-the-three-bases) · proved
- [Does a bounded prime cover force bounded base orders or a repeated split with constrained carries?](#bounded-prime-covers-of-lattice-neighbors) · proved
- [Can the signs have disjoint persistent witnesses with large orders even if the missing third equality holds locally at both witnesses?](#persistent-split-witnesses-on-relaxed-grids) · proved
- [Must a least-height primitive equality have a smaller three-power split at some actual base power?](#forcing-a-smaller-euclidean-split) · open
- [Can exact primitive two-power sums avoid a smaller Euclidean split at every depth of both powers, even without unit parts?](#two-power-controls-for-euclidean-splits) · proved
- [What content, retained depths and power restrictions follow when three immediate predecessors repeat one primitive neighbor and the next output changes?](#common-incoming-carries-at-a-new-neighbor) · proved
- [Can the three inverse residues give a height estimate with no bound on the exponents?](#height-from-the-three-inverse-residues) · proved
- [How do the two off-support unit power requirements intersect at each forced carry factor with globally consistent output labels?](#joint-power-classes-at-a-shared-carry) · proved
- [Can every eligible label triple pass the shared-carry tests while the new row fails for all labels when only a height divisor is retained?](#shared-carry-filters-with-a-height-divisor) · proved
- [Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?](#forcing-a-three-power-lattice-neighbor) · open
- [When do the nearest fractions with three simultaneous strict base divisibilities exist and which normalized targets can they reach?](#nearest-fractions-with-three-base-divisibilities) · proved
- [Does an absolute number of primes witness all positive normalized neighbors of a least primitive three-power equality?](#minimum-prime-covers-of-lattice-neighbors) · open
- [Can the minimum finite prime cover grow without bound on relaxed two-power grids with independent labels?](#unbounded-minimum-covers-on-two-power-grids) · proved
- [How do carries constrain simultaneous failure across both signs and every reduced presentation of the three integer terms?](#carries-across-complementary-lattice-neighbors) · proved
- [Can all complementary rows fail across every strict depth when the third power only divides the height?](#two-power-grids-with-simultaneous-neighbor-failure) · proved
- [How often can one primitive neighbor recur on one sign and how many distinct outputs must the half-depth box contain?](#dispersion-of-normalized-lattice-neighbors) · proved
- [Which whole terms admit a shallow integral-root presentation, and can primitive powers passing any prescribed finite set of addition congruences avoid all such presentations?](#transfer-to-the-shallow-integral-root-congruence) · proved
- [How many of the six inverse shifts can one prime divide?](#prime-sharing-among-six-shifts) · proved
- [Can all six shifts acquire separate odd-order primes at arbitrary fixed support depth and real accuracy?](#six-shifts-at-arbitrary-local-depth) · proved
- [Can an additive derivative with nonzero Wronskian reach a smaller positive integral endpoint by a direct tangent step?](#positive-integer-endpoints-in-the-affine-tangent-plane) · proved
- [For distinct labels does the primitive input bound the tangent ceiling by the spread cutoff?](#distinct-label-tangent-ceiling) · open
- [What do repeated labels force on the tangent ceiling, and how deep can the constant be on simultaneous local solutions with distinct labels?](#prime-depths-of-the-tangent-constant) · proved
- [What restrictions do the signed tangent index and the paired minimum valuations impose on a possible normalization drop?](#common-factors-on-an-integer-tangent-line) · proved
- [Do tangency and addition alone rule out a height drop after dividing by the whole-term gcd?](#normalization-after-a-transverse-tangent-step) · open
- [Can three independent value and tangent-derivative rows beat their determinant spacing under simultaneous value and partial derivative congruences?](#three-auxiliary-rows-on-the-tangent-plane) · proved
- [What is the least relative spread of a transverse integral tangent, and can neighbouring integers of an Euler multiple attain transverse tangency?](#exact-spread-of-integer-tangents) · proved

## Statements and arguments

<a name="rational-descent-maps-using-the-three-bases"></a>

### Can rational functions of the three bases give more universal descent maps than rational functions of the marked parameter for pairwise distinct labels?

- **Setting** · On the affine surface A^r+B^s=C^u over Q let r,s,u independently be 4 or an odd prime. Put t=A^r/C^u. For specialization take a primitive positive equality, in particular a hypothetical least-height counterexample.
- **Additional condition** · For the six-map conclusion assume pairwise distinct source labels. For each nonconstant rational F fix three reduced target labels. On every affine prime divisor including coordinate components require orders over 0,1,∞ divisible by the corresponding label. No homogeneity is assumed. A solution at one point does not supply this divisor condition.

**Conclusion under these assumptions**

For any source labels the divisor condition forces scaling invariance. For pairwise distinct labels the invariant field is Q(t) and the maps are exactly the six marked permutations with target labels permuted accordingly. Specialization at a primitive positive input preserves height after primitive normalization. For two equal labels n,n,h the invariant field is Q(P/Q) for the two equal-label bases P,Q, of degree n over Q(t), with n marked points of multiplier h. For all labels equal the quotient is the projective Fermat curve.

**Argument**

Split the nonzero-coordinate locus by a monomial of weight one. A nonconstant map on the generic orbit needs at least three deficient points by Riemann–Hurwitz, but only the two endpoints are unrestricted. Compute invariant Laurent coordinates, restore orders on the coordinate divisors, and count again. Check the reduced integer pair and all signs at specialization.

**Why it mattered in the search**

For pairwise distinct labels even access to the actual bases gives no strict least-height descent by rational formulas satisfying this universal test. This does not rule out arithmetic descent at a special solution.

**What this argument left unresolved**

For two equal labels this test leaves maps outside Q(t) unclassified. All-equal labels have no positive primitive input by Fermat's Last Theorem. For arbitrary signatures, special-value identities, further covers and operations lacking the divisor hypothesis require separate arguments. No Beal equality is excluded here.

**Sources cited in the record** · [S661](../sources/s601.md#s661)

[Read the note](../../proofs/BaseRatioDescent.md#statement) · [Lean (supporting steps)](../../lean/BaseRatioDescent.lean) · [Source record (JSON)](../records/rational-descent-maps-using-the-three-bases.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BaseRatioDescent.md](../../proofs/BaseRatioDescent.md) — Generic orbit and both endpoints, invariant fields and inherited orders, distinct-label classification in both directions, and primitive specialization. No classification of all maps in the larger repeated-label fields.
- **Lean · support** · [BaseRatioDescent.lean](../../lean/BaseRatioDescent.lean) `Beal.BaseRatioDescent.distinct_det` — Determinant one for the distinct-label rows given a weight-one row.
- **Lean · support** · [BaseRatioDescent.lean](../../lean/BaseRatioDescent.lean) `Beal.BaseRatioDescent.repeated_det` — Determinant minus one for the two-equal-label rows given a weight-one row.
- **Lean · support** · [BaseRatioDescent.lean](../../lean/BaseRatioDescent.lean) `Beal.BaseRatioDescent.primitive_generators` — Coprimality of the two transformed integer pairs from coprimality of the input.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.least_height_three_marks` — At least three points from total deficit at least two and positive masses. The geometric input is written.
- **Lean · support** · [ThreePowers.lean](../../lean/ThreePowers.lean) `Beal.least_height_permutations` — Maximum absolute height identity for the two generators.
- **Reference** · [stacks.math.columbia.edu](<https://stacks.math.columbia.edu/tag/0C1B>) — Riemann–Hurwitz for the two projective-line counts in characteristic zero.

Recorded checks from the repository root

```sh
lake env lean lean/BaseRatioDescent.lean
{ printf 'import Mathlib.Tactic\nnamespace Beal\n'; sed -n '/^theorem least_height_three_marks /,/^$/p; /^theorem least_height_permutations /,/^$/p' lean/ThreePowers.lean; printf '#print axioms least_height_three_marks\n#print axioms least_height_permutations\nend Beal\n'; } | lake env lean --stdin
```

</details>

**Extends**

- [Can a rational change of parameter descend using only the three prescribed multiplicities?](strategy.md#when-changing-the-isolated-term-can-lower-height)

**See also**

- [Can a polynomial identity on the surface of the input root give a second primitive multiplier pair?](strategy.md#primitive-multiplier-substitutions)

<a name="bounded-prime-covers-of-lattice-neighbors"></a>

### Does a bounded prime cover force bounded base orders or a repeated split with constrained carries?

- **Setting** · Any primitive positive X=A^r,Y=B^s,H=C^u=X+Y with nonunit bases and independent reduced labels 4 or odd primes. Fix a presentation and the full strict depth grid.
- **Additional condition** · A set of at most t primes, t≥1, witnesses depth one or two in some normalized entry of each positive row. Witnesses may vary by sign and node. Require minimum label at least 2(n+2) for n=6t+27t(t−1)+1. Smaller boxes have separate bounds.

**Conclusion under these assumptions**

Either some covering prime outside XYH has all three base orders at most n−1 or a fixed ordered split of witnesses returns along all three axes from one node within n−1 steps, with the stated carry divisibilities. For t=2 this gives 66 at minimum label 138.

**Argument**

Count overlaps along lines after excluding seed overlap by retained depth. Color the remaining nodes by split prime and outside position on each sign. Count last occurrences on each axis and apply the complementary carry equations.

**Why it mattered in the search**

Constrains the remaining split. General simultaneous failure need not come from a bounded set of witnesses.

**What this argument left unresolved**

No proof excludes all persistent splits for genuine inputs or forces bounded order unconditionally for t≥2.

**Possible sources in related files** · [S015](../sources/s001.md#s015)

[Read the note](../../proofs/BoundedCovers.md#a-bounded-order-or-split-alternative) · [Lean (supporting steps)](../../lean/BoundedCovers.lean) · [Source record (JSON)](../records/bounded-prime-covers-of-lattice-neighbors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BoundedCovers.md](../../proofs/BoundedCovers.md) — All t, uniform and refined box bounds, seed primes, normalized depths, unequal returns, zero carries and consequences of large covering primes.
- **Lean · support** · [BoundedCovers.lean](../../lean/BoundedCovers.lean) `Beal.BoundedCovers.returns` — Three forward same-color returns from one point of a finite cube after at most b n² deletions when n exceeds b plus three times the number of colors.

Recorded checks from the repository root

```sh
(cat lean/BoundedCovers.lean; echo '#print axioms Beal.BoundedCovers.returns') | lake env lean --stdin
```

</details>

**Uses**

- [When do the nearest fractions with three simultaneous strict base divisibilities exist and which normalized targets can they reach?](lattices.md#nearest-fractions-with-three-base-divisibilities)

**Extends**

- [How do carries constrain simultaneous failure across both signs and every reduced presentation of the three integer terms?](lattices.md#carries-across-complementary-lattice-neighbors)

**See also**

- [Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?](lattices.md#forcing-a-three-power-lattice-neighbor)

<a name="persistent-split-witnesses-on-relaxed-grids"></a>

### Can the signs have disjoint persistent witnesses with large orders even if the missing third equality holds locally at both witnesses?

- **Setting** · For every ordered reduced label triple, order bound K and precision N≥2, test exact primitive X=A^r,Y=B^s,H=X+Y with prime bases A,B,C and strict depth grid.
- **Additional condition** · Replace H=C^u by C^u dividing H and equality modulo (pq)^N for the two covering primes p,q off the seed. Require H≡2 modulo 4 to mark the missing power.

**Conclusion under these assumptions**

Arbitrarily large such controls exist with all three base orders above K at both primes. All normalized entries are nonunits. The first upper and lower entries have respective depths one at p and q with no opposite witnessing by either prime. Both carries are positive on every strict axis increase.

**Argument**

Choose local power data avoiding the two-position determinants. Use complete polynomial exponential sums to prescribe simultaneous residues of the first coordinate and CRT with primes in progressions to complete the input.

**Why it mattered in the search**

The carry and partial divisibility hypotheses even with prescribed finite precision at both witnesses allow a persistent split.

**What this argument left unresolved**

The relaxed examples do not settle the cover problem for three integer powers. The height in each fails to be any nontrivial power.

**Possible sources in related files** · [S015](../sources/s001.md#s015)

[Read the note](../../proofs/BoundedCovers.md#persistent-split-with-a-missing-whole-power) · [Computation (supporting steps)](../../scripts/verify_bounded_covers.py) · [Source record (JSON)](../records/persistent-split-witnesses-on-relaxed-grids.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [BoundedCovers.md](../../proofs/BoundedCovers.md) — Uniform construction including repeated labels, 3 and 4, and proof of the polynomial distribution statement.
- **Computation · support** · [verify_bounded_covers.py](../../scripts/verify_bounded_covers.py) — 82 nodes and 149 adjacent edges. Both witnesses have all orders above seven, third equality modulo (pq)^3, strict split at every node after normalization and both carries positive on every checked edge.
  - Five finite CRT variants (3,3,3),(4,3,3),(3,3,4),(5,3,5),(4,4,3) at primes and residues in the script. Uses verify&#95;neighbor&#95;carries.py. Bases may be composite and only the displayed presentations are tested.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_bounded_covers.py
```

</details>

**Extends**

- [Can all complementary rows fail across every strict depth when the third power only divides the height?](lattices.md#two-power-grids-with-simultaneous-neighbor-failure)

**See also**

- [Does a bounded prime cover force bounded base orders or a repeated split with constrained carries?](lattices.md#bounded-prime-covers-of-lattice-neighbors)
- [Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?](lattices.md#forcing-a-three-power-lattice-neighbor)

<a name="forcing-a-smaller-euclidean-split"></a>

### Must a least-height primitive equality have a smaller three-power split at some actual base power?

- **Setting** · Take a hypothetical least-height primitive positive counterexample X+Y=H in nonunit powers over all signatures. Each exponent independently reduces to 4 or an odd prime. Addition gives pairwise coprimality and the residue relations.
- **Setting** · Allow any reduced presentation T=B^e of each term and every D=B^j below H for 1≤j≤e. Let W be the opposite summand on a summand, or either summand on H. Set R=W mod D in 1,…,D−1.

**Unproved target**

Some such D has D, R and D−R all nonunit powers with exponents at least three, independently chosen.

**Route considered**

Use the gcd of all prime multiplicities to detect hidden powers and enumerate the allowed depths. Write both parts as positive errors to consecutive multiples of D. Compare both representatives at every term, the automatic smaller summand when D exceeds it, the whole-summand gap and neighbouring levels. Test the weaker inference with one missing global power.

[Precedents and comparison](../METHODS.md#euclidean-remainders-and-neighboring-fractions)

**Why it mattered in the search**

A successful split is primitive with strictly smaller height. Forcing it on every putative least counterexample would prove Beal.

**What this argument left unresolved**

No proof uses the third whole power to force simultaneous nonunit powers for both neighbouring errors at the same eligible modulus. Neither the floor identities nor the two-power controls settle the claim.

[Read the note](../../proofs/EuclideanSplits.md#exact-test) · [Source record (JSON)](../records/forcing-a-smaller-euclidean-split.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [EuclideanSplits.md](../../proofs/EuclideanSplits.md#exact-test) — Exact depth and multiplicity criterion, orientation, primitivity, unit and tautological cases. Minimality forbids any success but does not supply the desired contradiction.
- **Written argument · support** · [EuclideanSplits.md](../../proofs/EuclideanSplits.md#scope) — Limits of the two-power controls. They satisfy exact addition but lose one required power.

</details>

**See also**

- [Can rational functions of the three bases give more universal descent maps than rational functions of the marked parameter for pairwise distinct labels?](lattices.md#rational-descent-maps-using-the-three-bases)
- [Can divisibility by the three whole bases bound one exponent at fixed squarefree part?](support.md#one-exponent-from-divisibility-by-the-three-bases)
- [Can all three whole-base order tests fail on an exact primitive sum with the requested powers at the tested places?](support.md#three-whole-base-order-obstructions-at-fixed-squarefree-part)

<a name="two-power-controls-for-euclidean-splits"></a>

### Can exact primitive two-power sums avoid a smaller Euclidean split at every depth of both powers, even without unit parts?

- **Setting** · For arbitrary integers p,q≥3 construct primitive positive X+Y=H with X&lt;Y. Relax the three-power premise by requiring one term to have maximal exponent one. No least-height assumption.
- **Setting** · For each retained term T=b^m at its exact maximal exponent m test every b^j, 1≤j≤m, below H. This includes the depths from all reduced relabellings. Use the opposite summand residue for a summand and either summand residue for H.

**Conclusion under these assumptions**

There are arbitrarily large exact controls with maximal exponent triples (p,q,1), (p,1,q) and (1,pq,q) on X,Y,H respectively. Every tested split has two parts exceeding one and at least one part of maximal exponent one. For the first two triples the other part is always a power of exponent at least three.

**Argument**

For separated powers prescribe a small power residue on the first tower and a fixed valuation-one obstruction on each tower. For a missing smaller summand take H=(t^p+c)^q and Y=t^(pq). Truncate both binomial expansions, choose fresh primes giving simple roots of each nonconstant truncation and lift to valuation one. Combine with CRT, preserving coprimality and the exact maximal exponents.

[Precedents and comparison](../METHODS.md#euclidean-remainders-and-neighboring-fractions)

**Why it mattered in the search**

Even simultaneous Euclidean identities at the moving base powers, exact addition and two global powers cannot force this descent. In two placements even a guaranteed power on one side everywhere is insufficient.

**What this argument left unresolved**

Each control has an explicit prime of valuation one on the missing term. None refutes the three-power implication or tests minimality of a counterexample.

[Read the note](../../proofs/EuclideanSplits.md#exact-controls-with-a-missing-height-or-larger-summand) · [Computation (supporting steps)](../../scripts/verify_euclidean_splits.py) · [Source record (JSON)](../records/two-power-controls-for-euclidean-splits.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [EuclideanSplits.md](../../proofs/EuclideanSplits.md) — Uniform constructions for the three stated triples and every depth below H on the two retained powers. The missing smaller summand construction allows the specified shared exponent.
- **Computation · support** · [verify_euclidean_splits.py](../../scripts/verify_euclidean_splits.py) — 147 primitive sums. Verified order, exact exponent witnesses, residue identities, nonunit parts and valuation-one obstructions on 1127 separated and 2009 close-power splits. Checked the guaranteed power part for the separated controls.
  - All 49 ordered pairs 3≤p,q≤9, one instance for each of the three placements per pair. Every depth from one through the maximal exponent on each powered term, omitting H itself.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_euclidean_splits.py
```

</details>

**See also**

- [Must a least-height primitive equality have a smaller three-power split at some actual base power?](lattices.md#forcing-a-smaller-euclidean-split)
- [Can all three whole-base order tests fail on an exact primitive sum with the requested powers at the tested places?](support.md#three-whole-base-order-obstructions-at-fixed-squarefree-part)

<a name="common-incoming-carries-at-a-new-neighbor"></a>

### What content, retained depths and power restrictions follow when three immediate predecessors repeat one primitive neighbor and the next output changes?

- **Setting** · Hypothetical least-height primitive positive X=A^r,Y=B^s,H=C^u=X+Y with nonunit bases and independent reduced labels 4 or odd primes. The proof needs no minimality. Choose either sign and a product of increasing depth subchains in the half-depth box.
- **Additional condition** · All three immediate predecessors have the same primitive output, while the current node has a different one. This holds at the crossings constructed for marked outputs of large log span in the dispersion proof.

**Conclusion under these assumptions**

All three carries are q=floor(d h0/H) between one and the smallest last multiplier minus one. For initial content g0 the new content is gcd(d g0,q) times the specified extra divisor of the old primitive determinant supported at ties. Every position retains a nonunit divisor. Proposed independent labels require the joint carry cost and unit power classes on the other supports. Exact retained depths and remaining cofactor powers decide success.

**Argument**

Scale the three predecessor rows from their common least subgrid occurrence. Remove the common scalar of the two primitive rows in the carry formula, take determinants, and compare valuations and modular power classes. Separate the two branches of the dispersion count.

[Precedents and comparison](../METHODS.md#euclidean-remainders-and-neighboring-fractions)

**Why it mattered in the search**

Excludes unit failures on these crossings and restricts which smaller primitive power sums they could yield. No smaller equality is forced.

**What this argument left unresolved**

The small-span count does not guarantee these transitions. No proof forces simultaneous cofactor powers on one crossing or contradicts the genuine input equality.

[Read the note](../../proofs/IncomingCarries.md) · [Computation (supporting steps)](../../scripts/verify_incoming_carries.py) · [Source record (JSON)](../records/common-incoming-carries-at-a-new-neighbor.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [IncomingCarries.md](../../proofs/IncomingCarries.md) — Uniform conditional identities, exact tie test, bounds, label filters, simultaneous criterion, and the precise applicability to the dispersion construction.
- **Computation · support** · [verify_incoming_carries.py](../../scripts/verify_incoming_carries.py) — 8783 seed cases, 215 transitions, 50 with extra content. Of 33 transitions with cube retained divisors, 27 fail the cube unit test. No genuine three-power inputs claimed.
  - Relaxed controls using verify&#95;neighbor&#95;carries.py. Four pairs of start divisors and strides listed in main. For end divisors a,b,c take X=a²t and Y=b²((-X/b² mod c²)+zc²), 1≤t≤100, 0≤z&lt;100, gcd(X,Y)=1, both signs. Only squared divisors of the terms are imposed.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_incoming_carries.py
```

</details>

**Uses**

- [How do carries constrain simultaneous failure across both signs and every reduced presentation of the three integer terms?](lattices.md#carries-across-complementary-lattice-neighbors)
- [When do the nearest fractions with three simultaneous strict base divisibilities exist and which normalized targets can they reach?](lattices.md#nearest-fractions-with-three-base-divisibilities)

**Extends**

- [How often can one primitive neighbor recur on one sign and how many distinct outputs must the half-depth box contain?](lattices.md#dispersion-of-normalized-lattice-neighbors)

**See also**

- [Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?](lattices.md#forcing-a-three-power-lattice-neighbor)

<a name="height-from-the-three-inverse-residues"></a>

### Can the three inverse residues give a height estimate with no bound on the exponents?

- **Setting** · Take pairwise coprime positive nonunit powers X+Y=H with all labels at least three. For each term N and either other term T=xᵏ take any integer representative v of the inverse of T modulo rad N. The six choices use the three residues with the signs in the table.
- **Setting** · Let K be the product of primes occurring in |v| to orders indivisible by k. Take D to be the squarefree part of |vT−1| modulo squares and L=2KD.
- **Additional condition** · For an input-independent height bound on a subfamily, require L bounded for at least one choice. Equivalently require a fixed finite set outside which k divides all orders in |v| and 2 divides all orders in |vT−1|.
- **Input** · Use Bérczes et al., Theorems 2.1(ii) and 2.2 for simple-root polynomials with an S-unit multiplier. [arxiv.org](<https://arxiv.org/pdf/2310.09704#page=4>)
- **Input** · A bounded companion label and bounded radical of the chosen term give an effective height bound in any placement. [PerfectPowerGap.md](../../proofs/PerfectPowerGap.md#a-height-cutoff-from-any-one-base)

**Conclusion under these assumptions**

With B(L)=L·3^(2L^(L^4513)), one has T≤B(L)+1 and rad N≤B(L) for every choice. Hence H is effectively bounded in L alone, with H≤2(B(L)+1) when 2T≥H. At full precision the three centered representatives come from one Bézout identity. For fixed k and N=wᵐ the full-lift version also bounds H using only k and the primes left after stripping kth and mth powers from the paired coefficients.

**Argument**

Pass to the consecutive integers |v|T and |vT−1|. Split off the square part, choose the exponent of the first integer depending on whether it has a prime outside S, and apply the quadratic height estimate. For small T use its bounded label and the supported companion in a second signed polynomial.

**Why it mattered in the search**

With all labels free, any unbounded sequence would have a prime outside every fixed list in the stated exceptional positions for each choice. This isolates what a small derivative cost still leaves uncontrolled.

**What this argument left unresolved**

Neither the size of the centered residues alone nor the power equation currently controls the extra squarefree factor. The analytic estimates, their specialization and the fixed-label application are written proofs.

**Sources cited in the record** · [S206](../sources/s151.md#s206)

[Read the note](../../proofs/InverseHeight.md) · [Lean (supporting steps)](../../lean/InverseHeight.lean) · [Source record (JSON)](../records/height-from-the-three-inverse-residues.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [InverseHeight.md](../../proofs/InverseHeight.md) — Six orientations, explicit dependence on the moving support, unit case, signed height transfer, centered lifts and the fixed-label variant.
- **Lean · support** · [InverseHeight.lean](../../lean/InverseHeight.lean) `Beal.InverseHeight.orientations` — Signs and congruences of all six choices.
- **Lean · support** · [InverseHeight.lean](../../lean/InverseHeight.lean) `Beal.InverseHeight.fromRight` — Construction of simultaneous lifts from one full inverse.
- **Lean · support** · [InverseHeight.lean](../../lean/InverseHeight.lean) `Beal.InverseHeight.centered` — Strict centering of the other two representatives given the right centering inequality.
- **Lean · support** · [InverseHeight.lean](../../lean/InverseHeight.lean) `Beal.InverseHeight.absorb` — Multiplying by a kth power preserves the outside valuation condition.
- **Lean · support** · [InverseHeight.lean](../../lean/InverseHeight.lean) `Beal.InverseHeight.splitSquare` — Extraction of a square with remaining divisor supported on the specified finite set.
- **Lean · support** · [InverseHeight.lean](../../lean/InverseHeight.lean) `Beal.InverseHeight.neighbors` — The neighbouring integers and their divisibility.
- **Lean · support** · [InverseHeight.lean](../../lean/InverseHeight.lean) `Beal.InverseHeight.chooseExponent` — Replacement by exponent three in the supported case.
- **Lean · support** · [InverseHeight.lean](../../lean/InverseHeight.lean) `Beal.InverseHeight.budget` — Numerical compression of the height estimate.
- **Lean · support** · [InverseHeight.lean](../../lean/InverseHeight.lean) `Beal.InverseHeight.quadratic` — Specialized height bound from the two stated analytic estimates and a support size inequality.
- **Lean · support** · [InverseHeight.lean](../../lean/InverseHeight.lean) `Beal.InverseHeight.height` — Transfer of the quadratic estimate to the original term and inverse modulus.
- **Lean · support** · [InverseHeight.lean](../../lean/InverseHeight.lean) `Beal.InverseHeight.escape` — Contrapositive giving a prime witness outside any proposed finite support for a large side.
- **Lean · support** · [InverseHeight.lean](../../lean/InverseHeight.lean) `Beal.InverseHeight.allSides` — Height transfer with the earlier signed bound as a hypothesis.

Recorded checks from the repository root

```sh
lake build InverseHeight
```

</details>

**Uses**

- [Does bounding the median label give an effective height cutoff from the prime divisors of any one base?](gaps.md#height-from-any-base-with-bounded-median)

**Extends**

- [What controls the cost of prescribing one unit transverse derivative?](polynomials.md#three-inverses-for-a-unit-transverse-derivative)

<a name="joint-power-classes-at-a-shared-carry"></a>

### How do the two off-support unit power requirements intersect at each forced carry factor with globally consistent output labels?

- **Setting** · Primitive positive X=A^r,Y=B^s,H=C^u=X+Y in nonunit integer roots, independent reduced labels 4 or odd primes, either sign on a half-depth product subgrid.
- **Additional condition** · All three immediate predecessors have the same primitive output, and the current output differs. Use the actual shared carry and content.

**Conclusion under these assumptions**

The actual classes at each prime power are equal on a summand support and opposite on the height support. Their permitted intersection is the stated signed lcm power subgroup or empty. Two fourth-power summands require 4 not dividing M3 and all its odd prime divisors 1 modulo 8. The global surviving label triples form the product of the three consistently filtered lists. Exact retained depths already imply the joint carry cost.

**Argument**

Reduce by addition, classify both signs in each unit group, then intersect the tests for a single label in each position over the other two supports.

**Why it mattered in the search**

Tests whether the joint conditions exclude one prospective smaller primitive sum. A failed crossing would not exclude the seed.

**What this argument left unresolved**

The small-span count need not supply crossings. No actual whole-height forcing or contradiction follows. Simultaneous integer cofactor powers remain open.

**Possible sources in related files** · [S015](../sources/s001.md#s015)

[Read the note](../../proofs/JointCarryClasses.md) · [Computation (supporting steps)](../../scripts/verify_joint_classes.py) · [Source record (JSON)](../records/joint-power-classes-at-a-shared-carry.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [JointCarryClasses.md](../../proofs/JointCarryClasses.md) — All genuine crossings including tied losses, repeated labels, hidden powers, 2-primary groups and primes dividing the output exponent.
- **Computation · support** · [verify_joint_classes.py](../../scripts/verify_joint_classes.py) — 1766664 local comparisons with direct enumeration.
  - All prime powers through 512, all units, both signs and both labels independently in 3,4,5,7,11,13.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_joint_classes.py
```

</details>

**Extends**

- [What content, retained depths and power restrictions follow when three immediate predecessors repeat one primitive neighbor and the next output changes?](lattices.md#common-incoming-carries-at-a-new-neighbor)

**See also**

- [How often can one primitive neighbor recur on one sign and how many distinct outputs must the half-depth box contain?](lattices.md#dispersion-of-normalized-lattice-neighbors)
- [Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?](lattices.md#forcing-a-three-power-lattice-neighbor)

<a name="shared-carry-filters-with-a-height-divisor"></a>

### Can every eligible label triple pass the shared-carry tests while the new row fails for all labels when only a height divisor is retained?

- **Setting** · Relax only the third power to 2^u dividing H=3^r+5^s. Choose odd k,m at least 3 and any l at least 3. Take primes r at least 2k with r−k+1 at least 12 and u at least 2m with u congruent to −r modulo 4. Use two levels ending at depths (k,l,m) with unit strides.

**Conclusion under these assumptions**

For every such choice infinitely many primes s at least 2l give an actual crossing with M=30, H congruent to 2^u modulo M, and all eligible reduced labels passing all carry, retained and unit filters. A depth-one cofactor prime defeats every labelling. The height has depth one at 23.

**Argument**

Prescribe a raw first entry by CRT. Choose the second exponent by unit orders, CRT and Dirichlet to fix content, height divisibility and the genuine carry. Force a shallow prime on the first new cofactor.

**Why it mattered in the search**

Shows that these simultaneous filters alone with two whole powers and a designated height divisor cannot exclude local passage or force cofactor powers.

**What this argument left unresolved**

The small-span count need not supply crossings. No actual whole-height forcing or contradiction follows. Simultaneous integer cofactor powers remain open.

**Possible sources in related files** · [S015](../sources/s001.md#s015)

[Read the note](../../proofs/JointCarryClasses.md) · [Computation (supporting steps)](../../scripts/verify_joint_classes.py) · [Source record (JSON)](../records/shared-carry-filters-with-a-height-divisor.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [JointCarryClasses.md](../../proofs/JointCarryClasses.md) — Infinite relaxed family with two genuine powers and all three designated labels unbounded under the specified progressions. Separate weaker tie control.
- **Computation · support** · [verify_joint_classes.py](../../scripts/verify_joint_classes.py) — Actual predecessor and carry checks. Both (3,4,3),(5,4,3) pass for the two-power case. The squared-divisor control passes (3,3,3) with E=2. Each first cofactor fails.
  - The two finite certificates in JointCarryClasses.md at (r,s,u)=(37,130447,7) and (X,Y)=(800243712,172342490663), using verify&#95;incoming&#95;carries.py and verify&#95;neighbor&#95;carries.py.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_joint_classes.py
```

</details>

**Uses**

- [What content, retained depths and power restrictions follow when three immediate predecessors repeat one primitive neighbor and the next output changes?](lattices.md#common-incoming-carries-at-a-new-neighbor)
- [How do the two off-support unit power requirements intersect at each forced carry factor with globally consistent output labels?](lattices.md#joint-power-classes-at-a-shared-carry)

**See also**

- [How often can one primitive neighbor recur on one sign and how many distinct outputs must the half-depth box contain?](lattices.md#dispersion-of-normalized-lattice-neighbors)
- [Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?](lattices.md#forcing-a-three-power-lattice-neighbor)

<a name="forcing-a-three-power-lattice-neighbor"></a>

### Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?

- **Setting** · Take a hypothetical least-height primitive positive X=A^r, Y=B^s, H=C^u=X+Y over all nonunit powers with independent reduced labels 4 or odd primes. The arithmetic criteria work at every such input without minimality.
- **Additional condition** · At each 1≤i&lt;r, 1≤j&lt;s, 1≤k&lt;u restrict to A^i dividing x, B^j dividing y, C^k dividing x+y, x,y positive and x+y&lt;H. Test nearest fractions on each side after dividing by gcd(x,y).

**Unproved target**

For some reduced presentation, some three strict depths and some positive determinant-one row, all three normalized terms have gcd of positive prime multiplicities at least three, rejecting units.

**Route considered**

Test common exponents within each retained divisor and its cofactor, or test the determinant and minimum lift for a proposed smaller primitive three-power target.

[Precedents and comparison](../METHODS.md#euclidean-remainders-and-neighboring-fractions)

**Why it mattered in the search**

Forcing this on every hypothetical least-height input would prove Beal by strict descent over all signatures.

**What this argument left unresolved**

No simultaneous power argument eliminates failure of the three multiplicity conditions at every eligible row. Positivity and the determinant do not supply that proof.

[Read the note](../../proofs/LatticeNeighbors.md#exact-descent-criterion-and-inverse-test) · [Source record (JSON)](../records/forcing-a-three-power-lattice-neighbor.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [LatticeNeighbors.md](../../proofs/LatticeNeighbors.md) — Exact criteria and a class of restrictions on squarefree bases. These do not force success.

</details>

**Uses**

- [When do the nearest fractions with three simultaneous strict base divisibilities exist and which normalized targets can they reach?](lattices.md#nearest-fractions-with-three-base-divisibilities)

**See also**

- [Must a least-height primitive equality have a smaller three-power split at some actual base power?](lattices.md#forcing-a-smaller-euclidean-split)

<a name="nearest-fractions-with-three-base-divisibilities"></a>

### When do the nearest fractions with three simultaneous strict base divisibilities exist and which normalized targets can they reach?

- **Setting** · Take a hypothetical least-height primitive positive X=A^r, Y=B^s, H=C^u=X+Y over all nonunit powers with independent reduced labels 4 or odd primes. The arithmetic criteria work at every such input without minimality.
- **Additional condition** · At each 1≤i&lt;r, 1≤j&lt;s, 1≤k&lt;u restrict to A^i dividing x, B^j dividing y, C^k dividing x+y, x,y positive and x+y&lt;H. Test nearest fractions on each side after dividing by gcd(x,y).

**Conclusion under these assumptions**

The signed determinant-one rows are complementary and give exactly the nearest fractions wherever positive. Both are positive precisely when c is not a positive combination of P and Q. The diagonal gcds determine every retained factor. Equality of the reduced determinant with their product and the minimal lift condition characterize reachability of any specified primitive target. The multiplicity test decides power preservation.

**Argument**

Use the residual modular inverse for the height, compare integer shifts on each side and solve the two-positive condition by residues. Factor the content through all three minors, split the normalized terms into coprime factors and invert the lift.

[Precedents and comparison](../METHODS.md#euclidean-remainders-and-neighboring-fractions)

**Why it mattered in the search**

Guarantees both neighbors at root depth and excludes excess determinant factors at every depth. Separates arithmetic requirements for a smaller three-power sum from mere existence of lattice points.

**What this argument left unresolved**

The original three-power equality has not been shown to force the compatible multiplicities at any depth. The finite tests check lattice arithmetic only.

[Read the note](../../proofs/LatticeNeighbors.md#the-two-candidates) · [Lean (supporting steps)](../../lean/LatticeNeighbors.lean) · [Computation (supporting steps)](../../scripts/verify_lattice_neighbors.py) · [Source record (JSON)](../records/nearest-fractions-with-three-base-divisibilities.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [LatticeNeighbors.md](../../proofs/LatticeNeighbors.md) — All placements, repeated labels and hidden powers, failed positivity, nearest multiples, normalized cofactors, squarefree consequences and forward and inverse tests.
- **Lean · support** · [LatticeNeighbors.lean](../../lean/LatticeNeighbors.lean) `Beal.LatticeNeighbors.minors` — Three cleared identities from the signed determinant and addition.
- **Lean · support** · [LatticeNeighbors.lean](../../lean/LatticeNeighbors.lean) `Beal.LatticeNeighbors.nearest` — Height inequality and equality case given the lattice shift.
- **Lean · support** · [LatticeNeighbors.lean](../../lean/LatticeNeighbors.lean) `Beal.LatticeNeighbors.no_positive_sum` — Obstruction to a positive representation using the residue shift.
- **Computation · support** · [verify_lattice_neighbors.py](../../scripts/verify_lattice_neighbors.py) — 52 seeds, 912 depth triples, 479536 positive lattice points. Both, one or neither side positive in 844, 62 and 6 tests. Of 1750 positive determinant-one rows, 1184 have nontrivial content. Checks the inverse test against all enumerated lattice points.
  - All ordered coprime sums X+Y=H≤2000 of three powerful integers greater than one, with all nonunit divisors leaving full prime support in the residuals. Allow exponents below three. Uses verify&#95;cubic&#95;jacobi.py for factorization.

Recorded checks from the repository root

```sh
(cat lean/LatticeNeighbors.lean; printf '#print axioms Beal.LatticeNeighbors.%s\n' minors nearest no_positive_sum) | lake env lean --stdin
python3 -B scripts/verify_lattice_neighbors.py
```

</details>

**Extends**

- [Must a least-height primitive equality have a smaller three-power split at some actual base power?](lattices.md#forcing-a-smaller-euclidean-split)

**See also**

- [Can the combined order and exponent inequalities alone bound height when the third size is formal and its power relation is imposed in the oriented quotient?](cubic-residues.md#unbounded-orders-with-a-formal-third-base)
- [Which signed Laurent monomials in the three roots sum identically to one?](traces.md#six-laurent-identities-on-the-three-power-surface)
- [What precision and size would a second fraction need in the simultaneous diagonal binomial determinant test?](binomial.md#determinant-cost-of-the-simultaneous-binomial-approximations)

<a name="minimum-prime-covers-of-lattice-neighbors"></a>

### Does an absolute number of primes witness all positive normalized neighbors of a least primitive three-power equality?

- **Setting** · Primitive positive X=A^r,Y=B^s,H=X+Y, nonunit bases, independent labels 4 or odd primes, all distinct positive primitive neighbors over both signs and all strict depths in every reduced presentation of X,Y,C^u. A prime hits a row at depth one or two on any entry. H=C^u at least counterexample height.

**Unproved target**

Some absolute t hits every such grid with at most t primes, independently of height, bases and labels.

**Route considered**

Compute normalized rows in the seed basis. Align independently chosen positions and compare pivot minors with maximum prime depths.

**Why it mattered in the search**

Would supply the cover hypothesis in the order or split alternative for large labels.

**What this argument left unresolved**

Both exclusion of empty witness sets and a uniform bound conditional on nonemptiness remain open. No descent follows.

**Possible sources in related files** · [S015](../sources/s001.md#s015)

[Read the note](../../proofs/MinimumCovers.md) · [Source record (JSON)](../records/minimum-prime-covers-of-lattice-neighbors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [MinimumCovers.md](../../proofs/MinimumCovers.md) — Exact finite partition criterion including mixed positions, contents, hidden powers and empty sets.

</details>

**Uses**

- [How do carries constrain simultaneous failure across both signs and every reduced presentation of the three integer terms?](lattices.md#carries-across-complementary-lattice-neighbors)

**See also**

- [Does a bounded prime cover force bounded base orders or a repeated split with constrained carries?](lattices.md#bounded-prime-covers-of-lattice-neighbors)
- [Can the signs have disjoint persistent witnesses with large orders even if the missing third equality holds locally at both witnesses?](lattices.md#persistent-split-witnesses-on-relaxed-grids)
- [Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?](lattices.md#forcing-a-three-power-lattice-neighbor)
- [Can the minimum finite prime cover grow without bound on relaxed two-power grids with independent labels?](lattices.md#unbounded-minimum-covers-on-two-power-grids)

<a name="unbounded-minimum-covers-on-two-power-grids"></a>

### Can the minimum finite prime cover grow without bound on relaxed two-power grids with independent labels?

- **Setting** · Primitive positive X=A^r,Y=B^s,H=X+Y, nonunit bases, independent labels 4 or odd primes, all distinct positive primitive neighbors over both signs and all strict depths in every reduced presentation of X,Y,C^u. A prime hits a row at depth one or two on any entry. Only C^u divides H. The entire height need not be a power.

**Conclusion under these assumptions**

For every ordered reduced triple there are arbitrarily large bases with H congruent to 2 modulo 4, every row positive and nonunit throughout, and minimum cover 1 for s=3, 3 for s=4 and 2 plus the number of primes below s otherwise.

**Argument**

Force common geometric factors deep, separate remaining polynomial pairs by resultants, and impose simple prime divisors by CRT for a matching cover.

**Why it mattered in the search**

Rules out deducing a uniform finite cover solely from the relaxed grid relations, even conditional on nonempty witness sets.

**What this argument left unresolved**

The height has valuation one at 2. No conclusion on unbounded minima for actual three powers.

**Possible sources in related files** · [S015](../sources/s001.md#s015)

[Read the note](../../proofs/MinimumCovers.md) · [Computation (supporting steps)](../../scripts/verify_minimum_covers.py) · [Source record (JSON)](../records/unbounded-minimum-covers-on-two-power-grids.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [MinimumCovers.md](../../proofs/MinimumCovers.md) — All triples including repetitions. Disjoint full sets and matching upper bound on the designated divisor grid. No genuine height power.
- **Computation · support** · [verify_minimum_covers.py](../../scripts/verify_minimum_covers.py) — 659 nodes, 696 distinct rows summed over grids. Exact minima 1,3,4,5,6,7 by cover verification and disjointness after removing deep supports.
  - Deterministic CRT variants (3,3,3),(4,4,4),(3,5,4),(5,7,3),(4,11,5),(7,13,7), using verify&#95;neighbor&#95;carries.py.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_minimum_covers.py
```

</details>

**Uses**

- [How do carries constrain simultaneous failure across both signs and every reduced presentation of the three integer terms?](lattices.md#carries-across-complementary-lattice-neighbors)

**Extends**

- [Can all complementary rows fail across every strict depth when the third power only divides the height?](lattices.md#two-power-grids-with-simultaneous-neighbor-failure)

**See also**

- [Does a bounded prime cover force bounded base orders or a repeated split with constrained carries?](lattices.md#bounded-prime-covers-of-lattice-neighbors)
- [Can the signs have disjoint persistent witnesses with large orders even if the missing third equality holds locally at both witnesses?](lattices.md#persistent-split-witnesses-on-relaxed-grids)
- [Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?](lattices.md#forcing-a-three-power-lattice-neighbor)

<a name="carries-across-complementary-lattice-neighbors"></a>

### How do carries constrain simultaneous failure across both signs and every reduced presentation of the three integer terms?

- **Setting** · Take a hypothetical least-height primitive positive X=A^r, Y=B^s, H=C^u=X+Y over all nonunit powers with independent reduced labels 4 or odd primes. The arithmetic criteria work at every such input without minimality.
- **Additional condition** · At each 1≤i&lt;r, 1≤j&lt;s, 1≤k&lt;u restrict to A^i dividing x, B^j dividing y, C^k dividing x+y, x,y positive and x+y&lt;H. Test nearest fractions on each side after dividing by gcd(x,y).
- **Additional condition** · For the single-prime restriction test whether the same prime has depth one or two somewhere in every positive normalized row. This is only one possible pattern of simultaneous failure.

**Conclusion under these assumptions**

The carry rule holds with complementary carries summing to d−1. Every distinct normalized output has a unique least node and all its occurrences arise by zero carries. The cross determinant determines the shared depth at each position. An outside prime cannot witness failure on both signs in fixed positions everywhere. With all labels at least 17 a common witness must be off the seed and if above 7 must divide X²+XY+Y² with all bases sixth roots of unity modulo it.

**Argument**

Express every candidate by signed floor division in one unimodular frame. Compare normalized minors at arbitrary nodes. Constrain products modulo a proposed common prime on boxes with both signs positive.

**Why it mattered in the search**

Reduces the global search to distinct rows and excludes a uniform failure pattern using the genuine third root. It does not eliminate covers by varying primes, units or incompatible exponents.

**What this argument left unresolved**

There is no proof that one positive row passes all three power tests. The restrictions do not exhaust simultaneous failure.

**Possible sources in related files** · [S015](../sources/s001.md#s015)

[Read the note](../../proofs/NeighborCarries.md#exact-carry-and-content) · [Lean (supporting steps)](../../lean/NeighborCarries.lean) · [Computation (supporting steps)](../../scripts/verify_neighbor_carries.py) · [Source record (JSON)](../records/carries-across-complementary-lattice-neighbors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [NeighborCarries.md](../../proofs/NeighborCarries.md) — All presentations, exact shift and normalized gcd identities, minimal nodes and stated conditional restrictions on single-prime witnesses.
- **Lean · support** · [NeighborCarries.lean](../../lean/NeighborCarries.lean) `Beal.NeighborCarries.complement` — Complementary division identity and strict bounds on the remainder.
- **Lean · support** · [NeighborCarries.lean](../../lean/NeighborCarries.lean) `Beal.NeighborCarries.compose` — Composition of two carry equations.
- **Lean · support** · [NeighborCarries.lean](../../lean/NeighborCarries.lean) `Beal.NeighborCarries.cross` — Determinant identity in a unimodular frame.
- **Lean · support** · [NeighborCarries.lean](../../lean/NeighborCarries.lean) `Beal.NeighborCarries.fixed_positions` — Field contradiction given the three invariant products and the genuine power sum.
- **Computation · support** · [verify_neighbor_carries.py](../../scripts/verify_neighbor_carries.py) — 912 nodes, 41696 pairs, 1366 zero and 4930 nonzero directed signed carries. Checked 88 sixth-root pairs. The generalized grids allow lower multiplicities.
  - All ordered coprime sums through height 2000 with three powerful nonunit terms, taking all nonunit divisors leaving full prime support in each residual. All t,t+1 sixth roots at primes 11 through 500. Uses verify&#95;cubic&#95;jacobi.py for factorization.

Recorded checks from the repository root

```sh
(cat lean/NeighborCarries.lean; printf '#print axioms Beal.NeighborCarries.%s\n' complement compose cross fixed_positions) | lake env lean --stdin
python3 -B scripts/verify_neighbor_carries.py
```

</details>

**Extends**

- [When do the nearest fractions with three simultaneous strict base divisibilities exist and which normalized targets can they reach?](lattices.md#nearest-fractions-with-three-base-divisibilities)

**See also**

- [Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?](lattices.md#forcing-a-three-power-lattice-neighbor)

<a name="two-power-grids-with-simultaneous-neighbor-failure"></a>

### Can all complementary rows fail across every strict depth when the third power only divides the height?

- **Setting** · Every independently chosen triple r,s,u of 4 or odd primes. Use two genuine nonunit summand powers X=A^r,Y=B^s with coprime prime bases, H=X+Y and a third prime C.
- **Additional condition** · Replace the third integer power by C^u dividing H and test A^i,B^j,C^k for all respective strict positive depths and both signs. No least-height hypothesis.

**Conclusion under these assumptions**

There are arbitrarily large such inputs with H of maximal exponent one, every row positive with nonunit normalized terms, every upper first term a cube and one fixed outside prime at depth one in the upper second and lower first terms throughout.

**Argument**

Prescribe inverse classes for B modulo A^r, a root of −1 modulo C^u and first-order residues at an auxiliary prime. Compute both rows and contents explicitly.

**Why it mattered in the search**

Refutes the inference from carries and the three partial divisibilities alone. The genuine equality excludes the fixed positions in this example.

**What this argument left unresolved**

This is not a control with the genuine integer third root. No refutation of forcing for actual primitive three-power inputs follows.

**Possible sources in related files** · [S015](../sources/s001.md#s015)

[Read the note](../../proofs/NeighborCarries.md#an-unbounded-relaxed-grid-with-failure-everywhere) · [Computation (supporting steps)](../../scripts/verify_neighbor_carries.py) · [Source record (JSON)](../records/two-power-grids-with-simultaneous-neighbor-failure.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [NeighborCarries.md](../../proofs/NeighborCarries.md#an-unbounded-relaxed-grid-with-failure-everywhere) — Uniform prime construction including label 4 and repeats. The third whole power is explicitly lost.
- **Computation · support** · [verify_neighbor_carries.py](../../scripts/verify_neighbor_carries.py) — 729 nodes, 48049 pairs and 4860 carries. Checked both signs, content, nonunit entries, upper cube and the fixed prime depths.
  - All 27 ordered triples from 3,4,5 using p=7 and every displayed strict depth. Finite CRT variants allow composite A,B with explicit coprimality in place of primality.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_neighbor_carries.py
```

</details>

**Uses**

- [How do carries constrain simultaneous failure across both signs and every reduced presentation of the three integer terms?](lattices.md#carries-across-complementary-lattice-neighbors)

**See also**

- [Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?](lattices.md#forcing-a-three-power-lattice-neighbor)

<a name="dispersion-of-normalized-lattice-neighbors"></a>

### How often can one primitive neighbor recur on one sign and how many distinct outputs must the half-depth box contain?

- **Setting** · Any primitive positive X=A^r,Y=B^s,H=C^u=X+Y with nonunit integer bases and independent reduced labels 4 or odd primes. For each presentation and sign take positive determinant-one rows with the three strict depth divisibilities and height below H, normalized by content. The box bounds restrict depths to at most half the label at every position.

**Conclusion under these assumptions**

The product cutoff above the least admissible node counts every occurrence. With m=min(r,s,u), on each sign in the half-depth box the proportion of any one ordered output is at most 1−(4/3)max(0,1/2−7/(2m))³ and there are at least (m/1344)² distinct outputs.

**Argument**

Scale the raw row at the meet, use the positive complement to exclude a simplex corner, then count first occurrences by crossing a height threshold on a subgrid whose smallest log step is on the smaller summand.

[Precedents and comparison](../METHODS.md#euclidean-remainders-and-neighboring-fractions)

**Why it mattered in the search**

Rules out near-total repetition on either sign without a balance hypothesis and supplies many separate candidates for descent as all labels grow.

**What this argument left unresolved**

No implication from dispersion to simultaneous compatible prime multiplicities in one output. Forcing a smaller primitive three-power equality remains open.

[Read the note](../../proofs/NeighborDispersion.md) · [Computation (supporting steps)](../../scripts/verify_neighbor_dispersion.py) · [Source record (JSON)](../records/dispersion-of-normalized-lattice-neighbors.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [NeighborDispersion.md](../../proofs/NeighborDispersion.md) — Exact count on full strict grids and unions of presentation chains. Individual box bounds include either summand order, repeated labels, hidden powers and a refined quadratic bound using log ratios for m at least 64.
- **Computation · support** · [verify_neighbor_dispersion.py](../../scripts/verify_neighbor_dispersion.py) — 57 grids allowing square labels, 354 positive rows and 265 distinct targets summed over grids, with 27 excess occurrences in boxes. Checked 100 synthetic thresholds and 2905 boundary nodes for stride, fit and predecessor inequalities. These are arithmetic controls only.
  - All coprime X&lt;Y with X,Y,X+Y nonunit powers through height 20000 in all presentations of degree at least two, using verify&#95;neighbor&#95;carries.py. Separate synthetic rational log weights at five triples, three smaller weights, two larger weights and up to four thresholds per case as specified in thresholds().

Recorded checks from the repository root

```sh
python3 -B scripts/verify_neighbor_dispersion.py
```

</details>

**Uses**

- [When do the nearest fractions with three simultaneous strict base divisibilities exist and which normalized targets can they reach?](lattices.md#nearest-fractions-with-three-base-divisibilities)

**Extends**

- [How do carries constrain simultaneous failure across both signs and every reduced presentation of the three integer terms?](lattices.md#carries-across-complementary-lattice-neighbors)

**See also**

- [Does an absolute number of primes witness all positive normalized neighbors of a least primitive three-power equality?](lattices.md#minimum-prime-covers-of-lattice-neighbors)
- [Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?](lattices.md#forcing-a-three-power-lattice-neighbor)

<a name="transfer-to-the-shallow-integral-root-congruence"></a>

### Which whole terms admit a shallow integral-root presentation, and can primitive powers passing any prescribed finite set of addition congruences avoid all such presentations?

- **Setting** · For the criterion take any primitive positive equality T₁+T₂=T₃ in nonunit powers with independent labels 4 or odd primes, including a possible unrestricted least-height counterexample. Let Mᵢ be the gcd of all prime multiplicities of Tᵢ.
- **Setting** · For the separate modular test prescribe N≥2, D≥1 and any ordered triple of odd primes p,q,r. Require pairwise coprime positive bases above D and addition modulo N, allowing nonzero defect. No least-height condition is imposed on these controls.

**Conclusion under these assumptions**

A shallow presentation exists exactly when some permutation i,j,h and odd primes k&lt;m have Mᵢ=k, k dividing Mⱼ, m dividing Mₕ and v&#95;m(Tᵢ)=k. For every prescribed N,D,p,q,r there are controls with C^r&gt;A^p+B^q, C^r ≡ A^p+B^q mod N, exact maximal exponents p,q,r and no label prime at depth one on any base. Thus every ordering misses the criterion, even for repeated labels.

**Argument**

Unique factorization determines the admissible labels and the depth on the kth root. Place all label primes squared and the prescribed modulus on the first base. Choose each following base congruent to one modulo the earlier product, and force a fresh prime of valuation one on each base. Choose the final base large enough to certify strict inequality.

[Precedents and comparison](../METHODS.md#local-lifting-and-congruence-controls)

**Why it mattered in the search**

Finite addition tests fixed in advance cannot force entry to the shallow theorem even with all three genuine powers. A least counterexample with three distinct prime maximal exponents would require another argument or an exclusion of that signature.

**What this argument left unresolved**

No actual equality or least-height counterexample is constructed. A universal application would require exact addition or minimality to force the simultaneous shared odd prime, larger third label and exact depth. The shallow residue itself gives no exclusion.

[Read the note](../../proofs/ShallowTransfer.md#exact-criterion) · [Computation (supporting steps)](../../scripts/verify_shallow_transfer.py) · [Source record (JSON)](../records/transfer-to-the-shallow-integral-root-congruence.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ShallowTransfer.md](../../proofs/ShallowTransfer.md) — Both directions of the criterion including signs and hidden powers, and the uniform CRT construction for every prescribed modulus, bound and ordered triple of odd primes. The construction concerns congruences only.
- **Computation · support** · [verify_shallow_transfer.py](../../scripts/verify_shallow_transfer.py) — 1463 controls verified for size, strict inequality, addition modulo N, pairwise coprimality, a valuation-one prime certifying each maximal exponent, and avoidance of label depth one.
  - All 2≤N≤210, D=1000, six permutations of (3,5,7) and (3,3,5).

Recorded checks from the repository root

```sh
python3 -B scripts/verify_shallow_transfer.py
```

</details>

**See also**

- [When m exactly divides V and the binomial root is integral, what must the signed equality force modulo m² independently of the ratio class?](binomial.md#shallow-congruence-for-an-integral-binomial-root)
- [Can divisibility by the three whole bases bound one exponent at fixed squarefree part?](support.md#one-exponent-from-divisibility-by-the-three-bases)
- [Must a shared exponent survive when the factors of 2 and 3 are restored?](remainders.md#shared-exponent-on-two-whole-terms)
- [Can simultaneous congruences on both whole summands transfer a shared exponent to a whole pair?](support.md#full-summand-congruences-with-no-shared-exponent)
- [Can all three whole-base order tests fail on an exact primitive sum with the requested powers at the tested places?](support.md#three-whole-base-order-obstructions-at-fixed-squarefree-part)

<a name="prime-sharing-among-six-shifts"></a>

### How many of the six inverse shifts can one prime divide?

- **Setting** · Let X+Y=H be a primitive sum of nonunit powers with exponents ≥3. Take representatives a,b,c of H⁻¹ modulo rad X, −X⁻¹ modulo rad Y and X⁻¹ modulo rad H. Put Δ=(a+b)(b+c)(c+a)(ab+bc+ca).
- **Additional condition** · The height consequence fixes a bound on the three absolute coefficients and any finite list of primes. For the product identity take simultaneous full lifts with aY−bX=1 and c=−a−b.
- **Input** · For each choice a fixed finite support of all exceptional primes effectively bounds height. [InverseHeight.md](../../proofs/InverseHeight.md)

**Conclusion under these assumptions**

Any prime not dividing Δ divides at most two of the six shifts. With bounded coefficients above an effective height at least three distinct outside primes occur to odd order if Δ≠0 and at least two if Δ=0. At full simultaneous precision the signed product is −(abcXYH)².

**Argument**

Reduce the three columns over a residue field. Separate a repeated row from a cycle, then count hits over a finite witness set. Substitute the full Bézout identities for the product.

**Why it mattered in the search**

A single candidate must supply distinct prime witnesses. Multiplying the six shifts together at full precision erases all their square classes up to sign.

**What this argument left unresolved**

The height threshold uses the earlier analytic results. The incidence bound alone does not bound the sizes or number of available primes.

**Possible sources in related files** · [S206](../sources/s151.md#s206) [S238](../sources/s226.md#s238) [S490](../sources/s451.md#s490)

[Read the note](../../proofs/SixShifts.md) · [Lean (supporting steps)](../../lean/SixShifts.lean) · [Source record (JSON)](../records/prime-sharing-among-six-shifts.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SixShifts.md](../../proofs/SixShifts.md) — Incidence argument for both cases, the six height tests on a common finite support and the full-precision identity.
- **Lean · support** · [SixShifts.lean](../../lean/SixShifts.lean) `Beal.SixShifts.cycle` — A cycle of three hits gives the reciprocal relation.
- **Lean · support** · [SixShifts.lean](../../lean/SixShifts.lean) `Beal.SixShifts.threeColumns` — All choices of hits from three columns.
- **Lean · support** · [SixShifts.lean](../../lean/SixShifts.lean) `Beal.SixShifts.sixHits` — At most two hits for nonzero Δ over a field.
- **Lean · support** · [SixShifts.lean](../../lean/SixShifts.lean) `Beal.SixShifts.threePrimes` — Cardinality bound from six covered entries and the incidence cap.
- **Lean · support** · [SixShifts.lean](../../lean/SixShifts.lean) `Beal.SixShifts.full` — Signed product of the six shifts under the Bézout conditions.

Recorded checks from the repository root

```sh
lake build SixShifts
```

</details>

**Extends**

- [Can the three inverse residues give a height estimate with no bound on the exponents?](lattices.md#height-from-the-three-inverse-residues)

<a name="six-shifts-at-arbitrary-local-depth"></a>

### Can all six shifts acquire separate odd-order primes at arbitrary fixed support depth and real accuracy?

- **Setting** · Take odd r,s,u≥3 with 29∤rs, a share λ strictly between zero and one, positive tolerance, depth n≥3, prime threshold B and requested witness count m≥1.
- **Additional condition** · Replace the exact equality by positive defect H−X−Y divisible by rad(XYH)ⁿ. Both summand shares are required to approach λ and 1−λ strictly from below.
- **Input** · Primes in every reduced arithmetic progression. [math.mit.edu](<https://math.mit.edu/classes/18.785/2017fa/LectureNotes18.pdf#page=1>)

**Conclusion under these assumptions**

There are arbitrarily large pairwise coprime powers of the prescribed labels and shares with a prime above B in each base, centered inverses (1,1,−29), and m primes above B off the support for each of the six shifts. Each selected prime occurs to odd order in its own shift and divides no other shift.

**Argument**

Use a gap between two multiples of squares to find new primes in shifted geometric sequences. Select the three extra support primes by congruences, lift at two, refine the exponent progressions to protect each witness, and approximate the two shares by irrational rotations.

**Why it mattered in the search**

The six witness requirements remain compatible at all fixed depths on the moving base support, even when M=29. The construction has strictly positive defect, so it supplies no Beal solution.

**What this argument left unresolved**

The choices of primes by reciprocity and CRT, refinement and real approximation are written arguments. The construction gives no equality or precision proportional to the height.

**Sources cited in the record** · [S490](../sources/s451.md#s490)

[Read the note](../../proofs/SixShifts.md) · [Lean (supporting steps)](../../lean/SixShifts.lean) · [Source record (JSON)](../records/six-shifts-at-arbitrary-local-depth.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [SixShifts.md](../../proofs/SixShifts.md) — Construction for arbitrary precision, accuracy and witness count. The support, labels, signs, and remaining defect are explicit.
- **Lean · support** · [SixShifts.lean](../../lean/SixShifts.lean) `Beal.SixShifts.squareGap` — Distance between two multiples of squares with the same factor.
- **Lean · support** · [SixShifts.lean](../../lean/SixShifts.lean) `Beal.SixShifts.oddWitness` — Finite-window extraction of a prime outside an arbitrary finite set.
- **Lean · support** · [SixShifts.lean](../../lean/SixShifts.lean) `Beal.SixShifts.geometric` — Specialization to both unit shifts of a geometric progression.
- **Lean · support** · [SixShifts.lean](../../lean/SixShifts.lean) `Beal.SixShifts.seeds` — Small modular constants.
- **Lean · support** · [SixShifts.lean](../../lean/SixShifts.lean) `Beal.SixShifts.matchTwo` — Lift between two odd units agreeing modulo eight with an odd power of nine.
- **Lean · support** · [SixShifts.lean](../../lean/SixShifts.lean) `Beal.SixShifts.rightPrime` — The signed power identity at the additional right prime.
- **Lean · support** · [SixShifts.lean](../../lean/SixShifts.lean) `Beal.SixShifts.transfer` — Sign transfer at a modulus of the third term.

Recorded checks from the repository root

```sh
lake build SixShifts
```

</details>

**See also**

- [How many of the six inverse shifts can one prime divide?](lattices.md#prime-sharing-among-six-shifts)
- [Can the three inverse residues give a height estimate with no bound on the exponents?](lattices.md#height-from-the-three-inverse-residues)

<a name="positive-integer-endpoints-in-the-affine-tangent-plane"></a>

### Can an additive derivative with nonzero Wronskian reach a smaller positive integral endpoint by a direct tangent step?

- **Setting** · Any primitive positive A^r+B^s=C^u=H with independently reduced labels 4 or odd primes, including a hypothetical least-height counterexample. Put n=floor(log₂ H), σ=1/r+1/s+1/u.
- **Additional condition** · Test positive integer endpoints on the affine tangent plane at the given point. For the quantitative bound the displacement lies outside the rational Euler line. No equation or primitivity is assumed for the endpoint. For normalization require addition of its three powered terms.
- **Input** · The height floor H≥2^80 and the established signed exclusions yielding σ≤71/105 across all placements. [FullConjecture.md](../../proofs/FullConjecture.md#a-height-estimate-that-would-suffice)
- **Input** · Every transverse integral displacement has relative spread at least κH/(ABC), where κ=rsu d/(Lg) is a positive integer for Euler and gradient contents d,g and L=lcm(r,s,u). [TangentSpread.md](../../proofs/TangentSpread.md#the-minimum)

**Conclusion under these assumptions**

Every positive transverse integer endpoint has maximum powered term h satisfying h/H&gt;(κ H^(1−σ)/n)^e&gt;2^54, with e the label of the summand having larger relative tangent change. This includes every nonzero rational step along an additive integer prime derivative with W≠0 and integral endpoint. The radial box intersection is given by the integral Euler line and the stated positivity bounds. For an endpoint satisfying addition, primitive normalization drops height exactly for term gcd D≥floor(h/H)+1, retaining the original exponents exactly for D an Lth power. New labels are decided by the residual prime multiplicities.

**Argument**

Clear ABC in the spread lower bound. Order the two relative summand changes and bound the larger endpoint coordinate using h. Apply the reciprocal signature sum and prove a uniform exponential margin above the height floor. Transfer integer prime derivatives to base displacements, analyze the radial line separately, and check primitive normalization prime by prime.

**Why it mattered in the search**

Even an optimal nonzero-Wronskian derivative cannot directly yield a smaller positive primitive equality. The obstruction to this step is independent of the uniform derivative estimate.

**What this argument left unresolved**

A normalized output need not remain in the original affine tangent plane. The proof gives no independent exclusion of normalization after a larger step, a radial equality or nonlinear descent. It does not settle the derivative ratio or Beal.

**Possible sources in related files** · [S020](../sources/s001.md#s020) [S101](../sources/s076.md#s101) [S103](../sources/s076.md#s103) [S155](../sources/s151.md#s155) [S208](../sources/s151.md#s208) [S211](../sources/s151.md#s211) [S226](../sources/s226.md#s226) [S235](../sources/s226.md#s235) [S302](../sources/s301.md#s302) [S325](../sources/s301.md#s325) [S348](../sources/s301.md#s348) [S597](../sources/s526.md#s597) [S613](../sources/s601.md#s613) [S620](../sources/s601.md#s620) [S621](../sources/s601.md#s621) [S636](../sources/s601.md#s636) [S645](../sources/s601.md#s645) [S661](../sources/s601.md#s661) [S722](../sources/s676.md#s722)

[Read the note](../../proofs/TangentBox.md#the-box-and-a-quantitative-margin) · [Lean (supporting steps)](../../lean/TangentBox.lean) · [Computation (supporting steps)](../../scripts/verify_full_support.py) · [Source record (JSON)](../records/positive-integer-endpoints-in-the-affine-tangent-plane.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TangentBox.md](../../proofs/TangentBox.md) — All positive integral endpoints on the affine tangent plane. Quantitative transverse exclusion, radial intersection, rational steps, integer derivative passage, and normalization criteria including independent relabelling.
- **Lean · support** · [TangentBox.lean](../../lean/TangentBox.lean) `Beal.TangentBox.margin` — The inequality (2^18 n)^16 &lt; 2^(5n) for every integer n≥80.
- **Lean · support** · [TangentBox.lean](../../lean/TangentBox.lean) `Beal.TangentBox.ordered_cap` — Real upper bound on the cleared ordered endpoint difference given the size and positivity bounds.
- **Lean · support** · [TangentBox.lean](../../lean/TangentBox.lean) `Beal.TangentBox.step_wronskian` — A nonzero rational step preserves unequal relative changes given W=XY(β−α)≠0.
- **Lean · support** · [TangentBox.lean](../../lean/TangentBox.lean) `Beal.TangentBox.normalization_cutoff` — Equivalent integer threshold for a strict height drop on division by a positive common divisor.
- **Computation · support** · [verify_full_support.py](../../scripts/verify_full_support.py) — Checks the list of 33 small signatures and multiplicity witnesses used with the earlier external exclusions and search. Does not rerun the published search.
  - Reduced labels below 105, the ten listed square-term witnesses and the height comparisons in verify&#95;height&#95;inputs.

Recorded checks from the repository root

```sh
lake env lean lean/TangentBox.lean
python3 -B -c 'from verify_full_support import verify_height_inputs; verify_height_inputs()'
```

</details>

**Uses**

- [Which unconditional height and radical restrictions apply to every primitive counterexample?](strategy.md#height-and-radical)

**Extends**

- [What is the least relative spread of a transverse integral tangent, and can neighbouring integers of an Euler multiple attain transverse tangency?](lattices.md#exact-spread-of-integer-tangents)

**See also**

- [Does M/M&#95;&#42; tend effectively to one uniformly over primitive three-power equalities?](polynomials.md#uniform-integer-derivative-ratio)
- [Does the product bound for arithmetic derivatives force a height bound?](polynomials.md#why-the-derivative-product-does-not-bound-the-height)
- [Which denominators survive the cube substitutions on the first Wronskian layer, and when do the cube cofactors suffice to bound compatible lifts?](polynomials.md#cube-factors-on-the-first-wronskian-layer)

<a name="distinct-label-tangent-ceiling"></a>

### For distinct labels does the primitive input bound the tangent ceiling by the spread cutoff?

- **Setting** · Any primitive positive A^r+B^s=C^u=H with pairwise distinct reduced labels, including a hypothetical least-height input. K₀=(r−u)A^r+(s−u)B^s.
- **Input** · Any transverse endpoint satisfying powered addition and dropping height after normalization requires U&#95;&#42;(|K₀|)&gt;Θ^min(r,s). U&#95;L requires retention and U allows arbitrary relabelling. The input supplies no such endpoint. [TangentNormalization.md](../../proofs/TangentNormalization.md#local-ceilings-and-surviving-indices)

**Unproved target**

Test U(|K₀|)≤Θ^min(r,s) uniformly, and separately the weaker U&#95;L(|K₀|)≤Θ^min(r,s) for original label retention.

**Route considered**

Split the weighted depth sum by support and test cancellation at ordinary primes using exact locally primitive solutions.

[Precedents and comparison](../METHODS.md#tangents-divisibility-and-polynomial-costs)

**Why it mattered in the search**

Each bound would exclude a normalized drop from a transverse integer tangent endpoint in its respective scope.

**What this argument left unresolved**

Neither global ceiling bound follows here. A height-sensitive restriction or a separate argument using the endpoint is missing.

[Read the note](../../proofs/TangentDepths.md#distinct-labels-and-exceptional-support) · [Source record (JSON)](../records/distinct-label-tangent-ceiling.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [TangentDepths.md](../../proofs/TangentDepths.md) — Exact depth comparison and local realizations. The explicit common factor prevents using the controls as primitive global witnesses.

</details>

**Uses**

- [What do repeated labels force on the tangent ceiling, and how deep can the constant be on simultaneous local solutions with distinct labels?](lattices.md#prime-depths-of-the-tangent-constant)
- [Can an additive derivative with nonzero Wronskian reach a smaller positive integral endpoint by a direct tangent step?](lattices.md#positive-integer-endpoints-in-the-affine-tangent-plane)

**Extends**

- [What restrictions do the signed tangent index and the paired minimum valuations impose on a possible normalization drop?](lattices.md#common-factors-on-an-integer-tangent-line)

**See also**

- [Do tangency and addition alone rule out a height drop after dividing by the whole-term gcd?](lattices.md#normalization-after-a-transverse-tangent-step)

<a name="prime-depths-of-the-tangent-constant"></a>

### What do repeated labels force on the tangent ceiling, and how deep can the constant be on simultaneous local solutions with distinct labels?

- **Setting** · Any primitive positive X=A^r, Y=B^s, H=C^u=X+Y with independent reduced labels 4 or odd primes. Includes a hypothetical least-height input without using minimality.
- **Additional condition** · For the separate local test replace global primitivity by unit bases at a finite nonempty set of primes. Labels are distinct. At each prime remove the common p-power p^c from the three differences and require all three resulting differences to be units.
- **Input** · Any transverse endpoint satisfying powered addition and dropping height after normalization requires U&#95;&#42;(|K₀|)&gt;Θ^min(r,s). U&#95;L requires retention and U allows arbitrary relabelling. The input supplies no such endpoint. [TangentNormalization.md](../../proofs/TangentNormalization.md#local-ceilings-and-surviving-indices)

**Conclusion under these assumptions**

With labels k,k,l and l≠k every primitive input satisfies U≥U&#95;L&gt;Θ^k in all placements. With distinct labels the signed valuation rules hold and every tuple of finite depths d&#95;p&gt;c at the selected primes occurs simultaneously for K₀ on one exact positive integer equality primitive at those primes.

**Argument**

Remove at most one prime factor from the singleton base, compensate the gradient content by factoring the repeated powers, and compare with the height gap. For distinct labels split by support and use CRT on the term ratio and the scale exponents.

[Precedents and comparison](../METHODS.md#tangents-divisibility-and-polynomial-costs)

**Why it mattered in the search**

The ceiling alone cannot exclude a drop for two equal labels on a hypothetical input. For distinct labels even simultaneous local power conditions impose no absolute cap at ordinary primes.

**What this argument left unresolved**

No primitive global realization of the prescribed depths, no comparison with primitive height for distinct labels and no transverse endpoint follow.

[Read the note](../../proofs/TangentDepths.md#two-equal-labels-force-a-large-ceiling) · [Computation (supporting steps)](../../scripts/verify_tangent_depths.py) · [Source record (JSON)](../records/prime-depths-of-the-tangent-constant.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TangentDepths.md](../../proofs/TangentDepths.md) — All placements, including label 4. Conditional repeated-label inequality, distinct-label depth formulas and simultaneous local construction with explicit global gcd.
- **Computation · support** · [verify_tangent_depths.py](../../scripts/verify_tangent_depths.py) — 120 exact scale constructions with 708 local depths and 7650 repeated-label content checks. The latter check divisibilities only.
  - All ordered distinct triples from 3,4,5,7,11,13. Eligible primes among 3,5,7,11,13,17,19 with depth increments cycling through 1,2,100. All ordered distinct pairs from the same labels with singleton base 2 through 256.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_tangent_depths.py
```

</details>

**Uses**

- [Can an additive derivative with nonzero Wronskian reach a smaller positive integral endpoint by a direct tangent step?](lattices.md#positive-integer-endpoints-in-the-affine-tangent-plane)

**Extends**

- [What restrictions do the signed tangent index and the paired minimum valuations impose on a possible normalization drop?](lattices.md#common-factors-on-an-integer-tangent-line)

**See also**

- [Do tangency and addition alone rule out a height drop after dividing by the whole-term gcd?](lattices.md#normalization-after-a-transverse-tangent-step)
- [Can rational functions of the three bases give more universal descent maps than rational functions of the marked parameter for pairwise distinct labels?](lattices.md#rational-descent-maps-using-the-three-bases)

<a name="common-factors-on-an-integer-tangent-line"></a>

### What restrictions do the signed tangent index and the paired minimum valuations impose on a possible normalization drop?

- **Setting** · Any primitive positive X=A^r, Y=B^s, H=C^u=X+Y with independent reduced labels 4 or odd primes. Includes a hypothetical least-height input without using minimality.
- **Additional condition** · Test positive integral endpoints P=(A′,B′,C′) in the affine tangent plane with transverse displacement and A′^r+B′^s=C′^u=h. Let b be the base gcd and D the powered gcd. For the smaller-height test require h/D&lt;H. Original label retention is a separate optional restriction.
- **Input** · The exact integer tangent lattice gives the primitive Euler and gradient rows E₀,G₀ and relative spread |n|κH/(ABC) at signed index n. [TangentSpread.md](../../proofs/TangentSpread.md#the-minimum)
- **Input** · The positive endpoint comparison uses the height floor and reciprocal signature bound. With the actual index inserted it gives h/H&gt;(|n|Θ)^e, where Θ=κH^(1−σ)/floor(log₂ H) and e is the label of the summand with larger relative change. [TangentBox.md](../../proofs/TangentBox.md#the-box-and-a-quantitative-margin)

**Conclusion under these assumptions**

K=0 has no transverse endpoint. Otherwise for K₀=K/g and a the stated dual coordinate of E₀×(A,B,C), the cross-product content at index n is B&#95;n=gcd(|K₀|,|a+n|). The base gcd is gcd(|t|,B&#95;n) on the integer line with coordinate t. Every normalized height drop satisfies (|n|Θ)^e &lt; D, with D dividing the paired valuation ceiling U(B&#95;n) and the weighted powers of the three affine minors. Retaining the labels replaces the ceiling by U&#95;L(B&#95;n). The finite index, divisibility, interval and polynomial tests characterize the possible drops at each fixed input.

**Argument**

Complete the primitive Euler vector to a unimodular basis adapted to the primitive gradient. Combine the exact index congruence with the label lcm on any pair attaining the minimum valuation, then restrict the resulting one-parameter family by weighted divisibility, endpoint sizes and addition. Separate equal labels, the zero constant and independent relabelling.

[Precedents and comparison](../METHODS.md#tangents-divisibility-and-polynomial-costs)

**Why it mattered in the search**

Rules out normalization drops whenever the explicit ceilings are too small, including original-label retention with distinct labels and squarefree primitive constant. It also bounds the remaining search without assuming the normalized point stays tangent.

**What this argument left unresolved**

For the surviving indices and valuation patterns no proof excludes all positive integer roots with the required gcd and normalized height. A power-preserving descent further needs the residual multiplicity conditions.

[Read the note](../../proofs/TangentNormalization.md#exact-index-and-base-content) · [Lean (supporting steps)](../../lean/TangentNormalization.lean) · [Source record (JSON)](../records/common-factors-on-an-integer-tangent-line.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TangentNormalization.md](../../proofs/TangentNormalization.md) — Exact integer-line parametrization and content, all placements and repeated labels, size and divisibility ceilings, squarefree-constant consequences, and the remaining polynomial test. No uniform absence of roots is claimed.
- **Lean · support** · [TangentNormalization.lean](../../lean/TangentNormalization.lean) `Beal.TangentNormalization.index_shift` — Shift of the dual coordinate by the signed index.
- **Lean · support** · [TangentNormalization.lean](../../lean/TangentNormalization.lean) `Beal.TangentNormalization.frame` — Cramer expansion for a determinant-one integer frame.
- **Lean · support** · [TangentNormalization.lean](../../lean/TangentNormalization.lean) `Beal.TangentNormalization.cross_test` — Divisibility of all cross-product entries is equivalent to divisibility of both nonradial coordinates.
- **Lean · support** · [TangentNormalization.lean](../../lean/TangentNormalization.lean) `Beal.TangentNormalization.weighted_minor` — Divisibility of an affine minor by a common divisor of its weighted factors.

Recorded checks from the repository root

```sh
{ cat lean/TangentSpread.lean; sed '1d' lean/TangentNormalization.lean; printf '#print axioms Beal.TangentNormalization.%s\n' index_shift frame cross_test weighted_minor; } | lake env lean --stdin
```

</details>

**Uses**

- [What is the least relative spread of a transverse integral tangent, and can neighbouring integers of an Euler multiple attain transverse tangency?](lattices.md#exact-spread-of-integer-tangents)
- [Which unconditional height and radical restrictions apply to every primitive counterexample?](strategy.md#height-and-radical)

**Extends**

- [Can an additive derivative with nonzero Wronskian reach a smaller positive integral endpoint by a direct tangent step?](lattices.md#positive-integer-endpoints-in-the-affine-tangent-plane)

<a name="normalization-after-a-transverse-tangent-step"></a>

### Do tangency and addition alone rule out a height drop after dividing by the whole-term gcd?

- **Setting** · Any primitive positive X=A^r, Y=B^s, H=C^u=X+Y with independent reduced labels 4 or odd primes. Includes a hypothetical least-height input without using minimality.
- **Additional condition** · At a positive integral endpoint P with transverse tangent displacement also require A′^r+B′^s=C′^u=h. Put D=gcd(A′^r,B′^s,C′^u). Do not assume the quotient is tangent or retains any power labels.

**Unproved target**

Every such endpoint satisfies D≤h/H, independently of minimality of the original input.

**Route considered**

Test the weighted gcd ceilings and signed index classes from the affine tangent lattice. Seek a uniform exclusion of integer roots of the remaining line polynomials with normalized height below H.

[Precedents and comparison](../METHODS.md#tangents-divisibility-and-polynomial-costs)

**Why it mattered in the search**

This would exclude any height decrease by normalizing a transverse integral tangent endpoint satisfying addition. Losing the power property could also prevent descent when the inequality fails.

**What this argument left unresolved**

A global argument excluding the surviving patterns or a genuine counterexample is missing. Neither the unnormalized box obstruction nor least-height minimality establishes this inequality.

[Read the note](../../proofs/TangentNormalization.md#exact-remaining-test-at-a-fixed-input) · [Source record (JSON)](../records/normalization-after-a-transverse-tangent-step.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [TangentNormalization.md](../../proofs/TangentNormalization.md) — Quantitative restrictions and a finite test at each specified primitive input. Does not establish the proposed universal height comparison.

</details>

**Uses**

- [What restrictions do the signed tangent index and the paired minimum valuations impose on a possible normalization drop?](lattices.md#common-factors-on-an-integer-tangent-line)

**See also**

- [Can an additive derivative with nonzero Wronskian reach a smaller positive integral endpoint by a direct tangent step?](lattices.md#positive-integer-endpoints-in-the-affine-tangent-plane)

<a name="three-auxiliary-rows-on-the-tangent-plane"></a>

### Can three independent value and tangent-derivative rows beat their determinant spacing under simultaneous value and partial derivative congruences?

- **Setting** · Hypothetical least-height primitive X=A^r,Y=B^s,H=C^u=X+Y with nonunit positive roots and independent labels 4 or odd primes. Take any real degree budget d≥1 with the mixed weighted monomial basis of c-degree below u. Use any basis of the full integral tangent kernel. Minimality is unused.
- **Additional condition** · Require each polynomial value divisible by T=XYH and the three partials divisible respectively by A^(r−1), B^(s−1), C^(u−1). Measure coefficient size by the sum of absolute coefficients times actual monomial values.

**Conclusion under these assumptions**

With h the label gcd and g the gradient gcd, the image has Smith factors 1, D=T h/(ABCg), T. Its sharp three-row determinant spacing TD is attained at the exact minimum common norm budget T for three independent images, for every d≥1. Even crediting the full zero-row kernel minima, the Minkowski product allowance accommodates the determinant lower cost.

**Argument**

Use centered affine lifts and Taylor subtraction, the saturated tangent cross product, planar convex hulls of logarithmic monomial derivatives, and successive central sections through the two kernels. Construct a bounded image basis by Bezout.

[Precedents and comparison](../METHODS.md#tangents-divisibility-and-polynomial-costs)

**Why it mattered in the search**

The two additional tangent coordinates leave the third independent image subject to the whole evaluation spacing. This construction gives no new height restriction or Beal exclusion.

**What this argument left unresolved**

No independent nonvanishing or smallness estimate contradicts the explicit third threshold. The height target and unrestricted Beal remain open.

[Read the note](../../proofs/TangentRows.md) · [Computation (supporting steps)](../../scripts/verify_tangent_rows.py) · [Source record (JSON)](../records/three-auxiliary-rows-on-the-tangent-plane.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TangentRows.md](../../proofs/TangentRows.md) — Descent, both kernels, covolumes, integral image, exact determinant and rank-three costs, optimal multiplicative determinant constants, and the volume obstruction. The degree-one volume example uses the recorded height floor.
- **Computation · support** · [verify_tangent_rows.py](../../scripts/verify_tangent_rows.py) — 1536 formal gradients including 216 with g&gt;h. The 114 relaxed presentations include 24 with g&gt;h. Checks 114 bounded determinant witnesses, 342 projected monomial spaces and all degree-one kernel Gram identities and maximum triangle determinants. Square labels allowed in these sums.
  - Formal gradients at ordered distinct roots from 2,3,5,7 and every ordered label triple from 3,4,5,7. All ordered coprime positive sums through 20000 in nonunit power presentations with labels at least two, at budgets 1,3/2,2 using verify&#95;auxiliary&#95;divisibility.py.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_tangent_rows.py
```

</details>

**Uses**

- [What is the least weighted degree for three simultaneous coordinate divisibilities on the integral three-power surface?](polynomials.md#degree-cost-of-three-coordinate-divisibilities)

**Extends**

- [Can volume or successive minima force a nonzero evaluation below the product of the three whole terms by imposing divisibility only at the given roots?](polynomials.md#kernel-cost-of-three-local-divisibilities)

**See also**

- [Does the product bound for arithmetic derivatives force a height bound?](polynomials.md#why-the-derivative-product-does-not-bound-the-height)
- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](strategy.md#height-bound-for-three-exact-powers)

<a name="exact-spread-of-integer-tangents"></a>

### What is the least relative spread of a transverse integral tangent, and can neighbouring integers of an Euler multiple attain transverse tangency?

- **Setting** · Any primitive positive A^r+B^s=C^u=H with independent reduced labels 4 or odd primes, including a hypothetical unrestricted least-height counterexample. The bases are pairwise coprime and the unit reduction gives A,B,C&gt;1.
- **Setting** · Let L=lcm(r,s,u), E=(LA/r,LB/s,LC/u), G=(rA^(r−1),sB^(s−1),−uC^(u−1)), with respective positive coordinate gcds d,g. Consider all integer triples v=(x,y,z) satisfying G·v=0.
- **Additional condition** · Only for the rounding test require each coordinate to be a floor or ceiling independently of the corresponding coordinate of λE for one real λ. The equality does not force a transverse tangent within this error.

**Conclusion under these assumptions**

The signed difference rx/A−sy/B ranges over Δ times the integers, Δ=rsu dH/(LgABC). The exact minimum of the range of rx/A,sy/B,uz/C outside the rational Euler line is Δ&gt;1. In fact Δ&gt;r/A+s/B on every admissible input. Every exact tangent from the stated rounding rule is an integer multiple of E/d.

**Argument**

Compute the image of cross product with E/d using Bézout for each primitive row. Read the signed difference from the last coordinate and use addition to place the third relative change between the first two. Evaluate both gcds including repeated labels and fourth powers. Compare the rounding error with H/(ABC) above the cutoff and enumerate all smaller three-power sums.

**Why it mattered in the search**

This prevents a transverse exact tangent from this rounding construction at a least point. It does not preclude other transverse vectors or yield a height bound.

**What this argument left unresolved**

No argument requires a transverse tangent inside the rounding error or obtains a smaller primitive equality from any tangent. No reduced signature is excluded by the rounding obstruction.

**Possible sources in related files** · [S007](../sources/s001.md#s007) [S303](../sources/s301.md#s303) [S316](../sources/s301.md#s316) [S340](../sources/s301.md#s340) [S440](../sources/s376.md#s440) [S451](../sources/s451.md#s451) [S769](../sources/s751.md#s769)

[Read the note](../../proofs/TangentSpread.md#the-minimum) · [Lean (supporting steps)](../../lean/TangentSpread.lean) · [Computation (supporting steps)](../../scripts/verify_tangent_spread.py) · [Source record (JSON)](../records/exact-spread-of-integer-tangents.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [TangentSpread.md](../../proofs/TangentSpread.md) — Exact image, attainment, spread, both gcd factors and all reduced signatures, plus the rounding comparison using the finite check below.
- **Lean · support** · [TangentSpread.lean](../../lean/TangentSpread.lean) `Beal.TangentSpread.cross_image` — Exact cross-product image for two perpendicular integer rows given their Bézout witnesses.
- **Lean · support** · [TangentSpread.lean](../../lean/TangentSpread.lean) `Beal.TangentSpread.signed_spacing` — Signed spacing after clearing denominators given the specified primitive coordinates and last minor.
- **Lean · support** · [TangentSpread.lean](../../lean/TangentSpread.lean) `Beal.TangentSpread.rounding_cutoff` — For integers n≥15, (2n)^3&lt;2^n.
- **Computation · support** · [verify_tangent_spread.py](../../scripts/verify_tangent_spread.py) — 52 distinct values and 737 eligible pairs. No sum in the power set, covering all small primitive inputs.
  - All nonunit powers below 32768 with base 2 through 31 and exponent 3 through 14. All unordered coprime pairs with sum below 32768.
- **Written argument · support** · [PrimitiveEqualityCount.md](../../proofs/PrimitiveEqualityCount.md) — Unit reduction by the consecutive perfect powers theorem.

Recorded checks from the repository root

```sh
lake env lean lean/TangentSpread.lean
python3 -B scripts/verify_tangent_spread.py
```

</details>

**See also**

- [Does the product bound for arithmetic derivatives force a height bound?](polynomials.md#why-the-derivative-product-does-not-bound-the-height)
- [Can rational functions of the three bases give more universal descent maps than rational functions of the marked parameter for pairwise distinct labels?](lattices.md#rational-descent-maps-using-the-three-bases)
- [Must a least-height primitive equality have a smaller three-power split at some actual base power?](lattices.md#forcing-a-smaller-euclidean-split)
