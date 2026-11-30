# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current proof direction](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

Consider a primitive signed equality $a^d+c^e=B^p$ with distinct odd primes $d,e$. Fix an even $B$ divisible by $de$ whose odd part is squarefree. **There is a computable positive-density set of primes that can divide neither $a$ nor $c$, for every exponent $p$ coprime to $de$.** This includes $p=4$ and both possibilities for divisibility of $B$ by a prime $p$. Factoring the equality specifies a prime ideal above each actual outside divisor and forces it to split in an explicit extension. The outstanding question is whether at least one divisor of $ac$ must violate that condition. [Outside-divisor theorem](JointPureKernels.md#a-restriction-on-both-outside-bases)

**Both earlier rank tests can pass on the same $B$, even when $dep\mid B$.** For a squarefree even $B$, testing the classes above every additional prime of $B$ gives no restriction beyond the original localizations at $e$ and $d$. A certified example at $(d,e,p)=(7,19,113)$ contains $379$, the only prime flagged by the trace formula at this input, and a 1,753-digit prime that passes the period test and accounts for more than $112/113$ of $\log B$. This example supplies two admissible classes. Whether they come from outside powers satisfying the equality is a separate global condition. [Localization theorem](JointPureKernels.md#what-localization-at-the-middle-primes-adds) · [Squarefree certificate](JointPureKernels.md#an-unconditional-squarefree-certificate)

**Next checkpoint.** Once $B$ contains every prime up to an explicit threshold depending on $d,e$, every surviving pair of classes admits primitive solutions of the two norm equations at every place, for $p>2\max(d,e)$ coprime to $de$. In the squarefree-odd-part family with $d,e\ge7$, the earlier large-$p$ trace bound already forces all those primes into $B$. Can global reciprocity on the two actual norm ideals exclude an integral equality, or can one bound the common denominator depth of a rational point as $B$ varies? [Local lifting and exact global condition](JointPureKernels.md#what-is-left-when-the-outside-divisors-are-free) · [Scope for full Beal](Results.md#what-ruling-out-all-three-divisibilities-would-settle)

## Pathways to resolving the conjecture

```mermaid
flowchart LR
    accTitle: Current, fallback and retired routes for Beal’s conjecture
    accDescr: For distinct outside primes at least seven, large middle exponents force two ray-class ranks in the stated family. Both can pass the local tests. Actual divisors of the outside bases must also satisfy a splitting condition. The next question asks whether global reciprocity can rule out an equality. Dashed arrows mark open steps.
    B["Full Beal conjecture<br/>All reduced triples"]
    B -->|Active| F["Distinct outside primes d, e ≥ 7<br/>Common odd-part multiplicity coprime to 2de"]
    F --> D["Large p forces d and e to divide B"]
    D --> G["Good-fibre test forces p to divide B<br/>on specified sets of primes"]
    D -.-> E["Other middle exponents<br/>Can p stay outside B?"]
    D --> R["Two ray-class ranks are necessary<br/>Both can pass on the same squarefree B"]
    R --> V["When B contains all primes through a fixed bound<br/>every surviving class pair lifts locally everywhere"]
    D -->|Squarefree odd part| A["Cofactor forbids a positive-density set<br/>of prime divisors of the outside bases"]
    A -.-> W["Does global reciprocity obstruct<br/>the two actual norm ideals?"]
    V -.-> W
    F --> T["Isogeny height bounds p<br/>if the power of 2 is at least the odd part"]
    F --> C["Any one prime carries a fixed share<br/>Effective base bound at each large p"]
    C -.-> O["One dominant odd prime<br/>Can the archimedean norm beat the quartic bound?"]
    B -->|Fallback| H["Height and radical bounds"]
    H -.-> U["Open<br/>Prove a sufficient upper bound for height"]
    B -->|Retired transfer| J["Rational twists at the calibrated j<br/>Base primes persist in the conductor"]
    B -->|Retired transfer| S["Fixed (3,5,p) covers<br/>Automatic transfer preserves the signature"]
```

<a name="results"></a>

## Route status

| Route | Status and evidence |
| --- | --- |
| Divisibility by the exponents | **Both outside primes are forced.** For distinct primes $d,e\ge7$ and $|B|=2^kL^m$ with $L$ odd squarefree, $k,m\ge1$ and $\gcd(m,2de)=1$, a sufficiently large prime $p$ forces $de\mid B$. Also $p\mid B$ for a relative density-one set in the progression $p\equiv-1\pmod{\operatorname{lcm}(de,d-1,e-1)}$ and in specified degree-two classes. [Outside-prime theorem](OutsidePowerPrimes.md) |
| Ray ranks in the two pure fields | **A necessary test on the even base.** For the same large-$p$ family the $e$-rank modulo $e^2$ in $\mathbb Q(B^{1/d})$ must reach $(d+3)/2$, and conversely with $d,e$ exchanged. If $dep\mid B$, the odd part is squarefree and $p>\max(d,e)$, neither outside base can be a $p$-th power. [Ray-rank theorem and direct positive-summand bound](MiddleRayRanks.md) · [Outside-power exclusion](ConcentratedMiddlePrime.md#a-test-on-the-two-integral-outside-powers) |
| Heights at dominant primes | **Two effective bounds.** If the power of two is at least the odd part, $p$ is bounded in terms of $d,e$. If a fixed number of primes carries a fixed positive share of $\log|B|$, all bases are bounded at each fixed large $p$. When one odd prime carries half and the odd part is squarefree, a uniform exclusion still needs an arithmetic estimate for the norms of auxiliary functions. [Exponent bound](ToricIsogenyHeight.md) · [Bound on the bases](ConcentratedMiddlePrime.md#a-bound-uniform-in-the-selected-places) · [Limit of the degree estimate](MiddleRayRanks.md#what-the-concentrated-place-height-estimate-still-needs) |
| Permuting the three powers | **The toric comparison does not transfer.** When an odd outside base becomes the middle base, both permuted systems have good reduction at the dominant prime $\ell\mid B$ away from $2dep$. The original system has toric reduction there. [Local calculation](ConcentratedMiddlePrime.md#what-permuting-the-powers-supplies) |
| Marked-vector rank test | **Lower bound strengthened.** A large-$p$ equality in the reducible case forces all $q-1$ scalar translates to be independent in the group of $K$-rational points, where $q$ is the coefficient residue-field size. Every scalar component must have positive rank. The quotient calculation supplies no contradictory upper bound. [Rank and quotient proof](MarkedVectorQuotients.md) |
| Euler periods | **Divisor exclusions.** For many $p$, the periods eliminate infinitely many odd divisors allowed by the congruence test. Other supports match every period comparison even at parameters with no integral outside coordinate. [Polynomial test](EulerPeriodTest.md#reading-the-splitting-condition-on-the-euler-curve) · [Limit of the comparisons](EulerPeriodTest.md#where-the-unit-comparison-stops) |
| A small prime outside the even base | **Computable bound for a full family.** If an odd prime $s\le H$ is coprime to $deL$, then $p\le P(d,e,H)$ even for $|B|=2^kL^m$ with $\gcd(m,2de)=1$. For two independently varying odd base primes, $H=13$ always suffices. The remaining solutions for fixed $d,e,H$ form a finite set. [Height bound and finiteness](MovingSupportRunge.md#scope) |
| Residual extensions | **Exact count.** Each qualifying prime $\ell$ contributes $[K:\mathbb Q]/f_\ell$ dimensions to the space of permitted reverse extensions over $K=\mathbb Q(\zeta_d)^+\mathbb Q(\zeta_e)^+$. Determining the extension carried by the Jacobian requires more than this count. [Ray class calculation](EisensteinSupport.md#computing-the-space-of-permitted-classes) |
| Pole orbits on the joint cover | **The pole count alone reaches a limit.** A component of the reference covers for outside exponents $7,11$ has exactly four arithmetic pole orbits. The height argument uses width-one reduction at the base primes even on such a component. [Orbit calculation and certificate](MovingSupportRunge.md#a-component-with-exactly-four-arithmetic-orbits) |
| Exponents for given base primes | **Candidate count for every outside pair.** For $B=2^k\ell$ and $\ell>\operatorname{lcm}(r,s)+1$, one computable set of size at most $C_{r,s}\log\ell$ covers every $k$ and all primitive outside bases. For arbitrary $B$ of radical $R$, the count is $R^{o_{r,s}(1)}$ even when every multiplicity varies. A single candidate can still survive. [Theorem and generalization](ExponentDepths.md) |
| Splitting above the outside bases | **Exclusion with prescribed divisors.** For distinct primes $r,s,p>3$, $B=2^k\ell$, $\gcd(rs,acB)=1$ and sufficiently large $p$, a computable $M$ with $M\mid ac$ rules out equality. For infinitely many $\ell$ the divisibility still permits solutions at every place separately. Class-group reflection returns the same unknown dimension, and whether the equation forces an obstructing prime of $ac$ remains open. [Splitting condition](JointFactorSelmer.md#an-exclusion-using-the-primes-of-either-outside-base) · [Reflection calculation](ExponentDepths.md#what-class-group-reflection-determines) |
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
