# Partial results on Beal’s conjecture

**Beal’s conjecture remains open.** It says that if positive integers satisfy $A^r+B^s=C^u$ with $r,s,u>2$, then a prime divides all three bases. A counterexample would have $\gcd(A,B,C)=1$. It suffices to let each exponent independently be 4 or an odd prime. [Reduction](Beal.lean)

[Current proof direction](#current-direction) · [Route status](#route-status) · [Full results catalogue](Results.md) · [Reproduction commands](#reproduce)

## Current direction

Fix any two outside exponents $r,s\ge3$ and a prime $\ell>\operatorname{lcm}(r,s)+1$. For a primitive equality $\pm a^r\pm c^s=(2^k\ell)^p$, **all possible exponents $p$ belong to one computable set of at most $C_{r,s}\log\ell$ integers**. The same set works for every $k\ge1$ and every pair of coprime nonzero outside bases $a,c$. This includes cubes, fourth powers and repeated exponents. [Theorem and construction](ExponentDepths.md)

For example, the fraction of prime exponents in $[(\log\ell)^2,2(\log\ell)^2]$ left by this test tends to zero as $\ell$ grows. For an arbitrary even base $B$, fixing the product $R$ of its distinct prime factors gives a computable set of $R^{o_{r,s}(1)}$ candidates as $R$ grows, even when every prime multiplicity in $B$ varies. [General prime supports](ExponentDepths.md#other-supports-and-the-remaining-question)

**Next checkpoint.** The construction includes points on the Jacobian that need not come from a primitive solution on the original curve. Even one surviving exponent could admit a counterexample. Can the two coordinates of an actual curve point rule out the survivors as the prime factors of $B$ and the exponents vary? The constants still depend on $r,s$. No numerical candidate set has been computed. [What the count leaves open](ExponentDepths.md#other-supports-and-the-remaining-question)

## Pathways to resolving the conjecture

```mermaid
flowchart LR
    accTitle: Current, fallback and retired routes for Beal’s conjecture
    accDescr: For each pair of outside exponents the prime factors of the even base restrict its exponent to a sparse set. The open step is to exclude surviving exponents using the actual curve point. The fallback needs an upper height bound. Two earlier transfers are retired. Dashed arrows mark open steps.
    B["Full Beal conjecture<br/>All reduced triples"]
    B -->|Active| F["Prime factors of the even base<br/>restrict the possible exponents"]
    F -.-> O["Open for a surviving exponent<br/>Use both coordinates of the curve point"]
    B -->|Fallback| H["Height and radical bounds"]
    H -.-> U["Open<br/>Prove a sufficient upper bound for height"]
    B -->|Retired transfer| J["Rational twists at the calibrated j<br/>Base primes persist in the conductor"]
    B -->|Retired transfer| S["Fixed (3,5,p) covers<br/>Automatic transfer preserves the signature"]
```

<a name="results"></a>

## Route status

| Route | Status and evidence |
| --- | --- |
| Splitting above the outside bases | **Exclusion with prescribed divisors.** For distinct primes $r,s,p>3$, $B=2^k\ell$, $\gcd(rs,acB)=1$ and sufficiently large $p$, a computable $M$ with $M\mid ac$ rules out equality. For infinitely many $\ell$ the divisibility still permits solutions at every place separately. Class-group reflection returns the same unknown dimension, and whether the equation forces an obstructing prime of $ac$ remains open. [Splitting condition](JointFactorSelmer.md#an-exclusion-using-the-primes-of-either-outside-base) · [Reflection calculation](ExponentDepths.md#what-class-group-reflection-determines) |
| Cyclotomic Runge bound | **Finite search in a restricted family.** If the even base has two prime factors and both multiplicities are divisible by the smaller outside exponent, an effective bound covers all three bases and $p$ for each fixed outside pair. When the odd prime occurs once and $p$ is large, combining the two factorizations leaves only one closed point above infinity, so this Runge criterion fails. [Height bound](MovingPrimeRunge.md#a-height-bound-independent-of-the-moving-prime) · [Joint cover calculation](JointFactorSelmer.md#both-sets-of-linear-factors-at-the-same-point) |
| Frey representations and powers of two | **Bounds for other families.** Traces at 2 or at a fixed odd divisor of the even base bound its exponent under specific modularity hypotheses. A separate height argument covers a pure power of two for every fixed pair of outside exponents at least three. [Hypotheses and proofs](Results.md#a-bound-for-the-exponent-on-the-even-base) |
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

Lean checks the algebra of the coordinates at infinity and the subgroup and index identities used to count exponents. The geometric, height and class-group arguments are written proofs. PARI checks the earlier conductor and finite-field calculations. [Verification details and commands](Results.md#reproduce) · [Results catalogue](Results.md)
