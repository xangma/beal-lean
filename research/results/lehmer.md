# Lehmer sequences and primitive divisors

[All topics](../CLAIMS.md) · [Notation](../NOTATION.md) · [Contributions](../CONTEXT.md) · [Prior work](../PRIOR-ART.md)

A prime divisor occurring for the first time in a sequence may constrain an exponent. The notes examine when that prime has the required local behaviour, and how exceptional indices affect the conclusion.

These are historical results. An open question or a remaining gap describes that stage of the argument, even where [OpenAI’s proof](../../proofs/BealComparison.md) now settles the Beal case. A proof may give a negative answer. The evidence lists distinguish proofs from supporting checks. Priority is a separate question.

## Questions

- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](#complementary-lehmer-power-factors-of-a-primitive-sum) · proved
- [Must one of the two Lehmer factors fail its power test modulo the odd right base?](#complementary-lehmer-power-residues-at-the-right-base) · refuted
- [What divisors of the actual odd height base are forced when both uncorrected Lehmer factors are pth powers?](#height-base-divisors-from-complementary-lehmer-powers) · proved
- [Can the three powers force a forbidden Frobenius at a prime of the height base?](#height-base-frobenius-from-the-squarefree-parts) · open
- [How do the two obstructing prime depths constrain each other at the characteristic p of the same norm?](#singleton-lehmer-depths-at-the-height-exponent) · proved
- [Must the square-free odd part of an even base contain a prime of prescribed residue order?](#an-odd-prime-forced-to-divide-the-even-base) · proved
- [Which unit classes modulo the actual right base test the two prescribed Lehmer powers?](#signed-lehmer-power-classes-modulo-the-right-base) · proved

## Statements and arguments

<a name="complementary-lehmer-power-factors-of-a-primitive-sum"></a>

### Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?

- **Setting** · In a positive primitive A^r+B^s=C^p with nonunit bases, take the supplied positive squarefree parts F,G and coordinates Fx²=A^r, Gy²=B^s. The labels r,s are independently 4 or odd primes, and may repeat or equal p. Base multiplicities are arbitrary.
- **Additional condition** · C is odd and p≥5 prime. The factor test assumes the oriented ideal class is principal, which follows if p does not divide h(K) for K=Q(√(−FG)). Both first divisors are guaranteed in the stated range p&gt;30.
- **Additional condition** · For the descent consequence only, assume least height, p∤AB and C itself a nonunit power of exponent at least three. For the separate all-height size bound assume a fixed positive logarithmic share outside the stated primes on at least one summand.

**Conclusion under these assumptions**

In the principal case write C=L+M with L=Ff², M=Gg² and the original terms LV², MU². For ε=1&#91;p|L&#93;, η=1&#91;p|M&#93;, those terms have labels r,s exactly when p^(2ε)L and p^(2η)M have those labels (allowing 1) and |V|/p^ε, |U|/p^η are powers of r/gcd(r,2), s/gcd(s,2), respectively. The adjusted factors are coprime to 2pFGfgC and each other. For primes outside S={ℓ∤2pFG : 2p divides ℓ−(−FG/ℓ)}, the full parts of LV² and MU² divided respectively by p^(2ε) and p^(2η) sum to at most C. A share τ of log(C^p) on either side gives p≤max(h(K),3/τ) including the nonprincipal branch. Under the extra descent hypotheses a least counterexample must satisfy p|h(K).

**Argument**

Take a generator of the oriented ideal and prove integrality in Z&#91;√(−FG)&#93; using the reduction of its p-th power modulo 2. Expand its real and imaginary coordinates together and compute the common-prime valuations. Reduce their ratio in the norm-one group, separate the corrected prefactors from both prime-index factors, and compare their sum with C.

**Why it mattered in the search**

The two original powers give smaller summands of the same labels when p∤AB. A third power in C turns this into a smaller primitive Beal equality. The all-height support inequality excludes large p on its stated share range even when the permitted primes and all additional base supports vary.

**What this argument left unresolved**

For an unrestricted odd base the prefactors can give a smaller sum whose right side has only exponent one, or a p² correction can remain. The first valuations of both varying whole factors are not bounded by the class number or by existence of primitive divisors. Even right bases require the separate dyadic factorization.

**Sources cited in the record** · [S316](../sources/s301.md#s316) [S574](../sources/s526.md#s574)

[Catalogue entry](../../research/catalogue/part-07.md#an-exponent-bound-from-the-two-squarefree-parts) · [Related note](../../proofs/ComplementaryLehmerPowers.md) · [Computation (supporting steps)](../../scripts/verify_complementary_lehmer.py) · [Source record (JSON)](../records/complementary-lehmer-power-factors-of-a-primitive-sum.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md) — Proves the principal alternative with either parity of the summands, exact valuations at p, 2 and ramified primes, and the necessary and sufficient simultaneous power test. It gives both scoped bounds and treats the units in the smaller equality. General multiplicity remains uncontrolled.
- **Computation · support** · [verify_complementary_lehmer.py](../../scripts/verify_complementary_lehmer.py) — Certifies the primes 7974687379, 151279, 438589 and their sign, order and first valuation. The powered-prefactor control has orders and depths (62,3),(31,5),(62,1),(31,1) in one exact primitive norm. Neither control has both original summand powers.
  - p=31. All homogeneous coefficients of LV²+MU²; seven local-correction inputs; the full primitive Gaussian seed; a global CRT control with the first four primes 1 mod 124 and labels 3 and 5.
- **Reference** · [oskar-bordeaux.fr](<https://oskar-bordeaux.fr/handle/20.500.12278/166397>) — Bilu–Hanrot–Voutier supplies a primitive divisor for each of the two verified Lehmer pairs at index p&gt;30. It gives no first-valuation restriction of the required kind.
- **Reference** · [doi.org](<https://doi.org/10.1515/crll.2004.048>) — Mihăilescu’s consecutive powers theorem excludes one unit summand when C is itself a nonunit power of exponent at least three.

Recorded checks from the repository root

```sh
python3 -I -B scripts/verify_complementary_lehmer.py
```

</details>

**See also**

- [Do the squarefree parts of the two summands bound the exponent on an odd right base?](squares.md#right-exponent-from-two-squarefree-summand-parts)

<a name="complementary-lehmer-power-residues-at-the-right-base"></a>

### Must one of the two Lehmer factors fail its power test modulo the odd right base?

- **Setting** · A hypothetical primitive A^r+B^s=C^p in nonunit positive bases supplies its pairwise coprime terms, positive squarefree parts F,G of the summands and the complete prime factorization of C as mathematical data. The summand labels r,s are independently 4 or odd primes.
- **Additional condition** · Restrict to odd C and prime p≥5 on the right. Assume the oriented class in Q(√(−FG)) is principal. No further power in C, coprimality of p with AB, support restriction on C or least-height assumption is imposed.
- **Input** · The principal class gives L=Ff², M=Gg² coprime of opposite parity, C=L+M, and complementary integer factors V,U. The original summands are LV² and MU². Set ε=1&#91;p divides L&#93; and η=1&#91;p divides M&#93;. The two original labels are equivalent to powers of labels r,s on p^(2ε)L and p^(2η)M, together with powers of degrees d&#95;r=r/gcd(r,2), d&#95;s=s/gcd(s,2) on |V|/p^ε and |U|/p^η. [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#the-exact-power-test)

**Statement refuted**

For every such primitive norm candidate with both corrected prefactors carrying their prescribed labels and both original norm summands nonunit, at least one of |V|/p^ε and |U|/p^η fails to be a d&#95;r-th or d&#95;s-th power, respectively, in the unit group modulo C. The two global cofactor powers are the conclusion being tested for compatibility and are not input requirements on the control norms.

**How the test fails**

Reduce both binomial sums modulo L+M, remove the actual powered prefactors, and use the cyclic unit groups at every prime power of C. For the fixed global norm base 8+3125, compare the complete base test with the signed second factor modulo 11. A matrix of order dividing ten there covers a full progression of prime indices.

**Why it mattered in the search**

Uniform failure would force the oriented class of every actual equality on this odd-base branch to have order p, hence p would divide the class number at every height. A failure confined to a specified family gives this conclusion only for that family. Even right bases and varying class numbers remain.

**What this argument left unresolved**

The residue tests exclude principal candidates on specified bases, without forcing an obstructing prime power to occur on every actual C. Global cofactor powers, a computable cutoff from F,G alone, and the separate even-base branch remain unresolved.

**Possible sources in related files** · [S263](../sources/s226.md#s263) [S316](../sources/s301.md#s316) [S458](../sources/s451.md#s458) [S462](../sources/s451.md#s462) [S574](../sources/s526.md#s574)

[Catalogue entry](../../research/catalogue/part-07.md#lehmer-power-residues-at-the-right-base) · [Related note](../../proofs/ComplementaryLehmerPowers.md) · [Computation (supporting steps)](../../scripts/verify_lehmer_base_residues.py) · [Source record (JSON)](../records/complementary-lehmer-power-residues-at-the-right-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#the-exact-power-test) — Gives the integer expansions, the single possible p correction, and the common nonzero residue of the two factors at primes dividing C. It establishes the necessary global power conditions.
- **Counterexample · claim** · [LehmerBaseResidues.md](../../proofs/LehmerBaseResidues.md#a-fixed-base-with-passing-and-failing-indices) — This satisfies the refuted norm-candidate hypotheses, including both powered prefactors and the actual signs. The exact target power and the whole-base tests coexist with failure of the second integer summand to have its prescribed fifth power. It is not a Beal equality.
  - F=2, G=5, f=2, g=25, L=8=2³, M=3125=5⁵, C=3133=13·241 and p=67. The norm 8V²+3125U²=C^67 is primitive with positive nonunit terms. Both corrections are 1. The absolute factor residues are 1175=128³=200⁵ modulo all of C. But U≡4 modulo 11 is not a signed fifth power.
- **Written argument · claim** · [LehmerBaseResidues.md](../../proofs/LehmerBaseResidues.md) — Both tests pass on this same global base for every prime p≥7 with 3|p−1. For every prime p≡7 mod 60 the second factor fails globally. The general criterion also proves passage for varying distinct odd labels and unbounded suitable p on actual Gaussian norms.
- **Computation · support** · [verify_lehmer_base_residues.py](../../scripts/verify_lehmer_base_residues.py) — Checks the signed tests against direct powers, exact roots at p=67, both correction placements, the tied-prime case, and two genuine summand powers with exact original depths at 13 and 241 but an unequal global sum. The infinite progression has a written proof.
  - All units modulo q^v for q=3,5,7, v=1,2,3 and d=2,3,5,7. Complete moduli of the written controls, the base 3133 at p=13,47,67,241, the matrix modulo 11, and the Hensel control at index 47.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_lehmer_base_residues.py
```

</details>

**Uses**

- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)

**See also**

- [Do the squarefree parts of the two summands bound the exponent on an odd right base?](squares.md#right-exponent-from-two-squarefree-summand-parts)

<a name="height-base-divisors-from-complementary-lehmer-powers"></a>

### What divisors of the actual odd height base are forced when both uncorrected Lehmer factors are pth powers?

- **Setting** · Take a primitive positive equality X+Y=C^p with odd C&gt;1, p&gt;30 prime, a principal oriented quadratic class, and p∤XY. Put D=sf(XYC). Use its signed integer factors X=LV², Y=MU² and C=L+M.
- **Additional condition** · V=h^p and U=j^p over the integers. This follows if all outside-2D primes of p-indivisible depth on either summand lie on its prefactor. No height, small divisor, singleton support or condition p∤C is required.
- **Input** · Both Lehmer factors have an ordinary prime divisor for p&gt;30. All their ordinary prime divisors are at least 2p−1 and the two supports are disjoint. [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#prime-support-and-a-smaller-equality)

**Conclusion under these assumptions**

The full part of C supported on primes q at which h/j has order p modulo q equals C/(p^&#91;p|C&#93; gcd(C,|h−j|)) and exceeds √C/(2p^&#91;p|C&#93;)&gt;1. Every such q is 1 mod 2p. This part is a square if p&gt;P(D). With genuine companion labels r,s and a singleton on each uncorrected prefactor, both companions have off-characteristic witnesses and √C&gt;(2p−1)^max(r/gcd(2,r),s/gcd(2,s)).

**Argument**

Compute v&#95;q(V−U)=v&#95;q(C) for all q|C by a two-term recurrence. For q|h−j apply odd-prime lifting of the exponent, debiting exactly one p if p|C. The positive norm makes the two signed roots too short for their difference to account for the entire base. The ordinary Lehmer divisors and the two whole roots give the strict size bounds.

**Why it mattered in the search**

This puts a divisor of the necessary residue class on the same height base as the two companion witnesses in that allocation. If the base lacks this residue and p misses both summands, at least one obstructing prime is on a Lehmer factor, in its required split or inert class.

**What this argument left unresolved**

An order prime may grow with the base. Its Frobenius in the specified Frey comparison and a bound on p in terms of D remain open. A correction replaces the common unit by a ratio involving p, and an ordinary cofactor obstruction introduces its own scalar.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S263](../sources/s226.md#s263) [S316](../sources/s301.md#s316) [S332](../sources/s301.md#s332) [S574](../sources/s526.md#s574) [S686](../sources/s676.md#s686)

[Catalogue entry](../../research/catalogue/part-02.md#quadratic-descent-with-one-obstructing-prime-per-summand) · [Related note](../../proofs/DescendedLehmerObstructions.md) · [Lean (supporting steps)](../../lean/DescendedLehmerObstructions.lean) · [Computation (supporting steps)](../../scripts/verify_descended_lehmer_obstructions.py) · [Source record (JSON)](../records/height-base-divisors-from-complementary-lehmer-powers.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [DescendedLehmerObstructions.md](../../proofs/DescendedLehmerObstructions.md#an-order-prime-divisor-of-the-height-base) — Exact divisor with multiplicities for either sign of each cofactor, also at p|C. Gives a necessary residue on an actual divisor and the scope with arbitrary supports.
- **Written argument · support** · [DescendedLehmerObstructions.md](../../proofs/DescendedLehmerObstructions.md#allocation-on-the-actual-roots) — Both genuine labels, including fourth powers, determine the extra powers on the short roots. A characteristic correction changes the residue being lifted.
- **Lean · support** · [DescendedLehmerObstructions.lean](../../lean/DescendedLehmerObstructions.lean) `Beal.DescendedLehmerObstructions.cofactor_difference_numerator, Beal.DescendedLehmerObstructions.short_signed_roots` — Cleared cofactor subtraction and the strict inequality (h−j)²&lt;4C for signed integers with h²,j²&lt;C. The order and valuation arguments have written proofs.
- **Computation · support** · [verify_descended_lehmer_obstructions.py](../../scripts/verify_descended_lehmer_obstructions.py) — Checks the signed recurrence in 116 cases and the integer divisor formula at the exact products 211, 671 and 341. The LTE examples test the formula alone.
  - Coprime opposite-parity 1≤L,M≤12, p=5,7,11 with p∤sf(LM(L+M)); separate LTE examples (p,h,j)=(5,3,2),(5,7,2),(5,−7,3).

Recorded checks from the repository root

```sh
lean lean/DescendedLehmerObstructions.lean
python3 -B scripts/verify_descended_lehmer_obstructions.py
```

</details>

**Uses**

- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)

**Extends**

- [Can quadratic descent bound the height exponent when each summand has one obstructing prime?](squares.md#exponent-bound-after-quadratic-descent-with-one-obstruction-per-summand)

**See also**

- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](cubes.md#base-divisor-congruent-to-one-modulo-its-exponent)

<a name="height-base-frobenius-from-the-squarefree-parts"></a>

### Can the three powers force a forbidden Frobenius at a prime of the height base?

- **Setting** · Assume a primitive positive least-height equality X+Y=H in three nonunit whole powers, with independent reduced exponents, each 4 or an odd prime. Put D=sf(XYH). Take the least reduced exponent e(H) on the height. For e(H)=p prime write H=C^p. Include either parity of C, all support sizes, every ordering of the summands and p dividing any term or none.
- **Additional condition** · For the known order-prime product only, assume C odd, principal quadratic descent, p&gt;30, p∤XY and both signed Lehmer factors are pth powers. The resulting ratio of their integer roots specifies a primitive pth root of unity at each prime in the product. On this branch p∤XY and the collective multiplicity theorem supplies an off-characteristic companion witness. Its existence in other placements needs a separate argument.
- **Input** · At an actual odd q|C with q≡1 modulo p, the classical Frey Frobenius has its split sign and a unipotent parameter determined by the pth-power residue of 16X. Given a tame retained companion prime ℓ≠p, certain Frobenius classes at q are incompatible with the global representation and its Weil pairing. The same local and full-image argument applies at any eligible prime label. [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#can-the-two-companion-powers-force-a-forbidden-divisor)

**Unproved target**

There is a computable cutoff F(D) such that above it the actual three powers in any least-height equality supply a tame retained odd companion prime ℓ≠p and an actual odd q|C, q≡1 mod p, whose Frobenius is incompatible with the allowed global targets for that same height designation. This would rule out e(H)&gt;F(D).

**Route considered**

Compute both Tate digits at the actual height primes, using the same dyadic and q-adic orientations at even height. On the odd cofactor-power branch factor the entire ideal of h−ζ&#95;p j and apply global reciprocity for the Kummer character of 2. Compare the resulting sum, the two genuine root digits and the tame inertia digit with the perfect group on the actual Frey field.

**Why it mattered in the search**

This would give one bounded actual exponent for arbitrary counterexamples at fixed D, covering disjoint exponents and both height parities. Bounding a second term and excluding isolated equalities as D varies would remain.

**What this argument left unresolved**

The odd cofactor-power branch supplies both an actual order prime and a tame companion witness. Its abelian reciprocity relation has a complementary sum at primes outside XYH and supplies no conflicting target matrix on C. In the remaining placements the norm alone need not supply an order prime, and a sole odd witness at p is not tame. No cutoff on the height exponent in terms of D follows.

**Possible sources in related files** · [S089](../sources/s076.md#s089) [S099](../sources/s076.md#s099) [S137](../sources/s076.md#s137) [S157](../sources/s151.md#s157) [S211](../sources/s151.md#s211) [S263](../sources/s226.md#s263) [S331](../sources/s301.md#s331) [S332](../sources/s301.md#s332) [S453](../sources/s451.md#s453) [S457](../sources/s451.md#s457) [S458](../sources/s451.md#s458) [S459](../sources/s451.md#s459) [S462](../sources/s451.md#s462) [S463](../sources/s451.md#s463) [S464](../sources/s451.md#s464) [S466](../sources/s451.md#s466) [S574](../sources/s526.md#s574) [S590](../sources/s526.md#s590) [S612](../sources/s601.md#s612) [S618](../sources/s601.md#s618) [S686](../sources/s676.md#s686) [S725](../sources/s676.md#s725) [S727](../sources/s676.md#s727) [S728](../sources/s676.md#s728) [S768](../sources/s751.md#s768) [S774](../sources/s751.md#s774) [S837](../sources/s826.md#s837)

[Catalogue entry](../../research/catalogue/part-02.md#frobenius-at-the-actual-primes-of-the-height-base) · [Related note](../../proofs/DescendedLehmerObstructions.md) · [Source record (JSON)](../records/height-base-frobenius-from-the-squarefree-parts.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · support** · [DescendedLehmerObstructions.md](../../proofs/DescendedLehmerObstructions.md#an-order-prime-divisor-of-the-height-base) — On the uncorrected odd principal branch with two signed pth-power factors, the actual order-prime product exceeds √C/(2p^&#91;p|C&#93;). This supplies residue one modulo p at its primes. No forbidden Frobenius is established there.
- **Written argument · support** · [LehmerBaseResidues.md](../../proofs/LehmerBaseResidues.md#signed-criterion) — At odd principal height the norm gives a single explicit residue for both signed Lehmer factors modulo the whole C, including characteristic corrections to the adjusted factors.
- **Written argument · support** · [QuadraticPowerDescent.md](../../proofs/QuadraticPowerDescent.md#even-right-base) — For even C the two primes over 2 split and the factor ideal has a specified dyadic correction. One of the two places above each odd q|C divides the norm element.
- **Written argument · support** · [FreyWitnessFrobenius.md](../../proofs/FreyWitnessFrobenius.md#forcing-the-incompatibility-for-every-target) — The excluded primes at a given designation come from incompatible local actions for every possible target. Their positive density does not locate one on C.
- **Written argument · support** · [HeightBaseFrobenius.md](../../proofs/HeightBaseFrobenius.md#what-the-witness-comparison-would-require) — Uses the two exact local digits, the oriented global product relation and the perfect determinant kernel. It separates the guaranteed witness on the cofactor-power branch from the target action still needed at that actual divisor. The linked proved records give the uniform arguments and replays.

</details>

**Uses**

- [What divisors of the actual odd height base are forced when both uncorrected Lehmer factors are pth powers?](lehmer.md#height-base-divisors-from-complementary-lehmer-powers)
- [Which primes can a retained odd prime forbid from dividing a designated power base?](witness.md#frey-forbidden-base-divisors)

**Extends**

- [Can the three powers force a forbidden prime to divide a base?](witness.md#force-forbidden-base-divisor)

**See also**

- [Can quadratic descent bound the height exponent when each summand has one obstructing prime?](squares.md#exponent-bound-after-quadratic-descent-with-one-obstruction-per-summand)
- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](cubes.md#base-divisor-congruent-to-one-modulo-its-exponent)

<a name="singleton-lehmer-depths-at-the-height-exponent"></a>

### How do the two obstructing prime depths constrain each other at the characteristic p of the same norm?

- **Setting** · Let X+Y=C^p be a primitive positive norm with odd C&gt;1, p&gt;30 prime, p∤D=sf(XYC) and a principal oriented quadratic class. On X=LV² and Y=MU² take the signed adjusted cofactors Z&#42;=V/p^&#91;p|L&#93;, U/p^&#91;p|M&#93;. Their prime depths are unrestricted in the general identity.
- **Additional condition** · For the prime-size conclusion each summand has one prime outside 2D of p-indivisible depth, p divides XYC and exactly one of those two primes is on its adjusted cofactor. Both genuine companion labels can vary. The residue identities allow arbitrary supports.
- **Input** · Every prime ℓ of either adjusted cofactor is outside 2pD and satisfies ℓ≡(−FG/ℓ) mod 2p, F=sf(X), G=sf(Y). [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#prime-support-and-a-smaller-equality)

**Conclusion under these assumptions**

For each side let B&#95;T be the sum of v&#95;ℓ(|Z&#42;|)(ℓ²−1)/p mod p over its cofactor primes and Q&#95;p the Fermat quotient. If p∤C, C Q&#95;p(C)=L B&#95;X+M B&#95;Y mod p. If p|XY, both B's equal Q&#95;p(C); if p|C, both equal Q&#95;p(4L). In the stated singleton case the lone cofactor obstruction q satisfies q≡(−FG/q) mod 2p² and q≥2p²−1. With two cofactor obstructions at p|XYC the two lifts of their signs modulo 2p² either both hold or both fail, and the weighted residues agree.

**Argument**

Linearize the squares of the prime factors modulo p². At a corrected prefactor the entire depth at p is even and at least two. Evaluate both signed adjusted binomials modulo p² on those same parameters. At p|C use their common residue modulo C. The independent root on each summand requires its cofactor depths to be multiples of e/gcd(e,2).

**Why it mattered in the search**

A singleton equal to p on one term strengthens the necessary order congruence on an ordinary obstruction on the other cofactor. This holds at every height and allows unbounded additional prime support of p-divisible depth.

**What this argument left unresolved**

The congruence gives no upper bound for the moving cofactor primes or for p. The identities still allow a common nonzero residue and supply no upper bound when both cofactor obstructions vary.

**Possible sources in related files** · [S137](../sources/s076.md#s137) [S263](../sources/s226.md#s263) [S316](../sources/s301.md#s316) [S332](../sources/s301.md#s332) [S574](../sources/s526.md#s574) [S686](../sources/s676.md#s686)

[Catalogue entry](../../research/catalogue/part-02.md#quadratic-descent-with-one-obstructing-prime-per-summand) · [Related note](../../proofs/DescendedLehmerObstructions.md) · [Lean (supporting steps)](../../lean/DescendedLehmerObstructions.lean) · [Computation (supporting steps)](../../scripts/verify_descended_lehmer_obstructions.py) · [Source record (JSON)](../records/singleton-lehmer-depths-at-the-height-exponent.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [DescendedLehmerObstructions.md](../../proofs/DescendedLehmerObstructions.md#the-two-obstructing-depths-at-the-characteristic) — Both corrected orientations, p on the height base, p away from the equality, and the multiplicity-weighted formula for any number of primes. Each divergent prime size is conditional on its actual factor allocation.
- **Lean · support** · [DescendedLehmerObstructions.lean](../../lean/DescendedLehmerObstructions.lean) `Beal.DescendedLehmerObstructions.first_order_identities` — Ring identities for multiplication of the squared units and the linear combination from the norm. Coefficient valuations and the finite-field conclusions use the written argument.
- **Computation · support** · [verify_descended_lehmer_obstructions.py](../../scripts/verify_descended_lehmer_obstructions.py) — Checks both signed expansions, correction transitions, local orders, full weighted residues and representatives modulo p². These norm controls carry no presumption that both original summands are higher powers.
  - All 116 coprime opposite-parity L,M≤12 at p=5,7,11 with p∤sf(LM(L+M)); p=7 on either prefactor to depths 14,12,2 with other prefactor 8, and (L,M)=(8,41) with 49|C.

Recorded checks from the repository root

```sh
lean lean/DescendedLehmerObstructions.lean
python3 -B scripts/verify_descended_lehmer_obstructions.py
```

</details>

**Uses**

- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)

**Extends**

- [Can quadratic descent bound the height exponent when each summand has one obstructing prime?](squares.md#exponent-bound-after-quadratic-descent-with-one-obstruction-per-summand)

**See also**

- [How large must the obstructing prime products on both companions be at a common removed prime?](squares.md#both-companion-prime-products-at-a-removed-prime)

<a name="an-odd-prime-forced-to-divide-the-even-base"></a>

### Must the square-free odd part of an even base contain a prime of prescribed residue order?

- **Setting** · Fix distinct d,e≥7, let |B|=2^kL^m with L odd square-free and gcd(m,2de)=1 in a primitive signed equality.
- **Additional condition** · Take p beyond the effective pair-dependent cutoff.

**Conclusion under these assumptions**

Some prime ℓ dividing L outside dep satisfies p dividing ℓ^{f&#95;ℓ}−1, where f&#95;ℓ is its residue degree in the real coefficient field.

**Argument**

Track the two possible extension directions and ramification of the Frey representation when the lattice changes.

**Why it mattered in the search**

This forces an actual divisor and excludes middle bases whose every odd divisor misses the stated residue condition.

**What this argument left unresolved**

The existence of a qualifying divisor is compatible with unbounded middle bases. For arbitrary multiplicities the proof needs residual reducibility.

**Possible sources in related files** · [S096](../sources/s076.md#s096) [S103](../sources/s076.md#s103) [S104](../sources/s076.md#s104) [S138](../sources/s076.md#s138) [S249](../sources/s226.md#s249) [S256](../sources/s226.md#s256) [S542](../sources/s526.md#s542) [S782](../sources/s751.md#s782) [S798](../sources/s751.md#s798)

[Catalogue entry](../../research/catalogue/part-10.md#an-odd-prime-forced-to-divide-the-even-base) · [Related note](../../proofs/EisensteinSupport.md) · [Source record (JSON)](../records/an-odd-prime-forced-to-divide-the-even-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [EisensteinSupport.md](../../proofs/EisensteinSupport.md) — Some prime ℓ dividing L outside dep satisfies p dividing ℓ^{f&#95;ℓ}−1, where f&#95;ℓ is its residue degree in the real coefficient field.

</details>

<a name="signed-lehmer-power-classes-modulo-the-right-base"></a>

### Which unit classes modulo the actual right base test the two prescribed Lehmer powers?

- **Setting** · A positive primitive three-power equality gives squarefree parts F,G, actual independent summand labels r,s (4 or odd primes) and its right base C. From a principal norm candidate use the same nonzero factors and the actual signs of the binomial integers V,U.
- **Additional condition** · C is odd, p≥5 is the right prime label, and the oriented class in Q(√(−FG)) is principal. Repetitions of prime labels are allowed. For the candidate version assume both corrected prefactors carry their prescribed labels; the two full integer cofactor powers are tested.
- **Input** · C=L+M with coprime L=Ff², M=Gg²; the norm terms are LV² and MU². With c&#95;L=p if p|L and 1 otherwise, and c&#95;M defined analogously, the corrected prefactors c&#95;L²L and c&#95;M²M are r-th and s-th powers in an equality. Both corrections are units modulo C. [ComplementaryLehmerPowers.md](../../proofs/ComplementaryLehmerPowers.md#the-exact-power-test)

**Conclusion under these assumptions**

Let Γ=(Z/CZ)×, d&#95;e=e/gcd(e,2), k=(p−1)/2. The two absolute adjusted factors are powers of the prescribed degrees in Γ exactly when sgn(V)·2^(p−1)c&#95;L^(−p) lies in Γ^d&#95;r and sgn(U)·(−1)^k·2^(p−1)c&#95;M^(−p) lies in Γ^d&#95;s. On an uncorrected odd-labelled side e this is equivalent to e|p−1 or 2∈Γ^e. The criterion holds at the full prime powers of C, including primes equal to p,r or s. For each choice of r,s it admits primitive norms with nonunit powered prefactors for unbounded p.

**Argument**

Both binomial sums reduce to 2^(p−1)L^k modulo C. Substitute the actual prefactor powers using −M≡L and 2k+1=p. Apply cyclicity locally and CRT with the fixed global signs. Use powered coprime squares to obtain a square root of −1 on their entire sum, and choose prime indices 1 modulo every odd companion label.

**Why it mattered in the search**

If 2 fails the appropriate power condition on a supplied prime power of C on an uncorrected odd side, then its label must divide p−1 in the principal case. With two odd labels, a defect for both labels and neither dividing p−1 rules out the principal case regardless of the correction position. An actual equality then requires p to divide the class number. The universal norm-candidate failure claim is refuted.

**What this argument left unresolved**

A fixed obstructing prime need not divide a given C. Whole-base passage leaves both global integer power requirements to be tested. The cutoff in terms of F,G and the restrictions for even C retain their earlier scope.

**Sources cited in the record** · [S458](../sources/s451.md#s458) [S462](../sources/s451.md#s462)

[Catalogue entry](../../research/catalogue/part-07.md#lehmer-power-residues-at-the-right-base) · [Related note](../../proofs/LehmerBaseResidues.md) · [Computation (supporting steps)](../../scripts/verify_lehmer_base_residues.py) · [Source record (JSON)](../records/signed-lehmer-power-classes-modulo-the-right-base.json) · [Index](../CLAIMS.md)

<details>
<summary>Evidence, sources and exact scope</summary>

- **Written argument · claim** · [LehmerBaseResidues.md](../../proofs/LehmerBaseResidues.md) — Proves the full unit-class equivalence and its consequences, including the q² test at q equal to the power degree. Separates ordinary congruences from the specific signed norm data and proves simultaneous passage across varying labels.
- **Computation · support** · [verify_lehmer_base_residues.py](../../scripts/verify_lehmer_base_residues.py) — Checks prime-to-degree and equal-prime tests against enumeration, both corrections, actual fourth-power signs, full-base roots at p=67, the matrix period and the raw-congruence lift at p=47. No unbounded class is inferred by enumeration.
  - All units modulo 3,5,7 to depths 1,2,3, degrees 2,3,5,7, and the complete moduli 33, 375, 341 and 3133 in the controls.
- **Reference** · [kconrad.math.uconn.edu](<https://kconrad.math.uconn.edu/blurbs/gradnumthy/primepowerunitsandGLnQ.pdf>) — Conrad, Theorem 1.1 and Appendix A, give cyclicity of units modulo each odd prime power.
- **Reference** · [kskedlaya.org](<https://kskedlaya.org/18.785/dirichlet.pdf>) — Dirichlet’s theorem provides unbounded primes in the specified reduced progression. The norm and its entire right modulus are constructed separately.

Recorded checks from the repository root

```sh
python3 -B scripts/verify_lehmer_base_residues.py
```

</details>

**Uses**

- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)

**Refutes**

- [Must one of the two Lehmer factors fail its power test modulo the odd right base?](lehmer.md#complementary-lehmer-power-residues-at-the-right-base)
