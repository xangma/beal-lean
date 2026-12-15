# Strategy review during the Beal search

This is a historical recommendation. [OpenAI’s proof](BealComparison.md) superseded the search described here.

**Recommendation, 14 December 2026.** Use the [conjugate comparison](TraceUnitHeight.md) as the benchmark. The [orbit calculation](TraceOrbit.md) now gives a test for improvements. Keep the main research question at the scale of the whole sum. The test for a proposed proof is whether it can exclude even one isolated primitive equality when the exponents and prime divisors all vary.

This review uses the catalogue at `af6cebc`, selected proofs, and the subsequent local worker results through `b56aae4`. The 449 records at that starting point include conditional implications, restrictions and controls. Their number says little about how many signatures have been settled. This is a review of the main approaches, with selected replays.

## What would be enough

Write $X+Y=H$ for a primitive sum of three powers and $R=\operatorname{rad}(XYH)$ for the product of the distinct primes. The [published search and signature reductions](FullConjecture.md#a-height-estimate-that-would-suffice) give $H\ge2^{80}$ and $R^{105}<H^{71}$. Proving
$$
 H^6\le 2^{96} R^7
$$
on the remaining **three-power** inputs alone would force $H^{19}<2^{1440}$, a contradiction. The [wider two-power question](../research/results/strategy.md#two-power-height-bound) is a useful test, but Beal permits using the third power. Any other uniform estimate $H\le K R^\kappa$ with $\kappa<105/71$ should be evaluated by computing the residual cutoff $K^{1/(1-71\kappa/105)}$ and checking whether that range can be covered.

## What the previous approaches buy

| Approach | What we learned | Where more work would count |
| --- | --- | --- |
| [Fixed signatures](ThreeFivePExtended.md) and [radical bounds](ReciprocalRadical.md) | Modular comparisons exclude actual cases. Apart from $(3,5,7)$, $(3,4,11)$ and a specified two-cube family we have $R^{156}<H^{103}$. | Prioritize a remaining signature if its exclusion changes the exponent needed in an independent height argument. |
| [Frey curves with varying levels](FreyWitnessFrobenius.md) | Given a usable witness, a positive-density set of primes is forbidden on a designated base. A power of two misses the set. | Force an actual divisor of that same base into the forbidden set for every surviving target. Density alone supplies no such divisor. |
| [Descent](LeastHeightDescent.md) and [finite local tests](FiniteBrauerTests.md) | The tested rational changes preserving the three multiplicities only permute the terms. Every finite list of Brauer conditions on the open equation admits local solutions. | Exhibit a smaller primitive sum retaining all three powers, or a global constraint that cannot be met by independent local choices. |
| Derivative lattices and auxiliary polynomials | In the worker's `TangentRows.md` at `86b7e2b` the third independent row first appears at budget $XYH$, and the minimum determinant is attained there. | Reopen with an independent arithmetic relation beyond the value and first derivatives at that point. |
| Binomial factors and class groups | In `BinomialRatioInertia.md` at `fca3f7a` the unramified subspace can vanish under explicit local conditions. Even when nonzero it only gives a lower bound on a class group. | Supply an incompatible upper bound or a height estimate that also works when the subspace vanishes. |
| [Effective abc](AbcProbeBudget.md) | Accepting the cited external implications leaves a finite but impractical range. The particular probe conditions already require $H>2^{5376}$. This floor applies to the method. | Change the comparison or exploit all three powers. Tuning the outer parameters still leaves a gap above $2^{80}$. |

## The trace calculation and the next decision

Write the terms as $U^a,V^k,Z^m$, $k\le m$, and $d=\log\operatorname{rad} U$. Extracting roots of three factors of $V^k-\varepsilon U^a$ gives a ratio $t$ for which both $t$ and $1-t$ have prime divisors only over $kU$. The prime divisors of $Z$ away from $k$ disappear from this unit equation.

* For $m>k$ prime, [three factors in one power class](GlobalRootHeight.md) give $\log\log H\le 2^{10} k^3 d$. The equation has yet to supply that class condition.
* [Without any class assumption](BinomialUnitHeight.md), $\log\log H\le256 k^2m^2(d+\log(km))$. The field can genuinely have relative degree $m^2$ in the [square control](BinomialDifferenceUnits.md#arithmetic-control). Replacing $U^a$ by $71^2$ there illustrates exactly which power the argument has yet to exploit.
* [Comparing conjugates of a single trace unit](TraceUnitHeight.md) gives $\log\log H\le 2^{10}k^2m(d+\log(km))$ for all reduced exponents. The larger splitting field only enters through its degree and the prime norm. The generators come from the smaller field.

**Worker result.** The [cubic test](CubicTraceUnit.md) found primitive sums with the exact third-power denominator and all the proposed unit identities but arbitrarily large height for fixed $m$ and $d$. These controls relax the requirement that the companion be an $m$th power. Its failure is visible in ramification. The improved bound exploits precisely this difference.

## What the smaller group investigation decided

The [rank calculation](TraceUnitHeight.md#why-the-full-group-still-costs-a-factor-of-m) gives a cost of at least $(m-1)\log m/2$ in the logarithm of the full-group prefactor. The [new comparison](SmallTraceGroups.md) allows an arbitrary group containing a power of a single quotient. Its cost depends on the number and heights of the proposed generators. A quadratic character product prevents the large cyclotomic degree from reappearing in the local prime norm.

The worker [bounded extraction in the cubic case](RankOneCubicRatio.md) by a local Frobenius calculation. The general argument limits extraction at all smaller exponents. Even taking roots of products from the entire orbit [cannot save more than a polynomial factor](TraceOrbit.md) for fixed odd $k$, measured in $m$ and $\operatorname{rad} U$. Replacing the original generator by an optimized one in this span still needs an independent bound.

**Regulator comparison.** The [fixed-field control](TraceOrbit.md#fixed-ambient-regulator-and-growing-orbit-covolumes) preserves the ambient regulators, every finite valuation and bounded power depth. Yet its normalized orbit covolume is unbounded. The missing data include an exact additive identity.

**Inverse trace result.** The [worker's interpolation](InverseTraceLine.md) counts hits on a line. The dyadic refinement gives at most 434 on the original square control line. In the [entire relative group](InverseTraceCount.md), averaging conjugates prevents a vanishing subsum and gives an explicit count. Either count leaves an isolated high unit possible.

**Two candidates.** The [height gap](BinomialHeightGap.md) uses the actual companion power. Its valuations limit the possible classes of the factor ratio. Two candidates in one class give a quotient in the smaller field, and matching local labels force that quotient close to one. This bounds the number across fields, even for arbitrary $N$ of prescribed support. It still takes an existing height ceiling to stop a sequence of increasingly large points.

**One candidate.** A [scaled fractional ideal](SingleBinomialApproximation.md) gives a target of degree $m$ over $K$ with absolute logarithmic height at most $4(d+\log k)$. The local precision is within $\log(16m)$ of the required height $h(w)$. The next test is whether the special binomial relation saves one in the coefficient of $h(y)$ for a single approximation, with error polynomial in $m$ and $\operatorname{rad}U$ at fixed $k$. A count of exceptional approximations would leave this question open.

**What changed after the one-point test.** In the irrational cubic case [clearing all phases](CubicPhaseContact.md) of both roots spends the entire available degree even with optimal contact. The [Padé comparison](BinomialPadeSeparation.md) instead works inside one power class. It turns separation into uniqueness at large height for $m\ge5$ with the indicated labels. The missing ingredient for an isolated point is a second representative close to one at enough of the same places.

**What now works.** A [norm-one cubic unit](CubicUnitFamily.md) supplies a comparison for a positive lower density of parameters $b$ and all but at most six exponent primes in the stated interval. The strongest case so far occurs [when the exponent divides the radicand](CubicRamifiedExclusion.md). Inertia rules out every nontrivial unit class. Comparing with the complex conjugate then excludes all cube sizes in eight certified families.

**What survives.** For $N=(2^{23}-1)^a$, $a\ge2$, $3\nmid a$, the [finite estimate](CubicPade23Sharp.md) forces $V^3>N^{2.01}$. The [split sieve](CubicClassSieve.md) leaves $a\equiv1\bmod69$ and the class of $1+\sqrt[3]{2^{23}-1}$. The worker’s [infinite-place calculation](CubicPadeInfinity.md) rules out the centered phase in this range. Each exact nonzero twist matches just one of 22 extensions per embedding. A comparison would need to exploit additional arithmetic, for instance a common denominator saving across those extensions. Adding more tests that admit the reference solution's residues cannot by itself remove that class.

Reaching the [intermediate target](../research/results/abc.md#uniform-height-for-binomial-difference-units) would still allow the largest prime divisor of every base to grow. A further argument must control that simultaneous growth or reach the whole-sum inequality directly.
