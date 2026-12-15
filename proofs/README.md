# Proof notes by topic

[Overview](../README.md) · [Notation](../research/NOTATION.md) · [Results by question](../research/CLAIMS.md) · [Credits](../research/CONTEXT.md)

Each title opens a mathematical note. The second link gives one question the note addresses or an argument that cites it. Some notes cover several steps. A use as background does not establish every claim in a note.

For a first example, try the [equation with coefficient 71](QuarticRankThree.md). For rational abc, start with [the five tests](AbcVanishing.md).

- [The search for a global bound](#notes-strategy)
- [Rational abc and power factors](#notes-abc)
- [Polynomial tests and divisibility](#notes-polynomials)
- [Fourth powers and trace fields](#notes-quartic)
- [Small twists and paired descents](#notes-descent)
- [Fixed exponent patterns](#notes-signatures)
- [Curves for the (3, 5, p) equation](#notes-curves)
- [Frey curves and modular comparisons](#notes-modular)
- [Division fields and marked points](#notes-division)
- [Witness primes and failures of detection](#notes-witness)
- [Radicals and prime support](#notes-support)
- [Remainders and companion powers](#notes-remainders)
- [Gaps between powers](#notes-gaps)
- [Squares and fourth powers](#notes-squares)
- [Cubes, partitions and halving](#notes-cubes)
- [Binomial factors and missing roots](#notes-binomial)
- [Trace units and conjugates](#notes-traces)
- [Cubic units and ramification](#notes-cubic-units)
- [Ratios modulo the cubic denominator](#notes-cubic-residues)
- [The exponent 23 calculation](#notes-phase)
- [Covers, conics and rational points](#notes-covers)
- [Congruences and reciprocity](#notes-congruences)
- [Lehmer sequences and primitive divisors](#notes-lehmer)
- [Lattices, inverses and carries](#notes-lattices)
- [Additional notes and historical reviews](#notes-background)

<a name="notes-strategy"></a>

## The search for a global bound

A primitive counterexample would give coprime positive X + Y = H. The aim was to force H into an existing verified range. The search and unit tables are external inputs. The archive applies filters and compares the resulting thresholds.

[All questions in this topic](../research/results/strategy.md)

- [Comparing our reductions with the proof of Beal](BealComparison.md) · [Statement and scope](../research/results/strategy.md#beal-statement-and-height-comparison)
- [Bounded radical quality when all three pairs fail](BoundedRadicalQuality.md) · [Statement and scope](../research/results/strategy.md#fifth-power-height-exclusion-when-all-three-pairs-fail)
- [What reaches the full Beal conjecture?](FullConjecture.md) · [Statement and scope](../research/results/strategy.md#height-and-radical)
- [Can a least primitive solution descend by changing the isolated power?](LeastHeightDescent.md) · [Statement and scope](../research/results/strategy.md#larger-primitive-equality-in-the-same-finite-prime-family)
- [A specified radical at the largest exponent](PowerRadicals.md) · [Statement and scope](../research/results/strategy.md#specified-radicals-at-the-largest-exponent)
- [Counting primitive three-power sums by height](PrimitiveEqualityCount.md) · [Statement and scope](../research/results/strategy.md#counting-diagonal-sums-on-prime-support)
- [Can a primitive equality generate others by multiplying its two terms?](PrimitivePowerAmplification.md) · [Statement and scope](../research/results/strategy.md#primitive-counterexample-amplification)
- [Which products of the specified radicals are unramified at the largest exponent?](RadicalInertia.md) · [Statement and scope](../research/results/strategy.md#an-unramified-extension-at-a-repeated-largest-exponent)
- [Testing all three choices of exponent](RadicalOrientations.md) · [Statement and scope](../research/results/strategy.md#three-designated-exponents)

<a name="notes-abc"></a>

## Rational abc and power factors

For the bounds based on Alpöge, Anonymous and Claude’s project 11, compare a direct substitution with two changes to the proof. We first reduce the number of variables and then share a denominator relation across five tests. The probe calculation separately studies OpenAI’s method. The spectral estimate was developed after the Beal proof. Its local weights and the Witt transport have different hypotheses.

[All questions in this topic](../research/results/abc.md)

- [Applying the rational abc statement to every reduced signature](AbcExplicit.md) · [Statement and scope](../research/results/abc.md#rational-abc-cutoff-for-beal)
- [Eight variables for the three exact powers](AbcPowerSlots.md) · [Statement and scope](../research/results/abc.md#eight-variables-for-three-powers)
- [What the one-target abc argument costs for Beal](AbcProbeBudget.md) · [Statement and scope](../research/results/abc.md#effective-abc-at-the-beal-search-threshold)
- [A shared Bézout relation in the rational vanishing argument](AbcVanishing.md) · [Statement and scope](../research/results/abc.md#shared-bezout-for-rational-vanishing)
- [Three applications of Siegel bound the largest exponent](CoupledSiegel.md) · [Statement and scope](../research/results/abc.md#coupled-siegel-exponent-bounds)
- [Sharing the local costs in the three Siegel estimates](JointSiegel.md) · [Statement and scope](../research/results/abc.md#shared-local-siegel-cost)
- [Effective Mordell for the binomial units and the quartic descent](MordellUnits.md) · [Statement and scope](../research/results/abc.md#least-largest-base-prime-at-positive-radical-exponent)
- [Ordinary tests and three power factors](OrdinaryTest.md) · [Statement and scope](../research/results/abc.md#height-for-three-power-factors)
- [Spectral losses for three power factors](SpectralFactors.md) · [Statement and scope](../research/results/abc.md#spectral-loss-for-three-power-factors)
- [Clearing a polynomial in Witt ratios](WittTransport.md) · [Statement and scope](../research/results/abc.md#witt-ratio-polynomial-clearance)

<a name="notes-polynomials"></a>

## Polynomial tests and divisibility

A divisibility condition can force large coefficients in an auxiliary polynomial. These calculations ask what the specified tests cost. A lower bound for one class of tests leaves other auxiliary spaces available.

[All questions in this topic](../research/results/polynomials.md)

- [One auxiliary polynomial with three simultaneous divisibilities](AuxiliaryDivisibility.md) · [Statement and scope](../research/results/polynomials.md#degree-cost-of-three-coordinate-divisibilities)
- [Cube factors and the first Wronskian layer](CubeWronskian.md) · [Statement and scope](../research/results/polynomials.md#cube-factors-on-the-first-wronskian-layer)
- [Mixing weights at one power equality](MixedContact.md) · [Statement and scope](../research/results/polynomials.md#mixed-weights-and-transverse-orders)
- [Arithmetic derivatives of three exact powers](PowerWronskian.md) · [Statement and scope](../research/results/polynomials.md#why-the-derivative-product-does-not-bound-the-height)
- [Three simultaneous divisibilities in every degree](ThreeContact.md) · [Statement and scope](../research/results/polynomials.md#three-divisibilities-in-every-degree)
- [Large prime coordinates on Wronskian layers](WronskianLifts.md) · [Statement and scope](../research/results/polynomials.md#large-prime-lifts-on-wronskian-layers)

<a name="notes-quartic"></a>

## Fourth powers and trace fields

In V⁴ + WY² = Zᵐ, W records a squarefree part. Put back the requirement that WY² is itself a higher power only when a result calls for it. The trace and local tests below explain the choice of fields for the subsequent descents.

[All questions in this topic](../research/results/quartic.md)

- [Testing the unit vector at the exponent prime](QuarticExponentPlace.md) · [Statement and scope](../research/results/quartic.md#unit-vectors-at-the-quartic-exponent-prime)
- [Which coefficient keeps a prime of depth two modulo four?](QuarticInertia.md) · [Statement and scope](../research/results/quartic.md#odd-target-bound-from-a-cube-and-a-square)
- [A double logarithm from opposite quartic factors](QuarticPairs.md) · [Statement and scope](../research/results/quartic.md#double-log-height-from-opposite-quartic-factors)
- [How much can a split prime exclude?](QuarticProjectionBounds.md) · [Statement and scope](../research/results/quartic.md#size-of-the-split-prime-trace-test)
- [One outside prime can supply all the tested characters](QuarticRay.md) · [Statement and scope](../research/results/quartic.md#one-outside-prime-for-quartic-characters)
- [A forced prime in the square part of a quartic sum](QuarticSupport.md) · [Statement and scope](../research/results/quartic.md#forced-outside-prime-in-nine-quartic-fields)
- [The trace field for a missing quadratic root](QuarticTraceField.md) · [Statement and scope](../research/results/quartic.md#quartic-height-from-the-squarefree-part)
- [A perfect power in the quartic trace field](QuarticTracePower.md) · [Statement and scope](../research/results/quartic.md#perfect-powers-in-nine-quartic-trace-fields)
- [The square relation in the quartic trace field](QuarticTraceSquares.md) · [Statement and scope](../research/results/quartic.md#local-tests-for-a-square-dickson-trace)
- [Restrictions on the signs of quartic traces](QuarticTraceSupport.md) · [Statement and scope](../research/results/quartic.md#prime-classes-in-even-quartic-sums)
- [A unit test in a fixed real trace field](QuarticTraceUnits.md) · [Statement and scope](../research/results/quartic.md#unit-obstruction-in-even-quartic-sums)
- [Counting septic triples by divided differences](QuarticUniform.md) · [Statement and scope](../research/results/quartic.md#dyadic-divided-differences-for-septic-traces)

<a name="notes-descent"></a>

## Small twists and paired descents

Follow the restrictions on W, the parity of Z and the distinction between a rank bound and an exact classification. The calculations at 31 and 71 treat arbitrary positive Y. The paired tests ask whether both elliptic curves can accommodate the same trace.

[All questions in this topic](../research/results/descent.md)

- [Two quintic exclusions by elliptic Chabauty](QuarticChabauty.md) · [Statement and scope](../research/results/descent.md#rank-one-in-two-quintic-trace-fields)
- [Detecting companions on the two septic curves](QuarticCompanions.md) · [Statement and scope](../research/results/descent.md#detecting-companions-on-the-septic-quotients)
- [Global directions in the four quintic trace fields](QuarticDescent.md) · [Statement and scope](../research/results/descent.md#chabauty-on-quintic-trace-curves)
- [Dyadic descent settles the septic trace at 127](QuarticDyadic.md) · [Statement and scope](../research/results/descent.md#dyadic-descent-at-127)
- [A paired Cassels test for a first septic trace](QuarticJointLift.md) · [Statement and scope](../research/results/descent.md#paired-cassels-test-for-septic-traces)
- [One forced class on both septic curves](QuarticKummer.md) · [Statement and scope](../research/results/descent.md#one-forced-class-on-both-septic-curves)
- [Which companions can test both septic curves?](QuarticLocalPair.md) · [Statement and scope](../research/results/descent.md#common-local-images-for-the-paired-descent)
- [Primitive quintic sums at 31 and 71](QuarticRankThree.md) · [Statement and scope](../research/results/descent.md#primitive-quintic-sums-at-31-and-71)
- [Four local coordinates on septic trace curves](QuarticSecond.md) · [Statement and scope](../research/results/descent.md#eight-septic-cover-searches)
- [Two elliptic quotients in the five septic trace fields](QuarticSeptic.md) · [Statement and scope](../research/results/descent.md#integration-of-ramified-logarithm-series)

<a name="notes-signatures"></a>

## Fixed exponent patterns

A signature lists the three exponents in the order used in that equation. Several notes allow signs or a coefficient. A second-case result concerns divisibility by the exponent prime and need not exclude every solution. Keep the exceptional primes and density statements separate.

[All questions in this topic](../research/results/signatures.md)

- [Beal Signature $(11, 11, p)$: Unconditional Reduction to CM and All-Prime Exclusion of $p \mid c$](ElevenElevenPCMAndSecondCase.md) · [Statement and scope](../research/results/signatures.md#eleven-eleven-p-cm-reduction-and-all-prime-second-case)
- [Unconditional $4 \mid ab$ for Beal's Signature $(11, 11, n)$ ($a^{11} + b^{11} = c^n$)](ElevenElevenPTwist.md) · [Statement and scope](../research/results/signatures.md#four-divides-ab-for-11-11-n)
- [Unconditional $4\mid ab$ and level-400 elimination for $a^5+b^5=c^n$](FiveFivePTwist.md) · [Statement and scope](../research/results/signatures.md#four-divides-ab-for-five-five-p)
- [Unconditional Exclusion of `2 ‖ ab` for `a^{19} + b^{19} = d c^p` and `a^{19} + b^{19} = c^n`](NineteenNineteenNTwoAdic.md) · [Statement and scope](../research/results/signatures.md#nineteen-nineteen-n-two-adic-exclusion)
- [Prime-density exclusions for the second case of $a^2+b^3=c^p$](SecondCase23pDensity.md) · [Statement and scope](../research/results/signatures.md#second-case-density-for-2-3-p-and-3-4-p)
- [Density-one exclusion of the second case of $a^3+b^3=c^p$](SecondCase33pDensity.md) · [Statement and scope](../research/results/signatures.md#second-case-density-one-for-two-cubes)
- [Excluding $p\mid c$ and the full second case for two cubes and $(2,3,p)$](SecondCaseCDensity.md) · [Statement and scope](../research/results/signatures.md#full-second-case-density-for-two-cubes-and-2-3-p)
- [Beal (7, 7, p): Unconditional All-Prime Exclusion of p | c via Kraus's Hyperelliptic Jacobian](SevenSevenPAllPrimes.md) · [Statement and scope](../research/results/signatures.md#all-prime-p-nmid-c-for-7-7-p)
- [Local dichotomy and second-case exclusions for $a^7+b^7=c^p$](SevenSevenPSecondCase.md) · [Statement and scope](../research/results/signatures.md#local-dichotomy-and-second-case-for-seven-seven-p)
- [Beal (7, 7, n): Unconditional 4 | ab and Full Density-1 Exclusion of p | c](SevenSevenPUpgrade.md) · [Statement and scope](../research/results/signatures.md#unconditional-four-divides-ab-and-p-nmid-c-for-7-7-p)
- [Beal (13, 13, n): Unconditional 4 | ab, 2 ∤ c, Elimination of E_{1,1}, and Density-1 Second-Case Exclusion](ThirteenThirteenP.md) · [Statement and scope](../research/results/signatures.md#four-divides-ab-and-second-case-for-13-13-p)
- [Unconditional Second-Case Exclusions for Beal Signature $(3, 5, p)$: Class `(E)` ($30 \mid Z$), Class `(S)` Inert and $49 \bmod 60$ Upgrades, and Class `(Z)` Prime-Divisor Structure](ThreeFivePExtended.md) · [Statement and scope](../research/results/signatures.md#three-five-p-class-e-s-z-exclusions)
- [Second-Case Exclusions for Beal $(3, 5, p)$ ($X^5 + Y^3 = Z^p$) Away from $30 \mid Z$](ThreeFivePSecondCase.md) · [Statement and scope](../research/results/signatures.md#second-case-exclusions-for-3-5-p)
- [Beal Signature $(3, 4, p)$: Unconditional Symplectic, Mod-2/Mod-3/Sturm, and Second-Case Sign-Pinning Exclusions](ThreeFourPSymplecticSecondCase.md) · [Statement and scope](../research/results/signatures.md#three-four-p-symplectic-and-second-case-exclusions)

<a name="notes-curves"></a>

## Curves for the (3, 5, p) equation

A modular restriction can leave a curve whose rational points still have to be determined. At 11, 19 and 31 the roles of the curve, the rank calculation and the local exclusion differ. The proof directory also lists intermediate constructions.

[All questions in this topic](../research/results/curves.md)

- [Excluding the $(3,5,11)$ branch with $3\mid BC$ and $5\mid AC$](CuspExclusion.md) · [Statement and scope](../research/results/curves.md#three-five-eleven-divisibility-branch)
- [An exponent-19 solution would force Jacobian rank at least three](CuspLog19.md) · [Statement and scope](../research/results/curves.md#rank-required-at-exponent-nineteen)
- [A primitive solution at exponent 31 would force rank at least four](CuspLog31.md) · [Statement and scope](../research/results/curves.md#rank-required-at-exponent-thirty-one)
- [A ray-class test for the level-31 descent](Dyadic31.md) · [Used in an argument](../research/results/curves.md#rank-required-at-exponent-thirty-one)
- [An effective exponent bound for an even base with one odd prime divisor](JointCuspRunge.md) · [Statement and scope](../research/results/curves.md#joint-covers-for-an-even-base-with-one-odd-prime-divisor)
- [The middle Selmer dimension at exponent 19](MiddleReciprocity19.md) · [Used in an argument](../research/results/curves.md#rank-required-at-exponent-nineteen)
- [Class number one and the restricted exponent-19 branch](TorusClass19.md) · [Statement and scope](../research/results/curves.md#three-five-nineteen-divisibility-branch)
- [When the exponent must divide the right-hand base](VaryingPrime.md) · [Statement and scope](../research/results/curves.md#density-of-the-forced-right-divisibility)
- [Retained witnesses through exponent $3510$](WitnessThrough3510.md) · [Statement and scope](../research/results/curves.md#retained-witness-through-exponent-3510)

<a name="notes-modular"></a>

## Frey curves and modular comparisons

The idea is to attach an elliptic curve to a hypothetical equality and compare its reductions with those of reference curves. Check where modularity, a fixed exponent or a local hypothesis enters the argument.

[All questions in this topic](../research/results/modular.md)

- [A conductor test with three varying exponents](AdaptedFrey.md) · [Statement and scope](../research/results/modular.md#finiteness-with-fixed-primes-in-the-cube-free-and-squarefree-parts)
- [When the only retained odd prime is the exponent](DiagonalFreyPrime.md) · [Statement and scope](../research/results/modular.md#mutual-congruences-for-two-singleton-edge-labels)
- [No real isogeny for the direct companion curve](DirectCompanionIsogeny.md) · [Statement and scope](../research/results/modular.md#conjugate-residual-comparisons-on-the-direct-companion-chart)
- [A finite list of rational Frey comparisons](FixedFreyTargets.md) · [Statement and scope](../research/results/modular.md#omitted-primes-in-a-bounded-conductor-frey-comparison)
- [Signed conductor tests and descent to the rationals](FreyConductorCoverage.md) · [Statement and scope](../research/results/modular.md#conductor-tests-for-varying-exponents)
- [Marked unit pairs on cyclic quotients of the Frey curve](FreyIsogenyUnitPairs.md) · [Statement and scope](../research/results/modular.md#full-products-of-the-marked-isogeny-parameters)
- [The largest discriminant among the three Frey quotients](FreyQuotientSize.md) · [Statement and scope](../research/results/modular.md#largest-discriminant-of-the-three-frey-quotients)
- [Congruence primes at the Frey curve's exact level](FullLevelFreyCongruences.md) · [Statement and scope](../research/results/modular.md#full-level-frey-congruence-primes)
- [A bound on the exponent of the even base](HilbertSources.md) · [Statement and scope](../research/results/modular.md#a-bound-for-the-exponent-on-the-even-base)
- [Two left exponents on the same Frey curve](JointFreyComparisons.md) · [Statement and scope](../research/results/modular.md#what-the-two-modular-comparisons-exclude)
- [When 15 divides the cubic base](Level135.md) · [Statement and scope](../research/results/modular.md#level-135-quintic-base-restrictions)
- [The even exponent in the classical modular degree](ModularDegree.md) · [Statement and scope](../research/results/modular.md#exponent-labels-in-one-modular-degree)
- [Bounding the even exponent when neither outside prime divides its own base](ModularityBridge.md) · [Statement and scope](../research/results/modular.md#pure-power-of-two-middle-base)
- [One odd prime surviving level lowering](SingleFreyPrime.md) · [Statement and scope](../research/results/modular.md#one-exceptional-prime-in-the-first-base)
- [How much of the even base can lie at the forced toric places?](ToricIsogenyHeight.md) · [Statement and scope](../research/results/modular.md#a-height-bound-when-all-three-exponents-divide-the-even-base)
- [Two Frey curves at a prime of the target](TwoFreyTargetPrimes.md) · [Statement and scope](../research/results/modular.md#bounded-exponent-dividing-the-cubic-target)
- [Whole-space exclusions for two left exponents](WholeFreySpaces.md) · [Statement and scope](../research/results/modular.md#exclusions-from-entire-spaces-of-modular-forms)

<a name="notes-division"></a>

## Division fields and marked points

These arguments use field extensions obtained by taking torsion points or dividing a distinguished point. The arithmetic of a particular point can impose stronger restrictions than the existence of the field alone.

[All questions in this topic](../research/results/division.md)

- [Bounding the exponent on a companion that contains a retained prime](CompanionExponent.md) · [Used in an argument](../research/results/division.md#companion-exponent-at-the-characteristic-prime)
- [Common division fields of the classical Frey curve](FreyDivisionFields.md) · [Statement and scope](../research/results/division.md#common-exponent-of-multiplicities-outside-two-and-three)
- [Higher class-group quotients on Yao’s curves](HigherYaoQuotients.md) · [Statement and scope](../research/results/division.md#norm-descent-to-untwisted-yao-torsion-fields)
- [Height and discriminant of a lift of a primitive power sum](LiftedPointHeight.md) · [Statement and scope](../research/results/division.md#what-the-field-of-a-lifted-point-controls)
- [Which primes can dominate the even base?](MarkedComponentHeight.md) · [Statement and scope](../research/results/division.md#which-primes-can-dominate-a-squarefree-odd-part)
- [First valuations on the three marked denominators](MarkedPrimitiveDivisors.md) · [Statement and scope](../research/results/division.md#first-valuations-on-the-three-marked-denominators)
- [The divisor classes forced on scalar quotients](MarkedVectorQuotients.md) · [Statement and scope](../research/results/division.md#all-scalar-translates-on-the-marked-vector-curve)
- [The same 2-division field on both mixed targets](MixedTwoDivision.md) · [Statement and scope](../research/results/division.md#effective-transfer-and-irreducibility-of-the-mixed-two-torsion)
- [A single trace quotient in a smaller group](SmallTraceGroups.md) · [Statement and scope](../research/results/division.md#power-depth-of-the-trace-quotient)
- [Weighted support of split quotients on Yao’s curves](SplitYaoSupport.md) · [Statement and scope](../research/results/division.md#radical-cost-of-the-weighted-support-test)
- [A global period test for a full point field](TwistedPicardPeriod.md) · [Statement and scope](../research/results/division.md#rank-forced-by-a-full-point-field)
- [The radical cost of the weighted support test](WeightedRadicalCost.md) · [Used in an argument](../research/results/division.md#radical-cost-of-the-weighted-support-test)
- [Full companion multiplicities under rational division](YaoDivision.md) · [Statement and scope](../research/results/division.md#companion-multiplicities-in-yao-rational-division)
- [Norm descent of the first two Yao maps](YaoNormDescent.md) · [Used in an argument](../research/results/division.md#norm-descent-to-untwisted-yao-torsion-fields)

<a name="notes-witness"></a>

## Witness primes and failures of detection

A witness is a prime satisfying the detection condition in a particular test. Distinguish what follows if one exists from an argument forcing one. Failure of a test can be informative even when no Beal equality realizes that failure.

[All questions in this topic](../research/results/witness.md)

- [Bounding an exponent on all three terms under total witness failure](AllThreeTotalFailure.md) · [Statement and scope](../research/results/witness.md#all-three-exponents-after-total-witness-failure)
- [Orders at a prime of the designated base](BaseDivisorOrders.md) · [Statement and scope](../research/results/witness.md#companion-root-orders-at-a-designated-base)
- [Bounding exponents after failure at every disjoint label](DisjointWitnessFailure.md) · [Statement and scope](../research/results/witness.md#both-odd-term-exponents-after-disjoint-witness-failure)
- [A forced divisor and its trace on the same base](ForcedFreyDivisor.md) · [Statement and scope](../research/results/witness.md#companion-power-rescalings-at-a-base-prime)
- [A retained prime restricts the divisors of the designated power](FreyWitnessFrobenius.md) · [Statement and scope](../research/results/witness.md#companion-reciprocity-at-each-base-prime)
- [Frobenius on the actual height base](HeightBaseFrobenius.md) · [Statement and scope](../research/results/witness.md#frey-tate-digits-at-primes-of-the-height-base)
- [A joint restriction on the three power multiplicities](JointMultiplicities.md) · [Used in an argument](../research/results/witness.md#forced-divisors-for-three-varying-prime-labels)
- [An odd valuation away from a companion exponent](OddCompanionWitness.md) · [Statement and scope](../research/results/witness.md#finite-odd-witness-failures-outside-three-small-label-pairs)
- [The radical below two thirds](ReciprocalRadical.md) · [Statement and scope](../research/results/witness.md#radical-below-two-thirds)
- [Reciprocal witnesses away from the designated prime](ReciprocalWitnesses.md) · [Statement and scope](../research/results/witness.md#even-exponent-from-the-two-signed-half-curves)
- [Complete Elimination of the 52 Reciprocal-Witness Equations and Off-Diagonal Reciprocal Witnesses for $H \le R^5$](ReciprocalWitnessesV2.md) · [Statement and scope](../research/results/witness.md#reciprocal-witnesses-v2-ge-5)
- [Bounding two exponents after failure at every label](TotalWitnessFailure.md) · [Statement and scope](../research/results/witness.md#two-bounded-exponents-after-total-witness-failure)
- [The largest exponent at the two least witnesses](TwoWitnessExponents.md) · [Statement and scope](../research/results/witness.md#largest-exponent-with-cubic-or-quartic-companions)
- [Wieferich restrictions on total witness failure](WieferichTotalFailure.md) · [Statement and scope](../research/results/witness.md#wieferich-restrictions-on-total-witness-failure)
- [Orders at the base in the two square norms](WitnessedBaseOrders.md) · [Statement and scope](../research/results/witness.md#companion-root-subgroup-in-the-two-square-norms)
- [The norm ideal of a base with a shared witness](WitnessedNormIdeals.md) · [Statement and scope](../research/results/witness.md#ray-replacement-for-the-witnessed-norm-generator)

<a name="notes-support"></a>

## Radicals and prime support

The radical is the product of the distinct primes dividing a positive integer. The bounds vary according to which primes, multiplicities or squarefree parts are held fixed. A finite bound depending on that information is different from a uniform cutoff.

[All questions in this topic](../research/results/support.md)

- [Small prime factors of comparable powers](BalancedOutsidePrimes.md) · [Statement and scope](../research/results/support.md#height-from-three-prime-supports)
- [A common order prime on the even term](CommonEvenOrderPrimes.md) · [Statement and scope](../research/results/support.md#common-cofactor-mass-on-the-even-term)
- [One prime in the cube-free and fourth-power-free parts](CommonPowerFreePrimes.md) · [Statement and scope](../research/results/support.md#a-fourth-power-free-prime-on-the-two-cube-target)
- [How many middle exponents can occur at one moving prime?](ExponentDepths.md) · [Statement and scope](../research/results/support.md#possible-exponents-for-a-given-set-of-base-primes)
- [The two smallest exponents at squarefree part ten](FixedSquarefreeExponentProduct.md) · [Statement and scope](../research/results/support.md#fixed-ten-family-passing-the-combined-exponent-tests)
- [The radical of a primitive equality admitting a rational half](HalfRadical.md) · [Statement and scope](../research/results/support.md#radical-bound-on-the-rational-half-branch)
- [The least of the three largest base primes](LeastBasePrime.md) · [Statement and scope](../research/results/support.md#orders-from-binomial-factor-ratios-at-the-selected-base)
- [The median largest prime in a primitive three-power sum](MedianBasePrime.md) · [Statement and scope](../research/results/support.md#median-base-prime-at-positive-radical-exponent)
- [When the middle base kills the required class-group quotient](MiddleBaseLocalization.md) · [Statement and scope](../research/results/support.md#an-infinite-family-excluded-by-the-class-group-test)
- [Height with bounded primes of odd multiplicity](OddMultiplicityHeight.md) · [Statement and scope](../research/results/support.md#a-fourth-power-and-a-square-on-different-terms)
- [One prime of unrestricted size on a summand](OnePrimeOnASummand.md) · [Statement and scope](../research/results/support.md#height-from-a-sparse-summand-at-odd-prime-power-height)
- [What the two integral outside powers force at the middle exponent](OutsidePowerPrimes.md) · [Statement and scope](../research/results/support.md#both-outside-exponents-must-divide-the-even-base)
- [Power S-units and the height of the same equality](PowerSUnitHeight.md) · [Statement and scope](../research/results/support.md#height-from-a-power-s-unit-equation)
- [Several retained primes in a positive power sum](RetainedPrimeAllocations.md) · [Statement and scope](../research/results/support.md#several-exceptional-primes-in-the-first-base)
- [Height with bounded retained primes](RetainedPrimeHeight.md) · [Statement and scope](../research/results/support.md#companion-exponent-from-a-retained-prime)
- [An exponent divisor test when the right side is a $p$-th power](SharedPowerCofactor.md) · [Statement and scope](../research/results/support.md#which-exponents-can-occur-when-the-right-term-is-a-matching-power)
- [Restoring the powers of two and three](SharedWholeTerms.md) · [Statement and scope](../research/results/support.md#bounded-divisors-on-two-shared-exponent-pairs)
- [The rational points of $y^2=27-2x^6$](SquareBranchRationalPoints.md) · [Used in an argument](../research/results/support.md#a-fourth-power-and-a-square-on-different-terms)
- [An exponent estimate at a whole base](WholeBaseLogarithms.md) · [Statement and scope](../research/results/support.md#exponent-bound-at-an-admissible-base-divisor)

<a name="notes-remainders"></a>

## Remainders and companion powers

After one large power is removed from a term, what can the remainder tell us about the other two terms? The results distinguish restrictions on both companions from bounds on just one. Read the role of each denominator carefully.

[All questions in this topic](../research/results/remainders.md)

- [Why the characteristic prime stays in the level](CharacteristicCompanion.md) · [Statement and scope](../research/results/remainders.md#characteristic-prime-inertia-and-local-match)
- [Simultaneous carrier depths on primitive sums](CompanionCarrierControls.md) · [Statement and scope](../research/results/remainders.md#simultaneous-carrier-depths-on-primitive-conic-sums)
- [Large exponents dividing companion terms](CompanionExponentDivisors.md) · [Statement and scope](../research/results/remainders.md#coefficient-tests-at-large-exponents-dividing-companions)
- [Two companion denominators on the summand-gap curve](CompanionGapDenominators.md) · [Statement and scope](../research/results/remainders.md#a-companion-exponent-from-the-gap-curve-denominators)
- [An effective height bound when one prime dominates the even base](ConcentratedMiddlePrime.md) · [Statement and scope](../research/results/remainders.md#a-finite-search-when-a-few-primes-carry-a-fixed-share-of-the-even-base)
- [Two projective traces on a single remainder](JointRemainderTraces.md) · [Statement and scope](../research/results/remainders.md#boundary-comparisons-for-the-two-companions)
- [Large primes in the square and cube remainders](MedianPowerRemainders.md) · [Statement and scope](../research/results/remainders.md#exclusive-inertia-in-the-two-remainder-fields)
- [A large pair in any placement](MedianTarget.md) · [Statement and scope](../research/results/remainders.md#even-target-bound-from-mixed-and-quartic-comparisons)
- [One cube or fourth power outside a fixed set](OneRemainder.md) · [Statement and scope](../research/results/remainders.md#missing-trace-primes-with-one-controlled-remainder)
- [Detecting common exponents on two terms](PairedMultiplicities.md) · [Statement and scope](../research/results/remainders.md#odd-pair-detection-from-the-even-term)
- [Two controlled remainders at fixed squarefree support](RemainderMedian.md) · [Statement and scope](../research/results/remainders.md#finiteness-from-one-cube-or-fourth-power-remainder)
- [An odd prime on the smaller summand](SmallerSummandRoots.md) · [Statement and scope](../research/results/remainders.md#an-odd-prime-bounds-the-smaller-summand-exponent)

<a name="notes-gaps"></a>

## Gaps between powers

An unusually small difference can force information about valuations or an exponent. The comparison may need a second candidate or a height assumption, both of which limit its use on a single equality.

[All questions in this topic](../research/results/gaps.md)

- [The gap below a power with base near an exact power](BinomialPowerGap.md) · [Statement and scope](../research/results/gaps.md#the-gap-below-a-right-hand-power)
- [What the height proposal requires on Nitaj's cubic](CohnHeight.md) · [Statement and scope](../research/results/gaps.md#cohn-first-two-doublings)
- [Base sizes and a square-summand exclusion](ExponentGap.md) · [Statement and scope](../research/results/gaps.md#base-sizes-and-balanced-powers)
- [The gap after extracting an odd height power](ExtractedHeightGap.md) · [Statement and scope](../research/results/gaps.md#effective-height-from-a-smooth-descended-gap-coordinate)
- [The marked traces at the odd primes of the gap invariant](GapPrimeTraces.md) · [Statement and scope](../research/results/gaps.md#different-trace-magnitudes-at-conjugate-gap-primes)
- [An effective upper bound when the gap is a perfect power](PerfectPowerGap.md) · [Statement and scope](../research/results/gaps.md#height-from-any-base-with-bounded-median)
- [Rational doubling and the even exponent](SummandGapDoubling.md) · [Statement and scope](../research/results/gaps.md#first-dyadic-digit-on-the-summand-gap-curve)
- [The dyadic valuation on the curve from the summand difference](SummandGapValuation.md) · [Statement and scope](../research/results/gaps.md#nonsquare-odd-term-exponents-on-the-summand-gap-curve)
- [What three exact powers imply](ThreePowers.md) · [Statement and scope](../research/results/gaps.md#bounded-power-at-a-bounded-inverse-denominator)

<a name="notes-squares"></a>

## Squares and fourth powers

Here a square condition can be an intermediate relaxation. Check exactly when a square root must itself be a power and which squarefree part is bounded.

[All questions in this topic](../research/results/squares.md)

- [A fourth power and a second square at any height](FourthPowerAndSquare.md) · [Statement and scope](../research/results/squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square)
- [A fourth power with two cubic coefficients](FourthPowerCovers.md) · [Statement and scope](../research/results/squares.md#dyadic-depth-from-both-odd-targets)
- [A fourth power when the multiplicities above three are even](FourthPowerSquareBranch.md) · [Statement and scope](../research/results/squares.md#genus-two-reduction-for-a-square-branch-fourth-power)
- [The marked ten-isogeny at high dyadic depth](MarkedTenSquare.md) · [Statement and scope](../research/results/squares.md#detecting-pair-at-high-dyadic-depth-with-two-stripped-squares)
- [Exponents on both odd terms from the fourth-power-free part](OddQuarticExponents.md) · [Statement and scope](../research/results/squares.md#projective-conductor-of-the-quartic-comparison)
- [Two odd squares in a primitive three-power sum](OddSquareNeighbors.md) · [Statement and scope](../research/results/squares.md#descent-from-twice-the-even-half)
- [Reciprocal prime witnesses on two odd squares](OddSquareWitnesses.md) · [Statement and scope](../research/results/squares.md#reciprocal-witnesses-with-two-odd-square-terms)
- [Extracting the two odd roots in opposite orders](OrderedSquareRoots.md) · [Statement and scope](../research/results/squares.md#ordered-quadratic-roots-on-the-square-branch)
- [Two square-target curves at the same exponent](PairedSquareTargetCurves.md) · [Statement and scope](../research/results/squares.md#both-companion-prime-products-at-a-removed-prime)
- [The right exponent in a quadratic ideal class](QuadraticPowerDescent.md) · [Statement and scope](../research/results/squares.md#right-exponent-from-two-squarefree-summand-parts)
- [The shallow square placements](ShallowSquarePairs.md) · [Statement and scope](../research/results/squares.md#single-split-fifth-power-for-a-failed-square-pair)
- [The height exceeds the cube of the radical on the square branch](SquareBranchCubeRadical.md) · [Statement and scope](../research/results/squares.md#odd-multiplicity-witness-away-from-a-companion-exponent)
- [A smaller equality from the square norm](SquareNormHalves.md) · [Statement and scope](../research/results/squares.md#descent-from-the-even-half-of-a-square-norm-root)
- [Two squares outside six and the radical of a failed pair test](SquarePairDetection.md) · [Statement and scope](../research/results/squares.md#sixth-power-height-exclusion-when-all-three-pairs-fail)
- [Descent when all three terms are squares](SquareProductDescent.md) · [Statement and scope](../research/results/squares.md#descent-from-a-primitive-equality-in-three-squares)
- [The trace at three on the square and twice-square branch](SquareSummandThree.md) · [Statement and scope](../research/results/squares.md#a-forced-odd-prime-in-the-global-gap-curve-comparison)
- [Which companion can be used at a level supported on the squarefree part?](SquareTargetLevels.md) · [Statement and scope](../research/results/squares.md#blocked-square-target-orderings-on-fixed-square-class-sums)
- [The two odd powers on the twice-square branch](TwiceSquareHalfPowers.md) · [Statement and scope](../research/results/squares.md#descent-from-the-two-odd-powers-at-squarefree-part-two)

<a name="notes-cubes"></a>

## Cubes, partitions and halving

Several tests start from a rational point associated to the sum. The existence of a rational half or a prescribed cube class is an additional restriction unless the note derives it. Keep signed sums separate from positive ones.

[All questions in this topic](../research/results/cubes.md)

- [The complementary cubic after imposing the square](ComplementaryCubicPowers.md) · [Statement and scope](../research/results/cubes.md#cm-restriction-on-the-complementary-sextic-powers)
- [The norms of the four conjugate halves](ConjugateHalfNorms.md) · [Statement and scope](../research/results/cubes.md#quartic-half-norms-and-ramification)
- [Simultaneous multiplicities in a rational cube partition](CubePartitionDepths.md) · [Statement and scope](../research/results/cubes.md#genus-two-covers-for-a-forced-fourth-power)
- [The surviving class at exponent 23](CubicClassSieve.md) · [Statement and scope](../research/results/cubes.md#surviving-cubic-class-at-23)
- [Excluding all cube sizes in a family with a moving prime exponent](CubicNormExclusion.md) · [Statement and scope](../research/results/cubes.md#all-large-primes-in-the-moving-cubic-family)
- [The norm-one class of a designated power](CubicNormFactor.md) · [Statement and scope](../research/results/cubes.md#ideal-and-unit-criterion-for-the-cubic-factor)
- [A detecting pair from two cubes outside six](CubicPairDetection.md) · [Statement and scope](../research/results/cubes.md#bounded-prime-on-a-second-pair-when-two-terms-are-cubes)
- [A cubic descent for one exponent triple](CubicSupport.md) · [Statement and scope](../research/results/cubes.md#cubic-descent)
- [A target power divisible by three](CubicTargetAtThree.md) · [Statement and scope](../research/results/cubes.md#classical-level-bound-at-a-target-divisible-by-three)
- [The Weil pairing at the even cubic target](EvenCubicPairing.md) · [Statement and scope](../research/results/cubes.md#dyadic-multiplier-of-a-cubic-comparison)
- [The marked denominator on the Fermat cubic](FermatCubicDenominator.md) · [Statement and scope](../research/results/cubes.md#base-divisor-congruent-to-one-modulo-its-exponent)
- [Two fixed cube-free parts](FixedCompanionCubes.md) · [Statement and scope](../research/results/cubes.md#nonaxis-comparison-at-two-fixed-cube-free-parts)
- [Effective height at a fixed cube-free product](FixedCubeHeight.md) · [Statement and scope](../research/results/cubes.md#even-cube-free-products-with-only-constant-assignments)
- [The primitive point forced by three powers](PrimitiveCubicPoint.md) · [Statement and scope](../research/results/cubes.md#a-nonzero-cubic-two-descent-class-at-large-exponents)
- [Rational descent on cube-free partitions](RationalCubePartitions.md) · [Statement and scope](../research/results/cubes.md#primitive-denominator-primes-at-the-largest-index-prime-power)
- [The two Frey curves on the coprime halves](SignedHalfCurves.md) · [Statement and scope](../research/results/cubes.md#joint-image-of-the-two-signed-half-curves)

<a name="notes-binomial"></a>

## Binomial factors and missing roots

Factoring a difference of powers leads to ratios in a number field. When a ratio has a power root one can exploit it directly. When it does not, trace or approximation arguments replace that step. The root hypothesis is essential.

[All questions in this topic](../research/results/binomial.md)

- [What survives when the factor ratio has no root](BinomialDifferenceUnits.md) · [Statement and scope](../research/results/binomial.md#height-of-the-binomial-difference-ratio)
- [Two factorizations of the same power and their common refinement](BinomialFactorGrid.md) · [Statement and scope](../research/results/binomial.md#finite-logarithm-test-for-rectangles)
- [Orders from a binomial factor ratio](BinomialFactorOrders.md) · [Statement and scope](../research/results/binomial.md#mass-of-order-primes-from-a-binomial-factor-root)
- [Heights and prime divisors from rectangle ratios](BinomialGridHeight.md) · [Statement and scope](../research/results/binomial.md#height-from-binomial-rectangle-roots)
- [A height gap for two binomial ratios](BinomialHeightGap.md) · [Statement and scope](../research/results/binomial.md#height-gap-for-two-binomial-ratios)
- [When two large binomial ratios cannot coexist](BinomialPadeSeparation.md) · [Statement and scope](../research/results/binomial.md#pade-comparison-in-one-power-class)
- [Inertia on the conjugate binomial factor ratios](BinomialRatioInertia.md) · [Statement and scope](../research/results/binomial.md#global-rank-and-inertia-of-the-binomial-ratio-span)
- [A height bound with quadratic dependence on the larger companion exponent](BinomialUnitHeight.md) · [Statement and scope](../research/results/binomial.md#quadratic-companion-cost-for-three-powers)
- [When one prime supplies all normalized lists](FullPhaseFibres.md) · [Statement and scope](../research/results/binomial.md#full-phase-fibres-at-irrational-prime-degree)
- [A double logarithm from three binomial factors in one power class](GlobalRootHeight.md) · [Statement and scope](../research/results/binomial.md#double-log-height-from-three-binomial-factors)
- [A bound for the larger exponent in every reduced degree](PrimeDegreeLattice.md) · [Statement and scope](../research/results/binomial.md#linear-degree-cost-for-the-triple-logarithm)
- [Ramification and distinct reductions in degrees 3, 4, 5 and 7](RamifiedBinomialClasses.md) · [Statement and scope](../research/results/binomial.md#ramified-binomial-classes-and-distinct-reductions)
- [Which reductions must occur on the two terms?](RequiredBinomialReductions.md) · [Statement and scope](../research/results/binomial.md#required-binomial-reductions-on-both-terms)
- [Simultaneous approximation at one base](SimultaneousBinomial.md) · [Statement and scope](../research/results/binomial.md#determinant-cost-of-the-simultaneous-binomial-approximations)
- [What one large candidate would approximate](SingleBinomialApproximation.md) · [Statement and scope](../research/results/binomial.md#small-targets-for-one-binomial-ratio)
- [A forced prime on each of two equal-exponent bases](SplitBinomialChords.md) · [Statement and scope](../research/results/binomial.md#asymmetric-coincidences-at-equal-exponents)
- [Distinct reductions on both terms and the primes left in the unit equation](TwoBinomialDiscriminants.md) · [Statement and scope](../research/results/binomial.md#two-discriminants-and-partial-coincidences)

<a name="notes-traces"></a>

## Trace units and conjugates

A bound on the number of possible units need not bound the size of even one. These notes compare conjugates, norms and inverse images to see which kind of bound survives as the degree varies.

[All questions in this topic](../research/results/traces.md)

- [The rational prime below a common trace norm](CommonTraceNorm.md) · [Statement and scope](../research/results/traces.md#residue-degree-weights-in-the-common-trace-norm)
- [A double logarithm for two equal prime exponents without a root assumption](EqualExponentPhases.md) · [Statement and scope](../research/results/traces.md#equal-prime-labels-without-global-extraction)
- [Exact trace at a possible divisor of the even base](ExactTracePrimes.md) · [Statement and scope](../research/results/traces.md#distinct-witness-at-the-even-exponent)
- [Counting units with the exact inverse trace](InverseTraceCount.md) · [Statement and scope](../research/results/traces.md#inverse-trace-on-the-relative-unit-group)
- [Counting inverse traces on one unit line](InverseTraceLine.md) · [Statement and scope](../research/results/traces.md#inverse-trace-count-on-one-unit-line)
- [Comparing the classical and Euler traces at one prime](JointTracePrime.md) · [Statement and scope](../research/results/traces.md#joint-trace-class-and-size-barrier)
- [A quadratic root and two sets of cyclotomic factors](QuadraticPhases.md) · [Statement and scope](../research/results/traces.md#double-log-height-for-both-cube-bases)
- [Real quadratic traces at the smallest dyadic coordinates](RealQuadraticTraces.md) · [Statement and scope](../research/results/traces.md#a-divisor-test-for-simultaneous-powers)
- [Counting only the poles of the trace parameter](RestrictedTraceSupport.md) · [Statement and scope](../research/results/traces.md#trace-quotient-with-restricted-prime-support)
- [Unit pairs from the three integer roots](RootUnitPairs.md) · [Statement and scope](../research/results/traces.md#seventh-unit-solution-from-the-three-integer-roots)
- [Heights throughout the orbit of the trace unit](TraceOrbit.md) · [Statement and scope](../research/results/traces.md#fixed-field-controls-for-the-orbit-regulator)
- [Comparing two conjugates of the trace unit](TraceUnitHeight.md) · [Statement and scope](../research/results/traces.md#linear-companion-cost-from-conjugate-trace-units)

<a name="notes-cubic-units"></a>

## Cubic units and ramification

Here the degree-three field comes from a cubic factor of the equation. The restrictions on the primes that ramify, the unit rank and the allowed local classes determine which height arguments apply.

[All questions in this topic](../research/results/cubic-units.md)

- [A cubic exponent cutoff in terms of the selected base](CubicRadicalCutoff.md) · [Statement and scope](../research/results/cubic-units.md#cubic-exponent-from-the-base-radical)
- [Excluding all cube sizes when the exponent divides the selected base](CubicRamifiedExclusion.md) · [Statement and scope](../research/results/cubic-units.md#ramified-cubic-unit-exclusions)
- [A cubic exponent bound from one prime of the selected term](CubicRamifiedPrimeBound.md) · [Statement and scope](../research/results/cubic-units.md#cubic-exponent-from-one-ramified-prime)
- [The degree-m trace and the cubic denominator](CubicTraceUnit.md) · [Statement and scope](../research/results/cubic-units.md#cubic-trace-unit-and-ramification)
- [Cubic exclusions with a moving base and exponent](CubicUnitFamily.md) · [Statement and scope](../research/results/cubic-units.md#cubic-unit-family-with-moving-exponent)
- [The unit factor and the sizes of all three powers](CubicUnitHeights.md) · [Statement and scope](../research/results/cubic-units.md#logarithmic-sizes-with-two-fixed-cube-free-parts)
- [A linear unit cost in the cubic exponent bound](CubicUnitLattice.md) · [Statement and scope](../research/results/cubic-units.md#linear-unit-cost-for-the-cubic-exponent)
- [Rank one for the cubic unit ratio](RankOneCubicRatio.md) · [Statement and scope](../research/results/cubic-units.md#rank-one-exponent-of-the-cubic-unit-ratio)

<a name="notes-cubic-residues"></a>

## Ratios modulo the cubic denominator

For coprime positive X and Y, the ratio X/Y is a cube root of unity modulo G = X² + XY + Y². How much of the original pair can we recover from short representatives of residue classes? These tests also show what is lost when a third base varies independently.

[All questions in this topic](../research/results/cubic-residues.md)

- [Short ratios at the cubic denominator](CubicCollisions.md) · [Statement and scope](../research/results/cubic-residues.md#short-ratios-at-the-cubic-denominator)
- [The Jacobi kernel at the cubic denominator](CubicJacobi.md) · [Statement and scope](../research/results/cubic-residues.md#jacobi-kernel-at-the-cubic-denominator)
- [Unbounded orders with a formal third base](CubicProfiles.md) · [Statement and scope](../research/results/cubic-residues.md#unbounded-orders-with-a-formal-third-base)
- [Oriented cubic reciprocity at the cubic denominator](CubicReciprocity.md) · [Statement and scope](../research/results/cubic-residues.md#oriented-cubic-reciprocity-at-the-cubic-denominator)
- [Signed products at the cubic denominator](CubicSigned.md) · [Statement and scope](../research/results/cubic-residues.md#signed-products-at-the-cubic-denominator)

<a name="notes-phase"></a>

## The exponent 23 calculation

The central branch has P = 2²³ − 1 and exponent a = 1 + 69j. The calculations separate residue classes called phases. Showing that two candidates cannot be close in height does not rule out a single candidate.

[All questions in this topic](../research/results/phase.md)

- [Comparing different cubic phases at 23](CubicCrossPhase.md) · [Statement and scope](../research/results/phase.md#cross-phase-comparison-at-23)
- [A finite exclusion for the simultaneous trace denominator](CubicDenominatorCutoff.md) · [Statement and scope](../research/results/phase.md#finite-exclusion-for-the-simultaneous-trace-denominator)
- [Mixed finite and infinite contact at 23](CubicMixedContact.md) · [Statement and scope](../research/results/phase.md#mixed-finite-and-infinite-contact-at-23)
- [Global constraints on the 70 cubic orbits](CubicOrbitArithmetic.md) · [Statement and scope](../research/results/phase.md#global-constraints-on-the-70-cubic-orbits)
- [An exclusion from a cubic comparison at exponent 23](CubicPade23.md) · [Used in an argument](../research/results/phase.md#cubic-pade-exclusion-at-23)
- [A stronger cubic exclusion at exponent 23](CubicPade23Sharp.md) · [Statement and scope](../research/results/phase.md#cubic-pade-exclusion-at-23)
- [The infinite places of the cubic comparison at 23](CubicPadeInfinity.md) · [Statement and scope](../research/results/phase.md#infinite-places-of-the-cubic-comparison-at-23)
- [Height separation by the trace of a cubic quotient](CubicPairTrace.md) · [Statement and scope](../research/results/phase.md#height-separation-by-the-trace-of-a-cubic-quotient)
- [Contact after clearing both cubic root phases](CubicPhaseContact.md) · [Statement and scope](../research/results/phase.md#contact-after-clearing-both-cubic-root-phases)
- [How many cubic phases can help in one comparison?](CubicPhaseSets.md) · [Statement and scope](../research/results/phase.md#cancellation-of-larger-cubic-phase-sets)
- [One simultaneous denominator per cubic phase](CubicPhaseUniqueness.md) · [Statement and scope](../research/results/phase.md#one-simultaneous-denominator-per-cubic-phase)
- [Compensation in the signed cubic ideal](CubicRayCompensation.md) · [Statement and scope](../research/results/phase.md#compensation-in-the-signed-cubic-ideal)
- [Prime powers in the cubic reference difference](CubicReferenceDifference.md) · [Statement and scope](../research/results/phase.md#prime-powers-in-the-cubic-reference-difference)
- [The size of the split part of the cubic reference difference](CubicSplitMass.md) · [Statement and scope](../research/results/phase.md#size-of-the-cubic-reference-split-part)
- [The recovered trace as a simultaneous denominator](CubicTraceDenominator.md) · [Statement and scope](../research/results/phase.md#the-recovered-trace-as-a-simultaneous-denominator)
- [Recovering a cubic candidate from nine orbits](CubicTraceRecovery.md) · [Statement and scope](../research/results/phase.md#recovering-a-cubic-candidate-from-nine-orbits)
- [Comparing three cubic phases at 23](CubicTriple.md) · [Statement and scope](../research/results/phase.md#cancellation-of-three-cubic-phases)

<a name="notes-covers"></a>

## Covers, conics and rational points

Passing to a covering curve preserves specified data from the equality. A point on a quotient may lose some of those conditions. These records spell out the difference between constructing a map, bounding its image and excluding a lift.

[All questions in this topic](../research/results/covers.md)

- [Global images at a controlled remainder](BoundaryImages.md) · [Statement and scope](../research/results/covers.md#large-projective-image-at-a-quartic-height-target)
- [Inertia and abelian quotients of the four-factor conic curve](ConicClusterInertia.md) · [Statement and scope](../research/results/covers.md#cyclotomic-inertia-on-the-two-conic-clusters)
- [Two exponents on the conic of the three square classes](ConicPowerFactors.md) · [Statement and scope](../research/results/covers.md#bounded-genus-quotients-of-the-four-conic-factors)
- [Good reduction for a four-point Jacobian factor](CyclicCoverReduction.md) · [Statement and scope](../research/results/covers.md#good-reduction-from-three-exact-powers)
- [Individual deck translates at a primitive power sum](DeckOrbitHeights.md) · [Statement and scope](../research/results/covers.md#how-a-prime-dividing-the-right-base-splits)
- [Rational elliptic factors of the diagonal sextic](DiagonalSextic.md) · [Statement and scope](../research/results/covers.md#rational-elliptic-factors-and-inertia-of-a-diagonal-sextic)
- [Finite Brauer tests for primitive three powers](FiniteBrauerTests.md) · [Statement and scope](../research/results/covers.md#what-a-finite-list-of-brauer-conditions-can-detect)
- [The four conic factors and their symmetry quotients](FourConicFactorQuotients.md) · [Statement and scope](../research/results/covers.md#dimension-of-abelian-quotients-at-the-smaller-conic-exponent)
- [Multipliers in the three intrinsic factor fields](IntrinsicFactorMultipliers.md) · [Statement and scope](../research/results/covers.md#a-common-order-prime-on-the-even-term)
- [A class-group obstruction at the moving prime](JointFactorSelmer.md) · [Statement and scope](../research/results/covers.md#a-moving-odd-prime-in-the-even-base)
- [Both power tests on one term](MixedPowerAssignments.md) · [Statement and scope](../research/results/covers.md#mixed-power-assignments-on-three-primitive-terms)
- [Primitive solution lists for the 54 mixed equations](MixedPrimitiveLists.md) · [Statement and scope](../research/results/covers.md#primitive-rescaling-at-a-prime-of-one-term)
- [A uniform exponent bound when the odd prime in the even base moves](MovingPrimePlus.md) · [Statement and scope](../research/results/covers.md#a-bound-independent-of-the-moving-odd-prime)
- [A moving prime in the even base](MovingPrimeRunge.md) · [Statement and scope](../research/results/covers.md#two-prime-middle-base-that-is-an-outside-power)
- [Bounding the even exponent with several moving odd primes](MovingSupportRunge.md) · [Statement and scope](../research/results/covers.md#several-moving-odd-prime-divisors-of-the-even-base)
- [The ten projections of a primitive sextic point](SexticPointProjections.md) · [Statement and scope](../research/results/covers.md#rank-ten-from-a-primitive-point-on-the-diagonal-sextic)

<a name="notes-congruences"></a>

## Congruences and reciprocity

The local calculations use residue, order and character tests. Many controls deliberately preserve only part of the original equation. A counterexample to such a test need not satisfy the whole equation.

[All questions in this topic](../research/results/congruences.md)

- [Three base characters and a uniform reduction for balanced powers](BalancedCharacters.md) · [Statement and scope](../research/results/congruences.md#four-balanced-exponent-triples-for-fixed-bases)
- [Reciprocity at the outside ideals and global division of the solution point](CofactorReciprocity.md) · [Statement and scope](../research/results/congruences.md#a-class-group-test-at-every-large-prime-dividing-the-even-base)
- [Which first-cover points lift to the companion?](CompanionPrym.md) · [Used in an argument](../research/results/congruences.md#global-parameters-for-two-cyclotomic-lines)
- [One rational parameter for all conjugate Frobenius classes](ConjugateFrobenius.md) · [Statement and scope](../research/results/congruences.md#what-one-rational-parameter-forces)
- [The index of the two integer coordinates at a dyadic target](DyadicCoordinateIndex.md) · [Statement and scope](../research/results/congruences.md#the-dyadic-index-is-one-or-a-single-large-prime)
- [How far the dyadic quadratic identity can be iterated](DyadicQuadraticMoves.md) · [Statement and scope](../research/results/congruences.md#at-most-four-dyadic-moves-between-three-power-equalities)
- [A prime where the Euler periods must split](EulerPeriodTest.md) · [Statement and scope](../research/results/congruences.md#a-common-lift-of-the-two-residual-extensions)
- [The even right-hand base in the $(3,5,p)$ family](EvenRightBase.md) · [Statement and scope](../research/results/congruences.md#forced-right-divisors-in-three-five-p)
- [The prime selected by both quadratic factorizations](JointOrientations.md) · [Statement and scope](../research/results/congruences.md#joint-sign-excludes-all-exponents)
- [Simultaneous local powers in the two pure fields](JointPureKernels.md) · [Statement and scope](../research/results/congruences.md#both-local-kernels-can-survive-on-the-same-even-base)
- [Two ray-class ranks forced by the integral powers](MiddleRayRanks.md) · [Statement and scope](../research/results/congruences.md#two-ray-class-rank-tests-for-the-same-even-base)
- [A cube and a square for either odd target](MixedOddTarget.md) · [Statement and scope](../research/results/congruences.md#median-exponent-from-mixed-and-quartic-comparisons)
- [A common exponent forced by the primes of the right base](OddOrderDescent.md) · [Statement and scope](../research/results/congruences.md#prime-factors-and-ideal-classes)
- [Dyadic depth from the two odd targets](OddTargetDepth.md) · [Statement and scope](../research/results/congruences.md#deep-dyadic-classes-for-both-odd-targets)
- [Joint reciprocity at the two outside bases](OutsideHeisenberg.md) · [Statement and scope](../research/results/congruences.md#joint-reciprocity-on-the-two-outside-bases)
- [What the outside ray divisor detects at the first torsion level](OutsideRayCompatibility.md) · [Statement and scope](../research/results/congruences.md#outside-ray-classes-can-preserve-every-first-level-quotient)
- [Bounding a shared exponent by the squarefree part](SharedPrimeGauss.md) · [Statement and scope](../research/results/congruences.md#exact-gauss-factors-at-a-shared-prime-exponent)
- [The level-(45) branch for variable prime exponent](UniformParity.md) · [Used in an argument](../research/results/congruences.md#forced-right-divisors-in-three-five-p)
- [The two left powers at a dyadic target](UnmatchedDyadicPowers.md) · [Statement and scope](../research/results/congruences.md#squarefree-parts-of-the-two-summands-at-a-dyadic-target)

<a name="notes-lehmer"></a>

## Lehmer sequences and primitive divisors

A prime divisor occurring for the first time in a sequence may constrain an exponent. The notes examine when that prime has the required local behaviour, and how exceptional indices affect the conclusion.

[All questions in this topic](../research/results/lehmer.md)

- [The two power conditions in the principal quadratic descent](ComplementaryLehmerPowers.md) · [Statement and scope](../research/results/lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum)
- [Where an obstructing prime goes under quadratic descent](DescendedLehmerObstructions.md) · [Statement and scope](../research/results/lehmer.md#height-base-divisors-from-complementary-lehmer-powers)
- [An odd divisor forced by residual reducibility](EisensteinSupport.md) · [Statement and scope](../research/results/lehmer.md#an-odd-prime-forced-to-divide-the-even-base)
- [Complementary powers modulo the full odd right base](LehmerBaseResidues.md) · [Statement and scope](../research/results/lehmer.md#signed-lehmer-power-classes-modulo-the-right-base)

<a name="notes-lattices"></a>

## Lattices, inverses and carries

The goal is to turn simultaneous divisibility conditions into a bound or a smaller candidate. Examples in relaxed lattices test which information would have to come from the original equality.

[All questions in this topic](../research/results/lattices.md)

- [Rational descent maps using the three bases](BaseRatioDescent.md) · [Statement and scope](../research/results/lattices.md#rational-descent-maps-using-the-three-bases)
- [Bounded prime covers of complementary neighbors](BoundedCovers.md) · [Statement and scope](../research/results/lattices.md#bounded-prime-covers-of-lattice-neighbors)
- [Euclidean splits at the actual base powers](EuclideanSplits.md) · [Statement and scope](../research/results/lattices.md#forcing-a-smaller-euclidean-split)
- [Three equal predecessors of a primitive neighbor](IncomingCarries.md) · [Statement and scope](../research/results/lattices.md#common-incoming-carries-at-a-new-neighbor)
- [Heights from the three modular inverses](InverseHeight.md) · [Statement and scope](../research/results/lattices.md#height-from-the-three-inverse-residues)
- [Joint power classes at a shared carry](JointCarryClasses.md) · [Statement and scope](../research/results/lattices.md#joint-power-classes-at-a-shared-carry)
- [Nearest fractions with three base divisibilities](LatticeNeighbors.md) · [Statement and scope](../research/results/lattices.md#forcing-a-three-power-lattice-neighbor)
- [Minimum prime covers of normalized neighbors](MinimumCovers.md) · [Statement and scope](../research/results/lattices.md#minimum-prime-covers-of-lattice-neighbors)
- [Carries across complementary lattice neighbors](NeighborCarries.md) · [Statement and scope](../research/results/lattices.md#carries-across-complementary-lattice-neighbors)
- [Dispersion of primitive lattice neighbors](NeighborDispersion.md) · [Statement and scope](../research/results/lattices.md#dispersion-of-normalized-lattice-neighbors)
- [When can the shallow congruence be applied?](ShallowTransfer.md) · [Statement and scope](../research/results/lattices.md#transfer-to-the-shallow-integral-root-congruence)
- [Simultaneous prime witnesses for the six shifts](SixShifts.md) · [Statement and scope](../research/results/lattices.md#prime-sharing-among-six-shifts)
- [Positive integer endpoints in the affine tangent plane](TangentBox.md) · [Statement and scope](../research/results/lattices.md#positive-integer-endpoints-in-the-affine-tangent-plane)
- [Prime depths of the tangent constant](TangentDepths.md) · [Statement and scope](../research/results/lattices.md#distinct-label-tangent-ceiling)
- [Common factors on an integer tangent line](TangentNormalization.md) · [Statement and scope](../research/results/lattices.md#common-factors-on-an-integer-tangent-line)
- [Three auxiliary rows on the tangent plane](TangentRows.md) · [Statement and scope](../research/results/lattices.md#three-auxiliary-rows-on-the-tangent-plane)
- [Exact spread of integer tangents](TangentSpread.md) · [Statement and scope](../research/results/lattices.md#exact-spread-of-integer-tangents)

<a name="notes-background"></a>

## Additional notes and historical reviews

These files have no direct citation in the structured records. Most concern auxiliary curves, including calculations at levels 19 and 31.

- [Strategy review during the Beal search](BealStrategyReview.md)
- [The canonical curve at exponent 19](Canonical19.md)
- [Smooth canonical models at 11 and the paired cusp tangent](Canonical19Local.md)
- [An explicit-formula bound on the dimension of the strict ideal quotient](ClassAverage19.md)
- [A conditional generation certificate for the strict ideal quotient](ClassGenerators19.md)
- [The connecting class and a unique choice of middle lift](Connecting19.md)
- [A cubic extension for the degree-27 bitangent field](CubicTower19.md)
- [Only the two diagonal cusp discs can contain a candidate](CuspClasses.md)
- [A necessary degree-11 number field](DegreeEleven.md)
- [2-descent on the genus-four Jacobian](Descent19.md)
- [A 2-descent on the level-31 Frey line cover](Descent31.md)
- [Minimal conductors for the exponent-19 scalar lift](DyadicConductors19.md)
- [The dyadic bitangent map](DyadicMiddle19.md)
- [Forcing an extra prime in a generator coordinate](GeneratorPrimeDivisors.md)
- [A hyperelliptic model for the genus-two isogeny cover](HyperellipticModel.md)
- [The two degree-11 isogenies for $A^3+B^5=C^{11}$](IsogenyCover.md)
- [A 2-descent over $\mathbb Q(\sqrt5)$](JacobianDescent.md)
- [Rational points on the joint cover at 19](JointPoints19.md)
- [A genus-four curve for exponent 19](Level19.md)
- [Global points in the cusp disk at level 31](Level31.md)
- [The shortest section on the marked quotient](MarkedSectionLattice.md)
- [The middle Kummer line at the second place above 19](Middle19Minus.md)
- [The unramified middle Kummer line at the positive place above 19](Middle19Plus.md)
- [The middle Kummer condition at 3](Middle3Reduction19.md)
- [Two norm tests for the global middle module](MiddleIncidence19.md)
- [Prime valuations of the middle Selmer group at level 19](MiddleValuations19.md)
- [Three norm conics for the last exponent-19 pairing](NormConic19.md)
- [An ordinary unit for the first scalar norm](NormUnits19.md)
- [The degree-27 field for the middle of the level-19 descent](Prym19.md)
- [Divisors on the pointed level-19 covers](PrymBoundary19.md)
- [The pointed Prym twist and its marked prime at 23](PrymTwist19.md)
- [A quadratic witness for the exponent-19 pairing](QuadraticNorm19.md)
- [A quartic norm witness with one auxiliary prime](QuarticIdeals19.md)
- [A degree-72 norm for the exponent-19 pairing](QuarticNorm19.md)
- [The nonprincipal ideal classes at exponent 19](RelativeClasses19.md)
- [The scalar lift as three norm equations](ScalarTransfer19.md)
- [The last scalar class at exponent 19](SelmerLift19.md)
- [Local exclusions for $A^3+B^5=C^{11}$](Signature3511.md)
- [A class-group test for the exponent-19 rank calculation](StrictClasses19.md)
- [A finite zero-free condition for the exponent-19 class quotient](StrictZeros19.md)
- [A third norm conic for the exponent-19 sign](ThirdConic19.md)
- [A variable norm coefficient for the exponent-19 pairing](VariableNorm19.md)
