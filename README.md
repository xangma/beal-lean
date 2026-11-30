# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current proof direction](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

**Perfect-power gaps now give an upper bound on the exponents.** Let $A^r+B^s=C^u=H$ be a primitive positive equality, and let $R$ be the product of the distinct primes dividing $C$. If either summand is at most $\sqrt H$, the proof gives an explicit upper bound on $\log H$ depending only on $R$, with all three exponents free. More generally it covers any fixed rational $0<\delta<1$ when the smaller summand is at most $H^{1-\delta}$. If either left exponent is fixed, there is an explicit height bound at every relative size. [Bounds and hypotheses](Results.md#when-the-right-hand-primes-give-a-finite-search)

**Can the primes of $C$ bound a left exponent when the summands are comparable?** The active test takes $A^r,B^s$ between $H/3$ and $2H/3$. At every prime $\ell$ dividing $C$, the equality forces $A^r\equiv-B^s\pmod{\ell^{v_\ell(H)}}$. An upper bound on $\min(r,s)$ using only the primes of $C$ would make the height bound effective for this whole range, even as $A$ and $B$ vary. The earlier estimate at $2$ retains the logarithms of both odd bases. [Height bound for a fixed left exponent](PerfectPowerGap.md#bounding-the-height-from-the-right-base) · [Earlier estimate at the even term](ThreePowers.md#a-height-restriction-from-the-even-term) · [Balanced examples and existing tests](BalancedCharacters.md)

For arbitrary lower $r$-th powers, the number of exponents $u$ with a gap at most $\sqrt H$ is bounded uniformly in $C$ under $C\nmid A$. The number is zero for $C=h^r+1$, $h\ge2$, prime $r\ge11$, even without a coprimality condition. [Uniform count](Results.md#how-many-right-exponents-can-leave-a-small-gap) · [Near-power family](Results.md#the-gap-below-a-right-hand-power)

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
    accDescr: The active test asks whether the congruences at the primes of the right base can bound a left exponent for comparable summands. These primes give an effective height bound at all exponents when one summand saves a fixed power of the height, and at all sizes when one left exponent is fixed. A uniform count and a zero-exception near-power family hold for more general gaps. Joint reciprocity excludes outside pairs. The whole-base reciprocity, determinant and rank tests are parked. Heights and class groups have excluded families. A uniform height bound is a fallback. The named transfers are retired.
    B["Full Beal after reduction<br/>Each exponent is 4 or an odd prime"]
    B ==> A["ACTIVE · Comparable summands<br/>Can the primes of C bound<br/>the smaller of r and s?"]
    B --> E["ESTABLISHED · Height from primes of C<br/>One left exponent fixed at any size<br/>or all exponents with a power-saving gap"]
    B --> G["ESTABLISHED · Every right base C<br/>At most 2⁴⁰ r² exponents u can<br/>leave a gap at most √H for fixed r"]
    B --> P["ESTABLISHED · Bases C = hʳ + 1<br/>The gap exceeds √H for prime r ≥ 11,<br/>h ≥ 2 and every u ≥ 3"]
    B --> H["ESTABLISHED · Whole bases<br/>Periods and class groups each<br/>exclude infinitely many even bases"]
    B --> C["ESTABLISHED · Outside pairs<br/>Joint reciprocity excludes pairs<br/>that pass congruences at B"]
    B -.-> J["PARKED · Reciprocity for whole bases<br/>Every eligible B admits outside primes<br/>that pass both tests"]
    B -.-> D["PARKED · Cusp determinant<br/>Needs an upper bound for<br/>the actual cusp conditions"]
    B -.-> K["PARKED · Rank and ray tests<br/>Need a rank upper bound or a new<br/>global condition on the ray classes"]
    B -.-> F["FALLBACK · Height versus radical<br/>A sufficient uniform upper<br/>bound remains open"]
    B -.-> R["RETIRED · Direct transfers<br/>Fixed (3,5,p) covers and<br/>the calibrated elliptic twists"]
    classDef active fill:#d9f4e9,stroke:#196749,color:#123c2f,stroke-width:3px
    classDef established fill:#e5f1fb,stroke:#416f94,color:#183a55
    classDef parked fill:#fff1cf,stroke:#896220,color:#493311,stroke-dasharray:5 3
    classDef fallback fill:#f0eafb,stroke:#77599c,color:#39284e
    classDef retired fill:#eef0f2,stroke:#737a80,color:#333a40,stroke-dasharray:2 3
    class A active
    class E,G,P,H,C established
    class J,D,K parked
    class F fallback
    class R retired
```

For fixed right-hand primes, a sequence of primitive equalities with $H\to\infty$ would require both reduced left exponents to grow and both summands eventually to exceed $H^{1-\delta}$ for every fixed $0<\delta<1$. The bounds grow when the prime set changes. Full Beal also requires the finite ranges at each prime set to be resolved. [Scope of the height bounds](PerfectPowerGap.md) · [Full conjecture](FullConjecture.md)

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
| **Active** | Comparable summands with both left exponents free | Can the congruences at the primes dividing $C$ bound $\min(r,s)$ in terms of those primes for every primitive equality with both shares in $[1/3,2/3]$? [Scope and current test](#current-direction) |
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
| Parked | Excluding whole bases by joint reciprocity and splitting | Every eligible $B$ admits compatible pairs. Reopening this argument requires information about the particular norm factor given by the equation or another independent condition. [Construction and remaining gap](OutsideHeisenberg.md#simultaneous-compatibility-at-every-prescribed-middle-base) |
| Parked | Integral functions at surviving dominant primes | **Parked at the determinant of the cusp conditions.** Fixed sampling and a denominator bound isolate the term that an equality forces to be large. The rank and the sample fields are compatible with arbitrarily large minima when one condition varies. [Norm comparison and determinant](MarkedSectionLattice.md) |
| Parked | Marked-vector rank test | **Lower bound strengthened.** A large-$p$ equality in the reducible case forces all $q-1$ scalar translates to be independent in the group of $K$-rational points, where $q$ is the coefficient residue-field size. Every scalar component must have positive rank. Reopening the rank argument requires an upper bound below that forced rank. [Rank and quotient proof](MarkedVectorQuotients.md) |
| Parked | A contradiction from the two first-level ray ranks | **Necessary ranks can coexist.** For common odd-part multiplicity coprime to $2de$ and sufficiently large $p$, the $e$-rank modulo $e^2$ in $\mathbb Q(B^{1/d})$ must reach $(d+3)/2$, and conversely with $d,e$ exchanged. Both kernels survive on one certified squarefree $B$ for $(7,19,113)$. Once all sufficiently small primes divide $B$, every surviving class pair lifts locally everywhere under the stated hypotheses. A contradiction requires a further restriction on the classes supplied by an equality. [Ray-rank theorem](MiddleRayRanks.md) · [Squarefree example](JointPureKernels.md#an-unconditional-squarefree-certificate) · [Local lifting theorem](JointPureKernels.md#what-is-left-when-the-outside-divisors-are-free) |
| Fallback | Height and radical | **Fallback.** Every counterexample has $H=C^u\ge2^{80}$ and $R^{105}<H^{71}$ for $R=\operatorname{rad}(ABC)$. An upper bound $H\le2^{16}R^{7/6}$ on the remaining candidates would put them inside the verified search range. This bound is unproved. [Height argument](FullConjecture.md#a-height-estimate-that-would-suffice) · [Limit of the derivative estimate](PowerWronskian.md) |
| Retired | Direct elliptic transfer | **Retired construction.** For the calibrated $j=1728a^q/C^p$ and squarefree left bases, every prime of $ac$ outside $6p$ persists in the conductor under every rational twist. Removing these primes by extension forces them into the field discriminant. [Twist and field calculations](AdaptedFrey.md#all-rational-twists-of-the-adapted-elliptic-curve) |
| Retired | Automatic transfer from $(3,5,p)$ | **Archived special cases.** The restricted $p=11,19$ branches have exclusions. The $p=31$ work gives necessary conditions. Automatic transfer of the covers preserves the signature up to permutation for $p\ge11$. [Results and proof chains](Results.md#fixed-exponent-families) · [Transfer obstruction](FullConjecture.md#how-far-the-existing-covers-reach) |
| Retired | Transferring the toric comparison by permutation | **The toric comparison does not transfer.** When an odd outside base becomes the middle base, both permuted systems have good reduction at the dominant prime $\ell\mid B$ away from $2dep$. The original system has toric reduction there. [Local calculation](ConcentratedMiddlePrime.md#what-permuting-the-powers-supplies) |
| Retired | Using the pole count alone on the joint cover | **The pole count alone reaches a limit.** A component of the reference covers for outside exponents $7,11$ has exactly four arithmetic pole orbits. The height argument uses width-one reduction at the base primes even on such a component. [Orbit calculation and certificate](MovingSupportRunge.md#a-component-with-exactly-four-arithmetic-orbits) |

## Reproduce

From the repository root, use Elan for the pinned Lean toolchain, Python for the arithmetic certificates and PARI/GP for the conductor certificate.

```sh
lake exe cache get
lake build
python3 -B verify_binomial_gap.py
python3 -B verify_heisenberg.py
python3 -B verify_concentrated_support.py
python3 -B verify_toric_weight.py
python3 -B verify_outside_power_primes.py
python3 -I -B verify_euler_periods.py
python3 -I -B verify_eisenstein_bernoulli.py
python3 -I -B verify_runge_cusp_orbits.py
gp -fq verify_adapted_frey.gp
gp -fq verify_pure_middle_ray.gp
gp -fq verify_joint_pure_kernels.gp
```

Lean checks the supporting algebra. PARI/GP certifies the squarefree example with two surviving classes, seven ray-rank controls and the conductor calculations. Python checks pole multiplicities, local powers, forced-prime lists, trace restrictions and period tests. The class-field, local lifting, height and modularity arguments are written proofs. [Verification details and commands](Results.md#reproduce) · [Results catalogue](Results.md)
