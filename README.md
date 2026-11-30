# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current proof direction](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

**Can the height of a point supplied by a counterexample bound its exponent?** Consider $a^d+c^e=B^p$ with distinct primes $d,e\ge7$, $B$ even with squarefree odd part, and prime $p$. The current test assumes one odd prime $\ell\mid B$ has $\log\ell\ge\tfrac12\log|B|$ and $p$ splits completely in $\mathbb Q(\zeta_d)^+\mathbb Q(\zeta_e)^+$. An equality at large $p$ supplies a point on a marked cover of degree $O(p^3)$ in one of the two orderings of $a,c$. At that point the product formula forces the logarithmic norm $M_p$ of suitable integral functions to satisfy $M_p\ge p\log|B|/4\gg_{d,e}p^4$. An effective upper bound $M_p=o_{d,e}(p^4)$ in both orderings would exclude all sufficiently large $p$ in this family, including when $dep\mid B$. The upper bound is open. [Height inequality and covers](MiddleRayRanks.md#what-the-concentrated-place-height-estimate-still-needs) · [Bound already available at each fixed exponent](ConcentratedMiddlePrime.md#a-bound-uniform-in-the-selected-places)

**What the squarefree test settled.** Suppose $dep\mid B$ and $p>de$. A solution can force a divisor of $a$ or $c$ to have high order in a specified ray class group. Primes meeting the ray conditions in both orderings can still preserve every candidate first-level class-group quotient at every $q\mid B$ with $q>de$, simultaneously. When a high-order class is required, one such class contains infinitely many primes that pass a further test on the conjugate factors and infinitely many that fail. Whether the two exact global factorizations force an excluded divisor remains open. [Compatibility theorem and prime-divisor test](OutsideRayCompatibility.md) · [Scope for full Beal](Results.md#what-ruling-out-all-three-divisibilities-would-settle)

**Bases already excluded.** For every such $d,e$, the class-group argument excludes infinitely many constructed even bases with prime factors of multiplicity $de$. The two norm equations have simultaneous primitive local solutions at a chosen large target prime, which can divide $B$ alongside $d,e$. On each constructed base the class-group test excludes a primitive equality with positive $a,c$ for every $p\ge1$ coprime to $de$, including $4$. For signed $a,c$ the exclusion holds for every prime $p>P(d,e)$ with an effective, unevaluated cutoff. [Construction and comparison of the two bases](MiddleBaseLocalization.md#an-ordinary-class-group-quotient-that-actually-disappears)

## Pathways to resolving the conjecture

```mermaid
flowchart LR
    accTitle: Current, fallback and retired routes for Beal’s conjecture
    accDescr: A class-group quotient disappears on constructed even bases. On squarefree odd parts, outside primes meeting the ray conditions can preserve every first-level quotient. The active height test uses a dominant odd prime and the point supplied by the equality. Dashed arrows mark open steps.
    B["Full Beal conjecture<br/>All reduced triples"]
    B -->|Active| V["Distinct outside primes d, e ≥ 7"]
    V --> F["Common odd-part multiplicity coprime to 2de<br/>Large prime p"]
    F --> D["The equality forces d and e to divide B"]
    D --> G["Good-fibre test forces p to divide B<br/>on specified sets of primes"]
    D -.-> E["Other middle exponents<br/>Can p stay outside B?"]
    F --> Z["A primitive equality forces a class-group quotient<br/>at each eligible depth at large q dividing B"]
    V --> I["Constructed bases with unequal multiplicities<br/>Both norm equations have primitive local points at the target"]
    I --> X["Inverting selected base primes removes the first quotient<br/>These bases are excluded"]
    Z -->|Squarefree odd part| S0["Inverting the base primes preserves every candidate quotient"]
    S0 -->|All three exponents divide B| W["Both outside ray conditions can hold<br/>with every first-level quotient preserved"]
    D -->|Squarefree odd part| A["Outside divisors satisfy cofactor conditions<br/>Their Artin-symbol product is trivial"]
    F --> T["Isogeny height bounds p<br/>if the power of 2 is at least the odd part"]
    F -->|Squarefree odd part| C["One prime carries a fixed share<br/>Effective base bound at each large p"]
    C -.->|Active height test| O["One dominant odd prime and residue degree one<br/>Can the logarithmic norm grow more slowly than p⁴?"]
    B -->|Fallback| H["Height and radical bounds"]
    H -.-> U["Open<br/>Prove a sufficient upper bound for height"]
    B -->|Retired transfer| J["Rational twists at the calibrated j<br/>Base primes persist in the conductor"]
    B -->|Retired transfer| S["Fixed (3,5,p) covers<br/>Automatic transfer preserves the signature"]
```

<a name="results"></a>

## Route status

| Route | Status and evidence |
| --- | --- |
| Class groups at the primes of the even base | **An infinite family is excluded for every distinct prime pair $d,e\ge7$.** The construction uses new prime factors of multiplicity $de$. For squarefree odd parts, the same localization preserves all candidate quotients. [Construction](MiddleBaseLocalization.md#a-finite-certificate-using-only-divisors-of-the-middle-base) · [Squarefree case](MiddleBaseLocalization.md#what-the-same-localization-does-for-squarefree-support) |
| Divisibility by the exponents | **Both outside primes are forced.** For distinct primes $d,e\ge7$ and $|B|=2^kL^m$ with $L$ odd squarefree, $k,m\ge1$ and $\gcd(m,2de)=1$, a sufficiently large prime $p$ forces $de\mid B$. Also $p\mid B$ for a relative density-one set in the progression $p\equiv-1\pmod{\operatorname{lcm}(de,d-1,e-1)}$ and in specified degree-two classes. [Outside-prime theorem](OutsidePowerPrimes.md) |
| Ray ranks in the two pure fields | **Necessary ranks can coexist.** For the same large-$p$ family the $e$-rank modulo $e^2$ in $\mathbb Q(B^{1/d})$ must reach $(d+3)/2$, and conversely with $d,e$ exchanged. Both kernels survive on one certified squarefree $B$ for $(7,19,113)$. Once all sufficiently small primes divide $B$, every surviving class pair lifts locally everywhere under the stated hypotheses. [Ray-rank theorem](MiddleRayRanks.md) · [Squarefree example](JointPureKernels.md#an-unconditional-squarefree-certificate) · [Local lifting theorem](JointPureKernels.md#what-is-left-when-the-outside-divisors-are-free) |
| Heights at dominant primes | **Two effective bounds.** If the power of two is at least the odd part, $p$ is bounded in terms of $d,e$. If a fixed number of primes carries a fixed positive share of $\log|B|$, all bases are bounded at each fixed large $p$. When one odd prime carries half and the odd part is squarefree, a uniform exclusion still needs an arithmetic estimate for the norms of auxiliary functions. [Exponent bound](ToricIsogenyHeight.md) · [Bound on the bases](ConcentratedMiddlePrime.md#a-bound-uniform-in-the-selected-places) · [Limit of the degree estimate](MiddleRayRanks.md#what-the-concentrated-place-height-estimate-still-needs) |
| Permuting the three powers | **The toric comparison does not transfer.** When an odd outside base becomes the middle base, both permuted systems have good reduction at the dominant prime $\ell\mid B$ away from $2dep$. The original system has toric reduction there. [Local calculation](ConcentratedMiddlePrime.md#what-permuting-the-powers-supplies) |
| Marked-vector rank test | **Lower bound strengthened.** A large-$p$ equality in the reducible case forces all $q-1$ scalar translates to be independent in the group of $K$-rational points, where $q$ is the coefficient residue-field size. Every scalar component must have positive rank. The quotient calculation supplies no contradictory upper bound. [Rank and quotient proof](MarkedVectorQuotients.md) |
| Euler periods | **Divisor exclusions.** For many $p$, the periods eliminate infinitely many odd divisors allowed by the congruence test. Other supports match every period comparison even at parameters with no integral outside coordinate. [Polynomial test](EulerPeriodTest.md#reading-the-splitting-condition-on-the-euler-curve) · [Limit of the comparisons](EulerPeriodTest.md#where-the-unit-comparison-stops) |
| A small prime outside the even base | **Computable bound for a full family.** If an odd prime $s\le H$ is coprime to $deL$, then $p\le P(d,e,H)$ even for $|B|=2^kL^m$ with $\gcd(m,2de)=1$. For two independently varying odd base primes, $H=13$ always suffices. The remaining solutions for fixed $d,e,H$ form a finite set. [Height bound and finiteness](MovingSupportRunge.md#scope) |
| Residual extensions | **Exact count.** Each qualifying prime $\ell$ contributes $[K:\mathbb Q]/f_\ell$ dimensions to the space of permitted reverse extensions over $K=\mathbb Q(\zeta_d)^+\mathbb Q(\zeta_e)^+$. Determining the extension carried by the Jacobian requires more than this count. [Ray class calculation](EisensteinSupport.md#computing-the-space-of-permitted-classes) |
| Pole orbits on the joint cover | **The pole count alone reaches a limit.** A component of the reference covers for outside exponents $7,11$ has exactly four arithmetic pole orbits. The height argument uses width-one reduction at the base primes even on such a component. [Orbit calculation and certificate](MovingSupportRunge.md#a-component-with-exactly-four-arithmetic-orbits) |
| Exponents for given base primes | **Candidate count for every outside pair.** For $B=2^k\ell$ and $\ell>\operatorname{lcm}(r,s)+1$, one computable set of size at most $C_{r,s}\log\ell$ covers every $k$ and all primitive outside bases. For arbitrary $B$ of radical $R$, the count is $R^{o_{r,s}(1)}$ even when every multiplicity varies. A single candidate can still survive. [Theorem and generalization](ExponentDepths.md) |
| Splitting above the outside bases | For fixed $B$ with squarefree odd part and distinct odd primes $d,e$ dividing $B$, a positive-density set of primes divides neither outside base for any $p$ coprime to $de$, including $4$. In the squarefree case with $dep\mid B$ and $p>de$, the ray-order condition alone preserves the possibility of every first-level quotient. Individual conjugate factors exclude further primes within a ray class. [Outside-divisor theorem](JointPureKernels.md#a-restriction-on-both-outside-bases) · [Ray condition](CofactorReciprocity.md#what-survives-reciprocity-on-the-two-norm-twists) · [First-level compatibility and conjugate factors](OutsideRayCompatibility.md) |
| Cyclotomic Runge bound | **Finite search in a restricted family.** If the even base has two prime factors and both multiplicities are divisible by the smaller outside exponent, an effective bound covers all three bases and $p$ for each fixed outside pair. When the odd prime occurs once and $p$ is large, combining the two factorizations leaves only one closed point above infinity, so this Runge criterion fails. [Height bound](MovingPrimeRunge.md#a-height-bound-independent-of-the-moving-prime) · [Joint cover calculation](JointFactorSelmer.md#both-sets-of-linear-factors-at-the-same-point) |
| Frey representations and powers of two | **Bounds for other families.** The earlier modular argument covers some even bases with several odd prime divisors. A separate height argument covers a pure power of two for every fixed pair of outside exponents at least three. [Modular hypotheses](Results.md#a-bound-independent-of-the-moving-odd-prime) · [Pure powers of two](Results.md#when-the-even-base-is-a-power-of-two) |
| Height and radical | **Fallback.** Every counterexample has $H=C^u\ge2^{80}$ and $R^{105}<H^{71}$ for $R=\operatorname{rad}(ABC)$. An upper bound $H\le2^{16}R^{7/6}$ on the remaining candidates would put them inside the verified search range. This bound is unproved. [Height argument](FullConjecture.md#a-height-estimate-that-would-suffice) · [Limit of the derivative estimate](PowerWronskian.md) |
| Cubic descent, balanced powers and prime factors | **Reusable results.** These exclude specified candidates or families. The cubic splitting test, for example, is automatic for rational nontorsion points at every odd base prime when all three bases are squarefree and all exponents are prime to three. [Size and congruence tests](Results.md#base-sizes-and-balanced-powers) · [Cubic descent](Results.md#cubic-descent) · [Prime factors and ideal classes](Results.md#prime-factors-and-ideal-classes) |
| Direct elliptic transfer | **Retired construction.** For the calibrated $j=1728a^q/C^p$ and squarefree left bases, every prime of $ac$ outside $6p$ persists in the conductor under every rational twist. Removing these primes by extension forces them into the field discriminant. [Twist and field calculations](AdaptedFrey.md#all-rational-twists-of-the-adapted-elliptic-curve) |
| The $(3,5,p)$ programme | **Archived special cases.** The restricted $p=11,19$ branches have exclusions. The $p=31$ work gives necessary conditions. Automatic transfer of the covers preserves the signature up to permutation for $p\ge11$. [Results and proof chains](Results.md#fixed-exponent-families) · [Transfer obstruction](FullConjecture.md#how-far-the-existing-covers-reach) |
| Bounded searches | **Finite evidence.** Lean proves the conjecture for bases at most six with unbounded exponents. A separate search covered bases through 256 and exponents through 1024. [Bounds and search record](Results.md#bounded-verification) |

## Reproduce

From the repository root, use Elan for the pinned Lean toolchain, Python for the arithmetic certificates and PARI/GP for the conductor certificate.

```sh
lake exe cache get
lake build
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
