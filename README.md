# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current proof direction](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

Consider a primitive signed equality $a^d+c^e=B^p$, with distinct primes $d,e\ge7$, prime $p$, and $|B|=2^kL^j$ with $k,j\ge1$, $L$ odd and squarefree, and $\gcd(j,2de)=1$. For all sufficiently large $p$, **every sufficiently large prime divisor $q$ of $B$ must pass a class-group test**. This includes $q=p$ when all three exponents divide $B$. The test also applies when $p\nmid B$ and when arbitrarily many primes share the weight of $B$. Its cutoffs depend only on $d,e$ and have not been evaluated. [Theorem and class-group criterion (6)](CofactorReciprocity.md#the-whole-class-group-quotient-at-every-large-base-prime)

**What the equality supplies.** The outside coordinates give one rational point $Z=[(a,c)-\infty]$ on the Jacobian of $u^d+v^e=B^p$. Above the cutoff, if $Z=mY$ for a rational point $Y$ and a positive integer $m$, then $m\le M(d,e)$. This follows by adding the contributions at the primes of $B$ to the height of the same point. At each large $q\mid B$, $Z$ can be divided locally by $q^h$ up to $h=\lfloor(p\,v_q(|B|)-1)/(de)\rfloor$. The difference forces a quotient $(\mathbb Z/q^h\mathbb Z)^{(d-1)(e-1)}$ in a specified class group. [Rational divisibility bound](CofactorReciprocity.md#adding-the-common-denominator-depths-before-bounding-global-division) · [Field and quotient](CofactorReciprocity.md#the-whole-class-group-quotient-at-every-large-base-prime)

**Next checkpoint.** Can one required quotient be shown to be absent for a varying family of bases that passes the earlier tests? For fixed $d,e$ one can choose a large $q$ in advance. The trace criterion forces it into $B$ for all sufficiently large $p$. The class group still changes with $B$ and with the depth $h$. The known bound on $m$ allows $m=1$ at any exponent $p$. [What would exclude a base](Results.md#a-class-group-test-at-every-large-prime-dividing-the-even-base) · [Scope for full Beal](Results.md#what-ruling-out-all-three-divisibilities-would-settle)

## Pathways to resolving the conjecture

```mermaid
flowchart LR
    accTitle: Current, fallback and retired routes for Beal’s conjecture
    accDescr: In the stated family, adding denominator depths bounds rational division of the point supplied by a candidate equality. Local division then forces a class-group quotient at every large prime of the even base. The open step is to prove one required quotient is absent. Dashed arrows mark open steps.
    B["Full Beal conjecture<br/>All reduced triples"]
    B -->|Active| F["Distinct outside primes d, e ≥ 7<br/>Common odd-part multiplicity coprime to 2de"]
    F --> D["Large p forces d and e to divide B"]
    D --> G["Good-fibre test forces p to divide B<br/>on specified sets of primes"]
    D -.-> E["Other middle exponents<br/>Can p stay outside B?"]
    F --> Z["One rational point on the Jacobian<br/>Denominator depths bound its rational divisibility"]
    Z --> R["Every large q dividing B<br/>forces a specified class-group quotient"]
    R -.-> W["Can one required quotient be ruled out<br/>as the even base varies?"]
    D -->|Squarefree odd part| A["Outside divisors satisfy cofactor conditions<br/>Their Artin-symbol product is trivial"]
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
| Ray ranks in the two pure fields | **Necessary ranks can coexist.** For the same large-$p$ family the $e$-rank modulo $e^2$ in $\mathbb Q(B^{1/d})$ must reach $(d+3)/2$, and conversely with $d,e$ exchanged. Both kernels survive on one certified squarefree $B$ for $(7,19,113)$. Once all sufficiently small primes divide $B$, every surviving class pair lifts locally everywhere under the stated hypotheses. [Ray-rank theorem](MiddleRayRanks.md) · [Squarefree example](JointPureKernels.md#an-unconditional-squarefree-certificate) · [Local lifting theorem](JointPureKernels.md#what-is-left-when-the-outside-divisors-are-free) |
| Heights at dominant primes | **Two effective bounds.** If the power of two is at least the odd part, $p$ is bounded in terms of $d,e$. If a fixed number of primes carries a fixed positive share of $\log|B|$, all bases are bounded at each fixed large $p$. When one odd prime carries half and the odd part is squarefree, a uniform exclusion still needs an arithmetic estimate for the norms of auxiliary functions. [Exponent bound](ToricIsogenyHeight.md) · [Bound on the bases](ConcentratedMiddlePrime.md#a-bound-uniform-in-the-selected-places) · [Limit of the degree estimate](MiddleRayRanks.md#what-the-concentrated-place-height-estimate-still-needs) |
| Permuting the three powers | **The toric comparison does not transfer.** When an odd outside base becomes the middle base, both permuted systems have good reduction at the dominant prime $\ell\mid B$ away from $2dep$. The original system has toric reduction there. [Local calculation](ConcentratedMiddlePrime.md#what-permuting-the-powers-supplies) |
| Marked-vector rank test | **Lower bound strengthened.** A large-$p$ equality in the reducible case forces all $q-1$ scalar translates to be independent in the group of $K$-rational points, where $q$ is the coefficient residue-field size. Every scalar component must have positive rank. The quotient calculation supplies no contradictory upper bound. [Rank and quotient proof](MarkedVectorQuotients.md) |
| Euler periods | **Divisor exclusions.** For many $p$, the periods eliminate infinitely many odd divisors allowed by the congruence test. Other supports match every period comparison even at parameters with no integral outside coordinate. [Polynomial test](EulerPeriodTest.md#reading-the-splitting-condition-on-the-euler-curve) · [Limit of the comparisons](EulerPeriodTest.md#where-the-unit-comparison-stops) |
| A small prime outside the even base | **Computable bound for a full family.** If an odd prime $s\le H$ is coprime to $deL$, then $p\le P(d,e,H)$ even for $|B|=2^kL^m$ with $\gcd(m,2de)=1$. For two independently varying odd base primes, $H=13$ always suffices. The remaining solutions for fixed $d,e,H$ form a finite set. [Height bound and finiteness](MovingSupportRunge.md#scope) |
| Residual extensions | **Exact count.** Each qualifying prime $\ell$ contributes $[K:\mathbb Q]/f_\ell$ dimensions to the space of permitted reverse extensions over $K=\mathbb Q(\zeta_d)^+\mathbb Q(\zeta_e)^+$. Determining the extension carried by the Jacobian requires more than this count. [Ray class calculation](EisensteinSupport.md#computing-the-space-of-permitted-classes) |
| Pole orbits on the joint cover | **The pole count alone reaches a limit.** A component of the reference covers for outside exponents $7,11$ has exactly four arithmetic pole orbits. The height argument uses width-one reduction at the base primes even on such a component. [Orbit calculation and certificate](MovingSupportRunge.md#a-component-with-exactly-four-arithmetic-orbits) |
| Exponents for given base primes | **Candidate count for every outside pair.** For $B=2^k\ell$ and $\ell>\operatorname{lcm}(r,s)+1$, one computable set of size at most $C_{r,s}\log\ell$ covers every $k$ and all primitive outside bases. For arbitrary $B$ of radical $R$, the count is $R^{o_{r,s}(1)}$ even when every multiplicity varies. A single candidate can still survive. [Theorem and generalization](ExponentDepths.md) |
| Splitting above the outside bases | **Some outside divisors are excluded.** For fixed $B$ with squarefree odd part and distinct odd primes $d,e$ dividing $B$, a positive-density set of primes divides neither outside base for any $p$ coprime to $de$, including $p=4$. The product of cofactor Artin symbols cancels under conjugation. A finer ray-class relation can require an actual outside divisor of specified order. Whether such a divisor must also violate the cofactor condition remains open. [Outside-divisor theorem](JointPureKernels.md#a-restriction-on-both-outside-bases) · [Reciprocity and the ray relation](CofactorReciprocity.md#what-survives-reciprocity-on-the-two-norm-twists) · [Earlier prescribed-divisor test](JointFactorSelmer.md#an-exclusion-using-the-primes-of-either-outside-base) |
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
