# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current proof direction](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

For any distinct primes $d,e\ge7$, a primitive equality $a^d+c^e=(2^k\ell)^p$ with nonzero signed outside bases and prime $p$ satisfies **$p\le P(d,e)$ for every $k\ge1$ and every odd prime $\ell$**. The bound is computable and independent of all three bases. The same cutoff works for $B=2^k\ell^m$ whenever $\gcd(m,2de)=1$. [Theorem and hypotheses](JointCuspRunge.md)

When the modular comparisons fail, the equality forces the same rational parameter to lift to two independent covers. Their joint curve has at least four Galois orbits of poles. The integrality condition permits just three places, $\infty,2,\ell$, so Runge’s theorem bounds the denominator $B^p$. For each fixed pair $d,e$, there are only finitely many possible solutions even with every $k,m\ge1$ and every middle exponent $n\ge3$. The proof gives no effective list of those solutions. [Joint-cover argument](JointCuspRunge.md#a-rational-point-on-two-covers) · [Finiteness for arbitrary multiplicities](JointCuspRunge.md#finiteness-and-scope)

**Next checkpoint.** For $B=2^k\ell_1\ell_2$ with two distinct moving odd primes, the integrality condition permits four places. The proof guarantees four pole orbits, and Runge needs more. Does the equality force a fifth orbit or supply another bound as the number of base primes grows? Small middle exponents, the dependence of $P$ on $d,e$, and repeated or smaller outside exponents also remain open. [Prime support and remaining cases](JointCuspRunge.md#finiteness-and-scope)

## Pathways to resolving the conjecture

```mermaid
flowchart LR
    accTitle: Current, fallback and retired routes for Beal’s conjecture
    accDescr: With one odd prime divisor in the even base, two independent covers give an exponent bound for distinct outside primes at least seven when the odd multiplicity is coprime to twice their product. With two odd primes four guaranteed pole orbits no longer exceed the number of allowed places. The possible small-exponent solutions, the fallback height bound and two retired transfers are shown separately. Dashed arrows mark open steps.
    B["Full Beal conjecture<br/>All reduced triples"]
    B -->|Active| F["Even base with one odd prime divisor<br/>Four pole orbits for three allowed places<br/>Bound on p when gcd(m, 2de) = 1"]
    F -.-> O["Two moving odd primes<br/>Four guaranteed orbits for four places<br/>Find another orbit or another bound"]
    F -.-> E["Finite possibilities for each outside pair<br/>Determine whether any solutions exist"]
    B -->|Fallback| H["Height and radical bounds"]
    H -.-> U["Open<br/>Prove a sufficient upper bound for height"]
    B -->|Retired transfer| J["Rational twists at the calibrated j<br/>Base primes persist in the conductor"]
    B -->|Retired transfer| S["Fixed (3,5,p) covers<br/>Automatic transfer preserves the signature"]
```

<a name="results"></a>

## Route status

| Route | Status and evidence |
| --- | --- |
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

From the repository root, use Elan for the pinned Lean toolchain and PARI/GP for the conductor certificate.

```sh
lake exe cache get
lake build
gp -fq verify_adapted_frey.gp
```

Lean checks the group and permutation identities behind the four pole orders, along with the exact denominator. The modularity, geometry and applications of Runge and Darmon–Granville are written proofs. PARI checks the earlier conductor and finite-field calculations. [Verification details and commands](Results.md#reproduce) · [Results catalogue](Results.md)
