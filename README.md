# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current proof direction](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

**The three powers force good reduction.** Every primitive equality $A^r+B^s=C^u$ would give a polarized abelian variety over $\mathbb Q$ with good reduction outside the primes dividing $2rsu$, regardless of which primes divide the bases. The variety varies with $t=A^r/C^u$ for every reduced triple of maximum at least seven. At a fixed such triple, fibres with complex multiplication admit an effective finite search. On non-CM fibres, a mismatch between two conjugate eigenspaces blocks both effective theorems tested so far. Each new exponent triple also changes the dimension and the bound. [Construction and scope](Results.md#good-reduction-from-three-exact-powers) · [Proof and finite search](CyclicCoverReduction.md)

**The four-point height approach is parked.** An effective bound $H\le K R^\kappa$ independent of the exponents, with $H=C^u$, $R=\operatorname{rad}(ABC)$ and $\kappa<105/71$, would reduce full Beal to a finite check. The project has no such estimate even in the balanced range $1/4\le A^r/H\le3/4$. [Height criterion](FullConjecture.md#a-height-estimate-that-would-suffice)

**Two modular forms from trivial solutions can be excluded at the exponent prime.** In a primitive $a^q+b^p+c^r=0$ with primes $q>r>2$ and odd prime $p$, assume $p\mid b$ and $p^h\equiv-1\pmod{qr}$ for some $h\ge1$. The residual representation of the plus family then differs from both CM forms arising from trivial solutions. For each outside pair this includes every prime $p\equiv-1\pmod{qr}$, with the other base primes unrestricted. The divisibility $p\mid b$ is an extra hypothesis. Other modular forms remain possible even when it holds. [Result and scope](Results.md#two-cm-forms-at-the-middle-exponent) · [Boundary models](https://arxiv.org/html/2512.17845v1#S4)

**The next test uses the even term.** A primitive equality has exactly one even term. With three distinct odd prime exponents, signs allow its base to occupy the middle position $b$. Does Frobenius at the forced prime 2 confine the two CM matches to the prime divisors of an explicit nonzero integer depending only on the outside exponents $q,r$? This would remove the need for $p\mid b$ in a fixed-pair test. The test would use the two known boundary representations directly, with no Hilbert cusp space to compute. Passing from such a test to an exclusion of solutions would still require control of other representations. [Existing Frobenius comparison](HilbertSources.md#a-trace-forced-by-a-divisor-of-the-middle-base) · [Conditional CM result in the literature](https://arxiv.org/html/2611.10667v2#S1)

**Why the rank upper bound is parked.** A full-image point outside a computable finite set forces rank growth on the Jacobian of the marked three-point cover. A smaller quotient isolates one required point of infinite order, but the field of its torsion still contains the original candidate field after base change. Counting classes allowed by ramification leaves the decisive local condition undetermined. Reopening this route requires a global arithmetic calculation for a surviving field. No individual everywhere locally soluble candidate has been excluded by this test. [Rank growth](Results.md#rank-forced-by-a-full-point-field) · [The quotient and the missing upper bound](Results.md#why-the-quotient-rank-test-is-parked)

**What the power-of-two exclusions cover.** For a primitive $A^r+B^p=2^n$ with odd prime $r,p$ and $n\ge3$, the index relative to the smallest representation with the same squarefree parts is 1 or a single large prime. This rules out infinitely many pairs of squarefree parts, including $13,19$, at every height. A second test reaches some cases with index 1. For every odd squarefree $F>1$ and odd prime $p$, one can compute a divisor $M(F,p)$ that excludes $(Fa^2)^r+B^p=2^n$ whenever $M(F,p)\mid B$, for every odd $r\ge3$. For $F=5,p=7$, the divisor 631 suffices. Forcing such a divisor in the actual bases remains open. [Dyadic index and family exclusions](DyadicCoordinateIndex.md) · [Divisor test and its scope](Results.md#a-divisor-test-for-simultaneous-powers)

Earlier height bounds give finite searches after fixing the allowed prime divisors of $C$ and a left exponent, a power-saving gap, or a sufficient contribution from small primes of a left base. The bounds depend on those inputs. [Height bounds and hypotheses](Results.md#when-the-right-hand-primes-give-a-finite-search) · [Small-prime contribution](Results.md#what-small-primes-contribute-to-the-left-bases)

## Pathways to resolving the conjecture

A **parked** argument has a specific missing ingredient that could reopen it. A **retired** transfer has a proved obstruction to the proposed construction. The full-scope **fallback** would settle every reduced signature if its height estimate were proved.

```mermaid
---
config:
  flowchart:
    nodeSpacing: 16
    rankSpacing: 36
    padding: 10
    wrappingWidth: 285
---
flowchart LR
    accTitle: Research priorities for Beal’s conjecture
    accDescr: The exponent prime distinguishes the two trivial-solution CM forms under a divisibility and a congruence. The active test uses the even term to compare both forms at 2. The separate four-point height and rank upper-bound routes are parked.
    B["Full Beal after reduction<br/>Each exponent is 4 or an odd prime"]
    B --> A["ESTABLISHED · Two trivial-solution CM forms excluded<br/>When p divides its base and a power<br/>of p equals −1 modulo qr"]
    B ==> I["ACTIVE · Compare both forms at 2<br/>Can parity confine CM matches to an<br/>explicit finite set for each outside pair?"]
    B --> S["ESTABLISHED · Three powers force good reduction<br/>Bad reduction can occur only at primes dividing 2rsu.<br/>CM fibres admit a fixed-signature search<br/>when the moduli vary."]
    S -.-> Q["PARKED · Uniform height from this factor<br/>Needs arithmetic control of non-CM fibres<br/>and a bound as the exponents vary"]
    B --> L["ESTABLISHED · Full-image point fields<br/>Descent and, outside a finite set,<br/>rank growth of at least d − 1"]
    L -.-> U["PARKED · Rank upper bound on a quotient<br/>Needs a ray-class calculation<br/>and a localization matrix"]
    L -.-> Z["RETIRED · Large-prime Frobenius tests after descent<br/>Every sufficiently large good prime<br/>admits compatible data"]
    B --> V["ESTABLISHED · Powers of two<br/>The index and the trace test<br/>exclude particular families"]
    B --> T["ESTABLISHED · A matching right power<br/>In Aʳ + Bᵖ = 2ᵏᵖ, each prime p ≥ 5<br/>leaves finitely many r at every height"]
    B --> M["ESTABLISHED · A family with B unrestricted<br/>No dyadic equality with A = 23ⁱ aˢ<br/>for r ≥ 3 and prime s ≥ 7"]
    M -.-> W["RETIRED · Signs alone at large squarefree levels<br/>Every sign pattern occurs for N ≥ 2⁶⁴"]
    B --> G["ESTABLISHED · Fixed primes of C<br/>A fixed small-prime share bounds H<br/>Dyadic C excludes close left bases<br/>in the middle third"]
    B --> E["ESTABLISHED · Height from primes of C<br/>One left exponent fixed at any size<br/>or all exponents with a power-saving gap"]
    B --> P["ESTABLISHED · Gaps below Cᵘ<br/>A uniform count at every C<br/>and no small gaps for a near-power family"]
    G -.-> O["PARKED · Orders at primes of C<br/>Orders can agree at all precisions<br/>while the residues differ"]
    B --> H["ESTABLISHED · Whole bases<br/>Periods and class groups each<br/>exclude infinitely many even bases"]
    B --> C["ESTABLISHED · Outside pairs<br/>Joint reciprocity excludes pairs<br/>that pass congruences at B"]
    B -.-> J["PARKED · Reciprocity for whole bases<br/>Every eligible B admits outside primes<br/>that pass both tests"]
    B -.-> D["PARKED · Cusp determinant<br/>Needs an upper bound for<br/>the actual cusp conditions"]
    B -.-> K["PARKED · Rank and ray tests<br/>Need a rank upper bound or a new<br/>global condition on the ray classes"]
    B -.-> F["FALLBACK · Height versus radical<br/>A sufficient uniform upper<br/>bound remains open"]
    B -.-> R["RETIRED · Descent by a rational change<br/>The three power multiplicities alone<br/>give six height-preserving permutations"]
    classDef active fill:#d9f4e9,stroke:#196749,color:#123c2f,stroke-width:3px
    classDef established fill:#e5f1fb,stroke:#416f94,color:#183a55
    classDef parked fill:#fff1cf,stroke:#896220,color:#493311,stroke-dasharray:5 3
    classDef fallback fill:#f0eafb,stroke:#77599c,color:#39284e
    classDef retired fill:#eef0f2,stroke:#737a80,color:#333a40,stroke-dasharray:2 3
    class I active
    class E,G,P,H,C,M,V,T,L,S,A established
    class O,J,D,K,U,Q parked
    class F fallback
    class R,W,Z retired
```

For every fixed $C$, balanced candidates with growing prime exponents can have matching multiplicative orders at every precision above $C$. The residues themselves can still differ modulo $C^u$. The proof constructs such examples even when large primes account for almost all of both outside bases. The bounds found so far also depend on the allowed primes of $C$, and the finite searches remain to be resolved. [Order construction](BalancedOutsidePrimes.md#testing-what-the-estimates-leave-open) · [Full-modulus test](ThreePowers.md#testing-the-full-modulus) · [Scope for full Beal](FullConjecture.md)

<a name="results"></a>

## Route status

<details>
<summary>Exact hypotheses for the family exclusions and the determinant bound</summary>

**A period test already excludes infinitely many even bases with squarefree odd part.** For a signed equality $a^d+c^e=B^p$ with distinct primes $d,e\ge7$ and sufficiently large prime $p\equiv\pm1\pmod d$, $p\equiv\pm1\pmod e$ (independent signs), consider a prime $\ell\mid B$ with $\ell\ge\sqrt{|B|}$ and $\ell\equiv1\pmod{dep}$. At least $1-1/p$ of the primes in that progression fail the test, in relative natural density. Each failure excludes every coprime choice of $a,c$ at that exponent. This gives infinitely many excluded bases with $dep\mid B$. The cutoff on $p$ depends on $d,e$ and is unevaluated. [Height inequality and density theorem](MarkedComponentHeight.md) · [What the checker verifies](Results.md#which-primes-can-dominate-a-squarefree-odd-part)

**The general determinant estimate is parked.** For $p\equiv1\pmod{de}$, sampling above 528 fixed values controls the size of an auxiliary function on the marked cover, and a common multiplier clears denominators at logarithmic cost $O_{d,e}(\log p)$. At a surviving dominant prime, a hypothetical equality forces one quantity $b_E$, the logarithm of the reciprocal covolume for its cusp conditions, to be $\gg_{d,e}p^4$. An effective $o_{d,e}(p^4)$ upper bound would exclude this branch. Changing just one vanishing condition can make the shortest integral function arbitrarily large while preserving the rank and sample fields. Further progress here requires arithmetic information about the actual cusp conditions. [Determinant and control example](MarkedSectionLattice.md) · [Two earlier norm criteria](Results.md#what-size-of-section-would-exclude-a-solution)

**Class-group results.** An earlier argument excludes an infinite family with prime factors of multiplicity $de$, including a fourth power on the right when $a,c>0$. On squarefree odd parts with $dep\mid B$ and $p>de$, both outside ray conditions can be met while preserving every candidate first-level quotient at all $q\mid B$ above $de$. The all-three-divide case remains open. [Constructed family](MiddleBaseLocalization.md) · [Squarefree compatibility theorem](OutsideRayCompatibility.md) · [Scope for full Beal](Results.md#what-ruling-out-all-three-divisibilities-would-settle)

</details>

| Status | Route | Result or missing ingredient |
| --- | --- | --- |
| **Active** | A CM comparison at the even term | With the even base in the middle position, test whether the trace at 2 gives computable exceptional primes for the two boundary forms with no requirement that $p\mid b$. [Current direction](#current-direction) |
| Established | The exponent prime distinguishes two CM forms | If $p\mid b$ and a power of $p$ is $-1$ modulo $qr$, neither boundary representation can match. This needs no large-image conjecture. [Precise statement](Results.md#two-cm-forms-at-the-middle-exponent) |
| Established | Good reduction for every reduced triple | The base primes disappear from the exceptional set. For a varying family the CM branch admits an effective fixed-triple search. The two direct non-CM height theorems tested encounter a conjugation obstruction. [Proof and scope](Results.md#good-reduction-from-three-exact-powers) |
| Parked | Uniform height via the four-point factor | The equation would have to impose another arithmetic restriction on the non-CM fibres, and the resulting estimate would have to control changing exponents. [Non-CM obstruction](CyclicCoverReduction.md#variation-and-complex-conjugation) · [Fixed-signature scope](CyclicCoverReduction.md#effective-recovery-on-the-cm-branch) |
| Established | Divisor classes and rank over a full point field | A degree-one class imposes a rank condition if the point field gains no $q$-torsion. An actual point outside a computable finite set forces rank growth of at least $d-1$ over $K$, with arbitrary torsion. [Rank and period criteria](Results.md#rank-forced-by-a-full-point-field) |
| Established | Descent of the full-image point field | For mixed reduced exponents with maximum at least 7, failure to descend to the specified real field with the required outer action forces incompatible local data at a positive density of primes. [Field criterion](Results.md#what-one-rational-parameter-forces) |
| Established | Splitting above a prime-power right base | Above a computable cutoff, every pole label accounts for the same total local degree. A sufficiently dominant prime must meet every label even when other primes divide $C$. A transitive Galois action satisfies the proportions automatically. [Splitting and height hypotheses](Results.md#how-a-prime-dividing-the-right-base-splits) |
| Established | Field discriminant and integral index for every remaining signature | With $M=\max(r,s,u)$, the logarithmic root discriminant is $O(\log^2(2M))$. The excess normalized log index is at least $\tfrac43\log H-O(\log(2+\log H))$. A global upper estimate on that index remains open. [Theorem and finite-search threshold](Results.md#what-the-field-of-a-lifted-point-controls) |
| Established | Descent when a quadratic root exists | For $p\ge5$ the root for $B^p$ forces distinct primes at least $2p-1$ in $A$ and $C$. When $p\nmid AC$ and $B$ is itself a power of exponent at least three, a smaller primitive Beal solution follows. [Exact hypotheses and the index-one case](Results.md#when-changing-the-isolated-term-can-lower-height) |
| Established | Real quadratic traces at both summands | For every odd squarefree $F>1$ and odd prime $p$, a computable divisor $M(F,p)$ excludes $M(F,p)\mid B$ in $(Fa^2)^r+B^p=2^n$ for odd $r\ge3$. Forcing divisibility from the equality remains open. [Divisor criterion and varying right bases](Results.md#a-divisor-test-for-simultaneous-powers) |
| Established | The dyadic index for arbitrary squarefree parts | A primitive equality with odd prime $r,p$ has index 1 or a prime $t>\max(r,p,\sqrt{n-2})$. The prime case gives a smaller equality unless $t$ divides a smallest coordinate. [Theorem and descent](Results.md#the-dyadic-index-is-one-or-a-single-large-prime) |
| Established | Entire squarefree products in a sum equal to $2^n$ | A coprime sum of two odd positive nonsquares equal to a power of two excludes its squarefree product if two distinct primes occur just once in the full product. This includes every complementary pair $u,v>1$. [Representation criterion](Results.md#excluding-an-entire-squarefree-product) · [Earlier height and divisibility bounds](Results.md#squarefree-parts-of-the-two-summands-at-a-dyadic-target) |
| Established | The exponent when the right term is a matching power | A primitive $A^r+B^p=2^{kp}$ requires $r\mid h_p^-m_2$, with both factors determined by $p$. For prime $p\ge7$, combining the descent with Chen–Koutsianas also excludes $5\mid r$. [Exact divisibility and large-height refinement](Results.md#which-exponents-can-occur-when-the-right-term-is-a-matching-power) · [Fifth-power consequence](Results.md#when-five-divides-the-other-exponent) |
| Established | Several exceptional primes in the first base | For every prime $p\ge5$, infinitely many prime sets of each size $m\ge2$ force both $p^2\mid n$ and the base-2 Wieferich condition in $A^r+B^p=2^n$ for every allowed multiplicity. [Hypotheses, examples and limitations](Results.md#several-exceptional-primes-in-the-first-base) |
| Established | One varying exceptional prime | For a non-Wieferich $p$ and fixed nonzero $ir\bmod p$, infinitely many $q$ exclude every height even after prescribing the allowed odd primes in $R$ for right side $2^nR^p$. The selected $q$ can depend on that set. [Exact quantifiers and conductor classification](Results.md#one-exceptional-prime-in-the-first-base) |
| Established | Entire spaces of modular forms | For $r\ge3$ and prime $s\ge7$, every base $A=23^i a^s$ is excluded in a primitive $A^r+B^s=2^n$ with $A,B>1$. With arbitrary right base, two distinct singleton odd supports from $\{23,31,127\}$ are impossible when $16\mid A^r B^s C^u$ and $r,s\ge5$ are distinct primes. [Proof and complete-space certificates](WholeFreySpaces.md#moving-right-support-and-the-eisenstein-alternatives) |
| Established | Signs at both modular levels | For every distinct prime pair $r,s\ge5$, the shared square class excludes infinitely many pairs of newforms for a dyadic right base and odd $u$. A second family satisfies all retained signs and the two designated comparisons at removed primes. [Construction](JointFreyComparisons.md#an-infinite-family-detecting-the-difference) |
| Established | Small prime factors of the outside bases | At fixed right support a fixed positive logarithmic contribution from primes up to $\sqrt s$ in $A$, excluding divisors of $s$, gives an effective height bound. A dyadic right base admits an outright middle-third exclusion when $\lvert\log(B/A)\rvert\le1/20{,}000$. [Statement and controls](BalancedOutsidePrimes.md) |
| Established | Effective height from the primes of $C$ | For each fixed $R=\operatorname{rad} C$, an explicit bound covers every right-base multiplicity and all three exponents when the smaller summand is at most $H^{1-\delta}$ for fixed rational $0<\delta<1$. A fixed left exponent gives a bound at every size. [Bounds and dependence](PerfectPowerGap.md) |
| Established | Number of small gaps at arbitrary $C$ | At most $2^{40}r^2$ exponents $u\ge3$ per fixed $r,C$ can leave a gap at most $\sqrt{C^u}$ with $C\nmid A$. This holds for every $r\ge3$ and $C\ge2$. [Uniform count](Results.md#how-many-right-exponents-can-leave-a-small-gap) |
| Established | Gaps at right bases near an $r$-th power | For $C=h^r+1$, $h\ge2$ and prime $r\ge11$, no $u\ge3$ admits a lower $r$-th power within $\sqrt{C^u}$. The proof also gives explicit bounds for the smaller reduced exponents. [Binomial gap theorem](BinomialPowerGap.md) |
| Established | Joint reciprocity on $a,c$ | Infinitely many outside-prime pairs violate a necessary identity even with arbitrarily accurate congruences at every prime of a prescribed $B$. [Prime-pair construction](OutsideHeisenberg.md#excluded-outside-bases-for-every-exponent-triple) |
| Established | Heights at dominant primes | If the power of two is at least the odd part, $p$ is bounded in terms of $d,e$. On squarefree odd parts, a fixed share carried by a bounded number of primes gives a bound on the bases for each fixed large $p$. For split $p$, disagreement among the primitive periods excludes a dominant $\ell\equiv1\pmod{dep}$. [Exponent bound](ToricIsogenyHeight.md) · [Bound on the bases](ConcentratedMiddlePrime.md#a-bound-uniform-in-the-selected-places) · [Period test from the height of one quotient](MarkedComponentHeight.md#a-test-independent-of-the-outside-bases) |
| Established | Class groups at the primes of the even base | **An infinite family is excluded for every distinct prime pair $d,e\ge7$.** The construction uses new prime factors of multiplicity $de$. For squarefree odd parts, the same localization preserves all candidate quotients. [Construction](MiddleBaseLocalization.md#a-finite-certificate-using-only-divisors-of-the-middle-base) · [Squarefree case](MiddleBaseLocalization.md#what-the-same-localization-does-for-squarefree-support) |
| Established | Divisibility by the exponents | **Both outside primes are forced.** For distinct primes $d,e\ge7$ and $\lvert B\rvert=2^kL^m$ with $L$ odd squarefree, $k,m\ge1$ and $\gcd(m,2de)=1$, a sufficiently large prime $p$ forces $de\mid B$. Also $p\mid B$ for a relative density-one set in the progression $p\equiv-1\pmod{\operatorname{lcm}(de,d-1,e-1)}$ and in specified degree-two classes. [Outside-prime theorem](OutsidePowerPrimes.md) |
| Established | Euler periods | **Divisor exclusions.** For many $p$, the periods eliminate infinitely many odd divisors allowed by the congruence test. Other supports match every period comparison even at parameters with no integral outside coordinate. [Polynomial test](EulerPeriodTest.md#reading-the-splitting-condition-on-the-euler-curve) · [Limit of the comparisons](EulerPeriodTest.md#where-the-unit-comparison-stops) |
| Established | A small prime outside the even base | **Computable bound for a full family.** If an odd prime $s\le H$ is coprime to $deL$, then $p\le P(d,e,H)$ even for $\lvert B\rvert=2^kL^m$ with $\gcd(m,2de)=1$. For two independently varying odd base primes, $H=13$ always suffices. The remaining solutions for fixed $d,e,H$ form a finite set. [Height bound and finiteness](MovingSupportRunge.md#scope) |
| Established | Exponents for given base primes | **Candidate count for every outside pair.** For $B=2^k\ell$ and $\ell>\operatorname{lcm}(r,s)+1$, one computable set of size at most $C_{r,s}\log\ell$ covers every $k$ and all primitive outside bases. For arbitrary $B$ of radical $R$, the count is $R^{o_{r,s}(1)}$ even when every multiplicity varies. A single candidate can still survive. [Theorem and generalization](ExponentDepths.md) |
| Established | Splitting above the outside bases | For fixed $B$ with squarefree odd part and distinct odd primes $d,e$ dividing $B$, a positive-density set of primes divides neither outside base for any $p$ coprime to $de$, including $4$. In the squarefree case with $dep\mid B$ and $p>de$, the ray-order condition alone preserves the possibility of every first-level quotient. Individual conjugate factors exclude further primes within a ray class. [Outside-divisor theorem](JointPureKernels.md#a-restriction-on-both-outside-bases) · [Ray condition](CofactorReciprocity.md#what-survives-reciprocity-on-the-two-norm-twists) · [First-level compatibility and conjugate factors](OutsideRayCompatibility.md) |
| Established | Cyclotomic Runge bound | **Finite search in a restricted family.** If the even base has two prime factors and both multiplicities are divisible by the smaller outside exponent, an effective bound covers all three bases and $p$ for each fixed outside pair. When the odd prime occurs once and $p$ is large, combining the two factorizations leaves only one closed point above infinity, so this Runge criterion fails. [Height bound](MovingPrimeRunge.md#a-height-bound-independent-of-the-moving-prime) · [Joint cover calculation](JointFactorSelmer.md#both-sets-of-linear-factors-at-the-same-point) |
| Established | Frey representations and powers of two | **Bounds for other families.** The earlier modular argument covers some even bases with several odd prime divisors. A separate height argument covers a pure power of two for every fixed pair of outside exponents at least three. [Modular hypotheses](Results.md#a-bound-independent-of-the-moving-odd-prime) · [Pure powers of two](Results.md#when-the-even-base-is-a-power-of-two) |
| Established | Residual extensions | **Exact count.** Each qualifying prime $\ell$ contributes $[K:\mathbb Q]/f_\ell$ dimensions to the space of permitted reverse extensions over $K=\mathbb Q(\zeta_d)^+\mathbb Q(\zeta_e)^+$. Determining the extension carried by the Jacobian requires more than this count. [Ray class calculation](EisensteinSupport.md#computing-the-space-of-permitted-classes) |
| Established | Cubic descent, balanced powers and prime factors | **Reusable results.** These exclude specified candidates or families. The cubic splitting test, for example, is automatic for rational nontorsion points at every odd base prime when all three bases are squarefree and all exponents are prime to three. [Size and congruence tests](Results.md#base-sizes-and-balanced-powers) · [Cubic descent](Results.md#cubic-descent) · [Prime factors and ideal classes](Results.md#prime-factors-and-ideal-classes) |
| Established | Bounded searches | **Finite evidence.** Lean proves the conjecture for bases at most six with unbounded exponents. A separate search covered bases through 256 and exponents through 1024. [Bounds and search record](Results.md#bounded-verification) |
| Parked | A rank upper bound on the point-stabilizer quotient | A vanishing ray-class contribution and a full-rank localization matrix would leave only a finite parameter check for a candidate. No such certificate has been obtained. [Upper bound and hypotheses](Results.md#why-the-quotient-rank-test-is-parked) |
| Parked | Excluding whole bases by joint reciprocity and splitting | Every eligible $B$ admits compatible pairs. Reopening this argument requires information about the particular norm factor given by the equation or another independent condition. [Construction and remaining gap](OutsideHeisenberg.md#simultaneous-compatibility-at-every-prescribed-middle-base) |
| Parked | Orders at the right primes | For every fixed $C$ there are balanced candidates with unbounded exponents that pass the order comparisons at every precision and fail the actual congruence. [Construction](BalancedOutsidePrimes.md#testing-what-the-estimates-leave-open) |
| Parked | Integral functions at surviving dominant primes | **Parked at the determinant of the cusp conditions.** Fixed sampling and a denominator bound isolate the term that an equality forces to be large. The rank and the sample fields are compatible with arbitrarily large minima when one condition varies. [Norm comparison and determinant](MarkedSectionLattice.md) |
| Parked | Marked-vector rank test | **Lower bound strengthened.** A large-$p$ equality in the reducible case forces all $q-1$ scalar translates to be independent in the group of $K$-rational points, where $q$ is the coefficient residue-field size. Every scalar component must have positive rank. Reopening the rank argument requires an upper bound below that forced rank. [Rank and quotient proof](MarkedVectorQuotients.md) |
| Parked | A contradiction from the two first-level ray ranks | **Necessary ranks can coexist.** For common odd-part multiplicity coprime to $2de$ and sufficiently large $p$, the $e$-rank modulo $e^2$ in $\mathbb Q(B^{1/d})$ must reach $(d+3)/2$, and conversely with $d,e$ exchanged. Both kernels survive on one certified squarefree $B$ for $(7,19,113)$. Once all sufficiently small primes divide $B$, every surviving class pair lifts locally everywhere under the stated hypotheses. A contradiction requires a further restriction on the classes supplied by an equality. [Ray-rank theorem](MiddleRayRanks.md) · [Squarefree example](JointPureKernels.md#an-unconditional-squarefree-certificate) · [Local lifting theorem](JointPureKernels.md#what-is-left-when-the-outside-divisors-are-free) |
| Fallback | Height and radical | **Fallback.** Every counterexample has $H=C^u\ge2^{80}$ and $R^{105}<H^{71}$ for $R=\operatorname{rad}(ABC)$. An upper bound $H\le2^{16}R^{7/6}$ on the remaining candidates would put them inside the verified search range. This bound is unproved. [Height argument](FullConjecture.md#a-height-estimate-that-would-suffice) · [Limit of the derivative estimate](PowerWronskian.md) |
| Retired | Excluding a descended full-image field by adding large good primes | Every good prime beyond the explicit threshold passes the common-parameter and local power tests. A finite set of passing good primes can admit a single fraction that fails the global power condition at a fresh prime. [Threshold and construction](ConjugateFrobenius.md#which-candidate-fields-large-primes-distinguish) |
| Retired | A smaller solution by a universal rational change of parameter | For every mixed reduced signature, all rational changes guaranteed by the three marked multiplicities alone preserve the primitive height, even when the target exponents can depend on the source. [Proof and scope](LeastHeightDescent.md#rational-changes-of-parameter) |
| Retired | Exclusion by retained signs alone at large squarefree levels | At every squarefree $N\ge2^{64}$, a weight-two newform of trivial character realizes each prescribed pattern of signs at the primes of $N$. Some pairs at unbounded levels also agree at 3 and 5. [Dimension bound](WholeFreySpaces.md#where-disjoint-sign-spaces-end) · [Surviving pairs](WholeFreySpaces.md#large-levels-can-also-agree-at-3-and-5) |
| Retired | Direct elliptic transfer | **Retired construction.** For the calibrated $j=1728a^q/C^p$ and squarefree left bases, every prime of $ac$ outside $6p$ persists in the conductor under every rational twist. Removing these primes by extension forces them into the field discriminant. [Twist and field calculations](AdaptedFrey.md#all-rational-twists-of-the-adapted-elliptic-curve) |
| Retired | Automatic transfer from $(3,5,p)$ | **Archived special cases.** The restricted $p=11,19$ branches have exclusions. The $p=31$ work gives necessary conditions. Automatic transfer of the covers preserves the signature up to permutation for $p\ge11$. [Results and proof chains](Results.md#fixed-exponent-families) · [Transfer obstruction](FullConjecture.md#how-far-the-existing-covers-reach) |
| Retired | Transferring the toric comparison by permutation | **The toric comparison does not transfer.** When an odd outside base becomes the middle base, both permuted systems have good reduction at the dominant prime $\ell\mid B$ away from $2dep$. The original system has toric reduction there. [Local calculation](ConcentratedMiddlePrime.md#what-permuting-the-powers-supplies) |
| Retired | Using the pole count alone on the joint cover | **The pole count alone reaches a limit.** A component of the reference covers for outside exponents $7,11$ has exactly four arithmetic pole orbits. The height argument uses width-one reduction at the base primes even on such a component. [Orbit calculation and certificate](MovingSupportRunge.md#a-component-with-exactly-four-arithmetic-orbits) |

## Reproduce

From the repository root, use Elan for the pinned Lean toolchain, Python for the arithmetic certificates and PARI/GP for local signs and conductors.

```sh
lake exe cache get
lake build
python3 -B verify_binomial_gap.py
python3 -B verify_heisenberg.py
python3 -B verify_concentrated_support.py
python3 -B verify_toric_weight.py
python3 -B verify_outside_power_primes.py
python3 -I -B verify_euler_periods.py
python3 -I -B verify_retained_prime_allocations.py
python3 -I -B verify_shared_power_cofactor.py
python3 -I -B verify_unmatched_dyadic.py
python3 -I -B verify_dyadic_coordinate_index.py
python3 -I -B verify_real_quadratic_traces.py
python3 -I -B verify_eisenstein_bernoulli.py
python3 -I -B verify_runge_cusp_orbits.py
gp -fq verify_adapted_frey.gp
gp -fq verify_joint_frey.gp
gp -fq verify_whole_frey_spaces.gp
gp -fq verify_single_frey_prime.gp
gp -fq verify_pure_middle_ray.gp
gp -fq verify_joint_pure_kernels.gp
```

Lean checks the supporting algebra. PARI/GP certifies the squarefree example with two surviving classes, seven ray-rank controls and the conductor calculations. Python checks the joint prime allocations, pole multiplicities, local powers, forced-prime lists, trace restrictions and period tests. The class-field, local lifting, height and modularity arguments are written proofs. [Verification details and commands](Results.md#reproduce) · [Results catalogue](Results.md)
