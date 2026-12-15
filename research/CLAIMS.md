# Results by question

[What we contributed](CONTEXT.md) · [Notation](NOTATION.md) · [Proof notes](../proofs/README.md) · [Prior work](PRIOR-ART.md) · [Source index](SOURCES.md)

Choose a topic for a survey, or follow an individual question for its full statement, assumptions, method, earlier inputs and limitations. The evidence label describes which checks are available.

**599 records** · 496 proved · 45 open · 42 inconclusive · 11 refuted · 5 bounded

The outcomes describe individual arguments. A proved implication can have extra hypotheses. An open entry marks a gap at that stage of the investigation. [OpenAI proved Beal’s conjecture](../proofs/BealComparison.md).

“Part” means the evidence of that type checks only a step. See the [Lean guide](../lean/README.md) for statements with full formal proofs recorded. Source numbers appear beside the corresponding statement. No status establishes priority.

## Topics

- [The search for a global bound](results/strategy.md) (21)
- [Rational abc and power factors](results/abc.md) (16)
- [Polynomial tests and divisibility](results/polynomials.md) (9)
- [Fourth powers and trace fields](results/quartic.md) (20)
- [Small twists and paired descents](results/descent.md) (20)
- [Fixed exponent patterns](results/signatures.md) (15)
- [Curves for the (3, 5, p) equation](results/curves.md) (8)
- [Frey curves and modular comparisons](results/modular.md) (39)
- [Division fields and marked points](results/division.md) (31)
- [Witness primes and failures of detection](results/witness.md) (36)
- [Radicals and prime support](results/support.md) (49)
- [Remainders and companion powers](results/remainders.md) (29)
- [Gaps between powers](results/gaps.md) (36)
- [Squares and fourth powers](results/squares.md) (52)
- [Cubes, partitions and halving](results/cubes.md) (52)
- [Binomial factors and missing roots](results/binomial.md) (23)
- [Trace units and conjugates](results/traces.md) (22)
- [Cubic units and ramification](results/cubic-units.md) (9)
- [Ratios modulo the cubic denominator](results/cubic-residues.md) (5)
- [The exponent 23 calculation](results/phase.md) (16)
- [Covers, conics and rational points](results/covers.md) (33)
- [Congruences and reciprocity](results/congruences.md) (25)
- [Lehmer sequences and primitive divisors](results/lehmer.md) (7)
- [Lattices, inverses and carries](results/lattices.md) (26)

## The search for a global bound

