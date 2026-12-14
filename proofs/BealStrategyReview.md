# Which approaches could still settle Beal?

**Recommendation, 14 December 2026.** Use the [conjugate comparison](TraceUnitHeight.md) as the benchmark for the next height argument. Keep the main research question at the scale of the whole sum. The test for a proposed proof is whether it can exclude even one isolated primitive equality when the exponents and prime divisors all vary.

This review uses the catalogue at `af6cebc`, selected proofs, and the subsequent local worker results through `e9fa490`. The 449 records at that starting point include conditional implications, restrictions and controls. Their number says little about how many signatures have been settled. This is a review of the main approaches, with selected replays.

## What would be enough

Write $X+Y=H$ for a primitive sum of three powers and $R=\operatorname{rad}(XYH)$ for the product of the distinct primes. The [published search and signature reductions](FullConjecture.md#a-height-estimate-that-would-suffice) give $H\ge2^{80}$ and $R^{105}<H^{71}$. Proving
$$
 H^6\le 2^{96} R^7
$$
on the remaining **three-power** inputs alone would force $H^{19}<2^{1440}$, a contradiction. The [wider two-power question](../research/records/two-power-height-bound.json) is a useful test, but Beal permits using the third power. Any other uniform estimate $H\le K R^\kappa$ with $\kappa<105/71$ should be evaluated by computing the residual cutoff $K^{1/(1-71\kappa/105)}$ and checking whether that range can be covered.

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

**Decision point.** The [rank calculation](TraceUnitHeight.md#why-the-full-group-still-costs-a-factor-of-m) shows why optimizing a basis of the full group cannot reach the [open target](../research/records/uniform-height-for-binomial-difference-units.json). Even the orbit of the single quotient needs $m-1$ independent generators modulo torsion. Test whether a single quotient can be controlled without including its whole orbit. Any proposed smaller group must supply bounds for its generator heights independently of the solution. A group generated by the quotient itself would reintroduce the unknown height.

Reaching the intermediate target would still allow the largest prime divisor of every base to grow. A further argument must control that simultaneous growth or reach the whole-sum inequality directly.