- [Can every exponent be covered when all three bases are at most six?](results/strategy.md#all-exponents-through-base-six) · proved · Lean
- [What decides whether the weighted product at a repeated largest exponent gives an unramified extension?](results/strategy.md#an-unramified-extension-at-a-repeated-largest-exponent) · proved · written
- [Does the external theorem resolve the exact local goal and where did the methods diverge?](results/strategy.md#beal-statement-and-height-comparison) · proved · written, Lean (part)
- [How many primitive representations by two fixed powers can have their signed sum supported on the primes of R?](results/strategy.md#counting-diagonal-sums-on-prime-support) · proved · written, Lean (part)
- [How many primitive three-power equalities can occur up to a given height?](results/strategy.md#counting-primitive-equalities-by-height) · proved · written, Lean (part)
- [Must a counterexample on which every pair fails have height strictly above the fifth power of its radical?](results/strategy.md#fifth-power-height-exclusion-when-all-three-pairs-fail) · proved · written, Lean (part), calculation (part)
- [What did the exhaustive bounded search of power values find?](results/strategy.md#finite-search-through-base-256) · bounded · calculation
- [Are there only finitely many heights of bounded radical quality on which all three pairs fail?](results/strategy.md#finiteness-at-bounded-radical-quality) · proved · written, Lean (part)
- [Which unconditional height and radical restrictions apply to every primitive counterexample?](results/strategy.md#height-and-radical) · proved · written
- [Can the three exact powers bound the height uniformly as the exponents and primes vary?](results/strategy.md#height-bound-for-three-exact-powers) · proved · written
- [Do the height and radical conditions alone imply the proposed bound?](results/strategy.md#height-bound-without-power-hypotheses) · refuted · calculation (part), counterexample
- [Can a quadratic identity always produce a larger primitive equality in the same finite family?](results/strategy.md#larger-primitive-equality-in-the-same-finite-prime-family) · open · written (part)
- [Would one primitive counterexample force polynomially many others?](results/strategy.md#primitive-counterexample-amplification) · inconclusive · written (part)
- [Can a polynomial identity on the surface of the input root give a second primitive multiplier pair?](results/strategy.md#primitive-multiplier-substitutions) · proved · written, Lean (part)
- [Can the two radical orderings cancel their ramification at the largest prime?](results/strategy.md#ramification-for-three-distinct-exponents) · proved · written
- [Can the three-inertia rational-cover argument for (3,5,p) transfer to arbitrary reduced signatures?](results/strategy.md#rational-cover-transfer-from-three-five-p) · proved · written
- [When is at least one radical at a largest prime exponent globally nontrivial?](results/strategy.md#specified-radicals-at-the-largest-exponent) · proved · written
- [Does minimising height within the three square classes preserve the three powers?](results/strategy.md#the-smallest-sum-in-the-three-square-classes) · proved · written, Lean (part)
- [Can choosing among the three exponent primes always produce an unramified product for a primitive equality?](results/strategy.md#three-designated-exponents) · inconclusive · written (part)
- [Does the wider height estimate hold for cube-full coprime sums with two exact powers?](results/strategy.md#two-power-height-bound) · open · Lean (part)
- [Can a rational change of parameter descend using only the three prescribed multiplicities?](results/strategy.md#when-changing-the-isolated-term-can-lower-height) · proved · written

## Rational abc and power factors

- [Can three Siegel inequalities bound the largest exponent independently of all three bases?](results/abc.md#coupled-siegel-exponent-bounds) · proved · written, Lean (part)
- [Can effective abc reach the verified search range for three powers?](results/abc.md#effective-abc-at-the-beal-search-threshold) · open · written (part)
- [How much can three exact powers reduce the rational abc transfer threshold?](results/abc.md#eight-variables-for-three-powers) · proved · written, Lean (part)
- [What height bound follows for three power factors of small total cost?](results/abc.md#height-for-three-power-factors) · proved · written, Lean (part)
- [How large must the largest prime of each base be in terms of the radical exponent?](results/abc.md#least-largest-base-prime-at-positive-radical-exponent) · proved · written, Lean (part)
- [Can the signed integer replacements and Taylor probes meet the transfer budgets near the search threshold?](results/abc.md#minimum-size-for-the-one-target-abc-probes) · proved · written, Lean (part)
- [What height estimate does effective Mordell give for the even quartic descent?](results/abc.md#mordell-for-quartic-traces) · proved · written, Lean (part)
- [What is the minimum weight in the ordinary intersection of three divisibility tests?](results/abc.md#ordinary-test-minimum) · proved · written, Lean (part)
- [What uniform cutoff follows from the rational abc statement checked at MIT?](results/abc.md#rational-abc-cutoff-for-beal) · proved · written, Lean
- [Does effective Shafarevich apply directly to the four-point construction?](results/abc.md#shafarevich-for-the-cyclic-curve) · inconclusive · see record
- [Can a shared Bézout relation lower the rational vanishing threshold for three perfect powers?](results/abc.md#shared-bezout-for-rational-vanishing) · proved · written, Lean (part)
- [Can the support and tame discriminant be charged jointly?](results/abc.md#shared-local-siegel-cost) · proved · written, Lean (part)
- [How far can one lower the published logarithmic cutoff by fitting the intermediate one-target parameters?](results/abc.md#smaller-conditional-abc-cutoff-for-three-powers) · proved · written, Lean (part)
- [How much does low-order prime support cost on the degree-twelve cover for a sum with three power factors?](results/abc.md#spectral-loss-for-three-power-factors) · proved · written, Lean (part)
- [Can we bound the difference ratio when the binomial root is missing?](results/abc.md#uniform-height-for-binomial-difference-units) · proved · written, Lean (part)
- [Can a single numerator over the original ring clear a polynomial of Witt ratios with the predicted weighted denominator?](results/abc.md#witt-ratio-polynomial-clearance) · proved · written, Lean

## Polynomial tests and divisibility

- [Which denominators survive the cube substitutions on the first Wronskian layer, and when do the cube cofactors suffice to bound compatible lifts?](results/polynomials.md#cube-factors-on-the-first-wronskian-layer) · proved · written, Lean (part)
- [What is the least weighted degree for three simultaneous coordinate divisibilities on the integral three-power surface?](results/polynomials.md#degree-cost-of-three-coordinate-divisibilities) · proved · written, calculation (part)
- [Can volume or successive minima force a nonzero evaluation below the product of the three whole terms by imposing divisibility only at the given roots?](results/polynomials.md#kernel-cost-of-three-local-divisibilities) · proved · written, calculation (part)
- [Can the integral derivative minimum on each nonzero Wronskian layer be reduced, up to effective vanishing relative error, to at most two compatible large prime coordinates?](results/polynomials.md#large-prime-lifts-on-wronskian-layers) · proved · written, Lean (part)
- [Can distinct weighted degrees reduce the minimum cost at a prescribed order of vanishing?](results/polynomials.md#mixed-weights-and-transverse-orders) · proved · written, Lean (part)
- [What is the least coefficient size at each order of vanishing under simultaneous divisibility at all three terms?](results/polynomials.md#three-divisibilities-in-every-degree) · proved · written, Lean (part)
- [What controls the cost of prescribing one unit transverse derivative?](results/polynomials.md#three-inverses-for-a-unit-transverse-derivative) · proved · written, Lean (part)
- [Does M/M&#95;&#42; tend effectively to one uniformly over primitive three-power equalities?](results/polynomials.md#uniform-integer-derivative-ratio) · open · written (part)
- [Does the product bound for arithmetic derivatives force a height bound?](results/polynomials.md#why-the-derivative-product-does-not-bound-the-height) · proved · written, Lean (part)

## Fourth powers and trace fields

- [Does a single pair of quartic factors in one power class suffice to remove the larger exponent from the double logarithm?](results/quartic.md#double-log-height-from-opposite-quartic-factors) · proved · written, calculation (part)
- [Can dyadic localization bound the number of primitive septic triples in a trace class without a known reference solution?](results/quartic.md#dyadic-divided-differences-for-septic-traces) · proved · written, Lean (part)
- [Without bounding a, must the square part of U in the even quartic sum contain a prime beyond 17 outside the squarefree part, with multiplicity indivisible by its largest prime?](results/quartic.md#forced-outside-prime-in-nine-quartic-fields) · proved · written, Lean (part), calculation (part)
- [Which primes are forced onto U or Z if twice the Dickson trace is square?](results/quartic.md#local-tests-for-a-square-dickson-trace) · proved · written, calculation
- [How many triples can arise in primitive even-target sums V⁴+Uᵃ=Z⁷ with squarefree part below 512?](results/quartic.md#nine-septic-triples-below-512) · proved · written, Lean (part), calculation (part)
- [Can a cube and a square lower the cost of bounding an odd exponent?](results/quartic.md#odd-target-bound-from-a-cube-and-a-square) · proved · written, Lean (part)
- [Can the quartic label bound ignore large primes of depth two modulo four on the second companion?](results/quartic.md#odd-target-bound-from-one-quartic-coefficient) · proved · written
- [Does reciprocity prevent a single prime outside the quartic support list from supplying the joint character vector, especially if the square part must be the same at all listed split primes?](results/quartic.md#one-outside-prime-for-quartic-characters) · proved · written, Lean (part), calculation (part)
- [Can one simultaneous square class and power class in a quartic trace field exclude the nine remaining pairs at all heights for a finite range of prime exponents?](results/quartic.md#perfect-powers-in-nine-quartic-trace-fields) · proved · written, calculation (part)
- [Can the ideal above two and test elements supported on the squarefree part eliminate pairs beyond the ordinary unit calculation?](results/quartic.md#prime-classes-in-even-quartic-sums) · proved · written, calculation (part)
- [When exactly the opposite quartic factors agree in power classes, what prime support and exponent restrictions follow?](results/quartic.md#quadratic-unit-from-opposite-quartic-factors) · proved · written, calculation (part)
- [Can the quartic trace estimate avoid charging m for primes occurring to depth two modulo four when the quadratic root is missing?](results/quartic.md#quartic-height-from-the-squarefree-part) · proved · written, calculation (part)
- [Which orderings of the companions remove all odd primes of depth two modulo four away from the target characteristic?](results/quartic.md#quartic-inertia-and-the-common-ordering) · proved · written, Lean (part), calculation (part)
- [Does the perfect-power condition force a new obstruction when the target exponent divides the squarefree part?](results/quartic.md#ramified-exponent-in-quartic-sums) · proved · written, calculation (part)
- [What restricts the shifts of the negative trace signs uniformly in the squarefree part and prime degree?](results/quartic.md#shift-restrictions-for-quartic-traces) · proved · written, calculation (part)
- [For a fixed exponent prime, how many unit vectors can a split prime admit, how frequent is full rank and can arbitrarily large split primes still exclude a vector?](results/quartic.md#size-of-the-split-prime-trace-test) · proved · written, calculation (part)
- [What square relations does the exact fourth power impose on the conjugates of a generator of the smaller trace field?](results/quartic.md#square-classes-of-the-quartic-dickson-traces) · proved · written, calculation (part)
- [Can the quadratic character from a doubled quartic trace be obstructed on global units before the unknown bases are fixed?](results/quartic.md#unit-obstruction-in-even-quartic-sums) · proved · written, calculation (part)
- [How much does reduction at the exponent prime itself restrict the global unit vector, even at nonsplit primes or primes dividing U?](results/quartic.md#unit-vectors-at-the-quartic-exponent-prime) · proved · written, calculation (part)
- [If the target is deeply even, what does a nonsquare Dickson trace force in the class group?](results/quartic.md#unramified-squares-at-deep-even-targets) · proved · written, calculation (part)

## Small twists and paired descents

- [Can descent and Chabauty bound the number of global directions in the four remaining quintic trace fields?](results/descent.md#chabauty-on-quintic-trace-curves) · proved · written, Lean (part), calculation (part)
- [Which local conditions cut out the common companions for the paired Cassels test?](results/descent.md#common-local-images-for-the-paired-descent) · proved · written, Lean (part)
- [How closely must a surviving quintic direction approximate the local direction giving Y=0?](results/descent.md#deep-directions-in-four-quintic-fields) · proved · written, Lean (part), calculation (part)
- [Which companions detect the forced input in the higher-dimensional common septic Selmer spaces?](results/descent.md#detecting-companions-on-the-septic-quotients) · proved · written, Lean (part), calculation (part)
- [Which primitive positive triples satisfy V⁴+127Y²=Z⁷ with Z even?](results/descent.md#dyadic-descent-at-127) · proved · written, Lean (part), calculation (part)
- [Can the dyadic place detect every nonzero Selmer class and exclude a progression of abscissa orders?](results/descent.md#dyadic-detection-in-the-septic-field) · proved · written, Lean (part), calculation (part)
- [Do the selected short directions produce a second reverse point at 15 or extra points at 127?](results/descent.md#eight-septic-cover-searches) · bounded · calculation
- [Can three ramified residues and one simple residue rule out the surviving septic classes at 15 and 95?](results/descent.md#four-coordinates-on-septic-trace-curves) · proved · written, Lean (part), calculation (part)
- [Can the integration loss, divided difference bound and formal logarithm norm estimate be proved in Lean on a ramified disk?](results/descent.md#integration-of-ramified-logarithm-series) · proved · Lean
- [Can the first local Kummer tests on both septic quotients exclude a single candidate trace class?](results/descent.md#one-forced-class-on-both-septic-curves) · proved · written, Lean (part)
- [Can both 4-Selmer lifting tests for a single septic trace be compared uniformly?](results/descent.md#paired-cassels-test-for-septic-traces) · proved · written, Lean (part)
- [Which positive primitive triples with even Z solve V⁴+WY²=Z⁵ at W=31 or 71, and can either row contribute a Beal solution?](results/descent.md#primitive-quintic-sums-at-31-and-71) · proved · written, Lean (part), calculation (part)
- [Can the initial rank bounds of three for the quintic trace elliptic curves at W=7 and 111 be made exact?](results/descent.md#rank-one-in-two-quintic-trace-fields) · proved · written, Lean (part), calculation (part)
- [Do the companion classes at W=31 and 71 survive second descent, and what is the exact rank in each quintic field?](results/descent.md#rank-three-in-the-last-two-quintic-fields) · proved · written, Lean (part), calculation (part)
- [Which septic rank bounds at 95 and 127 drop under the Cassels–Tate pairing?](results/descent.md#second-descent-at-95-and-127) · proved · written, Lean (part), calculation (part)
- [How much dimension can the two septic Selmer groups lose in total on passing to the common space?](results/descent.md#shared-loss-for-septic-selmer-groups) · proved · written, Lean (part), calculation (part)
- [Can the tangent square class after adjoining √5 distinguish rational directions on a fixed quintic trace curve?](results/descent.md#tangent-classes-on-quintic-trace-curves) · proved · written, Lean (part), calculation (part)
- [What are the 2-Selmer dimensions of the two elliptic quotients in the five remaining septic trace fields?](results/descent.md#two-descent-in-five-septic-trace-fields) · proved · written, Lean (part), calculation (part)
- [Does comparing the rank-one logarithm at two places exclude the ramified power condition at 47, 79 and one class at 95?](results/descent.md#two-places-on-septic-trace-curves) · proved · written, Lean (part), calculation (part)
- [Can one exclude all primitive even-target quintic sums with squarefree part 7 or 111 by a global elliptic logarithm comparison?](results/descent.md#two-quintic-exclusions-by-elliptic-chabauty) · proved · written, Lean (part), calculation (part)

## Fixed exponent patterns

- [Using Kraus's hyperelliptic Jacobian J&#95;7(a,b), does p∤c hold unconditionally for every prime p≥2 in a⁷+b⁷=c^p?](results/signatures.md#all-prime-p-nmid-c-for-7-7-p) · proved · written, Lean (part), calculation (part)
- [For a¹¹+b¹¹=c^p, when does the representation reduce to a CM twist, and can the prime p divide c?](results/signatures.md#eleven-eleven-p-cm-reduction-and-all-prime-second-case) · proved · written, Lean (part), calculation (part)
- [For a¹³+b¹³=cⁿ, what follows for every n, for a prime divisor p of n, and for the second case when n=p?](results/signatures.md#four-divides-ab-and-second-case-for-13-13-p) · proved · written, Lean (part), calculation (part)
- [For a¹¹+b¹¹=c^n, does twisting the Type-2 Freitas curve E&#95;{(a,b)}^{(1,2,4)} by -11ε₄ over ℚ(ζ₁₁)^+ prove 4&#124;ab unconditionally for all exponents n≥2?](results/signatures.md#four-divides-ab-for-11-11-n) · proved · written, Lean (part), calculation (part)
- [Does every nontrivial primitive solution to a⁵+b⁵=c^n (n≥2) satisfy 4&#124;ab and eliminate level 400 (including 400d) for all primes p≥7?](results/signatures.md#four-divides-ab-for-five-five-p) · proved · written, Lean (part), calculation (part)
- [Does the full second case p&#124;abc fail on density 1 for a³+b³=c^p and density 1 (for p&#124;c) for a²+b³=c^p?](results/signatures.md#full-second-case-density-for-two-cubes-and-2-3-p) · proved · written, Lean (part), calculation (part)
- [For a⁷+b⁷=c^p, does 7∤c ⇔ 4&#124;ab hold for all exponents, does p∤H&#95;7(a,b) hold for all primes, and do the cross-branch second cases fail on density 1?](results/signatures.md#local-dichotomy-and-second-case-for-seven-seven-p) · proved · written, Lean (part), calculation (part)
- [For a^{19}+b^{19}=dc^p (p≥5, p≠19, no prime ℓ≡1 mod 19 dividing d) and Beal signature (19,19,n) (n≥2), does v₂(ab)≠1 hold unconditionally?](results/signatures.md#nineteen-nineteen-n-two-adic-exclusion) · proved · written, Lean (part), calculation (part)
- [For what prime densities is the second case p&#124;ab of a²+b³=c^p excluded?](results/signatures.md#second-case-density-for-2-3-p-and-3-4-p) · proved · written, Lean (part), calculation (part)
- [Does the second case p&#124;ab of a³+b³=c^p fail on a density-one set of primes?](results/signatures.md#second-case-density-one-for-two-cubes) · proved · written, Lean (part), calculation (part)
- [For X⁵+Y³=Z^p with 30∤Z and p∉P, do p∤Z (all-prime in Class (Z) and density 3/8 overall; density 1 across all primes), density-1 exclusion of p&#124;XYZ for both non-CM ghosts, and all-prime p∤Y on density 7/8 in Class (Z) hold?](results/signatures.md#second-case-exclusions-for-3-5-p) · proved · written, Lean (part), calculation (part)
- [For X⁵+Y³=Z^p, what does 30 ∣ Z force, and when do the restrictions in classes (S) and (Z) apply?](results/signatures.md#three-five-p-class-e-s-z-exclusions) · proved · written, Lean (part), calculation (part)
- [For Beal signature (3,4,p) (A⁴+b³=c^p, p≥11), do refined symplectic constraints eliminate X⁻&#95;{96a1}(p) and X⁻&#95;{864c1}(p), and do nodal/good-reduction sign-pinning, mod-2/Sturm B=288 congruences, and Open-Image Chebotarev yield all-prime second-case exclusions (density 3/8 for p&#124;c, p=13, 1093, and density 1 on the 25 non-CM cells)?](results/signatures.md#three-four-p-symplectic-and-second-case-exclusions) · proved · written, Lean (part), calculation (part)
- [What prime divisor congruence is forced when an odd prime divides both left exponents?](results/signatures.md#two-right-base-primes-at-a-shared-odd-exponent) · proved · Lean
- [Combining BCDF Vol. II Theorem 1.2 with our (7,7,p) local dichotomy, do 4&#124;ab and density-1 exclusion of p&#124;c hold unconditionally for a⁷+b⁷=c^n?](results/signatures.md#unconditional-four-divides-ab-and-p-nmid-c-for-7-7-p) · proved · written, calculation (part)

## Curves for the (3, 5, p) equation

- [How often do the fixed Jacobians force the varying exponent to divide C?](results/curves.md#density-of-the-forced-right-divisibility) · proved · written
- [How many full division fields survive the comparisons at 31 and 683?](results/curves.md#division-fields-at-exponent-thirty-one) · proved · written
- [Can a bound for an even base with one odd divisor be uniform in that divisor?](results/curves.md#joint-covers-for-an-even-base-with-one-odd-prime-divisor) · proved · written
- [What would a solution force on the genus-four Jacobian at exponent 19?](results/curves.md#rank-required-at-exponent-nineteen) · proved · written
- [What Mordell–Weil rank would the exponent-31 branch require?](results/curves.md#rank-required-at-exponent-thirty-one) · proved · written
- [Does every primitive Beal equality with all prime exponents at most 3510 have a retained odd witness?](results/curves.md#retained-witness-through-exponent-3510) · proved · written, Lean (part), calculation (part)
- [Does the divisibility branch at exponent 11 contain any primitive solution?](results/curves.md#three-five-eleven-divisibility-branch) · proved · written
- [Does the divisibility branch at exponent 19 contain any primitive solution?](results/curves.md#three-five-nineteen-divisibility-branch) · proved · written

## Frey curves and modular comparisons

- [Which effective even-exponent bounds follow from the available modularity tests?](results/modular.md#a-bound-for-the-exponent-on-the-even-base) · proved · written
- [What can a single outside cube force at large even-term exponent?](results/modular.md#a-bound-on-the-even-exponent-with-an-outside-cube) · proved · written
- [When do crossed divisibilities bound the even exponent effectively?](results/modular.md#a-bound-when-the-outside-primes-divide-opposite-bases) · proved · written
- [Can the even exponent be bounded when all three exponents divide the even base?](results/modular.md#a-height-bound-when-all-three-exponents-divide-the-even-base) · proved · written
- [Can a large exponent divide the base of its own cubic target?](results/modular.md#bounded-exponent-dividing-the-cubic-target) · proved · written, calculation (part)
- [Can rational two-dimensional comparisons account for the plus representation at varying outside exponents?](results/modular.md#conductor-tests-for-varying-exponents) · proved · written
- [What would a residual comparison with the complex conjugate require at a distinguishing place?](results/modular.md#conjugate-residual-comparisons-on-the-direct-companion-chart) · proved · written, calculation (part)
- [Can the explicit superelliptic height bound contradict the cubic growth of the even base?](results/modular.md#even-base-superelliptic-height-comparison) · proved · written, Lean (part)
- [Can an entire lowered newspace be eliminated without prescribing the second outside base?](results/modular.md#exclusions-from-entire-spaces-of-modular-forms) · proved · written
- [Do the prime exponents force a common divisor of the Frey modular degree?](results/modular.md#exponent-labels-in-one-modular-degree) · proved · written, Lean (part)
- [Can a minimal-level target have bounded trace degree as the even exponent grows?](results/modular.md#finiteness-when-one-lowered-form-has-bounded-trace-degree) · proved · written, Lean (part)
- [How often can the full plus factor admit an elliptic quotient?](results/modular.md#finiteness-when-the-frey-variety-has-an-elliptic-quotient) · proved · written
- [Can the cube-free and square-free remainders of the odd terms stay supported on a fixed set?](results/modular.md#finiteness-with-fixed-primes-in-the-cube-free-and-squarefree-parts) · proved · written
- [Do the three powers restrict congruences at the Frey curve’s own level?](results/modular.md#full-level-frey-congruence-primes) · inconclusive · written (part), Lean (part)
- [What are the two full products of the marked parameters on all prime-degree quotients?](results/modular.md#full-products-of-the-marked-isogeny-parameters) · proved · written, Lean (part), calculation (part)
- [What rank is forced by an actual bad prime on the marked cyclic quotient pairs?](results/modular.md#independence-of-the-marked-frey-isogeny-pairs) · proved · written, Lean (part), calculation (part)
- [What height comparison follows from the largest minimal discriminant of the three rational degree-two quotients of the normalized classical Frey curve?](results/modular.md#largest-discriminant-of-the-three-frey-quotients) · proved · written, calculation (part)
- [Can two primitive powers give a congruence prime outside the bad data at the exact Frey level?](results/modular.md#level-129-frey-congruence-index) · proved · written, calculation (part)
- [What does the level-135 branch force on the quintic base?](results/modular.md#level-135-quintic-base-restrictions) · proved · written
- [Which mutual Fermat quotients vanish when both edge labels on one whole term have singleton witnesses?](results/modular.md#mutual-congruences-for-two-singleton-edge-labels) · proved · written, Lean (part)
- [When must a prime away from the largest reduced exponent survive level lowering?](results/modular.md#odd-witness-away-from-exponent) · proved · written, Lean (part)
- [Which prime divisors can disappear from the rational comparison at a large common exponent?](results/modular.md#omitted-primes-in-a-bounded-conductor-frey-comparison) · proved · written
- [Can a single exceptional prime in an outside base force a contradiction at all heights?](results/modular.md#one-exceptional-prime-in-the-first-base) · proved · written
- [What must a full-level congruence prime divide where the two multiplicative signs differ?](results/modular.md#opposite-signs-at-full-frey-level) · proved · written
- [Can the prime 2 bound the exponent on the even term?](results/modular.md#pairing-at-two-for-the-even-target) · inconclusive · written (part), calculation (part)
- [What limits the precision of a congruence to a single lower-level eigenform?](results/modular.md#precision-of-a-single-lowered-eigenform) · proved · written
- [Which product of the odd-prime multiplicities of a primitive sum divides its classical modular degree?](results/modular.md#prime-to-six-valuation-product-in-the-modular-degree) · proved · written, Lean (part)
- [Which primitive triples can a chain of rational 2-isogenies reach?](results/modular.md#primitive-triples-reached-by-rational-2-isogenies) · proved · written
- [Can a pure power of two bound the even exponent for every fixed outside pair?](results/modular.md#pure-power-of-two-middle-base) · proved · written
- [Can the direct companion curve be isogenous to a curve over a totally real field?](results/modular.md#real-isogeny-descent-for-the-direct-companion-curve) · proved · written, Lean (part), calculation (part)
- [If every pair test fails, does a term prime to six have a prime exponent with a different witness prime?](results/modular.md#retained-companion-prime-when-all-three-pair-tests-fail) · inconclusive · written (part)
- [Can all eligible exponents fail the prime-divisor test at once?](results/modular.md#simultaneous-singleton-witnesses) · proved · written, Lean (part)
- [What descent is possible in the entire rational isogeny class of a Frey curve?](results/modular.md#the-complete-test-for-rational-isogeny-descent) · proved · written
- [How much of the even prime exponent must divide the optimal modular degree?](results/modular.md#the-even-exponent-in-the-classical-modular-degree) · proved · written
- [How do rational halves of the marked point determine the Frey mod-3 action?](results/modular.md#the-four-halves-determine-the-frey-mod-3-image) · proved · written, Lean (part)
- [Can the two trivial-solution CM comparison forms survive the place above 2?](results/modular.md#the-two-boundary-forms-at-the-even-prime) · proved · written
- [Can local inertia at the middle exponent distinguish the two boundary CM forms?](results/modular.md#two-cm-forms-at-the-middle-exponent) · proved · written
- [Which sign conditions must two lowered forms satisfy on the same Frey curve?](results/modular.md#what-the-two-modular-comparisons-exclude) · proved · written
- [When does minimality rule out a rational 3-isogeny?](results/modular.md#when-a-rational-3-isogeny-forces-descent) · proved · written

## Division fields and marked points

- [How much Jacobian rank do the scalar translates of the actual marked point force?](results/division.md#all-scalar-translates-on-the-marked-vector-curve) · proved · written
- [Can the prime multiplicities outside 2 and 3 have a common divisor greater than two?](results/division.md#common-exponent-of-multiplicities-outside-two-and-three) · proved · written, calculation (part)
- [Can the exponent prime itself bound a second exponent when no other prime survives?](results/division.md#companion-exponent-at-the-characteristic-prime) · open · written (part)
- [Which full companion multiplicities survive rational division on Yao’s six curves?](results/division.md#companion-multiplicities-in-yao-rational-division) · proved · written, Lean (part)
- [Can the largest prime left after removing fourth powers give a computable height bound?](results/division.md#effective-height-from-the-fourth-power-free-part) · inconclusive · written (part)
- [Can the two mixed comparisons lose the common 2-division field at large labels?](results/division.md#effective-transfer-and-irreducibility-of-the-mixed-two-torsion) · proved · written, Lean (part)
- [Which first valuations persist on all three marked charts?](results/division.md#first-valuations-on-the-three-marked-denominators) · proved · written, calculation (part)
- [Do bounded prime exceptions force a comparison with finitely many rational elliptic curves?](results/division.md#fixed-rational-curves-for-a-common-prime-exponent) · proved · written, calculation (part)
- [Which primitive sums can have all fourth-power witnesses away from six on the even term?](results/division.md#fourth-power-witness-on-an-odd-term) · proved · written, Lean (part)
- [Which residual Galois images can occur on the classical Frey curve?](results/division.md#full-galois-image-for-the-classical-frey-curve) · proved · written
- [How far must both class-group quotients lift at each prime?](results/division.md#higher-class-group-quotients-on-yao-curves) · proved · written, Lean (part)
- [Can both class-group maps descend to a field depending only on the prime?](results/division.md#norm-descent-to-untwisted-yao-torsion-fields) · proved · written, Lean (part), calculation (part)
- [Must a least-height counterexample have a prime above three of odd multiplicity?](results/division.md#odd-multiplicity-above-three-at-least-height) · inconclusive · written (part), calculation (part)
- [Must a prime at least five have odd multiplicity on an odd term?](results/division.md#odd-multiplicity-prime-on-an-odd-term) · inconclusive · written (part)
- [How much can extracting a power from the trace unit or its conjugate quotient save for every smaller exponent k?](results/division.md#power-depth-of-the-trace-quotient) · proved · written
- [Must a prime at least five survive after removing fourth powers?](results/division.md#prime-away-from-six-in-the-fourth-power-free-part) · proved · written, Lean (part)
- [Must a quadratic subfield of the Frey 8-division field ramify at a prime at least five?](results/division.md#quadratic-ramification-at-a-forced-fourth-power-prime) · proved · written, Lean (part)
- [How does the height depend effectively on the smallest fourth-power factor outside the given primes?](results/division.md#quartic-height-from-one-outside-fourth-power-factor) · proved · written, Lean (part)
- [How small must the original radical be for the weighted support test to work?](results/division.md#radical-cost-of-the-weighted-support-test) · proved · written, Lean (part)
- [Must one ramified prime also survive level lowering at an exponent of the same equality?](results/division.md#ramified-quadratic-prime-retained-at-an-exponent) · inconclusive · written (part), Lean (part)
- [What rank growth does an actual point of a full field force?](results/division.md#rank-forced-by-a-full-point-field) · proved · written
- [Can the unit pairs from the Frey isogenies bound the smallest exponent?](results/division.md#rank-of-unit-pairs-from-cyclic-frey-isogenies) · open · written (part)
- [Does the independent Selmer calculation rule out the point required on the quotient?](results/division.md#rank-zero-on-the-point-stabilizer-quotient) · inconclusive · see record
- [What must arbitrary generators containing a power of one trace quotient pay in height?](results/division.md#small-groups-for-one-trace-quotient) · proved · written, calculation (part)
- [Can intersections of the Frey division fields constrain distinct exponent labels?](results/division.md#the-intersection-of-the-frey-division-fields) · proved · written
- [Which shared 2-division field can occur off an odd whole cube at two large labels?](results/division.md#two-large-labels-off-an-odd-cube) · proved · written, Lean (part)
- [Can the primes left after removing fourth powers bound exponents on both odd terms?](results/division.md#two-odd-term-exponents-from-the-fourth-power-free-part) · proved · written, Lean (part)
- [Can the height test use only primes with large quotients that split over all three terms?](results/division.md#weighted-support-of-split-yao-quotients) · proved · written, Lean (part)
- [How much of the height is determined by a lifted point field and its integral fibre?](results/division.md#what-the-field-of-a-lifted-point-controls) · proved · written
- [Which dominant divisors of a square-free odd part survive the marked-component test?](results/division.md#which-primes-can-dominate-a-squarefree-odd-part) · proved · written
- [Does the projective-line quotient provide the independent rank bound needed to eliminate a full point field?](results/division.md#why-the-quotient-rank-test-is-parked) · proved · written

## Witness primes and failures of detection

- [Does failure of every retained-prime test bound an exponent on all three terms?](results/witness.md#all-three-exponents-after-total-witness-failure) · proved · written, Lean (part)
- [When both odd terms carry a prime label at least five, does disjoint witness failure bound every label on them?](results/witness.md#both-odd-term-exponents-after-disjoint-witness-failure) · proved · written, Lean (part)
- [What can the independent companion roots change in a forced-divisor test modulo a prime?](results/witness.md#companion-power-rescalings-at-a-base-prime) · proved · written, calculation (part)
- [Do the companion-power Hilbert symbols impose a nontrivial product above an individual base prime?](results/witness.md#companion-reciprocity-at-each-base-prime) · proved · written, Lean (part)
- [Which unit supplies the p-part of the two companion roots at a p-labelled base?](results/witness.md#companion-root-orders-at-a-designated-base) · proved · written
- [Which orders do the companion roots and the two quadratic norm ratios supply on the designated base?](results/witness.md#companion-root-subgroup-in-the-two-square-norms) · proved · written, Lean (part), calculation (part)
- [Does failure of the radical estimate force a prime that survives level lowering?](results/witness.md#cubic-primes-retained-on-the-radical-exceptions) · proved · written, Lean (part)
- [Can the curves from the two halves bound the exponent on the even term?](results/witness.md#even-exponent-from-the-two-signed-half-curves) · open · written (part)
- [Does the forced prime 11 eliminate the signed fifth-power row at its original depths?](results/witness.md#fifth-power-row-at-the-forced-prime-eleven) · proved · written, Lean (part), calculation (part)
- [Which pairs of smallest labels can occur along unbounded heights without a companion witness of odd multiplicity?](results/witness.md#finite-odd-witness-failures-outside-three-small-label-pairs) · proved · written, calculation (part)
- [Can the three powers force a forbidden prime to divide a base?](results/witness.md#force-forbidden-base-divisor) · open · written (part), counterexample (part)
- [Can the three powers force a prime on the designated base that its Frey curve rules out?](results/witness.md#forced-base-prime-incompatible-with-modular-comparison) · inconclusive · written (part), counterexample (part)
- [Can one prime force and contradict divisibility on the same base with three unbounded prime labels?](results/witness.md#forced-divisors-for-three-varying-prime-labels) · proved · written, calculation (part)
- [Which of the 52 compressed reciprocal-witness equations force a prime onto the designated base by reduction at one prime?](results/witness.md#forced-divisors-on-the-reciprocal-witness-equations) · bounded · written (part), calculation
- [Which primes can a retained odd prime forbid from dividing a designated power base?](results/witness.md#frey-forbidden-base-divisors) · proved · written, Lean (part), calculation (part)
- [Which residue determines the symplectic Frey Frobenius at each eligible divisor of the height base?](results/witness.md#frey-tate-digits-at-primes-of-the-height-base) · proved · written, Lean (part), calculation (part)
- [In which height ranges do the three powers force one off-characteristic prime of odd multiplicity indivisible by a companion label?](results/witness.md#joint-odd-witness-in-radical-and-large-label-ranges) · proved · written, Lean (part), calculation (part)
- [When do cubical or fourth-power companions give an exponent cutoff from the least witnesses?](results/witness.md#largest-exponent-with-cubic-or-quartic-companions) · proved · written, Lean (part)
- [Does the Frey curve modulo three give a new test at the forced cube-base primes?](results/witness.md#mod-three-frobenius-at-the-forced-cube-primes) · proved · written, Lean (part)
- [Can two terms detect each other’s exponents with a witness away from its prime label?](results/witness.md#off-diagonal-witness-on-a-mutually-detecting-pair) · inconclusive · written (part)
- [Must some base with a shared witness have a prime divisor congruent to one modulo its exponent?](results/witness.md#order-prime-on-a-base-with-a-shared-multiplicity-witness) · open · written (part), counterexample (part)
- [On the square branch, must a base with reciprocal witnesses have a prime divisor congruent to one modulo its exponent?](results/witness.md#order-prime-on-a-reciprocally-witnessed-square-branch-base) · inconclusive · written (part), calculation (part)
- [What global reciprocity law do the oriented primes on the actual height base satisfy?](results/witness.md#oriented-reciprocity-on-the-height-order-prime-product) · proved · written, Lean (part), calculation (part)
- [Does one radical bound with exponent below two thirds cover every reduced signature?](results/witness.md#radical-below-two-thirds) · open · written (part)
- [On the radical exceptions, exactly which placements give a ramified odd prime retained at an actual label?](results/witness.md#ramified-retained-primes-on-the-radical-exceptions) · proved · written, Lean (part)
- [Can the prime support be moved away from one modulo the witnessed exponent while preserving the global norm-generator class?](results/witness.md#ray-replacement-for-the-witnessed-norm-generator) · proved · written, calculation (part)
- [Which reduced signatures can escape the radical margin 1/156?](results/witness.md#reciprocal-radical-partition) · proved · written, Lean (part), calculation (part)
- [When does a height-to-radical bound force reciprocal witnesses on one pair with the forward witness away from its label?](results/witness.md#reciprocal-witnesses-at-bounded-radical-quality) · proved · written, Lean (part), calculation (part)
- [Does every least counterexample on the square branch supply reciprocal prime witnesses?](results/witness.md#reciprocal-witnesses-on-the-square-branch-at-every-height) · proved · written, Lean (part), calculation (part)
- [Are all 52 residual reciprocal-witness equations A^p+p^i B^p=2^j 3^k C^p (p∈{5,7}, 1≤i,j&lt;p, k≡2j mod p, gcd(A, p^i B, 2^j 3^k C)=1) with v₂(2^j 3^k C^p)≥5 impossible unconditionally, yielding all-height off-diagonal reciprocal witnesses whenever H≤R⁵?](results/witness.md#reciprocal-witnesses-v2-ge-5) · proved · written, Lean (part), calculation (part)
- [When do large exponent products force a prime that survives level lowering?](results/witness.md#retained-primes-from-large-exponent-products) · proved · written, Lean (part)
- [Can all base primes admit a local power at full depth on a composite designated summand when every eligible base misses the required divisor?](results/witness.md#simultaneous-power-congruences-at-the-primes-of-three-bases) · proved · written, calculation (part)
- [Does failure of every retained-prime test bound two exponents when no large exponent is shared?](results/witness.md#two-bounded-exponents-after-disjoint-witness-failure) · proved · written, Lean (part), calculation (part)
- [Does every primitive equality supply a retained prime or two bounded exponents?](results/witness.md#two-bounded-exponents-after-total-witness-failure) · proved · written, Lean (part), calculation (part)
- [Can every classical comparison form require unbounded trace degrees at two fixed least witnesses?](results/witness.md#unbounded-trace-degrees-at-two-fixed-witnesses) · proved · written, Lean (part), calculation (part)
- [What does verifying C(1093) and C(3511) force under total witness failure?](results/witness.md#wieferich-restrictions-on-total-witness-failure) · proved · written, Lean (part), calculation (part)

## Radicals and prime support

- [Can a fourth power and a square occur on different terms of a primitive Beal equality?](results/support.md#a-fourth-power-and-a-square-on-different-terms) · open · written (part)
- [Must the target of a sum of two cubes itself have a fourth-power-free prime beyond three?](results/support.md#a-fourth-power-free-prime-on-the-two-cube-target) · proved · written, Lean (part), calculation (part)
- [Can class-group localization eliminate primitive solutions for infinitely many whole middle bases?](results/support.md#an-infinite-family-excluded-by-the-class-group-test) · proved · written
- [Can two whole terms of a primitive three-power equality be fourth powers at any height?](results/support.md#at-most-one-whole-fourth-power) · proved · written
- [When are both outside primes forced into an even base of common odd multiplicity?](results/support.md#both-outside-exponents-must-divide-the-even-base) · proved · written
- [Must both outside primes divide the even base when its exponent grows?](results/support.md#both-outside-primes-divide-the-even-base-at-large-exponents) · proved · written
- [Must the cube and fourth-power tests succeed on the same term?](results/support.md#both-power-tests-on-one-term-at-every-height) · inconclusive · written (part), calculation (part)
- [Can two pair gcds have bounded reduced divisors along a sequence whose heights tend to infinity?](results/support.md#bounded-divisors-on-two-shared-exponent-pairs) · proved · written
- [How much of the even term belongs to both ordinary trace cofactors when the two odd-term ratios have roots?](results/support.md#common-cofactor-mass-on-the-even-term) · proved · written, Lean (part)
- [When does the radical force a prime that survives removal of both powers?](results/support.md#common-power-free-prime-from-the-radical) · proved · written, Lean (part), calculation (part)
- [Does adjoining the missing roots preserve both rational prime congruences?](results/support.md#common-trace-norm-after-adjoining-the-unit-roots) · refuted · written, counterexample
- [Can a retained prime bound the exponent of the term it divides?](results/support.md#companion-exponent-from-a-retained-prime) · proved · written, Lean (part)
- [If two terms are squares outside 2 and 3, must some pair have multiplicity gcd at most two?](results/support.md#detecting-pair-when-two-terms-are-squares-outside-six) · inconclusive · written (part)
- [Does a positive reciprocal gap give an effective height bound from the primes of odd multiplicity?](results/support.md#effective-height-below-two-thirds-for-square-root-indices) · proved · written, Lean (part), calculation (part)
- [Can heights be bounded effectively when all three pairs fail and the height is at most a fixed power of the radical?](results/support.md#effective-height-for-bounded-radical-quality) · inconclusive · written (part)
- [Can the exponent and the largest retained prime give a computable height bound?](results/support.md#effective-height-with-bounded-retained-primes) · open · written (part)
- [What effective exponent bound follows at a divisor meeting the two simultaneous order tests?](results/support.md#exponent-bound-at-an-admissible-base-divisor) · proved · written, Lean (part)
- [Are there finitely many heights in the cubic radical range for each bound on the primes of odd multiplicity?](results/support.md#finite-heights-with-bounded-odd-multiplicity-primes) · proved · written, Lean (part)
- [Can each term be a cube or fourth power outside fixed primes at infinitely many primitive heights?](results/support.md#finiteness-with-cubes-or-fourths-outside-fixed-primes) · proved · written
- [Can three genuine powers at squarefree part ten pass all the joint tests with unbounded least-label product relative to log height?](results/support.md#fixed-ten-family-passing-the-combined-exponent-tests) · proved · written, Lean (part), calculation (part)
- [Can simultaneous congruences on both whole summands transfer a shared exponent to a whole pair?](results/support.md#full-summand-congruences-with-no-shared-exponent) · proved · written, Lean (part), calculation (part)
- [Can a power S-unit equation bound the height as the base primes vary?](results/support.md#height-from-a-power-s-unit-equation) · inconclusive · written (part)
- [When does one unbounded prime on a summand give an effective cutoff at odd prime-power height?](results/support.md#height-from-a-sparse-summand-at-odd-prime-power-height) · proved · written, Lean (part), calculation (part)
- [Can the largest prime of odd multiplicity give a computable height bound in the cubic radical range?](results/support.md#height-from-the-largest-odd-multiplicity-prime) · open · written (part)
- [When can the exponents at all the base primes give a uniform height cutoff while the primes themselves vary?](results/support.md#height-from-three-prime-supports) · proved · written, Lean (part)
- [How much of a term must come from large primes when the other two exponents grow?](results/support.md#large-prime-factors-with-varying-companion-exponents) · proved · written, Lean (part)
- [How many distinct large summand primes follow from the divisors of an actual odd height index?](results/support.md#large-primes-on-each-summand-from-divisors-of-an-odd-height-index) · proved · written, Lean (part)
- [Do two primes forced by the equality bound the largest exponent?](results/support.md#largest-exponent-from-two-forced-primes) · inconclusive · written (part)
- [Does every fixed positive radical exponent give the requested linear bound for the median largest prime?](results/support.md#median-base-prime-at-positive-radical-exponent) · proved · written
- [Can the height bound use only the large primes whose multiplicities are coprime to six?](results/support.md#median-height-from-primes-of-multiplicity-coprime-to-six) · inconclusive · written (part)
- [Can divisibility by the three whole bases bound one exponent at fixed squarefree part?](results/support.md#one-exponent-from-divisibility-by-the-three-bases) · open · written (part)
- [Can the large exponent force a prime of prescribed order on the selected base?](results/support.md#orders-from-binomial-factor-ratios-at-the-selected-base) · open · written (part)
- [For given right-base primes, how many exponents can survive the depth test?](results/support.md#possible-exponents-for-a-given-set-of-base-primes) · proved · written
- [How many places and how large a regulator does each signed power S-unit normalization force?](results/support.md#power-s-unit-place-and-regulator-bounds) · proved · written, Lean (part), calculation (part)
- [How large a prime of p-divisible multiplicity must occur on each term when retained primes at p are bounded?](results/support.md#prime-size-in-each-term-with-bounded-retained-primes) · proved · written, Lean (part)
- [Does a rational half force a uniform radical bound below two thirds?](results/support.md#radical-bound-on-the-rational-half-branch) · proved · written, Lean (part), calculation (part)
- [Can several retained odd primes exclude all choices of their nonzero multiplicities?](results/support.md#several-exceptional-primes-in-the-first-base) · proved · written
- [Can exact divisibility at the selected base improve the prime bound?](results/support.md#simultaneous-binomial-approximation-at-the-selected-base) · open · written (part)
- [In which prime progressions does a large exponent also have to divide the even base?](results/support.md#three-exponents-divide-even-base-in-density-one-progressions) · proved · written
- [Can three genuine powers with bounded retained primes pass simultaneous addition congruences with large primes in every denominator?](results/support.md#three-large-denominators-with-bounded-retained-primes) · proved · written, calculation (part)
- [Can all three whole-base order tests fail on an exact primitive sum with the requested powers at the tested places?](results/support.md#three-whole-base-order-obstructions-at-fixed-squarefree-part) · proved · written, Lean (part), calculation (part)
- [What uniform height rate follows from a single base when both companion exponents may vary?](results/support.md#triple-log-height-from-the-least-largest-base-prime) · proved · written, Lean (part)
- [How quickly must the median largest base prime grow using the signed power and both smooth supports?](results/support.md#triple-logarithmic-height-from-two-smooth-terms) · proved · written, calculation (part)
- [Can the marked point of a primitive three-power equality have a rational half when two actual terms are cubes?](results/support.md#two-cube-terms-exclude-a-rational-half) · proved · written
- [Can the squarefree part of the product bound two of the three exponents at every height?](results/support.md#two-exponents-from-the-squarefree-part-of-the-product) · open · written (part), Lean (part), calculation (part)
- [Does the squarefree part bound two exponents when every large exponent divides another term?](results/support.md#two-exponents-when-every-large-label-divides-a-companion) · open · written (part)
- [Can small-prime factors in a left base lead to a finite search?](results/support.md#what-small-primes-contribute-to-the-left-bases) · proved · written
- [Which divisors may occur in the unmatched exponent when the other two powers have exponent p?](results/support.md#which-exponents-can-occur-when-the-right-term-is-a-matching-power) · proved · written
- [Which pair gcds can survive when two and three occupy different terms?](results/support.md#whole-pair-restrictions-in-the-split-placement) · proved · written, Lean (part)

## Remainders and companion powers

- [Can an odd prime in the squarefree part of the larger summand or the height bound its exponent?](results/remainders.md#a-companion-exponent-from-the-gap-curve-denominators) · open · written (part)
- [Does one controlled second denominator give an effective companion exponent bound at fixed gap squarefree part?](results/remainders.md#a-companion-label-bound-with-a-controlled-second-pole) · proved · written
- [When do a few middle-base primes give an effective height bound?](results/remainders.md#a-finite-search-when-a-few-primes-carry-a-fixed-share-of-the-even-base) · proved · written
- [Does an odd divisor of the smaller summand bound its exponent at fixed gap squarefree part?](results/remainders.md#an-odd-prime-bounds-the-smaller-summand-exponent) · proved · written, Lean (part), calculation (part)
- [Can both comparisons at a common boundary be realized locally with nonzero controlled term?](results/remainders.md#boundary-comparisons-for-the-two-companions) · proved · written, Lean (part), calculation (part)
- [Does the characteristic prime retain residual inertia or have a matching good specialization in the companion comparison?](results/remainders.md#characteristic-prime-inertia-and-local-match) · proved · written, Lean (part)
- [What coefficient congruences hold at an exponent prime that divides an actual companion?](results/remainders.md#coefficient-tests-at-large-exponents-dividing-companions) · proved · written, Lean (part), calculation (part)
- [Can the prime two be removed at large exponent on a signed three-root Frey curve?](results/remainders.md#dyadic-conductor-of-the-three-root-differences) · proved · written, Lean (part), calculation (part)
- [Which trace primes bound the exponent of the even term?](results/remainders.md#even-target-bound-from-mixed-and-quartic-comparisons) · proved · written, Lean (part), calculation (part)
- [What simultaneous exact trace values are necessary if heights grow with one controlled remainder?](results/remainders.md#exact-joint-projective-traces-at-one-controlled-remainder) · proved · written, Lean (part)
- [Can a subfield of the auxiliary radicals remove ramification at both exclusive types?](results/remainders.md#exclusive-inertia-in-the-two-remainder-fields) · proved · written, calculation (part)
- [Does one controlled cube or fourth power suffice for finiteness?](results/remainders.md#finiteness-from-one-cube-or-fourth-power-remainder) · open · written (part)
- [Can we prove finiteness without bounding the small target primes?](results/remainders.md#finiteness-from-the-median-of-cube-and-fourth-power-remainders) · proved · written, Lean (part)
- [Can a genuine equality match the boundary curves globally?](results/remainders.md#global-images-against-the-boundary-comparisons) · open · written (part)
- [How much of the height can the square or cube remainder of the rough term bound separately?](results/remainders.md#median-height-from-either-power-remainder) · proved · written, calculation (part)
- [Which two prime medians suffice to bound two actual labels?](results/remainders.md#median-label-from-two-prime-medians) · proved · written, Lean (part), calculation (part)
- [Can both companions miss all small odd primes in the square relaxation?](results/remainders.md#missing-trace-primes-with-one-controlled-remainder) · proved · written, Lean (part)
- [Which small cube-free or squarefree parts of the even power force the two odd terms to detect the partner's exponent?](results/remainders.md#odd-pair-detection-from-the-even-term) · proved · written
- [Does one bounded companion label suffice with one controlled remainder?](results/remainders.md#one-controlled-remainder-and-a-bounded-companion) · proved · written, Lean (part)
- [Do the two coprime halves of the odd square roots force a pair of terms with multiplicity gcd at most two?](results/remainders.md#pair-detection-from-the-two-odd-squares) · proved · written, Lean (part)
- [Which simultaneous power conditions on a finite list of binary forms remain?](results/remainders.md#paired-binary-forms-for-one-controlled-remainder) · proved · written, Lean (part), calculation (part)
- [How large can the radical be if all three pairs fail the multiplicity test outside two and three?](results/remainders.md#radical-when-all-three-pairs-fail) · proved · written
- [Must a shared exponent survive when the factors of 2 and 3 are restored?](results/remainders.md#shared-exponent-on-two-whole-terms) · inconclusive · written (part)
- [Which signed cubics from the two companion charts and their rational degree-two images have a real field and a removable prime?](results/remainders.md#signed-two-isogeny-levels-on-the-companion-charts) · proved · written, Lean (part), calculation (part)
- [Can a single primitive integer sum realize the prescribed depths at all the incident exponent primes?](results/remainders.md#simultaneous-carrier-depths-on-primitive-conic-sums) · proved · written, Lean (part), calculation (part)
- [Can the two modular comparisons agree on the same parameters?](results/remainders.md#simultaneous-traces-for-one-controlled-remainder) · refuted · written
- [Can the trace at 3 rule out the remaining modular comparisons at fixed N?](results/remainders.md#the-trace-at-three-for-square-or-twice-square-smaller-summands) · open · written (part), calculation (part)
- [If one term is a whole fourth power, does the squarefree part bound a second label?](results/remainders.md#two-bounded-labels-with-a-whole-fourth-power) · proved · written, Lean (part)
- [Can both exclusive types occur at arbitrary prescribed primes after exact addition with two genuine smooth powers?](results/remainders.md#two-smooth-powers-with-prescribed-exclusive-depths) · proved · written, calculation (part)

## Gaps between powers

- [How close can the smallest and largest bases of a primitive three-power equality be?](results/gaps.md#base-sizes-and-balanced-powers) · proved · written
- [Do a bounded inverse denominator and any bounded power exponent give a height cutoff?](results/gaps.md#bounded-power-at-a-bounded-inverse-denominator) · proved · written, Lean (part)
- [Do the first two Cohn doublings above the cutoff pass the proposed height bound?](results/gaps.md#cohn-first-two-doublings) · bounded · calculation
- [What prime growth would the proposed height bound force on the Cohn orbit?](results/gaps.md#cohn-necessary-prime-product) · proved · written, Lean (part)
- [Does the inverse denominator alone bound the height when two terms share a power exponent?](results/gaps.md#common-powers-at-a-bounded-inverse-denominator) · proved · written, Lean (part)
- [When do the same signed roots require different absolute traces at conjugate places?](results/gaps.md#different-trace-magnitudes-at-conjugate-gap-primes) · proved · written, Lean (part), calculation (part)
- [Does one smooth coordinate of the extracted sum bound the original height effectively?](results/gaps.md#effective-height-from-a-smooth-descended-gap-coordinate) · proved · written, calculation (part)
- [Can the summand difference give a double-logarithmic bound for the even exponent?](results/gaps.md#even-term-valuation-on-the-summand-gap-curve) · proved · written, Lean (part), calculation (part)
- [How do the three exponent pairs and their remainders restrict nearly equal summands?](results/gaps.md#exponent-remainders-for-near-equal-summands) · proved · written, Lean (part)
- [Which rational classes give a height-independent even depth on a fixed gap curve?](results/gaps.md#first-dyadic-digit-on-the-summand-gap-curve) · proved · written, Lean (part), calculation (part)
- [Does bounding the median label give an effective height cutoff from the prime divisors of any one base?](results/gaps.md#height-from-any-base-with-bounded-median) · proved · written, Lean (part)
- [When do the two normalized Catalan roots give a uniform height cutoff?](results/gaps.md#height-from-one-base-at-bounded-catalan-degree) · proved · written, Lean (part)
- [Can the prime factors of any one base bound the height when the radical estimate fails?](results/gaps.md#height-from-one-base-on-the-radical-exceptions) · proved · written, Lean (part)
- [Do the primes of one base give a height cutoff when the other two exponents coincide?](results/gaps.md#height-from-one-base-opposite-equal-exponents) · proved · written
- [Can the primes of one base bound the height when both companion exponents grow?](results/gaps.md#height-from-one-base-with-varying-companion-exponents) · inconclusive · written (part)
- [Can an exact difference of one bound the height?](results/gaps.md#height-from-the-least-inverse-denominator) · inconclusive · written (part)
- [How many exponents can give a power within a square-root gap below C^u?](results/gaps.md#how-many-right-exponents-can-leave-a-small-gap) · proved · written
- [Do nearly equal summands bound the product of the two largest exponents?](results/gaps.md#largest-exponent-pair-near-equal-summands) · inconclusive · written (part)
- [Can the height bound the product of the two smallest exponents?](results/gaps.md#least-exponent-product-against-height) · inconclusive · written (part)
- [How does the common dyadic depth of the odd bases restrict the two smallest exponents?](results/gaps.md#least-exponent-product-at-common-dyadic-depth) · proved · written, Lean (part)
- [Does the full congruence at 2 bound the two smallest exponents?](results/gaps.md#least-exponent-product-at-full-dyadic-precision) · refuted · written, Lean (part)
- [Must two different bases have prime factors at least a constant times log log of the height?](results/gaps.md#median-largest-base-prime-and-height) · inconclusive · written (part)
- [Can a two-torsion translate of the detecting point be a rational double?](results/gaps.md#no-rational-half-on-the-summand-gap-curve) · proved · written, Lean (part)
- [Which odd terms supply their own fixed-N prime for the gap-curve valuation bound?](results/gaps.md#nonsquare-odd-term-exponents-on-the-summand-gap-curve) · proved · written
- [Where does the squarefree gap invariant force an odd prime above three?](results/gaps.md#odd-primes-of-the-gap-invariant-in-every-placement) · proved · written, Lean (part)
- [Does one bounded label give finitely many primitive heights at a fixed gap square class?](results/gaps.md#one-bounded-label-gives-finite-heights-on-the-summand-gap-curve) · proved · written, Lean (part), calculation (part)
- [How large a prime divisor must each base have when the radical estimate fails?](results/gaps.md#prime-divisor-growth-on-the-radical-exceptions) · proved · written, Lean (part)
- [Can rational doubling bound the even exponent independently of height?](results/gaps.md#rational-doubling-and-the-even-exponent-on-the-gap-curve) · open · written (part), calculation (part)
- [When can the larger summand's prime reach the smaller prefactor at the original gap invariant?](results/gaps.md#signed-gap-quotient-and-ordering-after-height-extraction) · proved · written, Lean (part), calculation (part)
- [What prime support is necessary when one of the two summands is a square?](results/gaps.md#square-summand-forces-prime-above-eleven) · proved · written
- [Which actual endpoint primes can match the four dyadic reference twists?](results/gaps.md#the-endpoint-trace-test-for-the-dyadic-twist) · proved · written, Lean (part), calculation (part)
- [How large is the gap below a power of h^r+1?](results/gaps.md#the-gap-below-a-right-hand-power) · proved · written
- [Does extracting the height power give a smaller sum where the exponent bound applies?](results/gaps.md#the-gap-invariant-after-extracting-the-height-power) · open · written (part)
- [Can the three square roots bound the smaller summand’s exponent at fixed N?](results/gaps.md#the-smaller-summand-exponent-from-three-square-roots) · open · written (part)
- [Does the squarefree part bound two exponents when two terms share an odd prime exponent?](results/gaps.md#two-bounded-exponents-when-a-prime-label-is-shared) · open · written (part)
- [When does the radical of the right base bound the height effectively?](results/gaps.md#when-the-right-hand-primes-give-a-finite-search) · proved · written

## Squares and fourth powers

- [Can an odd prime forced by the squarefree parts distinguish the global comparisons?](results/squares.md#a-forced-odd-prime-in-the-global-gap-curve-comparison) · open · written (part), calculation (part)
- [Can the two summands of a primitive Beal equality be a fourth power and a square?](results/squares.md#a-fourth-power-and-a-square-as-summands) · proved · written
- [Can the actual roots supply a non-CM target matching at two and three for every sign?](results/squares.md#a-matching-twist-for-the-even-larger-summand) · proved · written, Lean (part), calculation (part)
- [Can both companion choices fail the valuation test on an exact sum with fixed D and locally compatible labels?](results/squares.md#blocked-square-target-orderings-on-fixed-square-class-sums) · proved · written, Lean (part), calculation (part)
- [How large must the obstructing prime products on both companions be at a common removed prime?](results/squares.md#both-companion-prime-products-at-a-removed-prime) · proved · written
- [When does a prime on a power input bound an actual label in terms of the squarefree part?](results/squares.md#bounded-label-from-an-omitted-square-target-input-prime) · proved · written
- [Can a primitive Beal equality in three squares have minimum height?](results/squares.md#descent-from-a-primitive-equality-in-three-squares) · proved · written, calculation (part)
- [When do the two coordinate powers descend through the even half of the square-norm root?](results/squares.md#descent-from-the-even-half-of-a-square-norm-root) · proved · written, calculation (part)
- [Do the two odd powers force a smaller equality when the squarefree part of the product is two?](results/squares.md#descent-from-the-two-odd-powers-at-squarefree-part-two) · open · written (part), Lean (part), calculation (part)
- [When does twice the even half of the odd square roots give a smaller three-power equality?](results/squares.md#descent-from-twice-the-even-half) · proved · written, Lean (part)
- [If two terms are squares outside 2 and 3 and the even term is divisible by 64, must some pair detect both labels?](results/squares.md#detecting-pair-at-high-dyadic-depth-with-two-stripped-squares) · proved · written
- [Can the two odd terms bound the power of 2 in the even term?](results/squares.md#dyadic-depth-from-both-odd-targets) · refuted · written, calculation (part), counterexample
- [What are the lowered levels and the signed trace at three over the raw root fields?](results/squares.md#dyadic-level-and-marked-trace-at-three) · proved · written, Lean (part), calculation (part)
- [Which local square class detects deeper dyadic multiplicity in a fourth power with coefficients 4 and b²?](results/squares.md#dyadic-square-class-for-a-variable-cubic-coefficient) · proved · written, calculation (part)
- [Which elliptic targets can realize the marked trace and the dyadic inertia?](results/squares.md#elliptic-targets-for-the-marked-trace-at-three) · proved · written, calculation (part)
- [Which signed cubic equations remain when a fourth power and a second square occur in a primitive three-power equality?](results/squares.md#even-cubic-reduction-for-a-fourth-power-and-a-square) · proved · written, Lean (part), calculation (part)
- [Which signed orderings give a weight-two comparison at a level supported on the squarefree part and two?](results/squares.md#exact-square-target-level-at-the-squarefree-part) · proved · written, Lean (part), calculation (part)
- [How are the genus-two covers and their primitive scales computed?](results/squares.md#explicit-genus-two-covers-for-two-cubic-coefficients) · proved · written, calculation (part)
- [Can quadratic descent bound the height exponent when each summand has one obstructing prime?](results/squares.md#exponent-bound-after-quadratic-descent-with-one-obstruction-per-summand) · open · written (part), calculation (part)
- [Are there finitely many square-branch heights at each fixed radical quality below six?](results/squares.md#finite-square-norm-heights-below-radical-quality-six) · proved · written
- [Which companion label can occur on the even term of the 588 partition?](results/squares.md#forced-fifth-power-on-the-588-partition) · proved · written, calculation (part)
- [Can a fourth power occur on the square branch at any height?](results/squares.md#fourth-power-on-the-square-branch-at-any-height) · proved · written, calculation (part)
- [Which primitive equality can carry a whole fourth power when the multiplicities above three are even?](results/squares.md#genus-two-reduction-for-a-square-branch-fourth-power) · proved · written, Lean (part), calculation (part)
- [What field do the two square-target curves share when each weighted input obstructs the bounded level?](results/squares.md#joint-image-of-two-square-target-curves) · proved · written, Lean (part)
- [Which repeated prime and fourth-power placements can occur when all multiplicities above three are even?](results/squares.md#label-restrictions-with-even-multiplicities-above-three) · proved · written
- [Which signed square-target inputs exclude a rational 5-line on the marked Frey curve at high dyadic depth?](results/squares.md#marked-ten-isogeny-obstruction-for-a-signed-square-target) · proved · written, Lean (part), calculation (part)
- [Can one prime satisfy both multiplicity tests when the height is at most the cube of the radical?](results/squares.md#odd-multiplicity-witness-away-from-a-companion-exponent) · open · written (part)
- [Which odd prime multiplicities must occur in each half when the squarefree part of the product is two?](results/squares.md#odd-prime-multiplicities-on-both-twice-square-halves) · proved · written, Lean (part)
- [Can a small prime divisor bound an exponent when both modular levels grow?](results/squares.md#one-bounded-exponent-when-both-square-target-levels-grow) · open · written (part)
- [Can extracting the real and imaginary roots in either order give the same smaller point on the square branch?](results/squares.md#ordered-quadratic-roots-on-the-square-branch) · proved · written, calculation (part)
- [Can the removed trace and both cross traces pass at unbounded residual primes and two exact singleton levels?](results/squares.md#paired-trace-tests-at-moving-prime-levels) · proved · written, calculation (part)
- [Can both neighbors of an even integer with at most one odd prime divisor be proper powers?](results/squares.md#perfect-powers-neighboring-an-even-integer-with-one-odd-prime) · proved · written, Lean (part), calculation (part)
- [Can a sixth power, a repeated reduced label, or the label set {3,5,7} occur on the square branch at any height?](results/squares.md#possible-prime-labels-on-the-square-branch) · proved · written, Lean (part), calculation (part)
- [Can the quartic comparison discard primes missing from the squarefree part?](results/squares.md#projective-conductor-of-the-quartic-comparison) · open · written (part), calculation (part)
- [Can the rank of the genus-two Jacobian decide the remaining partition at 588?](results/squares.md#rank-and-eligible-points-on-the-588-genus-two-curve) · refuted · written, calculation (part)
- [What is the exact rational rank of the Jacobian of the surviving sextic at 588?](results/squares.md#rank-two-on-the-588-genus-two-curve) · proved · written, calculation (part)
- [Are the four known rational points the only ones on the fourth-power curve?](results/squares.md#rational-points-on-the-square-branch-fourth-power-curve) · proved · written, calculation (part)
- [Do two odd square terms force reciprocal prime witnesses at every height?](results/squares.md#reciprocal-witnesses-with-two-odd-square-terms) · proved · written, Lean (part)
- [Which reduced exponents can still occur on the term carrying 7?](results/squares.md#remaining-prime-label-with-cubic-coefficients-4-and-49) · proved · written
- [Do the squarefree parts of the two summands bound the exponent on an odd right base?](results/squares.md#right-exponent-from-two-squarefree-summand-parts) · inconclusive · written (part), calculation (part)
- [Can both norm factors have all the tested local roots while the even half has maximal exponent one and its double has maximal exponent two?](results/squares.md#simultaneous-local-norm-roots-without-a-higher-even-half) · proved · written, calculation (part)
- [Which dyadic depths and signed placements can survive failure of all three pairs with two stripped squares?](results/squares.md#single-split-fifth-power-for-a-failed-square-pair) · proved · written, Lean (part)
- [Must a failure of all three pair tests have height above the sixth power of its radical?](results/squares.md#sixth-power-height-exclusion-when-all-three-pairs-fail) · proved · written, Lean (part), calculation (part)
- [Can the square branch be ruled out whenever the height is at most the cube of the radical?](results/squares.md#square-branch-height-exceeds-the-cube-of-the-radical) · proved · written, Lean (part)
- [Which even pair gcds and dyadic depths survive the square-target comparison?](results/squares.md#square-pair-restrictions-at-the-two-small-primes) · proved · written, Lean (part)
- [Which primitive divisors does the square norm place on the two halves and the odd leg?](results/squares.md#three-orders-in-a-square-norm-lehmer-pair) · proved · written, calculation (part)
- [Can three distinct whole terms each have a successful square-target comparison above the removed-prime bound?](results/squares.md#three-square-target-comparisons-force-a-bounded-label) · proved · written, Lean (part)
- [Which two prime exponents and cubic targets does a pair failure with two stripped cubes supply?](results/squares.md#two-cubic-targets-from-distinct-shared-primes) · proved · written
- [How many odd primes must divide the even base when both odd terms are squares?](results/squares.md#two-odd-primes-in-the-even-base-of-an-odd-square-equality) · proved · written, Lean (part)
- [Do two terms always have a bounded exponent or a modular comparison of bounded level?](results/squares.md#two-term-level-lowering-at-the-squarefree-part) · open · written (part)
- [Can two terms already rule out every common exponent above two after removing 2 and 3?](results/squares.md#two-terms-detect-common-exponents-outside-two-and-three) · inconclusive · written (part), Lean (part)
- [Is there an effective upper bound on the prime exponent of the complementary cubic power?](results/squares.md#uniform-exponent-bound-for-the-complementary-cubic-power) · open · written (part)

## Cubes, partitions and halving

- [How often can the marked point have a rational half for a fixed pair of outside primes?](results/cubes.md#a-nonzero-cubic-two-descent-class-at-large-exponents) · proved · written
- [Can the norm-one unit for b³−1 exclude all cube sizes at every sufficiently large prime exponent apart from the class number exceptions?](results/cubes.md#all-large-primes-in-the-moving-cubic-family) · proved · written, calculation (part)
- [Must some base have a prime divisor congruent to one modulo its own prime exponent?](results/cubes.md#base-divisor-congruent-to-one-modulo-its-exponent) · inconclusive · written (part), counterexample (part)
- [If every pair fails and two terms are cubes outside 2 and 3, must another pair share a bounded prime exponent?](results/cubes.md#bounded-prime-on-a-second-pair-when-two-terms-are-cubes) · proved · written
- [How large must the product of retained companion primes be at a target divisible by three?](results/cubes.md#classical-level-bound-at-a-target-divisible-by-three) · proved · written, Lean (part)
- [Which prime exponents does the forced CM comparison exclude on the two complementary sextics?](results/cubes.md#cm-restriction-on-the-complementary-sextic-powers) · proved · written, Lean (part), calculation (part)
- [What does the cube-free product force on the associated cubic curve?](results/cubes.md#cubic-descent) · proved · written
- [Do two terms that are cubes outside two and three force a detecting pair at every height?](results/cubes.md#detecting-pair-when-two-terms-are-cubes-outside-six) · proved · written, Lean (part)
- [Which multiplier does a cubic comparison require at the even target?](results/cubes.md#dyadic-multiplier-of-a-cubic-comparison) · proved · written
- [Can the height be bounded effectively from the cube-free part of the product?](results/cubes.md#effective-height-at-fixed-cube-free-product) · inconclusive · written (part), Lean (part)
- [Which even cube-free products force all coefficient primes onto one term and exclude a primitive equality?](results/cubes.md#even-cube-free-products-with-only-constant-assignments) · proved · written, Lean (part), calculation (part)
- [What denominator and multiple do the two isogenies actually supply on the Fermat cubic?](results/cubes.md#fermat-cubic-denominator-and-lift) · proved · written, Lean (part), calculation (part)
- [Does fixing the cube-free part of the product leave only finitely many heights?](results/cubes.md#finiteness-at-fixed-cube-free-product) · proved · written, Lean (part), calculation (part)
- [Do the cube-free parts of two terms suffice for finiteness?](results/cubes.md#finiteness-at-two-fixed-cube-free-parts) · inconclusive · written (part)
- [Can divisibility at 2 or 3 force a fixed good prime into the very same cube coordinate?](results/cubes.md#forced-denominator-primes-at-small-cube-classes) · proved · written, calculation (part)
- [Must failure of all three pair tests put the height above the fourteenth power of the radical?](results/cubes.md#fourteenth-power-height-exclusion-when-all-three-pairs-fail) · proved · written, Lean (part)
- [Which exponent labels preclude a rational half of the marked cubic point?](results/cubes.md#fourth-powers-and-repeated-exponents-rule-out-rational-halves) · proved · written
- [Can a forced fourth power be tested on an explicit list of genus-two curves?](results/cubes.md#genus-two-covers-for-a-forced-fourth-power) · inconclusive · written (part), calculation (part)
- [What exactly obstructs a p-th root of the primitive cubic norm-one factor?](results/cubes.md#ideal-and-unit-criterion-for-the-cubic-factor) · proved · written, Lean (part), calculation (part)
- [Does the cubic point have to be primitive when two bases are squarefree?](results/cubes.md#indivisible-cubic-point-from-two-squarefree-bases) · proved · written
- [Can the three power roots lift the generic point of the cubic through an isogeny?](results/cubes.md#isogeny-lift-after-adjoining-the-three-power-roots) · proved · written, Lean (part)
- [What are the simultaneous denominator depths at two and three on the two signed charts?](results/cubes.md#joint-denominator-depths-at-six-and-twelve) · proved · written, Lean (part), calculation (part)
- [What joint Galois image and comparison levels do the signed half curves have at the three true labels?](results/cubes.md#joint-image-of-the-two-signed-half-curves) · proved · written, Lean (part), calculation (part)
- [Which target exponents can themselves divide a cubic companion?](results/cubes.md#moving-target-prime-dividing-a-cubic-companion) · proved · written, Lean (part), calculation (part)
- [Can a nonaxis rational comparison pass both exact companion powers at every retained prime?](results/cubes.md#nonaxis-comparison-at-two-fixed-cube-free-parts) · proved · written, Lean (part), calculation (part)
- [Can a nonzero global norm-one unit pass the tests at every companion prime?](results/cubes.md#nonzero-unit-compatible-at-the-companion-primes) · proved · written, calculation (part)
- [Is the normalized cubic factor itself a p-th power?](results/cubes.md#norm-one-class-of-the-designated-power) · inconclusive · written (part)
- [Must one prime survive removal of both cubes and fourth powers?](results/cubes.md#one-prime-in-the-cube-free-and-fourth-power-free-parts) · inconclusive · written (part)
- [Does a Beal power survive as the denominator of a multiple on the Fermat cubic?](results/cubes.md#perfect-power-denominator-on-the-fermat-cubic) · inconclusive · written (part)
- [Can primes other than 3 obstruct the required multiplicities in a rational partition?](results/cubes.md#power-multiplicities-in-a-rational-cube-partition) · proved · written, calculation (part)
- [Does every counterexample have a prime at least five left after removing cubes?](results/cubes.md#prime-beyond-three-in-the-cube-free-product) · proved · written, Lean (part)
- [Which primitive binary forms give the complementary value after imposing the square?](results/cubes.md#primitive-binary-forms-for-the-complementary-cubic-power) · proved · written, Lean (part), calculation (part)
- [Can a new denominator prime bound the index of a three-power point?](results/cubes.md#primitive-denominator-primes-at-the-largest-index-prime-power) · inconclusive · written (part), calculation (part)
- [What are the height, ideal norms and rational-prime contributions of the smaller products at the four conjugate halves?](results/cubes.md#quartic-half-norms-and-ramification) · proved · written, Lean (part), calculation (part)
- [Can the four conjugate halves give a radical bound over the rationals?](results/cubes.md#radical-bound-from-the-four-conjugate-halves) · inconclusive · written (part), calculation (part)
- [Which odd primes detect failure of an isolated term to be a pth power through Kummer inertia?](results/cubes.md#ramification-at-the-proposed-third-exponent) · proved · written
- [When does a sum of two rational cubes certify that every rational assignment is constant?](results/cubes.md#rank-one-cube-sums-with-constant-rational-assignments) · proved · written, calculation (part)
- [Can rational points exclude cube-free products that pass the local tests?](results/cubes.md#rational-descent-for-locally-soluble-cube-partitions) · proved · written, calculation (part)
- [Where is the difference between two actual roots with the same prime label detected?](results/cubes.md#repeated-power-torsion-at-the-cubic-denominator) · proved · written, Lean (part)
- [Can roots modulo the cubic denominator force a new exponent on a term?](results/cubes.md#short-common-root-at-the-cubic-denominator) · proved · written, Lean (part)
- [Can all three marked denominators acquire arbitrarily many new primes with two global cubes and unchanged finite valuation data?](results/cubes.md#simultaneous-denominator-growth-with-two-genuine-cubes) · proved · written
- [Which exponents of 2^23−1 survive the cubic class and phase tests at arbitrary height?](results/cubes.md#surviving-cubic-class-at-23) · proved · written, calculation (part)
- [Can one cubic reference pass all coefficient-place pairing tests at full even depth?](results/cubes.md#symplectic-cubic-reference-at-full-even-depth) · proved · written, calculation (part)
- [Can divisibility by three bound the target exponent?](results/cubes.md#target-exponent-at-a-base-divisible-by-three) · inconclusive · written (part)
- [Can two cube-free parts bound the exponent of a target coprime to three?](results/cubes.md#target-exponent-with-a-cubic-unit-factor) · inconclusive · written (part)
- [Which cube-free products are incompatible with an even term of 2-adic valuation three?](results/cubes.md#the-marked-conductor-and-an-infinite-family-of-excluded-cube-classes) · proved · written
- [Which depths at 3 occur across all rational representatives of one labelled partition?](results/cubes.md#three-adic-depths-in-a-rational-cube-partition) · proved · written, calculation (part)
- [Can the two Frey curves rule out a global match at large target exponents?](results/cubes.md#two-frey-curves-at-primes-of-the-cubic-target) · inconclusive · written (part), calculation (part)
- [Does every term prime to six carry two distinct whole prime exponents if all three pair tests fail?](results/cubes.md#two-whole-prime-labels-in-every-three-pair-failure) · proved · written, counterexample (part)
- [Would a finite list of splitting primes suffice to detect every nonzero cubic descent class?](results/cubes.md#what-a-finite-list-of-splitting-primes-can-detect) · proved · written
- [What does a rational half of the marked point force in a least-height counterexample?](results/cubes.md#what-rational-halving-forces-at-least-height) · proved · written
- [Do the three rational ideal roots give an independent obstruction in the marked class group?](results/cubes.md#why-the-three-ideal-roots-do-not-distinguish-the-third-power) · proved · written

## Binomial factors and missing roots

- [For two equal prime labels, must a conjugate pair of differences have unequal valuations on each base?](results/binomial.md#asymmetric-coincidences-at-equal-exponents) · proved · written, calculation (part)
- [What precision and size would a second fraction need in the simultaneous diagonal binomial determinant test?](results/binomial.md#determinant-cost-of-the-simultaneous-binomial-approximations) · proved · written, Lean (part), calculation (part)
- [Does the specified global binomial ratio root give the double-logarithmic height bound without any order-prime mass restriction?](results/binomial.md#double-log-height-from-three-binomial-factors) · proved · written, calculation (part)
- [At which largest exponents can all rectangles be pth powers when p divides neither outside base?](results/binomial.md#finite-logarithm-test-for-rectangles) · proved · written, calculation
- [Can counting normalized lists alone force different primes when the irrational odd prime binomial has no ratio root?](results/binomial.md#full-phase-fibres-at-irrational-prime-degree) · proved · written, calculation (part)
- [How much of the canonical binomial ratio span survives all inertia restrictions?](results/binomial.md#global-rank-and-inertia-of-the-binomial-ratio-span) · proved · written, Lean (part)
- [Do rectangle roots alone give a double logarithmic height bound even without either ordinary ratio root?](results/binomial.md#height-from-binomial-rectangle-roots) · proved · written, calculation (part)
- [How rapidly must two triples in one binomial power class and the same local cells separate in height?](results/binomial.md#height-gap-for-two-binomial-ratios) · proved · written, calculation (part)
- [What field and height does the difference ratio retain when the binomial root is missing?](results/binomial.md#height-of-the-binomial-difference-ratio) · proved · written, calculation (part)
- [Can combining the two binomial factorizations force more distinct rational primes when both radicals are irrational?](results/binomial.md#independence-in-a-binomial-factor-grid) · proved · written, calculation (part)
- [How far does the reduced-degree exponent cutoff improve the triple logarithm of the height at every base?](results/binomial.md#linear-degree-cost-for-the-triple-logarithm) · proved · written, calculation (part)
- [How much of the original selected power must carry residue order m if the binomial factor ratio has an mth root?](results/binomial.md#mass-of-order-primes-from-a-binomial-factor-root) · proved · written, Lean (part)
- [How large can two elements of the same power class be when they approach one at matching places?](results/binomial.md#pade-comparison-in-one-power-class) · proved · written, calculation (part)
- [Can rectangle roots force completely split prime divisors on each outside base?](results/binomial.md#prime-divisors-from-binomial-rectangle-roots) · proved · written, calculation (part)
- [Can the cubic exponent cutoff be extended to four and all odd prime degrees with log m bounded linearly in k times d+log k?](results/binomial.md#prime-exponent-cutoff-in-reduced-degrees) · proved · written, calculation (part)
- [How much does the larger companion exponent cost when the two binomial roots may require a field extension?](results/binomial.md#quadratic-companion-cost-for-three-powers) · proved · written, calculation (part)
- [Does ramification force a global root in degrees beyond three, and how much of a multiplier must support distinct reductions?](results/binomial.md#ramified-binomial-classes-and-distinct-reductions) · proved · written, calculation (part)
- [Can the same candidate be forced to realize every reduction configuration without reflection symmetry on both terms?](results/binomial.md#required-binomial-reductions-on-both-terms) · proved · written, calculation (part)
- [When m exactly divides V and the binomial root is integral, what must the signed equality force modulo m² independently of the ratio class?](results/binomial.md#shallow-congruence-for-an-integral-binomial-root) · proved · Lean
- [Can a single missing-root candidate be expressed as a simultaneous approximation to conjugates of a target of bounded height?](results/binomial.md#small-targets-for-one-binomial-ratio) · proved · written
- [How much of each term forces distinct reductions, and which primes enter the difference ratio height?](results/binomial.md#two-discriminants-and-partial-coincidences) · proved · written, calculation (part)
- [Can two large triples lie in the same part of the binomial count?](results/binomial.md#uniqueness-of-large-binomial-ratios) · proved · written, calculation (part)
- [If the factor ratio has no root, can its conjugates give an unramified extension?](results/binomial.md#unramified-combinations-of-binomial-factor-ratios) · open · written (part)

## Trace units and conjugates

- [Can a square-free part of an odd summand rule out divisibility of the other base?](results/traces.md#a-divisor-test-for-simultaneous-powers) · proved · written
- [Does the large exponent on the even term always have an odd witness different from itself?](results/traces.md#distinct-witness-at-the-even-exponent) · proved · written
- [Can the double logarithm at each cube base be obtained even when three divides the other base?](results/traces.md#double-log-height-for-both-cube-bases) · proved · written, calculation (part)
- [Does one relation beyond the product among the four quartic factors suffice for a double logarithm?](results/traces.md#double-log-height-through-quartic-rank-two) · proved · written, calculation (part)
- [Does a uniform double logarithm follow for two equal prime labels at least five with no extraction assumption?](results/traces.md#equal-prime-labels-without-global-extraction) · proved · written, calculation (part)
- [Where can a small prime congruent to one divide the three bases?](results/traces.md#exact-trace-excludes-outside-cusps) · proved · written, Lean (part)
- [Can an exact trace force a prime congruent to one into the even base?](results/traces.md#exact-trace-forced-base-prime) · inconclusive · written (part), calculation (part)
- [Do the fixed ambient regulators, finite valuations and bounded power depth bound the normalized covolume of one trace orbit?](results/traces.md#fixed-field-controls-for-the-orbit-regulator) · refuted · calculation (part), counterexample
- [Can recombining and extracting roots of the conjugates produce a substantially shorter element than the trace unit?](results/traces.md#heights-in-the-saturated-trace-orbit) · proved · written, calculation (part)
- [How many integer exponents on one fixed relative unit line preserve the inverse trace, and can a computable power isolate zero?](results/traces.md#inverse-trace-count-on-one-unit-line) · proved · written, calculation (part)
- [How many relative units in one field can have the prescribed inverse trace?](results/traces.md#inverse-trace-on-the-relative-unit-group) · proved · written
- [What size and field conditions does the joint Frobenius test actually impose?](results/traces.md#joint-trace-class-and-size-barrier) · proved · written, Lean (part), calculation (part)
- [Can the degree-m trace unit save a factor m in the double logarithm for the larger companion exponent?](results/traces.md#linear-companion-cost-from-conjugate-trace-units) · proved · written, calculation (part)
- [Can the two Frobenius traces force and forbid the same prime divisor?](results/traces.md#one-prime-for-both-frobenius-traces) · inconclusive · written (part)
- [Which phase orbits force distinct rational primes on equal prime bases even without full extraction?](results/traces.md#projected-phases-on-equal-prime-bases) · proved · written, calculation (part)
- [Can a change of generators alone remove the factor m from the conjugate quotient comparison?](results/traces.md#rank-cost-of-the-trace-unit-quotient) · proved · written
- [Which residue degrees and rational signs contribute to the common trace norm?](results/traces.md#residue-degree-weights-in-the-common-trace-norm) · proved · written, Lean (part), calculation (part)
- [Do the three integer roots force a seventh solution of the same unit equation?](results/traces.md#seventh-unit-solution-from-the-three-integer-roots) · open · written (part)
- [Which signed Laurent monomials in the three roots sum identically to one?](results/traces.md#six-laurent-identities-on-the-three-power-surface) · proved · written
- [Can the trace quotient avoid paying the degree m at every prime of the selected base?](results/traces.md#trace-quotient-with-restricted-prime-support) · proved · written, calculation (part)
- [Can a quadratic norm-one element whose mth power approaches one be bounded with only a logarithmic cost for m?](results/traces.md#two-stage-height-for-quadratic-norm-one-powers) · proved · written, calculation (part)
- [Which powers and roots of the six ratios give another ordered unit pair at the integer point?](results/traces.md#unit-pairs-on-rational-powers-of-the-seed-ratios) · proved · written, Lean (part), calculation (part)

## Cubic units and ramification

- [Can one ramified prime bound the cubic target exponent even when the terms have comparable sizes?](results/cubic-units.md#cubic-exponent-from-one-ramified-prime) · proved · written, calculation (part)
- [Can the cubic exponent be bounded only by the prime support of the selected noncube term, including targets divisible by three?](results/cubic-units.md#cubic-exponent-from-the-base-radical) · proved · written, calculation (part)
- [Which degree-m trace and unit data use the mth-power companion on the irrational cubic branch?](results/cubic-units.md#cubic-trace-unit-and-ramification) · proved · written, calculation (part)
- [Can a cubic norm-one element supply a comparison simultaneously for many different bases and companion exponents?](results/cubic-units.md#cubic-unit-family-with-moving-exponent) · proved · written, calculation (part)
- [Can one avoid paying twice for the height of a generator when using the cubic norm at one ramified prime?](results/cubic-units.md#linear-unit-cost-for-the-cubic-exponent) · proved · written, calculation (part)
- [How small can one term be at large target exponent with two fixed cube-free parts?](results/cubic-units.md#logarithmic-sizes-with-two-fixed-cube-free-parts) · proved · written, Lean (part), calculation (part)
- [Can inertia at the companion exponent remove the restriction on cube size?](results/cubic-units.md#ramified-cubic-unit-exclusions) · proved · written, calculation (part)
- [How deep a power modulo torsion can the single conjugate quotient of the norm-one unit be on the irrational cubic missing-root branch?](results/cubic-units.md#rank-one-exponent-of-the-cubic-unit-ratio) · proved · written, calculation (part)
- [Do the degree-m trace, unit and denominator data alone yield a subquadratic height estimate on the irrational cubic branch?](results/cubic-units.md#relaxed-controls-for-the-cubic-trace-unit) · proved · written, calculation (part)

## Ratios modulo the cubic denominator

- [How much do the global Jacobi signs reduce the order and exponent capacities for the three bases modulo the oriented cubic denominator?](results/cubic-residues.md#jacobi-kernel-at-the-cubic-denominator) · proved · written, calculation (part)
- [When does the oriented cubic character descend through the global orientation, kill the three bases and tighten the previous order and exponent bounds?](results/cubic-residues.md#oriented-cubic-reciprocity-at-the-cubic-denominator) · proved · written, calculation (part)
- [Which distinct positive units below the sum have ratio in the oriented six-element group, and what order must the three bases generate modulo it?](results/cubic-residues.md#short-ratios-at-the-cubic-denominator) · proved · written, Lean (part), calculation (part)
- [How far do signed short ratios and the known boundary relations force the order of the generated quotient above the label simplex count?](results/cubic-residues.md#signed-products-at-the-cubic-denominator) · proved · written, Lean (part), calculation (part)
- [Can the combined order and exponent inequalities alone bound height when the third size is formal and its power relation is imposed in the oriented quotient?](results/cubic-residues.md#unbounded-orders-with-a-formal-third-base) · proved · written, calculation (part)

## The exponent 23 calculation

- [Can direct product cancellation on four or more cubic phases improve the pair and triple bounds or the absolute count?](results/phase.md#cancellation-of-larger-cubic-phase-sets) · proved · written, calculation (part)
- [Can three candidates on the surviving exponent-23 branch cancel their phases simultaneously and force spacing beyond the pair bounds?](results/phase.md#cancellation-of-three-cubic-phases) · proved · written, calculation (part)
- [Can the simultaneous signed ideal, congruences at both factors of P and all orbit mass estimates prevent compensation of nonprincipal contributions?](results/phase.md#compensation-in-the-signed-cubic-ideal) · proved · written, calculation (part)
- [Can contact at the simultaneous near-one branches of two cubic factor roots beat the height cost of their full phase product for a single candidate?](results/phase.md#contact-after-clearing-both-cubic-root-phases) · proved · written, calculation (part)
- [Can two candidates with different exponent-23 phases be compared to reduce the count on the surviving branch?](results/phase.md#cross-phase-comparison-at-23) · proved · written, calculation (part)
- [Can the norm identity 1+(2^23−1)=2^23 supply an auxiliary representative and exclude a range of genuine cubic triples?](results/phase.md#cubic-pade-exclusion-at-23) · proved · written, calculation (part)
- [Can the simultaneous trace approximations exclude a certified finite range of denominators across all 23 phases?](results/phase.md#finite-exclusion-for-the-simultaneous-trace-denominator) · proved · written, calculation
- [Can global arithmetic of the signed reductions exclude a compulsory cubic orbit or constrain their joint occurrence?](results/phase.md#global-constraints-on-the-70-cubic-orbits) · proved · written, calculation (part)
- [Can arithmetic cancellation in all three conjugates and exact ideal denominators separate candidates of different phases beyond the two-ratio Taylor comparison?](results/phase.md#height-separation-by-the-trace-of-a-cubic-quotient) · proved · written, calculation (part)
- [Which infinite places match a centered analytic branch in the cubic Padé comparison at 23, and can correcting the phase recover a height saving?](results/phase.md#infinite-places-of-the-cubic-comparison-at-23) · proved · written, calculation (part)
- [Can a polynomial or product in the two oriented ratios beat direct degree cost by combining diagonal finite and distinct infinite Taylor orders in the large cube range?](results/phase.md#mixed-finite-and-infinite-contact-at-23) · proved · written, calculation (part)
- [Can simultaneous approximations to one exponent-23 phase recur at arbitrarily separated heights beyond the finite cutoff?](results/phase.md#one-simultaneous-denominator-per-cubic-phase) · proved · written, calculation (part)
- [What global factorization restriction does the integral cubic root impose on the reference difference, and can fixed finite local solvability tests exclude this class?](results/phase.md#prime-powers-in-the-cubic-reference-difference) · proved · written, calculation (part)
- [What do exact rational cubic reconstruction and shrinking proximity force, and how much signed data suffices when the original cubic equation is retained?](results/phase.md#recovering-a-cubic-candidate-from-nine-orbits) · proved · written, calculation
- [How large can the completely split part G of the cubic reference difference be under the simultaneous coefficient equations and the actual archimedean size gap?](results/phase.md#size-of-the-cubic-reference-split-part) · proved · written, calculation (part)
- [What joint restriction does the missing quadratic coefficient impose on the trace recovered from one exponent-23 candidate and its archimedean phase?](results/phase.md#the-recovered-trace-as-a-simultaneous-denominator) · proved · written, calculation

## Covers, conics and rational points

- [What does the modular reference argument prove independently of the moving odd prime?](results/covers.md#a-bound-independent-of-the-moving-odd-prime) · proved · written
- [Do both odd-term exponents constrain the same prime of the even term?](results/covers.md#a-common-order-prime-on-the-even-term) · open · written (part)
- [Which class-group quotient would an equality force when one odd prime in the even base moves?](results/covers.md#a-moving-odd-prime-in-the-even-base) · proved · written
- [Can symmetry reduce the curve from two exponents to bounded genus?](results/covers.md#bounded-genus-quotients-of-the-four-conic-factors) · refuted · written
- [What action on the whole first cohomology survives at a unit place over the smaller prime?](results/covers.md#cyclotomic-inertia-on-the-two-conic-clusters) · proved · written, Lean (part), calculation (part)
- [Does reduction at the smaller exponent rule out maps to curves of small genus?](results/covers.md#dimension-of-abelian-quotients-at-the-smaller-conic-exponent) · proved · written
- [Does a rational Dickson root leave infinitely many primitive equalities for fixed outside labels?](results/covers.md#finitely-many-equalities-with-the-even-term-exponent-free) · proved · written
- [Can the square classes fix the possible multipliers for the height and one summand?](results/covers.md#fixed-multipliers-for-two-quadratic-factor-ratios) · open · written (part)
- [Can full local tests on both companion supports leave every ordinary unit residue on a genuine summand?](results/covers.md#free-real-unit-residue-on-a-primitive-pell-sum) · proved · written, Lean (part), calculation (part)
- [Can three exact powers supply a varying abelian variety with bad reduction restricted to the signature?](results/covers.md#good-reduction-from-three-exact-powers) · proved · written
- [Does bounded prime support in one of the six conic charts bound the height at fixed squarefree product?](results/covers.md#height-from-one-conic-denominator-at-fixed-squarefree-product) · proved · written, Lean (part), calculation (part)
- [Can one term have a prime of unrestricted size and still give a height bound?](results/covers.md#height-with-one-unrestricted-prime-on-a-term) · open · written (part)
- [How does a prime-power right base split in the field of a lifted point?](results/covers.md#how-a-prime-dividing-the-right-base-splits) · proved · written
- [Can both quartic targets have global CM comparisons at large labels?](results/covers.md#large-projective-image-at-a-quartic-height-target) · proved · written, Lean (part)
- [What is the exact minimum positive genus over all geometric symmetry quotients of the four-factor curve?](results/covers.md#minimum-positive-genus-of-the-four-factor-quotients) · proved · written, Lean (part), calculation (part)
- [Where must 2, 3 and the original exponents occur if both prime tests fail to meet on one term?](results/covers.md#mixed-power-assignments-on-three-primitive-terms) · proved · written, Lean (part), calculation (part)
- [What do two mixed CM comparisons force on the original equality?](results/covers.md#nonsplit-image-required-for-mixed-cm-comparisons) · proved · written, Lean (part)
- [What exactly remains after principalizing the three cyclic factor ratios, and when do the companion powers remove it?](results/covers.md#ordinary-unit-criterion-for-the-intrinsic-factor-ratios) · proved · written, Lean (part), calculation (part)
- [Which ratios of linear forms become prime powers after extracting all six labelled conic factors?](results/covers.md#power-ratios-of-lines-on-the-six-factor-conic-cover) · proved · written, Lean (part)
- [Which of the 54 mixed equations do known primitive-solution lists exclude?](results/covers.md#primitive-reductions-of-the-mixed-coefficient-equations) · proved · written, calculation (part)
- [Which local coefficient valuations can a primitive diagonal rescaling change at a prime dividing one term?](results/covers.md#primitive-rescaling-at-a-prime-of-one-term) · proved · written, calculation (part)
- [Which primitive positive sums give ten independent points on the diagonal sextic Jacobian?](results/covers.md#rank-ten-from-a-primitive-point-on-the-diagonal-sextic) · proved · written, calculation (part)
- [Can a nonconstant rank-two abelian family with coefficient endomorphisms over Q use the three power contacts to give signature-only good reduction?](results/covers.md#rank-two-rational-cusp-inertia) · proved · written, Lean (part)
- [How do the three coefficients distinguish all rational elliptic factors of a diagonal sextic?](results/covers.md#rational-elliptic-factors-and-inertia-of-a-diagonal-sextic) · proved · written, calculation (part)
- [Does a missing small prime bound the middle exponent when many odd divisors may move?](results/covers.md#several-moving-odd-prime-divisors-of-the-even-base) · proved · written
- [Must both mixed comparisons share a field of 2-torsion points?](results/covers.md#shared-two-division-field-in-the-mixed-comparison) · proved · written, Lean (part)
- [Can the prime-power target of a signed cube plus a fourth power be divisible by 2 or 3?](results/covers.md#target-coprime-to-six-for-a-cube-and-a-fourth) · proved · written, Lean (part), calculation (part)
- [Can the point from a primitive Beal equality have a torsion projection?](results/covers.md#torsion-projections-of-the-primitive-sextic-point) · proved · written, calculation (part)
- [What point on the four-factor twist and which exact valuations does the original primitive equality supply?](results/covers.md#twist-from-four-marked-conic-factors) · proved · written, Lean (part), calculation (part)
- [How far does the radical inequality bound two whole labels at fixed squarefree product?](results/covers.md#two-bounded-labels-below-the-square-class-radical-threshold) · proved · written, Lean (part), calculation (part)
- [When is a two-prime even base which is itself an outside power effectively bounded?](results/covers.md#two-prime-middle-base-that-is-an-outside-power) · proved · written
- [Do the combined estimates bound the two smallest exponents at fixed squarefree part?](results/covers.md#two-smallest-exponents-from-combined-tests-at-fixed-squarefree-part) · refuted · written
- [Can a finite collection of Brauer conditions exclude locally primitive points?](results/covers.md#what-a-finite-list-of-brauer-conditions-can-detect) · proved · written

## Congruences and reciprocity

- [Does the actual Jacobian point force class-group quotients at each large middle divisor?](results/congruences.md#a-class-group-test-at-every-large-prime-dividing-the-even-base) · proved · written
- [Can common lifting modulo p² alone exclude the two residual extension directions?](results/congruences.md#a-common-lift-of-the-two-residual-extensions) · proved · written
- [Does the bare power equation restrict the parameter over a field at coprime exponents?](results/congruences.md#all-noncuspidal-field-parameters) · proved · Lean
- [How many consecutive dyadic quadratic moves can preserve three nonunit whole powers?](results/congruences.md#at-most-four-dyadic-moves-between-three-power-equalities) · proved · written, Lean (part), calculation (part)
- [Can both pure-field localization kernels be nonzero on the same middle base?](results/congruences.md#both-local-kernels-can-survive-on-the-same-even-base) · proved · written
- [Which two square classes and unit residues survive above dyadic depth six?](results/congruences.md#deep-dyadic-classes-for-both-odd-targets) · proved · written, calculation (part)
- [What local splitting and period test follow at a divisor forced by a large even exponent?](results/congruences.md#euler-periods-and-a-rank-condition-at-2) · proved · written
- [Which ideal and element powers occur in the two signed Gauss factors of the corrected cofactor?](results/congruences.md#exact-gauss-factors-at-a-shared-prime-exponent) · proved · written, Lean (part), calculation (part)
- [Which divisors are forced on C throughout the varying-prime divisibility branch?](results/congruences.md#forced-right-divisors-in-three-five-p) · proved · written
- [For fixed bases how many balanced exponent triples survive the half-depth congruence?](results/congruences.md#four-balanced-exponent-triples-for-fixed-bases) · proved · written
- [For one fixed p, can both prescribed cyclotomic lines occur for infinitely many global parameters?](results/congruences.md#global-parameters-for-two-cyclotomic-lines) · proved · written
- [Do the two outside powers give a simultaneous reciprocity restriction when p divides the even base?](results/congruences.md#joint-reciprocity-on-the-two-outside-bases) · proved · written
- [Can the joint quadratic sign exclude a family even when both ideal-class tests pass separately?](results/congruences.md#joint-sign-excludes-all-exponents) · proved · written
- [What must happen if any two exponents are large?](results/congruences.md#median-exponent-from-mixed-and-quartic-comparisons) · proved · written, Lean (part), calculation (part)
- [Which shared-label placements force an odd-multiplicity cofactor prime on the third term?](results/congruences.md#odd-multiplicity-divisor-at-a-shared-prime-exponent) · proved · written, Lean (part), calculation (part)
- [Do prescribed outside ray classes have to destroy a first-level class-group quotient?](results/congruences.md#outside-ray-classes-can-preserve-every-first-level-quotient) · proved · written
- [How many distinct primes must the right base have when the left exponents share an odd divisor?](results/congruences.md#prime-factors-and-ideal-classes) · proved · written
- [Does the diagonal sextic always give two independent maps to one elliptic curve?](results/congruences.md#repeated-elliptic-factor-of-the-diagonal-sextic) · refuted · written, calculation (part), counterexample
- [Which companion multiplicities must escape when both odd labels grow?](results/congruences.md#simultaneous-large-odd-labels-and-companion-prime-depths) · proved · written, Lean (part), calculation (part)
- [Can both middle-prime kernels and the dominant-prime period test pass on the same squarefree base?](results/congruences.md#squarefree-base-with-both-local-kernels) · bounded · calculation
- [What follows when the square-free product of the dyadic summands has a complementary factorization?](results/congruences.md#squarefree-parts-of-the-two-summands-at-a-dyadic-target) · proved · written
- [Which indices are possible for two odd prime powers summing to a power of two?](results/congruences.md#the-dyadic-index-is-one-or-a-single-large-prime) · proved · written
- [Which two ray-class ranks are forced by the same even base?](results/congruences.md#two-ray-class-rank-tests-for-the-same-even-base) · proved · written
- [Which descent conditions follow from a single rational parameter of a full-image marked cover?](results/congruences.md#what-one-rational-parameter-forces) · proved · written
- [Which unit powers on the actual shared bases follow from the independent third power?](results/congruences.md#whole-base-residues-from-both-shared-exponent-factors) · proved · written, calculation (part)

## Lehmer sequences and primitive divisors

- [Must the square-free odd part of an even base contain a prime of prescribed residue order?](results/lehmer.md#an-odd-prime-forced-to-divide-the-even-base) · proved · written
- [Which powers survive simultaneously on the two complementary Lehmer factors and their prefactors?](results/lehmer.md#complementary-lehmer-power-factors-of-a-primitive-sum) · proved · written, calculation (part)
- [Must one of the two Lehmer factors fail its power test modulo the odd right base?](results/lehmer.md#complementary-lehmer-power-residues-at-the-right-base) · refuted · written, calculation (part), counterexample
- [What divisors of the actual odd height base are forced when both uncorrected Lehmer factors are pth powers?](results/lehmer.md#height-base-divisors-from-complementary-lehmer-powers) · proved · written, Lean (part), calculation (part)
- [Can the three powers force a forbidden Frobenius at a prime of the height base?](results/lehmer.md#height-base-frobenius-from-the-squarefree-parts) · open · written (part)
- [Which unit classes modulo the actual right base test the two prescribed Lehmer powers?](results/lehmer.md#signed-lehmer-power-classes-modulo-the-right-base) · proved · written, calculation (part)
- [How do the two obstructing prime depths constrain each other at the characteristic p of the same norm?](results/lehmer.md#singleton-lehmer-depths-at-the-height-exponent) · proved · written, Lean (part), calculation (part)

## Lattices, inverses and carries

- [Does a bounded prime cover force bounded base orders or a repeated split with constrained carries?](results/lattices.md#bounded-prime-covers-of-lattice-neighbors) · proved · written, Lean (part)
- [How do carries constrain simultaneous failure across both signs and every reduced presentation of the three integer terms?](results/lattices.md#carries-across-complementary-lattice-neighbors) · proved · written, Lean (part), calculation (part)
- [What restrictions do the signed tangent index and the paired minimum valuations impose on a possible normalization drop?](results/lattices.md#common-factors-on-an-integer-tangent-line) · proved · written, Lean (part)
- [What content, retained depths and power restrictions follow when three immediate predecessors repeat one primitive neighbor and the next output changes?](results/lattices.md#common-incoming-carries-at-a-new-neighbor) · proved · written, calculation (part)
- [How often can one primitive neighbor recur on one sign and how many distinct outputs must the half-depth box contain?](results/lattices.md#dispersion-of-normalized-lattice-neighbors) · proved · written, calculation (part)
- [For distinct labels does the primitive input bound the tangent ceiling by the spread cutoff?](results/lattices.md#distinct-label-tangent-ceiling) · open · written (part)
- [What is the least relative spread of a transverse integral tangent, and can neighbouring integers of an Euler multiple attain transverse tangency?](results/lattices.md#exact-spread-of-integer-tangents) · proved · written, Lean (part), calculation (part)
- [Must a least-height primitive equality have a smaller three-power split at some actual base power?](results/lattices.md#forcing-a-smaller-euclidean-split) · open · written (part)
- [Must a hypothetical least-height primitive three-power equality have a nearest lattice neighbor that normalizes to three nonunit powers?](results/lattices.md#forcing-a-three-power-lattice-neighbor) · open · written (part)
- [Can the three inverse residues give a height estimate with no bound on the exponents?](results/lattices.md#height-from-the-three-inverse-residues) · proved · written, Lean (part)
- [How do the two off-support unit power requirements intersect at each forced carry factor with globally consistent output labels?](results/lattices.md#joint-power-classes-at-a-shared-carry) · proved · written, calculation (part)
- [Does an absolute number of primes witness all positive normalized neighbors of a least primitive three-power equality?](results/lattices.md#minimum-prime-covers-of-lattice-neighbors) · open · written (part)
- [When do the nearest fractions with three simultaneous strict base divisibilities exist and which normalized targets can they reach?](results/lattices.md#nearest-fractions-with-three-base-divisibilities) · proved · written, Lean (part), calculation (part)
- [Do tangency and addition alone rule out a height drop after dividing by the whole-term gcd?](results/lattices.md#normalization-after-a-transverse-tangent-step) · open · written (part)
- [Can the signs have disjoint persistent witnesses with large orders even if the missing third equality holds locally at both witnesses?](results/lattices.md#persistent-split-witnesses-on-relaxed-grids) · proved · written, calculation (part)
- [Can an additive derivative with nonzero Wronskian reach a smaller positive integral endpoint by a direct tangent step?](results/lattices.md#positive-integer-endpoints-in-the-affine-tangent-plane) · proved · written, Lean (part), calculation (part)
- [What do repeated labels force on the tangent ceiling, and how deep can the constant be on simultaneous local solutions with distinct labels?](results/lattices.md#prime-depths-of-the-tangent-constant) · proved · written, calculation (part)
- [How many of the six inverse shifts can one prime divide?](results/lattices.md#prime-sharing-among-six-shifts) · proved · written, Lean (part)
- [Can rational functions of the three bases give more universal descent maps than rational functions of the marked parameter for pairwise distinct labels?](results/lattices.md#rational-descent-maps-using-the-three-bases) · proved · written, Lean (part)
- [Can every eligible label triple pass the shared-carry tests while the new row fails for all labels when only a height divisor is retained?](results/lattices.md#shared-carry-filters-with-a-height-divisor) · proved · written, calculation (part)
- [Can all six shifts acquire separate odd-order primes at arbitrary fixed support depth and real accuracy?](results/lattices.md#six-shifts-at-arbitrary-local-depth) · proved · written, Lean (part)
- [Can three independent value and tangent-derivative rows beat their determinant spacing under simultaneous value and partial derivative congruences?](results/lattices.md#three-auxiliary-rows-on-the-tangent-plane) · proved · written, calculation (part)
- [Which whole terms admit a shallow integral-root presentation, and can primitive powers passing any prescribed finite set of addition congruences avoid all such presentations?](results/lattices.md#transfer-to-the-shallow-integral-root-congruence) · proved · written, calculation (part)
- [Can exact primitive two-power sums avoid a smaller Euclidean split at every depth of both powers, even without unit parts?](results/lattices.md#two-power-controls-for-euclidean-splits) · proved · written, calculation (part)
- [Can all complementary rows fail across every strict depth when the third power only divides the height?](results/lattices.md#two-power-grids-with-simultaneous-neighbor-failure) · proved · written, calculation (part)
- [Can the minimum finite prime cover grow without bound on relaxed two-power grids with independent labels?](results/lattices.md#unbounded-minimum-covers-on-two-power-grids) · proved · written, calculation (part)

Source coverage includes 289 records with direct web links, 274 with file leads only and 36 without either. See the [method review](METHODS.md) for the original gaps. None of these counts measures originality.
